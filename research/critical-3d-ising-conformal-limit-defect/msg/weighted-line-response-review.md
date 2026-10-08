# Weighted line-response review

Research date: 2026-10-08. Independent actual-file audit of [the weighted canonical theorem](../work/weighted-line-response.md), equations (1)–(24), including (14a), and [the companion analytic derivation](weighted-row-analytic-response.md), equations (1)–(21). The previously audited finite signed energy comparison, signed third-response argument, canonical local convergence, and admissible infinite-density theorem are accepted inputs and are not reaudited here.

## Verdict

Pass. The weighted matrix comparison, norm constants, concentration estimate, infinite-score construction, inherited third-response bound, quantitative Laplace expansion, likelihood and Rényi consequences, and moderate-deviation principle are justified. The audit found one zero-case correction: a concentration event with \(\ge\) at zero threshold is not valid for the zero score. The canonical event is now strict \(>\), and that correction was verified in the actual file. No unresolved correction remains.

An additional independent probability audit checked the infinite exponential moments, complex Laplace convergence, likelihood powers, Rényi limit across order one, and moderate-deviation argument. It found no further issue. No numerical scan, test, or old-proof rerun was used.

## Weighted operator check

The weighted critical kernel has nonnegative entries and positive semidefinite finite compressions. Its Hilbert–Schmidt bound in (3) makes it a bounded positive operator on the doubled endpoint space. The factor four correctly counts the endpoint choices. Young's inequality applies to \(|d|\in\ell^2\) and \(h^2\in\ell^1\), so no \(\ell^1\) assumption on \(d\) is required.

For the near part of the kernel, each endpoint row sum is at most
\(2B\varepsilon[1+2\log(L+1)]\).
The far part has squared Hilbert–Schmidt norm at most
\(8B^2R^2/(L+1)\).
These give exactly (4). Taking \(L=\lceil(R/\varepsilon)^2\rceil\) proves the stated constant twelve in (5). The companion source's constant five for \(a(d)\), and the canonical constant six, are both valid: with \(z=R/\varepsilon\ge1\), the direct split is bounded by

\[
\varepsilon\,[1+2\log3+\sqrt2+4\log z]
\le5\varepsilon(1+\log z).
\]

For (14a), discard zero-weight rows and choose Schur weights \(w_{i\alpha}=\sqrt{a_i}\). Then

\[
\sum_{j,\gamma}P(d)_{i\alpha,j\gamma}w_{j\gamma}
\le2B\sqrt{a_i}\sum_j a_jh(i-j)
\le2B\,a(d)\,w_{i\alpha}.
\]

Symmetry gives the corresponding column inequality. Finite compression followed by exhaustion proves \(r(d)\le2Ba(d)\), without requiring these Schur weights to lie in \(\ell^2\).

## Matrix comparison and normalization

