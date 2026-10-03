# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. The predecessor and repository-level files remain read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [latest field-transport ledger](work/field-transport-ledger.md).
* [Exact positive-source FK martingale coupling](work/source-martingale-deletion-coupling.md), [strong local random-deleted field transport](work/random-deleted-field-transport.md), [standalone checker](checks/check_fk_deletion_transport.py), [report](output/fk-deletion-transport-checks.json), and [self-review](work/review-fk-deletion-transport.md).
* [Previous deletion-operator theorem](work/random-deletion-operator-stability.md), [source occupation and capacity](work/source-cluster-capacity-and-deletion.md), and [preceding ledger](work/deletion-capacity-ledger.md).
* [Source-cluster collision and deletion identity](work/source-cluster-collision.md), [selected scales](work/selected-bubble-source-scales.md), and [complete operator tangent](work/overlap-operator-tangent.md).
* [Four-source channel kernel](work/source-resolved-contrast.md), [cubic response](work/cubic-defect-response.md), [direct contrast order](work/defect-preserving-channel-order.md), and [common-posterior Bochner identity](work/common-posterior-bochner.md).
* [Replica-sign quotient](work/bag-tree-replica-quotient.md), [cyclic strip gap](work/strip-binary-even-gap.md), [forest gap](work/tree-binary-even-gap.md), [binary flow](work/binary-spectral-flow.md), [source inverse](work/binary-ising-source-reduction.md), and [earlier ledger](work/research-ledger.md).

The new finite theorem couples the original field with a fresh field on any genuinely deleted free graph. Upper FK clusters inherit lower colors with source-mass probabilities. The positive-source magnetization is a martingale and its exact mean-square error equals its variance loss. Under the same coupling every signed probe dominated by that source has no greater mean-square error. The error covariance is entrywise nonnegative and bounded by twice the original spin covariance; it is not the generally non-PSD difference G-G^S.

For a positive plateau source and normalized cell kernel bounded by K|x-y|^(a-3), the coupled fields obey an expected squared H^(-s) error of at most C ell^((a+2s-3)/a) when (3-a)/2<s<3/2. At s>3/2 there is a linear bound requiring no spatial envelope. Averaging the actual source-current deletion gives the same bounds with the normalized fourth defect delta. This upgrades the preceding covariance-operator statement to conditional full local field-law transport and asymptotic independence from the deletion geometry on an explicitly assumed vanishing-defect branch. These are freshly sampled deleted fields, not original replicas conditioned on their own current.

A genuine cut separating two fixed macroscopic probe supports must lose their cross covariance; its probability tends to zero on that branch. Positive capacity alone does not imply such a cut. Neither full local field-law convergence nor independence justifies the singular occupation-charge pairing without a trace/energy-topology estimate. The critical non-Gaussian lower bound, pure-power normalization, unique full scaling law and special conformal covariance remain unproved.

The selected-scale batch is published as a384d2f26238e8cf571703f1fa3c60c52cf9ec44; its [restoration mapping](input/restored-selected-scales-2026-10-03.json) supersedes historical unpushed wording. Earlier results retain their linked hypotheses and scopes.

Run checkers locally with `uv run --offline python checks/<script>.py`, without optimization flags. Each accepts `--write-results output/<report>.json`. Computation is not delegated to Actions. Evidence is written proof, labeled self-review and reproduced exact checks, not independent-agent or proof-assistant certification.
