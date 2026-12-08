# NA02 Phase 01 plan

**Revision** 0.1 · **Date** 2026-12-07 · **Phase** 01 — Project Definition & Business Case · **Task** 01 — Project Definition & Business Case · **Lifecycle status** In Development

## Ten NEDS planning elements

| NEDS §3 element | Phase 01 plan |
|---|---|
| 1. Objectives | Define a decision-ready business case for Nowa Demand Intelligence and give the Project Owner a basis for approving the UK grocery scope. |
| 2. Scope | One task covering market context, proposed buyer, business decisions, forecast scope, alternatives, economic case, feasibility signals and gate evidence. Domain choices are proposals. |
| 3. Technical requirements | Specify observed-sales and conditional latent-demand concepts, grain, horizons, quantiles, point-in-time inputs, data risk and planned delivery surfaces. Defer binding specifications and tests to their authorised phases. |
| 4. Implementation activities | Task 01 reads the controlled inputs, records the initial baseline, researches primary sources, drafts the charter and governance records, checks consistency and hands the actual drafts to Chat and the owner. This activity is documentation and desk research. |
| 5. Expected deliverables | Charter and Business Case, this plan, master plan, decision, risk, data and ADR registers, traceability, evidence, NEDS compliance, status and handover, all in editable Markdown. |
| 6. Acceptance criteria | AC01–AC09 below. Gate closure requires review and explicit owner sign-off, with Phase 02 separately governed by the recorded transition. |
| 7. Testing requirements | Check source-to-claim fit, scenario arithmetic, required files and phase rows, local links, traceability, input integrity and criterion coverage. No application, data-ingestion, modelling or deployment tests apply to this documentation task. |
| 8. Documentation requirements | British English, version and phase/task on each controlled record, evidence IDs and URLs with access dates, decisions and assumptions distinguished from facts, criterion-level handover results. Owner-facing explanation in Brazilian Portuguese. |
| 9. Dependencies and prerequisites | Nine supplied inputs and approved methodology/task start. Chat review and explicit owner approval required for the gate. Public documentation supports desk research. Client data, licence approval and feasibility evidence are downstream dependencies. |
| 10. Completion status | Starter baseline was Planned for all 14 phases. Phase 01 and Task 01 moved to In Development when this plan was recorded. All other phases remain Planned. See [project status](PROJECT_STATUS.md) and [handover](NA02_Phase01_Task01_Handover.md). |

## Task 01 acceptance criteria

| ID | Check and acceptable evidence |
|---|---|
| AC01 | All supplied governing inputs read and identified. Methodology approvals carried forward, scope bounded to Task 01 and all ten planning elements recorded. Check inputs, plan, phase rows and decisions. |
| AC02 | Charter explains UK grocery problem, proposed buyer and users, decisions, value proposition, MVP and release boundaries. Inspect Charter §§1–3. |
| AC03 | Forecast proposal explains SKU–store–day, 7/14/28 days, P10/P50/P90, roll-ups, planned promotions and calendar, stockout censoring, surfaces and downstream dependencies. Inspect Charter §§3 and 5. |
| AC04 | Current market context and relevant incumbent alternatives are compared against primary evidence. Check citations, provenance, limitations and separation of vendor claims from findings. |
| AC05 | Data candidates and critical uncertainties are recorded, with next evidence, rights constraints, fallback and stop conditions. Check Charter, Data Source Register and Risk Register. |
| AC06 | Reference effort and cost preserved. Any accelerated scenario has assumptions. Success criteria, comparator and ROI formula are measurable and distinguish illustrative values from actual evidence. Check Charter §§6–8 and recalculate scenarios. |
| AC07 | All 12 requested drafts exist and align. Check IDs, phases, risks, decisions, file links, evidence and criterion mappings. |
| AC08 | Handover covers outcomes criterion by criterion, evidence gaps, gate recommendation and next eligible action. Check original inputs and task-boundary compliance. |
| AC09 | Chat technical review and explicit Project Owner scope and transition sign-off recorded before closure or advancement. Check actual dated review and decision evidence. |

The drafting checks can pass while AC09 remains unverified. The gate tests the business case and the declared limits of the evidence. It does not validate customer demand, dataset rights, model performance or production readiness.
