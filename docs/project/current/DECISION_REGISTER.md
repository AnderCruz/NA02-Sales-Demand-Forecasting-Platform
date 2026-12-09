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
