# Review of the fused replica response

Review date: 2026-10-08. This review reconstructs equations (1)–(18) of the [source derivation](fused-vector-response.md) and the [canonical theorem](../work/fused-vector-response.md) from the accepted actual-vector covariance and positive spectral representation, and from the precise spectral compactness and rescaling interface in [vector-noncontact-response.md](vector-noncontact-response.md). It checks the new two-replica construction, both local subtractions, all numerical tail constants, the continuum passage, and the full-limit criterion. The complete current source and canonical files were both read after the reported wording fixes; their mathematical statements and proofs agree, with destination-relative links adjusted in the canonical copy. A separate targeted calculation independently checked the reflection, full-limit, one-test zero-limit, and Fourier conclusions. No old simulation or source audit was repeated.

**Verdict: both the source derivation and canonical theorem pass.** The two wording clarifications reported during review are incorporated in both inspected files: reflection positivity is stated explicitly as \(\mathcal R_k(\vartheta f,f)\ge0\), with its convolution-measure formula, and the nontrivial proof after (17) is labeled as the implication from a vanishing form to a vanishing native tail. No correction to a formula or bound was required, and no mathematical issue remains open within the theorem's stated scope.

## Exact local identity and replica

The plaquette spin products obey \(E_RE_L=E_BE_T\) pointwise, so

\[
b^2(E_R+E_L)^2+b^2(E_B-E_T)^2=4b^2=v^2.
\]

The two energy products are either both \(+1\) or both \(-1\); precisely one component is nonzero, with magnitude \(v\). This proves the four-axis support. The accepted compensated square symmetry gives the uniform one-site law and \(C(0)=v^2/2\).

For centered \(A,B\),

\[
\operatorname{cum}(A,A,B,B)
=\operatorname{Cov}(A^2,B^2)-2(\mathbb E AB)^2.
\]

Summing the first term over the two component indices gives \(\operatorname{Cov}(|V(i)|^2,|V(j)|^2)=0\). The diagonal cross-covariance matrix gives \(2\sum_{\alpha,\beta}(\delta_{\alpha\beta}C)^2=4C^2\), proving (3), including coincident slices. No independence between components or Gaussian assumption is used.

For two independent copies, expansion of \(W(0)W(n)\) gives

\[
\Gamma(n)=\sum_{\alpha,\beta}
\mathbb E[V_\alpha^{(1)}(0)V_\beta^{(1)}(n)]
\mathbb E[V_\alpha^{(2)}(0)V_\beta^{(2)}(n)]
=2C(n)^2.
\]

Thus \(\Gamma(0)=v^4/2\), the inverse-fourth bound has coefficient \(2A^2\), and the positive measure in (5) has exactly the factor two stated there. This is an actual local observable in the product Gibbs state on the two disjoint replicas.

For \(n=\lfloor\varepsilon^{-1}\rfloor\), the lower bound on \((1-\varepsilon)^n\) and (4) give \(\rho_W([1-\varepsilon,1])=O(\varepsilon^4)\). Layer cake therefore proves every inverse-gap moment of order strictly less than four. Equivalently, the integrated binomial-series terms are \(O(n^{\alpha-5})\). The endpoint four is correctly excluded from this conclusion. The exact identity \(\sum_{n\ge1}n^2\lambda^n=\lambda(1+\lambda)/(1-\lambda)^3\) verifies the spectral formula for \(M_2\). Finiteness of this replica moment supplies no lower comparison to the native spectral measure near one.

## Discrete subtraction and coefficient

Stationarity and summability of \(\Gamma\) give the contact identity (8) with one sum over positive separations and no missing factor of two. The sign of the next counterterm is also correct:

\[
\operatorname{Var}Y_a-\chi_W\|f_a\|_2^2
+M_2\|\Delta_1f_a\|_2^2
=\sum_{n\ge1}\Gamma(n)
\bigl[n^2\|\Delta_1f_a\|_2^2-\|\Delta_nf_a\|_2^2\bigr].
\]

The outer factor \(a^{-2}\) is precisely the variance factor for \(a^{-1}Y_a\). The two counterterms are exact sampled forms at finite mesh, so the proof does not multiply an unquantified discretization error by this diverging factor.

For the unitary shift and \(g=\Delta_1f_a\), expansion of the squares proves (10). The exact double sum is

\[
\sum_{j,l=0}^{n-1}(j-l)^2=\frac{n^2(n^2-1)}6.
\]

The factor one-half in (10) therefore gives \(n^2(n^2-1)/12\), as stated. The cellwise fundamental-theorem estimates yield

\[
\|\Delta_1f_a\|_2^2\le a\|f'\|_2^2,
\qquad
\|\Delta_1^2f_a\|_2^2
\le a\|f'(\cdot+a)-f'\|_2^2
\le a^3\|f''\|_2^2.
\]

