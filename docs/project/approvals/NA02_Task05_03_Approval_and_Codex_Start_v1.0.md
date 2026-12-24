# NA02 — Task 05.03 Approval and Codex Start

**Version:** 1.0  
**Date:** 2026-12-08  
**Project:** NA02 — Sales & Demand Forecasting / Nowa Demand Intelligence  
**Phase:** 05 — Repository & Development Environment  
**Task:** 05.03 — Environment Resolution & Verification  
**Authority:** OWN-07 (Project Owner approval recorded in Chat)  
**Lifecycle:** Task 05.02 accepted as Completed, subject to the evidence preflight below; Task 05.03 Planned and authorised; Phase 05 In Development; Task 05.04 Planned and not authorised.

## 1. Owner approval record — OWN-07

Exact approval supplied by the Project Owner (Brazilian Portuguese):

> Eu aprovo a Task 05.02 e as cinco recomendações técnicas TR5.2-F01 a TR5.2-F05, respeitando as condições estabelecidas. Autorizo o início da Task 05.03 no Codex, incluindo a instalação das dependências mínimas gratuitas de desenvolvimento, testes e suporte aos Jupyter Notebooks, utilizando fontes públicas oficiais de pacotes.

Record this approval in the canonical project records. All five TR5.2 findings in Appendix A are approved, including their conditions. Acceptance of Task 05.02 is based on the supplied summary, not independently verified WSL execution. If the required local evidence cannot be confirmed, flag the previous acceptance as requiring reconciliation and do not mutate the environment. Earlier approvals, ADRs, NEDS v1.1, ADP v1.0 and NDS v1.0 remain binding. No phase gate is waived. OWN-07 is the sequential approval identifier assigned by Chat; verify it does not collide with a live record before insertion.

## 2. Objective and authority boundary

Deliver a minimal, reproducible CPU-first Python development environment for the existing NA02 scaffold. Reuse the existing compatible Python 3.12 `.venv`, verify the real dependency resolution and runtime, enable Ruff, Pytest and IPykernel, and establish a tested lock and truthful reproduction instructions. A bounded data-free kernel launch and smoke check is treated as part of environment verification, not permission to execute scientific notebooks. No forecast implementation, data acquisition, source qualification, training, GPU work, hosting or commercial validation. DS-08 remains conditional and Track B remains on hold.

Work in `/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/`. Read the active root `AGENTS.md`, the canonical `docs/project/current/` documents, Phase 05 plan, Phase 04 repository handover R01–R04, the full local Task 05.02 handover and approval evidence, and this document. `Current/` and `Archive/` are frozen staging/history, not live instructions. Preserve their original bytes and historical link context. Do not edit other projects or portfolio-wide standards. If the active AGENTS task restriction still names 05.02, reconcile it with this explicit OWN-07 authority before starting authorised writes; do not use historical instructions to expand scope.

## 3. Mandatory execution sequence

### A. Evidence preflight (read-only, TR5.2-F01/F02)

1. Verify the actual project and Git root, branch, HEAD, index, worktree, permissions and concurrent changes. Capture a stable before-state with redacted evidence. Do not assume that the earlier local upstream comparison verifies GitHub. Preserve unrelated user work and stop on conflicting or unexpected changes.
2. Read `docs/project/approvals/NA02_Task05_02_Handover_v1.0.md`, `NA02_Task05_02_Archive_Receipt_v1.0.md`, `NA02_Task05_02_Git_Reconciliation.tsv`, the actual source-to-destination hash map and supporting evidence (discover the actual path rather than invent one). Verify the 139 archived files against their recorded hashes, the 40 Git-held versions, both variants of the 12 differing counterparts, the retained original staging/manifest contexts and source preservation. Reconcile the actual canonical inventory and relative-link check against the reported 509 links, noting any newly authorised documents and historical exceptions separately. Check the actual scaffold, TOML, Python syntax, individual positive and negative ignore probes, and single active root AGENTS. Confirm the prior HEAD/index/venv/requirements fingerprints and actual command results against the records. Record changed counts with reasons; counts alone do not establish completeness.
3. The 102 previously recorded tracked deletions (62 Windows metadata sidecars and 40 archive paths) are not authorised for disposition here. Preserve the two historical Markdown hard breaks and report the known `git diff --check` exception separately from any new whitespace failures. Do not claim a clean worktree or clean full diff. Prepare a targeted disposition proposal for 05.04 or a separately authorised reconciliation, including tracked archives and frozen staging paths. No removal, Git staging or commit in 05.03.
4. Verify actual interpreter, Python ABI, Linux/glibc, existing `.venv`, installed packages and `requirements.txt`, tooling and package consistency. Capture the current package inventory and recoverable before-state plan. The ten reported pins are inventory evidence/constraints, not a tested lock. Verify actual imports, including native extensions, before deciding on changes; do not import untrusted local code or expose secrets. If material preservation, authority, scaffold or compatibility evidence is absent, stop affected work and report the exact gap before any installation.

