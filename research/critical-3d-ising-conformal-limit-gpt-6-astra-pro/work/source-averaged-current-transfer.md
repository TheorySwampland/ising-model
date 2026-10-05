# Current augmentation: a fixed-source obstruction and a source-averaged forest theorem

Research date: 2026-10-05. Read remote main: `13dd076454dc9e519a0391ea51cf6e96500388d8`. Original obligation investigated: O3, by returning to the native two-current meeting problem. This batch follows the locally prepared scalar-posterior batch; neither its local commit nor the local synthetic base is a remote parent. Only the existing pro unit is writable. The predecessor is read-only and all five original obligations remain open.

The question is whether the intersection of two independently augmented source clusters can lower-bound the physical fourth defect. The distinction in [source-cluster-collision.md](source-cluster-collision.md) is essential. This note proves two different conclusions. With four prescribed endpoints, no size-independent linear reverse comparison exists, even on homogeneous paths. After averaging BOTH source pairs with the SAME nonnegative source, however, a uniform reverse comparison does hold on every finite ferromagnetic forest: the augmented intersection probability is between delta and (1+t_max)delta, hence below 2delta. The endpoint counterexample does not refute the source-averaged theorem.

For general finite graphs, an exact induced-partition recurrence computes the entire source-cluster law and identifies the positive augmentation correction. It uses no truncation of current multiplicities. The forest control of this correction has not been proved for graphs with loops. This batch supplies no constant critical-lattice fourth defect, no pure-power normalization, and no conformal limit. It does not reopen tree-family extensions as a substitute for the full cubic graph.

## 1. The two experiments and their original normalization

Let G=(V,E) be a finite graph, with dimensionless couplings K_e>=0, finite, zero field, and free boundary. Write t_e=tanh K_e and g_xy=E sigma_x sigma_y. Fix w>=0, w not identically zero, and set

\[
 M=\sum_xw_x\sigma_x,\qquad V_w=E M^2,\qquad F_x=(gw)_x,
 \qquad D_w=-\kappa_4(M),\qquad\delta_w=D_w/(2V_w^2).
 \tag{1}
\]

The symbol V_w is a variance; V without the subscript denotes the vertex set. Choose an ordered pair (x,y) with probability w_x w_y g_xy/V_w. Zero-weight pairs are omitted. Conditional on that pair, take independent currents with sources {x} triangle {y} and the empty set, and retain the full union component of the MARKED x. Denote its law by Q_w. If x=y, the parity set is empty but x is still marked.

For two independent Q_w clusters define

\[
 A_w=P_{Q_w\otimes Q_w}(C_1\cap C_2\ne\varnothing).
 \tag{2}
\]

This uses four currents, two of them sourceless. In contrast, delta_w is the endpoint-averaged probability that the two marked source components connect in only TWO sourced currents. Finite switching and the induced-complement factorization give

\[
 \delta_w=E_{Q_w}\left[1-\frac{V_w(V\setminus C)}{V_w(V)}\right]\le A_w.
 \tag{3}
\]

Here V_w(S) is the source variance in the free induced graph on S, with weights restricted to S. It is not a conditional variance after fixing spins. The finite inputs are Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.11), Lemma A.1, (A.7), and the disentangling step. Their source-weighted specialization, repeated-mark convention, and one-edge guard were already recorded in the preceding collision note. They are used as inputs, not claimed anew. No CJN coupling-monotonicity assertion is used.

## 2. A general-graph exact recurrence and the augmentation correction

Define the empty-source current partition function and its square on an induced set S by

\[
 Z_0(S)=2^{-|S|}Z_{\rm spin}(S),\quad W(S)=Z_0(S)^2,
 \quad W(\varnothing)=1,\quad V_w(\varnothing)=0.
 \tag{4}
\]

Let B_w(S) be the total unnormalized weight of a pair of currents on S, whose union is connected and spans S, with the first current's ordered source endpoints weighted by w_xw_y, and the second current sourceless. A singleton has B_w({x})=w_x^2. The connected component includes isolated marked vertices. Decomposing the component of the first marked endpoint gives the finite identity and recursion

