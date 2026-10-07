# Product-record source independence: independent review

Date: 2026-10-07. The complete [main proof](product-record-source-independence.md), equations (1)–(27), passes this fresh independent audit. The finite comparison, quantitative clipping, integrated Wasserstein conclusion, unchanged-channel source tilt, and actual plane application have the stated scope. No mathematical correction is required.

The inherited [white-tangent domain-transfer argument](../../critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md), [boundary-saturation note](boundary-saturation.md), and [even-response adoption review](even-response-adoption-review.md) were read in full for attribution and comparison. The finite prediction proof and plane estimate in [boundary-information](boundary-information.md), equations (1)–(10), were also reconstructed. A separate reviewer independently checked the Wasserstein and source-tilt arguments, their endpoint cases, the signed-envelope extension, and the limiting passages. No numerical test or peer-file edit was needed.

## Finite channel

The original finite Ising measure can have arbitrary real site fields for the comparison (2). Ferromagnetic pair couplings give FKG both before observation and after adding any finite likelihood fields. The later quantitative tail estimates impose zero field separately.

For a completely general site channel, the dominating measure \(\nu_i=Q_i^++Q_i^-\) has mass two, and its densities satisfy \(l_i^++l_i^-=1\) almost everywhere. Thus
\[
l_i^+-l_i^-=\tanh h_i,\qquad
h_i=\tfrac12\log(l_i^+/l_i^-),
\]
including \(h_i=\pm\infty\). Formula (4) correctly proves stochastic ordering without asserting absolute continuity between the two channel laws at their singular endpoints. The simultaneous zero set is null.

Bayes' formula makes the entire likelihood-field vector sufficient for every spin observable. Infinite coordinates pin their spins; taking the corresponding field limits retains the induced fields on unpinned neighbors and preserves FKG. No positive-likelihood restriction excludes exact reveals or erasures.

The monotone quantile coupling is valid on the extended ordered line. It represents each likelihood field as a function increasing in its spin and an independent uniform variable. Association of the spin vector, closure under independent products, and closure under increasing maps therefore prove association of the actual field record. Independence of its unconditional coordinates is neither true in general nor used.

If \(M\pm F\) are increasing spin observables, their posterior expectations are increasing functions of the likelihood fields. Applying association to these two bounded functions gives exactly
\[
\operatorname{Cov}(m_M+m_F,m_M-m_F)
=\operatorname{Var}(m_M)-\operatorname{Var}(m_F)\ge0.
\]
This proves the comparison with the explained variance of the same positive envelope. It does not use a matrix covariance order or GHS in a conditional mixed-field state.

The complete-record requirement is essential. For independent fair spins and the processed parity record, a positive sum has zero conditional mean while the product is known. For example \(M=(\sigma_1+\sigma_2)/\sqrt2\) and \(F=\sigma_1\sigma_2/\sqrt2\) even satisfy \(M\pm F\) increasing, so this processed record would directly contradict an unrestricted version of (2). The main text correctly permits further processing only after obtaining a bound from the complete product record.

## Moment bound

For zero-field nonnegative linear sources, the GHS integration in (7) proves the variance-normalized two-sided sub-Gaussian bound. The same estimate also follows from the inherited Ising pairing inequality. It is an unconditional prior bound; arbitrary external fields do not supply that variance proxy.

For the normalized positive vector, a single spin increase increases every component. Consequently \(\sum_jL_jX_j\pm\varphi(X)\) are increasing, and the centered \(L^2\) triangle inequality gives precisely (8), with \(\sum_jL_j\sqrt{\alpha_j}\). There is no independence assumption between sources.

The polynomial cutoff has the claimed coordinate Lipschitz constants \(A_j(P)K^{d-1}\). Writing \(R=\max_j|X_j|\), Cauchy–Schwarz gives
\[
\mathbb E|P(X)-P(T_KX)|^2
\le C_{P,k}\,\mathbb P(R>K)^{1/2}
\le C'_{P,k}e^{-K^2/4}.
\]
The remaining factor is a uniformly bounded \(4d\)-moment, so taking the square root gives (11). The centered conditional-expectation operator is an orthogonal projection onto the centered record-measurable subspace and hence is an \(L^2\) contraction.

With \(K^2=8\log(1/\varepsilon)\), the two terms in (12) are bounded by a constant times \(\sqrt{\varepsilon}\,[\log(1/\varepsilon)]^{(d-1)/2}\) and \(\varepsilon\). Squaring gives (13). The stated conventions cover \(\varepsilon=0\), the remaining bounded range of \(\varepsilon\), and constant polynomials. Conditional Jensen and higher prior moments justify interpolation to every finite \(L^q\).

The signed-source extension retains the necessary positive envelope. Absolute coefficient comparison in each even spin-monomial expansion bounds its moments by those of \(M\); spin-flip symmetry removes odd moments. This proves the common proxy \(C\), including the zero-variance case, without assuming a lower variance bound for any signed source.

## Conditional law

