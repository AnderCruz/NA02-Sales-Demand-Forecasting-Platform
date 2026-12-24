# AGENTS.md — Nowa Analytics engineering instructions

## Read before making changes

Use [the canonical project records](docs/project/current/START_HERE_CURRENT.md) and [the current status](docs/project/current/PROJECT_STATUS.md). Read [NEDS v1.1](docs/project/current/NEDS_v1.1.md), [the NA02 Master Prompt](docs/project/current/NA02_Master_Prompt.md), [the Accelerated Development Protocol](docs/project/current/NEDS_Accelerated_Development_Protocol_v1.0.md) and [the handover protocol](docs/project/current/CHAT_WORK_CODEX_HANDOVER_PROTOCOL.md) in full. Consult [the task status](docs/project/current/NA02_Phase06_Task_Status.md), [the decision register](docs/project/current/DECISION_REGISTER.md), [the ADR register](docs/project/current/ADR_REGISTER.md) and the latest handover before acting. Surface missing or inconsistent authority and respect tool permissions.

The root `AGENTS.md` governs development in the existing repository. The original `Current/` and `Archive/` trees and phase launch files are retained historical evidence.

## Task and permissions

- Inspect the working directory, OS/shell, Git status, relevant files and actual tool versions before modifying anything. Preserve unrelated user changes.
- Execute exactly one eligible task within the approved phase. State objective, acceptance criteria, expected outputs and commands. Implement, test, diagnose and fix within that task without per-file approvals.
- Do not choose a new architecture, change scope/contracts/evaluation protocol, add unapproved material dependencies or data sources, incur costs, use credentials, push/merge remotely, deploy, select a final model or advance a phase without explicit owner approval. Never bypass sandbox or permission controls. Avoid destructive commands and unrelated changes.
- A request to continue means the next eligible task in the approved phase. If blocked, report the blocker and safe alternatives; never declare success without evidence.

## Engineering conventions

Use British English for technical documentation, comments, docstrings, identifiers and commit messages (standard library and domain conventions are exceptions). Explain work to the owner in Brazilian Portuguese. Prefer Python 3.12 subject to compatibility approval, modular code, type hints, meaningful names, configuration separation, PEP 8, Ruff, Pytest and locked dependencies. Use the approved environment and commands defined in the repository; do not invent commands or install the entire candidate stack. Follow `NA_Notebook_Development_Standard_v1.0.md` in the canonical documentation directory. Root `notebooks/` is required; create it with a README only during the authorised scaffold. Notebooks are for exploration, not production modules. Keep notebook-only dependencies optional, import tested package functions and protect outputs and holdouts.

Keep secrets out of code, logs and Git. Use least privilege, input validation, safe errors, structured logging and appropriate data retention. Do not commit restricted data, large artefacts or local environments. Validate data schemas, keys, units, timestamps, missing-versus-zero semantics and lineage. Ensure reproducibility through versioned data/model inputs, seeds, configurations and dependency locks.

## Forecasting and ML safeguards

Use only approved data and point-in-time features; distinguish observed sales from latent demand and missing rows from zero sales. Split before fitting transformations, enforce chronological cutoffs and test leakage. Freeze evaluation design before candidate tuning. Establish meaningful statistical baselines; compare ML/DL on the same relevant splits and metrics. Assess DL even if implementation is not justified. Record compute cost, latency, uncertainty, bias, explainability, limitations and experiment evidence. Never represent synthetic data or foreign benchmarks as UK operational validation.

For NA02, preserve the approved scope and versioned forecast interfaces intended for NA03/NA09. Preserve the approved 28-day daily lead grid, Day H and Days 1–H selections at 7/14/28, and P10/P50/P90 at native grain. Do not introduce procurement automation or unapproved inventory optimisation.

## Verification and handover

