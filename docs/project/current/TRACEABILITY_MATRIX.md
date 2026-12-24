# NA02 Traceability Matrix

**Revision** 1.3 · **Date** 2026-12-08 · **Phase** 06 · **Task** 06.01

## Phase 01 assessment retained

These identifiers cover the Phase 01 deliverable requirements. They do not establish Phase 02 product requirements. Phase 01 is Completed. The table retains task-side draft assessments for AC01–AC08; the closure record adds the technical review and owner gate decision.

| Requirement | Task | Controlled artefact | Verification or later test | Evidence | Task acceptance assessment |
|---|---|---|---|---|---|
| P01-R01 / AC01 Governance, inputs and ten elements | 01.01 | Phase 01 Plan, Master Plan, Decision Register | Input hashes and scope review, section/phase census | IN-01–IN-10, ENV-01, QA-01, QA-03 | Pass for draft |
| P01-R02 / AC02 UK grocery problem and product value | 01.01 | Charter §§1–3, Decision Register | Content review and owner hypothesis review | IN-02, EXT-01–04, QA-03 | Pass for draft |
| P01-R03 / AC03 Forecast definition and boundaries | 01.01 | Charter §§3 and 5, ADR Register | Review proposed grain, time/quantile semantics, censoring, outputs and scope | IN-02, DS-01, QA-03 | Pass for draft |
| P01-R04 / AC04 Evidence-backed comparison | 01.01 | Charter §§4–5 and Evidence Log | Compare paraphrases to publisher sources and caveat vendor and regulatory applicability | EXT-01–06, QA-03 | Pass for draft |
| P01-R05 / AC05 Data uncertainties and fallback | 01.01 | Charter §5, Data Source and Risk Registers | Check coverage, data classes, rights and stop conditions. Authorised sample checks belong to Phase 03. | EXT-07–16, DS-01–DS-07, QA-03 | Pass for disclosure. Source feasibility and rights unverified. |
| P01-R06 / AC06 Effort, measurable outcomes, ROI | 01.01 | Charter §§6–8, Decision Register | Compare original estimate and recalculate illustrative ROI and WAPE comparison | IN-02, EXT-17, QA-02, QA-03 | Pass for draft. Pilot outcomes unverified. |
| P01-R07 / AC07 Required deliverable pack | 01.01 | All 12 drafts | File inventory, link and ID checks, status consistency | QA-01, QA-03 | Pass for draft |
| P01-R08 / AC08 Task boundary and complete handover | 01.01 | Status, Handover, Compliance and Risk Registers | Compare handover fields and criteria against protocol | IN-04, IN-06, QA-01, QA-03 | Pass for draft |
| P01-R09 / AC09 Independent review and explicit gate | 01.01 | Decision Register, Status, Handover | Require actual dated reviewer and owner transition evidence | PO-NA02-007, D-01, TR-REVIEW-01, OWN-01 | Pass |

| Proposed capability | Phase that will first formalise or assess it after approval | Evidence at Phase 01 |
|---|---|---|
| Observed-sales target, horizons and planner workflow | 02 requirements, 03 feasibility, 06 contracts | Proposed only under PO-NA02-002. |
| Point-in-time data and censoring strategy | 03 feasibility, 06 contracts and 08–09 tests | Risks and verification plan recorded. |
| Quantile calibration, generalisation and economic evidence | 10–13 model work, 14E pilot | Measures proposed. No observed results. |
| Dashboard/API/export and version semantics | 02 requirements, 04 design and 14A delivery | Proposed under PO-NA02-003. No interface selected. |

Phase 01 technical review and owner closure evidence: [closure record](NA02_Phase01_Closure_v1.0.md). All seven Phase 01 decisions are approved as directions, not as binding technical specifications.

## Phase 02 requirement-to-evidence mapping

Charter section numbers refer to the [approved Charter](NA02_Project_Charter_Business_Case_v0.1.md). All requirements originate in Task 02.01. Work evidence establishes drafting, source continuity and, where indicated, arithmetic checks of specification examples. Every row still needs technical/owner requirements review. Product and pilot acceptance are future evidence.

