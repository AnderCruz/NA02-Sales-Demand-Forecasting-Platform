# NA02 NEDS v1.1 Compliance Record

**Revision** 1.2 · **Date** 2026-12-08 · **Phase** 05 · **Activity** Finalisation

This record assesses the Phase 01 documentation against the mandatory standard. Evidence of a plan is limited to planning. Requirements outside this task remain applicable in the authorised later phases. No exceptions or waivers are approved.

| NEDS section | Applicability and supporting evidence | Gap or follow-up |
|---|---|---|
| 1 — Purpose and scope | Applies. Charter sets a business and engineering scope for UK grocery. **IN-01, IN-02**. | A professional product is an objective. No implementation evidence. |
| 2 — Professional engineering principles | Planning applies. Reproducibility, simple scope, security, reliability and business measures are in Charter and registers. | Prove modularity, scale and reliability in design and delivery. |
| 3 — Project governance and methodology | Applies directly. Ten elements, single task, lifecycle status, gate criteria, evidence log and approval trail. **QA-01–QA-03**. | AC09 passed under TR-REVIEW-01 and OWN-01; subsequent phase gates remain mandatory. |
| 4 — Software architecture and engineering | Architecture deferred. ADR Register enumerates decision context and options. | Specs, data flow, threat model and decisions need Phase 04 evidence. |
| 5 — Programming and code quality | Future implementation scope. No project source code or product test files created. | Apply after Phase 05 and show executed verification. |
| 6 — Data engineering and management | Business-feasibility risks identified in Charter and Data Source Register. | Inspect authorised samples, licences, contracts, metadata, validation and lineage in later phases. |
| 7 — Data science and ML engineering | Proposed target, entity, horizon, baseline, leakage and evaluation in Charter. **EXT-17**. | Approve protocol and demonstrate baseline, comparative evaluation and model selection later. |
| 8 — Deep Learning engineering | Mandatory assessment preserved in Phase 12. | Implementation depends on comparable evidence and a justification of cost and fit. |
| 9 — Explainability and interpretability | Planner-facing explanation and lineage proposed. | Select and validate model-appropriate explanation methods during model and application work. |
| 10 — Testing and quality assurance | Phase-appropriate Markdown, evidence and arithmetic checks. **QA-01–QA-03**. | Automated product/data/model/CI test results apply when corresponding components exist. |
| 11 — MLOps and model lifecycle | Future operational requirements map to model phases and Phase 14B. | Versioned experiments, lifecycle, monitoring and recovery need real artefacts and tests. |
| 12 — API and applications | Planned read-only outputs and interactive use cases. | Confirm and approve contracts, security and acceptance tests before claiming features. |
| 13 — Cloud, containerisation and deployment | Deferred; approved operating protocol controls cost and provisioning. | Evidence of suitable architecture, actual deployment and operational validation needed where authorised. |
| 14 — Security and reliability | Initial minimisation, access, rights and audit considerations. **EXT-05–06**. | Validate pilot applicability, design, contracts, access and handling before real use. |
| 15 — Version control and repository management | Pre-Phase 05 drafts under approved governance. **ENV-01**. | Establish canonical approved Git repository in Phase 05 only. |
| 16 — Documentation standard | Editable, versioned British English technical drafts with actual status and evidence. **QA-01, QA-03**. | Phase 01 review and owner approval recorded; implementation docs follow actual components. |
| 17 — Commercial and business orientation | Buyer/use cases, incumbents, scenario costs, pilot, commercial model and ROI framework in Charter. | Willingness to pay, client rights, market fit and outcomes unverified. |
| 18 — Environment and technology selection | Current Work environment observed for documentation checks. No project technology selection. **ENV-01**. | Verify intended development environment and compatibility at relevant gates. |
| 19 — Completion and production readiness | Separate demonstrator, commercial and production claims and gates. | No model, pilot, deployment or production validation evidence. |
| 20 — Mandatory assistant behaviour | Draft evidence, options, limitations, proposed decisions and traceability recorded. **QA-03**. | Phase 01 technical review recorded; downstream empirical assessment pending. |
| 21 — Standard development workflow | Master Plan retains 14 official phases and maps all 23 stages. **QA-01**. | Prepare the ten-element plans sequentially before each future authorised phase. |
| 22 — Final governing principle | Phase 01 pack supports transparent decisions with market and technical limitations. | End-to-end engineering, test, security and commercial evidence still to be established. |

