# A spatial screen for nonlinear boundary prediction

Research date: 2026-10-08. Prediction from a distant finite set of spins has an inverse-distance variance bound independent of the number of observed spins. Combined with the connected charged core and the accepted point-occupation estimate, this gives an explicit inverse-distance bound on the actual averaged stopping-record deletion mean and its optimized prediction cost under the four original profiles. Their finite-window sum supplies a deterministic budget in the critical entropy certificate. The comparison does not identify the old global prediction cost with a sum clipped separately at each edge.

## Accepted spin-screen input

Work in the prescribed nearest-neighbor critical free Ising state on \(\mathbb Z^3\), and choose the standing constant \(K_*\ge1\) so that
\[
G_c(x,y)\le\frac{K_*}{1+\|x-y\|_\infty}.
\]
For an integer \(d\ge1\), set
\[
\Lambda_d(x)=\{z:\|z-x\|_\infty<d\}.
\]
The credited [reflected spin screen, equation (18)](../../critical-3d-ising-conformal-limit/work/reflected-current-screen.md#critical-state-passage) bounds the variance of prediction of a nonnegative-coefficient linear spin target from the entire cube exterior. The input is pinned to repository revision 7e253eb, proof blob 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706. Its critical-state statement has no white-tangent hypothesis.

Take the one-spin target \(M=\sigma_x\) and translate the screen to this cube. The six images of \(x\) have displacements \(\pm2d e_i\). Hence
\[
\boxed{
\operatorname{Var}_c\!\left(
\mathbb E_c[\sigma_x\mid\sigma_{\Lambda_d(x)^c}]
\right)
\le2\sum_{i=1}^3\sum_{\varepsilon=\pm1}
G_c(x,x+2\varepsilon d e_i)
\le\frac{12K_*}{1+2d}.
}
\tag{PS1}
\]
Only this already established spin inequality is used below. Its exterior conditional expectation is an ordinary observable of the critical spin state; no infinite current component or exterior flow is introduced.

## Diagonal and mixed prediction

Let \(B\) be a finite nonempty deterministic vertex set, and retain the accepted nonlinear prediction kernel
\[
m_x^B=\mathbb E_c[\sigma_x\mid\sigma_B],
\qquad
P_B^c(x,y)=\operatorname{Cov}_c(m_x^B,m_y^B).
\]
For \(x\notin B\), put \(d_x=\operatorname{dist}_\infty(x,B)\ge1\). Since every vertex of \(B\) lies outside \(\Lambda_{d_x}(x)\), the tower property gives
\[
m_x^B=
\mathbb E_c\!\left[
\mathbb E_c[\sigma_x\mid\sigma_{\Lambda_{d_x}(x)^c}]
\,\middle|\,\sigma_B\right].
\]
Conditional expectation contracts the centered \(L^2\) norm. Combining this with (PS1) and \(\operatorname{Var}_c(\sigma_x)=1\) proves
\[
\boxed{
P_B^c(x,x)\le v(d_x),
\qquad
v(d)=\min\left\{1,\frac{12K_*}{1+2d}\right\}.
}
\tag{PS2}
\]
This estimate depends on distance to the observed set, not on its cardinality.

The covariance matrix of the predictors is positive semidefinite. Cauchy–Schwarz, together with the accepted entrywise bounds \(0\le P_B^c(x,y)\le G_c(x,y)\), therefore gives, for \(x,y\notin B\),
\[
\boxed{
0\le P_B^c(x,y)
\le\min\left\{
G_c(x,y),\sqrt{v(d_x)v(d_y)}
\right\}.
}
\tag{PS3}
\]
The case \(B=\varnothing\) is trivial, with \(P_B^c=0\). When \(x,y\) are endpoints of a nearest-neighbor edge and \(d_e(B)=\min\{d_x,d_y\}\), the convenient consequence is
\[
P_B^c(x,y)\le
\min\left\{G_c(x,y),1,
\frac{12K_*}{1+2d_e(B)}\right\}.
\tag{PS4}
\]
The accepted sequential deleted-domain bound may also be retained in this minimum. No inverse covariance matrix, monotonicity of \(P_B\) under graph deletion, or scaling of mixed-sign fields is used in (PS2)–(PS4).

## Actual deletion mean at one edge

Fix a complete actual critical stopping record \(\alpha\), with queried edges \(F\), exposed active core \(A\), and \(U=V(F)\). The accepted construction gives
\[
F\subseteq E(U),\qquad U\subseteq\mathcal N_1(A).
\]
All these sets are deterministic after the record is fixed. Write \(G_{c,F}\) for the critical covariance after deleting the finite edge set \(F\), retaining all vertices. This state is defined by a bounded positive local spin tilt.

Put
\[
t_c=\tanh\beta_c,\qquad
a_c=\frac{t_c}{1-t_c^2},\qquad
m_*=\frac{2t_c}{1+t_c}.
\]
The accepted vacuum degree formula identifies the actual mean loss at an edge \(e=xy\) as
\[
\mathcal M_e(F)=
\begin{cases}
2a_c\,[G_c(x,y)-G_{c,F}(x,y)],&e\notin F,\\
2a_c\,[G_c(x,y)-t_c],&e\in F.
\end{cases}
\tag{PS5}
\]
In the second case the deleted edge has no remaining degree contribution. The means are nonnegative, and every edge satisfies
\[
0\le\mathcal M_e(F)\le m_*.
\]
Indeed, the full mean is \(2a_c[G_c(x,y)-t_c]\le2a_c(1-t_c)=m_*\), while the remaining mean is nonnegative.

If \(e\cap U=\varnothing\), the edge is retained. The graph with \(F\) removed contains the induced complement of \(U\). GKS and the accepted nonlinear vertex-deletion inequality give
\[
\begin{aligned}
\mathcal M_e(F)
&\le2a_c\,[G_c(x,y)-G_{c,\setminus U}(x,y)]\\
&\le2a_cP_U^c(x,y)
\le\frac{24a_cK_*}{1+2d_e(U)},
\qquad
d_e(U)=\min_{z\in e}\operatorname{dist}_\infty(z,U).
\end{aligned}
\tag{PS6}
\]
Here \(G_{c,\setminus U}\) denotes the covariance after deleting the vertices \(U\), with both displayed endpoints outside that set.

For an edge meeting \(U\), use the bound \(m_*\). Since \(24a_cK_*\ge m_*\), both cases combine into
\[
\boxed{
0\le\mathcal M_e(F)
\le \min\left\{m_*,
\frac{24a_cK_*}{1+2d_e(U)}\right\}.
}
\tag{PS7}
\]
This is a bound on the actual mean loss, including retained edges incident to the queried set.

## Finite window and the clipping distinction

For a finite response window \(W\), define
\[
\mathcal I_W(U)=
\sum_{e\in W}
\min\left\{m_*,
\frac{24a_cK_*}{1+2d_e(U)}\right\}.
\tag{PS8}
\]
Summing (PS7) proves
\[
0\le\mathcal M_W(0,F)\le\mathcal I_W(U)\le m_*|W|.
\]
The bound is independent of a moment assumption on \(|A|\), \(|F|\), or \(|U|\).

Let \(\mathfrak C_W^{\mathrm{pred}}(U)\) be the previously established nonlinear prediction cost from [boundary-prediction-deletion.md](../work/boundary-prediction-deletion.md#improved-critical-stopping-cost). That cost is a global infimum over enclosing sets, with an untruncated sum over their exterior response edges. The new conclusion is
\[
\boxed{
0\le\mathcal M_W(0,F)
\le
\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
\le m_*|W|.
}
\tag{PS9}
\]
The separate clipping in (PS8) does not by itself prove
\(\mathfrak C_W^{\mathrm{pred}}(U)\le\mathcal I_W(U)\).
Equation (PS9) uses two valid upper bounds for the same actual deletion mean; it does not require that unsupported comparison.

There is also a safe distance bound on the old cost itself. Choosing its enclosing set to be \(D=U\), applying (PS4) on the boundary \(\partial_{\mathrm{in}}U\subseteq U\), and retaining its existing global bound gives
\[
\begin{aligned}
\mathfrak C_W^{\mathrm{pred}}(U)
\le\min\Bigg\{m_*|W|,\qquad
&m_*\,\#\{e\in W:e\cap U\ne\varnothing\}\\
&+24a_cK_*
\sum_{\substack{e\in W\\e\cap U=\varnothing}}
\frac1{1+2d_e(U)}
\Bigg\}.
\end{aligned}
\tag{PS10}
\]
This global clipping is different from clipping each exterior summand separately.

## Original mixed-law averaging

Retain the four original fixed nonnegative smooth separated profiles, their product endpoint weights, and their common normalization. Let \(\zeta_0\) be their actual critical stopping-record law. For the same finite response window and a finite tangent-cooling parameter \(\tau>0\), use the accepted quantities
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\mathcal K(\tau)=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau),\qquad
\delta_0=-\partial_u\log D_u\big|_{u=0}\ge0.
\]
The established actual critical entropy identity, followed by (PS9), gives
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-
\mathbb E_{\zeta_0}
\min\{\mathfrak C_W^{\mathrm{pred}}(V(F)),
\mathcal I_W(V(F))\}
\right]_+.
}
\tag{PS11}
\]
The expectation is finite because its integrand is bounded by \(m_*|W|\). Each comparison was proved for a fixed finite record before averaging; no independence between its geometry and the spin kernels is asserted or needed. The record entropy and the expectation use the same original critical law. No source profile or exploration rule changes.