Differentiating each positive spin two-point function and applying the two terms of the covariance envelope gives precisely \(0\le P_s'\le P_sSP_s\) entrywise. The permutation \(S\) is an orthogonal involution; it is not positive semidefinite, and the proof correctly makes no Loewner-order claim.

For \(sr_0<1\), the series \(P_0\sum_{n\ge0}s^n(SP_0)^n\) has nonnegative entries, differentiates to \(Q_sSQ_s\), and starts at \(P_0\). The displayed difference identity gives the cooperative comparison: the positive part of \(P_s-Q_s\) is bounded by an integral linear expression in that same positive part, with bounded nonnegative coefficients on compact parameter intervals. Finite-dimensional Grönwall therefore gives zero positive part.

Entrywise domination gives the Hilbert–Schmidt comparison. The Neumann series gives
\(\|Q_s\|_{\rm HS}\le H_0/(1-sr_0)\),
since \(\|SP_0\|_{\rm op}=r_0\). The initial finite norm bounds by the critical kernel are also valid. For the operator norm, taking absolute values of a test vector in the Rayleigh quotient supplies the needed nonnegative-vector comparison; entrywise domination is not being mistaken for semidefinite domination.

The trace identity in (9) is exact:

\[
\frac12\operatorname{Tr}(P_sSP_sS)
=\sum_{i,j}a_i a_j
\bigl[G_s(x_i^0,x_j^0)G_s(x_i^1,x_j^1)
+G_s(x_i^0,x_j^1)G_s(x_i^1,x_j^0)\bigr].
\]

The four endpoint choices in the trace give two copies of each displayed product. Hilbert–Schmidt Cauchy–Schwarz bounds the trace by \(\|P_s\|_{\rm HS}^2\). This verifies the factor \(1/2\), including repeated bonds.

## Concentration and infinite score

Integrating the variance bound twice from a centered log moment gives exactly

\[
\frac{H^2}{2r^2}\bigl[-\log(1-|\lambda|r)-|\lambda|r\bigr].
\]

Its power series gives the second bound in (10), with sub-gamma parameters \(V=H^2/2\) and \(c=r\). The stated Chernoff substitution produces threshold \(\sqrt{2Vt}+ct=H\sqrt t+rt\). The corrected strict event handles \(d=0\); nonzero \(d\) has positive \(H\) and \(r\).

For infinite square-summable directions, the truncated kernels are compressions of the full kernel. Their common variance and Laplace bounds therefore pass by an almost-sure subsequence and Fatou to the existing \(L^2\) score. Chernoff then applies to that actual limiting random variable.

The all-real exponential integrability claim is stronger than the uniform interval but follows from the stated head–tail argument. A finite centered head is bounded by twice its coefficient \(\ell^1\) norm. The tail has arbitrarily small \(\ell^2\) norm and hence arbitrarily small \(r\), so (10) applies to both signs of any fixed exponential parameter. No independence between head and tail is required. Dominated differentiation on compact complex sets then gives an entire score moment generating function. This does not assert zero-freedom of that entire function.

## Inherited analytic response

The companion inheritance statement is valid. The earlier finite signed-row proof uses criticality only to obtain an initial positive row propagator bound. Starting instead from any positive finite reference satisfying \(G_J\le bh\), and dominating the signed field by that reference, reproduces the outward comparison, complex normalization, slice estimate, and dyadic sum with \(B\) replaced by \(b\). There is no additional requirement that those auxiliary couplings be critically dominated.

The weighted scalar convolution bound gives
\(M'\le4a(d)M^2\).
Thus the entire real tilted interval in (17) is dominated by a positive reference with row bound \(2Bh\), and its third-cumulant double sum is bounded by \(C_{\rm sum}(2B)\).

Bounding one coefficient of the triple contraction by \(\varepsilon\), then using the arithmetic-mean inequality on the remaining two and cumulant symmetry, gives exactly

\[
|\psi_d'''(\lambda)|
\le C_{\rm sum}(2B)\,\varepsilon R^2.
\]

The integrated constants \(1/6\), \(1/2\), and \(1\) in (17) and (24) follow from this bound and the centered initial conditions.

The infinite-score passage is justified also at the closed interval endpoints. Canonical (14a) makes \(|\lambda|r(d)\le1/4\) throughout (17), so (10) at \(2\lambda\) supplies uniform integrability for the truncated exponential moments. Polynomial factors are controlled by a nearby exponential margin, permitting passage of the differentiated moments. Independently, the source's enlarged \(4B\) comparison provides the same endpoint margin while retaining the desired \(2B\) constants in the limiting inequalities.

## Gaussian and likelihood consequence

For diffuse bounded-square-mass arrays, both \(a(d_N)\) and \(r(d_N)\) tend to zero. Every fixed real parameter interval therefore eventually lies in the quantitative quadratic regime, and (17) gives the Gaussian Laplace limit. Uniform exponential bounds at larger positive and negative parameters yield weak Gaussian convergence and uniform integrability of every fixed exponentially weighted polynomial.

Each score moment generating function is entire by the fixed-score result. The common exponential bounds give local boundedness and equicontinuity on every compact complex set; weak convergence and uniform integrability identify their pointwise limits. This proves the asserted locally uniform complex convergence and convergence of its derivatives.

When the alternative is admissible, the established normalized density identity identifies the actual likelihood. Every real power is integrable because the centered score has all real exponential moments. Under the baseline law,

\[
\log\mathbb E L_d^u=\psi_d(u)-u\psi_d(1);
\]

under the alternative, change of measure replaces \(u\) by \(u+1\). These identities give (20), including negative powers and the stated compact-parameter error bounds.

For reverse Rényi divergence the correct baseline exponent is \(1-\alpha\), as used in (21). The two limits are both \(\alpha v/2\). Locally uniform convergence of the exponential moments and their first derivatives gives locally uniform convergence of the logarithmic moments on real compact sets. Their exact zeros at exponents one and zero remove the two quotient singularities at \(\alpha=1\), respectively. This justifies convergence across order one and the two chi-squared limits.

## Moderate-deviation check

The hypothesis \(b_Na(d_N)\to0\) implies \(b_N\varepsilon_N\to0\). For every fixed real \(t\), the quantitative log-moment remainder at \(tb_N\), divided by \(b_N^2\), is \(O(b_N\varepsilon_NR_N^2)\). Thus its limit is \(vt^2/2\). Chernoff bounds give exponential tightness, and compact coverings give the closed-set upper bound.

At a chosen \(x\), set \(t=x/v\) and use the normalized score tilt at \(tb_N\). The first derivative remainder, after division by \(b_N\), is again \(O(b_N\varepsilon_NR_N^2)\), so the tilted mean of \(X_{d_N}/b_N\) tends to \(x\). Its variance is \(\psi_{d_N}''(tb_N)/b_N^2\), which tends to zero. The tilt therefore assigns probability tending to one to every fixed interval about \(x\).

On such an interval, changing back to the original law gives the lower factor

\[
\exp\!\left[-tb_N^2x-|t|\delta b_N^2+\psi_{d_N}(tb_N)\right].
\]

Its limiting normalized logarithm is \(-x^2/(2v)-|t|\delta\). Shrinking the interval proves the open-set lower bound with rate \(x^2/(2v)\). The condition \(v>0\) is retained, and the normalized-block example has the stated sufficient range \(b_N=o(\sqrt N/\log N)\).

This argument uses a probability reweighting of the score, not existence of a canonical infinite Gibbs state at the outward coupling field. The full-lattice likelihood claims likewise remain distinct from projected-slab, Perron-overlap, and bulk-field claims.
