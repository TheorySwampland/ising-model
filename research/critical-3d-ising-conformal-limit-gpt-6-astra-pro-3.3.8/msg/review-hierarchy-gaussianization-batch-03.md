# Independent review of the complete nested grid Gaussianization

Unit: **Ising 3.3.8**, batch 03. Review date: 2026-10-08 UTC.

**Verdict: PASS within the stated model and scope.** The entire frozen manuscript
[`hierarchy-gaussianization-batch-03.md`](../work/hierarchy-gaussianization-batch-03.md)
was read and independently reconstructed. Reviewed SHA-256:

`8c9c5e23d45b336e2e6f96840e8b11596c53c77a4319da7dbb425c3a7e839983`.

The reviewer did not author the hierarchy manuscript or its no-level-loss
argument. The reviewer did author the earlier physical-scale path corollary,
which Section 5 cites as an application, and independently reviewed the parent
cell theorem in batch 02. This antecedent overlap is disclosed; the new
localization, martingale, covariance, and replacement proof below was checked
directly rather than accepted from that prior work.

## 1. Conditional localization and the full record

For the common-origin divisibility chain, `Sigma_s` is contained in every
finer grid and every fine cell is contained in a coarse cell. Conditioning on
the entire coarse grid leaves a product of finite cell Ising laws, with their
actual possibly signed boundary fields. Conditional expectation in this
product law proves (NG9): spins observed in other coarse interiors give no
information about `X_C` after the coarse boundary is fixed. This argument also
accounts for fine observed sites themselves and for sites on the coarse grid.

Thus each `V_C` is a centered, reversed-index Hilbert martingale with endpoint
`Y_C`, and distinct whole cell records are conditionally independent. For
`i<j`, `D_(C,j)` is measurable at `F_(r_(i+1))`, whereas the conditional
expectation of `D_(C,i)` there is zero. Conditioning the resulting tensor
identity once more on `F_s` proves (NG11). Taking adjoints handles the other
order; no unconditional independence of actual innovations is used.

Hilbert norms are scalar submartingales. Conditional Doob at `p=3` bounds the
maximum over **all** intermediate grids by a fixed multiple of the endpoint
third moment. At `p=2` it gives the tail factor 4 in (NG18). These are the
precise reasons the chain length does not appear. Repeated levels are harmless
zero martingale differences, and `r_0=1` makes the fine endpoint the actual
unconditioned-by-grid variable.

## 2. Gaussian construction and cancellation

The tensor `B_(C,i)` is PSD, measurable in the coarse record, and has range in
the deterministic finite span of the coefficients in `C`. A fixed coordinate
description of that span and a matrix square root give the asserted
conditional Gaussian vector without an infinite-dimensional identity Gaussian.

The martingale differences telescope to `Y_C`. Their conditional orthogonality
therefore gives the first identity in (NG15). Since
`V_(C,i)=sum_(k>=i) D_(C,k)`, its cross-level covariance with `V_(C,j)` is
exactly `sum_(k>=max(i,j)) B_(C,k)`, including the operator orientation stated
in the manuscript. The corresponding independent Gaussian sums have precisely
the same covariance. Their endpoint covariance trace is at most `a_C`, and
Gaussian Hilbert moments followed by Doob prove (NG16) with no dimension or
level factor.

Every bounded bilinear form on the finite product `E_J` decomposes into its
finitely many coordinate bilinear forms. Thus the tensor identities suffice
for exact quadratic Taylor cancellation. No estimate by a levelwise sum is
needed in that cancellation. The remainder uses the trilinear derivative norm
for the maximum norm directly, giving

`C ||D^3 F||_infinity (E||V_C||_max^3+E||W_C||_max^3)`.

This is bounded by `C ||D^3 F||_infinity a_C^(3/2)` by the preceding Doob
bounds. Summing over cells proves (NG6). The finite product equipped with its
maximum norm need not be a Hilbert space; the proof only requires its Banach
Taylor theorem, as the author explicitly states.

## 3. Infinite cells, stability, and compatibility

For any finite cell tail, the sum is again a reverse Hilbert martingale.
Conditional independence centers its endpoint variance, making the endpoint
second moment at most the sum of the cell proxies. Doob gives (NG18), for
original and Gaussian cells. Since `A` is finite, these tails converge in
conditional `L^2(E_J)` and bounded continuity passes (NG6) to the limit. This
also constructs the Gaussian series in (NG14). The absolute summability of
the original coefficients provides a consistent initial definition of `X`.

The error is pathwise in `F_s`, so any bounded `F_s` insertion is permissible.
It would not justify an arbitrary insertion measurable only on a finer grid.
The manuscript makes the narrower, valid statement.

Deleting intermediate levels merges disjoint Gaussian innovation sums. Their
covariances merge by the actual martingale orthogonality formula, so the
Gaussian conditional law agrees exactly with the direct coarsened-chain
construction. This is only for the same coarsest sigma-field. The explicit
exclusion of changes to that coarsest grid is necessary and correct.

## 4. Physical applications and growing test functions

The proxy calculation in (NG20) is exactly

`S <= sqrt(max_C a_C) sum_C a_C`.

The original reference variance lower bound supplies `A<=Cq` and
`max a_C<=Cq(s/L)^3`. Since `s<=floor L`, monotonicity gives `q<=1`; every
sublinear coarse spacing therefore makes the displayed error vanish without
requiring the residual variance to vanish. Nothing in this step changes the
original normalization.

For `rho(u)=(1+|u|^2)^(-2)`, the `H^(-nu)` norm of a translated point mass is
constant for `nu>3/2`. Hence the coefficient norms are absolutely summable at
each fixed `L`, and their squared sampling budget has the claimed size. For
the physical-scale Sobolev path application, the antecedent coefficient jets
and their square budget are exactly the hypotheses of the abstract Hilbert
theorem. The theorem consequently controls the maximum **over grid levels**
of the Sobolev norm of the full scale trajectory; it does not choose unrelated
Gaussian paths for different times.

For the polynomial-growth extension, condition on `F_s`. Any replacement
background, after subtracting `P_sX`, is a sum of independent original-cell
and Gaussian-cell martingales. Its endpoint directional subgaussian proxy has
trace at most `A`, and Doob gives a maximum-norm moment bound uniform in the
chain. The single-cell remainder is at most

`C_F ||u||^3 (1+||background||^p+||u||^p)`.

Conditional independence, the endpoint moment estimates, and `a_C<=A_0`
reduce this to
`C a_C^(3/2)(1+||P_sX||^p)`. Conditional Jensen then supplies the stated
annealed bound. Here the polynomial degree has its usual nonnegative-integer
meaning; degree zero is immediate. The text explicitly retains higher moments
for unbounded-test truncations, available in its specified applications.
Fixed products at a fixed number of selected levels have derivative constants
depending on their degree and selected probes, not the number of unselected
levels; the final mixed-moment assertion is therefore valid.

## 5. Scope and verification decision

The no-level-loss result genuinely strengthens applying the old single-grid
estimate repeatedly. The gain comes from replacing one complete cell record
and controlling its maximum by martingale structure. It supplies no estimate
on the distributional evolution of the coarse predictor or its random
covariance, no deterministic covariance substitution, and no all-scale law
uniqueness. The limitations stated in Section 6 correctly preserve those
open problems.

No repair was needed and the author's manuscript was not edited. The root's
separate nine-site 5079-assertion calibration was reported already complete;
it was not rerun, since the present proof review found no discrepancy requiring
another finite experiment. This review rests on the displayed conditional
expectation, covariance, Doob, and Taylor arguments, not on that calibration.
