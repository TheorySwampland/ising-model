# Recovery publication: annealed response and replica zero

Date: 2026-10-07. Parent read checkpoint: `80362ff71d0c2ad8f77d6067fa68ac17e903bca5`. This is a recovery/publication record, not new mathematics or independent proof certification.

The ten research files added with this record are exact copies recovered from the original conversation archives. Their Git blob hashes agree with the original source manifests. No proof, test expectation or inherited checker was edited.

## Recovered batch

| Batch | Proof | Source and recorded check |
|---|---|---|
| Annealed deletion covariance | [Proof](../work/annealed-deletion-response-operator.md) and [self-review](../work/review-annealed-deletion-response.md) | [Source](../input/sources/annealed-deletion-response.json), [checker](../checks/check_annealed_deletion_response.py), [report](annealed-deletion-response-checks.json) |
| Imaginary-field replica zero constraint | [Proof](../work/replica-zero-constraint.md) and [self-review](../work/review-replica-zero-constraint.md) | [Source](../input/sources/replica-zero-constraint.json), [checker](../checks/check_replica_zero_constraint.py), [report](replica-zero-constraint-checks.json) |

Both batches were previously local exports. Statements inside their preserved source/self-review files saying that writes were unavailable describe their original creation time. Inclusion in this recovery commit supersedes only that operational publication status. It does not upgrade mathematical evidence or imply that any original O1--O5 obligation has been solved. Use `git log --diff-filter=A -- <path>` to identify the actual introducing commit.

The magnetic-resolvent batch was already published at `a610a3868632cfbd954ce8c7e64773efa5ed2dc7`; it is not added again. The latest published replica-iteration result remains the monotonicity-free `4^m delta -> 0` horizon. The older CJN-dependent linear horizon remains qualified.

## Executed replay

Six unchanged mathematical checkers were rerun locally in this handoff session. Each exited successfully and reproduced the retained output bytes:

| Checker | Output SHA-256 |
|---|---|
| `check_annealed_deletion_response.py` | `661413fe814903e0e7a4d02f5ed5997a2ef67cef759ac3656330f33ec67a3e5d` |
| `check_replica_zero_constraint.py` | `7bf344f63f82dfb10c8cc92b7ec3d96bb26f071aa088782fe37d20612334bab9` |
| `check_magnetic_resolvent_persistence.py` | `ab97bdc1e6c82667754a9557ebeacd19eaca0f77514590f929ef01559cb4bbf0` |
| `check_replica_deletion_iteration.py` | `63b2aa7c5cab2b33118f9e3ab8c4bd22d72e848b093ca245937b016c7cd7d4d2` |
| `check_two_source_deletion_stability.py` | `3ed2621e3c1a94803a12c77cac31d37129c740e700fc30b49baff78cbf086a01` |
| `check_source_resolved_transport.py` | `4a2ce1f89e2583d0c74f29cb208ceb4f63c1bca2f61ca82aaca48314e7728875` |

The recovered files' source dependencies are already present on the read checkpoint. The current integer-current oracle and the source-conditioned transport/replica checker dependencies were unchanged. These replays establish reproducibility of the finite checks, not the analytic theorems or critical limits.

## Remaining handoff work

This first recovery commit does not itself synchronize `input/research-plan.json`, `output/status.md` or `CATALOG.md`. Those navigation repairs and their actual validation status must be read in the subsequent handoff record. Full-checkout consistency has not been executed at the time this recovery record is written. No partial directory has been represented as a complete checkout.

The critical-separator archive remains separately pending because of its previously recorded publication block; its old overlay must not overwrite the live tree-decomposition proof. The historical recovery capsules retain their review/quarantine boundaries, and the nine-file rooted-contact diagnostic remains unavailable. See [recovery guide](../input/recovery/README.md).

Only Ising 3.3.1 paths are changed. Ordinary Git transport was attempted and failed DNS. This recovery uses the available GitHub object API, followed by a nonforced expected-parent branch update. No temporary branch, permission change, plugin uninstall or cache-clearing action is used.
