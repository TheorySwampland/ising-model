# Independent review of the native contact and covariance increment

Reviewer: Ising 3.3.8 FK-transport investigator. Date: 2026-10-08 UTC.

Reviewed manuscript: [`work/curvature-batch-02.md`](../work/curvature-batch-02.md), frozen author version with SHA-256 `75fee78c6ba3e3609e6354988a54176f3b3e8ff9500e792c38bd8727a70d5f58`.

**Result: passed mathematical review.** The original-state estimates, the entrywise positive nested increment, and the Fourier `L^1` decomposition follow from the stated hypotheses. No conclusion establishing scale-curvature decay, fixed amplitude, full field-law uniqueness, or deterministic conditional covariance is supported or claimed by this review.

## Scope and method

The reviewer read the complete manuscript and independently reconstructed its argument. Sections 2--6 were first reviewed before the author's new Section 7 was added; the completed frozen Section 7 was then read and reconstructed in full. The only initial issue was a missing `+` before the remainder in (4.3), which the author corrected before this frozen version. No author file was edited by the reviewer.

No existing finite checker was rerun without a new reason. The evidence below is direct analytic reconstruction, independent of the author's finite diagnostic. The adopted original-state inputs are the exact DLR product structure for finite complementary cells, finite-volume FKG for arbitrary real external fields, the arbitrary-field covariance bound already audited in batch 01, and critical plus-boundary magnetization tending to zero.

## Periodic conditional covariance

For each fixed grid spacing, conditional covariance vanishes between different complementary cells. Averaging over the translation-invariant original state leaves one identical cell matrix repeated with period `r`. Each conditional matrix is positive semidefinite, and arbitrary-field FKG gives nonnegative entries. Averaging preserves both properties; the upper bound by the zero-field free cell covariance and then by `G` has the correct direction.

The positive lower bound for `m_r` is valid: conditioning further on every other spin makes each diagonal conditional variance at least `sech^2(6 beta_c)`. Conditional variance decomposition gives the same lower bound after averaging with only the grid observed. Summing the diagonal and using nonnegative off-diagonal entries proves (2.6).

Equation (2.8) is consequently exact. The source weights may change sign, but they multiply a genuinely nonnegative matrix only after the exact covariance identity is established.

## Poisson reconstruction and its derivative

With `rho=r/L`, Poisson summation contributes a zero mode with factor `rho^(-3)` and nonzero modes of order `rho^M` for arbitrary fixed `M>3`. The coefficient sum is `r^3 m_r`; their product is exactly `L^3 m_r`, so the power and prefactor in (3.4) are correct. Uniform Schwartz seminorms hold because the cell shifts `u/L,v/L` stay in a bounded set. A grid-origin change multiplies only the Fourier modes by phases, giving the stated uniformity without averaging the origin.

All claimed time derivatives hold with `r` fixed. Applying `A=-x dot grad` to the source reproduces the derivative of the continuum zero mode; integration by parts accounts for the derivative of `L^3`. Thus the same error works for each fixed jet, and no derivative of `floor(r(L))` appears.

The convolution covariance is positive because its Fourier multiplier is a quadratic form in the positive semidefinite cell matrix. Its positivity is not inferred from nonnegative entries alone. The symmetric displacement kernel cancels the odd moments, giving the contact error `O(L^3 m_r rho^2)`. Cubic symmetry forces the second displacement tensor to be `b_r` times the identity. Integration by parts gives the negative sign and coefficient `-L b_r/2` in (4.3). Its truncated form is correctly not asserted to stay positive at all frequencies.

## Normalization and curvature

The normalized reconstruction errors divide by `V_L` comparable to `L^3 chi_floor(L)`. Since `r<=floor(L)`, the ratio `m_r/chi_floor(L)` is bounded by one. Therefore every `r=o(L)` gives a vanishing covariance error without an exponent assumption. For sufficiently small `rho`, the reconstructed reference variance is within a fixed fraction of the original positive variance. This justifies every denominator used for the reconstructed slope and curvature.

