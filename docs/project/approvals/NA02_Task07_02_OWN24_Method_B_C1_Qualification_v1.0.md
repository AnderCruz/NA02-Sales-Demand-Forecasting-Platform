# NA02 · Phase 07 · Task 07.02 · OWN-24

21 December 2026 · v1.0 · Project Owner decision and documentary qualification

## D07.02-R30 · Acceptance

The Project Owner accepted [OWN-23](NA02_Task07_02_OWN23_Single_Operator_Assessment_v1.0.md) and its independent review. DS-03 remains UCI Online Retail II, record 502, in the [source register](../current/DATA_SOURCE_REGISTER.md). The earlier reference to 352 is historical. The [pilot comparator](../current/NA02_Commercial_Pilot_Requirements_v0.1.md) applies as specified below. Prior records remain as issued.

## D07.02-R31 · Method B

**Approved for design only.** This separate Track A amendment sits alongside [plan v1.1](../current/NA02_Phase07_Plan_v1.1.md). It covers a single-operator, unblinded historical simulation for a separately qualified new source. The target is observed completed gross sales by item, store and local date in verified native units. No final assessment, independent evaluation, latent demand, causal, UK-market or commercial claims. No execution or amendment of DS-08.

- Fix the selection rule for 196 aligned dates before seeing outcomes. Use dates 1–140 for discovery and 141–196 for retrospective diagnostics. Cap prefix selection at 1,000 series. Freeze calendar, population, exclusions, denominators, comparators and update rules before outcome inspection.
- At each issue cut-off use only information then available. Exclude unfinished day 140 and late receipts from membership, features and fitting at the first origin. If day 140 is unfinished, at most 139 earlier dates remain in the block. If 140 complete observations are essential, record insufficient support unless earlier history is separately authorised. Never move targets. Allow newly mature observations only at later origins under the frozen policy.
- For origins 140, 147, 154, 161 and 168 the inclusive D+1 to D+28 windows are 141–168, 148–175, 155–182, 162–189 and 169–196. Report dependence across 140 pairs spanning 56 distinct dates per series. The 84 repeats support lead diagnostics without extending date coverage.
- At issue freeze the most recent eligible observation for each target weekday across all 28 leads. Flag unavailable references. Compare identical mature cells by lead. Report expected and matched counts, exclusions, MAE and signed bias Σ(forecast − actual) / Σactual. At zero total actuals report signed unit differences and counts. Empty matches are unscored. Preserve the approved horizon views and native quantile interfaces.
- Preserve the original 252-date protocol and its final 56 protected dates. Exclude protected material and supplier evaluation from operator access before receipt. Never reassign a protected or exposed period. Log exposure and exclude affected periods from every evidential claim. If none remain eligible, report no empirical evidence.

## D07.02-R32 · C1 qualification

