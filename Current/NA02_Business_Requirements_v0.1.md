# NA02 Business Requirements Document

**Revision** 0.1 · **Date** 2026-12-07 · **Phase** 02 · **Task** 01 · **Requirements status** Proposed for technical review and owner approval

## Business purpose and ownership

Nowa Demand Intelligence is a proposed forecast review product for a UK regional grocery retailer. The first buyer is the demand planning or operations manager. A retailer would use a daily SKU–store forecast to review expected sales, promotions and practical exceptions alongside its incumbent process. The forecast can inform a planner’s decision in the retailer’s existing workflow. The planner owns all operational decisions. The business hypothesis is that forecast skill, clearer uncertainty and faster review justify the onboarding and support burden.

The [approved Charter](NA02_Project_Charter_Business_Case_v0.1.md) §§1–3 and 5–8, [closure](NA02_Phase01_Closure_v1.0.md), [Phase 01 technical review](NA02_Phase01_Technical_Review_v1.0.md) and PO-NA02-001–007 define authority. Project Owner Ander approves requirements and changes. Named retailer roles below are required for a pilot. No named retailer or commercial arrangement has been established.

| Persona or role | Decision and job to be done | Pilot accountability and evidence |
|---|---|---|
| Demand planning or operations manager | Sponsor the pilot, choose categories and stores, agree cut-offs, compare results and decide whether to pursue commercial use. | Own business KPI definitions and accept the pilot evidence with the Project Owner. Confirm buying and budget authority. |
| Demand planner or replenishment analyst | Review daily exceptions, headline error/bias, known promotions and uncertainty. Acknowledge, flag or escalate in the review workflow. Use the incumbent for operational decisions and fallback. | Provide incumbent vintages and plan context, review agreed exceptions and time defined comparison tasks. |
| Category or trading manager | Review days 7/14/28 and category totals. Check promotion and assortment context before briefing colleagues. | Confirm promotion revisions, known price assumptions and scope of category totals. |
| Store operations and finance | Check sales/availability discrepancies, define whether waste, service or margin measures are observable and validate economic assumptions. | Reconcile trading and stock records, approve cost definitions and distinguish simulated from realised outcomes. |
| IT/data steward and privacy contact | Authorise and operate the extract, monitor freshness and integrity, manage access and retention and handle incidents. | Attest to per-source permitted use and as-issued history. Approve data flow, access, audit and disposal for pilot. |
| Authorised consuming application owner | Test a read-only export or query with consistent semantics, versions and permissions. | Confirm common values across dashboard, export and API. NA03/NA09 reuse is an interface design consideration. |

## Approved scope translated into requirements

| ID | Business requirement | Acceptance evidence and Charter basis |
|---|---|---|
| BR-01 | A grocery planner can open the current forecast, drill to a SKU/store or category and review exceptions before changing any plan externally. The workflow records reviewer disposition and supports incumbent fallback. | Walk through UC-01 and UC-03 with matched planner tasks. Charter §§1–3 and PO-NA02-001/003. |
| BR-02 | The product forecasts daily observed gross retail units at SKU–store grain, explains returns treatment and preserves availability/missingness distinctions. | Demonstrate quantity and status examples in FR-01/02. Charter §§3/5 and PO-NA02-002. |
| BR-03 | The product supports daily figures through lead 28, explicit lead and window views and interpretable uncertainty at the native grain. | Check target dates, lead/window labels, P50 and quantile display in UC-01. Charter §§3/7 and TR-F02. |
| BR-04 | The three core channels share the same approved batch snapshot, values, lineage and coverage. The workflow remains readable and usable when a batch is late, partial or awaiting review. | Compare dashboard, CSV and read-only API and exercise UC-02/03. Charter §3 and PO-NA02-003. |
| BR-05 | Reviewers can see which promotion/calendar inputs and status flags were available and can trace a displayed revision without access to personal or confidential raw records. | Verify issue-time exclusion, access and evidence in UC-03/04. Charter §§3/5 and TR-F06. |
| BR-06 | Track A independently demonstrates the forecasting workflow with approved sample or fixture data, including edge cases and product acceptance checks. | Demonstrator checklist and scoped evidence labels under PIL-01/08. Charter §§5/8 and TR-F01/03. |
| BR-07 | Track B requires authorised representative UK data and a comparable incumbent forecast before any UK commercial validation claim. Score forecasts and evaluate planner workflow in shadow mode. | Named sponsor, permissions, a pinned cohort, matched comparator and prospective scorecard under PIL-02–06. Charter §§5/7/8 and TR-F01/04. |
| BR-08 | The buyer and Project Owner receive a pilot readout with support cost, evidence limitations, continuation criteria and commercial decision ownership. | Walk through PIL-07/08, economic assumptions and sign-off. Charter §§6–8, PO-NA02-005/006 and TR-F05. |

