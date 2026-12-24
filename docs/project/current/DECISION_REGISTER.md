# NA02 Project Owner Decision Register

**Revision** 1.2 · **Date** 2026-12-08 · **Phase** 05 · **Activity** Finalisation

Decision status is separate from lifecycle status. Approved methodology and authorisation to begin the task do not establish scope approval, feasible data rights, a binding specification, spending authority or phase completion.

| ID | Proposal or decision | Alternatives and rationale | Status, owner date and evidence | Impact and decision point |
|---|---|---|---|---|
| PO-NA02-GOV-001 | Adopt Chat, Work and Codex, controlled handovers and task-level autonomy under NEDS. | Single-tool operation would simplify transfer but reduces the intended separation of review, research and execution. ADP preserves formal gates. | Approved by Ander, 2026-12-07. ADP §7 records approval, and the current owner message confirms the methodology. **IN-03, IN-10** | Before Phase 05 keep controlled Markdown. From Phase 05 use the approved Git repository. |
| PO-NA02-GOV-002 | Preserve 14 phases and plan future NA03/NA09 reuse without building the combined platform now. | A combined platform would introduce dependencies outside NA02. Keeping the interface intent allows an independent MVP. | Approved by Ander, 2026-12-07, from ADP §7’s record. **IN-03** | Concrete interface design still requires Phase 04 approval. NA14 remains a possible later consumer in the Master Prompt. |
| PO-NA02-GOV-003 | Execute Phase 01, Task 01 only. | Owner explicitly scoped the work to the launch instruction. | Authorised by Ander, 2026-12-07, in current task message. **IN-06, IN-10** | Desk research and draft deliverables within current scope. |
| PO-NA02-001 | Initial UK buyer is a regional-grocery demand planning or operations manager. Nowa Demand Intelligence is the working name. | Prefer a bounded retailer pilot to enterprise chains or manufacturers as the first segment. Regional competitors already exist, so test the specific buyer gap. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: Charter §§1–2 and 4, **EXT-03–04**. | Approve the business focus in Phase 01. Buyer sponsorship and name clearance remain open. |
| PO-NA02-002 | Daily observed units sold at SKU–store–day with category roll-up, day 7/14/28 views and P10/P50/P90. Latent demand is conditional and separately labelled. | Category-only is easier but weak for operational exceptions. A latent-demand-first model overstates identification without availability. Quantiles communicate uncertainty with measurable calibration. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: Charter §§3 and 5, **R-02, R-06**. | Approve direction in Phase 01. Confirm exact forecast, aggregation, returns and display definitions in Phase 02 subject to Phase 03 evidence. |
| PO-NA02-003 | Read-only dashboard, batch CSV and versioned forecast API. Planned promotions/calendar, bias, alerts, explanations and one batch-first workflow. | Compare CSV-only validation for a narrower demonstrator and full ERP integration for later demand. Initial scope limits integration while preserving future consumers. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: Charter §§3–4, **ADR-01, ADR-02**. | Phase 01 boundary approval. Binding requirements and implementation choices need their own gates. |
| PO-NA02-004 | UK pilot needs authorised retailer data and matched comparator. Public or synthetic demonstrator is a distinct fallback. | Using M5 or UCI as UK grocery validation would overstate transfer. Optional weather gated on rights and as-issued history. Halt commercial track if required evidence is absent. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: Charter §5, **DS-01–DS-07**. | Approve the evidence boundary now. No source selection or licence authorisation. |
| PO-NA02-005 | Retain 6–10 weeks and £150–500 reference. Treat accelerated demonstrator as a separate estimate. Test a fixed-fee pilot and recurring forecast/support hypothesis. | A larger shared platform or immediate paid deployment raises cost and lead-time before validating the buyer or data. Compare project-only delivery in discovery. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: Charter §§6 and 8, **IN-02, QA-02**. | No spend envelope or commercial price approval. Re-estimate in Phase 03 and seek later approval if required. |
| PO-NA02-006 | Compare forecast and workflow with seasonal naïve and matched incumbent in shadow mode. Assess economic impact independently. | Offline public benchmarks support method development, while operational intervention first would confound attribution and add risk. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: Charter §§7–8, **EXT-17**. | Phase 01 accepts the evaluation intent if approved. Final thresholds/protocol and any operational intervention are later decisions. |
| PO-NA02-007 | Review the Phase 01 package, resolve or note conditions on the scope proposals, and explicitly approve or decline Phase 01 closure and transition. | Approve after technical review, request targeted remediation, or hold. | Approved by Ander, 2026-12-07. **OWN-01, TR-REVIEW-01**. Prior proposal references: **AC09**. | Phase 01 Completed; Phase 02 authorised but not yet started. **AC09**. |

The Phase 01 business definition and transition are approved. The [closure record](NA02_Phase01_Closure_v1.0.md) records the owner statement and accepted TR-F01–TR-F06 recommendations. Spending, binding technical design, dataset use and release decisions remain subject to their respective gates.

## Phase 02 authority and approved decisions

The preceding rows preserve the decisions and timing as recorded at Phase 01 closure. Phase 02 Task 01 subsequently entered In Development under OWN-01, reaffirmed by the Project Owner’s current direction (**P02-IN-03**). The subsequent owner decision OWN-02 explicitly approves the six proposals and transition after TR-REVIEW-02; task authority alone was not approval.

