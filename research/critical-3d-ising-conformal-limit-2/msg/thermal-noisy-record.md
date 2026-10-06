# Thermal energy and the complete noisy bulk record

Date: 2026-10-06. This note combines the accepted [native energy theorem](native-energy-independence.md) with the [bulk matched-Hessian theorem](bulk-hessian-control.md). On the hypothetical strict-power Gaussian branch, it strengthens independence from the limiting spin field to asymptotic absence of energy information in the entire microscopic bulk Gaussian record at each fixed natural strength. Every conditional polynomial energy moment converges to its unconditional value, and the conditional law of each finite energy vector converges to its marginal law in expected Wasserstein distance. The complete proof, including the bounded-radius signed likelihood conclusion, passes the [fresh independent review](thermal-noisy-record-review.md).

The result does not identify the noisy record with the microscopic grid used in [thermal grid localization](thermal-grid-localization.md). It gives no uniformity as observation strength diverges, no joint total-variation independence of energy and record, and no Gaussian exclusion.

## Statement

Retain the actual infinite-volume free critical Ising state \(P_c\), the hypotheses, and the Gaussian subsequence of [the native energy theorem](native-energy-independence.md#hypothesis-and-statement):
\[
 c(1+|z|)^{-p}\le G_c(z)\le C(1+|z|)^{-p},
 \qquad 1<p<\frac32,\qquad \chi_N=N^{3-p},
 \qquad
 \Phi_N(f)=\frac{\sum_x f(x/N)\sigma_x}{\sqrt{N^3\chi_N}}
 \ \Longrightarrow\ \Phi.
 \tag{1}
\]
Here \(\Phi\) is centered Gaussian. The lower power assumption may be replaced by the positive-source variance lower bounds in the native theorem. The power and Gaussian branch remain hypotheses.

Let \(b_N^1,\ldots,b_N^k\) be a fixed finite family of deterministic bond-profile sequences, and put
\[
 E_N^j=\frac1{\chi_N}\sum_{e=uv}b_{N,e}^j
              [\sigma_u\sigma_v-G_c(u-v)],
 \qquad \mathbf E_N=(E_N^1,\ldots,E_N^k).
 \tag{2}
\]
The energy centering is always the original critical one. Each profile has a common bounded amplitude and either support in a fixed macroscopic box or the bound
\[
 |b_{N,\{x,x+e_\nu\}}^j|
       \le B(1+|x|/N)^{-m},\qquad m>3.
 \tag{3}
\]
The profiles may depend on \(N\), need not be smooth, and may have either sign. At each \(N\), the decaying-profile sums are absolutely convergent.

For one fixed bounded bulk region \(I\), observe the complete finite vector
\[
 Y_{N,x}=a_{N,x}\sigma_x+\xi_x,\qquad x\in I_N\subseteq NI\cap\mathbb Z^3,
 \qquad 0\le a_{N,x}\le A\chi_N^{-1/2},
 \tag{4}
\]
where the \(\xi_x\) are independent standard Gaussians, independent of the spins. The region and \(A<\infty\) are fixed as \(N\to\infty\). In particular \(a_{N,x}=\sqrt{\alpha g(x/N)/\chi_N}\), for bounded nonnegative \(g\) and fixed finite \(\alpha\), is allowed. Every microscopic coordinate in (4) is retained.

For each polynomial \(P:\mathbb R^k\to\mathbb R\) and every finite \(q\ge1\),
\[
 \boxed{\quad
 \left\|E_c[P(\mathbf E_N)\mid Y_N]
                   -E_cP(\mathbf E_N)\right\|_{L^q(P_c^Y)}
       \longrightarrow0.
 \quad}
 \tag{5}
\]
In particular, each critically centered energy score has conditional mean tending to zero in \(L^2\). More generally, for every \(1\le r<\infty\),
\[
 \boxed{\quad
 E_{P_c^Y} W_r^r\!\left(
       \mathcal L_c(\mathbf E_N\mid Y_N),\,
       \mathcal L_c(\mathbf E_N)\right)\longrightarrow0.
 \quad}
 \tag{6}
\]
No convergence or uniqueness of the energy marginal itself is required.

There is also a direct likelihood conclusion. For any nonnegative profile \(b_N\) in this class and every fixed \(t\ge0\), let \(E_N=Z_N(b_N)\), \(Z_N(t)=E_ce^{-tE_N}\), and let \(P_{N,t}\) be the actual free state at couplings
\[
 K_{N,e}=\beta_c-\frac{t b_{N,e}}{\chi_N}.
\]
For all sufficiently large \(N\) these are ferromagnetic. Its output law under the unchanged observation channel satisfies
\[
 \frac{dP_{N,t}^Y}{dP_c^Y}
   =\frac{E_c[e^{-tE_N}\mid Y_N]}{Z_N(t)}
   \longrightarrow1
       \quad\hbox{in every finite }L^q(P_c^Y).
 \tag{7}
\]
The parameters \(t\), \(A\), the number of profiles, and their common bounds are held fixed. The theorem also permits arbitrary deterministic arrays in (4) within that bound; it does not allow \(A=A_N\to\infty\).

For signed profiles there is a bounded-radius counterpart. If \(E_c\exp(\eta\sum_j|E_N^j|)\le C\), then for fixed \(\boldsymbol\lambda\in\mathbb R^k\) and \(1\le q<\infty\) with \(q\|\boldsymbol\lambda\|_\infty<\eta\),
\[
 \frac{E_c[e^{\boldsymbol\lambda\cdot\mathbf E_N}\mid Y_N]}
            {E_c e^{\boldsymbol\lambda\cdot\mathbf E_N}}
       \longrightarrow1\quad\hbox{in }L^q(P_c^Y).
\]
This is the actual output likelihood for \(K_{N,e}=\beta_c+\chi_N^{-1}\sum_j\lambda_jb_{N,e}^j\), eventually ferromagnetic. Thus sufficiently small signed thermal changes also become invisible in output total variation. The radius decreases with \(q\); every finite \(q\) at one arbitrary fixed heating parameter is not asserted.

## Actual cooled covariance

The accepted native energy theorem supplies three inputs for the profile class above:

* A uniform two-sided exponential neighborhood \(E_c\exp(\eta\sum_j|E_N^j|)\le C\).
* For a nonnegative profile, \(E_c e^{-tE_N}\le \exp(Ct^2)\) at every fixed \(t\ge0\), eventually in \(N\).
* Every fixed weakening has the same Gaussian spin-field limit and all fixed smeared spin moments as \(P_c\).

These assertions are about the actual inhomogeneous free states. In particular the last input is not an assumption of Gaussian moments in an arbitrarily tilted state.

Fix one nonnegative profile and one \(t\). Let \(G_{N,t}(x,y)\) be its two-point function. GKS and free exhaustion give
\[
 0\le \Delta_N(x,y):=G_c(x-y)-G_{N,t}(x,y)
       \le G_c(x-y).
 \tag{8}
\]
This comparison is entrywise; the covariance difference is not assumed positive semidefinite.
Choose a nonnegative smooth compact envelope \(f\ge1\) on a neighborhood of \(\overline I\). The common limiting second spin moment gives
\[
 \frac1{N^3\chi_N}
       \sum_{x,y\in I_N}\Delta_N(x,y)
 \le
 E_c\Phi_N(f)^2-E_{N,t}\Phi_N(f)^2
 \longrightarrow0.
 \tag{9}
\]
The right side uses the same field normalization and original observable in both states.

Let \(K_{N,0}\) and \(K_{N,t}\) be the covariances of the signal vectors \((a_{N,x}\sigma_x)_{x\in I_N}\). Their operator norms are bounded uniformly by Schur's test and the critical envelope. More importantly,
\[
 \|K_{N,0}-K_{N,t}\|_{\rm HS}\longrightarrow0.
 \tag{10}
\]
To verify (10), split its squared sum at \(|x-y|\le\varepsilon N\). For fixed \(\varepsilon>0\) and large \(N\), the near contribution is at most
\[
 \frac{C A^4}{\chi_N^2}
       N^3\sum_{|z|\le\varepsilon N}(1+|z|)^{-2p}
 \le C A^4\varepsilon^{3-2p}.
\]
The far contribution, using \(\Delta_N^2\le G_c\Delta_N\), is at most
\[
 \frac{C A^4(\varepsilon N)^{-p}}{\chi_N^2}
       \sum_{x,y\in I_N}\Delta_N(x,y)
   =o_N(1)\,\varepsilon^{-p}.
\]
Take \(N\to\infty\) at fixed \(\varepsilon\), then \(\varepsilon\downarrow0\). This is precisely where the strict range \(2p<3\) is used. No pointwise asymptotic for the cooled covariance is asserted.

## Complete output comparison

The bulk matched-Hessian theorem applies to both actual signal laws in (4). For the cooled array, (8) supplies the same physical covariance envelope, and the native thermal theorem supplies its Gaussian positive-envelope moments at every fixed order. The theorem allows hidden spins outside the observed region.

The amplitude bound in (4) also suffices when the amplitude or observed subset varies with \(N\): extend missing coordinates by zero amplitude in a fixed containing bulk box. Its physical covariance kernel remains bounded by \(C A^2(|u-v|+N^{-1})^{-p}\). Every geometric and score estimate in the bulk-Hessian proof uses this bound, the common operator and cubic-trace budgets, and the Gaussian positive-envelope moments. The moment-deficit contraction is dominated by the same positive envelope. No spatial derivative or modulus of the amplitude enters that proof. Thus its sequence argument applies unchanged to these bounded arrays.

Write \(R_{N,t}=I+K_{N,t}\) and \(Q_{N,t}=N(0,R_{N,t})\). The conclusion is
\[
 \|P_c^Y-Q_{N,0}\|_{\rm TV}\longrightarrow0,
 \qquad
 \|P_{N,t}^Y-Q_{N,t}\|_{\rm TV}\longrightarrow0.
 \tag{11}
\]
There is no replacement of the actual observation likelihood by a postulated continuum likelihood in (11).

Since \(R_{N,t}\ge I\) and both covariance operator norms are bounded, (10) also gives
\[
 H(Q_{N,t}\mid Q_{N,0})
       \le C\|K_{N,t}-K_{N,0}\|_{\rm HS}^2
       \longrightarrow0.
 \tag{12}
\]
For example, diagonalize \(R_{N,0}^{-1/2}R_{N,t}R_{N,0}^{-1/2}\). Its eigenvalues stay in a fixed compact subset of \((0,\infty)\); the Gaussian entropy is one half of the sum of \(u-1-\log u\), bounded there by \(C(u-1)^2\). Pinsker's inequality and (11) now yield \(\|P_{N,t}^Y-P_c^Y\|_{\rm TV}\to0\).

At fixed \(N\), the exact spin density of the cooled state is \(e^{-tE_N}/Z_N(t)\). For compact profiles this follows by the local Gibbs change and free exhaustion. For (3), absolute summability at fixed \(N\) permits the interaction cutoff to be removed uniformly in the spin configuration, as in the native energy theorem. Consequently the density in (7) is exact. Its \(L^1\) convergence follows from the output comparison. Conditional Jensen and \(Z_N(t)\ge1\) give, for every fixed \(1\le s<\infty\),
\[
 E_{P_c^Y}\left[
       \left(\frac{E_c[e^{-tE_N}\mid Y_N]}{Z_N(t)}\right)^s
            \right]
 \le E_c e^{-stE_N}\le C_{s,t}.
 \tag{13}
\]
Interpolation proves (7) in every finite \(L^q\). All infinite-state identities are obtained at fixed \(N\) before the scaling limit; no estimate relies on a cutoff-dependent exponential lower bound surviving as \(N\to\infty\).

## Conditional energy moment

First let all profiles in a finite energy vector \(\mathbf U_N\) be nonnegative. For every fixed vector \(\boldsymbol\theta\ge0\), their combined profile is still nonnegative and in the same class. Applying (7), and retaining its bounded normalizer, gives
\[
 \left\|
 E_c[e^{-\boldsymbol\theta\cdot\mathbf U_N}\mid Y_N]
           -E_c e^{-\boldsymbol\theta\cdot\mathbf U_N}
       \right\|_{L^q(P_c^Y)}\longrightarrow0
 \quad(q<\infty).
 \tag{14}
\]
This conclusion holds at each fixed parameter; no uniform convergence on a parameter interval is needed.

For a multiindex \(\boldsymbol d\), take the product forward finite difference of \(\exp(-\boldsymbol\theta\cdot\mathbf u)\) at the origin, with a small positive step \(h\), and divide by \(h^{|\boldsymbol d|}\). Up to the sign \((-1)^{|\boldsymbol d|}\), this is
\[
 \prod_j\left(\frac{1-e^{-h u_j}}h\right)^{d_j}.
\]
It converges to \(\mathbf u^{\boldsymbol d}\), with \(L^q\) error at most \(C_{\boldsymbol d,q}h\), uniformly in \(N\), by the common two-sided exponential moment and the exponential Taylor remainder. Choose \(h\) small enough for this fixed degree and \(q\). It is a finite linear combination of the exponentials in (14), so its conditional-minus-unconditional expectation tends to zero for that fixed \(h\). Conditional expectation is an \(L^q\) contraction. Letting \(h\downarrow0\) after \(N\to\infty\) proves (5) for nonnegative profiles.

For signed profiles, write \(b_N^j=(b_N^j)_+-(b_N^j)_-\), apply this argument jointly to the \(2k\) nonnegative profiles, and then take their differences. This requires no covariance comparison for a heated or mixed-sign tilted state.

For the bounded-radius signed likelihood conclusion, fixed Taylor polynomials approximate \(e^{\boldsymbol\lambda\cdot\mathbf E_N}\) in \(L^q\), uniformly in \(N\), whenever \(q\|\boldsymbol\lambda\|_\infty<\eta\). The strict margin in the exponential moment controls the polynomial remainder and its tails. Apply (5) to each polynomial, use conditional \(L^q\) contraction, and then let its degree increase. Jensen bounds the normalizer below by one because every coordinate retains critical centering. The exact Gibbs density identifies the resulting conditional exponential with the signed-tilt output likelihood. This step uses no pointwise heated covariance bound.

## Conditional law

Here is the short probability argument yielding (6). Set
\[
 \mu_N=\mathcal L_c(\mathbf E_N),\qquad
 \rho_N=\mathcal L_c(\mathbf E_N\mid Y_N).
\]
Uniform exponential moments make \(\mu_N\) precompact in every Wasserstein space \(\mathcal P_r(\mathbb R^k)\). They also make the laws of the random measures \(\rho_N\) tight in \(\mathcal P_r\): Markov's inequality applied to a conditional moment of order strictly larger than \(r\) gives compact containment.

From any subsequence, extract \(\mu_N\to\mu\) in \(\mathcal P_r\) and \(\rho_N\Rightarrow\rho\) as random \(\mathcal P_r\)-valued measures. Uniform higher moments allow each monomial integral to pass by truncation; a countable diagonal argument covers all multiindices. Equation (5) forces
\[
 \int z^{\boldsymbol d}\,\rho(dz)
       =\int z^{\boldsymbol d}\,\mu(dz)
       \quad\hbox{almost surely, for every }\boldsymbol d.
 \tag{15}
\]
Fatou's inequality for truncated exponential integrals gives \(\int e^{\eta'|z|}\rho(dz)<\infty\) almost surely for some \(\eta'>0\), and the same holds for \(\mu\). Their multivariate moment generating functions are analytic near the origin, so (15) identifies \(\rho=\mu\) almost surely. Thus \(W_r(\rho_N,\mu_N)\to0\) in probability along this subsequence. Finally,
\[
 W_r^r(\rho_N,\mu_N)
 \le 2^{r-1}\left[
       E_c(|\mathbf E_N|^r\mid Y_N)
                +E_c|\mathbf E_N|^r\right].
 \tag{16}
\]
The right side has a uniform moment of order \(1+\varepsilon\), by conditional Jensen and the higher energy moments. This proves uniform integrability and expected convergence. Every subsequence has the same conclusion, establishing (6) without selecting a unique energy law.

## Scope

The fixed-strength bulk record is asymptotically uninformative about each finite bare-energy vector in the senses (5)--(7), although it contains all its microscopic Gaussian coordinates. This goes beyond independence from finitely many smooth field observables. It remains compatible with the earlier finite-grid theorem: a raw grid may contain information that no fixed natural-strength noisy record recovers.

If a covered centered energy satisfies \(\liminf_N\operatorname{Var}_c(E_N)>0\), then (5) gives \(E_c\operatorname{Var}_c(E_N\mid Y_N)=\operatorname{Var}_c(E_N)-o(1)\), whereas suitable finite-grid conditional residuals tend to zero by the localization theorem. Under that additional variance premise, no estimator based on the fixed natural-strength record recovers this energy in \(L^2\). A surviving energy variance is not proved here.

In particular, conditional Wasserstein convergence is not total-variation convergence of the joint energy/record law to the product of its marginals. Small-scale distinctions in the energy variable need not disappear in total variation. The argument also gives no uniformity in diverging observation strength, no microscopic grid reconstruction from such observations, no vanishing of the energy marginal, and no exclusion of the Gaussian branch.

The separate [increasing-strength theorem](thermal-noise-reconstruction.md) proves thermal reconstruction when the record strength satisfies `alpha_N/N^p -> infinity`, including a regime where each site's precision still tends to zero. It has no Gaussian-limit premise. The present fixed-strength likelihood argument has not been extended to that regime.
