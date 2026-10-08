# Charge-stopping core and conditional excursion

Research date: 2026-10-08. A deterministic exploration gives a connected core \(A\) carrying the four original charges, with an ordinary vacuum remainder after its complete query record is fixed. The actual critical collision component \(K\) satisfies
\[
\mathbb P\bigl(d_{\rm H}^{(\infty)}(K,A)\ge L\mid\text{query record}\bigr)
\le\min\{1,C|A|/L\}.
\]
There is no inverse fourth-deficit factor. Thermal contact already occurs in \(A\), and its edge-deletion cost is no larger than the previous full-skeleton cost. The remaining source-scale question is an upper size bound for this exposed core.

The later [query-response theorem](stopping-query-response.md) gives a bounded martingale and a lower response certificate at any adapted prefix, including first joining of the four physical sources. That earlier prefix can be strictly smaller, but its remainder stays charged and it does not inherit the vacuum fiber or the thermal-contact statement proved here.

## Fixed law and stopping rule

Retain the four original fixed nonzero \(f_i\in C_c^\infty(\mathbb R^3)\), nonnegative with disjoint compact supports, the weights \(w_{i,R}(x)=b_Rf_i(x/R)\), and the prescribed critical nearest-neighbor free state. Use the [exact charged-flow coupling](four-charge-flow.md) with the original endpoint weights. Its residue field has
\[
\operatorname{div}r=-p\pmod4,\qquad p=\sum_{i=1}^4\mathbf1_{x_i},
\]
and edge weights \(t_e^{h(r_e)}\), where \(t_e=\tanh J_e\), \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). The nonzero-residue source skeleton is \(K_{\rm sk}\), contained in the filled collision component \(K\).

First work in a finite free graph \(G\). Fix deterministic vertex and incident-edge orders, compatible with ambient lattice orders. Starting from \(F=\varnothing\), reveal one edge at a time. At each step compute
\[
q=p+\operatorname{div}(r|_F)\pmod4.
\tag{1}
\]
If \(q\ne0\), choose the first vertex with nonzero \(q\), reveal its first unqueried incident edge, and update \(q\). Stop when \(q=0\). A nonzero residual charge always has an unqueried incident edge, by the original flow constraint.

Let \(\alpha=(\mathbf x,F,\eta)\), \(\eta=r|_F\), be the complete stopping record, including queried zero residues. The record reconstructs the query order. Let \(A\) be the vertex set of its nonzero exposed edges and \(U=V(F)\).

Every exposed active component contains a source: a queried vertex with no previously exposed active edge can be unbalanced only if it is an original mark. At termination \(\operatorname{div}\eta=-p\), so each exposed active component has a number of marks divisible by four. Thus exactly one such component exists and contains all four marks. Consequently
\[
\boxed{
A\text{ is connected},\quad
\{x_1,\ldots,x_4\}\subseteq A\subseteq K_{\rm sk}\subseteq K,\quad
F\subseteq\{e:e\cap A\ne\varnothing\},\quad
U\subseteq\mathcal N_1(A),\quad |U|\le7|A|.
}
\tag{2}
\]
Also \(|F|\le6|A|\). The core can contain cycles and depends on the fixed query rule.

## Exact vacuum remainder

Write \(H=G\setminus F\) for edge deletion, retaining every vertex. Any full flow agreeing with \(\eta\) produces the same queries and stops at the same time; no unqueried edge is inspected to verify the stop. Since the exposed residues already carry all four charges, the remaining divergence is zero. Conversely every vacuum residue flow on \(H\) completes this same record.