| ID | Phase 02 proposal | Alternatives and rationale | Owner status, date and evidence | Consequence and next decision |
|---|---|---|---|---|
| PO-NA02-008 | Approve the requirements definitions for gross observed sales, return treatment, local origin and frozen cut-off, D+1…D+28, named lead/window scores, P50 and labelled point totals. | Net-of-returns target could mix sale and later return timing. A rolling start at run completion changes vintage semantics. Native quantiles plus clearly labelled point sums preserve planner meaning. | Approved by Ander, 2026-12-07. **OWN-02, TR-REVIEW-02**. Prior proposal evidence: FR-01–06, TR-F02, P02-QA-02. | Approval at Phase 02 gate. Confirm source fit, operating times, eligibility and exact contract in Phases 03/06. |
| PO-NA02-009 | Approve the core dashboard, CSV and versioned read-only API in both evidence tracks, with a local, batch-first demonstrator proposal and human review. | CSV-only would defer a core requirement and requires an explicit decision. Real-time or write-back would add scope and risk. | Approved by Ander, 2026-12-07. **OWN-02, TR-REVIEW-02**. Prior proposal evidence: BR-01/04, FR-08–16, TR-F03. | Confirm backlog scope at Phase 02. Phase 04 decides architecture and interface details. |
| PO-NA02-010 | Approve the Track A/Track B evidence requirements and matched evaluation principles, including proposed quality, match and review thresholds. | A single benchmark demonstration cannot show commercial performance. If matched historical planner vintages are absent, use a prospective shadow collection. | Approved by Ander, 2026-12-07. **OWN-02, TR-REVIEW-02**. Prior proposal evidence: PIL-01–08, FR-17/18, TR-F01/04. | Approval of requirements intent. Validate thresholds, sufficiency and risk tolerances with evidence in Phase 03, then freeze before tuning in Phase 09. |
| PO-NA02-011 | Review the proposed service/test profile, accessibility target, privacy/access/audit, cut-off fallback, reliability and latency requirements. | A fixed commercial SLA is premature. A measurable Track A profile and pilot service hypotheses provide testable boundaries. | Approved by Ander, 2026-12-07. **OWN-02, TR-REVIEW-02**. Prior proposal evidence: NFR-01–12, BR-04/05. | Record approval or revisions at Phase 02 review. Phase 03/04 must validate load, timings and controls. Commercial commitments require separate approval. |
| PO-NA02-012 | Keep revenue, latent demand, probabilistic aggregation and optional weather conditional. Use a weather-free initial baseline and vet point-in-time calendar/promotions. Carry provisional costs to explicit feasibility re-estimation. | Activating optional features now would add unverified rights, covariates and cost. Preserve the master estimate and keep the initial baseline simpler. | Approved by Ander, 2026-12-07. **OWN-02, TR-REVIEW-02**. Prior proposal evidence: FR-07/19–21, BL-13–16, TR-F05/06. | Phase 03 evidence, approved source use and scope decision required before applicable additions. Phase 06/09 verify temporal conditions. |
| PO-NA02-013 | Review Phase 02 requirements, backlog and evidence and decide on gate closure and explicit Phase 03 transition. | Approve after technical review, request bounded remediation or hold. | Approved by Ander, 2026-12-07. **OWN-02, TR-REVIEW-02**. Prior proposal evidence: P02-AC09 and D-03. | Phase 02 Completed; Phase 03 authorised, not yet started. P02-AC09 passed. |

## Approved technical conditions carried forward

The approval and exact original due points are recorded in the [Phase 01 technical review](NA02_Phase01_Technical_Review_v1.0.md) and [closure](NA02_Phase01_Closure_v1.0.md).

| ID | Task 01 disposition | Next due points |
|---|---|---|
| TR-F01 | Two evidence tracks specified in PIL-01–08 and BL-08–10. | Phase 03 compares permissible benchmark alternatives and verifies Track B feasibility; approvals for actual source use are separate. |
| TR-F02 | Origin, target/returns, lead/window, points and probabilistic roll-ups specified in FR-01–06. | Evidence at Phase 03 and approved contracts in Phase 06. |
| TR-F03 | Local/batch-first proposed; dashboard, CSV and API core in FR-12–14. | Phase 04 architecture, with owner decision on any core deferral. |
| TR-F04 | Baseline and vintage, denominator, metrics, slice regressions and outcome separation specified in FR-17/18 and PIL-03–07. | Phase 03 feasibility, Phase 09 freeze before tuning. |
| TR-F05 | Charter estimates carried forward as provisional planning assumptions with re-estimation inputs. | Phase 03 re-estimates effort and cost. |
| TR-F06 | As-issued calendar/promotions and conditional optional weather carried into FR-07/20. | Phases 03, 06 and 09 verify rights, date/vintage contract and evaluation. |

## Phase 02 approved review conditions

OWN-02 approves TR2-F01–TR2-F05 in full. See the [technical review](NA02_Phase02_Technical_Review_v1.0.md) for exact conditions and due phases and the [closure](NA02_Phase02_Closure_v1.0.md) for authority. Conditions remain open until their respective evidence is delivered. No dataset use, spending, binding architecture, final model or deployment is authorised.

## Phase 03 authority and approved owner decisions

OWN-02, confirmed by P03-IN03, authorises this feasibility task and preserves prior approved decisions and all six TR-F and five TR2-F conditions. The old rows above are dated historical decisions. The decisions below are approved under OWN-03, following TR-REVIEW-03; the approved requirements are unchanged.

| ID | Proposed decision | Alternatives / rationale | Status and evidence | Consequence |
|---|---|---|---|---|
| PO-NA02-014 | Prefer DS-08 FreshRetailNet-LT v1.0 for Track A, and separately authorise a bounded later source-validation task if appropriate. Proposed access ceiling 350 publisher MB, read only original provider train material, 1,000 series/500,000 projected rows, with eval quarantined. | DS-09 short-history fallback requires separate approval; DS-03 longer online-only, DS-07 fixture-only; M5/Favorita have no established dataset rights. LT has best sourced coarse fit and rights declaration. | Approved by Ander, 2026-12-08. **OWN-03, TR-REVIEW-03**. Prior proposal evidence: P03-D08/09/15 and TF-01–03. | No acquisition in Phase 03. Approve scope explicitly, then run at its authorised gate. Restrict model claims if rights, calendar/labels or cohort support fail. |
| PO-NA02-015 | Endorse the provisional experimental design and declare three feasibility tracks, holding UK validation. | Approve prospective comparator capture only after named retailer and written permission. No valid proxy for UK pilot performance. | Approved by Ander, 2026-12-08. **OWN-03, TR-REVIEW-03**. Prior proposal evidence: TF-04/05/10 and EX-01–07. | Phase 06 data contracts, Phase 09 protocol freeze and later pilot evidence. No scoring on approved holdout until gates. |
| PO-NA02-016 | Carry CPU-first WSL, modular batch, immutable shared snapshot and read-only reuse requirements into Phase 04 design. | Compare embedded local batch with separate local service/DB or managed remote option. No component/architecture sign-off. | Approved by Ander, 2026-12-08. **OWN-03, TR-REVIEW-03**. Prior proposal evidence: TF-06–08 and ADR-01–06. | Phase 04 design and Phase 05 environment decision. DL remains Phase 12 conditional after mandatory assessment. |
| PO-NA02-017 | Retain the 1,000-series/28,000-row, five-reader reference profile and adopt the stated resource and cost range as planning assumptions for validation. | Narrow scope under disk/memory or licensing constraint. Real customer hosting only after rights, sponsor and measurement. | Approved by Ander, 2026-12-08. **OWN-03, TR-REVIEW-03**. Prior proposal evidence: TF-06/08/09 and P03-ENV01. | No SLA or spending approval. Verify actual capacity/availability and service results later. |
| PO-NA02-018 | Submit Phase 03 for technical review, decide on closure, restrictions and any Phase 04 transition. | Approve after review, request bounded corrections, or hold. | Approved by Ander, 2026-12-08. **OWN-03, TR-REVIEW-03**. Prior proposal evidence: P03-AC09 and D-05. | Phase 03 Completed at the desk-assessment gate; Phase 04 authorised, Planned until commenced. P03-AC09 passed. Source use and spending require separate approval. |

