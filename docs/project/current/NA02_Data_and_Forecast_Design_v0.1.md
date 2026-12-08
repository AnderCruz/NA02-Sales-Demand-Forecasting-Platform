# NA02 Data architecture, forecasting and evaluation design

**Revision** 0.1 · **Date** 2026-12-08 · **Phase** 04 · **Task** 01 · **Status** Proposed design

All storage, logical fields and execution paths below are provisional. Phase 06 owns final schemas and data contracts, Phase 07 owns approved acquisition, Phase 08 processing and exploration, and Phase 09 the frozen evaluation protocol. The source-qualified path itself needs separate authorisation. The [Phase 03 closure](NA02_Phase03_Closure_v1.0.md), [protocol](NA02_Experimental_Protocol_Proposal_v0.1.md) and [source assessment](NA02_Data_Source_and_Rights_Assessment_v0.1.md) control source and evaluation decisions.

## D01 — Data flow and storage

```mermaid
flowchart TD
  A["Approved provider or fixture"] --> V["Admission and quarantine"]
  V --> R["Restricted raw versions"]
  R --> P["Validated and typed partitions"]
  P --> C["Curated as-of slices"]
  P --> Q["Restricted eligibility checks"]
  C --> F["Train, evaluate or infer"]
  F --> S["Validated publication and evidence"]
```

| Layer | Design | Identity, retention and validation |
|---|---|---|
| Admission and quarantine | A scope manifest accompanies each batch. Check explicit rights, expected tenant and source, allowable object and size, pathname, digest, schema version and duplicate identities. Allow-listed adapters for client batch, approved benchmark and fixtures. No generic fetch from API/CLI query clients. | Restricted staged objects, per-source limit and attempt outcome. Disallowed columns or wrong-tenant input rejected before general storage. Quarantine under separate permissions, with summaries or fingerprints in operational logs. Quarantine never participates in normal reads. |
| Raw | Preserve only approved landed source objects and receipts, content-addressed or versioned. Benchmark may arrive as Parquet; approved client batch format handled by adapter. Determine prescribed archive/legal deletion before storing. | Manifest lists source/licence and approval ID, release/pin, sent/available/received timestamps where supported, size, SHA-256, schema revision, record-count evidence grade, partition/time range, authorisation & expiry. Dedupe by digest+scope. Conflicting identity is a new explicit revision or quarantined. No raw data in Git. |
| Processed | Canonical typed sales, returns, calendars, stock, hierarchy, promotion and comparator records where available; late events appended as revisions. Use Parquet with compact controlled partitioning such as tenant workspace → source/dataset version → entity → month. Avoid a file per SKU/revision. DuckDB scans projected columns. | Include row counts, rejected reason summaries, key/type/range/unit integrity, timeline consistency and entity-map coverage in a processed manifest, and upstream digest IDs. Preserve distinct validity/availability times. Untyped unknowns are flagged; zero is not imputed. |
| Curated | Expected cohort spine; rolling known inputs; separately authorised feature and evaluation datasets; scoped prediction and scorecard outputs. Keep final outcome artefacts in a restricted evaluator path. | Pin manifests, temporal policy, selected scope and eligibility digest, seed, feature/config/schema version and coverage. Partition by feature set/issue range or snapshot, with run provenance. Atomic publication uses separate control. |
| Catalogue and retention | Source and rights register remains governance authority. Runtime catalogue may inventory admitted manifests, dataset partitions, revisions and lineage; publication catalogue refers only to a committed version. | Allow only approved namespaced object pointers, never arbitrary path references. Policy by class and tenant: raw/quarantine short as permitted, processed/curated as required by audit and rights, published and review/audit per protected reproducibility and approved deletion rules. Prune only with dependency/pin and legal-hold checks, even if disk soft limits are crossed. |

Land, validate, transform and query within authorised WSL-local volumes in Track A. Cross-tenant joins are refused, not merely hidden by the UI. Record actual inspected sample counts later; Phase 03 documentary totals are source metadata only. Keep explicit inventories of accepted, rejected and pending counts, source ages and key breaks.

## D02 — Provisional entity families and identity

