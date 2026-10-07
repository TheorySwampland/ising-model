# Separated anisotropic sources: exact physical responses and auxiliary contact decay

Date: 2026-10-07. The results here hold in the original finite-temperature nearest-neighbor Ising state. They identify the quantities in [lattice-os-certificate.md](lattice-os-certificate.md) with actual coupling derivatives, and prove that a particular auxiliary second-response contact is exponentially small for sources separated by a fixed physical gap. They do not prove boundedness of the physical reflection response or a nonzero stress fusion coefficient.

## 1. Two local coupling sources in the prescribed infinite-volume state

Let \(h_e,k_e\) be real coefficients supported on finitely many nearest-neighbor edges, and define

\[
S_h=\sum_e h_e\sigma_{e_-}\sigma_{e_+},
\qquad S_k=\sum_e k_e\sigma_{e_-}\sigma_{e_+}.
\tag{1}
\]

At each fixed mesh these are bounded random variables, even when the number of edges or their coefficients subsequently depends on the mesh. Define the relative partition function in the fixed reference state by

\[
Z_{h,k}(t,u)=\mathbb E_{\mu^f_{\beta_c}}
\exp(tS_h+uS_k),
\qquad
\langle F\rangle_{t,u}
=\frac{\mathbb E[F e^{tS_h+uS_k}]}{Z_{h,k}(t,u)}.
\tag{2}
\]

These are finite local tilts, not a derivative of a formal infinite partition function. They are precisely local changes of the dimensionless nearest-neighbor couplings. For a source-independent \(F\), differentiation at \(t=u=0\) gives

\[
\partial_t\langle F\rangle_{t,0}=\operatorname{Cov}(F,S_h),
\qquad
\partial_t\partial_u\log Z_{h,k}(0,0)
=\operatorname{Cov}(S_h,S_k).
\tag{3}
\]

The two-parameter coupling path is linear, so its physical Hessian observable \(S_{hk}\) is zero. This choice does not assert that an arbitrary nonlinear metric calibration has zero Hessian.

Take \(h\) supported wholly in the positive half-space, with its edge endpoints a positive physical distance from the reflection plane, and let \(k=\theta h\). Then \(S_k=\theta S_h\). For the centered quadratic packet of the finite-lattice certificate,

\[
\begin{aligned}
m_{S_h}^2
&=\partial_t\partial_u\log Z_{h,\theta h}(0,0),\\
B(S_h,P)
&=\left.\partial_u\langle P\rangle_{0,u}\right|_{u=0}.
\end{aligned}
\tag{4}
\]

Thus the two missing bounds can be posed directly as a bounded cross-reflection susceptibility and a nonzero response of a pair-difference packet to an anisotropic source in the opposite half. Neither is implied by the identities in (4).

The observable \(P\), its test functions and its field normalization are held fixed while taking these source derivatives. Equivalently, fix \(P^0=P-\mathbb E_0P\) once at the unperturbed source and differentiate its perturbed expectation. Re-centering \(P\) separately under every perturbed measure would instead produce an identically zero mean and would not compute the mixed response in (4).

A spatial diagonal traceless source can use coefficients proportional to \(+h\) on one spatial edge direction and \(-h\) on the other. This accesses the same \(E_g\) component as the two-direction packet in the plane criterion. Such a probe is still a candidate: cubic transformation type alone does not identify its continuum dimension, mixing, or Ward normalization. If a different renormalized candidate is chosen, the exact Gram inequality still applies to its actual positive-half spin functional, but its interpretation as a nearest-neighbor metric derivative must be proved separately.

## 2. Auxiliary conditional identities at the unperturbed source

Use the exact representation from [auxiliary-field.md](auxiliary-field.md):

\[
B=bI+\beta_c A,\quad C=B^{-1},\quad b>6\beta_c,
\qquad \phi=B\sigma+\zeta,
\qquad \psi=C\phi=\sigma+\eta,
\]

where \(\eta\) is independent of \(\sigma\), centered Gaussian with covariance \(C\). Let \(H_h,H_k\) be the symmetric edge matrices with entries \((H_h)_{xy}=h_{\{x,y\}}\) on nearest-neighbor edges and zero diagonal. Thus \(S_h=\frac12\sigma^TH_h\sigma\). Define

\[
Q_h=\tfrac12\big(\psi^TH_h\psi-\operatorname{tr}(CH_h)\big),
\tag{5}
\]

