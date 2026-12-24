"""Generate synthetic inputs inside the isolated reader and check bounded outputs."""

import hashlib
import json
import sys
from datetime import date
from pathlib import Path

from na02.ds08.reader import MaterialisationBudget, select_synthetic_prefix
from na02.ds08.reader_isolation import restrict_reader_process
from na02.ds08.staging import FIELD_TYPES, CalendarSplit


def main(root: Path) -> None:
    restrict_reader_process()
    import duckdb

    root.mkdir(mode=0o700)
    spill = root / "spill"
    spill.mkdir(mode=0o700)
    path = root / "synthetic.parquet"
    expressions = {
        "dt": "(DATE '2020-01-01' + day_id::INTEGER)",
        "city_id": "1", "store_id": "sku % 12", "product_id": "sku",
        "management_group_id": "1", "first_category_id": "2",
        "second_category_id": "3",
        "third_category_id": "CASE WHEN sku=1 AND day_id=139 THEN 99 ELSE sku%5 END",
    }
    projection = ", ".join(
        f"{expressions.get(name, 'NULL')}::{dtype} AS {name}"
        for name, dtype in FIELD_TYPES.items()
    )
    # One duplicate, one changed hierarchy and one future-only sentinel.
    with duckdb.connect(":memory:", config={
        "threads": "1", "memory_limit": "2 GiB", "max_temp_directory_size": "1 GiB",
        "temp_directory": str(spill), "autoinstall_known_extensions": "false",
        "autoload_known_extensions": "false",
    }) as writer:
        writer.execute(
            f"COPY (SELECT {projection} FROM (SELECT i AS sku, j AS day_id "
            "FROM range(3600) a(i) CROSS JOIN range(140) b(j) "
            "UNION ALL SELECT 0, 0 UNION ALL SELECT 9999, 140)) TO ? (FORMAT PARQUET)",
            [str(path)],
        )
    with path.open("rb") as stream:
        source = hashlib.file_digest(stream, "sha256").hexdigest()
    calendar = CalendarSplit(date(2020, 1, 1))
    allowed = {(1, i % 12, i) for i in range(3600)}
    allowed.remove((1, 2, 2))
    opening = MaterialisationBudget().reserve(0)
    expected = None
    scanned = 0
    for _ in range(2):
        budget = MaterialisationBudget()
        cohort = select_synthetic_prefix(path, spill, calendar, budget, allowed, source, expected)
        scanned += budget.prefix_rows_scanned
        assert cohort.candidates == 3600 and cohort.prefix_keys == 504_000
        assert cohort.excluded_duplicate_or_conflicting == 2
        assert len(cohort.members) == 1000 and cohort.receipt.expected_cells == 252_000
        assert all(3 <= item[2] < 3600 for item in cohort.members)
        assert len({item[1] for item in cohort.members}) == 12
        expected = cohort.receipt
    assert scanned == 2 * 2 * 504_001
    assert not list(spill.iterdir())
    charged = budget.reserve(0)
    assert charged == opening + 2 * 4622 and charged <= 500_000
    try:
        MaterialisationBudget().reserve(500_001 - charged)
    except ValueError as exc:
        assert str(exc) == "materialisation-cap"
    else:
        raise AssertionError("Cumulative output ceiling failed")
    print(json.dumps({
        "synthetic_daily_groups": 504000, "series": cohort.candidates,
        "selected": len(cohort.members), "conflicts": 2, "runs": 2,
        "logical_prefix_rows_scanned": scanned, "opening": opening, "charged_cumulative": charged,
        "cap_excess_refused": True, "spill_files": 0, "receipt_replay": True,
    }))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
