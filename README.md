# Nowa Demand Intelligence

NA02 is Nowa Analytics’ sales and demand forecasting project for UK grocery demand planning. The approved design specifies local batch forecasts and a shared projection for a dashboard, CSV exports and a read-only API. Phase 05 is establishing the repository and development environment. Product capabilities remain at the design stage.

## Project records

- [Current status](docs/project/current/PROJECT_STATUS.md) and [phase plan](docs/project/current/PROJECT_MASTER_PLAN.md)
- [System architecture](docs/project/current/NA02_System_Architecture_and_Technical_Design_v0.1.md) and [approved ADRs](docs/project/current/ADR_REGISTER.md)
- [Owner decisions](docs/project/current/DECISION_REGISTER.md), [environment handover](docs/project/approvals/NA02_Task05_03_Handover_v1.0.md) and [skeleton verification](docs/project/approvals/NA02_Task05_04_Handover_v1.0.md)
- [Engineering instructions](AGENTS.md) and [notebook guidance](notebooks/README.md)

## Development environment

The verified target is CPython 3.12 on Linux x86-64, tested with CPython 3.12.3 on Ubuntu WSL2. The existing project interpreter is `.venv/bin/python`. [uv.lock](uv.lock) records the retained baseline, development and notebook dependency groups. The project runtime dependency list remains empty. The original [requirements.txt](requirements.txt) records the pre-install inventory.

Use uv 0.13.13 on your PATH and a locally available CPython 3.12 executable. The verified Linux x86-64 wheel and its SHA-256 are recorded in the handover. Use only the public PyPI index and its official wheel host for an authorised bootstrap. [Official uv distribution](https://pypi.org/project/uv/0.13.13/)

### Check an existing environment

```bash
UV_PYTHON_DOWNLOADS=never uv sync --offline --no-config --no-sources \
  --all-groups --locked --inexact --check --python "$PWD/.venv/bin/python"
.venv/bin/python -I -B -m pip check
.venv/bin/python -I -B -m ruff check --no-cache src tests
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv/bin/python -I -B -m pytest \
  -q -p no:cacheprovider
```

### Reproduce the locked profile

Run bootstrap only after separate approval for installation. From the repository root, the following commands create a new, isolated profile. The first command installs the locked wheels and supplies the pinned build backend. The second builds only the local editable project offline, using that backend. The documented sequence reproduces the profile exercised in Task 05.03. Task 05.04 ran offline checks against the retained profiles.

```bash
export UV_PROJECT_ENVIRONMENT="$PWD/.venv-verify"
export UV_PYTHON_DOWNLOADS=never
export UV_CONCURRENT_DOWNLOADS=4 UV_CONCURRENT_INSTALLS=4 UV_CONCURRENT_BUILDS=1
test ! -e "$UV_PROJECT_ENVIRONMENT"
python312="$(command -v python3.12)"
uv sync --no-config --no-sources --locked --all-groups \
  --no-build --no-install-project --default-index https://pypi.org/simple \
  --python "$python312"
uv sync --offline --no-config --no-sources --locked --all-groups \
  --no-build-isolation --python "$python312"
uv sync --offline --no-config --no-sources --locked --all-groups --check \
  --python "$python312"
```

For an independently authorised in-place installation, target the existing `.venv` with `--inexact` throughout. That profile retains pip outside the lock. The `baseline` and `dev` groups are selected by default. `--all-groups` also selects the optional `notebooks` group.

[Default settings](config/defaults.toml) describe the local CPU-first profile. [Local path examples](config/local.example.toml) and [.env.example](.env.example) provide empty placeholders for approved external Linux storage. Keep actual paths, credentials, datasets and generated outputs outside the versioned working set.

Track A covers demonstrator evidence using separately authorised inputs. DS-08 remains conditional. Track B, the UK commercial validation track, remains on hold pending representative retailer data and rights.
