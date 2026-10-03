# Square-free source and binary spectral-flow batch

Research date: 2026-10-03. Read and publication baseline: `a857fadd7da2842f2d19d68fb885481ae9a92f68`. The exact critical-lattice objective, the predecessor read-only restriction and the designated main branch are unchanged. The entry and current binary-reduction code were read directly. Earlier review counts were not treated as independent certification.

## First batch: a complete bound and its collective obstruction

Published as `38413a420ae151b9dc0b849117bf801ab8820f52`.

The [square-free proof](squarefree-source-bound.md) extends the conditional-noise Gram argument to the complete binary function space. Distinct-site mixed cumulants give a finite upper sum with exact spectator cancellation. It initially looked suitable for the remaining inverse bound. An explicit star calculation instead shows factorial growth of distinct-site coefficients at fixed arbitrarily small qB. Exact leaf-count aggregation retains the true collective denominator and gives O(1/m) actual information. The rejected route is therefore the unmodified majorant, not the source information estimate itself.

The [checker](../checks/check_squarefree_source_bound.py) has separate partition, triangular-moment, original two-replica and count-aggregation implementations. Its [report](../output/squarefree-source-bound-checks.json) was reproduced byte for byte. The external cosh product used for the all-size factorial estimate is recorded in [the primary-source record](../input/sources/squarefree-cosh-product.json). The finite rational certificate itself does not require numerical special functions.

## Second batch: retain the posterior through a Dirichlet form

The [binary spectral-flow proof](binary-spectral-flow.md) derives q I'(q)=E_q(f_q), with the exact arithmetic conductance and a dimension-free comparison to heat bath. It makes the complete source posterior, rather than each cumulant coefficient, the variational object. Its interval criterion has the same explicit fourth-defect implication as the earlier Gaussian route but needs no Gaussian tail truncation.

The positive all-size result proves the FULL even gap for one latent sign with independent conditional coordinates, then independent products of such blocks. The weak hidden-sign estimate controls the nonzero first-level mass in a biased product expansion of an even function. Product tensorization keeps pairs of odd blocks. This handles arbitrary noised star marginals and disjoint unions of stars at weighted norm at most 1/4, including the very star that defeats the new coefficient majorant.

The [spectral checker](../checks/check_binary_spectral_flow.py) compares complete table derivatives, bit-flip forms, heat-bath sums, full Walsh matrices and exact parity eigenfunction witnesses. Its [report](../output/binary-spectral-flow-checks.json) was rerun byte for byte and hashes both the script and its immediately preceding exact helper. No numerical eigenvalue acceptance or quadrature is used. Both self-reviews explicitly distinguish full function-space results on restricted graph classes from polynomial-space results on general graphs.

## Publication and unresolved step

Ordinary git transport was attempted and failed to resolve github.com in this runtime. Authenticated Git-data writes were available. The first single-parent commit was fast-forwarded successfully, and the second is built on that published tree after rechecking the branch. No temporary branch, force update or GitHub Actions computation is used. All additions and changes are confined to the continuation unit.

The source-sensitive full information inequality and full even-gap window for critical cubic marginals remain unproved. A general random-geometry decomposition has additional conditional-mean variance, absent from a single hidden sign acting on an even function; ignoring it would be an invalid generalization. Source ratio control, pure-power normalization, uniqueness and special conformal covariance are still separate obligations. These batches contain self-review and exact regression checks, not independent-agent or proof-assistant certification.
