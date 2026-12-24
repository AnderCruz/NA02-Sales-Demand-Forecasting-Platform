"""Start a fresh two-process demonstration in a new private directory."""

import json
import os
import resource
import subprocess
import sys
from pathlib import Path

from controls import Simulation, check, serial, sha

os.umask(0o077)
work = Path.cwd() / "scale-simulation"
work.mkdir(mode=0o700)
journal = Simulation(work, create=True)
journal.transact("invented-opening", "mock-A", "direct", 37228)
journal.transact("invented-pool", "mock-U", "earmark", 360000)
evidence = []
for run in ("first", "replay"):
    cmd = [
        sys.executable,
        "-I",
        "-B",
        "-S",
        "-c",
        (
            "import sys;sys.path.insert(0,sys.argv.pop(1));"
            "from pathlib import Path;from pilot import exercise;exercise(Path.cwd(),sys.argv[1])"
        ),
        str(Path(__file__).resolve().parent),
        run,
    ]
    child = subprocess.run(
        cmd, cwd=work, check=True, stdout=subprocess.PIPE, timeout=240
    )
    evidence.append(json.loads(child.stdout))
    print(child.stdout.decode().strip(), flush=True)
first = (work / "first.json").read_bytes()
check(first == (work / "replay.json").read_bytes(), "reproduction")
state = journal.transact()
check(
    state == {"mock-A": (37228, 0), "mock-B": (0, 0), "mock-U": (197058, 162942)},
    "closing balances",
)
report = {
    "results": evidence,
    "sha256": sha(first),
    "identical": True,
    "simulated_state": state,
    "unused": 500000 - sum(sum(v) for v in state.values()),
    "input_storage": "in memory",
    "controller_peak_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    "files_bytes": sum(p.stat().st_size for p in work.iterdir()),
    "allocated_bytes": sum(p.stat().st_blocks * 512 for p in work.iterdir()),
}
with (work / "measurements.json").open("xb") as stream:
    stream.write(serial(report))
print(serial(report).decode())