For a concrete spatial consequence, let
\[
E_L=\{\operatorname{dist}_\infty(A,V(W))\ge L\},
\qquad L\in\mathbb N,\quad L\ge2.
\]
On this event, \(d_e(U)\ge L-1\) for every response edge, since \(U\subseteq\mathcal N_1(A)\). Hence
\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\!
\left[\mathcal M_W(0,F)\mathbf1_{E_L}\right]
&\le
|W|\min\left\{m_*,\frac{24a_cK_*}{2L-1}\right\}
\zeta_0(E_L).
\end{aligned}
}
\tag{PS12}
\]
The same right side bounds the expectation of the integrand in (PS11) restricted to \(E_L\). The bound holds without a core-cardinality factor. It can be combined with the accepted covering estimate by taking the pointwise minimum of their valid upper bounds.

## Connected-core averaging

Use exactly the original weights \(w_{i,R}(x)=b_Rf_i(x/R)\), \(b_R>0\), and choose a fixed \(C_0\ge1\) containing all four physical supports. Write
\[
S_R=\left\{x:\sum_iw_{i,R}(x)>0\right\},\qquad
m_R=\min_{\|z\|_\infty\le2C_0R}G_c(0,z),
\qquad
d_R(z)=\operatorname{dist}_\infty(z,S_R),
\quad d_R(e)=\min_{z\in e}d_R(z).
\]
All statements concern scales for which the four lattice supports are nonempty. In particular \(0<m_R\le1\). The accepted [original-law occupation bound](../work/four-charge-flow.md#spatial-bond-response) is
\[
\nu_{R,\mathrm{crit}}(z\in K)
\le\min\left\{1,
\frac{4K_*^2}{m_R^2(1+d_R(z))^2}\right\},
\tag{PS13}
\]
enlarging the same fixed \(K_*\) if needed. The [critical stopping-core construction](../work/charge-stopping-core.md#fixed-law-and-stopping-rule) couples \(\zeta_0\) to this \(K\) so that \(A\) is connected, contains all four sampled marks, and satisfies \(A\subseteq K\) and \(U\subseteq\mathcal N_1(A)\). Thus (PS13) applies under this joint law without altering its marginal or its source normalization.

Fix an edge \(e=\{x,y\}\), put \(D=d_R(e)>0\), and let \(d=d_e(U)\). For an integer \(\ell\ge0\) with \(r=\ell+2\le D/2\), consider the cube boundary
\[
\Gamma_r(x)=\{z:\|z-x\|_\infty=r\},
\qquad |\Gamma_r(x)|=24r^2+2.
\]
On \(\{d\le\ell\}\), some \(u\in U\) is within distance \(\ell\) of an endpoint of \(e\), and some \(a\in A\) is within one further step of \(u\). Hence \(\|a-x\|_\infty\le\ell+2=r\). Every sampled source mark \(b\) has \(\|b-x\|_\infty\ge D>r\). A nearest-neighbor path in \(A\) from \(a\) to \(b\) must therefore hit \(\Gamma_r(x)\), including the case where \(a\) already lies on that boundary. Each boundary vertex has \(d_R(z)\ge D-r\ge D/2\). The union bound and (PS13) prove
\[
\boxed{
\zeta_0(d_e(U)\le\ell)
\le\min\left\{1,
\frac{C(\ell+2)^2}{m_R^2D^2}\right\},
\qquad \ell+2\le D/2.
}
\tag{PS14}
\]
The surface count in this argument uses connectedness. A union bound over the whole target cube would lose an extra power of its radius.

Set
\[
c=24a_cK_*,\qquad
f(j)=\min\left\{m_*,\frac{c}{1+2j}\right\},
\qquad
\Delta f(j)=f(j)-f(j+1).
\]
The clipped function is decreasing to zero, and
\[
0\le\Delta f(j)
\le\frac{2c}{(1+2j)(3+2j)}
\le\frac{c}{(j+1)^2}.
\]
Since \(d\) is a nonnegative integer, Tonelli gives the exact layer-cake identity
\[
\mathbb E_{\zeta_0}f(d)
=\sum_{j\ge0}\Delta f(j)\,\zeta_0(d\le j).
\tag{PS15}
\]
If \(q=m_RD\ge16\), let \(h=\lfloor q/8\rfloor\). Since \(m_R\le1\), one has \(D\ge16\) and \(h+2\le D/2\). Therefore (PS14) applies to every term with \(j\le h\), and
\[
\begin{aligned}
\mathbb E_{\zeta_0}f(d)
&\le
\frac{C}{q^2}\sum_{j=0}^h
\frac{(j+2)^2}{(j+1)^2}
+\sum_{j>h}\Delta f(j)\\
&\le\frac{C(h+1)}{q^2}+f(h+1)
\le\frac Cq.
\end{aligned}
\]
The tail was summed over all remaining radii; no geometric estimate is needed there. If \(q<16\), use \(f\le m_*\) and \(m_R(1+D)=q+m_R<17\). In the other range \(q+m_R\le(17/16)q\). These observations also include \(D=0\), and establish, with a fixed constant independent of \(R,e\), and the record,
\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le\mathbb E_{\zeta_0}f(d_e(U))
\le C\min\left\{1,
\frac1{m_R(1+d_R(e))}\right\}.
}
\tag{PS16}
\]
This is an estimate of the actual averaged deletion loss under the original critical law. No core-size moment or probability of a new auxiliary event appears on its right side.

