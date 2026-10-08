# Queried-edge cost floor and homogeneous refund

Research date: 2026-10-08. The full stopping-record deletion cost pays a fixed positive fraction of the entropy certificate's positive term. It therefore cannot become negligible on the original thermal staircase. Retaining the cooled integral in the exact identity refunds the compulsory queried-edge contribution, leaving the retained-edge loss and a coefficient bounded by \(C\sqrt\tau\). No source-scale upper bound for the remaining loss is proved.

The subsequent [retained-cost compensation theorem](retained-cost-compensation.md) also keeps the cooled retained loss and caps the signed baseline-minus-averaged-cooled difference edge by edge. Its explicit observer saves a fixed positive fraction of actual \(S\) from the former correction along the unchanged staircase. The raw retained-cost lower floor does not preclude this net improvement; the remaining aggregate cap relative to \(S\) and the compensated bracket's sign remain open.

## Actual record and exact split

Keep the four original profiles and normalization, the prescribed homogeneous critical free state, and a fixed complete charge-stopping rule. For a finite response window \(W\), its critical record \(F,\eta\) has law \(\zeta_0\). Define
\[
N=|F\cap W|,\qquad
T=\sum_{e\in F\cap W}h(\eta_e),\qquad
0\le T\le2N\le2|W|,
\]
where \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). Queried zero-residue edges remain in \(F\).

Write
\[
t_c=\tanh\beta_c,\quad a_c=\frac{t_c}{1-t_c^2},\quad
m_*=\frac{2t_c}{1+t_c},\qquad
v_c=2a_c[G_c(0,e_1)-t_c].
\]
Every queried edge loses its whole vacuum degree mean \(v_c\). Thus the actual baseline loss has the exact split
\[
\boxed{
\mathcal M_W(0,F)=v_cN+\mathcal M_W^{\mathrm{ret}}(F),\qquad
\mathcal M_W^{\mathrm{ret}}(F)
=2a_c\sum_{\substack{e=xy\in W\\e\notin F}}
[G_c(x,y)-G_{c,F}(x,y)]\ge0.
}
\tag{1}
\]
Here \(G_{c,F}\) is the critical covariance after deleting the finite edge set \(F\).
The plaquette correlation \((t+t^3)/(1+t^4)\) and GKS give
\[
\frac{2t_c^4}{1+t_c^4}\le v_c<m_*<1.
\tag{2}
\]
Strictness follows from finite energy, \(G_c(0,e_1)<1\).

For \(U=V(F)\), both the old [optimized prediction cost](boundary-prediction-deletion.md) and [clipped screen cost](boundary-prediction-screen.md) pay \(m_*\) on every queried response edge. All their other edgewise estimates dominate the corresponding actual loss. Hence
\[
\boxed{
\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
-\mathcal M_W(0,F)\ge(m_*-v_c)N.
}
\tag{3}
\]
This is a compulsory excess in the old upper certificates.

## Homogeneous comparison

Cool only \(W\) by \(t_e(u)=t_ce^{-u}\). Set
\[
t(u)=t_ce^{-u},\quad \beta(u)=\operatorname{arctanh}t(u),\quad
a(u)=\frac{t(u)}{1-t(u)^2},
\]
\[
v_{\mathrm{hom}}(u)=2a(u)[G_{\beta(u)}^{\mathrm f}(0,e_1)-t(u)],
\qquad
\bar v_c(\tau)=\frac1\tau\int_0^\tau v_{\mathrm{hom}}(u)\,du.
\]
At a queried response edge, the cooled background has the same edge coupling as the homogeneous comparison model and all other couplings are larger. GKS, followed by the fixed local-tilt limit, proves
\[
\boxed{
\mathcal M_W(u,F)\ge v_{\mathrm{hom}}(u)N,
\qquad
\frac1\tau\int_0^\tau\mathcal M_W(u,F)\,du\ge\bar v_c(\tau)N.
}
\tag{4}
\]
The other retained-edge losses are nonnegative. No monotonicity of the deletion difference in \(u\) is assumed.

