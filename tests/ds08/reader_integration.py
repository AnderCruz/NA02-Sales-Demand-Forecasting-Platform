"""Run synthetic Parquet and configuration checks in the isolated reader."""

import argparse
import errno
import resource
import socket
from datetime import date, timedelta
from pathlib import Path

from na02.ds08.reader import (
    MaterialisationBudget,
    _connection,
    _prefix_groups,
    _query_deadline,
)
from na02.ds08.reader_isolation import restrict_reader_process
from na02.ds08.staging import FIELD_TYPES, CalendarSplit, freeze_prefix


def refused(connection, statement, parameters, error):
    import duckdb

    try:
        connection.execute(statement, parameters)
    except duckdb.Error as exc:
        assert error in str(exc).lower(), str(exc)
    else:
        raise AssertionError("Reader allowed a prohibited operation")


def filter_count():
    line = next(line for line in Path("/proc/self/status").read_text().splitlines()
                if line.startswith("Seccomp_filters:"))
    return int(line.split()[1])


def main(root):
    before = filter_count()
    restrict_reader_process()
    assert filter_count() == before + 1
    try:
        socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    except PermissionError as exc:
        assert exc.errno == errno.EPERM
    else:
        raise AssertionError("Kernel network guard did not deny sockets")
    soft, hard = resource.getrlimit(resource.RLIMIT_AS)
    assert soft == hard and soft <= 6 * 1024**3
    import duckdb

    root.mkdir(mode=0o700)
    path = root / "approved-synthetic.parquet"
    forbidden = root / "unapproved-synthetic.parquet"
    invalid = root / "invalid-synthetic.parquet"
    spill = root / "spill"
    spill.mkdir(mode=0o700)
    fixture = []
    for name, dtype in FIELD_TYPES.items():
        value = {
            "BIGINT": "1", "VARCHAR": "day", "DOUBLE": "NULL",
            "DOUBLE[]": "[1.25, NULL, 0.0]", "INTEGER": "0", "INTEGER[]": "[1, NULL, 0]",
        }[dtype]
        if name == "product_id":
            value = "sku"
        fixture.append(f"{value}::{dtype} AS {name}")
    columns = ", ".join(fixture)
    with duckdb.connect(":memory:") as writer:
        writer.execute(
            f"COPY (SELECT {columns} FROM (VALUES ('2020-01-01', 1),"
            "('2020-01-01', 2), ('2020-01-01', 2), ('2020-05-20', 99)) AS input(day, sku)) "
            "TO ? (FORMAT PARQUET)", [str(path)]
        )
        writer.execute("COPY (SELECT 1 AS wrong) TO ? (FORMAT PARQUET)", [str(invalid)])
    forbidden.write_bytes(path.read_bytes())
    alias = root / "unapproved-alias.parquet"
    alias.symlink_to(forbidden.resolve())
    with _connection(path, spill) as session:
        query = "SELECT hours_sale, hours_stock_status, sale_amount FROM read_parquet(?) LIMIT 1"
        assert session.execute(query, [str(path)]).fetchone() == ([1.25, None, 0], [1, None, 0], None)
        refused(session, "SELECT * FROM read_parquet(?)", [str(forbidden)], "permission")
        refused(session, "SELECT * FROM read_parquet(?)", [str(alias)], "permission")
        refused(session, "SELECT * FROM read_parquet(?)",
                [str(spill / ".." / forbidden.name)], "permission")
        refused(session, "SELECT * FROM read_parquet(?)",
                ["https://127.0.0.1:9/outside.parquet"], "permission")
        refused(session, "INSTALL httpfs", [], "permission")
        refused(session, "SET enable_external_access = true", [], "locked")
        refused(session, "SET max_temp_directory_size = '2 GiB'", [], "locked")
        settings = dict(session.execute(
            "SELECT name, value FROM duckdb_settings() WHERE name IN "
            "('threads', 'memory_limit', 'max_temp_directory_size', 'enable_external_access', "
            "'autoinstall_known_extensions', 'autoload_known_extensions', 'lock_configuration')"
        ).fetchall())
        assert settings["threads"] == "1" and settings["memory_limit"] == "2.0 GiB"
        assert settings["max_temp_directory_size"] == "1.0 GiB"
        assert settings["enable_external_access"] == "false"
        with _query_deadline(session, 1):
            refused(session, "SELECT sum(sin(range)) FROM range(10000000000)", [], "interrupt")

    with (
        _connection(path, spill, memory="16 MiB", spill_limit="1 B") as bounded,
        _query_deadline(bounded, 10),
    ):
        refused(bounded, "SELECT repeat(md5(range::VARCHAR), 32) AS k "
                "FROM range(100000) ORDER BY k", [], "out of memory")
    calendar = CalendarSplit(date(2020, 1, 1))
    ledger = MaterialisationBudget()
    ledger.tighten(44)
    keys = _prefix_groups(path, spill, calendar, ledger)
    assert [key.series[-1] for key in keys] == [1, 2]
    assert [key.copies for key in keys] == [1, 2]
    assert all(key.date_label <= calendar.prefix_end for key in keys)
    cohort = freeze_prefix(keys, calendar, {key.series for key in keys})
    assert cohort.members == ((1, 1, 1),) and cohort.excluded_duplicate_or_conflicting == 1
    try:
        _prefix_groups(path, spill, calendar, ledger)
    except ValueError as exc:
        assert str(exc) == "materialisation-cap"
    else:
        raise AssertionError("Cumulative row budget was not enforced")
    try:
        _prefix_groups(invalid, spill, calendar, MaterialisationBudget())
    except ValueError as exc:
        assert str(exc) == "source-schema-drift"
    else:
        raise AssertionError("Invalid Parquet schema was accepted")

    assert calendar.final_end == calendar.start + timedelta(days=251)
    assert not list(spill.iterdir())
    print("PASS exact offline reader import; nested/list/null; wrong schema denied.")
    print("PASS outside file, alias, traversal, external URL, extension install and setting changes denied.")
    print("PASS engine deadline interrupted; 2 GiB memory and 1 GiB spill settings; one thread.")
    print("PASS prefix only, duplicate group retained, future key withheld and persistent row cap denied rerun.")
    print("PASS kernel IPv4 socket denial, 6 GiB address-space limit and deliberately insufficient spill rejected.")
    print("Scope: synthetic fixtures only; no real scans or label access.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    main(parser.parse_args().work)
