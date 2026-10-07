# Plane marks and double-vacuum clearing

Date: 2026-10-07. This note combines the newly reviewed square-root contact theorem with an inherited exact clearing identity. It proves a positive cumulative covariance loss for the actual critical model, on selected scales and for the specific independent-mark, double-vacuum experiment below. No power-law exponent or field-law premise is imposed. The [independent review](plane-vacuum-clearing-review.md) records the proof audit and dated supplements. Their scope includes equations (1)–(16), the smooth-source extension and ordered exhaustion, the fixed-source query obstruction (17)–(24), and the contact-selection bounds (25)–(30).

## Finite clearing identity

Let \(H\) be a finite graph with nonnegative Ising couplings and zero field. Write \(G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H\) and let \(\mathcal Z_H^A\) be its current partition sum with parity source set \(A\). A current here has full integer edge occupations. Sample two independent sourceless currents, and for a deterministic mark set \(B\subset H\) let \(S(B)\) be the union of every positive-support component of their sum meeting \(B\). Isolated marked vertices are included. Put \(D(B)=H\setminus S(B)\), with the induced free Ising law on this graph, and extend \(G_{D(B)}(x,y)\) by zero if either labelled endpoint was removed.

For distinct \(x,y\) with \(G_H(x,y)>0\), let \(P_H^{xy,0}\) be the independent product of a current with sources \(\{x,y\}\) and a sourceless current. Its total positive-support component \(C_x\) contains both endpoints. Then

\[
\boxed{
\mathbb E_H^{0,0}G_{D(B)}(x,y)
=G_H(x,y)P_H^{xy,0}(C_x\cap B=\varnothing).
}
\tag{1}
\]