## Workflow and use cases

| Use case | Trigger and precondition | Normal flow and completion | Failure or exception route |
|---|---|---|---|
| UC-01 — Daily forecast review | Planner opens the service after the scheduled issue. User and scope are authorised. | Open the latest valid batch, confirm data timestamps and target. Inspect the category total, drill to SKU/store, switch between Day H and Days 1–H, compare P10/P50/P90 where applicable and review bias, uncertainty and planned promotion context. Add acknowledgement or escalation in a separate review record. | If coverage, freshness or availability status is degraded, follow UC-03. If the category has incomplete forecasts, show a partial total and coverage with the missing constituents. |
| UC-02 — Export or consume a batch | Analyst or authorised application selects a scope and immutable snapshot. | Set filters, refresh the displayed coverage and request CSV or query API. Verify origin, target, versions and values match the selected snapshot. Use result for review only. | Denied access returns no rows. Invalid or unsupported selection returns a documented outcome. Unavailable data carries the applicable state, with no empty-success substitute for a failed batch. |
| UC-03 — Late feed, gaps or unusual forecast | Required input is absent, stale or invalid, or an exception alert fires. | Inspect source and event timestamps, severity and affected scope. Display either a last valid labelled snapshot while it is useful or a blocked state. Planner uses the incumbent. Log acknowledgement, owner and escalation. | Quarantine failed or duplicate inputs, suppress unsupported comparisons and withhold current results. Keep original audit and publication times if a corrected batch arrives. |
| UC-04 — Prepare evidence and review a pilot | Sponsor agrees cohort, source rights, decision schedule and comparison approach. | Steward verifies inputs, planner records incumbent vintages, analysts compare matched forecasts and document missingness and subgroup effects. Buyer reviews an evidence pack and decides continuation. | Where rights, availability or vintage evidence fails, pause the affected pilot claim or restrict to Track A. Shadow evaluation alone supplies forecast and workflow evidence. |

| Story | User need and reason | Acceptance anchor |
|---|---|---|
| US-01 | As a planner, I want the day and window views clearly labelled so I can review a single future date or total exposure over a period. | Given origin D and lead 7, confirm the exact date and window labels and the point roll-up definition. FR-03–06. |
| US-02 | As a category manager, I want uncertainty and promotion context so I can prioritise a discussion with the planner. | Given a planned promotion and a later revision, show the revision available at cut-off and use an observational explanation. FR-07/10. |
| US-03 | As a planner, I want stale and missing feeds to be obvious so I can switch to my established process. | With a failed batch, show the affected scope, cutoff and fallback state and record a human review action. FR-08/09/11. |
| US-04 | As a data consumer, I want exported values to match the screen so I can explain decisions from a reproducible snapshot. | Query or export the same version and scope and reconcile forecast, status and metadata. FR-12–16. |
| US-05 | As a steward, I need intake checks and redacted audit evidence so I can investigate without sharing underlying personal data. | Reject an unapproved input field, restrict scope and show a redacted event history. FR-02, NFR-01–03. |
| US-06 | As a sponsor, I want matched evidence and transparent qualification limits so I can distinguish technical workflow readiness from a case to buy. | Check pilot eligibility and a paired scorecard with unsupported comparisons labelled. PIL-01–08. |

## Commercial and operational boundaries

Track A has a local, batch-first working assumption with all three core forecast channels available for acceptance. Track B is an authorised one-retailer shadow pilot, initially one or two categories and a small cohort to size through feasibility. A recurring promotion category and a perishable category are candidates subject to data and sponsor fit. Purchasing automation, inventory optimisation, live ERP write-back, causal promotion claims and unapproved deployment are out of scope. Any later permission to intervene, use another data source or publish results is separate. Conditional latent demand or known/scenario-price revenue views require explicit evidence and owner review under the approved Charter.

The original **6–10 weeks and £150–500 direct MVP reference** remain planning assumptions. The Charter’s accelerated demonstrator remains a separate scenario. Neither is a fixed deadline or expenditure approval. Phase 03 will re-estimate using founder availability, data scale, source rights, integration and environment evidence. Pending quantitative thresholds and technical decisions are recorded in the [Decision Register](DECISION_REGISTER.md). Scope, scheduling and adoption assumptions are in the [Risk Register](RISK_REGISTER.md).

Detailed [functional and non-functional requirements](NA02_Functional_and_NonFunctional_Requirements_v0.1.md), [pilot requirements](NA02_Commercial_Pilot_Requirements_v0.1.md), [MVP backlog](NA02_MVP_Backlog_v0.1.md) and [traceability](TRACEABILITY_MATRIX.md) are companion documents.