Homogeneous vacuum degree is nondecreasing in each coupling: its distinct-edge derivatives with respect to \(\log t_f\) are \(2a_ea_f\operatorname{Cov}_{\mathrm{Ising}}(\sigma_e,\sigma_f)\ge0\), and the diagonal derivative is the degree variance. Free two-point correlations are left-continuous at \(\beta_c\), since
\[
\sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}^{\mathrm f}(0,e_1)
=\sup_\Lambda\sup_{\beta<\beta_c}G_{\Lambda,\beta}^{\mathrm f}(0,e_1)
=G_{\beta_c}^{\mathrm f}(0,e_1).
\]
Finite-box continuity and domain monotonicity justify the equality in the prescribed free state. Consequently the homogeneous modulus satisfies, as \(\tau\downarrow0\),
\[
\boxed{
0\le\epsilon_c(\tau):=v_c-\bar v_c(\tau)
\le v_c-v_{\mathrm{hom}}(\tau)\longrightarrow0.
}
\tag{5}
\]
The [quantitative homogeneous modulus proof](../msg/thermal-vacuum-modulus.md) sharpens this to
\[
0\le G_c(0,e_1)-G_{\beta_c-s}^{\mathrm f}(0,e_1)\le C\sqrt s,
\qquad
0\le\epsilon_c(\tau)\le C\sqrt\tau
\tag{5a}
\]
for sufficiently small positive \(s,\tau\), uniformly in the source scale and response window. Its finite radius-\(L\) separating shell gives critical boundary error \(C/L\) by the nonlinear prediction screen. Lebowitz and the infrared bound give a finite-cube thermal derivative at most \(CL\), hence an error \(C/L+CsL\). The choice \(L=\lceil s^{-1/2}\rceil\) and the smooth degree formula yield (5a). The explicit plaquette bound also yields
\[
\bar v_c(\tau)\ge\frac1{2\tau}
\log\frac{1+t_c^4}{1+t_c^4e^{-4\tau}}>0.
\]

## Entropy floor and refund

