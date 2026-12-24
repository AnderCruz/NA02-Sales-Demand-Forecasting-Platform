"""Bounded HTTPS acquisition and no-replace publication for the pinned train object."""

import ctypes
import errno
import fcntl
import hashlib
import http.client
import io
import json
import os
import re
import stat
import tempfile
import time
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import NoReturn
from urllib.parse import urlsplit
from uuid import uuid4

from .controls import Authority, Hold, Scope

REVISION = "01c3bb306415e09d3ccd2fe762f33eb3aeb2affd"
TRAIN_PATH = "data/train.parquet"
TRAIN_URL = f"https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT/resolve/{REVISION}/{TRAIN_PATH}"
TRAIN_SHA256 = "e744c537ed16a8254c50f8456de7c5614866d4d8b6787e3cc3b67be02ea2f1e3"
TRAIN_SIZE = 315_398_578
TRAIN_CAP = 350_000_000
FREE_RESERVE = 20 * 1024**3
CHUNK = 512 * 1024
CONTROL_LIMIT = 64 * 1024
REDIRECTS = {301, 302, 303, 307, 308}
TRANSIENT = {429, 500, 502, 503, 504}


# Only synthetic tests provision a journal and an authority. Neither path is
# selectable by a transfer request. A future release needs independent custody.
_CONTROL_LEDGER: Path | None = None
_CONTROL_CAP = TRAIN_CAP
_AUTHORITY: Authority | None = None


@dataclass(frozen=True)
class ObjectPin:
    url: str
    size: int
    sha256: str
    cap: int


TRAIN = ObjectPin(TRAIN_URL, TRAIN_SIZE, TRAIN_SHA256, TRAIN_CAP)


@dataclass(frozen=True)
class TransferRelease:
    """Untrusted references to a release held separately by the custodian."""

    gate_receipts: tuple[str, ...]
    delivery_hosts: frozenset[str]
    licence_receipt: str
    # Exact non-Hub delivery targets supplied by the independent route verifier.
    delivery_targets: frozenset[str]


def _require_release(release: TransferRelease | None, operation: str) -> NoReturn:
    if (type(release) is not TransferRelease or type(release.gate_receipts) is not tuple
            or len(release.gate_receipts) != 5 or not release.delivery_hosts
            or type(release.delivery_hosts) is not frozenset
            or type(release.delivery_targets) is not frozenset
            or any(type(target) is not str for target in release.delivery_targets)):
        raise Hold("release-gates")
    if not all(type(item) is str and re.fullmatch("[0-9a-f]{64}", item) for item in (
        *release.gate_receipts, release.licence_receipt,
    )):
        raise Hold("release-receipts")
    for target in release.delivery_targets:
        _target(target, release.delivery_hosts)
        if urlsplit(target).hostname == "huggingface.co" and target != TRAIN_URL:
            raise Hold("wrong-object")
    authority = _AUTHORITY
    if (authority is None or not release.delivery_targets
            or len(set(release.gate_receipts)) != 5):
        raise Hold("release-receipts")
    targets = tuple(sorted(release.delivery_targets))
    hosts = {urlsplit(url).netloc for url in (TRAIN_URL, *targets)}
    if hosts != release.delivery_hosts or TRAIN_URL in targets:
        raise Hold("delivery-scope")
    scope = Scope(REVISION, TRAIN_URL, TRAIN_SHA256, TRAIN_SIZE, TRAIN_CAP, 500_000,
                  targets, authority.scope.custodian_uid, authority.scope.steward_uid,
                  release.licence_receipt)
    # There is no trusted custody seal or live release under OWN-16.
    authority.verify(release.gate_receipts, scope, operation)
    raise Hold("own16-transfer-disabled")


def acquire_ds08(private_root: Path, release: TransferRelease | None = None) -> NoReturn:
    """Real acquisition is unconditionally disabled, even after synthetic success."""
    _require_release(release, "acquire")


def _target(url, hosts):
    try:
        parts = urlsplit(url)
        valid = (
            parts.scheme == "https" and parts.netloc in hosts and parts.port is None
            and parts.username is None and parts.password is None and not parts.fragment
            and parts.path.startswith("/") and not any(ord(ch) <= 32 for ch in url)
            and not any(piece in parts.path.lower() for piece in ("eval.parquet", "%", "\\"))
        )
    except ValueError:
        valid = False
    if not valid:
        raise Hold("delivery-scope")
    return parts