[Feasibility report](NA02_Technical_Requirements_and_Feasibility_Report_v0.1.md) cross-maps TR-F01–06 and TR2-F01–05 and maintains their approved due points.

## Phase 03 approved review conditions

OWN-03 approves TR3-F01–F05 with all stated conditions and due points in the [technical review](NA02_Phase03_Technical_Review_v1.0.md). The [closure](NA02_Phase03_Closure_v1.0.md) records the exact owner statement and limited gate verdict. No actual data access or fixture generation, spend, final architecture, model selection or deployment is authorised. Earlier TR-F and TR2-F conditions remain applicable.

## Phase 04 design proposals and approval gates

OWN-03 authorises Phase 04 design only. The 18 approved domain decisions and governance history above remain as recorded. All 16 technical recommendations and their due points remain operative. This section records the Phase 04 design decisions approved by OWN-04 following TR-REVIEW-04.

| ID | Proposed decision and alternatives | Status and evidence | Scope limit / next phase |
|---|---|---|---|
| PO-NA02-019 | Approve local modular batch and shared projection with single logical publisher. Prefer this to separated network services or managed batch before measured need. | Approved by Ander, 2026-12-08, OWN-04; ADR-01/02/05, C01–08, S01–04. | Design decision only; later select pins/validated tests. |
| PO-NA02-020 | Approve security/operations design hypothesis, separate review ledger and protected single-owner Track A profile. Consider managed isolated hosting only for an authorised Track B pilot. | Approved by Ander, 2026-12-08, OWN-04; ADR-03/08 and O01–05. | No separate tenant activation or SLA. Rights, hosting, spend and production authorisation stay external. |
| PO-NA02-021 | Approve provisional data/forecast boundaries and model evidence plan, including isolated source qualification and final evaluation. Source-independent adapter versus dataset-specific workflow. | Approved by Ander, 2026-12-08, OWN-04; ADR-06/07, D01–03, F01–02. | No source/fixture access, final model or protocol freeze. 06/07 and 09/13 gates remain. |
| PO-NA02-022 | Approve CPU-first dependency/capacity hypothesis for verification, with optional isolated DL and observed WSL/host capacity check. WSL venv over Windows-native, Docker-first or unbounded compute. | Approved by Ander, 2026-12-08, OWN-04; ADR-04, T17 and resource constraints. | Measured compatibility/lock in approved Phase 05. No spending or achieved metrics. |
| PO-NA02-023 | Approve proposed repository tree, approved-current migration and staged Codex handover. Reuse confirmed WSL project rather than assume a new repository. | Approved by Ander, 2026-12-08, OWN-04; R01–04 and closure check. | Actual root, overwrite conflicts, specific setup/tooling and optional remote require verified scope, and Phase 05 only after its own gate. |
| PO-NA02-024 | Review architecture/ADRs/handover, close Phase 04 and explicitly decide on Phase 05 transition. | Approved by Ander, 2026-12-08, OWN-04; P04-AC09/D-07. | Phase 04 Completed; only 05.01 read-only authorised. Later tasks separate. |

See [ADR collection](NA02_Phase04_ADR_Collection_v0.1.md) and [handover](NA02_Phase04_Task01_Handover_v0.1.md).

## Phase 04 closure and notebook supplement

OWN-04 approves TR4-F01–F05 and ADR-01–08 with all review conditions. See [closure](NA02_Phase04_Closure_v1.0.md).

| ID | Decision | Status / evidence | Effect |
|---|---|---|---|
| PO-NA02-GOV-004 | Adopt root `notebooks/` and portfolio-wide Notebook Development Standard. | Approved, Ander, 2026-12-08, OWN-05. | Supplement to PO-NA02-023; scaffold only in separately authorised Task 05.02; no data/tool installation authority. |

See [Notebook Development Standard](NA_Notebook_Development_Standard_v1.0.md).

## Phase 05 authority and archive policy

| Record | Decision | Status and scope |
|---|---|---|
| OWN-06 | Close Task 05.01 following technical review and authorise Task 05.02, subject to TR5.1-F01–F05. | Approved on 2026-12-08. Task 05.03 and later work require separate authorisation. |
| OWN-06 | Adopt central `00-Archives/` storage for Nowa Analytics projects. | Portfolio policy approved. Work in this task is limited to `~/NowaAnalytics-Projects/00-Archives/NA02/`. Source deletion and Git disposition remain subject to separate approval. |
| TR5.1-F01–F05 | Carry forward Git preservation, archive provenance, a minimal canonical scaffold, environment boundaries and resource limits. | Approved under OWN-06. The [task handover](../approvals/NA02_Task05_02_Handover_v1.0.md) records execution evidence and items still open. |

[OWN-06 and review conditions](../approvals/NA02_Task05_02_Approval_and_Codex_Start_v1.0.md)

## Task 05.03 authority

| Record | Decision and disposition |
|---|---|
| OWN-07 | Approved on 2026-12-08. Accept Task 05.02 subject to local evidence preflight and authorise Task 05.03 with free minimal development, test and notebook tools from official public package sources. The preflight passed. |
| TR5.2-F01–F02 | Approved. Revalidated migration evidence, archived bytes and Git state. Later Git disposition remains separately gated. |
| TR5.2-F03–F04 | Approved. Verify the existing compatible CPython 3.12 environment, uv lock, minimal tools and a data-free project kernel. Check results are recorded in the handover. |
| TR5.2-F05 | Approved. Verify physical backing capacity and retain the approved resource caps. Recheck storage before larger workloads. |

