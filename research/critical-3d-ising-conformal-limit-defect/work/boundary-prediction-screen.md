# An averaged spatial bound for prediction and deletion

Research date: 2026-10-08. Under the original four-profile critical stopping-record law, the actual vacuum deletion loss at a response edge satisfies
\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le C\min\left\{1,\frac1{m_R(1+d_R(e))}\right\}.
}
\tag{1}
\]
The optimized nonlinear prediction cost has the same summed bound. A nonlinear spin screen and connected-core geometry supply this estimate without a core-cardinality moment. It gives a deterministic spatial budget in the actual critical entropy certificate and vanishing mean cost per edge at distance \(R^2/\log R\). A positive source-scale fourth deficit remains open.

## Fixed law and cost

Retain the original nonzero nonnegative smooth profiles \(f_i\), with separated compact supports, their weights \(w_{i,R}(x)=b_Rf_i(x/R)\), \(b_R>0\), and the prescribed homogeneous three-dimensional nearest-neighbor critical free state. Choose fixed \(C_0\ge1\) so their physical supports lie in \(\{x:\|x\|_\infty<C_0\}\), and set
\[
S_R=\left\{x:\sum_iw_{i,R}(x)>0\right\},\qquad
m_R=\min_{\|z\|_\infty\le2C_0R}G_c(0,z),
\quad d_R(z)=\operatorname{dist}_\infty(z,S_R),
\quad d_R(e)=\min_{z\in e}d_R(z).
\]
Take scales with nonempty lattice source supports. The [actual charge-stopping record](charge-stopping-core.md) has law \(\zeta_0\), queried edges \(F\), connected active core \(A\), and \(U=V(F)\). It satisfies
\[
\{x_1,x_2,x_3,x_4\}\subseteq A\subseteq K,
\qquad U\subseteq\mathcal N_1(A),
\]
where \(K\) has the accepted original critical collision-component law.

