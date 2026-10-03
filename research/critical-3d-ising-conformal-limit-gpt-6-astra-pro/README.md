# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. The predecessor and repository-level files are read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [latest common-posterior ledger](work/common-posterior-ledger.md).
* [Exact common-posterior Bochner identity, operator criterion and finite cubic certificate](work/common-posterior-bochner.md), [standalone checker](checks/check_common_posterior_bochner.py), [report](output/common-posterior-bochner-checks.json), and [self-review](work/review-common-posterior-bochner.md).
* [Replica-sign quotient retaining separators](work/bag-tree-replica-quotient.md), [all-length cyclic strip gap](work/strip-binary-even-gap.md), and [preceding ledger](work/separator-gap-ledger.md).
* [Original two-fiber Bochner theorem](work/discrete-bochner-even-gap.md), [forest gap](work/tree-binary-even-gap.md), [global loop correction](work/loop-corrected-binary-gap.md), and [exact binary information flow](work/binary-spectral-flow.md).
* [Gaussian/binary information bracket](work/binary-channel-bracketing.md), [source-sensitive inverse problem](work/binary-ising-source-reduction.md), [square-free bound and its obstruction](work/squarefree-source-bound.md), and [critical channel scales](work/critical-binary-channel-scales.md).
* [Polynomial hierarchy](work/polynomial-cumulant-hierarchy.md), [quadratic information](work/quadratic-overlap-information.md), [pure fourth-cycle control](work/overlap-fourth-cycle-control.md), [Gaussian covariance criterion](work/even-channel-curvature-criterion.md), and [earlier graph-route ledger](work/research-ledger.md).

The new identity combines every two-bit correction and the exact diagonal term into ONE full posterior covariance matrix at each output. Its operator-norm criterion requires no entrywise field supremum and no ferromagnetic sign assumption. A weaker averaged-gradient criterion is also explicit, but ordinary averaging of posterior covariances is insufficient; an exact Ising example guards against that substitution.

The proved forest and tree-partition envelopes now give a complete even gap of at least 3/2 at weighted strength at most 1/4. The two-row ladder's all-length bound at q=1/64 improves to 7520/3969. On one cubic cell at tanh K=1/3, exhaustive exact common-posterior bounds give a gap greater than 943/500 at q=1/16, even though the previous global loop factor exceeds two. This is a finite cell certificate, not a growing critical-cube theorem.

The bulk inverse-bubble problem still requires a common-posterior matrix bound or the stated averaged-gradient estimate. The separator-width loss, macroscopic source-ratio obligation, pure-power normalization, unique full scaling law, non-Gaussianity and special conformal covariance remain unresolved. Earlier work retains its original scope; historical publication mappings remain in [the first](input/restored-batches-2026-10-03.json) and [second](input/restored-continuation-B-2026-10-03.json) restoration records.

Run checkers locally with `uv run --offline python checks/<script>.py`, without optimization flags. Each accepts `--write-results output/<report>.json`. No computation is delegated to Actions. Evidence is complete written proof, self-review and reproduced exact checks, not independent-agent or proof-assistant certification.
