"""Offline known answers for the OWN-29 synthetic point comparator."""

import unittest
from dataclasses import replace
from datetime import timedelta
from decimal import Decimal, localcontext
from fractions import Fraction

from seasonal_cases import AS_OF, ORIGINS, SERIES, START, at, day, registry

from na02.domain.contracts import ActualState, ComparatorKind, Violation
from na02.seasonal_naive import evaluate, forecast, summarise

# Hand-specified (source index, value) for Monday to Sunday at each issue.
# The origin itself is unfinished even when its sale appears in the final registry.
EXPECTED = (
    ((127, 190), (128, 191), None, (137, 9), (138, 204), (139, 205), (133, 196)),
    ((141, 210), (135, 201), None, (144, 0), (145, 214), (146, 215), (140, 206)),
    ((148, 220), (149, 221), None, (151, 0), (152, 224), (153, 225), (147, 216)),
    ((155, 230), (156, 231), None, (158, 0), (159, 234), (160, 235), (154, 226)),
    ((162, 240), (163, 241), None, (165, 0), (166, 244), (167, 245), (161, 236)),
)


class SeasonalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs = registry()
        cls.pairs = evaluate(cls.inputs, SERIES, ORIGINS, START, AS_OF)
        cls.first = tuple(row.reference for row in cls.pairs[:28])

    def group(self, lead):
        return tuple(row for row in self.pairs if row.reference.lead == lead)

    def test_known_references_for_every_pair(self):
        self.assertEqual(len(self.pairs), 140)
        for i, row in enumerate(self.pairs):
            pos, offset = divmod(i, 28)
            ref = row.reference
            self.assertEqual(row.origin, day(140 + 7 * pos))
            self.assertEqual(ref.day, day(141 + 7 * pos + offset))
            self.assertEqual(ref.lead, offset + 1)
            expected = EXPECTED[pos][offset % 7]
            if expected is None:
                self.assertIsNone(ref.comparator)
                self.assertEqual(ref.status, "no-eligible-weekday")
            else:
                source, value = expected
                self.assertEqual(ref.source_day, day(source))
                self.assertEqual(ref.comparator.value, Decimal(value))
                self.assertEqual(ref.comparator.kind, ComparatorKind.SEASONAL_NAIVE)
                self.assertEqual(ref.comparator.vintage.received_at, ORIGINS[pos].cutoff)

    def test_overlap_and_denominators(self):
        self.assertEqual({p.reference.day for p in self.pairs}, {day(i) for i in range(141, 197)})
        stats = summarise(self.pairs)
        self.assertEqual((stats["expected"], stats["eligible"], stats["matched"]), (140, 128, 118))
        self.assertEqual(stats["coverage"], "59/70")
        self.assertEqual(stats["matched_among_eligible"], "59/64")
        self.assertEqual([len(self.group(n)) for n in range(1, 29)], [5] * 28)

    def test_independent_calendar_and_errors_by_lead(self):
        # Eight final weeks, expressed independently of the fixture generator.
        weeks = (
            (210, None, None, 0, 214, 215, 216),
            (220, 221, None, 0, 224, 225, 226),
            (230, 231, None, 0, 234, 235, 236),
            (240, 241, None, 0, 244, 245, 246),
            (250, 251, 252, 0, 254, 255, 256),
            (260, 261, 262, 0, 264, 265, 266),
            (270, 271, 272, 0, 274, 275, 276),
            (280, 281, 282, 0, 284, 285, None),
        )
        for lead in range(1, 29):
            offset, dow = divmod(lead - 1, 7)
            values = [week[dow] for week in weeks[offset:offset + 5]]
            forecasts = [row[dow] for row in EXPECTED]
            group = self.group(lead)
            self.assertEqual([p.actual for p in group], values)
            observed = [v for v in values if v is not None]
            matched = [(ref[1], v) for ref, v in zip(forecasts, values, strict=True)
                       if ref is not None and v is not None]
            errors = [f - a for f, a in matched]
            units = sum(a for _, a in matched)
            stats = summarise(group)
            self.assertEqual(stats["eligible"], len(observed))
            self.assertEqual(stats["matched"], len(matched))
            self.assertEqual(stats["coverage"], str(Fraction(len(matched), 5)))
            mae = Fraction(sum(map(abs, errors)), len(errors)) if errors else None
            self.assertEqual(stats["mae"], str(mae) if mae is not None else None)
            self.assertEqual(stats["signed_units"], str(sum(errors)) if errors else None)
            self.assertEqual(stats["bias"], str(Fraction(sum(errors), units)) if units else None)

    def test_total_error_and_non_cancellation(self):
        stats = summarise(self.pairs)
        self.assertEqual(stats["signed_units"], "-2714")
        self.assertEqual(Fraction(stats["mae"]), Fraction(2786, 118))
        self.assertEqual(Fraction(stats["bias"]), Fraction(-2714, 24323))

    def test_earlier_week_and_missing_actual(self):
        self.assertEqual(self.first[0].skipped, ((day(134), "missing"),))
        self.assertEqual(self.first[0].status, "fallback")
        self.assertIsNone(self.pairs[1].actual)
        self.assertEqual(self.pairs[1].actual_state, ActualState.MISSING)
        self.assertEqual(self.pairs[-1].actual_state, ActualState.MISSING)

    def test_no_match_is_not_zero_error(self):
        stats = summarise(self.group(3))
        self.assertEqual((stats["eligible"], stats["matched"]), (1, 0))
        self.assertEqual(stats["status"], "no-match")
        for field in ("mae", "bias", "signed_units"):
            self.assertIsNone(stats[field])
        self.assertIsNone(summarise((self.pairs[1],))["matched_among_eligible"])

    def test_stock_constraint_is_labelled_without_uplift(self):
        self.assertIs(self.first[4].constrained, True)
        self.assertIs(self.pairs[4].actual_constrained, True)
        self.assertEqual(self.pairs[4].actual, Decimal(214))
        self.assertIsNone(self.first[0].constrained)

    def test_known_zero_and_zero_total(self):
        self.assertEqual(self.pairs[31].reference.comparator.value, Decimal(0))
        stats = summarise(self.group(4))
        self.assertEqual(stats["matched"], 5)
        self.assertEqual(stats["mae"], "9/5")
        self.assertEqual(stats["signed_units"], "9")
        self.assertEqual(stats["status"], "zero-total")
        self.assertIsNone(stats["bias"])

    def test_lead_one_known_error_and_bias(self):
        with localcontext() as ctx:
            ctx.prec = 2
            stats = summarise(self.group(1))
        self.assertEqual(stats["mae"], "12")
        self.assertEqual(stats["signed_units"], "-60")
        self.assertEqual(stats["bias"], "-6/115")

    def test_late_receipt_boundary(self):
        cut = at(140, 6)
        exact = forecast(registry(receipt=cut), SERIES, ORIGINS[0], START)
        late = forecast(registry(receipt=cut + timedelta(microseconds=1)),
                        SERIES, ORIGINS[0], START)
        self.assertEqual(exact[1].source_day, day(135))
        self.assertEqual(late, self.first)
        self.assertEqual(self.pairs[29].reference.source_day, day(135))

    def test_future_unfinished_and_late_values_cannot_leak(self):
        changed = registry(overrides={135: 900, 140: 901, 141: 902, 145: 903, 195: 904})
        self.assertEqual(forecast(changed, SERIES, ORIGINS[0], START), self.first)
        next_issue = forecast(changed, SERIES, ORIGINS[1], START)
        self.assertEqual(next_issue[0].comparator.value, Decimal(902))
        self.assertEqual(next_issue[1].comparator.value, Decimal(900))
        self.assertEqual(next_issue[6].comparator.value, Decimal(901))

    def test_all_earlier_issues_ignore_later_outcomes(self):
        changed = registry(overrides={169: 812, 171: 813, 195: 814})
        for i, origin in enumerate(ORIGINS):
            frozen = tuple(p.reference for p in self.pairs[i * 28:(i + 1) * 28])
            self.assertEqual(forecast(changed, SERIES, origin, START), frozen)

    def test_origin_grid_cannot_shrink_or_shift(self):
        with self.assertRaisesRegex(Violation, "ORIGINS"):
            evaluate(self.inputs, SERIES, ORIGINS[:-1], START, AS_OF)
        with self.assertRaisesRegex(Violation, "ORIGIN_GRID"):
            evaluate(self.inputs, SERIES, ORIGINS[::-1], START, AS_OF)

    def test_real_source_rejected(self):
        origin = replace(ORIGINS[0], scope=replace(ORIGINS[0].scope, source="ds-08"))
        with self.assertRaisesRegex(Violation, "SCOPE_AUTHORITY"):
            forecast(self.inputs, SERIES, origin, START)

    def test_unit_mismatch_rejected(self):
        other = replace(SERIES, measurement=replace(SERIES.measurement, unit="kg"))
        with self.assertRaisesRegex(Violation, "UNIT_MISMATCH"):
            forecast(self.inputs, other, ORIGINS[0], START)

    def test_early_scoring_rejected(self):
        with self.assertRaisesRegex(Violation, "AS_OF"):
            evaluate(self.inputs, SERIES, ORIGINS, START, at(140, 7))


if __name__ == "__main__":
    unittest.main()
