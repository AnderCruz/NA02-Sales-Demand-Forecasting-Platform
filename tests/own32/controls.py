"""OWN-32. Local simulation only, no live accounts or existing ledger paths."""
import fcntl
import hashlib
import json
import os
import re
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


class Simulation:
    """One append-only journal per invented scenario. The parent must exist and be private."""

    def __init__(self, folder, create=False):
        self.file = Path(folder) / "mock.journal"
        if create:
            with self.file.open("xb") as stream:
                stream.write(b"NA02-OWN32-SIM-1\n")
                stream.flush()
                os.fsync(stream.fileno())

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
        """Refuse repeats, including retry after an interrupted downstream job."""
        with self.file.open("r+b", buffering=0) as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            state = dict.fromkeys(ACCOUNTS, (0, 0))
            head = f.readline()
            check(head == b"NA02-OWN32-SIM-1\n", "invalid header")
            prev = sha(head)
            seen = set()
            for line in f:
                check(line.endswith(b"\n"), "incomplete record")
                entry, digest = json.loads(line)
                check(sha(prev.encode() + serial(entry)) == digest, "invalid record")
                check(entry[0] not in seen, "double charge")
                self.apply(state, entry)
                seen.add(entry[0])
                prev = digest
            if request:
                check(request[0] not in seen, "duplicate request")
                self.apply(state, request)
                raw = serial([request, sha(prev.encode() + serial(request))]) + b"\n"
                check(f.write(raw) == len(raw), "short write")
                os.fsync(f.fileno())
            return state