\[
 W(S)V_w(S)=\sum_{\varnothing\ne T\subseteq S}B_w(T)W(S\setminus T),
 \qquad
 B_w(S)=W(S)V_w(S)-\sum_{\varnothing\ne T\subsetneq S}B_w(T)W(S\setminus T).
 \tag{5}
\]

Indeed, parity forces both distinct source endpoints into the marked union component. A repeated source endpoint remains there by its mark. Every crossing edge has zero current in both copies and weight one. Outside the component both currents are sourceless, giving precisely W(S\T). Summing every internal connected configuration proves (5), and its probabilistic definition proves B_w(S)>=0, despite subtraction in the recursion. Consequently

\[
 Q_w(C=S)=\frac{B_w(S)W(V\setminus S)}{W(V)V_w(V)}.
 \tag{6}
\]

Equations (4)--(6) reduce the whole finite cluster distribution to induced spin partitions and second moments. With t_e rational, all numbers in (4)--(6) are rational. If Z_int(S)=sum_sigma product_(e in E(S))[d_e+n_e sigma_u sigma_v] for t_e=n_e/d_e, then

\[
 W(S)=\frac{Z_{\rm int}(S)^2}{4^{|S|}\prod_{e\in E(S)}(d_e^2-n_e^2)}.
 \tag{7}
\]

No approximation to K_e or cutoff on integer currents appears. Enumerating every subset is exponential and is not proposed as a large-volume simulation.

For disjoint nonempty S,T define

\[
 R(S,T)=\frac{W(V)W(V\setminus(S\cup T))}{W(V\setminus S)W(V\setminus T)}\ge1.
 \tag{8}
\]

The inequality follows from log-supermodularity of the induced partition function. One direct proof is to expand the ratio Z_0(U\cup{v})/Z_0(U) as E_U cosh(sum_(u in U) K_vu sigma_u). Its even-spin expansion has nonnegative coefficients. Enlarging U increases old even correlations by GKS, introduces additional nonnegative terms, and increases the product of cosh factors. Thus the ratio is increasing in U. Boolean-lattice log-supermodularity, applied to V\S and V\T, proves (8). The factors 2^{|S|} cancel in this comparison.

Expand V_w(V\S) in (3) using (5). The physical non-meeting probability becomes

\[
 1-\delta_w=\sum_{S\cap T=\varnothing}
 \frac{B_w(S)B_w(T)W(V\setminus(S\cup T))}{W(V)V_w(V)^2}.
 \tag{9}
\]

All ordered disjoint pairs S,T are included, not divided by two. Dividing each term by the product of its Q_w weights proves

\[
 \boxed{\delta_w=A_w-\mathcal C_w,\qquad
 \mathcal C_w=E_{Q_w\otimes Q_w}
 [\mathbf1_{C_1\cap C_2=\varnothing}(R(C_1,C_2)-1)]\ge0.}
 \tag{10}
\]

The partition ratio is evaluated only on disjoint pairs. This is a quantitative form of the already known difference between augmented collision and native deletion loss, not a claim that the two events are equal. A general reverse estimate requires controlling the normalized positive correction (10); pointwise lower collision estimates alone cannot do so.

## 3. Prescribed source pairs on trees: an unbounded loss

First suppose G is a tree with positive finite edge couplings. A current with two prescribed sources has odd parity exactly on the unique path joining them and even parity elsewhere. Edge multiplicities are independent conditioned on those parities. Two even currents leave an edge absent with probability sech(K_e)^2, so their union retains it with probability q_e=t_e^2.

Let P_ab and P_cd be the two source paths. If they intersect, both the native two-current meeting event and the augmented-cluster intersection occur surely. Otherwise let L be the unique edge path joining these two disjoint paths. The native event requires every connector edge open in a union of two even currents. Thus

\[
 p_{\rm native}(a,b;c,d)=\prod_{e\in L}q_e.
 \tag{11}
\]

