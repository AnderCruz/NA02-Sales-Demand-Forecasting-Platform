# NA02 System Architecture & Technical Design

**Product** Nowa Demand Intelligence · **Revision** 0.1 · **Date** 2026-12-08 · **Phase** 04 · **Task** 01  
**Lifecycle** In Development · **Design disposition** Proposed for technical review and Project Owner approval

## 1. Design decision and scope

Design a **local modular Python application with scheduled CPU batch runs, immutable forecast snapshots and one shared query service**. Use one repository and coherent domain ports, with a separate batch process, forecast service and thin local dashboard process. Training/evaluation is out of the publication path. SQLite catalogues control publication and durable reviewer events, while Parquet holds analytical snapshots. No second implementation of forecast calculations in the dashboard or exporter. This is an architecture choice submitted for approval, not an environment or deployment result.

| Scope | Product and evidence boundary |
|---|---|
| Track A workflow | Authorised synthetic fixture or sample exercises review, delivery, cut-offs, permissions, replay and recovery. No fixture or source yet authorised merely by this design. |
| Track A predictive | Prefer DS-08 only after separate, bounded authorisation and documented suitability. Output is a benchmark normalised-sales target. A shorter-horizon or workflow-only evidence claim is a disclosed qualification result. Approved core product behaviour is retained. |
| Track B UK pilot | HOLD pending named buyer/data steward, representative authorised UK data, valid incumbent vintages, operating/security gates and separate approvals. This differs from the local demonstration. |
| Integration | Stable semantic interfaces for NA03 and NA09, and optional NA14 reuse subject to later discovery. Consumers receive scoped snapshots and compatibility metadata. They cannot read or change private NA02 storage. No wholesale platform, automated purchasing, inventory optimisation or ERP writeback. |

Read this design with the [approved FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md), [data/forecast design](NA02_Data_and_Forecast_Design_v0.1.md), [serving contract](NA02_Serving_and_Publication_Design_v0.1.md), [security/operations](NA02_Security_and_Operations_Design_v0.1.md), [ADR collection](NA02_Phase04_ADR_Collection_v0.1.md) and [test strategy](NA02_Testing_and_Quality_Strategy_v0.1.md).

## 2. System context

```mermaid
flowchart LR
  P["Planner or reviewer"] -->|Forecast review| N["NA02"]
  F["Authorised batch provider"] -->|Scoped vintages| N
  O["Operator and steward"] -->|Approvals and status| N
  N -->|Read-only, versioned contract| C["Future NA03 and NA09"]
```

An approved tenant can provide batch sales/calendar, available promotion and status snapshots. In Track B retain retailer-supplied comparator evidence; Track A uses no invented comparator as UK evidence. Forecast delivery uses a common scoped contract. A reviewer can create a separate disposition event while preserving the forecast. Secret delivery, owner identity and deployment are out-of-band governance matters. The local design is for the owner workstation, not a secure shared retailer environment.

## 3. Alternatives and selected design hypothesis

| Criterion | Local modular batch (proposed) | Separated local services | Managed remote batch/services |
|---|---|---|---|
| Maintainability | One source tree and dependency direction with separate entry points, domain-level test seams and few infrastructure pieces. | Can isolate teams/deployments at cost of more runtime config, version coordination and network debugging. | Managed primitives reduce some ops, but add IAM, region, service costs, infra updates and governance overhead. |
| Access and isolation | Single-owner WSL trust boundary and fail-closed scoped app roles. Separate root/credentials per track. Five reader sessions are a test profile, not independent security tenants. | OS service identities and a service DB can harden separation if needed. More exposed interfaces to configure. | Can support enforceable network/service isolation, restricted PII access, signing and backup. Requires formal design and permitted hosting. |
| Reference load/latency | 1,000 series ×28, five readers, projected snapshots; no long-running reader touches mutable forecast data. Actual SLA not tested. | Central service DB may help concurrent transactional review/control writes. No evidence justifies that complexity yet. | Scales if measured needs exceed local; network and runtime affect p95 and costs. No entitlement or price is assumed. |
| Reuse, recovery and cost | Stable API/CSV contract, last valid snapshot and local backup/recovery drill. Initial paid infra not in scope. Single-host loss remains meaningful. | Stronger restart/isolation, duplication and failover possible, with publish consistency across services more complex. | Durable off-host copies/manifests and orchestrator possible; regulatory/ops/support and spend must be approved. |
| Decision | Develop local design hypothesis. | Defer unless admission-controlled workload, multi-writer audit, tenant role separation or independent lifecycle requires it. | Defer to a named sponsor and validated economics/operating evidence. |

