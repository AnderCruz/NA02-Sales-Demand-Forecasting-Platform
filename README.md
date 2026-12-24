# Nowa Demand Intelligence

**NA02 — Sales & Demand Forecasting Platform**  
*Probabilistic forecasting, temporal data integrity and auditable retail planning.*

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/) ![Contracts](https://img.shields.io/badge/Data%20contracts-v0.2-166534) ![Development](https://img.shields.io/badge/Status-In%20Development-D97706) ![Engineering](https://img.shields.io/badge/NEDS-v1.1-166534)

Nowa Demand Intelligence is a data engineering and applied machine learning project developed by **Nowa Analytics** to support evidence-based demand planning in grocery retail. It is designed to transform historical sales, product and store information, trading calendars and stock availability into reliable, explainable and reproducible forecasts at SKU–store–day granularity.

The objective is not simply to predict sales, but to build a decision-support platform that connects forecasting science with the practical requirements of demand planners, category managers and retail operations teams.

**Phase 07 and Task 07.02 are In Development.** DS-08 acquisition and real reading remain on **HOLD** under OWN-17. Only synthetic engineering and a retrospective rehearsal have been authorised. There has been no real receipt, model training, predictive evaluation or deployment.

## Contents

- [Business problem](#business-problem)
- [Product vision](#product-vision)
- [Forecasting methodology](#forecasting-methodology)
- [Architecture](#architecture)
- [Data and scientific integrity](#data-and-scientific-integrity)
- [Implementation status](#implementation-status)
- [Technology stack](#technology-stack)
- [Repository structure](#repository-structure)
- [Development environment](#development-environment)
- [Roadmap](#roadmap)
- [Commercial direction](#commercial-direction)
- [Project records](#project-records)

## Business problem

Retailers must decide how much stock to make available across products, stores and future trading days. Historical sales alone can be misleading: stockouts censor observed demand, promotions change purchasing behaviour, seasonal effects vary across categories, and missing observations must not be interpreted as zero sales.

| Challenge | Proposed NA02 response |
| --- | --- |
| Overstock and waste | Forward-looking sales forecasts to support human planning and exception review |
| Stockouts and lost sales | Explicit availability and censoring indicators; no unsupported estimation of latent demand |
| Seasonal and promotional variability | Time-aware features restricted to information available at the forecast cut-off |
| Uncertain future demand | Native-grain probabilistic forecasts and interpretable uncertainty |
| Inconsistent spreadsheets and systems | Versioned data contracts and consistent forecast snapshots across consumption channels |
| Unreliable model comparisons | Matched evaluation cohorts, temporal backtesting and protected holdout evidence |

NA02 initially targets grocery retail in the United Kingdom. Regional retail chains, supermarkets, wholesalers and Brazilian retail operations are potential extensions, subject to local data, calendars, units, rights and commercial validation.

## Product vision

The target product is a batch-first forecasting platform providing:

- Daily forecasts by SKU and store for leads 1–28, with distinct single-day and cumulative 7-, 14- and 28-day views.
- P10, P50 and P90 forecasts at native grain, with coverage and uncertainty explicitly labelled.
- Forecast review, exception management and clear handling of missing, partial or late forecasts.
- A dashboard, CSV export and read-only API sharing one immutable, approved forecast snapshot.
- Provenance, source revisions, model versions, audit evidence and human review controls.

These are **approved design objectives**, not a claim that the forecasting service, UI or API is already operational. The initial scope excludes automatic replenishment, live ERP write-back and autonomous purchasing decisions.

## Forecasting methodology

A staged, evidence-led research programme will establish whether more complex models offer measurable value over simple baselines.

| Stage | Planned approach |
| --- | --- |
| Statistical baselines | Naïve and seasonal-naïve benchmarks; evaluate suitable statistical models |
| Machine learning | Evaluate bounded, global tabular forecasting models, including a LightGBM candidate where justified |
| Deep learning | Mandatory feasibility assessment; implementation only when the data, resources and incremental value justify it |
| Evaluation | Rolling-origin temporal backtesting, matched forecast populations, accuracy, bias, quantile loss and coverage |
| Model selection | Compare against baselines and, for a commercial pilot, matched incumbent forecasts; retain a safe fallback |

Candidate metrics include MAE, RMSE, WAPE, MASE, signed bias, pinball loss and interval coverage, with eligibility, denominators and zero-scale cases made explicit. No model has yet been promoted and no numerical performance claim is made.

### Experimental protocol

The proposed Track A real-data benchmark uses **252 aligned calendar dates**: 140 days of initial history, 56 days of validation and 56 days of final holdout, conditional on source eligibility. Each evaluation block is designed around five weekly origins, with a 28-day forecast horizon. Cohort membership is selected deterministically from the initial training prefix and frozen before inspecting subsequent support. The final holdout is reserved for controlled final evaluation; supplier evaluation records are not authorised.

## Architecture

The following is the approved architectural direction, not an inventory of deployed services.

```mermaid
flowchart TD
    A[Authorised source data] --> B[Bounded intake and provenance]
    B --> C[Canonical contracts and validation]
    C -->|Valid| D[Raw / processed / curated layers]
    C -->|Invalid| Q[Quarantine and quality evidence]
    D --> E[Point-in-time feature pipeline]
    E --> F[Statistical and ML forecasting]
    F --> G[Evaluation and model selection]
    G --> H[Immutable forecast snapshot]
    H --> I[Dashboard]
    H --> J[CSV export]
    H --> K[Read-only API]
    I --> L[Human review and separate audit records]
```

A modular domain layer separates business semantics from source adapters, storage engines, models and serving infrastructure. Batch execution, publication and future serving components are planned around versioned interfaces. The local-first approach avoids premature infrastructure and enables incremental verification before any external deployment.

## Data and scientific integrity

### Canonical contracts v0.2

The accepted synthetic-engineering baseline implements 25 typed structures with JSON Schemas, a field dictionary, Python validators and deterministic fixtures. These cover source scope, manifests, products, stores, assortment, trading days, sales, adjustments, stock, forecast origins and attempts, series, snapshots, comparators and evaluation records.

Key controls verified with synthetic fixtures include:

- Distinguishing observed gross sales from returns, latent demand, censored observations, true zeros, missing values, closed stores and out-of-assortment products.
- Exact decimal representation, explicit units and strict schema versioning.
- Unambiguous UTC cut-offs, daylight-saving-time transitions, retries and deadline chronology.
- Immutable snapshot identity bound to independent receipts and a frozen forecast cohort.
- Frozen evaluation population, actual-value and comparator evidence, preventing selective removal or substitution in the tested contract scenarios.
- Quantile ordering and valid non-negative quantities; aggregated quantiles are not obtained by simply adding individual quantiles.

See the [contract specification](docs/contracts/README.md), [field dictionary](docs/contracts/data-dictionary-v0.2.md) and [JSON Schema catalogue](docs/contracts/schema-v0.2.json). The v0.1 documents are retained as historical drafts. These controls are not a substitute for independent persistent custody, production security or real-source verification.

### Data sources and validation tracks

| Source / track | Scope and current position |
| --- | --- |
| DS-07 | Deterministic synthetic fixtures for engineering and contract verification only |
| DS-08 — FreshRetailNet-LT v1.0 | Conditional Track A candidate. Documentary assessment completed. Transfer on HOLD and source admission pending |
| Track A | Research and engineering demonstrator; scientific conclusions limited to the authorised and qualified evidence |
| Track B | Representative UK retailer shadow pilot; on hold pending a sponsor, appropriate data rights, comparable incumbent forecasts and pilot approval |

The DS-08 candidate has documented normalised observed sales and stockout information. Its units, calendar, actual coverage and temporal availability still need real-data qualification. It must not be represented as UK retailer data or as evidence of commercial predictive performance. No supplier evaluation file, raw source data, protected labels or private client records belong in the repository.

## Implementation status

**Evidence as of 21 December 2026.** Six of fourteen NEDS phases are complete. Phase 06 remains the approved technical baseline. The later README-only commit is retained as a historical documentation change. [OWN-17](docs/project/approvals/NA02_Task07_02_OWN17_Corrective_Approval_v1.0.md) covers only Task 07.02 Corrective Iteration 02.

| Capability | Evidence / status |
| --- | --- |
| Project requirements and architecture | 49 requirements and eight approved architectural decision records |
| Development environment | Recovered isolated CPython 3.12.16 and pip 26.3 for synthetic checks. Original environments preserved |
| Canonical data contracts | v0.2 accepted for synthetic engineering |
| Automated tests | On 21 December 2026, Iteration 01 passed 163 local tests. Iteration 02 passed 196 including 33 new regressions |
| Data source qualification | Task 07.01 completed in the documentary scope |
| Acquisition and integration | HOLD pending whole-file rights, custody, route evidence, fresh independent review and explicit release |
| Real-data EDA and features | Planned |
| Model training, evaluation and promotion | Planned |
| Dashboard, exports, API and MLOps | Planned; no deployed service |
| Commercial validation | Pending; Track B on hold |

The 38 focused tests are part of the original 94. These dated local results cover engineering behaviour only. The [single-operator retrospective proposal](docs/project/current/NA02_DS08_Retrospective_Rehearsal_v1.0.md) was rehearsed using synthetic dates and structural counts. The last 56 dates remained unused. Independent custody and blinded evaluation remain unproven. The [current project status](docs/project/current/PROJECT_STATUS.md) governs further work.

## Technology stack

| Layer | Available or proposed technology | Position |
| --- | --- | --- |
| Language and environment | Python 3.12, Ubuntu WSL2, uv, Git | Verified local development profile |
| Domain and contracts | Python dataclasses, Decimal, enums, datetime, JSON Schema | Implemented in v0.2 |
| Analytics | NumPy, Pandas, scikit-learn | Present in retained environment; scientific model work pending |
| Data access | Parquet, DuckDB 2.0.1 | Recovered isolated reader verified offline with synthetic inputs only |
| Scientific notebooks | Jupyter / IPykernel | Earlier kernel verification is historical. Scientific notebooks planned |
| Testing and quality | Pytest, Ruff | Verified local test tooling |
| Statistical and ML modelling | StatsForecast and LightGBM candidates | Future evaluation and dependency approval |
| Deep learning | PyTorch-based candidates | Conditional future assessment |
| Serving and operations | FastAPI, Streamlit, SQLite, MLOps tooling | Architecture candidates; no implemented production service |

Dependencies are introduced incrementally. The main locked environment is distinct from any separately approved isolated reader profile.

## Repository structure

The following abridged tree reflects the verified Phase 06 baseline, rather than hypothetical future modules.

```text
.
├── config/
│   ├── defaults.toml
│   └── local.example.toml
├── docs/
│   ├── contracts/
│   │   ├── README.md
│   │   ├── data-dictionary-v0.2.md
│   │   └── schema-v0.2.json
│   └── project/
│       ├── approvals/
│       └── current/
├── notebooks/
│   └── README.md
├── src/na02/
│   └── domain/
│       ├── contracts.py
│       ├── inputs.py
│       ├── forecasts.py
│       ├── evaluation.py
│       └── schema.py
├── tests/
│   ├── contract/
│   └── test_scaffold.py
├── AGENTS.md
├── README.md
├── pyproject.toml
├── requirements.txt
└── uv.lock
```

Reusable domain logic belongs in tested Python modules. Notebooks are intended for exploratory analysis, scientific experiments and communication, not as the only implementation of production logic. See [notebook guidance](notebooks/README.md).

## Development environment

The historical Linux x86-64 profile used CPython 3.12.3 on Ubuntu WSL2. That interpreter is unavailable here. Preserve the original `.venv/bin/python` and recovery copies. The checks below require a working original profile. For current synthetic verification use the recovered isolated profiles in the [Iteration 02 handover](docs/project/current/NA02_Task07_02_Corrective_Iteration_02_v1.0.md). Bootstrap and downloads remain outside OWN-17.

[uv.lock](uv.lock) records the retained baseline, development and notebook dependency groups. The project runtime dependency list remains empty. The original [requirements.txt](requirements.txt) records the pre-install inventory.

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

## Roadmap

| Phase | Description | Status |
| --- | --- | --- |
| 01 | Project Definition & Business Case | Completed |
| 02 | Business & Functional Requirements | Completed |
| 03 | Technical Requirements & Feasibility | Completed |
| 04 | System Architecture & Technical Design | Completed |
| 05 | Repository & Development Environment | Completed |
| 06 | Data Foundation & Data Contracts | Completed |
| 07 | Data Acquisition & Integration | In Development |
| 08 | Data Processing & EDA | Planned |
| 09 | Feature Engineering | Planned |
| 10 | Statistical Forecasting Models | Planned |
| 11 | Machine Learning Development | Planned |
| 12 | Deep Learning Assessment & Development | Planned |
| 13 | Model Evaluation & Selection | Planned |
| 14 | Application, MLOps, Deployment & Commercial Readiness | Planned |

Phase 12 requires an assessment, not automatic neural-network implementation. All material changes, data permissions, spending, model promotion, deployment and phase transitions remain subject to Project Owner approval. See the [master plan](docs/project/current/PROJECT_MASTER_PLAN.md).

## Commercial direction

The intended users are demand planners, replenishment analysts, category managers and retail operations leaders. The proposed entry route is a scoped, managed implementation and a shadow-mode forecasting pilot, not an unvalidated self-service SaaS launch. Commercial outcomes such as waste reduction, availability improvements or better working capital must be measured with an agreed baseline and appropriate retailer evidence.

NA02 is also designed to become a component of the wider **Nowa Retail Intelligence** concept:

| Project | Proposed role |
| --- | --- |
| NA02 — Demand Intelligence | Versioned sales and demand forecasts |
| NA03 — Inventory Intelligence | Inventory availability and replenishment decision support |
| NA09 — Supply Chain & Logistics | Supply and distribution planning |

These are separate projects. Their integration, commercial packages, local-market adaptations and deployment require their own implementation and validation.

## Project records

Engineering is governed by the Nowa Analytics Engineering & Development Standard (NEDS v1.1), Accelerated Development Protocol (ADP v1.0) and Notebook Development Standard (NDS v1.0). The workflow combines technical review, documented owner approvals, local implementation, reproducible tests and versioned evidence.

| Record | Reference |
| --- | --- |
| Current status and roadmap | [Status](docs/project/current/PROJECT_STATUS.md) · [Master plan](docs/project/current/PROJECT_MASTER_PLAN.md) |
| Business scope | [Charter](docs/project/current/NA02_Project_Charter_Business_Case_v0.1.md) · [Business requirements](docs/project/current/NA02_Business_Requirements_v0.1.md) |
| Design | [Architecture](docs/project/current/NA02_System_Architecture_and_Technical_Design_v0.1.md) · [ADRs](docs/project/current/ADR_REGISTER.md) |
| Data governance | [Source register](docs/project/current/DATA_SOURCE_REGISTER.md) · [Experimental protocol](docs/project/current/NA02_Experimental_Protocol_Proposal_v0.1.md) |
| Verification | [Testing strategy](docs/project/current/NA02_Testing_and_Quality_Strategy_v0.1.md) · [Traceability](docs/project/current/TRACEABILITY_MATRIX.md) · [Evidence](docs/project/current/EVIDENCE_LOG.md) |
| Approvals | [Owner decisions](docs/project/current/DECISION_REGISTER.md) · [Phase 06 contract acceptance](docs/project/approvals/NA02_Task06_01_Acceptance_Record_v1.0.md) |
| Environment | [Environment handover](docs/project/approvals/NA02_Task05_03_Handover_v1.0.md) · [Skeleton verification](docs/project/approvals/NA02_Task05_04_Handover_v1.0.md) |
| Engineering standards | [AGENTS.md](AGENTS.md) · [NEDS](docs/project/current/NEDS_v1.1.md) · [ADP](docs/project/current/NEDS_Accelerated_Development_Protocol_v1.0.md) · [NDS](docs/project/current/NA_Notebook_Development_Standard_v1.0.md) |

### Licence and data usage

No software licence is asserted in this README: the reviewed baseline contains no repository licence file. The publisher's declared dataset licence is separate from the project's source code and does not itself authorise internal acquisition, redistribution or publication. Follow the approved source register, attribution and retention policies. Do not commit credentials, real datasets, restricted evidence, trained artefacts or protected records without specific authority. Any external release requires a separate rights, security and repository-history review.

---

**Nowa Analytics** · Nowa Demand Intelligence (NA02)  
[ nowaanalytics.com ](https://nowaanalytics.com)
