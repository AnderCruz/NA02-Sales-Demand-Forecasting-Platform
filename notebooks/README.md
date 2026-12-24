# NA02 notebooks

Follow the [Notebook Development Standard](../docs/project/current/NA_Notebook_Development_Standard_v1.0.md). Use this directory for authorised exploration, validation and explanation. Put reusable logic in [the project package](../src/na02/).

## Interpreter and execution

In VS Code connected to Ubuntu WSL, use **Select Kernel → Python Environments** and choose the project’s `.venv/bin/python`. IPykernel 7.4.0 is installed in the project environment. Its bundled `python3` kernelspec is under `.venv/share/jupyter/kernels/python3/`. A local data-free launch confirmed the executable, arithmetic result and clean shutdown. [Environment handover](../docs/project/approvals/NA02_Task05_03_Handover_v1.0.md)

**Pass — owner-reported IDE evidence.** The Project Owner confirmed that the interactive VS Code notebook selected NA02’s `.venv/bin/python` and returned `42`. [OWN-10 evidence](../docs/project/approvals/NA02_Phase05_Finalisation_Record_v1.0.md)

For an authorised notebook, record the input and environment versions, configuration, assumptions and results. Run it from a clean kernel in order and record the outcome and limitations.

## Data and outputs

Use approved, versioned inputs through the project’s authorised storage paths. Keep secrets, restricted data and final holdout material outside notebooks and their outputs. Clear outputs before versioning unless they have been explicitly reviewed and cleared. Keep generated artefacts and notebook checkpoints local.

## [Notebook 01 · Synthetic source readiness](01_synthetic_source_readiness.md)

Use the verified recovery profile for this DS-07 exercise. The earlier kernel record above is historical. Keep execution outputs in a private working copy.