## Deterministic window budget

Define the source-distance sum
\[
\mathcal B_R(W)=
\sum_{e\in W}\min\left\{1,
\frac1{m_R(1+d_R(e))}\right\}.
\]
Summing (PS16) bounds \(\mathbb E_{\zeta_0}\mathcal I_W(U)\) by \(C\mathcal B_R(W)\). The old optimized prediction cost has the same averaged order. To see this without changing the clipping distinction, write the untruncated sum in (PS10) as \(\sum_{e\in W}g(d_e(U))\), where
\[
g(0)=m_*,\qquad g(j)=\frac{c}{1+2j}\quad(j\ge1).
\]
Since \(c\ge m_*\), each summand satisfies \(g(j)\le(c/m_*)f(j)\). Thus
\[
\mathfrak C_W^{\mathrm{pred}}(U)
\le\frac c{m_*}\mathcal I_W(U),
\]
which is a constant-factor comparison, not the unsupported unit-factor ordering excluded above. In particular,
\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\mathcal M_W(0,F)
&\le
\mathbb E_{\zeta_0}\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
\le C\mathcal B_R(W),\\
\mathbb E_{\zeta_0}\mathfrak C_W^{\mathrm{pred}}(U)
&\le C\mathcal B_R(W).
\end{aligned}
}
\tag{PS17}
\]
Every displayed mean is also bounded by \(m_*|W|\). Constants may be enlarged between lines, and depend only on the fixed critical model and the fixed accepted bounds. Substitution into (PS11) gives the explicit original-profile certificate
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-C\mathcal B_R(W)
\right]_+.
}
\tag{PS18}
\]
No claim that this bracket is positive is needed for the inequality.