Task 05.04 and Phase 06 require separate authorisation. DS-08 remains conditional and Track B remains on hold. [OWN-07 and review conditions](../approvals/NA02_Task05_03_Approval_and_Codex_Start_v1.0.md) · [Execution evidence](../approvals/NA02_Task05_03_Handover_v1.0.md)

## Task 05.04 authority

| Record | Approved disposition |
|---|---|
| OWN-08 | Task 05.03 accepted as Completed. Task 05.04 may verify the skeleton offline and reconcile the index by verified explicit path. |
| TR5.3-F01–F02 | Verify locked environment, portable bootstrap, local tests and kernel identity. |
| TR5.3-F03–F04 | Preserve original evidence, reconcile each path and inspect prospective and actual staged bytes. |
| TR5.3-F05 | Preserve recovery copies and enforce the 20 GiB physical reserve and approved compute limits. |

Local commit, physical cleanup, remote access, Phase 05 closure and Phase 06 require separate approval.

[OWN-08 approval](../approvals/NA02_Task05_04_Approval_and_Codex_Start_v1.0.md) · [Task 05.04 handover](../approvals/NA02_Task05_04_Handover_v1.0.md)

## Phase 05 finalisation decisions

| Record | Approved decision |
|---|---|
| OWN-09 | Accept Task 05.04 and TR5.4-F01–F05. Authorise one local exact-tree baseline commit. |
| OWN-10 | Accept the verified initial commit and authorise bounded work on TR5.4-F02–F04 with one complementary local commit conditional on acceptance. Record the owner-side interactive notebook result. |

Phase 05 closure, Phase 06, physical cleanup and remote publication require separate approval. [Approval and verification record](../approvals/NA02_Phase05_Finalisation_Record_v1.0.md)

## Phase 05 closure and Phase 06 authority

| ID | Decision and disposition |
|---|---|
| OWN-11 | Project Owner approved both verified local baselines, closed Phase 05, authorised one integrated Task 06.01 and approved the simplified operating method under NEDS, ADP and NDS. The DS-07 authority covers synthetic engineering fixtures. DS-08 remains conditional and Track B remains on hold. [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md) |

### Pending contract decisions for technical review

| Proposal | Decision needed | Effect now |
|---|---|---|
| Contract naming and compatibility | Review v0.1 keys, exact decimal wire precision, status vocabulary, partition revisions and the strict schema migration policy. | Use the v0.1 labels for engineering evidence pending approval. |
| Source-specific calendar and measurement | Agree retailer clock and overnight/DST policy, selling-unit conversions, pack changes and stock-mask coverage only with authorised source evidence. | Refuse unknown or incompatible evidence. Fixtures use a London calendar and explicit unit versions. |
| Lifecycle and evaluation | Determine real-source retention and owners, evaluator access/custody and freeze the operational comparison and metric policy at the authorised gates. | Apply the fixture-only gate and matched-view checks. Source access and Phase 07 retain separate authority. |

## OWN-12 corrective authority

| ID | Disposition |
|---|---|
| OWN-12 | Project Owner approved corrective iteration and TR6-F01 to TR6-F05 as recorded in [OWN-12](../approvals/NA02_Task06_01_Corrective_Approval_Record_v1.0.md). This approval covers correction and regression tests within the existing phase. Final contracts, grouped local commit, phase closure and Phase 07 stay at separate gates. |
| TR6-F01 | Approved for implementation. Use frozen independently derived actual eligibility and distinct counterpart proof. |
| TR6-F02 | Approved for implementation. Freeze the expected cohort and keep payload, revision and snapshot receipt identity immutable. |
| TR6-F03 | Approved for implementation. Use canonical UTC identity, deadline within D and explicit sequential attempt evidence. |
| TR6-F04 | Approved for implementation. Adopt draft v0.2 structure, canonical decimal identity and explicit unit/calendar constraints for synthetic engineering. |
| TR6-F05 | Approved for implementation. Preserve earlier evidence and reproduce defects and corrective checks in the compact review. |

## OWN-13 acceptance and local baseline authority

| ID | Decision |
|---|---|
| OWN-13 | The Project Owner accepted Task 06.01, Corrective Iteration 02, v0.2 for synthetic engineering and TR6-F01–F05 following independent review. The approved projected tree is `c96f618da6872cdf2a3a9ddaae5116ce36a5d588`. The owner authorised a single conditional local commit with the documented governance-only delta. Phase 06 closure and any Phase 07 work require further explicit approval. [OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md) |

## OWN-14 closure and Phase 07 authority

| ID | Decision |
|---|---|
| OWN-14 | Project Owner accepted the definitive Phase 06 baseline, closed that phase and approved the Phase 07 plan and documentary Task 07.01. DS-08 remains conditional. Real data, installation, spending, Git writes and later tasks require explicit authority. [OWN-14](../approvals/NA02_Phase06_Closure_and_Phase07_Approval_v1.0.md) |
| D07.02-01–05 | Proposed decisions only. Exact source/transfer, rights/retention, single reader, cohort/custody and admission scope remain pending. HOLD for acquisition. [Decision proposal](NA02_DS08_Acquisition_and_Dependency_Plan_v1.0.md) |

## OWN-15 conditional acquisition decision

| ID | Current decision |
|---|---|
| OWN-15 | Task 07.01 and TR7.1-F01–F05 accepted. D07.02-01–05 approved with mandatory pre-transfer evidence and limits. [OWN-15](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md) |
| D07.02-01 | One pinned train object and bounded transfer approved conditionally. Delivery and release remain gated. |
| D07.02-02 | Private purpose, attribution and retention accepted. Rights resolution and steward designation remain necessary. |
| D07.02-03 | Exact DuckDB 2.0.1 wheel and isolated preflight approved. Canonical lock and environment protected. |
| D07.02-04 | Prefix-only membership and custody controls approved. Named roles and effective separation remain open. |
| D07.02-05 | Restricted adapter and structural scope approved. Admission, alternate source and new claims remain gated. |

## OWN-16 · 20 December 2026 · recorded 21 December

[OWN-16](../approvals/NA02_Task07_02_OWN16_Corrective_Approval_v1.0.md) approves TR7.2-F01–F05 and the following corrective decisions. The [corrective handover](NA02_Task07_02_Corrective_Iteration_01_v1.0.md) records the results.

