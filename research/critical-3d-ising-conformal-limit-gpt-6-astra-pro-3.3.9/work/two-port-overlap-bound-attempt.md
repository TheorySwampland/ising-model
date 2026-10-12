# Closed-port overlap under series and parallel composition

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Author:** /root/repeated_sector_bounds.  
**Status at freeze:** complete finite-graph author candidate; designated nonauthor review pending.  
**Designated reviewer:** /root/source_split_review.

## Result and unresolved question

This note proves exact series and parallel recursions for the closed-port overlap introduced in SOR. They imply that an upper comparison \(\alpha_B\le Cq_B\), with \(C\ge1\), is preserved with the **same** constant by any finite sequence of these two operations. Consequently every finite two-terminal series-parallel network obeys
\[
\alpha_B\le q_B.
\]
The constant one is optimal over that whole class. Arbitrarily many cycles, arbitrarily small positive transmissions, and arbitrarily many composition steps are allowed. An arbitrary network attached through just one vertex does not change either quantity.

The universal comparison over all finite two-port networks is still unresolved. Neither an absolute bound for that full class nor an actual family with \(\alpha_B/q_B\to\infty\) is supplied. In particular SOR's conditional same-source counterexample mechanism remains conditional. The current result rules out generating its missing divergence by series and parallel composition of any seed family having a uniformly bounded ratio.

All new results use the actual finite zero-field current law and two independent double-vacuum components, with both port-closure conditions retained. There is no current-support FKG premise, no FK replacement, and no change to a magnetic-response law. The original three-dimensional problem remains **OPEN**.

## 1. Original law and adopted predecessor

