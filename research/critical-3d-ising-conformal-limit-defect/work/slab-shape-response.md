# Weak shape response of a growing physical slab

Research date: 2026-10-08. A weak geometric source on a long straight-twist segment becomes invisible to an entire growing physical slab around its midpoint. The slab may have thickness \(o(N/\log N)\) when the source amplitude is of order \(\sqrt{\log N/N}\); at fixed central-limit amplitude it may have any thickness \(o(N)\). Total variation and both relative entropies vanish, and affinity tends to one. The proof controls the two physical boundary projections and retains all spin orientations.

This extends the single-plane result in [segment-moderate-amplitude.md](segment-moderate-amplitude.md). It also gives a response theorem for two arbitrary nonnegative profiles outside a slab, with independently signed amplitudes. The separate [connected-profile theorem](../msg/separated-profile-response.md) treats the exact interaction free energy of two separated shape sources.

## Statement

Use the canonical straight critical twist state \(\mu_0\) and the centered folded rung energy

\[
a_k=\alpha_{q_k}-\mu_0(\alpha_{q_k}),\qquad
q_k=(0,1,k),\qquad \beta=\beta_c.
\]

Retain the constants

\[
\kappa=\pi^2/3-1,\qquad
b_E=8K_{\rm IR}\sqrt\kappa,\qquad
m=2N+1,\qquad L_N=2\beta b_E\sqrt m.
\tag{1}
\]

For integers \(N\ge1\) and \(0\le h<N\), put

\[
p=2h+1,\qquad n=N-h,\qquad \rho=\frac pm.
\tag{2}
\]

The complete observed physical slab is

\[
\mathscr S_h=\sigma\{\omega_{x,y,z}:|z|\le h\}.
\]

Let \(P_{N,h,t}\) be its marginal under the finite geometric tilt

\[
\frac{d\mu_{N,t}}{d\mu_0}
=\frac{\exp(tB_N/L_N)}{M_N(t/L_N)},
\qquad
B_N=2\beta\sum_{k=-N}^Na_k,
\tag{3}
\]

and let \(P_{0,h}\) be the unperturbed slab law. For \(0\le t/L_N\le1\), the indicated rungs change from \(-\beta\) to \(-\beta+2\beta t/L_N\). Define

\[
\overline r_N=\frac{1+\log(2N)}{4\kappa m},
\qquad
R_N=\log\frac1{\overline r_N},
\qquad
\Delta_N=\frac{2H_m-1}{\sqrt{\kappa m}},
\tag{4}
\]

where \(H_m=\sum_{j=1}^m j^{-1}\). Here \(0<\overline r_N<1\), \(R_N=\log N-\log\log N+O(1)\), and \(R_N\Delta_N^2\to0\).

**Theorem.** Fix \(0<c<1/\sqrt2\), and let \(h=h_N\) satisfy

\[
\rho_NR_N\longrightarrow0,
\qquad\text{equivalently}\qquad
h_N=o(N/\log N).
\tag{5}
\]

Then, uniformly for \(|t|\le c\sqrt{R_N}\),

\[
\operatorname{TV}(P_{N,h_N,t},P_{0,h_N})\longrightarrow0,
\qquad
\mathcal A(P_{N,h_N,t},P_{0,h_N})\longrightarrow1,
\tag{6}
\]

\[
\operatorname{Ent}(P_{N,h_N,t}\mid P_{0,h_N})
+\operatorname{Ent}(P_{0,h_N}\mid P_{N,h_N,t})
\longrightarrow0.
\tag{7}
\]

For every \(0<\gamma<(1-\sqrt2c)/2\), the following explicit rates hold uniformly in that interval:

\[
\operatorname{TV}(P_{N,h_N,t},P_{0,h_N})
\le C_{c,\gamma}
\left(\sqrt{\rho_NR_N}+\overline r_N^\gamma\right),
\tag{8}
\]

