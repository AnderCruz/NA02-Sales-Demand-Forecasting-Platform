# AGENTS.md — Nowa Analytics engineering instructions

## Read before making changes

Use [the canonical project records](docs/project/current/START_HERE_CURRENT.md) and [the current status](docs/project/current/PROJECT_STATUS.md). Read [NEDS v1.1](docs/project/current/NEDS_v1.1.md), [the NA02 Master Prompt](docs/project/current/NA02_Master_Prompt.md), [the Accelerated Development Protocol](docs/project/current/NEDS_Accelerated_Development_Protocol_v1.0.md) and [the handover protocol](docs/project/current/CHAT_WORK_CODEX_HANDOVER_PROTOCOL.md) in full. Consult [the task status](docs/project/current/NA02_Phase05_Task_Status.md), [the decision register](docs/project/current/DECISION_REGISTER.md), [the ADR register](docs/project/current/ADR_REGISTER.md) and the latest handover before acting. Surface missing or inconsistent authority and respect tool permissions.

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

For NA02, preserve the approved scope and versioned forecast interfaces intended for NA03/NA09. Proposed 7/14/28-day horizons and P10/P50/P90 outputs become binding only through project requirements approval. Do not introduce procurement automation or unapproved inventory optimisation.

## Verification and handover

Run appropriate lint, unit, data, integration, model and end-to-end checks for the changed scope using actual repository commands. Report exact commands, exit codes, results and skipped checks. Do not weaken tests to make them pass. Inspect the diff for unintended changes and secrets; update affected documentation, traceability, evidence and status records. Keep status vocabulary and phase gates consistent with NEDS. Local logical commits are permitted only within the approved task and repository policy; do not assume a remote exists.

End each task with: phase/task, lifecycle status, artefacts changed, command/test evidence, decisions pending, risks/blockers, next eligible task and handover record. Stop at the task boundary; phase transitions require explicit owner sign-off. Never mark Production Ready without operational evidence.

## Current task restriction (NA02 handover)

[OWN-10](docs/project/approvals/NA02_Phase05_Finalisation_Record_v1.0.md) authorises bounded Phase 05 finalisation after the verified initial baseline. Use the existing interpreter and verified lock. Preserve archives, recovery copies and the ten intentional working-tree variants. After review of the complementary local commit, wait for explicit approval of Phase 05 closure and Phase 06. Physical cleanup and remote operations require separate approval.
