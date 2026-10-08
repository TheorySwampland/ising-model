# Signed spatial third-response review

Research date: 2026-10-08. Independent actual-file audit of [the canonical signed row theorem](../work/signed-spatial-third-response.md), equations (1)–(23), and [the revised uniform analytic source](signed-third-spatial-route.md), equations (1)–(14). The finite-graph signed energy comparison, critical infrared bound, canonical uniqueness, and previous \(C^2\) pressure identities are accepted inputs and are not reaudited here.

## Verdict

Pass. The positive enhancement argument supplies a uniform real and complex comparison neighborhood in every finite unit \(\ell^2\) row direction, including at saturated signed baselines. The resulting third-cumulant slice estimate and symmetric dyadic sum give the claimed absolute double summability, uniform tail, signed covariance Lipschitz bound, and \(C^3\) pressure passage. No unresolved correction remains.

The earlier [interior-only review](signed-third-spatial-route-review.md) concerned a superseded version. Its margin restriction is removed by the positive outward comparison audited here. The canonical note and revised source use different valid, explicit constants for the same conclusion; they need not be numerically identical.

## Positive finite-volume comparison

All uses of enhanced reference couplings begin on a finite free graph. The initial endpoint estimate \(G_0\le Bh\) follows from the accepted homogeneous critical comparison, including coincident endpoints. The identity

\[
h(i-l)h(j-l)
\le h(i-j)\,[h(i-l)+h(j-l)]
\]

is exactly the triangle inequality after clearing denominators. Cauchy–Schwarz gives the convolution factor \(2q\) for a unit \(\ell^2\) direction.

The derivative of a positive spin two-point function is a sum of energy covariances. The two terms of the coefficient-one bound give the factor \(4qM(s)^2\) in canonical (10). Taking the maximum after integrating the finitely many endpoint entries proves the displayed scalar integral inequality. Equivalently, the upper Dini derivative of their finite maximum has the same bound. Riccati comparison therefore proves (11) up to and including \(\rho=1/(8qB)\).

There is no operator-order step. The argument only needs the initial critical infrared estimate; it does not presume an infrared theorem for an enhanced infinite reference.

For every real \(|x|\le\rho\), the signed field \(\kappa+xv\) is dominated in absolute value by the finite positive reference \(\beta+|x||v|\). The already established comparison applies at arbitrary finite reference strength, so it remains valid when a perturbed row coupling exits the critical interval. Consequently the real spatial covariance estimate has coefficient \(8B^2\). The additional bound by one in canonical (12) follows from Cauchy–Schwarz for two \(\{-1,1\}\) energies. Convolution against \(h^2\) gives the score variance bound \(A_*=8B^2q^2\).

## Complex normalization

At \(z=x+iy\), factor the partition ratio through the real tilted law at \(x\), and center the finite score in that law. Its centered characteristic function has real part at least

\[
1-\frac{y^2}{2}\operatorname{Var}_{\kappa+xv}(S_v).
\]

The exact identity \(A_*\rho^2=1/8\) therefore gives the denominator lower bound \(15/16\) on the whole disk \(|z|\le\rho\). This proves zero-freedom of the normalized finite Gibbs quotient, uniformly in the direction's support and baseline signs.

A spin product has complex normalized expectation of modulus at most \(16/15\), and hence at most two. The covariance is thus bounded by six. The denominator is retained throughout; no absolute comparison of unnormalized partition numerators is substituted for it.

The revised source may also express a fixed finite-support tilt directly under the canonical baseline law. This is legitimate by passage of bounded local tilt factors through the free-volume limit. It assumes no infinite strengthened-row state.

## Differentiation constant

In the canonical proof, put \(a=\min\{1,8B^2h(i-j)^2\}\) and \(\eta=\rho a^{1/5}/8\). The four-point stencil has absolute coefficient sum \(18/(12\eta)\), so its real-value contribution is at most \(12a^{4/5}/\rho\).

Cauchy circles of radius \(\rho/2\), centered at its real sample interval, lie within the zero-free disk. Thus

\[
\sup|f^{(5)}|\le6\cdot5!\,(2/\rho)^5.
\]

Taylor expansion through degree four leaves an error bounded by \(\eta^4\sup|f^{(5)}|/18\). The absolute fifth-order sample weights sum to \(80\eta^5\), giving exactly \(5a^{4/5}/(16\rho)\). Their total is below \(13a^{4/5}/\rho\), proving canonical (15) with the displayed \(L\).

The source instead chooses \(\delta=\rho h(i-j)^{2/5}/4\). Its two contributions are \(48B^2h(i-j)^{8/5}/\rho\) and \(5h(i-j)^{8/5}/\rho\), so its constant \(L_*=(48B^2+5)/\rho\) is also valid.

Finite normalized differentiation gives exactly the contraction of the third cumulant with \(v\). Supremizing over real unit \(\ell^2\) directions proves the slice norm bound. Repeated indices and directions supported on the probe bonds require no separate assumption.

## Dyadic sum and local limit

In the annulus
\(R<\max\{|j-i|,|k-i|\}\le2R\),
cumulant symmetry permits a factor-two bound with \(j\) the distant index. There are \(2R\) possible distant \(j\)'s and at most \(4R+1\le5R\) remaining \(k\)'s. The slice norm therefore gives

\[
2(2R)\sqrt{5R}\,L(1+R)^{-8/5}
\le4\sqrt5\,L R^{-1/10}.
\]

