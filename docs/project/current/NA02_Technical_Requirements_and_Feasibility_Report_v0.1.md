# NA02 Technical Requirements & Feasibility Report

**Product** Nowa Demand Intelligence · **Revision** 0.1 · **Phase** 03 · **Task** 01 · **Project Owner date** 2026-12-07  
**Status** In Development, submitted for independent technical review. Scope and governance follow OWN-01, OWN-02 and the Current launch.

## Decision summary

| Evidence track | Recommendation now | Reason and gate evidence |
|---|---|---|
| Track A workflow | **GO for design review**, conditional on approval of a fixture or sample before any data use. | WSL report and workload geometry support a bounded CPU-first design. Test the three read-only surfaces, negative data/permission cases, fallback, audit, recovery and latency against the approved reference profile. Fixture results support workflow-only claims. |
| Track A real-data predictive | **Restricted GO for a scoped validation decision**, pending authorised sample and suitability proof. | FreshRetailNet-LT is the preferred permitted-in-principle candidate. Its publisher lists CC BY 4.0 and commercial use. Request only a separate bounded metadata/train validation decision and sample scope under PO-NA02-014. Aptitude for common 28-day retrospective scoring, returns equivalents, vintage and physical units is unverified. Use FreshRetailNet-50K for supported shorter horizons if separately approved. Restrict to fixture/workflow if rights or cohort proof fails. |
| Track B UK commercial | **HOLD commercial validation**. | No authorised representative retailer data, named sponsor, matched incumbent vintages, measured NFRs or commercial results evidenced. Permission for a public benchmark does not supply these. Consider prospective comparator collection after retailer approval and signed procedure. |

The recommended product design remains modular, local and batch-first with shared immutable publication across dashboard, CSV and versioned read-only API. Use CPU baseline and one CPU quantile challenger before optional DL. Propose Python 3.12, resource-limited Parquet/DuckDB workflow and a small forecast/UI stack subject to Phase 04 design and Phase 05 compatibility. Preserve stable keys and semantic versions for future NA03/NA09. No binding design, source use, final protocol, confirmed spend or product performance follows from this desk task.

## Feasibility controls and later proof

| ID | Control to take forward | Later proof and stop criterion | References |
|---|---|---|---|
| TF-01 | Produce a governed source package with author, licence, provider revision, access proof, feature/redistribution scope, checksum and Track A/B purpose. | Before acquisition/use, obtain explicit owner decision and comply with authorised workflow. No use if rights, data owner, class, or permit fails. Maintain the M5 hold until dataset permissions are verified. | PO-NA02-004/010/014, PIL-01–04, P03-D02–D15 |
| TF-02 | Use the verified source target and unit namespace. Preserve gross sales, returns and actual corrections separately for B. Keep normalised sales semantically distinct for A. | Phase 06 source contract, Phase 08 audited count/coverage. Reject negative or unreconciled business events, unresolved joins, silent missing/zero and false physical-unit conversion. | FR-01/02, DS-01/08, EX-01–04 |
| TF-03 | Validate stable item/store hierarchy and timestamps for sales, stockout, expiry/stock, promotions and calendar. Allocate snapshot version and retained as-issued scope. | Phase 06 assertion proof and Phase 09 temporal tests. Unknown stock or revisions must be labelled, and unavailable future features must be excluded. Keep weather, latent demand, revenue and aggregate bands conditional. | FR-03/06/07/19–21, EX-04/05, P03-REG01 |
| TF-04 | Freeze local-calendar lead/window semantics, as-of data and label maturity, matched retrospective and online evaluation separately. | Pre-frozen evaluation cases including late NA02/incumbent publication, corrections after E and actual restatements. Valid primary scores and on-time/coverage denominators must be independent of retries. | FR-03/04/17/18, PIL-03–06, EX-04/05/07 |
| TF-05 | Start from seasonal naïve and suitable simple statistical comparator, then require credible common splits for ML and probabilistic model comparisons. | Validation to select method, one frozen final audit with WAPE, MAE, bias, scale-aware measures, pinball, width/coverage, slices, caveats and exact cohorts. Report unsupported conditions and no claimed winner if effect/bias/availability gates fail. | FR-05/17/18, PIL-03–06, EX-06/07 |
| TF-06 | Use a measured core WSL CPU environment and bounded cohort. Maintain dependency licence/ABI and resource profile; DL baseline is deferred until mandatory assessment. | Phase 05 approved imports/Wheels and Phase 10/11 incremental worker/time/spill checks. Limit rows, threads and memory. Phase 12 proceeds conditionally only after benefit evidence and viable runtime. | NFR-05–07; P03-ENV01, P03-T01–T08 |
| TF-07 | Publish immutable shared snapshot with versioned scope, status and semantics for dashboard, CSV, API and future reuse. Record immutable issue, effective data and missing paths. | Design under Phase 04 then contract tests, duplicate protection, auth and retry/fallback expiry. Verify single logical writer, no forecast mutations and supported API paging. | FR-08–16, NFR-03/08/09/11, ADR-01–03 |
| TF-08 | Keep Track A/Pilot data isolated and privacy-minimised, with scoped roles, audit, recovery and accessible workflow. | Prior legal/data stewardship checks and scripted access/fail/recovery/audit, real accessibility proof and measured load. Hold external user scope with missing rights/controls. | NFR-01–04/07/09/10/12, P03-REG01, P03-T08 |
| TF-09 | Treat WSL, work effort and direct cost values as planning estimates, with approval gate for spend or external services. | Re-estimate from measured host resources, source contracts, founder cadence and measured NFRs. Escalate if cohort and concurrency exceed tested envelope; no implied SLA or deployment. | PO-NA02-005/011/017, P03-ENV01, resource estimate |
| TF-10 | Have a named buyer sponsoring evidence, matched incumbent, planning tasks and cost definition for B. Track workflow and model evidence independently of realised waste/margin. | Onboarding agreement and representative authorised data, pair coverage/vintage and formal impact design approval. HOLD until those requirements are met. | BR-06–08, PIL-02–08, EX-03/05/07 |