Let \(B=(V,E)\) be a finite simple graph with distinct terminals \(u,v\), zero field, free boundary and finite pair couplings \(J_e\ge0\). For an integer current \(n\), write
\[
W_B(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_B^A=\sum_{\partial n=A}W_B(n),
\qquad Z_B=Z_B^\varnothing,
\qquad
P_B^A(n)=\mathbf 1_{\{\partial n=A\}}W_B(n)/Z_B^A.
\tag{TPA1}
\]
Here \(A\) is a parity set and only positive-partition source laws are normalized. Zero couplings force zero counts. The vacuum partition is positive. All current sums below converge absolutely because the graph and couplings are finite; positive sums may also be regrouped by Tonelli.

Set
\[
q_B=\langle\sigma_u\sigma_v\rangle_B=Z_B^{\{u,v\}}/Z_B.
\]
One has \(0\le q_B<1\). Strict inequality at the upper endpoint follows from positivity of every finite-volume spin configuration. The value zero occurs precisely when the terminals are in different positive-coupling components: a positive connecting path gives a positive two-source current, and without such a path none exists.

Sample four independent vacuum currents. Let \(C_u\) be the complete positive-support component of \(u\) in \(n_1+n_2\), and let \(C'_v\) be the corresponding component of \(v\) in \(n_3+n_4\). Both roots remain physical vertices. Positive even counts are retained. The exact fixed-mark switching identity, already proved in DG and adopted in SOR, gives
\[
P(v\in C_u)=P(u\in C'_v)=q_B^2.
\]
Define
\[
\alpha_B
=P(C_u\cap C'_v\ne\varnothing\mid
v\notin C_u,\ u\notin C'_v).
\tag{TPA2}
\]
Its conditioning event has probability \((1-q_B^2)^2>0\); the two closures concern independent experiments. If \(q_B=0\), the two root components are supported on disjoint positive-coupling components, so \(\alpha_B=0\). We use this literal value everywhere and only divide by \(q_B\) or \(q_B^2\) when it is positive.

For later orientation, put \(I_B^{\rm vac}=P(C_u\cap C'_v\ne\varnothing)\). The union of the two opposite-port hits has probability \(2q_B^2-q_B^4\) and forces intersection at a terminal. Thus
\[
I_B^{\rm vac}
=2q_B^2-q_B^4+(1-q_B^2)^2\alpha_B.
\tag{TPA3}
\]
Interchanging the two terminals interchanges the independent copies and leaves \(\alpha_B\) unchanged.

The adopted predecessor is the complete, independently reviewed SOR1–SOR33. Its source law is the original same-positive-source experiment with ordered marks and independent sourced/vacuum currents. Its exact interface for this note is SOR6–SOR10, the fixed-mark switching probability, SOR12's partition bound, SOR16's path calculation, and SOR31's one-port invariance. Those inputs have already received the designated nonauthor PASS and actual-author reception. The present new recursions and comparison proof were formed by this author after the SOR freeze; they are not included in the old PASS.

## 2. Exact parallel composition, including its normalizer

Take \(m\ge2\) networks \(B_i\), each with terminals \(u,v\), whose interiors are disjoint and which share exactly those two vertices. There are no extra edges between their interiors. The union is required to remain a finite simple graph; in particular a direct edge cannot be duplicated. Write \(q_i=q_{B_i}\), \(Z_i=Z_{B_i}\), and \(\alpha_i=\alpha_{B_i}\).

For a global vacuum current, its restriction to \(B_i\) is even at every internal vertex. By parity its two terminal parities agree. Let \(\eta_i\in\{0,1\}\) be this common parity. The global vacuum constraint is exactly \(\sum_i\eta_i=0\pmod2\). The raw local weights of the two sectors are \(Z_i\) and \(q_iZ_i\). Therefore, with
\[
E(q_1,\ldots,q_m)
=\frac{\prod_i(1+q_i)+\prod_i(1-q_i)}2,
\qquad
O(q_1,\ldots,q_m)
=\frac{\prod_i(1+q_i)-\prod_i(1-q_i)}2,
\]
one has
\[
Z_B=\Bigl(\prod_i Z_i\Bigr)E,
\qquad
Z_B^{\{u,v\}}=\Bigl(\prod_iZ_i\Bigr)O,
\qquad
q_B=O/E
=\tanh\!\Bigl(\sum_i\operatorname{arctanh}q_i\Bigr).
\tag{TPA4}
\]
This counts every admissible global parity sector before any conditioning.

For one global double vacuum, its two terminals are disconnected if and only if every branch double-current union leaves its local ports disconnected. To see the nontrivial direction, a simple global \(u\)-to-\(v\) path must stay in one branch between its only two possible shared vertices. Conversely an open local branch is an open global path.

If a branch restriction in either individual current has odd terminal parity, it necessarily connects the ports, since its only odd-degree vertices are those two ports. Thus global port closure forces every one of those individual branch restrictions to be vacuum. On this event the remaining local constraint in branch \(i\) is exactly that its double vacuum has closed ports. Its raw weight is
\[
Z_i^2(1-q_i^2).
\]
The raw closed-port weight over all branches consequently factorizes. Dividing by the actual global double-current normalizer gives
\[
P_B^{\varnothing,\varnothing}(u\not\leftrightarrow v)
=\frac{\prod_i(1-q_i^2)}{E^2}
=1-(O/E)^2.
\tag{TPA5}
\]
The final equality follows from \(E^2-O^2=\prod_i(1-q_i^2)\). It checks the same switching probability at the global level without imposing an artificial product vacuum law before closure.

More precisely, **conditional on global closure**, the restrictions to the \(m\) branches are independent local double vacua, each conditioned on its own port closure. This follows by dividing the factorized raw constrained weights by their product normalizer. The assertion holds for the complete local integer currents, not only for one-point open-edge probabilities.

Apply this argument independently to the two global copies in TPA2. Under their separate closure conditions, the root \(u\) component and root \(v\) component can intersect only in one branch interior. They cannot meet at either port because of the two closures. Inside a branch each is exactly its local port component: an excursion through a different branch can return only to the same port, and cannot create a new internal entrance. The local intersection probability is therefore \(\alpha_i\). All branch experiments are independent under the just-established conditional law, giving
\[
\boxed{\quad \alpha_B=1-\prod_{i=1}^m(1-\alpha_i).\quad}
\tag{TPA6}
\]
Zero-transmission branches have \(\alpha_i=0\) and satisfy both formulas literally. They are not discarded by dividing by a zero partition.

## 3. Exact series composition

Let \(B_1\) have terminals \(u,s\) and \(B_2\) terminals \(s,v\). They share only \(s\), and there are no other cross-edges. Their union has terminals \(u,v\).

A global vacuum current restricts to a vacuum current on each block. Every vertex exclusive to that block is even, and the total boundary of a finite current has even cardinality, forcing even parity also at \(s\). Conversely two block vacua join to a global vacuum. Thus weights and normalized laws factor:
\[
Z_B=Z_1Z_2.
\]
A global \(\{u,v\}\)-current restricts to sources \(\{u,s\}\) in the first block and \(\{s,v\}\) in the second, by the same parity argument. Hence
\[
Z_B^{\{u,v\}}=Z_1^{\{u,s\}}Z_2^{\{s,v\}},
\qquad
q_B=q_1q_2.
\tag{TPA7}
\]
These statements concern every current in each independent global copy. In particular the two block double vacua in either copy are independent.

Write \(p_i=q_i^2\). Let \(\xi\) be the event that the first-copy root \(u\) reaches \(s\) through \(B_1\), and let \(\zeta\) be the event that the second-copy root \(v\) reaches \(s\) through \(B_2\). Their probabilities are \(p_1,p_2\), and they are independent. Partition the event in TPA2 according to these two incoming reaches, while keeping both global port closures:

| \(\xi,\zeta\) | Required geometry under both global closures | Unconditioned overlap mass |
| --- | --- | --- |
| \(0,0\) | The components stay on opposite sides of \(s\), and neither contains it. | \(0\) |
| \(1,0\) | The first copy reaches \(s\); both copies in \(B_2\) have closed ports and meet internally. | \(p_1(1-p_2)^2\alpha_2\) |
| \(0,1\) | The symmetric event in \(B_1\). | \(p_2(1-p_1)^2\alpha_1\) |
| \(1,1\) | They already meet at \(s\); the remaining block in each copy must be closed. | \(p_1p_2(1-p_1)(1-p_2)\) |

For example, in the \(1,0\) row the first global port closure forces its \(B_2\) double vacuum to be closed, and \(\zeta=0\) supplies the other \(B_2\) closure. The second global closure is then automatic regardless of its \(B_1\) restriction. The second component has no entrance into \(B_1\), so an overlap can occur only as the exact local closed-port event in \(B_2\). Independence of the four block restrictions gives the stated mass. This verifies that no omitted outside-block factor or extra port hit is present.

Each global copy connects its two ports if and only if both of its block unions connect. Its connection probability is \(p_1p_2\). Divide the sum of the last column by the actual two-copy closed probability \((1-p_1p_2)^2\):
\[
\boxed{\quad
(1-p_1p_2)^2\alpha_B
=p_1(1-p_2)^2\alpha_2+p_2(1-p_1)^2\alpha_1
+p_1p_2(1-p_1)(1-p_2).
\quad}
\tag{TPA8}
\]
The formula includes \(p_i=0\): its corresponding \(\alpha_i\) is zero and the global overlap is zero.

For \(q_B>0\), introduce the scalar
\[
L_B=1-q_B^2+\frac{(1-q_B^2)^2}{q_B^2}\alpha_B.
\]
Dividing TPA8 by \(p_1p_2\) and adding \(1-p_1p_2\) gives the useful exact identity
\[
\boxed{\quad L_B=L_{B_1}+L_{B_2}.\quad}
\tag{TPA9}
\]
The extra term combines because
\((1-p_1)(1-p_2)+(1-p_1p_2)=2-p_1-p_2\).
For a finite chain of positive-transmission blocks, put \(P=\prod_i p_i\). Iteration yields
\[
\alpha_{\rm chain}
=\frac{P}{(1-P)^2}
\left[
\sum_i\frac{(1-p_i)^2}{p_i}\alpha_i
+\sum_i(1-p_i)-(1-P)
\right].
\tag{TPA10}
\]
No \(L_B\) is defined at a zero transmission; TPA8 directly handles that case. When every block is one edge, \(\alpha_i=0\) and TPA10 recovers the already credited SOR path formula exactly.

## 4. A comparison constant cannot grow under these operations

Fix \(C\ge1\). Suppose each component network satisfies
\[
0\le\alpha_i\le Cq_i.
\tag{TPA11}
\]
The claim is that the composed network satisfies the same inequality, without any dependence on the number of blocks or operations.

### 4.1 Parallel operation

It suffices to treat two branches and iterate. Let their transmissions be \(x,y\in[0,1)\), so \(q=(x+y)/(1+xy)\). If \(Cq\ge1\), the claim follows from \(\alpha\le1\). Otherwise \(Cx,Cy<1\), since \(q\ge\max(x,y)\), and TPA6 gives
\[
\alpha
\le Cx+Cy-C^2xy.
\]
The required difference is
\[
Cq-\{Cx+Cy-C^2xy\}
=\frac{Cxy\{C(1+xy)-x-y\}}{1+xy}\ge0,
\tag{TPA12}
\]
because \(C\ge1\) and \(1+xy-x-y=(1-x)(1-y)\ge0\).
The monotonicity used in the first bound is only the elementary monotonicity of \(a+b-ab\) on \([0,1]^2\). It is not a stochastic association property of currents. Binary iteration gives the finite parallel result.

### 4.2 Series operation

A zero transmission gives \(q=\alpha=0\), as already handled. Otherwise set \(x=q_1>0\), \(y=q_2>0\). Substitute TPA11 in TPA8 and use \(C\ge1\) also on its nonnegative last term. The resulting numerator is at most
\[
Cxy\left[
x(1-y^2)^2+y(1-x^2)^2
+xy(1-x^2)(1-y^2)
\right].
\]
It is enough to bound the bracket by \((1-x^2y^2)^2\). The complete polynomial difference factors as
\[
\begin{aligned}
&(1-x^2y^2)^2-x(1-y^2)^2-y(1-x^2)^2
-xy(1-x^2)(1-y^2)\\
&=(1-x)(1-y)
\bigl[
1-2xy+xy(x^2+y^2)+x^2y^2(x+y)+x^3y^3
\bigr]\ge0.
\end{aligned}
\tag{TPA13}
\]
Indeed \(x^2+y^2\ge2xy\), so the bracket in the second line is at least
\(1-2xy+2x^2y^2=(1-xy)^2+x^2y^2>0\).
Division by the positive denominator in TPA8 proves \(\alpha_B\le Cxy=Cq_B\).

This proof treats the unconditioned masses before dividing by the global two-closure probability. In particular it has not replaced a small conditioning denominator by one or by a product of unrelated one-current closures.

### 4.3 Finite composition theorem and precise class

A two-terminal series-parallel network here means a network obtained from single edges by finitely many series and parallel operations just defined, with all intermediate graphs remaining simple and with the indicated distinct ports. This definition is sufficient; no graph-minor characterization is invoked. It admits arbitrary finite nesting and arbitrary nonnegative finite edge couplings.

More generally, take any finite collection of two-port seed networks, not necessarily series-parallel, and form a new two-port network by these operations while keeping disjoint interiors as specified. A seed with \(q_i=0\) has \(\alpha_i=0\) and is assigned ratio zero for this one maximum. With
\[
C_*=\max\left(1,\max_{i:q_i>0}\frac{\alpha_i}{q_i}\right),
\]
and the maximum over an empty positive set omitted, finite induction using the two just-proved closure steps gives
\[
\boxed{\quad \alpha_B\le C_*q_B.\quad}
\tag{TPA14}
\]
Thus finite series and parallel composition cannot amplify a uniformly bounded seed ratio beyond the larger of that bound and one. The result includes a family of growing composition depth and a varying finite number of seeds, provided their ratio bound is uniform.

For a single edge the separate closed-port conditions force both root components to be their distinct singleton terminals, so \(\alpha=0\). Applying TPA14 with \(C_*=1\) proves
\[
\boxed{\quad
\alpha_B\le q_B
\quad\hbox{for every finite two-terminal series-parallel network.}
\quad}
\tag{TPA15}
\]
The SOR one-port projection identity also allows arbitrary finite zero-source one-port decorations on this class. For the present vacuum experiment every such decoration is source-free. Each individual current restriction on the retained graph has its original vacuum law, since the single attachment forces vacuum parity on the decoration and the partition factor cancels. An intersection in a decoration implies that both root components contain its attachment vertex, which is already an intersection in the retained graph. The two port-hit events are also unchanged. Consequently both \(q_B\) and \(\alpha_B\) are unchanged. Disconnected zero-source components cancel similarly.

There is no assertion that every simple graph with two chosen terminals has the required series-parallel decomposition, and arbitrary edges between branch interiors are excluded. In particular this theorem is not a universal arbitrary-graph comparison.

## 5. The constant one is optimal for this class

Fix \(0<t<1\), and take a two-edge path with both edge transmissions \(t\). Its terminal transmission is \(s=t^2\). Applying TPA8 to its two one-edge blocks, whose closed-overlap probabilities vanish, gives
\[
a:=\alpha_{\rm two\text{-}edge}
=\frac{t^4(1-t^2)^2}{(1-t^4)^2}
=\frac{s^2}{(1+s)^2}>0.
\]
Take \(m\) such paths in parallel, with a different internal vertex for each. The resulting graph is the simple graph \(K_{2,m}\) with those two common terminals. All individual couplings are the same fixed finite value \(\operatorname{arctanh}t\). TPA4 and TPA6 give the exact finite formulas
\[
q_m=\tanh(m\operatorname{arctanh}s),
\qquad
\alpha_m=1-(1-a)^m,
\qquad
\frac{\alpha_m}{q_m}\longrightarrow1.
\tag{TPA16}
\]
Both limits in the ratio are one, and its denominator is positive. Therefore no constant strictly below one works throughout the class of all finite two-terminal series-parallel networks.

This is an optimality example for the proved upper bound. It is not the divergent family needed in SOR: here \(q_m\to1\) and \(\alpha_m/q_m\to1\), rather than diverging. The example supplies no statement about the best possible small-transmission asymptotic.

## 6. Consequences for SOR's actual same-source experiment

For clarity retain SOR's notation
\[
V=E M_w^2,\qquad D=-\kappa_4(M_w)/2,\qquad
\delta=D/V^2,\qquad
I=Q_{H,w}\otimes Q_{H,w}(K\cap K'\ne\varnothing),
\]
where each \(Q_{H,w}\) uses exactly the ordered prior
\(w_aw_bG_H(a,b)/V\), one current with sources \(a\triangle b\), one independent vacuum, and the complete positive component of the retained physical mark. The two experiments have the same nonzero \(w\ge0\). No diagonal sector is removed.

SOR proves that replacing coarse edges by networks of matching transmission, with source zero at every new interior vertex, leaves \(V,D,\delta\) and the projected \(Q\) law unchanged. Its upper comparison is
\[
I_{\widetilde H}\le
\delta+\left(1+
\max_{e:q_e>0}\frac{\alpha_e(1-q_e^2)}{q_e^2}
\right)(I_H-\delta),
\]
with zero contribution from unexpanded or zero-transmission networks. If the actual replacement networks satisfy \(\alpha_e\le Cq_e\), the present result permits the bound
\[
\boxed{\quad
I_{\widetilde H}\le
\delta+\left(1+
C\max_{e\ {\rm contributing},\,q_e>0}(q_e^{-1}-q_e)
\right)(I_H-\delta).
\quad}
\tag{TPA17}
\]
Here a contributing edge is a replaced network with possibly nonzero \(\alpha_e\); if there are none, the maximum is defined as zero. A positive lower bound \(q_e\ge q_0\) on those transmissions gives coefficient \(1+C(q_0^{-1}-q_0)\). For the series-parallel class \(C=1\).

This follows by direct substitution in the already proved SOR inequality, using \(I_H-\delta\ge0\). It retains its effective-transmission hypothesis if a uniform constant is wanted. It does not supply a missing coarse same-source bound, and it does not authorize deleting nonzero source weights from any original lattice sites.

More directly, TPA14–TPA15 exclude SOR's divergent \(\alpha/q\) premise for any uniformly bounded seed family closed under these operations, including all two-terminal series-parallel networks and their one-port decorations. They do not show that every possible same-source failure of CO1 must arise through SOR's sufficient counterexample mechanism. Universal CO1 remains unresolved.

## 7. Coupling attempts and explicit remaining obstacles

The initial target of this investigation was a bound \(\alpha_B\le Cq_B\) for **all** finite two-port networks, or an actual divergent counterfamily. The exact results above settle a proper composition class. The following investigated shortcuts do not settle the remaining general case.

First, the event in TPA2 cannot be replaced by \(u\leftrightarrow v\) in the union of all four currents. On a three-edge path \(u-x-y-v\), set \(n_1=2\) on the first and third edges, \(n_3=2\) on the middle edge, and set every other count in the four currents to zero. These are four valid vacuum currents, with positive probability when the edge couplings are positive. The union of all four currents connects the ports. But \(C_u=\{u,x\}\) and \(C'_v=\{v\}\), so the two specified components do not intersect and both port closures hold. The larger event allows more than one transfer between the two configurations.

Second, even the unconditioned bound \(I_B^{\rm vac}\le q_B\) is false on one edge. Its exact value is \(2q_B^2-q_B^4\), which at \(q_B=9/10\) is \(9639/10000>9/10\). That edge has \(\alpha_B=0\), so this observation neither disproves the desired closed-port bound nor supplies a seed with a large \(\alpha/q\).

Third, the one-point switching identity alone is inadequate. At the level of arbitrary random partitions, choose each of \(\{u,x\}\mid\{v\}\) and \(\{u\}\mid\{x,v\}\) with probability one half. Same-sample terminal connectivity is zero, but independent root components intersect with probability one quarter, under their automatic port closures. This is not an Ising counterexample. It only shows that a proof from arbitrary-partition connectivity probabilities requires additional Ising structure.

The public primary sources below were read to examine such structure. Their roles remain limited:

- Frederik Ravn Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, ALEA 19 (2022), 151–161, DOI 10.30757/ALEA.v19-07, https://alea.impa.br/articles/v19/19-07.pdf . The complete extracted text, including the coupling proof and Appendix A.3, was read; numerical plots and configuration figures were not independently checked or adopted. Theorem 4.1 couples a double-current trace to a uniform even subgraph. Its current and FK couplings use different independent Bernoulli additions. The paper does not provide the two separately conditioned component comparison needed here. Its discussion of open monotonicity questions is not adopted as a claim about their present status.

- Ulrik Thinggaard Hansen, Jianping Jiang and Frederik Ravn Klausen, *A General Coupling for Ising Models and Beyond*, arXiv:2506.10765v1, https://arxiv.org/html/2506.10765v1 . The abstract, Proposition 2.1, Appendix A.1–A.2 and the proof in B.2 were read, along with nearby statements and navigation; this is not a full-paper audit. Proposition 2.1 conditions a double-current trace on a XOR spin configuration to obtain a single current with couplings \(2J\) on its agreement edges. This identifies another exact law, but no comparison of the two independent closed-port experiments was obtained from it.

Neither external coupling is a premise of TPA4–TPA17. The new proofs use the original finite weight sums, the adopted fixed-mark switching probability, and elementary algebra. In particular an independent second current has not been substituted for a coupling's independent Bernoulli addition. General current-support positive association, FK domination of full supports, and domination of the root component partition are not assumed or proved here.

What remains missing is either a finite comparison that works beyond the exact two-port series/parallel factorization, or a genuine network family beyond a uniformly bounded seed closure that violates it. No such proof or family is concealed in the optimality example or in the source readings.

## 8. Provenance, verification and original-target boundary

The exact SOR objects adopted in this note are:

| Object | UTF-8 bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| same-source-overlap-revisit.md | 33,577 | d1a78146d5979570206f6c40c5aa07d9880ab5fa508063af727c464065e426c0 | 79851db16751bad231740225e0c1405f0baaf86b |
| same-source-overlap-revisit-review.md | 28,793 | c628268551a3bddf478882f14efc9c78b448e3be1cdc843b8f6fdfe8fb553e48 | 7682b7200faa8dae713b7f199523344eee3ad9b6 |
| same-source-overlap-revisit-acceptance.md | 3,647 | 94ce0617e771140930319d0e75c2e129da8f53a01972216cd191b8a5bb6640a1 | 77f340b75f73d9eff8bcec983af39f5ed3fce64a |

The SOR main was written by this author. Its complete designated review, Sections 1–13, was personally read before writing the listed reception. The main and review hashes were then verified unchanged. Their detailed CO/DG/VR/CY source identities and actual reading boundaries are preserved there. This manuscript neither rereads or modifies a peer unit nor claims a new full audit of those primary-paper references. The repository rule forbidding unrelated numerical checks was respected; no simulation, current enumeration, floating-point scan, symbolic checker or old mathematical checker was run.

The present formulas, composition theorem and optimality example were derived analytically by /root/repeated_sector_bounds. The root assigned the research question and arranged a designated nonauthor review, but did not contribute a step of this new derivation. The designated reviewer was told to read only the frozen predecessor until this new manuscript's exact freeze was supplied. A later PASS, if obtained, must bind this actual new object; it cannot be inherited from SOR. No frozen predecessor or review was edited.

All probability identities here are finite-volume identities with the complete original integer-current laws. TPA16 takes limits only of explicit scalar formulas for a sequence of finite auxiliary graphs. No infinite-volume current law, Gaussian-source limit, contact amplitude or interchange with a real-mesh scaling limit is asserted.

The original target remains the nearest-neighbor critical three-dimensional Ising model with all real Schwartz tests, not merely the full positive Gaussian selected as a probe in the present route. Nothing here establishes its actual positive fourth amplitude, non-Gaussian limiting field, fixed pure-power normalization, unique full real-mesh limit, all mixed-moment convergence, complete scalar OS axioms or clustering, separated smooth kernels, or finite-image Möbius/SCT covariance. The universal two-port comparison, the universal same-source CO1 comparison, and the full original problem remain **OPEN**.
