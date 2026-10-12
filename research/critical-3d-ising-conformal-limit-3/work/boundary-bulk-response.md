# Signed image comparison and the remaining bulk correction

Date: 2026-10-12, from batch baseline 370ae505. A reflected-interface interpolation gives an exact covariance comparison for every signed source in the actual critical free half-space. It strengthens the inherited positive-test image lower bound to a matrix inequality and represents its difference by a nonnegative response integral. Consequently, on \(A_c>0\), every Gaussian free-half-space covariance tangent decomposes into the Dirichlet Gaussian free field and an independent Gaussian random function in \(L^2_{\mathrm{loc}}\).

The additional random function is not shown to vanish. An explicit inverse-square Green kernel satisfies the available Gaussian, trace, symmetry, and comparison constraints while retaining such a correction. It isolates the need for a native interior massless identity or a bound on the full interface response. A separate consequence of the new free-surface estimate improves the original plane predictor's influence energy to \(o(1)\) on each compact macroscopic patch.

## Actual reflected interface

Let \(V_+=\{1,\ldots,L\}\times[-M,M]^2\) be a finite induced box, with free Ising couplings \(\beta\ge0\). Reflect it by

\[
\vartheta(x_1,z)=(1-x_1,z),\qquad V_-=\vartheta V_+.
\tag{1}
\]

Write \(b+=(1,b)\), \(b-=(0,b)\) for matched sites on the two boundary faces. On \(V=V_+\cup V_-\), retain all internal couplings and give every crossing edge \(\{b+,b-\}\) the common coupling \(q\in[0,\beta]\). This is the normalized actual law

\[
d\mu_q=\frac{\exp\{q\sum_b\sigma_{b+}\sigma_{b-}\}}
{E_{\mu_0}\exp\{q\sum_b\sigma_{b+}\sigma_{b-}\}}\,d\mu_0,
\qquad
\mu_0=\mu_{V_+}^{\mathrm f}\otimes\mu_{V_-}^{\mathrm f}.
\tag{2}
\]

At \(q=\beta\), it is the ordinary free law on the combined box. Take any real coefficients \(w_x\), without a sign restriction, and set

\[
U^+=\sum_{x\in V_+}w_x\sigma_x,\qquad
U^-=\sum_{x\in V_+}w_x\sigma_{\vartheta x},
\qquad A=U^+-U^-,
\qquad S(q)=\tfrac12 E_q A^2.
\tag{3}
\]