\[
1-\mathcal A(P_{N,h_N,t},P_{0,h_N})
\le C_{c,\gamma}
\left(\rho_NR_N+\overline r_N^{2\gamma}\right),
\tag{9}
\]

\[
\operatorname{Ent}(P_{N,h_N,t}\mid P_{0,h_N})
+\operatorname{Ent}(P_{0,h_N}\mid P_{N,h_N,t})
\le C_{c,\gamma}
\left(\rho_NR_N+\overline r_N^\gamma\right).
\tag{10}
\]

The constants may depend on the fixed model constants. At a fixed compact normalized amplitude \(|t|\le T\), it is enough that \(h_N=o(N)\). For every \(0<\gamma<1/2\), (8)–(10) then hold with \(\rho_NR_N\) replaced by \(\rho_N\), and a constant depending on \(T,\gamma\).

The amplitudes in (3) still vanish as lattice coupling changes. These are sufficient quantitative regimes, not an assertion that their endpoints are optimal. A unit-strength long-segment deformation near the slab and the two entire translated straight-line states remain outside the theorem.

## Boundary projection for two outside profiles

First consider arbitrary finite nonnegative rung profiles \(w^+,w^-\), supported respectively in \(z>h\) and \(z<-h\). Their amplitudes may have either sign independently. Write their positive exponential weights as \(F_+,F_-\), each centered in its exponent using the base state, and let

\[
m_\pm=\mathbb E F_\pm,\qquad
\varepsilon_\pm=
\operatorname{Cov}(F_\pm,F_\pm\circ\vartheta_{\pm h}),
\tag{11}
\]

where \(\vartheta_b:z\mapsto2b-z\). Suppose upper bounds on \(\varepsilon_\pm\) have been proved uniformly on the finite transverse square strips. Centering ensures \(m_\pm\ge1\).

On each such strip, the physical slice process is a stationary reversible finite-state Markov chain. Conditional on its complete slab, the two outside half-lines are independent. Thus the slab density under the outside-source tilt is exactly

\[
\frac{g_+(S_h)g_-(S_{-h})}
{\mathbb E[g_+(S_h)g_-(S_{-h})]},
\qquad
g_\pm=\mathbb E[F_\pm\mid S_{\pm h}].
\tag{12}
\]

The existing physical site reflection-positive theorem, or the finite-strip conditional-half-line identity, gives

\[
\operatorname{Var}(g_\pm)\le\varepsilon_\pm.
\tag{13}
\]

No monotonicity of \(g_\pm\) as physical spin functions is needed.

Here is the elementary estimate that combines the two boundaries. For \(U,V\ge0\) with \(\mathbb EU=\mathbb EV=1\), let \(Q\) have density \(UV/\mathbb E(UV)\) relative to \(P\), and suppose \(\mathbb E(UV)>0\). Put

\[
a=\operatorname{Var}U,\qquad b=\operatorname{Var}V.
\]

Since \(\sqrt{UV}\) lies between \(U,V\),

\[
(\sqrt{UV}-1)^2\le(U-1)^2+(V-1)^2.
\]

Projection of the constant function onto the span of \(\sqrt{UV}\) in \(L^2(P)\) gives

\[
1-\mathcal A(Q,P)^2
=\min_{\lambda\in\mathbb R}
\mathbb E(\lambda\sqrt{UV}-1)^2
\le a+b.
\tag{14}
\]

Consequently,

\[
\operatorname{TV}(Q,P)\le\sqrt{a+b},
\qquad
1-\mathcal A(Q,P)\le a+b.
\tag{15}
\]

If \(\mathbb E(UV)\ge1\), the latter improves to \((a+b)/2\). Indeed, writing \(Z=\mathbb E(UV)\), the same pointwise bound gives

\[
\mathcal A(Q,P)
\ge\frac{Z+1-a-b}{2\sqrt Z}
\ge1-\frac{a+b}{2}.
\]

Apply this with \(U=g_+/m_+\), \(V=g_-/m_-\). For the corresponding physical slab law \(Q_h\),

