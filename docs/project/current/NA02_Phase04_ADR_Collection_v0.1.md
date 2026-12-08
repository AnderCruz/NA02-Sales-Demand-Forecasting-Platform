# NA02 Phase 04 ADR collection

**Revision** 0.1 · **Date** 2026-12-08 · **Phase** 04 · **Task** 01  
All eight records are **Proposed**. The [ADR Register](ADR_REGISTER.md) remains the indexed decision record. Related Project Owner decisions PO-NA02-019–024 are proposals; prior feasibility approvals did not select binding architecture.

## ADR-01 — Daily batch orchestration (Proposed)

**Context.** Business-day horizon and deadline, owner workstation, five-reader test profile, one publication writer.  
**Options.** Local one-repository batch/CLI with thin processes; separated local worker/services; continuous/managed pipeline.  
**Proposed decision.** WSL CPU-first batch with OS scheduler option, injectable clock, immutable slot and separate read service, record replay and misses.  
**Consequences and risks.** Lower starting cost/dependency complexity, explicit temporal evidence and reproducible failures. Single owner/host, no automatic HA, OS scheduling/sleep and resource limits need verification. Real-time not justified by current demand.  
**Evidence/gate.** C01–08 and S01, [architecture](NA02_System_Architecture_and_Technical_Design_v0.1.md), T03/T07/T08/T17. Reassess if measured throughput or operating conditions cannot satisfy approved requirements.

## ADR-02 — Shared immutable contract (Proposed)

**Context.** Approved dashboard, CSV and API plus later NA03/NA09/NA14 reuse without earlier integration.  
**Options.** Shared snapshot and projection; separate delivery models; shared mutable embedded tables.  
**Proposed decision.** Versioned logical read API, pinned snapshot and scoped common query projection for UI/CSV/API. Cursor scope and compatibility policies and explicit target/normalisation metadata.  
**Consequences and risks.** Reproducible cross-channel values and portability. Projection/pagination overhead and compatibility/version design needed. Use review ledger for checked human actions only. Separate delivery models risk drift; shared writes increase concurrency and integrity burden.  
**Evidence/gate.** S02–04, T09–T14, [serving](NA02_Serving_and_Publication_Design_v0.1.md). Final contract version and measurement later.

## ADR-03 — Runtime boundaries and secured human review (Proposed)

**Context.** Staff need review/audit state without editing immutable forecasts. Track A and B separation with restricted PII.  
**Options.** Modular package with CLI and thin service/UI, scoped permissions and separated private review store; distributed services and service identities now; UI-only direct file access.  
**Proposed decision.** Thin local query/auth facade plus separate role-bound review command path/ledger. OS writes and publications controlled, local auth only under single-owner trust. No shared demo/commercial workspace.  
**Consequences and risks.** Separates operational actions from immutable forecast, practical local setup. OS owner still trusted, privilege escalation/cross-scope disclosure tested. UI-only architecture misses API/access parity; multi-service security burden premature.  
**Evidence/gate.** O01–03, T11/T14/T15/T16, [security and operations](NA02_Security_and_Operations_Design_v0.1.md). Stronger commercial identity requires separate design.

## ADR-04 — CPU core environment and dependency control (Proposed)

**Context.** Owner-reported WSL x86-64 24.04, Python 3.12, i7, 15 GiB RAM, RTX 3050 4 GiB, uv/Docker as yet unavailable in WSL.  
**Options.** Minimal versioned per-project venv and verified optional lock manager; Windows-native or Docker-first; one heavy CPU/GPU environment.  
**Proposed decision.** WSL/Python 3.12 CPU, exact pinned as measured after Phase 05 approval, test tool chain first, analytics/transport dependencies deferred by need. Separate heavy optional DL/GPU dependency group/runtime.  
**Consequences and risks.** Aligns with operator work and avoids early install/runtime bulk. ABI/venv/driver/backing storage, notices and real availability unknown. Flexible lock tool selection as measured; alternative only with owner review.  
**Evidence/gate.** [Phase 03 technology](NA02_Technology_and_Compatibility_Assessment_v0.1.md), T17 and [Phase 05 handover](NA02_Repository_and_Phase05_Codex_Handover_v0.1.md). No measured runtime or version selected now.

