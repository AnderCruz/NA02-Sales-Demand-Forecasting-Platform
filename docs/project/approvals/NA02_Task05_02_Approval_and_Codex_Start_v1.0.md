# NA02 — Task 05.02 approval and Codex start

**Version:** 1.0 · **Date:** 2026-12-08 · **Project:** NA02 — Sales & Demand Forecasting (Nowa Demand Intelligence)  
**Owner authority:** OWN-06 (allocated in this handover) · **Phase:** 05 — Repository & Development Environment

## 1. Owner decision and scope

Verbatim Project Owner approval (Ander, conversation):

> Eu aprovo a Task 05.01, as cinco recomendações técnicas TR5.1-F01 a TR5.1-F05 e a criação da pasta 00-Archives para os projetos da Nowa Analytics. Autorizo o início da Task 05.02 no Codex, respeitando as condições estabelecidas.

Record Task 05.01 as Completed on the reported inventory and technical review, and Task 05.02 as Planned and authorised until execution begins. Phase 05 remains In Development; Tasks 05.03 and 05.04 remain Planned and unauthorised. This recorded approval supersedes the Task 05.01-only operational restriction in the staging AGENTS and launch instructions, for Task 05.02 only. It does not amend NEDS, ADP, NDS or the Master Prompt. Preserve OWN-01–05 and approved decisions/ADRs. Track B remains on hold; DS-08 remains conditional. No data acquisition, spending or remote action is authorised.

## 2. Task 05.02 — Governance Migration & Scaffold

**Objective:** establish a minimal, controlled local scaffold in the existing repository while preserving all pre-existing work and historical evidence.

**Inputs:** approved v1.4 Current set, manifest, Phase 05 plan, architecture handover R01–R04, the owner approval above and the technical review and inventory in Appendices A and B. Reference ZIP SHA-256: `2911c7f14a8065a3ab9b380ac7cf232072c279bb16f70630ef18a86c2a99d76d`. Read the actual controlled documents before making changes. The approved review conditions in Appendix A govern execution.

**Workspace:** `/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/`. Approved external archive root: `~/NowaAnalytics-Projects/00-Archives/NA02/`. Create only the necessary archive directories for NA02; do not modify other projects.

### Execution order

1. Reconfirm WSL, physical project root, Git root, HEAD/index/status, working tree and manifest. Capture a stable redacted before-state; concurrent changes or unresolved ownership/path conflicts block affected writes. Confirm the archive target is outside this and any other Git worktree, writable, not a symlink or overlapping the source, and has sufficient free space. Use a new non-overwriting snapshot directory; preserve unrelated files.
2. Prepare a path-by-path migration map. Account for the reported 12 modified documents, 102 tracked deletions (62 Windows metadata sidecars and 40 historical archive paths), 41 untracked paths and zero staged entries, reconciling against actual current counts rather than assuming they are unchanged. Preserve the 28 matching archive counterparts and both versions of the 12 differing counterparts, where confirmed, using exact Git blobs and local files without restoring over the working tree. Keep all historical manifest context, the 22 additional historical Markdown files, approved ZIPs and relevant original staging layout. Locate the approved v1.4 ZIP only within authorised known locations if needed; do not scan unrelated personal files. Check hashes and ZIP integrity, write an archive receipt and report missing/conflicting items. Do not copy credentials or unrelated sensitive data.
3. Copy before modifying any originals. Establish `docs/project/current/` for canonical controls, `docs/project/approvals/` for this approval, technical review, inventory, archive receipt and source-to-destination hash map, and a single active root `AGENTS.md`. Preserve original frozen bytes in the external archive; distinguish necessary link-only edits and genuine versioned control updates. Preserve original staging manifest semantics and create new destination-hash evidence, rather than repurposing the old manifest. Keep old staging copies inactive until separately authorised removal; ensure instructions identify only the canonical working set after verified migration. If links depend on the original Current layout, preserve that layout in the archive and record any unresolved historical exceptions (49 reported; 15 root manifest references require special care). No silent changes to historical evidence.
4. Create only the approved minimal scaffold as needed: root README, safe `.env.example`, minimal `pyproject.toml` with Python 3.12 constraint and no invented dependency lock, `config/defaults.toml`, `config/local.example.toml`, `src/na02/__init__.py`, `tests/` and `notebooks/README.md`. Do not overwrite unrelated files. Preserve `.venv/` and `requirements.txt` byte-for-byte where applicable. Notebook README follows NDS, uses the approved project interpreter, no empty notebooks, no confidential data and no notebook execution. Do not build domain logic, fixtures, API, dashboard, CI deployment or models.
5. Review and make scoped `.gitignore` additions while preserving useful existing rules: local staging/archive ZIPs, Windows metadata, secure local config, `.env*` except safe `.env.example`, `.venv/`, data and holdouts, caches, notebook checkpoints, generated artefacts, SQLite sidecars, model weights and logs. Verify representative matches and exceptions; do not imply tracked items become untracked automatically. Record the proposed targeted Git disposition for later approval. No staging, commits, push, fetch, remote contact, reset, clean, stash, restore over user files, `git rm`, or reinitialisation. No deletion of original staging or archive copies in this task; a later explicit removal approval is required after preservation verification.
6. Verify source and destination hashes, frozen original copies, all current relative file links (including any root AGENTS links), safe configuration syntax and ignore behaviour using available local read-only checks. Report historical exceptions separately; do not silently fix them. Record before/after Git status and diff, explicitly distinguishing prior changes from this task. Do not run tests that need unavailable dependencies; no installation, resolver lock generation, package removal, changes to kernelspecs, notebook runs, datasets, GPU work or external operations. Retain approved resource limits and identify Windows physical storage mapping as pending if not verified. Record exact commands and exit codes; do not disclose secrets.
7. Update the canonical working records (status, master plan, Phase 05 plan or task-status supplement, decisions, risks/issues, evidence, traceability and compliance as applicable). Record OWN-06 and TR5.1-F01–F05 as approved, not implemented merely by approval. Clearly identify the archive policy as owner-approved for all projects, with execution limited to NA02. Update the root AGENTS active task restriction for 05.02 only; after handover, stop pending approval for 05.03. Preserve historical launch instructions unchanged as historical evidence. Do not alter approved architecture or other decisions.