| ID | Task | Charter and approval basis | Spec | Acceptance test or review case | Work evidence | Product/pilot status |
|---|---|---|---|---|---|---|
| BR-01 | 02.01 | §§1–3; PO-NA02-001/003 | [BRD](NA02_Business_Requirements_v0.1.md) | UC-01/03, US-01/03 | OWN-01, P02-QA-03 | Future verification |
| BR-02 | 02.01 | §§3/5; PO-NA02-002, TR-F02 | [BRD](NA02_Business_Requirements_v0.1.md) | FR-01/02 examples | OWN-01, P02-QA-03 | Future verification |
| BR-03 | 02.01 | §§3/7; PO-NA02-002, TR-F02 | [BRD](NA02_Business_Requirements_v0.1.md) | UC-01 and FR-03–06 | OWN-01, P02-QA-03 | Future verification |
| BR-04 | 02.01 | §3; PO-NA02-003, TR-F03 | [BRD](NA02_Business_Requirements_v0.1.md) | UC-02/03 and FR-12–16 | OWN-01, P02-QA-03 | Future verification |
| BR-05 | 02.01 | §§3/5; PO-NA02-003, TR-F06 | [BRD](NA02_Business_Requirements_v0.1.md) | UC-03/04 and FR-07 | OWN-01, P02-QA-03 | Future verification |
| BR-06 | 02.01 | §§5/8; PO-NA02-004, TR-F01/03 | [BRD](NA02_Business_Requirements_v0.1.md) | PIL-01/08; workflow and evidence label review | OWN-01, P02-QA-03 | Future verification |
| BR-07 | 02.01 | §§5/7/8; PO-NA02-004/006, TR-F01/04 | [BRD](NA02_Business_Requirements_v0.1.md) | PIL-02–06 and comparator evidence | OWN-01, P02-QA-03 | Future verification |
| BR-08 | 02.01 | §§6–8; PO-NA02-005/006, TR-F05 | [BRD](NA02_Business_Requirements_v0.1.md) | PIL-07/08 and sponsor review | OWN-01, P02-QA-03 | Future verification |
| FR-01 | 02.01 | §§3/5; PO-NA02-002, TR-F02 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-01: Target, pack and return fixtures | P02-QA-01/03; P02-QA-02 examples | Future verification |
| FR-02 | 02.01 | §§3/5; PO-NA02-002/004 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-02: Trading and data quality state cases | P02-QA-01/03 | Future verification |
| FR-03 | 02.01 | §§3/5/7; PO-NA02-002, TR-F02 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-03: Timing, DST and retry cases | P02-QA-01/03; P02-QA-02 examples | Future verification |
| FR-04 | 02.01 | §§3/7; PO-NA02-002, TR-F02 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-04: Daily lead and window cases | P02-QA-01/03; P02-QA-02 examples | Future verification |
| FR-05 | 02.01 | §§3/7; PO-NA02-002, TR-F02 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-05: Quantile validity and parity | P02-QA-01/03; P02-QA-02 examples | Future verification |
| FR-06 | 02.01 | §3; PO-NA02-002, TR-F02 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-06: Aggregation, missingness and unit cases | P02-QA-01/03; P02-QA-02 examples | Future verification |
| FR-07 | 02.01 | §§3/5; PO-NA02-003, TR-F06 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-07: Versioned data cutoff replay | P02-QA-01/03 | Future verification |
| FR-08 | 02.01 | §§2–3/5; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-08: Partial, late and fallback states | P02-QA-01/03 | Future verification |
| FR-09 | 02.01 | §§2–3/7; PO-NA02-003/006 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-09: Alerts and sample safeguards | P02-QA-01/03 | Future verification |
| FR-10 | 02.01 | §§2–3/5; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-10: Provenance and explanation cases | P02-QA-01/03 | Future verification |
| FR-11 | 02.01 | §§2–3; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-11: Review action, immutable forecast and authorisation | P02-QA-01/03 | Future verification |
| FR-12 | 02.01 | §3; PO-NA02-003, TR-F03 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-12: Dashboard UC-01/03 | P02-QA-01/03 | Future verification |
| FR-13 | 02.01 | §3; PO-NA02-003, TR-F03 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-13: CSV repeat and parity | P02-QA-01/03 | Future verification |
| FR-14 | 02.01 | §3; PO-NA02-003, TR-F03 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-14: Read-only API paging/version and denial | P02-QA-01/03 | Future verification |
| FR-15 | 02.01 | §§3/5; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-15: Error and empty-result matrix | P02-QA-01/03 | Future verification |
| FR-16 | 02.01 | §§3/5; PO-NA02-003, TR-F03 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-16: Cross-surface provenance parity | P02-QA-01/03 | Future verification |
| FR-17 | 02.01 | §7; PO-NA02-006, TR-F04 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-17: Metrics, undefined/zero and unmatched cases | P02-QA-01/03; P02-QA-02 examples | Future verification |
| FR-18 | 02.01 | §§5/7; PO-NA02-004/006, TR-F04 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-18: Comparator-vintage and pair coverage checks | P02-QA-01/03 | Future verification |
| FR-19 | 02.01 | §3; PO-NA02-002 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-19: Revenue scenario and separate target cases | P02-QA-01/03 | Conditional |
| FR-20 | 02.01 | §§3/5; PO-NA02-004, TR-F06 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-20: As-issued weather and approved ablation | P02-QA-01/03 | Conditional |
| FR-21 | 02.01 | §§3/5; PO-NA02-002 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-FR-21: Availability, target separation and sensitivity | P02-QA-01/03 | Conditional |
| NFR-01 | 02.01 | §5; PO-NA02-004 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-01: Minimisation and data handling validation | P02-QA-01/03 | Future verification |
| NFR-02 | 02.01 | §5; PO-NA02-003/004 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-02: Access role, denied request and data-protection checks | P02-QA-01/03 | Future verification |
| NFR-03 | 02.01 | §§3/5; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-03: Audit event reconciliation | P02-QA-01/03 | Future verification |
| NFR-04 | 02.01 | §§2–3; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-04: Keyboard, contrast, labels and chart alternative | P02-QA-01/03 | Future verification |
| NFR-05 | 02.01 | §§3/7; PO-NA02-003/005 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-05: Dashboard and API stated-profile p95 | P02-QA-01/03 | Future verification |
| NFR-06 | 02.01 | §§3/6–7; PO-NA02-003/005 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-06: CSV and batch timing checks | P02-QA-01/03 | Future verification |
| NFR-07 | 02.01 | §§6–7; PO-NA02-003/006 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-07: Read windows and on-time numerator/denominator | P02-QA-01/03 | Future verification |
| NFR-08 | 02.01 | §§3/5/7; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-08: Freshness boundary examples | P02-QA-01/03 | Future verification |
| NFR-09 | 02.01 | §§3/5; PO-NA02-003 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-09: Retry, idempotency and recovery drill | P02-QA-01/03 | Future verification |
| NFR-10 | 02.01 | §§2/7; PO-NA02-001/006 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-10: Completion and matched workflow timing | P02-QA-01/03 | Future verification |
| NFR-11 | 02.01 | §§3/5; PO-NA02-003, TR-F03 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-11: Replay and compatibility cases | P02-QA-01/03 | Future verification |
| NFR-12 | 02.01 | §§5/8; PO-NA02-004, TR-F01 | [FR/NFR](NA02_Functional_and_NonFunctional_Requirements_v0.1.md) | AT-NFR-12: Track segregation, rights and incident drill | P02-QA-01/03 | Future verification |
| PIL-01 | 02.01 | §§5/8; PO-NA02-004, TR-F01/03 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Approved fixture/sample and core use cases | P02-QA-02/03 | Future verification |
| PIL-02 | 02.01 | §§5/8; PO-NA02-001/004, TR-F01 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Retailer, rights and support evidence | P02-QA-02/03 | Future verification |
| PIL-03 | 02.01 | §§5/7; PO-NA02-004/006, TR-F04 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Cohort and actual coverage/readiness | P02-QA-02/03 | Future verification |
| PIL-04 | 02.01 | §§5/7; PO-NA02-004/006, TR-F04 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Comparator match, vintages and coverage | P02-QA-02/03 | Future verification |
| PIL-05 | 02.01 | §7; PO-NA02-006, TR-F04 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Freeze record, paired scores and slice guardrails | P02-QA-02/03 | Future verification |
| PIL-06 | 02.01 | §§6–8; PO-NA02-006 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Shadow delivery and workflow results | P02-QA-02/03 | Future verification |
| PIL-07 | 02.01 | §§7–8; PO-NA02-005/006 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Attribution, costs and separate outcomes | P02-QA-02/03 | Future verification |
| PIL-08 | 02.01 | §§6–8; PO-NA02-004–006, TR-F01/05 | [Pilot](NA02_Commercial_Pilot_Requirements_v0.1.md) | Evidence pack and decision outcome | P02-QA-02/03 | Future verification |

## Phase 02 documentation acceptance

| Criterion | Evidence and artefact | Assessment |
|---|---|---|
| P02-AC01 | Phase Plan and Decision Register, P02-IN-01–03, P02-QA-01 | Pass for draft |
| P02-AC02 | BRD, P02-QA-01/03 | Pass for draft |
| P02-AC03 | FR/NFR, P02-QA-01–03 | Pass for draft |
| P02-AC04 | FR/NFR, P02-QA-01/03 | Pass for draft |
| P02-AC05 | Pilot Requirements, P02-QA-02/03 | Pass for draft |
| P02-AC06 | Backlog and TR-F01–F06, P02-QA-01/03 | Pass for draft |
| P02-AC07 | Current registers, P02-QA-01/03 | Pass for draft |
| P02-AC08 | Archive manifest and handover, P02-QA-04/05 | Pass for draft |
| P02-AC09 | PO-NA02-013, D-03, TR-REVIEW-02 and OWN-02 | Pass |

[Evidence Log](EVIDENCE_LOG.md) contains actual commands and evidence scope. The [task handover](NA02_Phase02_Task01_Handover_v0.1.md) contains criterion-by-criterion explanation.

Phase 02 is Completed at its documentation gate. The [closure](NA02_Phase02_Closure_v1.0.md) supplies final criterion verdicts; product tests remain outstanding. TR2-F01–F05 are approved and retain their due phases.

## Phase 03 technical controls

