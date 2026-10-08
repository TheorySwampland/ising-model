# A charge-stopping core with a vacuum remainder

Research date: 2026-10-08. A deterministic charge-directed exploration produces an adaptive connected core spanning the four original marks. Conditional on its complete edge record, the unrevealed residue flow is exactly a vacuum flow on an edge-deleted graph retaining every vertex. This gives conditional pointwise occupation and radius bounds without an inverse fourth-deficit factor. The stopping core is not the terminal block core, a minimal path system, or a core whose own radius is controlled here.

## Finite law and fixed query order

First use a finite free ferromagnetic graph \(G=(V,E)\), with \(J_e\ge0\), \(t_e=\tanh J_e\), and
\[
h(0)=0,\qquad h(1)=h(3)=1,\qquad h(2)=2.
\]
The four nonnegative source weights \(w_i\) have disjoint supports and remain fixed and independently summed. For an ordered tuple \(\mathbf x=(x_1,x_2,x_3,x_4)\) of distinct positively weighted source vertices, put \(p=\sum_i\mathbf1_{x_i}\). Write
\[
\Psi_p(G)=\sum_{\operatorname{div}r=-p\ (4)}\prod_et_e^{h(r_e)},
\qquad
\mathcal A_G=\sum_{\mathbf x}\left(\prod_iw_i(x_i)\right)\Psi_p(G).
\tag{CS1}
\]
Assume \(\mathcal A_G>0\). The joint endpoint-and-residue law assigns weight \(\prod_iw_i(x_i)\prod_et_e^{h(r_e)}/\mathcal A_G\). Its nonzero-residue source component is \(K_{\rm sk}\); its filled total-current source component is \(K\), under the [proved exact flow coupling](../work/four-charge-flow.md). The normalizer is
\[
\mathcal A_G=\tfrac12D_G\Psi_0(G),
\qquad D_G=-\kappa_G(M_1,M_2,M_3,M_4).
\]

Fix edge orientations, a deterministic order on vertices, and an order on the incident edges at each vertex. For cubic boxes these orders are restrictions of fixed ambient lattice orders to the vertices and edges actually present. A vertex order by increasing distance from the origin, with lexicographic tie breaking, suffices. Once the outer box contains the one-step neighborhood of a source component, all queries relevant to that component use the same ambient ordering.

## Charge-directed stopping exploration

Start with no revealed edges, \(F_0=\varnothing\), and imbalance \(q_0=p\) modulo four. After revealing the residues \(\eta=r|_F\), define
\[
q=p+\operatorname{div}\eta\pmod4,
\tag{CS2}
\]
where \(\eta\) is extended by zero on unrevealed edges.

If \(q\ne0\), choose the first vertex \(v\) with \(q_v\ne0\), reveal the first unrevealed edge incident to \(v\), and update (CS2). Stop as soon as \(q=0\). An unbalanced vertex always has an unrevealed incident edge: otherwise all its incident residues would already be known, contradicting the charge constraint of the original valid flow.

The procedure terminates on a finite graph. More specifically, every active revealed component touches an original source. Indeed, a queried vertex with no previously revealed active incident edge can have nonzero imbalance only if it is a source. Every newly revealed active edge therefore joins a source-bearing revealed component to another vertex or component. Revealing a zero edge changes no imbalance or active component.

At termination, the revealed record satisfies
\[
\operatorname{div}\eta=-p\pmod4.
\tag{CS3}
\]
Each revealed active component consequently contains a number of sources divisible by four. Every such component touches a source, so there is exactly one, and it contains all four sources. Let \(A\) be its vertex set. Thus
\[
\boxed{A\text{ is connected and contains all four marks},
\qquad A\subseteq K_{\rm sk}\subseteq K.}
\tag{CS4}
\]

Every queried edge was queried from a vertex which belongs to \(A\) at termination. Put \(U=V(F)\), the endpoints of all queried edges, including edges revealed to have residue zero. In the cubic lattice,
\[
\boxed{
F\subseteq\{e:e\cap A\ne\varnothing\},\qquad
U\subseteq\mathcal N_1(A),\qquad
|F|\le6|A|,\qquad |U|\le7|A|.
}
\tag{CS5}
\]
In particular \(F\subseteq E(U)\). The exposed active graph can contain cycles and need not be minimal.

