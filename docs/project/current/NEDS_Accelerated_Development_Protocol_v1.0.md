# NOWA ANALYTICS — Accelerated Development Protocol (ADP)

**Version:** 1.0 | **Date:** 2026-12-07 | **Governing standard:** NEDS v1.1  
**Governance:** Operating methodology approved by the Project Owner on 2026-12-07; this document records the implementation of that approval.  
**Applicability:** NA02 initially; reusable across Nowa Analytics projects after project-specific adaptation.

## 1. Purpose and precedence

Accelerate delivery by delegating routine execution, not by removing quality controls. NEDS v1.1 remains mandatory. The project Master Prompt defines the domain scope, phase sequence and specific gates. This protocol clarifies autonomy within an approved task; it does not override any requirement of NEDS or the Master Prompt. If instructions conflict, stop the affected task, record the conflict and request an owner decision. Security policies and tool permissions always apply.

The approval of this methodology is not approval of an architecture, technology version, dataset licence, budget, model, phase closure or release. No phase is considered started or completed solely by adopting this protocol.

## 2. Operating roles

| Role | Responsibility |
|---|---|
| Project Owner (Ander) | Owns scope, risk acceptance, significant technical decisions, phase transitions, spending and external releases. |
| Chat | Technical direction, methodological challenge, review of evidence, decision support, mentoring and gate recommendations. |
| Work | Research, feasibility, requirements, documentation, independent review and evidence collection. |
| Codex in VS Code | Inspect, implement, execute, test and document one eligible implementation task at a time in the approved workspace. |
| Git / GitHub | Canonical versioned project record from Phase 05; before then, use controlled Markdown drafts. |

## 3. Authorisation matrix

| Action | Delegation |
|---|---|
| Read approved artefacts; inspect environment, Git diff and existing evidence | Within approved task and access boundaries |
| Create or edit code, fixtures, tests and documentation within the approved task | Delegated |
| Run local checks, approved experiments and safe repeatable commands; fix implementation defects | Delegated within agreed resources and permissions |
| Refactor without altering approved interfaces or behaviour | Delegated within the current task |
| Research public sources and draft recommendations or ADRs | Delegated within the current task; proposals are not approvals |
| Install approved dependencies or use approved data adapters | Delegated only within approved technical scope and tool permissions |
| Select or change architecture, public interfaces, data contracts, evaluation protocol, material dependencies or scope | Explicit owner approval |
| Use a new dataset, accept licence terms, transmit client data or use credentials | Explicit owner approval and applicable access controls |
| Incur expenditure, provision external infrastructure or change permissions | Explicit owner approval |
| Select the final model, promote a release, push to a remote, merge a protected branch or deploy externally | Explicit owner approval; local draft commits may be made for the approved task if repository policy permits |
| Delete/overwrite important artefacts, reset unrelated changes or execute destructive operations | Explicit owner approval; prefer reversible alternatives |
| Close or advance a phase; waive a requirement | Explicit owner sign-off after evidence review |

Delegation never means bypassing confirmation dialogs, sandbox controls, operating-system permissions or security boundaries. If a task is blocked by an unapproved action, report the exact blocker and continue only safe work within the same task.

## 4. Execution loop

1. Resume from the canonical status, decision register and last handover. Verify phase, task, artefact versions, approved scope and prerequisites.
2. State the task objective, inputs, deliverables, acceptance criteria, tests, limits and expected outputs. Include the ten NEDS phase-plan elements before beginning a new phase.
3. Execute the approved task as a coherent unit. Iteratively implement, test, inspect failures, fix and rerun within that task without requesting approval for every function or file.
4. Keep commands, paths, outputs, data/model versions, metrics, limitations and decisions traceable. Record unsuccessful checks as well as successful ones. Never fabricate evidence.
5. Report changed artefacts, evidence, actual results, residual risks and the next eligible task. Stop at the task boundary. A subsequent instruction to continue resumes the next eligible task in the approved phase, not the next phase.
6. At phase closure, present each criterion as pass, fail or not yet verified; reconcile the traceability matrix, decision register, risks and NEDS compliance. Ask for explicit phase-transition approval.

Routine operations inside a task can be grouped. Independent research can be delegated within the same authorised task if its outputs are reconciled; parallel implementation of unapproved tasks or phases is not authorised. Use one primary writer per canonical artefact.

## 5. Quality and lifecycle

Use only: Planned, In Development, Implemented, Tested, Validated, Completed, Production Ready. Track blockers separately. Planning and approval do not prove implementation. Implemented requires actual artefacts; Tested requires actual test results; Validated requires applicable acceptance evidence; Completed requires phase/task closure evidence and applicable sign-off; Production Ready requires validated operational evidence, not a local demo. Document non-applicability and obtain approval where required.

Testing, documentation, security, reproducibility and leakage prevention are continuous. Use versioned inputs, locked dependencies, time-aware evaluation, baseline-first modelling, controlled experiments, and evidence-based Deep Learning assessment. Never claim commercial validation from synthetic or non-representative benchmarks. Keep production, demonstrator and commercial readiness separate.

## 6. Delivery strategy

Prefer a small, independently demonstrable vertical slice after the relevant phase approvals: approved sample data → validated data pipeline → statistical baseline → evaluated ML/DL challengers → selected model → application and operations. Do not skip the official phase order to deliver the slice. Introduce complexity only when evidence justifies it. Keep cloud spending at zero until explicitly authorised. Re-estimate effort and costs at technical feasibility, and distinguish elapsed time from labour and compute time.

Use Brazilian Portuguese for owner-facing explanations and British English for technical artefacts and repository content. Protect credentials, private datasets and local paths containing sensitive information.

## 7. Approval record

| ID | Decision | Status | Evidence / limitation |
|---|---|---|---|
| PO-NA02-GOV-001 | Adopt Chat + Work + Codex, versioned handovers and accelerated task-level autonomy while preserving NEDS gates. | Approved | Project Owner message on 2026-12-07: “Vamos seguir tudo que vc recomendou. Eu aprovo.” |
| PO-NA02-GOV-002 | Preserve 14 phases and prepare NA02 for future NA03/NA09 integration without building the combined platform now. | Approved | Same methodology approval; concrete interface design remains subject to Phase 04 approval. |

All domain-specific decisions remain subject to their normal gates. The detailed templates and path conventions in this kit implement the approved methodology; they may be refined without changing its controls, with material changes recorded for owner review.
