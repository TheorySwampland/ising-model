# Review of weighted row response

Research date: 2026-10-08. Verdict: **PASS** for the actual [weighted-response source note](weighted-row-analytic-response.md), equations (1)–(21), including the closed endpoint of its quantitative interval, the canonical infinite-score passage, arbitrary diffuse Gaussian Laplace limits, both real likelihood-power formulas, and the moderate-deviation principle.

This review accepts the previously audited finite signed row theorem as an input and checks its new inheritance argument and every subsequent passage in the written source. It does not re-audit that theorem's complex interpolation or dyadic proof, and does not review the separate canonical `work/weighted-line-response.md`. No numerical test is used.

## Weighted estimate

The bounds \(\varepsilon\le a(d)\le qR\) follow respectively by taking the row index of a coefficient approaching the supremum and by Cauchy–Schwarz. The near harmonic sum and the far square-summable tail in (3) have the stated constants.

For (4), put \(x=R/\varepsilon\ge1\) and \(L=\lceil x^2\rceil\). Then \(L+1\le x^2+2\le3x^2\) and \(L+1\ge x^2\), so (3) is at most

\[
\varepsilon[1+2\log3+4\log x+\sqrt2]
\le5\varepsilon(1+\log x).
\]

This also verifies the harmless additive constant needed when \(R=\varepsilon\). If \(R\) stays bounded and \(\varepsilon\to0\), the right side tends to zero.

The kernel inequality in (5) replaces the original \(q\|d\|_2\) by \(a(d)\). The two crossing terms in the positive energy comparison give the factor \(4a(d)\) in the integral inequality for the finite maximum. The scalar Riccati comparison therefore yields (6) on its stated interval. All references remain finite positive models, and the argument makes no operator-order assertion.

## Inherited estimate

The finite part of the [signed row proof](../work/signed-spatial-third-response.md) only uses a positive reference that dominates the signed field and has endpoint propagators bounded by \(bh\). Starting that proof from the nonnegative field \(J\) in (7) is legitimate even when some couplings exceed \(\beta_c\).

Adding \(s|v|\), with \(\|v\|_2=1\), gives the same finite-maximum inequality with coefficient \(4q\). Thus the endpoint bound doubles at \(s=\rho_b=(8qb)^{-1}\). The finite signed energy comparison then gives the covariance and score-variance bounds stated below (9). Those are precisely the existing zero-free and interpolation inputs, so the constants \(L_b\) and \(C_3(b)\) are inherited unchanged.

For \(|t|\le\Lambda\), \(|\kappa+td|\le J_\Lambda\). Condition (10) keeps the denominator in (6) at least \(1/2\), including equality. Consequently \(b=2B\), and hence \(K_3=C_3(2B)\), is valid throughout the closed interval.

## Laplace passage

The contraction in (12) is valid with repeated indices. Bounding one coefficient by \(\varepsilon\), using \(2|d_id_j|\le d_i^2+d_j^2\), and using cumulant symmetry reduces each of the two terms to the same anchored absolute third-cumulant sum. The resulting bound is \(K_3\varepsilon R^2\). Integrating from zero gives the constants \(1/6\), \(1/2\), and \(1\) in (13)–(14), with absolute values handling negative parameters.

For a fixed finite score, all moment numerators and their exponential weights are bounded local functions. Canonical local convergence therefore passes the finite estimates without requiring uniqueness for any enhanced coupling field.

For an infinite square-summable score, truncations converge in \(L^2\) by the accepted covariance operator bound, their variances converge, and their weighted potentials and both norms do not exceed those of \(d\). A slightly larger same-sign parameter supplies an \(L^p\) bound for the exponential at an interior point. At the closed endpoint \(4Ba(d)|t|=1/2\), the source correctly reserves the larger interval \(4Ba(d)\Lambda\le3/4\). Its positive reference has endpoint constant \(4B\), so the inherited estimate with \(C_3(4B)\) supplies the needed exponential margin. That larger constant is used only for uniform integrability; taking limits in the original bounds preserves \(K_3=C_3(2B)\).

Margins on both sides of a parameter absorb every fixed polynomial factor in the differentiated numerator. This justifies passage of the first three derivatives as well as the transform. The same argument on each compact subinterval of \(4Ba(d)|t|<1\) gives a finite real Laplace transform and its usual analytic extension to the corresponding local complex strip. This is a statement about one square-summable score, not an extensive pressure.

## Gaussian limit and likelihood

Under (15), (4) eventually places any fixed compact real interval inside (10). The right side of (13) tends uniformly to zero there, and the variance limit gives (16). Tightness follows from the bounded variances. Uniform exponential bounds at slightly larger positive and negative arguments identify every weak subsequential limit by its Laplace transform and supply uniform integrability of every fixed polynomial moment. This includes \(v=0\), with the degenerate Gaussian interpretation.

No admissibility of the perturbed coupling profile enters this score argument. Only the baselines are critically dominated; all outward references are auxiliary finite models before the canonical score passage.

When the existing density identity applies, the logarithm of the baseline expectation of \(W_N^p\) is exactly \(\psi_N(p)-p\psi_N(1)\). Hence (17) holds for every fixed real \(p\), with the requisite integrability eventually supplied by the expanding parameter interval. Under the alternative law, \(\mathbb E_{\mathrm{alt}}W_N^p=\mathbb E_{\mathrm{base}}W_N^{p+1}\), giving the stated exponent \(p(p+1)v/2\). These formulas concern the complete-law density and do not transfer directly to physical projected laws or Perron overlaps.

## Moderate deviation

Condition (18) implies \(q_N\varepsilon_N\to0\) because \(a(d_N)\ge\varepsilon_N\). For every fixed \(t\), it also eventually admits the parameter \(tq_N\) in the quantitative interval. Dividing (13) by \(q_N^2\) gives (20), since the remainder is bounded by a constant times \(|t|^3q_N\varepsilon_NR_N^2\).

Chernoff bounds from (20) give exponential tightness. Choosing the optimizing parameter near each point and taking a finite cover proves the upper bound on a compact set; exponential tightness extends it to an arbitrary closed set.

For the lower bound at \(x\), the tilt parameter \(t=x/v\) is valid because \(v>0\). Equations (14) show that its mean for \(Y_N\) tends to \(x\), while its variance tends to zero. On \(A_\delta=(x-\delta,x+\delta)\), the change-of-measure bound is explicitly

\[
\mathbb P(Y_N\in A_\delta)
\ge
e^{-tq_N^2x-|t|\delta q_N^2+\psi_N(tq_N)}
\mathbb P_t(Y_N\in A_\delta).
\]

The last probability tends to one. Taking logarithms, dividing by \(q_N^2\), and then shrinking \(\delta\) gives \(-x^2/(2v)\). Optimizing over points of an open set completes the stated lower bound. The explicit sufficient condition after (21) follows directly from (4). No canonical enhanced Gibbs state is used in this exponential-tilt argument.

## Scope

No correction is required. The source's final exclusions are appropriate: these results give neither a fourth pressure derivative nor an analytic neighborhood for a constant infinite-row perturbation, and they do not improve the slab entropy or Perron endpoint estimates. The moderate deviations and likelihood powers remain statements about the specified row scores and complete-law densities.
