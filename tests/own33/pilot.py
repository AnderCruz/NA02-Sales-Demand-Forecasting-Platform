"""Offline exercise. Only generated observations. No external input path."""
import hashlib
import resource
import sys
from datetime import timedelta
from fractions import Fraction
from pathlib import Path
from time import perf_counter
from zipfile import ZIP_STORED

from book import BASE, START, invented, scan
from controls import Simulation, check, serial, sha

CUTS = (140, 147, 154, 161, 168)
PRODUCTS = 500


def fixture():
    for day in range(1, 197):
        serial_day = (START + timedelta(days=day - 1) - BASE).days
        for product in range(PRODUCTS):
            yield ("000014", f"{product:05}", "Mock item", day + 1 + product % 13,
                   serial_day, 2, "NEVER_EXPORT", "Fiction")
    for number, code, units in (("C001", "00000", 7), ("00002", "00001", -2),
                                ("001", "LATE", 1000)):
        yield number, code, "Mock item", units, 40546 + 195, 1, None, None


PREFIX = b"NA02/OWN33/discovery/v1\x00"
MAX_CANDIDATES = 1000
RUN_CHARGE = 2 * MAX_CANDIDATES + PRODUCTS + 196 * PRODUCTS + 28 + 1
EXPECTED = "b8e681ae506c613a5de26511ca272ea79a26035dc01c5ea052174fd69e0774d6"


def available(day, origin, receipt):
    # Synthetic receipt times are day indices at the issue instant.
    return 1 <= day < origin and day <= receipt <= origin


def discover(events):
    """Freeze by first issue. Two bounded discovery buffers are charged in advance."""
    candidates = set()
    for day, code, receipt, status in events:
        if status != "invoiced_units" or not available(day, CUTS[0], receipt):
            continue
        if code not in candidates:
            check(len(candidates) < MAX_CANDIDATES, "candidate budget")
            candidates.add(code)
    ranked = sorted(candidates, key=lambda s: (sha(PREFIX + s.encode("utf-8")), s))
    del candidates
    del ranked[PRODUCTS:]
    ranked.sort()
    return {code: {} for code in ranked}


def source_day(history, origin, target, arrivals):
    candidate = origin - ((origin - target) % 7 or 7)
    while candidate > 0:
        if candidate in history and available(candidate, origin, arrivals.get(candidate, candidate)):
            return candidate
        candidate -= 7
    return None


def summaries(panel, receipts=None):
    receipts = {} if receipts is None else receipts
    # Keys exist only when a day is verified. No default zero for an absent day.
    groups = [{"expected": 0, "missing": 0, "no_reference": 0, "matched": 0, "absolute": 0,
                   "signed": 0, "actual": 0} for _ in range(28)]
    audit = hashlib.sha256()
    for code, history in panel.items():
        for origin in CUTS:
            for lead, part in enumerate(groups, start=1):
                target = origin + lead
                reference = source_day(history, origin, target, receipts.get(code, {}))
                pred = history.get(reference) if reference is not None else None
                actual = history.get(target)
                audit.update(serial([code, origin, lead, reference if pred is not None else None,
                                     pred, actual]) + b"\n")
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
        check(matched + part["missing"] + part["no_reference"] == part["expected"], "counts")
    return groups, audit.hexdigest()


def oracle(groups):
    # Independently derive totals from the arithmetic progression of the invented quantities.
    check(len(groups) == 28, "lead count")
    for h, g in enumerate(groups, start=1):
        error = h + (7 - (h % 7))
        base_sum = 38 * sum(range(1, 14)) + sum(range(1, 7))
        actual = 5 * base_sum + 500 * (770 + 5 * h)
        check(g == {"expected": 2500, "matched": 2500, "missing": 0, "no_reference": 0,
                        "actual": actual, "signed": -2500 * error, "absolute": 2500 * error,
                        "lead": h, "mae": str(error), "bias": str(Fraction(-2500 * error, actual))},
              "independent lead totals")


def exercise(folder, run):
    started = perf_counter()
    check(run in ("first", "replay"), "run")
    ledger = Simulation(folder, folder.parent / "scale.witness")
    # Synthetic only. Precharge a bounded cohort, one daily map, 28 accumulators
    # and one run-level diagnostic. Journal and transport metadata are separate.
    def debit(tag, n):
        ledger.transact(run + "." + tag, "mock-U", "use", n)

    debit("diagnostic", 1)
    blob = invented(fixture(), compression=ZIP_STORED, sheet_name="Sheet1")
    check(22_600_000 < len(blob) < 48 * 1024 * 1024, "fixture bound")
    debit("discovery", MAX_CANDIDATES)
    debit("ranking", MAX_CANDIDATES)
    debit("cohort", PRODUCTS)
    n1 = n2 = 0

    def discovery_events():
        nonlocal n1
        for day, code, _, flag in scan(blob):
            n1 += 1
            yield day, code, day, flag

    panel = discover(discovery_events())
    check(len(panel) == PRODUCTS and "LATE" not in panel, "discovery")
    debit("daily", 196 * PRODUCTS)
    exclusions = {"cancel": 0, "adjustment": 0, "outside": 0}
    for day, code, quantity, flag in scan(blob):
        n2 += 1
        if flag != "invoiced_units":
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
    check(digest == EXPECTED, "strict independent reference")
    result = serial({"invented_only": True, "scan_visits": 2*(n1+n2), "validated": n1+n2,
                         "measure": "invoiced_units", "xlsx_sha256": sha(blob),
                         "xlsx_bytes": len(blob), "series": len(panel), "daily_cells": cells,
                         "observed_pairs": sum(g["matched"] for g in groups),
                         "exclusions": exclusions, "charged": RUN_CHARGE, "audit_sha256": digest, "leads": groups})
    check(b"NEVER_EXPORT" not in result and b'"000014"' not in result, "projection")
    with (folder / (run + ".json")).open("xb") as stream:
        stream.write(result)
    print(serial({"run": run, "seconds": round(perf_counter()-started, 3),
                      "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      "sha256": sha(result), "output_bytes": len(result), "xlsx_bytes": len(blob),
                      "witness_bytes": ledger.witness.stat().st_size,
                      "journal_bytes": ledger.file.stat().st_size}).decode())


if __name__ == "__main__":
    exercise(Path.cwd(), sys.argv[1])
