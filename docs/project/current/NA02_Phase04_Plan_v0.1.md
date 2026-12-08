# NA02 Phase 04 plan

**Revision** 0.1 · **Date** 2026-12-08 · **Phase** 04 · **Task** 01 · **Lifecycle status** In Development

## Ten NEDS planning elements

| Element | Plan |
|---|---|
| 1. Objectives | Produce a coherent, testable system architecture for Nowa Demand Intelligence and a controlled transfer into the separately authorised Phase 05. |
| 2. Scope | Architecture and readiness design only. Preserve all 49 approved requirements, 18 domain decisions, governance decisions, 16 prior review conditions and 14 phases. Compare local, separated and managed options. |
| 3. Technical requirements | Local CPU-first batch, scoped source qualification, canonical metadata, as-of feature paths, isolated evaluation, immutable snapshots with shared serving, separate reviews, controls, monitoring and future reuse. |
| 4. Activities | Verify Current and OWN-03, produce component/data/model/serving/security designs, compare ADRs, map requirements/tests, design repository migration and verify packaging. |
| 5. Deliverables | This plan, system, data/model, serving, security/operations and test designs, ADR collection, repository and Phase 05 handover, Task 01 handover, nine control updates and one manifest/ZIP. |
| 6. Acceptance criteria | Assess P04-AC01–P04-AC09 at the design gate and distinguish document checks from future execution. Independent review and owner approval govern completion. |
| 7. Testing | Inventory, input hashes, links, requirement/decision preservation, all review conditions, diagram source, phase alignment, logical scenarios, overlay and ZIP integrity. Design tests for future phases separately. |
| 8. Documentation | British English Markdown, editable Mermaid, controlled versions, explicit assumptions, traceability and source evidence, preserving prior signed documents. |
| 9. Prerequisites | Current v1.3, Approvals recorded as OWN-01/02/03, three review records, approved scope, Phase 03 feasibility and owner-reported WSL context. Independent technical review and explicit owner approval before Phase 05. |
| 10. Status | Phases 01–03 Completed. Actual commencement of Phase 04 is recorded by creating this plan. Phase 04 In Development. Phase 05 Planned. |

## Task 01 — Architecture Specification, Technical Design & Implementation Readiness

| Step | Work | Evidence |
|---|---|---|
| 01.1 | Inventory and provenance, scope, design constraints and official reference checks. | P04-IN01–03, authority and resource boundary. |
| 01.2 | Architecture, pipelines, serving, reliability/security and ADR trade-offs. | Diagrams, contract proposals, comparison, freeze/approval and failure rules. |
| 01.3 | Repository/Phase 05 transfer, design test catalogue and explicit 49/10/16 mappings. | Gate evidence and staged tasks. |
| 01.4 | Integrate registers, verify cross-document compatibility, package and hand over. | Manifest, Task 01 assessment and Work check outputs. |

| Criterion | Acceptance |
|---|---|
| P04-AC01 | Current-only authority, ten NEDS elements and preserved 14 phases and earlier approvals. |
| P04-AC02 | Context, component/dependency, deployment and data diagrams, compared system options and justified local architecture. |
| P04-AC03 | Storage, provisional contracts, source qualification, pipelines, time/label freeze, release/failure rules and future reuse. |
| P04-AC04 | One immutable version across dashboard, CSV and API, bounded/pinned reads, atomic publish and separate review/audit. |
| P04-AC05 | Threat model, local versus future hosting, privacy questions, recovery, monitoring, drift and measurable resource/NFR design. |
| P04-AC06 | Concrete repository/CI/lock layout, sequenced Codex handover and owner-controlled migration. |
| P04-AC07 | Decision-ready ADR-01–06 plus additional justified topics, traceability for 49 requirements, TF-01–10 and 16 review conditions. |
| P04-AC08 | One verified ZIP, replacement manifest and criterion-level handover, with no execution of product code or Phase 05. |
| P04-AC09 | Independent Chat technical review and explicit owner closure/Phase 05 decision recorded. |

State only design readiness. Follow [current status](PROJECT_STATUS.md) and [handover](NA02_Phase04_Task01_Handover_v0.1.md) for the review gate.