### B. Storage and resource gate (TR5.2-F05)

Verify the physical volume backing the WSL filesystem or establish a conservative, evidenced lower bound for available physical storage. Do not assume 854 GiB virtual free means physical capacity; the earlier Windows C: measurement was about 48 GiB free and 90% used, with mapping unverified. Re-measure actual free space and account for resolver cache, wheel downloads, temporary files, backup and environment growth. Maintain the approved 10–20 GiB storage reserve (use 20 GiB conservatively unless the verified budget justifies otherwise), at most four workers, combined RSS target 6 GiB and stop/reduce threshold 8 GiB or persistent swap pressure. Record the estimated peak and measured before/after capacity separately. Stop before downloads if a safe bound cannot be established. No Windows disk changes, global cleanup, WSL reconfiguration or large downloads.

### C. Resolution plan before changing the existing environment (TR5.2-F03)

- Prefer the approved uv approach and a genuine `uv.lock`; use uv from its official public package distribution, scoped to this project (an isolated local tool location is acceptable if ignored and safe). No sudo, global installation or shell/profile modification. If uv cannot be used safely, present an equivalent resolver-generated exact version/hash lock proposal for explicit owner approval before switching. Do not treat `pip freeze` or a hand-authored file as a resolver lock.
- Use only public official package sources (normally PyPI and its official file host) for free authorised dependencies and the resolver. Verify package identities, metadata, supported Python/ABI/platform wheels and licence/notice information; prefer wheels and avoid unexpected source builds, VCS URLs, private indexes, credential use, arbitrary scripts and hidden additional package sources. Use scoped permissions and do not bypass tool sandbox/network restrictions. Capture source and actual versions without printing tokens or secret config.
- Authorise the minimal skeleton/build requirements if genuinely needed, Ruff, Pytest and IPykernel with their necessary transitive dependencies. Keep notebook/dev/test dependencies separate from the production runtime. `nbformat`, `nbconvert` and plotting tools are not required solely to prove the kernel works; defer unless a documented minimum need fits the approved scope. Do not install forecasting libraries, database extensions, GPU libraries, JupyterLab or the complete candidate stack. Preserve existing packages and pins; do not silently promote transitive packages to direct production dependencies. Explain how existing pins and the declared dependency groups relate to the resolved lock and actual installed environment.
- Produce a non-mutating resolution/dry-run plan for the owner environment, showing each planned addition, version, upgrade, downgrade, removal and reason; identify any dependency/ABI or licence conflict, downloads and expected storage. Tool caches and temporary resolution files are allowed only in approved scoped ignored locations after the evidence and storage gates. A lock must be resolver-produced and versioned with actual interpreter/platform and tool version, exact versions and integrity data. Stop before material upgrades/downgrades, removals, replacement/recreation of `.venv`, unexpected build or rights/security conflicts; return alternatives for explicit approval rather than force the resolver.
- Preserve the original `requirements.txt` as a historical baseline (including SHA-256) and capture exact pre-install inventory and a verified, scoped recovery plan. Where feasible within storage limits make a non-overwriting recoverable backup; verify it and document restoration at the original path, without claiming a copied venv is portable. Do not mutate until the before-state and recovery route are established. Avoid exact-sync/prune operations that would silently remove existing packages. Do not run a destructive rollback; stop and report if safe recovery cannot be established.

### D. Minimal authorised installation and verification (TR5.2-F03/F04)

Once A–C pass, perform the minimal compatible installation within the existing project environment, using the project interpreter explicitly and the approved lock. Record commands, exit codes, actual source, installed versions, changes and any failures. Reconcile lock, declared dependencies and installed distributions; distinguish intentionally retained baseline packages/tooling from unexpected drift. Verify consistency and exact reproducibility using the resolver's check/locked facilities and a bounded isolated verification if needed and within storage limits. Never report a full clean rebuild as tested unless actually executed.

