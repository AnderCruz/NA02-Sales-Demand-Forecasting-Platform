# NA02 Architecture Decision Record Register

**Revision** 0.5 · **Date** 2026-12-08 · **Phase** 04 · **Task** 01

Historical proposal-stage note: no ADR was approved at that time. The following entries reserve decision IDs and record the options implied by the business case. They do not set an architecture, implementation stack, schema or public interface.

| ID and title | Context and problem | Decision and alternatives | Consequences and evidence needed | Status |
|---|---|---|---|---|
| ADR-01 — Batch or real-time forecast delivery | A regional planner needs a forecast ahead of an agreed cut-off. Timeliness, extract frequency and failure tolerance are unverified. | Decision deferred. Evaluate a local-first batch path, managed batch and streaming/real-time against a verified workflow. | Batch may lower cost and onboarding effort; latency or freshness demands can rule it out. Need requirements, cut-off and failure/recovery evidence, infrastructure cost and access review. **PO-NA02-003**. | Proposed topic for Phases 03–04 |
| ADR-02 — Versioned forecast outputs and reuse | Dashboard, CSV and read-only API need aligned forecast semantics; NA03 and NA09 are future consumers. | Decision deferred. Evaluate a common versioned forecast representation with export/API views, independent surface formats, and export-only demonstrator option. | Shared semantics require stable grain, target and version definitions, quantile and missingness behaviour, compatibility tests and a governed security boundary. **PO-NA02-002–003**. | Proposed topic for Phase 04 |
| ADR-03 — Core application composition | Separate data, forecast and delivery concerns without operational complexity disproportionate to an early customer scope. | Decision deferred. Compare modular single deployment, separate worker/UI components and managed platform only where requirements justify them. | Need measured data volume, resource estimates, failure isolation, maintainability, dependencies/licences and deployment constraints. No technology or dependency selected. | Proposed topic for Phases 03–04 |

Actual ADRs should record dated owner evidence, consequences and rejected options after the relevant approved task. The need for data rights and phase approval is described in the [decision register](DECISION_REGISTER.md).

## Phase 02 requirements constraints on reserved ADRs

No architecture decision has been taken in Phase 02. These constraints update the evidence needed to decide the previously reserved topics.

| ADR | New requirements evidence | Pending design work |
|---|---|---|
| ADR-01 | Proposed daily cut-off and immutable publication record, latency/freshness profile, graded fallback and recovery in FR-03/08 and NFR-05–09. TR-F03 favours a local, batch-first demonstration. | Phase 03 confirms data timing, load and direct cost. Phase 04 selects a delivery design after comparing trade-offs under the agreed constraints. |
| ADR-02 | Shared target/grain, lead/path/point definitions, status and provenance, versioned read-only forecast retrieval, CSV/dashboard parity and future NA03/NA09 compatibility in FR-01–06/12–16. | Phase 04 chooses version/compatibility boundary and surface design. Phase 06 checks contract field definitions and invalid cases. |
| ADR-03 | Segregated access, separate review metadata, audit and recovery intent in FR-11 and NFR-01–03/09/12. | Phase 03 measures/estimates representative scope, before Phase 04 compares composition and security options. |

Consult [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) and the [MVP Backlog](NA02_MVP_Backlog_v0.1.md).

## Phase 03 proposed design topics

| ADR | Direction proposed, alternative and rationale | Evidence still required / lifecycle |
|---|---|---|
| ADR-01 | Compare local scheduled batch/streamed or managed alternatives. Local trial addresses approved volumes and retains simpler failure surface. | Phase 04 design and later timing/reliability measurements. Proposed. |
| ADR-02 | One versioned forecast representation and read-only views vs separate surface formats. Prefer shared provenance, tenant, SKU-store-date and quantile semantics. | Phase 04 interface design and Phase 06 schema/compatibility proof. Proposed. |
| ADR-03 | Modular local runner and distinct consumption/audit responsibilities vs independent network services. Limit concurrency to immutable catalogue/reader views. | Phase 04 decisions, threat model, tests and recovery. Proposed. |
| ADR-04 | Compare WSL Python 3.12 CPU + venv and exact environment lock, with optional uv vs approved alternative Python/lock. Isolate optional DL runtime. | Phase 04/05 upstream licence/ABI/lock and actual imports. Proposed. |
| ADR-05 | Compare projected Parquet/DuckDB with in-memory-only frames or a service DB. Use immutable snapshots and single logical publisher to control memory/retry and parity. | Verify disk backing, reject late replacements and test scoped serving under the reference load. Proposed. |
| ADR-06 | Compare deterministic fixtures + authorised LT for distinct evidence, with 50K reduced-scope fallback. Use separate live cutoff and fixed-label vintage before any Track B outcome claims. | Owner decides source scope separately; Phase 06/09 versioned eligibility and provenance proof. Proposed. |

Historical proposal-stage note: no ADR was approved at that time. See [technology assessment](NA02_Technology_and_Compatibility_Assessment_v0.1.md) and [protocol proposal](NA02_Experimental_Protocol_Proposal_v0.1.md).

## Phase 04 decision-ready collection

| ADR | Proposed decision | Owner candidate |
|---|---|---|
| ADR-01 | Local scheduled batch + thin read service. | PO-NA02-019 |
| ADR-02 | Stable target-aware snapshot/contract across dashboard, CSV, API and future projects. | PO-NA02-019 |
| ADR-03 | Role-scoped review writes separate from publication, protected local runtime boundaries. | PO-NA02-020 |
| ADR-04 | Minimal CPU-first Python/WSL core, pinned after validation, optional DL isolated. | PO-NA02-022 |
| ADR-05 | Parquet/DuckDB read path and SQLite controlled manifest commit, single writer. | PO-NA02-019 |
| ADR-06 | Source-independent controlled qualification and independently proven tracks. | PO-NA02-021 |
| ADR-07 | As-of baseline then frozen audit, measurable challengers and human promotion. | PO-NA02-021 |
| ADR-08 | Local deployment first, future commercial tenancy separately gated. | PO-NA02-020 |

All eight Phase 04 decisions are Approved under OWN-04, subject to TR4-F01–F05. Historical proposal entries above are retained. Context, competing alternatives, consequences and evidence/verification gates are in the [ADR collection](NA02_Phase04_ADR_Collection_v0.1.md). Underlying historic rows are preserved above.

Current disposition: ADR-01–08 approved on 2026-12-08; [closure](NA02_Phase04_Closure_v1.0.md) controls. OWN-05 adds root notebooks/ to repository layout without replacing an ADR.
