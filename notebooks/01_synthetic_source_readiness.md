# Notebook 01 · Synthetic source readiness

**Question.** When a store reports zero sales, what evidence should a planner check before changing an order?

Open `01_synthetic_source_readiness.ipynb` from the repository root or its notebooks directory. Follow the project notebook README and choose the verified NA02 Python 3.12 environment in VS Code on WSL. Verify the actual interpreter and approved local kernel first. Restart the kernel, run all seven code cells in order and compare both input and result digests with the OWN-40 receipt. Allow the output of each cell to finish. Keep the source free of saved outputs and counters. Work on an isolated copy for execution. No installation or external file is needed.

## Fixture specification

The deterministic Track A fixture `ds-07/readiness-v1` uses rule `prior-mature-v1` and contracts v0.2. The contract fixture policy remains `own-11`. OWN-40 authorises this exercise. All timestamps use the invented UTC clock. Review at day 197 allows all 398 partitions to be checked. The two historical views filter manifests and rows independently through the contract API.

| Component | Frozen value |
|---|---|
| Expected population | 196 dates from 1 January 2024 × stores A, B × SKUs 1, 2, 3 in that order. One row per key, 1,176 per view. |
| Target | `gross-observed-sales-v1` in integral 500 g packs. Return amounts appear separately. No netting or imputation. |
| Masters | Products, stores, half-open assortment spans and operating calendar issued on day 0 at 06:00. A closes on day 126. B / 2 leaves the assortment for day 128 only. |
| Ordinary day | 08:00–20:00 trading, twelve hourly intervals, stock receipt at 21:00. Sales mature at 21:00 with receipt at 22:00. Gross packs equal 2 plus zero-based series index plus Monday-based weekday index. |
| Exceptions | B / 3 explicitly missing on day 130. Day 133 gross packs in series order are 0, 6, 12, 9, 0, 3. The separate return on A / 2 is two. The available stock hours are 12, 12, unknown, 12, 0, 4. |
| Information boundary | Day 140 and day 147 at 06:00. B / 1 on day 133 is published at 22:00 but received in its own partition on day 143 at 09:00. No later receipt is visible in the first view. |
| Failure checks | Separate test inputs cover key duplication, invalid units, tampering, future changes and truncation. They never enter the published panel. |

## How to read the review CSVs

`n` is the one-based trading date index. `source` records the reported state. `evidence` records the selection decision. `reason` separates a declared missing value from an absent receipt. `gross` is present only for eligible sales. `stock`, `intervals` and `constrained` describe independent inventory evidence. An empty constraint means unknown or inapplicable. `received` is the visible sales receipt timestamp. `returned` appears only for a separate return. Blank quantities stay blank. The day-140 and day-147 tables overlap and must never be stacked as distinct sales.

The views are illustrations for engineering review. Exclude them from source admission, benchmark runs, model training and operational claims.