Run project-interpreter checks: package import for the `src` layout (approved local packaging/install only), actual imports and small data-free operations for existing NumPy/Pandas/SciPy/scikit-learn where relevant, Python/ABI/platform metadata and dependency consistency (`pip check` if available or equivalent). Verify Ruff and Pytest versions and run targeted lint, configuration and minimal smoke tests. A minimal genuine skeleton test may be added if absent; do not treat zero collected tests or a skipped test as pass, weaken assertions, or implement later-phase functionality. Record commands, exits, test counts and what remains for 05.04. No fixtures representing real data, model training or remote CI execution.

### E. Jupyter development support (NDS v1.0)

Validate IPykernel in `.venv/bin/python`. Prefer the existing VS Code Python/Jupyter extensions and project interpreter selection. If a persistent kernelspec is necessary, create a uniquely named NA02-only kernel, check for collisions first and document its precise location and safe removal procedure; avoid user/global registration where direct interpreter selection suffices. Do not change or delete the three unrelated stale user kernelspecs or other-project settings. Use a time-bounded, data-free start/execute/shutdown probe (for example, print interpreter identity and a trivial arithmetic result); ensure the kernel uses the actual NA02 interpreter and stops cleanly. No analytical `.ipynb` execution, dataset reads or empty portfolio notebooks. If UI selection cannot be observed, record that as an owner check rather than falsely confirming it. Update `notebooks/README.md` with tested kernel instructions, permitted data usage, output/holdout safeguards and NDS conventions.

### F. Governance, reporting and stop gate

Update only the relevant canonical files, with reviewed diffs and version history: `pyproject.toml`, actual resolver lock, root README, `notebooks/README.md`, minimal smoke test/config only if necessary, safe ignore rules if necessary, project status/master plan/Phase 05 task record, decision/evidence/risk/traceability/compliance registers and active root AGENTS restriction. Preserve original documents and requirements baseline, and leave approved architecture/requirements unchanged. Record OWN-07 and TR5.2-F01–F05 as approved with implementation dispositions supported by evidence. Place a copy of this approval and review in `docs/project/approvals/` without overwriting historical documents; record actual path and hash, not invented links. Do not expose secrets or private package configuration in reports.

Compare final HEAD/index/worktree with the preflight baseline; no `git add`, `git rm`, commit, fetch, push, reset, clean, stash, remote operations, removal of originals or Git-history rewriting. Do not publish packages, use paid services, access datasets or modify other projects. Preserve the existing 102 tracked deletions for later approved disposition. Record actual new paths/changes and known historical exceptions; no Git baseline or Phase 05 closure is implied.

## 4. Acceptance evidence

| Criterion | Required evidence |
|---|---|
| Preflight | Local Task 05.02 evidence confirmed, actual archive hash results, canonical links/scaffold/ignore checks, stable Git baseline and recorded exceptions. |
| Resources | Verified physical backing or conservative capacity bound, storage budget and measured before/after, limits respected. |
| Resolution | Existing pins preserved or material changes separately approved; resolver-produced lock, hash, tool/platform/Python, exact dependency/source/licence/notice inventory, resolution plan and recovery evidence. |
| Runtime | Actual imports/native operations, consistency and lock checks, installation evidence, Ruff/Pytest results and test counts, skipped checks and limitations. |
| Notebook support | IPykernel and project interpreter confirmed by bounded probe, kernel location/selection instructions, no unrelated changes, NDS-compliant README. |
| Governance and scope | OWN-07 and findings recorded; canonical controls updated; no Git staging/commit/remote actions, source deletion, unapproved installations or next-task execution; remaining Git disposition documented. |

Deliver `docs/project/approvals/NA02_Task05_03_Handover_v1.0.md` (or a non-overwriting version if needed), in British English, with command/exit table, actual results, source/lock hashes, before/after inventory and storage, new/modified paths, findings disposition, limitations and proposed 05.04 scope. Include a concise Brazilian Portuguese summary in chat and the full handover text or an exportable Markdown attachment for external technical review; local path links alone do not transfer evidence to Chat. Provide safe supporting evidence or a redacted excerpt where necessary. If a gate fails, report partial work and the blocker; do not mark 05.03 Validated unless all mandatory in-scope acceptance criteria have passed. If passed, mark Validated pending technical/owner review, not Completed. Task 05.04 and Phase 06 remain unauthorised. Stop at the task boundary.

