"""OWN-16 regression checks with no real release, transport or source."""

import hashlib
import io
import os
import time
from contextlib import contextmanager
from dataclasses import replace
from datetime import date
from email.message import Message
from unittest.mock import Mock

import pytest

from na02.ds08 import acquisition as acq
from na02.ds08 import reader, staging
from na02.ds08.controls import Authority, Gate, Hold, Scope, supervise


def digest(value):
    return hashlib.sha256(value).hexdigest()


@pytest.fixture
def authority():
    now = int(time.time())
    scope = Scope(acq.REVISION, acq.TRAIN_URL, acq.TRAIN_SHA256, acq.TRAIN_SIZE,
                  acq.TRAIN_CAP, 500_000, ("https://example.invalid/synthetic",),
                  os.geteuid(), os.geteuid(), digest(b"licence"))
    proof = tuple(name.encode() for name in "ABCDE")
    gates = tuple(Gate(name, "Pass", scope, digest(name.encode()), now - 60, now + 60)
                  for name in "ABCDE")
    return Authority(scope, gates, proof, b"licence", digest(b"sealed"))


def request_for(authority):
    return acq.TransferRelease(
        tuple(record.digest() for record in authority.records),
        frozenset({"huggingface.co", "example.invalid"}), authority.scope.licence_sha256,
        frozenset(authority.scope.destinations),
    )


def test_separate_receipts_and_seal(authority):
    receipts = request_for(authority).gate_receipts
    authority.verify(receipts, authority.scope, "acquire")
    authority.verify(receipts, authority.scope, "read", b"sealed")
    for seal in [None, b"untrusted"]:
        with pytest.raises(Hold, match="untrusted-seal"):
            authority.verify(receipts, authority.scope, "read", seal)


@pytest.mark.parametrize("changes", [
    {"expires": 0}, {"issued": 2**40}, {"name": "B"}, {"outcome": "Fail"},
    {"evidence_sha256": digest(b"B")}, {"evidence_sha256": digest(b"other")},
])
def test_gate_substance_even_if_candidate_rehashes(authority, changes):
    altered = replace(authority, records=(
        replace(authority.records[0], **changes), *authority.records[1:],
    ))
    with pytest.raises(Hold):
        altered.verify(request_for(altered).gate_receipts, authority.scope, "acquire")


@pytest.mark.parametrize("changes", [
    {"source_sha256": "f" * 64}, {"revision": "other"}, {"size": 1},
    {"byte_cap": 350_000_001}, {"row_cap": 500_001}, {"destinations": ()},
    {"purpose": "unapproved"}, {"licence_sha256": "0" * 64},
])
def test_scope_substitution(authority, changes):
    with pytest.raises(Hold, match="release-scope"):
        authority.verify(request_for(authority).gate_receipts,
                         replace(authority.scope, **changes), "acquire")


def test_no_live_io_even_with_fixture_authority(authority, monkeypatch):
    transfer, connect = Mock(), Mock()
    monkeypatch.setattr(acq, "_acquire", transfer)
    monkeypatch.setattr(reader, "_connection", connect)
    request = request_for(authority)
    with pytest.raises(Hold):
        acq.acquire_ds08(None, request)
    monkeypatch.setattr(acq, "_AUTHORITY", authority)
    for candidate in [
        request, replace(request, gate_receipts=("1" * 64,) * 5),
        replace(request, gate_receipts=tuple(digest(bytes([i])) for i in range(5))),
        replace(request, delivery_targets=frozenset()),
        replace(request, delivery_hosts=request.delivery_hosts | {"other.invalid"}),
        replace(request, delivery_targets=frozenset({"https://example.invalid/other"})),
        replace(request, licence_receipt="f" * 64),
    ]:
        with pytest.raises(Hold):
            acq.acquire_ds08(None, candidate)
        with pytest.raises(Hold):
            reader.verified_prefix_groups(None, None, None, candidate)
    monkeypatch.setattr(os, "geteuid", lambda: -1)
    for op in ["read", "acquire"]:
        with pytest.raises(Hold, match="release-scope"):
            authority.verify(request.gate_receipts, authority.scope, op, b"sealed")
    transfer.assert_not_called()
    connect.assert_not_called()


BODY = b"123456789"
PIN = acq.ObjectPin("https://origin.invalid/train", 9, digest(BODY), 9)


