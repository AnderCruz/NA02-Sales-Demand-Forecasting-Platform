# NA02 Data Source Register

**Revision** 0.4 · **Date** 2026-12-08 · **Phase** 04 · **Task** 01

Candidate inventory and desk screening. Source acquisition, source approval, contractual/licence interpretation for the intended use, sample profiling, schema verification and cost sizing belong to later authorised work. The only sample directly inspected here was a public bank-holiday API response viewed in the browser index. Other sample descriptions below refer to provider documentation or proposed fields.

| ID | Class and intended role | Phase 01 disposition |
|---|---|---|
| DS-01 | Genuine operational UK grocery POS, ERP, stock and plans | Essential for UK pilot. Partner, data, rights and extract unverified. |
| DS-02 | US operational sales republished as M5 benchmark | Benchmark only, subject to rights and owner approval. |
| DS-03 | Genuine UK-based online giftware transactions, public benchmark | Optional engineering comparison, weak product fit. |
| DS-04 | Official aggregate Great Britain Retail Sales Index | Aggregate external context only. |
| DS-05 | UK government bank holidays | Candidate calendar covariate. |
| DS-06 | Met Office Weather DataHub | Optional weather covariate with as-issued and coverage constraints. |
| DS-07 | Synthetic fixture | Potential demonstrator and failure-mode fallback only. |

## DS-01 — Client operational data (unverified)

**Access and scope.** No named partner, endpoint, actual sample, consent, licence or data agreement. Future secure retailer-approved file extract or controlled access with named data owner. Target UK regional multi-site grocery, one or two pilot categories. Prefer at least one annual cycle, with coverage requirements established once the retailer and cohort are known.

**Proposed fields and timing.** SKU, store, trading date, units, returns/cancellations, net sales, listed/ranged status, product/store hierarchy and trading status. Add inventory/stockout timestamps or coverage indicators, deliveries, price/promotion plan vintages and incumbent forecast issue, target, grain, units and override flags. Daily batch proposed for POS, with intraday availability where possible. Actual source frequency, daily close, publication lag, restatement window and cut-off clocks are unknown. Establish timezone and when each revision first became visible.

**Rights, cost and fallback.** Client authorisation must cover permitted analysis, hosting/location, retention, derivative outputs, onward sharing and deletion. No credentials, personal data transfer or sample were used. Cost, rate limits, extract effort and baseline retention unknown. If no authorised representative data, use an approved demonstrator only or stop UK commercial validation. If availability is inadequate, retain observed-sales scope. If planner vintages are missing, collect a prospective incumbent comparator before claiming a win.

**Next evidence.** Named partner, written permitted use and sample with keys, coverage and quality counts, as-of/stock reconciliation, withheld periods, sale and stockout labels, data-owner interview and baseline provenance. See **R-01–R-05**, **PO-NA02-004**.

## DS-02 — M5 Forecasting Accuracy

