# Capped compensation of retained vacuum loss

Research date: 2026-10-08. The exact cooled integral bounds the signed difference between each baseline edge loss and its averaged cooled loss by the minimum of the baseline loss and the local averaged thermal modulus. This is a one-sided estimate: cooling the deleted graph contributes with the helpful sign, so no thermal continuity estimate uniform over graphs with holes is needed. The cap has explicit prediction and distance observers, and the original-law query comparison gives a strict fixed fractional discount relative to the baseline mean retained loss. No upper fraction relative to the actual positive entropy term is proved.

## Original law and actual means

Keep the four original profiles, endpoint weights and normalization, the prescribed homogeneous critical free state, the original thermal window \(W=W_R\), and the complete adaptive charge-stopping policy, including any independent seed. Let \(\zeta_0\) be its original critical record law. The queried set \(F\) includes queried zero residues, and \(N=|F\cap W|\).

For a fixed finite \(F\), put \(H=\mathbb Z^3\setminus F\), retaining all vertices. Cool tangents on \(W\) by \(t_e(u)=t_ce^{-u}\), leaving other tangents at \(t_c\). Write \(\nu_e(u)\) for the full vacuum mean degree and \(\nu_e^F(u)\) for its value after deleting \(F\). Set \(\nu_e^F(u)=0\) when \(e\in F\). These are the accepted [fixed-window local-spin scalar limits](stopping-core-cost.md#actual-critical-stopping-entropy), not expectations in a newly constructed infinite vacuum-flow law.

At the homogeneous baseline every edge has full mean

\[
v_c=2a_c[G_c(0,\mathbf e_1)-t_c],\qquad
t_c=\tanh\beta_c,\qquad a_c=\frac{t_c}{1-t_c^2},
\qquad 0<v_c<1.
\]

Define the actual loss and its baseline value by

\[
\ell_e(u,F)=\nu_e(u)-\nu_e^F(u)\ge0,
\qquad
\ell_e(F)=\ell_e(0,F)=v_c-\nu_e^F(0).
\tag{RC1}
\]

Thus \(0\le\ell_e(F)\le v_c\), and \(\ell_e(F)=v_c\) for queried edges. Also

\[
\mathcal M_W(u,F)=\sum_{e\in W}\ell_e(u,F),\qquad
\mathcal M_W(0,F)=v_cN+\mathcal M_W^{\mathrm{ret}}(F),
\quad
\mathcal M_W^{\mathrm{ret}}(F)=\sum_{e\in W\setminus F}\ell_e(F).
\tag{RC2}
\]

## Mean monotonicity and the one-sided cap

The needed monotonicity concerns individual vacuum means, not their covariances or a difference of covariances. For a retained edge \(e=xy\) with tangent \(t\), remove that edge and put \(g=G_{H\setminus e}(x,y)\). The cavity identity gives

\[
G_H(x,y)=\frac{t+g}{1+tg},\qquad
\nu_e^H=\frac{2t}{1-t^2}[G_H(x,y)-t]
=\frac{2tg}{1+tg}.
\tag{RC3}
\]

The last expression increases in both \(t\) and \(g\); GKS makes \(g\) nondecreasing in every other coupling. This proves mean monotonicity, including deletion limits. Applied before the local-spin passage and then at fixed \(F\), it gives

\[
0\le\nu_e^F(u)\le\nu_e^F(0)\le v_c,
\qquad 0\le\nu_e(u)\le v_c.
\tag{RC4}
\]

Let \(v_{\mathrm{hom}}(u)\) be the accepted homogeneous mean at tangent \(t_ce^{-u}\). For a displayed edge \(e\in W\), the full cooled background and the homogeneous comparison have the same coupling, while all other full-background couplings are larger. Compare their finite free-box correlations by GKS and then take both limits. This proves, for the actual means,

\[
\nu_e(u)\ge v_{\mathrm{hom}}(u).
\]

No finite free-box mean is compared directly with an infinite homogeneous mean.

Put

\[
m_e(u)=v_c-\nu_e(u),\qquad
m(u)=v_c-v_{\mathrm{hom}}(u),\qquad
\epsilon_e(\tau)=\frac1\tau\int_0^\tau m_e(u)\,du,
\quad
\epsilon=\epsilon_c(\tau)=\frac1\tau\int_0^\tau m(u)\,du.
\tag{RC5}
\]

These background quantities do not depend on \(F\). They obey \(0\le m_e(u)\le m(u)\le v_c\) and \(0\le\epsilon_e\le\epsilon\le v_c\). The accepted [homogeneous modulus](queried-edge-cost-refund.md#homogeneous-comparison) gives \(\epsilon\to0\), and \(\epsilon\le C\sqrt\tau\) for small \(\tau\).

The exact edge identity is

\[
\ell_e(F)-\ell_e(u,F)
=m_e(u)-[\nu_e^F(0)-\nu_e^F(u)].
\]

The bracket is nonnegative. Since \(\ell_e(u,F)\ge0\), this proves the recordwise bound

\[
\boxed{
\ell_e(F)-\ell_e(u,F)
\le\min\{\ell_e(F),m_e(u)\}
\le\min\{\ell_e(F),m(u)\}.}
\tag{RC6}
\]

The left side may be negative. No monotonicity of the loss itself in \(u\) is asserted.

## Exact compensated identity

Define the edge-dependent and homogeneous cap functions

\[
\psi_{e,\tau}(z)=\frac1\tau\int_0^\tau\min\{z,m_e(u)\}\,du,
\qquad
\psi_\tau(z)=\frac1\tau\int_0^\tau\min\{z,m(u)\}\,du.
\]

For the signed compensated cost

\[
\mathcal C_\tau(F)
=\mathcal M_W(0,F)-\frac1\tau\int_0^\tau\mathcal M_W(u,F)\,du,
\]

(RC6) and concavity of the minimum in its second argument give

\[
\boxed{
\begin{aligned}
\mathcal C_\tau(F)
&\le\sum_{e\in W}\psi_{e,\tau}(\ell_e(F))
\le\sum_{e\in W}\min\{\ell_e(F),\epsilon_e\}\\
&\le\sum_{e\in W}\min\{\ell_e(F),\epsilon\}.
\end{aligned}}
\tag{RC7}
\]

The homogeneous intermediate estimate \(\mathcal C_\tau(F)\le\sum_e\psi_\tau(\ell_e(F))\le\sum_e\min\{\ell_e(F),\epsilon\}\) also holds. Queried edges contribute exactly \(\epsilon_e\) to the edge-dependent expression: their deleted means vanish at every parameter.

Let \(\zeta_u\) be the record law under the same cooling, \(L(\tau)=\log(D_0/D_\tau)\), and \(\mathcal K(\tau)=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau)\). Retain the actual entropy term and endpoint response

\[
S(\tau)=\frac{L(\tau)+\mathcal K(\tau)}\tau,
\qquad
\delta_0=-\partial_u\log D_u\big|_{u=0}\ge0.
\]

The accepted [score and entropy identities](queried-edge-cost-refund.md#entropy-floor-and-refund) give exactly

\[
\boxed{\delta_0=S(\tau)-\mathbb E_{\zeta_0}\mathcal C_\tau(F).}
\tag{RC8}
\]

Thus each nonnegative upper bound in (RC7) gives a valid positive-part certificate. Every expectation retains the original record law, including for the cooled quantities.

There is an exact background fallback. Let \(\Phi_W(\tau)\) be the full-vacuum cooling ratio and \(B_0^W(\tau)=\tau v_c|W|+\log\Phi_W(\tau)\) the accepted [centered full-vacuum scalar](local-vacuum-entropy.md#critical-local-scalar) for this finite window. Then

\[
\sum_{e\in W}\epsilon_e(\tau)=\frac{B_0^W(\tau)}\tau.
\tag{RC9}
\]

Consequently the edge-dependent cap is at most this actual vacuum cost. This uses its exact value, not a newly substituted global allowance.

## Explicit capped observer

Let \(U=V(F)\), let \(\Sigma_D=\partial_{\mathrm{in}}D\), and retain the [critical nonlinear prediction kernel](boundary-prediction-deletion.md#nonlinear-deletion-bound) \(P_{\Sigma_D}^c(x,y)\). Let \(d_e(U)\) be the minimum sup-norm distance from an endpoint of \(e\) to \(U\), and let \(K_*\) be the standing critical infrared constant used in the [prediction screen](boundary-prediction-screen.md#nonlinear-prediction-screen). For any edge caps \(0\le q_e\le v_c\), define

\[
\begin{aligned}
\mathfrak P_{\boldsymbol q}(U)
=\inf_{D\supseteq U,\ D\ \mathrm{finite}}
\Bigg\{
&\sum_{\substack{e\in W\\e\cap D\ne\varnothing}}q_e\\
&+\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
\min\{q_e,2a_cP_{\Sigma_D}^c(x,y)\}\Bigg\},
\end{aligned}
\]

\[
\mathfrak I_{\boldsymbol q}(U)
=\sum_{e\in W}\min\left\{q_e,
\frac{24a_cK_*}{1+2d_e(U)}\right\},
\qquad
\mathfrak A_{\boldsymbol q}(F)
=\min\{\mathfrak P_{\boldsymbol q}(U),\mathfrak I_{\boldsymbol q}(U)\}.
\tag{RC10}
\]

For \(F=\varnothing\), all actual losses vanish and the observers may be set to zero. Otherwise these are the same enclosing sets and baseline prediction kernels as the accepted observer. Its edgewise inequalities show

\[
\sum_{e\in W}\min\{\ell_e(F),q_e\}
\le\mathfrak A_{\boldsymbol q}(F).
\]

Take \(q_e=\epsilon_e\) for the sharper observer, or \(q_e=\epsilon\) for the simpler uniform one. The latter has near cap \(\epsilon\), far cost \(\min\{\epsilon,2a_cP\}\), and distance cost \(\sum_e\min\{\epsilon,24a_cK_* /(1+2d_e(U))\}\).

Let \(\mathfrak R_W(F)\) denote the accepted [retained observer](queried-edge-cost-refund.md#retained-edge-observer) with baseline cap \(v_c\). Every queried edge meets every admissible enclosure and has distance zero from \(U\). Replacing its old cap \(v_c\) by \(q_e\) reduces its contribution by exactly \(v_c-q_e\); every other edgewise contribution can only decrease. The infimum and minimum preserve the same common subtraction. Therefore

\[
\boxed{
\begin{aligned}
\mathfrak A_{\boldsymbol\epsilon}(F)
&\le\mathfrak R_W(F)+\sum_{e\in F\cap W}\epsilon_e
\le\mathfrak R_W(F)+\epsilon N,\\
\mathfrak A_{\boldsymbol\epsilon}(F)
&\le\frac{B_0^W(\tau)}\tau.
\end{aligned}}
\tag{RC11}
\]

The second line follows by choosing an enclosure containing \(U\cup V(W)\), or directly from the distance cap. The uniform observer is no larger than \(\mathfrak R_W+\epsilon N\) as well. All comparisons use baseline critical kernels; no prediction-kernel monotonicity across cooled backgrounds is required.

Combining (RC7)–(RC11) yields the explicit improved certificate

\[
\boxed{
\delta_0\ge
\left[S(\tau)-\mathbb E_{\zeta_0}\mathfrak A_{\boldsymbol\epsilon}(F)\right]_+.}
\tag{RC12}
\]

The observer improvement also has an actual entropy-scale lower bound. The [local plaquette floor](retained-plaquette-cost-floor.md) gives actual loss at least \(c_\square=2a_c\beta_c^3e^{-40\beta_c}\) on every retained plaquette-boundary edge. Its edgewise contribution in every old prediction enclosure is therefore at least \(c_\square\), whether it is a near edge or a far edge with a possibly larger prediction bound. The same is true for the old clipped distance contribution. Clipping to \(\epsilon\) saves at least \((c_\square-\epsilon)_+\) on each such edge. Queried and retained boundary edges are disjoint, so this saving can be added to the queried-edge subtraction already used in (RC11). Both subtractions are independent of the enclosing set, and therefore survive its infimum and the final minimum. Hence

\[
\boxed{
\mathfrak A_{\boldsymbol\epsilon}(F)
\le\mathfrak A_{\epsilon\mathbf1}(F)
\le\mathfrak R_W(F)+\epsilon N
-(c_\square-\epsilon)_+B_W^\square(F).}
\tag{RC12a}
\]

Put \(k=\kappa_*/600\), with \(\kappa_*=t_c^{152}/4^{76}\), and retain \(\bar v_c(\tau)=v_c-\epsilon\). For all sufficiently large \(R\), the accepted [full-window comparison](query-full-window-cost.md#uniform-overlap-and-critical-passage) gives \(\mathbb EB_W^\square\ge k\mathbb EN\), while the exact entropy identity gives \(S(\tau)\le[2-\bar v_c(\tau)]\mathbb EN\). Consequently

\[
\boxed{
\mathbb E\mathfrak R_W+\epsilon\mathbb EN
-\mathbb E\mathfrak A_{\boldsymbol\epsilon}
\ge\frac{k(c_\square-\epsilon)_+}{2-\bar v_c(\tau)}\,S(\tau).}
\tag{RC12b}
\]

For the original staircase and large \(R\), \(S(\tau_R)>0\), and the coefficient tends to \(k c_\square/(2-v_c)>0\). Thus the explicit observer saves a fixed positive fraction of the actual entropy term from the old correction. This does not bound the remaining observer above by a useful fraction of \(S\).

## Strict discount of the actual retained mean

This section bounds the actual cap, not the potentially looser prediction observer, at the same sufficiently large source scales. Put

\[
r=\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F),\quad
n=\mathbb E_{\zeta_0}N,\quad
k=\frac{\kappa_*}{600},\quad
d_0=k c_\square,
\]

where \(\kappa_*=t_c^{152}/4^{76}\) and \(c_\square=2a_c\beta_c^3e^{-40\beta_c}\). The accepted full-window comparison gives \(\mathbb E B_W^\square(F)\ge k n\), and every retained boundary edge has baseline loss at least \(c_\square\).

The score identity and \(\delta_0\ge0\) also give, with \(T_{F,W}\) the exposed window degree and \(0\le T_{F,W}\le2N\),

\[
r\le\mathbb E T_{F,W}-v_cn\le(2-v_c)n.
\tag{RC13}
\]

Because \(\epsilon\le v_c\), the uniform cap has exact queried contribution \(\epsilon N\). On retained edges, \(\min\{\ell,\epsilon\}=\ell-(\ell-\epsilon)_+\). Therefore

\[
\begin{aligned}
\mathbb E\sum_{e\in W}\min\{\ell_e(F),\epsilon\}
&\le r+\epsilon n-(c_\square-\epsilon)_+\mathbb E B_W^\square(F).
\end{aligned}
\tag{RC14}
\]

For \(\epsilon\le d_0/[2(1+k)]\), one has \(\epsilon<c_\square\) and \(d_0-(1+k)\epsilon\ge d_0/2\). Using (RC13) gives

\[
\boxed{
\mathbb E\sum_{e\in W}\psi_{e,\tau}(\ell_e(F))
\le\mathbb E\sum_{e\in W}\min\{\ell_e(F),\epsilon_e\}
\le(1-\gamma)r,
\qquad
\gamma=\frac{d_0}{2(2-v_c)}>0.}
\tag{RC15}
\]

Indeed, the larger uniform cap is at most \(r-d_0n/2\le(1-\gamma)r\). The original collar is crossed by every complete record, so \(n>0\); the existing lower bound \(d_0n\le r\) and (RC13) give \(0<\gamma\le1/2\). The threshold on \(\epsilon\) holds eventually along the original staircase, with no source-scale rate assumption beyond \(\tau_R\to0\). Equation (RC8) then implies

\[
\boxed{
\delta_0\ge\left[S(\tau)-(1-\gamma)
\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)\right]_+.}
\tag{RC16}
\]

The fraction in (RC15) is relative to the baseline retained mean, not to \(S\). No upper bound on that retained mean by a useful fraction of \(S\) has been proved. In particular, (RC16) does not establish positivity of its bracket. The separate observer certificate (RC12) remains valid, but a matching multiplicative bound on that observer is not inferred from (RC15).

## Exact bridge credit

Let \(\mathcal B(F)\) be the bridges of \(H=\mathbb Z^3\setminus F\), and put \(b_W=|\mathcal B(F)\cap W|\). This set is finite. Every bridge shares an elementary plaquette with a deleted edge, because an intact plaquette would supply an alternative path between its endpoints. Hence all bridges lie in the finite plaquette neighborhood of \(F\).

In each sufficiently large free box, every such edge is a bridge too. The even-subgraph polynomial is independent of its tangent, so its vacuum residue is zero and its endpoint correlation is exactly that tangent. Deleting all these bridges leaves the vacuum polynomial and its cooling ratios unchanged. Pass these finite facts through the fixed local tilts; no global infinite vacuum law is needed.

Consequently, at a queried edge or an unqueried bridge, the deleted mean is zero for every \(u\), and its contribution to the signed compensated cost is exactly \(\epsilon_e\). If

\[
\mathcal M_W^{\mathrm{cyc}}(F)
=\mathcal M_W^{\mathrm{ret}}(F)-v_cb_W,
\qquad
\mathfrak R_W^{\mathrm{cyc}}(F)
=\mathfrak R_W(F)-v_cb_W,
\]

then \(0\le\mathcal M_W^{\mathrm{cyc}}\le\mathfrak R_W^{\mathrm{cyc}}\). The coarser homogeneous comparison gives the bridge-refunded certificate

\[
\boxed{
\delta_0\ge
\left[S(\tau)-\mathbb E\mathfrak R_W^{\mathrm{cyc}}(F)
-\epsilon\,\mathbb E(N+b_W)\right]_+.}
\tag{RC17}
\]

Its interior bracket exceeds the former \(S-\mathbb E\mathfrak R_W-\epsilon\mathbb EN\) by \(\bar v_c(\tau)\mathbb E b_W\). The original record, policy, and \(S\) are not changed; bridge zeros are inferred properties of its vacuum remainder, not additional queries. Any retained nonbridge has a positive cavity correlation and hence positive mean by (RC3), so no further edge can be deleted for free by this zero-degree argument. The general cap (RC7) already includes the exact bridge credit and also treats nonbridge edges.

## Passage, provenance, and scope

All recordwise quantities above are bounded at fixed \(R,W,\tau\). The actual means and their comparisons are taken after the accepted finite free-box local-spin passage; none of the arguments substitutes an infinite homogeneous lower bound for a finite free-box mean. The exact score and entropy identities retain the original complete record law, source profiles, normalization, window, staircase, and policy seed. Queried zero residues are never removed from the record.

The subsequent [cavity refinement](cavity-retained-compensation.md) subtracts the exact single-edge cooling response, sharpens the cap and its baseline observers, and bounds the mean linear compensation term by \(\tau\mathbb E_{\zeta_0}N\); the remaining upper budget relative to actual \(S\) stays open.

The new upper estimate is one-sided compensated continuity, not an absolute-value modulus normalized by query count. It supplies an explicit cap, an observer saving measured against the actual entropy term, and a strict fractional refund of the actual retained mean. It does not prove that the compensated cost is \(o(\mathbb EN)\), that its remaining observer is below a useful fraction of \(S\), or that the endpoint response or continuum fourth deficit stays positive on the required scale.

The [complete source](../msg/retained-cost-compensation.md) records the development contributions of its author, the thermodynamic-limit and joint-source contributors, and the research lead. Those contributions are distinct from the [complete nonparticipating actual-file review](../msg/retained-cost-compensation-review.md), which passes (RC1)–(RC17), (RC12a), and (RC12b), including the explicit cooling-window qualification and signed-difference wording. No equation or constant required correction. The [canonical correspondence addendum](../msg/retained-cost-compensation-review.md#canonical-correspondence-addendum) passes the full canonical proof, source correspondence, and both exact pointer diffs. No numerical experiment, shared-navigation edit, or commit was used.