\[
\boxed{\quad
\operatorname{TV}(Q_h,P_{0,h})
\le\sqrt{\frac{\varepsilon_+}{m_+^2}
+\frac{\varepsilon_-}{m_-^2}}
\le\sqrt{\varepsilon_++\varepsilon_-}.
\quad}
\tag{16}
\]

The general affinity deficit is at most the squared right side. If the two amplitudes have the same sign, allocation association gives \(\mathbb E(F_+F_-)\ge m_+m_-\), and the affinity deficit is at most \((\varepsilon_++\varepsilon_-)/2\).

To pass (16) to the canonical infinite state, first fix the two finite source profiles and a finite observed set \(D\) within the slab. Local convergence of the strip Gibbs probabilities passes the tilted \(D\)-marginal and its unperturbed counterpart to their actual limits. Total variation and affinity for that finite marginal inherit the strip bounds by data processing. Then exhaust the entire slab by increasing \(D\). Conditional likelihood martingales converge in \(L^1\), and their square roots converge in \(L^2\); the same bounds therefore hold for the complete physical slab. This argument does not assert (12) as an infinite-boundary Markov identity.

## A determinant bound for a nonnegative profile

The existing Gaussian bilinear comparison gives a convenient common estimate. For a nonnegative finite profile \(w\) on the rung row, put

\[
X_w=\frac1{b_E\sqrt m}\sum_jw_ja_j,
\qquad
T_w=\frac{K_J^{1/2}\operatorname{diag}(w)K_J^{1/2}}
{\sqrt{\mathcal B}\sqrt m},
\qquad
\mathcal B=4K_{\rm IR}^2\kappa,
\tag{17}
\]

where \(J\) is its support and \((K_J)_{ij}=2K_{\rm IR}/(1+|i-j|)\). Energy convex order and the symmetric vector moment comparison prove

\[
\mathbb E e^{sX_w}
\le\det(I-s^2T_w^2)^{-1/2},
\qquad |s|\|T_w\|<1.
\tag{18}
\]

Moreover,

\[
\operatorname{Tr}T_w^2\le\frac{\|w\|_2^2}{m},
\qquad
\|T_w\|
\le\frac{\|w\|_\infty(2H_{|J|}-1)}{\sqrt{\kappa m}}.
\tag{19}
\]

The row-sum estimate remains valid for a nonconsecutive support: ordered distinct integer sites have distances at least those of their ordered labels. Consequently, if \(|J|\le m\),

\[
\log\mathbb E e^{sX_w}
\le
\frac{s^2\|w\|_2^2/m}
{2(1-s^2\|w\|_\infty^2\Delta_N^2)}.
\tag{20}
\]

These statements hold for either sign of \(s\); they use symmetry only for the vector comparison, not for the energy sum.

For two increasing centered weighted sums \(X,Z\), the nonnegative Hoeffding kernel has mass \(r=\operatorname{Cov}(X,Z)\), and

\[
\operatorname{Cov}(e^{tX},e^{tZ})
=t^2\int e^{t(x+z)}K(x,z)\,dx\,dz.
\tag{21}
\]

For \(s>|t|>0\), use the anchor with the sign of \(t\). The upper bound

\[
\operatorname{Cov}(e^{sX},e^{sZ})
\le\mathbb E e^{s(X+Z)}
\tag{22}
\]

allows the determinant to be applied directly to the combined nonnegative profile. Hölder in the positive kernel measure then gives

\[
\operatorname{Cov}(e^{tX},e^{tZ})
\le
t^2r^{\,1-|t|/s}s^{-2|t|/s}
\left(\mathbb E e^{\operatorname{sgn}(t)s(X+Z)}\right)^{|t|/s}.
\tag{23}
\]

This direct joint estimate is sharper than applying Cauchy–Schwarz to the two exponential weights separately.

For example, if a profile lies at positive integer offsets \(j\ge d\) from a slab boundary, its normalized score and reflected score obey

