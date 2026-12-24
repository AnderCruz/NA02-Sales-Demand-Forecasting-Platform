"""Fail-closed DS-08 controls. No live custody authority is provisioned under OWN-16."""

import hashlib
import json
import math
import os
import signal
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime


class Hold(RuntimeError):
    """Redacted stop reason safe for a review receipt."""


@dataclass(frozen=True)
class Scope:
    revision: str
    source_url: str
    source_sha256: str
    size: int
    byte_cap: int
    row_cap: int
    destinations: tuple[str, ...]
    custodian_uid: int
    steward_uid: int
    licence_sha256: str
    purpose: str = "private-track-a-qualification"


@dataclass(frozen=True)
class Gate:
    name: str
    outcome: str
    scope: Scope
    evidence_sha256: str
    issued: int
    expires: int

    def digest(self) -> str:
        encoded = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(encoded.encode()).hexdigest()


@dataclass(frozen=True)
class Authority:
    """Independent custodian records. These must never come from the request."""

    scope: Scope
    records: tuple[Gate, ...]
    evidence: tuple[bytes, ...]
    licence: bytes
    seal_sha256: str | None = None

    def verify(self, receipts: tuple[str, ...], expected: Scope, operation: str,
               seal: bytes | None = None) -> None:
        principal = {"acquire": expected.custodian_uid, "read": expected.steward_uid}
        if (operation not in principal or principal[operation] != os.geteuid()
                or expected != self.scope or not expected.destinations
                or expected.purpose != "private-track-a-qualification"
                or not self.licence
                or hashlib.sha256(self.licence).hexdigest() != expected.licence_sha256):
            raise Hold("release-scope")
        if (len(self.records) != 5 or len(self.evidence) != 5
                or len({g.evidence_sha256 for g in self.records}) != 5
                or receipts != tuple(g.digest() for g in self.records)):
            raise Hold("release-receipts")
        now = datetime.now(UTC).timestamp()
        for name, gate, proof in zip("ABCDE", self.records, self.evidence, strict=True):
            if (gate.name != name or gate.outcome != "Pass" or gate.scope != expected
                    or type(gate.issued) is not int or type(gate.expires) is not int
                    or not gate.issued <= now < gate.expires or not proof
                    or hashlib.sha256(proof).hexdigest() != gate.evidence_sha256):
                raise Hold("release-evidence")
        if operation == "read" and (
            not seal or hashlib.sha256(seal).hexdigest() != self.seal_sha256
        ):
            raise Hold("untrusted-seal")


def supervise(worker, seconds: float) -> None:
    """Run a single isolated Linux worker with an external wall-clock stop.

    Call from a single-threaded supervisor. Report results via durable receipts.
    The worker may block before the first connection or inside a transport call.
    """
    if not math.isfinite(seconds) or not 0 < seconds <= 1800:
        raise Hold("deadline")
    deadline = time.monotonic() + seconds
    pid = os.fork()
    if pid == 0:
        status = 1
        try:
            worker()
            status = 0
        finally:
            os._exit(status)
    try:
        while time.monotonic() < deadline:
            done, status = os.waitpid(pid, os.WNOHANG)
            if done:
                pid = 0
                if status:
                    raise Hold("worker-failed")
                return
            time.sleep(min(0.01, max(0, deadline - time.monotonic())))
        raise Hold("deadline")
    finally:
        if pid:
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            os.waitpid(pid, 0)
