# NA02 Phase 06 plan

8 December 2026 · OWN-11 · NEDS v1.1, ADP v1.0 and NDS v1.0

| Element | Plan |
|---|---|
| 1. Objectives | Establish a tested, versioned, source-independent data foundation for daily SKU–store observed-sales forecasting; make provenance, semantics and validation explicit before acquisition. |
| 2. Scope | One integrated task 06.01 — Canonical Data Contracts, Synthetic Fixtures & Validation. Produce draft v0.1 contracts consistent with approved requirements; implement validators and fixture tests. Material contract or scope decisions remain pending owner approval. No Phase 07 ingestion. |
| 3. Technical requirements | Explicit scope/keys, units, types, nullability, constraints, time/vintage semantics, versioning, lineage, eligibility, data rights and retention; raw/processed/curated boundaries; immutable forecast/attempt identities. Local modular CPU-first code and minimal dependencies. |
| 4. Implementation activities | Reconcile existing design; define dictionary and schemas; implement reusable contract validators; generate small deterministic valid/invalid fixtures; run tests; reconcile evidence and present decision proposals. These are sequential checkpoints within one task, not separate phase transitions. |
| 5. Deliverables | Phase plan/status, dictionary and contracts with field-level rules, version/compatibility and policy notes, minimal reusable Python validation modules, deterministic synthetic fixtures and tests, traceability and compact handover/patch. |
| 6. Acceptance criteria | AC06-01–08 below. Technical verification is separate from final owner approval of contracts and phase closure. |
| 7. Testing requirements | Positive, negative, cross-entity and temporal fixtures; leakage/holdout guard checks; forecast shape, units, provenance and scope isolation; regression suite and lint; exact commands and results. No fabricated provider observations. |
| 8. Documentation requirements | British English technical documents and code; Brazilian Portuguese owner communication. Record field rules, examples, decisions, deferred controls, rights/lineage, test matrix and actual evidence. |
| 9. Dependencies and prerequisites | Verified Phase 05 baseline; OWN-11, approved PO-NA02-001–024 and ADR-01–08, earlier conditions; existing Python 3.12 locked environment. DS-07 synthetic generation only; DS-08 remains conditional; Track B HOLD. No additional package or source authority. |
| 10. Completion status | Phase 05 Completed; Phase 06 and Task 06.01 entered In Development on 8 December 2026. Record subsequent task validation only with evidence. Completed requires owner gate; Phase 07 remains unauthorised. |

## Acceptance criteria

| ID | Criterion | Expected evidence (not yet executed) |
|---|---|---|
| AC06-01 | Governance and authority | Ten-element plan, OWN-11, Phase 05 closure, phase/task statuses, approved baseline/lock identity, no unauthorised activity. |
| AC06-02 | Canonical dictionary and schemas | Reviewable versioned field-level contracts for core entities and proposed names, mapping to approved requirement IDs; unresolved material decisions explicitly flagged. |
| AC06-03 | Data rights, lineage and lifecycle | Scope/manifest validation, DS-07 authority/limitations, raw/processed/curated/quarantine and privacy/retention design; DS-08 and Track B restrictions retained. |
| AC06-04 | Target and measurement integrity | Tests for observed gross units, returns, zero/missing/closed/unranged, stock evidence, incompatible units/normalisation. |
| AC06-05 | Temporal and forecast contract | As-of/vintage tests, lead/window grid, quantiles, coverage/aggregation and revision identity; future evaluation controls documented. |
| AC06-06 | Executable fixtures and quality | Deterministic valid/invalid fixture cases, passing full relevant Pytest and Ruff, documented codes and assertions, no unexplained skips. |
| AC06-07 | Preservation and reproducibility | Unchanged lock, environment/pins, approved baselines, archives and intentional variants; scope-limited diff, valid links, security screen, resource evidence. |
| AC06-08 | Review and owner sign-off | Compact evidence handover, proposed contract decisions, traceability, risks and explicit approval request. Technical test success alone does not close Phase 06. |


## Execution plan

Implement typed schemas in `src/na02/domain/contracts.py`, batch and vintage checks in `inputs.py`, and snapshot, roll-up and matched-view checks in `forecasts.py`. Keep the machine-readable catalogue and dictionary at `docs/contracts/`. Put the literal fixture builders and Pytest cases at `tests/contract/`. Record evidence and deliver a portable patch and a SHA-256 manifest in the compact review ZIP.

Run offline uv lock and environment checks, pip check, Ruff and the full Pytest suite. Recheck staged state, both baselines, lock, local variants, environments, archive receipts, available physical storage, changed paths, relative links, content safety and independent scratch patch application. Use a single worker, 6 GiB combined RSS target, 8 GiB hard stop and a 20 GiB physical C: reserve.

## Corrective Iteration 02 under OWN-12

The Project Owner approved TR6-F01–F05 for a single integrated revision of Task 06.01. The v0.1 review candidate is historical draft evidence. Contract v0.2 will use an independent synthetic cohort, snapshot receipts and evaluation pins, compare temporal identity in UTC and define exact decimal canonicalisation. The approved Phase 05 baseline, source restrictions, lifecycle gates and AC06-01–08 still apply.

Update the typed records, input selectors, forecast validators and generated schemas. Implement the evaluation pin and verification in the domain package. Extend the existing deterministic fixtures and tests for the reproduced omission, substitution, reduced-grid, late deadline, DST fold and retry defects. Run the full Pytest and Ruff suites, pip check, offline lock and environment checks, schema generation and scoped patch reconstruction. Report each AC06 and TR6 outcome, unchanged preservation fingerprints, exact changes and the projected tree. A blocking regression holds technical readiness. Independent review and owner acceptance remain separate.

## Contract acceptance under OWN-13

[OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md) accepts the integrated task and revised contracts after independent testing. The plan retains AC06-01–08, with independent review and owner sign-off recorded in the canonical approval. Verify the single local baseline and its governance delta, then obtain a separate owner decision before closing Phase 06. Phase 07 remains unauthorised.

## Phase closure under OWN-14

[OWN-14](../approvals/NA02_Phase06_Closure_and_Phase07_Approval_v1.0.md) approves the exact local baseline and closes Phase 06 for synthetic engineering after independent review. Contract revision v0.2 remains the reference. Phase 07 documentation is governed by the [Phase 07 plan](NA02_Phase07_Plan_v1.0.md).
