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
