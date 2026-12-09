# NA02 canonical data dictionary v0.2

Read the [contract policy and examples](README.md) and [structural schema catalogue](schema-v0.2.json) together. Types and nullability are generated from the frozen Python record definitions. Every field is required in the mapping. A question mark below allows explicit null. All timestamps are offset-aware, compared as UTC instants and hashed in UTC ISO form. All business dates are local calendar dates. Opaque codes contain 1–64 lowercase ASCII letters, digits, hyphens or underscores and begin with a letter. SHA-256 fields are 64 lowercase hexadecimal characters. The [field rules](README.md) bound decimal quantities and define unit compatibility. The active schema and evidence headers use v0.2. The v0.1 candidate is historical draft evidence. Revisions are positive integers and apply within their logical key.

| Record and grain | Keys, references and accountable role |
|---|---|
| Scope | Composite key `workspace, track, source, release`. Included in all data keys. Steward. |
| Vintage, Span and Measurement | Value objects embedded in owning entities. Revisions extend an owning logical key. Effective intervals are half-open. Measurement compatibility requires an exact value-object match. Steward and measurement owner. |
| Manifest | Scope + entity + partition. Receipt references an exact, ordered payload from one entity and scope. Steward. |
| Product | Scope + sku + validity + revision. Category is an opaque source-local hierarchy identifier and remains versioned with the product. Source/measurement steward. |
| Store | Scope + store + validity + revision. Region, calendar and timezone establish local dates and scope. Source steward. |
| Assortment | Scope + sku + store + validity + revision. Requires effective Product and Store. Retail-data steward. |
| TradingDay | Scope + store + day + revision. Requires effective Store and exact calendar. Calendar steward. |
| PricePromotion | Scope + sku + store + kind + validity + revision. Effective Product and Store and compatible measurement. Commercial data steward. |
| Sale and Stock | Scope + sku + store + day + revision in each separate family. Effective Product, Store, TradingDay and Assortment. Sale also binds the exact target and product measurement. POS and availability stewards respectively. |
| Adjustment | Scope + event + revision. Event includes its own accounting day with effective Product, Store and exact measurement. POS steward. |
| Origin and Attempt | Scope + origin ID identifies the scheduled slot and cohort. Attempt ID is unique in a slot with explicit predecessor and revision. Forecast owner. |
| Series, ForecastRow and Snapshot | Series is an SKU–store value object within scope. Snapshot fixes scope, attempt, schema version, expected series and canonical row digest. Native row key scope + snapshot + sku + store + lead, with consistent date and target. Effective Product, Store, TradingDay and Assortment control forecasts at C. Forecast owner. |
| Cohort and SnapshotReceipt | Cohort is the versioned origin and ordered membership fixed before forecast rows. A receipt is keyed by snapshot and binds one attempt to its revision, cohort and canonical payload. Forecast evidence owner. |
| Comparator, EvaluationPin, EvaluationRow and EvaluationView | Comparator key scope + origin + series + lead + target + kind + vintage/version. Evaluation row uses a member of the frozen original snapshot and an eligible actual/comparator match. Evaluation view key scope + view ID. Evaluator. |

## Field definitions