Continuous/streaming inference is rejected for this reference workload: the product is day-ahead/grocery-planning with a published decision deadline; streaming would complicate feature correctness, history and consistent snapshots. Measured multi-tenant or latency work might justify re-evaluation through ADR-01/03/08.

## 4. Component view and dependency direction

```mermaid
flowchart TD
  J["Batch CLI and orchestrator"] --> D["Data and feature modules"]
  D --> M["Forecast and scoring modules"]
  M --> P["Publication command"]
  P --> S["Immutable snapshots and catalogue"]
  U["Dashboard and CSV client"] --> A["Scoped forecast query API"]
  A --> S
  U --> R["Review command service"]
  R --> W["Separate review and audit ledger"]
  A -->|Audit port| W
```

| ID | Responsibility and dependency | Inputs, outputs and test seam |
|---|---|---|
| C01 | Batch/CLI coordinator validates configuration, scope and lease; delegates to adapters and services. | Planned operations for validate/run/evaluate/infer/publish/diagnose. Only approved, scheduled or explicitly requested scope. Clock, process identity, storage and publish ports substitute in tests. |
| C02 | Source adapters and canonical validation. Adapters know external formats. Domain uses canonical data only. | Accepted input vintages, rejected/quarantined summaries, manifests and coverage. Synthetic field mappings only under separate authorisation. |
| C03 | Temporal data and feature services. Owns eligibility/calendar/missingness, training/calibration and serving feature paths. | Approved as-of selection and feature/label manifests. Time selection and reproducible filters tested separately from providers and file readers. |
| C04 | Model adapter, training/experiment runner and evaluation. Algorithms sit behind baseline/train/predict interfaces. | Per-fold artefacts, scores and eligibility. Explicit seed, runtime profile and data/config IDs. Final holdout is a restricted evaluator dependency. |
| C05 | Scheduled inference/fallback plus snapshot validation/publication. One logical publisher per deployment. | Immutable forecast/metadata/scope manifests, signed-off promotion reference, validated order/state. Catalogue transaction and FS seam tested under injected interruption. |
| C06 | Query catalogue and serving. API owns scoped query rules; same backend projections for dashboard and CSV. | Read-only forecast resources, statuses, paginated/filterable scoped rows; change/version ledger. Reader and identity provider ports separable. |
| C07 | Dashboard workflows and CSV discussion; separate review command writes. | Drill-downs, filters, risk explanations, alerts and accessible table. Review ledger references immutable snapshot/task keys. Does not own logical forecast values. |
| C08 | Provenance, review/audit records and operations. Domain writes minimal events through restricted port. | Audit, attempt outcome, monitoring evidence and restore bundles. Append-only at application level, access/retention managed and backed up. |

Domain types and policies depend on no database, vendor, UI or scheduler. Service layers consume explicit ports. Composition root wires clock, credentials, repository, models and feature contracts. API handlers, CLI and dashboard adapters depend inward and do not import each other's persistence. Serving never invokes training. Shared semantics do not imply shared writable objects across tracks.

## 5. CLI, scheduling, configuration and failures

