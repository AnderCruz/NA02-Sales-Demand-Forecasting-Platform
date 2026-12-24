"""Independent answers for the six-series DS-07 fixture. No provider inputs."""

import unittest
from dataclasses import replace
from datetime import timedelta
from decimal import Decimal, localcontext
from fractions import Fraction
from xml.etree import ElementTree

from na02.domain.contracts import Violation
from na02.domain.inputs import Inputs
from na02.readiness_figures import calendar_map, comparison
from na02.synthetic_readiness import (
    ISSUES,
    REVIEW_AT,
    SCOPE,
    UNIT,
    Cell,
    fixture,
    moment,
    partition,
    snapshot,
    stamp,
    summarise,
    trading_date,
)


class ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parts = fixture()
        cls.by_name = {p.manifest.partition: p for p in cls.parts}
        cls.registry = Inputs(SCOPE, cls.parts, REVIEW_AT)
        cls.first, cls.second = (snapshot(cls.registry, at) for at in ISSUES)

    def test_population_and_each_key(self):
        expected = [(n, f"store-{s}", f"sku-{i}") for n in range(1, 197)
                    for s in "ab" for i in (1, 2, 3)]
        for view in (self.first, self.second):
            self.assertEqual([(c.n, c.store, c.sku) for c in view.rows], expected)
            self.assertEqual(sum(view.reasons.values()), 1176)

    def test_independent_calendar_and_quantity_oracle(self):
        for issue, view in ((140, self.first), (147, self.second)):
            for row in view.rows:
                n, s, k = row.n, row.store[-1], int(row.sku[-1])
                if n >= issue:
                    self.assertEqual(row, Cell(n, row.store, row.sku))
                elif (n, s) == (126, "a"):
                    self.assertEqual((row.reason, row.gross), ("closed", None))
                elif (n, s, k) == (128, "b", 2):
                    self.assertEqual((row.reason, row.gross), ("unranged", None))
                elif (n, s, k) == (130, "b", 3):
                    self.assertEqual((row.reason, row.gross), ("missing", None))
                elif n != 133:
                    expected = 1 + k + 3 * (s == "b") + trading_date(n).weekday()
                    self.assertEqual((row.reason, row.gross), ("observed", expected))

    def test_counts(self):
        base = {"closed": 3, "unranged": 1, "missing": 1, "known-zero": 2}
        self.assertEqual(self.first.reasons, base | {
            "observed": 826, "no-receipt": 1, "not-due": 342,
        })
        self.assertEqual(self.second.reasons, base | {"observed": 869, "not-due": 300})

    def test_gross_and_denominators(self):
        self.assertEqual([x.gross for x in self.first.day()], [0, 6, 12, None, 0, 3])
        self.assertEqual([x.gross for x in self.second.day()], [0, 6, 12, 9, 0, 3])
        for view, n, total, mean in ((self.first, 5, 21, Fraction(21, 5)),
                                     (self.second, 6, 30, Fraction(5))):
            result = summarise(view.day())
            self.assertEqual((result.expected, result.observed, result.zeroes), (6, n, 2))
            self.assertEqual((result.total, result.mean), (total, mean))
            self.assertIsInstance(result.total, Decimal)
        self.assertIsNone(summarise(self.first.day(140)).mean)

    def test_stock_and_zeroes(self):
        cases = self.first.day()
        self.assertEqual([c.constrained for c in cases], [False, False, None, False, True, True])
        self.assertEqual([c.intervals for c in cases], [12, 12, None, 12, 0, 4])
        self.assertEqual([c.stock for c in cases],
                         ["full", "full", "unknown", "full", "unavailable", "partial"])
        self.assertEqual([c.reason for c in cases if c.gross == 0], ["known-zero"] * 2)

    def test_return_is_separate(self):
        self.assertEqual([(c.gross, c.returned) for c in self.first.rows
                          if c.returned is not None], [(6, 2)])

    def test_two_kinds_of_missing(self):
        self.assertEqual(self.first.day(130)[5].source, "missing")
        self.assertEqual(self.first.day(130)[5], self.second.day(130)[5])
        case = self.first.day()[3]
        self.assertEqual((case.source, case.received, case.gross), (None, None, None))
        self.assertEqual(case.reason, "no-receipt")
        self.assertEqual(self.second.day()[3].received, moment(143, 9))

    def test_exact_receipt_boundary(self):
        at = moment(143, 9)
        key = ("sku-1", "store-b", trading_date(133))
        self.assertIsNone(self.registry.actual(*key, at - timedelta(microseconds=1)))
        self.assertEqual(self.registry.actual(*key, at).completed, 9)

    def test_replay_without_later_receipts(self):
        early = tuple(p for p in self.parts if p.manifest.vintage.received_at <= ISSUES[0])
        original = snapshot(Inputs(SCOPE, early, ISSUES[0]), ISSUES[0])
        self.assertEqual(original, self.first)
        self.assertEqual(original.digest, self.first.digest)

    def test_future_revision_and_future_value_cannot_change_history(self):
        original = self.by_name["sales-133"].records[1]
        revised = replace(original, vintage=stamp(moment(151), 2), completed=Decimal(42))
        future = self.by_name["sales-160"]
        edited = replace(future.records[0], completed=Decimal(999))
        parts = tuple(p for p in self.parts if p != future) + (
            partition("sale", "sales-160", (edited, *future.records[1:])),
            partition("sale", "revision", (revised,)),
        )
        changed = Inputs(SCOPE, parts, REVIEW_AT)
        self.assertNotEqual(changed.fingerprint(REVIEW_AT), self.registry.fingerprint(REVIEW_AT))
        self.assertEqual(changed.actual("sku-2", "store-a", trading_date(133), REVIEW_AT),
                         revised)
        self.assertEqual(snapshot(changed, ISSUES[0]).digest, self.first.digest)

    def test_reverse_partition_order(self):
        other = Inputs(SCOPE, self.parts[::-1], REVIEW_AT)
        self.assertEqual(snapshot(other, ISSUES[1]).digest, self.second.digest)

    def test_duplicate_grain(self):
        extra = partition("sale", "duplicate", self.by_name["late-b1"].records)
        with self.assertRaisesRegex(Violation, "DUPLICATE_KEY"):
            Inputs(SCOPE, self.parts + (extra,), REVIEW_AT)

    def test_inconsistent_unit_with_valid_digest(self):
        p = self.by_name["late-b1"]
        wrong = replace(p.records[0], measurement=replace(UNIT, unit="case"))
        parts = tuple(q for q in self.parts if q != p) + (partition("sale", "bad", (wrong,)),)
        with self.assertRaisesRegex(Violation, "UNIT_MISMATCH"):
            Inputs(SCOPE, parts, REVIEW_AT)

    def test_tampered_manifest(self):
        p = self.by_name["late-b1"]
        altered = replace(p, records=(replace(p.records[0], completed=Decimal(88)),))
        with self.assertRaisesRegex(Violation, "CONTENT_DIGEST"):
            Inputs(SCOPE, (altered,), REVIEW_AT)

    def test_truncated_view(self):
        with self.assertRaisesRegex(Violation, "PANEL_KEYS"):
            replace(self.first, rows=self.first.rows[:-1])

    def test_only_frozen_issues(self):
        with self.assertRaisesRegex(Violation, "PANEL_SCOPE"):
            snapshot(self.registry, moment(141))

    def test_decimal_context_does_not_round_packs(self):
        with localcontext() as ctx:
            ctx.prec = 1
            self.assertEqual(summarise(self.first.day()).total, 21)
            self.assertEqual(summarise(self.first.day()).mean, Fraction(21, 5))

    def test_calendar_accessibility_and_cells(self):
        root = ElementTree.fromstring(calendar_map(self.first).svg)
        self.assertEqual(len(root.findall(".//{*}g")), 21 * 6)
        self.assertIn("SYNTHETIC", "".join(root.itertext()))
        self.assertIn("B / 1 · day 133 · No receipt", "".join(root.itertext()))

    def test_comparison_labels_and_order(self):
        root = ElementTree.fromstring(comparison(self.first, self.second).svg)
        for label in ("SYNTHETIC", "21 packs", "30 packs", "5 of 6", "6 of 6", "day 143"):
            self.assertIn(label, "".join(root.itertext()))
        with self.assertRaises(ValueError):
            comparison(self.second, self.first)