For the augmented experiment, the two cluster extensions along L are independent q_e-percolation runs from opposite ends. Either the first run covers the whole connector, or it first fails at a unique edge e and the other run reaches the last vertex attained from the first end. These disjoint alternatives give exactly

\[
 \boxed{p_{\rm aug}(a,b;c,d)=
 p_{\rm native}(a,b;c,d)\left[1+\sum_{e\in L}(1-q_e)\right].}
 \tag{12}
\]

Off-connector branches cannot create a bypass on a tree. The formula includes singleton marked source paths; zero connector couplings follow in the undivided equality by continuity.

For a homogeneous path on vertices 0,...,L+2, choose sources (0,1) and (L+1,L+2). All four labels are distinct, and all L connector edges have q=tanh(K)^2. Then

\[
 \boxed{p_{\rm native}=q^L,\qquad
 p_{\rm aug}=[1+L(1-q)]q^L.}
 \tag{13}
\]

At any fixed 0<K<infinity the ratio diverges with L. Therefore no c>0 independent of graph size can make p_native>=c p_aug for EVERY prescribed source quadruple, even on homogeneous graphs of maximum degree two. The paths are nearest-neighbor subgraphs of Z^3, and the formula allows any fixed K, but their free measures are not finite marginals of the full critical cubic model. Both probabilities in (13) go to zero. This is neither a critical-model counterexample nor a failure of a same-positive-source averaged inequality.

## 4. Averaging the same positive source rescues a uniform forest bound

For an edge e=ij in a tree, cut e and define its two cavity source potentials

\[
 a_e=\sum_{x\in V_i(e)}w_x\prod_{f\in P_{ix}}t_f,
 \qquad b_e=\sum_{x\in V_j(e)}w_x\prod_{f\in P_{jx}}t_f.
 \tag{14}
\]

All weights are nonnegative. Average (12) against w_aw_bg_ab w_cw_d g_cd/V_w^2. An edge is in the connector precisely when both first-pair endpoints lie on one of its sides and both second-pair endpoints on the other. For those endpoints the four-spin cumulant identity, or direct conditioning on sigma_i,sigma_j, gives

\[
 g_{ab}g_{cd}p_{\rm native}=t_e^2 g_{ai}^{V_i}g_{bi}^{V_i}g_{jc}^{V_j}g_{jd}^{V_j}.
\]

This remains true for repeated endpoints. Summing both orientations and all source labels proves the exact same-source correction

\[
 \boxed{A_w-\delta_w=
 \frac{2}{V_w^2}\sum_{e\in E}t_e^2(1-t_e^2)a_e^2b_e^2.}
 \tag{15}
\]

There is also a positive tree formula for the ORIGINAL fourth defect:

\[
 \boxed{D_w=
 2\sum_i w_i F_i^3+
 2\sum_{e\in E}t_e(1-t_e^2)(a_e^3b_e+a_eb_e^3).}
 \tag{16}
\]

Here is a direct proof rather than an extrapolation of (16) to graphs with loops. Apply a real field hw at each vertex. The cavity field from v to its parent p is

\[
 H_{v\to p}(h)=hw_v+\sum_{z\sim v,\ z\ne p}
 \operatorname{atanh}(t_{vz}\tanh H_{z\to v}(h)).
\]

Expand H_{v->p}=A_{v->p}h-B_{v->p}h^3/3+O(h^5). Since atanh(t tanh z)=tz-t(1-t^2)z^3/3+O(z^5),

\[
 A_{v\to p}=w_v+\sum_{z\ne p}t_{vz}A_{z\to v},\qquad
 B_{v\to p}=\sum_{z\ne p}[t_{vz}B_{z\to v}+t_{vz}(1-t_{vz}^2)A_{z\to v}^3].
 \tag{17}
\]

Rooting at i gives E_hw sigma_i=F_i h-(F_i^3+B_i)h^3/3+O(h^5). Therefore D_w=2 sum_i w_i(F_i^3+B_i). For an oriented edge child->parent, the contribution to B_i is t_e(1-t_e^2)A_child^3 multiplied by the correlation product on the path from i to parent. Summing w_i over the parent component gives A_parent. Summing both orientations yields the second term in (16). All differentiations are finite-volume analytic identities. Hidden zero-source vertices are retained.

