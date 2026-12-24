# NA02 Evidence Log

**Revision** 1.2 · **Date** 2026-12-08 · **Phase** 05 · **Activity** Finalisation

## Phase 01 evidence retained

Access dates use the Project Owner’s conversation date. External items are primary publisher or author material unless identified as a verification gap. A page view evidences its contents. It does not independently establish vendor effectiveness, legal suitability for a specific retailer, successful ingestion or approval to use a dataset.

## Controlled inputs and environment

All nine supplied Markdown files were read in full. Working copies displayed suffixes in several uploaded filenames. The logical governing names and scope in the launch prompt were used. Hashes are SHA-256 of the supplied bytes, also verified against the final attachment copies.

| ID | Input and role | SHA-256 or authority / actual result |
|---|---|---|
| IN-01 | NEDS_v1.1.md · version 1.1 mandatory standard | `e2b165a04a1213c2367968cc8938fafadfab27fa19bdd4570b84a918606a025c` |
| IN-02 | NA02_Master_Prompt.md · project scope, sequence, estimates and §7 launch rules | `8d120393e2f21e40e596738774432b286261dc1a0009bf3e4a3d0b6ded821060` |
| IN-03 | NEDS_Accelerated_Development_Protocol_v1.0(1).md · v1.0, dated 2026-12-07, approvals §7 | `9f18512dfe2a2816830c526b8b22734bca07e9a9d1c632f0620faee7fa4f348f` |
| IN-04 | CHAT_WORK_CODEX_HANDOVER_PROTOCOL(2).md · v1.0, dated 2026-12-07 | `73dd5e9d4f3da357f5928a29564306db87ab057b382184be448d9210cde74edd` |
| IN-05 | MASTER_WORK_INSTRUCTIONS(1).md · v1.0, dated 2026-12-07 | `495c36c23d32a85d41b7d23004d6186a4e8885800ebfa541f265d2ccbb9dbf97` |
| IN-06 | NA02_PHASE_01_WORK_START(1).md · exclusive task and output list | `9fc2b4fc89b307e520f37466aace70c885d134fd53e9c1d8777a0ac01f7dea18` |
| IN-07 | PROJECT_STATUS(1).md · rev 0.1 starter baseline, all phases Planned | `a76010a1dcb79aa6562a67a6b2995156a49ad4c79d71ef57bc346d941ea607f4` |
| IN-08 | START_HERE.md · starter kit guide v1.0 | `42b021c5ee3229c7bc8aa9974512919e519446ed8ddb94312dfab84810087393` |
| IN-09 | AGENTS(1).md · future repository instruction template | `66ec246579d71ace9388dc7d495cbe67204dc7f6648844e8f0b6c74dd755f450` |
| IN-10 | Project Owner’s current task message and ADP §7 | 2026-12-07. Methodology confirmed and Task 01 authorised. No owner phase closure or domain decision observed. |
| ENV-01 | Work staging environment | `uname -s` Linux, `bash --version` Bash 5.2.37, `python3 --version` Python 3.12.16, and `git --version` Git 2.56.1. Each executed successfully before `git status --short` returned exit 128 with “not a git repository”. Work staging is pre-repository. No inference about the future local VS Code environment. |

Standalone prior decision, ADR and handover records were absent from the supplied input set. **IN-03** is the carried-forward source for the governance approvals. The current handover covers the performed work.

## External claims and source verification