**Access and scope.** [Kaggle competition data, accessed 2026-12-07](https://www.kaggle.com/c/m5-forecasting-accuracy/data) and [organisers’ files and guide index, accessed 2026-12-07](https://github.com/Mcompetitions/M5-methods/blob/master/README.md?plain=1). Authors report 30,490 bottom-level series for Walmart, with US coverage and 28-day forecast windows. The competition is a fixed historical release, 29 January 2011 to 19 June 2016 across ten US stores in California, Texas and Wisconsin, not a refreshable feed. [M5 design paper, author-hosted copy, accessed 2026-12-07](https://www.researchgate.net/profile/Evangelos-Spiliotis/publication/351458556_The_M5_competition_Background_organization_and_implementation/links/60995f39a6fdccaebd2077db/The-M5-competition-Background-organization-and-implementation.pdf) · [accuracy paper abstract, accessed 2026-12-07](https://www.sciencedirect.com/science/article/pii/S0169207021001874). **EXT-07, EXT-08**

**Documented schema and timing.** Unit sales at item–store–day grain, calendar/events, product and store identifiers/hierarchy and store–item weekly selling prices. Benchmark train/validation/evaluation splits are documented by the organisers. This catalogue does not establish point-in-time vintage of price and promotion observations or complete availability labels. No archive acquired or sample profiled.

**Rights, cost and fallback.** The [official rules URL, accessed 2026-12-07](https://www.kaggle.com/competitions/m5-forecasting-accuracy/rules) returned no extractable rule text, and the organiser index does not establish licence conditions for the underlying data. A paper’s open-access licence does not establish dataset rights. Terms, sign-in requirements, archive availability, cost, rate limits, commercial use and redistribution remain unverified. Do not acquire or distribute without the required approvals and a rights record. Use an approved client extract for UK claims or an authorised fixture for engineering; neither substitutes for a like-for-like M5 benchmark score.

## DS-03 — UCI Online Retail II

**Access and scope.** [UCI publisher record and workbook listing, accessed 2026-12-07](https://archive.ics.uci.edu/dataset/502/online_retail%2Bii). Static workbook and UCI package access documented. UCI lists 1,067,371 transactions/records for a UK-based non-store online retailer selling mainly giftware, from 1 December 2009 to 9 December 2011. Country is the customer’s country, not a store key. No operational refresh. **EXT-09**

**Documented schema and timing.** InvoiceNo including cancellation convention, StockCode, Description, Quantity, InvoiceDate, UnitPrice in GBP, CustomerID and Country. Transaction-line/invoice-time grain. UCI reports missing data. No availability or promotion vintage, no store identifier, and no audited publication lag or as-of snapshots. No sample file read or acquired. No verified rate limits or commercial service SLA. No price stated for the public workbook listing.

**Rights and fallback.** UCI lists CC BY 4.0. The [licence deed, accessed 2026-12-07](https://creativecommons.org/licenses/by/4.0/deed.en) allows commercial sharing and adaptation subject to terms such as attribution and indicating changes. CustomerID and any residual identification risk still require review. Omit CustomerID if approved for a prototype and check other applicable rights. No approval to use the dataset recorded. For data-pipeline checks, prefer a purpose-built approved fixture when transferability or privacy concerns dominate.

## DS-04 — ONS Retail Sales Index

**Access and scope.** [ONS reference tables, accessed 2026-12-07](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/datasets/retailsalesindexreferencetables) and [time-series page, accessed 2026-12-07](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/datasets/retailsales/current). Public reference tables and time series. Great Britain, not the full UK. Latest release inspected is October 2026, published 20 November 2026. The exact start date is series-specific and remains to be pinned for any selected series. **EXT-01, EXT-10**

**Documented schema and timing.** Monthly value/volume indices, period, industry group and seasonal adjustment, with revision and vintage information to check before any use. Aggregate monthly reporting cadence. ONS QMI records a typical 20-day release lag in 2025 and a four-, four-, five-week trading period pattern. Revision risk matters. No sample workbook parsed. Use only published vintage at cutoff if later approved for modelling. [ONS QMI, accessed 2026-12-07](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/methodologies/retailsalesindexrsiqmi).

**Rights, cost and fallback.** ONS states most website content is under the Open Government Licence v3.0 unless otherwise indicated. Commercial reuse and redistribution of covered material require attribution and checking exceptions. Public file availability confirmed, source-specific limits, version history and exceptions to validate before use. No fee shown for the published tables. Optional as business context, so omit if not needed. [ONS terms, accessed 2026-12-07](https://www.ons.gov.uk/help/terms-conditions). **EXT-11**

## DS-05 — GOV.UK bank holidays

**Access and scope.** [Government Digital Service API catalogue, accessed 2026-12-07](https://www.api.gov.uk/gds/bank-holidays/) and [public JSON endpoint, response viewed 2026-12-07](https://www.gov.uk/bank-holidays.json). Divisions are England and Wales, Scotland, and Northern Ireland. The viewed response includes date-level examples from 2021. Full look-back depth, change history and guaranteed forward coverage were not verified. **EXT-12**

**Schema and timing.** Response keyed by division, with division ID and event list with title, date, notes and bunting indicator. Example observed is England and Wales, 1 January 2021, New Year’s Day. Holidays are known when officially published and may change. Store release/retrieval time for each retained snapshot, use the holiday division relevant to each store and fall back to day-of-week with a flagged, versioned calendar where authorised. Special bank holidays, store closures and trading hours require separate review.

**Rights, cost and fallback.** [GOV.UK reuse guidance and API information, accessed 2026-12-07](https://www.gov.uk/help/reuse-govuk-content) refers to the Open Government Licence. Commercial reuse and redistribution of covered material require attribution and applicable conditions. Public, no authentication observed. No fee, formal rate limit or service guarantee verified. Pin official terms and any exceptions if promoted to approved use. **EXT-13**

## DS-06 — Met Office Weather DataHub

**Access and schema.** [Site-specific overview, accessed 2026-12-07](https://datahub.metoffice.gov.uk/docs/f/category/site-specific/overview), [getting started, accessed 2026-12-07](https://datahub.metoffice.gov.uk/docs/getting-started), [FAQ, accessed 2026-12-07](https://datahub.metoffice.gov.uk/support/faqs). Documented collection via subscription and API key. Global Spot is a coordinate-based GeoJSON feed, with hourly, three-hourly and daily APIs. The daily option documents seven calendar days including one past and six future. The three-hourly option documents 168 hours. A site-specific probabilistic product uses CovJSON and parameter-dependent lead ranges. No endpoints called and no API key or sample obtained. **EXT-14**

**Timing and coverage.** Global Spot updates hourly. Site-specific weather issue and valid time, actual retailer location coverage, historical as-issued availability and access latency must be verified for a chosen product. Current forecasts or realised weather cannot backfill past vintages. Neither full 14- nor 28-day coverage for the proposed weather feature is established by this screening.

**Rights, cost and fallback.** [Site-specific pricing, accessed 2026-12-07](https://datahub.metoffice.gov.uk/pricing/site-specific) lists Global Spot free tier up to 360 calls/day, and 900 calls/day at £9/month excluding applicable tax. Vendor terms and FAQ allow conditional commercial use within an application with attribution and other obligations. Confirm permitted raw data redistribution/export, sublicensing and output retention for NA02 under the exact plan. No account, terms acceptance, subscription or charges. Exclude weather from the initial baseline and from any slice without valid as-issued inputs. [Met Office provider terms, accessed 2026-12-07](https://www.metoffice.gov.uk/api/assets/file/met-office-weatherdatahub-terms-and-conditionspdf?prefix=assets). **EXT-15**

## DS-07 — Synthetic fixtures

**Access, schema and timing.** No fixture generated. If later authorised, generate small deterministic examples with seed, scenario version, issue timestamps, explicit zero/missing/unavailable states, returns, promotions and invalid rows. Coverage and refresh are scenario-defined and have no operational meaning. Local generation cost is founder and compute time only if proposed tools are approved. Rate limits are inapplicable to a local fixture.

**Rights and fallback.** Design without copying restricted records, third-party assets or client statistics that reveal confidential information. Establish ownership and intended sharing before release. A minimal hand-authored fixture can test logical cases. A fixture cannot establish model quality, commercial feasibility or UK applicability. **EXT-16** is an explicit evidence absence, not a source download.

## Phase 02 evidence and data requirements overlay

Phase 01 publisher evidence, limitations and dispositions are preserved above. This overlay names desired proof and planned stop conditions. The Phase 02 task used documentation only. Rights, source suitability and sample availability remain as recorded.

| Candidate source | Requirement and evidence to request at authorised feasibility task | Decision if evidence is absent |
|---|---|---|
| DS-01 | PIL-02–06 and FR-01–03/07/18. Representative UK sponsor and permitted use, likely sources by field, effective store/SKU keys, selling units, POS closure and late corrections, inventory certainty, historical promotion/calendar vintages, and recorded incumbent forecast and override revisions by issue time. | Hold UK pilot; narrow target to observed sales if latent identification fails; collect incumbent vintages prospectively if no historical match. |
| DS-02 | PIL-01 and TR-F01. Compare possible benchmark fit, explicit upstream rights and exact vintages, coverage and label role. I-01 remains open. | Do not use until approved and permissions are verified. Not UK commercial evidence. |
| DS-03 | PIL-01 and TR-F01. Consider limited transaction-handling support; verify permitted columns/rights for intended use and avoid customer identity in core data. | Approved fixture can cover workflow. Not UK grocery target evidence. |
| DS-04 | Charter context and PIL-02. Aggregated economic context only. Assess publication vintage only if a later approved use needs it. | Omit where unused; no SKU–store label role. |
| DS-05 | FR-07, TR-F06. Verify permissible as-issued dates, retailer region mapping, long history and overrides. | Use approved versioned calendar inputs or base weekday flags with missing special-event context disclosed. |
| DS-06 | FR-20, TR-F06. Verify as-issued archive, location/lead coverage and planned purpose/rights; require a separately approved evaluation. | No weather dependency in the first baseline; keep weather-free fallback. |
| DS-07 | PIL-01 and FR-01–08. Approve a deterministic or pinned small sample with normal and invalid states. Record origin, ownership, limitations and scenario version. | No fixture created under Task 01. Future fixture evidence has a demonstrator role only. |

[Commercial Pilot Requirements](NA02_Commercial_Pilot_Requirements_v0.1.md) specifies track prerequisites. [Decision Register](DECISION_REGISTER.md) preserves the separate owner source-use gate.

## Phase 03 active shortlist and use status

Phase 01/02 findings above are dated history. For Phase 03 source dispositions below, [source and rights assessment](NA02_Data_Source_and_Rights_Assessment_v0.1.md) provides provider metadata, candidate keys, documented licences and actual access gaps. Documentation access date 2026-12-08 UTC.

| ID | Source | Current classification / rights status | Next checkpoint |
|---|---|---|---|
| DS-01 | Representative UK retailer | HOLD Track B. No source/retailer, matched incumbent or permission verified. | Named sponsor and written permitted use, then source-side label, actual/comparator revision and security/availability proof. |
| DS-02 | M5 | HOLD. Official rules unreadable through retrieval; organiser material does not establish dataset licence. | No acquisition; official exact terms/permission if pursued. |
| DS-03 | UCI Online Retail II | Secondary transaction/longer-history benchmark. Publisher CC BY 4.0; non-store and no source approval. | Conditional privacy clearance, exclude CustomerID, compare only supported scope. |
| DS-04 | ONS RSI | Context. Publisher terms generally OGL with exceptions. | Use vintages and attribution if later approved. |
| DS-05 | GDS bank holidays | Optional covariate under reuse guidance and SKU/store date scope. | Check official release/archive and authorised calendar mapping. |
| DS-06 | Met Office | Optional licensed feature. Ineligible for initial weather-free baseline. | Archive, horizons and approved licence/fees/redistribution before use. |
| DS-07 | Synthetic fixture | Track A workflows and arithmetic only. No fixture produced or approved. | Owner approves narrow fixture/data scope and label. |
| DS-08 | Dingdong FreshRetailNet-LT v1.0 | Proposed first Track A predictive candidate, declared CC BY 4.0 including commercial use. No authorisation or inspected sample. | 350 publisher MB bounded train-material approach. Pin original, verify ≥28-day fold proof, source occupancy & revision semantics. |
| DS-09 | Dingdong FreshRetailNet-50K v1.0 | Conditional shorter-history fallback, declared CC BY 4.0. No source use authorised. | Separate bounded approval. Qualify shorter horizons and panel overlap. |
| DS-10 | Corporación Favorita 2017 | HOLD. Rights, access, full historical schema and counts unverified. | Do not use without precise competition terms/written grant. |
| DS-11 | Store Sales Time Series / Favorita families | HOLD. Distinct Kaggle release, weaker family grain and unresolved rights. | Only family grain comparisons with distinct approval if clarified. |
| DS-12 | UCI Sales Transactions Weekly | Conditional weekly diagnostic only; declared CC BY 4.0. | Rights and scope approval, review fit and scalars. |
| DS-13 | Dominick’s scanner data | Deprioritised; publisher academic-only restriction. | Commercial use ineligible under displayed terms, public professional portfolio rights unverified. |

## Phase 04 adapter and qualification controls

Source decisions and rights gaps above are unchanged. Phase 04 adds the following design boundaries only. See D01–03 and T01–04 in [data design](NA02_Data_and_Forecast_Design_v0.1.md) and [test strategy](NA02_Testing_and_Quality_Strategy_v0.1.md).

| Source group | Provisional design control | Decision status |
|---|---|---|
| DS-08 | Independent benchmark adapter, original train object only after explicit authorisation. Pin release/full revision/digest and licence/scope. Caps ≤350 publisher MB, ≤1,000 series and ≤500,000 projected rows. Provider eval excluded from acquisition and quarantined from use. Predeclare training-only membership, aggregate-only restricted calendar/key support report. Preserve benchmark-normalised target and stock-mask semantics. | Preferred conditional candidate. Nothing acquired, inspected or authorised beyond existing desk references. |
| DS-09, DS-03, DS-12 and other substitutes | Separate approval of real-data fallback, range/horizon/rights and overlap review. No benchmark-equivalence claim by availability. M5/Favorita/Dominick's unresolved or restricted as recorded. | Earlier rights/permission decisions unchanged. |
| DS-07 | Fixture adapter behind same C02 policy. Fixture shape design only. | No fixture generation authorised or performed. Workflow-only evidence when separately approved. |
| DS-01 and calendar/promo inputs | Separate tenant/workspace manifest and permissions, restrictions on PII and comparator vintages, timetable/coverage and availability proof. DS-04/05/06 context/optional scope governed independently. | Track B HOLD, no new permissions or rights inferred. |

Retain Phase 06 final contracts, Phase 07 authorised ingestion and Phase 09 temporal freeze.

## Phase 06 current source authority under OWN-11

Earlier source assessments above remain historical. [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md) adds the following current decision.

| Source or track | Current authority and evidence |
|---|---|
| DS-07 | Approved solely for tiny deterministic synthetic engineering fixtures under Track A. Version `literal-v1` uses handwritten, invented rows, no randomness and no external inputs. Scope and receipts declare engineering test purpose, the OWN-11 authority, the NA02 steward role and fixture review lifecycle. No real personal or retailer identifiers. Evidence supports workflow, schema and arithmetic. |
| DS-08 | Conditional. Any later qualification requires separate scope and rights, a pinned original train object, at most 350 publisher MB, 1,000 series and 500,000 projected rows, plus verified temporal and unit provenance. Provider evaluation remains excluded from access. |
| Track B | On hold. Retailer, rights, matched comparator and adequate operational evidence remain prerequisites. |

OWN-12 maintains the above scope. The v0.2 evaluation and snapshot receipts use separately constructed DS-07 fixtures solely for engineering. DS-08 stays conditional, provider evaluation and final holdout access stay excluded, and Track B remains on hold.

## Task 07.01 source qualification overlay

[OWN-14](../approvals/NA02_Phase06_Closure_and_Phase07_Approval_v1.0.md) permits metadata research only. DS-08 remains Conditional. V1.0 revision 01c3bb306415e09d3ccd2fe762f33eb3aeb2affd identifies original data/train.parquet, 315,398,578 bytes, LFS SHA-256 e744c537ed16a8254c50f8456de7c5614866d4d8b6787e3cc3b67be02ea2f1e3. The pinned card declares CC BY 4.0. HOLD for acquisition pending authority and rights, custody and reader decisions. The provider evaluation object is excluded from access and acquisition. DS-07 remains synthetic-only. DS-09 is conditional under separate authority. Track B stays on hold. [DS-08 qualification](NA02_DS08_Source_Qualification_v1.0.md)

Under [OWN-15](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md), Task 07.01 is accepted. The exact DS-08 train object has conditional authority with gates A–E. Its status remains Conditional and the transfer is on HOLD. Provider evaluation remains excluded. The technical execution and remaining decisions are documented in the [DS-08 transfer gates](NA02_DS08_Transfer_Gates_v1.0.md).

21 December 2026 · [OWN-18](../approvals/NA02_Task07_02_OWN18_Acceptance_v1.0.md) accepts Iteration 02 in the synthetic scope and the addendum as a record. The [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) records D07.02-R09 to R12. DS-08 remains on HOLD. Stop at independent review within 07.02. Any real access requires fresh review and explicit owner release.

21 December 2026 · [OWN-19](../approvals/NA02_Task07_02_OWN19_DS07_Planning_Decision_v1.0.md) accepts the OWN-18 report. The [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md) amendment limits current work to DS-07 planning within Task 07.02. No implementation or closure. DS-08 remains on HOLD and empirical validation is deferred.

21 December 2026 · [OWN-20](../approvals/NA02_Task07_02_OWN20_DS07_Integration_v1.0.md) accepts the plan and supersedes the documentation-only restriction for one DS-07 demonstration. [Results](EVIDENCE_LOG.md) await independent review. Stop within Task 07.02. No milestone acceptance, admission or real release.

21 December 2026 · [OWN-21](../approvals/NA02_Task07_02_OWN21_DS07_Closure_v1.0.md) closes the integrated DS-07 milestone for synthetic engineering only. DS-08 remains Conditional and on HOLD. No source admission or empirical validation. Track B stays on hold.

21 December 2026 · [OWN-23](../approvals/NA02_Task07_02_OWN23_Single_Operator_Assessment_v1.0.md) screens C1 and C2 only for a proposed single-operator study. No source identifier or approval is assigned. The instruction cites [Online Retail, UCI 352](https://www.archive.ics.uci.edu/dataset/352/online%2Bretail), distinct from the registered DS-03, [Online Retail II, UCI 502](https://archive.ics.uci.edu/dataset/502/online_retail%2Bii). Neither establishes store-level support. DS-08 remains conditional and on HOLD.

21 December 2026 · [OWN-24](../approvals/NA02_Task07_02_OWN24_Method_B_C1_Qualification_v1.0.md) retains DS-03 as UCI Online Retail II (502). No new source identifier is assigned.

**C1 · Documentary qualification · HOLD.** [Jimmy Smith, Retail Transactions and Stocks Data, V1](https://data.mendeley.com/datasets/27x8mjm8k4/1) · DOI `10.17632/27x8mjm8k4.1`. The expected ZIP digest and catalogue identifiers are recorded under D07.02-R32. No observed file identity or empirical coverage. Resolve delivery and rights, sample selection, expected keys, timing, exposure and resource scope before a bounded proposal. No admission or automatic switch to C2.

21 December 2026 · [OWN-26](../approvals/NA02_Task07_02_OWN26_C1_Contact_and_Manual_Access_v1.0.md) · C1 V1 remains on HOLD. The [Mendeley Data FAQ](https://data.mendeley.com/faq) directs dataset enquiries to [Mendeley Support](https://www.elsevier.support/mendeley/contact) under Data. Direct contact, forwarding and bounded delivery remain unverified. No C1 allocation.

## OWN-28

21 December 2026 · [Decision record](DECISION_REGISTER.md#own-28) · [Documentary assessment](https://drive.google.com/file/d/1vnr_ii9wEbzOVcRxiw9sYJFOThKSp4qF/view)

| Local reference | Reconciled scope |
|---|---|
| DS-08 | NA03 DS03 maps to the [OWN-15 training object](NA02_DS08_Transfer_Gates_v1.0.md). The recorded revision, path, length and digest match. The reported 84.45% within-span share cannot determine the NA02 95% independently expected-key test. No native gross-unit conversion or access right follows. Later fictional scenarios provide no real population. |
| DS-02 | M5 Accuracy is the preferred fallback on HOLD. The [earlier 1,969 dates](NA02_Data_Source_and_Rights_Assessment_v0.1.md) describe the wider calendar. Only original training through day 1,913 could be proposed. Days 1,718–1,913 are illustrative only. Require official rights and isolated training packaging before reconsideration. |
| DS-10 | Favorita Grocery Sales is screened out as published. DS-11 is a distinct family-level release. |
| DS-03 | UCI 502 remains an online item-day alternative requiring a separate scope decision. It is unrelated to the NA03 identifier. |

C1 remains outside the three alternatives. See [OWN-27](DECISION_REGISTER.md#own-27) for the exhausted contact authority.

## OWN-31

21 December 2026 · [OWN-31](DECISION_REGISTER.md#own-31) · **Online Retail (UCI 352) · planning only · acquisition and inspection on HOLD.** The separate [pilot plan](NA02_PHASE_07_WORK_START.md#own-31) leaves DS-03 (Online Retail II, UCI 502) unchanged. No new source identifier. Exclude mirrors and conversions.

**Documentary evidence from [OWN-31](https://drive.google.com/file/d/1bWladP_UPVAdVxwddmu-VwQU6Yw8m5xE/view).** Chen, D. (2015). [Online Retail](https://archive.ics.uci.edu/dataset/352/online%2Bretail). UCI Machine Learning Repository. [DOI 10.24432/C5BW33](https://doi.org/10.24432/C5BW33). The catalogue describes a UK online gift retailer with wholesale customers, 541,909 records from 1 December 2010 to 9 December 2011 and `Online Retail.xlsx` displayed as 22.6 MB. These figures establish neither exact transfer size nor invoice, product or calendar coverage. Retain attribution, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), notices and a record of changes without implying endorsement. Privacy, processing, retention and publication require separate review.

**Proposed measure.** Key daily positive merchandise units invoiced by source version, channel, product code and date. Preserve unit, lineage, maturity, status and exclusions. The v0.2 completed-sales field and shop key cannot stand in for this measure. Document any extension before mapping. No fulfilment, stockout, latent demand or UK market claim.

- Keep invoice and stock codes as text. Confine invoice identifiers to a restricted reader. Distinguish invoice lines from duplicates. Check cancellation prefixes case-insensitively. Separate corrections, negative quantities and unusual prices. Preserve sterling precision. Sign alone cannot identify returns.
- Limit descriptions to necessary controlled classification. Exclude customer identifiers and country from analytical products, logs and notebooks. Geography cannot supply a shop key.
- Resolve timestamps, zone, revisions, receipt lag, product lifetimes, missingness, calendar and units before scoring. Validate merchandise rules from discovery only. Record zero only with verified exposure, coverage and absence of eligible invoices. Otherwise preserve unknowns.