- **Scheduling.** First phase of product execution uses an explicitly approved CLI run; later a local schedule supplies issue date, planned source cut-off and decision deadline, in a configured business timezone. A sleeping workstation records a missed attempt, or a next-start reconciliation records the missed due slots. Input availability does not change the issue clock. An OS scheduler is a replaceable external adapter, chosen at implementation review. A per-deployment writer lock and unique slot/operation keys prevent concurrent publication races. The coordinator exits with a documented task result; no automatic remote orchestration is implied.
- **Config.** Record non-secret default policy → approved environment profile → approved task override. Authorised flags cannot widen tenant/source/permission bounds. Validate the resolved configuration before any work. Treat WSL paths, timezone, active scope, schedule, caps, stale window, semantic versions and threshold profile as explicit. Stamp a version and redacted config hash in artefacts. Resolve credentials through a restricted runtime mechanism, never logging them or including them in config hashes.
- **Error taxonomy.** Policy/configuration failure, schema/contract violation, source unavailable/late, insufficient scope/evidence, transient I/O/service busy, replay conflict, integrity failure and unexpected internal error have versioned classes. Validation/security/integrity fail closed or isolate validated scope under approved policy. A transient retry is bounded and only considered if the cause is known safe. Record distinct attempt IDs and status. Retain causality in an operational log without tenant product names, free text, credentials, raw rows or caller-supplied paths.
- **Tool roles.** A controlled source adapter records source and rights evidence; no application component has generic permission to fetch new datasets. Local dashboard and CSV clients cannot inject model parameters, mutate forecast data or write into a retailer system. Out-of-band role and promotion events are authorised and audited.

## 6. Technology choice, capacity and design checks

Propose WSL Ubuntu and **Python 3.12 CPU** with a per-project virtual environment; DuckDB over Parquet for projection/local scans; SQLite for transactional control and review; Pandas as bounded adapter; deterministic statistical baseline plus StatsForecast candidate, then one bounded LightGBM quantile challenger if approved; FastAPI for read path and thin Streamlit dashboard subject to WCAG workflow test, with accessible simple web forms/tables as fallback. Verify venv and lock mechanism later. Defer Polars or Pandera extras, MLForecast, full MLflow, GPU and optional DL dependencies by demonstrated need. Separate optional DL dependency group or environment, mandatory Phase 12 methodology review, no training assumed. DuckDB read patterns and spilling require actual measurement, especially if a join, sort and window are combined. [DuckDB concurrency](https://duckdb.org/docs/2.0/connect/concurrency) · [DuckDB tuning](https://duckdb.org/docs/2.0/guides/performance/how_to_tune_workloads) · [MLflow tracking](https://mlflow.org/docs/latest/ml/tracking/).

Owner-reported context: WSL Ubuntu 24.04.4, i7-11800H 8 physical cores/16 threads, 15 GiB WSL RAM, RTX 3050 with 4 GiB VRAM and Python 3.12.3. Docker and uv were not found on the reported WSL PATH. Verify interpreter, ABI, glibc, WSL/host available memory and Windows backing-volume capacity at Phase 05 and before large acquisitions or fits. The reported filesystem free space does not guarantee equivalent Windows VHD space. Use approved 10–20/100/500/1,000-series progression, 28,000 forecast rows, five readers, four CPU workers as a starting envelope, 6 GiB desired peak and 8 GiB stop/reduce or sustained swap pressure. Storage reserve 10–20 GiB, optional GPU work scoped to a 3 GiB envelope after validation. Do not perform full-panel dense lead expansion. Record combined peak memory and spilling before increasing cohort. Make phase costs explicit: Phase 03 real-data MVP estimate 120–188 hours (6–9.4 active weeks at 20 hours/week), original 6–10 weeks and £150–500 direct planning reference. Working assumption is existing hardware and locally installed approved components later. Paid hosting is not selected. Any actual cost/effort must be reviewed after measured scale and source rights; these are estimates only. [Phase 03 resources](NA02_Resource_Cost_and_Effort_Estimate_v0.1.md).

## 7. Acceptance boundaries

Authority for datasets, optional weather, latent demand, revenue, probabilistic aggregates, model promotion, production hosting and commercial activity remains separate. No architectural component is implemented. No local benchmark, achieved NFR or verified recovery is represented. Phase 05 takes an approved design and repository handover only after technical review and owner gate. Remaining work and exact scope are in the [repository proposal](NA02_Repository_and_Phase05_Codex_Handover_v0.1.md) and [Task 01 handover](NA02_Phase04_Task01_Handover_v0.1.md).
