# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. The predecessor and repository-level files remain read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [latest collision ledger](work/source-cluster-ledger.md).
* [Source-current collisions, bubble normalization and deletion-loss distinction](work/source-cluster-collision.md), [standalone checker](checks/check_source_cluster_collision.py), [report](output/source-cluster-collision-checks.json), and [self-review](work/review-source-cluster-collision.md).
* [Selected bubble/source scales](work/selected-bubble-source-scales.md), [complete operator tangent and explicit Coulomb source](work/overlap-operator-tangent.md), and [restoration mapping](input/restored-selected-scales-2026-10-03.json).
* [Four-source channel kernel](work/source-resolved-contrast.md), [cubic response](work/cubic-defect-response.md), [direct contrast order](work/defect-preserving-channel-order.md), and [common-posterior Bochner identity](work/common-posterior-bochner.md).
* [Replica-sign quotient](work/bag-tree-replica-quotient.md), [cyclic strip gap](work/strip-binary-even-gap.md), [forest gap](work/tree-binary-even-gap.md), and [global loop correction](work/loop-corrected-binary-gap.md).
* [Binary flow](work/binary-spectral-flow.md), [Gaussian/binary bracket](work/binary-channel-bracketing.md), [source inverse](work/binary-ising-source-reduction.md), [square-free obstruction](work/squarefree-source-bound.md), and [earlier ledger](work/research-ledger.md).

The latest finite-graph consequence of the primary two-visit current inequality controls two INDEPENDENT marked components, each formed from a sourced and a sourceless current. For Z=|C_1 intersection C_2 intersection D|, EZ=A/V^2 and EZ^2<=4BA/V^2, hence collision probability at least R/4, R=A/(BV^2). Independent pins of density alpha/B hit their intersection with probability at least alpha R/(1+4alpha). Weighted occupation versions retain the source quadratic form.

These four-current collisions are not the physical two-current fourth-defect event. The latter equals the mean source-variance loss from deleting one marked component. A one-edge guard separates pin collision probability from normalized physical contrast by p^2/24 at every positive pin density. If the fourth defect vanishes while R stays positive, a positive-probability large collision must occur between two clusters whose individual deletion losses tend to zero. This is a necessary property of the hypothetical branch, not a contradiction.

The previous selected-scale batch is now published as a384d2f26238e8cf571703f1fa3c60c52cf9ec44, with its original root tree and all nine file hashes preserved. Its conditional Coulomb ball source has limiting R>1/2, yielding explicit collision constants; the hypotheses selecting that branch have not been removed. The complete physical information lower bound, critical non-Gaussianity, pure-power normalization, unique scaling law and special conformal covariance remain unproved.

Run checkers locally with `uv run --offline python checks/<script>.py`, without optimization flags. Each accepts `--write-results output/<report>.json`. Computation is not delegated to Actions. Evidence is written proof, labeled self-review and reproduced exact checks, not independent-agent or proof-assistant certification.
