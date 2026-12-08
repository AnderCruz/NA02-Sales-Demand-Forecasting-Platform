# NA02 Phase 04 Independent Technical Review

**Revision** 1.0 · **Date** 2026-12-08 · **Phase/task** 04/01 · **Review ID** TR-REVIEW-04 · **Disposition** Recommend GO to Phase 05 subject to Project Owner approval and the conditions below. Phase 04 remains In Development; Phase 05 remains Planned. This review is not an approval or implementation certificate.

## Scope and reproducible document checks

Reviewed the Phase 04 design, test strategy, ADR collection, repository transfer and governance overlay against the supplied v1.3 baseline and earlier approvals. Incoming ZIP SHA-256 `f6f46604a58987efc5b693328fc4daa5d4099a2adb06c0653a806be0d4f8d8ab`; baseline SHA-256 `d406bb9b9515a8545eba9bd868a13067285e33a07788475010ab89232265991f` matches P04-IN01. Both ZIP CRC checks returned no bad member. The simulated overlay has 43 baseline Current documents, nine replacements, nine additions, 34 unchanged files and 52 resulting documents before this review. The incoming ZIP has 19 files including the transport manifest. A Python check resolved all 419 local Markdown file references in the merged Current tree (file existence, not anchor or external URL verification). Seven accumulating control records retain every prior line except revision headers. Both phase tables contain all 14 expected states. All 49 expected unique requirement IDs, ten TF IDs, 16 review-condition IDs and 20 test IDs were verified. The seven governing/closure/launch file hashes were independently compared with the values in EVIDENCE_LOG. Prior approval rows remain unchanged. Work reports seven Mermaid blocks checked textually; this review did not render diagrams. No local owner machine, software, data acquisition, model, security, operational tests or external source re-verification was performed.

## Technical assessment

The local modular Python design with separate batch and thin read/interaction processes is proportionate to the approved workload. C01–08 separate data, features, models, publication and consumers; shared scoped projection avoids divergent forecast values. ADR-05 correctly avoids claiming a cross-filesystem/SQLite atomic transaction: durable file-first publication and a single catalogue visibility transaction, pinning and fail-closed integrity provide a defensible design subject to later fault tests. Human disposition writes are separate from immutable forecast data. Keep the WSL single-owner threat boundary distinct from a retailer tenancy, and keep Track B on HOLD. Data contracts and temporal policy, provider train-only access, cohort selection, final holdout isolation and conditional DL remain gated; DS-08 is not authorised by architecture sign-off. Normalised sales do not demonstrate physical UK units or latent demand. The repository/transfer proposal is a controlled plan rather than an observed environment. A minimal CPU scaffold and measured lock before analytics dependencies are appropriate. Do not treat implementation estimates or future test plans as achieved performance.

## Review conditions proposed for owner approval

| ID | Finding and required action | Due / evidence |
|---|---|---|
| TR4-F01 | Keep Phase 05 incremental. Start 05.01 read-only inventory; confirm actual WSL root, parent Git root, pre-existing changes, interpreter, disk backing and permissions. Before migration resolve conflicts, verify hashes and relative links, record archive receipt outside Git, move only one active AGENTS to root and give it explicit canonical docs paths. Preserve old ADR descriptions as historical proposals while making approved dispositions unambiguous in current index/collection. No reset, removal, remote or unapproved tooling. | 05.01–05.04; approved file map, diff, link checks, environment evidence and task permissions. |
| TR4-F02 | Keep dataset approval separate. Before qualification define a training-prefix-only selection and evaluator custody, with explicit benchmark-as-of assumptions (unknown historical availability cannot become observed point-in-time evidence). Require common normalisation scale or justified conversion for additive roll-ups and pooled scale-dependent metrics; otherwise suppress them or label per-series metrics. No UK/latent-demand extrapolation, no provider eval access, no final test tuning. | 06–09 and 13; source permission, coverage and unit contracts, frozen manifest and tests T02–06/T19–20. |
| TR4-F03 | Retain immutable publication and one logical writer. Test durability on actual Linux-side filesystem, interrupted publication, ack-loss replay, reference corruption and pin/revocation races. Clarify CSV receipt: a server may prepare/verify a complete artefact but cannot guarantee complete client delivery on interrupted transport; expose digest/length and distinguish attempted, completed generation and verified receipt. Do not claim universal zero RPO. | 06 contract and 14A/C/D, T07–09/T12/T18. |
| TR4-F04 | Keep Track A on loopback with explicit role/scope checks; same-owner filesystem trust is not commercial multi-tenant isolation. Keep protected review/audit and secrets outside public paths; verify actual auth, permission, leakage, accessibility and retention controls before release. No external service, pilot hosting or exposure without separate approval. | 05 configuration boundaries, 06/07 and 14A–F; T13–16/T18/T20. |
| TR4-F05 | Use minimal CPU-only tested dependencies and resolver-produced lock; measure combined process memory, disk and runtime against approved caps. Keep optional DL isolated and only assessed/implemented as approved in Phase 12. For p95 report sample size, estimator, failures and workload, with insufficient batch repetitions labelled descriptive rather than validated SLA. Defer MLflow/other operational complexity unless evidence warrants it. | 05, 10–12, 14; exact local command results, lock, resource traces and T17. |

These are clarifications and downstream acceptance conditions, not extra product features, architecture replacements, approved changes or waivers. None blocks Phase 05 read-only inspection; conflicts discovered there can block further tasks. No source, fixture, expenditure, remote, deployment, model promotion or Phase 06 authority follows from this review.

## Owner decisions recommended

Approve PO-NA02-019 through PO-NA02-023 and ADR-01 through ADR-08 as design decisions with the stated restrictions; approve PO-NA02-024 for Phase 04 closure and Phase 05 commencement, with initial task 05.01 only. Subsequent execution scopes and material changes follow the approved NEDS/ADP and R03 sequence. Record owner approval separately before marking the gate Completed or modifying approved records.

## Acceptance verdict

| Criterion | Result | Scope |
|---|---|---|
| P04-AC01 | Pass | Governance and phase plan, baseline and overlay evidence |
| P04-AC02 | Pass for design | Context, component alternatives, local modular batch design |
| P04-AC03 | Pass for design | Data/model architecture and source/temporal gates; TR4-F02 |
| P04-AC04 | Pass for design | Shared immutable snapshot, query parity and review isolation; TR4-F03 |
| P04-AC05 | Pass for design | Threat model, operational and test targets, conditional deployment; TR4-F04/F05 |
| P04-AC06 | Pass for design | Proposed repository layout and sequenced handover; TR4-F01 |
| P04-AC07 | Pass for design | Eight proposed ADRs, 49 requirements, ten TF controls and 16 prior conditions |
| P04-AC08 | Pass | ZIP, manifest, overlay and file-link checks; no implementation evidence |
| P04-AC09 | Not yet verified | Technical review complete; explicit owner sign-off still pending |

**Next eligible action:** Project Owner sign-off. Preserve all received design files and current status until approval. The reviewed pack is staging, not the canonical Git repository.
