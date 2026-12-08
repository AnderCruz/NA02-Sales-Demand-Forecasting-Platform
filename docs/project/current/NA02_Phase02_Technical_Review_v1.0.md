# NA02 — Phase 02 Technical Review

**Revision:** 1.0 · **Review date:** 2026-12-07 (Project Owner conversation date)  
**Evidence ID:** TR-REVIEW-02 (proposed for insertion at closure)  
**Phase:** 02 — Business & Functional Requirements · **Task:** 01 — Requirements Definition & MVP Backlog  
**Reviewer:** ChatGPT Chat · **Project Owner:** Ander  
**Verdict:** Recommend GO to Phase 03 after explicit owner approval of PO-NA02-008–013 and the downstream review conditions. Phase 02 remains In Development until sign-off is recorded.

## 1. Scope and independently performed verification

Reviewed all 16 Markdown members of the submitted change-only archive, including the manifest, against the preceding 24-document Current baseline, the governing NEDS v1.1, ADP v1.0, Master Prompt, Phase 02 launch and Phase 01 closure/review. This is requirements-level review, not a software, source-rights or pilot audit.

| Check | Actual result |
|---|---|
| ZIP integrity (`zipfile.ZipFile.testzip`) | Both input archives returned None (no corrupt member detected). |
| Baseline SHA-256 | `453ad61323f13e425471fc92dd41b4ee4ac6f913f1b067a582e6a8ef08d67ce3`; agrees with P02-IN-01. |
| Submitted ZIP SHA-256 | `ed9266d789f891166be07a09aa8c6a709a3008bc2196bd8d1b912022cfc03720`. |
| Overlay by exact logical filename | 6 additions, 9 replacements, 15 retained; 30 Current documents before adding this review. |
| Baseline document digests | All nine critical digests independently recomputed and matched entries in EVIDENCE_LOG.md. |
| Relative Markdown document links | 149 occurrences in the 30-file overlay; zero missing targets (simple local .md links). |
| Phase order and statuses | 14 rows in both status and master plan; Phase 01 Completed, Phase 02 In Development, remaining phases Planned. |
| Owner decision continuity | Seven Phase 01 domain decision rows preserved verbatim. |
| Requirement coverage | 49 unique IDs (8 BR, 21 FR, 12 NFR, 8 PIL); all present in traceability and backlog. 18 backlog items. |
| Independent numerical spot checks | 7/14/28 dates: 14 Dec, 21 Dec 2026 and 4 Jan 2027. WAPE 40%, MAE 4/3, bias +20%, comparator WAPE 60%, relative gain 33 1/3%. Pinball losses 0.4, 1.0, 0.1. |

Checks were performed using a separate Python script in the review environment, not by rerunning the Work verifier. No project implementation or test suite was executed.

## 2. Criteria assessment

| Criterion | Review result | Basis and limits |
|---|---|---|
| P02-AC01 | Pass | Approved baseline and ten-element plan retained; authority and task scope distinguished. |
| P02-AC02 | Pass | BRD defines personas, use cases, stories, workflows and business boundaries. Buyer demand remains a hypothesis. |
| P02-AC03 | Pass for requirements | FR specification provides target, cut-off, lead/window, quantile, roll-up, error and delivery semantics. Clarify publication eligibility in subsequent protocol (TR2-F01). |
| P02-AC04 | Pass for proposed targets | NFRs specify measurable scope, access, recovery, accessibility and timing; no achieved service level. Reassess execution cost and test sizing (TR2-F03). |
| P02-AC05 | Pass for requirements | Pilot distinguishes evidence tracks and requires matched cohorts, comparator vintages and separate impact evidence. Strengthen real-data demonstrator acceptance intent and scoring alignment (TR2-F02/04). |
| P02-AC06 | Pass | Must/Should/Could/out-of-scope backlog preserves three core delivery surfaces and conditional features. |
| P02-AC07 | Pass | Requirement IDs, decision continuity, source and risk records and traceability reconciled. |
| P02-AC08 | Pass | Manifest and overlay independently checked. Historical baseline preserved. |
| P02-AC09 | Not yet verified in full | Technical review complete; explicit owner requirements and transition decision remains pending. |

