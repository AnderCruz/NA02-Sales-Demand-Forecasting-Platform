# NA02 Phase 02 Plan

**Revision** 0.1 · **Date** 2026-12-07 · **Phase** 02 — Business & Functional Requirements · **Lifecycle status** In Development  
**Authority** OWN-01 and P02-IN-03 · **Governing standard** NEDS v1.1 and ADP v1.0

## Ten NEDS planning elements

| Element | Plan |
|---|---|
| 1. Objectives | Translate the approved business definition into testable business, functional, non-functional and commercial-pilot requirements and an owner-reviewable MVP backlog. |
| 2. Scope | One task for the regional UK grocery case. Specify observed-sales semantics, planner workflow, forecast products and boundaries, with Track A and Track B evidence distinguished. Phase 01 closure and approved decisions are the baseline. |
| 3. Technical requirements | Define target and trading date, original forecast origin and data cut-off, daily leads 1–28, day/window scoring at 7/14/28, P10/P50/P90, aggregation, batch delivery, safe fallbacks, interface parity and service/security targets. Define matched comparator and evidence gates. |
| 4. Implementation activities | Task 01 checks Current inputs and Phase 01 closure, records the phase plan, drafts requirements and backlog, reconciles registers, verifies the documentation and packages the handover. No additional execution task is required unless review identifies remediation. |
| 5. Expected deliverables | Phase plan, BRD, functional/non-functional specification, pilot requirements, backlog, updated governance records, evidence, handover and one ZIP with a replacement manifest. |
| 6. Acceptance criteria | Apply P02-AC01–P02-AC09 below. Separate drafting acceptance from technical review, owner gate approval and later product or pilot verification. |
| 7. Testing requirements | Check input provenance, decisions and due points, phase status, scope and traceability, local Markdown links, stable IDs, worked forecast semantics, exception scenarios and merge simulation/CRC. Product tests in the specifications are planned evidence. |
| 8. Documentation requirements | Editable British English Markdown, explicit version/status, source references, requirement IDs, acceptance cases and preservation of completed-phase history. Owner communication in Brazilian Portuguese. |
| 9. Dependencies and prerequisites | Current ZIP members, approved closure OWN-01, recommendations TR-F01–TR-F06, authoritative status/decision records and Phase 02 launch. Named retailer, approved samples and source rights are prerequisites of later work as specified. Formal technical review and owner sign-off gate the transition. |
| 10. Completion status | Incoming pack showed Phase 01 Completed and Phase 02 Planned. Phase 02 and Task 01 moved to In Development when this plan was recorded. Phase 03 is Planned. |

## Task 01 — Requirements Definition & MVP Backlog

| Work step | Inputs and action | Expected output and check |
|---|---|---|
| 01.1 | Use Current governance, Charter, decisions and launch. Establish boundaries, inputs, proposed outcomes and gate. | Recorded plan, status and source inventory. |
| 01.2 | Define personas, requirements, workflows, logical data and service behaviour, acceptance cases and pilot evidence. | Review drafts linked to Charter, PO decisions and TR conditions. |
| 01.3 | Prioritise MVP and assign later ownership. Reconcile registers, verify package and hand over for review. | Backlog, traceability, register revisions and ZIP with manifest and criterion assessment. |

These steps are subdivisions of the single authorised task. Phase 03 work is a gated dependency.

| ID | Phase 02 task acceptance criterion |
|---|---|
| P02-AC01 | Current inputs and approval verified. Ten NEDS elements and single-task scope recorded. Preserve all Phase 01 approved decisions and TR due points. |
| P02-AC02 | BRD covers buyers, personas, workflows, use cases, stories, scope, outcomes and business requirements traced to the approved Charter. |
| P02-AC03 | Functional requirements provide measurable acceptance for target, timing, horizons/windows, quantiles/point forecasts, aggregation, planning inputs, human review, freshness, exceptions, fallback, dashboard, CSV and versioned read-only API. |
| P02-AC04 | Non-functional requirements have testable security, privacy, audit, accessibility, speed, availability, freshness, workflow and recovery criteria. Thresholds are proposed and scoped. |
| P02-AC05 | Track A workflow acceptance and Track B commercial readiness have separate data/comparator conditions, supported metrics, approval gates and stop rules. |
| P02-AC06 | Prioritised backlog includes Must, Should, Could and Out of scope and covers all requirements. Core deferral requires an owner decision. No technology or source selected. |
| P02-AC07 | Registers updated consistently. Requirements map to Charter, checks, evidence and acceptance status. Risks and owner decisions are explicit. |
| P02-AC08 | All new and replacement Markdown is packaged once, with import manifest, evidence and criterion-level handover. The package can be applied without dropping Phase 01 history. |
| P02-AC09 | Independent Phase 02 technical review, explicit owner requirements decision and Phase 03 transition approval are recorded after evidence review. |

See [handover](NA02_Phase02_Task01_Handover_v0.1.md) for assessed results and [project status](PROJECT_STATUS.md) for the active gate.
