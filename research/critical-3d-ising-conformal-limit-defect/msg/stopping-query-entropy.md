# Residual charge response along the stopping query

Research date: 2026-10-08. The charge-stopping exploration has an exact one-edge transition kernel. Its residual clock character supplies a nonnegative remaining-response quantity, yielding an endpoint lower certificate from any stopping prefix, including the first prefix joining all four original marks. The complete query score is a bounded martingale. Its Fisher information and finite-time relative entropy split into nonnegative conditional increments, with a separate initial endpoint-mixture contribution.

These positive information increments do not measure original charge transport alone. A neutral plaquette produces positive query information and a negative immediate compensated response. Conversely, forced charged transport can produce positive response with zero query information. A positive single-bond cavity formula identifies the distinction: the state response is nonnegative, while a query also changes vacuum response on every other edge of the fixed cooling window.

All source coefficients remain the original four smooth profiles at a fixed source scale. The critical statements below concern a fixed finite cooling window. No tree representation, general independence of explored branches, terminal-core identification, or finite expected query length is assumed.

## State and conditional transition

First work in a finite free graph \(G\), with positive tangents on its present edges and a positive original charged normalizer. Its positivity persists at every finite cooling time. Keep the four endpoint weights \(w(\boldsymbol x)=\prod_i w_{i,R}(x_i)\) fixed, where \(w_{i,R}(x)=b_Rf_i(x/R)\). Let
\[
\Psi_{q,u}(H)
=\sum_{\operatorname{div}r=-q\ (4)}
\prod_{e\in E(H)}t_e(u)^{h(r_e)},
\qquad
c_q(H,u)=\frac{\Psi_{q,u}(H)}{\Psi_{0,u}(H)}.
\tag{1}
\]
Here \(h(0)=0\), \(h(1)=h(3)=1\), \(h(2)=2\), and \(t_e(u)=t_e(0)e^{-u\mathbf1_{\{e\in W\}}}\) for a fixed finite window \(W\), of size \(m\). Flow reversal makes the sign convention for \(q\) immaterial for the partition function, but the update below uses the displayed negative-divergence convention.

The normalized character \(c_q\) is the positive-reference clock expectation of \(\cos(q\cdot\theta)\). Call \((H,q)\) feasible when \(\Psi_{q,u}(H)>0\). Feasibility depends on the positive-edge support and therefore does not change at finite cooling time.

Reveal the ordered endpoint tuple at time zero. With \(p_{\boldsymbol x}=\sum_i\mathbf1_{x_i}\), its exact law is
\[
\xi_u(\boldsymbol x)
=\frac{w(\boldsymbol x)c_{p_{\boldsymbol x}}(G,u)}
{\sum_{\boldsymbol y}w(\boldsymbol y)c_{p_{\boldsymbol y}}(G,u)},
\qquad
D_u=2\sum_{\boldsymbol x}w(\boldsymbol x)c_{p_{\boldsymbol x}}(G,u).
\tag{2}
\]
Thus no new endpoint sampling measure is introduced.

After \(j\) queries let \(\beta_j=(\boldsymbol x,F_j,\eta_j)\), and set
\[
H_j=G\setminus F_j,\qquad
q_j=p_{\boldsymbol x}+\operatorname{div}\eta_j\pmod4.
\tag{3}
\]
All edge deletions retain vertices. The deterministic vertex and incident-edge orders are held fixed while cooling. Stop at \(N=\inf\{j:q_j=0\}\).

Every full flow agreeing with a prefix produces that same sequence of queries. Its unqueried field has divergence \(-q_j\), with no further condition. Hence, conditional on the prefix, it has the ordinary \(q_j\)-charged residue law on \(H_j\). This is a charged fiber at a general prefix; it becomes vacuum only at \(N\).

