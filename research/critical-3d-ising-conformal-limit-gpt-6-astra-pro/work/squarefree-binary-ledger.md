# Square-free source and binary spectral flow

## Complete bound and collective obstruction

The [square-free proof](squarefree-source-bound.md) extends the conditional-noise Gram argument to the complete binary function space. Distinct-site mixed cumulants give a finite upper sum with exact spectator cancellation. It initially looked suitable for the remaining inverse bound. An explicit star calculation instead shows factorial growth of distinct-site coefficients at fixed arbitrarily small qB. Exact leaf-count aggregation retains the true collective denominator and gives O(1/m) actual information. The rejected route is therefore the unmodified majorant, not the source information estimate itself.

The [checker](../checks/check_squarefree_source_bound.py) has separate partition, triangular-moment, original two-replica and count-aggregation implementations. Its [report](../output/squarefree-source-bound-checks.json) was reproduced byte for byte. The external cosh product used for the all-size factorial estimate is recorded in [the primary-source record](../input/sources/squarefree-cosh-product.json). The finite rational certificate itself does not require numerical special functions.

## Posterior Dirichlet form

The [binary spectral-flow proof](binary-spectral-flow.md) derives q I'(q)=E_q(f_q), with the exact arithmetic conductance and a dimension-free comparison to heat bath. It makes the complete source posterior, rather than each cumulant coefficient, the variational object. Its interval criterion has the same explicit fourth-defect implication as the earlier Gaussian route but needs no Gaussian tail truncation.

The positive all-size result proves the FULL even gap for one latent sign with independent conditional coordinates, then independent products of such blocks. The weak hidden-sign estimate controls the nonzero first-level mass in a biased product expansion of an even function. Product tensorization keeps pairs of odd blocks. This handles arbitrary noised star marginals and disjoint unions of stars at weighted norm at most 1/4, including the very star that defeats the new coefficient majorant.

The [spectral checker](../checks/check_binary_spectral_flow.py) compares complete table derivatives, bit-flip forms, heat-bath sums, full Walsh matrices and exact parity eigenfunction witnesses. Its [report](../output/binary-spectral-flow-checks.json) was rerun byte for byte and hashes both the script and its immediately preceding exact helper. No numerical eigenvalue acceptance or quadrature is used. Both self-reviews explicitly distinguish full function-space results on restricted graph classes from polynomial-space results on general graphs.

## Limitation

The source-sensitive full information inequality and full even-gap window for critical cubic marginals remain unproved. A general random-geometry decomposition has additional conditional-mean variance, absent from a single hidden sign acting on an even function; ignoring it would be an invalid generalization. Source ratio control, pure-power normalization, uniqueness and special conformal covariance are still separate obligations. These results have self-review and exact regression checks, not independent-agent or proof-assistant certification.
