"""Independent examples, failure cases and boundary checks, using invented inputs only."""

import os
import socket
import subprocess
import sys
import unittest
from pathlib import Path
from zipfile import BadZipFile

from book import invented, scan
from controls import Simulation
from pilot import summaries

LINE = ("0007", "00015", "Mock item", 4, 40546.5, 12.25, "PRIVATE", "Mockland")
ROOT = Path(__file__).resolve().parent


def process(program, cwd):
    return subprocess.Popen(
        [
            sys.executable,
            "-I",
            "-B",
            "-S",
            "-c",
            "import sys;sys.path.insert(0,sys.argv[1]);from controls import Simulation;"
            "s=Simulation('.');" + program,
            str(ROOT),
        ],
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


class Accounting(unittest.TestCase):
    def setUp(self):
        self.directory = Path("mock-tests") / self._testMethodName
        self.directory.mkdir(mode=0o700)
        self.sim = Simulation(self.directory, create=True)
        self.post = self.sim.transact

    def test_exhaust_and_exceed(self):
        self.post("first", "mock-A", "direct", 499999)
        self.post("last", "mock-B", "direct", 1)
        with self.assertRaisesRegex(ValueError, "global limit"):
            self.post("extra", "mock-A", "direct", 1)
        self.assertEqual(self.post()["mock-B"], (1, 0))

    def test_cross_source(self):
        self.post("opening", "mock-A", "direct", 37228)
        self.post("pool", "mock-U", "earmark", 360000)
        self.post("take", "mock-U", "use", 197058)
        self.post("second", "mock-B", "direct", 102772)
        with self.assertRaisesRegex(ValueError, "global limit"):
            self.post("again", "mock-B", "direct", 1)
        self.assertEqual(self.post()["mock-U"], (197058, 162942))

    def test_source_limit_survives_spend(self):
        self.post("grant", "mock-U", "earmark", 360000)
        self.post("used", "mock-U", "use", 360000)
        with self.assertRaisesRegex(ValueError, "source limit"):
            self.post("again", "mock-U", "earmark", 1)
        self.assertEqual(self.post()["mock-U"], (360000, 0))

    def test_invalid_digest(self):
        with self.sim.file.open("ab") as stream:
            stream.write(b'[[["untrusted"]],"broken"]\n')
        with self.assertRaisesRegex(ValueError, "invalid record"):
            self.post("check", "mock-A", "direct", 1)

    def test_no_cross_use(self):
        self.post("pool", "mock-U", "earmark", 10)
        for acc, n in [("mock-B", 1), ("mock-U", 11)]:
            with self.assertRaisesRegex(ValueError, "earmark exhausted"):
                self.post("take", acc, "use", n)
        with self.assertRaisesRegex(ValueError, "sub-limit"):
            self.post("direct", "mock-U", "direct", 1)
        self.assertEqual(self.post()["mock-U"], (0, 10))

    def test_restart_duplicate(self):
        self.post("single", "mock-A", "direct", 1)
        restart = Simulation(self.directory)
        for acc in ["mock-A", "mock-B"]:
            with self.assertRaisesRegex(ValueError, "duplicate"):
                restart.transact("single", acc, "direct", 1)
        self.assertEqual(restart.transact()["mock-A"], (1, 0))

    def test_compete_for_last_row(self):
        self.post("pre", "mock-A", "direct", 499999)
        children = [
            process(f"s.transact('try-{i}','mock-{acc}','direct',1)", self.directory)
            for i, acc in enumerate("AB")
        ]
        errors = [p.communicate(timeout=15)[1] for p in children]
        self.assertEqual(sorted(p.returncode for p in children), [0, 1])
        self.assertIn(b"global limit", b"".join(errors))
        self.assertEqual(sum(x for x, _ in self.post().values()), 500000)

    def test_interruption_after_debit(self):
        child = process(
            "s.transact('lost','mock-A','direct',500000);import os;os._exit(19)",
            self.directory,
        )
        child.communicate(timeout=15)
        self.assertEqual(child.returncode, 19)
        with self.assertRaisesRegex(ValueError, "global limit"):
            self.post("next", "mock-B", "direct", 1)

    def test_torn_write(self):
        with self.sim.file.open("ab") as stream:
            stream.write(b"[")
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.post("new", "mock-A", "direct", 1)

    def test_no_reinitialisation(self):
        with self.assertRaises(FileExistsError):
            Simulation(self.directory, create=True)
        with self.assertRaises(FileNotFoundError):
            Simulation(self.directory / "missing").transact()

    def test_malformed(self):
        for value in (0, -2, 1.75, True):
            with self.assertRaises(ValueError):
                self.post("bad", "mock-A", "direct", value)
        with self.assertRaises(ValueError):
            self.post("bad", "fake", "direct", 1)
        self.assertEqual(sum(sum(p) for p in self.post().values()), 0)


class Reader(unittest.TestCase):
    def test_date_text_and_projection(self):
        self.assertEqual(list(scan(invented([LINE]))), [(1, "00015", 4, "sale")])

    def test_ignored_identifier(self):
        self.assertEqual(
            list(scan(invented([LINE]))),
            list(scan(invented([LINE[:6] + (None, None)]))),
        )

    def test_blank_and_repeat(self):
        rows = list(scan(invented([LINE, (None,) * 8, LINE])))
        self.assertEqual([r[2] for r in rows], [4, 4])

    def test_cancel_adjustments(self):
        cases = [("c03", 3, 1), ("C99", -3, 2), ("01", -1, 15), ("02", 1, 0)]
        rows = list(
            scan(
                invented(
                    [
                        (doc, *LINE[1:3], qty, 40547, price, None, None)
                        for doc, qty, price in cases
                    ]
                )
            )
        )
        self.assertEqual(
            [r[-1] for r in rows], ["cancel", "cancel", "adjustment", "adjustment"]
        )

    def test_required_fields_and_types(self):
        for column, val in [
            (0, 4),
            (1, 23),
            (2, None),
            (3, 1.5),
            (4, 60),
            (4, None),
            (5, None),
        ]:
            variant = list(LINE)
            variant[column] = val
            with self.assertRaises(ValueError):
                list(scan(invented([variant])))

    def test_formula(self):
        with self.assertRaises(ValueError):
            list(
                scan(
                    invented(
                        [LINE],
                        change=lambda raw: raw.replace(
                            b"<v>4</v>", b"<f>2+2</f><v>4</v>"
                        ),
                    )
                )
            )

    def test_date_mode(self):
        with self.assertRaises(ValueError):
            list(
                scan(
                    invented(
                        [LINE], extra={"xl/workbook.xml": '<workbook date1904="1"/>'}
                    )
                )
            )

    def test_extra_parts_and_relationships(self):
        for path in (
            "xl/vbaProject.bin",
            "xl/externalLinks/link.xml",
            "../other.xml",
            "xl/_rels/workbook.xml.rels",
        ):
            with self.assertRaises(ValueError):
                list(scan(invented([LINE], extra={path: "<unknown/>"})))

    def test_oversize(self):
        with self.assertRaisesRegex(ValueError, "expanded bound"):
            list(scan(invented([LINE]), limit=512))

    def test_incomplete(self):
        with self.assertRaises(BadZipFile):
            list(scan(invented([LINE])[:-24]))

    def test_unsupported_declaration(self):
        with self.assertRaisesRegex(ValueError, "declaration"):
            list(scan(invented([LINE], prefix=b"<!DOCTYPE worksheet>")))

    def test_offline(self):
        with self.assertRaises(PermissionError):
            socket.socket()


class Forecast(unittest.TestCase):
    def test_no_reference(self):
        g = summaries({"s": {141: 2}})[0][0]
        self.assertEqual((g["no_reference"], g["missing"], g["matched"]), (1, 4, 0))
        self.assertIsNone(g["mae"])
        self.assertIsNone(g["bias"])

    def test_zero_total_and_missing_reference_day(self):
        g = summaries({"s": {127: 9, 141: 0}})[0][0]
        self.assertEqual((g["signed"], g["mae"], g["missing"]), (9, "9", 4))
        self.assertIsNone(g["bias"])

    def test_cutoff_excludes_intervening_week(self):
        g = summaries({"s": {134: 6, 141: 20, 148: 5}})[0][7]
        self.assertEqual(
            (g["matched"], g["signed"], g["actual"], g["bias"]), (1, 1, 5, "1/5")
        )

    def test_empty_schedule(self):
        groups = summaries({"s": {}})[0]
        self.assertEqual(sum(g["missing"] for g in groups), 140)
        self.assertTrue(all(g["expected"] == 5 and g["matched"] == 0 for g in groups))


def run():
    os.umask(0o077)
    Path("mock-tests").mkdir(mode=0o700)
    unittest.main(module=__name__, verbosity=2)
