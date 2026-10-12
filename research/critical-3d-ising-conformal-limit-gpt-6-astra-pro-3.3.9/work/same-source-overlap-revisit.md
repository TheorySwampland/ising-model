# Same-source overlap under exact two-port replacement

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Author:** /root/repeated_sector_bounds.  
**Status at freeze:** complete author candidate; designated nonauthor review pending.  
**Designated reviewer:** /root/overlap_subdivision_review.

## Result and unresolved question

The original same-source reverse comparison in CO1 remains unresolved here. No universal constant and no actual same-source counterexample are claimed.

The new results concern its exact finite law. Replacing an edge by an arbitrary finite two-port ferromagnetic network, with no source on the new internal vertices, preserves the entire spin marginal on the retained vertices. More specifically, it preserves the projection of the original sourced-plus-vacuum complete component, with its original ordered pair prior. The increase of the intersection probability of two independent such components has an exact formula in terms of a closed-port overlap probability inside each network.

This pays three further statements:

1. A uniform positive lower bound on the effective edge transmissions gives a uniform comparison between overlap before and after every such network replacement. It is independent of the internal network sizes, numbers of cycles, and original source support size. For paths the constant is substantially sharper and completely explicit.
2. If a family of two-port networks were to have its closed-port overlap divided by its transmission tend to infinity, a concrete weakly coupled complete-graph construction would turn it into a true same-source counterfamily to CO1. The construction retains all pair sectors and has a diffuse normalized source. No network satisfying that premise is supplied. Path networks cannot satisfy it.
3. At a single articulation vertex the raw extra-vacuum remainder has an exact additive identity, with explicitly updated sources. An arbitrary zero-source network attached through only one vertex leaves overlap, variance and fourth defect unchanged. A simple edge disproves a natural rooted strengthening that would otherwise give immediate constant-preserving gluing.

These are finite statements about the actual four-current experiment. They are not statements about magnetic-response single-current contact. They do not pay any original three-dimensional positive amplitude or conformal-limit requirement.

## 1. Original law, normalizations and adopted frontier

Let \(H\) be a finite simple graph, with zero field, free boundary and finite ferromagnetic pair couplings \(J_e\ge0\). The source \(w\ge0\) is nonzero. Set
\[
M_w=\sum_xw_x\sigma_x,\qquad
V=E_HM_w^2,\qquad F_x=E_H(\sigma_xM_w),
\]
\[
D=-\tfrac12\kappa_{4,H}(M_w),\qquad
\delta=D/V^2,\qquad
\mathscr H=V^2 I,\qquad \mathscr R=\mathscr H-D.
\tag{SOR1}
\]
Thus the normalized fourth defect \(3-EM_w^4/V^2\) is \(2\delta\). Constants in a comparison with that full defect differ by a factor two from constants used here.
For an auxiliary zero source, put \(V=D=\mathscr H=\mathscr R=0\) at the raw level and do not normalize a component law.

