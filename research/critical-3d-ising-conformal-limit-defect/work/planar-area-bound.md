# Subarea free energy of a planar critical twist

## Result

A large planar twist has zero free-energy density per spanning area at the actual critical coupling. The following direct estimate retains the finite patch and the precise free-boundary bulk reference, without invoking a dual gauge scaling limit or a perimeter-law assumption.

The later [finite-prism theorem](planar-prism-bound.md) strengthens this qualitative result to \(F(S_N)=O(N\log N)\) for square patches and gives an explicit bound in terms of perimeter and area for every finite planar patch. The boundary-modulus argument below remains valid independently.

For a finite nonempty set \(S\subset\mathbb Z^2\), let the flipped primal bonds be

\[
E_S=\{e_p=\{(x,0,z),(x,1,z)\}:p=(x,z)\in S\}.
\]

They cross the dual plaquettes of a planar patch. Its complete boundary can have several components. Define, in the prescribed critical free Gibbs state,

\[
R(S)=\mu_{\beta_c}^{\mathrm f}\!\left(
\exp[-2\beta_c\sum_{e\in E_S}\sigma_e]\right),
\qquad F(S)=-\log R(S),
\tag{1}
\]

and let

\[
d_S(p)=\operatorname{dist}_{\ell^1}(p,\mathbb Z^2\setminus S)\ge1,
\qquad m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}.
\]

The ball is in \(\mathbb Z^3\); \(m_c(r)\) decreases to zero by critical uniqueness. Then

\[
\boxed{\quad
0\le F(S)
\le2\beta_c\sum_{p\in S}\min\{1,2m_c(d_S(p)-1)\}.
\quad}
\tag{2}
\]

In particular, for \(S_N=\{1,\ldots,N\}^2\) and integer \(0\le r<N/2\),

\[
F(S_N)\le4\beta_c N^2m_c(r)+8\beta_c Nr,
\qquad \lim_{N\to\infty}\frac{F(S_N)}{N^2}=0.
\tag{3}
\]

The [cycle bound](graphical-estimate.md) also gives

\[
F(S_N)\ge N\log\frac{1+\tanh^4\beta_c}{1-\tanh^4\beta_c}.
\tag{4}
\]

Thus the bare square-loop cost lies between a positive multiple of perimeter and a subarea function. A perimeter upper bound, its coefficient, and a finite shape-dependent remainder are still unresolved.

## Interpolation

Put \(\beta=\beta_c\), and for \(0\le s\le1\) let

\[
\kappa^S_e(s)=
\begin{cases}
\beta(1-2s),&e\in E_S,\\
\beta,&e\notin E_S.
\end{cases}
\]

All these magnitudes are at most \(\beta_c\). The [signed uniqueness theorem](thermodynamic-limit.md) therefore supplies a unique Gibbs state \(\mu_s\). Since only finitely many couplings change, that state equals the bounded local tilt of \(\mu_{\beta_c}^{\mathrm f}\). Define

\[
R_s(S)=\mu_{\beta_c}^{\mathrm f}
\left(e^{-2s\beta\sum_{e\in E_S}\sigma_e}\right),
\qquad u_p(s)=\mu_s(\sigma_{e_p}).
\]

Differentiation of this finite bounded tilt is justified directly and gives

\[
F(S)=2\beta\sum_{p\in S}\int_0^1u_p(s)\,ds
=2\beta\sum_{p\in S}\int_0^{1/2}
[u_p(s)+u_p(1-s)]\,ds.
\tag{5}
\]

This is an exact infinite-volume identity for each fixed finite \(S\). No exchange of a growing-patch limit and a coupling derivative is used. Alternatively, the finite-box identities pass by bounded convergence at fixed \(S\).

## Plane gauge cancellation

Let \(g(x,y,z)=-1\) for \(y\ge1\), and \(+1\) for \(y\le0\). Gauge-transform the state \(\mu_{1-s}\), and denote the transformed coupling field and state by \(\widetilde\kappa(s)\) and \(\widetilde\mu_s\). The transformation reverses exactly the bonds crossing the entire plane \(y=1/2\). Consequently

\[
\widetilde\kappa_e(s)=\kappa^S_e(s)
\quad\text{except on }e=e_p,\ p\notin S,
\]

