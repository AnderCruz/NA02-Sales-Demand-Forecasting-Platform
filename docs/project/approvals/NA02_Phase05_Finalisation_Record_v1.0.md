# NA02 — Phase 05 finalisation approval and verification record

**Revision** 1.0 · **Date** 8 December 2026 · **Authority** OWN-09 and OWN-10

This portable derivative consolidates the owner approvals, technical reviews, local commit receipt and IDE evidence. Exact source bytes remain in the ignored local evidence area. The provenance table identifies whole files and extracted sections with SHA-256 and gives the digest of this derivative. [Evidence provenance](NA02_Phase05_Evidence_Provenance_v1.0.tsv)

## OWN-09 and the initial baseline

The Project Owner approved Task 05.04, TR5.4-F01–F05 and one exact-tree local commit. The local receipt confirms one ordinary commit on `main` with the message `Establish NA02 Phase 05 repository baseline`. It records 83 regular files and an empty staged diff after commit.

| Initial baseline identity | Verified value |
|---|---|
| Commit | `329ebed8f8e0f4bd88e57157b83ecf89f77790a1` |
| Parent | `d73688842e70071ecf042d02358c02cf37788883` |
| Tree | `6c122a171e0205637922e7db0a32576c23e3906a` |
| Pre-commit index SHA-256 | `d1f7f3d02c9d48bb7457e2aa10082a77d1a5900e1704d7d886d83f4814e0654b` |
| Post-commit index SHA-256 | `cf5269ff28734db18be897f4f1f8c91af659e3819cdaafeac3e391e5af39d4f4` |
| Candidate ZIP SHA-256 | `adec8cb80258009758f71e04469e0c1bae244d7feab5f8a45a8b8ec9c7fb8b16` |

The Task 05.04 technical review reconstructed the candidate tree, checked all 83 paths, modes, blob IDs and SHA-256 hashes, reviewed all 554 relative file links and reconciled the 42 applicable wheels with the lock. The subsequent independent verification reproduced the ZIP and tree results and accepted the reported local commit receipt. It relied on that receipt for live Git, archives, recovery and resource observations. OWN-10 preflight repeated the local identity and preservation checks. [Task 05.04 handover](NA02_Task05_04_Handover_v1.0.md)

## OWN-10 and finalisation

The Project Owner approved the technical verification of the exact local commit and authorised bounded finalisation under TR5.4-F02–F04, including one complementary local commit conditional on acceptance. Phase 05 remains In Development. Phase 06 remains Planned and requires explicit authorisation.

**Pass — owner-reported IDE evidence.** The owner confirmed an interactive VS Code notebook in WSL used the NA02 interpreter and returned the following result. The executable is shown relative to the project root.

```text
.venv/bin/python
42
```

| Finding | Finalisation evidence |
|---|---|
| TR5.4-F01 | The initial commit and tree were rechecked locally. Both remain the immutable initial baseline. |
| TR5.4-F02 | Configuration and full scaffold tests aligned both storage reserve settings to 20 GiB. Windows C: free space was measured above the floor. No runtime enforcement exists in the scaffold. |
| TR5.4-F03 | The bootstrap uses explicit uv selection and stops at failed guards or commands. Fourteen cases passed using stubs. The owner supplied the interactive notebook success. |
| TR5.4-F04 | The approvals, reviews, receipt and IDE evidence are recorded with provenance. The exact historical originals, requirements variant, both archive snapshots and recovery copy were verified. |
| TR5.4-F05 | Local-only controls continue. Remote publication, physical cleanup, Phase 05 closure and Phase 06 each require separate approval. |

The complementary commit identity belongs to the ignored post-commit handover. DS-08 remains conditional and Track B remains on hold.