class _TimedReader(io.RawIOBase):
    def __init__(self, socket, deadline):
        self.socket = socket
        self.file = socket.makefile("rb", buffering=0)
        self.deadline = deadline

    def readable(self):
        return True

    def readinto(self, buffer):
        self.socket.settimeout(_remaining(self.deadline, 60))
        return self.file.readinto(buffer)

    def close(self):
        self.file.close()
        super().close()


class _SocketView:
    def __init__(self, socket, deadline):
        self.socket = socket
        self.deadline = deadline

    def makefile(self, _mode):
        return _TimedReader(self.socket, self.deadline)


def _remaining(deadline, ceiling):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise Hold("deadline")
    return min(ceiling, remaining)


def _private(path):
    info = path.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid() or info.st_mode & 0o077:
        raise Hold("private-storage")


def _space(path, needed):
    for location in (Path("/mnt/c"), path):
        info = os.statvfs(location)
        if info.f_bavail * info.f_frsize < FREE_RESERVE + needed:
            raise Hold("storage-capacity")


def _sync(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _publish(source, destination):
    """Atomically promote a directory with its receipt on Linux without replacement."""
    libc = ctypes.CDLL(None, use_errno=True)
    function = getattr(libc, "renameat2", None)
    if function is None:
        raise Hold("no-replace-unavailable")
    if function(-100, os.fsencode(source), -100, os.fsencode(destination), 1) != 0:
        code = ctypes.get_errno()
        if code in (errno.EEXIST, errno.ENOTEMPTY):
            raise Hold("publication-conflict")
        raise Hold("publication-error")


def _stamp(path, record):
    with path.open("x", encoding="utf-8") as file:
        json.dump(record, file, sort_keys=True)
        file.write("\n")
        file.flush()
        os.fsync(file.fileno())


def _now():
    return datetime.now(UTC).isoformat()


class _Budget:
    def __init__(self, ledger, cap, charged):
        self.ledger = ledger
        self.remaining = cap - charged
        self.read = 0
        self.cap = cap

    def _record(self, delta):
        self.remaining -= delta
        self.ledger.write(f"{self.cap - self.remaining}\n")
        self.ledger.flush()
        os.fsync(self.ledger.fileno())

    def take(self, response, length):
        if length > self.remaining:
            raise Hold("transfer-budget")
        # Persist the reservation before reading. A failed read is charged conservatively.
        self._record(length)
        chunk = response.read(length)
        if len(chunk) > length:
            raise Hold("transport-bound")
        self.read += len(chunk)
        if len(chunk) != length:
            self._record(len(chunk) - length)
        return chunk

    def counters(self):
        return {"body_bytes_read": self.read, "body_bytes_charged": self.cap - self.remaining,
                "cap_bytes": self.cap}


def _header(response, name):
    values = response.headers.get_all(name, [])
    if len(values) > 1:
        raise Hold("ambiguous-header")
    return values[0] if values else None


def _framing(response):
    if _header(response, "Content-Encoding") not in (None, "identity"):
        raise Hold("content-encoding")
    if _header(response, "Content-Range") is not None:
        raise Hold("unsolicited-range")
    encoding = _header(response, "Transfer-Encoding")
    length = _header(response, "Content-Length")
    if encoding is not None and (encoding.lower() != "chunked" or length is not None):
        raise Hold("invalid-framing")
    if length is not None:
        if not re.fullmatch("[0-9]{1,10}", length):
            raise Hold("invalid-length")
        return int(length)
    return None


def _consume(response, budget, deadline, limit, declared, write, space):
    seen = 0
    while seen < limit:
        _remaining(deadline, 60)
        wanted = min(CHUNK, limit - seen, budget.remaining)
        if not wanted:
            raise Hold("transfer-budget")
        space(wanted)
        chunk = budget.take(response, wanted)
        if not chunk:
            break
        seen += len(chunk)
        write(chunk)
    if declared is not None and seen != declared:
        raise Hold("truncated")
    if declared is None and seen == limit:
        _remaining(deadline, 60)
        if budget.take(response, 1):
            raise Hold("oversize")
    return seen


def _delay(value, minimum):
    if value is None:
        return minimum
    try:
        seconds = int(value) if value.isascii() and value.isdigit() else (
            parsedate_to_datetime(value) - datetime.now(UTC)
        ).total_seconds()
    except (ValueError, TypeError, OverflowError) as exc:
        raise Hold("retry-after") from exc
    return max(minimum, seconds)


def _attempt(pin, budget, work, hosts, targets, deadline, transport, space, trail, retry):
    url = pin.url
    for hop in range(3):
        _remaining(deadline, 60)
        current = _target(url, hosts)
        with transport(url, deadline) as response:
            status = response.status
            trail.append({"host": current.hostname, "http_status": status})
            if status == 206:
                raise Hold("unsolicited-range")
            declared = _framing(response)
            if status in REDIRECTS or status in TRANSIENT:
                if declared is not None and declared > CONTROL_LIMIT:
                    raise Hold("control-body-limit")
                _consume(response, budget, deadline, CONTROL_LIMIT if declared is None else declared,
                         declared, lambda _chunk: None, space)
                if status in TRANSIENT:
                    return _delay(_header(response, "Retry-After"), 2**retry)
                target = _header(response, "Location")
                if hop == 2 or target not in targets:
                    raise Hold("unapproved-redirect")
                _target(target, hosts)
                url = target
                continue
            if status != 200:
                if declared is not None and declared <= CONTROL_LIMIT:
                    _consume(response, budget, deadline, declared, declared, lambda _chunk: None, space)
                raise Hold("unexpected-status")
            if declared is not None and declared != pin.size:
                raise Hold("declared-length")
            digest = hashlib.sha256()
            with (work / "object.parquet").open("xb") as output:
                os.fchmod(output.fileno(), 0o600)

                def write(chunk, output=output, digest=digest):
                    output.write(chunk)
                    digest.update(chunk)

                received = _consume(response, budget, deadline, pin.size, declared, write, space)
                output.flush()
                os.fsync(output.fileno())
            if received != pin.size:
                raise Hold("truncated")
            if digest.hexdigest() != pin.sha256:
                raise Hold("checksum")
            return None
    raise Hold("unapproved-redirect")


def _reuse(final, pin, provenance):
    try:
        _private(final)
        path = final / "object.parquet"
        receipt_path = final / "receipt.json"
        if path.is_symlink() or receipt_path.is_symlink():
            raise Hold("publication-conflict")
        if not path.is_file() or not receipt_path.is_file() or path.stat().st_size != pin.size:
            raise Hold("publication-orphan")
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        if (receipt["pin"] != asdict(pin) or receipt["status"] != "verified"
                or receipt["provenance"] != list(provenance)):
            raise Hold("publication-conflict")
        with path.open("rb") as file:
            if hashlib.file_digest(file, "sha256").hexdigest() != pin.sha256:
                raise Hold("publication-conflict")
    except (OSError, KeyError, ValueError, TypeError):
        raise Hold("publication-orphan") from None
    return dict(receipt, reused=True)


@contextmanager
def _journal(pin):
    """Lock one pre-provisioned custody journal across roots and restarts.

    Persist cumulative reservations before reads. A short completed
    read can refund only its own unused reservation. Torn tails block reuse.
    """
    if (_CONTROL_LEDGER is None or not 0 < pin.size <= pin.cap <= TRAIN_CAP
            or not 0 < _CONTROL_CAP <= TRAIN_CAP):
        raise Hold("control-ledger")
    try:
        fd = os.open(_CONTROL_LEDGER, os.O_RDWR | os.O_APPEND | os.O_NOFOLLOW)
    except OSError:
        raise Hold("control-ledger") from None
    with os.fdopen(fd, "a+", encoding="ascii") as ledger:
        info = os.fstat(fd)
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
                or info.st_uid != os.geteuid() or info.st_mode & 0o077):
            raise Hold("control-ledger")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Hold("concurrent-run") from None
        ledger.seek(0)
        identity = hashlib.sha256(
            json.dumps([pin.url, pin.size, pin.sha256]).encode()
        ).hexdigest()
        header = ledger.readline()
        if not header:
            ledger.write(f"{identity} {_CONTROL_CAP}\n")
            ledger.flush()
            os.fsync(fd)
            _sync(_CONTROL_LEDGER.parent)
        else:
            match = re.fullmatch(r"([a-f0-9]{64}) ([0-9]{1,9})\n", header)
            if not match or match[1] != identity or int(match[2]) != _CONTROL_CAP:
                raise Hold("control-ledger")
        # An attempt can use a smaller allowance, never enlarge the custody cap.
        ceiling = min(_CONTROL_CAP, pin.cap)
        charged = 0
        for line in ledger:
            if not re.fullmatch(r"[0-9]{1,9}\n", line) or int(line) > _CONTROL_CAP:
                raise Hold("control-ledger")
            charged = int(line)
        yield _Budget(ledger, ceiling, charged)


