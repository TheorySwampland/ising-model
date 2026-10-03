# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed-model target in [input/problem.md](input/problem.md) remains unresolved. The predecessor and repository-level files are read-only.

* [Research entry](ENTRY.md), [current status](output/status.md), and [latest direct-contrast ledger](work/defect-channel-ledger.md).
* [Defect-preserving channel order, exact response and integrated scale matching](work/defect-preserving-channel-order.md), [standalone checker](checks/check_defect_channel_order.py), [report](output/defect-channel-order-checks.json), and [self-review](work/review-defect-channel-order.md).
* [Common-posterior Bochner identity and operator criterion](work/common-posterior-bochner.md), [checker](checks/check_common_posterior_bochner.py), and [preceding ledger](work/common-posterior-ledger.md).
* [Replica-sign quotient](work/bag-tree-replica-quotient.md), [all-length cyclic strip gap](work/strip-binary-even-gap.md), [two-fiber Bochner theorem](work/discrete-bochner-even-gap.md), [forest gap](work/tree-binary-even-gap.md), and [global loop correction](work/loop-corrected-binary-gap.md).
* [Binary information flow](work/binary-spectral-flow.md), [Gaussian/binary bracket](work/binary-channel-bracketing.md), [source inverse](work/binary-ising-source-reduction.md), [square-free obstruction](work/squarefree-source-bound.md), and [critical channel scales](work/critical-binary-channel-scales.md).
* [Polynomial hierarchy](work/polynomial-cumulant-hierarchy.md), [quadratic prediction](work/quadratic-overlap-information.md), [pure fourth-cycle control](work/overlap-fourth-cycle-control.md), [covariance criterion](work/even-channel-curvature-criterion.md), and [earlier graph-route ledger](work/research-ledger.md).

The latest theorem directly brackets Delta=I_o-I_e between binary experiments with q_-(s) and q_+(s), for nonnegative Ising sources and COMPLETE independent coordinate observations. The proof uses the nonnegative exact incremental contrast W_i=c_o^2-c_e^2. It is not subtraction of separate information inequalities and does not cover arbitrary nonlocal coarsenings.

The normalized binary and Gaussian contrast curves differ in integrated absolute value by at most 7 T^2/B on [0,T], provided B>6T. This controls an actual averaged information discrepancy without an assumed continuity modulus or dimension factor. They have the same monotone subsequential limits at continuity points. On infinite critical-state cubic marginals, the checked bubble lower bound makes this error O((log N)^(-1/2)); no positive limiting contrast area is proved.

The common-posterior matrix/gradient criterion, forest and strip gaps, and finite cubic-cell certificate remain available with their original scopes. The new direct-contrast route does not solve the bulk inverse-bubble gradient bound or remove separator-width losses. A positive-area or source-response estimate, pure-power normalization, unique full scaling law, non-Gaussianity and special conformal covariance remain outstanding. Historical publication mappings remain in [the first](input/restored-batches-2026-10-03.json) and [second](input/restored-continuation-B-2026-10-03.json) records.

Run checkers locally with `uv run --offline python checks/<script>.py`, without optimization flags. Each accepts `--write-results output/<report>.json`. Computation is not delegated to Actions. Evidence is complete written proof, self-review and reproduced exact checks, not independent-agent or proof-assistant certification.