Operational tests are future work. Work evidence covers publisher screening, logical checks, arithmetic and packaging.

| Control | Approved requirements / source | Artefact or test detail | Evidence stage |
|---|---|---|---|
| TF-01 | BR-05–07, PIL-01–04, TR-F01, TR2-F02 | Rights matrix and decision scope, pin revision/permission. | P03-D02–D15. Acquisition test deferred. |
| TF-02 | FR-01/02, PO-NA02-008, TR-F02, TR2-F05 | Protocol target/key/zero/returns and documented source semantics. | EX-01–04; no sample. |
| TF-03 | FR-03/06/07/19–21, TR-F06/TR2-F05 | Versioned hierarchy/time and approved covariates. | EX-04/05 and P03-D05/06/08/09; evidence at 06/09. |
| TF-04 | FR-03/04/17/18, PIL-03–06, TR2-F01 | Cutoff/exposure/lateness/actual vintage and matched denominators. | EX-04/05/07 and P03-QA02 examples; later freeze and test. |
| TF-05 | FR-05/17/18, PIL-05, TR2-F04 | Baseline, holdout and metrics including uncertainty. | EX-06/07 and P03-QA02 examples, no predictive results. |
| TF-06 | NFR-05–07, TR-F03/TR2-F03 | Reported WSL, candidate package constraints, measurements and DL gate. | P03-ENV01 and P03-T01–T08; installation and load unverified. |
| TF-07 | FR-08–16 and NFR-03/08/09/11, PO-NA02-009 | Shared immutable publication and read parity, stale/recovery/versioning. | ADR-01–03, 05; design deferred. |
| TF-08 | NFR-01–04/07/09/10/12, TR2-F03/05 | Security and UK applicability, audit/recovery/accessibility. | P03-REG01 and P03-T08; controls not empirically verified. |
| TF-09 | PO-NA02-005/011, TR-F05/TR2-F03 | Transparent geometry, effort and cost scenarios. | Resource estimates, P03-QA02 arithmetic only. |
| TF-10 | BR-06–08 and PIL-02–08, TR-F01/TR2-F02 | Buyer data/comparator missing, hold separate commercial evaluation. | EX-03/05/07, DS-01 and D-02/D-04. |

P03-AC01–08 passed for the stated desk-assessment scope; P03-AC09 passed under TR-REVIEW-03 and OWN-03. See [Phase 03 closure](NA02_Phase03_Closure_v1.0.md). Product tests and empirical feasibility remain outstanding. See [criterion-level handover](NA02_Phase03_Task01_Handover_v0.1.md), [report](NA02_Technical_Requirements_and_Feasibility_Report_v0.1.md) and [Phase 03 plan](NA02_Phase03_Plan_v0.1.md).

| Approved review control | Requirement / design link | Future verification | Authority |
|---|---|---|---|
| TR3-F01 | TF-01/02; DS-08 | Separate approval and bounded source qualification, 04/06–07 | OWN-03 |
| TR3-F02 | TF-03–05; EX-04–07 | Predeclared cohort, protected holdout, freeze, 06–09/12–13 | OWN-03 |
| TR3-F03 | TF-02/03/05 | Target/units and conditional roll-up semantics, 04/06/08–09/13 | OWN-03 |
| TR3-F04 | TF-06/09 | Host resources, compatibility and staged profiling, 04–05/07/10–12 | OWN-03 |
| TR3-F05 | TF-07/08 | Immutable publication, parity, recovery and security, 04/06/14 | OWN-03 |

## Phase 04 mapping of all approved product requirements

Requirement texts and their approved acceptance conditions remain in the earlier BRD, FR/NFR and pilot documents. This is a new design/test mapping. Later actual implementation and test evidence is unverified.

