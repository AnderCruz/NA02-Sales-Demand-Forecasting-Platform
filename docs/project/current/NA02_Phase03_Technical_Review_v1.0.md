# NA02 Phase 03 — Independent technical review

**Revision:** 1.0 · **Review date:** 2026-12-08 · **Evidence ID:** TR-REVIEW-03 (proposed for registration at closure)  
**Project:** NA02 — Sales & Demand Forecasting / Nowa Demand Intelligence  
**Phase:** 03 — Technical Requirements & Feasibility · **Task:** 01 — Data, Technical & Commercial Feasibility Assessment  
**Governing standard:** NEDS v1.1 and ADP v1.0  
**Disposition:** GO for conditional design after explicit Project Owner sign-off. Phase 03 remains In Development; Phase 04 remains Planned. No data acquisition, spending, implementation or deployment authority follows from this review.

## 1. Reviewed evidence and independent checks

Reviewed the 17-member Work delivery `NA02_Phase03_Task01_Feasibility_Pack_v0.1(1).zip` against `NA02_Staging_Phase03_Ready_v1.2.zip`. The supplied baseline SHA-256 is `77f22c6e2ba62354db2e453dc496406ee9516edab62b5e4ab40dc3892f7c9f71`, matching P03-IN01. Python zipfile CRC tests returned None (no corrupt member) for both archives. The incoming archive has 17 unique paths, comprising seven new Current documents, nine control replacements and a root manifest. Simulated overlay: 33 original Current Markdown files, 24 retained unchanged, 9 replaced, 7 added, 40 resulting files. All 216 relative Markdown file-link occurrences in this overlay resolved (anchor validity not checked). Both phase tables retain 14 phases with 01–02 Completed, 03 In Development, 04–14 Planned. All 16 prior decision rows (three governance and thirteen domain decisions) match the prior baseline byte-for-byte at line level. All 75 prior traceability table row keys and rows were retained, including the 49 product requirement rows. The seven selected controlled document SHA-256 hashes match the recorded values for NEDS, Master Prompt, ADP, handover protocol, Phase 03 launch, Phase 02 closure and Phase 02 review. All original phase deliverables remain present. The review adds this report without modifying the Work drafts or recording owner approval.

Recalculated 1,000 × 28 = 28,000 forecast rows, 7,869,549 + 70,000 = 7,939,549 catalogue rows, 30,490 × 1,969 = 60,034,810 possible M5 daily positions, and the full 28-lead dense matrix example (33.13 GiB before copies). A 56-day target block supports five weekly origins with a full 28-day path, assuming complete calendar support. Real-data Track A estimate components sum to 120–188 founder hours, or 6–9.4 weeks at the assumed 20 hours/week. These checks validate arithmetic, not throughput or sample coverage.

Independent publisher spot checks, 2026-12-08:
- [FreshRetailNet-LT publisher card](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT): v1.0 released 2 February 2026, CC BY 4.0 declaration, commercial/non-commercial use statement, over 20,000 store–product series, 1,057 stores, 576 perishable SKUs, 18 cities, approximately 20% stockout observations as described by publisher, normalised daily/hourly sales, 7,869,549 train and 70,000 eval rows. Full source files not downloaded or profiled. Exact temporal panel support remains unknown.
- [FreshRetailNet-50K publisher card](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K): declared CC BY 4.0 and documented short training history; 4.5 million train rows. Shorter-horizon fallback only after separate qualification and approval.
- [Creative Commons CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): commercial sharing/adaptation permitted for covered material subject to attribution, licence link, change indication and other applicable conditions; no blanket warranty of other rights. This is not legal advice or a complete chain-of-title review.

No independent verification of every registry release, provider term or historical research source was performed. M5 and Favorita rights remain unverified. Owner host diagnostics are reported in the Work evidence, not independently reproduced. No package installed, data downloaded, model trained or system benchmark executed.

## 2. Criterion assessment

| Criterion | Independent verdict | Rationale |
|---|---|---|
| P03-AC01 | Pass | Ten-element plan, prior approvals, phase boundaries and verified baseline. |
| P03-AC02 | Pass for desk screening only | Thirteen candidate sources, rights gaps and fallback explicit; DS-08 publisher evidence independently spot-checked. No actual source fitness established. |
| P03-AC03 | Pass for proposal | EX-01–07 address cutoff, label maturity, retrospective and operational distinctions, metrics and leakage. Apply review conditions below before freeze. |
| P03-AC04 | Pass for desk comparison | Local CPU-first design and alternatives proportionate; no validated dependency set or runtime evidence. |
| P03-AC05 | Pass for estimates | Selected workload and effort arithmetic confirmed. Hardware evidence is owner-reported; costs and timings are conditional. |
| P03-AC06 | Pass for conditional design | Workflow GO for design only; predictive qualification restricted; commercial validation HOLD. |
| P03-AC07 | Pass for records | Prior decisions, traceability and statuses preserved; new controls and unresolved risks recorded. |
| P03-AC08 | Pass | Archive integrity, overlay counts and file-link resolution independently verified. |
| P03-AC09 | Pending owner approval | Technical review delivered; owner decision PO-NA02-018 not yet recorded. |

