# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

This unit continues the fixed-model problem of the read-only predecessor. The full non-Gaussian conformal scaling-limit target remains unresolved.

* [Research entry](ENTRY.md), [exact target](input/problem.md), and [source provenance](input/provenance.json).
* [Current status](output/status.md) and [research ledger](work/research-ledger.md).
* [Original star-information theorem](work/star-overlap-information.md), [self-review](work/review-star-information.md), and [exact checks](checks/check_star_information.py).
* [Exact source-bearing tree recursion](work/tree-source-message-recursion.md), [self-review](work/review-tree-source-messages.md), and [exact checks](checks/check_tree_source_messages.py).
* [Weighted spectral theorem and tree-attachment transfer](work/weighted-star-tree-attachments.md), [self-review](work/review-weighted-tree-information.md), and [exact checks](checks/check_weighted_tree_information.py).

The homogeneous star bound now has a heterogeneous, covariance-operator formulation. It retains constant 32 and requires no inverse-bubble smallness condition. A core-transfer theorem covers sources on a star subgraph and observations throughout arbitrary source-free attached trees, with no dependence on their depth or number. Source-bearing branches cannot simply be projected away; an exact guard is recorded.

For general source support, an exact five-response recursion and a positive polynomial sector representation now close on arbitrary finite trees. Their invariant moment cone is proved. A uniform information bound for those source-bearing junctions, and cubic-lattice cycles, remain unresolved. No critical exponent, full-law uniqueness, non-Gaussianity, or special conformal covariance is established.

Run each checker from this unit with `uv run --offline python checks/<script>.py`. Use its `--write-results output/<report>.json` option to recreate the corresponding stored report. The scripts use only the standard library, make no network requests, and do not write to the predecessor.