### Acceptance and handover

| Criterion | Required evidence |
|---|---|
| Migration baseline | Stable redacted before/after Git and file inventory, actual conflicts and path map. |
| Preservation | External archive receipt, exact hashes and distinct historical variants, original manifest context retained. |
| Canonical governance | Verified current controls and single active root AGENTS, approved task and archive decision recorded, link checks. |
| Scaffold | Minimal files and notebooks README present; safe examples, ignore probes, no dependency/lock changes. |
| Scope and evidence | Existing environment preserved, no staging/commit/remote actions or original deletion, exact commands/exits, limitations and next proposed task. |

If a conflict remains, stop affected operations and report what was safely achieved. Do not mark an incomplete migration as validated or completed. A copy-first scaffold can be delivered for review while source cleanup and Git reconciliation remain explicitly pending. Return a British English Markdown handover, with Brazilian Portuguese explanation, including links to local reports, exact test/check results, changes, risks and next eligible task. Task 05.03 requires separate owner authorisation. No new ZIP required for this local task.

## Appendix A — Technical review (verbatim supplied document)

# NA02 — Task 05.01 Technical Review

**Version:** 1.0  
**Date:** 2026-12-08  
**Project:** NA02 — Sales & Demand Forecasting / Nowa Demand Intelligence  
**Reviewer:** ChatGPT Chat (technical supervision)  
**Authority:** OWN-04, OWN-05; Phase 05 Plan v1.0; approved Phase 04 handover R02–R03  
**Recommendation:** GO for Task 05.02 subject to explicit owner approval of the migration scope and safeguards below. Phase 05 remains In Development.

## Review scope and evidence

The Codex handover reports a read-only inventory of the actual WSL workspace. This review assesses the supplied report; it does not independently execute commands on the owner's computer. The reference package `NA02_Staging_Phase05_Ready_v1.4.zip` was separately inspected in the Chat environment: 72 ZIP entries, CRC check passed, and all 57 manifest-listed files matched SHA-256. The reference ZIP SHA-256 is `2911c7f14a8065a3ab9b380ac7cf232072c279bb16f70630ef18a86c2a99d76d`; the manifest SHA-256 is `f6b8f2264c9c597d82c50b5016a427196000379dae566655980acddfd9a86a2d`. Both match the values reported by Codex. This verifies the reference package, not the live WSL filesystem.