Let \(\Psi_0(H)\) be the vacuum residue partition function and \(\mathcal A_G=\frac12D_G\Psi_0(G)\) the charged source sum, where \(D_G=-\kappa_G(M_1,M_2,M_3,M_4)>0\). The exact record mass is
\[
\boxed{
\mathbb P_G(\alpha)
=\frac{\left(\prod_iw_i(x_i)\right)
\left(\prod_{e\in F}t_e^{h(\eta_e)}\right)\Psi_0(H)}
{\mathcal A_G},
\qquad
r|_H\mid\alpha\sim\nu_H^0.
}
\tag{3}
\]
The remainder is unrestricted vacuum flow. In particular, its components may meet several core vertices. This differs from the separation-conditioned exterior of the [terminal block core](source-core-pruning.md#exact-terminal-core).

There is an exact finite-volume kernel for the full component, including the current decorations. For \(u\in U\setminus A\), define
\[
\pi_u=1-\prod_{\substack{e\in F\\e=\{a,u\},\,a\in A}}(1-t_e^2).
\]
Independently sample two vacuum currents on \(H\) and independent \(I_u\sim\operatorname{Bernoulli}(\pi_u)\). Then, as vertex sets,
\[
\boxed{
K\mid\alpha\ \overset{\rm law}{=}\
\bigcup_{a\in A\cup\{u\in U\setminus A:I_u=1\}}C_a^{00}(H).
}
\tag{4}
\]
The nonzero exposed edges connect \(A\). Every queried edge leaving \(A\) has zero residue and independently decorates open with probability \(t_e^2\). Distinct outside seed vertices use disjoint sets of those edges. On \(H\), vacuum residues plus their independent decorations have exactly the support law of two sourceless currents. These observations prove (4).

Switching and GKS yield the conditional point estimates
\[
\begin{aligned}
\mathbb P_G(z\in K_{\rm sk}\mid\alpha)
&\le\sum_{a\in A}G_H(a,z)^2,\\
\mathbb P_G(z\in K\mid\alpha)
&\le\sum_{a\in A}G_H(a,z)^2
+\sum_{u\in U\setminus A}\pi_uG_H(u,z)^2
\le\sum_{a\in U}G_H(a,z)^2.
\end{aligned}
\tag{5}
\]
At criticality choose a fixed \(K_*\ge1\) with \(G_c(a,z)\le K_* /(1+\|a-z\|_\infty)\). Each covariance in (5) is at most \(G_c(a,z)\), giving an explicit inverse-square sum without a source normalizer.

## Conditional excursion

The deleted edges are localized: \(F\subseteq E(U)\). For disjoint vertex sets \(U,T\), two vacuum currents satisfy
\[
\mathbf P^{00}_{G\setminus F}(U\leftrightarrow T)
\le\mathbf P^{00}_G(U\leftrightarrow T).
\tag{6}
\]
This is the special case of [Duminil-Copin–Lis–Qian, Lemma 3.2](https://www.ihes.fr/~duminil/publi/2021XORII.pdf#page=15) in which all restored edges have both endpoints in \(U\).

For completeness, reveal all vacuum components meeting \(T\). On avoidance of \(U\), their union \(C\) misses every restored edge. A complete record has a fixed intrinsic activity times \((Z_{G\setminus C}/Z_G)^2\). Increasing an edge coupling inside \(U\) decreases this ratio, because its logarithmic derivative is \(G_{G\setminus C}(e)-G_G(e)\le0\). Summing the unchanged collection of avoidance records proves (6). This argument asserts no monotonicity for arbitrary current events or arbitrary edge changes.

Put \(\mathcal D=d_{\rm H}^{(\infty)}(K,A)\). For an integer \(L\ge2\), every vertex at distance at least \(L\) from \(A\) is at distance at least \(L-1\) from every \(a\in U\). By (4), an excursion to that set requires a residual vacuum component from \(U\). Restore \(F\) using (6), and apply the [credited diagonal free-box screen](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) to each \(a\in U\). Its six reflected distances equal \(2(L-1)\). In outer boxes containing the required full screening cubes,
\[
\mathbb P_G(\mathcal D\ge L\mid\alpha)
\le\min\left\{1,\frac{12K_*|U|}{2L-1}\right\}.
\]
The screen is applied after restoration to the full box, not to a graph with holes.

At fixed \(R\), the existing critical internal-flow law determines the stopping record from the finite component and its zero crossing residues. All queries occur within its one-step neighborhood. The established total-variation convergence therefore passes the stopping record jointly with \(K\). On each positive-probability record atom, conditional bounded probabilities converge. For fixed \(\alpha,L\), sufficiently large boxes contain all screening cubes. Thus the actual critical law satisfies
\[
\boxed{
\mathbb P_{R,\mathrm{crit}}(\mathcal D\ge L\mid\alpha)
\le\min\left\{1,\frac{84K_*|A|}{L}\right\},
\qquad L\ge2.
}
\tag{7}
\]
The point bounds (5) pass in the same way, with \(G_H\) replaced by the finite-edge-deleted critical covariance. No global infinite exterior-current law is required.

For every \(0<p<1\), integrating (7) gives
\[
\boxed{
\mathbb E_{R,\mathrm{crit}}[\mathcal D^p\mid\alpha]
\le\frac{(84K_*|A|)^p}{1-p}.
}
\tag{8}
\]
If the source supports lie within radius \(C_0R\), connectedness gives \(\operatorname{rad}A\le C_0R+|A|\). Therefore, for \(u\ge1,v\ge2\),
\[
\boxed{
\mathbb P\bigl(\operatorname{rad}K>[C_0+(1+v)u]R\bigr)
\le\mathbb P(|A|>uR)+C/v.
}
\tag{9}
\]
Tightness of \(|A|/R\) would suffice for source-scale tightness of \(K\). That core-size estimate remains open.

## Cooling and compact core contact

For a finite edge window \(W\), cool its tangents by \(t_e(u)=t_e(0)e^{-u}\), keeping the query rule and all source coefficients fixed. Set
\[
T_{F,W}=\sum_{e\in F\cap W}h(\eta_e),\qquad
\Phi_H(u)=\Psi_{0,u}(H)/\Psi_{0,0}(H),
\]
and let \(\zeta_u\) be the stopping-record law. Reweighting (3) gives
\[
\boxed{
\frac{D_\tau}{D_0}
=\mathbb E_{\zeta_0}
\left[e^{-\tau T_{F,W}}
\frac{\Phi_{G\setminus F}(\tau)}{\Phi_G(\tau)}\right].
}
\tag{10}
\]

Let \(M_H(u)\) be the vacuum mean of \(\sum_{e\in W\cap E(H)}h(r_e)\). For a retained edge,
\[
\mathbb E_{\nu^0_{H,u}}h(r_e)
=\frac{2t_e(u)}{1-t_e(u)^2}
\bigl[G_{H,u}(e)-t_e(u)\bigr].
\]
Ordinary GKS gives
\[
\mathcal M_W(u,F):=M_G(u)-M_{G\setminus F}(u)\ge0,
\qquad
\partial_u\log\frac{\Phi_{G\setminus F}(u)}{\Phi_G(u)}
=\mathcal M_W(u,F).
\tag{11}
\]
Thus the quotient in (10) is at least one. Also \(T_{F,W}\le6|A\cap V(W)|\): each nonzero queried edge contributes at most two and has both endpoints in \(A\). It follows that
\[
\boxed{
\mathbb E_{\zeta_0}e^{-6\tau|A\cap V(W)|}
\le\mathbb E_{\zeta_0}e^{-\tau T_{F,W}}
\le D_\tau/D_0.
}
\tag{12}
\]

Apply this to the unchanged compact source-excluding thermal shell \(W_R\), with \(V_R=V(W_R)\), and use its proved softening staircase \(s_R\downarrow0\). The appropriate tangent parameter is
\[
\tau_R=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s_R)}\downarrow0.
\]
The shell theorem gives \(D_R(s_R)/D_R(0)\le CR^{-4}\). Fixed-scale internal-record convergence passes (12) to the original critical law. Hence
\[
\boxed{
\mathbb P_{\mathrm{crit}}
\left(|A\cap V_R|\le\frac{\log R}{3\tau_R}\right)
\le CR^{-2},
\qquad
\mathbb E_{\mathrm{crit}}|A\cap V_R|
\ge\frac{4\log R-\log C}{6\tau_R}.
}
\tag{13}
\]
The full finite-\(s\) estimate and its proof are in [the source derivation](../msg/charge-stopping-core.md#cooling-on-the-stopping-record). This strengthens contact from the complete skeleton to the exposed charge-stopping core. No comparison of this lower scale with \(R\) is claimed.

## Entropy and deletion cost

The ordinary vacuum fiber also gives a finite-volume entropy refinement. Put
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\delta_0=-\partial_u\log D_u|_{u=0}\ge0,\qquad
\mathcal K(\tau)=D_{\rm KL}(\zeta_0\Vert\zeta_\tau).
\]
The entropy chain rule and (11) give
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathcal M_W(0,F)
\right]_+.
}
\tag{14}
\]
Indeed, the full charged reverse entropy is the stopping-record entropy plus the average vacuum reverse entropy on \(G\setminus F\). The difference between full and remaining vacuum entropies is
\[
\tau\mathcal M_W(0,F)-\int_0^\tau\mathcal M_W(u,F)\,du
\le\tau\mathcal M_W(0,F).
\]
No nonnegative sign is asserted for that entropy difference itself.

