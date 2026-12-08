# NA02 Project Master Plan

**Revision** 0.1 · **Date** 2026-12-07 · **Current phase** 01 · **Task** 01 · **Governing standard** NEDS v1.1

The inspected starter baseline had all 14 phases Planned. Phase 01 entered In Development when Task 01 began. The table preserves the Master Prompt’s official phase order. Future work is indicative. Each phase will receive its own ten-element plan and numbered executable tasks before work starts. Prior-phase validation and explicit owner transition approval are prerequisites.

| Phase | Official title | NEDS §21 stages | Minimum output and acceptance gate | Lifecycle status |
|---|---|---|---|---|
| 01 | Project Definition & Business Case | 1 | Task 01. Charter and Business Case, market evidence and governance drafts. Review scope and open buyer/data assumptions, then obtain owner sign-off. [Current plan](NA02_Phase01_Plan_v0.1.md) | In Development |
| 02 | Business & Functional Requirements | 2 | BRD, numbered FR/NFR, workflows and backlog traced to the Charter. Review target definitions, measurable thresholds and acceptance. | Planned |
| 03 | Technical Requirements & Feasibility | 3 | Feasibility, approved samples if available, rights, cost estimates, source/ADR proposals and experimental prerequisites. Restrict to demonstrator or hold commercial validation if operational evidence is unavailable. | Planned |
| 04 | System Architecture & Technical Design | 4 | Architecture, security and threat model, data flow, interfaces, ADRs, recovery and test design accepted. | Planned |
| 05 | Repository & Development Environment | 5 | Approved repository/environment, versioned records, lockfile and actual documented lint/smoke checks. | Planned |
| 06 | Data Foundation & Data Contracts | 6 | Approved schema, data dictionary and time/target semantics. Valid and invalid fixtures evidence schema tests. | Planned |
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

Testing, documentation, privacy and traceability apply throughout. Stage 15 explainability is formally assessed in Phase 13 with earlier model-stage analysis and Phase 14 user-facing delivery. The approved 14-phase grouping retains all 23 NEDS stages. The next eligible action is review and decision within Phase 01. See [project status](PROJECT_STATUS.md).