Run appropriate lint, unit, data, integration, model and end-to-end checks for the changed scope using actual repository commands. Report exact commands, exit codes, results and skipped checks. Do not weaken tests to make them pass. Inspect the diff for unintended changes and secrets; update affected documentation, traceability, evidence and status records. Keep status vocabulary and phase gates consistent with NEDS. Local logical commits are permitted only within the approved task and repository policy; do not assume a remote exists.

End each task with: phase/task, lifecycle status, artefacts changed, command/test evidence, decisions pending, risks/blockers, next eligible task and handover record. Stop at the task boundary; phase transitions require explicit owner sign-off. Never mark Production Ready without operational evidence.

## Current task restriction (NA02 handover)

[OWN-11](docs/project/approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md) closes Phase 05 and authorises Task 06.01 under the [Phase 06 work start](docs/project/current/NA02_PHASE_06_WORK_START.md). Use the existing interpreter and lock. Preserve the approved baselines, archives, recovery copies and ten working-tree variants. DS-07 is limited to synthetic engineering fixtures. DS-08 remains conditional and Track B stays on hold. Staging, commits, source access, dependencies, spending, physical cleanup, remote operations and Phase 07 require their applicable separate approvals.

[OWN-12](docs/project/approvals/NA02_Task06_01_Corrective_Approval_Record_v1.0.md) authorises Corrective Iteration 02 and TR6-F01–F05 within that scope. Use the active v0.2 candidate and preserve the exact v0.1 draft evidence. Contract acceptance, local commit authority and further phase work remain separate Project Owner gates.

[OWN-14](docs/project/approvals/NA02_Phase06_Closure_and_Phase07_Approval_v1.0.md) closes Phase 06 and authorises only [Phase 07 Task 07.01](docs/project/current/NA02_PHASE_07_WORK_START.md). Treat the OWN-11/12 paragraphs as prior authority. Use official documentation and public metadata without data rows. Preserve v0.2, the verified Phase 06 baseline and the index. Source acquisition, installation, staging, commits, spending and subsequent tasks and phases require separate authority.

[OWN-15](docs/project/approvals/NA02_Task07_02_Conditional_Acquisition_Approval_v1.0.md) accepts Task 07.01 and authorises only Task 07.02. Use the [transfer gates](docs/project/current/NA02_DS08_Transfer_Gates_v1.0.md). The exact isolated reader preflight and synthetic implementation are within scope. A real-data request requires demonstrated passage of all five gates. Preserve the approved Phase 06 baseline, the reviewed Task 07.01 evidence and the live index. Task 07.03 and Phase 08 remain gated.

[OWN-16](docs/project/approvals/NA02_Task07_02_OWN16_Corrective_Approval_v1.0.md) supersedes the earlier transfer condition. [OWN-17](docs/project/approvals/NA02_Task07_02_OWN17_Corrective_Approval_v1.0.md) accepted the first synthetic iteration and authorised [Task 07.02 Corrective Iteration 02](docs/project/current/NA02_Task07_02_Corrective_Iteration_02_v1.0.md). Use the recovered profile for synthetic inputs only. Keep the existing custody protocol in force. The single-operator rehearsal remains a proposal. Keep real acquisition and reading disabled even after successful tests. Fresh independent review and an explicit Project Owner decision are required before any real transfer. Preserve the approved parent, later README commit, original environments, receipts and live index. Use the existing private NA02-Review-Pack exchange under communication protocol v1.0. No staging, commits, new dependencies, package downloads, deletion, Task 07.03 or Phase 08.

[OWN-18](docs/project/approvals/NA02_Task07_02_OWN18_Acceptance_v1.0.md) accepts Iteration 02 and closes TR7.2-F06 and TR7.2-F07 for synthetic engineering only. The evidence addendum is accepted as a record of past checks. See the [consolidated update](docs/project/current/NA02_Phase07_Task02_OWN18_Consolidated_Evidence_Update_v1.0.md). Stop at review within 07.02. Do not repeat completed tests or the bounded archive search, change implementation or access, contact providers or probe a route. All prior restrictions remain in force.