@contextmanager
def reply(*args):
    response = io.BytesIO(BODY)
    response.status = 200
    response.headers = Message()
    response.headers["Content-Length"] = "9"
    yield response


def run_root(root, transport=reply, pin=PIN):
    root.mkdir(mode=0o700)
    return acq._acquire(pin, root, {"origin.invalid"}, set(), transport=transport,
                        space_check=lambda *_: None)


def test_budget_follows_object_across_roots_and_processes(tmp_path, monkeypatch):
    monkeypatch.setattr(acq, "_CONTROL_CAP", 9)
    supervise(lambda: run_root(tmp_path / "first"), 5)
    denied = Mock()
    with pytest.raises(Hold, match="retry-budget"):
        run_root(tmp_path / "other", denied, replace(PIN, cap=18))
    denied.assert_not_called()


def test_overlapping_roots(tmp_path):
    @contextmanager
    def competing(*args):
        with pytest.raises(Hold, match="concurrent-run"):
            run_root(tmp_path / "competitor")
        with reply() as response:
            yield response

    assert run_root(tmp_path / "winner", competing)["body_bytes_charged"] == 9


@pytest.mark.parametrize("phase", ["dns", "tls", "read"])
def test_external_deadline_and_restart(tmp_path, synthetic_control, phase):
    marker = tmp_path / "phase"

    def stall():
        marker.write_text(phase)
        time.sleep(30)

    @contextmanager
    def transport(*args):
        dns = Mock(side_effect=stall if phase == "dns" else None)
        tls = Mock(side_effect=stall if phase == "tls" else None)
        dns()
        tls()
        with reply() as response:
            response.read = lambda n: stall()
            yield response

    start = time.monotonic()
    with pytest.raises(Hold, match="deadline"):
        supervise(lambda: run_root(tmp_path / "blocked", transport), 0.5)
    assert time.monotonic() - start < 5 and marker.read_text() == phase
    if phase == "read":
        assert synthetic_control.read_text().splitlines()[-1] == "9"
        with pytest.raises(Hold, match="retry-budget"):
            run_root(tmp_path / "restart")
    else:
        assert run_root(tmp_path / "restart")["body_bytes_read"] == 9


def test_torn_accounting_is_not_a_reset(tmp_path, synthetic_control):
    run_root(tmp_path / "first")
    with synthetic_control.open("a") as ledger:
        ledger.write("0")
    with pytest.raises(Hold, match="control-ledger"):
        run_root(tmp_path / "another")


def test_multiple_length_headers_rejected(tmp_path):
    @contextmanager
    def ambiguous(*args):
        with reply() as response:
            response.headers["Content-Length"] = "9"
            yield response

    with pytest.raises(Hold, match="ambiguous-header"):
        run_root(tmp_path / "invalid", ambiguous)


def test_population_and_policy_are_independently_frozen():
    calendar = staging.CalendarSplit(date(2020, 1, 1))
    keys = [staging.PrefixKey(calendar.start, (1, 1, i), (1, 2, 3, 4)) for i in range(2)]
    allowed = {k.series for k in keys}
    frozen = staging.freeze_prefix(keys, calendar, allowed, 1)
    chosen = staging.freeze_prefix(keys, calendar, frozen.members, 1)
    assert chosen.fingerprint == frozen.fingerprint and chosen.receipt != frozen.receipt
    assert staging.verify_frozen(frozen.receipt, reversed(keys), calendar, allowed, 1) == frozen
    for change in [{"policy": "other"}, {"expected_cells": 0}, {"prefix_keys": 1},
                   {"input_sha256": digest(b"x")}, {"population_sha256": chosen.receipt.population_sha256}]:
        with pytest.raises(ValueError, match="eligibility-receipt"):
            staging.verify_frozen(replace(frozen.receipt, **change), keys, calendar, allowed, 1)


def test_source_count_is_uninterpreted():
    row = dict.fromkeys(staging.FIELD_TYPES, 1)
    row.update(dt="2020-01-01", hours_stock_status=None, stock_hour6_22_cnt=7)
    staged = staging.stage_row(row)
    assert staged.stock_hour6_22_cnt == 7 and not hasattr(staged, "stockout_hours")
    assert staged.scale == "publisher-normalised"
    assert {"stock-window-and-polarity", "no-as-issued-covariates",
            "normalisation-coefficient"} <= set(staged.gaps)
