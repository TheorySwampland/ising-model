# Review of the local parity score

Review date: 2026-10-08. The research lead read the complete actual [source](parity-local-score.md), equations (1)–(11), and independently reconstructed the representation, covariance algebra, spatial summation, score projection, and finite-cycle determinant. Verdict: **PASS**. No mathematical correction remains.

The coordinating reviewer and source author developed the local-statistic projection refinement together. The research lead did not participate in that derivation. A discussion of why summable covariance alone does not justify stronger source-law concentration occurred after the decomposition had been reported; this review retains that limitation rather than treating it as a new concentration theorem. No old verifier or numerical test was rerun.

## Marginal and score

For a fixed parity configuration and the first three replica configurations, the fourth configuration is uniquely determined site by site. The coordinate transformation is a bijection, so the factor \(Z_J^{-4}\) and the absence of any extra factor in (1) are correct. The exponent is a local interaction of hidden replicas; integrating those replicas need not give a local marginal potential.

Conditional on all four replica exteriors of one physical site, the four remaining spins are independent. Each conditional mean has absolute value at most \(\tanh(6\beta_c)\), including signed couplings. The product mean therefore has absolute value at most its fourth power. Tower conditioning to the exterior parity sigma-field proves both probability bounds in (2), also for infinite canonical states through their product DLR kernel.

The finite-support coupling tilt is bounded. Its projection to the full parity observation has density equal to the conditional exponential moment divided by its unconditional counterpart. Differentiation gives (3). A mixed second derivative gives the conditional covariance minus the unconditional covariance in (4); the factor four follows from independence of the four physical replicas. At a saturated background the local density still defines the derivatives; the claimed canonical endpoint interpretation retains admissibility.

## Replica decomposition

Expansion of \(\prod_j(m_e+\zeta_e^{(j)})\) separates its constant and first-replica terms exactly as in (5). If two higher-order monomials use different replica subsets, at least one replica contributes a single centered factor, so their expectation is zero. Equal subsets of size \(j\) contribute \(C_{ef}^j\). The coefficients \(6,4,1\) in (6) are therefore correct.

Writing \(a=m_em_f\), the covariance polynomial is

\[
6a^2C_{ef}^2+4aC_{ef}^3+C_{ef}^4
=C_{ef}^2[(C_{ef}+2a)^2+2a^2].
\]

This verifies nonnegativity even when the background, means, or energy covariance have signs. Since \(|a|,|C_{ef}|\le1\), its upper bound is \(11C_{ef}^2\). Every higher-replica term is also orthogonal to every centered one-replica observable.

The accepted energy comparison supplies the stated \(8K^2/(1+d)^2\) envelope after separating zero distance. Squaring and multiplying by eleven gives \(704K^4/(1+d)^4\). The lattice count is conservative and correct: at distance zero at most twelve edges meet the two endpoints; at integer distance \(r\ge1\), the union of their two sup-norm shells has at most \(48r^2+4\) sites and hence at most \(288r^2+24\) incident edges. Bounding by \(312/(1+r)^2\) gives the displayed \(C_{\rm lat}\). The elementary quadratic-form bound proves (7), including the \(L^2\) completion for arbitrary square-summable coefficients.

## Information budget

The positive lower coupling bound applies only where the score coefficients are supported. GKS comparison with a single edge gives the required \(m_e\ge\tanh J_-\) there. The local statistic satisfies the exact identity \(Z_d=T_d+H_{d/m^3}\), and is measurable from parity bonds.

With \(P\) denoting conditional expectation onto the parity sigma-field, \(PZ_d=Z_d\) implies

\[
PT_d-Z_d=-PH_{d/m^3},\qquad
T_d-PT_d=-(H_{d/m^3}-PH_{d/m^3}).
\]

The squared norms of these two orthogonal parts sum to \(V_H\). This proves both inequalities in (8), as well as the unnumbered exact error-plus-information-loss identity. The Fisher loss is an averaged conditional variance. No pointwise conditional Hessian estimate has been inferred.

Replica-order orthogonality gives \(\operatorname{Cov}(T_d,H_{d/m^3})=0\), so \(\operatorname{Var}Z_d=V_d+V_H\). Because \(Z_d\) is observed, \(\operatorname{Cov}(PT_d,Z_d)=V_d\). Cauchy–Schwarz yields precisely \(I_\pi(d)\ge V_d^2/(V_d+V_H)\), and subtraction gives the second inequality in (9). The zero-variance convention is harmless. The statistic itself, rather than an unspecified optimal observation, realizes this one-dimensional projection bound.

For bounded coefficients in an \(O(R^3)\) window, the source correctly gives an \(O(R^3)\) squared error and Fisher loss. A vanishing relative loss needs a separate lower bound on \(V_d/\|d/m^3\|_2^2\), which is not supplied. In particular the \(CR^4\) upper variance allowance cannot be used as such a lower bound.

## Finite-cycle check

The adjacent, opposite, and four-spin correlations quoted for the free four-cycle follow from its even-subgraph polynomial \(1+t^4\). Raising each to the fourth power and applying binary Fourier inversion gives (10), including its saved plus sign before the \(B\)-term. At \(p_2=p_4=1\), the four unnormalized weights and determinant are correct.

For a direct factor check, set \(u=t^2\). After taking out \(16t^8/(1+t^4)^8\), the determinant numerator is

\[
8(1+u^2)^4+128u^4-(1+u)^8
=(1-u)^4(7+20u+42u^2+20u^3+7u^4).
\]

It is strictly positive for \(0<t<1\). Thus the two nonadjacent parity variables are conditionally dependent despite fixing their physical separator. This is an exact nearest-neighbor Markov obstruction on the finite cycle. It is not a counterexample to full-lattice quasilocality or to longer-range effective interactions.

## Scope

The new actual-model content is the summable higher-replica remainder and quantitative local approximation of the matching-law thermal score, including the information-loss budget. It is compatible with a Gaussian contact limit of the parity site field because the score uses parity bonds and retains the underlying energy covariance.

No exponential concentration, source-law transport, response lower bound, or continuum fourth amplitude follows merely from (7)–(9). Replacing random coefficients by their absolute values in an existing determinant estimate would remove the cancellation responsible for the summable remainder. These limits are explicit in the source. No canonical, navigation, peer file, or commit was changed by this review.

## Canonical promotion audit

The research lead read the exact correspondence with [the canonical theorem](../work/parity-local-score.md), its provenance footer, the saved source backlink, and the sole opening pointer in [charged-cut-parity-response.md](../work/charged-cut-parity-response.md). All eleven equations and supporting proof paragraphs agree exactly after the one energy-comparison link is made relative to the canonical destination. The concluding scope and contributor attribution are preserved. Verdict: **PASS**, without repeating the already completed mathematical derivation.

The pointer states a matching-vacuum thermal score approximation and bounds its squared error and Fisher loss by \(O(R^3)\) for bounded coefficients on the original window. It does not extend that estimate to the positive source law or infer an improved macroscopic response. The source and review links resolve to the actual completed records. The canonical footer's pending-promotion sentence was then replaced by a link to this completed audit; no theorem or proof changed.
