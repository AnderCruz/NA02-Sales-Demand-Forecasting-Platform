# DS-08 field mapping to contract revision v0.2

9 December 2026 · Task 07.01 · Documentary mapping only

The publisher documents 19 fields. The candidate row grain is a dated store–product observation with hourly sequences attached to that row. Use city_id, store_id, product_id and dt as a proposed source key until uniqueness and scope are tested. The card lists types and descriptions. Field-level nullability, valid ranges, sentinels, actual physical types, revision and as-of availability are unverified for every field. The last column identifies later evidence needed. [Pinned publisher fields](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT/raw/01c3bb306415e09d3ccd2fe762f33eb3aeb2affd/README.md) · [Approved data dictionary](../../contracts/data-dictionary-v0.2.md)

| Publisher field and type | Grain, destination and conversion | Admission and proof still needed |
|---|---|---|
| city_id int64 | Warehouse hierarchy parent, candidate Store.region. Retain reversible source-local code. | Conditional. Verify nulls and sentinels, scope, mapping stability and hierarchy. City code supplies no timezone. |
| store_id int64 | Warehouse code, proposed Store.store and series store with a scoped city/store key. Use type- and length-framed opaque key encoding. | Conditional. Check cross-city collisions, renames, effective identity and locations. |
| management_group_id int64 | Product hierarchy root, qualified source lineage alongside Product.category. | Conditional. Verify nulls, code meaning, scope and revisions. |
| first_category_id int64 | First category level under management group, preserve qualified ancestry. | Conditional. Verify parent links, coverage and effective dates. |
| second_category_id int64 | Second category level, preserve full parent path. | Conditional. Verify reuse, gaps and conflicting mappings. |
| third_category_id int64 | Deepest published category, candidate Product.category via qualified hierarchy. | Conditional. Verify taxonomy version and no late hierarchy leakage. |
| product_id int64 | Leaf product code, candidate Product.sku and Series.sku. Keep opaque scope and reversible lineage. | Conditional. Verify ID scope, reuse, product and pack identity across dates and stores, and missing mappings. |
| dt string | Candidate local business date for TradingDay.day, Sale.day and Stock.day. Parse under a validated explicit date policy. | Conditional. Exact format and range, timezone, midnight/overnight boundary, closures and maturity unverified. |
| sale_amount float64 | Daily sales after a publisher coefficient. Candidate benchmark-normalised observed sales, with a separately approved target identity, release-scoped Measurement basis and deterministic admissible Decimal conversion. | Conditional. Verify gross/returns definition, coefficient scope and dependency on later outcomes, units, finite/non-negative values, nulls, zero coverage and precision. Quarantine out-of-envelope values. |
| hours_sale sequence of float64 | Hourly normalised sales, restricted steward diagnostics for possible reconciliation with daily totals. | Conditional for diagnostics. Verify array lengths, local hour alignment, masks, rounding, and sum correspondence; never use target-day arrays as features. |
| stock_hour6_22_cnt int32 | Count of out-of-stock hours, documented between 06:00 and 22:00, candidate diagnostic for Stock. | Conditional. Verify whether end is included, trading window, unknown intervals and reconciliation with mask. Count zero does not establish full stock. |
| hours_stock_status sequence of int32 | Separate Stock state/window/expected, observed and available interval counts with mask reference. | Conditional. Confirm encoding and polarity, index/timezone, unknown sentinel, completeness and counts. Full or unavailable requires complete supporting evidence; partial differs from unknown. |
| discount float64 | Realised ratio, candidate retrospective promotion annotation. No GBP unit price. | Conditional for diagnostics, unavailable as a future feature. Verify coding, denominator, overlaps and distinct as-issued history before any PricePromotion plan mapping. |
| holiday_flag int32 | Dated calendar annotation. | Conditional for retrospective use. Validate coding, region and issue dates. A flag does not establish opening status or imply a UK calendar. |
| activity_flag int32 | Dated activity annotation, possible realised promotion. | Conditional for diagnostics. Validate semantics, effective periods and issue/revision evidence before plan use. |
| precpt float64 | Total precipitation, candidate realised context; no active v0.2 destination. | Unavailable as future-known. Verify units, rights, time window and issued forecast vintages first. |
| avg_temperature float64 | Mean temperature, possible realised context. | Unavailable as future-known. Unit, site alignment, window and publication unknown. |
| avg_humidity float64 | Mean humidity, possible realised context. | Unavailable as future-known. Scale, aggregation, spatial join and timestamp unknown. |
| avg_wind_level float64 | Mean wind force, possible realised context. | Unavailable as future-known. Scale, interval, locality and availability unknown. |

Forecast output stays daily SKU–store, leads 1–28, Day H versus Days 1–H at 7/14/28 and native P10/P50/P90. Benchmark-normalised observations have a distinct measurement namespace. Do not pool them with physical units, infer latent demand or claim UK representativeness. A future approved conversion records source dtype, precision, coefficient assumptions and rejected counts. It does not silently round, coerce or reconstruct physical units.

## Other mappings and gaps

| v0.2 responsibility | Disposition |
|---|---|
| Scope, Manifest and source release | Metadata supports a release namespace, object identity and expected raw hash. An authorised receipt would record actual length/hash, offset-aware local receipt time, rights, expiry, custody and adapter version. A canonical ordered-row digest is separate. Executable v0.2 admission permits DS-07 only. DS-08 requires a separately agreed profile or compatible adapter boundary, with no edits to approved contracts in Task 07.01. |
| Vintage, maturity and correction history | Unavailable upstream row publication, proven availability, revisions, close and maturity timestamps. Object date and local receipt cannot serve as historical availability. Withhold issue-time claims. Any approved conservative-lag retrospective analysis must remain separate and caveated. |
| Effective Store, Product, Assortment and TradingDay | Available coded hierarchy alone gives no effective master, range dates, timezone, opening hours, store exceptions or discontinuations. Require authoritative evidence or mark unsupported/unknown. |
| Zero, missing, invalid, closed and unranged | Build an independently reconciled expected spine before recording known zero. A mature, ranged observation at zero after trading close can still be censored. A missing row, null, invalid value, unknown mask, closure or unranged product remains separate. Do not create zeros or availability from absence. |
| Adjustment | No returns, voids or cancellation ledger. Verify whether observed quantity excludes or nets these adjustments. Preserve gross target semantics and withhold admission until the selected benchmark target is approved. |
| Measurement, stock and future covariates | Pack version, physical selling units, coefficients and stock completeness require separate evidence. Price currency, actual prices, as-issued promotions and as-issued weather are unavailable in the documented release. |
| Origin, Attempt, ForecastRow, Snapshot, EvaluationPin and comparator | These are NA02 records. DS-08 supplies no operational origin, publication, comparator membership or retailer incumbent. A retrospective evaluation must remain separate from on-time evidence. |
| Provider eval and internal holdout | Provider eval is a prohibited object. The internal final block is a separate restricted population inside any later authorised train file. Neither enters discovery or model selection. |

A future adapter would parse a verified local original into restricted source-native staging, keep exact lineage, project approved fields and emit typed records only after permitted scope, key, measurement, calendar and time checks. Record redacted quarantine reasons and independent content hashes. This task did not implement or run an adapter. [Acquisition proposal](NA02_DS08_Acquisition_and_Dependency_Plan_v1.0.md) · [Holdout protocol](NA02_DS08_Cohort_and_Holdout_Protocol_v1.0.md)
