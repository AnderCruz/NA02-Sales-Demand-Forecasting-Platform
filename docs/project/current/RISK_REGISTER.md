# NA02 Risk, Assumption, Issue and Dependency Register

**Revision** 1.2 · **Date** 2026-12-08 · **Phase** 05 · **Activity** Finalisation

Ratings are judgement for prioritisation. Owners below are proposed role owners, except Ander as Project Owner. Customer roles remain unassigned. Review labels in this register describe record disposition.

| ID | Type and exposure | Impact / priority | Response, trigger and fallback | Proposed owner / review |
|---|---|---|---|---|
| R-01 | Risk. No representative authorised UK grocery partner or data. | High. UK operational validation and commercial case blocked. | Seek written permission and phased representative sample when authorised. Where absent at feasibility gate, constrain to approved demonstrator or stop commercial track. **DS-01**. | Project Owner / open to Phase 03 |
| R-02 | Risk. Stockout-censored sales, inventory error and substitution hide demand. | High. Bias and unsupported lost-sales claims. | Check intraday availability, joins and stock ledger vs shelf evidence. Slice performance and assess sensitivity. Keep sales-only if identification is weak. | Data lead with retailer operations / open to Phase 03 |
| R-03 | Risk. Final promotions, revised sales or realised weather leak into backtests. | High. Invalid gain and fragile production result. | Log issue-time versions, cap as-of joins, train-only transformations and freeze evaluation before tuning. Remove any optional input with no comparable vintages. | Data science lead / open to Phases 03 and 09 |
| R-04 | Risk. Missing rows, returns, closures, intermittent/new SKUs, pack changes and identifier churn. | High. Biased scores, unusable series and category totals. | Establish trading/assortment spine, source reconciliation, explicit missingness and units. Segment sparse/cold-start series and use approved fallback. | Retailer data steward and data lead / open to Phases 03 and 06–08 |
| R-05 | Risk. Incumbent forecast vintages and overrides unavailable or incomparable. | High. Buyer-impact comparison unverified. | Recover matched issue-time baselines. If absent, gather prospectively in a shadow window and report seasonal naïve skill separately. | Planner and data science lead / open to Phase 03 and 14E |
| R-06 | Risk. Quantile crossing, unreliable tails and invalid aggregation. | Medium–high. Misleading uncertainty and poor planner decisions. | Check ordering, calibration, interval width and quantile loss per slice. Keep unit totals and marginal quantiles semantically distinct. Withhold unsupported category intervals. | Data science lead / open to Phases 02 and 13 |
| R-07 | Risk. Endogenous prices, promotional plans or substitution mistaken for causality. | High. Invalid promotion or ROI claims. | Label predictive associations and assumptions. Remove causal language, require identified controlled design for intervention claims. | Commercial lead and data science lead / open to Phases 02 and 14E |
| R-08 | Risk. Foreign benchmark or dated online data treated as UK grocery proof. | High. Invalid transfer and misleading portfolio claims. | Limit benchmark claims to source population. Record licence and source-specific results. Use authorised client data for UK conclusions. | Project Owner and reviewer / open to Phase 03 |
| R-09 | Risk. Confidentiality, personal data or licensing restrictions prevent use or export. | High. Rights breach or data exposure. | Aggregate and minimise at source, verify role/legal basis and UK transfers where applicable, approve retention/access, check market-data terms and releases. Hold if rights unresolved. | Project Owner and retailer privacy/data leads / open to Phase 03 |
| R-10 | Risk. Existing vendor already covers use case or onboarding erases economic value. | High. No viable customer adoption or repeatable revenue. | Benchmark against actual incumbent process, measure onboarding and willingness to pay. Stop uptake effort if sponsor, measurable gap or acceptable integration is absent. | Project Owner / open through 14E |
| R-11 | Risk. Forecast improvement fails to produce operational benefit or worsens availability. | High. Commercial ROI and safety unverified. | Shadow comparison first. Predefine margin, waste, availability and work-time metrics plus intervention guardrails. Do not extrapolate simulated savings. | Retailer operations and finance / open through 14E |
| R-12 | Risk. Vendor feed staleness, fitting delays or integration cost exceed planning estimates. | Medium–high. Missed decision cut-offs and rising support effort. | Keep a one-feed batch scope, log freshness and support time, use explicit stale handling and incumbent fallback. Re-estimate at feasibility. | Technical and operations leads / open through Phase 03 and 14B |
| R-13 | Risk. Supplier use triggers contractual or code-related duties. | Medium–high if a designated retailer and direct supplier relationship are in scope. | Check designations, actual contract and review trail before supplier-facing use. Keep initial pilot internal and human-reviewed. **EXT-06**. | Retailer legal/operations and Project Owner / open before any supplier-facing use |
| A-01 | Assumption. A regional buyer has both a measurable planning gap and batch export capability. | High commercial sensitivity. | Check sponsor, budget, current workflow, willingness to pay and data owner at discovery. | Project Owner / unverified |
| A-02 | Assumption. A narrow demonstrator fits 4–6 weeks at about 20 founder hours per week. | Medium schedule sensitivity. | Rebase on actual owner review, data rights and measured integration effort. No spend approval. | Project Owner / unverified |
| A-03 | Assumption. One or two categories, daily forecasts and a proposed 8–12-week shadow window produce usable evidence. | Medium precision and representativeness sensitivity. | Reassess event counts, sample variation, day-28 maturity and power at feasibility. | Data science lead / unverified |
| I-01 | Issue. Kaggle official rules page returned no extractable text. | Benchmark rights and availability are unresolved. | Recheck with an authorised route or obtain written rights, otherwise omit M5 use. Do not infer rights from a mirror or paper. **EXT-08**. | Project Owner / open |
| I-02 | Issue. No earlier decision register, formal handover or approved ADR delivered with the starter inputs. | Additional prior decisions cannot be independently checked in this pack. | Carry forward only the explicit ADP approval record and current owner scope. Reconcile later evidence through versioned review. **IN-03, IN-04, IN-10**. | Project Owner / recorded |
| D-01 | Dependency. Technical review and owner sign-off. | Previously blocked phase closure and Phase 02; resolved by TR-REVIEW-01 and OWN-01. | Attach actual drafts to Chat review, resolve review findings and record owner verdict under **PO-NA02-007**. | Project Owner and Chat reviewer / resolved |
| D-02 | Dependency. Client rights, matching cohort and usable comparator. | Blocks commercial evaluation while absent. | Establish at feasibility and before any pilot. See **DS-01**, **R-01**, **R-05** and **R-09**. | Project Owner and retailer / pending |