\[
\operatorname{Cov}(X_w,X_w\circ\vartheta)
\le\frac1{16\kappa m}
\sum_{j,k}\frac{w_jw_k}{(j+k)^2}
\le\frac{\|w\|_1^2}{64\kappa m d^2}.
\]

Together with (19), (23), and (16), this is an explicit profile-and-distance bound for the full physical slab; it applies to two different exterior profiles and independent signs of their amplitudes.

## Uniform segment and central source

For the uniform segment in (3), separate

\[
X_+=\frac1{b_E\sqrt m}\sum_{k=h+1}^{N}a_k,\qquad
X_-=\frac1{b_E\sqrt m}\sum_{k=-N}^{-h-1}a_k,
\tag{24}
\]

\[
X=X_++X_-,
\qquad
Y=\frac1{b_E\sqrt m}\sum_{k=-h}^{h}a_k.
\tag{25}
\]

Thus \(B_N/L_N=X+Y\), and \(Y\) is measurable on the observed physical slab.

The endpoint energy estimate

\[
0\le\operatorname{Cov}(a_0,a_j)\le\frac{4K_{\rm IR}^2}{j^2},
\qquad j\ge1,
\tag{26}
\]

gives the boundary and central cross-covariance bounds

\[
\operatorname{Cov}(X_\pm,X_\pm\circ\vartheta_{\pm h})
\le\frac{\log(2n)}{16\kappa m}
\le\overline r_N,
\tag{27}
\]

\[
\operatorname{Cov}(X,Y)
\le\frac{1+\log(2N)}{8\kappa m},
\qquad
\operatorname{Cov}(X,2Y)\le\overline r_N.
\tag{28}
\]

For (28), the two slab boundaries contribute two adjacent-interval sums. Each is bounded using
\(\sum_{i=1}^{p}\sum_{j=1}^{n}(i+j-1)^{-2}\le H_{p+n-1}\le1+\log(2N)\).

The combined profiles in (27) have squared weight norm \(2n=m-p\) and maximum weight one. The pair \((X,Y)\) combines into the full uniform segment. The pair \((X,2Y)\) has squared weight norm \(m+3p\) and maximum weight two. Thus all three exponential covariances are bounded by the following single expression whenever \(s>|t|>0\) and \(2s\Delta_N<1\):

\[
E_{N,h}(t;s)=
t^2\overline r_N^{\,1-|t|/s}s^{-2|t|/s}
\exp\!\left[
\frac{|t|s(1+3\rho)}
{2(1-4s^2\Delta_N^2)}
\right].
\tag{29}
\]

Set \(E_{N,h}(0;s)=0\). In what follows abbreviate this bound by \(E\), and put

\[
v_1=\frac{t^2\rho}{2(1-t^2\Delta_N^2)},
\qquad
v_2=\frac{2t^2\rho}{1-4t^2\Delta_N^2}.
\tag{30}
\]

Let \(Q\) be the full physical slab law obtained by tilting only by \(e^{tX}\), and let \(P=P_{N,h,t}\). The boundary theorem gives

\[
d_Q:=\operatorname{TV}(Q,P_{0,h})\le\sqrt{2E},
\qquad
1-\mathcal A(Q,P_{0,h})\le E.
\tag{31}
\]

Here the two outside amplitudes have the same sign, so the sharper affinity bound applies.

For \(k=1,2\), define the exact connected log partition ratio

\[
\Gamma_k=
\log\mathbb E e^{tX+ktY}
-\log\mathbb E e^{tX}
-\log\mathbb E e^{ktY}.
\tag{32}
\]

Same-sign association, centering, and (29) imply

\[
0\le\Gamma_k\le E.
\tag{33}
\]

Indeed, the ratio inside the logarithm is \(1+\operatorname{Cov}(e^{tX},e^{ktY})/[\mathbb E e^{tX}\mathbb E e^{ktY}]\), whose denominator is at least one.

Since \(P/Q=e^{tY}/Q(e^{tY})\), (20), (30), and (33) give

