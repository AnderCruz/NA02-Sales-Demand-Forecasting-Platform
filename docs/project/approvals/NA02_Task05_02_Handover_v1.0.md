# NA02 — Task 05.02 technical handover

> Reviewed copy with portable local references. Exact source SHA-256: 485e91e0715ef738ed231b5b385787f355c3417d0b07864067c87006e6af3876.

**Date** 2026-12-08 · **Product** Nowa Demand Intelligence

**Phase** 05 — Repository & Development Environment · **Authority** OWN-06

Task 05.01 is Completed under OWN-06. Task 05.02 is **Validated**, pending Project Owner review. The authorised copy-first migration and minimal scaffold passed verification in the existing Ubuntu WSL2 repository. Phase 05 remains In Development. [Current task status](../current/NA02_Phase05_Task_Status.md)

## Delivered scope

- The external [archive receipt](NA02_Task05_02_Archive_Receipt_v1.0.md) records 139 verified files, including the 40 Git-held historical copies. Twenty-eight have identical local counterparts and 12 retain distinct Git and local versions. The 22 extra historical Markdown documents and the original replacement-manifest layout were preserved.
- The [migration map](NA02_Task05_02_Migration_Hashes.tsv) describes each source, snapshot path and destination checksum. Of 59 mapped inputs to the repository, 50 are byte-identical working copies and nine are documented revisions, including the root AGENTS. The canonical status, master plan, decisions, risk, evidence, traceability and compliance records were updated. The original approval contains the frozen Task 05.01 review and inventory in Appendices A and B. [Canonical records](../current/START_HERE_CURRENT.md) · [Root AGENTS](../../../AGENTS.md) · [OWN-06 approval](NA02_Task05_02_Approval_and_Codex_Start_v1.0.md)
- The scaffold contains a [root README](../../../README.md), CPython 3.12 [project metadata](../../../pyproject.toml), a package marker, an empty tests directory with a placeholder, [safe configuration examples](../../../config/local.example.toml) and [notebook guidance](../../../notebooks/README.md). Local artefacts are covered by scoped additions to [.gitignore](../../../.gitignore).

## Git reconciliation

The existing branch is `main` at `d73688842e70071ecf042d02358c02cf37788883`. The verified index SHA-256 is `93fecc0c827479aa8d2b5265ecca4e7a877d4fa5f9e967e8c000b7555dee3ffe`. The baseline had 12 modified documents, 102 tracked deletions, 42 untracked paths, zero staged entries and an ignored `.venv/`. The 42 include the newly supplied OWN-06 approval.

The final status had 13 modified tracked paths, 102 tracked deletions, 72 new untracked scaffold and governance paths, 43 ignored paths and zero staged entries. The only added tracked modification is `.gitignore`. The source `Current/` and `Archive/` copies remain in place. The 42 previously untracked staging paths are now ignored.

For a separately authorised Git operation, review the new canonical files as a targeted set, and review each tracked staging file, archive deletion and Windows metadata deletion against the preserved snapshot before deciding its index disposition. Keep historic archives and the retained local staging copies outside that future change set. [Git path reconciliation](NA02_Task05_02_Git_Reconciliation.tsv)

## Acceptance

| Criterion | Verdict | Result |
|---|---|---|
| Migration baseline | Pass | A stable baseline, unchanged Git index and recorded before-and-after status account for prior work. |
| Preservation | Pass | All 139 snapshot entries and their hash-map rows verified. Historical manifest exceptions are recorded in the receipt. |
| Canonical governance | Pass | One active root AGENTS. All 509 checked relative Markdown file targets resolved. File-target checks excluded anchors and external URLs. |
| Scaffold | Pass | Three TOML files and the Python package marker passed syntax checks. Thirty ignore cases and seven exceptions passed. Both local path examples have empty values. |
| Scope | Pass | The venv fingerprint covered 10,681 regular files and their tree metadata and stayed identical. The requirements checksum is unchanged. The Git index is unchanged and no staging, commits or remote operations occurred. |

## Command evidence

This record redacts the Windows Downloads path. Git status and diff checks ran with `GIT_OPTIONAL_LOCKS=0`. The Python helpers were transient local scripts under `<task-scratch>/task-05.02/`.