For a finite nonempty window whose edges all satisfy \(d_R(e)\ge D_R\), equations (PS16)–(PS17) give
\[
\frac1{|W|}\mathbb E_{\zeta_0}\mathcal M_W(0,F)
\le C\min\left\{1,\frac1{m_R(1+D_R)}\right\},
\tag{PS19}
\]
and the same bound holds for the averaged prediction cost per edge. The accepted lower bound \(m_R\ge c_0R^{-2}\) gives \(O(R^{-\varepsilon})\) when \(D_R\ge R^{2+\varepsilon}\). More sharply, the [credited logarithmic improvement](../work/critical-component-tightness.md#result) gives \(R^2m_R/\log R\to\infty\), so
\[
\boxed{
\sup_{e:\,d_R(e)\ge R^2/\log R}
\mathbb E_{\zeta_0}\mathcal M_e(F)\longrightarrow0.
}
\tag{PS20}
\]
The same vanishing holds uniformly for the prediction cost per edge of finite windows at that distance. A growing window's total cost still carries its number of edges; no total vanishing or source-scale \(D_R\asymp R\) conclusion follows from this estimate.

## Scope and verification

The new steps are the contraction from finite-set prediction to prediction on a whole distant cube exterior, followed by the accepted reflected spin screen, and the connected-core surface crossing used to average the resulting distance profile. They give a uniform inverse-distance estimate for the nonlinear observer and an explicit original-law spatial budget for the actual deletion mean and optimized prediction cost. These statements are in the prescribed critical state, not in an assumed white tangent.

The bound may improve a cardinality-based envelope when the observed set is large. No universal unit-factor ordering between \(\mathcal I_W\) and the old globally optimized prediction cost is asserted. The argument estimates the probability of a core approaching a remote edge, but does not identify an electrical capacity, control the core size, or establish a positive continuum fourth deficit.

The thermodynamic-limit author independently read the credited screen's critical-state statement and confirmed the one-spin interface before this source was written. The research lead supplied the connected-core surface improvement, and the joint-source reviewer independently reconstructed (PS14)–(PS16), including distance conventions and both layer-cake ranges. The nonlinear deletion comparison, point-occupation bound, and critical stopping entropy passage are retained accepted inputs. The [complete actual-file review](boundary-prediction-screen-review.md) passed (PS1)–(PS20), the credited input, both clipping operations, original-law averaging, and the entropy and scale consequences. It discloses the reviewer's development contribution and records a second-reader check of the deletion and clipping formulas. No numerical experiment, navigation edit, peer-file edit, or commit was used.