For the small-separation bound in (12), every summand is at most \((A^2a/6)\|f''\|_2^2\), and there are at most \(\delta/a\) terms. This gives exactly \(A^2\delta/6\). For the large-separation bound, use the upper bracket \(n^2a\|f'\|_2^2\) and

\[
\sum_{n>M/a}n^{-2}\le\frac{1}{\lfloor M/a\rfloor}\le\frac{2a}{M}
\]

under the stated \(a\le1/2\), \(M\ge1\). This gives exactly \(4A^2\|f'\|_2^2/M\). Taking \(\delta=M=1\) also proves the asserted global uniform bound. Positivity is exact and follows before any asymptotic expansion.

## Riemann passage

At the lattice samples, \(a^{-4}\Gamma(n)=2k_a(an)^2\) exactly. The scaled bracket is also correctly chosen: writing \(r=an\),

\[
a n^2\|\Delta_1f_a\|_2^2
=r^2a^{-1}\|\Delta_1f_a\|_2^2.
\]

Here \(a^{-1}\|\Delta_1f_a\|_2^2\) is the squared \(L^2\) norm of the cell-average projection of \(f'\). Orthogonality and the cellwise Poincaré estimate bound its error by \(a^2\|f''\|_2^2\). For the translated square difference, the sampling error is at most

\[
2a\|f(\cdot+r)-f\|_2
\|f'(\cdot+r)-f'\|_2
\le8a\|f\|_2\|f'\|_2.
\]

These estimates are uniform over compact positive \(r\)-intervals and prove (14). The normalization in the Riemann sum is exactly

\[
a^{-2}\Gamma(n)\,[\text{discrete bracket}]
=a\,2k_a(an)^2R_a(an).
\]

The native common spectral subsequence therefore gives convergence on every compact positive interval. The two bounds in (12) control the omitted ends uniformly, giving (15) for every Schwartz test along that same subsequence, without a test-dependent extraction.

The continuum bracket

\[
B_f(r)=r^2\|f'\|_2^2-\|f(\cdot+r)-f\|_2^2
\]

is nonnegative. The continuous counterpart of (10) gives

\[
B_f(r)=\frac12\int_0^r\!\int_0^r
\|f'(\cdot+s)-f'(\cdot+t)\|_2^2\,ds\,dt
\le\frac{r^4}{12}\|f''\|_2^2.
\]

Together with \(B_f(r)\le r^2\|f'\|_2^2\), this proves the stated direct integrability, continuity, nonnegativity, and translation invariance of the limit form.

## Separated covariance and reflection

If the two compact supports have positive distance, the sampled contact product vanishes, and for all sufficiently small meshes the two first-difference supports remain disjoint as well. Thus the polarized finite part equals the actual scaled covariance exactly at those meshes. In the limiting polarized bracket the derivative product vanishes, while the two translated cross terms cover the two orientations \(x<y\) and \(x>y\). The resulting kernel is exactly \(2k(|x-y|)^2\), proving (16) without an extra factor of two.

For a real test \(f\) compactly supported inside the positive half-line and \(\theta f(x)=f(-x)\), the reflection-positive statement is

\[
\mathcal R_k(\theta f,f)
=2\int\left|\int_0^\infty f(x)e^{-Ex}\,dx\right|^2
\,d(\nu_*\! *\nu_*)(E)\ge0.
\]

The convolution measure is locally finite because \(\nu_*\) is positive and locally finite on \([0,\infty)\); its Laplace transform is \(k(r)^2\), finite for every \(r>0\). Positive distance from the reflection plane justifies the ordinary separated integral. This proves reflected self-pairing positivity and the corresponding positive semidefinite finite matrix of reflected pairings. It does not say that an arbitrary individual mixed reflected pairing is nonnegative, and it makes no higher-Schwinger-function assertion.

## Full limit and zero criterion

If \(n^2C(n)\to\kappa\), the accepted native interpolation result gives \(k_a(r)\to\kappa/r^2\), and the preceding Riemann and tail bounds give the full finite-part limit.

Conversely, convergence of the quadratic form for every real Schwartz test gives convergence of every polarized form. Applying (16) to separated smooth approximate point masses identifies \(2k(r)^2\) at every positive distance for every native kernel cluster point. Native cluster kernels are nonnegative, so equality of their squares identifies the kernels themselves. Native compactness gives full local kernel convergence, and the exact identity \(k_{sa}(r)=s^{-2}k_a(r/s)\) forces its homogeneous form \(\kappa/r^2\). Taking \(a=1/n\), \(r=1\) gives \(n^2C(n)\to\kappa\). The proof uses convergence for every test only where that quantifier is stated.

For the one-test zero criterion, \(B_f(r)>0\) for every \(r>0\) if \(f\ne0\). Indeed its Fourier multiplier is \(r^2\xi^2-2(1-\cos(r\xi))\), strictly positive for \(\xi\ne0\); a nonzero \(L^2\) Fourier transform cannot be supported only at zero. Every nonzero positive Laplace kernel is strictly positive on the positive half-line. Thus every nonzero native kernel cluster point gives \(\mathcal R_k(f)>0\). Vanishing of the full one-test sequence forces all cluster kernels to be zero. Compactness then yields \(k_a(1)\to0\), and integer samples give the native tail condition. The other direction follows from the full-limit implication with \(\kappa=0\). This proves (17) with its exact quantifiers.

## Homogeneous coefficient and scope

With the stated Fourier convention, insertion of \(k(r)=\kappa/r^2\) and the change of variables \(u=r|\xi|\) give the multiplier

\[
2\kappa^2|\xi|^3
\int_0^\infty\frac{u^2-2+2\cos u}{u^4}\,du.
\]

The boundary terms vanish in both integrations by parts, and the integral is \(\frac13\int_0^\infty(1-\cos u)u^{-2}\,du=\pi/6\). Hence the coefficient in (18) is precisely \(\pi\kappa^2/3\). If \(\kappa>0\), then \(\Gamma(n)\sim2\kappa^2n^{-4}\), and the positive power series for \((1-\lambda)^{-4}\) has terms comparable to \(n^3\Gamma(n)\); their harmonic divergence proves the final endpoint claim.

The proof concerns the covariance of an actual observable on two independent copies and an explicitly renormalized quadratic form. It claims neither convergence of the raw displacement-normalized field nor that subtracting covariance counterterms subtracts random variables. Finiteness of the replica's inverse-gap moments does not resolve the native endpoint. The repeated microscopic cumulant legs also do not establish the original separately smeared bulk four-point target. These scope distinctions are correctly retained.
