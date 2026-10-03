# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed target in [input/problem.md](input/problem.md) remains unresolved. Only this continuation unit is writable; its predecessor and repository-level files are read-only.

* [ENTRY](ENTRY.md), [current status](output/status.md), and [latest boundary-screening ledger](work/boundary-screening-ledger.md).
* [Source-cluster linear information and the exact screening balance](work/boundary-prediction-and-screening.md), [checker](checks/check_boundary_screening.py), [report](output/boundary-screening-checks.json), and [self-review](work/review-boundary-screening.md).
* [Positive-source FK martingale](work/source-martingale-deletion-coupling.md), [full random-deleted field transport](work/random-deleted-field-transport.md), and [preceding ledger](work/field-transport-ledger.md).
* [Deletion-operator stability](work/random-deletion-operator-stability.md), [source occupation capacity](work/source-cluster-capacity-and-deletion.md), [current collisions](work/source-cluster-collision.md), [selected source/bubble scales](work/selected-bubble-source-scales.md), and [operator tangent](work/overlap-operator-tangent.md).
* [Source-resolved contrast](work/source-resolved-contrast.md), [cubic response](work/cubic-defect-response.md), [direct channel order](work/defect-preserving-channel-order.md), [common-posterior Bochner identity](work/common-posterior-bochner.md), and [earlier research ledger](work/research-ledger.md).

The latest all-finite-graph result gives mean linear prediction of the positive source from original spins on its marked source-current cluster of at least V R/2, where R=A/(B V^2). A sharper source-directed denominator retains the two-visit subtraction and improves 2B to 2B-1. This is a random energy-quotient bound, not a reversal of a current collision inequality or an insertion of singular charges into an operator limit.

Actual free deletion satisfies L=P-T: P is complete original-boundary prediction, and T is the variance suppression by the induced mixed-sign boundary fields on the surviving graph. DSS makes T nonnegative for positive sources. Linear prediction is only part of P. On a vanishing-defect branch with nondegenerate R, the mean screening must stay of order V; a prediction-weighted absorption fraction must instead vanish. No critical estimate excluding this behavior has been proved.

The deterministic one-edge, nonlinear star, and mixed-boundary path guards distinguish deletion from Gaussian conditioning, linear from full prediction, and entrywise from Loewner covariance order. Earlier transport, capacity, channel and selected-scale results retain their linked assumptions. Critical non-Gaussianity, pure-power normalization, full-limit uniqueness and special conformal covariance are not established.

Run computations locally with `uv run --offline python checks/<script>.py`, without optimization flags. Checkers accept `--write-results output/<report>.json`. Evidence is written proof, identified primary input, self-review and exact regression; no independent-agent or proof-assistant certification is claimed. No computation is delegated to Actions.
