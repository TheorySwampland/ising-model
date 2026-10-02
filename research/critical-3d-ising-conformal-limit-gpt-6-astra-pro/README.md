# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

This unit continues the fixed-model problem of the read-only predecessor. The full non-Gaussian conformal scaling-limit target remains unresolved.

* [Research entry](ENTRY.md), [exact target](input/problem.md), and [source provenance](input/provenance.json).
* [Current status](output/status.md), [earlier research ledger](work/research-ledger.md), and [readout audit](work/batch-7-readout-audit.md), and [latest batch ledger](work/batch-8-gaussian-completion.md).
* [Optimal Gaussian completion of a block average](work/optimal-gaussian-completion.md), with [exact checks](checks/check_gaussian_completion.py).
* [Gaussian-readout theorem, fixed-cubic rank obstruction, and exact coarsening counterexample](work/gaussian-readout-admissibility.md), [self-review](work/review-gaussian-readout.md), and [exact checks](checks/check_gaussian_readout.py).
* [Original star-information theorem](work/star-overlap-information.md), [self-review](work/review-star-information.md), and [exact checks](checks/check_star_information.py).
* [Exact source-bearing tree recursion](work/tree-source-message-recursion.md), [self-review](work/review-tree-source-messages.md), and [exact checks](checks/check_tree_source_messages.py).
* [Weighted spectral theorem and tree-attachment transfer](work/weighted-star-tree-attachments.md), [self-review](work/review-weighted-tree-information.md), and [exact checks](checks/check_weighted_tree_information.py).
* [All-tree and cycle-conditioned information comparison](work/cycle-syndrome-information-comparison.md), [self-review](work/review-cycle-syndrome-information.md), and [exact checks](checks/check_cycle_syndrome_information.py).
* [Sharpness, square obstruction, and cycle-volume cost](work/noise-percolation-sharpness.md), with [exact checks](checks/check_noise_percolation_obstructions.py).

The latest theorem returns to the fourth-defect mechanism on arbitrary finite graphs. Gaussian readouts whose off-diagonal input precision is bounded by the explicit edge slack preserve its upper bound, without a volume factor. This condition is exact on fixed cubic graphs. A sharp rank theorem shows that a posterior-FKG Gaussian readout involving N active sites needs at least N/4 output coordinates. A single noisy plaquette sum explicitly violates the fourth-defect upper bound. Thus transferring a few smoothed continuum probes cannot silently replace the complete microscopic observation experiment.

The star bound retains constant 32 in its heterogeneous covariance-operator form. The source-free attachment theorem and the source-bearing five-response recursion retain their stated scope. The all-tree squared-bond comparison remains valid, but its random parity-information functional has no proved general weighted bound. The cycle-conditioning factor grows exponentially in cubic-box volume; dropping it is false on a plaquette.

A weak positive block-average can be completed to an admissible Gaussian experiment by local matched-pair sums. This is optimal: retaining the original average requires N/2 nonredundant outputs and total precision tau N/2, rather than the single output's tau. The added pair-contrast information still needs uniform control.

The next substantial estimate must control a growing-rank admissible observation, or replace the posterior covariance sign by a quantitatively controlled error. The general-tree weighted estimate and a source-sensitive loop comparison remain parallel possibilities. No critical exponent, full-law uniqueness, non-Gaussianity, or special conformal covariance is established here.

Run each checker from this unit with `uv run --offline python checks/<script>.py`. Use its `--write-results output/<report>.json` option to recreate its report. The scripts use only the standard library, make no network requests, and do not write to the predecessor.