\[
\log Q(e^{tY})\le v_1+E,
\qquad
\log Q(e^{2tY})\le v_2+E.
\tag{34}
\]

Association also gives \(Q(e^{tY/2})\ge\mathbb E e^{tY/2}\ge1\). Hence

\[
\operatorname{TV}(P,Q)\le\sqrt{v_1+E},
\qquad
1-\mathcal A(P,Q)\le\frac{v_1+E}{2}.
\tag{35}
\]

The total variation and Hellinger triangle inequalities now prove

\[
\boxed{\quad
\operatorname{TV}(P,P_{0,h})
\le\sqrt{2E}+\sqrt{v_1+E},
\qquad
1-\mathcal A(P,P_{0,h})\le v_1+3E.
\quad}
\tag{36}
\]

This central-source estimate uses its variance scale \(p/m\), rather than the square of its pointwise range.

## Entropy across the two boundaries

The entropy estimates require more than a total variation triangle inequality. Let

\[
R=\frac{dQ}{dP_{0,h}},
\qquad
C_2=\exp\!\left[\frac{2t^2}{1-4t^2\Delta_N^2}\right],
\qquad
0<\lambda<1.
\tag{37}
\]

Conditional Jensen and the determinant give \(\mathbb E_{P_{0,h}}R^2\le C_2\). Interpolation between \(L^1\) and \(L^2\) yields

\[
\mathbb E|R-1|^{1+\lambda}
\le(2d_Q)^{1-\lambda}(C_2-1)^\lambda
=:D_\lambda.
\tag{38}
\]

The scalar inequality
\(x^{1+\lambda}-1-(1+\lambda)(x-1)\le|x-1|^{1+\lambda}\), \(x\ge0\),
and \(\mathbb ER=1\) show

\[
\log\mathbb ER^{1+\lambda}\le\log(1+D_\lambda).
\tag{39}
\]

Moreover \(Q(e^{tY})\ge1\), again by same-sign association and centering. The order-two density-moment bound gives

\[
\operatorname{Ent}(P\mid Q)
\le\log\frac{Q(e^{2tY})}{Q(e^{tY})^2}
\le v_2+E.
\tag{40}
\]

The entropy variational inequality applied under \(Q\) to \(\lambda\log R\) gives the useful change-of-reference estimate

\[
\boxed{\quad
\operatorname{Ent}(P\mid P_{0,h})
\le(1+\lambda^{-1})(v_2+E)
+\lambda^{-1}\log(1+D_\lambda).
\quad}
\tag{41}
\]

For clarity, its exact starting identity is
\(\operatorname{Ent}(P\mid P_{0,h})
=\operatorname{Ent}(P\mid Q)+\mathbb E_P\log R\);
the variational inequality bounds the second term by
\(\lambda^{-1}\operatorname{Ent}(P\mid Q)
+\lambda^{-1}\log\mathbb E_{P_{0,h}}R^{1+\lambda}\).

The reverse direction has an exact identity because the base mean of \(Y\) is zero:

\[
\operatorname{Ent}(P_{0,h}\mid P)
=\operatorname{Ent}(P_{0,h}\mid Q)+\log Q(e^{tY}).
\tag{42}
\]

The previously proved conditional-density entropy estimate applies to the outside source as well. Write \(u_Q=|t|\|\mathbb E[X\mid\mathscr S_h]\|_2\), equivalently \(|t|\sqrt{I_{\rm out}}/L_N\) when \(I_{\rm out}\) is the Fisher information of the unnormalized exterior score. Then

\[
\operatorname{Ent}(P_{0,h}\mid Q)
\le d_Q\left[
1+\frac{t^2}{2(1-t^2\Delta_N^2)}\right]
+u_Q\sqrt{d_Q}.
\tag{43}
\]

There is a width-uniform bound

\[
u_Q\le |t|\sqrt{\overline r_N}.
\tag{44}
\]