Product code, model, data ingestion and deployment checks have no implemented target in this documentation task. This is a phase-specific applicability statement. See [handover](NA02_Phase01_Task01_Handover.md) for the gate recommendation.

See [Phase 01 closure](NA02_Phase01_Closure_v1.0.md) for final gate evidence. No production or full-project compliance is asserted.

## Phase 02 applicability and evidence overlay

Phase 01 review and closure above are historical. Phase 02 development-stage checks apply to the requirements package.

| NEDS control | Evidence in Phase 02 | Remaining decision or later validation |
|---|---|---|
| §§1–3, 16, 20–22 | Phase plan, BRD, approval continuity and numbered acceptance, traceability, document and archive checks. P02-IN-01–03 and P02-QA-01–05. | P02-AC09 passed under TR-REVIEW-02 and OWN-02. All 14 approved phases remain in order. |
| §§4, 12–14, 18 | FR-08/11–16 and NFR-01–12 express observable service, security and integration requirements. ADR constraints and candidate design topics are recorded. | Architecture, technology, external deployment and operations require respective later gates. No implementation, security or deployment test performed. |
| §§5, 10, 15 | Logical acceptance cases and actual requirements checks reported. Pre-repository staging applies until Phase 05. | Future software, model and data tests run against authorised components and environment, with journalled results. |
| §§6–7, 9, 11 | FR-01–10/16–18 define semantics and evidence, disclose censoring and time cutoffs and require approved source vintages and provenance. Pilot specifies matched measures. | Verify data/access, experiment freeze, explainability methods, model results, actual ops and scheduling controls in later approved phases. |
| §8 | Phase 12 assessment retained as in the Master Plan. | Decide whether empirical evidence justifies deep learning only under the relevant gate. |
| §§17, 19 | BR-06–08 and PIL-01–08 specify separate track evidence and economics/continuation conditions. | Rights, product readiness, successful retailer validation and commercial deployment unverified. |

No exceptions or waivers have been granted. [Handover](NA02_Phase02_Task01_Handover_v0.1.md) records criterion-level status.

[Phase 02 closure](NA02_Phase02_Closure_v1.0.md) records acceptance of the requirements-stage evidence only. No NEDS waiver, achieved product requirement or production readiness is asserted.

## Phase 03 overlay

| NEDS scope | Desk evidence | Deferred proof |
|---|---|---|
| §§1–3, 16–17, 20–22 | Current authorisation, phase plan, market/owner controls, [feasibility report](NA02_Technical_Requirements_and_Feasibility_Report_v0.1.md), [handover](NA02_Phase03_Task01_Handover_v0.1.md). | Phase 03 desk gate passed under TR-REVIEW-03 and OWN-03. Empirical feasibility and downstream tests remain due. |
| §§4–6, 12–15, 18 | Source screening, local operating constraints, alternatives and ADR prompts. Product/technology research checked with primary sources. | Authorised architecture, privacy assessment, repository/environment/contracts and ingestion tests under later gates. |
| §§7–9, 11 | Experimental protocol proposed, including as-issued coverage and corrections, frozen holdout and benchmark limits. Phase 12 DL assessment remains mandatory. | Verified runs, measured model results and calibrated decisions after approved execution. |
| §§10, 19 | Documentation checks and worked examples with track-specific GO/restrict/hold. | No NFR results, deployment, firm licence assurance or sales outcomes. Full project readiness not asserted. |

No exceptions or waivers approved. Current data-use, runtime and phase gates remain in effect.

[Phase 03 closure](NA02_Phase03_Closure_v1.0.md) accepts documentary evidence only, with TR3-F01–F05. Phase 04 design is authorised; no waiver or achieved product requirement is asserted.

## Phase 04 design overlay

