# NA02 Traceability Matrix

**Revision** 0.4 · **Date** 2026-12-07 · **Phase** 02 · **Task** 01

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