To verify it, on a finite transverse strip the projected outside score is
\(2\beta\sum_{j=1}^{n}[K^ja(S_h)+K^ja(S_{-h})]\).
Each boundary term has variance at most
\(16\beta^2K_{\rm IR}^2\log(2n)\), by (26). The variance of their sum is at most
\(64\beta^2K_{\rm IR}^2\log(2n)\).
Multiplying by \(t^2/L_N^2\) proves (44). Pass finite observed sets and then the full slab by the same conditional-expectation argument used above.

Combining (34) and (42)–(44) yields the explicit reverse bound

\[
\boxed{\quad
\operatorname{Ent}(P_{0,h}\mid P)
\le v_1+E+
d_Q\left[1+\frac{t^2}{2(1-t^2\Delta_N^2)}\right]
+|t|\sqrt{\overline r_N d_Q}.
\quad}
\tag{45}
\]

All densities here are physical slab densities. At fixed \(N,h,t\), bounded sources make them strictly positive and all displayed entropies finite.

## Rate and slab window

Take \(s=\sqrt{2R_N}\). For sufficiently large \(N\), the determinant radius holds and \(s\ge1\). Uniformly for \(|t|\le c\sqrt{R_N}\), (29) gives

\[
E\le c^2R_Ne^{-\eta_N(c)R_N},
\qquad
\eta_N(c)=
1-\frac{c}{\sqrt2}
\left[1+\frac{1+3\rho_N}{1-8R_N\Delta_N^2}\right].
\tag{46}
\]

Under (5),
\(\eta_N(c)\to\eta:=1-\sqrt2c>0\).
Also \(v_1,v_2=O_c(\rho_NR_N)\). Equations (36) and (46) prove (8)–(9).

To make (38) vanish, choose

\[
0<\lambda<
\frac{\eta}{\eta+4c^2}.
\tag{47}
\]

Indeed,
\(d_Q\le\exp[-(\eta/2+o(1))R_N]\)
and
\(C_2\le\exp[(2c^2+o(1))R_N]\),
so

\[
D_\lambda
\le\exp\!\left[
-\left(\frac{(1-\lambda)\eta}{2}
-2\lambda c^2+o(1)\right)R_N
\right]\longrightarrow0.
\tag{48}
\]

For any \(\gamma<\eta/2\), \(\lambda\) can be chosen small enough that the strictly positive limiting exponent in (48) exceeds \(\gamma\). Equations (41) and (45) then prove (10). This avoids multiplying the central total variation error by the entire outside free-energy scale.

For a fixed compact amplitude \(|t|\le T\), the same anchor gives \(E\le T^2\exp[-R_N+O_T(\sqrt{R_N})]\), while \(C_2\) is bounded and \(v_1,v_2=O_T(\rho_N)\). The same interpolation, with \(\lambda\) chosen sufficiently small, proves the compact-amplitude assertion after (10).

For reference, the complete-slab Fisher information of the full unnormalized geometric source obeys

\[
I_{N,h}\le
8\beta^2p\chi_A
+128\beta^2K_{\rm IR}^2\log(2n),
\qquad
\chi_A=\sum_{j\in\mathbb Z}\operatorname{Cov}(a_0,a_j)<\infty.
\tag{49}
\]

The central score has variance at most \(4\beta^2p\chi_A\), and the outside projected score has the bound used in (44); applying \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\) proves (49). Thus the growing slab resolves its own length-proportional source fluctuations, with only a logarithmic contribution from its two exterior boundaries.

## Distant unit-strength segment

There is an all-amplitude consequence for actual finite shape changes. Fix any integer slab half-width \(h\ge0\). Put a block of \(L\ge1\) consecutive rungs on each side of the slab, each at minimum distance \(D\ge1\) from its nearer boundary, and flip all these rungs from \(-\beta\) to \(+\beta\). Let \(Q_{h,L,D}\) be the resulting complete physical-slab law. The two blocks may be farther from the boundaries than \(D\); no bound on \(h\) is imposed.

