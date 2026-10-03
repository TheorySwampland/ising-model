# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. This unit writes only within its own directory; the predecessor and repository-level files remain read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [quadratic-information/publication ledger](work/quadratic-information-ledger.md).
* [Quadratic overlap bounds, restricted gap and nonlinear remainder](work/quadratic-overlap-information.md), [exact checks](checks/check_quadratic_overlap_information.py), [report](output/quadratic-overlap-information-checks.json), and [self-review](work/review-quadratic-overlap-information.md).
* [Covariance-inflation obstruction and even-gap criterion](CONTINUATION-2026-10-03-B.md). These two formerly local batches are now published; see [publication mapping](input/restored-continuation-B-2026-10-03.json), which supersedes their historical local-only wording.
* [Actual-graph small-field covariance and zero-free domain](work/overlap-determinant-stability.md), [exact checks](checks/check_overlap_determinant.py), and [report](output/overlap-determinant-checks.json).
* [Sharp operator-norm amplification and induced cubic realization](work/overlap-operator-amplification.md), [exact checks](checks/check_overlap_operator_amplification.py), [report](output/overlap-operator-amplification-checks.json), and [self-review](work/review-overlap-covariance.md).
* [Microscopic even-information criterion](work/even-channel-curvature-criterion.md) and the [four restored research batches](CONTINUATION-2026-10-03.md). Their earlier local-only publication statements are historical; see [restoration record](input/restored-batches-2026-10-03.json).
* [Gaussian-readout admissibility](work/gaussian-readout-admissibility.md) and [optimal Gaussian completion](work/optimal-gaussian-completion.md), retained from the concurrent baseline.
* [Star/attachment estimates](work/weighted-star-tree-attachments.md), [source-message recursion](work/tree-source-message-recursion.md), [cycle comparison](work/cycle-syndrome-information-comparison.md), and [earlier research ledger](work/research-ledger.md).

The newest all-graph theorem controls every signed quadratic overlap observable with the original covariance norm B. For full coordinate Gaussian observations at sB<=1/4, all quadratic polynomial Rayleigh quotients are at least 10/7. The optimal quadratic polynomial prediction of the nonnegative source square has information at most 2s^2BA. A vanishing fourth-defect branch with nonzero source ratio would therefore need a quantitatively nonzero nonquadratic posterior remainder. Its leading fixed-volume coefficient is an explicit fourth-overlap/source cumulant tensor. No full even-gap or volume-uniform higher-order remainder bound is claimed.

The determinant theorem proves actual overlap-covariance control on the domain `|h|^T C |h|<=1/4`, with bound `4 ||C||`, on every finite zero-field ferromagnetic graph. It also gives a complex zero-free region. This domain is smaller than the one required by the existing non-Gaussianity criterion; the scale mismatch is calculated explicitly.

An exact 40-vertex complete-graph example separately disproves the sharp norm comparison `||C_h||<=||C_0||`. A quantitative strong-edge construction realizes the same strict failure on an induced cubic subgraph with nonuniform, finite couplings. This does not refute the larger-constant, shrinking-field estimate for the homogeneous critical model.

The restored partition results give exact terminal compression and a positive common-partition criterion, including balanced-square block trees. Two overlapping squares obstruct that fully calibrated all-prior extension; a separate finite graph disproves the coefficient-one double-current comparator even for nonnegative sources. These are scoped auxiliary obstructions, not a negation of the original critical-lattice proposition.

Run each checker from this unit with `uv run --offline python checks/<script>.py`, without Python optimization flags. Each accepts `--write-results output/<report>.json`. Computations run locally, not in GitHub Actions. The evidence consists of written proofs, labeled self-reviews, exact finite certificates, and reproducible reports; no independent-agent or proof-assistant certification is claimed.