| Command | Exit and result |
|---|---|
| `pwd -P`, `uname -srmo`, `git rev-parse --show-toplevel --absolute-git-dir` | 0. Confirmed the requested existing Ubuntu WSL2 repository. |
| `git -C ../00-Archives/NA02 rev-parse --show-toplevel`, `realpath -e ../00-Archives/NA02`, `namei -l ../00-Archives/NA02`, `findmnt -T ../00-Archives/NA02 -o SOURCE,FSTYPE,TARGET,VFS-OPTIONS` | 128 for the Git probe, 0 for the path and mount checks. The archive destination is outside the Git worktree. The default sandbox mounted the parent filesystem read-only. |
| `df -B1 --output=source,size,used,avail,pcent,target . ../00-Archives/NA02 /mnt/c` | 0. WSL and the archive mount showed 917,059,928,064 bytes free. Windows C: showed 51,573,616,640 bytes free and 90% utilisation. Linux-to-VHDX attribution remains unverified. |
| `python3 -I -B -S <task-scratch>/task-05.02/preserve.py baseline` | 0. Compared two full baselines, verified the reference ZIP and manifest, confirmed 28 exact and 12 distinct archived counterparts and fingerprinted the venv. Used `git -c core.fsmonitor=false -c core.untrackedCache=false status --porcelain=v1 -z --untracked-files=all --ignored=matching --ignore-submodules=all`, `git ls-files --stage -z -- Archive` and `git cat-file blob <object-id>`. |
| `python3 -I -B -S <task-scratch>/task-05.02/preserve.py snapshot` | 0 under approved external write access. Copied and rehashed 139 files in the new snapshot. Protected original workspace paths remained stable during the copy. |
| `python3 -I -B -S - <task-scratch>/task-05.02/preserve.py` with the inline exclusive-copy command | 0. Checked the baseline again and copied 59 controlled files from the verified snapshot into the repository. |
| `(cd "$archive_path" && sha256sum --check --strict --quiet SHA256SUMS)`, `unzip -tq "$archive_path/staging/NA02_Staging_Phase05_Ready_v1.4.zip"` | Both 0. Snapshot hashes and ZIP CRC passed. The archive path is named in the receipt. |
| `awk '$2 ~ /^Current\// && length($1)==64 {print}' Current/NA02_v1.4_SHA256_MANIFEST.md \| sha256sum --check --strict --quiet` | 0, 0. All 57 staged originals verified after copying. |
| `python3 -I -B -S <task-scratch>/task-05.02/verify.py map` | 0. Wrote 139 migration rows and 157 baseline Git reconciliation rows. |
| `python3 -I -B -S <task-scratch>/task-05.02/verify.py verify` | 0. Rechecked the full archive, all destination hashes, preserved source tree and venv fingerprint, decision and ADR preservation, relative file targets, TOML and Python syntax, and new-file whitespace. The embedded `git check-ignore -z -v -n --no-index --stdin` probe exited 0. |
| `git -c core.fsmonitor=false diff --no-ext-diff --no-textconv --check -- .gitignore` and the same check for the full working tree | 0 for the scoped check. Full check exited 2 at the same two pre-existing Markdown hard breaks in the original `Current/PROJECT_STATUS.md`. |
| `git -c core.fsmonitor=false diff --no-ext-diff --no-textconv --shortstat`, `git -c core.fsmonitor=false diff --cached --no-ext-diff --no-textconv --shortstat` | Both 0. The tracked diff contains 115 paths, including 114 baseline paths and the authorised `.gitignore` change. The staged diff is empty. |
| `sha256sum .git/index .git/HEAD requirements.txt` | 0. All three match their recorded pre-state. |

## Remaining gates

Maintain the approved four-worker limit, 6 GiB combined RSS target, 8 GiB stop-or-reduce threshold and 10–20 GiB storage reserve. Confirm the Windows physical backing volume before larger workloads. Task 05.03 covers a compatible CPU-first lock, binary imports, toolchain and optional notebook kernel as separately authorised. Ruff, Pytest, package imports, installation and notebook execution were outside this task. Track B remains on hold and DS-08 remains conditional.

Project Owner review of Task 05.02 comes next. Task 05.03 remains Planned pending explicit authorisation. Source cleanup and Git disposition also await separate approval.