The [OWN-24 evidence matrix](https://drive.google.com/file/d/1aj9-ORDqLLtBOhQEJELhZtungdNtbY5I/view) controls the documentary findings. C1 remains a candidate only. No C2 comparison or switch.

### Documented

[Jimmy Smith, Retail Transactions and Stocks Data, V1](https://data.mendeley.com/datasets/27x8mjm8k4/1), published 27 April 2026, DOI `10.17632/27x8mjm8k4.1`. The catalogue describes daily transactions, on-hand stock and a four-level hierarchy for a stratified sample of 40 stores and 2,326 SKUs in three divisions. CC BY 4.0 is declared. These are catalogue statements.

| Catalogue entry | Rounded display | Identity and limits |
|---|---|---|
| Retail Transactions and Stocks Data.zip | 11.8 MB | Expected ZIP SHA-256 `f65cb8ace7d2d7864986dde91ae658311cd334e5d6c742d3a9f9f8bfc9675480` |
| retail_inventory_ml_apl.csv | 95.4 MB | Catalogue link ID `6cdf316b-453e-482d-a9df-142262cfc6f6` |
| retail_sales_ml_apl.csv | 37.3 MB | Catalogue link ID `0f2e12a6-6110-4bda-b343-63a76234fa02` |

No observed digest, exact length, verified ZIP contents or CSV hash exists in NA02. The ZIP digest applies only to the ZIP. The [secondary study](https://comdem.org/index.php/comdem/article/download/19179/12854/82866) reports June 2025–April 2026. Its counts have different definitions. Adding 284,755 inventory records to 32,866 unmatched sales observations gives 317,621, which is 1,734 below 319,355. Neither this gap nor the 125,751 sales records and 123,928 sales-active observations identify the expected keys, a defect or a reconciliation rate.

### Unresolved before transfer

| Area | Required evidence |
|---|---|
| Purpose and scope | Establish provenance, authority over third-party fields and internal derivatives, privacy, confidentiality, retention and authorised disposition. Credit contributor, title, version, DOI and licence, preserve notices and identify modifications. No retention clock has started. Establish sector and geography before making relevance claims. |
| Delivery and integrity | The OWN-24 matrix records prior written permission for automated extraction as a requirement under Mendeley terms §3.5. Establish permission specific to the intended user-operated or automated method. Neither is cleared. Document approved hosts and redirects, exact bytes or an approved bounded alternative, expected ZIP identity, stop and quarantine rules, permitted members and expansion limits. |
| Selection and expected keys | Require selection dates, stratification, exclusions and evidence against survival or future-volume selection. Prefix selection cannot remove upstream look-ahead. Document stable mappings, store calendars, effective assortments and source completeness independent of activity. A missing transaction cannot identify a zero. |
| Measurement and time | Establish native units, completed sales, signs, returns, cancellations, voids, duplicates, stock timing and meaning. Specify business clock, close, cut-offs, arrival, maturity and revisions. A stock snapshot cannot prove availability hours. |
| Exposure | Establish that accessible material excludes protected records before receipt. Pre-register the freeze and restrict premature inspection of diagnostics. Log and exclude affected periods. |
| Compatibility and limits | Document an existing-reader plan covering encoding, delimiter, schema, safe archive handling, cumulative reservations, intermediates, reruns and stop rules. A synthetic Parquet qualification gives no CSV clearance. |

The [Iteration 02 record](../current/NA02_Task07_02_Corrective_Iteration_02_v1.0.md) attributes 37,228 reserved rows to the synthetic reader. Applicability to C1 is unresolved. If shared, at most 462,772 rows remain before other debits. Materialising 196,000 daily cells and two 140,000-row grids once would exceed that amount by 13,228. Even without carry-over only 24,000 would remain before intermediates or repeats. Reconcile scope and balance before a proposal. No reset or new allowance. Prefer bounded aggregation without dense grids. Count scans separately. Retain the 500,000 cumulative materialisation limit, 350,000,000 cumulative transfer bytes including unsuccessful attempts, 20 GiB physical free-space floor, 6 GiB RSS target, 8 GiB stop and €0 additional spend.

### Verifiable only after separate authorisation

Verify actual length, archive digest and membership, CSV identities, parsing, schema and conversions under the approved controls. Check key uniqueness, coverage, timing and reconciliation against the frozen expected population. Distinguish missing, verified zero, closed, unranged and stock-constrained cells. Measure matched paths and resource usage. All broad-claim thresholds remain unverified, including 95% reconciled expected keys, 500 eligible series, ten stores and five useful full-path origins. Inspection and study execution remain separate decisions.

## D07.02-R33 · HOLD

**HOLD for a bounded acquisition proposal.** No approved delivery method, defensible population or reconciled resource allocation exists. After independent review, the smallest decision is to retain HOLD until new documentary evidence addresses these prerequisites. Any future acquisition still requires independent review and explicit owner release.

Task 07.02 and Phase 07 remain In Development. DS-07 engineering remains closed. DS-08 and Track B remain on HOLD. All eight original criteria, five DS-08 gate results, eight deferrals and prior restrictions stand. AC07.02-08 remains Fail with 157 external members unverified and prior environment differences unresolved. No admission, execution, Task 07.03, Phase 08 or closure.

## Verified exchange references

| Record | SHA-256 |
|---|---|
| [NA02_Phase07_Task02_OWN24_C1_Documentary_Qualification_Codex_Start_v1.0.md](https://drive.google.com/file/d/1aj9-ORDqLLtBOhQEJELhZtungdNtbY5I/view) | `d9927ad3ec045cfc6fb7f0672bdddb40e927d47776a49d4124e9663c55267839` |
| [NA02_Phase07_Task02_OWN23_Independent_Review_v1.0.md](https://drive.google.com/file/d/1AcB8KjLSUUK0Jh6mHOn7fhQuENRaVlM7/view) | `80af4372986661ed59f58a8cc13ca915aab6cedcadaa6cd550f7b85793689e45` |
| [NA02_Phase07_Task02_OWN23_BC_Assessment_v1.0.md](https://drive.google.com/file/d/1BwJnqAdgOKGHfmXcLBaeQHznaCcrDV_Z/view) | `840627b38b7a93dc5c1f99fbb0f86a5f532c905699d78d79bd2ea358063102b3` |
| [NA02_Phase07_Task02_OWN23_Single_Operator_BC_Codex_Start_v1.0.md](https://drive.google.com/file/d/1cLUPq74JmgbEQoSWqwMdH8w7_WsVg7YS/view) | `c2b20351b25c36609c210017657b67060f308c565c09e9b2dfe9afb199b0347d` |
| [NA02_ChatGPT_Codex_Communication_Protocol_v1.0.md](https://drive.google.com/file/d/1R2RIkJa3WX5leweKUnKD9O8f1F4UVBHd/view) | `06553c7b02c6face195c253a748db5a4c1df546c2332392641de7b31ae19fda1` |
