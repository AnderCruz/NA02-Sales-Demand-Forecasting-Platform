# NA02 — Phase 01 Technical Review

**Revision:** 1.0  
**Date:** 2026-12-07  
**Reviewer:** ChatGPT Chat, technical review role  
**Scope:** Phase 01, Task 01 — Project Definition & Business Case  
**Governing standard:** NEDS v1.1 and approved ADP v1.0  
**Review verdict:** Recommend acceptance of the business definition and transition to Phase 02, subject to explicit Project Owner sign-off. No material drafting defect requiring a repeat of Task 01 was identified.  
**Lifecycle status:** In Development pending gate decision. This review does not constitute owner approval.

## 1. Evidence independently checked

- TR-01: Inspected the twelve submitted Markdown drafts and compared their business scope and control records with the governing Master Prompt and NEDS. A Python file inventory identified twelve logical files and 33 local Markdown links; all links resolved against the logical names after removing upload-added suffixes. The two phase tables both contained phases 01–14, with only Phase 01 In Development.
- TR-02: Independently computed SHA-256 digests of the two original governing documents and the nine Markdown members of the original starter ZIP. All matched the corresponding hashes recorded in EVIDENCE_LOG.md (IN-01–IN-09). The two original governing uploads also matched.
- TR-03: Independently recalculated illustrative annual gross benefit/net value/ROI: £3,700/−£4,300/−53.75%; £8,600/£600/7.50%; £13,300/£5,300/66.25%. Break-even recovered units: 3,250 at the stated base assumptions. Base without realisable time: £5,600 gross, −£2,400 net, −30% ROI. WAPE change from 25% to 23% is an 8% relative reduction. These are scenario calculations, not market or pilot results.
- TR-04: Selective independent publisher checks on 2026-12-07 confirmed the ONS October 2026 aggregate retail release, the RELEX Booths announcement of 20 May 2026 (vendor-reported relationship), the UCI Online Retail II dataset description and CC BY 4.0 statement, and the M5 research paper's 30,490 bottom-level series. The Kaggle data page did not yield extractable licence terms in the independent retrieval. Other external references were assessed for their documented relevance, not independently re-opened in full.

Publisher references: [ONS](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/bulletins/retailsales/october2026), [RELEX](https://www.relexsolutions.com/news/booths-expands-with-relex-to-strengthen-fresh-food-operations-across-stores/), [UCI](https://archive.ics.uci.edu/dataset/502/online_retail%2Bii), [M5 paper](https://doi.org/10.1016/j.ijforecast.2021.11.013), [Kaggle](https://www.kaggle.com/c/m5-forecasting-accuracy/data).

## 2. Acceptance assessment

| Criterion | Technical review result | Scope of acceptance |
|---|---|---|
| AC01 | Pass | Governing inputs, ten-element plan, phase boundaries and approvals distinguished. TR-01–02. |
| AC02 | Pass | Buyer, users, use cases and business hypothesis sufficiently bounded; no buyer validation implied. |
| AC03 | Pass | Observed sales, conditional latent demand, grain, horizons, quantiles and interfaces adequately framed for requirements work. |
| AC04 | Pass for Phase 01 | Market and incumbent evidence is proportionate to a business definition; selected publisher claims rechecked. No proof of willingness to pay, vendor superiority or complete independent source audit. TR-04. |
| AC05 | Pass for disclosure | Source inventory and rights/data risks adequate for this phase; actual feasibility unverified. |
| AC06 | Pass | Original reference assumptions retained; alternative demonstrator assumptions labelled; economic arithmetic verified. TR-03. |
| AC07 | Pass | Twelve files, 33 logical links and consistent phase rows; upload suffixes normalised in the review bundle only. TR-01. |
| AC08 | Pass | Handover and limitations adequate. |
| AC09 | Not yet verified in full | Technical review now recorded; dated owner approval of scope and transition remains outstanding. |

## 3. Recommendations and downstream conditions

| ID | Recommendation | Due / disposition |
|---|---|---|
| TR-F01 | Keep a demonstrator and the UK commercial pilot as distinct evidence tracks. Do not make UK retailer access a prerequisite for building an authorised demonstrator, but do not treat a benchmark or synthetic data as UK commercial proof. Compare permissible benchmark alternatives and obtain explicit source-use approval. | Phase 02 requirements; Phase 03 feasibility gate. Commercial track remains blocked without representative authorised data. |
| TR-F02 | Define the forecast origin, business-day cut-off, daily path through day 28, lead-specific versus cumulative-window scoring, point prediction statistic (including whether P50 is the point forecast), target/returns semantics, and separate aggregation of point forecasts from probabilistic roll-ups. | Phase 02 definitions; Phase 03 evidence and Phase 06 contracts. |
| TR-F03 | Keep the minimum demonstrator local and batch-first as a proposal; identify which dashboard, CSV and API functions are core and which may be deferred only with recorded owner approval. Do not select architecture or libraries at this gate. | Phase 02 prioritisation and Phase 04 architecture. |
| TR-F04 | Validate baseline coverage and comparator vintage; specify zero-denominator handling, cohort selection, error and calibration metrics and material subgroup regressions. Distinguish forecast improvement from realised waste or margin benefit. | Phases 02–03, then freeze the experimental protocol before tuning in Phase 09. |
| TR-F05 | Re-estimate development effort and direct costs with actual founder availability, source permissions, data scale, environment and integration evidence. No spending or fixed deadline is approved by this review. | Phase 03. |
| TR-F06 | Use calendar, promotions and weather only with defensible as-issued information and appropriate source rights. No weather dependency for an initial baseline; evaluate optional features separately. | Phases 03, 06 and 09. |

These recommendations are downstream requirements or evidence conditions, not authorisations to advance or to alter the approved phase structure.

## 4. Owner decision recommendation

Recommend approval of PO-NA02-001–006 as Phase 01 business-definition directions, with all stated caveats, and PO-NA02-007 as explicit phase closure and transition approval. The owner may accept, amend or decline. No approval of binding technical specifications, architecture, source licences, actual data use, expenditure, final model, external deployment or commercial release is implied.

After actual dated owner approval, update DECISION_REGISTER.md, PROJECT_STATUS.md, PROJECT_MASTER_PLAN.md, EVIDENCE_LOG.md, TRACEABILITY_MATRIX.md and NEDS_COMPLIANCE.md, record closure evidence and preserve the original draft versions. Only then start the next authorised Phase 02 task with its ten-element plan. Do not begin Phase 03 without its own gate approval.

## 5. Review limitations

This is a document and selective source review, not an independent legal, market, model or production audit. No data samples were acquired, model trained, project code implemented or software tests run. No proof of a UK grocery sponsor, data access, licensing for M5, buyer demand, measured model performance or commercial ROI is available. The original Work verifier was not supplied; the review used separate inventory, digest and arithmetic checks. The review bundle preserves submitted content byte-for-byte under logical filenames and adds only this review. Owner approval has not yet been recorded.