No Phase 01 research prerequisite prevented delivery. Open issues affect gate approval or later claims as recorded. See [decision register](DECISION_REGISTER.md) and [handover](NA02_Phase01_Task01_Handover.md).

Phase 01 gate dependency D-01 is resolved. All downstream risks, including retailer access and data rights, remain open as applicable. See [closure](NA02_Phase01_Closure_v1.0.md).

## Phase 02 additions and changed controls

Original R-01–R-13, A-01–A-03, I-01–I-02 and D-01–D-02 remain in the historical section above. A finding at the requirements stage does not establish risk resolution.

| ID | Type and exposure | Impact / priority | Response and trigger | Proposed owner / review |
|---|---|---|---|---|
| R-14 | Risk. Late or partial batches can be presented as current, or delivery surfaces can disagree. | High. Planner could act on wrong targets or evidence. | FR-03/08/12–16, NFR-07–09. Pin immutable snapshot and scope, label failure, preserve incumbent fallback and test parity and recovery. Reject any unsafe publication. | Technical lead and planner / design Phase 04 and verify Phase 14A–C |
| R-15 | Risk. Window scoring, sparse cohorts and missing comparator rows bias headline metrics. | High. A misleading win may pass pilot review. | FR-17/18 and PIL-03–05. Freeze expected keys, maturity and coverage rules before tuning. Report support and undefined metrics, paired confidence and sample limitations. Hold unsupported claims. | Data science lead / Phase 03 and Phase 09 |
| R-16 | Risk. Nominal product thresholds or reference test profile exceed actual permitted data or environment. | Medium–high. Misleading SLA or under-sized execution. | NFR-05–10 and TR-F05. Capture actual cohort, cutoff and concurrency with owner and sponsor, measure at feasibility, approve changed targets before use. | Project Owner and technical lead / Phase 03–04 |
| R-17 | Risk. Core scope can expand through commercial assumptions, optional features or integrations before evidence. | Medium–high. Schedule and risk without validated benefit. | Keep Must scope and optional items in backlog, forecast outputs read-only and review metadata separate. Use approval record for deferral, work outside MVP or any intervention. | Project Owner / Phase 02 gate and later change control |
| A-04 | Assumption. The provisional Track A load of 1,000 active series, five readers and a single feed is an adequate demonstrator test. | Medium. Pilot scope and operating targets could materially differ. | Confirm volume, batch availability and usability measures in Phase 03. No hardware, budget or pilot SLA is set. | Technical lead / unverified |
| D-03 | Dependency. Independent Phase 02 technical review and explicit owner gate. | Resolved for Phase 02 closure and Phase 03 start. | P02-AC09 passed; see PO-NA02-013, OWN-02 and TR-REVIEW-02. | Project Owner and Chat reviewer / resolved |
| D-04 | Dependency. An authorised sample or fixture for Track A and both comparator vintages and representative UK data for Track B. | Blocks execution/evidence in the affected track. | Compare permitted options in Phase 03 and seek approval before any use. PIL-01–04 and DS-01–07. | Project Owner and data steward / pending |