| Contract family | Keys and semantics | Validation notes |
|---|---|---|
| Entity registry | workspace/tenant ID, evidence track, source namespace, effective store/product IDs, effective category, assortment and selling-unit ID, typed opaque stable IDs, effective-from/to and available-at. | Upstream collisions and late remapping handled with versioned maps, not rewritten old keys. Reject overlapping active maps for the same scoped grain. Scope role resolved server-side. |
| Trading calendar and promotions | Store/jurisdiction, local trading date, business calendar ID and IANA timezone, opening/ranging state, event validity and published/error revision IDs. | Maintain availability clock, source issue and received evidence. Age/purge rules cannot make forecast features future-known. UK/GDS calendar applies only to retailer contexts with the right nation/site mapping. |
| Daily observations | Scoped dataset and vintage, SKU × store × trading day, target kind and measurement/unit namespace, non-negative completed gross selling units for verified UK client or normalised benchmark sales. Status fields distinguish known zero, absent, invalid, closed and unranged. | Separate returns/cancellations/void event ledger on its own accounting date, source disposition and recognised reversal reason. Reconciled actual under stockout is still observed sales. Source-specific status and coverage proof required for zero. |
| Stock evidence | Store/product/date, full/partial/unavailable/unknown, observed window/coverage, version and availability timing, raw mask linkage or approved derived counts. | Check source mask polarity, timezone/date aligning to actual event, hourly arrays and normalisation. Unknown cannot act as in-stock; partial counts cannot create latent ground truth. Unavailable is a separate dimension from missing actual. |
| Forecast and origin | Unique (workspace, track, snapshot, scoped series, target semantics version, target date/lead), issue slot and sequence, immutable origin D and cut-off C, readiness and first observed access, parent/base revision and input/model/config/dataset versions. P10, P50, P90 in declared units or null with reason. | Null status is separate from zero quantity. No incompatible roll-up or cross-registry join. Category and store roll-up records distinguish included/expected rows, date range and partial/ineligible coverage. |
| Evaluation and comparator | Eligible spine/version, locked operational issue/view, matched scope/lead/target, allowed actual vintage/maturity and exclusion reason. | Metric identity includes target and measurement namespace. No replacement of original operational view with late correction or future values. Report count/denominator, support and undefined status. |

D is the date of the **scheduled issue** in the configured business timezone. Lead h = D+h calendar days (h=1…28), whether closed/unranged or not. Day H versus days 1–H distinguishes point date from window. Effective business time, time of upstream publication/availability and actual arrival are distinct. Pre-cut-off version proof and actual closed-day status are required; do not trust a claimed event date as data availability. Use UTC/offset timestamps for immutable events. DST skipped/duplicate local times must resolve through a versioned explicit scheduler policy before train/infer, with ambiguous schedule rejected pending configured disambiguation; dates shift by calendar days only. Preserve original chronology, version and expiry through retry.

## D03 — DS-08 restricted qualification sequence

1. **Authority first.** PO-NA02-014 and OWN-03 choose a candidate for later qualification, not actual source access or fixture generation. Obtain separate recorded owner source-validation scope, original provider release train object only, permitted purpose and frequency, licence/redistribution review, limits, full immutable revision, size estimate, expected digestion and visibility of outputs. Stop if expected transfer exceeds **350 publisher MB** or integrity, rights or authorisation is unknown. Projected import ≤500,000 rows and ≤1,000 series, with no full-panel dense lead expansion. Provider eval remains quarantined **by exclusion from access and training**, not downloaded to establish quarantine. If encountered in existing authorised holdings, isolate and exclude from selection.
2. **Pin then validate within bounds.** Verify allowed train object and origin from original publisher after approval, enforce transfer/row/projection limits and capture digest. Select a deterministic cohort by predeclared eligibility from training-only information (e.g. available qualifying prefixes, stable ordering/hash of known IDs, store/category quotas). Membership digest is created before later observations are seen, with unsupported series kept in denominators/eligibility reports. Do not select long survivors or optimise by validation/final outcomes.
3. **Restricted support.** A role-separated steward/evaluation reader reports only counts by scope, date continuity/gaps, unique keys, per-series duration distributions, comparable dates/usable origin counts and structural mask/coverage checks. Results disclose no final actual labels, examples, small merchant-sensitive slices or target-derived selection statistics. Prefer metadata and column projection; restrict reading any outcome columns needed for data integrity/mask checks and provide only predeclared aggregate eligibility. Write separate qualification/retention manifest and keep model-selection outputs separated. External public evidence stays at documentation level until real validation.
4. **Decide evidence scope.** Confirm geography/channels, coding/normalisation, units, rounding, data times, availability and exact supported path. Never convert DS-08 normalised sales to real SKU units without reversible contract evidence. DS-09/other alternatives require separate owner approval and overlap/rights checks. If no approved sufficient 28-day cohort, restrict predictive claims to supported lead(s) or workflow evidence; keep full 28-day product workflow acceptance distinct. UK pilot remains on HOLD.

## F01 — Offline training, calibration and evaluation