def _acquire(pin, root, hosts, targets, *, transport, provenance=(),
             space_check=_space, sleep=time.sleep, seconds=1800):
    # This internal harness cannot invoke a real network transport.
    if not hosts or any(not host.endswith(".invalid") for host in hosts):
        raise Hold("synthetic-only")
    _private(root)
    final = root / "sealed"
    quarantine = root / "quarantine"
    lock = os.open(root / "run.lock", os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Hold("concurrent-run") from None
        if os.path.lexists(final):
            return _reuse(final, pin, provenance)
        if os.path.lexists(quarantine):
            raise Hold("prior-run-reconciliation")
        _target(pin.url, hosts)
        deadline = time.monotonic() + seconds

        def space(needed):
            space_check(root, needed)

        space(pin.size)
        with _journal(pin) as budget:
            quarantine.mkdir(mode=0o700)
            _sync(root)
            if budget.remaining < pin.size:
                refused = Path(tempfile.mkdtemp(dir=quarantine, prefix="refused-"))
                _stamp(refused / "failure.json", dict(
                    status="retry-budget", finished_utc=_now(), **budget.counters()
                ))
                _sync(refused)
                _sync(quarantine)
                raise Hold("retry-budget")
            return _retry(pin, quarantine, final, budget, deadline, hosts, targets, transport,
                          space, sleep, provenance)
    finally:
        os.close(lock)


def _retry(pin, quarantine, final, budget, deadline, hosts, targets, transport,
           space, sleep, provenance):
    run_id = uuid4().hex
    for retry in range(3):
        _remaining(deadline, 60)
        if budget.remaining < pin.size:
            raise Hold("retry-budget")
        space(pin.size)
        work = Path(tempfile.mkdtemp(dir=quarantine, prefix="attempt-"))
        _sync(quarantine)
        trail = []
        record = {"pin": asdict(pin), "provenance": list(provenance), "run_id": run_id,
                  "attempt": retry + 1,
                  "started_utc": _now(), "transport": trail}
        try:
            try:
                delay = _attempt(pin, budget, work, hosts, targets, deadline, transport, space,
                                 trail, retry)
            except (TimeoutError, ConnectionError, http.client.RemoteDisconnected):
                delay = 2**retry
            if delay is None:
                record.update(status="verified", actual_size=pin.size,
                              actual_sha256=pin.sha256, finished_utc=_now(), **budget.counters())
                _stamp(work / "receipt.json", record)
                _sync(work)
                _publish(work, final)
                _sync(final.parent)
                _sync(quarantine)
                return dict(record, reused=False)
            record["status"] = "transient"
        except (Hold, OSError, http.client.HTTPException) as exc:
            code = str(exc) if type(exc) is Hold else "io-or-protocol"
            _stamp(work / "failure.json", dict(record, status=code, finished_utc=_now(),
                                             **budget.counters()))
            _sync(work)
            raise Hold(code) from None
        _stamp(work / "failure.json", dict(record, finished_utc=_now(), **budget.counters()))
        _sync(work)
        if retry == 2:
            raise Hold("retry-limit")
        if budget.remaining < pin.size:
            raise Hold("retry-budget")
        if delay >= deadline - time.monotonic():
            raise Hold("deadline")
        sleep(delay)
    raise Hold("retry-limit")