| Record | Fields, meaning and constraints |
|---|---|
| Scope | `workspace` identifies the authorised fixture workspace. `track` permits `track-a`. `source` permits `ds-07`. `release` identifies the immutable version of the fixture scenario. |
| Vintage | `revision` orders revisions within a key. `revised_at` identifies upstream revision creation, `published_at` its publication, `received_at` the local arrival and `proven_at?` independently evidenced availability. `proof_ref?` identifies that evidence. The proof fields are paired. An unknown proof cannot enter an as-of slice. |
| Span | `start` is inclusive and `end?` is exclusive or unbounded. Active intervals cannot overlap within a logical series or map. |
| Manifest | `scope`, `entity` and `partition` identify one partition. `version` pins its schema, `sha256` the bytes of the canonical ordered records and `record_count` the exact cardinality. `evidence`, `purpose`, `authority` and `rights_ref` match the DS-07 engineering policy under OWN-11. `retention_ref`, `steward` and `expires_at` identify lifecycle policy, accountable role and the exclusive cutoff for use. `scenario` is the literal generator version and `vintage` is the receipt evidence. The receipt cannot predate any row's local arrival. |
| Measurement | `scale` is retail selling units or benchmark normalised. `unit` denotes the selling measure, `unit_version` its semantics and `basis` the pack, variable measure or normalisation basis. `fractional_actual` is a declared capability of that measure. Whole-volume conversions are never inferred. |
| Product | `scope`, `sku`, `category`, `measurement`, `validity`, `vintage` bind the effective product and category mapping to exactly one unit definition and source revision. |
| Store | `scope`, `store`, `region`, `calendar`, `timezone`, `validity`, `vintage` bind a regional store, calendar policy and IANA timezone to an effective revision. |
| Assortment | `scope`, `sku`, `store`, `ranged`, `validity`, `vintage` express one effective binary listing state. An absent mapping cannot prove unranged. |
| TradingDay | `scope`, `store`, `day`, `calendar` identify the calendar day. `is_open` controls the presence of `opens_at?`. `closes_at` is the close clock or the declared end of a closed calendar day. `vintage` establishes known calendar evidence. Overnight trading is deferred for retailer policy review. |
| PricePromotion | `scope`, `sku`, `store`, `validity` specify the effective series and dates. `kind` separates as-issued and realised. `gbp_per_unit?` is optional non-negative GBP per physical selling unit, and `promotion` identifies promotional status. `measurement` pins price basis and `vintage` carries its independently available issue evidence. |
| Sale | `scope`, `sku`, `store`, `day`, `target`, `measurement` identify the observed-sales target. `state` is observed, known-zero, missing, invalid, closed or unranged. `completed?` is gross selling units and present only for observed/known-zero. `reconciled` and `mature_at?` provide coverage and maturity evidence for measured rows. `vintage` records the exact actual revision. |
| Adjustment | `scope`, `sku`, `store`, `event`, `day` identify a separate accounting event. `kind` is return, void or cancellation. `measurement`, positive `amount` and `vintage` preserve quantity and source evidence. |
| Stock | `scope`, `sku`, `store`, `day`, `state` identify full, partial, unavailable or unknown stock evidence. Known evidence requires `window_start?`, `window_end?`, `expected_intervals?`, `observed_intervals?`, `available_intervals?` and `mask_ref?`. Counts satisfy 0 ≤ available ≤ observed ≤ expected, with positive observed support. `mask_ref` identifies fixture mask or derived-count evidence. `vintage` identifies the observation revision. |
| Origin | `scope`, `origin_id`, `cohort`, `timezone`, `day`, `scheduled_at`, `cutoff`, `deadline`, `target`, `calendar_policy` identify a frozen daily slot, its D, C, first-visible deadline and versioned calendar policy. |
| Attempt | `origin`, `attempt_id`, `parent_id?`, `revision`, `kind` carry chain identity. Kind is original, retry or correction. `state`, `started_at`, `ready_at?`, `published_at?`, `visible_at?`, `visibility_ref?`, `failure_code?` and `terminal_at?` carry state-specific chronology. A failed attempt needs a terminal instant, and only the immediately preceding failed attempt can be retried. `inputs_sha256` pins the eligible manifest set sorted by entity and partition. `dataset_version`, `logic_version`, `config_version`, `actuals_version`, `last_closed_actual?` identify source, logic, configuration and the actuals used. |
| Series | `sku`, `store`, `measurement` specify a series and its exact unit within the enclosing scope. |
| ForecastRow | `scope`, `snapshot_id`, `series`, `target`, `day`, `lead` identify a grid cell. `state`, `reason?` retain provided, missing, closed, unranged, quarantined, failed or unsupported semantics. `p10?`, `p50?`, `p90?` are ordered native quantiles with values only in provided rows. |
| Snapshot | `snapshot_id`, `attempt`, `version`, `rows_sha256`, `series`, `rows` retain immutable slot/attempt linkage, expected series grid and ordered native row identity. Publishing is deferred. |
| Cohort | `version`, `origin` and ordered `series` define the fixed population. Each SKU–store must occur once and carry its exact measurement. |
| SnapshotReceipt | `snapshot_id`, `version`, `attempt_id`, `revision`, `cohort_sha256`, `rows_sha256` and `evidence_ref` bind independent synthetic content evidence to a known cohort and attempt. |
| ActualSelection | `state` identifies eligible, missing, immature, unproven or ineligible. `actual?` carries the independently selected known Sale revision, where present. Unproven rows cannot contribute a value. |
| Comparator | `scope`, `origin_id`, `series`, `target`, `day`, `lead` bind one matched cell. `kind` selects incumbent or seasonal naive. `version`, non-negative `value` and `vintage` carry exact counterpart provenance and verified visibility. |
| EvaluationPin | `version`, `view_id`, `snapshot_id` and `cohort_sha256` bind identity to frozen membership. `actuals_as_of`, `actual_policy`, `actual_inputs_sha256` and `actuals_sha256` pin the actual selection time, policy, admitted input receipts and expected outcomes for every cell. `comparator_kind`, `comparator_version`, `comparator_deadline` and `comparators` pin counterpart values and availability evidence; absence is derived from expected membership. `evidence_ref` identifies the separate evaluator fixture receipt. |
| EvaluationRow | `forecast`, `actual_state`, `actual?`, `comparator?`, `exclusion?` carry the matched forecast, independent actual result, counterpart and primary exclusion. Actual selection is still checked for absent forecast or comparator. |
| EvaluationView | `version`, `scope`, `view_id`, `snapshot_id`, `origin_id` pin the operational view.  `evidence` and `purpose` control use. `comparator_kind`, `comparator_version`, `comparator_deadline`, `comparators_sha256`, `cohort_sha256`, `actuals_as_of`, `actual_policy` and `actuals_sha256` must match independent evidence. The actual digest covers every key and selection in canonical sorted order. `expected`, `included`, `excluded`, `rows` preserve complete accounting with every native grid cell represented. |

