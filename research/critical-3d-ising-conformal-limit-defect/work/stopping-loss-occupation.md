# Stopping loss and original component occupation

Research date: 2026-10-08. The actual complete-record deletion loss is bounded by occupation in the original charged skeleton:
\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le2\pi_e^{\mathrm{sk}}
\le2\nu_{R,\mathrm{crit}}(\{x,y\}\subseteq K),
\qquad e=xy.
}
\tag{1}
\]
This retains the four original profiles and their original fourth-deficit normalization. The existing point-occupation estimate gives inverse-square remote decay for the actual loss. The corresponding occupation substitution cannot by itself yield a positive full or refunded entropy certificate.

## Original law and singleton score

Use the original nonzero nonnegative smooth separated profiles, weights \(w_{i,R}(x)=b_Rf_i(x/R)\) with \(b_R>0\), and the prescribed homogeneous critical free state, with \(t_c=\tanh\beta_c\). At fixed \(R\), take the complete charge-stopping record \(F,\eta\) with law \(\zeta_0\), including queried zero residues. It is coupled to the same source skeleton \(K_{\mathrm{sk}}\) and filled component \(K\) as in [charge-stopping-core.md](charge-stopping-core.md).

For a response edge \(e\), put
\[
T_e=h(\eta_e)\mathbf1_{\{e\in F\}},\qquad
q_e=\zeta_0(e\in F,\ h(\eta_e)>0),\qquad
\pi_e^{\mathrm{sk}}=\mathbb P(e\text{ is active in }K_{\mathrm{sk}}).
\]
The degree satisfies \(h(0)=0\), \(h(1)=h(3)=1\), \(h(2)=2\), so \(T_e\le2\mathbf1_{\{e\text{ queried actively}\}}\). Cool just \(t_e\) by \(t_e(u)=t_ce^{-u}\), keeping the source coefficients and query rule fixed. The complete vacuum fiber gives the score
\[
\partial_u\log\zeta_u(\alpha)
=\delta_e(u)-T_e(\alpha)+\mathcal M_e(u,F),
\qquad \delta_e(u)=-\partial_u\log D_u\ge0.
\]
The changing endpoint marginal is included through the charged normalizer. Taking the baseline mean proves
\[
\boxed{
\delta_e=\mathbb E T_e-\mathbb E\mathcal M_e(F),
\qquad
0\le\mathbb E\mathcal M_e(F)\le2q_e\le2\pi_e^{\mathrm{sk}}.
}
\tag{2}
\]
Every queried active edge belongs to the source-connected exposed core. Its two endpoints therefore belong to the original \(K\), proving (1). The identity passes from finite free boxes by the accepted complete-record total-variation limit and fixed local deletion tilts; all singleton degrees and losses are bounded by two. No infinite residual-current law is used.

