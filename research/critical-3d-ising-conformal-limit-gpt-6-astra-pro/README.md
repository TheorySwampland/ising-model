# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. This unit writes only within its own directory; the predecessor and repository-level files remain read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [latest polynomial/cycle ledger](work/polynomial-cycle-ledger.md).
* [Finite-degree prediction, divergent all-order majorant and two-coordinate resummation](work/polynomial-cumulant-hierarchy.md), [checks](checks/check_polynomial_cumulant_hierarchy.py), [report](output/polynomial-cumulant-hierarchy-checks.json), and [self-review](work/review-polynomial-cumulant-hierarchy.md).
* [Critical-model fourth-tensor application, normalized envelope and ultraviolet threshold](work/critical-fourth-cycle-scales.md).
* [Full fourth-cumulant cycle-trace bound](work/overlap-fourth-cycle-control.md), [checks](checks/check_overlap_fourth_cycle.py), [report](output/overlap-fourth-cycle-checks.json), and [self-review](work/review-overlap-fourth-cycle.md).
* [Quadratic overlap bounds, restricted gap and nonlinear remainder](work/quadratic-overlap-information.md), [checks](checks/check_quadratic_overlap_information.py), and [publication ledger](work/quadratic-information-ledger.md).
* [Covariance-inflation obstruction and even-gap criterion](CONTINUATION-2026-10-03-B.md), [microscopic information criterion](work/even-channel-curvature-criterion.md), [determinant field domain](work/overlap-determinant-stability.md), and [operator amplification](work/overlap-operator-amplification.md).
* [Gaussian-readout admissibility](work/gaussian-readout-admissibility.md) and [optimal completion](work/optimal-gaussian-completion.md).
* [Terminal compression](work/terminal-compression-comparison.md), [partition dilation](work/partition-dilation-balanced-squares.md), [overlapping-cycle certificates](work/overlapping-cycle-obstructions.md), [star/attachment estimates](work/weighted-star-tree-attachments.md), [source-message recursion](work/tree-source-message-recursion.md), and [tree/cycle comparison](work/cycle-syndrome-information-comparison.md).

The latest polynomial bound controls every fixed finite degree at all signal strengths through mixed source cumulants. Its infinite nonnegative cumulant sum diverges on one Ising edge, so it cannot close the complete posterior problem by unmodified summation. A two-coordinate likelihood-statistic expansion is convergent, but its many-coordinate extension is not proved.

The pure overlap fourth tensor satisfies `||kappa_4(X)||_F^2<=36 tr(C^4)` on every finite ferromagnetic graph. The checked primary infrared and MMS inputs discharge the unnormalized pointwise hypothesis for the actual critical free model, giving full-tensor control at signal strength alpha/N. The extension to alpha/B_N still needs a lower comparison or the stated normalized envelope; a full-tensor bound requires B_N at least of order |D_N|^(1/4). This pure tensor is not the mixed source tensor in the polynomial bound. Neither theorem supplies the complete even spectral gap or a volume-uniform nonlinear posterior remainder.

The original construction still requires pure-power normalization, uniqueness of the full field law, non-Gaussianity and special conformal covariance. Earlier auxiliary results and obstructions retain their stated scope. Historical local-only publication statements are superseded by the [first](input/restored-batches-2026-10-03.json) and [second](input/restored-continuation-B-2026-10-03.json) restoration mappings.

Run each checker from this unit with `uv run --offline python checks/<script>.py`, without Python optimization flags. Each accepts `--write-results output/<report>.json`. Computations run locally, not in GitHub Actions. Evidence consists of written proofs, labeled self-reviews, exact finite certificates and reproduced reports; no independent-agent or proof-assistant certification is claimed.
