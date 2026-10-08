# Signed spatial third-response handoff

Research date: 2026-10-08. Baseline: b444987. The requested row-summability alternative is now proved, including arbitrary frustrated backgrounds and saturated couplings. The general signed Gaussian triangle inequality remains open. The canonical result is [signed-spatial-third-response.md](../work/signed-spatial-third-response.md).

## Main result

For disjoint transverse row energies \(E_i\) in any canonical cubic field \(|\kappa_e|\le\beta_c\), set
\(T_\kappa(i,j,k)=\operatorname{cum}_\kappa(E_i,E_j,E_k)\).
Uniformly in that field and in finite free approximations,

\[
\left(\sum_k|T_\kappa(i,j,k)|^2\right)^{1/2}
\le C(1+|i-j|)^{-8/5},
\]

\[
\sum_{\max\{|j-i|,|k-i|\}>R}|T_\kappa(i,j,k)|
\le CR^{-1/10},
\qquad
\sup_i\sum_{j,k}|T_\kappa(i,j,k)|\le C.
\]

These are actual signed third-cumulant estimates. They give spatial decay in the extra insertion positions sufficient for both row sums, without proving the stronger pointwise Gaussian cycle envelope.

Consequently, for any two admissible row profiles with unchanged off-row couplings,

\[
\|\mathsf C(\kappa')-\mathsf C(\kappa)\|_{\ell^2\to\ell^2}
\le C\|\kappa'-\kappa\|_\infty.
\]

This improves the earlier logarithmic Lipschitz modulus to a Lipschitz modulus, without a positive-background or interior-coupling restriction. The existing centered density and information formulas accordingly have quadratic approximation errors \(O(\|d\|_2^2\|d\|_\infty)\).

The same finite outward comparison also gives a two-sided exponential bound for every centered real row score \(X_d\), uniformly when \(|\lambda|\|d\|_2\le\rho\). Consequently

\[
\|X_d\|_p
\le[2e^{1/16}p!]^{1/p}\frac{\|d\|_2}{\rho},
\]

including infinite square-summable weights by \(L^p\) completion. In any actual inhomogeneous finite box or strip, a block \(H=2\beta_c\sum_{i=1}^nE_i\) therefore has centered fourth moment at most \(48e^{1/16}(2\beta_c/\rho)^4n^2\), uniformly in transverse width. This supplies the slab's moment input before taking the width limit. It also upgrades the preceding Gaussian score and log-likelihood limits to every polynomial moment; no such assertion is made for arbitrary powers of the likelihood ratio.

For the actual homogeneous softened seam,

\[
p\in C^3([0,1]),
\qquad
p'''(t)=8\beta_c^3
\sum_{j,k}\operatorname{cum}_{\mu_t}(X_0,X_j,X_k).
\]

The series is absolutely and uniformly convergent, with a uniform spatial tail. Endpoint derivatives are one-sided. Both the finite-width transfer pressures and actual finite-segment pressures converge in \(C^3\). The proof retains the actual inhomogeneous finite-segment law until its interior Cesàro limit.

## New mechanism

The key step permits a small outward perturbation of a **finite positive reference**, measured in the \(\ell^2\) norm of its row increments. For \(h(n)=(1+|n|)^{-1}\), the elementary inequality

\[
h(i-l)h(j-l)
\le h(i-j)[h(i-l)+h(j-l)]
\]

makes the propagator's differentiated crossing-product sum close on the same kernel. The finite maximum \(M(s)=\max G_s/h\) satisfies
\(M(s)\le B+4\|h\|_2\int_0^sM(u)^2du\).
Thus a uniform positive row propagator bound survives a small \(\ell^2\) increase of the couplings.

The finite signed energy comparison then supplies both a spatial covariance bound and a uniform variance bound along every small real \(\ell^2\) direction, even when that direction leaves the original critical coupling interval. A centered characteristic-function estimate keeps the complex partition function nonzero on a fixed disk. The complex covariance is uniformly bounded there, while its real-axis values retain inverse-square spatial decay.

A fourth-order centered differentiation formula and Cauchy's fifth-derivative estimate turn those two bounds into the exponent \(8/5\) in the \(\ell^2\) third-cumulant slice. Symmetry and Cauchy–Schwarz on a dyadic two-index annulus give the summable exponent \(1/10\). This avoids both the false signed derivative-comparison shortcut and a blanket replica coordinate-monomial positivity assumption.

All outward and complex auxiliary states stay in finite volume. Only cumulants at the original critically dominated background are passed to infinite volume. No enhanced infinite-line Gibbs state, uniqueness theorem outside the original class, or infinite complex partition function is introduced.

## Signed cycle investigation

The direct arbitrary-graph Gaussian triangle question received several exact reductions. None of them is needed for the main row theorem.

* Any two overlapping energy probes satisfy the coefficient-one triangle bound. Explicitly, for \(A=\sigma_a\sigma_b\), \(B=\sigma_a\sigma_c\), \(C=\sigma_d\sigma_e\), and \(g_{uv}=\langle\sigma_u\sigma_v\rangle_\kappa\),

    \[
    \operatorname{cum}_\kappa(A,B,C)
    =
    \operatorname{Cov}_\kappa(\sigma_b\sigma_c,C)
    -g_{ab}\operatorname{Cov}_\kappa(B,C)
    -g_{ac}\operatorname{Cov}_\kappa(A,C).
    \]

    Let \(H_J(uv,de)=G_J(u,d)G_J(v,e)+G_J(u,e)G_J(v,d)\). Signed energy and raw spin domination bound the absolute value by
    \(H_J(bc,de)+G_J(a,b)H_J(ac,de)+G_J(a,c)H_J(ab,de)\).
    The full eight-cycle sum is exactly this expression plus
    \(2G_J(b,c)G_J(a,d)G_J(a,e)\ge0\).
    Thus a counterexample requires six distinct endpoint vertices.
* The normalized [parallel-path calculation](signed-two-hub-three-energy.md) proves the triangle bound for every allocation of three actual edge probes on a graph made of internally disjoint paths between two hubs, with arbitrary finite signed couplings. It covers all three probes on distinct paths, two on one path, and all three on one path.
* The [cube-family calculation](cube-rung-three-energy.md) proves the bound for two identical positive square layers joined by three positive rungs and one negative rung, with arbitrary common intralayer and rung magnitudes. All three distinct-rung probe classes reduce to one polynomial with 79 nonnegative transformed coefficients. The retained exact checker and its final execution provenance are linked in that note. A single prescribed point \(t=h=1/5\) independently calibrates the formulas; no parameter or graph scan was used.

These results exclude concrete multicyclic candidates. They do not settle a cube with arbitrary inhomogeneous signs and magnitudes or the general signed triangle inequality.

## Review and scope

The positive auxiliary estimate and complex interpolation were independently reconstructed by the response reviewer and the research lead before the final file was written. The [canonical core review](signed-spatial-third-response-review.md) checks the final finite-volume argument, constants, duality, dyadic tail, and infinite-state passage. The separate [pressure review](signed-row-pressure-review.md) checks the Lipschitz profile passage and both \(C^3\) pressure limits. The [analytic source note](signed-third-spatial-route.md) records an independently written version with different harmless constants; its older interior-only review is explicitly marked historical and superseded. The [cube review](cube-rung-three-energy-review.md) checks the family formulas, probe classes, whole-domain coefficient certificate, and retained execution provenance without rerunning the computation.

The main theorem does not assert a fourth pressure derivative or analyticity, the general signed pointwise triangle bound, a positive entire-line fidelity, a displacement Ward identity, or a non-Gaussian bulk limit. The primary progress is signed spatial summability and the resulting actual third pressure derivative.

No navigation file or previously established proof was changed, and no commit was made by this branch. The main proof is analytic; the separate specified cube certificate is the only new retained computation.