| NEDS scope | Design evidence | Deferred proof or gate |
|---|---|---|
| §§1–3, 16–17, 20–22 | Authority, ten planning elements, proposal and handover, 14 phases and approval conditions. | Independent review/owner sign-off. |
| §§4–6, 12, 14–15, 18 | Modular architecture, immutable publish/audit, logical interfaces, stable contracts, scope and repo plan. | Architecture approval, actual host/lock, rights/data contract/ingestion and application verification. |
| §§7–9, 11 | As-of before cutoff, separate evaluate/infer, conditional DL, frozen holdout and human model promotion. | Training only after later approval. Evidence and model selection remain future. |
| §§10, 13, 19 | Planned test cases, local/future deployment design, recovery, measured NFR plan and separate commercial gates. | No product tests, hosting, performance, security outcome or release demonstrated. |

See [system design](NA02_System_Architecture_and_Technical_Design_v0.1.md), [test strategy](NA02_Testing_and_Quality_Strategy_v0.1.md) and [handover](NA02_Phase04_Task01_Handover_v0.1.md). No NEDS waiver or approved exception.

Phase 04 documentary gate Completed under OWN-04; P04-AC09 satisfied. OWN-05 approves [Notebook Development Standard](NA_Notebook_Development_Standard_v1.0.md), aligned with NEDS §§5, 7–10, 14–16. No waiver or proof of product implementation. Phase 05 Task 05.01 only authorised.

## Phase 05 scaffold overlay

| NEDS sections | Evidence and remaining checks |
|---|---|
| §§3, 15–16 | OWN-06 closes Task 05.01 and authorises Task 05.02. The existing repository contains the canonical controls, root AGENTS and migration evidence. Prior approvals and archive bytes are retained. |
| §§5, 10, 18 | The CPython 3.12 scaffold has a minimal package marker and tests directory. Dependency resolution, toolchain and executable smoke checks remain subject to later approval. |
| §§7–10, 14–16 and NDS | Notebook guidance covers the project interpreter, controlled execution, approved data paths, holdouts and output handling. Notebook execution remains outside this task. |
| §§14–15 | Ignore rules and safe configuration examples are checked locally. Tracked historical paths remain a separate Git disposition. |

[OWN-06](../approvals/NA02_Task05_02_Approval_and_Codex_Start_v1.0.md) · [Execution and verification evidence](../approvals/NA02_Task05_02_Handover_v1.0.md)

## Phase 05 environment overlay

| NEDS sections | Current evidence |
|---|---|
| §§3, 15–16 | OWN-07 and the 05.02 preflight complete the prior task. The 05.03 handover records local verification, historical Git exceptions and the pending 05.04 approval. |
| §§5, 10, 18 | The uv resolver lock was checked against the existing venv and a fresh isolated environment. Installed package and native ABI checks, scoped Ruff and two Pytest tests passed. The wheel inventory records licence and notice metadata. |
| §§7–10, 14–16 and NDS | IPykernel uses NA02’s interpreter. A bounded, data-free probe passed. Analytical notebook execution and IDE selection remain outside the verified evidence. |

[OWN-07](../approvals/NA02_Task05_03_Approval_and_Codex_Start_v1.0.md) · [Task 05.03 verification](../approvals/NA02_Task05_03_Handover_v1.0.md)

## Task 05.04 verification overlay

| NEDS sections | Evidence |
|---|---|
| §§3, 15–16 | OWN-08 accepts Task 05.03 and authorises Task 05.04. Verified staging is a review candidate. Phase 05 approval and local commit remain separate. |
| §§5, 10, 18 | Lock and offline profiles rechecked. Full scaffold lint, tests and native smoke passed. |
| §§7–10, 14–16 and NDS | Data-free kernel probe and interpreter identity passed. IDE selection and analytical execution are distinct checks. |
| §§14–15 | Historical preservation reviewed and candidate files scanned locally for credentials, private paths, restricted artefacts and unsafe config. |

[OWN-08 approval](../approvals/NA02_Task05_04_Approval_and_Codex_Start_v1.0.md) · [Task 05.04 handover](../approvals/NA02_Task05_04_Handover_v1.0.md)

## Phase 05 finalisation overlay

| NEDS sections | Evidence |
|---|---|
| §§3, 15–16 | Task 05.04 approved under OWN-09. OWN-10 accepts the initial baseline verification and authorises bounded finalisation. Phase 05 closure remains a separate gate. |
| §§5, 10, 18 | Storage floor aligned in configuration and smoke assertions. Offline lock and package checks, the complete scaffold suite and data-free bootstrap guard checks passed. |
| §§7–10, 14–16 and NDS | Owner-reported IDE check passed in VS Code WSL. The interpreter was the NA02 project environment and the arithmetic result was 42. |
| §§14–15 | Exact historical records, local variants and recovery remain preserved. Publication and cleanup have separate approval gates. |