## Exact cylinder fiber

A complete stopping record \(\alpha\) consists of the original ordered source tuple and the ordered query history with its residues; equivalently it consists of the tuple and an admissible pair \((F,\eta)\), since the deterministic rule reconstructs the query order. Every full residue assignment agreeing with this record on \(F\) produces exactly the same query history and stops at the same point. No unrevealed edge is consulted to verify that the record has occurred.

Let
\[
H=G\setminus F
\]
mean edge deletion, retaining all vertices. By (CS3), the remaining residues satisfy zero divergence on \(H\). Conversely, every vacuum residue configuration on \(H\), combined with the fixed \(\eta\), is a charged configuration producing \(\alpha\). Thus the fiber is exactly the whole vacuum configuration space on \(H\), and
\[
\boxed{
\mathbb P_G(\alpha)
=\frac{\left(\prod_iw_i(x_i)\right)
\left(\prod_{e\in F}t_e^{h(\eta_e)}\right)\Psi_0(H)}
{\mathcal A_G}.
}
\tag{CS6}
\]
Conditional on a positive-probability record,
\[
\boxed{r|_{E\setminus F}\mid\alpha
\text{ has exactly the vacuum residue law on }H.}
\tag{CS7}
\]
There is no source-connection condition or fourth-deficit ratio in (CS7). Conditioning only on the resulting set \(A\), rather than on the complete stopping record, does not assert the same fixed-domain law.

## Conditional skeleton and filled-component bound

Let \(C_a^{0,\rm res}(H)\) be the vacuum residue component of \(a\) in the remaining graph. Conditional on \(\alpha\), the source skeleton is obtained by adding these vacuum components to the connected exposed active graph:
\[
K_{\rm sk}=\bigcup_{a\in A}C_a^{0,\rm res}(H)
\quad\text{as vertex sets}.
\]
The vacuum residue support is contained in a double-vacuum-current support. Switching for the latter gives
\[
\boxed{
\mathbb P_G(z\in K_{\rm sk}\mid\alpha)
\le\sum_{a\in A}G_H(a,z)^2.
}
\tag{CS8}
\]
This also covers \(z\in A\), because \(G_H(z,z)=1\).

For the filled component, conditional on the residue record, the unqueried vacuum residue flow together with its independent \(t_e^2\) decorations has exactly the support law of two vacuum currents on \(H\). Every queried edge has both endpoints in \(U\). Queried active edges are certainly occupied; queried zero-residue edges have their usual independent Bernoulli \(t_e^2\) decorations. Regardless of which of those decorations occur,
\[
K\subseteq U\cup\bigcup_{a\in U}C_a^{00}(H).
\]
Consequently,
\[
\boxed{
\mathbb P_G(z\in K\mid\alpha)
\le\sum_{a\in U}G_H(a,z)^2.
}
\tag{CS9}
\]
There is also an exact finite conditional support kernel. Every queried edge with an endpoint \(u\in U\setminus A\) has residue zero and its other endpoint in \(A\). Define
\[
\pi_u=1-\prod_{\substack{e\in F\\e=\{a,u\},\,a\in A}}(1-t_e^2).
\]
Independently of the double-vacuum-current support on \(H\), sample independent \(I_u\sim\operatorname{Bernoulli}(\pi_u)\), \(u\in U\setminus A\). Then
\[
\boxed{
K\mid\alpha\ \overset{\rm law}{=}\quad
\bigcup_{a\in A\cup\{u\in U\setminus A:I_u=1\}} C_a^{00}(H).
}
\tag{CS9a}
\]
Indeed, the nonzero queried edges already connect all of \(A\). The independent decorations on queried zero-residue edges add exactly the indicated seed vertices; distinct outside vertices use disjoint sets of queried edges, so the indicators are independent. The unrevealed support is an independent vacuum support on \(H\). Every full-support path from the exposed graph enters one of these seeded components, and each seeded component joins that graph. This proves both inclusions in (CS9a). In particular, switching gives the sharper point bound
\[
\mathbb P_G(z\in K\mid\alpha)
\le\sum_{a\in A}G_H(a,z)^2
+\sum_{u\in U\setminus A}\pi_uG_H(u,z)^2.
\tag{CS9b}
\]
No monotonicity of an arbitrary current event is needed. In a critical cubic free box, GKS and the full critical infrared bound give
\[
G_H(a,z)\le G_G(a,z)\le G_c(a,z)
\le\frac{K_*}{1+\|a-z\|_\infty},
\]
after increasing the fixed constant \(K_*\) to include the diagonal. Therefore (CS8)–(CS9) have the explicit upper envelopes
\[
K_*^2\sum_{a\in A}\frac1{(1+\|a-z\|_\infty)^2},
\qquad
K_*^2\sum_{a\in U}\frac1{(1+\|a-z\|_\infty)^2},
\tag{CS10}
\]
respectively, each optionally truncated at one.