Write
\[
t_c=\tanh\beta_c,\qquad a_c=\frac{t_c}{1-t_c^2},
\qquad m_*=\frac{2t_c}{1+t_c}.
\]
For a deterministic complete record, let \(G_{c,F}\) be the critical covariance after deleting its finite edge set \(F\). The actual baseline vacuum mean loss at \(e=xy\) is
\[
\mathcal M_e(F)=
\begin{cases}
2a_c[G_c(x,y)-G_{c,F}(x,y)],&e\notin F,\\
2a_c[G_c(x,y)-t_c],&e\in F,
\end{cases}
\qquad 0\le\mathcal M_e(F)\le m_*.
\tag{2}
\]
For finite \(W\), put \(\mathcal M_W(0,F)=\sum_{e\in W}\mathcal M_e(F)\), and retain the [optimized prediction cost](boundary-prediction-deletion.md#improved-critical-stopping-cost) \(\mathfrak C_W^{\mathrm{pred}}(U)\).

## Nonlinear prediction screen

Choose fixed \(K_*\ge1\) with \(G_c(x,y)\le K_* /(1+\|x-y\|_\infty)\). For a finite nonempty observed set \(B\) and \(x,y\notin B\), define
\[
P_B^c(x,y)=\operatorname{Cov}_c\!\left(
\mathbb E_c[\sigma_x\mid\sigma_B],
\mathbb E_c[\sigma_y\mid\sigma_B]\right).
\]
The credited [reflected spin screen](../../critical-3d-ising-conformal-limit/work/reflected-current-screen.md#critical-state-passage), equation (18), gives for integer \(d\ge1\) and \(\Lambda_d(x)=\{z:\|z-x\|_\infty<d\}\)
\[
\operatorname{Var}_c\!\left(
\mathbb E_c[\sigma_x\mid\sigma_{\Lambda_d(x)^c}]\right)
\le2\sum_{i=1}^3\sum_{\varepsilon=\pm1}G_c(x,x+2\varepsilon d e_i)
\le\frac{12K_*}{1+2d}.
\tag{3}
\]
This critical-state input is pinned to revision `7e253eb`, proof blob `0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706`. It has no white-tangent hypothesis.

If \(d_x=\operatorname{dist}_\infty(x,B)\ge1\), then \(B\subseteq\Lambda_{d_x}(x)^c\). The tower property and \(L^2\) contraction give
\[
P_B^c(x,x)\le v(d_x),\qquad
v(d)=\min\{1,12K_* /(1+2d)\}.
\]
The predictor covariance matrix is positive semidefinite. Combining Cauchy–Schwarz with the accepted entrywise bounds gives
\[
0\le P_B^c(x,y)
\le\min\{G_c(x,y),\sqrt{v(d_x)v(d_y)}\}.
\tag{4}
\]
In particular, for an exterior response edge and \(d_e(B)=\min_{z\in e}\operatorname{dist}_\infty(z,B)\), one has \(P_B^c(x,y)\le12K_* /(1+2d_e(B))\). The estimate has no factor depending on \(|B|\).

For \(e\cap U=\varnothing\), restoring the vertices \(U\) shows \(G_{c,F}(x,y)\ge G_{c,\setminus U}(x,y)\). The accepted nonlinear deletion inequality bounds the resulting loss by \(P_U^c(x,y)\). For edges meeting \(U\), use \(m_*\). With \(c=24a_cK_*\), this proves
\[
\mathcal M_e(F)\le f(d_e(U)),\qquad
f(j)=\min\left\{m_*,\frac c{1+2j}\right\}.
\tag{5}
\]
Define \(\mathcal I_W(U)=\sum_{e\in W}f(d_e(U))\). Both available costs then bound the same mean:
\[
\mathcal M_W(0,F)
\le\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
\le m_*|W|.
\tag{6}
\]

## Connected-core average

The accepted [point-occupation estimate](four-charge-flow.md#spatial-bond-response) gives
\[
\nu_{R,\mathrm{crit}}(z\in K)
\le\min\left\{1,\frac{4K_*^2}{m_R^2(1+d_R(z))^2}\right\}.
\tag{7}
\]
Fix \(e=\{x,y\}\), let \(D=d_R(e)>0\), and take an integer \(\ell\ge0\) with \(r=\ell+2\le D/2\). If \(d_e(U)\le\ell\), some point of \(A\) lies in the closed radius-\(r\) cube about \(x\). Each sampled source mark lies outside that cube. Connectedness forces an \(A\)-path to cross its boundary \(\Gamma_r(x)\), which has \(24r^2+2\) vertices. Every such vertex has source distance at least \(D-r\ge D/2\). Thus (7) and a union bound give
\[
\zeta_0(d_e(U)\le\ell)
\le\min\left\{1,\frac{C(\ell+2)^2}{m_R^2D^2}\right\},
\qquad \ell+2\le D/2.
\tag{8}
\]
The two added units allow a change of edge endpoint and the one-step neighborhood of \(A\).

Let \(\Delta f(j)=f(j)-f(j+1)\). Clipping only decreases successive differences, so \(0\le\Delta f(j)\le c/(j+1)^2\). Exact layer cake yields
\[
\mathbb E_{\zeta_0}f(d_e(U))
=\sum_{j\ge0}\Delta f(j)\zeta_0(d_e(U)\le j).
\]
For \(q=m_RD\ge16\), take \(h=\lfloor q/8\rfloor\). Since \(m_R\le1\), one has \(h+2\le D/2\), and (8) bounds all terms through \(h\). The remaining terms telescope, giving
\[
\mathbb E_{\zeta_0}f(d_e(U))
\le\frac{C(h+1)}{q^2}+f(h+1)\le C/q.
\]
For \(q<16\), use \(f\le m_*\). Since \(m_R(1+D)=q+m_R\) and \(m_R\le1\), these two ranges give the bound in (1), including \(D=0\), and also bound the expectation of the stronger envelope in (5).

## Window and entropy

Put
\[
\mathcal B_R(W)=\sum_{e\in W}
\min\left\{1,\frac1{m_R(1+d_R(e))}\right\}.
\]
Finite summation bounds \(\mathbb E\mathcal I_W(U)\) by \(C\mathcal B_R(W)\). The old optimized prediction cost has the same averaged bound. Indeed, choosing its enclosing set to be \(U\) and applying (4) bounds it by \(\sum_{e\in W}g(d_e(U))\), where \(g(0)=m_*\) and \(g(j)=c/(1+2j)\) for \(j\ge1\). Since \(c\ge m_*\),
\[
g(j)\le(c/m_*)f(j),\qquad
\mathfrak C_W^{\mathrm{pred}}(U)\le(c/m_*)\mathcal I_W(U).
\]
This proves a constant-factor comparison; it does not prove the unit-factor inequality \(\mathfrak C_W^{\mathrm{pred}}\le\mathcal I_W\). Consequently
\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\mathcal M_W(0,F)
&\le\mathbb E_{\zeta_0}\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
\le C\mathcal B_R(W),\\
\mathbb E_{\zeta_0}\mathfrak C_W^{\mathrm{pred}}(U)
&\le C\mathcal B_R(W).
\end{aligned}
}
\tag{9}
\]
All these means also have the bound \(m_*|W|\).

For tangent cooling on the same finite window, retain
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\mathcal K(\tau)=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau),
\qquad \delta_0=-\partial_u\log D_u\big|_{u=0}.
\]
The [actual critical entropy identity](stopping-core-cost.md) and (9) give, for each finite \(\tau>0\),
\[
\boxed{
\delta_0\ge
\left[\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-C\mathcal B_R(W)\right]_+.
}
\tag{10}
\]
The source profiles, normalization, record law, and charged exploration rule all stay fixed. Only the baseline critical cost is estimated.

## Spatial scale and verification

For any finite nonempty window at source distance at least \(D_R\), its mean cost per edge is at most \(C\min\{1,[m_R(1+D_R)]^{-1}\}\), for either cost in (9). The accepted bound \(m_R\ge c_0R^{-2}\) gives \(O(R^{-\varepsilon})\) when \(D_R\ge R^{2+\varepsilon}\). The [credited logarithmic improvement](critical-component-tightness.md#result), \(R^2m_R/\log R\to\infty\), gives
\[
\sup_{e:\,d_R(e)\ge R^2/\log R}
\mathbb E_{\zeta_0}\mathcal M_e(F)\longrightarrow0,
\tag{11}
\]
and uniform vanishing of prediction cost per edge for finite windows at that distance. A growing window's total budget still carries its number of edges. No source-scale bound, core-size estimate, electrical-capacity identification, positivity of (10), or positive continuum fourth deficit follows here.

The subsequent [original-law occupation theorem](stopping-loss-occupation.md) strengthens the actual mean deletion-loss envelope to \(C\min\{1,[m_R(1+d_R(e))]^{-2}\}\). The optimized prediction cost keeps the inverse-distance estimate proved here. The occupation substitution by itself gives no positive full or refunded entropy bracket, and source-scale control remains open.

The [complete source proof](../msg/boundary-prediction-screen.md) and its [independent actual-file review](../msg/boundary-prediction-screen-review.md) pass the credited screen interface, fixed-record deletion, clipping, connected-core average, and critical entropy and scale consequences. The review records the development contribution and a second-reader check of the deletion and clipping formulas. Its [canonical addendum](../msg/boundary-prediction-screen-review.md#canonical-consolidation-addendum) passes this complete consolidation, its explicit domains, entropy reference, and uniform per-edge scope. No numerical experiment, navigation edit, peer-file edit, or commit was used.
