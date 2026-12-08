# NA02 Data Source Register

**Revision** 0.2 · **Date** 2026-12-07 · **Phase** 02 · **Task** 01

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