This is the inherited [clearing identity, (15b)](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md#clearing-the-observed-current-component). Its exact partition proof matters for identifying the experiment. Reveal the complete internal current record \(r\) of all components touching \(B\), with vertex union \(S\); all crossing occupations in both currents are zero. If \(W(r)\) denotes the revealed weight and \(D=H\setminus S\), its double-vacuum probability is

\[
\frac{W(r)(\mathcal Z_D^\varnothing)^2}
{(\mathcal Z_H^\varnothing)^2}.
\tag{2}
\]

Multiplication by \(G_D(x,y)=\mathcal Z_D^{\{x,y\}}/\mathcal Z_D^\varnothing\) replaces the numerator by \(W(r)\mathcal Z_D^{\{x,y\}}\mathcal Z_D^\varnothing\), taken as zero if a label is absent. Summing these records is exactly the unnormalized sourced-plus-vacuum mass whose source component avoids \(B\). Its total normalizer is \(\mathcal Z_H^{\{x,y\}}\mathcal Z_H^\varnothing=G_H(x,y)(\mathcal Z_H^\varnothing)^2\), proving (1). If \(G_H(x,y)=0\), both covariance sides are zero by ferromagnetic monotonicity; no source probability with zero normalizer is needed.

Let \(\Pi\subset H\) be finite and mark its vertices independently with probabilities \(p_z\), independently of the currents. Averaging (1) gives

\[
\frac{\mathbb E_{B,0,0}G_{D(B)}(x,y)}{G_H(x,y)}
=E_H^{xy,0}\prod_{z\in C_x\cap\Pi}(1-p_z).
\tag{3}
\]

For deterministic nonnegative arrays \(w^+,w^-\) with disjoint supports and positive cross covariance, set

\[
C_H(w^+,w^-)=\sum_{x,y}w_x^+w_y^-G_H(x,y),
\qquad
Q_H=\sum_{x,y}\frac{w_x^+w_y^-G_H(x,y)}{C_H(w^+,w^-)}P_H^{xy,0}.
\tag{4}
\]

Only pairs with positive numerator are included. The same ratio identity holds after replacing the left side of (3) by \(\mathbb E C_{D(B)}(w^+,w^-)/C_H(w^+,w^-)\) and its right side by the expectation under \(Q_H\). The coefficients remain fixed and are zeroed at deleted vertices. They may depend deterministically on the scale, but not on the sampled currents or marks.

## Actual critical contact input

Now use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Write

\[
\Lambda_R=[-R,R]^3\cap\mathbb Z^3,
\quad \chi_R=\sum_{z\in\Lambda_R}G(z),
\quad A_R^\pm=\pm3Re_1+\Lambda_R,
\quad \Pi_R=\{0\}\times[-R,R]^2.
\tag{5}
\]

The peer [square-root contact proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), SQ9–SQ19, supplies a deterministic sequence \(R_j\to\infty\), numbers \(h_j>0\), and model-dependent positive constants such that, with \(R=R_j\) and \(s_R=(R+1)^2h_j\),

\[
\chi_R\asymp(R+1)^3h_j,
\qquad s_R\ge c\sqrt{R+1},
\qquad
c s_R\le E^{xy,0}M_R\le C s_R,
\quad E^{xy,0}M_R^2\le C s_R^2,
\tag{6}
\]

where \(M_R=|C_x\cap\Pi_R|\), uniformly in \(x\in A_R^+\), \(y\in A_R^-\). The proof uses the actual logarithmic bubble lower bound to select an axial past-scale envelope with exponent \(3/2\). This envelope is a selected-scale estimate, not an assumed correlation exponent. The one- and two-hit formulas concern the full sourced-plus-vacuum total component, including its attached vacuum paths.

Define the deterministic scale

\[
a_R=\frac{R+1}{\chi_R}.
\]

Paley–Zygmund and (6) give constants \(b,c_*>0\), independent of the selected radius and endpoints, with

\[
P^{xy,0}(a_R M_R\ge b)\ge c_*,
\qquad E^{xy,0}(a_R M_R)\le C,
\qquad a_R\le C(R+1)^{-1/2}.
\tag{7}
\]

In particular, the normalizing scale in (7) retains \(\chi_R/(R+1)\); replacing it merely by the sufficient threshold \(\sqrt R\) would lose this correlation-adapted budget.

## Uniform mark-strength certificate

For every \(\lambda\ge0\), mark each vertex of \(\Pi_R\) independently with probability

\[
p_R(\lambda)=1-\exp(-\lambda a_R).
\tag{8}
\]

Sample an independent pair of original sourceless currents and delete all their components touching at least one mark. In the actual infinite state the deleted union is almost surely finite for each fixed \(R\); the ordered exhaustion justification follows below. Let \(D_R(\lambda)\) denote the remaining induced graph. Formula (3) becomes the exact Laplace transform

\[
\boxed{
\frac{\mathbb E G_{D_R(\lambda)}(x,y)}{G(x-y)}
=E^{xy,0}e^{-\lambda a_R M_R}.
}
\tag{9}
\]

Consequently, with the same \(b,c_*\) for every \(\lambda\), every selected \(R\), and every allowed endpoint pair,

\[
\boxed{
c_*(1-e^{-b\lambda})
\le 1-\frac{\mathbb E G_{D_R(\lambda)}(x,y)}{G(x-y)}
\le \min\{1,C\lambda\}.
}
\tag{10}
\]

The lower bound uses the event in (7); the upper bound uses \(1-e^{-t}\le t\) and the first moment. Set \(\delta_\lambda=c_*(1-e^{-b\lambda})\). Averaging under the exact mixture (4) gives

\[
\boxed{
\mathbb E C_{D_R(\lambda)}(w^+,w^-)
\le(1-\delta_\lambda)C(w^+,w^-)
}
\tag{11}
\]

for arbitrary deterministic nonnegative arrays on the opposite blocks. Every fixed \(\lambda>0\) therefore removes a fixed positive fraction of their cross covariance. The certificate is uniform over all strengths. It does not assert that the remaining covariance tends to zero as \(\lambda\to\infty\).

The exact expected number of marks and its useful upper bound are

\[
\mathbb E|B_R(\lambda)|
=|\Pi_R|(1-e^{-\lambda a_R})
\le\lambda|\Pi_R|\frac{R+1}{\chi_R}
\asymp \lambda\frac{R^3}{\chi_R}.
\tag{12}
\]

The comparison in the final expression refers to the upper-budget quantity. Since \(a_R\to0\), for each fixed \(\lambda>0\) the exact expectation is asymptotic to \(\lambda|\Pi_R|a_R\), and hence comparable to \(\lambda R^3/\chi_R\). In particular \(p_R(\lambda)=O_\lambda(R^{-1/2})\) and \(\mathbb E|B_R(\lambda)|=O_\lambda(R^{3/2})\). These asymptotic budget statements are at fixed strength; the exact formula and (10) hold for every strength. This counts marks, not deleted vertices or their total current occupation.

## Cumulative component query and bulk source

Fix the marks, order them deterministically, and expose their double-vacuum components successively. Let \(D_0=H\). At a mark already removed, do nothing and put \(v_j=0\). Otherwise the next mark \(z_j\) is in \(D_{j-1}\), its entire current component is removed, and

\[
v_j(x)=\mathbf1_{\{x\in D_{j-1}\}}G_{D_{j-1}}(x,z_j).
\]

The complement currents are conditionally fresh independent sourceless currents on \(D_{j-1}\). The singleton clearing identity therefore gives the inherited exact rank-one decomposition

\[
G_H-\mathbb E G_{D(B)}
=\mathbb E\sum_j v_jv_j^{\mathsf T}.
\tag{13}
\]

It also follows directly from [the same source, (15c)](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md#clearing-the-observed-current-component). Combining (11) and (13), then averaging the marks, proves the positive cumulative loss

\[
\mathbb E\sum_j (w^+\!\cdot v_j)(w^-\!\cdot v_j)
\ge\delta_\lambda C(w^+,w^-).
\tag{14}
\]

This accounts for puncturing at every step within this one mark batch. These queries are rooted sourceless double-current queries at the successive marked vertices. In a paired-label description their source labels are \((z_j,z_j)\), whose parity source set is empty. Their root changes with the query; it is not the fixed bulk source used in a sourced deletion history.

There is also an actual bulk variance consequence. Set

\[
\Gamma_R^2=\operatorname{Var}\sum_{x\in\Lambda_R}\sigma_x,
\qquad U_R^\pm=\Gamma_R^{-1}\sum_{x\in A_R^\pm}\sigma_x,
\qquad c_R=\operatorname{Cov}(U_R^+,U_R^-).
\]

Translation invariance gives \(\operatorname{Var}(U_R^\pm)=1\). On the selected scales, SQ15 bounds every cross-block correlation below by \(c h_j\), while the same past-scale shell sum used for SQ14 gives \(\chi_{2R}\le C(R+1)^3h_j\). Hence

\[
\Gamma_R^2\le|\Lambda_R|\chi_{2R}\le C(R+1)^6h_j,
\qquad c_0\le c_R\le1
\tag{15}
\]

for one \(c_0>0\). Use the unchanged deterministic coefficients of

\[
W_R=\frac{U_R^++U_R^-}{\sqrt{2+2c_R}},
\qquad \operatorname{Var}(W_R)=1,
\]

on each remaining graph, with zero coefficients at removed vertices. The two self-variance losses are nonnegative, and the cross loss is at least \(\delta_\lambda c_R\). Thus

\[
\boxed{
\mathbb E\operatorname{Var}_{D_R(\lambda)}(W_R)
\le1-\frac{c_0}{2}\delta_\lambda.
}
\tag{16}
\]

This is a fixed positive loss for a normalized positive bulk source under the specific mark-driven clearing law.

The same conclusion holds for fixed nonnegative, nonzero smooth profiles \(f^\pm\in C_c^\infty(\pm3e_1+(-1,1)^3)\). Set \(L_R^\pm=\sum_x f^\pm(x/R)\sigma_x\), and normalize \(W_R^f=(L_R^++L_R^-)/\sqrt{\operatorname{Var}(L_R^++L_R^-)}\) before clearing. For all sufficiently large selected radii, the Riemann sums give \(\sum_xf^\pm(x/R)\ge c_fR^3\), while the profiles have a fixed finite supremum. SQ15 therefore gives \(\operatorname{Cov}(L_R^+,L_R^-)\ge c_fR^6h_j\); the shell estimate used in (15) bounds each self-variance, and hence the total variance, above by \(C_fR^6h_j\). Applying (11) and retaining the nonnegative self-variance losses yields \(\mathbb E\operatorname{Var}_{D_R(\lambda)}(W_R^f)\le1-\kappa_f\delta_\lambda\) with \(\kappa_f>0\) independent of the selected radius and strength. The profiles need not be reflection matched. The coefficients remain those of the original normalized smooth bulk source throughout the mark-driven clearing experiment.

## Fixed-source query obstruction

Date: 2026-10-07. A fixed bulk-source deletion chain cannot literally reproduce the independent-mark clearing experiment at a vanishing-loss horizon, even by grouping many marks into each deleted component. The conclusion below requires the genuine bulk query kernel conditional on the entire history, including the mark seed.

First let \(H\) be finite, let \(w\ge0\) be nonzero, and write
\[
V=\operatorname{Var}_H\sum_xw_x\sigma_x,\qquad
D=-\kappa_{4,H}\!\left(\sum_xw_x\sigma_x\right),\qquad
\delta=\frac{D}{2V^2},\qquad
F_H(z)=\sum_xw_xG_H(x,z),\qquad W=\sum_xw_x.
\tag{17}
\]
Use the [actual query law \(Q_{w,A}\)](annealed-defect-deletion.md#finite-model-and-intrinsic-weight): choose the ordered source pair with weights \(w_aw_bG_A(a,b)/V_w(A)\), sample the sourced and vacuum currents, and delete the complete component of the marked source. The coefficients of \(w\) are restricted to each remainder without retuning.

Independently mark a nonempty finite set \(\Pi\subset H\) with a common probability \(p\in(0,1]\). Let \(B\) be the mark set and \(M=p|\Pi|\). Starting from \(A_0=H\), require the conditional law of every query, given all preceding records and \(B\), to be exactly \(Q_{w,A_j}\). At source extinction use the empty-component cemetery rule. A stopping decision may depend on the marks and the query record. If it stops before a deterministic cap \(m\), pad the history to \(m\) with further genuine queries. The removed union of the original stopped procedure is contained in that of the padded chain.

The transition kernel of the padded chain does not depend on \(B\). Induction on the number of queries therefore shows that the component and domain sequence \((K_j,A_j)\) is independent of \(B\); this assertion does not include the retained marks or stopping flags themselves. This is where retaining the exact conditional query law is essential. For every \(0<\varepsilon\le1\), the padded chain satisfies the finite bound
\[
\boxed{
\mathbb P\!\left(B\ne\varnothing,
 |B\cap(H\setminus A_m)|\ge\varepsilon|B|\right)
\le e^{-M/8}
 +\frac{4m}{\varepsilon|\Pi|}
       \sum_{z\in\Pi}\frac{F_H(z)^2}{V}
 +4m\delta.
}
\tag{18}
\]
The same upper bound applies to any of the allowed stopped procedures.

To prove it, set \(V_j=V_w(A_j)\), let \(\tau\) be the first \(j\) with \(V_j<V/2\), and put \(U_m^*=H\setminus A_{m\wedge\tau}\). Before \(\tau\), the exact [one-visit identity](visited-deletion-loss.md), equation (3), and ordinary GKS give
\[
Q_{w,A_j}(z\in K_{j+1})
=\frac{F_{A_j}(z)^2}{V_j}
\le\frac{2F_H(z)^2}{V},\qquad
\mathbb E|B\cap U_m^*|
=p\,\mathbb E|\Pi\cap U_m^*|
\le2mp\sum_{z\in\Pi}\frac{F_H(z)^2}{V}.
\tag{19}
\]
Here \(F_A\) is extended by zero off \(A\). Distinct deleted components are disjoint, so their visit indicators sum to the stopped-union indicator. The independence already proved applies also to this variance-stopped history.

The [annealed loss budget](annealed-defect-deletion.md#actual-successive-deletion), equation (16), gives \(\mathbb P(\tau\le m)\le4m\delta\), by monotonicity of \(1-V_j/V\) and Markov's inequality. Also \(\mathbb P(|B|<M/2)\le e^{-M/8}\). On the complement of this last event, removing an \(\varepsilon\)-fraction of the marks requires at least \(\varepsilon M/2\) removed marks. Apply Markov's inequality to (19), and add the probability of \(\tau\le m\), to obtain (18). In particular, the factor \(p\) cancels from the second term. Marks already lying in a removed component are counted once, regardless of whether a separate rooted query would have been skipped.

For use at the bulk scale, a finite universal defect lower bound follows from the already reviewed [visited-loss identities](visited-deletion-loss.md), equations (3), (8), and (9). Those identities give \(p_x=F_H(x)^2/V\le m_x\) and \(\delta=\sum_xw_xF_H(x)m_x/V\). Weighted Hölder, together with \(\sum_xw_xF_H(x)=V\), yields
\[
\boxed{
\delta\ge\frac{\sum_xw_xF_H(x)^3}{V^2}
\ge\frac{V}{W^2}.
}
\tag{20}
\]
All quantities in this inequality use the original source and original finite graph.

Now take the unnormalized two-block source \(w_R=\mathbf1_{A_R^+}+\mathbf1_{A_R^-}\), or the fixed smooth source \(w_R(x)=f^+(x/R)+f^-(x/R)\) used after (16). Multiplying either by its original normalizing constant changes neither its query law nor any ratio in (18) or (20). In the original critical state write \(V_R,F_R,W_R^{\rm mass}\) for the quantities in (17), and set \(\gamma_R=\chi_R/R^3\). These sources satisfy
\[
W_R^{\rm mass}\asymp R^3,\qquad
V_R\asymp R^3\chi_R,\qquad
\sup_{z\in\Pi_R}F_R(z)\le C\chi_R.
\tag{21}
\]
Indeed, each source is bounded and supported in a fixed multiple of the scale box. Fixed-factor susceptibility comparison gives the upper bounds. The block source has a positive cube of side comparable to \(R\); each smooth nonzero nonnegative source has such a cube on which its coefficients are bounded below. Pair overlap in that cube, followed by the same fixed-factor comparison, gives the variance lower bound. The comparison itself has the elementary covariance proof recorded in [contact covariance](anisotropic-contact-covariance.md#susceptibility-and-bubble-comparison), equation (64), and assumes no power law. Riemann sums give the smooth source-mass comparison.

Since \(|\Pi_R|\asymp R^2\), equations (20)–(21) imply
\[
\frac1{|\Pi_R|}\sum_{z\in\Pi_R}\frac{F_R(z)^2}{V_R}
\le C\gamma_R,
\qquad \delta_R\ge c\gamma_R.
\tag{22}
\]
For each fixed \(R\), the same bounds hold with uniform constants in all sufficiently large finite free outer boxes: their covariances are bounded above by the original critical covariance, and their source variance converges to \(V_R>0\). The source coefficients and their mass are unchanged once the box contains their support. Their fourth defects also converge at this fixed scale.

Apply (18) there, then take the outer-box limit superior at fixed \(R,m,p\). With \(M=p|\Pi_R|\), this gives
\[
\boxed{
\limsup_{H\uparrow\mathbb Z^3}
\mathbb P_H\!\left(B\ne\varnothing,
 |B\cap(H\setminus A_m)|\ge\varepsilon|B|\right)
\le e^{-M/8}+\frac{C}{\varepsilon}m\delta_R.
}
\tag{23}
\]
This ordered statement does not assume an infinite-volume law for a growing adaptive history. Its finite bound is valid for every \(p>0\), including probabilities that depend on \(R\).

For the marks in (8), fix \(\lambda>0\) and use the selected radii. Equation (7) gives \(a_R\to0\), so \(M\asymp\lambda R^3/\chi_R\). The actual infrared bound \(\chi_R\le CR^2\) makes \(M\to\infty\). Consequently, whenever the deterministic query caps satisfy \(m_R\delta_R\to0\),
\[
\boxed{
\lim_{j\to\infty}\limsup_{H\uparrow\mathbb Z^3}
\mathbb P_H\!\left(B_{R_j}(\lambda)\ne\varnothing,
 |B_{R_j}(\lambda)\cap(H\setminus A_{m_{R_j}})|
 \ge\varepsilon|B_{R_j}(\lambda)|\right)=0.
}
\tag{24}
\]
Thus grouping marks within complete bulk-query components does not remove a fixed positive fraction of this independent mark set at the vanishing-loss horizon. The double-vacuum clearing union contains every mark, including isolated marks and marks whose later rooted query is skipped. Literal reproduction or domination of that union by the specified bulk-query procedure would require covering all those marks, which (24) excludes.

This obstruction is restricted to the stated joint experiment: the independent mark seed is retained, and every bulk query has its exact fixed-source conditional law. It gives no result for arbitrary couplings with hidden or resampled marks, changes of the source distribution, or removal of a smaller subset chosen because it carries most of the covariance loss. It does not bound the spin-posterior correction discussed below.

## Contact selection and bulk variance loss

Date: 2026-10-07. Two natural selections of an original bulk component also have small variance loss when its fourth defect is small: weighting by its number of plane contacts, and conditioning on hitting the independent plane marks. The latter bound is uniform over every strength \(\lambda>0\). These estimates concern the loss of the selected bulk component itself and require no coverage of the mark set.

First work in a finite free graph \(H\), with the same disjoint nonnegative sources \(w^+,w^-\), \(w=w^++w^-\), and positive cross covariance \(C_H\) as in (4). Use the original \(V,D,\delta,F_H\) from (17), and define
\[
U_H(z)=-\kappa_{4,H}(M_w,M_w,M_w,\sigma_z),\qquad
\ell_H(K)=1-\frac{V_w(H\setminus K)}{V},\qquad
M_R(K)=|K\cap\Pi_R|.
\]
Let \(Q_{\times,H}\) be the cross-pair component law in (4), and let \(Q_{w,H}\) be the actual bulk-source law in (17). Reversing the ordered source pair leaves its component law unchanged. Therefore the latter law has the exact mixture
\[
\boxed{
Q_{w,H}=\alpha_H Q_{\times,H}+(1-\alpha_H)Q_{{\rm same},H},
\qquad \alpha_H=\frac{2C_H(w^+,w^-)}{V}.
}
\tag{25}
\]
Here \(Q_{{\rm same},H}\) denotes the normalized mixture of pairs from the same source support. The original source coefficients occur in both laws without retuning.

The finite [visited-loss bound](visited-deletion-loss.md#conditional-loss), equations (3) and (8), applies to every observed vertex, including the source-free plane. It gives
\[
E_{Q_{w,H}}[\ell_H\mathbf1_{\{z\in K\}}]
\le \frac{F_H(z)U_H(z)}{V^2}.
\]
Terms with \(F_H(z)=0\) vanish. Summing and using (25), together with \(E_{Q_{w,H}}\ell_H=\delta\), proves the finite inequalities
\[
\boxed{
E_{Q_{\times,H}}\ell_H\le\frac{\delta}{\alpha_H},
\qquad
E_{Q_{\times,H}}[\ell_H M_R]
\le\frac1{\alpha_H V^2}\sum_{z\in\Pi_R}F_H(z)U_H(z).
}
\tag{26}
\]
The factor \(V^2\) retains both original normalizers; no current remainder variance has replaced it.

Now use the selected critical scales and either of the fixed two-block sources from (21). Put \(t_R=\chi_R/(R+1)\), so \(a_Rt_R=1\) and \(t_R\asymp s_R\) from (6). The compact-source spatial bound [visited deletion loss, (16)](visited-deletion-loss.md#compact-source-plateau) applies to \(w_R=f^+(\cdot/R)+f^-(\cdot/R)\) and the entire fixed observation box containing \(\Pi_R\):
\[
\sup_{z\in\Pi_R}U_R(z)\le C D_R/R^3.
\]
Its positive plateau may lie in either source block; the observation plane need not lie in that plateau. Only this bound on \(U_R\) is used, so no lower bound on the plane potential is needed. For the block-indicator source, choose a fixed smooth envelope above both blocks and a nonzero smooth positive bump below the source inside one block. Fourth-tensor positivity bounds \(U_{w_R}\) by the envelope response, while the credited positive fourth-root norm and finite translation cover bound the envelope defect by a constant times the bump defect, and hence by \(D_R\). This gives the same bound for the block source. All envelopes, bumps, and cover constants are fixed independently of \(R\).

Together with (21), this yields
\[
\boxed{
\sup_{z\in\Pi_R}F_R(z)\le C\chi_R,\qquad
\frac1{V_R^2}\sum_{z\in\Pi_R}F_R(z)U_R(z)
\le C\delta_R t_R.
}
\tag{27}
\]
The cross-covariance comparison in (15) and its smooth-source extension gives \(\alpha_R\ge c>0\). The contact bounds (6) give \(E_{Q_{\times,R}}M_R\asymp t_R\). For each fixed selected \(R\), convergence of the finitely many original moments \(F_H(z),U_H(z),V_H,D_H,C_H\), and of the contact first moments makes these same comparisons valid in all sufficiently large true free outer boxes, with uniform constants. In particular (26) then gives \(E_{Q_{\times,H}}[\ell_HM_R]\le C\delta_Ht_R\). The closed-component exhaustion below also passes the law of the finite-valued contact count \(M_R\) under this finite endpoint mixture. Reducing the quantile constants \(b,c_*\) in (7) by fixed factors if necessary therefore gives one fixed-\(R\) tail of boxes on which that quantile holds. This tail is independent of \(\lambda\).

Define the contact-size-biased component law by its exact density
\[
\boxed{
\frac{dQ^*_{\times,H}}{dQ_{\times,H}}(K)
=\frac{M_R(K)}{E_{Q_{\times,H}}M_R},
\qquad
E_{Q^*_{\times,H}}\ell_H\le C\delta_H.
}
\tag{28}
\]
This follows by dividing the preceding joint bound by the positive contact mean. The right side uses the fourth defect of the original bulk source, rather than a defect recomputed under the selected component law.

For the other selection, let \(q_\lambda(K)=1-e^{-\lambda a_RM_R(K)}\), and condition the cross-pair component to hit the independent marks with probability (8). Averaging the mark seed gives the exact law
\[
\boxed{
\frac{dQ^{\mathrm{hit},\lambda}_{\times,H}}{dQ_{\times,H}}(K)
=\frac{q_\lambda(K)}{E_{Q_{\times,H}}q_\lambda},
\qquad
\sup_{\lambda>0}E_{Q^{\mathrm{hit},\lambda}_{\times,H}}\ell_H
\le C\delta_H.
}
\tag{29}
\]
Indeed, (26)--(27) and \(q_\lambda\le\min\{1,\lambda a_RM_R\}\) bound the numerator by \(C\delta_H\min\{1,\lambda\}\). The contact quantile in (7), valid on the same fixed-scale tail of outer boxes, bounds its denominator below by
\(c_*(1-e^{-b\lambda})\ge c\min\{1,\lambda\}\).
Thus the constant in (29) is independent of the strength, including strengths depending on \(R\) or on the outer box.

To state the passage precisely, first fix the selected radius \(R\), use \(a_R\) from the original infinite state, and perform each finite experiment with its own original variance and defect. The uniform finite-tail estimates and \(\delta_H\to\delta_R\) give
\[
\boxed{
\limsup_{H\uparrow\mathbb Z^3}E_{Q^*_{\times,H}}\ell_H
\le C\delta_R,\qquad
\limsup_{H\uparrow\mathbb Z^3}\sup_{\lambda>0}
E_{Q^{\mathrm{hit},\lambda}_{\times,H}}\ell_H
\le C\delta_R.
}
\tag{30}
\]
Only afterward does \(R\) vary along the selected sequence. No outer-box threshold uniform in \(R\) is asserted, and no infinite adaptive history is needed.

The selection changes the component law by exactly the displayed density, while retaining the original source coefficients, couplings, and loss normalizer. Consequently these two selections have vanishing mean bulk loss on any branch with \(\delta_R\to0\), despite the positive marked-plane clearing loss in (16). This is a restriction on contact-size bias and independent-mark-hit conditioning. It supplies no conclusion about arbitrary event tilts, different component couplings, or other subsets selected for their covariance-loss contribution.

## Whole-plane contact localization

Date: 2026-10-07. The inherited reflected-current screen gives a uniform reduction from the entire separating plane to a large finite patch, on the original selected radii. No power law is needed.

Fix \(R=R_j\), \(x\in A_R^+\), \(y\in A_R^-\), and the original law \(P^{xy,0}\). Retain the entire component \(C_x\) in the positive support of the sourced and vacuum currents, including every attached vacuum path. For an integer \(L\ge8\), put
\[
\Pi_\infty=\{z:z_1=0\},\qquad
M_{R,L}=|C_x\cap\Pi_{LR}|,\qquad
M_{R,\infty}=|C_x\cap\Pi_\infty|.
\tag{31}
\]
The normalization remains \(a_R=(R+1)/\chi_R\), independent of \(L\). Finiteness of the last count follows from the proof below.

The finite free-graph screen in [white-source occupation](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen), (7)–(10), states
\[
G_H(x,y)P_H^{xy,0}(C_x\not\subset\Lambda_{LR})
\le2\sum_{i=1}^3\sum_{\epsilon=\pm1}
G(x-\theta_{i,\epsilon}y),
\qquad
(\theta_{i,\epsilon}y)_i=2\epsilon(LR+1)-y_i.
\tag{32}
\]
The other coordinates are unchanged. Here \(H\) is any sufficiently large finite free outer box; the covariances on the right are those of the original infinite state. The planes are the external boundary planes of the closed cube \(\Lambda_{LR}\). This screen concerns the whole augmented component: its avoidance decomposition retains the exact factors \((Z_{H\setminus S}/Z_H)^2\). Exterior-edge monotonicity and the common-torus reflection argument give the coefficient \(2\) for each face. The cited section requires no white-tangent assumption.

The event on the left passes to the prescribed infinite current law at fixed \(R,L\). Indeed, let \(F\) contain the internal edges of \(\Lambda_{LR}\) and its edges to the finite external vertex boundary. Escape occurs exactly when a positive-support path from \(x\) first reaches that boundary using \(F\); it is a finite cylinder event. For a current with finite source set \(A\) and a fixed count vector \(k\) on \(F\), direct current expansion gives
\[
P_H^A(n|_F=k)=
\left(\prod_{e\in F}\frac{J_e^{k_e}}{k_e!}\right)
\frac{E_H\!\left[
\sigma_{A\triangle\partial k}
e^{-\sum_{e\in F}J_e\sigma_u\sigma_v}
\right]}{E_H\sigma_A},
\qquad e=\{u,v\}.
\tag{33}
\]
Apply this to \(A=\{x,y\}\) and \(A=\varnothing\). Finite-spin convergence gives the point probabilities, while
\(E_H^A n_e=J_eE_H\sigma_{A\triangle\{u,v\}}/E_H\sigma_A
\le J_e/E_H\sigma_A\)
gives tightness of the finite count vectors. Their denominators tend respectively to \(G(x-y)>0\) and one. Thus the independent pair's finite count laws converge in total variation. Dividing (32) by its own \(G_H(x,y)\) and exhausting \(H\) therefore passes the escape probability without assuming component finiteness.

Write \(q(s)=G(se_1)\). The primary [sliding infrared bound](https://arxiv.org/html/1912.07973v4#S5.SS3), Theorem 5.6, (5.24), and MMS give, for every integer \(s\ge R\),
\[
q(s)\le C\frac{\chi_s}{s^3}
\le C\frac{\chi_R}{sR^2}
\le C h_j\frac{R}{s}.
\tag{34}
\]
The last step is SQ14, with \(R\ge1\). Since both endpoints lie in \(\Lambda_{4R}\), every image separation in (32) has infinity norm at least \(2(LR+1)-8R\ge LR\). MMS and (34) bound each numerator by \(Ch_j/L\), while SQ15 gives \(G(x-y)\ge h_j\). Consequently, with \(\rho_L=\min\{1,C/L\}\),
\[
\boxed{
P^{xy,0}(C_x\not\subset\Lambda_{LR})\le\rho_L,\qquad
d_{\rm TV}\!\left(
\mathcal L(a_RM_{R,L}),\mathcal L(a_RM_{R,\infty})
\right)\le\rho_L.
}
\tag{35}
\]
The constant is uniform in \(j,x,y,L\). At fixed \(R,x,y\), sending \(L\) to infinity first proves that \(C_x\) is finite almost surely. Under the original common sample, the two counts agree whenever \(C_x\subset\Lambda_{LR}\), proving the second assertion. Total variation here is \(\sup_E|P(E)-Q(E)|\); it compares these two contact observables, without replacing the current experiment by a new free-box law.

In particular, simultaneously for every \(\lambda\ge0\) and \(\varepsilon\ge0\),
\[
\boxed{
\begin{aligned}
0&\le E^{xy,0}e^{-\lambda a_RM_{R,L}}
       -E^{xy,0}e^{-\lambda a_RM_{R,\infty}}\le\rho_L,\\
0&\le P^{xy,0}(a_RM_{R,L}\le\varepsilon)
       -P^{xy,0}(a_RM_{R,\infty}\le\varepsilon)\le\rho_L,\\
P^{xy,0}(M_{R,L}=0)&\le\rho_L.
\end{aligned}
}
\tag{36}
\]
For the last line, the finite component contains the two opposite-side sources and therefore meets the entire plane. More generally (35) bounds the absolute expectation difference of any \([0,1]\)-valued measurable function of the normalized count. Every deterministic endpoint mixture, including (4), inherits the same bounds. Finite-patch clearing still uses (3) with marks of probability \(1-e^{-\lambda a_R}\) on \(\Pi_{LR}\); the whole-plane expression in (36) is its contact Laplace limit.

Thus the patch error is uniform before any strength or threshold limit, and \(L\) may tend to infinity after the source-scale limit. This does not prove that \(a_RM_{R,\infty}\) stays away from zero in probability as \(R=R_j\to\infty\). In particular, decay of the limiting Laplace transform as \(\lambda\to\infty\), or of the small-positive-occupation tail as \(\varepsilon\downarrow0\), remains unproved.

The screen is inherited; the addition is its fixed-cross-endpoint application using SQ14–SQ15 and the resulting strength-uniform plane truncation. The earlier [native localization theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), (22)–(23), concerns complete native parity records under a same-source endpoint average. Its (18)–(20) also record the sliding/MMS calculation used in (34).

The source pin for this supplement is `798800a892c483a45ca525bf6913567e4c29ba20`. The complete reflected-screen, white-source-occupation, SQ, and native-localization notes were read, with respective blobs `0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706`, `61fdeddfa35fc7f014c18f5e737ce4c904ee103a`, `77a199ed444beac95363118679e9e1748b455c94`, and `7884d5518d30a644b4882b25fff05251cf61dc5a`. The current convention and component identities (1)–(7) in the original current-hit note were checked at blob `3c3876178ed92e47961d7ee0aaa6c2ab057ca9da`. The archived primary theorem is in `input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex` of the original unit, blob `4a7775548d758d56ab0d6e93a64aa1cf1ab923bf`, at labels `prop_mon_chi` and `eq:multi chi`. This is a scoped extension of those inputs, not a new reflection theorem.

## Ordered passage to the actual state

First fix \(R\), a finite deterministic \(B\subset\Pi_R\), and the finitely many source endpoints. Prove (1) and (13) in finite free boxes \(H_N\). Their current laws and finite correlations have their prescribed critical free limits. The critical total components used here, both double-vacuum components at finitely many marked vertices and the fixed sourced-plus-vacuum component, are almost surely finite; this is the component-finiteness input explicitly retained in the SQ proof.

For the left side of (1), restrict to complete closed component records with \(S(B)\subset\Lambda_K\). Boundary crossing occupations are zero, so this is a finite record event. On each such record the remaining covariance is \(G_{H_N\setminus S}(x,y)\), which converges to the critical free covariance on \(\mathbb Z^3\setminus S\). There are only finitely many possible vertex sets \(S\subset\Lambda_K\); any countable internal occupation record can be summed because the observable depends on it only through \(S\). Finite-dimensional current convergence and boundedness \(0\le G_D(x,y)\le1\) justify the restricted limit. The escape probability is made small by first passing \(N\to\infty\) at fixed \(K\), then increasing \(K\), using almost sure finiteness. The same closed-component truncation under the sourced law passes the avoidance event on the right side. This proves the actual-state identity.

At fixed \(R\), averaging the independent marks is a finite sum over subsets of \(\Pi_R\), and the endpoint mixture is also finite. Thus both commute with this exhaustion. The rank-one formula passes by the same finite closed-record truncation, with at most \(|\Pi_R|\) queries and each fixed matrix entry of \(\sum_jv_jv_j^{\mathsf T}\) bounded by \(|\Pi_R|\). Only after this fixed-scale passage are the uniform contact bounds applied along \(R_j\to\infty\). No exhaustion rate uniform in \(R\), no simultaneous growing-box limit, and no increasing-strength interchange are required.

## Novelty and remaining gap

The exact clearing and rank-one identities are inherited. The new conclusion is their quantitative combination with SQ14, SQ17 and SQ18: the actual marked-plane contraction (10), its cumulative version (14), and the normalized bulk consequence (16), with the budget (12).

The older [native capacity identity](native-capacity.md) clears components of a **single even parity graph** and is dual to a single native odd component. Its probability is different from the double full-current probability here. The [decoration calculation](native-decoration-capacity.md) conditions on an original odd component and retains the mixed kernel \(G_DG_H\); it does not supply this homogeneous-plane contraction. The [fixed-strength plane prediction theorem](source-filtering-anchor.md) concerns a Gaussian auxiliary record under a hypothetical Gaussian moment branch. None of these identities alone contained the contact quantile used in (7).

For the actual spin predictor, the inherited decomposition is \(P_{xy}(B)=H_{xy}(B)-S_{xy}(B)\), where \(H=G-\mathbb E G_{D(B)}\) and the correction is entrywise nonnegative. A lower bound on \(H\) therefore supplies no lower bound on \(P\) without controlling that correction. The result does not prove microscopic boundary saturation, a fixed-source adaptive-horizon lower bound, or non-Gaussianity. The homogeneous SQ contact estimate also has not been proved on the random punctured graph left after this batch, so (10) cannot simply be iterated there. The constants apply on a deterministic unbounded radius sequence, with no assertion of every-radius control or a probability tending to one.

## Source and review record

The source pin is c8122636e77087a92b4aa7dbf967804f406776ad. The square-root contact main text has blob 77a199ed444beac95363118679e9e1748b455c94; its companion boundary-gluing main text has blob 499fd5cf5f0b9a1518b6e23476145b1e9da40543. The two main texts and all three accompanying peer reviews were read completely for this batch. The inherited clearing identity was checked directly in current-hit-prediction.md, blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da, including its conditional rank-one proof. The native-capacity, decoration and plane-prediction comparisons above use only their relevant stated identities and scope. No old finite checker or current simulation was rerun.

## Adjacent-plane contact comparison

Date: 2026-10-08. This supplement preserves the preceding text and equations (1)--(36) at commit 63e6734131e91ff0ab0048a83d0136f4b908d415. It proves an exponential comparison between contact counts on adjacent planes under the original full sourced-plus-vacuum law. The proof conditions on both exact parity fields and then averages them back; it does not restart the currents on a contracted or punctured graph.

Let \(H=I_1\times I_2\times I_3\subset\mathbb Z^3\) be a finite rectangular box, with nearest-neighbor edges, free boundary, and the same finite coupling \(\beta>0\) on every edge. Let \(j,j+1\in I_1\), and put
\[
\Pi_j^H=\{j\}\times I_2\times I_3,\qquad
\mathcal E_j=\{\{(j,u),(j+1,u)\}:u\in I_2\times I_3\}.
\]
Thus \(\mathcal E_j\) is a complete matching between the two entire box slices. This requirement excludes unmatched lateral boundary vertices. For distinct \(x,y\in H\), sample the original pair \(P_H^{xy,0}\), let \(C_x\) be its complete positive-support component, and set \(M_i^H=|C_x\cap\Pi_i^H|\).

**Finite comparison.** Define
\[
q=\tanh^2\beta,\qquad
\alpha=\frac{q}{2+q},\qquad
c_q=-\frac q2\log2-\log(1-q/2)>0.
\]
For every integer \(n\ge1\),
\[
\boxed{
\begin{aligned}
P_H^{xy,0}(M_{j+1}^H\ge n,\ M_j^H\le\alpha M_{j+1}^H)
&\le e^{-c_q(1-\alpha)n},\\
P_H^{xy,0}(M_j^H\ge n,\ M_{j+1}^H\le\alpha M_j^H)
&\le e^{-c_q(1-\alpha)n}.
\end{aligned}}
\tag{37}
\]
The constants do not depend on the box, its aspect ratio, the source positions, or the height \(j\). The planes need not separate the two sources.

Write \(\eta_i(e)=n_i(e)\bmod2\), for \(i=1,2\), and condition on both complete parity fields. The admissible fields still satisfy \(\partial\eta_1=\{x,y\}\) and \(\partial\eta_2=\varnothing\). Conditional on these fields, the edge occupations are independent over edges and over the two currents, with
\[
P(n_i(e)=k\mid\eta_i)=
\frac{\mathbf1_{\{k\bmod2=\eta_i(e)\}}\beta^k/k!}
     {Z_{\eta_i(e)}(\beta)},\qquad
Z_0(\beta)=\cosh\beta,\quad Z_1(\beta)=\sinh\beta.
\]
Consequently the total support edge is forced open if either parity is odd. If both parities are even, it is independently open with probability
\[
\boxed{
P(n_1(e)+n_2(e)>0\mid\eta_1(e)=\eta_2(e)=0)
=1-\cosh^{-2}\beta=q.
}
\tag{38}
\]
These statements follow from the full integer current weights; no even occupation is discarded.

Now also reveal the support of every edge outside \(\mathcal E_j\). Regard the forced matching edges as already known open. The only remaining uncertainty consists of independent Bernoulli-\(q\) matching edges. Explore the component of \(x\), closing each discovered vertex set under all known open edges. At each step, choose in a deterministic order an unrevealed matching edge with exactly one discovered endpoint, test it, and add the newly reached known-open component if the test succeeds. An edge whose endpoints are both already discovered need not be tested. Stop when there is no unrevealed matching edge leaving the discovered set. The resulting set is exactly \(C_x\).

Call a test upper initiated when its discovered endpoint lies in \(\Pi_{j+1}^H\) and its lower mate is not yet discovered. Let \(N\) be the number of these tests and \(S\) the number of their successes. Every reached upper vertex whose lower mate is absent from the final component must have initiated one such failed test. Every other reached upper vertex has a distinct mate among the lower contacts. Moreover each successful upper-initiated test discovers a different lower vertex. These two injections prove
\[
\boxed{M_{j+1}^H\le N+M_j^H,\qquad S\le M_j^H.}
\tag{39}
\]
Forced matching edges cause no exception: both endpoints of such an edge belong to the component together. Lower-initiated tests may occur between the counted tests and are retained in the exploration history.

Index all exploration tests by \(k\), and let \(N_k,S_k\) count the upper-initiated tests and successes so far. Conditional on the entire preceding exploration, every counted fresh edge still has success probability \(q\). Thus
\[
\boxed{Z_k=2^{-S_k}(1-q/2)^{-N_k}}
\tag{40}
\]
is a nonnegative martingale starting at one. At an upper-initiated test its conditional multiplicative mean is
\((1-q+q/2)/(1-q/2)=1\); at a lower-initiated test it stays unchanged. After exploration ends, keep it constant. The history has at most \(|\mathcal E_j|\) tests.

On the first event in (37), equation (39) gives
\[
N\ge(1-\alpha)M_{j+1}^H\ge(1-\alpha)n,\qquad
S\le\alpha M_{j+1}^H
\le\frac{\alpha}{1-\alpha}N=\frac q2N.
\]
Therefore the terminal \(Z_k\) is at least
\(\exp(c_qN)\ge\exp(c_q(1-\alpha)n)\).
The maximal inequality for a nonnegative martingale proves the first bound in (37), still conditional on both parity fields and all revealed nonmatching support. Here \(c_q>0\) follows from
\(-\log(1-q/2)>q/2>(q/2)\log2\).
Averaging those original conditional laws proves the stated full-current bound. Interchanging upper and lower in the same exploration proves the second bound. No additional source pair or independent current has been introduced.

For the actual critical infinite-volume statement, return to a selected radius \(R\), \(x\in A_R^+\), \(y\in A_R^-\), and \(P^{xy,0}\). For any integer height \(i\), write
\[
\Pi_i^\infty=\{z\in\mathbb Z^3:z_1=i\},\qquad
M_i=|C_x\cap\Pi_i^\infty|.
\]
These counts are finite almost surely by (35). Exhaust by free rectangular boxes containing both sources and both relevant heights. At fixed \(R\) and a fixed localization cube \(\Lambda_{LR}\), the current count convergence (33) passes the complete component whenever it remains inside that cube. The finite screen (32), followed by (34)--(35), makes the escape error \(O(1/L)\), uniformly on an eventual tail of outer boxes. Thus the joint law of \((M_j^H,M_{j+1}^H)\) converges in total variation to that of \((M_j,M_{j+1})\), by first exhausting the outer box and then sending \(L\) to infinity. The cube can be chosen large enough to contain both fixed heights. This is a comparison of observables of the original full current law, not a newly sampled law on the localization cube.

Passing (37) through that joint convergence proves, with \(q=\tanh^2\beta_c\),
\[
\boxed{
P^{xy,0}(M_{j+1}\ge n,\ M_j\le\alpha M_{j+1})
\le e^{-c_q(1-\alpha)n},
}
\tag{41}
\]
and the reverse inequality with the two heights exchanged. Uniformity in the original endpoints also passes to their deterministic mixtures, including (4). The original normalization \(a_R=(R+1)/\chi_R\) is unchanged.

For completeness, iteration has a precise limitation. Put \(\gamma_q=c_q(1-\alpha)\). For an integer distance \(d\ge1\), locate the first adjacent comparison that fails while descending from height \(j+d\) to \(j\). On all preceding successful comparisons the contact count loses at most a factor \(\alpha\) per layer. Each possible first failure is therefore contained in the corresponding unconditional event in (41), with threshold \(\alpha^k n\). A union bound gives
\[
\boxed{
\begin{aligned}
P^{xy,0}(M_{j+d}\ge n,\ M_j\le\alpha^d M_{j+d})
&\le\sum_{k=0}^{d-1}e^{-\gamma_q\alpha^k n}\\
&\le d\,e^{-\gamma_q\alpha^{d-1}n}.
\end{aligned}}
\tag{42}
\]
The same statement holds in the reverse direction, and in a finite box when all intervening slices have the stated complete matchings. A noninteger threshold \(\alpha^k n\) is replaced by its ceiling in (41), which only strengthens the exponential bound.

This is an actual microscopic contact comparison with exponential error, obtained while retaining all induced parity information. Its multiplicative factor deteriorates as \(\alpha^d\). At distances proportional to the source scale, (42) therefore supplies no useful lower bound at the normalization \(a_R\). In particular, it does not establish uniform integrability of reciprocal contacts, an unbiased source-current restart, or the small-positive whole-plane occupation lower tail. No power-law assumption, Gaussian-branch premise, numerical experiment, or simulation enters the comparison.

## Two-hit identity and translated-plane contact modulus

Date: 2026-10-08. This supplement preserves the preceding text through (42) at commit d0b5edf84505528d7f834175029911a9065673c9. An exact two-hit formula supplies the lower comparison missing from the earlier two-hit upper bound. After averaging the original source endpoints with fixed positive smooth weights, its quartic remainder is small on a vanishing-defect branch. This gives a mean-square modulus for translated finite plane patches and a probability modulus for whole-plane contacts.

### Exact finite identity

Work first in a finite free zero-field Ising graph \(H\). For an alive vertex \(z\), let \(P_{z,H}\) delete its complete component \(K_z\) in two independent sourceless full currents. Put \(G'=G_{H\setminus K_z}\), extended by zero at deleted vertices, and \(\Delta G_{ab}=G_H(a,b)-G'(a,b)\). For distinct \(x,y\) with \(G_H(x,y)>0\), the original sourced-plus-vacuum component obeys
\[
\boxed{
G_H(x,y)P_H^{xy,0}(z,z'\in C_x)
=G_H(z,z')\bigl[G_H(x,z)G_H(y,z')
                 +G_H(x,z')G_H(y,z)\bigr]
-E_{z,H}[\Delta G_{xz'}\Delta G_{yz'}].
}
\tag{43}
\]
The observation labels \(z,z'\) may coincide or equal source labels.

To prove this, let \(T_z\) denote expectation after the rooted double-vacuum deletion, with an absent root skipped. The singleton identity, including repeated observing labels by the [rooted quadratic formula, flow (1)](plane-clearing-covariance-flow.md#finite-rooted-coefficient), gives \(T_zG_{ab}=G_{ab}-G_{az}G_{bz}\). Clearing the two deterministic marks \(z,z'\) from one original double-vacuum record is equivalently performed by these two successive rooted deletions, by complete-component factorization. Inclusion--exclusion in (1) therefore gives
\[
G_{xy}P_H^{xy,0}(z,z'\in C_x)
=G_{xy}-T_zG_{xy}-T_{z'}G_{xy}+T_zT_{z'}G_{xy}
=G_{xz'}G_{yz'}-E_{z,H}[G'_{xz'}G'_{yz'}].
\]
Expand the final product and use \(E_{z,H}\Delta G_{ab}=G_{az}G_{bz}\). This proves (43), including repeated observation labels.

For nonnegative observing sources \(u,v\), let \(C_H(u,v)=E_H[M_uM_v]\), \(F_u(z)=E_H[M_u\sigma_z]\), and
\(\mathcal D_H(u,v,e_z,e_{z'})=-\kappa_{4,H}(M_u,M_v,\sigma_z,\sigma_{z'})\).
The coefficients remain fixed and are zeroed on deleted vertices. Polarizing the [rooted profile identity, (3)](plane-clearing-covariance-flow.md#finite-rooted-coefficient), gives
\[
\boxed{
\begin{aligned}
E_{z,H}[\Delta F_u(z')\Delta F_v(z')]
&+E_{z,H}\!\left[
  \Delta C_H(u,v)\mathbf1_{\{z'\in K_z\}}\right]\\
&=G_H(z,z')\mathcal D_H(u,v,e_{z'},e_z).
\end{aligned}}
\tag{44}
\]
Here \(\Delta C_H(u,v)=C_H(u,v)-C_{H\setminus K_z}(u,v)\). All decrements in (44) are nonnegative by GKS. Thus the first expectation is between zero and the right side.

Suppose \(u,v\) have disjoint supports and \(C_H=C_H(u,v)>0\), and retain exactly the endpoint mixture \(Q_H\) in (4). Summing (43) with weights \(u_xv_y\) proves
\[
\boxed{
\begin{aligned}
C_H Q_H(z,z'\in C_x)
&=G_H(z,z')\bigl[F_u(z)F_v(z')+F_u(z')F_v(z)\bigr]
  -\mathcal R_H(z,z'),\\
\mathcal R_H(z,z')
&=E_{z,H}[\Delta F_u(z')\Delta F_v(z')],\\
0\le\mathcal R_H(z,z')
&\le G_H(z,z')\mathcal D_H(u,v,e_z,e_{z'}).
\end{aligned}}
\tag{45}
\]
This is an identity for the original fixed-weight source mixture. The auxiliary rooted deletion expresses its two-hit probability; it does not replace that mixture by a rooted or contact-size-biased law.

### Uniform quartic remainder

Choose fixed nonzero nonnegative \(u,v\in C_c^\infty(\mathbb R^3)\) supported respectively in \(3e_1+(-1,1)^3\) and \(-3e_1+(-1,1)^3\). On a selected radius \(R\), let \(u_R(x)=u(x/R)\), \(v_R(x)=v(x/R)\), and \(w_R=u_R+v_R\). All quantities in the rest of the supplement use the original critical state. Write
\[
C_R=E[M_{u_R}M_{v_R}],\quad
V_R=E M_{w_R}^2,\quad
D_R=-\kappa_4(M_{w_R}),\quad
\delta_R=D_R/(2V_R^2),
\]
and let \(Q_R\) be (4) with these unchanged source coefficients. Put \(h=h_R\) from (6). The selected-scale and compact-source estimates give
\[
\boxed{
C_R\asymp V_R\asymp R^6h,\qquad
a_R\asymp(R^2h)^{-1},\qquad
\sup F_{w_R}\le CR^3h,\qquad
\sup_z\mathcal D(w_R,w_R,w_R,e_z)\le CD_R/R^3.
}
\tag{46}
\]
The suprema may range over any fixed \(O(R)\) observation box, with its own constant. These are the smooth-source comparison following (16) and the [profile bounds (8)](plane-clearing-covariance-flow.md#full-profile-on-the-selected-scale).

Fix constants \(A,L\ge1\). For integer heights \(|s|,|t|\le AR\), use matched lateral coordinates
\[
B_{R,L}=[-\lfloor LR\rfloor,\lfloor LR\rfloor]^2\cap\mathbb Z^2,\qquad
\Pi_s^L=\{s\}\times B_{R,L},\qquad
M_s^L=|C_x\cap\Pi_s^L|.
\]
Set \(\mathcal P=\Pi_s^L\cup\Pi_t^L\). Constants below may depend on \(A,L,u,v\), but not on the heights or selected radius. The remainder in (45) satisfies
\[
\boxed{
\frac{a_R^2}{C_R}\sum_{z,z'\in\mathcal P}\mathcal R(z,z')
\le
\frac{a_R^2}{C_R}\sum_{z,z'\in\mathcal P}
G(z,z')\mathcal D(w_R,w_R,e_z,e_{z'})
\le C_{A,L}\delta_R^{1/3}.
}
\tag{47}
\]
The first inequality uses fourth-tensor positivity and \(u_R,v_R\le w_R\). The limiting remainder \(\mathcal R\) and the ordered passage from (45) are justified below.

Here are the uniform geometric details of (47). The positive-form estimates [flow (4)](plane-clearing-covariance-flow.md#positive-form-estimate) give, with \(F=F_{w_R}\) and \(U_3(z)=\mathcal D(w_R,w_R,w_R,e_z)\),
\[
\mathcal D(w_R,w_R,e_z,e_{z'})\le2F(z)F(z'),\qquad
\mathcal D(w_R,w_R,e_z,e_{z'})^2
\le2U_3(z)F(z')G(z,z').
\]
For \(R^{-1}\le\rho\le1\), the selected envelope and dyadic two-dimensional counting on either plane imply
\[
\sum_{\substack{z'\in\mathcal P\\|z-z'|_\infty\le\rho R}}
G(z,z')\le C_{A,L}hR^2\rho^{1/2},\qquad
\sum_{\substack{z'\in\mathcal P\\|z-z'|_\infty>\rho R}}
G(z,z')^{3/2}\le C_{A,L}h^{3/2}R^2\rho^{-1/4}.
\]
An offset plane can first meet a max-norm shell in \(O(r^2)\) points; an \(O(r)\) shell count there would be incorrect. Dyadic annuli have \(O(r^2)\) points uniformly in the normal offset, which gives exactly the displayed far sum. The onsite term is included using \(hR^{3/2}\ge c\). These are the same near/far estimates as flow (9), now for a union of two translated planes.

Using (46), the normalized near contribution is at most \(C_{A,L}\rho^{1/2}\), and the far contribution at most \(C_{A,L}\sqrt{\delta_R}\rho^{-1/4}\). Equation (20) implies \(\delta_R\ge ch\ge cR^{-3/2}\). Taking \(\rho=\max\{R^{-1},\delta_R^{2/3}\}\), with a constant adjustment at one, proves (47). No plane-source defect is substituted for the original bulk defect.

### Translation of the leading kernel

Let \(d=|s-t|\), with \(1\le d\le R\). The selected native additive-gradient bound used in [flow (13)](plane-clearing-covariance-flow.md#quantitative-plane-trace) is
\[
|\nabla G(x)|\le C hR^{3/2}(1+|x|_\infty)^{-5/2}
\]
on each needed fixed \(O(R)\) range, away from finitely many nearest sites. Its underlying input is [the native gradient estimate, (13)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md#3-a-native-spatial-condition-that-supplies-strong-hilbert--schmidt-compactness). The selected envelope handles the remaining sites. Splitting lateral separations at \(2d\) gives
\[
\boxed{
\sum_{r,r'\in B_{R,L}}
|G((0,r-r'))-G((d,r-r'))|
\le C_L R^4h(d/R)^{1/2}.
}
\tag{48}
\]
For separations at most \(2d\), sum the two correlations using the selected envelope: each row contributes \(O(hR^{3/2}d^{1/2})\). Outside that range, telescope the normal gradient over \(d\) steps and sum \(d\,hR^{3/2}(1+|r-r'|)^{-5/2}\), obtaining the same bound. There are \(O_L(R^2)\) rows. This proves an absolute-difference bound, without requiring every summand to have the same sign.

For \(\xi=u_R\) or \(v_R\), define the original spin variable
\[
A_\xi=\sum_{r\in B_{R,L}}F_\xi(s,r)\sigma_{(s,r)}
       -\sum_{r\in B_{R,L}}F_\xi(t,r)\sigma_{(t,r)}.
\]
The unchanged smooth observing source gives
\[
|F_\xi(s,r)-F_\xi(t,r)|\le C_{A,L}(d/R)R^3h.
\]
Indeed, translation invariance moves the displacement onto its deterministic coefficients; their difference is \(O(d/R)\), supported in a fixed \(O(R)\) box, and the sum of correlations there is \(O(R^3h)\). This algebra does not translate the sampling weights in \(Q_R\).

Decompose \(A_\xi\) into the fixed weights \(F_\xi(s,r)\) multiplying \(\sigma_{(s,r)}-\sigma_{(t,r)}\), plus the coefficient difference on plane \(t\). The first variance is bounded by (48) times \(C R^6h^2\). The second is at most \(C R^6h^2(d/R)^2\) times the plane covariance sum \(O_L(R^4h)\). Therefore
\[
\boxed{
E A_\xi^2
\le C_{A,L}R^{10}h^3\bigl[(d/R)^{1/2}+(d/R)^2\bigr]
\le C_{A,L}R^{10}h^3(d/R)^{1/2}.
}
\tag{49}
\]

Multiply (45) by
\((\mathbf1_{\Pi_s^L}-\mathbf1_{\Pi_t^L})(z)
 (\mathbf1_{\Pi_s^L}-\mathbf1_{\Pi_t^L})(z')\)
and sum. The leading kernel is exactly \(2E[A_{u_R}A_{v_R}]\). Its absolute value is bounded by (49) and Cauchy--Schwarz. The signed remainder is bounded in absolute value by the positive union sum in (47). Since \(a_R^2/C_R\asymp R^{-10}h^{-3}\), this proves
\[
\boxed{
E_{Q_R}\!\left[(a_RM_s^L-a_RM_t^L)^2\right]
\le C_{A,L}\left[(|s-t|/R)^{1/2}+\delta_R^{1/3}\right].
}
\tag{50}
\]
When \(s=t\), the difference is exactly zero. The estimate is for the fixed cross-source mixture \(Q_R\); it is not uniform over individual endpoint pairs.

### Whole-plane probability modulus and passage

Every finite identity above is proved in the original free box with its own \(G_H,C_H,F_H,\mathcal D_H\) and the same fixed source coefficients. At fixed \(R,A,L,s,t\), the source support and both patches are finite. Equations (32)--(35) pass the full source component by finite-count convergence and localization, so the bounded patch counts and their products converge under the finite endpoint mixture. The original spin moments and mixture normalizers also converge. Consequently the finite \(\mathcal R_H(z,z')\) converge by (45), defining \(\mathcal R(z,z')\), and their nonnegative quartic bounds pass to the original state. The spatial, translation, and gradient estimates (46)--(49) are applied only after this fixed-radius exhaustion. No translation invariance or native gradient bound is assigned to a finite or punctured graph.

Now let \(M_s^\infty=|C_x\cap\Pi_s^\infty|\), and take \(L\ge\max\{8,A\}\), still with \(|s-t|\le R\). On the single event \(C_x\subset\Lambda_{LR}\), both whole-plane counts equal their respective finite-patch counts. The source-mixture version of (35), followed by (50) and Chebyshev, gives for every \(\varepsilon>0\)
\[
\boxed{
Q_R\!\left(|a_RM_s^\infty-a_RM_t^\infty|>\varepsilon\right)
\le \frac C L+
\frac{C_{A,L}}{\varepsilon^2}
\left[(|s-t|/R)^{1/2}+\delta_R^{1/3}\right].
}
\tag{51}
\]
The same right side with \(\varepsilon\) replaced by \(b-\varepsilon\) bounds the transport event
\(\{a_RM_s^\infty\le\varepsilon,\ a_RM_t^\infty\ge b\}\)
whenever \(0\le\varepsilon<b\). Thus shifts of \(o(R)\) transport susceptibility-scale contact values on a vanishing-defect branch without a factor \(\alpha\) for every lattice layer.

More precisely, on any selected branch with \(\delta_R\to0\), for every fixed \(A\) and every \(\varepsilon>0\),
\[
\boxed{
\lim_{\eta\downarrow0}\limsup_{R\to\infty}
\ \sup_{\substack{s,t\in\mathbb Z,\ |s|,|t|\le AR\\
                   |s-t|\le\eta R}}
Q_R\!\left(|a_RM_s^\infty-a_RM_t^\infty|>\varepsilon\right)=0.
}
\tag{52}
\]
To see the order of limits, first fix \(L\), take the branch limit and then \(\eta\downarrow0\) in (51), and finally let \(L\to\infty\). This is a supremum of pairwise probabilities. It is not a probability estimate for a supremum over all heights, and localization alone supplies no whole-plane \(L^2\) bound.

The exact two-hit remainder and (50) are the new inputs beyond the one-hit formula and two-hit upper bound. The conclusion is continuity in probability under the original source-averaged full-current law. Such a modulus is compatible with a zero atom of normalized contact occupation, including limits whose occupation is generated by paths with jumps. It does not exclude that atom, prove reciprocal-contact uniform integrability, or establish the small-positive whole-plane lower tail or non-Gaussianity.

## Plane-source likelihood and bulk contact transfer

Date: 2026-10-08. This supplement preserves equations (1)–(52) and their proofs at commit `220b5e1`. The new [plane-source lower-tail bound, flow (69)](plane-clearing-covariance-flow.md#plane-source-tail-and-vanishing-ridge-2026-10-08) concerns an ordered pair of plane sources. An exact component likelihood describes its possible transfer to the original bulk cross-source law. Averaged integrability of that likelihood would suffice; a uniform pointwise bound is false even for positive-mass component records of the actual nearest-neighbor critical model.

### Exact component likelihood

First let \(H\) be a finite free graph with nonnegative couplings, and let \(Z_H=\mathcal Z_H^\varnothing\) be its sourceless current partition function. For a nonempty vertex set \(S\subset H\) and \(a,b\in S\), define the connected-support coefficient
\[
\begin{aligned}
W_S(a,b)
&=\sum_{\substack{\partial n_1=\{a\}\triangle\{b\},\ \partial n_2=\varnothing\\
                  (S,\{e:n_1(e)+n_2(e)>0\})\ {\rm connected}}}
 w_{H[S]}(n_1)w_{H[S]}(n_2),\\
w_{H[S]}(n)&=\prod_{e\in E(H[S])}\frac{\beta_e^{n(e)}}{n(e)!}.
\end{aligned}
\tag{53}
\]
Connectivity in (53) includes every vertex of \(S\); a marked singleton is connected by convention. For \(a=b\), both currents are sourceless. The coefficient is independent of which diagonal label in \(S\) is marked. This is a connected-support partition sum, not the unrestricted induced covariance \(G_{H[S]}(a,b)\).

Keep the nonnegative disjoint bulk source coefficients \(u,v\) fixed, with \(C_{uv}=C_H(u,v)>0\), and let \(\Pi\subset H\) be a nonempty finite plane patch. Put \(p=\mathbf1_\Pi\) and \(V_p=C_H(p,p)\). The bulk law \(Q_{uv}\) is (4). The plane law \(Q_p\) chooses the ordered pair \((z,z')\in\Pi^2\) with weight \(G_H(z,z')/V_p\), then samples \(P_H^{zz',0}\). When \(z=z'\), the two currents are sourceless and \(z\) remains the marked root. In either law, \(C\) denotes the complete component of the first endpoint. Set
\[
\begin{aligned}
A_{uv}(S)&=\sum_{a,b\in S}u_av_bW_S(a,b),\qquad
A_p(S)&=\sum_{z,z'\in S\cap\Pi}W_S(z,z'),\\
Q_{uv}(C=S)&=\frac{Z_{H\setminus S}^2}{Z_H^2}\frac{A_{uv}(S)}{C_{uv}},\qquad
Q_p(C=S)&=\frac{Z_{H\setminus S}^2}{Z_H^2}\frac{A_p(S)}{V_p}.
\end{aligned}
\tag{54}
\]
Indeed all crossing occupations are zero when \(C=S\); the exterior consists of two sourceless currents on \(H\setminus S\). Multiplying the source-pair weight by its conditional current density cancels its factor \(G_H(a,b)\). Summing the internal connected records then gives (54), with exactly the same exterior factor in both laws.

Write \(M(S)=|S\cap\Pi|\). Whenever \(M(S)>0\) and \(Q_{uv}(C=S)>0\), a positive-coupling spanning tree of \(S\), occupied twice in one vacuum current, shows \(A_p(S)>0\). Thus the bulk component submeasure on \(\{M>0\}\) has the exact density
\[
\boxed{
L(S)=\frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)},\qquad
Q_{uv}(C\in\cdot,\ M>0)=L\,Q_p,\qquad
E_{Q_p}L=Q_{uv}(M>0)\le1.
}
\tag{55}
\]
This is a density for the component vertex set. It does not identify the two endpoint laws or their internal current records. The finite patch leaves the separate singular mass \(Q_{uv}(M=0)\).

### Averaged criterion for transfer

Use the same original clock rate \(a>0\), and put \(c_p=|\Pi|/(aV_p)\). The inherited plane-source theorem gives
\[
\boxed{
E_{Q_p}e^{-taM}\le\frac{c_p}{c_p+t},\qquad
Q_p(aM\le\varepsilon)\le
\frac{e c_p\varepsilon}{1+c_p\varepsilon},\qquad
E_{Q_p}(aM)^{-r}\le\Gamma(1-r)c_p^r\quad(0<r<1).
}
\tag{56}
\]
Its law is exactly the \(Q_p\) just defined, including diagonal endpoints. It uses no small-defect hypothesis. The fractional reciprocal moments concern this plane-pair law and do not by themselves bound the likelihood \(L\).

For every cutoff \(B>0\), (55)–(56) give the precise transfer inequality
\[
\boxed{
\begin{aligned}
Q_{uv}(0<aM\le\varepsilon)
&=E_{Q_p}\!\left[L\mathbf1_{\{aM\le\varepsilon\}}\right]\\
&\le E_{Q_p}\!\left[L\mathbf1_{\{L>B\}}\right]
       +e c_pB\varepsilon.
\end{aligned}
}
\tag{57}
\]
Hence, along any family with bounded \(c_p\), uniform integrability of \(L\) under \(Q_p\) makes the limiting positive-contact lower tail vanish. A stronger sufficient condition is a uniform \(L^q(Q_p)\) bound for some \(q>1\): Hölder gives
\[
\boxed{
Q_{uv}(0<aM\le\varepsilon)
\le \bigl(E_{Q_p}L^q\bigr)^{1/q}
       (e c_p\varepsilon)^{1-1/q}.
}
\tag{58}
\]
Neither averaged likelihood condition is established here. In particular, the two-hit identities (43)–(45) are not identities with an arbitrary component-event factor inserted. Their shared Green kernels do not remove the ratio of connected-support coefficients in (55).

For the original critical laws at a fixed selected radius, the ordered free-box passage in these statements is justified for both source mixtures. The [general free-graph screen, (7)–(10)](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) allows every fixed pair, including equal labels. Its finitely many image correlations tend to zero as the localization cube grows, using the actual infrared bound. Together with finite-count convergence (33), this passes the complete component distribution at fixed radius. Each event \(\{C=S\}\) for finite \(S\) is determined by its internal and crossing edges; the common exterior factor in (54) therefore passes as well. This gives (55)–(58) for the original component laws. No escape estimate uniform in the selected radius is asserted for plane endpoint pairs.

There is also an explicit whole-plane implication. Keep \(a=a_R\), the bulk sources in (46), and for each fixed integer \(L\ge8\) take \(\Pi=\Pi_{LR}\). Denote the corresponding plane-source law and density by \(Q_{p,R,L}\) and \(L_{R,L}\). Since \(V_{p,R,L}\ge V_{p,R,1}\asymp R^4h\), one has \(c_{p,R,L}\le C L^2\), uniformly in the selected radius. Connectedness and (35) give \(Q_{uv}(M_{R,L}=0)\le C/L\): a component joining the opposite bulk blocks and contained in \(\Lambda_{LR}\) must cross this patch. Since \(M_{R,\infty}\ge M_{R,L}\),
\[
\boxed{
Q_{uv}(a_RM_{R,\infty}\le\varepsilon)
\le\frac C L
 +E_{Q_{p,R,L}}\!\left[L_{R,L}\mathbf1_{\{L_{R,L}>B\}}\right]
 +C L^2 B\varepsilon.
}
\tag{59}
\]
Thus uniform integrability of \(L_{R,L}\) in the selected radius for each fixed \(L\) would exclude the whole-plane limiting zero atom: first take the radius limit, then \(\varepsilon\downarrow0\), then \(B\to\infty\), and finally \(L\to\infty\). This is an unproved sufficient condition, not a new bulk lower-tail theorem.

### Failure of uniform pointwise domination

The stronger condition \(\sup_S L(S)\le C\), uniformly over selected radii, is false in the actual critical nearest-neighbor graph. To make the geometry explicit, fix a nonnegative \(\psi\in C_c^\infty((-1,1)^3)\) with \(\psi(0)>0\), and use the admissible bulk profiles
\(u(x)=\psi(x-3e_1)\), \(v(x)=\psi(x+3e_1)\).
Let \(m_R=\lceil3R\rceil\), \(x_R=m_Re_1\), \(y_R=-m_Re_1\), and
\(S_R=\{ke_1:-m_R\le k\le m_R\}\).
For large \(R\), the endpoint coefficients \(u_R(x_R),v_R(y_R)\) are bounded below by a fixed positive constant. The induced subgraph on \(S_R\) is a straight path of \(2m_R\) edges and meets \(\Pi_R\) only at \(0\).

Every edge has the original coupling \(\beta_c\). In the two-vacuum connected coefficient, both occupations on each path edge are even and at least one is positive, giving weight \(\cosh^2\beta_c-1=\sinh^2\beta_c\). With sources at the two path endpoints, the first occupation is odd on every edge and the second is even, giving weight \(\sinh\beta_c\cosh\beta_c\). Therefore
\[
\boxed{
\begin{aligned}
W_{S_R}(0,0)&=(\sinh^2\beta_c)^{2m_R},\\
W_{S_R}(x_R,y_R)&=(\sinh\beta_c\cosh\beta_c)^{2m_R},\\
L(S_R)&\ge cR^{-2}(\coth\beta_c)^{2m_R}
\longrightarrow\infty.
\end{aligned}
}
\tag{60}
\]
For the last line, \(A_p(S_R)=W_{S_R}(0,0)\), while \(A_{uv}(S_R)\) contains the displayed positive endpoint term. The selected normalizations are \(V_p\asymp R^4h\) and \(C_{uv}\asymp R^6h\), so their ratio is comparable to \(R^{-2}\). The exponential factor beats this polynomial factor. The same comparison holds in every sufficiently large free outer box at each fixed radius, after its finite normalizers approach the original ones.

These component records have positive mass under both laws. Internally, the displayed connected weights are positive; every crossing occupation is zero; the exterior factor in (54) is positive. This also persists for the fixed finite record in the infinite state: if \(E_{\rm inc}(S_R)\) is the finite set of lattice edges incident to \(S_R\), the spin representation gives \(Z_H\le e^{\beta_c|E_{\rm inc}(S_R)|}Z_{H\setminus S_R}\), uniformly over containing boxes. Thus its limiting exterior factor is strictly positive. On this record, \(a_RM=a_R\to0\).

The same record excludes sufficiently large fixed likelihood moments. Write \(\ell_R=2m_R\). Counting the incident edges gives \(|E_{\rm inc}(S_R)|=6(\ell_R+1)-\ell_R=5\ell_R+6\). Hence (54) bounds its plane-source mass below by \(e^{-12\beta_c}[e^{-10\beta_c}\sinh^2\beta_c]^{\ell_R}/V_p\). The trivial bound \(V_p\le|\Pi_R|^2\le CR^4\), combined with (60), proves
\[
\boxed{
\begin{aligned}
E_{Q_p}L^q
&\ge c_qR^{-2q-4}
 \exp\!\left\{\ell_R\left[
 q\log\coth\beta_c+2\log\sinh\beta_c-10\beta_c\right]\right\}
 \longrightarrow\infty,\\
&\hspace{20mm}q>q_*:=
 \frac{10\beta_c-2\log\sinh\beta_c}{\log\coth\beta_c}.
\end{aligned}
}
\tag{61}
\]
This crude threshold is not optimized. It satisfies \(q_*>2\), since \(10\beta_c>2\log\cosh\beta_c\).

The calculation rules out a uniform pointwise likelihood bound, including on the small-contact region, and the high moments in (61). It gives no lower bound uniform in radius for the probability of these records. It does not refute uniform integrability, the existence of a uniform \(L^q\) bound for some smaller \(q>1\), or a transfer with an annealed error vanishing with the bulk defect. Those averaged controls, and the original whole-plane lower-tail target, remain open.