## 3. Engineering recommendation and conditions

Proceed with source-independent, local CPU-first modular batch design for the approved dashboard, CSV and versioned read-only forecast API. Shared immutable snapshots must have consistent target, unit, issue, availability and revision semantics, with separate durable review/audit writes. Keep a simple CPU statistical baseline followed by a bounded quantile ML challenger. Deep Learning assessment stays mandatory in Phase 12; implementation and optional GPU or foundation models depend on evidence. Technology versions remain candidates until actual Phase 05 compatibility and lock verification. Do not build NA03/NA09 or provision AWS now.

| ID | Review condition proposed for owner approval | Due |
|---|---|---|
| TR3-F01 | Treat DS-08 as preferred candidate, not a validated or authorised source. Design adapters independently of provider. Require separate explicit source-validation authorisation and record revision, licence, permitted scope, limits and actual sample evidence before relying on it. Under proposed PO-NA02-014 use original train object only, ≤350 publisher MB transfer, ≤1,000 series and ≤500,000 projected rows; quarantine provider eval. Resolve any restricted rights before use or release. If suitability fails, approve a fallback or restrict predictive claims; do not silently reduce approved product scope. | 04, then authorised data qualification at 06–07 before modelling |
| TR3-F02 | Define cohort selection from predeclared training information, not validation/final outcomes or future survival. Have a restricted qualification check report aggregate calendar/key support without exposing final target values to model selection. Freeze exact dates, eligibility, label maturity, refit and missingness policies before tuning. The 252-day proposal and five weekly origins do not establish annual seasonality or independent statistical power; report descriptive scores when support is weak. Select challengers on validation and use final out-of-time set once for audit. | 06–09, 12–13 |
| TR3-F03 | Keep normalised benchmark target and measurement namespace separate from physical SKU units, UK calendar, latent demand and revenue. Confirm stock-mask semantics, rounding/normalisation, stable keys and timestamps; exclude future realised weather, stock or promotion variables. Cross-series aggregated scores/roll-ups must state units and only be used where common scaling and hierarchy are defensible. Do not infer latent demand or sum marginal quantiles. | 04, 06, 08–09, 13 |
| TR3-F04 | Verify Windows backing-volume free capacity, local interpreter and actual CPU/RAM/ABI/driver setup before large acquisitions or fits. Use measured 100/500/1,000-series progression and resource caps; no full-panel lead expansion on the reported machine. Keep dependencies minimal and isolate optional DL; pin only tested versions, with licence/notice checks. | 04–05, 07, 10–12 |
| TR3-F05 | Design atomic snapshot publication, recovery and version-pinned reads across dashboard/CSV/API; audit writes separate from forecast mutation. Test security, accessibility, stale/failure paths and measured NFRs. Commercial SLA, customer data, cloud spend and UK pilot remain separately gated; no commercial or production readiness claim. | 04, 06, 14 |

These are review conditions, not approved changes to the NEDS, product requirements or phase sequence. No blocking defect was identified for the limited desk-review/design gate; any subsequent failed source qualification or unavailable comparator blocks the affected predictive/commercial evidence, not the documented desk task. If design depends on unresolved source semantics, hold that design decision rather than assuming a sample passes.

## 4. Owner decisions and gate

| Decision | Recommendation |
|---|---|
| PO-NA02-014 | Approve DS-08 preference and proposed limits for planning only; reserve a separate actual access/validation authorisation with exact phase/task. No dataset acquisition now. |
| PO-NA02-015 | Approve provisional evaluation and evidence-track boundaries; keep UK commercial validation on HOLD. |
| PO-NA02-016 | Approve CPU-first, local modular batch direction for Phase 04 design comparison, not final architecture. |
| PO-NA02-017 | Approve provisional reference workload and planning ranges; no expenditure or SLA approval. |
| PO-NA02-018 | Approve closure of Phase 03 desk assessment and explicit Phase 04 transition with TR3-F01–05 conditions. |

The next eligible action is Project Owner sign-off, then a recorded closure and Phase 04 plan. Until then, keep current phase In Development, Phase 04 Planned. Preserve all earlier approvals and unresolved data/commercial constraints. The review package is a pending-approval working copy, not a replacement for the current approved local staging baseline.
