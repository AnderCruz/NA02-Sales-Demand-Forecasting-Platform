# NA02 · Phase 07 plan v1.1 | DS-07 engineering amendment

21 December 2026 · Task 07.02 · OWN-19 · For independent review

**Decision requested after review.** Authorise one small, reproducible DS-07 integration record at €0. Existing tests exercise a connected in-memory workflow. The records examined do not show one reconciled account of inputs, decisions, output identities, failure isolation and repeatability for that workflow. That is the remaining engineering evidence gap.

## D07.02-R13 · Accepted evidence

The Project Owner accepted execution of OWN-18 and its consolidated report. That review is closed. TR7.2-F06 (cumulative output) and TR7.2-F07 (observation provenance) remain closed for synthetic engineering only. The 196 local passes on 21 December are historical. They comprise 94 baseline cases including the 38 focused regressions, 44 earlier DS-08 cases, 25 from Iteration 01 and 33 from Iteration 02. The two runs exercised the same suite. No tests were repeated under OWN-19.

## D07.02-R14 · Amendment to the Phase 07 plan

This amendment retains v1.0, its 07.01 criteria and the original Phase 07 gate. The plan separates a possible engineering milestone from authorised source ingestion, freshness, provenance, rights, coverage and failure or rerun evidence required for the phase. No original requirement is waived.

| NEDS §3 element | Current plan |
|---|---|
| 1. Objective | Demonstrate one deterministic path from existing DS-07 inputs to a checked synthetic view. |
| 2. Scope | Track A, handwritten literal-v1 fixtures only. No real intake, persistence layer, model or empirical validation. |
| 3. Technical requirements | Unchanged v0.2 contracts, manifest integrity, point-in-time joins, fixed eligibility, explicit exclusions and reproducible digests. |
| 4. Activities | Review this plan now. Only after approval, collect the evidence in steps 1–5 below. |
| 5. Deliverable | One redacted record covering a valid run, a controlled refusal and a clean replay. |
| 6. Acceptance | Reconcile every count and digest below. Record any deviation as unresolved. Keep the original criteria separate. |
| 7. Verification | Compare the two valid results against predeclared expectations and each other. Check that rejection produces no accepted output. |
| 8. Documentation | Record scenario, versions, commands, outcomes, skipped work, resources, limitations and review decision. |
| 9. Dependencies | OWN-11 fixture scope, OWN-13 contract acceptance, existing verified offline profile, unchanged lock and new owner authority. |
| 10. Status | Task 07.01 Completed in documentary scope. Task 07.02 and Phase 07 In Development. Task 07.03 and Phase 08 Planned and unauthorised. |

### Proposed demonstration and checks

All counts below are planning expectations inferred from existing definitions. Evidence names refer to the contract fixtures and tests. P06-CORR and P06-ACCEPT document the earlier v0.2 work.

| Step and existing evidence | Required result in the proposed record |
|---|---|
| 1. Identify inputs. `fixtures.py` partitions, `test_schema.py`, `test_inputs.py` manifest cases. | Pin fixture source digest, literal-v1, v0.2 and synthetic engineering purpose. Reconcile nine default partitions and 46 records across products, store, assortment, trading days, prices and promotions, sales and adjustments. Retain counts and canonical SHA-256 per partition. Stock is a separate fixture case. |
| 2. Integrate as of issue. `Inputs`, `test_inputs.py` reference, vintage, sales and plan cases. | Join by scope, effective key, unit, calendar and assortment. Require proof and arrival for row and receipt by 06:00 UTC on 7 December 2026. Expect seven eligible manifests at cut-off. Exclude the future sale and realised promotion. Keep the issued plan and withhold revisions received after cut-off. Eight gross units remain eight after separate adjustments. Missing, zero, closed, unranged and censored states stay distinct. |
| 3. Bind the output. `original`, `forecast`, `test_forecasts.py` and `test_binding.py`. | Fix the default one-series cohort before inspecting later support. Verify eligibility per date, input fingerprint, cohort, original attempt and snapshot receipt. Scheduled issue at 07:00 UTC, first confirmed visibility at 07:35, deadline at 08:00. Require 28 unique D+1…D+28 calendar leads with ordered native P10/P50/P90 or reasoned nulls. Check Day H and Days 1–H at 7, 14 and 28 without changing the grid. |
| 4. Reconcile. `test_evaluation.py` constructs `fixture_view` and calls `validate_evaluation`, which validates the snapshot. | Freeze synthetic actuals at D+35, 23:00 UTC, separately from the issue cut-off. Bind the frozen actual selection and comparator evidence to the original visible snapshot. Expect 28 cells, one included at lead 7 and 27 excluded for absent comparators. Keep actual states even for excluded cells. No scoring. |
| 5. Isolate failure and replay. Existing duplicate-partition case in `test_inputs.py` and content substitution case in `test_binding.py`. | Reuse the existing duplicate-partition scenario. Require `DUPLICATE_PARTITION` before output and an unchanged accepted record. Rebuild from the original inputs in a fresh process. Match the ordered manifest, cut-off, cohort, snapshot, actual-selection, comparator and view digests and counts. Keep timing and resource measurements outside the deterministic comparison. |

