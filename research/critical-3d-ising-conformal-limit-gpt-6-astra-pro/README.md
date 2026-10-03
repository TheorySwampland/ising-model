# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. The predecessor and repository-level files remain read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [latest deletion/capacity ledger](work/deletion-capacity-ledger.md).
* [Scalar deletion loss to complete operator stability](work/random-deletion-operator-stability.md), [energy-controlled source occupation and capacity](work/source-cluster-capacity-and-deletion.md), [standalone checker](checks/check_random_deletion_stability.py), [report](output/random-deletion-stability-checks.json), and [self-review](work/review-random-deletion-stability.md).
* [Source-cluster collision and deletion identity](work/source-cluster-collision.md), [preceding ledger](work/source-cluster-ledger.md), [selected scales](work/selected-bubble-source-scales.md), and [complete operator tangent](work/overlap-operator-tangent.md).
* [Four-source channel kernel](work/source-resolved-contrast.md), [cubic response](work/cubic-defect-response.md), [direct contrast order](work/defect-preserving-channel-order.md), and [common-posterior Bochner identity](work/common-posterior-bochner.md).
* [Replica-sign quotient](work/bag-tree-replica-quotient.md), [cyclic strip gap](work/strip-binary-even-gap.md), [forest gap](work/tree-binary-even-gap.md), and [global loop correction](work/loop-corrected-binary-gap.md).
* [Binary flow](work/binary-spectral-flow.md), [Gaussian/binary bracket](work/binary-channel-bracketing.md), [source inverse](work/binary-ising-source-reduction.md), [square-free obstruction](work/squarefree-source-bound.md), and [earlier ledger](work/research-ledger.md).

The latest deterministic theorem uses one positive plateau-source loss ell(S) and an explicitly assumed selected short-distance exponent a>3/2. It bounds the full normalized spin-operator error by C ell^(a/(a+3)), and the full squared-covariance operator error by C ell^((2a-3)/(a+3)), uniformly over deleted vertex sets. At a>15/8 the squared error is also controlled in Schatten-four norm. The difference is entrywise positive, not generally PSD; the proof retains diagonal cells and signed operator tests.

For the actual sourced-plus-sourceless current component, E ell equals the normalized fourth defect delta. Hence a vanishing-defect candidate branch has mean-operator convergence on its random-deleted graphs to the same undeleted kernels. Separately, cell-smoothed occupation charges have uniformly bounded Riesz energy for every s<a, nonzero mean mass and positive Newtonian capacity with positive probability. Their restricted measure laws have subsequences; no full infinite-current law is assumed.

This is not yet a contradiction. The occupation densities are unbounded in L2 as the mesh shrinks. An explicit thin-slab compression keeps positive capacity while its masked spin and overlap kernels converge in S_2 and S_4 to the unmasked kernels. A critical boundary-sensitive capacity-to-loss estimate is still missing. The physical fourth-defect lower bound, critical non-Gaussianity, pure-power normalization, unique scaling law and special conformal covariance remain unproved.

The earlier selected-scale batch is published as a384d2f26238e8cf571703f1fa3c60c52cf9ec44; its [restoration mapping](input/restored-selected-scales-2026-10-03.json) supersedes historical unpushed wording. Earlier results keep their linked scopes.

Run checkers locally with `uv run --offline python checks/<script>.py`, without optimization flags. Each accepts `--write-results output/<report>.json`. Computation is not delegated to Actions. Evidence is written proof, labeled self-review and reproduced exact checks, not independent-agent or proof-assistant certification.