The [data assessment](NA02_Data_Source_and_Rights_Assessment_v0.1.md), [technology assessment](NA02_Technology_and_Compatibility_Assessment_v0.1.md), [resource estimate](NA02_Resource_Cost_and_Effort_Estimate_v0.1.md) and [protocol](NA02_Experimental_Protocol_Proposal_v0.1.md) provide the testable detail. The buyer use case remains a read-only forecast review. No purchasing automation, inventory optimisation, causal promotional claims or operational ERP writeback enters the MVP.

## Approved technical recommendation continuity

| Recommendation | Phase 03 disposition and next checkpoint |
|---|---|
| TR-F01 | Separate workflow demonstration, real-data predictive and UK pilot conditions. LT conditional first, 50K shorter-horizon fallback, M5 and Favorita on hold for rights. Future source and sample decisions are explicit. |
| TR-F02 | EX-04/05 define cut-off, publication, observation/label times, target, returns and lead/windows. EX-06 states point versus band semantics. Phase 06 contracts and Phase 09 freeze remain. |
| TR-F03 | Local modular batch, all three approved surfaces and scoped review. Phase 04 compares alternatives; defer core function only with owner approval. |
| TR-F04 | EX-04–07 distinguish incumbent vintage matching, denominator, coverage, bias, slice risk and attribution. Phase 09 freezes and Phase 13 validates. |
| TR-F05 | Resource estimate re-baselines to 120–188 h for real-data scope, ~6–9.4 active weeks at 20 h/week, with founder capacity unverified, actual integration and salary unquoted. Recheck from Phase 04 and later measurements. |
| TR-F06 | DS-05/06 and EX-05 control as-issued calendar/promotion and neutral weather-free baseline, with Phase 06/09 validation. |
| TR2-F01 | Replay versus operational snapshot lock, timeliness/pairs, losing late revisions for primary, denominator and frozen actuals maturity specified in EX-04/05. Phase 04 design and Phase 09 freeze. |
| TR2-F02 | EX-01/02 require different evidentiary claims. Permissions for DS-08 are publisher-declared with internal sign-off still pending. Model evidence in Phases 10–13 and 14F. |
| TR2-F03 | Resource profile reflects reported host and provider scales. Audit, p95, accessibility and recovery required but actual measurements remain to verify at their due phases. |
| TR2-F04 | EX-06/07 distinguish median and roll-up, paired metrics, scale, calibration, support and holdout rules. Freeze in Phase 09 and evaluate in Phase 13. |
| TR2-F05 | DS-01–13 evidence, source rights and snapshot limitations recorded. Optional scope kept conditional. Phase 06 validates units/keys/vintages, Phase 09 and 13 evaluate supported features. |

## Review conditions

Recommend acceptance of the assessment **with explicit source and operating evidence gaps**. The decisive trade-off is how much credible 28-day statistical/probabilistic evaluation survives an authorised fixed-window data inspection. Local CPU scope and quantitative budgets are estimates, and require future measurement. Unknown sponsor/retailer evidence continues to block commercial validation independently of public benchmark success. See PO-NA02-014–018 in the [decision register](DECISION_REGISTER.md). Work stays at Phase 03 until technical review and explicit owner approval for Phase 04.