| Decision | Approved boundary |
|---|---|
| D07.02-R01 | Reconcile and recover offline into new paths. Preserve the README-only commit pending disposition. |
| D07.02-R02 | Test custody with synthetic sentinels and propose an alternative. No design change. |
| D07.02-R03 | Reassess public documentation and metadata only. No resolver or onward probe. |
| D07.02-R04 | Correct the DS-08 boundary and repeat verification. Fresh review and explicit authority remain necessary for real transfer. |

## OWN-17 · 21 December 2026

[OWN-17](../approvals/NA02_Task07_02_OWN17_Corrective_Approval_v1.0.md) accepts Iteration 01 for synthetic engineering. [Iteration 02 handover](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) records the implementation.

| Approved decision | Disposition |
|---|---|
| D07.02-R05 | Retain the historical README commit and review its update independently. Phase 06 reference preserved. |
| D07.02-R06 | Use the recovered profile for synthetic work. Record unavailable snapshots and historical differences separately. |
| D07.02-R07 | Address TR7.2-F06 and TR7.2-F07 with controlled reservations, explicit provenance and regression evidence. |
| D07.02-R08 | Write and rehearse the single-operator alternative. Adoption deferred. Preserve HOLD. |

## OWN-18 · 21 December 2026

[OWN-18](../approvals/NA02_Task07_02_OWN18_Acceptance_v1.0.md) records the Project Owner decision. The [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) retains the existing custody rule, the final-period restriction and the release stop.

| Decision | Outcome |
|---|---|
| D07.02-R09 | Iteration 02 accepted. TR7.2-F06 and TR7.2-F07 closed for synthetic engineering only. Addendum accepted as a dated record. |
| D07.02-R10 | No independently controlled arrangement evidenced at zero additional cost. No appointments or protocol changes. |
| D07.02-R11 | Neither original checksum index located. Preserve the 9 December results separately from the 157 currently unverified members. |
| D07.02-R12 | Whole-file authority and exact destination remain unresolved. Questions drafted and withheld. |

## OWN-19 · 21 December 2026

[OWN-19](../approvals/NA02_Task07_02_OWN19_DS07_Planning_Decision_v1.0.md) records the owner decision. The [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md) amendment preserves v1.0 and the original criteria.

| Decision | Outcome |
|---|---|
| D07.02-R13 | Accept the OWN-18 report and end that review. Keep TR7.2-F06 and TR7.2-F07 closed for synthetic engineering. Suspend archive searches pending new evidence. |
| D07.02-R14 | Plan a minimal DS-07 integration record, with a separate decision required before execution or synthetic-scope closure. |
| D07.02-R15 | Defer empirical validation and keep DS-08 on HOLD. Preserve custody, unused final dates and both unsent questions. Reconsider only on material new evidence or a separately approved design change. |

## OWN-20 · 21 December 2026

[OWN-20](../approvals/NA02_Task07_02_OWN20_DS07_Integration_v1.0.md) records the Project Owner decision under the [accepted v1.1 plan](NA02_Phase07_Plan_v1.1.md).

| Decision | Scope |
|---|---|
| D07.02-R16 | Accept OWN-19 and v1.1. Retain all original criteria, deferred requirements and the separate preservation exception. |
| D07.02-R17 | Authorise one offline DS-07 integration, deliberate duplicate refusal and clean replay with unchanged synthetic inputs and validators. |
| D07.02-R18 | Submit a single technical record for independent review. The Project Owner reserves the synthetic milestone decision. |

## OWN-21 · 21 December 2026

[OWN-21](../approvals/NA02_Task07_02_OWN21_DS07_Closure_v1.0.md) resolves the milestone decision reserved under D07.02-R18.

| Decision | Project Owner disposition |
|---|---|
| D07.02-R19 | Accept OWN-20 and the independent review. Close only the integrated DS-07 synthetic engineering milestone under the [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md). |
| D07.02-R20 | Retain the eight original criteria, five gate results, eight deferrals and open archive and environment exceptions. DS-08 remains on HOLD. |
| D07.02-R21 | Update governance only, publish one brief receipt and stop. All earlier restrictions continue. Task 07.02 and Phase 07 remain In Development. |

## OWN-22 · 21 December 2026

[OWN-22](../approvals/NA02_Task07_02_OWN22_DS08_Reassessment_v1.0.md) · Documentary review within Task 07.02.

