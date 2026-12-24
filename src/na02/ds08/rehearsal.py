"""Pre-registered synthetic structural replay. No supplier input or label interface."""

import hashlib
import itertools
import json
from dataclasses import asdict
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path

from .staging import CalendarSplit, PrefixSummary, freeze_prefix

CALENDAR = CalendarSplit(date(2020, 1, 1))
DAY = timedelta(days=1)
ORIGINS = tuple(CALENDAR.prefix_end + offset * DAY for offset in (0, 7, 14, 21, 28))
POLICY = "synthetic-v1/full-prefix/scoped-comparable-timely/UTC/18-19-20-21/weekly/28"


def _encode(value) -> bytes:
    return json.dumps(
        value, sort_keys=True, allow_nan=False, separators=(",", ":")
    ).encode()


def _freeze(reverse: bool):
    rows = []
    for i in range(15):
        days = 139 if i == 13 else 140
        rows.append(
            PrefixSummary(
                CALENDAR.start,
                CALENDAR.start + (days - 1) * DAY,
                (1, i % 3, i),
                (1, 2, 3, i % 2),
                days,
                days + (i == 12),
                False,
            )
        )
    if reverse:
        rows.reverse()
    # Scope, comparable units and timely structural evidence are fixture assumptions.
    permitted = {r.series for r in rows if r.days == 140 and r.series[-1] != 14}
    source = hashlib.sha256(
        _encode([POLICY, sorted(map(str, rows)), sorted(permitted)])
    ).hexdigest()
    return freeze_prefix(rows, CALENDAR, permitted, source_sha256=source)


def _receipt(cohort) -> dict:
    size = len(cohort.members)
    return {
        "policy": POLICY,
        "eligibility": asdict(cohort.receipt),
        "boundaries": [
            str(d)
            for d in (
                CALENDAR.start,
                CALENDAR.prefix_end,
                CALENDAR.validation_end,
                CALENDAR.final_end,
            )
        ],
        "origins": list(map(str, ORIGINS)),
        "prefix_cells": size * 140,
        "validation_cells": size * 56,
        "scheduled_occurrences": size * 5 * 28,
        "unused_cells": size * 56,
        "excluded": {"duplicate": 1, "incomplete": 1, "unmapped": 1},
    }


def register(path: Path) -> None:
    """Publish the pre-validation receipt once, separately from support evidence."""
    with path.open("xb") as stream:
        stream.write(_encode(_receipt(_freeze(False))) + b"\n")


def _clock(origin: date, hour: int) -> datetime:
    return datetime.combine(origin, time(hour), tzinfo=UTC)


def available(
    kind: str,
    event: date,
    issued: datetime | None,
    arrived: datetime | None,
    origin: date,
) -> bool:
    """Only synthetic historical vintages are eligible at the declared cut-off."""
    return (
        origin in ORIGINS
        and kind in {"weather", "promotion", "hourly"}
        and CALENDAR.start <= event < origin
        and all(
            type(t) is datetime and t.utcoffset() is not None for t in (issued, arrived)
        )
        and _clock(event, 0) <= issued <= arrived <= _clock(origin, 18)
    )


def check_marker(day: date) -> None:
    if not CALENDAR.prefix_end < day <= CALENDAR.validation_end:
        raise ValueError("outside-validation")


def exposed_periods(intervals):
    """Exclude every disclosed interval, regardless of the operator's intent."""
    excluded = []
    for start, end in intervals:
        if start is None or end is None or end < start:
            return ((str(CALENDAR.start), str(CALENDAR.final_end)),)
        excluded.append((str(start), str(end)))
    return tuple(excluded)


def overlaps_exposure(start: date, end: date, intervals) -> bool:
    """Veto any future comparison window intersecting an exposed interval."""
    return any(
        date.fromisoformat(first) <= end and date.fromisoformat(last) >= start
        for first, last in exposed_periods(intervals)
    )


def _schedule() -> list[dict]:
    slots = []
    for origin in ORIGINS:
        cutoff, publication, visible, deadline = (
            _clock(origin, h) for h in (18, 19, 20, 21)
        )
        first, last = origin + DAY, origin + 28 * DAY
        check_marker(first)
        check_marker(last)
        if not cutoff < publication <= visible <= deadline:
            raise ValueError("issue-clock")
        for kind in ("weather", "promotion", "hourly"):
            if (
                not available(kind, origin - DAY, cutoff, cutoff, origin)
                or available(kind, first, cutoff, cutoff, origin)
                or available(kind, origin - DAY, cutoff, publication, origin)
            ):
                raise ValueError("availability")
        slots.append(
            {
                "origin": str(origin),
                "cutoff": cutoff.isoformat(),
                "publication": publication.isoformat(),
                "visibility": visible.isoformat(),
                "deadline": deadline.isoformat(),
                "first": str(first),
                "last": str(last),
            }
        )
    return slots


def replay(path: Path) -> dict:
    """Verify the whole registration before considering either support scenario."""
    cohort = _freeze(True)
    expected = _receipt(cohort)
    raw = path.read_bytes()
    if raw != _encode(expected) + b"\n":
        raise ValueError("registration-drift")
    slots = _schedule()
    offsets = [(b - a).days for a, b in itertools.pairwise(ORIGINS)]
    union = 28 + sum(offsets)
    if (
        offsets != [7] * 4
        or union != 56
        or ORIGINS[0] != CALENDAR.prefix_end
        or ORIGINS[-1] + 28 * DAY != CALENDAR.validation_end
    ):
        raise ValueError("validation-coverage")
    members = frozenset(cohort.members)
    changed = (members - {cohort.members[0]}) | {(1, 1, 999)}
    coverage = []
    for support in (members, changed):
        present = len(members & support) * union
        denominator = expected["validation_cells"]
        coverage.append(
            {
                "expected": denominator,
                "supported": present,
                "missing": denominator - present,
                "later_entrants_ignored": len(support - members),
                "membership_sha256": cohort.fingerprint,
            }
        )
    denied = []
    for day in (CALENDAR.validation_end + DAY, CALENDAR.final_end):
        try:
            check_marker(day)
        except ValueError:
            denied.append(str(day))
        else:
            raise ValueError("unused-marker-accepted")
    return {
        "receipt_sha256": hashlib.sha256(raw).hexdigest(),
        "validation": slots,
        "distinct_dates": union,
        "repeated_occurrences": 28 * len(slots) - union,
        "adjacent_overlaps": [28 - n for n in offsets],
        "support": coverage,
        "operator": "single-development-principal",
        "blinded": False,
        "exposure_log": ["synthetic prefix summaries", "validation support indicators"],
        "denied_markers": denied,
        "final_labels_read": 0,
        "excluded": exposed_periods(()),
        "availability_checks_per_kind": len(slots) * 3,
    }


if __name__ == "__main__":
    import sys

    action, destination = sys.argv[1:]
    if action == "register":
        register(Path(destination))
    elif action == "replay":
        print(json.dumps(replay(Path(destination)), sort_keys=True))
    else:
        raise SystemExit("unknown action")
