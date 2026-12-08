# NA02 NEDS v1.1 Compliance Record

**Revision** 0.4 · **Date** 2026-12-07 · **Phase** 02 · **Task** 01

This record assesses the Phase 01 documentation against the mandatory standard. Evidence of a plan is limited to planning. Requirements outside this task remain applicable in the authorised later phases. No exceptions or waivers are approved.

| NEDS section | Applicability and supporting evidence | Gap or follow-up |
|---|---|---|
| 1 — Purpose and scope | Applies. Charter sets a business and engineering scope for UK grocery. **IN-01, IN-02**. | A professional product is an objective. No implementation evidence. |
| 2 — Professional engineering principles | Planning applies. Reproducibility, simple scope, security, reliability and business measures are in Charter and registers. | Prove modularity, scale and reliability in design and delivery. |
| 3 — Project governance and methodology | Applies directly. Ten elements, single task, lifecycle status, gate criteria, evidence log and approval trail. **QA-01–QA-03**. | AC09 passed under TR-REVIEW-01 and OWN-01; subsequent phase gates remain mandatory. |
| 4 — Software architecture and engineering | Architecture deferred. ADR Register enumerates decision context and options. | Specs, data flow, threat model and decisions need Phase 04 evidence. |
| 5 — Programming and code quality | Future implementation scope. No project source code or product test files created. | Apply after Phase 05 and show executed verification. |
| 6 — Data engineering and management | Business-feasibility risks identified in Charter and Data Source Register. | Inspect authorised samples, licences, contracts, metadata, validation and lineage in later phases. |
| 7 — Data science and ML engineering | Proposed target, entity, horizon, baseline, leakage and evaluation in Charter. **EXT-17**. | Approve protocol and demonstrate baseline, comparative evaluation and model selection later. |
| 8 — Deep Learning engineering | Mandatory assessment preserved in Phase 12. | Implementation depends on comparable evidence and a justification of cost and fit. |
| 9 — Explainability and interpretability | Planner-facing explanation and lineage proposed. | Select and validate model-appropriate explanation methods during model and application work. |
| 10 — Testing and quality assurance | Phase-appropriate Markdown, evidence and arithmetic checks. **QA-01–QA-03**. | Automated product/data/model/CI test results apply when corresponding components exist. |
| 11 — MLOps and model lifecycle | Future operational requirements map to model phases and Phase 14B. | Versioned experiments, lifecycle, monitoring and recovery need real artefacts and tests. |
| 12 — API and applications | Planned read-only outputs and interactive use cases. | Confirm and approve contracts, security and acceptance tests before claiming features. |
| 13 — Cloud, containerisation and deployment | Deferred; approved operating protocol controls cost and provisioning. | Evidence of suitable architecture, actual deployment and operational validation needed where authorised. |
| 14 — Security and reliability | Initial minimisation, access, rights and audit considerations. **EXT-05–06**. | Validate pilot applicability, design, contracts, access and handling before real use. |
| 15 — Version control and repository management | Pre-Phase 05 drafts under approved governance. **ENV-01**. | Establish canonical approved Git repository in Phase 05 only. |
| 16 — Documentation standard | Editable, versioned British English technical drafts with actual status and evidence. **QA-01, QA-03**. | Phase 01 review and owner approval recorded; implementation docs follow actual components. |
| 17 — Commercial and business orientation | Buyer/use cases, incumbents, scenario costs, pilot, commercial model and ROI framework in Charter. | Willingness to pay, client rights, market fit and outcomes unverified. |
| 18 — Environment and technology selection | Current Work environment observed for documentation checks. No project technology selection. **ENV-01**. | Verify intended development environment and compatibility at relevant gates. |
| 19 — Completion and production readiness | Separate demonstrator, commercial and production claims and gates. | No model, pilot, deployment or production validation evidence. |
| 20 — Mandatory assistant behaviour | Draft evidence, options, limitations, proposed decisions and traceability recorded. **QA-03**. | Phase 01 technical review recorded; downstream empirical assessment pending. |
| 21 — Standard development workflow | Master Plan retains 14 official phases and maps all 23 stages. **QA-01**. | Prepare the ten-element plans sequentially before each future authorised phase. |
| 22 — Final governing principle | Phase 01 pack supports transparent decisions with market and technical limitations. | End-to-end engineering, test, security and commercial evidence still to be established. |

Product code, model, data ingestion and deployment checks have no implemented target in this documentation task. This is a phase-specific applicability statement. See [handover](NA02_Phase01_Task01_Handover.md) for the gate recommendation.

See [Phase 01 closure](NA02_Phase01_Closure_v1.0.md) for final gate evidence. No production or full-project compliance is asserted.

## Phase 02 applicability and evidence overlay

Phase 01 review and closure above are historical. Phase 02 development-stage checks apply to the requirements package.

| NEDS control | Evidence in Phase 02 | Remaining decision or later validation |
|---|---|---|
| §§1–3, 16, 20–22 | Phase plan, BRD, approval continuity and numbered acceptance, traceability, document and archive checks. P02-IN-01–03 and P02-QA-01–05. | P02-AC09 passed under TR-REVIEW-02 and OWN-02. All 14 approved phases remain in order. |
| §§4, 12–14, 18 | FR-08/11–16 and NFR-01–12 express observable service, security and integration requirements. ADR constraints and candidate design topics are recorded. | Architecture, technology, external deployment and operations require respective later gates. No implementation, security or deployment test performed. |
| §§5, 10, 15 | Logical acceptance cases and actual requirements checks reported. Pre-repository staging applies until Phase 05. | Future software, model and data tests run against authorised components and environment, with journalled results. |
| §§6–7, 9, 11 | FR-01–10/16–18 define semantics and evidence, disclose censoring and time cutoffs and require approved source vintages and provenance. Pilot specifies matched measures. | Verify data/access, experiment freeze, explainability methods, model results, actual ops and scheduling controls in later approved phases. |
| §8 | Phase 12 assessment retained as in the Master Plan. | Decide whether empirical evidence justifies deep learning only under the relevant gate. |
| §§17, 19 | BR-06–08 and PIL-01–08 specify separate track evidence and economics/continuation conditions. | Rights, product readiness, successful retailer validation and commercial deployment unverified. |

No exceptions or waivers have been granted. [Handover](NA02_Phase02_Task01_Handover_v0.1.md) records criterion-level status.

[Phase 02 closure](NA02_Phase02_Closure_v1.0.md) records acceptance of the requirements-stage evidence only. No NEDS waiver, achieved product requirement or production readiness is asserted.
