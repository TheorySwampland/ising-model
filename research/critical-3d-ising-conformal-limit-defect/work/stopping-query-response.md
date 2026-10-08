# Residual response and the source-joining prefix

Research date: 2026-10-08. The charge-stopping exploration admits a bounded response martingale with a nonnegative residual term. It yields an endpoint certificate from any adapted query prefix, including the first time the exposed active graph joins the four physical sources. At this earlier prefix the remainder is charged, and its response is retained explicitly. A positive cavity formula identifies a local source-sensitive bond response; the immediate query reward also subtracts vacuum changes on the other response edges and can have either sign.

The transition score, relative entropy and Fisher information have exact sequential decompositions, including the initial endpoint mixture. These identities and their finite information budgets hold in the actual critical record law at each fixed source scale and finite cooling window. They do not require a finite expected query count or a global infinite residual-flow law.

## Fixed source law and transition

Keep the four original nonzero nonnegative smooth profiles with disjoint compact supports, their weights \(w_{i,R}(x)=b_Rf_i(x/R)\), and the prescribed critical nearest-neighbor free state. Initially work in a finite free graph \(G\), with positive tangents \(t_e\le t_c\) and positive original charged normalizer. Cool a fixed finite edge window \(W\), of size \(m\), by \(t_e(u)=t_e e^{-u\mathbf1_{\{e\in W\}}}\). Source coefficients and the deterministic query rule remain fixed.

For any charge \(q:V(G)\to\mathbb Z/4\mathbb Z\), put

\[
\Psi_{q,u}(H)=\sum_{\operatorname{div}r=-q\ (4)}
\prod_{e\in E(H)}t_e(u)^{h(r_e)},\qquad
c_q(H,u)=\frac{\Psi_{q,u}(H)}{\Psi_{0,u}(H)},
\quad h(0)=0,\ h(1)=h(3)=1,\ h(2)=2.
\tag{1}
\]

The normalized character is \(c_q=\langle\cos(q\cdot\theta)\rangle\) in the positive-reference four-state clock model. A charge is feasible when its partition function is positive. Finite cooling preserves feasibility.

The ordered endpoint tuple has the unchanged law

\[
\xi_u(\boldsymbol x)
=\frac{(\prod_iw_{i,R}(x_i))c_{p_{\boldsymbol x}}(G,u)}
{\sum_{\boldsymbol y}(\prod_iw_{i,R}(y_i))c_{p_{\boldsymbol y}}(G,u)},
\qquad
D_u=2\sum_{\boldsymbol x}\Bigl(\prod_iw_{i,R}(x_i)\Bigr)c_{p_{\boldsymbol x}}(G,u),
\quad p_{\boldsymbol x}=\sum_i\mathbf1_{x_i}.
\tag{2}
\]