Use the default one-series case throughout. Cite existing edge-case evidence for stock, unit separation, missing values and corrections without repeating those tests. A hand-authored quantile grid supplies the values. No forecast is fitted.

The DS-08 synthetic Parquet reader, 504,000-group scale exercise and single-operator schedule rehearsal cover different inputs and controls. None supplies the DS-07 integration record. DS-07 receipts demonstrate logical binding only.

### Original criteria and current decisions

Each ID refers to the identically numbered row of OWN-15 §6, “Task 07.02 acceptance criteria and evidence”. The original text controls. The decision column gives remaining action for the owner after review.

| ID and original subject | Current result and evidence | DS-07 applicability | Remaining work and decision |
|---|---|---|---|
| AC07.02-01 · Scope, decisions and predecessor | Pass. OWN-15 accepted 07.01. Prior review confirmed the preserved baseline. | Carry the scope and provenance into the record. | Review v1.1 and decide whether to authorise the demonstration. |
| AC07.02-02 · Rights, attribution and retention | Not Yet Verified. OWN-18 R12 leaves whole-file rights open. | OWN-11 covers invented fixtures only. | Resolve rights and record the owner disposition before any transfer. |
| AC07.02-03 · Independent roles, access and audit | Fail. Both sentinel exercises allowed development access. | Fixture restrictions support purpose checks only. | Evidence independent roles and denial or approve reassessment under an amended design. |
| AC07.02-04 · Downloader, failures and delivery | Not Yet Verified. Mock tests passed. Exact onward delivery remains open. | Local refusal and replay only. | Verify the route and independently controlled limits before deciding on release. |
| AC07.02-05 · Isolated reader and preservation | Pass for isolated synthetic testing only. Verified DuckDB 2.0.1 profile. Earlier host drift remains open. | DS-07 uses the existing in-memory contracts. | Retain the qualified scope. Decide on any wider runtime use separately. |
| AC07.02-06 · Verified receipt or explicit HOLD | Pass for HOLD only. Zero real requests, bytes, scans and outputs. | Synthetic manifests cannot establish supplier receipt. | Maintain HOLD until all gates, fresh review and explicit release. Then require verified custody and integrity. |
| AC07.02-07 · Qualification, cohort and adapter | Not Yet Verified. Synthetic staging and prefix checks only. | Steps 1–4 show the intended contract path. | Decide on the DS-07 record separately. Real qualification needs authorised structural evidence. |
| AC07.02-08 · QA, reproducibility and preservation | Fail for full preservation. Historical QA and review packages exist. External and host gaps persist. | Step 5 and the consolidated record address replay only. | Review the record and decide how to carry the preservation exception. Retain the failed disposition while unresolved. |

### Future synthetic closure proposal

Propose one offline worker, one fixed series and origin, two valid passes and one rejected input. Use the recovered CPython 3.12.16 profile with existing dependencies. Keep the 20 GiB physical reserve, 6 GiB RSS target and 8 GiB stop. Record elapsed time, peak memory, rows, storage and exits. Keep the 500,000-row cumulative ceiling and all stricter source controls. No transfer allowance is invoked. No new fixtures, downloads, full-suite rerun, persistent data store or spend. Stop on unexpected access, mismatch or resource breach.