and similarly for \(k\). The finite-support matrices make all these expressions well defined in every finite \(L^p\), including the infinite-volume representation. The trace sums are finite matrix contractions; no infinite determinant is used.

The conditional Gaussian calculation in [auxiliary-response.md](auxiliary-response.md) gives

\[
\mathbb E(Q_h\mid\sigma)=S_h,
\]

\[
\operatorname{Cov}(Q_h,Q_k\mid\sigma)
=V_{hk}(\sigma)
=\sigma^TH_hCH_k\sigma
+\tfrac12\operatorname{tr}(CH_hCH_k).
\tag{6}
\]

The fixed-\(\phi\) mixed derivative for the linear source path is

\[
Q_{hk}=-\tfrac12\psi^T(H_hCH_k+H_kCH_h)\psi
+\tfrac12\operatorname{tr}(CH_hCH_k),
\]

and satisfies

\[
\mathbb E(Q_{hk}\mid\sigma)=-V_{hk}(\sigma).
\tag{7}
\]

Consequently

\[
\operatorname{Cov}_{\rm aux}(Q_h,Q_k)
=\operatorname{Cov}_{\rm spin}(S_h,S_k)+\mathbb E V_{hk},
\tag{8}
\]

\[
\operatorname{Cov}_{\rm aux}(Q_h,Q_k)+\mathbb E Q_{hk}
=\operatorname{Cov}_{\rm spin}(S_h,S_k).
\tag{9}
\]

For a physical spin observable \(F\), take \(\overline F=\mathbb E(F\mid\phi)\), with repeated spin sites reduced correctly. Because \(Q_h\) is measurable in \(\phi\), two conditional expectations give

\[
\operatorname{Cov}_{\rm aux}(\overline F,Q_h)
=\operatorname{Cov}_{\rm spin}(F,S_h).
\tag{10}
\]

The response packet in (4) can therefore be represented exactly with \(\overline P\), without an approximation or a new spin marginal.

## 3. Uniform exponential bound for the separated contact

Let \(V_h,V_k\) be the sets of all endpoints of source edges and suppose their lattice distance is \(D\ge1\). Put

\[
L_h=\sup_x\sum_y|(H_h)_{xy}|,
\quad L_k=\sup_x\sum_y|(H_k)_{xy}|,
\quad q=6\beta_c/b<1,
\quad R_D=\frac{q^D}{b(1-q)}.
\tag{11}
\]

The inverse-kernel row-tail and pointwise bounds give

\[
\sup_{x\in V_h}\sum_{y\in V_k}|C_{xy}|\le R_D,
\qquad \sup_{x\in V_h,y\in V_k}|C_{xy}|\le R_D.
\tag{12}
\]

Since \(H_h\sigma\) is supported on \(V_h\) and bounded there by \(L_h\), and similarly for \(k\),

\[
|\sigma^TH_hCH_k\sigma|
\le L_hL_k\min(|V_h|,|V_k|)R_D.
\tag{13}
\]

For the trace in (6), expand

\[
\operatorname{tr}(CH_hCH_k)
=\sum_{u\in V_k,\,v,w\in V_h,\,z\in V_k}
C_{uv}(H_h)_{vw}C_{wz}(H_k)_{zu}.
\]

Each inverse-kernel factor connects the two separated supports. First bound \(|C_{uv}|\le R_D\). Sum over \(v\) using the column bound \(\sum_v|(H_h)_{vw}|\le L_h\), which follows from symmetry, and over \(u\) using \(\sum_u|(H_k)_{zu}|\le L_k\). Finally use \(\sum_{z\in V_k}|C_{wz}|\le R_D\) and sum \(w\in V_h\). Exchanging the two sources gives the smaller of their cardinalities, hence

\[
|\operatorname{tr}(CH_hCH_k)|
\le L_hL_k\min(|V_h|,|V_k|)R_D^2.
\tag{14}
\]

Combining the bounds proves, uniformly in every spin configuration,

\[
\boxed{
|V_{hk}(\sigma)|\le\epsilon(h,k)
:=L_hL_k\min(|V_h|,|V_k|)
\left(R_D+\tfrac12R_D^2\right).
}
\tag{15}
\]

It follows directly that

\[
|\operatorname{Cov}_{\rm aux}(Q_h,Q_k)
-\operatorname{Cov}_{\rm spin}(S_h,S_k)|
\le\epsilon(h,k),
\quad |\mathbb E Q_{hk}|\le\epsilon(h,k).
\tag{16}
\]

