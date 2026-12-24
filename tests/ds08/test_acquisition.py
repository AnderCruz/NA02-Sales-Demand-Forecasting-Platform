"""Synthetic coverage for the transfer and publication boundaries."""

import hashlib
import http.client
import io
import json
import time
from collections import deque
from contextlib import contextmanager
from dataclasses import replace
from email.message import Message

import pytest

from na02.ds08.acquisition import (
    Hold,
    ObjectPin,
    TransferRelease,
    _acquire,
    _publish,
    _SocketView,
    acquire_ds08,
)

BODY = b"synthetic-parquet-fixture"
START = "https://origin.invalid/data/train.parquet"
TARGET = "https://delivery.invalid/opaque?ticket=fixture-marker"
HOSTS = frozenset({"origin.invalid", "delivery.invalid"})
PIN = ObjectPin(START, len(BODY), hashlib.sha256(BODY).hexdigest(), len(BODY) + 10)


class Response:
    def __init__(self, status=200, body=BODY, **headers):
        self.status = status
        self.headers = Message()
        for key, value in headers.items():
            self.headers[key.replace("_", "-")] = str(value)
        self.body = io.BytesIO(body)

    def read(self, count):
        return self.body.read(count)


def transport(*results):
    responses = deque(results)
    visited = []

    @contextmanager
    def request(url, _deadline):
        visited.append(url)
        response = responses.popleft()
        if isinstance(response, BaseException):
            raise response
        yield response

    return request, visited


def root(tmp_path, name="private"):
    path = tmp_path / name
    path.mkdir(mode=0o700)
    return path


def room(_root, _bytes):
    return None


def run(path, *results, pin=PIN, targets=frozenset(), space=room, sleep=lambda _s: None):
    request, visited = transport(*results)
    result = _acquire(pin, path, HOSTS, targets, transport=request,
                      space_check=space, sleep=sleep)
    return result, visited


def test_release_gate_blocks_real_entry(tmp_path):
    with pytest.raises(Hold, match="release-gates"):
        acquire_ds08(tmp_path)
    fake = TransferRelease(("unverified",) * 5, HOSTS, "unknown", frozenset())
    with pytest.raises(Hold, match="release-receipts"):
        acquire_ds08(tmp_path, fake)


def test_verified_seal_and_idempotence(tmp_path):
    path = root(tmp_path)
    outcome, calls = run(path, Response(Content_Length=len(BODY)))
    assert calls == [START]
    assert outcome["body_bytes_read"] == outcome["body_bytes_charged"] == len(BODY)
    assert outcome["actual_sha256"] == PIN.sha256
    assert (path / "sealed/object.parquet").read_bytes() == BODY
    assert not outcome["reused"]
    reused, calls = run(path)
    assert not calls and reused["reused"]
    assert reused["body_bytes_charged"] == len(BODY)


def test_explicit_two_hop_redirects_and_redacted_receipt(tmp_path):
    another = TARGET + "-2"
    result, calls = run(
        root(tmp_path),
        Response(302, b"ab", Content_Length=2, Location=TARGET),
        Response(307, b"c", Content_Length=1, Location=another),
        Response(Content_Length=len(BODY)),
        targets=frozenset({TARGET, another}),
    )
    assert calls == [START, TARGET, another]
    assert "fixture-marker" not in json.dumps(result)
    assert result["body_bytes_charged"] == len(BODY) + 3


@pytest.mark.parametrize("url", [
    "https://outside.invalid/file", "http://delivery.invalid/file",
    "https://delivery.invalid:444/file", "https://identity@delivery.invalid/file",
    "https://origin.invalid/data/eval.parquet",
    "https://origin.invalid/data/%65val.parquet",
])
def test_invalid_redirect_target_is_never_requested(tmp_path, url):
    path = root(tmp_path)
    request, calls = transport(Response(302, b"", Content_Length=0, Location=url))
    with pytest.raises(Hold, match="delivery-scope"):
        _acquire(PIN, path, HOSTS, frozenset({url}), transport=request, space_check=room)
    assert calls == [START]


@pytest.mark.parametrize("url", [
    "https://huggingface.co/different-revision/data/train.parquet",
    "https://huggingface.co/data/eval.parquet",
])
def test_public_entry_rejects_wrong_revision_or_split_before_io(tmp_path, url):
    release = TransferRelease(("1" * 64,) * 5, frozenset({"huggingface.co"}),
                              "2" * 64, frozenset({url}))
    expected = "delivery-scope" if "eval" in url else "wrong-object"
    with pytest.raises(Hold, match=expected):
        acquire_ds08(tmp_path, release)


def test_unlisted_redirect_and_third_hop_fail(tmp_path):
    with pytest.raises(Hold, match="unapproved-redirect"):
        run(root(tmp_path, "one"), Response(302, b"", Content_Length=0, Location=TARGET))
    with pytest.raises(Hold, match="unapproved-redirect"):
        run(root(tmp_path, "two"), *(Response(302, b"", Content_Length=0, Location=TARGET)
                                    for _ in range(3)), targets=frozenset({TARGET}))


