# NA02 — Task 05.04 technical handover

**Date** 8 December 2026 · **Product** Nowa Demand Intelligence

**Authority** OWN-08 and TR5.3-F01–F05 · **Phase 05** In Development · **Task 05.04** Validated, pending technical and Project Owner review

OWN-08 accepts Task 05.03 as Completed. Task 05.04 verifies the local scaffold and prepares a selectively reviewed index against the existing HEAD. A separate staging receipt records the final index state after this handover is staged. A local commit, physical cleanup, remote access, Phase 05 closure and Phase 06 require separate Project Owner approval.

## Findings and checks

| Finding | Evidence |
|---|---|
| TR5.3-F01 — Locked environment | CPython 3.12.3 on Ubuntu WSL2, Linux x86-64 and glibc 2.39. uv 0.13.13 checked the unchanged lock offline. Both retained profiles matched it. There are 45 lock records, including 42 selected public wheels, the local editable package and two inactive PyPy dependencies. The owner environment has 44 distributions, including retained pip. The isolated profile has 43. No rebuild, installation or download was performed in this task. |
| TR5.3-F02 — Scaffold and notebook support | Ruff passed and the full applicable Pytest suite passed two tests with zero skips. The assertions exercise the installed editable source path and parse local configuration with CPU limits, loopback and empty external paths. An import outside the project root and native data-free numerical checks passed. IPykernel printed the expected project executable and `42`, then shut down. VS Code interactive kernel selection remains an owner-side check. |
| TR5.3-F03 — Preservation and reconciliation | Reverified the 139-file OWN-06 snapshot and 12 ZIP CRCs, 40 missing archive paths and their 28 matching and 12 differing counterparts. Reviewed 54 historical paths whose working files remain present. Verified each of the 62 old Zone.Identifier and mshield blobs as metadata. The supplement preserves eight further indexed versions and the local requirements variant. |
| TR5.3-F04 — Candidate index | The exact allowlist contains 81 additions, one update and 156 index-only historical removals, with 83 retained index entries. Local content and link checks passed on the preview. The separate receipt records the live index check, hashes and exceptions after handover staging. |
| TR5.3-F05 — Storage and recovery | C: is the confirmed backing volume from Task 05.03. At preflight it had 60,171,300,864 bytes free and Linux reported 915,158,982,656 bytes free. At the later check C: had 58,130,395,136 bytes free and Linux had 915,062,640,640 bytes free. The 20 GiB reserve was maintained. Preflight observed 12 GiB available RAM and zero swap use. The existing recovery copy remains under `.local/task-05.03/recovery-venv/`. |

The maximum sampled process-tree RSS was 156,680,192 bytes for native checks, 35,303,424 bytes for Pytest and 125,415,424 bytes for the kernel probe. The monitor sampled every 10 ms. It observed at most four processes in a measured tree. Native workload thread limits were set to one, and the four-worker, 6 GiB target and 8 GiB stop thresholds remain in force. These are sampled command-tree measurements.

## Artefacts and provenance

- `uv.lock` SHA-256 `64b4ce5475dce09d05413eaae5fd801844770d9f4c58b3e5da0293c960440581`. The inspected resolver binary SHA-256 is `fda5e412160c585c039bea2c455e43e7d1897f9894a2a76e5f6530fd8be7f313`. Its official PyPI wheel SHA-256 is `282acd989aab172885143c209d8ecf3b5cce1d38a8756f243567853039f26dde`.
- The dependency evidence TSV SHA-256 is `785c6700880a608f48e22593e82bfae4b51ca17ade7ab62fc33f0d9afd420271`. Recomputed 42 retained wheel hashes and compared the exact distribution versions between the retained profiles. PyPI and its file host are the documented package sources. [Dependency evidence](NA02_Task05_03_Dependency_Evidence.tsv)
- The exact OWN-08 transfer and canonical working copy have SHA-256 `83805d3450cdeac243c9a267f028aa30aa7bca6cde0eebe5ef176a683507e433`. The candidate uses portable references where prior evidence contained an absolute local home path or temporary directory. The exact source documents are retained. [OWN-08 record](NA02_Task05_04_Approval_and_Codex_Start_v1.0.md)
- The OWN-06 snapshot remains unchanged. Its checksum index SHA-256 is `36b84957663be6c7d5b19a2f7c713a3a52eda8609fa6f2b63363884008142e63`. The 18-file supplemental snapshot is `~/NowaAnalytics-Projects/00-Archives/NA02/2026-12-08-OWN-08-task-05.04/` with checksum index SHA-256 `2a0bc73e5b06bf4030dbebb53caf1ca57c2fa064ab90075a26e5f2b8949e5150`. The 49 and 15 unresolved historical links are preserved separately. The original root replacement manifest resolves all 15 file references inside its preserved layout. [OWN-06 receipt](NA02_Task05_02_Archive_Receipt_v1.0.md)
- `requirements.txt` remains a ten-pin historical inventory. The staged tree retains HEAD's original version with SHA-256 `9858b2224ab66b1a96ca0b5c3ff96a01afaf4355629e3b5e9a7995c82efe42d6`. The live newline variant is deferred and separately archived at SHA-256 `9205d8dfc3b2c6a659f4435702585dfe166a6f14464a42d2e14a446b9a40de2a`. [Git reconciliation](NA02_Task05_04_Git_Reconciliation.tsv)