Only propose closure of the **synthetic engineering scope** after all five checks reconcile, an independent reviewer verifies reproducibility, and the owner explicitly accepts the bounded claim and disposition of open exceptions. Any failure leaves that proposal open. No automatic task acceptance, phase closure, admission or transition follows.

## D07.02-R15 · Deferred branch

**DS-08 HOLD.** Gates A (rights) and C (route) remain Not Yet Verified. B (custody) and E (release) remain Fail. D (reader) remains Pass for isolated synthetic work only. Reconsider only on material new evidence or a separately approved design change. Both questions to the publisher and platform remain unsent. Preserve the current custody rule, exclude provider evaluation and protect the internal holdout. The 140/56/56 exercise remains synthetic with the last 56 dates unused.

| Deferred requirement | Evidence to reconsider | Owner decision required |
|---|---|---|
| Rights | Authority for the full file including weather and calendar fields, confidentiality, privacy, attribution and retention. | Accept a documented private research basis or retain HOLD. |
| Custody | Independent role appointments, audit control and effective authorised access and analyst denial across Linux and Windows. | Approve verified controls or separately amend and reassess the design. |
| Route | Trusted exact destination and redirect scope for the pinned object, independent byte and output controls. | Approve delivery scope after review. No probe implied. |
| Real receipt | Before transfer, A–E evidence, capacity and fresh review. Afterwards, sealed length, observed SHA-256, quarantine and lineage. | Explicitly release the bounded transfer first. Assess receipt separately. |
| Data quality | Authorised schema, units, normalisation timing, duplicate, maturity, missingness and stock checks with reason counts. | Accept a supported scope or require remediation. |
| Representativeness | Frozen population, selection bias and coverage against 95% reconciliation, 500 series, ten stores and five useful origins. | Decide supported population and claims. UK relevance requires separate evidence. |
| Empirical validation | Eligible real observations, point-in-time availability, frozen evaluation protocol, comparators and protected assessment. | Separately authorise future validation and review results. |
| Source admission | Verified receipt, structural qualification, coverage and limitations dossier. | Separately authorise 07.03 before considering admission. |

**Separate preservation exception.** The 9 December check remains historical. OWN-18 left 139 OWN-06 and 18 OWN-08 members unverified, with no current comparisons. Neither integrity nor loss is established. Earlier host fingerprints still differ. Suspend searches until new location or access evidence exists. Authenticate original indexes before any later authorised comparison. The owner must separately resolve or explicitly carry the archive and host exceptions. An exception cannot establish verification.

Track B stays on hold. No claims of forecast accuracy, blinded evaluation, latent demand, UK effectiveness or commercial readiness. The next permitted step is independent review of this plan only.

## Controlled references

- [Earlier plan v1.0](NA02_Phase07_Plan_v1.0.md) · [Task status](NA02_Phase07_Task_Status.md) · [OWN-19](../approvals/NA02_Task07_02_OWN19_DS07_Planning_Decision_v1.0.md) · [Traceability](TRACEABILITY_MATRIX.md)
- [OWN-15 scope](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md) · [Iteration 02](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) · [Accepted OWN-18 update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) · [Custody rule](NA02_DS08_Cohort_and_Holdout_Protocol_v1.0.md)
- [DS-07 authority](DATA_SOURCE_REGISTER.md) · [v0.2 contract guide](../../contracts/README.md) · [Dictionary](../../contracts/data-dictionary-v0.2.md) · [Catalogue](../../contracts/schema-v0.2.json)
- [Fixture definitions](../../../tests/contract/fixtures.py) · [Schema](../../../tests/contract/test_schema.py) · [Inputs](../../../tests/contract/test_inputs.py) · [Forecasts](../../../tests/contract/test_forecasts.py) · [Binding](../../../tests/contract/test_binding.py) · [Evaluation](../../../tests/contract/test_evaluation.py)