## Appendix A — Task 05.02 technical review (verbatim)

# NA02 — Task 05.02 Technical Review

**Version:** 1.0  
**Date:** 2026-12-08  
**Project:** NA02 — Sales & Demand Forecasting / Nowa Demand Intelligence  
**Reviewer:** ChatGPT Chat (technical supervision)  
**Authority reviewed:** OWN-06; approved Phase 05 Plan v1.0; Phase 04 repository handover R01–R04; NDS v1.0  
**Disposition:** Conditional GO for Task 05.03, subject to Project Owner approval and evidence reconciliation before environment mutation. Task 05.02 remains reported Validated, pending owner acceptance; Phase 05 remains In Development.

## 1. Review scope and provenance

The reviewer read the owner's supplied Codex summary and compared it with the actual Task 05.02 approval/start document, Phase 05 plan, architecture repository handover and Notebook Development Standard. The local WSL handover, archive receipt, reconciliation TSV, current controls, source-to-destination hash map and actual scaffold have not been transferred to the reviewer. Their absolute Linux paths in the summary are not accessible in this Chat environment. No local verification, file hash recomputation or test execution is claimed. All execution outcomes below are reported by Codex, not independently observed by the reviewer.

## 2. Acceptance assessment

| OWN-06 acceptance area | Reported evidence | Review disposition |
|---|---|---|
| Migration baseline | Existing repository reused; HEAD and index unchanged; 102 pre-existing tracked deletions remain recorded. | Consistent with scope; detailed before/after inventory and path dispositions require evidence confirmation. |
| Preservation | 139 snapshot files checked with SHA-256; all 40 Git-held historical versions included; both variants of 12 differing counterparts preserved; originals retained. | Favourable on reported evidence; confirm archive receipt, verified map, original staging/manifest context and any exceptions. Counts do not alone prove completeness. |
| Canonical governance | Records updated; OWN-06 and TR5.1-F01–F05 recorded; single active root AGENTS; 509 relative file links resolve. | Favourable on reported evidence; confirm canonical file inventory, version/path-only changes and active-task restrictions. Relative file links do not prove external links or anchors. |
| Minimal scaffold | notebooks/README.md created; TOML, Python syntax and Git ignore checks passed. | Favourable on reported evidence; confirm all required scaffold paths, safe examples and individual positive/negative ignore probes. Syntax checks do not prove runtime compatibility. |
| Scope and evidence | HEAD, index, .venv and requirements.txt match pre-task fingerprints; no entries staged; two prior Markdown hard breaks still flagged by git diff --check. | No reported scope breach. Confirm actual commands/exits, fingerprint coverage, no unauthorised remote action, and no removal of originals. Do not report an unqualified diff-check pass. |

The 102 deletions are prior working-tree changes (62 Windows metadata sidecars and 40 historical archive paths in the 05.01 baseline), not reported losses introduced by Task 05.02. They remain unresolved for Git disposition. The copy-first approach deliberately leaves original staging files intact. Neither this review nor a successful environment setup authorises their removal or a Git commit/push.

## 3. Review findings and proposed controls