| Decision | Disposition |
|---|---|
| D07.02-R22 | Accept OWN-21. Keep the integrated DS-07 milestone closed and all outstanding obligations open. |
| D07.02-R23 | Retain [OWN-22 §R23, Drafts A and B](https://drive.google.com/file/d/1WgkIJuGibmyO-eB_Z7z3K7EGIwFoZDdf/view) in the official exchange. No contact or delivery probe. |
| D07.02-R24 | Retain independent custody for protected assessment. No approval of a single-operator design or transfer. |
| D07.02-R25 | Carry the external preservation and historical environment exceptions without further investigation. |

## OWN-23 · 21 December 2026

[OWN-23](../approvals/NA02_Task07_02_OWN23_Single_Operator_Assessment_v1.0.md) · The Project Owner authorises assessment only.

| Decision | Disposition |
|---|---|
| D07.02-R26 | Accept OWN-22. Record sole development and operation by the Project Owner. Preserve DS-07 milestone closure and all unresolved controls. |
| D07.02-R27 | Assess a retrospective, unblinded development study. Independent custody remains mandatory for protected assessment. |
| D07.02-R28 | Compare documentary candidates using common evidence requirements. No selection or acquisition. |
| D07.02-R29 | Recommend B with C1 for documentary qualification. C2 requires a food-service scope decision. The amendment remains a proposal pending review. |

## OWN-24 · 21 December 2026

[OWN-24](../approvals/NA02_Task07_02_OWN24_Method_B_C1_Qualification_v1.0.md) · Separate design authority and documentary qualification.

| Decision | Disposition |
|---|---|
| D07.02-R30 | Accept OWN-23 and its independent review. Preserve DS-03 as UCI 502. At each cut-off freeze the latest eligible same-weekday reference for each target weekday. |
| D07.02-R31 | Approve the separate 196-date Method B design for a separately qualified new source. Preserve the protected 252-date protocol. No execution. |
| D07.02-R32 | Complete C1 documentary qualification only. No transfer, source admission or substitution. |
| D07.02-R33 | Recommend HOLD for a bounded acquisition proposal. Stop for independent review. |

## OWN-25 · 21 December 2026

[OWN-25](../approvals/NA02_Task07_02_OWN25_C1_Manual_Plan_v1.0.md) · No transfer or execution authority.

| Decision | Disposition |
|---|---|
| D07.02-R34 | Accept OWN-24 and its review. Preserve exploratory Method B, the original protected design and all prior restrictions. |
| D07.02-R35 | Reconcile DS-08 read-only. C1 remains unallocated pending an explicit owner decision on scope. |
| D07.02-R36 | Retain HOLD for the owner-operated manual ZIP plan. No cleared route, receipt or resource authority. |
| D07.02-R37 | Review the contributor enquiry internally. Keep it unsent. Stop for independent review. |

## OWN-26 · 21 December 2026

[OWN-26](../approvals/NA02_Task07_02_OWN26_C1_Contact_and_Manual_Access_v1.0.md) · Planning and public documentation only.

| Decision | Disposition |
|---|---|
| D07.02-R38 | Accept OWN-25 and the independent review. Retain the dated reconciliation. |
| D07.02-R39 | Approve one shared planning ceiling with separate source accounting. Preserve charges. C1 is unallocated. No implementation. |
| D07.02-R40 | Identify the repository intermediary and unresolved manual access conditions for C1 V1 only. |
| D07.02-R41 | Maintain HOLD for C1 and DS-08. Return one report and stop for independent review. |

One planning ceiling covers 500,000 cumulative materialised analytical rows across DS-08 and C1, with separate accounting by source. Unallocated rows equal the ceiling less all charges to date and the unspent portions of all approved earmarks. Deduct an earmark on approval. As it is used, increase charges and reduce its outstanding part equally. Count each charge once, including chargeable intermediates, reruns and failed attempts. Preserve prior charges and never assign the same balance twice. Account separately for scans, transfer bytes and storage.

## OWN-27

21 December 2026 · [OWN-27](https://drive.google.com/file/d/1e0mWjh_ThD5qRaHQ02DOHutTS2G85Cc4/view) records D07.02-R42–R45. The owner accepted OWN-26 and its review. ChatGPT used the single authorised contact on the owner’s behalf. Mendeley Support acknowledged enquiry `261222-003180`. The contributor was not contacted. The 24-hour response target is an estimate. No substantive answer has been supplied for assessment. The exception is exhausted. No resubmission, follow-up or mailbox monitoring.

## OWN-28

21 December 2026 · The [OWN-28](https://drive.google.com/file/d/1vnr_ii9wEbzOVcRxiw9sYJFOThKSp4qF/view) assessment is the operational addendum to [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md). The references below index the approved documentary scope. Recommendations confer no execution or release authority.

| Decision | Recorded change |
|---|---|
| D07.02-R46 | Reuse only the documented quality checks and distinctions between missing, closed and stock-constrained observations. Prior exposure is recorded at aggregate level only. Outcome visibility is unknown. Keep the NA03 object sealed. DS-08 cannot be relabelled under Method B. Reuse would require both projects’ authority, whole-file rights and upstream exclusion of protected periods. |
| D07.02-R47 | Retain the [source mapping](DATA_SOURCE_REGISTER.md#own-28) and the single comparison in the addendum. No selection, substitution or admission. |
| D07.02-R48 | Apply the decision path below. New evidence must support scientific fit, rights, exposure controls and operational feasibility together. |
| D07.02-R49 | Maintain one decision record and report material changes only. Link prior evidence, keep explicit stops and independent review, and avoid repeated research, checks or approvals for unchanged findings. NEDS v1.1, ADP v1.0 and NDS v1.0 remain in force. |

### Delivery decisions

1. On a supplied, redacted C1 reply, assess only the new evidence under R44 for the exact V1 object, permission, delivery chain, retries, length, integrity and referral. Source methodology still needs evidence. Silence changes nothing. On material new official M5 evidence, reassess only that route. Present at most one viable candidate and one bounded decision request. Otherwise identify the missing evidence and pause.
2. A future request must pin a training-only object, rights, access boundaries, retention, digest, size, cumulative bytes, storage, reader and bounded row budget. Keep acquisition, inspection, allocation, execution, admission and phase progression separate. The [OWN-26 planning ceiling](../approvals/NA02_Task07_02_OWN26_C1_Contact_and_Manual_Access_v1.0.md) covers DS-08 and C1 only. No allocation or extension to M5. Retain all limits and prefer streamed summaries by lead with replay charged explicitly.
3. Optional engineering requires separate technical approval before any fixture, code, test or scoring. A synthetic seasonal naïve benchmark could cover known answers, missing weekdays, late receipts, stock constraints and matched coverage by lead. Preserve the closed DS-07 milestone. No empirical claim.

Keep the [196-date exploratory design](../approvals/NA02_Task07_02_OWN24_Method_B_C1_Qualification_v1.0.md), the protected 252-date protocol with its final 56 dates, supplier evaluation exclusion and all original gates. Rights, custody, delivery route, real receipt, quality, representativeness, empirical validation and admission remain deferred. Stop for independent review of material changes.

## OWN-29

21 December 2026 · The Project Owner approved `OWN29.md` in the [OWN-29 implementation package](https://drive.google.com/file/d/1cCjiH4wzhbuuJDS1RbXuWhBX_yazJA3P/view). The [evidence log](EVIDENCE_LOG.md) records the local results and handover under P07-29.

| Decision | Disposition |
|---|---|
| D07.02-R50 | Accept the [OWN-28 plan](https://drive.google.com/file/d/1vnr_ii9wEbzOVcRxiw9sYJFOThKSp4qF/view), [receipt](https://drive.google.com/file/d/1KHc2dyvn9Y63h8Z1Q_B2k1MjB-4rZTpX/view) and [independent review](https://drive.google.com/file/d/1Ux52xe114PrrbJCxUQYfq2ADb743eoqb/view). The earlier DS-07 integration milestone stays closed. |
| D07.02-R51 | Authorise one offline seasonal naïve point comparison with fictional DS-07 inputs. Retain v0.2 contracts and source policy. No training or empirical inference. |
| D07.02-R52 | Integrate the three additions, run focused tests and Ruff and compare two independent processes. Local verification passed after import layout and fixture default corrections. Stop for independent review. |
| D07.02-R53 | Keep C1, DS-08, M5 and Track B on HOLD. Preserve the 252-date protocol, protected final 56 dates, supplier evaluation exclusion, exceptions and allocation rules. The 196-date Method B study remains a design. Task 07.02 and Phase 07 remain In Development. |

## OWN-30

21 December 2026 · [OWN-30](https://drive.google.com/file/d/1TyXgBlukS6cVAqRyg8_BS1ZOWEFxWfiX/view) closes the review of OWN-29. See P07-30-ACCEPT in the [evidence log](EVIDENCE_LOG.md).

| Decision | Disposition |
|---|---|
| D07.02-R54 | Accept OWN-29 and its [independent review](https://drive.google.com/file/d/1R6m1jI_q2ruJGqgID1KwxVmfl4UcGtkC/view), including the three lint corrections. Retain the final file identities and keep the original ZIP as historical evidence. Seasonal naïve validation is complete for synthetic timing, arithmetic and replay only. No empirical result or model selection. |
| D07.02-R55 | C1, DS-08, M5 and Track B remain on HOLD. Reassess only material new evidence. No further contact, monitoring or automatic release. |

## OWN-31

21 December 2026 · [OWN-31](https://drive.google.com/file/d/1bWladP_UPVAdVxwddmu-VwQU6Yw8m5xE/view) authorises one documentary reconciliation. The following references index that decision. The proposed design and limits remain subject to review.

| Decision | Disposition |
|---|---|
| D07.02-R56 | Prioritise the separate [pilot plan](NA02_PHASE_07_WORK_START.md#own-31) for one online retailer. Retain the multi-shop objective, protected 252-date protocol including its final 56 dates and supplier evaluation exclusion. |
| D07.02-R57 | Record [UCI 352](DATA_SOURCE_REGISTER.md#own-31) as suitable for planning only. Preserve DS-03 as UCI 502. No observation, admission, contract change or inference of fulfilled sales. |
| D07.02-R58 | Compare the proposal with the [OWN-26 ceiling](../approvals/NA02_Task07_02_OWN26_C1_Contact_and_Manual_Access_v1.0.md). DS-08 and C1 alone are in scope. No UCI allowance, reservation, counter access or budget change. |
| D07.02-R59 | Record the proposed acquisition and integration sequence at €0. Stop for review of accounting and reader feasibility. Acquisition, inspection and execution remain on HOLD. No technical authority or phase progression. |

All [Task 07.02 results](TRACEABILITY_MATRIX.md#own-31), deferrals and prior restrictions stand. No Mendeley dependency.

## OWN-32

22 December 2026 · Recorded under [OWN-32](https://drive.google.com/file/d/1cVO5o8KypPKkreCytL2BndwmXjXsWw40/view) dated 21 December. The Project Owner approved TR7.2-F08 and TR7.2-F09 for a bounded exercise within Task 07.02. See [local evidence](EVIDENCE_LOG.md#own-32).

| Decision | Authority and local disposition |
|---|---|
| D07.02-R60 | Accept the [OWN-31 plan](https://drive.google.com/file/d/1bWladP_UPVAdVxwddmu-VwQU6Yw8m5xE/view), [receipt](https://drive.google.com/file/d/1Q-kjMJvuvLnYf6uihY64wiv9uVcYd_oz/view) and [independent review](https://drive.google.com/file/d/1j9lgAJDztfEbfJ1Uf_XLEYaUXn_pSYcQ/view). Retain all eight original results, the multi-shop scope, the protected 252 dates including the final 56 and the supplier evaluation exclusion. |
| D07.02-R61 | TR7.2-F08 · Simulate a shared ceiling with fictional accounts in private journals. Charge plus unspent earmarks must stay within 500,000. The mock third account grants no UCI allocation. OWN-26 still covers DS-08 and C1 only. |
| D07.02-R62 | TR7.2-F09 · Exercise a fixed invented XLSX profile offline using the standard library. No external workbook or source approval. |
| D07.02-R63 | TR7.2-F09 · Accumulate 28 summaries without a dense pair table. Reconcile failures, resources and clean replay. The assumed mature issue day differs from the accepted comparator. Retain both scope boundaries and stop for independent review. |

UCI 352 acquisition, inspection, allocation and admission remain on HOLD alongside C1, DS-08, M5 and Track B. No change to contracts, benchmark, source policy or earlier exceptions.

## OWN-33

22 December 2026 · [OWN-33](https://drive.google.com/file/d/1aMObV20vNfdC1Q4uDA2sJAdnscySMFgy/view) · Project Owner approval within Task 07.02. See the [local evidence](EVIDENCE_LOG.md#own-33) for the scope of the results.

| Decision | Approved scope and disposition |
|---|---|
| D07.02-R64 | Accept the [OWN-32 integration](https://drive.google.com/file/d/1tZe0CfP2_GSlo-Xi26RytpzrdLpCD2WS/view) for synthetic engineering and the [independent review](https://drive.google.com/file/d/1lw-x0JAp2tT2kqIvM6-RqSMsiWVWkNCM/view). Preserve the earlier implementation, evidence, v0.2 contracts and accepted Seasonal Naïve comparator. |
| D07.02-R65 | TR7.2-F10 · Require references strictly before issue and available by the cut-off. Freeze the cohort on the same basis. At origin 140 only 139 earlier dates exist. Keep targets fixed and flag insufficient history if 140 complete dates are required. |
| D07.02-R66 | TR7.2-F11 · Validate bounded invented workbooks before releasing rows. Keep positive eligible invoiced units distinct from completed sales and latent demand. Preserve unknown days. No external workbook clearance. |
| D07.02-R67 | TR7.2-F12 · Simulate recovery with a separate trusted witness. Retain failed charges, count retries and check one clean replay. No operational quota or custody assurance. Stop for independent review. |

UCI 352 acquisition, inspection, allocation and admission remain on HOLD. C1, DS-08, M5 and Track B stay on HOLD. Preserve the 252-date design, protected final 56 dates, supplier evaluation exclusion and all earlier exceptions.

## OWN-34

22 December 2026 · Recorded retrospectively under [OWN-35](https://drive.google.com/file/d/1WXgasxzJ96RDQIIHXIsV9epHYPEaLlTc/view) following the read-only [OWN-34 assessment](https://drive.google.com/file/d/1y04P2hENY5HidyE6nNGcxjIHs1t-X60S/view). The Project Owner accepted the [decision receipt](https://drive.google.com/file/d/1ahd9qigLJSgLbFE7zfh040dUcKC4AWEp/view) and [independent review](https://drive.google.com/file/d/1MRanovVobFOfwBgnqTYBBoEkfE7QazAT/view).

| Decision | Accepted scope |
|---|---|
| D07.02-R68 | Accept OWN-33 and its independent review. Close TR7.2-F10 to F12 for the demonstrated synthetic cases only. |
| D07.02-R69 | Retain the invoiced-unit research proposal. Sole custody, privacy, retention and the receiving location remain unqualified. |
| D07.02-R70 | The single UCI 352 HEAD authority was exhausted on 22 December at 13:44 UTC. HTTP 200 with no body read. The permitted capture cannot establish length, wrapper or provenance. No repetition. |
| D07.02-R71 | Retain HOLD. Require separate decisions for sealed receipt, inspection, analysis and admission. |

## OWN-35

22 December 2026 · [Offline assessment](https://drive.google.com/file/d/1WXgasxzJ96RDQIIHXIsV9epHYPEaLlTc/view) · The Project Owner authorised the following work. Local execution awaits independent review. See the [evidence](EVIDENCE_LOG.md#own-35).

| Decision | Execution and limits |
|---|---|
| D07.02-R72 | Record acceptance of OWN-34 and its review once. Preserve the protected 252 dates, supplier evaluation exclusion and all historical exceptions. |
| D07.02-R73 | The documented checkpoints show zero dataset body bytes. The records do not establish an upper bound on past charges plus unused commitments. OWN-15 gives UCI no allowance. The 32 MiB example requires a bound of at most 316,445,568 prior bytes and express scope extension. |
| D07.02-R74 | Reconcile named Phase 07 storage by physical identity. The observed subset fits the envelope. Total retained usage and peak growth still need enforceable bounds. Quarantine A has no verified writer. |
| D07.02-R75 | Submit one decision sheet. Resolve historical byte scope first. A separate owner decision must precede any transfer. No new request, implementation, allocation or admission. |

UCI 352, C1, DS-08, M5 and Track B remain on HOLD. Task 07.02 and Phase 07 remain In Development. Task 07.03 and Phase 08 are unauthorised.

## OWN-36

22 December 2026 · [Owner decision](https://drive.google.com/file/d/1C1DFqqSpSx99wdo6MdF86sXTs8hXlQHJ/view) · [Local evidence](EVIDENCE_LOG.md#own-36) awaits independent review.

| Decision | Scope and disposition |
|---|---|
| D07.02-R76 | Accept OWN-35 and its independent review for the offline assessment. Count the selected receipt once and retain its identical duplicate. |
| D07.02-R77 | Replace the shared planning assumption for UCI Online Retail 352 with a separate prospective 32 MiB (33,554,432-byte) ceiling. Keep DS-08 frozen at 350,000,000 bytes with exposure unknown. No combined cap, reset, credit, grant, allocation or attempt. Keep analytical rows and the exhausted dependency allowance separate. |
| D07.02-R78 | One isolated local portability run matched both synthetic references. Shared-state contention passed. Joint restoration and incoming body bytes remain uncontrolled. Retain all-body accounting, including errors and buffering. No integration. |
| D07.02-R79 | Physical free space passes the current screen. Retention, growth, sole-writer access, whole-file privacy, duration and provenance remain open. Keep Quarantine A absent. No release. |

UCI 352, DS-08, C1, M5 and Track B remain on HOLD. No new source contact, counter access, acquisition, inspection or phase progression.

## OWN-37

22 December 2026 · [Owner instruction](https://drive.google.com/file/d/1r4Dbu3sKvUq_nK5ucIITmB3DsFFGBgqr/view) · [Local documentary assessment](EVIDENCE_LOG.md#own-37) awaiting independent review.

| Decision | Disposition |
|---|---|
| D07.02-R80 | Accept OWN-36 and its review for synthetic engineering only. Retain the separate prospective 32 MiB ceiling for UCI 352, zero operational allocation and separate row limits. DS-08 exposure remains frozen and unknown. |
| D07.02-R81 | Keep counting every incoming response body, including refused, partial, error and buffered bytes. No documented preventive bound covers all arrivals before stopping. Zero dispatch is the only demonstrated compliant action. |
| D07.02-R82 | Shared local state handles ordinary contention. No independent authority demonstrably consumes a grant across roots before dispatch and survives coordinated restoration. |
| D07.02-R83 | Recommend A, maintain HOLD and close this assessment pending material evidence. B requires both upstream enforcement and independent single use. C would count all body bytes returned to the application and requires an explicit amendment accepting possible excess arrivals. Neither alternative is released. |

Preserve all other gates. No change to the measurement boundary, no waiver of single use and no phase progression.

## OWN-38

22 December 2026 · [Closure](https://drive.google.com/file/d/1XAsCTnAEz6yrizjBP-OQ3lgqQ2RAHyv6/view) recorded once under OWN-40.

| Decision | Binding outcome |
|---|---|
| D07.02-R84 | Accept OWN-37 and the independent review in documentary scope. Both operational controls remain unproven. |
| D07.02-R85 | Keep option A. The UCI 352 prospective ceiling covers 33,554,432 incoming body bytes including errors and buffering. Require independent single-use authority. Zero allocation and zero attempts. |
| D07.02-R86 | Close this investigation. Reconsider only an affected question on material new evidence or separate authority. No repeat work. |

## OWN-40

22 December 2026 · [Owner authority](https://drive.google.com/file/d/1s8QsSa2dLCxJ8ERocNV0YYbSgVRTrNe8/view) · [Local evidence](EVIDENCE_LOG.md#own-40) awaits independent review.

| Decision | Binding outcome |
|---|---|
| D07.02-R87 | Accept [OWN-39](https://drive.google.com/file/d/1gWh7L5qD_VUHQvdZpFfTDbG9_NbwYquI/view) and adopt [supplement v1.2](NA02_Phase07_Plan_v1.2.md) to v1.1. The historic Draft filename remains unchanged. |
| D07.02-R88 | Integrate only the first DS-07 source-readiness fixture, reusable modules, focused tests and Notebook 01. Preserve contracts v0.2, the completed demonstration and Seasonal Naïve. |
| D07.02-R89 | Consolidate governance and provide one local receipt. After review, the owner may decide whether to amend Task 07.03 for synthetic engineering only, deferring real admission. No transition or closure. |