Let \(d_q=-\kappa_{4,q}\). The fixed marked-pair matrix inequality used in [native inverse response](native-scale-comparison.md#exact-inverse-response) says

\[
\bigl(d_q(x,y,u,v)\bigr)_{x,y\in V}\succeq0
\qquad\text{for each fixed pair }u,v.
\tag{4}
\]

Its justification is particularly relevant for the signed source here: [Ding–Song–Sun, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1) makes the covariance of the marked spins \(u,v\) maximal at the zero external-field vector. The Hessian at that maximum is \(\kappa_4(x,y,u,v)\), hence is negative semidefinite. This does not assert positive semidefiniteness after arbitrary grouping of four indices into two pairs.

Reflection symmetry gives

\[
F_b(q):=E_q[U^+\sigma_{b+}]-E_q[U^+\sigma_{b-}],
\qquad
E_q[A\sigma_{b+}]=F_b(q),\quad
E_q[A\sigma_{b-}]=-F_b(q).
\tag{5}
\]

Differentiate the normalized expectation in (2). The fourth-moment identity yields

\[
\begin{aligned}
2S'(q)
&=\sum_b\operatorname{Cov}_q(A^2,\sigma_{b+}\sigma_{b-})\\
&=-2\sum_b F_b(q)^2-\sum_b d_q(A,A,b+,b-).
\end{aligned}
\tag{6}
\]

Each last summand is nonnegative by (4). Therefore

\[
\boxed{
-S'(q)=\sum_bF_b(q)^2
+\tfrac12\sum_b d_q(A,A,b+,b-)\ge0.
}
\tag{7}
\]

There is no source normalizer omitted in this derivative, no Gaussian approximation, and no restriction to nonnegative \(w\).

At the endpoints,

\[
S(0)=\operatorname{Var}_{V_+}^{\mathrm f}(U^+),\qquad
S(\beta)=\operatorname{Var}_{V}^{\mathrm f}(U^+)
-\operatorname{Cov}_{V}^{\mathrm f}(U^+,U^-).
\tag{8}
\]

Thus the matrix on \(V_+\)

\[
R_V(x,y)=G_{V_+}^{\mathrm f}(x,y)
-G_V^{\mathrm f}(x,y)+G_V^{\mathrm f}(x,\vartheta y)
\tag{9}
\]

is positive semidefinite. Its quadratic form has the exact remainder

\[
\boxed{
w^{\mathsf T}R_Vw
=\int_0^\beta
\left[
\sum_bF_b(q)^2+
\tfrac12\sum_b d_q(A,A,b+,b-)
\right]\,dq.
}
\tag{10}
\]

The diagonal is especially simple:

\[
R_V(x,x)=G_V^{\mathrm f}(x,\vartheta x).
\tag{11}
\]

Both same-site covariances subtracted in (9) equal one.

## Critical half-space passage

Now set \(\beta=\beta_c\), keep a finite source fixed, and exhaust the two half-spaces by reflected free boxes. Each two-point function at the endpoints converges to its canonical free limit. The cone of positive semidefinite finite matrices is closed, so

\[
\boxed{
R_H(x,y):=G_H^{\mathrm f}(x,y)-G_c(x-y)+G_c(x-\vartheta y)
\succeq0
}
\tag{12}
\]

as a kernel on \(H=\{x_1\ge1\}\). In particular every signed finitely supported source satisfies

\[
\operatorname{Var}_{H}^{\mathrm f}(U)
\ge
\operatorname{Var}_{\mu_c}(U)
-\operatorname{Cov}_{\mu_c}(U,U\circ\vartheta).
\tag{13}
\]

This is stronger in scope than the positive-test lower comparison inherited from the [image argument](../../critical-3d-ising-conformal-limit/work/coulomb-boundary-saturation.md).

For the remainder identity, retain the exhaustion outside the integral:

\[
w^{\mathsf T}R_Hw
=\lim_{V\uparrow\mathbb Z^3}
\int_0^{\beta_c}
\left[
\sum_{b\in\partial V_+}F_{V,b}(q)^2+
\tfrac12\sum_{b\in\partial V_+}d_{V,q}(A,A,b+,b-)
\right]\,dq.
\tag{14}
\]

Here \(\partial V_+\) denotes only the face paired across the reflection plane. No interchange of an infinite-plane sum, a coupling derivative, and a thermodynamic limit is claimed. The finite normalized identity proves the displayed limit from its convergent endpoints.

Positive semidefiniteness and (11) give the further pointwise control

\[
|R_H(x,y)|^2
\le G_c(x-\vartheta x)G_c(y-\vartheta y).
\tag{15}
\]

## Gaussian bulk decomposition

Consider the classical free-half-space field

\[
X_N^{\mathrm f}(f)=N^{-5/2}\sum_{x\in H}f(x/N)\sigma_x,
\qquad f\in C_c^\infty(\{t>0\}).
\tag{16}
\]

The [classical full-space theorem](classical-field-limit.md) identifies its full-space comparison covariance, and the raw Wick comparison recorded in [the deletion response](deletion-weighted-response.md#relation-to-the-deletion-weighted-source) makes every covariance tangent of the free field Gaussian. Take any such tangent on \(A_c>0\). The full-space and reflected terms in (12) converge to

\[
C_D(x,y)=A_c
\left(\frac1{|x-y|}-\frac1{|x-\vartheta_0y|}\right),
\qquad
\vartheta_0(s,z)=(-s,z).
\tag{17}
\]

The lattice reflection displacement of one spacing disappears in this limit. Equation (12) proves that the free covariance has the form

\[
\boxed{C_{\mathrm f}=C_D+R,\qquad R\succeq0.}
\tag{18}
\]

The remainder is locally a trace-class covariance, a stronger conclusion than positivity alone. To see this, represent its lattice kernel on cells of volume \(N^{-3}\) by

\[
\mathcal R_N(u,v)=N R_H(x,y)
\quad\text{when }u\text{ and }v\text{ belong to the cells of }x/N,y/N.
\tag{19}
\]

For a compact box \(K\subset\{t>0\}\), the associated finite-rank integral operator on \(L^2(K)\) is positive. Its trace is the integral of its diagonal. Equations (11) and \(|x|G_c(x)\to A_c\) imply

\[
\limsup_{N\to\infty}\operatorname{Tr}_{L^2(K)}\mathcal R_N
\le\frac{A_c}{2}\int_K\frac{dx}{x_1}.
\tag{20}
\]

The pointwise infrared bound and (15) uniformly bound the kernels on such boxes. Hence their smooth-test covariance limit extends to a positive operator on \(L^2(K)\). Lower semicontinuity of the positive trace, tested first on finite orthonormal families, gives

\[
\boxed{
\operatorname{Tr}_{L^2(K)}R
\le\frac{A_c}{2}\int_K\frac{dx}{x_1}<\infty.
}
\tag{21}
\]

These compatible local covariance operators define a centered Gaussian random function \(Z\in L^2_{\mathrm{loc}}(\{t>0\})\), with \(E\|Z\|_{L^2(K)}^2=\operatorname{Tr}_{L^2(K)}R\). Since both limiting laws are Gaussian, (18) gives the realization

\[
\boxed{
X^{\mathrm f}\ \stackrel{\mathrm{law}}=\ X_D+Z,
\qquad X_D\ \text{and }Z\ \text{independent}.
}
\tag{22}
\]

This is a statement about every free covariance tangent, not uniqueness of that tangent. On \(A_c=0\), free-field domination already makes both fields zero at this normalization.

Equations (14) and (22) describe the same unresolved quantity in native and continuum terms. Dirichlet identification requires the nonnegative remainder in (14) to vanish at the classical source scale, equivalently \(R=0\). The free trace estimate \(\chi_\partial(N)=o(N)\) controls a weak interface and the boundary potential budget, but it has not paid the entire coupling interval \([0,\beta_c]\) in (14).

## Original predictor influence

There is a separate actual-state gain from combining the new potential budget with [surface influence, equations SI8–SI21](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/surface-influence.md). Use the site reflection plane \(P=\{x_1=0\}\) in this paragraph. For a smooth classical source supported a positive macroscopic distance above \(P\), let

\[
M_N(f)=E_{\mu_c}[X_N(f)\mid\sigma_P].
\tag{23}
\]

Write \(D_z\) for the full difference between fixing the plane spin at \((0,z)\) to \(+1\) and to \(-1\), keeping the other plane spins fixed. Choose a smooth nonnegative envelope \(F\ge|f|\) with the same separation from the plane, and put

\[
d_z=D_zM_N(F),\qquad
F_N^{\mathrm f}(z)=E_H^{\mathrm f}[X_N(F)\sigma_{(1,z)}].
\tag{24}
\]

The imported one-site field calculation and DSS boundary influence bound give

\[
0\le |D_zM_N(f)|\le d_z\le C F_N^{\mathrm f}(z),
\qquad
E_\pi d_z\le C J_N(z),
\tag{25}
\]

where \(\pi\) is the original plane marginal and the exact original-boundary average is

\[
J_N(z)=E_{\mu_c}
\left[X_N(F)(\sigma_{(1,z)}-\sigma_{(-1,z)})\right]\ge0.
\tag{26}
\]

The original law \(\pi\) is essential in this identity. Reindexing the two source sums gives

\[
J_N(z)=N^{-5/2}\sum_{(n,w)}
\left[F((n+1)/N,w/N)-F((n-1)/N,w/N)\right]G_c(n,w-z).
\tag{27}
\]

The bracket is \(O(N^{-1})\); its support remains separated from the plane. The infrared bound therefore gives \(J_N(z)\le C_{F,L}N^{-3/2}\) uniformly on \(|z|\le LN\), without differentiating the unknown lattice two-point error.

The actual free potential estimate in [deletion response, equation (31)](deletion-weighted-response.md#passage-to-the-free-half-space-and-potential-square) applies to each such patch:

\[
\mathcal B_{N,L}:=\sum_{|z|\le LN}F_N^{\mathrm f}(z)^2=o(N).
\tag{28}
\]

Using \(d_z^2\le C F_N^{\mathrm f}(z)d_z\) and then Cauchy–Schwarz proves

\[
\boxed{
E_\pi\sum_{|z|\le LN}|D_zM_N(f)|^2
\le C_{F,L}\sqrt{\frac{\mathcal B_{N,L}}N}
\longrightarrow0.
}
\tag{29}
\]

In particular the plane heat-bath Dirichlet energy restricted to this patch tends to zero. At the classical exponent, the imported bulk-only estimate gave only \(O(1)\) on a patch. Equation (29) supplies the strict improvement. It does not establish full-plane summability, a plane spectral gap, or transfer from the original plane measure to the rare deletion law.

## An explicit nonzero correction

The remaining \(Z\) cannot be removed merely by combining Gaussianity with a vanishing boundary trace. For a precise obstruction, work in the continuum half-space \(H=\{(t,z):t>0,\ z\in\mathbb R^2\}\). Fix \(0<\nu<1/2\) and take the Friedrichs realization

\[
L_\nu=-\Delta+\frac{\nu^2-\tfrac14}{t^2}.
\tag{30}
\]

Hardy's inequality makes this operator nonnegative. Its Green kernel is

\[
K_\nu(x,y)=
\frac{e^{-\nu r(x,y)}}{4\pi\sqrt{ts}\sinh r(x,y)},
\qquad
\cosh r(x,y)=1+\frac{|x-y|^2}{2ts},
\quad x=(t,z),\ y=(s,w).
\tag{31}
\]

Indeed

\[
L_\nu(t^{-1/2}v)
=t^{-5/2}(-\Delta_{\mathbb H^3}-1+\nu^2)v.
\tag{32}
\]

Conjugating the hyperbolic Green kernel gives (31); the primary kernel formula is [Dereziński–Gaß–Ruba, equations (1.1) and (3.28)](https://arxiv.org/html/2403.17583v2#S3.SS2). The following comparison and trace properties are direct consequences of the displayed formula.

At \(\nu=1/2\), \(K_{1/2}=G_D\), with full-space normalization \(G_{\mathbb R^3}(x-y)=1/(4\pi|x-y|)\). For \(0<\nu<1/2\),

\[
G_D(x,y)<K_\nu(x,y)<G_{\mathbb R^3}(x-y),\qquad
\frac{K_\nu(x,y)}{G_{\mathbb R^3}(x-y)}
=\frac{e^{-\nu r}}{\cosh(r/2)}.
\tag{33}
\]

The difference \(K_\nu-G_D\) is positive semidefinite by Friedrichs form resolvent order. The upper comparison in (33) is pointwise; no upper Loewner order is needed or asserted. Multiplying by \(4\pi A_c\) gives the normalization in (17). Its locally finite remainder has diagonal

\[
4\pi A_c(K_\nu-G_D)(x,x)
=\frac{A_c(\tfrac12-\nu)}{t},
\tag{34}
\]

which obeys the native trace bound (21).

The kernel has degree \(-1\) scaling, tangential translation and rotation symmetry, and full-space local recovery when both heights tend to infinity with their displacement fixed. Moving the half-space boundary outward decreases \(r\) while fixing \(|x-y|\), so (33) also proves the corresponding pointwise domain monotonicity.

It is reflection positive in each tangential direction. Write \(L_\nu=-\partial_{z_1}^2+A_\nu\), where \(A_\nu\ge0\) by the same Hardy inequality. The spectral representation of its inverse in the \(z_1\) coordinate is \(e^{-|z_1-z_1'|\sqrt{A_\nu}}/(2\sqrt{A_\nu})\), and hence gives the positive reflected form. If necessary this is first applied with a positive spectral regularization and then passed to its limit.

The boundary trace vanishes quantitatively. Polar integration with \(|z|=2\varepsilon\sinh(r/2)\) gives

\[
\int_{\mathbb R^2}K_\nu((\varepsilon,0),(\varepsilon,z))\,dz
=\frac{\varepsilon}{2\nu}.
\tag{35}
\]

Thus for every tangential \(h\in L^2\), the plane trace variance is at most \(\varepsilon\|h\|_2^2/(2\nu)\). Nevertheless, away from the diagonal,

\[
\Delta_xK_\nu(x,y)=
\frac{\nu^2-\tfrac14}{t^2}K_\nu(x,y)\ne0.
\tag{36}
\]

This family is not claimed to arise from the native Ising model. It shows that Gaussianity, the covariance sandwich, a positive locally square-integrable correction, zero trace, half-space symmetry, scaling, tangential reflection positivity, and bulk recovery still leave an interior inverse-square potential possible. A native argument must exclude that possibility rather than infer harmonicity from those properties alone.

The proved additions are the signed matrix comparison and exact positive interface remainder, its \(L^2_{\mathrm{loc}}\) Gaussian correction interpretation, and the compact-patch influence estimate (29). The actual remainder is not yet zero; the free/full scalar response and the requested non-Gaussian conformal limit remain unresolved.
