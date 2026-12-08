# NA02 repository layout and Phase 05 Codex handover proposal

> Reviewed copy with portable local references. Exact source SHA-256: 5b2ccf42b904a35b86edee9cc27debca414d67180eb484e8e71d79abee45b185.

**Revision** 0.1 · **Date** 2026-12-08 · **Prepared in** Phase 04 / Task 01 · **Target** Phase 05 — Repository & Development Environment  
**Lifecycle of target phase** Planned · **Execution authority** Requires recorded Phase 04 technical review and explicit Project Owner Phase 05 approval, plus the relevant task/operations approvals.

## R01 — Proposed canonical layout

Working directory reported by the Project Owner is `<project-root>/` under WSL Linux. Proposed repository slug `NA02-Sales-Demand-Forecasting-Platform` and import namespace `na02`; verify existing repository and owner naming before acting. This is the intended layout after approval. No directory or file below was created on the owner’s machine here. Paths named as later homes do not imply a Phase 05 implementation obligation.

```text
NA02-Sales-Demand-Forecasting-Platform/
  AGENTS.md
  README.md
  pyproject.toml
  uv.lock or approved equivalent lock artefact
  .gitignore
  .env.example
  config/
    defaults.toml
    local.example.toml
  src/
    na02/
      domain/
      services/
      adapters/
        sources/
        persistence/
        forecasting/
      cli/
      api/
      ui/
      operations/
  tests/
    unit/
    contract/
    integration/
    model/
    e2e/
    security/
    performance/
  docs/
    project/
      current/
      approvals/
    contracts/
    verification/
    model/
    operations/
  .github/
    workflows/
      ci.yml
```

