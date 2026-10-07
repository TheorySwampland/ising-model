# Graded layer record: independent review

Date: 2026-10-07. The complete [main note](graded-layer-record.md), equations (1)–(23), passes this independent audit. The entire amended note was reread after the conditional endpoint proof was added. The result concerns the stated conditional power envelope and actual native records, with a separate Riesz second-moment premise for the endpoint cost; it proves neither macroscopic screening nor its failure. No numerical test is needed for these finite identities and limiting arguments.

## Normal cost

Coordinate MMS monotonicity gives both \(D_m(r)\ge0\) and \(D_m(0)\ge1-G(e_1)>0\) for every \(m\ne0\). Finite energy makes the latter constant strictly positive uniformly in the free-state limit. In the exact variance identity (6), nonnegativity of \(g\) permits discarding every off-diagonal summand. The factor two in that identity cancels the factor one-half in the lower Riemann-sum bound, giving precisely

\[
\operatorname{Var}(\Psi_a^m(g)-\Psi_a^0(g))
\ge c^2[1-G(e_1)]\|g\|_2^2a^{2-p}.
\]

Multiplication by \(aV_{a,m}\) then gives (8), since \(1+(2-p)=\kappa\). Its uniformity in nonzero \(m\) is valid. The central layer has identically zero difference and is correctly excluded from this lower bound.

The trace theorem supplies the opposite estimate \(C_g|am|^{2-p}\). For (9), the resulting series is bounded by

\[
C\alpha a^{\kappa-q}\sum_{m\le M_a}m^{2-p-q}.
\]

Its summation gives (10) exactly when \(q<\kappa\). Under the power hypothesis alone, the equality case gives a logarithmic upper estimate; that upper estimate does not prove that the actual cost diverges. Above equality, the first-layer contribution to the lower bound does diverge. The main text keeps these three conclusions distinct from its additional conditional endpoint theorem.

## Native dose

For Gaussian records, the Brownian observation posterior retains the original nonnegative couplings and adds signed site fields. The squared conditional-mean martingale has expected quadratic variation

\[
\int_0^1\sum_i s_i\,
\mathbb E\operatorname{Cov}(\sigma_0,\sigma_i\mid Y(t))^2\,dt.
\]

The signed-field covariance comparison bounds each squared covariance by \(G_\Lambda(0,i)^2\). The initial mean is zero, proving (11) without any assertion that the source or posterior is Gaussian.

For an erasure step, write

\[
v_i=\operatorname{Var}(\sigma_i\mid\mathcal F),\qquad
d_i=\frac12\left(
\mathbb E[\sigma_0\mid\mathcal F,\sigma_i=1]
-\mathbb E[\sigma_0\mid\mathcal F,\sigma_i=-1]\right).
\]

The finite-change signed-field comparison gives \(0\le d_i\le G_\Lambda(0,i)\). Prior pins may be removed with their induced fields retained; domain monotonicity then compares the remaining free graph with the original graph. A perfect reveal has exact gain \(v_id_i^2\), and the independent reveal flag multiplies it by \(r_i\). Thus the gain is at most \(r_iG_\Lambda(0,i)^2\), with zero gain when the site is already determined. Martingale orthogonality proves (12). No inverse finite-energy factor or independence assumption on posterior fields is required.

The actual erasure probabilities are \(r_i=\min(1,s_i)\le s_i\), so replacing them by \(s_i\) in the upper bound (13) is legitimate at every mesh. The normal cost is separately defined using the declared, uncapped profile \(V\); it is not an erasure information cost.

## Exhaustion and rate

The order of limits in the proof is correct. At fixed mesh and fixed finite record patch, free-box exhaustion gives total-variation convergence of the relevant finite spin marginal. Passing that marginal through its fixed channel contracts total variation. For target \(\sigma_0\), the prediction loss can be minimized over predictors in \([-1,1]\), whose squared losses are bounded by four. Therefore the Bayes risk, and hence explained variance, converges. Only after this step does the proof enlarge the transverse patch and use \(L^2\) martingale convergence. No conditional-independence assertion for an infinite separator is needed.

The squared-correlation plane sum is finite because \(p>1\): its outer shell exponent is \(1-2p<-1\). The central square and outer shells both give \(C(1+|m|)^{2-2p}\), establishing (14). Substitution yields (15), including the two-sided layer count in its constant.