| Task 05.01 acceptance area | Review outcome |
|---|---|
| Workspace identity and Git inventory | Pass for reported inventory; existing repository identified. |
| Controlled documents and versions | Pass for reported inventory and independently verified reference package. |
| Proposed migration map and relative links | Pass for design; historical link exceptions require preservation. |
| Python, virtual environment and tool inventory | Pass for inventory only; executable imports, resolver lock and tests remain unverified. |
| Resource inventory | Pass for WSL observations; Windows backing-volume attribution remains unverified. |
| Read-only task boundary | Reported compliant; no direct observation of the live session. Concurrent filesystem changes were reported and require a new baseline before mutation. |
| Owner sign-off | Pending. |

## Implementation conditions

### TR5.1-F01 — Preserve and reconcile Git pre-state
Reuse the confirmed repository; do not initialise another. Before mutation, capture a stable, redacted HEAD/index/worktree baseline, recheck the root and all conflicting paths, and distinguish pre-existing user changes from the authorised migration. The report lists 12 modified documents, 102 tracked deletions (62 Windows metadata sidecars and 40 archive paths), 41 untracked paths and no staged entries. Of the 40 archive paths, 28 have byte-identical local counterparts and 12 have differing bytes; preserve distinct versions and verify their origin before treating them as duplicates. Do not reset, clean, stash, restore over user files, stage wholesale, commit, push, fetch or contact the remote within this proposed task scope. Local upstream parity is not remote verification. Stop before any unresolved destructive or conflicting operation.

### TR5.1-F02 — Preserve archives and migration provenance
Proposed sibling archive root (requires owner approval): `~/NowaAnalytics-Projects/00-Archives/NA02/`. Use a versioned, non-overwriting subdirectory for pre-migration evidence. Copy approved staging documents and archives first, verify hashes, retain the original layout context and historical manifests, and record receipts plus a source-to-destination map. Preserve relevant distinct Git-held historical versions separately from local counterparts. Review 49 historical unresolved file references and the 15 root replacement-manifest links that depend on the original Current layout. Preserve originals rather than silently rewrite them. Document unresolved historical links as historical exceptions. Do not delete source copies until preservation and reconciliation have been verified and the deletion specifically authorised. Protect untracked and ignored user data. Do not copy credentials or unrelated sensitive material.

### TR5.1-F03 — Canonical minimal scaffold
Use `docs/project/current/` for approved controls, `docs/project/approvals/` for approval and migration evidence, a single active root `AGENTS.md`, and the minimal approved package/configuration/README scaffold. Add `notebooks/README.md` under the approved NDS; no empty notebooks or notebook execution. Update necessary path references with a reviewed diff, preserve frozen source bytes and manifest meaning, and verify canonical links. Review ignore rules for archives, staging ZIPs, Windows metadata, secrets and safe `.env.example`, local data, caches, database sidecars, models and logs. Existing tracked paths are not untracked by ignore rules alone. Preserve unrelated modifications; record a proposed targeted Git disposition rather than stage changes. The two Markdown hard breaks flagged by `git diff --check` are pre-existing checksum-matched content, not grounds for silently rewriting frozen documents.

### TR5.1-F04 — Environment boundaries
Preserve `.venv/` and `requirements.txt`; the ten reported pins match installed metadata and pip check passed, but that is not a tested resolver lock or binary-import/ABI validation. Do not install, remove or resolve packages, generate a lock, execute notebooks or change kernelspecs in Task 05.02. Ruff, Pytest and IPykernel are absent from the inspected project environment. VS Code extensions are visible; the three user kernelspecs point to missing executables. Address project tooling and an appropriate project kernel in the authorised Task 05.03 scope (or later), without modifying unrelated user kernels.

### TR5.1-F05 — Storage and operational limits
Reported free space is approximately 854 GiB within the WSL filesystem and 48 GiB on Windows C:, with C: at 90% utilisation. The physical backing-volume mapping is not verified. Do not treat virtual filesystem capacity as physical capacity. Recheck the backing volume before larger workloads; retain the approved 4-worker, 6 GiB RSS target, 8 GiB stop/reduce threshold and 10–20 GiB storage reserve. No acquisition, model training, GPU workload, external deployment or paid services in Task 05.02.