For either block, let \(S\) be its sum of centered allocation energies and \(F=e^{2\beta S}\). The reflected block is at site separation at least \(2D\), so

\[
\operatorname{Cov}(S,S\circ\vartheta)
\le\frac{K_{\rm IR}^2L^2}{D^2}.
\]

Since \(|S|\le2L\), the exact associated-pair covariance formula bounds the reflected exponential covariance by

\[
\operatorname{Cov}(F,F\circ\vartheta)
\le(2\beta)^2e^{8\beta L}
\operatorname{Cov}(S,S\circ\vartheta)
\le\frac{4\beta^2K_{\rm IR}^2L^2e^{8\beta L}}{D^2}.
\]

Apply (16) and its same-sign affinity refinement. The total source has oscillation \(8\beta L\); its conditional slab likelihood has log oscillation at most the same amount. The identity for symmetric entropy and the variation bound for a signed measure of mass zero therefore give

\[
\boxed{\begin{aligned}
\operatorname{TV}(Q_{h,L,D},P_{0,h})
&\le\frac{2\sqrt2\,\beta K_{\rm IR}L e^{4\beta L}}D,\\
1-\mathcal A(Q_{h,L,D},P_{0,h})
&\le\frac{4\beta^2K_{\rm IR}^2L^2e^{8\beta L}}{D^2},\\
\operatorname{Ent}(Q_{h,L,D}\mid P_{0,h})
+\operatorname{Ent}(P_{0,h}\mid Q_{h,L,D})
&\le8\beta L\,
\operatorname{TV}(Q_{h,L,D},P_{0,h}).
\end{aligned}}
\tag{50}
\]

For the last inequality, if \(R=dQ_{h,L,D}/dP_{0,h}\), then
\(\int\log R\,(dQ_{h,L,D}-dP_{0,h})
\le\operatorname{osc}(\log R)\operatorname{TV}(Q_{h,L,D},P_{0,h})\).

In particular, for every fixed \(\epsilon>0\), taking

\[
D\ge\exp[(4\beta+\epsilon)L]
\tag{51}
\]

makes the complete-slab total variation \(O(L e^{-\epsilon L})\), affinity deficit \(O(L^2e^{-2\epsilon L})\), and both entropies together \(O(L^2e^{-\epsilon L})\), uniformly in the slab thickness. These are literal unit-strength finite rung flips. Their distance from the observation region grows rapidly; this does not address unit-strength segments touching the observed slab or the entire translated straight line.

The subsequent [unit-strength localization theorem](unit-shift-localization.md) improves (50)–(51) to total variation \(O(L/D)\), affinity deficit \(O(L^2/D^2)\), and symmetric entropy \(O(L^3/D^2)\), using the normalized signed energy product comparison along the admissible coupling path. The [larger-amplitude midpoint theorem](finite-amplitude-slab-response.md) separately enlarges the one-sided softening window for a segment crossing the observed slab. The signed-amplitude determinant estimates above retain their stated scope.

## Scope and review

The boundary theorem (11)–(16) covers two finite nonnegative profiles with independent signs of their amplitudes. The uniform-segment theorem uses a common amplitude to control the central-to-outside connected partition ratios. No claim of association for an arbitrarily signed linear combination, or for mixed vector components, is made.

The proof uses the physical finite-strip Markov representation only before taking the transverse limit. It retains both folded spin orientations, observes the entire infinite transverse slab, and uses no infinite-boundary conditional independence assumption. It does not identify a continuum displacement field or settle the bulk conformal problem.

The independent [slab projection review](../msg/slab-projection-review.md) checks the two-boundary density, the product-affinity inequality, the width and observed-set limit passages, the determinant profiles, the central connected correction, and both entropy directions. The final [written-theorem review](../msg/slab-shape-response-review.md) checked all (1)–(51), including the uniform rates, Fisher constants, weighted reflection bound, and distant unit-strength corollary, and passed without a substantive correction. A separate reviewer independently checked the entropy and rate section.
