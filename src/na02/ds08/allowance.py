"""One durable output allowance for the Task 07.02 synthetic DS-08 reader."""

import fcntl
import os
import stat
from pathlib import Path

from .acquisition import _private, _sync

OUTPUT_LIMIT = 500_000
_CONTROL = (
    Path(__file__).resolve().parents[3] / ".local/task-07.02/corrective-02/control"
)
_SCOPE = "NA02/07.02/DS08/synthetic-reader/v1"
# Four scale selections and two integration runs, including rejected schema probes.
_OPENING = 4 * 4622 + 2 * (44 + 19)


def _header(ledger, witness) -> bytes:
    identities = []
    for file in (ledger, witness):
        info = os.fstat(file.fileno())
        identities.append(f"{info.st_dev}.{info.st_ino}")
    return f"{_SCOPE} {OUTPUT_LIMIT} {_OPENING} {' '.join(identities)}\n".encode()


def _append(file, data: bytes) -> None:
    if file.write(data) != len(data):
        raise ValueError("materialisation-ledger")
    os.fsync(file.fileno())


def _open(name: str, *, create: bool = False):
    flags = os.O_RDWR | os.O_APPEND | os.O_NOFOLLOW | os.O_NONBLOCK
    if create:
        flags |= os.O_CREAT | os.O_EXCL
    fd = os.open(_CONTROL / name, flags, 0o600)
    return os.fdopen(fd, "r+b", buffering=0)


def _provision() -> None:
    """Controller-only, once per installation. No repair or resume on partial setup."""
    _CONTROL.mkdir(mode=0o700)
    with _open("rows", create=True) as ledger, _open("witness", create=True) as witness:
        header = _header(ledger, witness)
        _append(ledger, header)
        _append(witness, header)
    _sync(_CONTROL)
    _sync(_CONTROL.parent)


def _validate(file, name: str) -> None:
    info = os.fstat(file.fileno())
    if (
        not stat.S_ISREG(info.st_mode)
        or info.st_uid != os.geteuid()
        or info.st_mode & 0o077
        or info.st_nlink != 1
        or not os.path.samestat(info, (_CONTROL / name).lstat())
        or info.st_size > OUTPUT_LIMIT * 8 + 512
    ):
        raise ValueError("materialisation-ledger")


def _reserve(rows: int, ceiling: int) -> int:
    """Serialise the debit and its independent copy before returning any output."""
    if type(rows) is not int or rows < 0:
        raise ValueError("materialisation-count")
    _private(_CONTROL)
    with _open("rows") as ledger, _open("witness") as witness:
        fcntl.flock(ledger, fcntl.LOCK_EX)
        _validate(ledger, "rows")
        _validate(witness, "witness")
        header = _header(ledger, witness)
        data = ledger.read()
        if (
            not data.startswith(header)
            or not data.endswith(b"\n")
            or data != witness.read()
        ):
            raise ValueError("materialisation-ledger")
        used = _OPENING
        for entry in data[len(header) : -1].split(b"\n") if data != header else ():
            if not entry.isdigit() or len(entry) > 6 or entry.startswith(b"0"):
                raise ValueError("materialisation-ledger")
            used += int(entry)
        if used > OUTPUT_LIMIT:
            raise ValueError("materialisation-ledger")
        if used + rows > min(ceiling, OUTPUT_LIMIT):
            raise ValueError("materialisation-cap")
        if rows:
            record = f"{rows}\n".encode()
            _append(ledger, record)
            _append(witness, record)
            _validate(ledger, "rows")
            _validate(witness, "witness")
        return used + rows


class MaterialisationBudget:
    """Reader session counters. Neither source scope nor control path is an argument."""

    __slots__ = ("_ceiling", "prefix_rows_scanned")

    def __init__(self):
        self.prefix_rows_scanned = 0
        self._ceiling = OUTPUT_LIMIT

    def tighten(self, remaining: int) -> None:
        """Optionally impose a smaller local ceiling for a bounded integration check."""
        if type(remaining) is not int or remaining < 0:
            raise ValueError("materialisation-cap")
        self._ceiling = min(self._ceiling, self.reserve(0) + remaining)

    def reserve(self, rows: int) -> int:
        try:
            return _reserve(rows, self._ceiling)
        except OSError:
            raise ValueError("materialisation-ledger") from None