The estimate is deterministic and does not use critical correlation decay. It also does not assert that \(Q_{hk}\) is a strictly supported contact field: its inverse kernels are exponentially local. What is controlled here is its conditional physical response.

## 4. Mesh and observable dependence

For compact physical sources separated by a fixed gap \(\delta>0\), one has \(D_a\ge\delta/a\) for small enough meshes, after accounting for edge endpoints. If \(|V_h|+|V_k|=O(a^{-3})\) and the row bounds \(L_h,L_k\) grow at most polynomially in \(a^{-1}\), then (15) gives

\[
\epsilon(h_a,k_a)=O(a^N)\qquad\text{for every fixed }N>0.
\tag{17}
\]

The fixed auxiliary parameter \(b\) keeps \(q<1\) uniformly. A source normalization growing faster than every polynomial is not included in this stated mesh conclusion, although its exact finite-mesh bound remains (15).

The same control applies to the omitted term in the second physical response. Conditional expectation and (7) give

\[
\operatorname{Cov}_{\rm aux}(\overline F,Q_{hk})
=-\operatorname{Cov}_{\rm spin}(F,V_{hk}),
\]

so

\[
|\operatorname{Cov}_{\rm aux}(\overline F,Q_{hk})|
\le2\,\mathbb E|F|\,\epsilon(h,k).
\tag{18}
\]

For fixed products of normalized spin smears, the deterministic spin bound gives at most polynomial growth in \(a^{-1}\). Their separated-source second-response contact is therefore negligible to every fixed power as well. This conclusion is restricted to mutually separated coupling sources; it does not apply to overlapping metric variations or remove the first batch's nonzero three-site counterexample.

### The second score itself is small in every fixed finite moment norm

There is also a direct auxiliary \(L^p\) estimate. Since \(\psi_x=\sigma_x+\eta_x\) and \(C_{xx}\le[b(1-q)]^{-1}\), let

\[
U_r=1+[b(1-q)]^{-1/2}\|Z\|_{L^r},\qquad Z\sim N(0,1),
\]

so that \(\sup_x\|\psi_x\|_{L^r}\le U_r\). For \(p\ge1\),

\[
\boxed{
\|Q_{hk}\|_{L^p}
\le L_hL_k\min(|V_h|,|V_k|)
\left(U_{2p}^2R_D+\tfrac12R_D^2\right).
}
\tag{19}
\]

To prove this, transpose the real scalar quadratic form to see that the two terms in its symmetrization agree. Expand the remaining form as \((H_h\psi)^TC(H_k\psi)\). Its factors have \(L^{2p}\) norms bounded by \(L_hU_{2p}\) and \(L_kU_{2p}\). Minkowski and Hölder, followed by the cross-support row-tail bound (12), give the first term of (19). The deterministic trace bound (14) gives the second. Under the mesh assumptions of (17), this norm is also smaller than every fixed power of the mesh for each fixed finite \(p\). The unperturbed first scores \(Q_h\), which have a different scaling obstruction, are not made small by this argument.

## 5. Consequence and remaining analytic task

With \(k=\theta h\), the physical susceptibility in (4) is a nonnegative reflection norm. Equation (16) represents it, up to an explicitly negligible separated correction, by a covariance of the exact auxiliary scores. Equation (10) represents the mixed response exactly by the same physical packet conditioned on \(\phi\).

This identifies a concrete route to the non-Gaussian certificate: bound the cross-reflection anisotropic susceptibility and prove a local pair-difference response of order at least \(s^3\), with the required normalization and approximation order. The contact estimate removes a representation error from those tests; it supplies neither bound for the remaining physical covariance.

In particular, exponential decay of \(C\) is not exponential decay of critical spin correlations. It cannot bound \(\operatorname{Cov}(S_h,S_k)\) or its local fusion coefficient. Moreover, \(Q_h\) itself has inverse-kernel tails crossing the reflection plane. It cannot be inserted into the lattice reflection-positivity argument solely by calling it local. The exact physical identity (9), or a separately justified positive-half truncation, must supply the positive form. The present argument uses (9).

These estimates leave the original stress mixing, trace normalization, Ward residuals, full scalar limit and non-Gaussian theorem unresolved. They provide an exact identification and error bound for a smaller set of quantities whose future control would have a clear consequence.