[Finalisation record and evidence provenance](../approvals/NA02_Phase05_Finalisation_Record_v1.0.md)

## Phase 05 closure and Phase 06 evidence

| Control | Task evidence |
|---|---|
| NEDS task gate and autonomy · ADP | [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md) closes Phase 05. A [ten-element plan](NA02_Phase06_Plan_v1.0.md) governs one integrated task. Task validation and Phase 06 completion require distinct evidence and decisions. |
| Code, testing, documentation and reproducibility | [Contract documentation](../../contracts/README.md), [schema catalogue](../../contracts/schema-v0.1.json) and [traceability](TRACEABILITY_MATRIX.md) document local standard-library validation, synthetic fixtures and offline execution. |
| NDS and scope | Notebook guidance continues to apply. Contract tests run through the package and existing interpreter. Benchmark acquisition, holdout access, modelling and independent product or operational validation are later gates. |
| Version control and transfer | The local approved baseline remains the reference. The compact review package contains intended changes and evidence. Grouped commit approval remains explicit. |

## Corrective Iteration 02

[OWN-12](../approvals/NA02_Task06_01_Corrective_Approval_Record_v1.0.md) approves a bounded correction under the existing ten-element Phase 06 plan. Retain v0.1 evidence and review, use v0.2 code and documentation, and record independent reproductions, full regression results and reconstruction evidence. The Project Owner's approval of TR6-F01–F05 covers implementation. Technical review, owner acceptance, any authorised local commit and phase closure remain separate gates. NDS applies and no notebook runs are needed.

## OWN-13 acceptance control

[OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md) records independent review and Project Owner acceptance of Task 06.01 and contract revision v0.2. The commit receipt separates actual baseline verification from the approved technical candidate and the governance delta. Phase 06 remains In Development. Source permissions and the separate phase gate retain their approved scope.

## Phase 06 closure and Phase 07 documentary gate

[OWN-14](../approvals/NA02_Phase06_Closure_and_Phase07_Approval_v1.0.md) closes the synthetic contract phase. The [ten-element Phase 07 plan](NA02_Phase07_Plan_v1.0.md) and [Task 07.01](NA02_Phase07_Task_Status.md) limit execution to documentary qualification. Source/evaluator permissions, live acquisition, role enforcement and empirical coverage remain future decisions. Offline baseline and NDS safeguards continue to apply; no notebook runs were needed.

[OWN-15](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md) maintains the existing ten-element Phase 07 plan and integrates the five proof gates in Task 07.02. The [DS-08 transfer gates](NA02_DS08_Transfer_Gates_v1.0.md) distinguish synthetic verification, blocked transfer and planned structural evidence. The existing environments and NDS scope remain protected. No phase or admission transition occurred.

21 December 2026 · [OWN-16](../approvals/NA02_Task07_02_OWN16_Corrective_Approval_v1.0.md) · The [corrective handover](NA02_Task07_02_Corrective_Iteration_01_v1.0.md) covers NEDS §§3–7, 10 and 14–18. Offline recovery and synthetic checks passed with preserved originals. Access control, source rights, environment history and external archive verification remain incomplete. No notebook, modelling or deployment scope.

## Task 07.02 · OWN-17 · 21 December 2026

[Iteration 02 handover](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) extends the Iteration 01 evidence for NEDS v1.1 §§3–7, 10 and 14–18. ADP v1.0 execution remains within one task and existing resources. NDS v1.0 remains applicable. No notebooks, kernels or dependencies changed. Real-data gates and full preservation remain open.

## Task 07.02 · OWN-18 · 21 December 2026

[OWN-18](../approvals/NA02_Task07_02_OWN18_Acceptance_v1.0.md) confines this NEDS v1.1 and ADP v1.0 checkpoint to governance and evidence. No implementation, environment, contracts or notebooks changed. NDS v1.0 remains applicable. Prior tests retain their dates. See the [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md).