| Area | Ownership and initial scope |
|---|---|
| Root AGENTS and README | Place the controlled supplied AGENTS revision at root for Codex. README gives project purpose, data-rights/evidence tracks, environment build instructions only after tested, architecture and status links, approvals and current task. Keep accurate restrictions and known limitations. |
| Packaging and environment | Use `src` project layout, explicit Python 3.12 constraint aligned with actual runtime, reproducible per-project .venv outside Git and exact resolver-produced tested lock(s). Baseline records preserve the tested interpreter/runtime version and full dependency/notice list. [Python Packaging src layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) · [Python venv](https://docs.python.org/3.12/library/venv.html) · [uv lock/sync](https://docs.astral.sh/uv/concepts/projects/sync/). |
| Optional dependency strategy | Start with a CPU skeleton and only authorise dependencies genuinely needed for that task. Separate dev/test tools, later optional modelling/serving and isolated DL/GPU scope. Ruff/Pytest first if explicitly authorised for the environment; no framework/model library install merely to fill a path. Propose uv lock/sync only if availability and installation/tooling are authorised, or owner-approved equivalent tested hash/version lock for the platform. Do not generate a lock by hand or infer it from a dirty environment. Pin Python/version/platform and record notices and wheel/ABI smoke results for chosen tool. |
| Runtime config | Commit non-secret defaults/examples only. `.env.example` contains names and safe placeholders, independent of local secure configuration. Approved raw/processed/curated, manifests, DB sidecars, model cache and logs use named external workspace roots under controlled Linux volumes; repository-relative ignored `.local/` only if explicitly chosen. |
| Source, tests and docs | Scaffold only minimal approved package and smoke test if Phase 05 task authorises. Domain and feature implementation and validated fixtures belong to later phases. Canonical project controls, approved phase documents and design stay together under `docs/project/current/` with relative links maintained; root AGENTS has one active copy, linked from README. New implementation contracts, eval and ops evidence use specialised docs folders linking back to canonical controls. Owner governance logs are versioned with change history and no invented evidence. |
| Git excludes | Exclude actual data, raw/downloads, evaluation/holdout, local builds, Parquet, SQLite files/WAL/SHM, raw evidence dumps, pickles/model weights/checkpoints, logs, app tokens, `.venv/`, caches, local overrides, secrets, live `.env*` except safe example and local Archive/ZIPs. Verify existing ignored/tracked paths before editing. Approved authored fixtures can be admitted later by explicit scope and privacy/size checks; Phase 05 skeleton is not their approval. |
| CI skeleton | Proposed GitHub Actions workflow scoped to lint and smoke with Linux then verified Python/lock, minimum read permissions, isolated fork handling and no client or benchmark data, network credentials or production deployment. Pin approved actions to immutable commits and verify secret/cost policy. If remote/CI not approved, local checker is canonical evidence and workflow remains unexecuted. [GitHub Secure use](https://docs.github.com/en/actions/reference/security/secure-use). |

## R02 — Migration of the approved working set

| Input location | Transition at Phase 05 only | Preservation rule |
|---|---|---|
| Working staging ZIP(s), `Current/` | Merge the approved latest exact revisions, with signed-off closure and Phase 05 launch/approval available, into a dry-run file map. After reviewer/gate approval copy controlled docs into `docs/project/current/`, and only active AGENTS into root. | Compare checksums and recorded revision differences with the owner’s current files first. Retain one current logical version. Retain originals/legal approvals and evidence, version any necessary path-only edits, verify relative links. No bulk replacement of hand-edited files. |
| `Archive/` and previous zips | Preserve existing versioned archives at staging/archive destination outside repository with permitted access. Record SHA-256, version, scope and approved location/receipt in an archive index under `docs/project/approvals/`; import only approved non-redundant history as Git changes or approved records. | Do not delete or rewrite historical ZIPs or published reviews. No embedded old ZIP, credential, restricted data, oversized artifact or extra current copies. |
| Actual WSL checkout | Check all existing files, parent repository detection, branch/remote/worktree and whether owner already has venv/config. Use existing repo if confirmed and authorised. Record root/path safety and pre-state before any migration. | A nested or unexpected git root, unreviewed user work, mixed ownership or unresolved file overlap triggers a targeted reconciliation. Preserve unrelated changes. Initialisation/commit/remote actions require their approved scope. |
| From approved Phase 05 setup | Git becomes canonical for approved project artefacts; reviewed docs link to current register/decision and reproducible commands. | GitHub is an authorised mirror only. Do not assume remote, publish, push, protected merge or deployment rights. |

Do not silently rewrite frozen approved evidence if moving names. Phase 05 should generate a staged migration plan with additions, same revisions, true conflicts and explicit exceptions, and list path/link updates before applying it.

## R03 — Proposed Codex execution sequence (authorise one task/scope at a time)

| Proposed task | Work once approved | Required actual evidence and stop condition |
|---|---|---|
| 05.01 Read-only inventory and confirmation | Confirm path, workspace authority, actual Linux runtime and owner environment, existing repo, relevant files and case/link collisions. Verify approved docs and authority from the package and existing files. Capture baseline availability of Windows backing volume, venv, lock/pin tools and permissions. | Exact commands, exit codes and redacted values, root/repository/lock state, candidate resource gaps and preserved local changes. Stop conflicting mutation if repo root/UI or identity cannot be established. |
| 05.02 Migrate governance and scaffold | With verified file map and approval, lay out canonical docs, root AGENTS/README and minimal package/config, dependency and ignore files. Initialise a new repository only if absent and authorised after confirmed root; otherwise use the existing one. | Before/after paths/versions and hashes or reviewed diff, link verification and staging guard. No original archive touched. Preserve untracked/ignored local data. Never reset/drop files or create a remote as a side-effect. |
| 05.03 Resolve and verify environment | Use selected approved CPU-only minimal deps in existing compatible or approved individual .venv. Validate interpreter and resolution/Wheels/ABI/licence notices. Run lean smoke and lint. Document any dependency alternatives and their approval/evidence. | Actual resolved lock hash, package notices, OS/CPU/ABI/runtime versions and actual results. If dependency resolver yields incompatible or unavailable approved versions, report and propose an approved alternative. No uninstall or replacing owner .venv by default. |
| 05.04 Verify skeleton and transfer | Check package import, approved smoke and documented non-secret config defaults, lint/tests and git ignore/diff. CI workflow skeleton if in scope. No empirical feature or sample readiness asserted. Deliver signed/dated handover and update registers/status. | Exact exit codes, test counts, what was skipped, file inventory and secret-safe diff. Commit hash only if a commit was actually authorised and made. Technical review scope and owner Phase 06 decision remain separate. |

### Read-only command candidates and later smoke commands

These are instructions for future verified execution **after the authorised phase**. Reconcile with actual shell/path and available capabilities. Capture exact commands and separate exit codes, redact confidential filenames, absolute host details and tokens. Prefer read-only identity, file listing and env versions before changes.

| Future check | Candidate command (not run in Phase 04) | Interpretation |
|---|---|---|
| Confirm WSL directory and versions | `pwd -P`, `uname -sr`, `cat /etc/os-release`, `python3 --version`, `command -v python3`, `git --version`, `command -v uv` | Confirm Linux/WSL actual and Python interpreter before assuming lock compatibility. Missing tool is recorded, not installed automatically. |
| Repo root and unrelated changes | `git rev-parse --show-toplevel`, then `git status --short --branch` if a repo exists | A nonzero result outside Git is expected if none. A parent repo is not permission to initialise nested repo. Verify remote config only with redaction and authority. |
| Capacity and ABI | `lscpu`, `free -h`, `df -h .`, `ldd --version`; independently check free space on the backing Windows volume using an owner-approved read-only Windows mechanism | Linux VHD free is not enough. Check Windows disk, caps and path before larger assets. Optional GPU diagnostics not required for CPU skeleton. |
| Candidate smoke for authorised minimal environment | Use actual activated interpreter with `python -m pip check`, `python -m pytest -q` if installed/approved, `python -m ruff check .` if approved and supported; otherwise use the approved verified command documented by installed tool. | Include import from outside checkout after approved project installation if relevant, safe configuration/load test and real summaries. Only smoke scaffold, no model or dataset tests in Phase 05. |
| Ignore and diff | `git status --short`, `git diff --check`, filtered `git diff --stat` and `git check-ignore -- <test-path>` for controlled ignore probes | Preserve prior changes and redact credentials. No repository mutation in observational checks. |

## R04 — Transfer payload and start instruction

Transfer the reviewed archive/manifest, current status and master plan, OWN-01–03 plus signed Phase 04 closure/technical review, decision and ADR registers, phase launch scope, AGENTS, NEDS v1.1, Master Prompt and ADP, the architecture/data/serving/security/test designs, Phase 05 task/acceptance order, source/rights decisions and explicit limits on local workspace and network. Confirm this user's intended local WSL project directory and the approved capabilities separately from Work's scratch space. Do not send secrets, internal raw data, private model files or full environment dumps.

> Start instruction for future Codex session: after reading the recorded Phase 04 technical review and Project Owner approval for Phase 05, execute only the explicitly authorised repository/environment task in the confirmed WSL workspace. Start with the read-only inventory and compare Current versions before mutation. Respect the approved design, preserve prior files and separate dataset, spend, remote and next-phase permissions. Report actual commands, exit codes, paths, gaps and the next eligible task in the working control records.

Phase 05 verification does not authorise Phase 06 contract implementation or fixture generation. See [handover](NA02_Phase04_Task01_Handover_v0.1.md) and [project status](PROJECT_STATUS.md).