## Task 05.02 proposed acceptance evidence

- Stable before/after Git and file inventory, reconciled path map, and explicit outstanding conflicts.
- Archive receipt and checked hashes, preservation of historical variants and original manifest contexts.
- Canonical approved documentation, root AGENTS and minimal scaffold including notebooks/README.md; relative link and ignore checks with historical exceptions recorded.
- Exact commands and exit codes for the checks performed, redacted diffs, no dependency or remote actions, and no claims of implemented product features.
- Updated project records and a handover for review; do not advance to Task 05.03 without authorisation.

## Verdict

The inventory objective is satisfied on the evidence supplied; no repeat of Task 05.01 is recommended. Formal completion and the next task require Project Owner sign-off. The dirty working tree is a migration risk, not a reason to restart the project. Unresolved file conflicts are a stop condition for the affected mutation, and actual environment verification is deferred to Task 05.03. Track B remains on hold; DS-08 remains conditional. No live repository change was made by this reviewer.


## Appendix B — Codex Task 05.01 inventory (verbatim supplied report)

Concluí o inventário de leitura da Task 05.01. Os 57 documentos cobertos pelo manifesto v1.4 passaram na verificação SHA-256. O repositório existente pode ser reutilizado, mas a árvore de trabalho tem alterações e exclusões que precisam ser reconciliadas antes da migração. A Task 05.02 aguarda sua autorização.

# NA02 — Phase 05 / Task 05.01 technical handover

**Product** Nowa Demand Intelligence  
**Date** 8 December 2026, São Paulo time  
**Lifecycle** Task 05.01 **Validated**, pending Project Owner review. Phase 05 **In Development**. Task 05.02 **Planned**.  
**Deliverable** Read-only inventory and proposed migration map in this conversation. Zero file changes by Codex.

## Authority and acceptance

The inspection followed `NA02_PHASE_05_CODEX_START.md` under OWN-04. NEDS v1.1, the Accelerated Development Protocol v1.0, the NA02 Master Prompt and the Notebook Development Standard v1.0 were reviewed alongside the full 58-file `Current/` set. The Phase 04 closure and approved registers govern the current disposition of PO-NA02-019–024, ADR-01–08 and TR4-F01–F05. Earlier launch instructions and proposal labels are historical records. OWN-05 and PO-NA02-GOV-004 establish the plural root `notebooks/` convention for the future scaffold. Track B remains on hold and DS-08 remains conditional. [Task 05.01 launch](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/Current/NA02_PHASE_05_CODEX_START.md) · [Phase 04 closure](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/Current/NA02_Phase04_Closure_v1.0.md)

| Check | Verdict | Evidence |
|---|---|---|
| Project root, WSL identity and permissions | **Pass** | Exact requested path confirmed as the Git and WSL workspace. Ubuntu 24.04.4 LTS, WSL2 kernel `6.18.58.1-microsoft-standard-WSL2`, x86-64, Bash, UID 1000. |
| Approved documents and package integrity | **Pass** | All 57 manifest entries matched both the workspace and ZIP. The manifest itself was byte-identical between the two. All 72 ZIP entries passed CRC. |
| Relative links and path collisions | **Pass for Current** | All 438 relative Markdown file references resolved, including in the proposed layout. No case-folded collisions or symlinks were found in the checked trees. Historical archive links have exceptions recorded below. |
| Git root, local changes and remote presence | **Pass for inventory** | Existing repository on `main`, one worktree and one configured remote. Unstaged changes require reconciliation before migration. |
| Python and installed dependencies | **Pass for inventory** | System and project CPython 3.12.3. All ten existing pins match installed metadata. `pip check` exited `0`. |
| Notebook and development tooling | **Pass for inventory** | VS Code Python and Jupyter extensions are visible. A usable project kernel and the planned lint and test tools are absent from the inspected environment. |
| CPU, RAM, swap and Linux storage | **Pass** | Capacity observed directly in WSL. |
| Windows backing volume attribution | **Unverified** | Windows `C:` free space measured. One standard-location VHDX candidate was found on `C:`, but the mapping from that file to Linux `/dev/sdd` remains unverified. |

## Findings

