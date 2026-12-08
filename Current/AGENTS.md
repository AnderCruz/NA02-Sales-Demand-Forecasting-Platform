# AGENTS.md — Nowa Analytics engineering instructions

## Read before making changes

Read the project governing documents in full, including `NEDS_v1.1.md`, `NA02_Master_Prompt.md`, `NEDS_Accelerated_Development_Protocol_v1.0.md` and `CHAT_WORK_CODEX_HANDOVER_PROTOCOL.md`. For another project, use its corresponding Master Prompt. Find `PROJECT_STATUS.md`, the current task plan, owner decision register, latest handover and applicable ADRs. If missing or inconsistent, report the gap rather than inferring approval. Respect scoped instructions and tool security policies; surface conflicts.

This file is prepared for placement at the approved repository root in Phase 05. Before Phase 05, do not initialise a repository or write implementation code under these instructions.

## Task and permissions

- Inspect the working directory, OS/shell, Git status, relevant files and actual tool versions before modifying anything. Preserve unrelated user changes.
- Execute exactly one eligible task within the approved phase. State objective, acceptance criteria, expected outputs and commands. Implement, test, diagnose and fix within that task without per-file approvals.
- Do not choose a new architecture, change scope/contracts/evaluation protocol, add unapproved material dependencies or data sources, incur costs, use credentials, push/merge remotely, deploy, select a final model or advance a phase without explicit owner approval. Never bypass sandbox or permission controls. Avoid destructive commands and unrelated changes.
- A request to continue means the next eligible task in the approved phase. If blocked, report the blocker and safe alternatives; never declare success without evidence.

## Engineering conventions

Use British English for technical documentation, comments, docstrings, identifiers and commit messages (standard library and domain conventions are exceptions). Explain work to the owner in Brazilian Portuguese. Prefer Python 3.12 subject to compatibility approval, modular code, type hints, meaningful names, configuration separation, PEP 8, Ruff, Pytest and locked dependencies. Use the approved environment and commands defined in the repository; do not invent commands or install the entire candidate stack. Notebooks are for exploration, not production modules.

Keep secrets out of code, logs and Git. Use least privilege, input validation, safe errors, structured logging and appropriate data retention. Do not commit restricted data, large artefacts or local environments. Validate data schemas, keys, units, timestamps, missing-versus-zero semantics and lineage. Ensure reproducibility through versioned data/model inputs, seeds, configurations and dependency locks.

## Forecasting and ML safeguards

Use only approved data and point-in-time features; distinguish observed sales from latent demand and missing rows from zero sales. Split before fitting transformations, enforce chronological cutoffs and test leakage. Freeze evaluation design before candidate tuning. Establish meaningful statistical baselines; compare ML/DL on the same relevant splits and metrics. Assess DL even if implementation is not justified. Record compute cost, latency, uncertainty, bias, explainability, limitations and experiment evidence. Never represent synthetic data or foreign benchmarks as UK operational validation.

For NA02, preserve the approved scope and versioned forecast interfaces intended for NA03/NA09. Proposed 7/14/28-day horizons and P10/P50/P90 outputs become binding only through project requirements approval. Do not introduce procurement automation or unapproved inventory optimisation.

## Verification and handover

Run appropriate lint, unit, data, integration, model and end-to-end checks for the changed scope using actual repository commands. Report exact commands, exit codes, results and skipped checks. Do not weaken tests to make them pass. Inspect the diff for unintended changes and secrets; update affected documentation, traceability, evidence and status records. Keep status vocabulary and phase gates consistent with NEDS. Local logical commits are permitted only within the approved task and repository policy; do not assume a remote exists.

End each task with: phase/task, lifecycle status, artefacts changed, command/test evidence, decisions pending, risks/blockers, next eligible task and handover record. Stop at the task boundary; phase transitions require explicit owner sign-off. Never mark Production Ready without operational evidence.