The experiment \(Q_{H,w}\) first takes the ordered physical marks \(a,b\) with law
\[
\pi_w(a,b)=\frac{w_aw_bG_H(a,b)}{V},
\]
then independent currents \((n_1,n_3)\) with boundaries
\[
(\partial n_1,\partial n_3)=(\{a\}\triangle\{b\},\varnothing).
\]
Its set \(K\) is the complete positive-support component of \(a\) in \(n_1+n_3\). Two independent copies use four independent currents and the same \(w\):
\[
I=Q_{H,w}\otimes Q_{H,w}(K\cap K'\ne\varnothing).
\tag{SOR2}
\]
The diagonal mark \(a=b\) stays a physical root. Positive even edge counts are retained. No backbone or odd-support component is substituted.

The completely read and previously reviewed CO, DG, VR and CY manuscripts supply the following frontier. DG gives
\[
Q_{H,w}(z\in K)=F_z^2/V.
\]
CO and VR give \(\delta\le I\), and, for ordered disjoint nonempty vertex sets \(A,B\), the exact finite measures
\[
\mu_w(A,B)=
\frac{c_w(A)c_w(B)Z_{H\setminus(A\cup B)}^2}{V^2Z_H^2},
\qquad
r(A,B)=
\frac{Z_{H\setminus A}Z_{H\setminus B}}
 {Z_HZ_{H\setminus(A\cup B)}}\in(0,1].
\]
Here \(Z\) is the vacuum current partition function, equivalently spin partition divided by \(2^{|V|}\), and \(c_w(A)\) is the old connected sourced-plus-vacuum activity with its ordered marks. In particular
\[
\sum_{A\cap B=\varnothing}\mu_w(A,B)=1-\delta,\qquad
Q(K=A)Q(K'=B)=\mu_w(A,B)r(A,B)^2,
\]
\[
I-\delta=\sum_{A\cap B=\varnothing}
 \mu_w(A,B)(1-r(A,B)^2).
\tag{SOR3}
\]
The sums only involve nonempty \(A,B\). They are finite. The measure \(\mu\) is not normalized unless divided by its actual mass; no such division will be needed.

Already paid uniform classes are all finite forests, where \(I\le2\delta\), and graphs whose positive-coupling connected components have at most one cycle, where CY gives \(I\le9\delta\). CY also gives the fixed-core bound \(I\le2\gamma_\Gamma^{-1}\delta\), with a potentially degenerating core parameter. Those results are not new here. The present replacements allow arbitrary internal cycles and are not based on a tree parity assertion inside a cyclic network.

## 2. Exact two-port replacement: spin marginal and complete components

### 2.1 Networks and their effective edges

Start with a finite simple coarse graph \(H=(V,E)\). For each selected edge \(e=\{u,v\}\), take a finite simple two-port graph \(B_e\) with distinct terminals \(u,v\), finite nonnegative couplings, and no internal vertices in \(V\). Different networks have disjoint internal vertices and share only the prescribed terminals. There are no additional edges between their interiors. Unselected edges are regarded as one-edge networks.

Every new internal vertex has source zero; the original source \(w\) is retained on \(V\). Write \(\widetilde H\) for the replaced graph. Require its effective transmission to equal the original edge transmission:
\[
q_e:=G_{B_e}(u,v)=\tanh J_e.
\tag{SOR4}
\]
If the ports are not positive-connected, \(q_e=0\); that case is handled separately below. Otherwise \(0<q_e<1\), since all spin configurations have positive finite weight.

Integrating the internal spins of \(B_e\) gives a terminal weight proportional to \(1+q_e\sigma_u\sigma_v\). Spin-flip symmetry gives only two terminal weights, and their difference divided by their sum is exactly the free correlation \(G_{B_e}(u,v)\). Consequently
\[
\operatorname{Law}_{\widetilde H}(\sigma|_V)
=\operatorname{Law}_H(\sigma),\qquad
V_{\widetilde H}(w)=V_H(w),\quad
D_{\widetilde H}(w)=D_H(w),\quad
\delta_{\widetilde H}(w)=\delta_H(w).
\tag{SOR5}
\]
The ordered pair prior is therefore unchanged, including every diagonal sector. This is exact finite integration, not a variance-matching approximation.

### 2.2 Current restriction and projection

For a current on \(\widetilde H\) with all sources in \(V\), the restriction to \(B_e\) has either no source or the two terminals as sources. Indeed its internal vertices have even degree, so the two terminal parities agree. Call that common parity \(\eta_e\). The parities satisfy the original boundary condition on the coarse graph.

For each network,
\[
\sum_{\partial n|_{B_e}=\varnothing}W_{B_e}(n)=Z_{B_e},
\qquad
\sum_{\partial n|_{B_e}=\{u,v\}}W_{B_e}(n)=q_eZ_{B_e}.
\tag{SOR6}
\]
Compared with an effective edge, both weights contain the same factor \(Z_{B_e}/\cosh J_e\). Thus the distribution of the coarse parity vector is exactly that of a current on \(H\), for every fixed source set in \(V\). Conditional on this vector, the different network restrictions are independent, each with its indicated original current law. The same assertion applies separately to every independent current.

Now consider one original sourced-plus-vacuum pair. Define a coarse union edge to be open exactly when its two terminals are connected in the union of the two network currents.

If either network current has odd terminal parity, that current itself connects the two terminals: a finite current with exactly those two sources must have them in the same component. If both parities are even, the two restrictions are independent vacuum currents on \(B_e\). The finite switching identity gives a terminal connection probability \(G_{B_e}(u,v)^2=q_e^2\). On a single effective edge with both parities even, the union is positive with exactly the same probability \(q_e^2\), since its two zero-count probabilities multiply to \(\operatorname{sech}^2J_e=1-q_e^2\).

Conditional independence across networks therefore makes the joint coarse parity and coarse union-edge law the original one on \(H\). Reachability between retained vertices in the expanded union is equivalent to reachability in this coarse union. Hence
\[
\boxed{\quad K_{\widetilde H}\cap V
\ \stackrel{\mathrm{law}}{=}\ K_H
\quad\hbox{under their exact original }Q\hbox{ laws}.\quad}
\tag{SOR7}
\]
One can, if desired, reconstruct coarse integer counts conditional on their parities and union indicators using the corresponding one-edge conditional law; their marginal is then the independent sourced/vacuum pair. SOR7 itself needs only the joint parity and union indicators. It makes no unsupported claim that an individual current's full positive support survives arbitrary network reduction.

If \(q_e=0\), the ports lie in distinct positive-coupling components. The odd sector has zero weight and neither a single nor a double current connects them. Such a network creates no intersection between components arriving through opposite ports. It has effective edge closed and contribution zero in every formula below.

## 3. The exact additional-overlap probability

Fix one positive-connected network \(B\) with terminals \(u,v\) and \(q=G_B(u,v)\). Let \(C_u,C'_v\) be complete components of \(u,v\), respectively, in two independent double-vacuum currents on \(B\). Put
\[
I_B^{\mathrm{vac}}(u,v)=P(C_u\cap C'_v\ne\varnothing),
\]
\[
\alpha_B=
P(C_u\cap C'_v\ne\varnothing
 \mid v\notin C_u,\ u\notin C'_v)\in[0,1].
\tag{SOR8}
\]
Both conditioning probabilities are \(1-q^2>0\). They concern separate independent experiments.

If either component reaches the opposite terminal, the two components already intersect at that terminal. Independence and the switching probability \(q^2\) give
\[
I_B^{\mathrm{vac}}(u,v)
=2q^2-q^4+(1-q^2)^2\alpha_B,
\qquad
\alpha_B=
\frac{I_B^{\mathrm{vac}}(u,v)-2q^2+q^4}{(1-q^2)^2}.
\tag{SOR9}
\]
This auxiliary quantity has two different retained terminal marks, both with vacuum currents. It is not itself the same-source comparison of CO1. Section 6 explains precisely what additional behavior would promote it into such a comparison.

For disjoint coarse vertex sets \(A,B\), let \(E(A,B)\) denote the coarse edges with one endpoint in each. Use \(\alpha_e=\alpha_{B_e}\), with \(\alpha_e=0\) on an unexpanded edge or on a zero-transmission network.

Take two independent original \(Q_{\widetilde H,w}\) components. Conditional on their two coarse projected components being \(A,B\) and disjoint, an internal intersection can occur only in a network belonging to \(E(A,B)\). Every other network has no entrance for at least one of the two marked components. For an edge of \(E(A,B)\), both coarse union edges are closed. Thus all four network-current restrictions have even terminal parity; within each component experiment its double vacuum is conditioned not to connect the two ports.

Condition first on all coarse parity vectors and union indicators. Different network interiors are then independent, and their internal-intersection probabilities on the crossing edges are exactly \(\alpha_e\). Averaging over the remaining coarse information does not change the product: the factors depend only on the identified crossing edges and their fixed network laws. It follows that
\[
\boxed{\quad
I_{\widetilde H,w}=I_{H,w}
+\sum_{A\cap B=\varnothing}Q_H(K=A)Q_H(K'=B)
\left[1-\prod_{e\in E(A,B)}(1-\alpha_e)\right].
\quad}
\tag{SOR10}
\]
An empty product is one. Components can contain many cycles; two of them can have many crossing coarse edges. All such edges occur inside the product. There is no assumption of a unique connecting edge or a unique path in the coarse graph.

In particular \(I_{\widetilde H,w}\ge I_{H,w}\), while \(V,D,\delta\) are exactly equal by SOR5. This monotonicity concerns this source-free network replacement and this projected component law only. It is not current-event monotonicity under general changes of couplings.

## 4. A comparison paid by the old partition interaction

We next bound the increment without summing an unweighted number of crossing edges.

Fix disjoint \(A,B\), and delete all direct edges \(E(A,B)\), obtaining \(H_0\). The three partition functions in the numerator and smaller denominator of \(r(A,B)\) are unchanged. The old GKS partition supermodularity gives \(\Lambda_{H_0}(A,B)=-\log r_{H_0}(A,B)\ge0\).

Restore the direct crossing edges one at a time. At zero field a restored edge has partition multiplier
\(\cosh J_e(1+q_eG_{\mathrm{previous}}(u,v))\ge\cosh J_e\).
Every previous graph is still ferromagnetic. Therefore
\[
\Lambda_H(A,B)\ge\sum_{e\in E(A,B)}\log\cosh J_e,
\qquad
\boxed{\quad r_H(A,B)^2
\le\prod_{e\in E(A,B)}(1-q_e^2).\quad}
\tag{SOR11}
\]
This uses partition comparisons, not positive association of current supports.

Set
\[
b_*=\max_{e:q_e>0}\frac{\alpha_e(1-q_e^2)}{q_e^2},
\]
with value zero if there is no positive contributing edge. The elementary product and union bounds give
\[
1-\prod_{e\in E(A,B)}(1-\alpha_e)
\le b_*\sum_{e\in E(A,B)}\frac{q_e^2}{1-q_e^2}
\le b_*\left[\prod_{e\in E(A,B)}(1-q_e^2)^{-1}-1\right]
\le b_*(r(A,B)^{-2}-1).
\]
Multiply by \(Q(K=A)Q(K'=B)=\mu(A,B)r(A,B)^2\), and use SOR3 and SOR10:
\[
\boxed{\quad
I_H\le I_{\widetilde H}
\le I_H+b_*(I_H-\delta)
=\delta+(1+b_*)(I_H-\delta).
\quad}
\tag{SOR12}
\]
No normalization of \(\mu\) and no division by \(1-\delta\) is involved; in particular the formula includes \(\delta=1\).

If all positive replaced effective transmissions satisfy \(q_e\ge q_0\), with \(0<q_0<1\), then \(\alpha_e\le1\) implies
\[
\boxed{\quad
I_{\widetilde H}\le\delta+q_0^{-2}(I_H-\delta).
\quad}
\tag{SOR13}
\]
The bound is uniform in every internal network's size, topology, finite couplings, and number of cycles, as well as in the coarse graph and source support. It is conditional on the lower bound for the effective transmissions, not for a newly invented source prior.

Consequently, if a coarse family has an independently established same-source estimate \(I_H\le C\delta_H\), then this entire family of replacements obeys
\[
I_{\widetilde H}\le[1+q_0^{-2}(C-1)]\delta_H.
\tag{SOR14}
\]
SOR14 does not supply the coarse estimate for arbitrary graphs. Nor does it state that a full positive Gaussian source may be set to zero on replaced internal vertices.

## 5. Paths: explicit probabilities and a sharper stability constant

Let one network be a path with \(L\ge1\) edges, transmissions \(t_1,\ldots,t_L\in(0,1)\). Put
\[
q=\prod_{j=1}^Lt_j,\qquad
P=q^2,\qquad p_j=t_j^2,\qquad
s=\sum_{j=1}^L(1-p_j).
\tag{SOR15}
\]
Conditional on both currents being even along the path, its double-current union-edge indicators are independent Bernoulli variables with probabilities \(p_j\). For either copy, the coarse edge is closed exactly when not all these indicators are one.

For the component entering from the left, let \(i\) be the first closed edge. For the independent component entering from the right, let \(j\) be the last closed edge. On the event that both coarse edges are closed, the two occupied vertex tails meet exactly when \(j<i\). Equality \(j=i\) leaves the endpoints of one closed edge distinct and gives no intersection.

Writing \(a_i=\prod_{k<i}p_k\), the unconditioned contribution in which the first closed edge of the left copy is \(i\) and the right copy's last closed edge precedes it equals \(P(1-p_i)(1-a_i)\). Since
\(\sum_i a_i(1-p_i)=1-P\), summation and division by \((1-P)^2\) give
\[
\boxed{\quad
\alpha_{\mathrm{path}}
=\frac{P\{s-(1-P)\}}{(1-P)^2}.
\quad}
\tag{SOR16}
\]
This formula is symmetric in the edge parameters, despite the oriented tail derivation. It is zero for \(L=1\). It agrees with the one-edge component law, so no artificial interior vertex is counted there.

The elementary inequalities
\[
1-P\le s\le-\log P
\]
yield
\[
0\le\alpha_{\mathrm{path}}\le
\alpha_\infty(q):=
\frac{q^2\{-2\log q-1+q^2\}}{(1-q^2)^2}
\le\frac{q}{1+q}<\frac12.
\tag{SOR17}
\]
For the last bound use \(-2\log q\le q^{-1}-q\), which follows by differentiating \(q^{-1}-q+2\log q\) and comparing with its zero value at \(q=1\). Subtract \(1-q^2\) and multiply by \(q^2/(1-q^2)^2\). All these inequalities hold for \(0<q<1\).

For fixed \(q\), choosing equal \(t_j=q^{1/L}\) gives
\(s=L(1-q^{2/L})\to-2\log q\). Thus \(\alpha_\infty(q)\) is the supremum over finite source-free subdivisions at that effective transmission. For a fixed finite coarse graph, simultaneous such subdivisions give the exact scalar limit
\[
I_L\longrightarrow I_H+
\sum_{A\cap B=\varnothing}Q_H(K=A)Q_H(K'=B)
\left[1-\prod_{e\in E(A,B)}(1-\alpha_\infty(q_e))\right].
\tag{SOR18}
\]
This is a limit of an explicitly finite sum of finite-graph probabilities. It does not construct an infinite-support source or interchange a critical thermodynamic limit.

For paths, the coefficient in SOR12 satisfies
\[
1+b_*
\le a_0:=\frac{-\log(q_0^2)}{1-q_0^2}
\quad\hbox{when all positive effective }q_e\ge q_0.
\]
Indeed \(1+\alpha(1-P)/P=s/(1-P)\le-\log P/(1-P)\); this last function decreases on \(0<P<1\). Hence
\[
\boxed{\quad
I_{\mathrm{sub}}\le\delta+a_0(I_H-\delta),\qquad
I_H\le C\delta\ \Longrightarrow\
I_{\mathrm{sub}}\le[1+a_0(C-1)]\delta.
\quad}
\tag{SOR19}
\]
This covers arbitrary cyclic coarse edges, not just bridges. The old VR and CY bridge subdivision identities remain credited as predecessors. Their forest/unicyclic comparison constants can be stronger on their own already covered classes; SOR19 is not presented as an improvement of those constants.

The path estimate also gives \(\alpha_{\mathrm{path}}/q\le1/(1+q)\le1\). Therefore paths cannot supply the divergent weak-transmission premise considered next, even when their couplings and lengths both vary.

## 6. A precise lift from a two-port obstruction to a true same-source one

This section gives a conditional counterexample mechanism, not a counterexample.

Suppose a sequence of finite two-port networks \(B_k\) had transmissions \(q_k>0\) and conditional overlaps \(\alpha_k\) such that \(\alpha_k/q_k\to\infty\). Necessarily \(q_k\to0\) along a subsequence, since \(\alpha_k\le1\). We now show that this would refute a universal same-source CO1 estimate.

For any \(0<q\le1/8\), let
\[
m=\left\lfloor\frac1{4q}\right\rfloor+1,\qquad
H_m=K_m,\qquad J=\operatorname{arctanh}q,\qquad
w_i=1\quad(i\in V(H_m)).
\tag{SOR20}
\]
Every coarse edge has transmission \(q\), and \(m\ge3\), \((m-1)q\le1/4\), \(m\ge1/(4q)\).

For completeness, the high-temperature source expansion gives
\(G_H(x,y)\le\sum_{\gamma:x\to y\ \mathrm{simple}}\prod_{e\in\gamma}\tanh J_e\).
Every odd subgraph with boundary \(\{x,y\}\) contains a simple \(x\)-to-\(y\) path; remove that path and bound the remaining even-subgraph sum by the full vacuum even-subgraph partition. Summing over paths can overcount but is an upper bound. On \(K_m\), summing their endpoint and length gives
\[
F_i=\sum_jG(i,j)\le\frac1{1-(m-1)q}\le\frac43,
\qquad m\le V\le\frac43m.
\]
The old \(\delta\le I\), followed by the union bound and DG's occupation identity, gives \(D\le V^2I\le\sum_iF_i^4\). Therefore
\[
\boxed{\quad
0<\delta_{H_m}\le\frac{(4/3)^4}{m}
\le\frac{1024}{81}\,q .
\quad}
\tag{SOR21}
\]
Strict positivity can also be read from the old direct-source lower bound \(D\ge\sum_iw_iF_i^3>0\). No critical exponent or asymptotic Curie–Weiss formula is used.

We also need a lower bound on actual singleton components, rather than an artificial distribution of marked vertices. The exact component activity gives
\[
Q_{H_m,w}(K=\{i\})
=\frac{Z_{H_m\setminus\{i\}}^2}{VZ_{H_m}^2}.
\]
Integrating \(\sigma_i\) shows
\[
\frac{Z_{H_m}}{Z_{H_m\setminus\{i\}}}
=E_{H_m\setminus\{i\}}
\cosh\left(J\sum_{j\ne i}\sigma_j\right)
\le\cosh((m-1)J)\le\cosh(1/3).
\]
Here \(J/q\le1/(1-q^2)\le4/3\), so \((m-1)J\le1/3\). Thus
\[
\boxed{\quad
Q_{H_m,w}(K=\{i\})
\ge\frac{3}{4m}\operatorname{sech}^2(1/3).
\quad}
\tag{SOR22}
\]

Replace every edge of \(H_m\) by a separate copy of a network \(B\) with transmission \(q\), retaining source one at every coarse vertex and source zero on every new internal vertex. Different interiors are disjoint. The expanded graph is finite and simple. SOR5 preserves its entire original source spin law, and SOR7 preserves the original projected \(Q\).

For projected components \(A=\{i\}, B=\{j\}\), \(i\ne j\), their only crossing edge is \(\{i,j\}\). SOR10 gives internal intersection probability exactly \(\alpha_B\). The two singleton events are independent under the true same-source law. Summing their ordered choices and using \((m-1)/m\ge1/2\) proves
\[
\boxed{\quad
I_{\widetilde H_m,w}\ge
\frac9{32}\operatorname{sech}^4(1/3)\,\alpha_B,
\qquad
\delta_{\widetilde H_m,w}=\delta_{H_m,w}
\le\frac{1024}{81}q .
\quad}
\tag{SOR23}
\]
Consequently
\[
\boxed{\quad
\frac{I_{\widetilde H_m,w}}{\delta_{\widetilde H_m,w}}
\ge\frac{729}{32768}\operatorname{sech}^4(1/3)
\frac{\alpha_B}{q}.
\quad}
\tag{SOR24}
\]
Every pair sector of the common source is present. The lower bound selects legitimate diagonal-pair singleton events within that complete law; it does not replace the law by them. The variance normalization is also diffuse:
\(\max_xw_x/\sqrt V\le m^{-1/2}\to0\) when \(q\to0\).

Thus a uniform same-source reverse bound necessarily imposes a uniform bound on \(\alpha_B/q_B\) for all finite two-port networks at small transmission. Conversely, finding the displayed divergent family would produce an actual same-source failure through SOR20–SOR24. The present manuscript proves neither existence nor nonexistence of such a family. The fixed-mark path amplification from CO is insufficient: SOR17 bounds its relevant \(\alpha/q\) uniformly.

The construction uses growing core degree, auxiliary source-free vertices, and varying finite couplings. Even if its missing premise were paid, it would refute a universal finite-graph comparison, not the prescribed fixed-coupling three-dimensional lattice conjecture.

## 7. A separate exact articulation identity

### 7.1 Projecting through one common vertex

Let \(H=H_1\cup H_2\) with \(V(H_1)\cap V(H_2)=\{v\}\), no edges between the two exclusive vertex sets, and arbitrary internal cycles in each \(H_i\). Split the source as \(w=w_1+w_2\), with \(w_i\) supported on \(H_i\); one may assign all original source at \(v\) to \(w_1\), so no ambiguous duplicated physical mark is needed. Write
\[
X_i=M_{w_i},\quad
F_i=E_{H_i}(\sigma_vX_i),\quad V_i=E_{H_i}X_i^2,
\quad F=F_1+F_2.
\]
The zero-field free marginal on each \(H_i\) is its original law, and the two sides are independent conditional on \(\sigma_v\). Therefore
\[
V_H=V_1+V_2+2F_1F_2,\qquad
F_H(v)=F,\qquad
\widetilde w_i=w_i+F_j\mathbf1_{\{v\}}\quad(j\ne i),
\]
\[
V_i(\widetilde w_i)=V_i+2F_iF_j+F_j^2
=V_H-(V_j-F_j^2).
\tag{SOR25}
\]

The exact projection law is
\[
\boxed{\quad
V_H Q_{H,w}(K\cap H_i=A)
=V_{H_i}(\widetilde w_i)\,
 Q_{H_i,\widetilde w_i}(K=A)\qquad(A\ne\varnothing).
\quad}
\tag{SOR26}
\]
Its missing mass is \((V_j-F_j^2)/V_H\). With zero effective source the equation is interpreted as an equality of zero raw measures, without normalization.

To verify SOR26, keep the original pair sectors. If both marks are on side \(i\), the other side carries two vacua and cannot join two different side-\(i\) components through a single articulation; the original side-\(i\) law remains. If one mark is on each side, the current restrictions have terminal boundaries \(a\triangle v\) and \(b\triangle v\), the pair correlation factors as \(G_i(a,v)G_j(v,b)\), and summing the outside mark supplies the effective source \(F_j\) at \(v\), in both orders.

If both marks are on side \(j\), their sourced-plus-vacuum component reaches \(v\) with raw source-weighted mass
\(\sum_{a,b}w_j(a)w_j(b)G_j(a,v)G_j(b,v)=F_j^2\), by the old fixed-mark one-point switching identity. The independent restriction to side \(i\) is two vacua, rooted at \(v\) when this hit occurs. This is exactly the added effective diagonal coefficient \(F_j^2\). If no hit occurs the projection is empty. Product current weights factor across the articulation after its forced boundary parities are fixed; no current FKG is used.

### 7.2 Raw overlap and fourth cumulant

Let \(E_i\) be the event that two independent marked components intersect somewhere in \(H_i\). Both \(E_1,E_2\) occur exactly when both components contain \(v\). Indeed a connected component meeting both exclusive sides passes through \(v\), and an intersection at \(v\) belongs to both sides. DG gives probability \(F^4/V_H^2\) for this common event. SOR26 and independence of the two experiments give
\[
\boxed{\quad
\mathscr H_H(w)
=\mathscr H_{H_1}(\widetilde w_1)
 +\mathscr H_{H_2}(\widetilde w_2)-F^4.
\quad}
\tag{SOR27}
\]

The matching cumulant identity is
\[
\boxed{\quad
D_H(w)=D_{H_1}(\widetilde w_1)
 +D_{H_2}(\widetilde w_2)-F^4.
\quad}
\tag{SOR28}
\]
Here is the explicit finite algebra. Write
\(A_i=-\kappa_{4,H_i}(X_i,X_i,X_i,\sigma_v)/2\).
Conditional independence and spin flip imply
\[
D_H=D_1+D_2+4F_2A_1+6F_1^2F_2^2+4F_1A_2.
\]
The \(2+2\) mixed four-spin moment is \(V_1V_2\), while its two crossing covariance products are both \(F_1^2F_2^2\). The \(3+1\) terms factor through \(v\). On a single side, the repeated-label cumulants give
\[
D_i(w_i+s\delta_v)
=D_i+4sA_i+6s^2F_i^2+4s^3F_i+s^4.
\]
Insert \(s=F_j\) and subtract \((F_1+F_2)^4\); this gives SOR28 with no distinct-label restriction.

Subtracting SOR28 from SOR27 yields
\[
\boxed{\quad
\mathscr R_H(w)=
\mathscr R_{H_1}(\widetilde w_1)
+\mathscr R_{H_2}(\widetilde w_2).
\quad}
\tag{SOR29}
\]
For \(m\) graphs meeting only at \(v\), set \(F=\sum_iF_i\) and
\(\widetilde w_i=w_i+(F-F_i)\delta_v\). The same projection and inclusion-exclusion, or finite iteration, gives
\[
\mathscr H_H=\sum_i\mathscr H_i(\widetilde w_i)-(m-1)F^4,
\quad
D_H=\sum_iD_i(\widetilde w_i)-(m-1)F^4,
\quad
\mathscr R_H=\sum_i\mathscr R_i(\widetilde w_i).
\tag{SOR30}
\]
The source assigned to the common vertex can be split differently without changing these effective source weights at that vertex.

### 7.3 What gluing does and does not pay

If the attached side has source zero, its effective source is \(F\delta_v\). Under that source both retained marks equal \(v\), so its normalized overlap is one, its variance is \(F^2\), and its raw defect and overlap are both \(F^4\). The other side's effective source is unchanged. Thus an arbitrary zero-source one-port attachment satisfies
\[
\boxed{\quad
V_{\mathrm{attached}}=V_{\mathrm{original}},\qquad
D_{\mathrm{attached}}=D_{\mathrm{original}},\qquad
I_{\mathrm{attached}}=I_{\mathrm{original}} .
\quad}
\tag{SOR31}
\]
It can greatly enlarge each realized component outside the retained graph, but any overlap occurring there already forces overlap at its unique attachment vertex. SOR26 also shows that projected component laws are unchanged separately for any source on the retained graph. The same geometric conclusion applies to the two different retained terminal marks in SOR8. Therefore arbitrary zero-source one-port decorations of a path do not change its \(q,\alpha\) or the exclusion \(\alpha/q\le1\).

For source-bearing branches, SOR29 alone does not preserve a reverse-comparison constant. If each effective branch only supplies \(I_i\le C\delta_i\), then the direct consequence is
\[
I_H\le C\delta_H+
(C-1)(m-1)\frac{F^4}{V_H^2}.
\tag{SOR32}
\]
The extra term cannot be silently discarded.

A tempting sufficient strengthening would bound \(\mathscr R_i\) by a constant times \(D_i-F_i(v)^4\). It is false even on a single edge. Let its endpoints be \(v,u\), transmission \(t\in(0,1)\), and source \(w=\alpha\delta_v+\beta\delta_u\), with \(\alpha,\beta>0\). The old forest formula, or its direct two-spin expansion, gives
\[
\mathscr R=2t^2(1-t^2)\alpha^2\beta^2,
\qquad
D-F_v^4=4t(1-t^2)\alpha\beta^3+(1-t^4)\beta^4.
\tag{SOR33}
\]
At fixed \(t,\beta\), their ratio tends to infinity with \(\alpha/\beta\). This disproves the rooted-margin shortcut, not CO1: this same edge remains covered by the previously proved forest estimate, and its actual ratio \(I/\delta\) stays bounded.

## 8. Scope, provenance and next unproved step

The current status is sharper but still conditional. Arbitrary one-port zero-source reservoirs cannot create extra overlap. Two-port zero-source networks have the exact SOR10 effect. Networks with effective transmissions bounded away from zero preserve any already established coarse reverse comparison through SOR13–SOR14. Paths have the stronger SOR17–SOR19 estimates and cannot provide the divergent \(\alpha/q\) premise. A genuinely weak-transmission network family with unbounded \(\alpha/q\), if established, would settle CO1 negatively through an explicit complete same-source law; no such family is established here.

On an arbitrary original graph, the exact unpaid quantity remains the old partition interaction \(I-\delta=\sum\mu(1-r^2)\). Neither SOR12 nor the articulation identity bounds it universally by \(\delta\). The rooted-margin failure explains one unsuccessful way to obtain such a bound from gluing. No general current-support FKG, fixed-mark reverse inequality, or infinite source-current limit has been assumed.

All new results are finite. SOR18 is only an explicit auxiliary sequence with a fixed finite coarse source law. The prescribed original three-dimensional model has fixed \(\beta_c\), intact nearest-neighbor geometry and positive full Gaussian source, including the sites that would be internal vertices in a proposed reduction. It does not automatically satisfy the zero-source-network hypothesis. No legitimate source deletion or return to its full Gaussian has been supplied by this note. The growing-degree conditional construction in Section 6 is not a subgraph comparison to that model.

### Actual source reading and attribution

The following existing sources were read completely, including the indicated complete reviews. The frozen byte identities distinguish adopted old work from the new claims above.

| Source in this unit | Git blob | Actual adoption |
|---|---|---|
| work/current-overlap.md | 2a39967fcbdedaebbd4f9980b56d8ae45b0037d0 | Complete CO1–CO22 and complete msg/review-current-overlap.md. Original four-current law, vacuum enlargement identity, fixed-mark and mixed-source failures, and their inability to disprove same-source CO1. |
| work/deletion-geometry.md | 6588e76bc55a0061e3d1ac96c1085ee57b11a698 | Complete DG1–DG33 and complete msg/review-deletion-geometry.md. Exact retained marks, one-point switching and component factorization; direct-source lower bound. |
| work/vacuum-remainder.md | 312368442b5a17f28a5d4bffe5090e8d60bc96e9 | Complete manuscript and complete msg/review-vacuum-remainder.md. Three-measure partition interaction, same-source forest theorem, and old source-free bridge subdivision. |
| work/cycle-response.md | 5d06af4454db46bb8221e930a08a7d7127522035 | Complete 814-line manuscript and complete 416-line msg/review-cycle-response.md. Already paid pure-cycle/unicyclic and fixed-core frontier, exact arbitrary-remainder leaf formulas, and their stated limits. The new proof does not import an additional peer monotonicity theorem through its citations. |

The repository guide, unit ENTRY, original problem and input README were read in this continuation before the present branch. AGENTS2 was not read. Targeted searches of own later manuscripts were navigation for overlap; the displayed portions of complement-response.md and the one-vertex-cone review were not treated as new premises. In particular no positive amplitude or quantitative cone conclusion from those different objects enters this paper.

Several targeted public searches were performed for an already established reverse current comparison and related current domination statements. They produced no theorem adopted here. Search snippets are not recorded as a primary-paper proof audit, and the present results are not asserted historically new. The old classical finite switching and GKS interfaces retain their documented antecedents in the completely read own sources.

Root assigned this direction and received author progress reports, but supplied no step of the new two-port, subdivision, weak-transmission-lift or articulation derivations. The designated reviewer was kept out of the unfinished manuscript and formation discussion; a subsequent review must bind the exact frozen bytes. The present candidate is not its own independent review.

No simulation, enumeration, mathematical floating-point scan, symbolic checker, or old mathematical checker was run. Tools performed source reading, text creation and administrative identity checks. No frozen predecessor, other unit, remote ref or Forum post was changed by this author.

The original problem remains **OPEN**: the actual positive non-Gaussian amplitude, fixed pure-power normalization, unique full real-mesh limit and all Schwartz mixed moments, full scalar OS/clustering, separated smooth kernels and complete finite-image Möbius/SCT covariance are not proved by this manuscript.