**Documentation and archives.** The root ZIP was initially readable, then disappeared from the project path while the inspection was in progress. During the same inspection, the visible `Current/` set changed from 43 to 58 Markdown files. A same-size ZIP was subsequently located in Windows Downloads and inspected there in place. Its SHA-256 is `2911c7f14a8065a3ab9b380ac7cf232072c279bb16f70630ef18a86c2a99d76d`. The manifest SHA-256 is `f6b8f2264c9c597d82c50b5016a427196000379dae566655980acddfd9a86a2d`. A preliminary check using transcribed hashes produced spurious differences. The subsequent check against the original manifest superseded it. [SHA-256 manifest](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/Current/NA02_v1.4_SHA256_MANIFEST.md)

- The archived v1.3 baseline contains 43 `Current/` documents. Relative to that baseline, v1.4 has **31 byte-identical documents, 12 revised documents and 15 additions**, including the manifest. The current status is rev. 0.9, the master plan rev. 0.8, the decision register rev. 0.8 and the ADR register rev. 0.5.
- All **14 packaged `Archive/` files** were present and byte-identical. The local archive also has **22 additional historical Markdown files** in two preserved review directories. All **11 local archival ZIPs** passed CRC.
- The three historical replacement manifests under `Archive/` have **49 unresolved relative references** to their original `Current/` layout. The root Phase 02 replacement manifest resolves 15 references today. Those 15 references would break if the staging `Current/` tree were removed without preserving the manifest’s original context. Link validation covered relative file targets. Anchors and external URLs were outside the check.

**Git.** Git 2.43.0 reported `main` at `d73688842e70071ecf042d02358c02cf37788883`, with a local upstream reference at `0` ahead and `0` behind. Remote URLs were withheld and remote connectivity was untested. The parent directory returned exit `128` for `git rev-parse --show-toplevel`. The final working tree had **12 modified documents, 102 tracked deletions, 41 untracked paths, zero staged entries and one ignored `.venv/`**. Of the deletions, 62 are Windows metadata sidecars and 40 are historical archive paths. For those 40 archive paths, 28 had byte-identical local counterparts and 12 had different bytes at their candidate paths. The index and `HEAD` hashes were identical across the final checks.

**Python and tools.** `.venv/bin/python` resolves to `/usr/bin/python3.12`, with `include-system-site-packages = false`. The observed ABI is `cpython-312-x86_64-linux-gnu`, with glibc 2.39. Project pip is 26.3 and system pip is 24.0. The ten matched pins are `cloudpickle 3.1.3`, `joblib 1.6.0`, `narwhals 2.30.0`, `numpy 2.5.5`, `pandas 3.1.2`, `python-dateutil 4.0.0`, `scikit-learn 1.9.1`, `scipy 1.18.1`, `threadpoolctl 3.8.0` and `tzdata 2026.6`. Pip is the only installed distribution outside that list. `requirements.txt` records the observed pins. A resolver-produced lock, binary imports and wheel compatibility remain unverified for Task 05.03.

- Make 4.3, GCC 13.3.0, SQLite 3.45.1, GitHub CLI 2.45.0 and VS Code Server 1.149.0 were detected. The Docker launcher resolved on a Windows-mounted path. Docker engine availability remains unverified.
- `uv`, `pip-tools`, `pipx`, Poetry, PDM, Conda, Ruff, Pytest and Jupyter CLI commands were absent from the inspected PATH. The project venv also lacks Ruff, Pytest, IPykernel, Jupyter, `nbformat` and `nbconvert`.
- VS Code Server has Python and Jupyter extensions. All **three user kernelspecs** found in standard search locations point to missing executables. The repository has no `notebooks/` directory or `.ipynb` files. Existing `.gitignore` rules cover `.venv/`, `.env`, raw data and notebook checkpoints. Probes for staging ZIPs, `Archive/`, `.env.local`, `.ruff_cache/`, `.local/`, processed data, SQLite sidecars, model weights and logs found no matching rule.

**Capacity.** WSL exposed an Intel Core i7-11800H, eight physical cores and 16 logical CPUs, 15 GiB RAM with 12 GiB available, and 4 GiB swap with zero used. The visible cgroup files showed no finite CPU, memory or swap limit. The workspace sits on ext4 `/dev/sdd`, with **917,073,584,128 bytes free**. Windows `C:` showed **51,583,688,704 bytes free** and **90% utilisation**. The project venv occupies 361 MiB and the archive approximately 15 MiB. These are point-in-time readings. Retain the approved CPU-first caps of four workers, a 6 GiB combined RSS target, an 8 GiB stop-or-reduce threshold, and a 10–20 GiB storage reserve for later bounded workloads. GPU execution and workload performance remain unverified.

