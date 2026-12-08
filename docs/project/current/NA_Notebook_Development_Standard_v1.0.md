# Nowa Analytics Notebook Development Standard (NDS)

**Version:** 1.0 · **Date:** 2026-12-08 · **Status:** Approved portfolio-wide supplement to NEDS v1.1 · **Authority:** OWN-05 / PO-NA02-GOV-004 (NA02 adoption record)

## 1. Scope and precedence

All Nowa Analytics repositories shall include a root-level `notebooks/` directory (plural convention) and a `notebooks/README.md` explaining usage, kernel, execution and data access. Add these during the authorised repository scaffold or a controlled change in an existing project; do not modify other repositories automatically. NEDS v1.1 remains unchanged and mandatory, especially §§5, 7–10, 14–16. This supplement does not expand product scope or authorise phase transitions, data access, spending or deployment.

## 2. Scientific and engineering conventions

- Use notebooks for exploratory analysis, statistical investigation, experimental prototyping, visualisation, evaluation, explainability and communication. Create only those justified by the task. Do not create empty notebooks solely to meet a count.
- Use descriptive, ordered names such as `01_data_source_exploration.ipynb`. Document the objective, hypotheses, data provenance/version, permitted scope, assumptions, configuration, methodology, results, limitations and conclusion in British English.
- Production logic belongs in the tested project package (`src/na02/` for NA02); notebooks import the same reusable modules rather than duplicate pipelines or rely on hidden state. Prototype locally then extract reusable logic and test it before operational use.
- Use the approved project interpreter and locked dependencies; introduce notebook-only development dependencies incrementally, not into the minimal runtime by default. Prefer the VS Code Jupyter interface where available; IPykernel, nbformat/nbconvert and plotting tools are candidates subject to actual need and compatibility. No automatic installation.
- Record seeds where applicable, input and model versions, run parameters and relevant environment metadata. Use explicit, portable paths/configuration. A notebook intended to be reproducible must execute top-to-bottom from a clean kernel on authorised inputs; record the command, outcome, skipped steps and known nondeterminism. Avoid unsupported claims of reproducibility.
- Preserve chronological splits and point-in-time data availability. No final holdout inspection, tuning, selection or unauthorised provider evaluation data; use the approved evaluation process and protected evaluator boundary. Notebook interactivity does not override these controls.
- Never embed secrets, confidential data, restricted records, local identifying paths or unauthorised plots/outputs. Review and clear outputs before committing by default; retain only explicitly reviewed, rights-cleared, size-appropriate outputs. Ignore `.ipynb_checkpoints/` and local generated artefacts. Do not publish externally without applicable approval.
- Use appropriate checks for changed notebooks (format validation, clean-kernel execution on permitted inputs and tests of extracted code). Report actual evidence or explicitly mark not executed; notebooks do not replace automated tests. Resource limits and approved task gates remain binding.

## 3. NA02 application

Phase 05 Task 05.01 inventories existing notebook support read-only; Task 05.02, once separately authorised, adds `notebooks/README.md` and ignore rules. Notebook tooling is resolved only when needed and authorised. No notebook, dataset, training run or dependency is required in Task 05.01. Candidate subjects: source exploration (07); quality, EDA, time series and stockout analysis (08); features (09); statistical and intermittent baselines (10); ML, tuning and probabilistic analysis (11–13); DL assessment and conditional experiments (12); hierarchical evaluation, comparison, robustness and explainability (13); business simulation and results (14). These are indicative topics, not a fixed count or permission to skip gates. Any business simulation is labelled as simulated.