For the same finite window and \(\tau>0\), retain
\[
L=\log(D_0/D_\tau),\quad
\mathcal K=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau),\quad
S=\frac{L+\mathcal K}\tau,\quad
\delta_0=-\partial_u\log D_u\big|_{u=0}\ge0.
\]
The [critical record score and entropy identities](stopping-core-cost.md#actual-critical-stopping-entropy) give
\[
\delta_0=\mathbb E T-\mathbb E\mathcal M_W(0,F),
\qquad
S=\mathbb E T-
\frac1\tau\int_0^\tau\mathbb E\mathcal M_W(u,F)\,du.
\tag{6}
\]
Every expectation uses the original \(\zeta_0\). Thus \(S\le(2-\bar v_c)\mathbb E N\), and (1) gives
\[
\boxed{
\mathbb E\mathcal M_W(0,F)\ge\frac{v_c}{2-\bar v_c(\tau)}S,
\qquad
\mathbb E\min\{\mathfrak C_W^{\mathrm{pred}},\mathcal I_W\}
\ge\frac{m_*}{2-\bar v_c(\tau)}S.
}
\tag{7}
\]
On the unchanged thermal staircase, \(L\ge4\log R-\log C\) and \(\tau_R\downarrow0\). In particular the actual full loss is at least
\(v_c(4\log R-\log C)/[(2-\bar v_c(\tau_R))\tau_R]\), so it cannot be \(o(S)\). This excludes a negligible-full-cost argument while leaving a useful fractional upper bound or compensated argument open.

Rearranging (6) and retaining (4) instead gives
\[
\boxed{
\delta_0\ge
\left[S-\mathbb E\mathcal M_W^{\mathrm{ret}}(F)
-\epsilon_c(\tau)\mathbb E N\right]_+.
}
\tag{8}
\]
The cooled integral refunds the compulsory queried-edge mean. The coefficient in front of \(\mathbb E N\) tends to zero, but its product with a growing count need not be small.

## Retained-edge observer

Replace the old per-edge cap \(m_*\) by the exact full mean \(v_c\), while keeping the same nonlinear kernel and enclosing sets:
\[
\begin{aligned}
\mathfrak C_W^{(v)}(U)
=\inf_{\substack{D\supseteq U\\D\ \mathrm{finite}}}
\Bigg\{&v_c\,\#\{e\in W:e\cap D\ne\varnothing\}\\
&+2a_c\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
P_{\partial_{\mathrm{in}}D}^c(x,y)\Bigg\},
\end{aligned}
\]
\[
\mathcal I_W^{(v)}(U)
=\sum_{e\in W}\min\left\{v_c,
\frac{24a_cK_*}{1+2d_e(U)}\right\},
\qquad
\mathfrak R_W(F)=\min\{\mathfrak C_W^{(v)}(U),\mathcal I_W^{(v)}(U)\}-v_cN.
\]
Here \(d_e(U)\) is the minimum endpoint distance to \(U\), and \(K_*\) is the standing infrared constant. Every actual edge loss is at most its full mean \(v_c\), so both refined costs remain valid upper bounds. Every queried edge contributes exactly \(v_c\) to either cost. Subtracting the common \(v_cN\) commutes with the infimum and minimum, proving
\[
\boxed{
0\le\mathcal M_W^{\mathrm{ret}}(F)\le\mathfrak R_W(F)
\le v_c(|W|-N),\qquad
\delta_0\ge\left[S-\mathbb E\mathfrak R_W(F)
-\epsilon_c(\tau)\mathbb E N\right]_+.
}
\tag{9}
\]
Using the older cap would leave \(m_* -\bar v_c(\tau)\) on the queried edges, which tends to the strictly positive excess in (3).

For sufficiently small \(\tau>0\), (5a) gives the explicit version
\[
\boxed{
\delta_0\ge\left[S-\mathbb E\mathfrak R_W(F)
-C\sqrt\tau\,\mathbb E N\right]_+.
}
\tag{10}
\]

## Scope and verification

All statements use the complete stopping record and its vacuum remainder. Charged prefixes require their additional residual response. The exact baseline split, cost floor, and refund hold for the original critical law at each fixed \(R,W,\tau\); their passage uses bounded local quantities. No infinite exterior-current law is needed.

The later [full-window retained-cost theorem](query-full-window-cost.md) proves \(\mathbb E\mathcal M_{W_R}^{\mathrm{ret}}\ge cS(\tau_R)\) and \(\sqrt{\tau_R}\,\mathbb EN=o(\mathbb E\mathcal M_{W_R}^{\mathrm{ret}})\), also with the larger observer on the right. Thus the query correction is negligible relative to either retained mean, while the retained cost cannot be \(o(S)\). A useful fixed-fraction upper bound relative to \(S\), positivity of (9)–(10), and a nonzero continuum fourth deficit remain open. The original source profiles, thermal window, and staircase stay fixed.

The subsequent [local vacuum entropy bound](local-vacuum-entropy.md) proves \(B(f)\le C\sum_e f_e^{3/2}\) for nonnegative finite-support tangent cooling, using a local maximal-function comparison. It improves the budget for nonuniform amplitudes; uniform cooling still gives \(B(\tau\mathbf1_W)/\tau\le C\sqrt\tau\,|W|\).

The [retained plaquette floor](retained-plaquette-cost-floor.md) gives \(\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)\ge c_\square B_W^\square(F)\), where the last count consists of distinct retained response edges sharing a plaquette with a queried edge. This identifies a mandatory local cost without estimating that boundary's source-scale size or settling the refunded certificate.

The subsequent [query geometry and retained-cost theorem](query-retained-cost.md) gives \(\epsilon_c(\tau)\ge c_{\mathrm{lin}}\tau\) for \(0<\tau\le1\), a pathwise \(cR\) floor for the whole correction in (8)–(9), and an actual retained-loss floor \(\mathbb E\mathcal M_{W_R}^{\mathrm{ret}}\ge c\log R/\tau_R\). Its local resampling and auxiliary inner-band argument use the original record law, window, and exact staircase. These floors concern the raw correction and guaranteed thermal-contact scale; they do not compare with the actual \(S\), settle the refunded bracket, or supply the missing upper budgets.

The [complete source proof](../msg/queried-edge-cost-refund.md) and [independent actual-file review](../msg/queried-edge-cost-refund-review.md) pass the floor, strict old-cost slack, homogeneous comparison and continuity, exact entropy signs, and refined retained-edge proxy. A separate reviewer's [canonical addendum](../msg/queried-edge-cost-refund-review.md#canonical-consolidation-addendum) passes the original consolidation. The [thermal-modulus review](../msg/thermal-vacuum-modulus-review.md) passes the quantitative helper proof, and the [quantitative addendum](../msg/queried-edge-cost-refund-review.md#quantitative-modulus-addendum) passes (5a), (10), and the complete updated consolidation. No numerical experiment, navigation edit, peer-file edit, or commit was used.