Status and decisions are in [PROJECT_STATUS.md](PROJECT_STATUS.md) and [DECISION_REGISTER.md](DECISION_REGISTER.md).

TR2-F01–F05 are approved downstream controls; see the [Phase 02 technical review](NA02_Phase02_Technical_Review_v1.0.md) and [closure](NA02_Phase02_Closure_v1.0.md). D-04 and the data, rights, compute and commercial risks remain open.

## Phase 03 active risk and dependency updates

| ID | Exposure or disposition | Mitigation / trigger | Owner and due point |
|---|---|---|---|
| R-18 | LT history, retail channels, normalisation, masks and business-day semantics might not support full 28-day matched evidence; potential DS-08/09 overlap. | Bound private data inspection with explicit approval. Profile lineage and per-series calendar cohort; reduce predictive horizon or restrict to workflow if inadequate. | Data steward / Phase 06 and 09 evidence |
| R-19 | WSL virtual filesystem free space differs from Windows-backed capacity. Wide fold/lead expansion threatens RAM, spill and latencies. | Use projected data, controlled subcohort, pinned benchmark; verify host SSD backing; enforce RSS/spill/recovery guardrails. | Technical lead / Phase 04 sizing and Phase 05+ measurements |
| R-20 | Provider licence or publication scope misconstrued; raw export or pre-training overlap can invalidate rights or comparison. | Separate code/data/weights rights, pin source/terms and attribution, review publication permissions, audit overlap. I-01 remains unresolved for M5. | Project Owner and data steward / before access or release |
| R-21 | Retrospective forecast skill masks outages or publication after retailer decision time. | Lock originally eligible snapshots; retain misses and secondary late/correction scores, mature actuals consistently. EX-05. | Technical lead and planner / Phases 04, 09 and 14 |
| A-05 | 20 founder hours/week, 64–160 bytes/row scenario, 4 effective workers, benchmark sizing and bounded fit timing. | Validate with owner availability, approved input, phased pilot and local measurements. Estimates carry no expenditure authority. | Owner/technical lead / open |
| D-05 | Independent Phase 03 review and explicit owner gate PO-NA02-018. | Resolved for the conditional design transition by OWN-03 and TR-REVIEW-03; P03-AC09 passed. | Project Owner and reviewer / resolved |
| D-06 | Owner source/fixture approval and exact scope TF-01; no data acquired. | Preserve the distinction between permission in principle, allowed actual access and empirical cohort suitability. | Owner / open |

Earlier R-01/R-05/R-09 and D-02/D-04 continue to gate the UK pilot. Earlier A-04 is refined by P03-ENV01 and planning geometry; measurement remains outstanding. [Feasibility report](NA02_Technical_Requirements_and_Feasibility_Report_v0.1.md).

TR3-F01–F05 are approved downstream conditions. D-06 remains open, including specific source/fixture access authority, and D-02/D-04 still gate UK commercial validation. See [Phase 03 closure](NA02_Phase03_Closure_v1.0.md).

## Phase 04 risks and dependencies

| ID | Exposure | Proposed control and residual | Owner/gate |
|---|---|---|---|
| R-22 | Crash across filesystem and SQLite or concurrent reader causes half-visible or stale-as-fresh result. | Same-volume durable bundle then single transactional visibility/audit. Read pin and integrity gate; fail closed, last valid with expiry. T07–10 and T18 unexecuted. | Technical lead, Phase 06 contract/Phase 14 proof |
| R-23 | Local same-owner process model insufficient for adversarial commercial isolation. | Local loopback/per-track paths, auth/scopes and role/ledger separation. Commercial requires separate design/runtime auth, protected backups and verified tenant boundary. | Security owner before Track B and Phase 14 |
| R-24 | Registry or concurrent pip/lock incompatibility and WSL backing-disk gap. | Inspect actual host and lock with CPU-only skeleton, keep profiling caps, authorise alternate tools. No assumed owner capacity or dependency install. | Codex/owner, Phase 05 and later scale |
| R-25 | Current/Archive migration causes duplicate authority or lost user edits, leaking restricted assets. | Hash, approved staged path mapping, preserve original archives/edits, one active revision and ignore/audit, block unresolved conflicts. | Codex/owner, Phase 05 |
| R-26 | Observer cannot prove an eligible version visible by retailer deadline, or mature labels change. | Conservative visibility evidence and explicit denominators, fixed maturity and separately versioned corrections. Unproven is not on-time. | Planner/evaluator, Phase 09 and 14 |
| R-27 | Framework accessibility or recovery/throughput misses approved requirements. | Verify keyboard/readers and API parity, measure under bounded workload. Consider simple accessible UI and narrower evaluated workload only with approval. No claimed results. | QA/owner, Phase 14 with prior resource measurements |
| D-07 | Independent Phase 04 review and explicit Project Owner gate PO-NA02-024. | Blocks Phase 05. | Project Owner / pending |
| D-08 | Confirm WSL working root, local files, permissions and exact scope before any scaffold/migration. | 05.01 read-only inventory, unverified owner local state. | Codex and owner / before mutations |