## Restoration at a fixed root set

The following limited restoration statement permits a radius estimate despite the deleted edges of \(H\). Let \(U,T\subseteq V\) be disjoint, and let \(F\subseteq E(U)\). For two vacuum currents,
\[
\boxed{
\mathbf P^{00}_{G\setminus F}(U\leftrightarrow T)
\le\mathbf P^{00}_G(U\leftrightarrow T).
}
\tag{CS11}
\]
Here \(U\leftrightarrow T\) means that some union-current component meets both sets. The statement concerns restoration of edges with both endpoints in the fixed root set \(U\), not arbitrary changes of current couplings.

This is a special case of the arbitrary-graph coupling comparison in Duminil-Copin–Lis–Qian, [*Conformal invariance of double random currents II: tightness*, §3.2, Lemma 3.2](https://www.ihes.fr/~duminil/publi/2021XORII.pdf#page=15). Only that graph-theoretic lemma is used; no planar crossing theorem is imported. The specialized proof follows.

To prove it, reveal the complete vacuum-current components meeting \(T\), including isolated marked vertices, all their internal current records, and their zero crossing currents. On avoidance of \(U\), their union \(C\) is disjoint from \(U\). Every edge of \(F\) therefore lies wholly in \(G\setminus C\). The probability of one such complete record has the form
\[
b(\text{record})\left(\frac{Z_{G\setminus C}}{Z_G}\right)^2.
\]
Its internal activity \(b\) is unchanged when the couplings on \(F\) are restored. For each restored edge \(e\),
\[
\partial_{J_e}\log\frac{Z_{G\setminus C}}{Z_G}
=G_{G\setminus C}(e)-G_G(e)\le0
\]
by GKS. Each avoidance-record mass therefore decreases during restoration. The same collection of records indexes the avoidance event before and after restoration. Summing proves that its probability decreases, which is (CS11). Zero initial couplings cause no difficulty, by continuity of these finite partition expressions.

## Conditional radius

Use a critical cubic free box \(G\) and a fixed stopping record \(\alpha\), with sets \(A,U,F\) as above. Define
\[
\mathcal D=\max_{z\in K}\operatorname{dist}_\infty(z,A).
\]
For an integer \(L\ge2\), put \(T_L=\{z\in G:\operatorname{dist}_\infty(z,A)\ge L\}\). It is disjoint from \(U\subseteq\mathcal N_1(A)\). On \(\mathcal D\ge L\), a vacuum component in the remaining graph must connect \(U\) to \(T_L\). Apply (CS11) and then take a union over \(a\in U\). Every point of \(T_L\) has distance at least \(L-1\) from every such \(a\).

When the outer free box contains the full screening cubes of radius \(L-1\) about \(U\), the credited diagonal double-current screen gives
\[
\mathbf P_G^{00}
\bigl(C_a\not\subseteq B_\infty^\circ(a,L-1)\bigr)
\le\frac{12K_*}{1+2(L-1)}\le\frac{12K_*}{L}.
\]
This is the full-box screen used in [neutral-branch-domination.md](neutral-branch-domination.md#vacuum-comparison-and-cubic-estimate), imported there from the peer's finite free-graph screen. It is applied after restoration to \(G\), not directly to the graph \(H\) with deleted edges. Thus
\[
\boxed{
\mathbb P_G(\mathcal D\ge L\mid\alpha)
\le\min\left\{1,\frac{12K_*|U|}{L}\right\}
\le\min\left\{1,\frac{84K_*|A|}{L}\right\}.
}
\tag{CS12}
\]
The finite-box containment condition is automatic for each fixed record and fixed \(L\) once the outer box is sufficiently large.

## Critical record passage

Fix the original source scale \(R\), the four profiles, and their common normalization before exhausting free boxes. The established critical joint law of the finite filled component, its endpoints, and its internal flow supplies the stopping record: all active queried vertices lie in that component, and crossing edges have residue zero. With the fixed ambient query order, the procedure depends only on this internal record and the known zero crossing edges. It terminates because the component is finite. Its query set lies within the one-step neighborhood of the component. Once the outer box contains that neighborhood, the finite and ambient query procedures agree exactly.

Total-variation convergence of the internal record and its tight finite component therefore give convergence of the stopping record jointly with the original component. All these record spaces are countable. For any fixed record \(\alpha\) with positive limiting probability, conditional probabilities of bounded internal-record events converge by taking the ratios of their joint probabilities with \(\alpha\). The finite-edge-deleted covariances \(G_{G\setminus F}(a,z)\) also converge, either by free exhaustion or by the bounded local spin tilt deleting the fixed set \(F\), and remain bounded by \(G_c(a,z)\).

Consequently, the conditional point bounds (CS8), (CS9), and (CS9b), together with the envelopes (CS10), hold conditionally on almost every actual critical stopping record. For each fixed \(L\), eventually all the required screening cubes are present, so (CS12) passes as well. The exact kernel (CS9a) is stated in finite volume; no global infinite exterior residue or current law is assumed.

Since \(A\subseteq K\), \(\mathcal D=d_{\rm H}^{(\infty)}(K,A)\). The actual critical conditional bound is therefore
\[
\boxed{
\mathbb P_{R,\mathrm{crit}}
\left(d_{\rm H}^{(\infty)}(K,A)\ge L\mid\alpha\right)
\le\min\left\{1,\frac{84K_*|A|}{L}\right\},
\qquad L\in\mathbb N,\ L\ge2.
}
\tag{CS13}
\]
Integrating this tail gives, for every fixed \(0<p<1\),
\[
\boxed{
\mathbb E_{R,\mathrm{crit}}
\left[d_{\rm H}^{(\infty)}(K,A)^p\mid\alpha\right]
\le C_p|A|^p.
}
\tag{CS14}
\]
The constants depend on the model and \(p\), not on \(R\), the record, or the fourth-deficit amplitude. This controls the vacuum extension around the stopping core; it does not control \(|A|\) or the radius of \(A\).

For example, take \(C_p=(84K_*)^p/(1-p)\), increasing \(K_*\) so that \(K_*\ge1\). The integer tail gives
\(\mathbb P(\mathcal D>s\mid\alpha)\le\min\{1,84K_*|A|/s\}\) for every \(s>0\). Integrating below and above \(84K_*|A|\) proves the stated constant.

## Cooling on the stopping record

The exact cylinder fiber also restores the vacuum comparison that fails for the terminal block core. In a finite edge window \(W\), use tangent cooling
\[
t_e(u)=t_e(0)e^{-u}\quad(e\in W),
\qquad
T_{F,W}=\sum_{e\in F\cap W}h(\eta_e),
\qquad
\Phi_H(u)=\frac{\Psi_{0,u}(H)}{\Psi_{0,0}(H)}.
\]
The query rule is unchanged along this path. Let \(\zeta_u\) be the law of the complete stopping record and let \(D_u\) be the original mixed fourth deficit. Reweighting (CS6) gives the exact identity
\[
\boxed{
\frac{D_\tau}{D_0}
=\mathbb E_{\zeta_0}\left[
e^{-\tau T_{F,W}}\frac{\Phi_{G\setminus F}(\tau)}{\Phi_G(\tau)}
\right].
}
\tag{CS15}
\]
This uses edge deletion, retaining core vertices and all unrevealed edges between them.

For a deterministic graph \(H\), write
\[
M_H(u)=\mathbb E_{\nu^0_{H,u}}\sum_{e\in W\cap E(H)}h(r_e).
\]
For any retained edge,
\[
\mathbb E_{\nu^0_{H,u}}h(r_e)
=\frac{2t_e(u)}{1-t_e(u)^2}
\bigl[G_{H,u}(e)-t_e(u)\bigr].
\tag{CS16}
\]
This is the same differentiated Ising-parity identity as in [critical-response-localization.md](../work/critical-response-localization.md#exact-skeleton-contact-transform). Ordinary GKS under edge deletion gives
\[
\mathcal M_W(u,F):=M_G(u)-M_{G\setminus F}(u)\ge0,
\qquad
\partial_u\log\frac{\Phi_{G\setminus F}(u)}{\Phi_G(u)}
=\mathcal M_W(u,F).
\tag{CS17}
\]
The quotient in (CS15) begins at one and is at least one. Since \(T_{F,W}\le6|A\cap V(W)|\) on the cubic lattice, where \(V(W)\) is the set of window-edge endpoints,
\[
\boxed{
\mathbb E_{\zeta_0}e^{-6\tau|A\cap V(W)|}
\le\mathbb E_{\zeta_0}e^{-\tau T_{F,W}}
\le\frac{D_\tau}{D_0}.
}
\tag{CS18}
\]
The counting inequality uses only queried edges with nonzero residue: both their endpoints belong to \(A\), each degree \(h\) is at most two, and there are at most \(3|A\cap V(W)|\) such window edges. Queried zero-residue edges contribute zero.

Use the original source-excluding shell \(W_R\) and subcritical mass \(\mathfrak m(s)\) from the thermal-shell theorem. Its softening \(\beta_c\mapsto\beta_c-s\) is tangent cooling by
\[
\tau(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},
\qquad 0<s\le\beta_c/2.
\]
At each fixed \(R,s\), the bounded stopping-record observables in (CS18) pass through the critical internal-record limit, and the deficits pass by local spin moments. The established shell estimate therefore gives
\[
\boxed{
\mathbb E_{\mathrm{crit}}
e^{-6\tau(s)|A\cap V_R|}
\le\frac{D_R(s)}{D_R(0)}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\}.
}
\tag{CS19}
\]
Here \(V_R=V(W_R)\) is the unchanged compact source-excluding vertex window.

For the already proved staircase \(s_R\downarrow0\), put \(\tau_R=\tau(s_R)\). Its ratio is at most \(CR^{-4}\). Exponential Markov inequality and Jensen imply
\[
\boxed{
\mathbb P_{\mathrm{crit}}
\left(|A\cap V_R|\le\frac{\log R}{3\tau_R}\right)
\le CR^{-2},
\qquad
\mathbb E_{\mathrm{crit}}|A\cap V_R|
\ge\frac{4\log R-\log C}{6\tau_R}.
}
\tag{CS20}
\]
Thus the thermal contact is carried already by the exposed charge-stopping core. Its scale is not asserted to exceed \(R\); the original thermal parameter and profiles are unchanged.

## Entropy on the stopping record

The same ordinary vacuum remainder gives a finite-graph entropy identity. Let
\[
B_p(\tau)=D_{\rm KL}(\rho_0\Vert\rho_\tau),\qquad
B_0^H(\tau)=D_{\rm KL}(\nu^0_{H,0}\Vert\nu^0_{H,\tau}),\qquad
\mathcal K(\tau)=D_{\rm KL}(\zeta_0\Vert\zeta_\tau).
\]
The full charged law \(\rho_u\) includes the original endpoint tuple. With
\[
L(\tau)=\log(D_0/D_\tau),
\qquad
\delta_0=-\left.\partial_u\log D_u\right|_{u=0}\ge0,
\]
the exponential-family identity and the conditional entropy chain rule give
\[
B_p(\tau)=\mathcal K(\tau)
+\mathbb E_{\zeta_0}B_0^{G\setminus F}(\tau),
\qquad
L(\tau)=\tau\delta_0+B_0^G(\tau)-B_p(\tau).
\tag{CS21}
\]
For each record,
\[
B_0^G(\tau)-B_0^{G\setminus F}(\tau)
=\tau\mathcal M_W(0,F)-\int_0^\tau\mathcal M_W(u,F)\,du
\le\tau\mathcal M_W(0,F).
\]
Consequently,
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathcal M_W(0,F)
\right]_+.
}
\tag{CS22}
\]
No sign is asserted for the entropy difference itself. The useful sign is exactly the nonnegative mean deletion in (CS17).