| ID | Recommendation | Due |
|---|---|---|
| TR5.2-F01 | Before environment mutation, read the full local Task 05.02 handover, archive receipt, reconciliation TSV, source/destination hash map and canonical records. Confirm every OWN-06 acceptance item and actual scope, verify the scaffold and link/ignore evidence, and report any discrepancies. If material evidence is absent or preservation is not established, stop the affected work and return for review. | 05.03 preflight |
| TR5.2-F02 | Preserve the existing Git repository and frozen staging/archives; keep the 102 deletions, tracked archives, historical manifest context and two prior Markdown hard breaks explicitly recorded. Do not clean, stage, commit, fetch or push under 05.03. Prepare a targeted disposition and clean reviewed baseline for 05.04 or a separately authorised reconciliation task. Do not rewrite frozen evidence to satisfy a whitespace check. | 05.03–05.04 |
| TR5.2-F03 | Use Python 3.12 and the existing compatible project .venv if feasible. Inventory existing pins as constraints/evidence, not a resolver lock. Compare a minimal CPU-only dependency resolution before mutation, identify removals/upgrades/downgrades and stop for material conflicts rather than silently replace the owner environment. Preserve a recoverable before-state; generate a real resolver-produced exact lock using uv or an explicitly approved equivalent, record platform, interpreter, wheel/ABI and licence/notice evidence, actual imports and pip consistency. | 05.03 |
| TR5.2-F04 | Limit the environment to the minimal skeleton, lint/test tools (Ruff/Pytest) and approved notebook development support (IPykernel, with other notebook dependencies only if justified and authorised). Use the project's own interpreter; validate kernel launch using a bounded data-free probe if authorised. Do not remove unrelated stale kernelspecs or execute analytical notebooks. No forecasting frameworks, dataset acquisition, GPU or deployment work. | 05.03 |
| TR5.2-F05 | Verify physical backing storage attribution or establish a conservative verified capacity bound before downloads/installations. Retain approved resource limits (four workers, 6 GiB combined RSS target, 8 GiB stop/reduce, 10–20 GiB storage reserve). No large downloads, model weights or cloud services. Report actual commands/exits, lock hash, imports, lint/smoke results and remaining risks, not estimates as results. | 05.03–05.04 |

## 4. Proposed next task — 05.03 Environment Resolution & Verification

After explicit owner approval only: perform the evidence preflight; confirm WSL project root, Git state, interpreter, .venv, existing dependency pins and physical storage; choose the approved resolver and resolve a minimal CPU environment with exact, reproducible dependencies; preserve the existing environment unless a separately authorised change is needed; use only authorised free tooling and public package sources if network access for dependency retrieval is explicitly approved; verify installation and imports, package compatibility, safe config and limited data-free smoke/lint checks; document the notebook kernel configuration and evidence. No Git remote actions, source acquisition, model development, application implementation, deployment, spending or other-project changes. No broad global tool or kernel cleanup. If the existing environment cannot be reconciled safely, report alternatives before replacement. Task 05.04 remains Planned and requires approval. Phase 06 remains unauthorised; Track B remains on hold and DS-08 conditional.

## 5. Gate recommendation

Recommend owner acceptance of the reported copy-first Task 05.02 deliverable, conditional on confirming the full local evidence in the 05.03 preflight. No architectural redesign or repetition of the migration is indicated by the supplied summary. Git cleanup and the canonical versioned baseline are not complete. If the owner wants independent review of the detailed local evidence before acceptance, transfer the full handover, archive receipt and reconciliation evidence to Chat; redact credentials and private paths where appropriate. This document does not record a new owner approval or change any live project files.

## Appendix B — Codex Task 05.02 summary supplied by the Project Owner (verbatim)

A Task 05.02 foi executada e **validada no escopo da OWN-06**. A migração reutilizou o repositório Git existente, preservou os originais e criou a estrutura inicial, incluindo `notebooks/README.md`. A Task 05.03 aguarda autorização explícita.

### Technical handover

- **Preservation.** Verified SHA-256 for 139 files in the central `00-Archives/NA02/` snapshot. The snapshot includes all 40 Git-held historical versions and preserves both versions of the 12 differing counterparts. [Archive receipt](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/docs/project/approvals/NA02_Task05_02_Archive_Receipt_v1.0.md)
- **Governance and scaffold.** Updated the canonical records, recorded OWN-06 and TR5.1-F01–F05, and established a single active root `AGENTS.md`. All 509 checked relative file links resolved. The TOML, Python syntax and Git ignore checks passed. [Project status](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/docs/project/current/PROJECT_STATUS.md)
- **Git and environment.** `HEAD`, the index, `.venv/` and `requirements.txt` matched their pre-task fingerprints. Zero entries were staged. The 102 pre-existing tracked deletions remain recorded for separate disposition. The full `git diff --check` still reports the two pre-existing Markdown hard breaks in the frozen staging status file. [Git reconciliation](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/docs/project/approvals/NA02_Task05_02_Git_Reconciliation.tsv)

[Full British English handover, including commands, exit codes and remaining gates](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/docs/project/approvals/NA02_Task05_02_Handover_v1.0.md)

*Provenance note: Appendix B is the supplied summary only. Its absolute WSL paths refer to local evidence to be read by Codex, not attachments or files inspected by Chat.*
