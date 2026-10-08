# Regularity of the infinite softened-seam pressure

Research date: 2026-10-08. The actual infinite-line softened pressure is twice continuously differentiable throughout its admissible coupling interval, including one-sided derivatives at both geometric endpoints. Its second derivative is the energy susceptibility, continuously and uniformly in the coupling. The finite-width pressures and the actual finite-segment pressures converge in \(C^2\). The same homogeneous softened states have a uniform energy central limit theorem with convergence of every moment.

The subsequent [signed row-response theorem](signed-spatial-third-response.md#third-derivative-of-the-softened-pressure) improves both pressure limits to \(C^3([0,1])\), with \(p'''\) given by an absolutely convergent double sum of third energy cumulants. Its later [logarithmic refinement](logarithmic-third-response.md#softened-pressure-consequence) gives the third-derivative modulus \(O(\delta^{1/3}\log(e/\delta)^{2/3})\), uniform \(C^{3,\gamma}\) pressure bounds, and convergence of both approximations for every \(0<\gamma<1/3\). The proof here remains valid and supplies the lower-derivative and fluctuation inputs.

The new input is the [signed energy product bound](signed-energy-product.md), which is uniform over all intervening signed and weakened couplings. It removes the possible loss of susceptibility mass in the earlier integrated argument. Pressure curvature controls a first inverse-gap moment; it does not by itself control the Perron-state fidelity susceptibility.

## State and pressure

Use the coordinates and straight twist of [line-shift.md](line-shift.md): the negative bonds are
\(\{(x,0,z),(x,1,z)\}\) with \(x\ge1\). Put

\[
e(k)=\{(1,0,k),(1,1,k)\},
\qquad X_k=\sigma_{(1,0,k)}\sigma_{(1,1,k)},
\qquad \beta=\beta_c.
\tag{1}
\]

For \(t\in[0,1]\), change the coupling on every \(e(k)\), \(k\in\mathbb Z\), to \(\beta(2t-1)\), leaving the other couplings unchanged. Let \(\mu_t\) be its unique canonical Gibbs state. All coupling magnitudes are at most \(\beta_c\). Define

\[
m(t)=\mu_t(X_0),\qquad
C_t(j)=\operatorname{Cov}_{\mu_t}(X_0,X_j),\qquad
\chi(t)=C_t(0)+2\sum_{j\ge1}C_t(j).
\tag{2}
\]

For a finite segment set

\[
F_N(t)=\mu_0\exp\!\left(2\beta t\sum_{k=1}^NX_k\right),
\qquad f_N(t)=\frac1N\log F_N(t).
\tag{3}
\]

The existing line-shift construction proves the actual pressure limit
\[
p(t)=\lim_{N\to\infty}f_N(t),
\tag{4}
\]
and identifies it with the limit of the compatible finite-width transfer pressures \(p_r(t)\). It also proves \(p\in C^1([0,1])\), \(p'(t)=2\beta m(t)\), and the geometric symmetry \(p(t)=p(1-t)\), \(p(0)=p(1)=0\).

Write

\[
c_\beta=\operatorname{sech}^2(6\beta),\qquad
\chi_* =1+\frac{2\pi^2}{3}K_{\rm IR}^2,\qquad
a_\beta=-m(0)=m(1)>0.
\tag{5}
\]

Here \(a_\beta=(\cosh(2\beta)-q)/\sinh(2\beta)\), where \(q=\mu_0(e^{2\beta X_0})\) is the elementary unit-shift partition ratio.

## Regularity theorem

**Theorem.** The series in (2) converges uniformly for \(t\in[0,1]\), \(\chi\) is continuous, and

\[
\boxed{\quad
p\in C^2([0,1]),\qquad
p''(t)=4\beta^2\chi(t),\qquad
c_\beta\le\chi(t)\le\chi_*.
\quad}
\tag{6}
\]

The endpoint derivatives are taken from within the interval. No differentiability of a pressure beyond the admissible interval is asserted.

Both natural approximations converge with their first two derivatives:

\[
\boxed{\quad
\|p_r-p\|_{C^2([0,1])}\longrightarrow0,\qquad
\|f_N-p\|_{C^2([0,1])}\longrightarrow0.
\quad}
\tag{7}
\]

Consequently, the former integrated susceptibility inequality is an equality:

\[
\boxed{\quad
\int_0^1\chi(t)\,dt=\frac{a_\beta}{\beta}.
\quad}
\tag{8}
\]

The mean response and symmetry are

\[
m'(t)=2\beta\chi(t)>0,\qquad
m(1-t)=-m(t),\qquad
\chi(1-t)=\chi(t).
\tag{9}
\]

The pressure has explicit two-sided quadratic bounds:

\[
\boxed{\quad
-2\beta^2\chi_*\,t(1-t)
\le p(t)
\le-2\beta^2c_\beta\,t(1-t),
\qquad 0\le t\le1.
\quad}
\tag{10}
\]

In particular, the intermediate real-coupling seams have strictly negative relative pressure. They are not a family of cost-free geometric translations.

## Uniform covariance and local continuity

On every finite free graph, the two crossed propagator products in the signed energy theorem give, for \(j\ne0\),

\[
|C_{t,r}(j)|\le\frac{2K_{\rm IR}^2}{j^2}.
\tag{11}
\]

The constant is independent of \(t\) and of the transverse strip width. To obtain the strip statement, apply the finite-free comparison and remove free longitudinal ends at fixed transverse width. The positive reference propagators are bounded by the full critical \(G_c\).

The homogeneous softened field is independent of the longitudinal coordinate, and all longitudinal bonds are positive. The physical transfer positivity argument therefore gives

\[
C_{t,r}(j)\ge0,\qquad C_t(j)\ge0.
\]

Also \(C_{t,r}(0),C_t(0)\le1\). Thus (11) passes to the actual canonical state and supplies the uniform summable majorant in (2). Conditioning one endpoint spin of \(e(0)\) on all remaining spins bounds its field by \(6\beta\), so \(|m(t)|\le\tanh(6\beta)\) and
\[
C_t(0)\ge c_\beta.
\]
This proves the bounds on \(\chi\) in (6).

The needed parameter continuity follows from uniqueness, rather than a uniform transfer gap. If \(t_j\to t\), any local weak subsequential limit of \(\mu_{t_j}\) satisfies the specification at \(t\): the finite-range conditional probabilities depend continuously on the finitely many couplings involved. Uniqueness identifies the limit with \(\mu_t\).

The same argument works jointly with transverse width. Extend each strip state to the full lattice by independent exterior spins and zero couplings outside the strip. If \(t_j\to t\) and the widths tend to infinity, every fixed local coupling converges to the homogeneous softened field at \(t\). Any subsequential limit is therefore \(\mu_t\). Compactness of \(t\in[0,1]\) then implies uniform convergence in \(t\) for each fixed local observable, and hence for each fixed-distance covariance.

The summable tail in (11) now gives

\[
\boxed{\quad
\sup_{t\in[0,1]}|\chi_r(t)-\chi(t)|
\longrightarrow0.
\quad}
\tag{12}
\]

It also proves continuity of \(\chi\), either directly as a uniform sum of continuous local covariances or as a uniform limit of finite-width susceptibilities.

There is a quantitative version in terms of the already established critical boundary modulus
\(m_c(r)=\langle\sigma_0\rangle^+_{B_r,\beta_c}\to0\).
For the compatible strips \(W_r\) of the line-shift note, the common-mixture comparison bounds the zero-distance covariance difference by \(8m_c(r)\) and every positive-distance difference by \(16m_c(r)\), uniformly in \(t\) and in the separation. For every integer \(M\ge1\),

\[
\sup_t|\chi_r(t)-\chi(t)|
\le(8+32M)m_c(r)+\frac{4K_{\rm IR}^2}{M}.
\tag{13}
\]

For the tail term, both nonnegative covariance tails are at most \(4K_{\rm IR}^2/M\), so their difference has that same bound. Optimizing the truncation gives \(O(\sqrt{m_c(r)})\), with a constant depending on \(K_{\rm IR}\). No unproved decay rate for \(m_c(r)\) is imported.

## Pressure differentiation and the finite-segment limit

At fixed transverse width, the already established transfer formula is

\[
p_r''(t)=4\beta^2\chi_r(t).
\tag{14}
\]

The finite-width pressure and its first derivative converge to \(p,p'\), as proved in the line-shift note. Uniform convergence in (12) passes the fundamental theorem of calculus through (14). This proves \(p''=4\beta^2\chi\), including the one-sided endpoint derivatives, and the first limit in (7). Integrating from zero to one proves (8); the geometric involution gives (9). Applying the curvature bounds in (6) to the two zero-endpoint quadratic comparison functions gives (10).

For the second limit in (7), let \(\nu_{t,N}\) be the actual full Gibbs law under the finite source in (3). Differentiation is legitimate at each finite \(N\), because the source is bounded:

\[
\frac{f_N''(t)}{4\beta^2}
=\frac1N\sum_{i,j=1}^N
\operatorname{Cov}_{\nu_{t,N}}(X_i,X_j).
\tag{15}
\]

These finite-segment backgrounds are not longitudinally homogeneous. Nevertheless, every coupling remains critically dominated, so their off-diagonal covariances have the absolute bound \(2K_{\rm IR}^2/|i-j|^2\).

Fix a separation cutoff \(M\) and a boundary distance \(R\). For \(|i-j|\le M\) and a center at distance at least \(R+M\) from both segment ends, the locally shifted coupling field agrees with the homogeneous field at \(t\) in a radius-\(R\) neighborhood of the pair. Its covariance consequently approaches \(C_t(j-i)\), uniformly in \(t\) and in all such bulk centers, as \(R\to\infty\). This follows by the same locally convergent coupling and uniqueness argument. Alternatively, the common-mixture bound gives the explicit error \(16m_c(R)\).

The centers near the two ends occupy a fraction \(O((R+M)/N)\). The two absolute covariance tails beyond \(M\), one in (15) and one in \(\chi(t)\), together contribute at most \(8K_{\rm IR}^2/M\). A convenient fully explicit bound is

\[
\boxed{\quad
\sup_{t\in[0,1]}
\left|\frac{f_N''(t)}{4\beta^2}-\chi(t)\right|
\le\frac{8K_{\rm IR}^2}{M}
+(2M+1)\left[
16m_c(R)+\frac{4(R+M+2)}N
\right].
\quad}
\tag{16}
\]

First send \(N\to\infty\) with \(M,R\) fixed, then \(R\to\infty\), and finally \(M\to\infty\). This proves uniform convergence of \(f_N''\). The derivative anchors

\[
f_N(0)=p(0)=0,\qquad
f_N'(0)=2\beta m(0)=p'(0)
\tag{17}
\]

hold exactly for every \(N\), so integrating proves uniform convergence of the first and zeroth derivatives.

This argument uses only translated bulk local limits of the finite-segment state. A segment occupying \(1,\ldots,N\) keeps one endpoint fixed; its law at a fixed site near that endpoint is not being identified with \(\mu_t\).

## Uniform energy fluctuations

The homogeneous softened states also have a uniform scalar fluctuation theorem. Let

\[
Z_{N,t}=\frac1{\sqrt N}\sum_{k=1}^N[X_k-m(t)].
\tag{18}
\]

Then, with \(\Phi\) the standard normal distribution function,

\[
\boxed{\quad
\sup_{t\in[0,1]}\sup_{x\in\mathbb R}
\left|
\mu_t(Z_{N,t}\le x)
-\Phi\!\left(\frac{x}{\sqrt{\chi(t)}}\right)
\right|\longrightarrow0.
\quad}
\tag{19}
\]

For every integer \(k\ge0\), its moments converge uniformly in \(t\) to the corresponding centered Gaussian moments:

\[
\sup_t\left|
\mu_t(Z_{N,t}^{2k})-(2k-1)!!\,\chi(t)^k
\right|\longrightarrow0,
\qquad
\sup_t|\mu_t(Z_{N,t}^{2k+1})|\longrightarrow0.
\tag{20}
\]

The convention in the first formula at \(k=0\) is the zeroth Gaussian moment one. No finite-\(N\) symmetry of the energy law is assumed. For every finite \(T\),

\[
\sup_{\substack{t\in[0,1]\\|\lambda|\le T}}
\left|
\mu_t(e^{\lambda Z_{N,t}})
-e^{\lambda^2\chi(t)/2}
\right|\longrightarrow0.
\tag{21}
\]

The complete independently reviewed proof is in [softened-energy-fluctuation.md](../msg/softened-energy-fluctuation.md). Its two essential inputs beyond (11) are as follows.

First, folding directly through \(y=1/2\) leaves two identical ferromagnetic layers. Their rung field is arbitrary in sign, including the softened row. Allocation association therefore makes \((X_k)_k\) a stationary associated process for every \(t\). The standard associated-variable block comparison, with the uniform summable covariance tail, proves (19) uniformly in the parameter.

Second, the endpoint exponential moments cannot be obtained by extending the critically dominated variance argument in the outward direction. Instead, allocation stochastic order compares a parameter within \(|\lambda|/(2\beta\sqrt N)\) of an endpoint to that endpoint. The mean response is Lipschitz with constant \(2\beta\chi_*\). The endpoint convex-order and Gaussian determinant comparison supplies both signs of the remaining endpoint exponential moment.

For an explicit uniform estimate, put

\[
b_E=8K_{\rm IR}\sqrt{\pi^2/3-1},
\qquad
\omega_N=\frac{8K_{\rm IR}(2\mathfrak h_N-1)}{\sqrt N},
\qquad \mathfrak h_N=\sum_{j=1}^N\frac1j.
\]

For \(|\lambda|\omega_N<1\), the resulting bound is

\[
\boxed{\quad
\log\mu_t(e^{\lambda Z_{N,t}})
\le\chi_*\lambda^2+
\frac{b_E^2\lambda^2}{2(1-\lambda^2\omega_N^2)},
\qquad 0\le t\le1.
\quad}
\tag{22}
\]

It gives uniform exponential integrability for every fixed real parameter as \(N\to\infty\), proving (20)–(21). This argument includes sequences \(t_N\to0\) or \(1\) at arbitrary rates.

## Full finite-source entropy and affinity

The \(C^2\) theorem identifies the information cost of comparing full finite-source Gibbs laws. For \(s,t\in[0,1]\), let \(\nu_{s,N},\nu_{t,N}\) be the full-configuration tilts of \(\mu_0\) defined through (3). Their exact exponential-family identities give, uniformly over \((s,t)\in[0,1]^2\),

\[
\boxed{\quad
\frac1N D(\nu_{t,N}\Vert\nu_{s,N})
\longrightarrow
(t-s)p'(t)-p(t)+p(s).
\quad}
\tag{23}
\]

The corresponding affinity obeys

\[
\boxed{\quad
-\frac1N\log\mathcal A(\nu_{s,N},\nu_{t,N})
\longrightarrow
\frac{p(s)+p(t)}2-p\!\left(\frac{s+t}2\right).
\quad}
\tag{24}
\]

Curvature bounds make these rates quantitative. If \(\mathscr D(s,t)\) and \(\mathscr F(s,t)\) denote the respective limits in (23) and (24), then

\[
2\beta^2c_\beta(t-s)^2
\le\mathscr D(s,t)
\le2\beta^2\chi_*(t-s)^2,
\tag{25}
\]

\[
\frac{\beta^2c_\beta}{2}(t-s)^2
\le\mathscr F(s,t)
\le\frac{\beta^2\chi_*}{2}(t-s)^2.
\tag{26}
\]

At the geometric endpoints,

\[
\frac1N D(\nu_{1,N}\Vert\mu_0),
\;\frac1N D(\mu_0\Vert\nu_{1,N})
\longrightarrow2\beta a_\beta,
\qquad
-\frac1N\log\mathcal A(\mu_0,\nu_{1,N})
\longrightarrow-p(1/2)>0.
\tag{27}
\]

These are distances on the entire spin configuration under finite segment deformations. They are not affinities of a single physical slice or overlaps of two transfer ground vectors.

Likewise, distinct homogeneous states \(\mu_s,\mu_t\) are distinguishable by the line-energy mean \(m(s)\ne m(t)\). The summable covariance gives
\(\operatorname{Var}_{\mu_t}(N^{-1}\sum_{k=1}^NX_k)\le\chi_*/N\).
Along dyadic \(N\), Chebyshev and Borel–Cantelli give an almost-sure limiting mean \(m(t)\). Thus the full infinite-configuration laws for distinct parameters are mutually singular. This global distinction does not determine the relation of their complete physical-slice marginals.

## Limit of the fidelity implication

For the actual energy channel on a finite transverse strip, let \(\rho_{t,r}\) be its centered positive longitudinal spectral measure. The pressure formula reads

\[
p_r''(t)
=4\beta^2\int
\frac{1+\lambda}{1-\lambda}\,d\rho_{t,r}(\lambda).
\tag{28}
\]

By contrast, differentiating the normalized physical transfer Perron vector gives

\[
\|\partial_t\psi_{t,r}\|^2
=\beta^2\int
\left(\frac{1+\lambda}{1-\lambda}\right)^2
d\rho_{t,r}(\lambda).
\tag{29}
\]

The latter needs a second inverse-gap moment. The uniform inverse-square covariance bound controls every inverse-gap order strictly below two, but does not establish the endpoint order two. A continuous, bounded \(p''\) is therefore not a width-uniform fidelity-susceptibility bound, and it does not prove a positive limiting overlap of the original and translated Perron states.

This coupling derivative is the scalar seam energy \(2\beta X\). It is not the local vector tangent: the vector's critical-domain obstruction and its fixed-step correction remain those recorded in [vector-coboundary.md](vector-coboundary.md). No continuum displacement matching or bulk non-Gaussian conclusion is inferred from the pressure or the scalar Gaussian line fluctuations.

## Review

The [line-response continuity theorem](line-response-continuity.md#softened-pressure-consequence) first sharpened the regularity to a logarithmic modulus for \(p''\). The later [signed third-response theorem](signed-spatial-third-response.md) gives \(p\in C^3([0,1])\), both approximation limits in \(C^3\), and a uniform second-order remainder \(O(|h|^3)\). These improvements retain the fidelity distinction above and do not establish a fourth derivative or analyticity.

The independent [pressure review](../msg/softened-pressure-regularity-review.md) passed the joint parameter-and-width limit, susceptibility convergence, actual finite-segment \(C^2\) limit, endpoint interpretation, and full-law entropy and affinity formulas. The uniform fluctuation proof received a complete independent audit, recorded in its linked note, and its author also checked the canonical interface (18)–(22). Final written review passed all (1)–(29), including full-configuration mutual singularity and the distinction from physical-slice and Perron fidelity.