Starting dyadic annuli at the stated integer \(R\) proves the tail constant \(4\sqrt5\,L/(1-2^{-1/10})\) without an additional rounding factor. The nine central entries are bounded by \(9L\), as used canonically. The source's sharper central estimate \(3\sqrt3L_*\) follows by three applications of Cauchy–Schwarz and is equally valid.

For infinite critically dominated backgrounds, each finite collection of cumulants converges by the accepted canonical local convergence. Passing the finite-index inequalities and then exhausting the indices gives both the total bound and the stated tail. No enhanced infinite field or infinite complex Gibbs measure is needed for this passage.

## Covariance and pressure

For a finite admissible row difference, the normalized local derivative is the finite third-cumulant contraction. Its absolute row and column sums are bounded by \(C_{\rm sum}\|d\|_\infty\), so Schur's estimate gives canonical (18). Infinite differences pass by entrywise canonical convergence followed by finite sums and exhaustion. This establishes an actual absolute row-sum estimate and does not infer operator-norm convergence merely from local convergence.

The pressure conventions agree with [the existing definition](../work/softened-pressure-regularity.md): the varied coupling is \(\beta(2t-1)\), so its derivative is \(+2\beta\). The third-cumulant double sum \(\Theta(t)\) is continuous by local continuity and the uniform double tail. Finite-row interpolation followed by exhaustion gives

\[
\chi(t)-\chi(s)=2\beta\int_s^t\Theta(u)\,du.
\]

Together with the established \(p''=4\beta^2\chi\), this yields \(p'''=8\beta^3\Theta\), with continuous one-sided endpoint derivatives and the claimed uniform bound. This step does not introduce an infinite-source exponential density.

The finite-width conclusion uses the same uniform row bounds after taking the free longitudinal limit. Joint parameter-and-width local convergence identifies each fixed third-cumulant sum, and the common double tail makes their convergence uniform. For finite segments, differentiating the bounded normalized tilt gives exactly the triple sum in canonical (23), including its factor \(8\beta^3/N\). Truncating relative offsets uses the uniform tail; anchors near the segment boundary have a vanishing fraction and a uniform total bound. At interior anchors, uniqueness and parameter compactness give the required shifted local convergence. These facts prove the two \(C^3\) convergence statements using the already established lower-derivative convergence.

The second-order \(O(|u|^3)\) remainder follows from bounded \(p'''\). Its continuity on the compact admissible interval gives the uniform third-order Peano remainder, with one-sided endpoint increments understood.

## Scope

The argument proves a signed row summability theorem and the actual third softened-pressure derivative. It does not prove the pointwise signed Gaussian triangle inequality, an unrestricted three-dimensional insertion sum, a fourth pressure derivative, or infinite-line analyticity. The restrictions concerning fidelity, displacement normalization, and the bulk scaling problem remain intact. No numerical scan or certificate is needed for this analytic proof.

## Score moment addendum

The subsequently appended canonical equations (13a)–(13c) and their limit paragraph received a further actual-file audit. They pass with the displayed constants and centering.

For a finite \(d\ne0\), write \(R_d=\|d\|_2\) and \(v=d/R_d\). The tilted second derivative of the centered log moment is the variance of \(R_dS_v\), so canonical (13) gives

\[
\psi''(\lambda)\le A_*R_d^2
\qquad\text{when }|\lambda|R_d\le\rho.
\]

Integrating from \(\psi(0)=\psi'(0)=0\), for either sign of \(\lambda\), proves (13a). Since \(A_*\rho^2=1/8\), the two endpoint exponential moments give

\[
\mathbb E e^{\rho|X_d|/R_d}\le2e^{1/16}.
\]

Applying \(u^p\le p!e^u\) proves (13b) for every positive integer \(p\). The zero vector is handled separately, as stated, without interpreting a zero-over-zero exponent.

All differences of truncated scores are centered in the same baseline law. Applying (13b) to their coefficient differences therefore proves Cauchy convergence in each \(L^p\) for every \(d\in\ell^2\). The limits agree with the original \(L^2\) score by convergence in probability. Norm convergence passes the moment bounds, while an almost-sure subsequence and Fatou pass the exponential bounds. This step requires no infinite outward-tilted Gibbs state.

For \(H=2\beta\sum_{i\in I}E_i\), the centered score has coefficient norm \(R_d=2\beta\sqrt n\). Taking \(p=4\) gives exactly

\[
\mathbb E|H-\mathbb EH|^4
\le 2e^{1/16}\,4!\left(\frac{2\beta\sqrt n}{\rho}\right)^4
=48e^{1/16}\left(\frac{2\beta}{\rho}\right)^4n^2.
\]

The canonical statement correctly centers \(H\). An uncentered fourth moment would not satisfy this conclusion in general. The bound is uniform in finite boxes, strips, and inhomogeneous signed backgrounds before any transverse limit.

For the existing Gaussian likelihood sequences, bounded coefficient \(\ell^2\) norms give uniform bounds of every higher score moment, and indeed one common absolute-exponential moment. Thus each fixed polynomial moment is uniformly integrable, and Gaussian weak convergence upgrades to convergence of every polynomial moment of the score. Convergent deterministic normalizers give the same conclusion for baseline log likelihoods.

For the alternative laws, the proof correctly applies the score bound anew with that admissible alternative as baseline. The original centered score differs from its alternative-centered version by \(\langle d,m(k+d)-m(k)\rangle\), bounded uniformly by the existing \(\ell^2\) mean-response estimate. This supplies polynomial uniform integrability under the alternative law independently of likelihood weighting; the already proved alternative weak limit then gives its moment convergence. Neither this argument nor (13b) asserts convergence of arbitrary positive powers of the likelihood ratio itself.
