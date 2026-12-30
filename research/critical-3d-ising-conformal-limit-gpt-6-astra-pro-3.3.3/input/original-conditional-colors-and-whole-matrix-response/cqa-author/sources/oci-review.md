# Self-review: overlap covariance inflation

Research date: 2026-10-03. This records a self-review, not an independent-agent review or formal certificate. The claim under review is the pair of all-model counterexamples in [the proof](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/overlap-covariance-inflation.md), not a counterexample to the critical three-dimensional scaling-limit target.

## Checked analytic steps

* Conditioning the original-vertex overlaps to plus squares the *marginal* backbone spin law. The midpoint spins must be integrated separately in each replica before this step. This doubles the effective backbone coupling J, not the half-edge coupling K in the original unconditioned graph.
* Conditional midpoint overlap means are k(1+s_u s_v), with k=tanh(2K)^2/2. Total covariance includes a positive diagonal conditional-variance term. Omitting that term from an equality would be incorrect; discarding it in the lower bound is valid.
* At J=J_c/2, the backbone high-temperature path sum is bounded by five. The midpoint projection matrix has squared norm at most three. Together with the residual diagonal, these imply ||G_sub||<=16; the Schur-product argument then controls the overlap covariance in Loewner order. This is an operator bound, not just an entrywise estimate.
* The critical torus energy normalization was checked in Salas equations (2.8) and (4.19), including PDF screenshots of the definitions and asymptotic. It is L^{-2} Var(sum E_e), with leading coefficient 8/pi and no extra J_c^2. This is the only external model-specific theorem used.
* Finite backbone overlap fields approximate the pinned event through a one-spin conditional bound and a union bound. Total covariance gives C_h >= P_h(event) C_pinned on the midpoint principal matrix; no false monotonicity in the field or volume-independent total-variation estimate is used.
* The leaf-cloud field is applied only to leaves of original backbone vertices. Leaves of midpoint vertices remain unobserved/untilted BSCs and transmit the growing energy covariance. Tilting every leaf would not give the covariance identity used in the argument.
* The zero-field cloud covariance and the field-transformed midpoint-leaf covariance retain their diagonal innovations. The ratio in equation (21) follows by division before taking the limit.
* Theorem A has maximum degree four and fields growing logarithmically. Theorem B has fields tending to zero, but maximum degree growing quadratically. Neither provides the combination of bounded degree and shrinking fields required to challenge the fixed cubic route. Both use one fixed finite homogeneous coupling.

## Executed checks

The exact checker passed eight subdivision models, 72 zero-field marginal atom checks, 720 pinned joint atom checks, 60 energy-covariance entries, eight full spin-covariance decompositions, 24 finite-field PSD comparisons, and 24 finite-field pin probability bounds. Ten leaf-cloud models passed 104 tilted-core marginal checks and 318 covariance-entry checks. Nine torus geometry cases and six direct overlap-convolution comparisons also passed. All arithmetic is rational; the report hashes the checker and its independently implemented spin-enumeration helper.

The finite tests do not certify the known large-torus asymptotic. That input is cited separately and its normalization is audited. The all-size growth follows from the written identities and that external asymptotic, not from extrapolating the tests. Exploratory floating-point optimizations are explicitly excluded from the proof evidence.

## Conclusion and unresolved scope

The earlier conditional non-Gaussianity theorem is unchanged. Its covariance hypothesis cannot hold with a universal constant over all finite ferromagnetic graphs, including the specified broad shrinking-field class. A critical-cubic bound, or the separate even output spectral-gap bound, remains possible and unproved here. No literature-wide novelty or independent validation is claimed.
