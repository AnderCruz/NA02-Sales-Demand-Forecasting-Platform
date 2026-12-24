"""Offline exercise. Only generated observations. No external input path."""

import hashlib
import resource
import sys
from datetime import timedelta
from fractions import Fraction
from pathlib import Path
from time import perf_counter

from book import BASE, START, invented, scan
from controls import Simulation, check, serial, sha

CUTS = (140, 147, 154, 161, 168)
PRODUCTS = 500


def fixture():
    for day in range(1, 197):
        serial_day = (START + timedelta(days=day - 1) - BASE).days
        for product in range(PRODUCTS):
            yield (
                "000014",
                f"{product:05}",
                "Mock item",
                day + 1 + product % 13,
                serial_day,
                2,
                "NEVER_EXPORT",
                "Fiction",
            )
    for number, code, units in (
        ("C001", "00000", 7),
        ("00002", "00001", -2),
        ("001", "LATE", 1000),
    ):
        yield number, code, "Mock item", units, 40546 + 195, 1, None, None


def summaries(panel):
    # Keys exist only when a day is verified. No default zero for an absent day.
    groups = [
        {
            "expected": 0,
            "missing": 0,
            "no_reference": 0,
            "matched": 0,
            "absolute": 0,
            "signed": 0,
            "actual": 0,
        }
        for _ in range(28)
    ]
    audit = hashlib.sha256()
    for code, history in panel.items():
        for origin in CUTS:
            for lead, part in enumerate(groups, start=1):
                target = origin + lead
                reference = target - 7 * ((lead + 6) // 7)
                while reference > 0 and reference not in history:
                    reference -= 7
                pred = history.get(reference) if reference > 0 else None
                actual = history.get(target)
                audit.update(
                    serial(
                        [
                            code,
                            origin,
                            lead,
                            reference if pred is not None else None,
                            pred,
                            actual,
                        ]
                    )
                    + b"\n"
                )
                part["expected"] += 1
                if actual is None:
                    part["missing"] += 1
                elif pred is None:
                    part["no_reference"] += 1
                else:
                    part["matched"] += 1
                    part["absolute"] += abs(pred - actual)
                    part["signed"] += pred - actual
                    part["actual"] += actual
    for lead, part in enumerate(groups, start=1):
        matched, total = part["matched"], part["actual"]
        part["lead"] = lead
        part["mae"] = str(Fraction(part["absolute"], matched)) if matched else None
        part["bias"] = str(Fraction(part["signed"], total)) if total else None
        check(
            matched + part["missing"] + part["no_reference"] == part["expected"],
            "counts",
        )
    return groups, audit.hexdigest()


def oracle(groups):
    # Independently derive totals from the arithmetic progression of the invented quantities.
    check(len(groups) == 28, "lead count")
    for h, g in enumerate(groups, start=1):
        error = (7, 14, 21, 28)[(h - 1) // 7]
        base_sum = 38 * sum(range(1, 14)) + sum(range(1, 7))
        actual = 5 * base_sum + 500 * (770 + 5 * h)
        check(
            g
            == {
                "expected": 2500,
                "matched": 2500,
                "missing": 0,
                "no_reference": 0,
                "actual": actual,
                "signed": -2500 * error,
                "absolute": 2500 * error,
                "lead": h,
                "mae": str(error),
                "bias": str(Fraction(-2500 * error, actual)),
            },
            "independent lead totals",
        )


def exercise(folder, run):
    started = perf_counter()
    check(run in ("first", "replay"), "run")
    ledger = Simulation(folder)

    # Synthetic only. Precharge a bounded cohort, one daily map, 28 accumulators
    # and one run-level diagnostic. Journal and transport metadata are separate.
    def debit(tag, n):
        ledger.transact(run + "." + tag, "mock-U", "use", n)

    debit("diagnostic", 1)
    blob = invented(fixture())
    debit("cohort", PRODUCTS)
    panel = {}
    n1 = n2 = 0
    for day, code, quantity, flag in scan(blob):
        n1 += 1
        if 1 <= day <= 140 and flag == "sale" and code not in panel:
            check(len(panel) < PRODUCTS, "fixture population overflow")
            panel[code] = {}
    check(len(panel) == PRODUCTS and "LATE" not in panel, "discovery")
    debit("daily", 196 * PRODUCTS)
    exclusions = {"cancel": 0, "adjustment": 0, "outside": 0}
    for day, code, quantity, flag in scan(blob):
        n2 += 1
        if flag != "sale":
            exclusions[flag] += 1
        elif code not in panel or not 1 <= day <= 196:
            exclusions["outside"] += 1
        else:
            by_day = panel[code]
            by_day[day] = by_day.get(day, 0) + quantity
    cells = sum(map(len, panel.values()))
    check(n1 == n2 == 98003 and cells == 98000, "scan totals")
    check(exclusions == {"cancel": 1, "adjustment": 1, "outside": 1}, "exclusions")
    debit("leads", 28)
    groups, digest = summaries(panel)
    oracle(groups)
    result = serial(
        {
            "invented_only": True,
            "scan_visits": n1 + n2,
            "xlsx_sha256": sha(blob),
            "xlsx_bytes": len(blob),
            "series": len(panel),
            "daily_cells": cells,
            "observed_pairs": sum(g["matched"] for g in groups),
            "exclusions": exclusions,
            "charged": 98529,
            "audit_sha256": digest,
            "leads": groups,
        }
    )
    check(b"NEVER_EXPORT" not in result and b'"000014"' not in result, "projection")
    with (folder / (run + ".json")).open("xb") as stream:
        stream.write(result)
    print(
        serial(
            {
                "run": run,
                "seconds": round(perf_counter() - started, 3),
                "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "sha256": sha(result),
                "output_bytes": len(result),
                "xlsx_bytes": len(blob),
                "journal_bytes": ledger.file.stat().st_size,
            }
        ).decode()
    )


if __name__ == "__main__":
    exercise(Path.cwd(), sys.argv[1])