The slope uses one normalized covariance ratio; the curvature uses their finite quadratic combination. The uniform original source envelope and the finite jet error hence give (5.8)--(5.9). At `r=L/(log L)^p`, the weighted integral is bounded by a constant times `integral t^(1-pN) dt`; the criterion `pN>2` is correct. The white approximation needs `p>1` for that same weighted integral. These facts establish integrability of the approximation error only.

For `V=W+R`, direct differentiation of `d=R/V` gives `d'=2d(1-d)(k_R-k_P)`. This yields the positive mixture term `2d(1-d)(k_P-k_R)^2` in (6.4). Replacing `k_R` by `3/2` requires the stated control of `1-d`, and the manuscript explicitly retains the larger error if this control is absent. The stable reconstructed curvature has no division by the bare predictor variance. The coefficients `3/2` and `9/2` in (6.7)--(6.8) follow from differentiating the `L^3` white contribution twice.

## Entrywise positive nested increment

The new step (7.3) uses more than projection order, and its use of conditional FKG is valid. If `r|s`, then every fine cell is contained in one coarse cell, apart from its coarse boundary. The explicit `P_r sigma_x` is an increasing function of its fine-grid boundary spins; at an observed site it is simply that spin. Given the coarse grid, the remaining fine-grid spins have the marginal of a product of ferromagnetic cell measures with possibly signed boundary fields. Such a marginal is associated. The conditional covariance of these two increasing functions is therefore nonnegative.

The increment matrix is positive semidefinite independently of this entrywise argument. Its conditional definition also makes it vanish on coarse-grid sites and between different coarse cells. Conditional variance decomposition proves (7.4), including cases where one or both sites lie on an intermediate fine grid.

The mass count in (7.5) is exact: the interior of one coarse period contains `(s/r)^3` fine-cell interiors. Fine-grid separating sites contribute zero to the fine residual. Hence the coarse cell sum subtracts exactly `s^3 m_r` from `s^3 m_s`. This proves nested monotonicity, with no claim for arbitrary nondividing spacings.

All Poisson and contact arguments can now be applied to the increment matrix itself, because it has the same positivity, periodicity, and finite-range properties. The common source constants are independent of the pair of spacings. Summing the errors against nonnegative masses `m_s-m_r` gives the telescoping budget (7.7), with no factor equal to the number of layers.

## Phase average and spectral limit

For a fixed pair displacement `z`, averaging the residual kernel over the `r^3` origins gives precisely the sum in (7.8). When `r|s`, averaging the nested increment over `s^3` origins counts each fine origin equally often. Thus `bar q_s-bar q_r` has nonnegative coefficients. Averaging the positive semidefinite increment kernels also gives a stationary positive definite kernel. Since its range is finite, its Fourier polynomial is nonnegative pointwise. This is the correct reason for the second inequality in (7.9).

For (7.10), deep cell sites have conditional means in absolute value at most the plus-boundary magnetization of a smaller centered cube. The probability here is not a boundary-spin independence assumption: the bound holds for every boundary assignment. The fraction of placements near a cell wall vanishes as `r` increases, and critical continuity makes the deep-site bound tend to zero. Hence `bar q_r(z)->G(z)` for each fixed `z` along all integer spacings.

The dyadic increments `D_j` are therefore nonnegative, positive definite, finite-range, symmetric and cubic invariant, and sum pointwise to `G`. Their Fourier polynomials are nonnegative. Tonelli gives

`integral sum_j hat D_j = sum_j D_j(0) = G(0) = 1`.

Thus the Fourier sum is finite almost everywhere and its partial sums converge in `L^1`. Interchanging each bounded character with that `L^1` limit identifies its Fourier coefficients as `G(z)`. The claimed spectral density follows without treating the Fourier series of `G` as absolutely summable. This distinction matters at criticality.

Finally, divergence of `m_r` follows by fixing a finite radius, taking its finite sum of the pointwise convergence, and then using the known divergent critical susceptibility. The manuscript does not infer a rate or comparability to `chi_r` from this argument.

## Residual limitation

This review certifies the covariance/contact reconstruction and the positive nested covariance decomposition under the stated original-state inputs. It supplies no concentration of the actual random conditional covariance, no law-level replacement of that covariance by its mean, no independence of the original increments, and no decay of the remaining scale curvature. The manuscript preserves each of these distinctions.
