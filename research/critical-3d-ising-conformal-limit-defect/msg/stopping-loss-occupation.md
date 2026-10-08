# Stopping loss and original component occupation

Research date: 2026-10-08. The singleton stopping score bounds the actual averaged deletion loss by twice the probability that the same edge is active in the original charged skeleton. This gives an original-law two-root occupation bound without replacing the fourth deficit by a two-point lower bound. The accepted point-occupation estimate then improves the remote actual-loss envelope to inverse-square order. No corresponding improvement of the optimized prediction cost is proved. The occupation substitution alone cannot produce a positive full or refunded entropy bracket.

## Fixed source and stopping law

Retain the four original nonzero nonnegative smooth profiles with separated compact supports, the weights \(w_{i,R}(x)=b_Rf_i(x/R)\), \(b_R>0\), and the prescribed homogeneous nearest-neighbor critical free state on \(\mathbb Z^3\). Fix \(R\) with nonempty lattice source supports, and use the same deterministic complete charge-stopping rule. Its actual critical record law is \(\zeta_0\). Write a record as \(\alpha=(\boldsymbol x,F,\eta)\), including every queried zero residue.

The accepted [stopping-core construction](../work/charge-stopping-core.md#fixed-law-and-stopping-rule) couples this record to the original charged residue skeleton \(K_{\rm sk}\) and filled collision component \(K\). Every queried active edge lies in the connected exposed core, and hence in \(K_{\rm sk}\subseteq K\). The statement concerns complete stopping, where the remaining flow is vacuum.

First work on a finite free graph \(G\) with positive charged normalizer. For a fixed response edge \(e\), cool only its tangent by \(t_e(u)=t_e(0)e^{-u}\), keeping the source coefficients and query rule fixed. Define

\[
T_e(\alpha)=h(\eta_e)\mathbf1_{\{e\in F\}},
\qquad
N_e(\alpha)=\mathbf1_{\{e\in F\}},
\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2,
\]
\[
\mathcal M_e(u,F)
=M_{\varnothing,e}(u)-M_{F,e}(u)\ge0,
\qquad
\delta_e(u)=-\partial_u\log D_u\ge0.
\tag{SO1}
\]

Here \(M_{\varnothing,e}\) is the full vacuum mean degree at \(e\), \(M_{F,e}\) is the mean after deleting \(F\), and the latter is zero when \(e\in F\). The deficit \(D_u\) is always the original mixed fourth deficit. The nonnegative response is the accepted [clock covariance positivity](../work/stopping-query-response.md#positive-residual-response); in particular it applies to a singleton cooling window.

## Singleton score

Let \(\mathcal A_u=\tfrac12D_u\Psi_{0,u}(G)\) be the original charged normalizer. The complete-record vacuum fiber gives

\[
\zeta_u(\alpha)
=
\frac{\left(\prod_iw_{i,R}(x_i)\right)
\left(\prod_{f\in F}t_f(u)^{h(\eta_f)}\right)
\Psi_{0,u}(G\setminus F)}
{\mathcal A_u}.
\tag{SO2}
\]

Since
\[
\partial_u\log\Psi_{0,u}(G\setminus F)=-M_{F,e}(u),
\qquad
\partial_u\log\mathcal A_u=-\delta_e(u)-M_{\varnothing,e}(u),
\]
the exact record score is

\[
\partial_u\log\zeta_u(\alpha)
=\delta_e(u)-T_e(\alpha)+\mathcal M_e(u,F).
\tag{SO3}
\]

Taking its mean at \(u=0\) proves

\[
\boxed{
\delta_e=\mathbb E_{\zeta_0}T_e
-\mathbb E_{\zeta_0}\mathcal M_e(0,F).
}
\tag{SO4}
\]

There is no endpoint-independence assumption here. The product endpoint coefficients in (SO2) are fixed, while their actual tilted marginal is part of \(\zeta_u\). The derivative of their charged normalizer is included in (SO3).

The identity passes to the actual critical law at fixed \(R,e\). The accepted [critical stopping theorem](../work/stopping-core-cost.md#actual-critical-stopping-entropy) gives total-variation convergence of complete records on the common countable record space. At a fixed record, deletion of its finite edge set is a bounded positive local spin tilt, so its vacuum edge mean converges. All \(T_e\) lie in \([0,2]\), and all deletion means lie in \([0,2]\), uniformly in the outer box and record. Their averages therefore converge. The local spin derivative \(\delta_e\) also converges, by the same fixed-window tilt argument. Passing the finite identity (SO4) is sufficient; no unbounded query-count differentiation or global infinite residual-flow law is used.

Equivalently, the limiting singleton likelihood has the accepted uniform bounds \(e^{-2u}\le d\zeta_u/d\zeta_0\le e^{2u}\). Its bounded score retains (SO3) and has mean zero. All critical quantities below are at the baseline \(u=0\), and the notation \(\mathcal M_e(F)\) omits that parameter.

## Original-law occupation bound

Put
\[
q_e=\zeta_0(e\in F,\ h(\eta_e)>0),
\qquad
\pi_e^{\rm sk}=\mathbb P(e\text{ is active in }K_{\rm sk}).
\]
Because \(T_e\le2\mathbf1_{\{e\in F,\ h(\eta_e)>0\}}\), (SO4) and \(\delta_e\ge0\) give

\[
\boxed{
0\le\mathbb E_{\zeta_0}\mathcal M_e(F)
\le2q_e
\le2\pi_e^{\rm sk}
\le2\nu_{R,\mathrm{crit}}(\{x,y\}\subseteq K),
\qquad e=xy.
}
\tag{SO5}
\]

The last event is joint occupation of the two physical endpoints in the original filled collision component. This is not an event for an independent auxiliary current, a different source mixture, or a component sampled after deleting the record.

If \(\mathcal T_{xy}\) denotes the accepted two-hub mass, normalized by
\[
2\mathcal T_{xy}
=D_R\,\nu_{R,\mathrm{crit}}(\{x,y\}\subseteq K),
\]
then the same conclusion is
\[
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le\frac{4\mathcal T_{xy}}{D_R}.
\tag{SO6}
\]
No lower estimate on \(D_R\) has been inserted.

There is also a spin-moment envelope retaining the original deficit. With \(M_i=\sum_z w_{i,R}(z)\sigma_z\), let
\[
F_i(z)=\langle M_i\sigma_z\rangle_c,
\qquad
q_i(z)=-\kappa_c\bigl(\sigma_z,(M_j)_{j\ne i}\bigr).
\]
The accepted [local occupation identity](../work/current-separator-clearing.md#local-covariance-loss-and-occupation) gives \(D_R\nu(z\in K)\le\sum_iF_i(z)q_i(z)\). Hence

\[
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le\frac2{D_R}
\min_{z\in\{x,y\}}\sum_{i=1}^4F_i(z)q_i(z).
\tag{SO7}
\]

The products of shifted spin moments are auxiliary formulas for the original occupation mass. They do not replace its four-profile law. Controlling these ratios on a source-excluding thermal window remains additional work.

## Queried zero and retained edge

In the full homogeneous critical state, let
\[
v_c=2a_c[G_c(0,e_1)-t_c],
\qquad
t_c=\tanh\beta_c,\quad a_c=\frac{t_c}{1-t_c^2}.
\]
The [queried-edge comparison](queried-edge-cost-refund.md#exact-queried-edge-contribution) gives \(0<v_c<1\). Every queried edge loses exactly \(v_c\), even if its queried residue is zero. Define
\[
\mathcal M_e^{\rm ret}(F)
=\mathbf1_{\{e\notin F\}}\mathcal M_e(F),
\]
\[
p_{e,k}=\zeta_0(e\in F,\ h(\eta_e)=k),
\qquad k=0,1,2,
\qquad
n_e=p_{e,0}+p_{e,1}+p_{e,2},\quad q_e=p_{e,1}+p_{e,2}.
\]
Then \(\mathbb E T_e=p_{e,1}+2p_{e,2}\), and the exact split and score yield

\[
\boxed{
\begin{aligned}
\mathbb E\mathcal M_e(F)
&=p_{e,1}+2p_{e,2}-\delta_e,\\
\mathbb E\mathcal M_e^{\rm ret}(F)
&=-v_cp_{e,0}
+(1-v_c)p_{e,1}
+(2-v_c)p_{e,2}
-\delta_e.
\end{aligned}
}
\tag{SO8}
\]

In particular, queried zero residues have the negative coefficient \(-v_c\) in the retained-loss identity. They cannot simply be omitted from the queried-edge count in the exact cost split.

Dropping this negative term, using \(1-v_c\le2-v_c\), and retaining the nonnegative response gives

\[
\boxed{
0\le\mathbb E\mathcal M_e^{\rm ret}(F)
\le(2-v_c)q_e-\delta_e
\le(2-v_c)\pi_e^{\rm sk}
\le(2-v_c)\nu_{R,\mathrm{crit}}(\{x,y\}\subseteq K).
}
\tag{SO9}
\]

One may retain \(-\delta_e\) also in the last two bounds. Another consequence of the nonnegative retained loss is
\[
v_cn_e\le p_{e,1}+2p_{e,2}-\delta_e\le2q_e.
\tag{SO10}
\]
Thus the probability of querying an edge is controlled by its probability of being queried actively, with a fixed factor \(2/v_c\). These are averaged original-law statements, not conditional claims for each individual query prefix.

## Remote estimate

Choose fixed \(C_0\ge1\) containing the physical source supports in the radius-\(C_0\) cube, and retain
\[
S_R=\{z:\textstyle\sum_iw_{i,R}(z)>0\},\qquad
m_R=\min_{\|z\|_\infty\le2C_0R}G_c(0,z),
\]
\[
d_R(z)=\operatorname{dist}_\infty(z,S_R),
\qquad d_R(e)=\min_{z\in e}d_R(z).
\]
Choose the accepted infrared constant \(K_*\ge1\). The [original-law point bound](../work/four-charge-flow.md#spatial-bond-response) is
\[
\nu_{R,\mathrm{crit}}(z\in K)
\le\min\left\{1,\frac{4K_*^2}{m_R^2(1+d_R(z))^2}\right\}.
\]
Applying it to either endpoint in (SO5) and (SO9) gives

\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le C\min\left\{1,\frac1{m_R^2(1+d_R(e))^2}\right\},
}
\tag{SO11}
\]
and the same bound for the retained loss. For every finite window,
\[
\mathbb E_{\zeta_0}\mathcal M_W(0,F)
\le C\sum_{e\in W}
\min\left\{1,\frac1{m_R^2(1+d_R(e))^2}\right\}.
\tag{SO12}
\]

For example \(C=8K_*^2\) is valid in (SO11)–(SO12). At distance at least \(R^{2+\varepsilon}\), \(m_R\ge c_0R^{-2}\) gives the per-edge rate \(O(R^{-2\varepsilon})\). The [credited logarithmic improvement](../work/critical-component-tightness.md#result), \(m_RR^2/\log R\to\infty\), gives uniform vanishing at distance \(R^2/\log R\), now bounded by \(C(\log R/(m_RR^2))^2\). Nonempty finite windows at that distance have the same uniform mean bound after division by their number of edges. Growing-window totals still carry that number.

This improves the earlier inverse-distance envelope for the actual loss. It supplies no corresponding inverse-square estimate for the optimized prediction cost: an upper bound on the smaller actual loss does not bound that larger certificate. The separate vacuum cap \(\mathcal M_e(F)\le v_c\) and geometric estimates remain available for taking minima.

## Entropy substitution obstruction

The obstruction here concerns using the occupation envelope alone in the full or refunded certificate. It is an algebraic consequence of the same score, not a counterexample to a sharper critical retained-loss estimate.

For a finite window \(W\), cool all its tangents by \(t_e(u)=t_ce^{-u}\), and fix \(\tau>0\). Define
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\mathcal K(\tau)=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau),\qquad
\delta_0=-\partial_u\log D_u\big|_{u=0}=\sum_{e\in W}\delta_e.
\]
Write
\[
T=\sum_{e\in W}T_e,\quad
\mathsf n_W=\sum_{e\in W}n_e=\mathbb E|F\cap W|,
\quad
\mathsf q_W=\sum_{e\in W}q_e,\quad
\Pi_W=\sum_{e\in W}\pi_e^{\rm sk},
\]
\[
S(\tau)=\frac{L(\tau)+\mathcal K(\tau)}{\tau},
\qquad
\overline{\mathcal M}_{\tau}(F)
=\frac1\tau\int_0^\tau\mathcal M_W(u,F)\,du.
\]
All averages use the original critical law \(\zeta_0\). The accepted exact identity is
\[
S(\tau)=\mathbb E T-\mathbb E\overline{\mathcal M}_{\tau}(F).
\]
Since the averaged cooled loss is nonnegative,

\[
S(\tau)\le\mathbb E T\le2\mathsf q_W\le2\Pi_W.
\tag{SO13}
\]

Consequently the full certificate obtained solely from (SO5),
\[
\delta_0\ge[S(\tau)-2\Pi_W]_+,
\]
has right side zero. Replacing \(\Pi_W\) by the larger two-root occupation sum, its spin-moment envelope, or its remote point envelope cannot change this conclusion. The sharper raw bound \(\mathbb E\mathcal M_W\le\mathbb E T\) is itself insufficient for the same reason.

For the refunded certificate, use the [homogeneous comparison](queried-edge-cost-refund.md#homogeneous-cooled-comparison)
\[
\overline{\mathcal M}_{\tau}(F)\ge\bar v_c(\tau)|F\cap W|,
\qquad
0<\bar v_c(\tau)\le v_c,
\qquad
\epsilon_c(\tau)=v_c-\bar v_c(\tau).
\]
It follows that
\[
S(\tau)\le2\mathsf q_W-\bar v_c(\tau)\mathsf n_W.
\]
Substituting the retained occupation upper bound \((2-v_c)\mathsf q_W\) into the refunded certificate pays the total budget
\[
U_W(\tau)=(2-v_c)\mathsf q_W+\epsilon_c(\tau)\mathsf n_W.
\]
Its difference from the preceding upper bound on \(S\) is exactly

\[
\boxed{
U_W(\tau)
-[2\mathsf q_W-\bar v_c(\tau)\mathsf n_W]
=v_c(\mathsf n_W-\mathsf q_W)\ge0.
}
\tag{SO14}
\]

Thus \([S(\tau)-U_W(\tau)]_+=0\). Replacing \(\mathsf q_W\) by \(\Pi_W\), or by the larger two-root sum, only increases this budget. Keeping the \(-\delta_0\) term from the summed (SO9) instead causes the unknown response to cancel from both sides; it does not supply a positive lower bound. A genuinely smaller retained-loss estimate, additional compensation, or information beyond this occupation substitution is required.

The observation does not rule out taking the minimum with a distinct stronger bound, obtaining a useful coefficient through additional geometry, or proving the desired positive fourth deficit by another argument.

## Independent-current comparison warning

This separate finite-graph calculation explains why an independent full-graph vacuum hit of an enlarged collision set cannot be identified with its original two-root occupation. It is not used in (SO4)–(SO14).

Take the induced cubic tree with hub \(v_0=0\), four fixed source leaves
\[
(-1,0,0),\quad(0,-1,0),\quad(0,0,1),\quad(0,0,-1),
\]
and a neutral branch \(v_j=(j,0,0)\), \(1\le j\le L+1\), where \(L\ge1\). Give every edge the same tangent \(t=t_c\). Use unit weights at the four source leaves; these fixed point weights can be realized at lattice scale one by four fixed disjoint smooth bumps. This calibration is separate from, and never substituted into, the main theorem's original profile family.

In the two source currents, the four source spokes force all four marks into the hub component. On every neutral-branch edge, each current has even multiplicity independently, so their union opens the edge with probability
\[
q=1-\cosh(\beta_c)^{-2}=t_c^2.
\]
Thus the original collision component \(K\) contains the star and an initial branch run of independent \(q\)-open edges. Let \(\omega\) be an independent full-graph vacuum double-current support; its edges on this tree are also independent with open probability \(q\).

For \(x=v_L\), \(y=v_{L+1}\), direct path counting gives

\[
\boxed{
\nu(\{x,y\}\subseteq K)=q^{L+1},
\qquad
\mathbb P_{\nu\otimes\mathbb P^{00}}
\bigl(x\leftrightarrow y,\ C_x(\omega)\cap K\ne\varnothing\bigr)
=[1+L(1-q)]q^{L+1}.
}
\tag{SO15}
\]

Indeed, if the initial run of \(K\) has length \(j<L\), its probability is \((1-q)q^j\), and the auxiliary current must open the \(L+1-j\) edges from \(v_j\) to \(y\). Each of these \(L\) disjoint cases contributes \((1-q)q^{L+1}\). If the run reaches \(x\), an event of probability \(q^L\), the auxiliary edge \(xy\) alone suffices and contributes \(q^{L+1}\). The ratio in (SO15) is \(1+L(1-q)\), which is unbounded.

This disproves only a universal constant comparison between that independent-vacuum event for the enlarged set \(K\) and original \(K\) two-root occupation on such finite graphs. It does not disprove a statement for the actual queried endpoint set \(U\), a homogeneous full-lattice estimate, or a bound retaining further structure. On this tree, the actual active stopping core is just the four-source star; a queried zero on the neutral branch does not propagate the exploration. In particular \(U\) is not the random decorated set \(K\). Every vacuum residue on a tree is identically zero, and edge deletion leaves a forest, so the actual retained deletion loss is zero. The auxiliary event measures information absent from that true loss.

## Verification and scope

The score shortcut and the full and refunded nonpositivity mechanisms were independently reconstructed by the thermodynamic-limit author before this manuscript was written. The [independent complete actual-file review](stopping-loss-occupation-review.md) passed (SO1)–(SO15), including the original-law normalization, queried-zero terms, inverse-square bound, both substitution obstructions, and the separate tree calculation. It discloses the reviewer's participation in the earlier query-score framework. The tree calculation is an exact path computation, with no numerical experiment.

The proved gain is an original-law occupation reduction and a stronger remote bound for the actual loss. No source-scale estimate of the relevant original occupation ratio, improved prediction-cost bound, positive entropy bracket, or nonzero continuum fourth deficit is established. No auxiliary current-law comparison is assumed in the main argument. No navigation edit, peer-file edit, or commit was made.