| Approved requirement | Design | Planned tests | Due / acceptance hook |
|---|---|---|---|
| BR-01 | [C07](NA02_System_Architecture_and_Technical_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T10/T13/T14 | 14A/E |
| BR-02 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F02](NA02_Data_and_Forecast_Design_v0.1.md) | T01/T05 | 06–08, 14 |
| BR-03 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T03/T05/T09 | 06/09, 14 |
| BR-04 | [C06](NA02_System_Architecture_and_Technical_Design_v0.1.md), [S01](NA02_Serving_and_Publication_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T07/T09/T12 | 14A/C |
| BR-05 | [D01](NA02_Data_and_Forecast_Design_v0.1.md), [D02](NA02_Data_and_Forecast_Design_v0.1.md), [O03](NA02_Security_and_Operations_Design_v0.1.md) | T03/T15/T16 | 06–09, 14C |
| BR-06 | [D03](NA02_Data_and_Forecast_Design_v0.1.md), [F02](NA02_Data_and_Forecast_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T02/T12/T20 | 06–07, 14F |
| BR-07 | [D03](NA02_Data_and_Forecast_Design_v0.1.md), [F01](NA02_Data_and_Forecast_Design_v0.1.md), [S01](NA02_Serving_and_Publication_Design_v0.1.md) | T03/T06/T20 | 09, 14E |
| BR-08 | [O04](NA02_Security_and_Operations_Design_v0.1.md), [R04](NA02_Repository_and_Phase05_Codex_Handover_v0.1.md) | T17/T20 | 14E/F |
| FR-01 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F02](NA02_Data_and_Forecast_Design_v0.1.md) | T01/T05 | 06–08, 14 |
| FR-02 | [D01](NA02_Data_and_Forecast_Design_v0.1.md), [D02](NA02_Data_and_Forecast_Design_v0.1.md) | T01/T02 | 06–08 |
| FR-03 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S01](NA02_Serving_and_Publication_Design_v0.1.md) | T03/T07/T08 | 06/09, 14A/B |
| FR-04 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T03/T05/T09 | 06/09, 14A |
| FR-05 | [F01](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T05/T06/T12 | 10–13, 14A |
| FR-06 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F01](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T05/T12 | 06, 13, 14A |
| FR-07 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F01](NA02_Data_and_Forecast_Design_v0.1.md) | T03/T04/T19 | 06–09 |
| FR-08 | [F02](NA02_Data_and_Forecast_Design_v0.1.md), [S02](NA02_Serving_and_Publication_Design_v0.1.md) | T08/T10/T18 | 09, 14A/D |
| FR-09 | [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T10/T13 | 14A/B |
| FR-10 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T10/T13/T20 | 14A/F |
| FR-11 | [S03](NA02_Serving_and_Publication_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O03](NA02_Security_and_Operations_Design_v0.1.md) | T14/T16 | 14A/C |
| FR-12 | [C06](NA02_System_Architecture_and_Technical_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T09/T10/T13 | 14A/C |
| FR-13 | [S03](NA02_Serving_and_Publication_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T12/T14 | 14A/C |
| FR-14 | [S01](NA02_Serving_and_Publication_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T07/T09/T11 | 14A/C |
| FR-15 | [S02](NA02_Serving_and_Publication_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T10/T11 | 14A/C |
| FR-16 | [D01](NA02_Data_and_Forecast_Design_v0.1.md), [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T01/T09/T12 | 06, 14A |
| FR-17 | [F01](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T06/T13 | 09–13, 14A |
| FR-18 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S01](NA02_Serving_and_Publication_Design_v0.1.md) | T03/T06/T20 | 09, 14E |
| FR-19 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F01](NA02_Data_and_Forecast_Design_v0.1.md) | T19 | 13/14 if approved |
| FR-20 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F01](NA02_Data_and_Forecast_Design_v0.1.md) | T03/T19 | 09/13 if approved |
| FR-21 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [F02](NA02_Data_and_Forecast_Design_v0.1.md) | T01/T19 | 13/14 if approved |
| NFR-01 | [D01](NA02_Data_and_Forecast_Design_v0.1.md), [O02](NA02_Security_and_Operations_Design_v0.1.md), [O03](NA02_Security_and_Operations_Design_v0.1.md) | T01/T15 | 06–07, 14C/D |
| NFR-02 | [S03](NA02_Serving_and_Publication_Design_v0.1.md), [O02](NA02_Security_and_Operations_Design_v0.1.md), [O03](NA02_Security_and_Operations_Design_v0.1.md) | T11/T16 | 14A/C |
| NFR-03 | [S01](NA02_Serving_and_Publication_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O03](NA02_Security_and_Operations_Design_v0.1.md) | T07/T08/T14 | 14A/C |
| NFR-04 | [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T13 | 14A/C |
| NFR-05 | [C06](NA02_System_Architecture_and_Technical_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T09/T17 | 14A–D |
| NFR-06 | [C01](NA02_System_Architecture_and_Technical_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T08/T12/T17 | 14A–D |
| NFR-07 | [S01](NA02_Serving_and_Publication_Design_v0.1.md), [S02](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T08/T10/T17 | 14E |
| NFR-08 | [F02](NA02_Data_and_Forecast_Design_v0.1.md), [S02](NA02_Serving_and_Publication_Design_v0.1.md) | T08/T10 | 14A/B |
| NFR-09 | [S01](NA02_Serving_and_Publication_Design_v0.1.md), [O05](NA02_Security_and_Operations_Design_v0.1.md) | T07/T08/T14/T18 | 14C/D |
| NFR-10 | [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T13/T17 | 14A/E |
| NFR-11 | [S03](NA02_Serving_and_Publication_Design_v0.1.md), [R02](NA02_Repository_and_Phase05_Codex_Handover_v0.1.md) | T09/T12 | 06, 14A/F |
| NFR-12 | [D03](NA02_Data_and_Forecast_Design_v0.1.md), [O01](NA02_Security_and_Operations_Design_v0.1.md), [O02](NA02_Security_and_Operations_Design_v0.1.md) | T02/T16/T20 | 06/07, 14E |
| PIL-01 | [D01](NA02_Data_and_Forecast_Design_v0.1.md), [F02](NA02_Data_and_Forecast_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md) | T02/T10/T12/T13/T20 | 06–07, 14F |
| PIL-02 | [D03](NA02_Data_and_Forecast_Design_v0.1.md), [O01](NA02_Security_and_Operations_Design_v0.1.md), [O03](NA02_Security_and_Operations_Design_v0.1.md) | T02/T15/T16/T20 | before 14E |
| PIL-03 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [D03](NA02_Data_and_Forecast_Design_v0.1.md), [F01](NA02_Data_and_Forecast_Design_v0.1.md) | T01/T02/T04/T20 | 06/07, 09, 14E |
| PIL-04 | [D02](NA02_Data_and_Forecast_Design_v0.1.md), [S01](NA02_Serving_and_Publication_Design_v0.1.md) | T03/T06/T20 | 09, 14E |
| PIL-05 | [F01](NA02_Data_and_Forecast_Design_v0.1.md), [S03](NA02_Serving_and_Publication_Design_v0.1.md) | T04/T05/T06/T20 | 09, 13, 14E |
| PIL-06 | [S01](NA02_Serving_and_Publication_Design_v0.1.md), [S04](NA02_Serving_and_Publication_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md) | T03/T13/T17/T20 | 14E |
| PIL-07 | [O01](NA02_Security_and_Operations_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md), [R04](NA02_Repository_and_Phase05_Codex_Handover_v0.1.md) | T06/T17/T20 | 14E with separate approval |
| PIL-08 | [F01](NA02_Data_and_Forecast_Design_v0.1.md), [O04](NA02_Security_and_Operations_Design_v0.1.md), [R04](NA02_Repository_and_Phase05_Codex_Handover_v0.1.md) | T17/T18/T20 | 14E/F |


## Phase 04 treatment of Phase 03 feasibility controls

| Control | Design | Planned tests and phase | Current evidence / acceptance |
|---|---|---|---|
| TF-01 | D01–03 and O02–03. Authorised manifest, dataset rights and source ceiling. | T02/T15, 06–07. | Source design only. DS-08 acquisition separately pending. |
| TF-02 | D02 canonical sales/returns/units and explicit aggregate measurement boundaries. | T01/T05, 06–08. | No actual source validation. |
| TF-03 | D02/F01 as-issued calendar and exogenous defaults. | T03/T04/T19, 06–09 and optional 13. | As-of and conditional design only. |
| TF-04 | S01/D02/F01 operational snapshot visibility, vintage and independent retrospective scoring. | T03/T06/T08, 09 and 14. | Worked time logic, no realised comparisons. |
| TF-05 | F01 baseline, challenger, support and immutable evidence. | T04–06, 09–13. | No training or results. |
| TF-06 | C01, R01/R03 and architecture resource budgets, optional DL isolated. | T17, 05, 10–12 and 14. | Owner WSL report only; measurable profile pending. |
| TF-07 | S01–04 immutable resolution and versioned shared projection. | T07–T14, 06 and 14A–C. | No HTTP/API/store tested. |
| TF-08 | O01–05 role isolation/recovery, retention and accessibility test design. | T13–T18, 06/07 and 14. | No security/deployment/SLA achieved. |
| TF-09 | C01 architecture capacity, R03 actual host/disk and re-estimate triggers. | T17, 05, 10–12, 14. | Phase 03 estimate only. |
| TF-10 | D03/F01/O04 Track A versus B and separate outcomes/rights gates. | T06/T17/T20, 09/13/14E. | Representativeness, buyer/support and comparator unverified. |

## All 16 reviewed conditions and due points

Earlier technical approvals retain their original due points (reproduced in the last column).

| ID | Phase 04 treatment and evidence route | Original due point |
|---|---|---|
| TR-F01 | D03 and T02/T20 preserve separated evidence tracks and authorised source gate. Track B HOLD. | Phase 02 requirements; Phase 03 feasibility gate. Commercial track remains blocked without representative authorised data. |
| TR-F02 | D02 and T03/T05 give scheduled origin, target/date/window and compatible labelled P50. | Phase 02 definitions; Phase 03 evidence and Phase 06 contracts. |
| TR-F03 | C01–08, S03–04 and ADR-01/02/03 keep dashboard, CSV and API core. | Phase 02 prioritisation and Phase 04 architecture. |
| TR-F04 | F01, S01 and T06/T20 separate match coverage, unsupported comparisons and realised value. | Phases 02–03, then freeze the experimental protocol before tuning in Phase 09. |
| TR-F05 | C01 resource design references Phase 03 estimate and unmeasured host/integration; R03/T17 verify actual. | Phase 03. |
| TR-F06 | D02 and F01 enforce as-issued inputs and weather-free baseline with T03/T19. | Phases 03, 06 and 09. |
| TR2-F01 | S01 captures actual visibility by E; D02/F01 and T03/06 preserve maturity and corrections. | Phase 03 feasibility, Phase 04 design and Phase 09 frozen protocol. |
| TR2-F02 | D03/T20 allow fixture-only workflow evidence and independently qualified DS-08. | Phase 03 source decision and Phases 10–13/14F evidence. |
| TR2-F03 | C01, O04, R03 and T17 design against approved reference; no SLA/achieved performance. | Phases 03–04. |
| TR2-F04 | F01/S03 and T05/T06 preserve P50 labels, honest measures, undefined and support thresholds; final once. | Phase 03 proposed protocol, Phase 09 freeze and Phase 13 selection. |
| TR2-F05 | D01–03/F01/T19 protect licences, keys/stock and gated optional features. | Phases 03, 06, 09 and 13 as applicable. |
| TR3-F01 | D03/T02 and source register preserve train-only limit, rights and provider eval quarantine. | 04, then authorised data qualification at 06–07 before modelling |
| TR3-F02 | D03 and F01 prevent training selection from final outcomes, restricted aggregates only and Phase 09 exact freeze. | 06–09, 12–13 |
| TR3-F03 | D02 and S03 preserve target/unit and stockout; T01/T03/T05/T19 verify as-issued and optional boundaries. | 04, 06, 08–09, 13 |
| TR3-F04 | C01/R03/T17 preserve CPU-first lock and host/budget guardrails, no dense expansion. | 04–05, 07, 10–12 |
| TR3-F05 | S01–04, O01–05 and T07–T18 preserve atomicity, recovery, auth, accessibility and separate retailer gates. | 04, 06, 14 |

See [test strategy](NA02_Testing_and_Quality_Strategy_v0.1.md) for expected evidence and [Task 01 handover](NA02_Phase04_Task01_Handover_v0.1.md) for actual document checks. P04-AC09 is not yet verified.

## Closure overlay

P04-AC09: Pass at documentary gate under TR-REVIEW-04 and OWN-04; see [closure](NA02_Phase04_Closure_v1.0.md). All earlier requirement IDs and assessments remain unchanged. TR4-F01–F05 remain approved with due points in [review](NA02_Phase04_Technical_Review_v1.0.md). PO-NA02-GOV-004 / OWN-05: root notebooks/ and README in authorised scaffold, notebook policy in [standard](NA_Notebook_Development_Standard_v1.0.md); future verification, not implementation.

## Phase 05 migration evidence

| Control | Task | Artefact and verification |
|---|---|---|
| OWN-06, TR5.1-F01 | 05.01, 05.02 | [Approval and review](../approvals/NA02_Task05_02_Approval_and_Codex_Start_v1.0.md) and [Git reconciliation](../approvals/NA02_Task05_02_Git_Reconciliation.tsv). |
| TR4-F01, TR5.1-F02 | 05.02 | [External archive receipt](../approvals/NA02_Task05_02_Archive_Receipt_v1.0.md) and [source-to-destination hashes](../approvals/NA02_Task05_02_Migration_Hashes.tsv). |
| PO-NA02-023, PO-NA02-GOV-004, TR5.1-F03 | 05.02 | [Root AGENTS](../../../AGENTS.md), [notebooks README](../../../notebooks/README.md) and scaffold checks in the [handover](../approvals/NA02_Task05_02_Handover_v1.0.md). |
| TR4-F05, TR5.1-F04–F05 | 05.02–05.04 | Preserved environment and documented resource settings. Lock, ABI, notebook kernel, execution and backing-volume attribution remain pending as applicable. |

## Phase 05 environment evidence

| Control | Task | Artefact and verification |
|---|---|---|
| OWN-07, TR5.2-F01–F02 | 05.03 | Task 05.02 acceptance and live archive, canonical links, scaffold and Git evidence reconciled. Git disposition remains separate. |
| TR4-F05, TR5.2-F03 | 05.03 | [Resolver lock](../../../uv.lock), [wheel inventory](../approvals/NA02_Task05_03_Dependency_Evidence.tsv), native imports and an isolated locked rebuild. |
| PO-NA02-GOV-004, TR5.2-F04 | 05.03 | [Notebook guidance](../../../notebooks/README.md), scoped tests and bounded project-kernel identity check. |
| TR5.2-F05 | 05.03–05.04 | Windows backing storage attributed to C:. Resource controls and point-in-time capacity evidence are recorded in the [handover](../approvals/NA02_Task05_03_Handover_v1.0.md). Recheck capacity before larger work. |

## Phase 05 final scaffold verification

| Control | Task 05.04 evidence |
|---|---|
| TR5.3-F01–F02 | Verified lock, clean-profile evidence, inexact owner environment, portable instructions, full scaffold test suite and project kernel probe. |
| TR5.3-F03–F04 | Per-path archive provenance and reviewed prospective index, plus final receipt. |
| TR5.3-F05 | Physical capacity check, bounded process-tree measurements and preserved recovery copy. |

[OWN-08 approval](../approvals/NA02_Task05_04_Approval_and_Codex_Start_v1.0.md) · [Task 05.04 handover](../approvals/NA02_Task05_04_Handover_v1.0.md)

## Phase 05 finalisation traceability

| Control | Evidence |
|---|---|
| TR5.4-F01 | Verified immutable initial commit and approved tree. |
| TR5.4-F02 | [Config](../../../config/defaults.toml), [scaffold test](../../../tests/test_scaffold.py) and actual C: floor check. |
| TR5.4-F03 | [Guarded README](../../../README.md), data-free stub tests and [notebook guidance](../../../notebooks/README.md), with owner-reported IDE evidence. |
| TR5.4-F04 | [Portable approvals and verification record](../approvals/NA02_Phase05_Finalisation_Record_v1.0.md) with exact-source provenance. |
| TR5.4-F05 | Phase 05 closure, Phase 06 and remote publication remain separate approvals. |

## Phase 06 contract verification overlay

The approved requirement definitions and earlier evidence rows above retain their existing IDs and meanings. This overlay applies to the engineering contract only. [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md)

| Acceptance | Approved linkage | Artefact and verification |
|---|---|---|
| AC06-01 | NEDS phase plan, OWN-11, TR5.4-F05 | Ten-element phase plan, closure and baseline evidence P06-BASE. |
| AC06-02 | FR-01–06, FR-09, FR-15–16, NFR-11, ADR-01–03 | [Field dictionary](../../contracts/data-dictionary-v0.1.md), generated schemas, strict native fields, version test and key/effective-range cases. |
| AC06-03 | FR-02, FR-07, NFR-01–03, NFR-12, PO-NA02-014/015 | [Contract policy](../../contracts/README.md) plus manifest/expiry, scope, provenance, source authority and withheld-split cases. Runtime authorisation, hard deletion, access audit and data rights approval remain later evidence. |
| AC06-04 | FR-01–02, FR-06, FR-21, TR-F02 | Gross eight with separate adjustments, explicit actual and stock states, pack/normalised unit tests, no latent labels. |
| AC06-05 | FR-03–06, FR-16–18, NFR-08/09, ADR-02/03/06 | Receipt and revision as-of tests, future as-issued vs realised plan, DST/day-window cases, immutable origin and attempts, P50 coverage, matched view and exclusions. Operational publishing and metrics remain prospective. |
| AC06-06 | FR-02, FR-15, NFR-01, NEDS code and verification | Literal fixtures, stable redacted refusals, schema parity, Ruff and Pytest evidence P06-QA. |
| AC06-07 | ADR-04, TR5.4-F01–F05 | Preservation fingerprints, offline lock and package checks, storage floor, portable patch and manifest under P06-BASE and P06-QA. |
| AC06-08 | NEDS review and ADP task gate | Compact handover and explicit independent review and Project Owner acceptance pending. |

## Corrective Iteration 02 traceability

| Recommendation | Approved requirement linkage | Verification |
|---|---|---|
| TR6-F01 | FR-17–18, TR2-F01 and TR4-F02 | P06-CORR. Frozen expected keys and actuals, counterpart membership/value/version and deadline, denominator and absence verification. |
| TR6-F02 | FR-03/04/06/14, TR3-F05 and TR4-F03 | P06-CORR. Independent ordered cohort and snapshot binding reject substitution and reduced grids. Distinct revisions keep the original view. |
| TR6-F03 | FR-03, TR2-F01 and approved D02 | P06-CORR. Both repeated-hour folds, equivalent offsets, deadline and failure/terminal sequence are tested. |
| TR6-F04 | FR-01–06, TR3-F03 and TR4-F02 | P06-CORR. Canonical decimal boundaries and derived sums, versioned schemas and field inventory, unit and calendar invariants. |
| TR6-F05 | AC06-01–08, NEDS, ADP and NDS | P06-CORR. Review evidence, preservation, full verification and compact draft package. |

## OWN-13 review and sign-off overlay

| Acceptance | Disposition |
|---|---|
| AC06-01–04 | Independent review and Project Owner acceptance for the approved synthetic foundation. |
| AC06-05–07 | Independent review and Project Owner acceptance of TR6-F01–F05, temporal and forecast corrections, regression evidence and the exact reviewed inventory. |
| AC06-08 | Independent review and Project Owner sign-off recorded under [OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md). The local baseline receipt establishes commit verification separately. Phase 06 closure remains a further decision. |

## Task 07.01 traceability overlay

| Criterion | Approved linkage and evidence |
|---|---|
| AC07.01-01 | OWN-14 and the ten-element Phase 07 plan. |
| AC07.01-02 | PO-NA02-014 and D03. Pinned train object and content digest, P07-DS08. |
| AC07.01-03 | NFR-01/02/12. Rights, provenance, attribution, scope and retention, P07-DS08. |
| AC07.01-04 | FR-01/02/07/16/19–21. v0.2 units, states, field proof and future-known context, P07-DS08. |
| AC07.01-05 | FR-03/04/17/18, D03 and EX-04/05. Fixed calendar, denominators, access, train-only membership and holdout, P07-PLAN. |
| AC07.01-06 | NFR-03/09/11 and NEDS. Pinned minimal reader, bounded replay and tests, P07-PLAN. |
| AC07.01-07 | Approved baseline, ADR-04 and environment safeguards. Offline QA and preservation, P07-CHECK. |
| AC07.01-08 | NEDS and ADP. Compact handover, HOLD and five pending owner decisions, P07-CHECK. |

## Task 07.02 traceability

| Criterion | Evidence and constraint |
|---|---|
| AC07.02-01 | [OWN-15](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md), preserved predecessor, existing Phase 07 NEDS plan. |
| AC07.02-02 | FR/NFR source scope and rights, Gate A pending material evidence. |
| AC07.02-03 | NFR-01/02/12 and D03, Gate B synthetic probes show same-identity access. |
| AC07.02-04 | NFR-03/09/11, Gate C tested downloader and unverified final delivery route. |
| AC07.02-05 | ADR-04, Gate D exact isolated wheel and synthetic local reader. |
| AC07.02-06 | D03 and Gate E, no resolver request while pre-transfer conditions are open. |
| AC07.02-07 | FR-01/02/07/16/17/18, source staging and prefix tests only, real checks withheld. |
| AC07.02-08 | P07-02-VERIFY, reproducible patch and independent-review package. |

## Task 07.02 · Corrective Iteration 01 · 21 December 2026

| Criteria | Trace |
|---|---|
| AC07.02-01, AC07.02-08 | TR7.2-F01/F05 · R01/R04 · P07-C1-OWN, P07-C1-LOCAL and P07-C1-QA. |
| AC07.02-02, AC07.02-03 | TR7.2-F02/F03 · R02/R03 · P07-C1-LOCAL and P07-C1-DOC. |
| AC07.02-04, AC07.02-05, AC07.02-06, AC07.02-07 | TR7.2-F04/F05 · R04 · P07-C1-QA. Mock transfer, release, prefix scale and staging. Real receipt withheld. |

See the [corrective handover](NA02_Task07_02_Corrective_Iteration_01_v1.0.md) for individual verdicts.

## Task 07.02 · Corrective Iteration 02 · 21 December 2026

| Coverage | Trace to [Iteration 02 handover](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) |
|---|---|
| AC07.02-01, AC07.02-05, AC07.02-08 | R05–R06 and R07 · P07-C2-OWN, P07-C2-LOCAL and P07-C2-QA. |
| AC07.02-04, AC07.02-06, AC07.02-07 | R07 · TR7.2-F06 and TR7.2-F07 · P07-C2-QA and P07-C2-SIM. |
| AC07.02-02, AC07.02-03, AC07.02-07 | R08 · P07-C1-LOCAL, P07-C1-DOC and P07-C2-SIM. No independent custody or release. |

## Task 07.02 · OWN-18 · 21 December 2026

| Criteria | Decision and evidence |
|---|---|
| AC07.02-01, AC07.02-05, AC07.02-06 | R09 · P07-18-OWN · Scope, isolated synthetic profile and maintenance of HOLD only. |
| AC07.02-03, AC07.02-07 | R10 · P07-18-CUSTODY · Custody fails. Real qualification unverified. |
| AC07.02-08 | R11 · P07-18-ARCHIVE · Full preservation fails verification. |
| AC07.02-02, AC07.02-04 | R12 · P07-18-DOC · Rights and route unverified. See the [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md). |

## Task 07.02 · OWN-19 · 21 December 2026

The [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md) amendment maps each unchanged OWN-15 §6 row to current evidence, DS-07 applicability, remaining work and the required decision. The deferred register separates real-source obligations from preservation.

| Original criterion | Current result | Trace |
|---|---|---|
| AC07.02-01 | Pass | R13 · P07-19-OWN and P07-C2-OWN |
| AC07.02-02 | Not Yet Verified | R15 · P07-18-DOC · whole-file rights |
| AC07.02-03 | Fail | R15 · P07-18-CUSTODY · effective separation |
| AC07.02-04 | Not Yet Verified | R15 · P07-C2-QA and P07-18-DOC · delivery scope |
| AC07.02-05 | Pass for isolated synthetic testing only | R13 · P07-C2-QA |
| AC07.02-06 | Pass for HOLD only | R15 · P07-19-HOLD · no real receipt |
| AC07.02-07 | Not Yet Verified | R14–R15 · P07-19-PLAN · real qualification deferred |
| AC07.02-08 | Fail for full preservation | R13–R14 · P07-18-ARCHIVE and P07-19-HOLD · separate exception |

## Task 07.02 · OWN-20 · 21 December 2026

| Decision | Trace |
|---|---|
| D07.02-R16 | P07-20-OWN · [Accepted plan](NA02_Phase07_Plan_v1.1.md) and original OWN-15 §6 retained. |
| D07.02-R17 | P07-20-RUN, P07-20-REFUSAL and P07-20-REPLAY · Steps 1–5 passed for the DS-07 in-memory workflow. |
| D07.02-R18 | P07-20-REVIEW · Independent review pending. Separate Project Owner decision for the synthetic milestone. |

AC07.02-01 through AC07.02-08 retain the OWN-19 results above. All eight deferred requirements remain open. The engineering result leaves DS-08 on HOLD, the 139 and 18 external members unverified and the earlier host discrepancies unresolved. No archive search or scope progression.

## Task 07.02 · OWN-21 · 21 December 2026

| Decision | Evidence and disposition |
|---|---|
| D07.02-R19 | [P07-21-ACCEPT](EVIDENCE_LOG.md) and P07-21-LIMIT resolve D07.02-R18. The owner accepted the valid case, duplicate refusal and clean replay for the integrated DS-07 milestone only. |
| D07.02-R20 | [OWN-21](../approvals/NA02_Task07_02_OWN21_DS07_Closure_v1.0.md) retains OWN-15 §6 and all eight deferrals in the [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md). The 139 OWN-06 and 18 OWN-08 members remain unverified. No loss is established. Historical environment differences remain open. |
| D07.02-R21 | P07-21-HANDOVER and [task status](NA02_Phase07_Task_Status.md) record the governance boundary. Stop after one receipt. Task 07.02 and Phase 07 remain In Development. |

| Original criterion | Unchanged disposition | Related DS-08 gate |
|---|---|---|
| AC07.02-01 | Pass | — |
| AC07.02-02 | Not Yet Verified | A · rights · Not Yet Verified |
| AC07.02-03 | Fail · independent custody | B · custody · Fail |
| AC07.02-04 | Not Yet Verified | C · route · Not Yet Verified |
| AC07.02-05 | Pass for the isolated synthetic profile only | D · reader · Pass for isolated synthetic work only |
| AC07.02-06 | Pass for compliance with HOLD only | E · release · Fail |
| AC07.02-07 | Not Yet Verified | — |
| AC07.02-08 | Fail · full preservation | — |

## Task 07.02 · OWN-22 · 21 December 2026

| Decision | Evidence and effect |
|---|---|
| D07.02-R22 | [P07-22-REVIEW](EVIDENCE_LOG.md) · OWN-21 accepted. All eight AC07.02 results above, all five gates and eight deferrals under the [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md) stand. |
| D07.02-R23 | P07-22-AC · AC07.02-02 and -04, gates A and C remain Not Yet Verified. Draft B concerns gate C. |
| D07.02-R24 | P07-22-B · AC07.02-03 and gate B remain Fail. Gate D passes only for isolated synthetic work. Gate E remains Fail. AC07.02-06 passes only for observing HOLD. |
| D07.02-R25 | P07-22-HANDOVER · AC07.02-08 remains Fail. All 157 members are unverified and prior environment differences remain unresolved. See [OWN-22](../approvals/NA02_Task07_02_OWN22_DS08_Reassessment_v1.0.md). |

## Task 07.02 · OWN-23 · 21 December 2026

| Decision | Evidence and effect |
|---|---|
| D07.02-R26 | [P07-23-BC](EVIDENCE_LOG.md) · OWN-22 accepted. The sole operator does not establish independent custody. The eight AC07.02 results, five DS-08 gates and eight deferrals under the [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md) stand. |
| D07.02-R27 | P07-23-B · Development diagnostics only if separately approved. Keep protected dates and exposure exclusions intact. |
| D07.02-R28 | P07-23-C · Source screening only. Rights, route, custody and real structural qualification remain open. |
| D07.02-R29 | P07-23-REVIEW · Proposed amendment in [OWN-23](../approvals/NA02_Task07_02_OWN23_Single_Operator_Assessment_v1.0.md). Stop for independent review. AC07.02-08 remains Fail with 157 external members unverified and historical environment differences unresolved. |

## Task 07.02 · OWN-24 · 21 December 2026

| Decision | Evidence and effect |
|---|---|
| D07.02-R30 | P07-24-OWN · [Source register](DATA_SOURCE_REGISTER.md) retains UCI 502. [Pilot comparator](NA02_Commercial_Pilot_Requirements_v0.1.md) governs weekday selection. |
| D07.02-R31 | P07-24-B · [OWN-24](../approvals/NA02_Task07_02_OWN24_Method_B_C1_Qualification_v1.0.md) records the approved Method B amendment alongside the unchanged [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md). |
| D07.02-R32 | [P07-24-C1](EVIDENCE_LOG.md) · C1 documentary scope only. No empirical result or change to DS-08 gates. |
| D07.02-R33 | P07-24-HOLD · All eight original results and deferrals stand. AC07.02-08 remains Fail. The 139 + 18 external members and historical environment differences remain unresolved. |

## Task 07.02 · OWN-25 · 21 December 2026

| Decision | Evidence and effect |
|---|---|
| D07.02-R34 | P07-25-OWN · [OWN-25](../approvals/NA02_Task07_02_OWN25_C1_Manual_Plan_v1.0.md) retains all eight AC07.02 results, five DS-08 gates and eight deferrals under the [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md). AC07.02-08 remains Fail. All 157 external members remain unverified and historical environment differences remain open. |
| D07.02-R35 | [P07-25-ROWS](EVIDENCE_LOG.md) · TR7.2-F06 historical and live synthetic balances agree. No C1 allocation follows. |
| D07.02-R36 | P07-25-PLAN · Manual planning only. No change to rights, custody or release. |
| D07.02-R37 | P07-25-REVIEW · Unsent internal enquiry. Stop for independent review within Task 07.02. |

## Task 07.02 · OWN-26 · 21 December 2026

| Decision | Evidence and effect |
|---|---|
| D07.02-R38 | P07-26-OWN · [OWN-26](../approvals/NA02_Task07_02_OWN26_C1_Contact_and_Manual_Access_v1.0.md) preserves all criteria, deferrals, DS-08 gate results and preservation exceptions. |
| D07.02-R39 | P07-26-PLAN · [Planning rule](DECISION_REGISTER.md) only. No change to TR7.2-F06 or C1 allocation. |
| D07.02-R40 | [P07-26-ACCESS](EVIDENCE_LOG.md) · [Source register](DATA_SOURCE_REGISTER.md) distinguishes intermediary support from direct contact. |
| D07.02-R41 | P07-26-REVIEW · HOLD for both sources. No admission, substitution or progression. |

## Task 07.02 · OWN-27 and OWN-28 · 21 December 2026

| Decision | Evidence |
|---|---|
| D07.02-R42–R45 | P07-27-NOTICE · [Used contact authority](DECISION_REGISTER.md#own-27). |
| D07.02-R46–R47 | P07-28-PLAN · [Source mapping](DATA_SOURCE_REGISTER.md#own-28). |
| D07.02-R48–R49 | P07-28-PLAN and P07-28-RECEIPT · [OWN-28](DECISION_REGISTER.md#own-28) delivery decisions and review boundary. |

All eight AC07.02 results, five DS-08 gates and eight deferrals stand. AC07.02-08 remains Fail. The 157 external archive members remain unverified. Historical environment differences remain open.

## Task 07.02 · OWN-29 · 21 December 2026

| Decision | Evidence |
|---|---|
| D07.02-R50 | P07-28-PLAN, P07-28-RECEIPT and independent review accepted under [OWN-29](DECISION_REGISTER.md#own-29). |
| D07.02-R51–R52 | P07-29-INPUT, P07-29-CHECK and P07-29-REPLAY cover the separate offline exercise. |
| D07.02-R53 | P07-29-REVIEW retains all HOLDs, deferrals and gates. AC07.02-08 remains Fail. No real-data acceptance criterion changed. |

## OWN-31

21 December 2026 · Task 07.02 · D07.02-R54–R55 → P07-30-ACCEPT · D07.02-R56–R57 → P07-31-PLAN and [UCI 352](DATA_SOURCE_REGISTER.md#own-31) · D07.02-R58–R59 → [pilot plan](NA02_PHASE_07_WORK_START.md#own-31) and P07-31-RECEIPT.

The [original criteria and evidence](NA02_Phase07_Plan_v1.1.md) stand. The last column describes limits on the proposal. It grants no UCI clearance.

| Criterion | Retained result | Scope and outstanding evidence |
|---|---|---|
| AC07.02-01 | Pass | Original scope and predecessor. Pilot planning only. |
| AC07.02-02 | Not Yet Verified | Whole-file rights, attribution, privacy and retention. |
| AC07.02-03 | Fail | Independent custody. A sole operator cannot demonstrate separation. |
| AC07.02-04 | Not Yet Verified | Bounded transport, delivery and provenance. |
| AC07.02-05 | Pass for isolated synthetic testing only | No qualified Excel reader. |
| AC07.02-06 | Pass for HOLD only | No real receipt or release. |
| AC07.02-07 | Not Yet Verified | Real qualification, cohort and adapter. |
| AC07.02-08 | Fail for full preservation | All 157 external members remain unverified and historical environment exceptions remain unresolved. |

All five DS-08 gates and eight deferrals remain unchanged. No admission or phase transition.

## OWN-32

22 December 2026 · [OWN-32](DECISION_REGISTER.md#own-32) · P07-32-OWN and P07-32-PACK support D07.02-R60. P07-32-FOCUS covers D07.02-R61 (TR7.2-F08) and R62 (TR7.2-F09). P07-32-REPLAY and P07-32-LIMIT cover R63 (TR7.2-F09). P07-32-REVIEW awaits independent assessment.

All [eight results](TRACEABILITY_MATRIX.md#own-31) and deferrals stand. AC07.02-01 remains Pass for scope. AC07.02-02, -04 and -07 remain Not Yet Verified for rights and retention, transport and qualification. AC07.02-03 remains Fail for independent custody. AC07.02-05 passes only within isolated synthetic testing and -06 only for HOLD. AC07.02-08 remains Fail for full preservation. The 157 external members and historical environment exceptions remain unresolved. No DS-08 gate changed.

## OWN-33

22 December 2026 · [OWN-33](DECISION_REGISTER.md#own-33) · P07-33-OWN and P07-33-PACK establish D07.02-R64. P07-33-CHECK covers R65 (TR7.2-F10), R66 (TR7.2-F11) and the R67 recovery cases (TR7.2-F12). P07-33-REPLAY verifies the corrected arithmetic and mock accounting. P07-33-REVIEW awaits independent assessment.

All [eight results](TRACEABILITY_MATRIX.md#own-31), five DS-08 gates and eight deferrals stand. AC07.02-01 remains Pass. AC07.02-02, -04 and -07 remain Not Yet Verified. AC07.02-03 remains Fail for independent custody. AC07.02-05 passes only for isolated synthetic tests and -06 only for HOLD. AC07.02-08 remains Fail for full preservation with 157 unverified external members and unresolved historical environment differences.

## OWN-35

22 December 2026 · D07.02-R68–R71 → P07-34-ACCEPT under [OWN-34](DECISION_REGISTER.md#own-34). D07.02-R72 → P07-35-OWN. R73 → P07-35-BYTES. R74 → P07-35-SPACE. R75 → P07-35-REVIEW under [OWN-35](DECISION_REGISTER.md#own-35). The latter assessment awaits independent review.

All [eight results](TRACEABILITY_MATRIX.md#own-31), five DS-08 gates and eight deferrals remain unchanged. AC07.02-01 remains Pass. AC07.02-02, -04 and -07 remain Not Yet Verified. AC07.02-03 remains Fail for independent custody. AC07.02-05 and -06 pass only for synthetic isolation and maintaining HOLD respectively. AC07.02-08 remains Fail for full preservation. All 157 external members remain unverified and historical environment exceptions remain open.

## OWN-36

22 December 2026 · [Decisions](DECISION_REGISTER.md#own-36) → [evidence](EVIDENCE_LOG.md#own-36). D07.02-R76 → P07-36-ACCEPT. R77 → P07-36-POLICY and the [planning amendment](NA02_PHASE_07_WORK_START.md#own-36). R78 → P07-36-LOCAL. R79 → P07-36-SPACE and P07-36-REVIEW.

OWN-35 accepted for offline scope. OWN-36 awaits review. Preserve all [eight outcomes](#own-31), including AC07.02-03 and AC07.02-08 Fail, 157 unverified external members, historical environment exceptions, the protected 252 dates and supplier evaluation exclusion. No operational eligibility follows.

## OWN-37

22 December 2026 · [Decisions](DECISION_REGISTER.md#own-37) → [evidence](EVIDENCE_LOG.md#own-37). D07.02-R80 → P07-37-ACCEPT. R81 → P07-37-BODY. R82 → P07-37-GRANT. R83 → P07-37-REVIEW.

OWN-36 accepted for synthetic engineering only. OWN-37 awaits independent review. Preserve all [eight outcomes](#own-31), including AC07.02-08 Fail, the 157 unverified external members, environment exceptions, 252 protected dates and supplier evaluation exclusion.

## OWN-40

22 December 2026 · [OWN-38](DECISION_REGISTER.md#own-38) R84–R86 → P07-38-CLOSE. [OWN-40](DECISION_REGISTER.md#own-40) R87 → P07-40-PLAN. R88 → P07-40-PACK, P07-40-QA, P07-40-NB, P07-40-140 and P07-40-147. R89 → P07-40-REVIEW. See the [evidence](EVIDENCE_LOG.md#own-40).

The [source-readiness panel](../../../src/na02/synthetic_readiness.py), [figures](../../../src/na02/readiness_figures.py), [focused checks](../../../tests/contract/test_synthetic_readiness.py) and [Notebook 01](../../../notebooks/01_synthetic_source_readiness.ipynb) support synthetic evidence only. Preserve all [eight outcomes](#own-31) and [empirical deferrals](NA02_Phase07_Plan_v1.1.md).
