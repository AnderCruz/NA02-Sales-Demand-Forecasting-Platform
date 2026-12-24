# NA02 Phase 07 plan

9 December 2026 · Data Acquisition & Integration · OWN-14 · In Development

| NEDS §3 element | Plan |
|---|---|
| 1. Objectives | Qualify a candidate benchmark and, after authorisation, integrate one reproducible source while retaining target semantics and protecting evaluation. |
| 2. Scope | Task 07.01 covers official documentation, public metadata and planning. Tasks 07.02 acquisition/integration and 07.03 admission/handover need separate authority. DS-07 remains synthetic engineering only. DS-08 remains conditional. Track B stays on hold. |
| 3. Technical requirements | Pin publisher, original train object, revision, bytes, content integrity and rights. Check lineage, keys, units, calendar, time and schema mapping. Preserve failure isolation, idempotency, 350,000,000 transfer bytes, at most 1,000 series and 500,000 projected rows, four workers, 6 GiB RSS target, 8 GiB stop or reduce, 20 GiB physical free and €0 additional spend. |
| 4. Implementation activities | 07.01 qualifies documentation and metadata and proposes controls. Future 07.02 would acquire the separately approved bounded original train object and implement an adapter. Future 07.03 would validate, admit where warranted and hand over actual coverage and limitations. |
| 5. Expected deliverables | Official source evidence and object pin, rights assessment, field mapping, cohort and custody protocol, minimal dependency and acquisition proposals, planned tests and compact handover. Later work needs actual manifests and admission evidence. |
| 6. Acceptance criteria | AC07.01-01–08 cover this desk task. The Phase 07 gate needs an authorised sample ingestion, validation, lineage, coverage and gap evidence, and failure/re-run evidence. |
| 7. Testing requirements | Verify documentation, links, scope, hashes, reviewed content and existing offline regressions. Future work tests bounded transfer, integrity, schema and calendar drift, missingness, split protections, duplicates and retries. |
| 8. Documentation requirements | Use British English, dated primary citations, differentiated evidence, versioned controls, acceptance results and a reproducible patch and manifest. |
| 9. Dependencies and prerequisites | Closed Phase 06 baseline, contract v0.2, OWN-14, locked environment, DS-08 qualification and later specific authority, trusted train pin, rights, capacity and holdout safeguards. |
| 10. Completion status | Phase 06 Completed under OWN-14. Phase 07 In Development. Task 07.01 is the sole activity. Tasks 07.02/03 and Phase 08 remain Planned and unauthorised. |

## Task 07.01 criteria

| ID | Criterion |
|---|---|
| AC07.01-01 | OWN-14 recorded, Phase 06 closed, plan has all ten NEDS elements, work limited to 07.01. |
| AC07.01-02 | Source identification, immutable revision, exact original train object, documented size and digest independently traceable; unknowns explicitly block proposed acquisition. |
| AC07.01-03 | Rights/attribution, permitted purpose, output restrictions and retention proposal evidenced; uncertainties resolved or flagged as blockers. |
| AC07.01-04 | Field-level v0.2 mapping and unsupported fields, stock/units/calendar/time caveats documented without real rows. |
| AC07.01-05 | Training-only cohort plan, restricted steward controls, provider eval exclusion and internal holdout safeguards defined. |
| AC07.01-06 | Minimal dependency proposal, transfer/storage bounds and failure/re-run test plan justified without installation or data transfer. |
| AC07.01-07 | Baseline, lock, environments, intentional variants and archives preserved; documentary/offline evidence and scoped security checks recorded. |
| AC07.01-08 | Review package complete; explicit GO/HOLD recommendation for proposed next authority, with exact decisions requested and no unauthorised work. |

## Integrated Task 07.02 under OWN-15

[OWN-15](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md) accepts 07.01 and conditionally authorises integrated implementation with five mandatory gates. Recheck rights, evidence named custody and access, implement bounded transfer, verify a separate DuckDB reader using synthetic fixtures and recheck resources before any real resolver request. Preserve the acceptance criteria AC07.02-01–08 and scoped independent review. The current disposition is HOLD for transfer. [DS-08 transfer gates](NA02_DS08_Transfer_Gates_v1.0.md)

21 December 2026 · [OWN-18](../approvals/NA02_Task07_02_OWN18_Acceptance_v1.0.md) accepts Iteration 02 in the synthetic scope and the addendum as a record. The [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) records D07.02-R09 to R12. DS-08 remains on HOLD. Stop at independent review within 07.02. Any real access requires fresh review and explicit owner release.
