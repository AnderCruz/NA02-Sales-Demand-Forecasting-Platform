# Nowa Demand Intelligence

NA02 is Nowa Analytics’ sales and demand forecasting project for UK grocery demand planning. The approved design specifies local batch forecasts and a shared projection for a dashboard, CSV exports and a read-only API. The Project Owner closed Phase 05 under OWN-11. Phase 06 implements and verifies draft data contracts using synthetic engineering fixtures.

## Project records

- [Current status](docs/project/current/PROJECT_STATUS.md) and [phase plan](docs/project/current/PROJECT_MASTER_PLAN.md)
- [System architecture](docs/project/current/NA02_System_Architecture_and_Technical_Design_v0.1.md) and [approved ADRs](docs/project/current/ADR_REGISTER.md)
- [Owner decisions](docs/project/current/DECISION_REGISTER.md), [environment handover](docs/project/approvals/NA02_Task05_03_Handover_v1.0.md) and [skeleton verification](docs/project/approvals/NA02_Task05_04_Handover_v1.0.md)
- [Canonical data contracts](docs/contracts/README.md)
- [Engineering instructions](AGENTS.md), [notebook guidance](notebooks/README.md) and [OWN-11 and Phase 05 closure](docs/project/approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md)

## Development environment

The verified target is CPython 3.12 on Linux x86-64, tested with CPython 3.12.3 on Ubuntu WSL2. The existing project interpreter is `.venv/bin/python`. [uv.lock](uv.lock) records the retained baseline, development and notebook dependency groups. The project runtime dependency list remains empty. The original [requirements.txt](requirements.txt) records the pre-install inventory.

Use the verified uv 0.13.13 executable at `.local/task-05.03/tools/uv` with a locally available CPython 3.12 executable. If using a PATH alternative, verify its official provenance and version before use. The Linux x86-64 wheel and its SHA-256 are recorded in the handover. Use the public PyPI index and its official wheel host for an authorised bootstrap. [Official uv distribution](https://pypi.org/project/uv/0.13.13/)

### Check an existing environment

```bash
uv_bin="$PWD/.local/task-05.03/tools/uv"
"$uv_bin" --version
UV_PYTHON_DOWNLOADS=never "$uv_bin" sync --offline --no-config --no-sources \
  --all-groups --locked --inexact --check --python "$PWD/.venv/bin/python"
.venv/bin/python -I -B -m pip check
.venv/bin/python -I -B -m ruff check --no-cache src tests
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv/bin/python -I -B -m pytest \
  -q -p no:cacheprovider
```

### Reproduce the locked profile

Run bootstrap only after separate approval for installation. From the repository root, the following commands create a new, isolated profile. The first command installs the locked wheels and supplies the pinned build backend. The second builds only the local editable project offline, using that backend. The documented sequence reproduces the profile exercised in Task 05.03. Task 05.04 ran offline checks against the retained profiles.

```bash
(
  fail() { printf '%s\n' "$1" >&2; exit 1; }

  project_root="$(pwd -P)" || fail 'Cannot determine the project root.'
  [[ -f pyproject.toml && -f uv.lock ]] || fail 'Run from the NA02 repository root.'
  target="$project_root/.venv-verify"
  [[ ! -e "$target" && ! -L "$target" ]] || fail 'The verification destination already exists.'

  python312="$(command -v python3.12)" || fail 'Python 3.12 is unavailable.'
  "$python312" -I -B -c 'import sys; raise SystemExit(sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 12))' \
    || fail 'The selected interpreter must run CPython 3.12.'

  uv_bin="$project_root/.local/task-05.03/tools/uv"
  if [[ ! -x "$uv_bin" ]]; then
    uv_bin="$(command -v uv)" || fail 'The verified uv executable is unavailable.'
  fi
  [[ -f "$uv_bin" && -x "$uv_bin" ]] || fail 'uv must resolve to an executable file.'
  uv_version="$("$uv_bin" --version)" || fail 'Cannot read the uv version.'
  [[ "$uv_version" == 'uv 0.13.13' || "$uv_version" == 'uv 0.13.13 '* ]] \
    || fail 'NA02 requires uv 0.13.13 for the verified profile.'

  export UV_PROJECT_ENVIRONMENT="$target" UV_PYTHON_DOWNLOADS=never \
    UV_CONCURRENT_DOWNLOADS=4 UV_CONCURRENT_INSTALLS=4 UV_CONCURRENT_BUILDS=1 \
    || fail 'Cannot set the isolated environment and resource limits.'
  unset UV_INDEX UV_DEFAULT_INDEX UV_INDEX_URL UV_EXTRA_INDEX_URL UV_FIND_LINKS \
    || fail 'Cannot clear inherited package sources.'
  "$uv_bin" sync --no-config --no-sources --locked --all-groups \
    --no-build --no-install-project --default-index https://pypi.org/simple \
    --project "$project_root" --python "$python312" || fail 'Locked wheel installation failed.'
  "$uv_bin" sync --offline --no-config --no-sources --locked --all-groups \
    --no-build-isolation --project "$project_root" --python "$python312" || fail 'Local editable build failed.'
  "$uv_bin" sync --offline --no-config --no-sources --locked --all-groups --check \
    --project "$project_root" --python "$python312" || fail 'Locked environment verification failed.'
)
```

For an independently authorised in-place installation, target the existing `.venv` with `--inexact` throughout. That profile retains pip outside the lock. The `baseline` and `dev` groups are selected by default. `--all-groups` also selects the optional `notebooks` group.

[Default settings](config/defaults.toml) describe the local CPU-first profile. [Local path examples](config/local.example.toml) and [.env.example](.env.example) provide empty placeholders for approved external Linux storage. Keep actual paths, credentials, datasets and generated outputs outside the versioned working set.

Keep at least 20 GiB free on the physical volume backing WSL. This headroom covers temporary work, cache growth and recovery. The scaffold records the floor in configuration and tests. Operational checks still measure actual free space before work.

Track A covers demonstrator evidence using separately authorised inputs. DS-08 remains conditional. Track B, the UK commercial validation track, remains on hold pending representative retailer data and rights.
