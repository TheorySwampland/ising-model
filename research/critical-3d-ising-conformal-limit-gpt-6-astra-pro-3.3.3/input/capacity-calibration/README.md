# Capacity calibration: exact packets and replay

This directory preserves the source/version/reviewer packets for the PL, CI, PC, PF and TH continuation. The current mathematical adoption and its limits are stated in [the source audit](../positive-current-capacity-source-audit.md), [the batch report](../../output/continuation-capacity-2026-10-08.md), and the enclosing [source manifest](../positive-current-capacity-source-manifest.json). Frozen historical “scratch”, “candidate” and “awaiting review” fields retain the time at which they were written.

## Version and role boundaries

* PL and CI use their original frozen v1 bodies.
* PC's canonical work file uses the independently reviewed v2. Its v1, both freezes and the one-sentence diff are retained under author/. The correction specifies normalized mean prediction; all PC1–PC20 formulas are unchanged.
* PF's canonical work file uses the independently reviewed v2. Both author versions, freezes and the single-sentence correction are retained. The corrected phrase distinguishes the local cavity source term from the isolated repeated-mark sector; all numbered formulas are unchanged.
* TH preserves a completely reviewed failed-route diagnosis. Its nonnegative observer certificate uses the older SCO/NB method. It gives no new positive critical capacity.
* The contemporary SMC/ZA results are already published by a separate same-unit continuation. Their current effect on CI's earlier reading boundary is in the [batch 90 intake](../concurrent-batch90-capacity-intake.md). In particular a fixed enlarged observation window is not silently replaced by CI's original core window.

There are separate complete nonauthor review acts for PL+CI, PC, PF and TH. The same reviewer handled PL+CI and PC; those are not two distinct people. Root's adoption read does not add a review vote to an object for which root supplied author-side mathematical work. The TH review is a distinct nonauthor review by the current coordinating root.

The author source-manifest.json had a commit identifier in a tree_sha field. The exact corrected commit-to-tree map is preserved separately in author/source-manifest-correction.json. The source blobs and original metadata are unchanged. Historical local paths in freezes and archives are retained as identities, not relabeled as persistent repository paths.

## Preserved packages

The pl-ci-review/ and pc-review/ directories each retain all nine original packet files. In each case the source-strings.json archive and source-read-scope.json ledger are the operative input to its identity verifier. PL additionally reads its same-directory remote-source-pins.json. PC additionally reads its same-directory author-v1-v2.diff; needed historical PL freeze/pins are embedded in PC's archive, so it has no runtime dependency on a sibling directory.

The two mathematical checkers use only the Python standard library and have no external file input. PL's independent proof check uses graph paths in an exact quadratic field, and its separate fixed-total allocation fixtures. PC independently enumerates complete finite spin laws and connected-set conditional expectations on the stated small trees, and uses graph-derived path probabilities on the larger fixtures.

Those finite checks support their declared finite formulas; they do not establish the scaling limit or supply the missing three-dimensional estimate. PF and TH use written analytic proofs and complete reviews, with zero newly executed mathematical numerical fixtures. Byte identity checks are never counted as mathematical tests.

## Replaying without rewriting evidence

All four PL/PC programs locate inputs and outputs relative to their own file. Their current working directory is irrelevant. Each writes a report into its own packet directory: the mathematical checker writes its exact-report.json, and the identity verifier writes identity-verification.json. A later replay therefore belongs in a disposable copy, keeping the published frozen packet unchanged.

For example, after copying the whole pl-ci-review packet to a scratch directory, run:
~~~text
uv run python <copied-pl-ci-review>/check_positive_tree_independent.py
uv run python <copied-pl-ci-review>/verify_review_identities.py
~~~
The corresponding PC programs are check_positive_prediction_independent.py and verify_prediction_review_identities.py.

The identity verifiers recompute every embedded source string's byte/hash identity. They also optionally compare a historical absolute local_path when it still exists. An absent historical path is reported as unavailable, while archive replay can still pass; the programs do not automatically redirect that path to the migrated repository copy. If an old path exists with different bytes, the optional comparison fails.

The new enclosing manifest binds each actual migrated repository path to its original source path, UTF-8 byte count, LF/CR counts, SHA-256 and Git blob. Publication also reads back every whole file at the immutable new commit. These checks, rather than an assumption about historical scratch paths, bind the actual delivered copies.

No extra mathematical run was performed merely to move these unchanged packets. The review reports identify the actual executed fixture counts and separate the independent programs from the unused author-side PT calibration.