| ID | Source and date context | Actual verification and constraint |
|---|---|---|
| EXT-01 | [ONS Retail sales, Great Britain, October 2026](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/bulletins/retailsales/october2026), released 2026-11-20, accessed 2026-12-07 | Verified 0.7% October all-retail volume rise and food-store increase, including retailer reports of long-life items. Provisional and aggregate, not regional UK SKU demand. |
| EXT-02 | [WRAP retail and wholesale food waste](https://businessofrecycling.wrap.ngo/recycling-guide/retail-and-wholesale/why-your-retail-business-needs-to-recycle/the-benefits-of-reducing-food-waste-in-retail-and-wholesale-businesses), accessed 2026-12-07 | Verified guidance, waste problem and roadmap. Historic source totals and retailer-specific attributable savings are distinct. |
| EXT-03 | [RELEX grocery](https://www.relexsolutions.com/industries/retail/grocery/) and [Booths announcement](https://www.relexsolutions.com/news/booths-expands-with-relex-to-strengthen-fresh-food-operations-across-stores/) dated 2026-05-20, both accessed 2026-12-07 | Confirmed the vendor’s advertised suite and reported Northern England relationship and scope extension. No price, comparative accuracy or independent outcomes established. |
| EXT-04 | [Blue Yonder Demand & Data Services](https://blueyonder.com/solutions/retail-planning/demand-and-data-services), accessed 2026-12-07 | Verified vendor advertises cloud-native retail forecasts, mixed inputs and risk-aware day-level outcomes. Product claims only. |
| EXT-05 | [ICO minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/), [ICO anonymisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/introduction-to-anonymisation/) and [Data Protection Act 2018 as at 2026-09-30](https://www.legislation.gov.uk/ukpga/2018/12/part/1/2026-09-30), accessed 2026-12-07 | Verified minimisation, anonymous/pseudonymous data distinctions and ICO’s notice that guidance is under review following the Data (Use and Access) Act. No individual processing or legal conformance assessment occurred. |
| EXT-06 | [Groceries Supply Code of Practice](https://www.gov.uk/government/publications/groceries-supply-code-of-practice/groceries-supply-code-of-practice), [GCA designation/scope](https://www.gov.uk/government/organisations/groceries-code-adjudicator/about) and [GCA 2018 best practice](https://www.gov.uk/government/publications/gca-forecasting-and-promotions-best-practice-statement/gca-best-practice-statementforecasting-and-promotions-including-taking-due-care-when-ordering-for-promotions), accessed 2026-12-07 | Verified paragraph 10 and role for covered designated-retailer/direct-supplier relationships. Pilot applicability and legal duties depend on the parties and workflow. |
| EXT-07 | [Kaggle M5 data page](https://www.kaggle.com/c/m5-forecasting-accuracy/data), [organiser guide index](https://github.com/Mcompetitions/M5-methods/blob/master/README.md?plain=1), [M5 design, author-hosted copy](https://www.researchgate.net/profile/Evangelos-Spiliotis/publication/351458556_The_M5_competition_Background_organization_and_implementation/links/60995f39a6fdccaebd2077db/The-M5-competition-Background-organization-and-implementation.pdf) and [M5 results](https://www.sciencedirect.com/science/article/pii/S0169207021001874), accessed 2026-12-07 | Organiser index/competition metadata and author abstracts support dataset purpose, Walmart geography and benchmark structure. Initial full-page opens on ScienceDirect returned internal errors. The indexed accuracy abstract and the full author-hosted design paper were subsequently retrieved. The latter confirmed the exact daily coverage. No dataset contents validated. |
| EXT-08 | [Kaggle M5 rules](https://www.kaggle.com/competitions/m5-forecasting-accuracy/rules), accessed 2026-12-07 | Direct open and search for competition data rules returned zero extractable lines. Organiser index did not verify authorised commercial use or redistribution. Rights and access unverified. **I-01**. |
| EXT-09 | [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online_retail%2Bii), donated 2019-09-20, and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en), accessed 2026-12-07 | Verified published coverage, schema, giftware context and stated licence. No sample or privacy re-identification test. |
| EXT-10 | [ONS Retail Sales Index tables](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/datasets/retailsalesindexreferencetables) and [methodology](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/methodologies/retailsalesindexrsiqmi), accessed 2026-12-07 | Verified collection geography, publication cadence, typical lag and aggregate measures. No workbook measurements or revision-vintage test. |
| EXT-11 | [ONS terms](https://www.ons.gov.uk/help/terms-conditions), accessed 2026-12-07 | Verified general OGL v3.0 reuse statement and limits/exceptions. Applicability to chosen releases remains a source-selection check. |
| EXT-12 | [GDS catalogue](https://www.api.gov.uk/gds/bank-holidays/) and [bank-holidays.json](https://www.gov.uk/bank-holidays.json), accessed 2026-12-07 | Browser index viewed public JSON structure, division and date-level sample. No archive-completeness, download or availability SLA test. |
| EXT-13 | [GOV.UK reuse and APIs](https://www.gov.uk/help/reuse-govuk-content), accessed 2026-12-07 | Official reuse guidance and API description retrieved. The directly linked National Archives licence page was unavailable through retrieval. Terms were scoped using GDS and ONS statements and remain to be pinned before source approval. |
| EXT-14 | [Weather DataHub Global Spot and site-specific overview](https://datahub.metoffice.gov.uk/docs/f/category/site-specific/overview), [getting started](https://datahub.metoffice.gov.uk/docs/getting-started) and [provider FAQ](https://datahub.metoffice.gov.uk/support/faqs), accessed 2026-12-07 | Reviewed API access, temporal granularity, issue-range caveats, quota mechanics and formats. Exact same-vintage archive suitability for NA02 not verified. |
| EXT-15 | [Weather DataHub pricing](https://datahub.metoffice.gov.uk/pricing/site-specific), [provider FAQ](https://datahub.metoffice.gov.uk/support/faqs) and [provider terms](https://www.metoffice.gov.uk/api/assets/file/met-office-weatherdatahub-terms-and-conditionspdf?prefix=assets), accessed 2026-12-07 | Verified published sample tiers and conditional commercial use from publisher documentation. No quote, selected tier, terms acceptance or permission to redistribute for NA02. |
| EXT-16 | Client and synthetic evidence gap, 2026-12-07 | No retailer extract, commercial partner data agreement, baseline snapshots, synthetic fixture, measured performance or observed ROI. **DS-01, DS-07** remain pending for their intended roles. |
| EXT-17 | [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, 3rd ed., time-series cross-validation](https://otexts.com/fpptr/tscv.html), accessed 2026-12-07 | Author source supports rolling forecast origins and multi-step evaluation. NA02 thresholds and examples are proposed. |

## Documentation verification

| ID | Check | Result, output and limitation |
|---|---|---|
| QA-01 | `python3 /tmp/na02_phase01_verify.py structure NA02_Phase01_Task01` and `sha256sum -c /tmp/na02-input-sha256.txt` | Final exits 0 and 0. Structural check found 12 files, 33 valid local Markdown links, 14 phases in both records, 10 planning elements, 9 matched criteria, 10 unique decisions, 22 NEDS sections, 31 evidence IDs and 7 source IDs. All nine input hashes matched. Two initial structure runs exited 1: the handover lacked a standalone revision field, then the verifier used a criterion pattern that omitted the requirement description. Both were corrected before the final run. |
| QA-02 | `python3 /tmp/na02_phase01_verify.py arithmetic NA02_Phase01_Task01` | Exit 0. Recalculated all three illustrative ROI rows, −30% sensitivity without realisable time, 3,250-unit annual break-even under the stated input mix and 8% relative WAPE example. These are arithmetic checks only. |
| QA-03 | Task-side review of Charter, plan and registers against launch prompt, plus publisher-to-claim spot checks | Pass for draft. Compared AC01–AC08 to the launch requirements, checked references and consistent statuses, and spot-checked ONS measure/geography, vendor/Booths claims, regulator applicability, UCI licence, M5 rights gap and Met Office horizon against publisher evidence. AC09 remains unverified. No software, model, ingestion or deployment tests ran. |

The verifier was a temporary documentation check in the Work workspace. It is outside the 12 controlled draft artefacts. The exact tested counts and arithmetic inputs are recorded above and in the Charter.

## Phase 01 gate evidence (2026-12-07)

| ID | Evidence | Result and limitation |
|---|---|---|
| TR-REVIEW-01 | [Technical review v1.0](NA02_Phase01_Technical_Review_v1.0.md) | Technical recommendation to accept; document and selective source review only. Historical record preserved. |
| OWN-01 | Project Owner message in Chat, 2026-12-07; verbatim statement in [closure record](NA02_Phase01_Closure_v1.0.md) | PO-NA02-001–007 and technical recommendations approved; Phase 02 authorised. No dataset, spend, implementation or deployment approval implied. |

## Phase 02 inputs, authorisation and environment

| ID | Date | Source or command | Actual evidence and limits |
|---|---|---|---|
| P02-IN-01 | 2026-12-07 | Supplied `NA02_Staging_Phase02_Ready_v1.1(1).zip`. `sha256sum 'upload/NA02_Staging_Phase02_Ready_v1.1(1).zip'`, exit 0. | SHA-256 `453ad61323f13e425471fc92dd41b4ee4ac6f913f1b067a582e6a8ef08d67ce3`. ZIP check reported no invalid members. The baseline contains 24 Markdown members under Current and 2 historical ZIPs under Archive. Only the Current members were extracted into working input. |
| P02-IN-02 | 2026-12-07 | Current governance, launch, Charter, closure, technical review and registers. | Status 0.3 and decision register 0.2 agree on Phase 01 Completed and authorised Phase 02 Planned. P02-QA-01 verifies the active NEDS, Master Prompt, ADP and handover protocol hashes against IN-01–04 and verifies critical baseline hashes below. |
| P02-IN-03 | 2026-12-07 | Project Owner’s current instruction to execute the Phase 02 launch. | Reaffirms OWN-01 and approval of PO-NA02-001–007 and TR-F01–TR-F06. Authorises Phase 02 Task 01 and requires explicit approval to start Phase 03. This instruction is distinct from future requirements or transition approval. |
| P02-ENV-01 | 2026-12-07 | `uname -s`, `bash --version`, `python3 --version`, `git --version`, `git status --short`. | Linux, Bash 5.2.37, Python 3.12.16 and Git 2.56.1, version commands exit 0. Git status exits 128 with “not a git repository”. No effect on document checks. Intended Phase 05 environment unverified. |

| Critical Current member | Observed SHA-256 |
|---|---|
| PROJECT_STATUS.md, 0.3 | `8325a13017ddc8a7b49ce4fde31d2449b6212f35eb1a8ec9ff6be3742a35a544` |
| DECISION_REGISTER.md, 0.2 | `901aef83f88a54e09823a7f467d7b8329d4abd3579717004e2a96fab315c225c` |
| NA02_Phase01_Closure_v1.0.md | `91f950a47ccbdc7c7a815afa869f0439ff6e9035d706678f440aed0e3ff0c046` |
| NA02_Phase01_Technical_Review_v1.0.md | `3ad45a4487eaa3f18c8025ad6c6cccf5375972a131b71d66bdbeb3b6bd21efde` |
| NA02_PHASE_02_WORK_START.md, 1.0 | `fec3a83be35820b4f1695f08669293a5134fc13f6fb42809ff7c22514a2ab2b1` |

## Phase 02 verification log

The command helper is a temporary documentation checker in the Work workspace. No product tests or live pilot checks ran. No external facts were added to the accepted Phase 01 evidence baseline. Controls, service levels and commercial thresholds introduced in Phase 02 are proposals to test.

| ID | Check or command | Result and limitations |
|---|---|---|
| P02-QA-01 | `python3 /tmp/na02_phase02_verify.py structure` | Exit 0. 24 Current input files, 9 input hash matches, 14 phase rows reconciled, 10 plan elements, 9 criteria, 7 approved decisions preserved verbatim, 6 TR conditions and 49 unique requirements mapped to 18 backlog items. |
| P02-QA-02 | `python3 /tmp/na02_phase02_verify.py examples` | Exit 0. Recalculated the 28-day path, day/window dates and DST case, gross sales/returns, full and partial roll-ups, WAPE/MAE/bias, zero denominators, paired gain and pinball losses. Specification examples only. |
| P02-QA-03 | Manual content review against Current, including launch, Charter, decisions, technical conditions and plan. | Pass for drafting criteria. Compared approved scope and TR due points, walked the normal, stale, missing, unsupported, repeat-run, denied-access and unmatched-comparator cases through the requirements, and reconciled scope, statuses, conditionals and evidence labels. Independent technical review and actual product behaviour are unverified. |
| P02-QA-04 | `python3 /tmp/na02_phase02_verify.py overlay` | Exit 0. Manifest yielded 6 additions and 9 replacements, with 15 retained baseline files. The simulated 30-file Current overlay resolved 149 relative Markdown links. All 24 extracted input files kept their original bytes. |
| P02-QA-05 | `python3 /tmp/na02_phase02_verify.py archive NA02_Phase02_Task01_Requirements_Pack_v0.1.zip` | Exit 0. ZIP has 16 Markdown members, CRC check passed and each member matches the validated staging bytes. The ZIP was rebuilt after logging evidence and the same check was repeated. |

## Phase 02 closure evidence

| ID | Evidence | Result and limitation |
|---|---|---|
| TR-REVIEW-02 | [Phase 02 technical review v1.0](NA02_Phase02_Technical_Review_v1.0.md) | Requirements-level GO recommendation; prior independent checks and limits are recorded in that report. |
| OWN-02 | Project Owner Ander, conversation date 2026-12-07 | Explicit approval of PO-NA02-008–013, TR2-F01–F05 and Phase 03 start. Verbatim statement in [closure](NA02_Phase02_Closure_v1.0.md). |
| P02-CLOSE-IN | Pending-review archive SHA-256 | `3e94850b204a7e481d4ce27b3a9cfffd0688bd1ef01a640d73a66e07395a22b4`. Input archive retained in Archive. |

No new external verification, product test, source approval or acquisition was performed for this administrative closure.

## Phase 03 input and execution evidence

| ID | Authority or check | Result and scope |
|---|---|---|
| P03-IN01 | Supplied NA02_Staging_Phase03_Ready_v1.2(1).zip. `sha256sum 'upload/NA02_Staging_Phase03_Ready_v1.2(1).zip'`; CRC via Python zipfile. | Exit 0. SHA-256 `77f22c6e2ba62354db2e453dc496406ee9516edab62b5e4ab40dc3892f7c9f71`. 33 Current documents used as sole operational baseline and 6 Archive members preserved as history. |
| P03-IN02 | Current [Phase 03 launch](NA02_PHASE_03_WORK_START.md), [Phase 02 closure](NA02_Phase02_Closure_v1.0.md) and [technical review](NA02_Phase02_Technical_Review_v1.0.md). | SHA-256 in same order `e86b0398bc5256cb21182e0f840886df52dedaf61b379714e33d51ba1342e329`, `b5863397b3a526533d15d9bab4c15d87da6adcd0fb5238bf9555f7317c701951`, `46ce051d715375b98afb4ab2afd787971da6a939c194dc61c66f3d82ecf151f2`. Current NEDS, Master Prompt, ADP and handover versions match the IN-01–IN-04 recorded SHA-256. |
| P03-IN03 | OWN-02 and Project Owner’s current task message, including scope and restrictions. | Phase 01/02 Completed, PO-NA02-001–013 and TR-F01–06/TR2-F01–F05 carried forward. Phase 03 Task 01 authorised. No approval of actual dataset acquisition/expenses, Phase 04 or final technology. |
| P03-ENV01 | Owner supplied read-only outputs for OS, kernel, lscpu, free, df, Python, NVIDIA-SMI, Git, Docker and uv, dated 2026-12-07 owner transcript. | Ubuntu 24.04.4 WSL2, i7-11800H, 8C/16T, 15 GiB RAM (12 GiB available) and 4 GiB swap, 854 GiB filesystem available, Python 3.12.3 and Git 2.43.0. RTX 3050 laptop GPU 4,096 MiB, Windows driver 581.57/CUDA 13.0 displayed. Docker/uv commands not found. Windows backing drive and installed ML runtime remain unverified. No owner-host execution by Work. |
| P03-ENV02 | Work workspace `pwd`, `python3 --version`, `git status --short`. | Local documentation workspace, independent of the owner’s environment. Work Python 3.12.16 and path inspection returned exit 0. Git status returned exit 128 because the staging directory is outside a repository. No new repository. |

## Phase 03 publisher evidence

Access date 2026-12-08 UTC. Detailed links for data and legal items are indexed in [source assessment](NA02_Data_Source_and_Rights_Assessment_v0.1.md); package and upstream links in [technology assessment](NA02_Technology_and_Compatibility_Assessment_v0.1.md). Publisher statements are distinguished from checked records, installed compatibility and legal advice. No sample or model weight was acquired.

| ID | Source or verification route | Actual outcome and gap |
|---|---|---|
| P03-D01 | Current Charter, PIL-02–06 and DS-01 register. | No named retailer, accessible endpoint, contract, matched forecast or authorised sample supplied. Hold. |
| P03-D02 | Official Kaggle [M5 rules](https://www.kaggle.com/competitions/m5-forecasting-accuracy/rules) and [data](https://www.kaggle.com/c/m5-forecasting-accuracy/data); [organiser repository](https://github.com/Mcompetitions/M5-methods) and authors’ design/results. | Direct rules/data retrieval gave zero extractable lines, confirmed inadequate. Organiser catalogue and author paper confirm sample design and scope, not a dataset licence. Rights unverified, M5 hold. |
| P03-D03 | [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online_retail%2Bii). | Confirmed country channel, historical coverage, fields, published licence, limits of UK-store relevance. No sample. |
| P03-D04 | [ONS reference tables](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/datasets/retailsalesindexreferencetables), ONS data/terms/QMI. | Monthly GB aggregate and general reuse terms. No SKU labels. |
| P03-D05 | [GDS API catalogue](https://www.api.gov.uk/gds/bank-holidays/) and [GOV.UK reuse guidance](https://www.gov.uk/help/reuse-govuk-content). | Catalogue, division/grain role and GOV.UK OGL reference verified. Direct National Archives licence page not retrievable through indexed open. No calendar payload sampled. |
| P03-D06 | [Global Spot](https://datahub.metoffice.gov.uk/docs/f/category/site-specific/overview), [pricing](https://datahub.metoffice.gov.uk/pricing/site-specific), [FAQs](https://datahub.metoffice.gov.uk/support/faqs) and provider terms. | Product-specific limits, data horizons, tariff and licence condition evidence. No approved forecast-archive, no calling keys or fees. |
| P03-D07 | Fixture proposal EX-01. | No fixtures generated or stored. Mechanics-only use if subsequently approved. |
| P03-D08 | [FreshRetailNet-LT original publisher card](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT), [file metadata](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT/tree/main/data), [20-F for operator context](https://www.sec.gov/Archives/edgar/data/1854545/000119312526174971/ddl-20251231.htm). | Documented schema, reported row counts, versions and CC BY 4.0 with commercial wording. No downloaded/scanned rows, exact usable history/locale per city and terms-of-use for wider project deployment remain subject to review. First attempted older SEC URL did not resolve; retrieved current registrant filing. |
| P03-D09 | [FreshRetailNet-50K original publisher card](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), files listing and [authors’ paper](https://arxiv.org/abs/2505.16319). | Reported 90-day train histories, forecast/split comparison methodology, sample size and declared CC BY 4.0. Exact migration and common periods remain unaudited. |
| P03-D10 | [Favorita 2017 rules](https://www.kaggle.com/competitions/favorita-grocery-sales-forecasting/rules), data page, indexed publisher listing and publisher comparison in FRN paper. | Data/rules direct open did not yield terms, and host snippets/paper do not grant rights. Role and unverified field/period gaps recorded. |
| P03-D11 | [Store Sales family-level data](https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data) and its own rules. | Family grain documented in indexed publisher synopsis, no direct rules body. Rights unverified. |
| P03-D12 | [UCI Sales Transactions Weekly](https://archive.ics.uci.edu/dataset/396/sales%2Btransactions%2Bdataset%2Bweekly). | 811 coded products and 52 weeks in documented file; CC BY 4.0 declared. Missing geography and store history. |
| P03-D13 | [Dominick’s provider instructions](https://www.chicagobooth.edu/research/kilts/research-data/dominicks). | Academic research only restriction and acknowledgement. Did not interpret as commercial permission. |
| P03-D14 | [Kaggle general terms route](https://www.kaggle.com/terms) and [official competition CLI docs](https://github.com/Kaggle/kaggle-cli/blob/main/docs/competitions.md). | Generic terms/rendering do not establish specific competition permissions. Docs give access workflow only. No credentials or attempts at downloads/acceptance. |
| P03-D15 | [Creative Commons BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en) and the cited original source cards. | Verified scope of licensed sharing and attribution conditions and limits. Separate review of residual rights and release scope. |
| P03-REG01 | [ICO minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/), ICO anonymisation/contracts/international transfers, DPA 2018 and GCA best practice/designation guidance indexed in the assessment. | Initial applicability and obligations questions, current ICO context. No pilot-specific determination, legal sign-off or compliance claim. |
| P03-T01 | Microsoft WSL, VS Code Remote WSL, Python venv/licence docs and Astral uv supported-platform/lock docs. | Guidance supports Linux-side workflow and per-project environments. No installation or resolver run. |
| P03-T02 | PyPI publisher registry for Pandas, Polars, DuckDB, PyArrow and Pandera, and DuckDB concurrency docs. | Reviewed release metadata, environment guidance and licences; DuckDB redirects followed to versioned documentation. |
| P03-T03 | StatsForecast, statsmodels, MLForecast, LightGBM, CatBoost and XGBoost release/vendor docs. | Version/license support reviewed. Optional and native dependencies require exact tag and actual solver/import checks. |
| P03-T04 | PyTorch CPU/CUDA official selection, NVIDIA CUDA on WSL, NeuralForecast publisher README, registry and dependency manifest. | Candidate families and documented compatibility found, direct Nixtla model API pages failed in this retrieval. Used upstream README/manifests as scope evidence. No optional DL runtime test. |
| P03-T05 | [Chronos-2 model card](https://huggingface.co/amazon/chronos-2) and [TimesFM 2.5 model card](https://huggingface.co/google/timesfm-2.5-200m-pytorch). | Both referenced weights’ cards display Apache-2.0. Actual overlap, release data obligations, and model/stack performance unverified. |
| P03-T06 | HierarchicalForecast, MLflow, FastAPI, Streamlit, Ruff and pytest official publisher registry. | Comparison only; 3.12 candidacy inferred from metadata, every installation/compatibility result remains unverified. |
| P03-T07 | [AWS Lightsail pricing](https://aws.amazon.com/lightsail/pricing/), Docker Desktop terms/WSL integration, GitHub-operated Actions billing/runner guidance. | Displayed illustrative hosting rates and subscription/runner context. No account/spend or offer/production price. |
| P03-T08 | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) and approved NFRs. | Target and planned test basis checked. Accessibility, security, recovery and load remain unmeasured. |
| P03-M01 | [Forecasting: Principles and Practice](https://otexts.com/fpp3/toolbox.html), M5 organiser methods guide and approved requirements. | Supports metric and temporal validation proposal. No model evidence. |

## Phase 03 verification log

The checker and package builder are temporary documentation tools and are outside the controlled delivery.

| ID | Command or review | Result and limitation |
|---|---|---|
| P03-QA01 | `python3 /tmp/na02_phase03_verify.py structure` | Exit 0. 33 Current inputs, eight hash checks, 14 phase rows in both control tables, ten NEDS elements, nine acceptance criteria, 13 approved decisions preserved, 11 technical conditions mapped, ten technical controls and 13 sources. |
| P03-QA02 | `python3 /tmp/na02_phase03_verify.py examples` | Exit 0. Verified declared dataset and workload arithmetic, storage/feature sizing, fold geometry, founder hour sums, target date/deadline cases, zero denominator and quantile loss examples. No observed system or model performance. |
| P03-QA03 | Manual content and scope review of the packet against launch, approved requirements and publisher evidence. | Pass for Task 01 documentation. Compared scope, all prior due conditions, input roles, source rights caveats, as-issued data and forecast/actual vintage rules with approved requirements; reconciled named TF controls and owner proposals to evidence and limitations. P03-AC09 remains unverified. |
| P03-QA04 | `python3 /tmp/na02_phase03_verify.py overlay` | Exit 0. Seven additions and nine replacements, 24 retained Current files, a 40-file simulated overlay and 216 relative Markdown links resolved. All 33 extracted base input files unchanged. |
| P03-QA05 | `python3 /tmp/na02_phase03_verify.py archive NA02_Phase03_Task01_Feasibility_Pack_v0.1.zip` | Exit 0. Seventeen Markdown members, unique logical paths, CRC and archive member bytes verified. Verification repeated after logging evidence and rebuilding the ZIP. |

## Phase 03 independent review and owner sign-off

| ID | Evidence | Outcome and limit |
|---|---|---|
| TR-REVIEW-03 | [Independent technical review v1.0](NA02_Phase03_Technical_Review_v1.0.md), 2026-12-08 | GO for conditional design, desk evidence only. Review findings and due points retained. |
| OWN-03 | Project Owner's explicit approval, 2026-12-08; verbatim in [closure](NA02_Phase03_Closure_v1.0.md) | PO-NA02-014–018 and TR3-F01–F05 approved with stated conditions. Phase 04 authorised. No actual data access, spending, binding architecture or release authorised. |
| P03-CLOSE-QA01 | Python archive and record checks at closure | See [closure packaging checks](NA02_Phase03_Closure_v1.0.md#packaging-checks). No product execution. |

## Phase 04 inputs, authority and verification boundary

| ID | Source or command | Result and limit |
|---|---|---|
| P04-IN01 | Supplied NA02_Staging_Phase04_Ready_v1.3(1).zip; SHA-256 and CRC. | SHA-256 `d406bb9b9515a8545eba9bd868a13067285e33a07788475010ab89232265991f`. 43 Current Markdown files and 10 Archive members. Prior archive entries retained as history; no historical versions used operationally. |
| P04-IN02 | [Phase 04 launch](NA02_PHASE_04_WORK_START.md), [Phase 03 closure](NA02_Phase03_Closure_v1.0.md), [Phase 03 review](NA02_Phase03_Technical_Review_v1.0.md). | SHA-256 in order `d8ea49a149d02c6bb57e1f7f9cf392d5945992a39f531ba78a5a81bc2ea5b1c4`, `578d67b97e295030bde60acef436ecd886363bfce7acde3f4e0dbe97a9a8ee54`, `3367add65643f2d6220776936a9d0745f4fce8a7ecfa49bebfb62a4e9a0c155b`. Verified governing IN-01–04 matches NEDS/Master Prompt/ADP/handover hashes. |
| P04-IN03 | OWN-03 and Project Owner current task, plus retained OWN-01/02. | Phase 04 design authorised. Preserve earlier 49 requirements, 18 domain decisions, governance, 16 conditions and all phases. No Phase 05 implementation or conditional scope authority. |
| P04-ENV01 | Owner-supplied Phase 03 read-only WSL diagnostics P03-ENV01. | Ubuntu 24.04.4, i7-11800H, 15 GiB WSL RAM, RTX 3050, 4 GiB VRAM and Python 3.12.3 reported. No new host check. Work `git status --short` produced no-repository message in Work staging. No inference about owner Git state. |

## Official reference checks for design

Access date 2026-12-08 UTC. These establish documentation constraints, not tested configuration or a claim of compliance.

| ID | Official references | Evidence used |
|---|---|---|
| P04-W01 | [SQLite transaction](https://sqlite.org/lang_transaction.html), [WAL](https://sqlite.org/wal.html), [synchronous](https://sqlite.org/pragma.html#pragma_synchronous), [backup](https://sqlite.org/backup.html), [Linux rename](https://man7.org/linux/man-pages/man2/rename.2.html), [fsync](https://man7.org/linux/man-pages/man2/fsync.2.html). | Reader/commit constraints, same-filesystem atomic name and file/directory durability, local backup approach. No WSL fault reproduction, FS/DB joint guarantee or measured durability. |
| P04-W02 | [DuckDB 2.0 concurrency](https://duckdb.org/docs/2.0/connect/concurrency) and [tuning](https://duckdb.org/docs/2.0/guides/performance/how_to_tune_workloads). | Read/write process constraints and conditional spill/joins. No implementation or throughput. |
| P04-W03 | [FastAPI first security steps](https://fastapi.tiangolo.com/tutorial/security/first-steps/), [Streamlit login](https://docs.streamlit.io/develop/api-reference/user/st.login), [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). | Auth alternatives and logical HTTP/problem envelope semantics. Endpoint versions, service integration and auth not exercised. |
| P04-W04 | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [OWASP API Security](https://api-security.owasp.org/editions/2023/en/0x11-t10/), [OWASP CSV Injection](https://owasp.org/www-community/attacks/CSV_Injection). | Critical accessibility workflow targets and scope/export defensive checks. CSV Cheat Sheet endpoint was unavailable; OWASP community article was retrieved. No security or accessibility proof. |
| P04-W05 | [Microsoft WSL filesystem guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems), [VS Code WSL](https://code.visualstudio.com/docs/remote/wsl), [venv](https://docs.python.org/3.12/library/venv.html), [uv locking](https://docs.astral.sh/uv/concepts/projects/sync/), [Python src layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/), [GitHub Secure use](https://docs.github.com/en/actions/reference/security/secure-use), [NVIDIA WSL](https://docs.nvidia.com/cuda/wsl-user-guide/index.html). | Linux filesystem and later workspace orientation, lock environment/CI restrictions, GPU optional. No installed tooling assessed locally here. |
| P04-W06 | [ICO data minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-data-protection-principles/data-minimisation/), [contracts](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/contracts/), [transfers](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/international-transfers/a-brief-guide-to-international-transfers/), [breaches](https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/), [GCA](https://www.gov.uk/government/publications/gca-forecasting-and-promotions-best-practice-statement/gca-best-practice-statementforecasting-and-promotions-including-taking-due-care-when-ordering-for-promotions). | Initial ICO direct minimisation retrieval failed; official indexed text returned on targeted search. Applicable design questions only, no retailer-specific legal basis, hosting permission or legal determination. |
| P04-W07 | [MLflow tracking](https://mlflow.org/docs/latest/ml/tracking/) and [AWS Lightsail pricing](https://aws.amazon.com/lightsail/pricing/). | Alternatives only and no account/provisioning; existing cost estimates retained. |
| P04-W08 | [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart) and [sequence diagram](https://mermaid.js.org/syntax/sequenceDiagram.html). | Edited diagram sources as Markdown. Work verification checks logical structure and edges, not rendering/execution. |

## Task 01 checks

Temporary checker in Work-only scratch. No product code, fixtures, host installation, actual data or deployed test executed by this work. No repository initialised. Commands below record exit codes after verification.

| ID | Actual check or review | Result |
|---|---|---|
| P04-QA01 | `python3 /tmp/na02_phase04_verify.py structure` | Exit 0. 43 Current inputs, eight hash checks, 14 phase rows in both controls, ten NEDS elements, nine gate criteria, 18 approved domain decisions, three governance decisions, 49 requirements mapped, ten feasibility controls, 16 exact original due points, eight Proposed ADRs and 20 planned tests. |
| P04-QA02 | `python3 /tmp/na02_phase04_verify.py diagrams` | Exit 0. Seven editable Mermaid source blocks checked for declared nodes/participants, references and structure. A visual rendering test was not executed. |
| P04-QA03 | Manual cross-check of design and logical worked scenarios, `python3 /tmp/na02_phase04_verify.py examples`. | Pass for design review in Work; Python examples exit 0. Checked calendar horizons, cutoff/deadline ordering, roll-up coverage, 28,000-row reference, conditional fold count and the logical publication visibility cases. Compared all rights, optional scope, recovery and owner-approval boundaries against Current. No application or infrastructure exercised. |
| P04-QA04 | `python3 /tmp/na02_phase04_verify.py overlay` | Exit 0. Nine additions, nine replacements and 34 retained Current files. 52-file simulated overlay and 419 relative links resolved; all 43 extracted inputs unchanged. |
| P04-QA05 | `python3 /tmp/na02_phase04_verify.py archive NA02_Phase04_Task01_Architecture_Pack_v0.1.zip` | Exit 0. Verified 19 distinct Markdown members, logical path set, CRC and exact member bytes. Rebuilt with final evidence and repeated archive verification. |

## Phase 04 closure and notebook governance

| ID | Evidence | Scope |
|---|---|---|
| TR-REVIEW-04 | [Independent technical review](NA02_Phase04_Technical_Review_v1.0.md) | Documentary review only. |
| OWN-04 | [Owner statement and closure](NA02_Phase04_Closure_v1.0.md) | Six decisions, eight ADRs, five review conditions and 05.01 only. |
| OWN-05 | [Owner statement](NA02_Phase04_Closure_v1.0.md), [notebook standard](NA_Notebook_Development_Standard_v1.0.md) | Approved supplement; no local implementation evidence. |

## Phase 05 inventory approval and migration evidence

| Evidence | Source | Result |
|---|---|---|
| OWN-06 | [Owner approval and Task 05.01 review and inventory](../approvals/NA02_Task05_02_Approval_and_Codex_Start_v1.0.md) | Task 05.01 Completed. TR5.1-F01–F05 and the central archive policy approved. Task 05.02 authorisation applies to NA02. |
| P05.02-ENV | [Handover and Git reconciliation](../approvals/NA02_Task05_02_Handover_v1.0.md) | Ubuntu WSL2, existing repository on `main`, stable index and HEAD, and a preserved project interpreter and dependency pins. |
| P05.02-ARCH | [Archive receipt](../approvals/NA02_Task05_02_Archive_Receipt_v1.0.md) | 139 archived files verified with SHA-256. The two byte versions of the 12 differing archive counterparts are preserved. |
| P05.02-MAP | [Migration hashes](../approvals/NA02_Task05_02_Migration_Hashes.tsv) and [Git reconciliation](../approvals/NA02_Task05_02_Git_Reconciliation.tsv) | Frozen bytes, destination hashes and prior Git paths are recorded. Source staging and tracked-item disposition remain deferred. |
| P05.02-VERIFY | [Handover verification record](../approvals/NA02_Task05_02_Handover_v1.0.md) | Relative link, scaffold syntax, ignore, diff and preservation evidence. The resolver lock, imports, lint, Pytest and notebook runs are outside this task. |

## Task 05.03 environment resolution and verification

| Evidence | Result |
|---|---|
| OWN-07 | Task 05.02 approved subject to successful evidence preflight. Task 05.03 and TR5.2-F01–F05 authorised. [Approval and review](../approvals/NA02_Task05_03_Approval_and_Codex_Start_v1.0.md) |
| P05.03-PRE | Revalidated 139 archive entries, 12 ZIP CRCs, 509 preflight relative file links, 30 ignore positives and seven exceptions. The prior Git index, historic originals and dependency inventory matched. |
| P05.03-LOCK | uv 0.13.13 resolved 45 records. Tested 42 compatible official wheels and the editable local package in a fresh isolated environment. The existing venv retained its 11 original distributions and gained 32 approved external dependencies plus `na02`. [Lock](../../../uv.lock) · [Wheel and package evidence](../approvals/NA02_Task05_03_Dependency_Evidence.tsv) |
| P05.03-RUNTIME | Editable import outside the checkout, native arithmetic and five native-loader checks passed. Pip consistency, Ruff and two Pytest tests passed. IPykernel used the NA02 interpreter, returned 42 and shut down cleanly. |
| P05.03-GATE | Windows C: physical backing confirmed. Git HEAD/index and archived requirements preserved. A concurrent change removed the final newline from the working requirements file and left all ten pins intact. Known full-diff exceptions remain. Task 05.04 requires explicit authorisation. [Commands, exits and remaining gates](../approvals/NA02_Task05_03_Handover_v1.0.md) |
| P05-IN00 | Incoming review archive SHA-256 `6dbb32b6a27a4d95dc96d61921c4cb34a0166895dc4a5d9ee5fa05f4669b587b` | Staging input; original archived unchanged. |

## Task 05.04 verification under OWN-08

| Evidence | Result |
|---|---|
| OWN-08 | Task 05.03 accepted following technical review. TR5.3-F01–F05 approved. Phase 05 remains In Development. |
| P05.04-ENV | Offline uv lock and both profile checks passed. Full scaffold suite, Ruff, pip, native smoke and the bounded kernel probe passed. |
| P05.04-PRESERVE | Reverified the 139-file OWN-06 snapshot, 40 Git archives and 62 metadata sidecars. Supplemental exact preservation recorded under OWN-08. |
| P05.04-INDEX | Exact reconciliation and selective staging evidence are recorded in the Task 05.04 handover. |

[OWN-08 approval](../approvals/NA02_Task05_04_Approval_and_Codex_Start_v1.0.md) · [Task 05.04 handover](../approvals/NA02_Task05_04_Handover_v1.0.md)

## Phase 05 finalisation under OWN-10

| Evidence | Result |
|---|---|
| OWN-09 | Task 05.04 and the exact initial baseline approved. The local receipt and independent review agree on the initial tree and commit. |
| OWN-10 | Initial commit verification accepted and bounded finalisation authorised. |
| P05-IDE | Pass — owner-reported IDE evidence. Interactive VS Code notebook used the NA02 project interpreter and returned 42. |
| P05-FIN-VERIFY | Offline lock, owner and isolated profile consistency, Ruff and two Pytest smoke tests passed. Fourteen README bootstrap cases passed with stubs. |
| P05-FIN-PRESERVE | Both archive snapshots, the recovery copy and ten deliberate working-tree differences matched their recorded hashes at preflight. The C: backing volume was above the binding 20 GiB floor. A read-only size breakdown was captured separately. |

[Approval, exact-source provenance and verification record](../approvals/NA02_Phase05_Finalisation_Record_v1.0.md)

## Phase 06 task 06.01

| ID | Evidence | Interpretation |
|---|---|---|
| P06-OWN | [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md) and [source/derivative provenance](../approvals/NA02_OWN-11_Provenance.tsv). | Project Owner accepted both local baselines, closed Phase 05 and authorised Task 06.01 and the bounded DS-07 fixture work. |
| P06-BASE | Local read-only reconstruction identified main, the approved HEAD and sole parent, the 85-path tree and matching index. Both archive receipts, 95 historical working-tree files, recovery and environment fingerprints and ten local variants matched the earlier evidence. | Verified locally at preflight. See the compact Task 06.01 technical review for exact commands, postflight and inventory. |
| P06-QA | [Versioned contract, field dictionary and schema](../../contracts/README.md), deterministic fixture tests and compact Task 06.01 execution and patch evidence. | Scope is schema and engineering validation. Independent review and the Project Owner gate remain pending. |

## Corrective Iteration 02 evidence

| ID | Evidence |
|---|---|
| P06-REVIEW | [OWN-12](../approvals/NA02_Task06_01_Corrective_Approval_Record_v1.0.md) accepts the review recommendations for correction. Independently projected v0.1 tree `eed12247de66ff6e3a2b6a843f45c4e9d1944684`; original source and review hashes recorded in [OWN-12 provenance](../approvals/NA02_OWN-12_Provenance.tsv). |
| P06-CORR | The v0.2 [schema and field evidence](../../contracts/README.md), reproduced v0.1 defects, v0.2 regressions, command logs and patch verification are indexed by the Corrective Iteration 02 technical review ZIP. Technical review and Project Owner acceptance are pending. |

## Task 06.01 acceptance evidence

| ID | Evidence | Disposition |
|---|---|---|
| P06-ACCEPT | [OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md) and [independent review and provenance](../approvals/NA02_Task06_01_Independent_Review_Provenance_v1.0.md). | Independent corrective review passed, and the Project Owner accepted AC06-01–08, v0.2 and TR6-F01–F05 for synthetic engineering. The exact reviewed candidate and approved delta are verified separately in the local commit receipt. |

## Phase 07 documentary evidence

| ID | Evidence | Disposition |
|---|---|---|
| P07-OWN | [OWN-14](../approvals/NA02_Phase06_Closure_and_Phase07_Approval_v1.0.md) and matching 111-path local preflight and prior review evidence. | Phase 06 Completed in synthetic scope. 07.01 authorised. |
| P07-DS08 | [DS-08 qualification](NA02_DS08_Source_Qualification_v1.0.md), pinned listing/card receipts and [field mapping](NA02_DS08_Contract_Mapping_v1.0.md). | Metadata only. Exact train object and integrity expectation established. Actual fitness and outstanding rights questions remain open. |
| P07-PLAN | [Cohort and holdout protocol](NA02_DS08_Cohort_and_Holdout_Protocol_v1.0.md) and [acquisition and reader plan](NA02_DS08_Acquisition_and_Dependency_Plan_v1.0.md). | HOLD for acquisition; proposed tests and owner decisions. |
| P07-CHECK | Local verification and compact Task 07.01 package. | Offline QA, preservation and documentary evidence. Independent review pending. |

## Task 07.02 evidence

| ID | Evidence |
|---|---|
| P07-02-OWN | [OWN-15](../approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md), prior review and verified predecessor path identities. |
| P07-02-GATES | [DS-08 transfer gates](NA02_DS08_Transfer_Gates_v1.0.md), publisher and wheel identification, synthetic access probes and separate reader. |
| P07-02-VERIFY | Task 07.02 technical review package contains full commands, outcomes, provenance, resource readings, patch and scope-preservation evidence. Real dataset bytes received remain zero. |

## Task 07.02 · Corrective Iteration 01 · 21 December 2026

| ID | Evidence |
|---|---|
| P07-C1-OWN | [OWN-16](../approvals/NA02_Task07_02_OWN16_Corrective_Approval_v1.0.md) and preserved original review. |
| P07-C1-LOCAL | R01–R02 in the [corrective handover](NA02_Task07_02_Corrective_Iteration_01_v1.0.md). Separate recovery and successful offline checks. Custody failed. |
| P07-C1-DOC | Pinned documentation and listing matched, 5,488 response bytes. No real object requests. |
| P07-C1-QA | 163 passed, 38 focused subset, reader and scale checks, Ruff, pip, offline lock and sync, v0.2 output comparisons. See the corrective review ZIP for commands, measurements and projection. |

## Task 07.02 · Corrective Iteration 02 · 21 December 2026

| Evidence | Scope |
|---|---|
| P07-C2-OWN | [OWN-17](../approvals/NA02_Task07_02_OWN17_Corrective_Approval_v1.0.md) and predecessor identities. |
| P07-C2-LOCAL | Separate README delta, unchanged index, lock, local variants and environments. The 139 and 18 external entries remain unavailable. |
| P07-C2-QA | [Iteration 02 handover](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) and review ZIP with counter and provenance reproductions, 196 local tests, offline checks, isolated scale, replay and command evidence. |
| P07-C2-SIM | [Retrospective proposal](NA02_DS08_Retrospective_Rehearsal_v1.0.md), frozen synthetic receipt and separate replay. No final labels. |

## Task 07.02 · OWN-18 · 21 December 2026

| Evidence | Provenance and finding |
|---|---|
| P07-18-OWN | [OWN-18](../approvals/NA02_Task07_02_OWN18_Acceptance_v1.0.md) and five verified exchange references. The independent addendum review matched 15 directly and reconciled A1, A2 and P3 by reference. The 196 earlier passes were not repeated. |
| P07-18-CUSTODY | Addendum B1 and B2 dated 9 and 21 December. The same development principal could restore access. No new probes. |
| P07-18-ARCHIVE | At 13:47 UTC−03:00 one read-only search checked exact snapshot directory names within the approved central NA02 archive, local historical archive and recovery copy. Central root unavailable, no matching set in the other two. No links followed. Original index SHA-256 values expected from P1 and P2 were `36b84957663be6c7d5b19a2f7c713a3a52eda8609fa6f2b63363884008142e63` and `2a0bc73e5b06bf4030dbebb53caf1ca57c2fa064ab90075a26e5f2b8949e5150`. Neither available for comparison. Preserve P3, P4 and P5. |
| P07-18-DOC | Addendum A1–A3 and C1. Reviewed public CC BY 4.0, Hub terms and Xet bridge documentation on 21 December. The [consolidated update](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) links the sources. No provider contact or data endpoint. |

## Task 07.02 · OWN-19 · 21 December 2026

| Evidence | Scope |
|---|---|
| P07-19-OWN | [OWN-19](../approvals/NA02_Task07_02_OWN19_DS07_Planning_Decision_v1.0.md) and four verified exchange references including the [accepted OWN-18 report](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md). The 196 local passes on 21 December are historical. |
| P07-19-PLAN | [Phase 07 plan v1.1](NA02_Phase07_Plan_v1.1.md) maps the existing DS-07 definitions and P06-CORR, P06-ACCEPT and P07-C2-QA evidence. Proposed counts are expectations from document and source inspection. The DS-08 reader and P07-C2-SIM rehearsal remain separate. |
| P07-19-HOLD | P07-18-CUSTODY, P07-18-DOC and P07-18-ARCHIVE carried forward. The successful 9 December result is historical. The 139 and 18 external members and earlier host differences remain unresolved. No search or test repeated. |

## Task 07.02 · OWN-20 · 21 December 2026

| Evidence | Scope and result |
|---|---|
| P07-20-OWN | [OWN-20](../approvals/NA02_Task07_02_OWN20_DS07_Integration_v1.0.md) accepted OWN-19 and [plan v1.1](NA02_Phase07_Plan_v1.1.md). Track A, OWN-11, DS-07 literal-v1, v0.2 engineering only. |
| P07-20-RUN | Valid, rejected duplicate and fresh-process replay in sequence. All three worker exits and the controller exit were 0. Two accepted runs each had 9 partitions, 46 records, 7 eligible manifests, one series and 28 leads. Separately frozen actual states covered all 28 cells. One included at lead 7, 27 missing and excluded primarily for absent comparator. No scoring. |
| P07-20-REFUSAL | DUPLICATE_PARTITION for the repeated initial sale. Zero accepted outputs in the rejected attempt. Prior receipt and metadata unchanged. Refusal record SHA-256 `639c8349aafa5c5a8cae3ed27573237c2885f53dfb91c55708af1dffb8e3f30b`. |
| P07-20-REPLAY | Thirteen canonical digests and all counts agreed. Stable evidence receipt SHA-256 `6921291467c5d443a4ee9c88c086d5a576e25efec5546e607096545ffc8c041c`, 2,660 bytes each. Separate process and resource records are retained locally. |
| P07-20-REVIEW | `NA02_Phase07_Task02_OWN20_DS07_Integration_Review_v1.0.md` contains the exact local evidence runner, portable commands, measured limits, source identities and results. Historical 196 passes retained without rerunning the suite. Independent review and separate owner decision pending. |

## Task 07.02 · OWN-21 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-21-ACCEPT | [OWN-21](../approvals/NA02_Task07_02_OWN21_DS07_Closure_v1.0.md) records the Project Owner’s acceptance of OWN-20 and the independent review. P07-20-RUN covered 28 daily leads for one synthetic series. Only D+7 had both an eligible actual and a timely comparator. P07-20-REFUSAL rejected the duplicate before output. P07-20-REPLAY matched all 13 digests in a fresh process. |
| P07-21-LIMIT | The reviewer reproduced the scenario with the same validators. Only the integrated DS-07 milestone is closed. No empirical, accuracy or commercial claim follows. The 196 prior passes remain historical. |
| P07-21-HANDOVER | Governance only. The [approval record](../approvals/NA02_Task07_02_OWN21_DS07_Closure_v1.0.md) identifies the exchange sources by SHA-256. No tests, demonstrations or replays were repeated. The single exchange receipt is `NA02_Phase07_Task02_OWN21_Governance_Receipt_v1.0.md`. |

## Task 07.02 · OWN-22 · 21 December 2026

| Reference | Evidence and boundary |
|---|---|
| P07-22-REVIEW | [OWN-22](../approvals/NA02_Task07_02_OWN22_DS08_Reassessment_v1.0.md) and all five referenced exchange records matched their recorded digests. The independent reviewer verified the OWN-21 receipt. Live Git preservation was reported by Codex. |
| P07-22-AC | The [transfer gates](NA02_DS08_Transfer_Gates_v1.0.md) and [OWN-18 questions](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) agree with the pinned metadata and unresolved issues. OWN-22 supplies public channels and unsent drafts. No provider contact or acquisition. |
| P07-22-B | OWN-22 clarifies the [rehearsal](NA02_DS08_Retrospective_Rehearsal_v1.0.md). Prevent final-period exposure before operator access and exclude exposed periods from any evidential claim. No protocol change. |
| P07-22-HANDOVER | `NA02_Phase07_Task02_OWN22_Consolidated_Review_v1.0.md` records the documentary reconciliation. No tests, demonstrations, replays, route probes or archive checks. |

## Task 07.02 · OWN-23 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-23-BC | [OWN-23](../approvals/NA02_Task07_02_OWN23_Single_Operator_Assessment_v1.0.md) reconciles the supplied research with the source register, evaluation definitions and prior controls. The instruction and review matched Drive SHA-256. All five cited digests matched exchange metadata. |
| P07-23-B | The [pilot rules](NA02_Commercial_Pilot_Requirements_v0.1.md) govern missing weekdays. The 196-date proposal omits final assessment. No changes to the 252-date protocol. |
| P07-23-C | Only UCI catalogue identities needed extra metadata verification. See [source register](DATA_SOURCE_REGISTER.md). C1 sampling and reconciliation remain unverified. No dataset access. |
| P07-23-REVIEW | `NA02_Phase07_Task02_OWN23_BC_Assessment_v1.0.md` is the sole review record. No repeated investigation, execution or adoption. |

## Task 07.02 · OWN-24 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-24-OWN | [OWN-24](../approvals/NA02_Task07_02_OWN24_Method_B_C1_Qualification_v1.0.md) and all four cited exchange digests matched. The owner accepted the independent review of OWN-23. |
| P07-24-B | D07.02-R31 records the separate Method B design. Discovery dates do not guarantee completed observations. No first-target shift or protected-period reuse. |
| P07-24-C1 | D07.02-R32 separates documented facts, pre-transfer blockers and checks requiring later authority. [Iteration 02](NA02_Task07_02_Corrective_Iteration_02_v1.0.md) documents 37,228 synthetic reader reservations. Their applicability to C1 remains unresolved. |
| P07-24-HOLD | `NA02_Phase07_Task02_OWN24_C1_Documentary_Qualification_v1.0.md` · HOLD. No real data, probes, tests, execution or expenditure. |

## Task 07.02 · OWN-25 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-25-OWN | [OWN-25](../approvals/NA02_Task07_02_OWN25_C1_Manual_Plan_v1.0.md) and the seven cited exchange checksums matched. OWN-24 and the independent review were accepted. |
| P07-25-ROWS | 2026-12-21T16:35:56-03:00 · Read-only inspection of the DS-08 synthetic pair. Opening 18,614 plus 36 positive entries totalling 18,614. Matching receipts and stable journals. Historical and live balances agree at 37,228 reserved and 462,772 remaining. No debit. |
| P07-25-PLAN | The V1 ZIP plan lacks demonstrated permissions, redirect and cumulative byte controls, pre-receipt protections and scientific support. No live check of delivery. |
| P07-25-REVIEW | `NA02_Phase07_Task02_OWN25_Consolidated_Review_v1.0.md` · Single official handover. Draft reviewed internally. No message sent or data received. |

## Task 07.02 · OWN-26 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-26-OWN | [OWN-26](../approvals/NA02_Task07_02_OWN26_C1_Contact_and_Manual_Access_v1.0.md) and five cited exchange digests matched. No material change apparent in the retained usage evidence. |
| P07-26-PLAN | P07-25-ROWS remains a dated DS-08 observation. No new reconciliation, allocation, counter change or cross-source enforcement. |
| P07-26-ACCESS | The dated sources under D07.02-R40 distinguish repository support, contributor identity, version integrity, platform conditions and unresolved delivery controls. |
| P07-26-REVIEW | `NA02_Phase07_Task02_OWN26_Consolidated_Review_v1.0.md` · No contact, form interaction, data access or transfer probe. |

## Task 07.02 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-27-NOTICE | [OWN-27](https://drive.google.com/file/d/1e0mWjh_ThD5qRaHQ02DOHutTS2G85Cc4/view) · SHA-256 `ba6edb8bd074dfa5c9c1e63aa7d462d628e05ba5f719e7ce5917462dee0b3b98`. The two cited exchange digests matched. Acknowledgement only. |
| P07-28-PLAN | [OWN-28](https://drive.google.com/file/d/1vnr_ii9wEbzOVcRxiw9sYJFOThKSp4qF/view) · SHA-256 `b7758ae776f0f1b0447aecbe0cbdf1a5196d4ed94ae0b409eb896bb6611d2743`. All four identifiers matched the NA02 specification. No NA03 workspace or data access, new research or counter inspection. |
| P07-28-RECEIPT | `NA02_Phase07_Task02_OWN28_Governance_Receipt_v1.0.md` · One receipt for governance changes only. |

## Task 07.02 · OWN-29 · 21 December 2026

| Reference | Evidence and limits |
|---|---|
| P07-29-INPUT | [OWN-29 implementation package](https://drive.google.com/file/d/1cCjiH4wzhbuuJDS1RbXuWhBX_yazJA3P/view) · 13,462 bytes · SHA-256 `6cd5f43238ce3bb9862b85e97ececfd20865e68d0bbecd5793f00c72de4815a7`. Eight payload checksums and all five v0.2 references matched. |
| P07-29-CHECK | `src/na02/seasonal_naive.py`, `tests/contract/seasonal_cases.py` and `tests/contract/test_seasonal_naive.py` added. Ruff exited 1 on two I001 findings and B008. After local import layout and default constant fixes, Ruff, unittest and pytest exited 0. The same 16 cases passed under both runners. |
| P07-29-REPLAY | Seeds 17 and 89 · exit 0 each · 127,504 bytes each · identical SHA-256 `4f6850b1edf7101e50bed54a0cc90353d03864ae5ff457ae89fc7a051bbd46eb`. All 28 lead summaries matched. 118 matches among 128 eligible and 140 expected occurrences. Synthetic arithmetic and timing only. |
| P07-29-REVIEW | `NA02_Phase07_Task02_OWN29_Seasonal_Naive_Integration_Review_v1.0.md` · Single Drive handover with commands, digests, differences and limits. Await independent review. |

## OWN-31

21 December 2026 · Task 07.02 · Documentary reconciliation under NEDS v1.1, ADP v1.0 and NDS v1.0.

| Reference | Evidence and limits |
|---|---|
| P07-30-ACCEPT | [OWN-30](https://drive.google.com/file/d/1TyXgBlukS6cVAqRyg8_BS1ZOWEFxWfiX/view) · SHA-256 `4fb9eaa32282943deffb8133a811491d0f3199c67793604c9a5dfffda0c03052`. The three final file identities match the [independent review](https://drive.google.com/file/d/1R6m1jI_q2ruJGqgID1KwxVmfl4UcGtkC/view) · SHA-256 `6d99ad1154dbebdec3d9a5a47b358025e1ef18d35986615f54577436cf151262`. P07-29-REVIEW accepted within synthetic scope only. |
| P07-31-PLAN | [OWN-31](https://drive.google.com/file/d/1bWladP_UPVAdVxwddmu-VwQU6Yw8m5xE/view) · SHA-256 `c198fc92d7e19ee8cd4478cd0aaf9d02733fbbf4c0886cc291c1f54f77eef1e3`. Publisher statements and proposals reused as supplied. See the [pilot plan](NA02_PHASE_07_WORK_START.md#own-31) and [UCI 352](DATA_SOURCE_REGISTER.md#own-31). No payload, reader, counter or live capacity assessment. |
| P07-31-RECEIPT | `NA02_Phase07_Task02_OWN31_Documentary_Reconciliation_Receipt_v1.0.md` · One consolidated receipt for documentary review. No new tests or technical work. |

## OWN-32

22 December 2026 · Phase 07 · Task 07.02 · [OWN-32](DECISION_REGISTER.md#own-32) · NEDS v1.1, ADP v1.0 and NDS v1.0.

| Reference | Local evidence and limits |
|---|---|
| P07-32-OWN | [OWN-32](https://drive.google.com/file/d/1cVO5o8KypPKkreCytL2BndwmXjXsWw40/view) · SHA-256 `ed306b664d97cc19e131c9eebe313260e1da95d243d4fb1a34e7fbb244762592`. The [independent review](https://drive.google.com/file/d/1j9lgAJDztfEbfJ1Uf_XLEYaUXn_pSYcQ/view) · SHA-256 `6644e62b4dc9ae3c48c8f4236c9caa310bf238dc5afadd8a77e7ee4070512924` · cites the unchanged P07-31-PLAN and P07-31-RECEIPT. |
| P07-32-PACK | [synthetic review pack](https://drive.google.com/file/d/1Sgsp2TJdWgihIj9mdswRghBvmROwwmWI/view) · 17,661 bytes · SHA-256 `8cfbc6376fa04b0548f61bb8ee349c9484dfb416439c8439ee09af8c99fd74ec`. CRC, 12 members and 11 manifest hashes verified. Five modules under `tests/own32/`. Ruff passed after style edits in four copies. |
| P07-32-FOCUS | CPython 3.12.16 · 27/27 focused cases, exit 0. Accounting 11, invented reader and isolation 12, scoring 4. No historical suite or live state. |
| P07-32-REPLAY | Controller and both workers exited 0. Each result matches the reference, 4,639 bytes · SHA-256 `33d579c6ff6e3e1e1a194fad59b00196d04e6c096fa23c54cecfc5a868f8c847`. Each run visited 196,006 source rows and 70,000 pairs. The two runs charge 197,058 analytical rows across eight entries. |
| P07-32-LIMIT | The fixture assumes maturity on the issue day. Leads 7, 14, 21 and 28 use that day for 10,000 of 70,000 pairs per run. OWN-29 excludes the unfinished day. No claim of equivalent cut-offs or empirical performance. |
| P07-32-REVIEW | `NA02_Phase07_Task02_OWN32_Local_Synthetic_Integration_Review_v1.0.md` · One Drive report for independent review. |

## OWN-33

22 December 2026 · Phase 07 · Task 07.02 · [OWN-33](DECISION_REGISTER.md#own-33) under NEDS v1.1, ADP v1.0 and NDS v1.0.

| Reference | Local evidence and boundary |
|---|---|
| P07-33-OWN | [Decision](https://drive.google.com/file/d/1aMObV20vNfdC1Q4uDA2sJAdnscySMFgy/view) · SHA-256 `a0f8864eaf04c4e3a489736487390d284e5aa09f6b3edd03741dd565d69193e9`. [Independent review](https://drive.google.com/file/d/1lw-x0JAp2tT2kqIvM6-RqSMsiWVWkNCM/view) · SHA-256 `8d3f029814dd7142f2dec8698a92d106d99d9cbc187a45b9c73f115563e8aef6`. P07-32-REVIEW accepted within synthetic scope. |
| P07-33-PACK | [Corrections and RECEIPT.md](https://drive.google.com/file/d/1WOTQp3mujL_O0_zgOsy218XZgjkidXL0/view) · 35,618 bytes · SHA-256 `9e4a1d50e186452cced8e471bb0031a5dae437725071eb7d5049ff6f12dd38d5`. CRC, 15 members, 14 manifest entries and all five local OWN-32 identities verified. Original diff reconciled in memory. |
| P07-33-CHECK | Five additions under `tests/own33/`. Ruff passed after ten style corrections across four files. The same 49 focused cases passed as in the pack, comprising 17 accounting, 20 reader and 12 forecast or selection cases. The local OWN-29 lookup agreed in 700 synthetic comparisons. No historical suite. |
| P07-33-REPLAY | Two workers, 70,000 incremental comparisons each, 28 lead summaries and 201,058 simulated charges in total. Independent verifier passed. Both 4,689-byte results match SHA-256 `14ca4b61a42f8478b08896f3d5f7692773981d7992dfa6152b18003828b40a8f`. Strict audit `b8e681ae506c613a5de26511ca272ea79a26035dc01c5ea052174fd69e0774d6`. |
| P07-33-REVIEW | `NA02_Phase07_Task02_OWN33_Local_Synthetic_Corrections_Review_v1.0.md` · One Drive report for independent review with commands, local changes, resource comparison and remaining gates. |

## OWN-35

22 December 2026 · Task 07.02 · [OWN-34](DECISION_REGISTER.md#own-34) accepted and [OWN-35](DECISION_REGISTER.md#own-35) executed under NEDS v1.1, ADP v1.0, NDS v1.0 and communication protocol v1.0.

| Reference | Evidence and limits |
|---|---|
| P07-34-ACCEPT | [Receipt](https://drive.google.com/file/d/1ahd9qigLJSgLbFE7zfh040dUcKC4AWEp/view) · SHA-256 `215a55eb1e4f6b51c7f300c331c80572a2fc6057411ef58ed79844adc32d4305`. [Review](https://drive.google.com/file/d/1MRanovVobFOfwBgnqTYBBoEkfE7QazAT/view) · SHA-256 `3de55b73799e3ad4b327ee2d504eeb9ef4a0fda551a6b4575ab19514852f82eb`. Single HEAD consumed. All ten response fields unavailable in the capture. No replacement probe. |
| P07-35-OWN | [Owner instruction](https://drive.google.com/file/d/1WXgasxzJ96RDQIIHXIsV9epHYPEaLlTc/view) · SHA-256 `2f08510097ad3184da822c59ee131d3883fb620c186389ccb2851958701d9eb4`. Restricted to offline assessment, governance and the decision sheet. |
| P07-35-BYTES | P07-02-GATES, P07-C1-DOC, P07-C2-QA, subsequent authority and attempt records support zero observed dataset bytes at documented checkpoints. Coverage outside those executions and single-use enforcement remain unproven. The 24,944,619-byte wheel exhausted its separate allowance. No counter calls. |
| P07-35-SPACE | At 14:09 UTC the named pre-edit inventory occupied 1,571,393,536 allocated bytes across 58,844 distinct identities including directories and links. The earlier 21-file subtotal overlaps this measurement. Physical free space exceeded the floor. Unmeasured retention, future overhead and private custody remain open. |
| P07-35-REVIEW | `NA02_Phase07_Task02_OWN35_Offline_Decision_Receipt_v1.0.md` · One redacted decision sheet for independent review. No source contact, suite rerun or technical change. |

## OWN-36

22 December 2026 · Task 07.02 · [Decision](DECISION_REGISTER.md#own-36) · NEDS v1.1, ADP v1.0, NDS v1.0 and communication protocol v1.0. Digests below use SHA-256.

| Reference | Evidence and limits |
|---|---|
| P07-36-ACCEPT | The owner accepted the [selected OWN-35 receipt](https://drive.google.com/file/d/1XUBXP2xmxfQ2D-li6Xlrjf7jB97stbQ0/view) `116409dfa01d24893ba50005ff7236b25dd8c70a0585492eb5abb3d8a14bbe73` and [review](https://drive.google.com/file/d/1RKvahhPEK7pSM0nI-IOt66fOPe_XjhBJ/view) `47aa389601714eee41828a9cdca9a7e626db2a9d88a25c26f6f9a9995a67eac8`. Same-name duplicate retained and excluded from the evidence count. |
| P07-36-POLICY | [OWN-36](https://drive.google.com/file/d/1C1DFqqSpSx99wdo6MdF86sXTs8hXlQHJ/view) `89e9c48c0c4891ff866a260779fcdce413075ea3a62e520f65d3fda78eb750f0`. Separate prospective planning only. Historical exposure remains unknown. No ledger access. |
| P07-36-LOCAL | [Offline controls](https://drive.google.com/file/d/130FTIxg2O137Xy_GaqqaxHfjvQbvaEns/view) · 10,175 bytes · `f5a493040b13ae46afcce7193cfcfff05cdb88d5bbc157d89ec8cd75ca9fcc93`. Five regular members, CRC and four hashes passed. Linux CPython 3.12.16, one isolated `-I -B -S` run, exit 0. Both comparisons passed. Result 6,200 bytes · `8ab5ba4d4a868cbbb581edb69faa24ebeba268e1649e764f4430064e967f629c`. All 50 checks passed, including the counterexamples. No independent witness or transport guarantee. |
| P07-36-SPACE | Reused P07-35-SPACE. Synthetic workspace occupied 368,640 allocated bytes. Host available 783,347,101,696 bytes at 15:02 UTC, WSL available 961,087,664,128 at 15:01 UTC. Missing retention and host growth remain unbounded. The current context cannot write to the proposed parent. |
| P07-36-REVIEW | `NA02_Phase07_Task02_OWN36_Local_Decision_Receipt_v1.0.md` records the stage calculations, custody risks and open gates. Await independent review. |

## OWN-37

22 December 2026 · [R80–R83](DECISION_REGISTER.md#own-37) · Documentary comparison under NEDS v1.1, ADP v1.0, NDS v1.0 and communication protocol v1.0. All digests use SHA-256.

| Reference | Evidence and limits |
|---|---|
| P07-37-ACCEPT | [Instruction](https://drive.google.com/file/d/1r4Dbu3sKvUq_nK5ucIITmB3DsFFGBgqr/view) `906421c8dcde130073a6c34a41704e1f86f80b420b1533a6a1da9c16056220fb`. [Local receipt](https://drive.google.com/file/d/1d8MaNxc0XQBRSBDMUSVrHnPSIoSsoK_L/view) `b314e07d1f6ff148827f0069ebaad1042059798e2f085eab518bd67fb252078e` and [independent review](https://drive.google.com/file/d/1bQ35-bSZIYpBnVFPEDx3F_bqkc289pMB/view) `9af04ec251ab5615039d2e0757482af42469a50c5212f92d8063aafa6e7a9a99` accepted in synthetic scope. The frozen package identity agrees with P07-36-LOCAL. |
| P07-37-BODY | The retained 6,200-byte WSL result matches P07-36-LOCAL. Simulated excess of one byte with zero accepted. The [DS-08 runbook](NA02_DS08_Acquisition_and_Dependency_Plan_v1.0.md#future-bounded-runbook) proposes streaming and admission checks. No proven bound on in-flight or buffered arrivals before the first read or after a stop decision. |
| P07-37-GRANT | [F06](NA02_Task07_02_Corrective_Iteration_02_v1.0.md), [OWN-18](NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md) and P07-33-REPLAY support local controls over synthetic rows. The writer controls both records. No independently durable single-use grant is evidenced. Drive remains for communication only. |
| P07-37-REVIEW | `NA02_Phase07_Task02_OWN37_Local_Decision_Receipt_v1.0.md` · No material difference from the supervisor assessment. No reruns, live inspection, source contact or capacity refresh. Await independent review. |

## OWN-40

22 December 2026 · [Decisions](DECISION_REGISTER.md#own-40) · NEDS v1.1, ADP v1.0, NDS v1.0 and protocol v1.0. SHA-256 throughout.

| Reference | Evidence and limits |
|---|---|
| P07-38-CLOSE | [OWN-38](https://drive.google.com/file/d/1XAsCTnAEz6yrizjBP-OQ3lgqQ2RAHyv6/view) `3731a4848eb4bc744bc233fcf8462b6dd6205f7e352da790de9ff4bd6d9ea75e` accepts the [OWN-37 receipt](https://drive.google.com/file/d/1bW7Js9PUUKEY_rVVuu_wswGqBQXx53Z5/view) and [independent review](https://drive.google.com/file/d/1MX4XQBcsOPdhqzZUVD6fehPllIL2kq_e/view). Option A retained. |
| P07-40-PLAN | [Approved OWN-39](https://drive.google.com/file/d/1gWh7L5qD_VUHQvdZpFfTDbG9_NbwYquI/view) `4b40cfa881451584f9b4974e36b2d34730df43a142bd3e0741bfde4a4f59d5aa`. [OWN-40](https://drive.google.com/file/d/1s8QsSa2dLCxJ8ERocNV0YYbSgVRTrNe8/view) `1b5ee0703d6ef555ec1e9bad2720f9e1c65eabb1e5d24e6f9b03c377ab432ad7`. |
| P07-40-PACK | [Scientific package](https://drive.google.com/file/d/1sJQRKdSGErH13PM5iZhtWy5sncHmxCiV/view) `d0dd1d9cfed1c3fa753c5f8d8b725659946de827a1fb3c6efd573af02b2cb4e7`. 42,975 bytes, 16 regular members, CRCs, 15 manifest hashes and four local pins matched. |
| P07-40-QA | Verified CPython 3.12.16. Pytest 9.2.0 passed 19 focused cases. Ruff 0.17.6 initially flagged ISC004 and I001. Parenthesised SVG strings and expanded one import. Both syntax trees remained identical. Ruff passed. Independent module output matched all six reference hashes. |
| P07-40-NB | Private copy, fresh IPykernel 7.4.0, 16 cells in order, seven code cells, two SVGs visually checked, orderly shutdown. Two earlier starts failed before any cell. Input and view identities matched the module. Source kept clean. |
| P07-40-140 | 828 measured of 1,176. Day 133 had 21 packs over five of six keys, mean 4.2. Replay after late receipt and future perturbation checks preserved the first view. Digest `dbb4bd33c8b1c31a12f091c18eca88f1ff8a8be2afb42652b733f4e4dd2a4513`. |
| P07-40-147 | 871 measured of 1,176. Day 133 had 30 packs over six keys, mean 5.0. Digest `baef23eb9bf00a4c5790636bd602c09f601a2d950bce027064bf9f58901a1566`. |
| P07-40-REVIEW | `NA02_Phase07_Task02_OWN40_Local_Scientific_Receipt_v1.0.md` records commands, result identities, storage, resource measurements and remaining limitations for independent review. |