The roll-up helper returns `coverage`, `expected`, `eligible`, `included`, optional `p50_point_sum` and optional `measurement`. These values are derived from verified native rows. This draft exposes no aggregate quantiles, revenue features, predictions from a fitted model or operational evaluation scores. Requirement mappings appear in the [canonical traceability matrix](../project/current/TRACEABILITY_MATRIX.md).

## Generated structural field inventory

| Record | Required fields (explicit null indicated by ?) |
|---|---|
| Scope | `workspace`, `track`, `source`, `release` |
| Vintage | `revision`, `published_at`, `proven_at?`, `received_at`, `revised_at`, `proof_ref?` |
| Span | `start`, `end?` |
| Manifest | `scope`, `entity`, `partition`, `version`, `sha256`, `record_count`, `evidence`, `purpose`, `authority`, `rights_ref`, `retention_ref`, `steward`, `scenario`, `expires_at`, `vintage` |
| Measurement | `scale`, `unit`, `unit_version`, `basis`, `fractional_actual` |
| Product | `scope`, `sku`, `category`, `measurement`, `validity`, `vintage` |
| Store | `scope`, `store`, `region`, `calendar`, `timezone`, `validity`, `vintage` |
| Assortment | `scope`, `sku`, `store`, `ranged`, `validity`, `vintage` |
| TradingDay | `scope`, `store`, `day`, `calendar`, `is_open`, `opens_at?`, `closes_at`, `vintage` |
| PricePromotion | `scope`, `sku`, `store`, `validity`, `kind`, `gbp_per_unit?`, `promotion`, `measurement`, `vintage` |
| Sale | `scope`, `sku`, `store`, `day`, `target`, `measurement`, `state`, `completed?`, `reconciled`, `mature_at?`, `vintage` |
| Adjustment | `scope`, `sku`, `store`, `event`, `day`, `kind`, `measurement`, `amount`, `vintage` |
| Stock | `scope`, `sku`, `store`, `day`, `state`, `window_start?`, `window_end?`, `expected_intervals?`, `observed_intervals?`, `available_intervals?`, `mask_ref?`, `vintage` |
| Origin | `scope`, `origin_id`, `cohort`, `timezone`, `day`, `scheduled_at`, `cutoff`, `deadline`, `target`, `calendar_policy` |
| Attempt | `origin`, `attempt_id`, `parent_id?`, `revision`, `kind`, `state`, `started_at`, `ready_at?`, `published_at?`, `visible_at?`, `visibility_ref?`, `failure_code?`, `terminal_at?`, `inputs_sha256`, `dataset_version`, `logic_version`, `config_version`, `actuals_version`, `last_closed_actual?` |
| Series | `sku`, `store`, `measurement` |
| ForecastRow | `scope`, `snapshot_id`, `series`, `target`, `day`, `lead`, `state`, `reason?`, `p10?`, `p50?`, `p90?` |
| Snapshot | `snapshot_id`, `attempt`, `version`, `rows_sha256`, `series`, `rows` |
| Cohort | `version`, `origin`, `series` |
| SnapshotReceipt | `snapshot_id`, `version`, `attempt_id`, `revision`, `cohort_sha256`, `rows_sha256`, `evidence_ref` |
| ActualSelection | `state`, `actual?` |
| Comparator | `scope`, `origin_id`, `series`, `target`, `day`, `lead`, `kind`, `version`, `value`, `vintage` |
| EvaluationPin | `version`, `view_id`, `snapshot_id`, `cohort_sha256`, `actuals_as_of`, `actual_policy`, `actual_inputs_sha256`, `actuals_sha256`, `comparator_kind`, `comparator_version`, `comparator_deadline`, `comparators`, `evidence_ref` |
| EvaluationRow | `forecast`, `actual_state`, `actual?`, `comparator?`, `exclusion?` |
| EvaluationView | `version`, `scope`, `view_id`, `snapshot_id`, `origin_id`, `evidence`, `purpose`, `comparator_kind`, `comparator_version`, `comparator_deadline`, `comparators_sha256`, `cohort_sha256`, `actuals_as_of`, `actual_policy`, `actuals_sha256`, `expected`, `included`, `excluded`, `rows` |
