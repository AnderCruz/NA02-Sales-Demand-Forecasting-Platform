# NA02 Evidence Log

**Revision** 0.4 · **Date** 2026-12-07 · **Phase** 02 · **Task** 01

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