```mermaid
flowchart TD
  B["Pinned training and validation"] --> X["As-of features by origin"]
  X --> T["Train and calibrate candidates"]
  T --> V["Validation and subgroup review"]
  V --> P["Human-reviewed candidate record"]
  H["Restricted final holdout"] --> Q["One-time final audit"]
  P --> Q
  Q --> G["Separate promotion approval"]
```

- Persist immutable dataset/cohort/split, feature, algorithm/serialisation version and checksums. Record seed, package lock digest, CPU/thread budget, config hash, code revision, executed commands, runtime and fallback counts. A simple local manifest/scorecard and digest ledger is sufficient at first; use MLflow later only with experiment volume/support need and validated local config. Keep private model artefacts outside Git, load only trusted and hashed artefacts, and retain what promotion/replay needs.
- On each rolling origin train only on a permitted prefix. Derive point-in-time eligibility by effective date and available-at ≤ C with closed/mature actuals. Freeze train/validation/test origin and label-window boundaries, feature/retraining/correction/maturity/missing rules in Phase 09 before tuning. Fit transforms, normalisation, feature selection and calibrators only on appropriate training/validation material. Benchmark fairness requires common cohort, lead, as-of features, version and comparable observed labels; comparing offline fixtures to UK incumbent is invalid.
- For a provisional 252-day calendar cohort, 140 history +56 validation +56 final, five non-leaking weekly origins per full block could support descriptive 28-day evaluation if eligibility holds. No independent power or annual seasonality inferred. Determine supported lead and meaningful proxy count after qualification; retain approved 7/14/28 surface. Set comparable scorecards for lead versus window. Choose candidate on validation only and use final out-of-time audit once for the registered comparison. If final audit fails, document failure and create a separately approved new testing plan, never tune to the same holdout.
- Start deterministic seasonal naïve, document sparse fallback, then bounded statistical challengers (e.g. ETS/intermittent when fit) before one CPU LightGBM quantile candidate. Feature materialisation projects columns and loads one lead group/bounded dataset at a time. Optional DL is separately isolated/capped, assessed in Phase 12 and only performed if justified/authorised. No library/pin or model selected for production now.
- Keep conditional median P50 for point/error, and label sums of P50 across compatible eligible rows for category or days 1–H. Never infer aggregate medians/expectations from those sums or combine marginal bands. Quantile calibration and any monotone repair require validation-only design and approval before use; publication hard gate rejects/quarantines nonfinite, negative or crossed quantiles with reason. Report pinball per q, interval width, coverage, ties and support. Keep approved weather/revenue/latent demand/aggregate probabilistic bands independently gated.
- Record WAPE, MAE, signed bias, MASE/RMSSE where defined, vintage/match/coverage summaries and subgroup regression. WRMSSE only under approved comparable M5 protocol. Zero denominators/no valid scales are undefined, with absolute quantities and counts where available. Dependence-aware paired uncertainty for overlap matters; descriptive scores on weak support. Pilot outcomes, waste/margin impact and operational comparison are distinct from retrospective skill.

## F02 — Scheduled inference and error gates

```mermaid
flowchart TD
  I["Scheduled issue and frozen cutoff"] --> X["Verify authority and inputs"]
  X --> F["Compute as-of features"]
  F --> M["Load approved model or baseline"]
  M --> Q["Validate values, scope and lineage"]
  Q --> P["Atomic commit of snapshot"]
  X -->|Late or invalid| H["Log failure or approved fallback"]
  Q -->|Unsupported or unsafe| H
  H --> L["Serve labelled valid history or block"]
```

Use a Phase-appropriate registered model or authorised deterministic statistical baseline; neither is approved by this design. If optional inputs absent, apply only a declared, versioned fallback (e.g. weather-free baseline or suppressed intent flag). If required inputs are late or stale, record the failed issue and return status/labelled last valid forecast where permitted. An integrity, entitlement or unit failure cannot be bypassed by a fallback. Forecast attempt records persist even for unsuccessful runs. A late correction remains a separate immutable revision using the original issue/cut-off. A changed data cut-off is a different governed origin/version, never a relabelled retry.

Retrospective scorecards keep offline replay distinct from time-valid operational snapshots. Capture decision deadline E and visible eligible operative NA02/incumbent snapshots (and their publication/access records) by E. After E, late or corrected data cannot alter the original matched primary cohort or make a missed forecast on time. Freeze each actual at the agreed end of its maturity window and use the same vintage for both sides; later restatement is a versioned secondary sensitivity. See [serving/publication](NA02_Serving_and_Publication_Design_v0.1.md) for catalogue and audit ordering, and [Phase 03 protocol](NA02_Experimental_Protocol_Proposal_v0.1.md) for existing method thresholds.