## ADR-05 — Snapshot storage and commit authority (Proposed)

**Context.** Publication must survive partial writes and preserve on-time evidence. Avoid mutable DuckDB contention.  
**Options.** Immutable Parquet/DuckDB read with SQLite control; single mutable transactional DB for analytical output and events; object store/catalogue now.  
**Proposed decision.** Parquet snapshots and projected DuckDB reads. Same-volume stage and durable name, followed by single SQLite metadata/pointer/audit transaction. Separate review ledger, authority checks and explicit read pin.  
**Consequences and risks.** Durable logical visibility and scoped filtering, without extra infra. FS and DB cannot have a shared atomic commit; file-first ordering and ignored orphans make the boundary explicit; corruption blocking and backup evidence required. Remote storage requires redesigned conditional publication.  
**Evidence/gate.** P04-W01–02 and S01, T07–09/T18. Verify on actual WSL same-volume backing, fail/replay and read parity before claiming implementation.

## ADR-06 — Rights and independent qualification (Proposed)

**Context.** DS-08 rights/actual suitability unresolved, market evidence separate, and novelty versus proof.  
**Options.** Approved fixture plus qualified DS-08; short DS-09 or other separately approved data; fixture only; unauthorised common challenge access.  
**Proposed decision.** Source-independent adapter and restricted qualification after explicit train-only limits and governance. Use approved synthetic fixture for workflow, separate LT evidence where validated. No unauthorised data or eval access.  
**Consequences and risks.** Honest split between empirical and product-mechanics evidence, long-horizon claim contingent on support. Unknown benchmark scale, actuals vintages and normalised values delimit results. Fallback narrowing evidence must not silently reduce agreed product behavior.  
**Evidence/gate.** D01–03, T01–04/T20, [source register](DATA_SOURCE_REGISTER.md). Gate remains source approval then contract/acquisition validation.

## ADR-07 — Baselines, measurement and promotion gates (Proposed)

**Context.** Retrospective metrics, on-time primary inventory, late fixes and pilot actual vintages must remain distinct.  
**Options.** Deterministic/simple baseline and measured challengers on frozen protocol with human promotion; automatically promote by one score; always run deep model/online retrain.  
**Proposed decision.** Time/vintage-valid baseline first, bounded candidate CPU quantile fits, mandatory Phase 12 DL assessment conditional on benefit/footprint, human approved final model promotion and monitored drift/rollback. P50 as point, same-target comparable scoring and no summed marginal quantiles or automatic model selection.  
**Consequences and risks.** Reduced leakage and hidden changes, but additional governance/evaluator custody. Dynamic production improvement remains a later experiment. Release only when paired coverage, status, bias/calibration and role tests support.  
**Evidence/gate.** F01/F02, O04, T03–T06/T19/T20. Freeze Phase 09, audit Phase 13 and record model approval before promoted inference.

## ADR-08 — Local deployment then separately gated retailer hosting (Proposed)

**Context.** Owner demo scope and Track B service/controls are not the same. Need path for later commercial viability.  
**Options.** Loopback/local and tested backups, separated local services with stronger controls, managed retailer pilot after business approval.  
**Proposed decision.** Complete local design with loopback/restricted storage, documented backup/recovery; defer hosts and tenancy contracts until buyer rights, measured load, security and support costs. 
**Consequences and risks.** Minimal initial expenditure and auditable failure handling under bounded fault model. Whole-host RPO and stronger isolation future work. Access scope, UK privacy obligations and retention assessed before future pilot.  
**Evidence/gate.** O01–05, T15–T18/T20, [operations](NA02_Security_and_Operations_Design_v0.1.md). Explicit later deployment/Track B approval.

Phase 04 compares and proposes, independent review and owner decide. The architecture, source authorisation, final model and external deployment are distinct decisions.