## Commands and outcomes

| Command or probe | Actual exit and result |
|---|---|
| `git rev-parse --show-toplevel --verify HEAD`, `git symbolic-ref --short HEAD`, `sha256sum .git/index .git/HEAD requirements.txt uv.lock` and preflight porcelain status | 0. Confirmed `main` and HEAD `d73688842e70071ecf042d02358c02cf37788883`. The initial index SHA-256 was `93fecc0c827479aa8d2b5265ecca4e7a877d4fa5f9e967e8c000b7555dee3ffe`. Preflight had 14 modified, 102 deleted, 79 untracked, 46 ignored and zero staged entries. The exact before-index was copied into the ignored task area. |
| `python3 -I -B -S .local/task-05.03/final-check.py` and `python3 -I -B -S .local/task-05.04/preservation.py plan` | 0 on verified runs. The metadata classifier initially exited 1 on actual CR/NUL delimiters and passed after checking the real three-field and zone-marker formats. Values from the sidecars were withheld. |
| `python3 -I -B -S .local/task-05.04/preservation.py snapshot` | 0. Scoped external-write approval was used to create the non-overwriting 18-file supplement. |
| `df -B1 --output=source,avail,pcent,target . /mnt/c`, `free -h`, `swapon --show` | 0. Recorded resource observations above. |
| `uv lock --offline --no-config --no-sources --check --python "$PWD/.venv/bin/python"` and `uv sync --offline --no-config --no-sources --locked --all-groups --inexact --check --python "$PWD/.venv/bin/python"` | 0 with the verified existing uv binary. Lock resolved 45 records and owner check found no changes required. Repeat against the existing isolated plan with `--check` and without `--inexact` also exited 0. |
| `uv pip check --offline --no-config --python <isolated-python>` and `.venv/bin/python -I -B -m pip check` | 0 in both profiles. Pip found no broken requirements. The owner pip reported that its normal cache was unavailable. The check remained local. |
| `.venv/bin/python -I -B -m ruff check --no-cache src tests` and `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv/bin/python -I -B -m pytest -q -p no:cacheprovider` | 0 and 0. Ruff 0.17.6 passed and two Pytest tests passed, with zero skips. |
| `python -I -B` editable import from outside the repository root and monitored `.venv/bin/python -I -B .local/task-05.04/native.py` | 0. Local package 0.1.0 imported. Safe TOML and example checks passed. Native results were 11, 6, `[2.0, 2.0]` and `2/3`. Five loader probes found all libraries. |
| Monitored `timeout --kill-after=5s 45s .venv/bin/python -I -B .local/task-05.04/kernel-smoke.py` | 0. Verified IPykernel 7.4.0, the bundled `python3` kernelspec, the NA02 executable, result 42 and clean shutdown. The probe used the local loopback only and ran no notebook. |
| `git check-ignore --no-index -q -- <path>` | 32 individual positive probes exited 0. Eight intended safe exceptions and versioned paths each exited 1. |
| `git --literal-pathspecs rm --cached -- <verified paths>`, `git --literal-pathspecs add -- <verified paths>` and `git diff --cached --check --no-ext-diff --no-textconv` on the isolated preview | All exited 0 after the historical whitespace exception was accounted for. The review read actual prospective Git blobs. It found zero configured secret-pattern or private-path matches and zero tracked ignored files. The staged candidate is checked again after handover staging. |

The two historical Markdown hard breaks in the old staging status file remain preserved on disk and in the archive. The candidate retains 96 reviewed historical trailing-space lines in 21 documents, including the single trailing space on line 66 of the original Phase 04 ADR collection. The attribute only applies to those explicit historical files. The exact source files and nine portable candidate derivatives can intentionally differ in the working tree. This review covers relative file targets and local content, with anchors, external URLs, historical exposure and remote exposure outside the measured checks.

After review, seek an explicit decision on the exact staged baseline before creating any local commit. Phase 05 remains In Development and Phase 06 remains unauthorised. Track B stays on hold and DS-08 remains conditional.
