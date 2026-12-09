# NA02 Project Master Plan

**Revision** 1.3 · **Date** 2026-12-08 · **Current phase** 06 · **Current activity** Contract acceptance and local baseline verification · **Governing standard** NEDS v1.1

The inspected starter baseline had all 14 phases Planned. Phase 01 entered In Development when Task 01 began. The table preserves the Master Prompt’s official phase order. Future work is indicative. Each phase will receive its own ten-element plan and numbered executable tasks before work starts. Prior-phase validation and explicit owner transition approval are prerequisites.

| Phase | Official title | NEDS §21 stages | Minimum output and acceptance gate | Lifecycle status |
|---|---|---|---|---|
| 01 | Project Definition & Business Case | 1 | Task 01. Charter and Business Case, market evidence and governance drafts. Review scope and open buyer/data assumptions, then obtain owner sign-off. [Phase 01 closure](NA02_Phase01_Closure_v1.0.md) | Completed |
| 02 | Business & Functional Requirements | 2 | Task 01. BRD, numbered FR/NFR, workflows, pilot and backlog traced to the Charter. Review target definitions, measurable thresholds and acceptance. [Phase 02 plan](NA02_Phase02_Plan_v0.1.md). | Completed |
| 03 | Technical Requirements & Feasibility | 3 | Feasibility, approved samples if available, rights, cost estimates, source/ADR proposals and experimental prerequisites. Restrict to demonstrator or hold commercial validation if operational evidence is unavailable. [Phase 03 plan](NA02_Phase03_Plan_v0.1.md). | Completed |
| 04 | System Architecture & Technical Design | 4 | Task 01. Architecture, security and threat model, data flow, interfaces, ADRs, recovery/test design and Phase 05 handover. [Phase 04 closure](NA02_Phase04_Closure_v1.0.md). | Completed |
| 05 | Repository & Development Environment | 5 | Approved repository/environment, versioned records, lockfile and actual documented lint/smoke checks. See the [task status](NA02_Phase05_Task_Status.md) and [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md). | Completed |
| 06 | Data Foundation & Data Contracts | 6 | Approved schema, data dictionary and time/target semantics. Valid and invalid fixtures evidence schema tests. [OWN-13](../approvals/NA02_Task06_01_Acceptance_Record_v1.0.md) accepts contract revision v0.2 for synthetic engineering. The [Phase 06 plan](NA02_Phase06_Plan_v1.0.md) retains the post-commit closure gate. | In Development |
| 07 | Data Acquisition & Integration | 7 | Authorised sample ingestion, freshness, provenance, acquisition rights, coverage and failure/re-run evidence. | Planned |
| 08 | Data Processing & EDA | 8–9 | Reproducible curated dataset, transformation/quality tests and EDA covering coverage, censoring and leakage. | Planned |
| 09 | Feature Engineering | 10 | Versioned as-of features, leakage tests and frozen validation/metric protocol before candidate tuning. | Planned |
| 10 | Statistical Forecasting Models | 11 | Reproducible baseline forecasts and uncertainty, tests, reference performance and limitations. | Planned |
| 11 | Machine Learning Development | 12 | Justified challengers, comparable splits, experiment results, cost, model and leakage tests. | Planned |
| 12 | Deep Learning Assessment & Development | 13 | Mandatory DL assessment. Justified comparable reproducible experiments or approved documented no-implementation rationale. | Planned |
| 13 | Model Evaluation & Selection | 14–15 | Frozen final evaluation, explainability, bias, robustness, cost and approved selection or documented failure. | Planned |
| 14 | Application, MLOps, Deployment & Commercial Readiness | 16–23 | Six internal gates below. Operational evidence required for deployment and separate evidence for commercial acceptance. | Planned |

| Phase 14 gate | Minimum evidence when authorised |
|---|---|
| 14A — Application & API | Versioned, tested interfaces and dashboard workflows with safe failure states. |
| 14B — MLOps & Monitoring | Reproducible pipelines, lineage, monitoring, rollback and retraining controls. |
| 14C — QA, Security & Containerisation | Actual test, dependency, access and secret checks and reproducible build where applicable. |
| 14D — Deployment & Operations | Authorised release, real environment checks, restoration/rollback, cost and operational runbook. |
| 14E — Commercial Pilot | Buyer and data rights, agreed baselines and observed evidence or explicit commercial hold. |
| 14F — Final Readiness & Handover | Release docs, limitations, test/security evidence, compliance and separate readiness verdicts. |

Testing, documentation, privacy and traceability apply throughout. Stage 15 explainability is formally assessed in Phase 13 with earlier model-stage analysis and Phase 14 user-facing delivery. The approved 14-phase grouping retains all 23 NEDS stages. Phase 01 is Completed under OWN-01. Phase 02 is Completed under OWN-02 and TR-REVIEW-02. Phase 03 is Completed at its desk-assessment gate under OWN-03 and TR-REVIEW-03. Phase 04 is Completed under OWN-04 and TR-REVIEW-04. OWN-05 approves the notebook supplement. [OWN-06](../approvals/NA02_Task05_02_Approval_and_Codex_Start_v1.0.md) closes Task 05.01 and authorises Task 05.02. [OWN-07](../approvals/NA02_Task05_03_Approval_and_Codex_Start_v1.0.md) closes Task 05.02 after the evidence preflight and authorises Task 05.03. [OWN-08](../approvals/NA02_Task05_04_Approval_and_Codex_Start_v1.0.md) accepts Task 05.03 and authorises Task 05.04. [OWN-09 and OWN-10](../approvals/NA02_Phase05_Finalisation_Record_v1.0.md) accept Task 05.04, record its exact local baseline and authorise bounded finalisation. [OWN-11](../approvals/NA02_Phase05_Closure_and_Phase06_Approval_v1.0.md) closes Phase 05 and authorises one integrated Phase 06 task. Later phases remain subject to separate approval. See [Phase 03 closure](NA02_Phase03_Closure_v1.0.md) and [project status](PROJECT_STATUS.md).