where \(\widetilde\kappa_e(s)=-\beta\) and \(\kappa^S_e(s)=+\beta\). Within the patch,

\[
\widetilde\mu_s(\sigma_{e_p})=-u_p(1-s).
\tag{6}
\]

The transformed infinite field has infinitely many changed bonds, but gauge covariance and the DLR definition make it legitimate. It is not represented by an infinite exponential tilt.

Fix \(p\in S\), let \(A_p\) be the two endpoints of \(e_p\), and take \(U=B_r(A_p)\) with integer \(r<d_S(p)\). The two coupling fields agree on every bond with at least one endpoint in \(U\). Indeed, every changed bond has planar index outside \(S\), and each of its endpoints has distance at least \(d_S(p)\) from \(A_p\). The common-interior comparison from [thermodynamic-limit.md, (9) and (14)](thermodynamic-limit.md) yields

\[
\|\mu_s|_{A_p}-\widetilde\mu_s|_{A_p}\|_{\mathrm{TV}}
\le q_U(A_p)
\le\sum_{a\in A_p}m_U^+(a)
\le2m_c(r).
\tag{7}
\]

This comparison uses identical conditional kernels inside \(U\), then averages over possibly different exterior laws. It does not compare the two infinite sign fields by a global Radon–Nikodym derivative.

The observable \(\sigma_{e_p}\) has oscillation two. Combining (6)–(7), and also using its trivial range, gives

\[
|u_p(s)+u_p(1-s)|
\le\min\{2,4m_c(r)\}.
\tag{8}
\]

Choose \(r=d_S(p)-1\). Integrating over an interval of length \(1/2\) in (5) proves the upper bound (2). The paired integrand is not claimed to be pointwise nonnegative. The nonnegativity of the total \(F(S)\) follows separately from the positive FK identity \(0<R(S)\le1\), first in free boxes and then in their limit.

## Area limit and order of limit

For the square, at most

\[
N^2-(N-2r)^2\le4Nr
\]

sites have \(d_{S_N}(p)\le r\). Use the bound \(2\beta\) per such site in (2), and \(4\beta m_c(r)\) on all remaining sites. This proves (3). For fixed \(r\), taking \(N\to\infty\) gives

\[
\limsup_{N\to\infty}F(S_N)/N^2\le4\beta_c m_c(r).
\]

Now let \(r\to\infty\). No decay rate for \(m_c\) is needed and none is obtained from this argument. More generally, if finite planar sets \(S_j\) satisfy

\[
\frac{|\{p\in S_j:d_{S_j}(p)\le r\}|}{|S_j|}\longrightarrow0
\quad\text{for every fixed }r,
\]

then \(F(S_j)/|S_j|\to0\). This includes rectangles whose two side lengths diverge. It need not include strips of fixed width.

The ambient free-box limit in (1) is taken for each fixed patch before the patch grows. A simultaneous finite-box version is available when every comparison neighborhood and its nearest-neighbor collar lies inside that box. No bound uniform up to a nearby exterior boundary is asserted.

## Interpretation and source boundary

The interior of a large planar sheet is locally indistinguishable, after the paired interpolation and a half-space gauge transformation, from an auxiliary sheet with opposite coupling parameter. Its area contribution cancels; the quantitative error is governed by distance to the physical line. This is a local gauge and uniqueness argument for a bare defect observable in the specified critical state.

Zero surface tension in the uniqueness regime is an established theme; historical novelty is not claimed. For comparison, Bricmont–Lebowitz–Pfister's [Some remarks on the surface tension](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jllpub-185.pdf) uses a plane-coupling interpolation. The proof here is self-contained from the already reviewed signed-state comparison and keeps an explicit finite-patch error. It does not transfer a slab interface limit into a twist-loop limit without proof.

The exact critical point also must not be included in an offcritical perimeter-law theorem by continuity alone. [Duncan–Schweinhart, Theorem 5](https://arxiv.org/pdf/2308.07534), states its area/perimeter alternatives with strict inequalities in the dual coupling. Those conclusions do not supply the missing critical perimeter upper bound in (3)–(4).

This result removes a possible positive area-density divergence for these planar families. It neither proves that all remaining divergences are local along the line nor identifies a renormalized defect field, a bulk stress tensor, or a non-Gaussian bulk cumulant.