The compact-net proof gives the claimed integrated, uncapped Wasserstein conclusion. On the fixed cube, anchored one-Lipschitz functions form a compact set in the uniform norm. Composing a net member with coordinate clipping gives coordinate Lipschitz constants at most one. Formula (8) bounds each centered conditional expectation in squared \(L^2\) by \(\varepsilon\). Therefore
\[
\mathbb E\max_{\ell\le N}
\left|\mu_Y(f_\ell\circ T_R)-\mu(f_\ell\circ T_R)\right|
\le\sqrt{N\varepsilon}.
\]
The approximation error is \(2\eta\), proving (15).

The cube diameter gives \(W_r^r\le(2R\sqrt{k})^{r-1}W_1\). Each clipping transport is bounded by its \(r\)-th tail moment. Averaging the posterior tail returns exactly the prior tail by the tower property; the sub-Gaussian marginal bounds control both uniformly. This proves every term and the factor \(3^{r-1}\) in (16).

The order of limits is valid: first the sequence parameter at fixed \(R,\eta\), then \(\eta\downarrow0\), then \(R\uparrow\infty\). The dimension remains fixed. No convergence of the changing prior laws is required, and the result is \(\mathbb E W_r^r\to0\), stronger than convergence in probability of a capped metric. It is not a joint total-variation or Shannon-information assertion.

## Source tilt

Keeping the channel fixed while changing the prior gives the exact likelihood ratio in (17). The reference law is the original actual output law, not independent white noise. Its chi-squared divergence is exactly the variance of the conditional exponential divided by the squared prior exponential moment.

The constant in (18) is valid:
\[
\begin{aligned}
\|e^{tX}-e^{tT_KX}\|_2
&\le
2\bigl(\mathbb E e^{4T|X|}\bigr)^{1/4}
  \mathbb P(|X|>K)^{1/4}\\
&\le2\sqrt2\,e^{2T^2-K^2/8}.
\end{aligned}
\]
The clipped exponential has Lipschitz constant at most \(Te^{TK}\). Jensen gives the denominator at least one. Taking \(K=2\sqrt{\log(1/\alpha)}\) yields precisely (20), uniformly for \(|t|\le T\). The cutoff \(K=0\) at \(\alpha=1\) is allowed; at \(\alpha=0\), first keep the cutoff finite and then send it to infinity.

For the vector extension, convexity with weights \(|t_j|/T\) bounds the exponential moment without independence of the coordinates. The union bound contributes the factor involving \(k\); the displayed \(2\sqrt{2k}\) is a valid conservative constant. The signed-envelope rescaling in (24) has the correct \(C\) in both the cutoff and exponential tail. Finally, \(\exp(c\sqrt{\log(1/u)})\) is bounded by a constant times any prescribed negative power \(u^{-\zeta}\), giving the stated \(O(u^{1-\zeta})\) rates after adjusting constants. No sub-Gaussian estimate under the tilted prior is used.

## Plane and passage

The plane corollary uses the previously proved estimate for the positive bulk envelope:
\[
\rho_a\le
\sqrt{B_a}\left(\sum_iF_{a,i}^4\right)^{1/2}
\le C_h a^{2\Delta-1}\sqrt{B_a}.
\]
The separated support gives \(F_{a,i}\le C_h a^\Delta(1+|ai|)^{-2\Delta}\), and the plane sum contributes \(a^{-2}\). Hence \(B_a=o(a^{2-4\Delta})\) is exactly the sufficient vanishing condition. The covariance envelope also gives the required uniform source variance. These inputs apply to changing finite patches and arbitrary nonuniform precisions.

At each fixed mesh, the source support and record set are finite while the free volume grows. Convergence of their finite spin marginal in total variation survives application of the fixed channel. For \(|F|\le K\), the identity
\[
\mathbb E\bigl(\mathbb E[F\mid Y]\bigr)^2
=\sup_{|g|\le K}\{2\mathbb E[Fg(Y)]-\mathbb E[g(Y)^2]\}
\]
justifies continuity of its explained second moment. Clipping and the uniform tail estimates then handle the quantitative observables. This does not exchange conditioning with a continuum field limit.

For a countable record, increase its finite restrictions at fixed mesh. The common budget bound controls their explained variances, and \(L^2\) martingale convergence passes the comparison to the complete countable record. The source-law argument is then applied. No infinite-record density relative to white noise is required.

## Attribution and boundary

The monotone-envelope covariance argument was already present in the white-tangent boundary criterion and its posterior extension. The earlier product-record corollary already controlled a quadratic even response from small odd predictions. The present addition is association of the general canonical likelihood-field record, the direct comparison (2), and its all-Lipschitz, polynomial, integrated-law, and unchanged-channel tilt consequences. Its polynomial bounds do not claim to improve every coefficient or asymmetric regime of the earlier two-source estimate.

The plane majorant itself is inherited. The new theorem strengthens its consequence for each fixed macroscopic source vector. It supplies neither the missing bound forcing small explained variance at informative natural plane strength nor a nonlinear-minus-linear residual estimate when the positive-envelope explained variance stays of order one. It proves no microscopic boundary saturation, strict four-point deficit, conformal covariance, or scaling-limit uniqueness. Within those boundaries, the complete proof passes.