Every queried edge meets \(A\), so \(G\setminus F\) contains the induced complement \(G\setminus A\). Since \(A\subseteq K_{\rm sk}\), another GKS comparison gives
\[
0\le\mathcal M_W(u,F)
\le M_G(u)-M_{G\setminus A}(u)
\le M_G(u)-M_{G\setminus K_{\rm sk}}(u).
\tag{CS23}
\]
Thus the explicit mean-deletion cost is no larger than the previously established full-skeleton deletion cost. This comparison is pointwise for each original flow sample. Equations (CS21)–(CS23) are finite-volume identities; no unbounded critical relative-entropy passage is claimed.

## Source-scale reduction

Choose \(C_0\) containing the physical source supports. Since \(A\) is connected and contains a mark in \(\Lambda_{C_0R}\),
\[
\operatorname{rad} A\le C_0R+|A|.
\]
For \(u\ge1\) and \(v\ge2\), condition (CS13) on the record and split according to \(|A|\le uR\). It follows that
\[
\boxed{
\mathbb P_{\mathrm{crit}}
\bigl(\operatorname{rad}K>[C_0+(1+v)u]R\bigr)
\le\mathbb P_{\mathrm{crit}}(|A|>uR)+\frac{C}{v}.
}
\tag{CS24}
\]
Hence tightness of \(|A|/R\) would suffice for source-scale tightness of the full collision component. No such upper cardinality estimate is proved here. For \(0<p<1\), the conditional moment bound also gives
\[
\mathbb E_{\mathrm{crit}}(\operatorname{rad}K)^p
\le C_p\left[R^p+\mathbb E_{\mathrm{crit}}|A|^p\right],
\tag{CS25}
\]
with the usual extended-valued interpretation. The remaining burden is now the size of the explicitly defined charge-stopping core, which may contain essential or already explored neutral odd cycles.

## Scope and verification

The exact cylinder property is essential. The failed comparison obtained by conditioning only on an occupied root or a terminal block core is not used. The charge-directed stopping core is chosen by a different rule whose unrevealed fiber is provably the entire vacuum configuration space. It can absorb large source-bearing odd cycles, and no source-scale tightness or non-Gaussian amplitude is established here.

The stopping exploration and exact vacuum remainder were independently derived by the source-geometry and hub branches before this manuscript was written. The hub branch supplied the root-set restoration argument and exact conditional seed kernel, which the author separately reconstructed; the matching primary-paper lemma was then checked directly. The cooling, contact, entropy, and source-scale reduction were added after the geometry draft. The [actual-file review](charge-stopping-core-review.md) passed this complete source proof and the canonical manuscript. It records the reviewer's development contributions and the separate checks of the added arguments. The sole scope clarification explicitly keeps the exact support kernel finite-volume while passing only the conditional point and radius bounds to the actual critical law. No correction remains outstanding. The finite flow coupling, critical internal-record passage, GKS comparison, thermal-shell estimate, and credited diagonal screen are previously audited inputs. No numerical scan, navigation edit, or commit is used.