Previous D-02/D-04/D-06 remain open for real data and retailer work. P04 design addresses process risk, not verified operation. See [handover](NA02_Phase04_Task01_Handover_v0.1.md).

Phase 04 disposition: OWN-04 resolved D-07 at the design gate and left D-08 open pending the local inventory. The [notebook standard](NA_Notebook_Development_Standard_v1.0.md) covers hidden state, leaked outputs, duplicate logic and holdout exposure. Empirical checks remain due.

## Phase 05 disposition under OWN-06

| ID | Current disposition | Evidence or next control |
|---|---|---|
| D-08 | Inventory and Task 05.02 authority satisfied under OWN-06. | [Approval and Task 05.01 evidence](../approvals/NA02_Task05_02_Approval_and_Codex_Start_v1.0.md) |
| R-25 | Canonical paths isolated and originals preserved with verified hashes. Existing tracked deletions, historical links and eventual removal of staging copies remain open for separate decisions. | [Archive receipt](../approvals/NA02_Task05_02_Archive_Receipt_v1.0.md) and [Git path reconciliation](../approvals/NA02_Task05_02_Git_Reconciliation.tsv) |
| R-19, R-24 | Windows backing volume remains unverified. The resolver lock, binary compatibility and notebook kernel remain pending. | Retain the four-worker limit, 6 GiB combined RSS target, 8 GiB stop-or-reduce threshold and 10–20 GiB storage reserve. Verify the backing volume before larger workloads. |

## Task 05.03 disposition under OWN-07

| ID | Current disposition |
|---|---|
| R-19, R-24 | The Ubuntu WSL2 VHDX was verified on Windows C:. Free space declined during the session and remains a point-in-time capacity reading. Retain a 20 GiB reserve for this environment and measure available capacity before larger runs. Preserve the four-worker, 6 GiB target and 8 GiB stop-or-reduce limits. |
| R-24 | CPython 3.12 Linux wheels, the uv lock, existing compiled-library imports and the IPykernel launch passed the scoped checks. VS Code kernel selection remains an owner-side check. A verified local venv recovery copy is retained at its documented location. |
| R-25 | The 102 prior deletions, tracked staging and archive paths and known historical link and whitespace exceptions remain recorded. Review targeted Git disposition and any source cleanup under separate approval. |

[Storage, recovery and remaining checks](../approvals/NA02_Task05_03_Handover_v1.0.md)

## Task 05.04 disposition under OWN-08

- R-19/R-24. Windows C: capacity was measured again before offline checks. Retain the 20 GiB floor, four workers, 6 GiB combined RSS target and 8 GiB stop-or-reduce threshold. Keep the recovery copy.
- R-25. Historical paths and exact originals are preserved. Sanitised prospective copies minimise local path details. The original ten-pin requirements baseline stays in the index and the owner's newline variant is retained outside the staged change.
- The staged-tree inspection is local and bounded. Historical and remote exposure and IDE kernel selection remain separate checks.

[OWN-08 approval](../approvals/NA02_Task05_04_Approval_and_Codex_Start_v1.0.md) · [Task 05.04 handover](../approvals/NA02_Task05_04_Handover_v1.0.md)

## Phase 05 finalisation under OWN-10

- R-19/R-24. Both scaffold reserve settings now record the binding 20 GiB physical free-space floor. Four workers, 6 GiB combined RSS target and 8 GiB stop-or-reduce remain binding. The setting records a threshold and operational checks measure it before work.
- R-24. The Project Owner reported a passing interactive notebook check. The local verification covers a scaffold and the retained environments.
- R-25. The initial baseline and historical originals are preserved. Review storage-reduction candidates separately and retain recovery copies and archive evidence until explicitly approved for disposition.