## 3. Technical review conditions proposed for owner approval

These are bounded downstream refinements, not approval to implement, obtain data or start another phase. No material defect requiring a repeat of Phase 02 was identified.

| ID | Condition | Due |
|---|---|---|
| TR2-F01 | Distinguish frozen-input retrospective skill from operationally available forecast skill. For live/shadow comparisons, lock the NA02 and incumbent snapshots actually available by the agreed decision deadline; late/retried/corrected publications must not retroactively count as on-time or replace the original primary score. Log delivery misses and match coverage; assess late versions separately. Specify correction rules for actual vintages. | Phase 03 feasibility, Phase 04 design and Phase 09 frozen protocol. |
| TR2-F02 | Define Track A workflow-only acceptance separately from real-data benchmark predictive evidence. An approved fixture proves mechanics only; seek a permitted representative-enough public benchmark for the portfolio's statistical/ML comparisons, and if unavailable explicitly restrict claims and seek an owner decision on the demonstrator scope. Benchmark need not establish UK commercial validity. | Phase 03 source decision and Phases 10–13/14F evidence. |
| TR2-F03 | Re-estimate founder effort, local compute/storage, implementation and test cost against the 1,000-series/28,000-row profile and actual candidate data scale. Confirm feasible latency, concurrency, audit, recovery and accessibility scope without prematurely selecting technology or making an SLA commitment. | Phases 03–04. |
| TR2-F04 | P50 and summed P50 are correctly labelled. Explain that conditional medians minimise expected absolute error; aggregated medians need not represent expected total units or total-demand medians. Confirm the suitability of this point statistic for each business decision, the paired WAPE/MAE primary comparison and scale-aware metrics (MASE/RMSSE where defined, WRMSSE when the M5 protocol applies). Explicitly specify empty samples, zero denominators, dependence and quantile calibration. Avoid selecting a model on final holdout or using WAPE alone for all decisions. | Phase 03 proposed protocol, Phase 09 freeze and Phase 13 selection. |
| TR2-F05 | Maintain optional weather, revenue, latent demand and aggregate probabilistic bands outside the core unless separately justified/approved. Verify calendar/promotion as-issued availability, stable item/store keys and stockout/returns semantics, plus dataset rights for intended portfolio and commercial purposes. | Phases 03, 06, 09 and 13 as applicable. |

## 4. Owner decision recommendation

Recommend approval of PO-NA02-008 (forecast semantics), 009 (core workflow), 010 (evidence and evaluation), 011 (proposed service and test targets), 012 (conditional scope and re-estimation), and 013 (closure and Phase 03 transition), including TR2-F01–05. Approval concerns the requirements baseline and feasibility work, not empirical thresholds achieved, final architecture, licence acceptance, data use, spending, production deployment or commercial release. Existing TR-F01–06 due points remain binding.

After explicit owner approval, record the dated owner statement and TR-REVIEW-02, update decision/status/master plan, traceability, evidence, risks and compliance records, and issue the Phase 02 closure and Phase 03 launch. Do not mark Phase 02 Completed or start Phase 03 beforehand.

## 5. Remaining evidence and review limitations

No named UK buyer, authorised representative retailer extract, approved benchmark/fixture, incumbent forecasts, achieved metrics, operating cost or deployed service is evidenced. M5 rights remain unverified. No independent external publisher/legal review was conducted in this requirements audit; current source and licence verification belongs to Phase 03. The review pack uses the prior staging archive as a local baseline, overlays exact submitted bytes, retains historical records and adds this review only; it does not modify the owner's WSL files. Status and decision registers remain as submitted pending sign-off.