Use the [charge-stopping rule](charge-stopping-core.md#fixed-law-and-stopping-rule). After \(j\) queries the prefix \(\beta_j=(\boldsymbol x,F_j,\eta_j)\) determines
\(H_j=G\setminus F_j\) and \(q_j=p_{\boldsymbol x}+\operatorname{div}\eta_j\pmod4\). Every edge deletion retains vertices. The stopping time is \(N=\inf\{j:q_j=0\}\).

Every completion of a given prefix produces that same prefix, so its unqueried field is the unrestricted \(q_j\)-charged law on \(H_j\). Suppose the next queried edge is \(e=a b\), oriented from \(a\) to \(b\), and set \(d_e=\mathbf1_a-\mathbf1_b\), \(H'=H\setminus e\), \(g(u)=G_{H',u}(a,b)\). The next charge is \(q'=q+kd_e\), and

\[
\boxed{
P_u(k\mid H,q,e)
=\frac{t_e(u)^{h(k)}\Psi_{q',u}(H')}{\Psi_{q,u}(H)}
=\frac{t_e(u)^{h(k)}c_{q'}(H',u)}
{(1+t_e(u)g(u))^2c_q(H,u)}.
}
\tag{3}
\]

The second equality uses the ordinary vacuum identity
\(\Psi_{0,u}(H)/\Psi_{0,u}(H')=(1+t_e(u)g(u))^2\).
At a general prefix this fiber is charged; it becomes vacuum only at complete charge stopping.

## Positive residual response

Let \(m_q(H,u)\) be the mean of the remaining window degree \(\sum_{e\in E(H)\cap W}h(r_e)\), and write \(M(H,u)=m_0(H,u)\). The [finite clock covariance positivity](signed-energy-product.md#positivity-on-the-four-state-group) and the [spatial response formula](../msg/clock-flow-screening.md#spatial-derivative-theorem) imply, for every feasible residual charge,

\[
\boxed{
\delta_q(H,u)=m_q(H,u)-M(H,u)
=-\partial_u\log c_q(H,u)\ge0,
\qquad 0\le\delta_q(H,u)\le2m.
}
\tag{4}
\]

There is an explicit positive formula for each bond contribution. In the cavity \(H'=H\setminus e\), at a fixed parameter, set

\[
A=c_q(H'),\quad B=c_{q+d_e}(H')+c_{q-d_e}(H'),\quad
C=c_{q+2d_e}(H'),\quad g=G_{H'}(a,b),\quad t=t_e.
\]

The cavity expansion and its two nonnegative covariance differences are

\[
c_q(H)=\frac{A+tB+t^2C}{(1+tg)^2},\qquad
\Delta_1=B-2gA\ge0,\qquad \Delta_2=C-g^2A\ge0.
\tag{5}
\]

Indeed, \(\Delta_1=2\operatorname{Cov}(\cos(q\cdot\theta),\cos(d_e\cdot\theta))\). Also \(2d_e=-2d_e\) modulo four and \(c_{2d_e}=g^2\), so \(\Delta_2\) is the analogous covariance with \(\cos(2d_e\cdot\theta)\). Differentiating the first expression gives

\[
\boxed{
\delta_q(e;H):=t_e\partial_{t_e}\log c_q(H)
=\frac{t[(1-tg)\Delta_1+2t\Delta_2]}
{(1+tg)(A+tB+t^2C)}\ge0,
\qquad
\delta_q(H;W)=\sum_{e\in E(H)\cap W}\delta_q(e;H).
}
\tag{6}
\]

Feasibility makes the denominator positive, and \(1-tg>0\). The single-bond response vanishes exactly when both covariance differences vanish. Neutral articulation factorization suffices for this; no converse geometric assertion is made. A bridge with forced residue \(k\) has response \(h(k)\), including zero for a neutral bridge.

## Bounded query martingale

For the transition (3), put \(\chi_e=\mathbf1_{\{e\in W\}}\) and
\(C_e(H,u)=M(H,u)-M(H',u)\ge0\). Conditional expectation of the full remaining degree yields

\[
\boxed{
\delta_q(H,u)
=\mathbb E_{P_u}\bigl[\chi_e h(k)-C_e(H,u)+\delta_{q'}(H',u)\bigr],
\quad
\partial_u\log P_u(k)
=-\bigl[\chi_e h(k)+m_{q'}(H',u)-m_q(H,u)\bigr].
}
\tag{7}
\]

The score has conditional mean zero. The immediate reward \(\chi_e h(k)-C_e\) has no general positive mean. If \(a_f(H,u)\) denotes the vacuum mean degree of a retained edge, its exact mean is

\[
\mathbb E_{P_u}[\chi_e h(k)-C_e(H,u)]
=\chi_e\delta_q(e;H,u)
-\sum_{f\in W\cap E(H')}[a_f(H,u)-a_f(H',u)].
\]

The first term is the positive source-sensitive response (6). Every term in the sum is nonnegative by ordinary GKS. Querying one edge changes the vacuum mean on the rest of the fixed window as well.

Let \(\mathcal F_j\) contain the endpoint tuple and the first \(j\) queries, freezing after \(N\), and define

\[
T_j=\sum_{e\in F_j\cap W}h(\eta_j(e)),\qquad
S_j(u)=T_j-[M(G,u)-M(H_j,u)],
\]
\[
\boxed{
\mathcal Z_j(u)=S_j(u)+\delta_{q_j}(H_j,u)
=T_j+m_{q_j}(H_j,u)-M(G,u).
}
\tag{8}
\]

This is a martingale under the charged law at parameter \(u\). In finite volume it is the conditional expectation of full window degree minus its vacuum mean. Exposed and unqueried window degrees occupy disjoint edges, giving

\[
-M(G,u)\le\mathcal Z_j(u)\le2m-M(G,u),\qquad |S_j(u)|\le2m.
\tag{9}
\]

Its initial value conditional on the endpoints is \(\delta_{p_{\boldsymbol x}}(G,u)\); its terminal value is \(S_N(u)\). The mixed response is
\(\delta(u)=-\partial_u\log D_u=\mathbb E_{\xi_u}\delta_{p_{\boldsymbol x}}(G,u)\).
Consequently any almost surely finite adapted query prefix \(\sigma\le N\) obeys

\[
\boxed{
\delta(u)=\mathbb E_{\zeta_u}[S_\sigma(u)+\delta_{q_\sigma}(H_\sigma,u)]
\ge\mathbb E_{\zeta_u}S_\sigma(u),
}
\tag{10}
\]

where \(\zeta_u\) is the full stopping-record law. Bounded optional stopping proves this without a bound on \(\mathbb E N\). Nonnegativity of \(\delta(u)\) permits taking the positive part of the last expectation.

## First source joining

Let \(\sigma_{\rm join}\) be the first query time when one exposed active component contains all four physical marks, and let \(A_{\rm join}\) be its active vertex set. Every exposed active component contains an original mark; complete charge stopping has exactly one such component. Thus \(\sigma_{\rm join}\le N\), and

\[
\{x_1,x_2,x_3,x_4\}\subseteq A_{\rm join}\subseteq A_{\rm stop},\qquad
F_{\rm join}\subseteq\{e:e\cap A_{\rm join}\ne\varnothing\},\qquad
V(F_{\rm join})\subseteq\mathcal N_1(A_{\rm join}).
\tag{11}
\]

For the edge assertion, a queried vertex was either already on an exposed active edge or was an original mark. All marks belong to \(A_{\rm join}\) by joining time; queried zero residues are therefore also covered. The residual charge is supported in \(A_{\rm join}\) and has total charge zero modulo four, but it need not vanish.

Write \(\mathcal M_W(F)=M(G,0)-M(G\setminus F,0)\), and let \(\mathfrak C_W(V(F))\) be the optimized enclosing-separator functional of the [critical stopping-cost theorem](stopping-core-cost.md#an-enclosing-separator). It bounds every finite deterministic deletion cost and is bounded by \(m_*|W|\), where \(m_*=2t_c/(1+t_c)<1\), independently of the size of the record. Applying (10) after fixing the prefix gives

\[
\boxed{
\delta(0)\ge
\left[\mathbb E T_{{\rm join},W}-\mathbb E\mathcal M_W(F_{\rm join})\right]_+
\ge
\left[\mathbb E T_{{\rm join},W}-\mathbb E\mathfrak C_W(V(F_{\rm join}))\right]_+.
}
\tag{12}
\]

Every expectation retains the original four-profile critical source law. The omitted term in the exact identity is the nonnegative residual response \(\mathbb E\delta_{q_{\rm join}}(H_{\rm join},0)\). Source joining inherits neither the ordinary vacuum fiber nor the complete stopping core's thermal-contact Laplace estimate.

## Sequential entropy and information

Fix \(\tau>0\), define

\[
\kappa_\tau(H,q,e)=D_{\rm KL}(P_0(\cdot\mid H,q,e)\Vert P_\tau(\cdot\mid H,q,e)),\qquad
L_q(H;\tau)=\log\frac{c_q(H,0)}{c_q(H,\tau)}=\int_0^\tau\delta_q(H,u)\,du\ge0.
\]

Taking logarithms in (3) gives

\[
\boxed{
\kappa_\tau
=\tau\mathbb E_{P_0}\chi_e h(k)-\int_0^\tau C_e(H,u)\,du
-L_q(H;\tau)+\mathbb E_{P_0}L_{q'}(H';\tau).
}
\tag{13}
\]

The query edge is the same deterministic function of a prefix at both parameters. Thus with \(\mathcal K_{\rm end}=D_{\rm KL}(\xi_0\Vert\xi_\tau)\),

\[
\boxed{
\mathcal K(\tau):=D_{\rm KL}(\zeta_0\Vert\zeta_\tau)
=\mathcal K_{\rm end}+\mathbb E_{\zeta_0}\sum_{j<N}\kappa_\tau(H_j,q_j,e_{j+1})
\le2m\tau.
}
\tag{14}
\]

All summands and the endpoint term are nonnegative. For an adapted prefix selected by the same rule under both parameters, let \(\mathcal K_\sigma\) be its genuine relative entropy and \(L(\tau)=\log(D_0/D_\tau)\). Summing (13), with its endpoint term, gives

\[
\boxed{
L(\tau)+\mathcal K_\sigma(\tau)
=\mathbb E_{\zeta_0}\left[
\tau T_\sigma-\int_0^\tau\mathcal M_W(u,F_\sigma)\,du
+L_{q_\sigma}(H_\sigma;\tau)\right].
}
\tag{15}
\]

The last term vanishes at complete stopping and must otherwise be retained. Positive information therefore does not by itself make the immediate reward positive.

The compensation has a direct stepwise entropy expression. In finite volume define
\(B_q^H=\tau m_q(H,0)+\log[\Psi_{q,\tau}(H)/\Psi_{q,0}(H)]\), the reverse entropy of the residual charged law, and \(A_q^H=B_0^H-B_q^H\). Conditional entropy gives

\[
\boxed{
[B_0^H-B_0^{H'}]-\kappa_\tau(H,q,e)
=A_q^H-\mathbb E_{P_0}A_{q'}^{H'}.
}
\tag{16}
\]

The state quantity \(A_q^H\) can have either sign. Its telescoping retains the exact compensation discarded by a mean-only deletion bound.

At a fixed \(u\), the conditional Fisher information is

\[
I(H,q,e;u)
=\operatorname{Var}_{P_u}[\chi_e h(k)+m_{q'}(H',u)]\ge0.
\]

The martingale increments are the negative transition scores, and the initial endpoint score is \(-[\delta_{p_{\boldsymbol x}}(G,u)-\delta(u)]\). Their sum is the full record score \(-[S_N(u)-\delta(u)]\). Define \(I_{\rm record}(u)=\mathbb E_{\zeta_u}(\partial_u\log\zeta_u)^2\). Orthogonality gives

\[
\boxed{
I_{\rm record}(u)
=\operatorname{Var}_{\xi_u}\delta_{p_{\boldsymbol x}}(G,u)
+\mathbb E_{\zeta_u}\sum_{j<N}I(H_j,q_j,e_{j+1};u)
=\operatorname{Var}_{\zeta_u}S_N(u)\le m^2.
}
\tag{17}
\]

The last bound follows from the interval of length \(2m\) in (9). In finite volume, conditional variance also yields
\(v_q(H,u)=I(H,q,e;u)+\mathbb E_{P_u}v_{q'}(H',u)\), where \(v_q\) is the remaining degree variance. The bounded information sums need no query-count moment.

## Exact calibration

The [complete induced-cubic calibration](../msg/stopping-two-port-calibration.md) uses two hubs joined by a two-edge short arc and an \((n-2)\)-edge long arc, with two fixed source leaves at each hub. Every edge has tangent \(t=t_c\); the response window is the cycle. After the four forced source spokes, both hubs have residual charge two. Set

\[
p=\frac{t^{n-4}}{1+t^{n-4}},\qquad C_n=\frac{2nt^n}{1+t^n}.
\]

The first queried residue on either arc determines the full cycle field. Both candidate edges have endpoint charge labels \((2,0)\), tangent \(t\), vacuum deletion cost \(C_n\), and identical transition relative entropy and Fisher information. Nevertheless their immediate expected rewards are

\[
2p-C_n<0,\qquad 2(1-p)-C_n>0
\quad\text{when }nt^4>1\text{ and }nt^n<\tfrac12.
\tag{18}
\]

The conditions hold for sufficiently large even \(n\). The block carries both charged hubs and is not a neutral articulation appendage. The sign difference comes from exposing different portions of the same total charged transport. The full response is \(4+2(n-4)p-C_n>3\).

For an explicit fixed long-first query rule, the event with residue one on both arcs has probability \(p(1-p)>0\). Joining occurs after seven total queries with eight active vertices of bounded diameter, but the residual dipole forces \(n-3\) additional long-arc edges before charge stopping. Thus \(|A_{\rm stop}|=n+4\). This establishes strict prefix reduction, without typicality or a probability bound uniform in \(n\).

Averaging all four residue cases for this rule gives the exact joining certificate and remaining response

\[
\boxed{
\mathbb E[T_{{\rm join},W}-\mathcal M_W(F_{\rm join})]
=4-2p+2(n-3)p^2-C_n>2,
\qquad
\mathbb E\delta_{q_{\rm join}}(H_{\rm join};W)
=2(n-3)p(1-p)>0.
}
\tag{19}
\]

The sum equals the full response. Every joining record has the same true vacuum cost \(C_n\) as complete stopping, since its first cycle-edge deletion already destroys the only vacuum cycle. Smaller exposed geometry does not automatically lower the exact cost.

The companion graph retaining only the short path has unique charged transport, response four and zero transition information. Conversely, the [neutral plaquette](../msg/stopping-query-entropy.md#why-query-information-does-not-isolate-charge-transport) has positive query information and zero original source response: its first immediate reward is negative and its forced charged remainder compensates it exactly. These examples exclude an identification of positive query information with original source transport; they do not exclude estimates retaining the full residual state.

## Critical passage and scope

Fix \(R\), finite \(W\), and finite cooling parameters. The established [critical stopping-record theorem](stopping-core-cost.md#actual-critical-stopping-entropy) gives total-variation convergence of complete finite-box records on the common countable space of finite records, with almost surely finite \(N\). Every query prefix and the source-joining prefix are measurable functions of that record. A positive limiting record eventually lies inside the outer box together with its entire query neighborhood.

For a fixed prefix, deleting its finite edge set and cooling its finite window are bounded positive local spin tilts. Its normalized clock characters, cavity correlations and window derivatives therefore converge. A positive-mass prefix has a finite admissible completion contained in its complete stopping record. Clock monotonicity bounds the residual character below by its strictly positive value on that finite completion graph, so the denominator in (3) remains positive in the critical limit. The limiting formula defines its actual transition kernel without postulating an infinite residual-flow law.

The finite-volume identities and bounds make (8) a bounded martingale directly on the critical record space. Bounded optional stopping proves (10)–(12) there. The separator cost is uniformly bounded, so its record average passes without a size moment. Fixed-window score differentiation also passes through the local spin limits.

For completeness, a prefix density under finite cooling lies in \([e^{-2m\tau},e^{2m\tau}]\), and its score has absolute value at most \(2m\). Apply entropy and score decompositions first to the first \(n\) queries, padding a completed record by deterministic stop symbols. These sigma-fields increase to the full record sigma-field. Bounded likelihood ratios give convergence of their relative entropies, bounded martingale convergence gives convergence of score variances, and monotone convergence handles the nonnegative conditional information sums. This proves the actual critical identities (14)–(17) and their finite budgets without exchanging an uncontrolled query length with differentiation. Residual \(B_q^H\) and \(v_q(H,u)\) in this passage are only bounded scalar limits of their local-normalizer expressions; the record entropies and variances are genuine quantities of the constructed law.

The new certificate depends on the first source-joining prefix and retains its nonnegative residual response. No source-scale upper bound for its geometry or averaged deletion cost has been proved. No simultaneous unbounded-window limit, source-scale tightness, or nonzero continuum fourth deficit follows. The original four source profiles remain fixed throughout the theorem; the separate calibration uses four fixed point weights realizable by fixed disjoint smooth bumps and is not substituted into that theorem.

The [complete source derivation](../msg/stopping-query-entropy.md) contains the detailed conditional entropy and variance recursions. The [independent actual-file review](../msg/stopping-query-entropy-review.md) passed the full source, all 27 calibration equations, and all 19 canonical equations. Its requested positive-normalizer clarification was applied; no correction remains unresolved. No numerical scan, navigation edit or commit was used.

The subsequent [residual-charge bonus](stopping-residual-charge-bonus.md) quantitatively retains part of the nonnegative remainder in (10). Every eligible residual charge has a uniform positive star response; edge packing adds an explicit bonus to the same prefix certificate. The existing negative-prefix rectangle then gives a positive certificate approaching its full response. The signed prefix cost remains present, including for neutral excursions.
