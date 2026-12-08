# NA02 Architecture Decision Record Register

**Revision** 0.2 · **Date** 2026-12-07 · **Phase** 02 · **Task** 01

No ADR is approved. The following entries reserve decision IDs and record the options implied by the business case. They do not set an architecture, implementation stack, schema or public interface.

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