@pytest.mark.parametrize(("reply", "reason"), [
    (lambda: Response(206), "unsolicited-range"),
    (lambda: Response(Content_Range="bytes 0-1/*"), "unsolicited-range"),
    (lambda: Response(403), "unexpected-status"),
    (lambda: Response(Content_Encoding="gzip"), "content-encoding"),
    (lambda: Response(Content_Length="n/a"), "invalid-length"),
    (lambda: Response(Content_Length=len(BODY) + 1), "declared-length"),
    (lambda: Response(body=BODY[:-1], Content_Length=len(BODY)), "truncated"),
    (lambda: Response(body=BODY + b"1"), "oversize"),
    (lambda: Response(body=BODY[::-1]), "checksum"),
    (lambda: Response(503, Content_Length=65537), "control-body-limit"),
    (lambda: Response(503, Content_Length=1, Transfer_Encoding="chunked"), "invalid-framing"),
])
def test_failures_preserve_quarantine_and_refuse_implicit_rerun(tmp_path, reply, reason):
    path = root(tmp_path)
    with pytest.raises(Hold, match=reason):
        run(path, reply())
    assert not (path / "sealed").exists()
    record, = (path / "quarantine").glob("*/failure.json")
    proof = json.loads(record.read_bytes())
    assert proof["status"] == reason
    assert proof["body_bytes_charged"] <= PIN.cap
    with pytest.raises(Hold, match="prior-run-reconciliation"):
        run(path)


def test_retry_after_and_error_body_accounting(tmp_path):
    waits = []
    info, calls = run(root(tmp_path), Response(429, b"error", Content_Length=5, Retry_After=3),
                      Response(Content_Length=len(BODY)), sleep=waits.append)
    assert calls == [START, START]
    assert waits == [3] and info["body_bytes_charged"] == len(BODY) + 5


def test_retry_budget_and_limits(tmp_path):
    with pytest.raises(Hold, match="retry-budget"):
        run(root(tmp_path, "short"), Response(503, b"x", Content_Length=1),
            pin=replace(PIN, cap=len(BODY)))
    with pytest.raises(Hold, match="retry-limit"):
        run(root(tmp_path, "tries"), TimeoutError(), TimeoutError(), TimeoutError())
    with pytest.raises(Hold, match="deadline"):
        run(root(tmp_path, "time"), Response(429, b"", Content_Length=0, Retry_After=9000))


def test_no_read_over_the_cap_and_conservative_stalled_read(tmp_path):
    exact = replace(PIN, cap=len(BODY))
    path = root(tmp_path, "exact")
    with pytest.raises(Hold, match="transfer-budget"):
        run(path, Response(body=BODY + b"x"), pin=exact)
    proof = json.loads(next((path / "quarantine").glob("*/failure.json")).read_bytes())
    assert proof["body_bytes_charged"] == len(BODY)

    class Stall(Response):
        def read(self, count):
            raise TimeoutError

    path = root(tmp_path, "stall")
    with pytest.raises(Hold, match="retry-budget"):
        run(path, Stall(Content_Length=len(BODY)), pin=exact)
    proof = json.loads(next((path / "quarantine").glob("*/failure.json")).read_bytes())
    assert proof["body_bytes_read"] == 0
    assert proof["body_bytes_charged"] == len(BODY)


def test_storage_and_no_replace_with_conflicting_writer(tmp_path):
    def refuse(_root, _wanted):
        raise Hold("storage-capacity")

    path = root(tmp_path, "low")
    with pytest.raises(Hold, match="storage-capacity"):
        run(path, Response(), space=refuse)
    assert not (path / "transfer-byte-ledger").exists()
    original, occupied = root(tmp_path, "ready"), root(tmp_path, "occupied")
    (original / "one").write_text("first")
    (occupied / "two").write_text("second")
    with pytest.raises(Hold, match="publication-conflict"):
        _publish(original, occupied)
    assert (occupied / "two").read_text() == "second"
    assert (original / "one").read_text() == "first"


def test_lock_under_same_process_and_receipt_orphan(tmp_path):
    path = root(tmp_path, "lock")

    @contextmanager
    def competing(_url, _deadline):
        with pytest.raises(Hold, match="concurrent-run"):
            run(path, Response())
        yield Response(Content_Length=len(BODY))

    _acquire(PIN, path, HOSTS, frozenset(), transport=competing, space_check=room)
    another = root(tmp_path, "orphan")
    (another / "sealed").mkdir(mode=0o700)
    with pytest.raises(Hold, match="publication-orphan"):
        run(another)


def test_corrupt_sealed_reuse_rejected(tmp_path):
    path = root(tmp_path)
    run(path, Response(Content_Length=len(BODY)))
    (path / "sealed/object.parquet").write_bytes(BODY[::-1])
    with pytest.raises(Hold, match="publication-conflict"):
        run(path)

def test_http_header_parser_uses_bounded_unbuffered_socket_reads():
    class Wire:
        def __init__(self):
            self.stream = io.BytesIO(b"HTTP/1.1 200 OK\r\nContent-Length: 4\r\n\r\nABCD")
            self.read_sizes = []

        def makefile(self, mode, *, buffering):
            assert mode == "rb" and buffering == 0
            return self.stream

        def settimeout(self, duration):
            self.read_sizes.append(duration)

    wire = Wire()
    with http.client.HTTPResponse(_SocketView(wire, time.monotonic() + 5)) as response:
        response.begin()
        # The parser left the body in the underlying stream without prefetching it.
        assert wire.stream.getvalue()[wire.stream.tell():] == b"ABCD"
        assert response.read(2) == b"AB"
        assert wire.stream.getvalue()[wire.stream.tell():] == b"CD"
        assert response.read(2) == b"CD"
    assert wire.read_sizes and all(0 < duration <= 5 for duration in wire.read_sizes)
