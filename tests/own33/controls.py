"""OWN-33. Local simulation only, no live accounts or existing ledger paths."""
import fcntl
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

LIMIT = 500_000
ACCOUNTS = ("mock-A", "mock-B", "mock-U")


def offline(event, args):
    if event.startswith(("socket.", "ctypes.", "sqlite3.load_extension")):
        raise PermissionError("offline exercise")
    if event == "import" and args[0].partition(".")[0] in {"duckdb", "_duckdb"}:
        raise PermissionError("extension loading disabled")


sys.addaudithook(offline)


def check(valid, code):
    if not valid:
        raise ValueError(code)


def serial(obj):
    return json.dumps(obj, separators=(",", ":"), sort_keys=True, allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def identity(path):
    info = path.lstat()
    check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "untrusted path")
    return [info.st_dev, info.st_ino]


def append(stream, data):
    check(stream.write(data) == len(data), "short write")
    os.fsync(stream.fileno())


class Simulation:
    """The controller pins a separate witness, shared by every worker in this exercise."""

    def __init__(self, folder, witness, create=False):
        base = Path(folder).absolute()
        self.file = base / "mock.journal"
        self.witness = Path(witness).absolute()
        check(base == base.resolve() and self.witness == self.witness.resolve(), "alias")
        check(base not in self.witness.parents, "separate witness")
        if create:
            with self.witness.open("xb", buffering=0) as seal, self.file.open("xb", buffering=0) as f:
                header = b"NA02-OWN33-SIM-1\n"
                append(f, header)
                append(seal, serial([self.binding(), sha(header)]) + b"\n")
                for parent in (base, self.witness.parent):
                    fd = os.open(parent, os.O_DIRECTORY | os.O_RDONLY)
                    try:
                        os.fsync(fd)
                    finally:
                        os.close(fd)

    def binding(self):
        return [sha(os.fsencode(self.file)), identity(self.file), identity(self.witness)]

    @staticmethod
    def apply(state, entry):
        key, account, action, n = entry
        check(type(key) is str and re.fullmatch(r"[a-z0-9.-]{1,64}", key), "key")
        check(account in ACCOUNTS and type(n) is int and n > 0, "request")
        check(action in ("earmark", "use", "direct"), "action")
        charged, unspent = state[account]
        if action == "use":
            check(n <= unspent, "earmark exhausted")
            charged += n
            unspent -= n
        else:
            check(sum(sum(pair) for pair in state.values()) + n <= LIMIT, "global limit")
            if action == "earmark":
                if account == "mock-U":
                    check(charged + unspent + n <= 360_000, "source limit")
                unspent += n
            else:
                check(account != "mock-U", "sub-limit required")
                charged += n
        state[account] = (charged, unspent)

    def transact(self, *request):
        """Suspend on one-sided recovery. Never recreate a missing witness or grant a refund."""
        binding = self.binding()
        with self.witness.open("r+b", buffering=0) as seal:
            fcntl.flock(seal, fcntl.LOCK_EX)
            first = seal.readline()
            check(first.endswith(b"\n"), "incomplete anchor")
            root, tip = json.loads(first)
            check(binding == root == self.binding(), "wrong simulation root")
            with self.file.open("r+b", buffering=0) as f:
                header = f.readline()
                check(header == b"NA02-OWN33-SIM-1\n" and tip == sha(header), "header")
                state = dict.fromkeys(ACCOUNTS, (0, 0))
                seen = set()
                for line in f:
                    check(line.endswith(b"\n"), "incomplete record")
                    entry, digest = json.loads(line)
                    check(sha(tip.encode() + serial(entry)) == digest, "invalid record")
                    check(seal.readline() == digest.encode() + b"\n", "witness mismatch")
                    check(entry[0] not in seen, "double charge")
                    self.apply(state, entry)
                    seen.add(entry[0])
                    tip = digest
                check(not seal.read(1), "stale journal or torn witness")
                if request:
                    check(request[0] not in seen, "duplicate request")
                    self.apply(state, request)
                    digest = sha(tip.encode() + serial(request))
                    append(f, serial([request, digest]) + b"\n")
                    append(seal, digest.encode() + b"\n")
                return state
