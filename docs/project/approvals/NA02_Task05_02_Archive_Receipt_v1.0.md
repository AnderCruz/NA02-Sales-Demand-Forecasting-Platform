# NA02 — Task 05.02 archive receipt

**Version** 1.0 · **Date** 2026-12-08 · **Authority** OWN-06, TR5.1-F02

The snapshot was copied into a new directory at `~/NowaAnalytics-Projects/00-Archives/NA02/2026-12-08-OWN-06-task-05.02-v1.4/`. The directory is outside the repository, with owner-only directory access. The source files remain in place.

| Snapshot area | Verified files | Contents |
|---|---:|---|
| `staging/Current/` | 58 | Approved v1.4 documents, including the original manifest and staging AGENTS. All 57 manifest entries match. |
| `staging/Archive/` | 36 | 14 packaged archive files and 22 additional historical Markdown files. Eleven ZIPs passed CRC. |
| `staging/` root | 5 | The v1.4 reference ZIP, OWN-06 approval with Appendices A and B, original Phase 02 replacement manifest, pre-migration `.gitignore` and `requirements.txt`. |
| `git-index/Archive/` | 40 | Exact Git blobs from pre-migration index paths. Twenty-eight match their live counterparts. Twelve differ and retain both versions. |
| **Total covered by `SHA256SUMS`** | **139** | `sha256sum --check --strict --quiet SHA256SUMS` exited 0 at the snapshot root. |

The SHA-256 of the snapshot checksum index is `36b84957663be6c7d5b19a2f7c713a3a52eda8609fa6f2b63363884008142e63`. The preserved v1.4 ZIP SHA-256 is `2911c7f14a8065a3ab9b380ac7cf232072c279bb16f70630ef18a86c2a99d76d`. Its 72 entries passed CRC. The original v1.4 manifest SHA-256 is `f6b8f2264c9c597d82c50b5016a427196000379dae566655980acddfd9a86a2d`. Its entries retain their original `Current/` paths.

The root Phase 02 manifest retains its 15 resolvable file references in `staging/`. The Phase 02, 03 and 04 replacement manifests under `staging/Archive/` retain 15, 16 and 18 unresolved relative file references respectively. The Git-held copy at `git-index/Archive/Archive/Phase02_REPLACEMENT_MANIFEST.md` retains a further 15 unresolved references. These are historical path exceptions. The files and their original ZIP context were preserved.

The snapshot excludes Windows metadata sidecars, the virtual environment, credentials, datasets and unrelated project content. See the [source-to-destination hash map](NA02_Task05_02_Migration_Hashes.tsv) and [Git path reconciliation](NA02_Task05_02_Git_Reconciliation.tsv).