Let t_max=max_e t_e<1, with t_max=0 on an edgeless graph. From a^3b+ab^3>=2a^2b^2, (16) gives

\[
 D_w\ge4\sum_e t_e(1-t_e^2)a_e^2b_e^2.
\]

Combining this with (15) proves

\[
 \boxed{\delta_w\le A_w\le(1+t_{\max})\delta_w<2\delta_w.}
 \tag{18}
\]

For edgeless graphs A_w=delta_w. The non-strict bound by 2 also includes limiting couplings; strictness in (18) concerns the finite-coupling nonzero source. Every formula holds on forests by summing their independent components, or by allowing zero couplings on connecting tree edges. No optimality of 1+t_max is claimed.

The diagonal source pairs and the SAME source for both endpoint laws are indispensable to this proof. They contribute to the positive local term of (16). Conditioning the endpoint law on four distinct labels, using two unrelated source shapes, or dividing by a rare endpoint event does not preserve (18) by this argument. In particular (13) and (18) are consistent.

Combining (18) with the previously proved second-moment collision estimate gives a forest-only physical lower certificate. If B=||(g_ij^2)_(i,j in D)|| and A=sum_(i in D)F_i^4, then

\[
 \delta_w\ge\frac{A}{4(1+t_{\max})B V_w^2}.
 \tag{19}
\]

The old collision bound, not its source ratio or critical scaling premise, is the input in this corollary. This is not asserted on full cubic boxes.

## 5. Research consequence and scope of the finite computations

This investigation removes the possibility of proving the needed averaged transfer by a uniform prescribed-quadruple comparison: (13) refutes that intermediate step. It also shows why that counterexample does NOT justify abandoning the averaged route: (18) gives a valid size-independent transfer on all forests. The positive expansion (16) is exactly the extra structure used to absorb the connector multiplicity.

For full cubic graphs the source-cluster recurrence (5) and correction identity (10) remain valid. The missing statement is a source-averaged bound on that correction, or another direct native meeting estimate, which controls the effects of overlapping cycles. The forest cavity recursion is not exact after a graph acquires loops. An asserted general bound A_w<=2delta_w is NOT a result of this note. Finite loop examples in the checker validate the recurrence and correction only; passing those tests does not establish any loop-independent transfer constant. Likewise deleting bonds to a spanning tree changes the current law and the normalizer, and the quarantined cumulant-monotonicity claim cannot be used to move (18) back to the original graph.

The graph-specific recurrence is not passed to an infinite subset sum: this would require new tightness and summability control. Standard finite-source switching/deletion identities may still be used in increasing outer free boxes with their original scope. No convergence of the full critical cluster, no physical critical lower constant, and no original CFT obligation follows here.

The checker independently enumerates induced spin laws, then constructs every connected component weight by (5). On smaller graphs a second oracle sums the exact FIVE joint parity/support states of every edge in two currents: weights 1 for absent even-even, t^2/(1-t^2) for present even-even or odd-odd, and t/(1-t^2) for present odd-even or even-odd. These finite states already sum all multiplicities. The two constructions are compared as full subset distributions, not just moments. Free deletion, first visits, all disjoint partition ratios, the tree source correction, and a separate cavity third-derivative recursion are checked exactly. Direct independent connector percolation verifies (12), and (13) is evaluated at unboundedly parameterized path lengths using its proved formula. Cubic-cell tests concern the general finite identities, not an Ising critical simulation.

Exploratory floating searches also tested a proposed numerical bubble lower constant, CJN derivative signs, and deterministic phase moduli. They yielded no general theorem; their unverified numerical minima are not proof dependencies. The exact path obstruction and the source-averaged forest theorem are the accepted outcomes. No independent-agent, proof-assistant, complete-history or literature-priority certification is claimed. Do not prioritize more tree classes or a smaller constant in (18) over the actual loop-sensitive critical obstruction.