Because \(F\) contains only edges meeting \(A\subseteq K_{\rm sk}\),
\[
\boxed{
0\le\mathcal M_W(u,F)
\le M_G(u)-M_{G\setminus A}(u)
\le M_G(u)-M_{G\setminus K_{\rm sk}}(u).
}
\tag{15}
\]
The explicit cost is therefore no larger than the [previous full-skeleton cost](critical-response-localization.md#entropy-chain-rule). Unlike the terminal-core factorization, no separation constraint changes the sign in (11). Equations (14)–(15) are finite-volume statements; no unbounded critical relative-entropy limit is claimed.

## Verification and remaining problem

The [complete source proof](../msg/charge-stopping-core.md) records the cylinder fiber, exact conditional seed kernel, restoration comparison, limiting order, cooling identities, and source-scale reduction. The [actual-file review](../msg/charge-stopping-core-review.md) passed both manuscripts in full, including the constants, limiting scope, tangent parameter, entropy signs, and unchanged source normalization. It records the reviewer's contributions during development and separately audits the added contact and entropy arguments. The exact support kernel remains explicitly finite-volume; the conditional point and radius bounds hold in the actual critical law.

The theorem controls vacuum excursions conditionally on an adaptive charged core and locates thermal contact in that core. Its size remains uncontrolled. The exploration can absorb large essential odd cycles and neutral cycles encountered before charge cancellation. It does not establish source-scale tightness, an improved unconditional escape exponent, or a nonzero continuum fourth deficit. The four original profiles and their normalization remain unchanged. No numerical experiment, navigation edit, or commit was used.

The subsequent [separator estimate](../msg/core-separator-bound.md) replaces the exposed-vertex union bound by a deterministic enclosing boundary, chosen after the complete record is fixed. Its point envelope and excursion tail use a scale-dependent sum of squared covering radii; in particular the latter has coefficient \(C\min\{|A|,(1+\operatorname{diam}_\infty A)^2\}\). The corresponding weighted exterior occupation and fractional-moment bounds hold in the actual critical conditional law. This improves the bound from volume to area order for dense cores, without controlling the core's own diameter or giving a capacity identification.

The later [critical stopping-cost theorem](stopping-core-cost.md) also passes the record entropy identity and bounded window costs to the actual critical law at each fixed source scale, finite cooling window, and finite parameter. It bounds deletion by an optimized enclosing-separator functional and retains genuine relative entropy between the limiting stopping-record laws. This strengthens the finite-volume entropy conclusion above without constructing a global exterior-flow law. Its separate finite articulation identity identifies neutral information that cancels from the compensated entropy even when the exploration enters the neutral piece.
