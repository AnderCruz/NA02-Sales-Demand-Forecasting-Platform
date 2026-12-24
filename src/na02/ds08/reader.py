"""Fixed local Parquet queries for synthetic checks and later steward use."""

import hashlib
import importlib
import os
import stat
from contextlib import contextmanager
from pathlib import Path
from threading import Timer

from .acquisition import TransferRelease, _private, _require_release
from .allowance import MaterialisationBudget
from .staging import (
    CalendarSplit,
    EligibilityReceipt,
    FrozenCohort,
    PrefixSummary,
    _day,
    check_schema,
    freeze_prefix,
    verify_frozen,
)

# The three retained DuckDB 2.0.1 fixtures share one allowance, even across roots.
_FIXTURES = frozenset({
    "1d3562a9e717d8f404e6c505a588cb1a4cd8ee6a9bcaa50410576ba71027f761",
    "354e46dc81a12dbb81342067c422be14f9a9e33d46998ff39183b70476e75be2",
    "1d4facaf82143c338579154ee559486c622107f77b9cbac0f31944cd77ea624c",
})
PREFIX = """
    SELECT dt, city_id, store_id, product_id, management_group_id,
           first_category_id, second_category_id, third_category_id
    FROM read_parquet(?)
    WHERE dt >= ? AND dt <= ?
"""
KEY_GROUPS = f"""
    SELECT min(dt), max(dt), city_id, store_id, product_id,
           min(management_group_id), min(first_category_id),
           min(second_category_id), min(third_category_id),
           count(DISTINCT dt), count(*),
           count(DISTINCT (management_group_id, first_category_id,
                           second_category_id, third_category_id)) > 1,
           count(management_group_id) + count(first_category_id)
           + count(second_category_id) + count(third_category_id) <> 4 * count(*),
           bool_and(strftime(try_cast(dt AS DATE), '%Y-%m-%d') IS NOT DISTINCT FROM dt)
    FROM ({PREFIX})
    GROUP BY city_id, store_id, product_id
"""


@contextmanager
def _connection(path: Path, spill: Path, *, memory="2 GiB", spill_limit="1 GiB"):
    if path.is_symlink() or not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("unverified-reader-path")
    _private(spill)
    reader = importlib.import_module("duckdb")
    if reader.__version__ != "2.0.1":
        raise ValueError("reader-version")
    with reader.connect(":memory:", config={
        "threads": "1", "temp_directory": str(spill.resolve()), "memory_limit": memory,
        "max_temp_directory_size": spill_limit, "allow_persistent_secrets": "false",
        "autoinstall_known_extensions": "false", "autoload_known_extensions": "false",
    }) as conn:
        conn.execute("SET allowed_paths = ?", [[str(path.resolve())]])
        conn.execute("SET allowed_directories = ?", [[str(spill.resolve())]])
        conn.execute("SET enable_external_access = false")
        conn.execute("SET lock_configuration = true")
        yield conn


@contextmanager
def _query_deadline(connection, seconds):
    if type(seconds) is not int or not 1 <= seconds <= 90:
        raise ValueError("reader-deadline")
    timer = Timer(seconds, connection.interrupt)
    timer.start()
    try:
        yield
    finally:
        timer.cancel()
        timer.join()


def _prefix_groups(path, spill, calendar: CalendarSplit, budget, *, seconds=30, expected_digest=None):
    """Return only bounded prefix key groups and copy counts to the steward."""
    if type(budget) is not MaterialisationBudget:
        raise ValueError("materialisation-budget")
    budget.reserve(0)
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    if digest not in _FIXTURES or (expected_digest is not None and digest != expected_digest):
        raise ValueError("synthetic-input-digest")
    with _connection(path, spill) as conn, _query_deadline(conn, seconds):
        params = [str(path.resolve()), calendar.start.isoformat(), calendar.prefix_end.isoformat()]
        budget.reserve(19)
        description = conn.execute("DESCRIBE SELECT * FROM read_parquet(?)",
                                   [str(path.resolve())]).fetchmany(19)
        columns = {row[0]: row[1] for row in description}
        check_schema(columns)
        # An extra descriptor is a schema rejection. Reserve before materialisation.
        budget.reserve(1)
        if conn.fetchone() is not None:
            raise ValueError("source-schema-drift")
        budget.reserve(1)
        total, scanned = conn.execute(
            f"SELECT count(*), coalesce(sum(n), 0) FROM (SELECT count(*) n FROM ({PREFIX}) "
            "GROUP BY city_id, store_id, product_id)", params
        ).fetchone()
        budget.prefix_rows_scanned += scanned
        budget.reserve(total)
        conn.execute(f"{KEY_GROUPS} ORDER BY ALL", params)
        groups = []
        for _ in range(total):
            row = conn.fetchone()
            if row is None or row[12] or not row[13]:
                raise ValueError("invalid-prefix-group")
            groups.append(PrefixSummary(
                _day(row[0]), _day(row[1]), tuple(row[2:5]), tuple(row[5:9]),
                row[9], row[10], row[11],
            ))
        if sum(group.copies for group in groups) != scanned:
            raise ValueError("prefix-row-count")
        budget.prefix_rows_scanned += scanned
    return tuple(groups)


def verified_prefix_groups(sealed, spill, calendar, release: TransferRelease):
    """Block all live reader I/O under OWN-17, including otherwise valid requests."""
    _require_release(release, "read")


def select_synthetic_prefix(path: Path, spill: Path, calendar: CalendarSplit,
                            budget: MaterialisationBudget, allowed, source_sha256: str,
                            expected: EligibilityReceipt | None = None) -> FrozenCohort:
    """Reserve series, membership and receipt outputs against one persistent budget."""
    groups = _prefix_groups(path, spill, calendar, budget, expected_digest=source_sha256)
    budget.reserve(min(1000, len(groups)) + 1)
    if expected is None:
        return freeze_prefix(groups, calendar, allowed, source_sha256=source_sha256)
    return verify_frozen(expected, groups, calendar, allowed, source_sha256=source_sha256)
