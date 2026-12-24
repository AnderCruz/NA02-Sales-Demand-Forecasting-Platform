"""Counter-only controller fixtures and decoded synthetic origin checks."""

import os
import subprocess
import sys
from dataclasses import replace

import pytest

from na02.ds08 import acquisition, allowance, reader, staging
from na02.ds08.allowance import MaterialisationBudget


@pytest.fixture
def counter(tmp_path, monkeypatch, request):
    # Separate, named counter experiments never read a Parquet input.
    root = tmp_path / "counter"
    monkeypatch.setattr(allowance, "_CONTROL", root)
    monkeypatch.setattr(allowance, "_OPENING", 0)
    monkeypatch.setattr(allowance, "_SCOPE", request.node.name)
    allowance._provision()
    return root


def test_boundary_survives_new_root_and_fresh_interpreter(
    counter, tmp_path, monkeypatch
):
    first = tmp_path / "one"
    second = tmp_path / "two"
    first.mkdir()
    second.mkdir()
    monkeypatch.chdir(first)
    assert MaterialisationBudget().reserve(499_999) == 499_999
    script = """
from pathlib import Path
import sys
from na02.ds08 import allowance as a
a._CONTROL = Path(sys.argv[1])
a._SCOPE = sys.argv[2]
a._OPENING = 0
try:
    print(a.MaterialisationBudget().reserve(1))
except ValueError as exc:
    print(exc)
"""
    for root, expected in [
        (second, "500000"),
        (first, "materialisation-cap"),
        (second, "materialisation-cap"),
    ]:
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-c", script, str(counter), allowance._SCOPE],
            cwd=root,
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        )
        assert result.stdout.strip() == expected
    assert MaterialisationBudget().reserve(0) == 500_000
    assert not list(first.iterdir()) and not list(second.iterdir())


def test_no_path_scope_or_reset(counter):
    with pytest.raises(TypeError):
        MaterialisationBudget(counter / "fresh")
    with pytest.raises(TypeError):
        MaterialisationBudget(scope="invented")
    with pytest.raises(FileExistsError):
        allowance._provision()
    with pytest.raises(ValueError, match="materialisation-budget"):
        reader._prefix_groups(None, None, None, object())


@pytest.mark.parametrize("invalid", [-1, True, 1.0, "1"])
def test_bad_counter_debit(counter, invalid):
    with pytest.raises(ValueError, match="materialisation-count"):
        MaterialisationBudget().reserve(invalid)


def test_competing_debits(counter):
    budget = MaterialisationBudget()
    budget.reserve(499_999)
    read, write = os.pipe()
    pid = os.fork()
    if not pid:
        os.close(write)
        os.read(read, 1)
        try:
            MaterialisationBudget().reserve(1)
        except ValueError as exc:
            os._exit(1 if str(exc) == "materialisation-cap" else 2)
        os._exit(0)
    os.close(read)
    os.write(write, b"x")
    os.close(write)
    try:
        budget.reserve(1)
        parent = 0
    except ValueError as exc:
        assert str(exc) == "materialisation-cap"
        parent = 1
    assert os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]) == 1 - parent
    assert budget.reserve(0) == 500_000


@pytest.mark.parametrize("partial", [False, True])
def test_interrupted_reservation(counter, partial):
    pid = os.fork()
    if not pid:
        if partial:
            append = allowance._append

            def stop_after_first_flush(file, data):
                append(file, data)
                os._exit(42)

            allowance._append = stop_after_first_flush
        MaterialisationBudget().reserve(500_000)
        os._exit(42)
    assert os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]) == 42
    with pytest.raises(ValueError, match="ledger" if partial else "cap"):
        MaterialisationBudget().reserve(1)


@pytest.mark.parametrize(
    "damage", ["missing", "replace", "torn", "rollback", "scope", "alias"]
)
def test_corrupt_state_denied_before_read(counter, damage):
    path = counter / "rows"
    original = path.read_bytes()
    budget = MaterialisationBudget()
    budget.reserve(1)
    if damage in {"missing", "replace", "alias"}:
        moved = path.rename(counter / "original")
        if damage == "replace":
            path.touch(mode=0o600)
            path.write_bytes(moved.read_bytes())
        if damage == "alias":
            path.symlink_to(moved)
    elif damage == "rollback":
        path.write_bytes(original)
    else:
        for file in (path, counter / "witness"):
            if damage == "torn":
                file.write_bytes(file.read_bytes() + b"2")
            else:
                file.write_bytes(
                    file.read_bytes().replace(allowance._SCOPE.encode(), b"other")
                )
    with pytest.raises(ValueError, match="materialisation-ledger"):
        reader._prefix_groups(None, None, None, budget)


def row(amount):
    return {
        **dict.fromkeys(staging.FIELD_TYPES, 1),
        "dt": "2020-01-01",
        "sale_amount": amount,
        "hours_sale": [],
        "hours_stock_status": [None, 1, 0],
    }


def test_absent_evidence_never_promotes():
    for amount in (0, 2):
        result = staging.stage_row(row(amount))
        assert result.provenance == "unverified" and result.fixture is None
        assert result.raw_sha256 is result.source_revision is None
        assert not result.eligible_for_real_admission
        with pytest.raises(TypeError):
            replace(result, raw_sha256=acquisition.TRAIN_SHA256)


def test_distinct_synthetic_receipts_and_no_admission(tmp_path):
    a, b = (staging.fixture_receipt(row(value)) for value in (0, 2))
    assert a.row_sha256 != b.row_sha256
    for amount, receipt in [(0, a), (2, b)]:
        result = staging.stage_row(row(amount), receipt=receipt)
        assert result.provenance == "synthetic" and result.fixture == receipt
        assert (
            result.source_revision == "synthetic-json-v1" and result.raw_sha256 is None
        )
        assert not result.eligible_for_real_admission
        assert result.stock_hour6_22_cnt == 1 and result.stock_mask == (None, 1, 0)
        assert "stock-window-and-polarity" in result.gaps
        with pytest.raises(acquisition.Hold):
            acquisition.acquire_ds08(tmp_path, receipt)
        with pytest.raises(acquisition.Hold):
            reader.verified_prefix_groups(None, None, None, receipt)


@pytest.mark.parametrize("change", ["amount", "unused", "pin", "revision", "bare"])
def test_evidence_substitution(change):
    candidate = row(0)
    receipt = staging.fixture_receipt(candidate)
    if change == "amount":
        candidate = row(2)
    elif change == "unused":
        candidate["avg_humidity"] = 42
    elif change == "pin":
        receipt = replace(receipt, row_sha256=acquisition.TRAIN_SHA256)
    elif change == "revision":
        receipt = replace(receipt, revision=acquisition.REVISION)
    else:
        receipt = acquisition.TRAIN_SHA256
    with pytest.raises(ValueError, match="fixture-receipt"):
        staging.stage_row(candidate, receipt=receipt)
