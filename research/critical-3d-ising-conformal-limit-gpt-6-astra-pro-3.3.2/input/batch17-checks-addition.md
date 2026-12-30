## Seventeenth batch: analytical review and exact preservation

The [source manifest](../input/seventeenth-batch-sources.json), [scope report](../work/review-seventeenth-batch-scope.md) and [report review](../work/review-seventeenth-batch-report.md) map the seven principal proof/interface manuscripts, complete independent reviews, peer source archives and actual source-reading scopes. Written derivations provide the mathematical evidence. The original fixed pure-power, full-sequence non-Gaussian conformal-limit target remains open.

One [finite gain search](../checks/search_two_target_gain.py), with its [limited record](../checks/two-target-gain-search-record.json), was run by the current branch for discovery. It uses floating-point finite graph partition sums and found no certified negative averaged gain. Infeasible-source artifacts were discarded. No displayed theorem relies on that search, and root did not rerun it. No peer checker, older mathematical executable, critical simulation or formal verification was performed.

Run the new artifact check from this unit:

    uv run python checks/check_seventeenth_batch_artifact.py

The [checker](../checks/check_seventeenth_batch_artifact.py) verifies the declared SHA256 and Git blob identities, byte counts, JSON syntax, local links in original texts, exact peer copies and local file set. It also reconstructs each of the four earlier overview bodies from the additive edits and verifies its original Git blob. All other 374 baseline files must remain byte-identical. Its report is [batch17-artifact-report.json](../checks/batch17-artifact-report.json).

The manifest and generated report are excluded from recursive self-hashing. Their exact bytes are verified during final Git-object and complete file readback. Publication separately compares every unrelated blob and subtree to a freshly fetched parent and uses a non-forced expected-head update. These operations test artifact identity and authorized scope, not mathematical truth.