## Command evidence

Commands below were executed in the confirmed project root unless a different path is shown. Exit codes refer to the individual check or pipeline stages.

| Commands executed | Exit and observed result |
|---|---|
| `pwd -P`, `uname -srmo`, `cat /etc/os-release`, `cat /proc/sys/kernel/osrelease`, `id -u`, `id -un`, `ps -o comm= -p "$$"`, `namei -l "$PWD"` | All `0`. Confirmed the requested Ubuntu WSL2 workspace. `stat -c '%a %U:%G %F %n'` recorded mode `755` on the root, `Current/`, `Archive/` and `.venv/`, and `555` on the protected directories. No write probe was performed. |
| `ls -la`, `find . -maxdepth 1 -printf '%y %f\n'`, `find Current -maxdepth 2 -printf '%y %P\n'`, `find Archive -maxdepth 2 -printf '%y %P\n'`, `find Current Archive -type l -printf '%p -> %l\n'`, `wc -l Current/*.md` | All `0`. Final root contains `.git`, `.venv`, `Current`, `Archive`, `.gitignore`, `requirements.txt`, `REPLACEMENT_MANIFEST.md` and the three protected directories. `wc` counted 4,368 newline characters across 58 Markdown files. |
| `unzip -Z -1 NA02_Staging_Phase05_Ready_v1.4.zip`, `unzip -p NA02_Staging_Phase05_Ready_v1.4.zip "Current/$doc"`, individual `cat Current/<document>` reads and `sed -n` reads of NEDS and the Master Prompt | `0` for the listing and successful reads. After the root ZIP disappeared, `unzip -t NA02_Staging_Phase05_Ready_v1.4.zip` exited `9` and `sha256sum NA02_Staging_Phase05_Ready_v1.4.zip` exited `1` at that path. The scoped staging-file search returned no match. The wider retry exited `2` on inaccessible `/tmp` directories. |
| Manifest pipeline reproduced below, `sha256sum Archive/*.zip`, and `python3 -I -B -S -` with inline inspection of ZIP contents, `hashlib.sha256`, `ZipFile.testzip()`, case-folded paths and Markdown file targets | Manifest pipeline `0, 0`. Archive hash command and final inline inspections `0`. The original root-path Python integrity attempt exited `1` with `FileNotFoundError`. Final verification used the Windows Downloads copy and the workspace manifest. |
| `git --version`, `git rev-parse --show-toplevel --absolute-git-dir --git-common-dir --is-inside-work-tree`, `git -C .. rev-parse --show-toplevel`, `git symbolic-ref --short HEAD`, `git rev-parse --verify HEAD`, `git rev-list --left-right --count 'HEAD...@{upstream}'` | `0` except for the parent Git probe, which exited `128`. Confirmed Git root, branch, commit and local upstream comparison. |
| `git -c core.fsmonitor=false -c core.untrackedCache=false status --porcelain=v1 --branch --untracked-files=all --ignored=matching --ignore-submodules=all`, `git ls-files -z`, `git worktree list --porcelain`, `git remote \| wc -l`, `git config --local --name-only --get-regexp '^remote\..*\.(url\|pushurl)$' \| wc -l` | All `0`, including the counting pipelines. Status and diff checks used `GIT_OPTIONAL_LOCKS=0`. `git ls-files` counted 158 tracked paths, including five tracked ZIP paths. Archive comparison used `git ls-files --deleted -z -- Archive` and `git cat-file blob ":$path"` against local candidate files. |
| `git -c core.fsmonitor=false diff --no-ext-diff --no-textconv --shortstat`, the corresponding `diff --cached --shortstat`, and `git -c core.fsmonitor=false diff --no-ext-diff --no-textconv --check` | `0`, `0`, `2`. The unstaged diff reported 114 tracked paths changed. The staged diff was empty. `--check` flagged the two trailing-space Markdown hard breaks on lines 3 and 4 of the checksum-matched status document. [PROJECT_STATUS.md](/home/anderjcruz/NowaAnalytics-Projects/NA02-Sales-Demand-Forecasting-Platform/Current/PROJECT_STATUS.md:3) |
| `git check-ignore -v --no-index -- .venv/ Archive/ NA02_Staging_Phase05_Ready_v1.4.zip .env .env.local .env.example .ipynb_checkpoints/demo notebooks/.ipynb_checkpoints/demo .ruff_cache/demo .local/demo data/raw/demo data/processed/demo forecasts.sqlite-wal model.pt app.log` | `0`. Five probes matched existing rules. The command returns success when at least one supplied path matches. |
| `command -v "$tool"`, `python3 --version`, `python3.12 --version`, `.venv/bin/python --version`, `.venv/bin/python3 --version`, `readlink -f .venv/bin/python`, `cat .venv/pyvenv.cfg`, `ls -1 .venv/bin` | Python and venv checks `0`. PATH probes returned `0` for found commands and `1` for missing commands. Pip version, inventory and consistency checks each exited `0` using the invocation below. |
| `make --version`, `gcc -dumpfullversion`, `sqlite3 --version`, `rg --version`, `dpkg-query -W`, and `python3 -I -B -S -c` probes for VS Code and kernelspec metadata | All `0`. Kernelspec paths and arguments were withheld. `test -d notebooks && test -f notebooks/README.md` exited `1`. |
| `lscpu`, `nproc`, `free -h`, `swapon --show`, `ldd --version`, `findmnt -T . -o SOURCE,FSTYPE,TARGET`, `df -hT .`, `df -i .`, `du -sh Current Archive .venv .git`, `findmnt -M /mnt/c -o SOURCE,FSTYPE,TARGET,AVAIL`, `df -B1 --output=source,size,used,avail,pcent,target . /mnt/c`, `lsblk -ndo NAME,TYPE,SIZE,MODEL`, `wslpath -w /` | All `0`. `test -e /dev/dxg` and the WSL interop entry probe each exited `1` in the session. The VHDX discovery used path and file metadata only. |