The exponent in the last series is \(2-2p-q\), so its summation threshold is \(q_*=3-2p\). Above that threshold the sum is bounded; at it the sum is logarithmic; below it the sum is \(O((\epsilon/a)^{q_*-q})\). In the last case the remaining mesh power is

\[
(\kappa-q)-(q_*-q)=p.
\]

This verifies all three branches of (16), including \(p=3/2,q=0\). The convention \(a\le\epsilon\) controls the finite cutoff uniformly. Adding \(m=0\) contributes only \(O(\alpha a^{\kappa-q})\), as stated.

## Endpoint and scope

The single-coordinate endpoint lower bound is exact: the Gaussian output at \(e_1\) has variance \(1+s_*\) and covariance \(\sqrt{s_*}G(e_1)\) with \(\sigma_0\). Its linear predictor therefore explains the amount in (18), which the full nonlinear predictor can only increase. For an erasure at that site, the explained variance is exactly \(\min(1,s_*)G(e_1)^2\). These positive lower bounds exclude the endpoint from the vanishing-information conclusion.

The amended endpoint warning is necessary and correct. If \(s_*\ge1\), capped erasures reveal every spin in the first layer exactly. The cost lower bound does not exclude that record at bounded fixed strength, and the trace modulus alone has not supplied a mesh-uniform cost bound there. Consequently the nonreconstruction statement is restricted to \(q<\kappa\), rather than every profile with a potentially finite actual cost. Under the power hypothesis alone, the actual endpoint cost remains undetermined.

## Conditional endpoint cost

Equations (20)–(23) also pass under their explicit additional second-moment premise. The proof of (20) does not invoke a field-law theorem with an unstated law-convergence assumption. At fixed mollifier width \(h\), the normal modulus bounds the layer-to-bulk approximation in \(L^2\), uniformly in the integer layer. Replacing \(a_j\lfloor t/a_j\rfloor\) by fixed \(t\) changes the bulk test by a quantity tending to zero in Schwartz seminorms. The uniform covariance bound controls that change before the assumed second-moment convergence is used. Finally \(h\downarrow0\) recovers the plane covariance: the same-plane singularity is bounded by the integrable two-dimensional kernel \(|z-w|^{-p}\), while the fixed positive separation causes no singularity. These steps establish (20) for each fixed \(t>0\), without Gaussianity or another subsequence.

The small-\(t\) constant in (21) is correct. The scaled kernel is integrable near zero because \(p<2\), and at infinity its radial integrand is \(O(r^{-p-1})\). Polar integration gives

\[
\begin{aligned}
\int_{\mathbb R^2}K_p(u)\,du
&=2\pi\int_0^\infty
\left[r^{1-p}-r(1+r^2)^{-p/2}\right]\,dr\\
&=\frac{2\pi}{2-p}.
\end{aligned}
\]

The antiderivative is \([r^{2-p}-(1+r^2)^{1-p/2}]/(2-p)\). Its limit is zero at infinity and \(-1/(2-p)\) at zero. Cauchy–Schwarz bounds \(|A_g(tu)|\) by \(\|g\|_2^2\), and translation continuity gives \(A_g(tu)\to\|g\|_2^2\) for each fixed \(u\). Dominated convergence, including the factor two in \(v(t)\), therefore gives \(4\pi\|g\|_2^2/(2-p)\).

The step-function representation in (22) exactly integrates each positive-layer summand over its cell of length \(a\). At fixed \(0<\eta<\epsilon/2\), all relevant cells lie in the observed range for sufficiently small mesh. Restricting to this interval discards only nonnegative cost. Pointwise convergence of both the coefficient and the variance then permits Fatou's lemma, with no uniform estimate at shrinking separations.

Since \(\kappa=1+(2-p)\), the limiting integrand is asymptotic to a strictly positive constant times \(t^{-1}\). Sending \(\eta\downarrow0\) only after taking the mesh liminf proves (23). It proves divergence along the specified sequence, not a lower bound of order \(\log(1/a_j)\). A fully pinned first erasure layer is compatible with the divergence of the total declared normal cost. The power-only conclusion and the stronger conclusion with Riesz second moments are correctly separated.

For each fixed strength and \(q<\kappa\), (16) tends to zero. Taking strength to infinity afterwards gives exactly (19); no uniformity over mesh-dependent unbounded strengths is asserted. The total-variation identity (17) is the elementary binary posterior formula. Its microscopic conclusion does not provide a lower bound on any normalized bulk-source screening error. Within these boundaries, the proof passes without further correction.