Suppose the next edge \(e=a b\) is oriented from \(a\) to \(b\), put \(d_e=\mathbf1_a-\mathbf1_b\), and abbreviate \(H=H_j\), \(q=q_j\), \(H'=H\setminus e\). The exact transition is
\[
\boxed{
P_u(k\mid H,q,e)
=\frac{t_e(u)^{h(k)}\Psi_{q+kd_e,u}(H')}
{\Psi_{q,u}(H)},\qquad k\in\mathbb Z/4\mathbb Z.
}
\tag{4}
\]
Only feasible updated charges have positive probability. The allowed outcomes are the same at every finite \(u\). The next state has charge \(q'=q+kd_e\).

This transition has a normalized local-spin expression. Write \(g(u)=G_{H',u}(a,b)\). One-edge addition gives \(\Psi_{0,u}(H)/\Psi_{0,u}(H')=(1+t_e(u)g(u))^2\), and therefore
\[
\boxed{
P_u(k\mid H,q,e)
=\frac{t_e(u)^{h(k)}c_{q+kd_e}(H',u)}
{(1+t_e(u)g(u))^2c_q(H,u)}.
}
\tag{5}
\]
This formula is useful in the critical limit because every quantity on its right is a normalized finite-support spin or clock observable. It does not compare a sourced transition to a vacuum transition by a Radon–Nikodym derivative: on a bridge, the former can force a nonzero residue while the latter forces zero.

## A positive remaining-response quantity

Let \(\mathscr D_{H,W}(r)=\sum_{e\in E(H)\cap W}h(r_e)\), and define
\[
m_q(H,u)=\mathbb E_{q,H,u}\mathscr D_{H,W},
\qquad M(H,u)=m_0(H,u),
\]
\[
\boxed{
\delta_q(H,u):=m_q(H,u)-M(H,u)
=-\partial_u\log c_q(H,u)\ge0.
}
\tag{6}
\]
The inequality is the finite clock covariance positivity used in the [spatial clock response theorem](clock-flow-screening.md#spatial-derivative-theorem), applied to every edge in the fixed window. It holds for arbitrary feasible residual charges, not only the original four \(+1\) charges. Also \(\delta_0=0\) and \(0\le\delta_q\le2m\).

There is a concrete positive cavity expression for its single-bond summands. For a present response edge \(e=a b\), evaluate all following characters in the cavity \(H'=H\setminus e\), and put
\[
A=c_q(H'),\quad
B=c_{q+d_e}(H')+c_{q-d_e}(H'),\quad
C=c_{q+2d_e}(H'),\quad
g=G_{H'}(a,b),\quad t=t_e.
\]
The cavity expansion is
\[
c_q(H)=\frac{A+tB+t^2C}{(1+tg)^2}.
\tag{7}
\]
The finite clock covariance inequality gives
\[
\Delta_1:=B-2gA\ge0,\qquad
\Delta_2:=C-g^2A\ge0.
\tag{8}
\]
Indeed, \(\Delta_1\) is twice the covariance of \(\cos(q\cdot\theta)\) and \(\cos(d_e\cdot\theta)\). Since \(2d_e=-2d_e\) modulo four and \(c_{2d_e}=g^2\), \(\Delta_2\) is the covariance with \(\cos(2d_e\cdot\theta)\). These are instances of the [proved finite-group positivity lemma](../work/signed-energy-product.md#positivity-on-the-four-state-group).

Differentiating (7) in the tangent of this single edge yields
\[
\boxed{
\delta_q(e;H):=t_e\partial_{t_e}\log c_q(H)
=
\frac{t[(1-tg)\Delta_1+2t\Delta_2]}
{(1+tg)(A+tB+t^2C)}
\ge0,
\qquad
\delta_q(H;W)=\sum_{e\in W\cap E(H)}\delta_q(e;H).
}
\tag{9}
\]
The denominator is positive in a feasible state, and \(1-tg>0\). Thus the single-bond response vanishes exactly when both slacks vanish. Neutral articulation factorization is one sufficient reason; no converse geometric factorization is asserted. A bridge carrying forced residue \(k\) has \(\delta_q(e;H)=h(k)\), while a neutral bridge has zero response.

Equation (9) is a positive response at a fixed state. It is distinct from the change caused by querying and deleting that edge from the remainder.

## Query score and bounded martingale

For a fixed state and next edge, abbreviate
\[
\chi_e=\mathbf1_{\{e\in W\}},\qquad
C_e(H,u)=M(H,u)-M(H',u)\ge0.
\]
The conditional degree identity and the exact transition score are
\[
m_q(H,u)
=\mathbb E_{P_u}\bigl[\chi_e h(k)+m_{q'}(H',u)\bigr],
\]
\[
\boxed{
\partial_u\log P_u(k\mid H,q,e)
=-\Bigl[\chi_e h(k)+m_{q'}(H',u)-m_q(H,u)\Bigr].
}
\tag{10}
\]
In particular the score has conditional mean zero. Subtract the vacuum means in the first identity:
\[
\boxed{
\delta_q(H,u)
=\mathbb E_{P_u}\Bigl[
\chi_e h(k)-C_e(H,u)+\delta_{q'}(H',u)
\Bigr].
}
\tag{11}
\]
Although the final response quantity is nonnegative, the immediate mean \(\mathbb E_{P_u}\chi_e h-C_e\) need not be.

Its positive local part and its vacuum spillover can be separated exactly. Let \(a_f(H,u)=\mathbb E_{\nu_{H,u}^0}h(r_f)\), and evaluate the single-bond response (9) at the current parameter \(u\). Then
\[
\mathbb E_{P_u}[\chi_e h(k)-C_e(H,u)]
=\chi_e\delta_q(e;H,u)
-\sum_{f\in W\cap E(H')}
\bigl[a_f(H,u)-a_f(H',u)\bigr].
\]
Every term in the sum is nonnegative by GKS. The queried edge's own source-sensitive response is nonnegative, but deleting it can reduce vacuum degree on the retained window edges by a larger amount.

Let \(\mathcal F_j\) contain the endpoint tuple and the first \(j\) queries, and freeze the process after \(N\). At a fixed cooling parameter \(u\), put
\[
T_j=\sum_{e\in F_j\cap W}h(\eta_j(e)),\qquad
S_j(u)=T_j-[M(G,u)-M(H_j,u)],
\]
\[
\boxed{
\mathcal Z_j(u)
=S_j(u)+\delta_{q_j}(H_j,u)
=T_j+m_{q_j}(H_j,u)-M(G,u).
}
\tag{12}
\]
Under the original charged law at \(u\), \(\mathcal Z_j\) is a martingale. In finite volume it is precisely
\(\mathbb E[\mathscr D_{G,W}-M(G,u)\mid\mathcal F_j]\).
The exposed and remaining window degrees occupy disjoint edges, so
\[
-M(G,u)\le\mathcal Z_j(u)\le2m-M(G,u),\qquad
|S_j(u)|\le2m.
\tag{13}
\]
The martingale increment is the negative transition score from (10). Conditional on the endpoint tuple, its initial value is \(\delta_{p_{\boldsymbol x}}(G,u)\). At the charge-stopping time its residual term is zero, and \(\mathcal Z_N=S_N\).

The mixed response satisfies
\[
\delta(u):=-\partial_u\log D_u
=\mathbb E_{\xi_u}\delta_{p_{\boldsymbol x}}(G,u).
\]
Consequently every query stopping prefix \(\sigma\le N\) satisfies
\[
\boxed{
\delta(u)
=\mathbb E_{\zeta_u}
\bigl[S_\sigma(u)+\delta_{q_\sigma}(H_\sigma,u)\bigr]
\ge\mathbb E_{\zeta_u}S_\sigma(u).
}
\tag{14}
\]
Here \(\zeta_u\) is the full stopping-record law, from which every prefix is reconstructed. Bounded optional stopping proves (14) first for bounded \(\sigma\); (13) then allows any almost surely finite \(\sigma\le N\). No bound on \(\mathbb E N\) is needed.

Thus a prefix supplies the response lower certificate
\[
\delta(0)\ge
\left[
\mathbb E_{\zeta_0}T_\sigma
-\mathbb E_{\zeta_0}\mathcal M_W(F_\sigma)
\right]_+,
\qquad
\mathcal M_W(F_\sigma)=M(G,0)-M(H_\sigma,0).
\tag{15}
\]
The nonnegative residual response is the precise omitted term. The expectation is still under the original source mixture.

## The prefix joining the four marks

Let \(\sigma_{\rm join}\) be the first query time at which the exposed nonzero graph connects all four original marks, and let \(A_{\rm join}\) be its active vertex set. Every exposed active component contains an original mark: a newly queried vertex with no prior active edge is unbalanced only if it is an original mark. At the charge-stopping time there is one active component containing all four marks. Hence \(\sigma_{\rm join}\le N\), and at \(\sigma_{\rm join}\) there is exactly one active component:
\[
\{x_1,x_2,x_3,x_4\}
\subseteq A_{\rm join}\subseteq A_{\rm stop},
\qquad
F_{\rm join}\subseteq\{e:e\cap A_{\rm join}\ne\varnothing\}.
\tag{16}
\]
Every queried zero edge meets a vertex that belongs to \(A_{\rm join}\) by this time. Thus \(V(F_{\rm join})\subseteq\mathcal N_1(A_{\rm join})\), just as for the completed stopping core.

The residual charge may still be nonzero. It is supported on \(A_{\rm join}\) and has total charge zero modulo four, but this does not turn its fiber into vacuum. Formula (14) gives
\[
\boxed{
\delta(0)\ge
\left[
\mathbb E T_{{\rm join},W}
-\mathbb E\mathcal M_W(F_{\rm join})
\right]_+
\ge
\left[
\mathbb E T_{{\rm join},W}
-\mathbb E\mathfrak C_W(V(F_{\rm join}))
\right]_+.
}
\tag{17}
\]
Here \(\mathfrak C_W\) is the optimized deterministic separator functional of the [critical stopping-cost theorem](../work/stopping-core-cost.md#an-enclosing-separator). Its bound applies to every finite edge deletion, so it may be evaluated after this prefix is fixed. No independence from the prefix is required.

The [two-port calibration](stopping-two-port-calibration.md) supplies a strict finite example: the joining prefix has eight active vertices of bounded diameter, while charge cancellation must subsequently expose an arbitrarily long remaining path. That example occurs with positive probability for each finite graph and gives no typical-size estimate. The joining prefix inherits neither the ordinary vacuum remainder nor the full stopping core's thermal-contact Laplace inequality.

## Finite-time information at each query

Fix \(\tau>0\). The next query edge is the same deterministic function of a given prefix under both laws. Define
\[
\kappa_\tau(H,q,e)
=D_{\rm KL}\bigl(P_0(\,\cdot\mid H,q,e)
\Vert P_\tau(\,\cdot\mid H,q,e)\bigr)\ge0,
\]
\[
L_q(H;\tau)=\log\frac{c_q(H,0)}{c_q(H,\tau)}
=\int_0^\tau\delta_q(H,u)\,du\ge0.
\]
Taking the logarithm of (5), or decomposing \(\log\Psi_q=\log\Psi_0+\log c_q\), gives the exact one-step identity
\[
\boxed{
\kappa_\tau(H,q,e)
=\tau\,\mathbb E_{P_0}\chi_e h(k)
-\int_0^\tau C_e(H,u)\,du
-L_q(H;\tau)
+\mathbb E_{P_0}L_{q'}(H';\tau).
}
\tag{18}
\]
All expectations in this formula use the uncooled transition \(P_0\). Positivity of \(\kappa_\tau\) does not assert a sign for the immediate exposure-minus-vacuum integral.

Let
\[
\mathcal K_{\rm end}(\tau)
=D_{\rm KL}(\xi_0\Vert\xi_\tau).
\]
The record entropy has the genuine sequential decomposition
\[
\boxed{
D_{\rm KL}(\zeta_0\Vert\zeta_\tau)
=\mathcal K_{\rm end}(\tau)
+\mathbb E_{\zeta_0}
\sum_{j<N}\kappa_\tau(H_j,q_j,e_{j+1}).
}
\tag{19}
\]
The endpoint term cannot be discarded when writing an equality for the original four independently summed source profiles.

There is also a finite-time prefix identity. Let \(\zeta_u^\sigma\) be the law of a prefix selected by the same fixed stopping rule under both parameters, and let \(\mathcal K_\sigma=D_{\rm KL}(\zeta_0^\sigma\Vert\zeta_\tau^\sigma)\). Put \(L(\tau)=\log(D_0/D_\tau)\). Summing (18), including the endpoint term, gives
\[
\boxed{
L(\tau)+\mathcal K_\sigma(\tau)
=
\mathbb E_{\zeta_0}\left[
\tau T_\sigma
-\int_0^\tau\mathcal M_W(u,F_\sigma)\,du
+L_{q_\sigma}(H_\sigma;\tau)
\right].
}
\tag{20}
\]
The residual term is nonnegative. At \(\sigma=N\) it vanishes, recovering the completed-record cooling identity; at a general prefix it must be retained.

For a direct entropy-cost interpretation, define the finite charged residual entropy and its signed difference from vacuum by
\[
B_q^H(\tau)
=\tau m_q(H,0)+\log\frac{\Psi_{q,\tau}(H)}{\Psi_{q,0}(H)},
\qquad
A_q^H(\tau)=B_0^H(\tau)-B_q^H(\tau).
\]
Here \(B_q^H\) is the reverse entropy of the finite residual \(q\)-flow law. Conditional entropy at one query gives
\[
B_q^H=\kappa_\tau(H,q,e)
+\mathbb E_{P_0}B_{q'}^{H'},
\]
\[
\boxed{
[B_0^H-B_0^{H'}]-\kappa_\tau(H,q,e)
=A_q^H-\mathbb E_{P_0}A_{q'}^{H'}.
}
\tag{21}
\]
Thus the compensated entropy itself has an exact stepwise difference representation. The quantities \(A_q^H\) need not be nonnegative. This distinction is why positive query relative entropy alone does not solve the remaining averaged cost problem.

## Fisher information and its finite budget

At a fixed parameter \(u\), define
\[
I(H,q,e;u)
=\mathbb E_{P_u}
\bigl(\partial_u\log P_u(k\mid H,q,e)\bigr)^2.
\]
Equation (10) gives the explicit nonnegative increment
\[
\boxed{
I(H,q,e;u)
=\operatorname{Var}_{P_u}
\bigl(\chi_e h(k)+m_{q'}(H',u)\bigr)\ge0.
}
\tag{22}
\]
If \(v_q(H,u)=\operatorname{Var}_{q,H,u}\mathscr D_{H,W}\), conditional variance gives
\[
v_q(H,u)
=I(H,q,e;u)+\mathbb E_{P_u}v_{q'}(H',u).
\tag{23}
\]
The first-order transition score vanishes in conditional mean, and
\(\kappa_\tau(H,q,e)=\tfrac12\tau^2 I(H,q,e;0)+o(\tau^2)\).

The initial endpoint score is
\[
\partial_u\log\xi_u(\boldsymbol x)
=-\bigl[\delta_{p_{\boldsymbol x}}(G,u)-\delta(u)\bigr].
\]
Adding this to the transition scores gives the full record score \(\partial_u\log\zeta_u(\alpha)=-[S_N(u)-\delta(u)]\). Define \(I_{\rm record}(u)=\mathbb E_{\zeta_u}(\partial_u\log\zeta_u)^2\). Orthogonality of the martingale increments therefore proves
\[
\boxed{
I_{\rm record}(u)
=\operatorname{Var}_{\xi_u}
\bigl(\delta_{p_{\boldsymbol x}}(G,u)\bigr)
+\mathbb E_{\zeta_u}\sum_{j<N}I(H_j,q_j,e_{j+1};u)
=\operatorname{Var}_{\zeta_u}S_N(u)
\le m^2.
}
\tag{24}
\]
The final bound follows because \(S_N=T_N+M(H_N,u)-M(G,u)\) takes values in an interval of length \(2m\). In finite volume one may equivalently write
\(I_{\rm record}=\operatorname{Var}_{\rho_u}\mathscr D_{G,W}
-\mathbb E_{\zeta_u}v_0(H_N,u)\).

Similarly, the record density bounds from the [fixed-window critical entropy theorem](../work/stopping-core-cost.md#actual-critical-stopping-entropy) give
\[
0\le\mathcal K_{\rm end}
+\mathbb E_{\zeta_0}\sum_{j<N}\kappa_\tau(H_j,q_j,e_{j+1})
\le2m\tau.
\tag{25}
\]
The nonnegative information sums have finite expectation even when the query length has no proved first moment.

## Why query information does not isolate charge transport

The induced cubic neutral-plaquette example in [stopping-articulation-entropy.md](stopping-articulation-entropy.md#a-strict-cubic-calibration) gives an exact local diagnostic. At the prefix before its first plaquette query, the remaining source law factors into a charged source piece and a vacuum four-cycle. Cool the four cycle edges, set \(s=t^4\), and query one of them before completing the source charges.

The initial residual response in this window is zero. The first edge residue \(k\) has law \(s^{h(k)}/(1+s)^2\). Deleting that edge destroys the only vacuum cycle, so
\[
\mathbb E h(k)=\frac{2s}{1+s},\qquad
C_e=\frac{8s}{1+s},\qquad
\boxed{\mathbb E[\chi_e h(k)-C_e]=-\frac{6s}{1+s}<0.}
\tag{26}
\]
The remaining three-edge path carries forced residue \(k\), hence its residual response is \(3h(k)\). Its expectation exactly compensates (26) in (11). The first query has strictly positive KL and Fisher information under cycle cooling; once \(k\) is known, the remaining cycle residues are forced and their transitions contribute zero information.

The [two-port calibration](stopping-two-port-calibration.md) makes the obstruction source-bearing: the two candidate queried edges have the same local residual charge labels, the same tangent, the same vacuum window cost and the same transition KL and Fisher information, yet their immediate compensated means have opposite signs. It also supplies essential charged-tree transport with positive response and zero transition information. These are finite exact calculations at any fixed positive common initial tangent, including \(t_c\), with the stated sufficiently large cycle in the two-port case.

More generally, querying an edge outside \(W\) gives immediate mean \(-C_e\le0\). If instead the cooling experiment consists of only the queried edge, then \(C_e=M(H,\{e\})\) and the immediate mean is the nonnegative single-bond response (9). Moving the cooling window after each query would be a different experiment and cannot justify that sign for the original fixed window.

## Passage to the actual critical record law

Fix \(R\), a finite \(W\), and finite cooling parameters. The [actual critical stopping law](../work/stopping-core-cost.md#actual-critical-stopping-entropy) is the total-variation limit of complete finite-box records. Every prefix is a measurable function of that complete record. The same statement holds for a fixed optional-prefix rule. One may embed all finite-box records in the countable space of finite triples and extend bounded quantities arbitrarily off their support. Every positive-mass limiting record eventually has its whole one-step query neighborhood inside the box; boundary-only records have vanishing total mass.

For a fixed feasible prefix, the finite edge deletion and finite cooling are bounded positive spin tilts of the established critical state. Consequently its cavity correlations, normalized clock characters and finite-window derivatives have limits. A positive-mass prefix extends to some finite full stopping record. The unqueried part of that record is a finite admissible completion of its residual charge. On the fixed finite graph supporting this completion, \(c_q\) is strictly positive at every finite cooling parameter. Finite clock coupling monotonicity bounds the character in every sufficiently large deleted outer graph below by that same positive value. Thus the limiting denominator \(c_q(H,u)\) is positive. Formula (5) defines the actual limiting transition kernel without constructing a global residual charged flow.

The scalar limits \(m_q\), \(M\), and \(v_q\) retain their finite-volume bounds. In particular \(0\le m_q\le2m\) and \(0\le v_q\le m^2\). The original degree variable on an infinite full flow is not needed: the local formulas and finite-volume conditional identities make (12) a bounded martingale directly on the constructed critical record space. Optional stopping and dominated convergence prove (14)–(17) there.

The score identities also pass through bounded local differentiation. For every fixed prefix, its density under a finite cooling relative to the original prefix law lies in \([e^{-2m\tau},e^{2m\tau}]\); its score has absolute value at most \(2m\). Apply the finite chain rules first to prefixes of at most \(n\) queries, padding a completed exploration by deterministic stop symbols. These prefix sigma-fields increase to the complete-record sigma-field because \(N<\infty\) almost surely. Bounded likelihood ratios give convergence of prefix relative entropies, and bounded martingale convergence gives convergence of prefix score variances. Monotone convergence of the nonnegative conditional increments then proves (19) and (24)–(25), without exchanging an uncontrolled query count with a derivative.

In this passage \(B_q^H\) and \(v_q(H,u)\) mean the scalar limits of their finite-volume local-normalizer expressions. They are not asserted to be an entropy or variance of an unconstructed global infinite residual-flow law. The record and prefix relative entropies, transition entropies, and martingale variances are genuine quantities of the constructed critical record laws. No limit with simultaneously unbounded \(R\) or \(W\) is claimed.

## Scope and contribution

The new response certificate uses the first source-joining prefix while retaining its charged fiber and nonnegative residual response. The transition, score and entropy formulas specify exactly what is gained and lost at each query. The single-bond cavity slacks are positive, but the complete fixed-window query reward remains signed. Neither the prefix bound nor the finite information budgets estimate the original source-scale response from below without further geometric or response control.

The coordinating investigator supplied the optional-prefix application, the first source-joining choice and the explicit cavity-slack decomposition. The local-cost investigator independently reconstructed the transition score and information recursion and supplied the query-local neutral-plaquette calculation. The compact-contact investigator supplied the separate induced cubic two-port and strict-prefix calibrations. These input contributions are distinct from a subsequent complete independent review of this manuscript. No numerical scan, navigation edit or commit was used.