```bash
awk '$2 ~ /^Current\// && length($1)==64 {print}' \
  Current/NA02_v1.4_SHA256_MANIFEST.md | sha256sum --check --strict

for pip_cmd in --version list check; do
  env PIP_CONFIG_FILE=/dev/null PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 .venv/bin/python -I -B -S -c \
    'from pathlib import Path; import runpy, sys; sys.path.append(str(Path(".venv/lib/python3.12/site-packages").resolve())); runpy.run_module("pip",run_name="__main__",alter_sys=True)' \
    "$pip_cmd"
done
```

## Proposed Task 05.02 migration map

| Source or area | Proposed disposition after separate authorisation |
|---|---|
| Existing Git repository | Reuse the confirmed repository. Recheck `HEAD`, index, status and working-tree hashes at the start. Review the 40 archive-path deletions and 62 metadata deletions individually before any staging. Preserve the 12 distinct historical archive revisions in their historical context. |
| `Current/AGENTS.md` | Place a single active copy at root `AGENTS.md` with explicit links to the canonical controls. Retain the original staging revision as evidence. |
| Other verified `Current/*.md` | Place the canonical working set under `docs/project/current/`. Preserve the original v1.4 manifest with its staging-path meaning and record a source-to-destination hash map. Review any path-only edits. The in-memory layout resolved all 438 checked links. |
| `Archive/`, staging ZIP and replacement manifests | Preserve the original archives, 22 extra historical Markdown files and original layout context in the owner-approved archive location outside the repository. Record versions, hashes and receipt in `docs/project/approvals/`. Preserve historical manifest links with their corresponding snapshot. |
| `.gitignore`, `.venv/`, `requirements.txt` | Preserve the existing environment and pins. Review ignore coverage for archives, Windows sidecars, secure local configuration, data, caches and generated artefacts while retaining the safe `.env.example` path. Keep dependency resolution and environment validation in Task 05.03. |
| Root scaffold | Add the approved minimal `README.md`, package and safe configuration skeleton, plus `notebooks/README.md` covering interpreter selection, execution and authorised data access. Keep notebook tooling optional. |

**Gate recommendation.** Review and authorise Task 05.02 for the verified file map and minimal scaffold once the archive destination and treatment of the existing Git deletions are agreed. The read-only inspection ends at Task 05.01.