[Approval and verification record](../approvals/NA02_Phase05_Finalisation_Record_v1.0.md)

## Phase 06 contract risks

| Risk | Impact and mitigation | Owner and gate |
|---|---|---|
| R-26 | Wire precision, semantic identities or later source mapping may be insufficient. Review draft bounds, half-open effective periods, unit versions and owner-approved migrations before external consumers. | Contract steward and Project Owner, Phase 06 review |
| R-27 | Source rights, practical availability or selling-unit comparability may remain unproven. Keep DS-08 conditional and Track B on hold. Select only demonstrably available vintages and fail closed on ambiguous dates, units and receipt evidence. | Data steward, authorised qualification and Phase 09 |
| R-28 | In-memory fixture checks cannot establish authentication, physical retention, durable publication, comparator operations or scale. Preserve runtime and evaluator controls as gates and avoid promoting synthetic evidence. | Technical and evaluation leads, later authorised phases |

## Corrective iteration controls

| Risk | Current control and residual boundary |
|---|---|
| R-29 | A self-consistent submitted payload can conceal substitutions. Independently established cohort, attempt and snapshot receipts bind v0.2 engineering fixtures. Durable authenticated evidence and publication concurrency remain future work. |
| R-30 | Submitted evaluation can hide an eligible actual or replace an on-time comparator. Verify all expected cells against the frozen actual selection and counterpart pin. Operational source timing and evaluator custody remain qualification gates. |
| R-31 | Repeated local times and late decisions can distort operational comparisons. Bind instants in UTC, enforce a same-day synthetic deadline and require terminal/readiness evidence for sequential attempts. Retailer-specific DST and overnight policies remain pending. |

The [independent review and provenance](../approvals/NA02_Task06_01_Independent_Review_Provenance_v1.0.md) accepted the fixture controls for R-29–R-31 under [OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md). Durable authenticated custody, the missed or late origin denominator, release rights and actual source calendar and measurement qualification remain open for their later authorised gates.

## Task 07.01 qualification risks

| Risk | Control and gate |
|---|---|
| R-32 | Licence declaration does not settle raw custody, third-party inputs or publication. Approve purpose, confirm rights/terms and retention before release of the transfer gate. |
| R-33 | A network failure can consume the small retry headroom, and an unapproved redirect could change the delivery boundary. Use exact pinned object, cumulative accounting, explicit HTTPS delivery host policy and fail-closed idempotence. |
| R-34 | Unknown cohort alignment, availability and mask/normalisation semantics could misstate evaluation. Freeze prefix membership, require independent custody, release only aggregate support, keep 28-day product semantics and limit subsequent claims if support fails. |

## Task 07.02 active blockers

| Risk | Evidence and disposition |
|---|---|
| R-35 | Development can read same-owner synthetic raw and final sentinels and can reverse owner permissions. Require explicit role and effective separation before receipt. |
| R-36 | Official licence and train metadata are documented. Full-object rights scope and exact delivery route still need their respective checks. Keep transfer HOLD. |
| R-37 | Isolated offline reader and pressure tests passed in synthetic scope. Real row widths, support, scan cost and physical headroom remain unproven for ingestion. Retain the global stop limits and measure before release. |

See the [DS-08 transfer gates](NA02_DS08_Transfer_Gates_v1.0.md).

## OWN-16 · 21 December 2026

| Risk | Evidence and action |
|---|---|
| R-35 | Same-owner synthetic access persists. Owner to resolve custody or consider a separate demonstrator proposal. |
| R-36 | Whole-file scope and exact delivery remain unresolved. No real access. |
| R-37 | Synthetic scale and resource checks passed. Actual coverage and support remain unknown. |
| R-38 | Later README, unavailable external receipts and damaged original environments. Preserve originals and obtain disposition. |

See the [corrective handover](NA02_Task07_02_Corrective_Iteration_01_v1.0.md).

## OWN-17 · 21 December 2026

R-35 to R-38 remain open. The later README history is resolved under R05. External evidence and binary equivalence remain unresolved. The [Iteration 02 handover](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) records the synthetic controls.

| Risk | Evidence and action |
|---|---|
| R-39 | A sole operator controls the ledger, witness and receipts. Maintain HOLD until independent controls and review. |
| R-40 | Expected pins cannot prove origin. Synthetic bindings remain ineligible for admission. Require independently sealed provenance and point-in-time evidence before any operational use. |

## OWN-18 · 21 December 2026

R-35 to R-40 retain their unresolved real-use and preservation conditions. The synthetic closure of F06 and F07 leaves independent control and provenance of any real receipt open. No archive loss inferred. See the [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) for the remaining owner decisions.