If \(D_R=-\kappa(M_1,M_2,M_3,M_4)\) and \(2\mathcal T_{xy}=D_R\nu_R(\{x,y\}\subseteq K)\), then
\[
\mathbb E\mathcal M_e(F)\le\frac{4\mathcal T_{xy}}{D_R}.
\tag{3}
\]
The [local occupation identity](current-separator-clearing.md#local-covariance-loss-and-occupation) also gives
\[
\mathbb E\mathcal M_e(F)
\le\frac2{D_R}\min_{z\in\{x,y\}}
\sum_i\langle M_i\sigma_z\rangle_c
\bigl[-\kappa_c(\sigma_z,(M_j)_{j\ne i})\bigr].
\]
Here \(M_i=\sum_z w_{i,R}(z)\sigma_z\). These formulas leave the original deficit and endpoint mixture intact.

## Retained loss and queried zero

Let \(v_c=2a_c[G_c(0,e_1)-t_c]\), with \(a_c=t_c/(1-t_c^2)\). The [queried-edge theorem](queried-edge-cost-refund.md) gives \(0<v_c<1\) and \(\mathcal M_e(F)=v_c\) on \(\{e\in F\}\). Define
\[
p_{e,k}=\zeta_0(e\in F,\ h(\eta_e)=k),\quad k=0,1,2,
\qquad n_e=\sum_kp_{e,k},\quad q_e=p_{e,1}+p_{e,2},
\]
and \(\mathcal M_e^{\mathrm{ret}}(F)=\mathbf1_{\{e\notin F\}}\mathcal M_e(F)\). The exact split and score give
\[
\boxed{
\mathbb E\mathcal M_e^{\mathrm{ret}}(F)
=-v_cp_{e,0}+(1-v_c)p_{e,1}+(2-v_c)p_{e,2}-\delta_e.
}
\tag{4}
\]
Thus
\[
0\le\mathbb E\mathcal M_e^{\mathrm{ret}}(F)
\le(2-v_c)q_e-\delta_e
\le(2-v_c)\pi_e^{\mathrm{sk}},
\qquad
v_cn_e\le2q_e.
\tag{5}
\]
The skeleton probability may again be bounded by original two-root occupation. Queried zero residues have a negative contribution in (4); omitting them from the exact queried count would change the identity. These are averaged statements, not conditional bounds at arbitrary query prefixes.

## Inverse-square remote bound

Retain the source set \(S_R=\{z:\sum_iw_{i,R}(z)>0\}\), choose fixed \(C_0\ge1\) with all physical supports in \(\{x:\|x\|_\infty<C_0\}\), and put
\[
m_R=\min_{\|z\|_\infty\le2C_0R}G_c(0,z),\qquad
d_R(e)=\min_{z\in e}\operatorname{dist}_\infty(z,S_R).
\]
Take scales with nonempty lattice supports, and use the standing infrared constant \(K_*\ge1\). The accepted [point-occupation estimate](four-charge-flow.md#spatial-bond-response) and (1) prove
\[
\boxed{
\mathbb E\mathcal M_e(F)
\le8K_*^2\min\left\{1,
\frac1{m_R^2(1+d_R(e))^2}\right\}.
}
\tag{6}
\]
The same bound applies to the retained loss. Summing it bounds the actual mean loss on every finite window. At distance \(R^{2+\varepsilon}\), the accepted \(m_R\ge cR^{-2}\) gives \(O(R^{-2\varepsilon})\) per edge. The [logarithmic improvement](critical-component-tightness.md#result), \(m_RR^2/\log R\to\infty\), gives uniform vanishing at distance \(R^2/\log R\), bounded by \(C[\log R/(m_RR^2)]^2\).

This improves the earlier inverse-distance envelope for the actual loss. The larger optimized prediction cost retains its separately proved inverse-distance bound; (6) does not supply an inverse-square bound for that cost. Growing-window totals retain their edge count. The independent cap \(\mathcal M_e(F)\le v_c\) remains available.

## Entropy substitution boundary

For a finite window \(W\) and parameter \(\tau>0\), use the original-law quantities
\[
S=\frac{L(\tau)+\mathcal K(\tau)}\tau,
\quad Q=\sum_{e\in W}q_e,
\quad N_*=\sum_{e\in W}n_e=\mathbb E|F\cap W|,
\quad \Pi=\sum_{e\in W}\pi_e^{\mathrm{sk}}.
\]
Here \(L=\log(D_0/D_\tau)\) and \(\mathcal K=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau)\) refer to tangent cooling on all of \(W\), and \(T=\sum_{e\in W}T_e\). Its response is \(\delta_0=\sum_{e\in W}\delta_e\). The exact entropy identity gives
\[
S=\mathbb E T-
\frac1\tau\int_0^\tau\mathbb E\mathcal M_W(u,F)\,du
\le\mathbb E T\le2Q\le2\Pi.
\tag{7}
\]
Thus replacing the actual loss solely by the occupation bound \(2\Pi\) in the full certificate gives \([S-2\Pi]_+=0\). Larger bounds obtained from original filled occupation or its point envelope have the same limitation.

For the refunded certificate, retain \(\bar v_c(\tau)\) and \(\epsilon_c=v_c-\bar v_c\) from the queried-edge theorem. Its homogeneous comparison gives \(S\le2Q-\bar v_cN_*\). Substituting (5) without its unknown \(-\delta_0\) term pays
\(U=(2-v_c)Q+\epsilon_cN_*\), and
\[
\boxed{U-[2Q-\bar v_cN_*]=v_c(N_*-Q)\ge0.}
\tag{8}
\]
The resulting refunded bracket is also zero. Keeping the unknown response in (5) instead cancels it from the proposed lower bound. These statements concern the specified occupation substitutions; a distinct stronger estimate or extra compensation is not excluded.

## Independent-current warning and verification

The source proof separately checks an induced cubic tree with four fixed source leaves at a hub and a neutral branch of length \(L+1\), all at \(t=t_c\). The original filled component has an initial branch run with independent opening probability \(q=t_c^2\). For the last two branch vertices \(x,y\), an independent vacuum double-current support \(\omega\) satisfies
\[
\nu(\{x,y\}\subseteq K)=q^{L+1},\qquad
\mathbb P(x\leftrightarrow y,\ C_x(\omega)\cap K\ne\varnothing)
=[1+L(1-q)]q^{L+1}.
\tag{9}
\]
Their ratio is unbounded. This rejects a universal comparison for the enlarged decorated set \(K\) on those finite graphs. It is not a counterexample for the actual queried set \(U\) or for the homogeneous full lattice. The tree's true retained deletion loss is zero; the independent auxiliary event counts additional neutral decoration.

The later [neutral-root deletion theorem](neutral-root-deletion.md) gives actual critical total-variation control of uncolored vacuum root laws against their original-record mixture after deleting \(F\). It bounds the long-pair squared-correlation loss \(G_c(x,y)^2-\mathbb E_{\zeta_0}G_{c,F}(x,y)^2\) by the original one-point occupation minimum \(\min\{\nu_R(x\in K),\nu_R(y\in K)\}\). Its common submeasure uses the exact deficit ratio, so it does not substitute the independent \(K\)-hitting event above. It supplies neither a two-root occupation strengthening nor an actual-\(S\) budget.

The [complete source proof](../msg/stopping-loss-occupation.md) and [independent actual-file review](../msg/stopping-loss-occupation-review.md) pass the original-law score, two-root reduction, queried-zero bookkeeping, critical limit, inverse-square bound, both entropy obstructions, and the separate tree calculation. Its [canonical addendum](../msg/stopping-loss-occupation-review.md#canonical-integration-audit) passes this complete consolidation and its scope. No source-scale occupation bound, improved prediction-cost bound, positive entropy bracket, or nonzero continuum fourth deficit is claimed. No numerical experiment, navigation edit, peer-file edit, or commit was used.
