# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

This unit continues the fixed-model problem of the read-only predecessor. The full non-Gaussian conformal scaling-limit target remains unresolved.

* [Research entry](ENTRY.md), [exact target](input/problem.md), and [source provenance](input/provenance.json).
* [Current status](output/status.md) and [research ledger](work/research-ledger.md).
* [Original star-information theorem](work/star-overlap-information.md), [self-review](work/review-star-information.md), and [exact checks](checks/check_star_information.py).
* [Exact source-bearing tree recursion](work/tree-source-message-recursion.md), [self-review](work/review-tree-source-messages.md), and [exact checks](checks/check_tree_source_messages.py).
* [Weighted spectral theorem and tree-attachment transfer](work/weighted-star-tree-attachments.md), [self-review](work/review-weighted-tree-information.md), and [exact checks](checks/check_weighted_tree_information.py).
* [All-tree and cycle-conditioned information comparison](work/cycle-syndrome-information-comparison.md), [self-review](work/review-cycle-syndrome-information.md), and [exact checks](checks/check_cycle_syndrome_information.py).
* [Sharpness, square obstruction, and cycle-volume cost](work/noise-percolation-sharpness.md), with [exact checks](checks/check_noise_percolation_obstructions.py).

The star bound has a heterogeneous covariance-operator formulation with constant 32 and no inverse-bubble smallness condition. A core-transfer theorem covers sources on a star subgraph and observations throughout arbitrary source-free attached trees. Source-bearing branches cannot simply be projected away; the five-response recursion retains them exactly and preserves a positive sector moment cone.

The new comparison applies to arbitrary sources and observations on every finite tree. It bounds overlap information by the averaged information in relative first-spin products within independent squared-bond components. On a finite connected graph it pays the explicit cycle-conditioning factor 2^r/Z_HT. This is a comparison theorem, not the missing uniform covariance/profile bound. The squared edge probabilities are depth-uniformly optimal; a nearest-neighbor square disproves dropping the cycle factor, and that factor has an exponential-volume lower bound on cubic boxes. Separate parity groups can cooperate, so their information cannot be added before averaging.

The remaining estimates must retain multi-group source interactions with their bond probabilities and treat loops in a source-sensitive way. No critical exponent, full-law uniqueness, non-Gaussianity, or special conformal covariance is established here.

Run each checker from this unit with `uv run --offline python checks/<script>.py`. Use its `--write-results output/<report>.json` option to recreate its report. The scripts use only the standard library, make no network requests, and do not write to the predecessor.
