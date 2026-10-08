# Source-flow reduction to a small terminal graph

2026-10-08 UTC. Ising 3.3.4, batch 17. Author: flow17. The new results are exact reduction rules for the batch-16 connected-coset comparison, a bound on the number of vertices after reduction, and an all-coupling source Harnack theorem on every finite graph of cycle rank at most three. The finite base has 3,328 cases, covering all physical marked coincidences, and is certified by two separate exact algorithms. A further analytic product formula proves the stronger corner certificate for every cactus weak graph, without a bound on its cycle rank.

This is an author freeze awaiting the separate nonauthor review. General source Harnack on arbitrary finite graphs, a scale-uniform original critical fourth amplitude, and the full non-Gaussian conformal limit remain open. The small-kernel calculation below is a complete finite part of the stated theorem; it is not a larger version of the old seven- and eight-vertex exploratory screens.

## 1. Exact comparison and the role of physical marks

Let \(W=(V,E)\) be a finite graph with individually labelled edges; loops and parallel edges are allowed. Write \(k(R)\) for the number of components of \((V,R)\), retaining all isolated vertices, and
\[
r(R)=|R|-|V|+k(R).
\]
There are five physical labels \(x,y,b,c,d\), which may coincide. Boundary sets use symmetric difference, but a connectivity condition refers to the actual occurrences. The compatible degree boundary is
\[
\partial E=y\triangle b\triangle c\triangle d.
\tag{LK1}
\]

For four physical occurrences let \(\mathcal J_R(a,b,c,d)\) mean that they lie in a single component of \((V,R)\). Retain the two integers from FC10:
\[
\begin{aligned}
A_W&=\sum_{\partial F=\varnothing}2^{r(E\setminus F)}
       \mathbf1_{\mathcal J_{E\setminus F}(y,b,c,d)},\\
C_W&=\sum_{\partial F=x\triangle y}2^{r(E\setminus F)}
       \mathbf1_{\mathcal J_{E\setminus F}(x,b,c,d)},\\
\Delta_W&=2(A_W-C_W).
\end{aligned}
\tag{LK2}
\]
The letter \(C_W\) here is a finite connected-coset count. It is not a random-current stopping cost.

The fully reviewed [FC manuscript](even-source-flow-corners-batch16.md), FC7--FC13, identifies this \(\Delta_W\) with an eight-charge functional of nowhere-zero \(\mathbb F_2^2\) flows. To state precisely the version used here, assign each edge one of \(1=(1,0),2=(0,1),3=(1,1)\); a loop has zero boundary and three independent choices. For a triple of physical source lists \((S_1,S_2,S_3)\), the vector charge at a vertex is the XOR of color \(j\) over the occurrences in \(S_j\). The eight source triples, with signs, are

| Sign | \(S_1\) | \(S_2\) | \(S_3\) |
| ---: | --- | --- | --- |
| \(+\) | empty | \(yb\) | \(cd\) |
| \(+\) | empty | \(yc\) | \(bd\) |
| \(+\) | empty | \(yd\) | \(bc\) |
| \(-\) | empty | empty | \(ybcd\) |
| \(-\) | \(xy\) | \(xb\) | \(cd\) |
| \(-\) | \(xy\) | \(xc\) | \(bd\) |
| \(-\) | \(xy\) | \(xd\) | \(bc\) |
| \(+\) | \(xy\) | empty | \(xbcd\) |

The signed sum of these eight flow counts is exactly LK2 under LK1. The elementary reason is useful here: fix the first-color subset \(F\). On its complement, each compatible second-color boundary has \(2^{r(E\setminus F)}\) preimages. Every component contains an even number of the relevant four physical occurrences. The three pair terms minus the empty term are zero when those occurrences split, and two when all four are connected. The last four terms have the opposite sign. Repeated physical marks therefore remain part of the argument rather than being discarded after XOR.

The full [FC nonauthor review](review-even-source-flow-corners-batch16.md) was freshly read. The new reductions below use the exact finite identities; they assume no association theorem for currents or for a signed four-state model.

## 2. Disconnected graphs, loops and series vertices

First suppose the four occurrences \(y,b,c,d\) do not lie in one component of \(W\). Then \(A_W=0\). A nonzero term in \(C_W\) would connect \(x,b,c,d\) in \(E\setminus F\), hence in \(W\). Existence of an \(F\) with boundary \(x\triangle y\) also forces \(x,y\) into the same component of \(W\). These two facts would put \(y,b,c,d\) in one component, a contradiction. Thus \(C_W=0\) too.

If those four marks lie in a component \(M\) and \(x\notin M\), then \(C_W=0\) for the same boundary reason and the desired sign is immediate. If all five marks lie in \(M\), the other components have empty prescribed first-color boundary and no connection requirement. Each contributes the common positive factor
\[
T_B=\sum_{\partial F_B=\varnothing}2^{r(E(B)\setminus F_B)}.
\]
Consequently \(A_W\) and \(C_W\) are their corresponding counts on \(M\), multiplied by \(\prod_{B\ne M}T_B\). Sign questions therefore reduce to a connected graph containing all five physical labels.

A loop gives three independent choices in every charge count:
\[
\Delta_W=3\Delta_{W\setminus e}\qquad(e\text{ a loop}).
\tag{LK3}
\]
Equivalently, its contribution to either connected-coset sum is \(2+1=3\): leaving it in the complement contributes one cycle-rank factor two, while putting it in \(F\) contributes one.

Suppose a vertex \(v\) has degree two, is incident to two non-loop edges \(uv,vw\), and carries **none of the five physical occurrences**. Its charge is zero in every term of the table. The two nonzero edge values must agree, so replacing the two edges by one \(uw\) edge is a bijection of every flow set:
\[
\Delta_W=\Delta_{\operatorname{ser}_v W}.
\tag{LK4}
\]
The new edge can be a loop if \(u=w\). This operation preserves connectedness and cycle rank. It also preserves LK1: the removed vertex has even degree and no physical source occurrence. A degree-two vertex carrying two cancelling marked occurrences is not declared unmarked; its individual table charges can still be nonzero, and it must be retained.

## 3. Bridge contraction is a one-sided reduction

Let \(e=uv\) be a bridge of a connected \(W\), and let \(\pi:W\to W/e\) identify its endpoints. Transport every physical occurrence by \(\pi\), retaining repetitions.

**Bridge lemma.**
\[
A_W=A_{W/e},\qquad C_W\le C_{W/e},\qquad
\Delta_W\ge\Delta_{W/e}.
\tag{LK5}
\]

Remove \(e\) temporarily and call its two sides \(U,V\). For any edge subset, whether \(e\) belongs to it is the parity of its prescribed boundary on \(U\). An even \(F\) must therefore omit \(e\). Conversely, every even subset of the contracted graph lifts uniquely to an even subset of \(W\), with \(e\) omitted. For completeness, the boundary equation at the merged vertex does not lose an original-vertex constraint: summing the original boundary on either bridge side, where there is no other crossing edge, recovers the missing equation at its endpoint.

In the positive sum, \(e\) is thus present in the complement. Contracting that actual complement edge preserves its cycle rank and preserves four-mark connectivity in both directions. This proves the equality of the positive counts.

For the \(x\triangle y\) coset, \(e\) is forced to occur exactly when the bridge separates \(x\) and \(y\). The same boundary argument gives a bijection with the \(\pi x\triangle\pi y\) coset on \(W/e\). If \(e\notin F\), contraction again contracts an actual complement edge. If \(e\in F\), its endpoints lie in different complement components, because \(e\) was a bridge even before deleting other edges. Identifying those endpoints decreases both the vertex count and component count by one. In either case
\[
r(E\setminus F)=r(E(W/e)\setminus F').
\]
The weighted multiplicity is exactly preserved. Four-mark connectivity in the original complement implies the corresponding connectivity after identification, while the converse can fail when the deleted bridge is restored only through the identification. Summing these indicators proves the inequality for \(C_W\).

Compatibility LK1 is pushed forward under contraction, including when several labels merge. Bridge contraction does not change the cycle rank of the underlying connected graph.

The inequality can be strict. Let \(x=0,y=1,b=2,c=3,d=4\), add an unmarked center \(5\), and take
\[
E=\{50,02,51,53,54\}.
\]
Here \(A_W=1,C_W=0\). Contracting \(50\) makes the moved source the center of a four-leaf star, and gives \(A_{W/e}=C_{W/e}=1\). The exact checker also attaches a triangle at the center: both positive counts then become three, while the negative count increases from zero to three. Thus neither the sign direction nor the preservation of the cycle weight can be replaced by an equality assertion.

## 4. Positive elimination of parallel bundles

Take \(m\ge1\) parallel edges with distinct endpoints \(u,v\), and remove the whole bundle to obtain \(W_0\). Let \(W_1\) have just one edge between those endpoints and the same outside edges. Let \(W_c\) be obtained by identifying \(u,v\) in \(W_0\). All physical labels are pushed through that identification. Other parallel edges and loops are retained.

Let \(a_m\) be the number of assignments of nonzero \(\mathbb F_2^2\) values to the bundle with total value zero, and \(b_m\) the count with any one fixed nonzero total. Group symmetry makes the latter count independent of which nonzero value is prescribed. The recurrence obtained by appending one edge, or elementary character orthogonality, gives
\[
a_m=\frac{3^m+3(-1)^m}{4},\qquad
b_m=\frac{3^m-(-1)^m}{4}.
\tag{LK6}
\]
For example \(a_0=1,b_0=0\), and the recurrence is \(a_{m+1}=3b_m\), \(b_{m+1}=a_m+2b_m\), which verifies LK6 without an analytic continuation or a signed probability law.

For even \(m\), the bundle's distribution of its total value is one copy of the zero-value constraint plus \(b_m\) copies of the uniform counting function on the four group values. For odd \(m\), it is one copy of the nonzero-value constraint plus \(b_m-1\) copies of that uniform function. Allowing an unrestricted group value on an edge imposes exactly the merged-vertex charge equation; each outside assignment has one possible edge value when that equation holds. Therefore summing the bundle gives, charge by charge and then for their signed combination,
\[
\boxed{
\begin{aligned}
m\text{ even}:&\quad
\Delta_W=\Delta_{W_0}+\frac{3^m-1}{4}\Delta_{W_c},\\
m\text{ odd}:&\quad
\Delta_W=\Delta_{W_1}+\frac{3^m-3}{4}\Delta_{W_c}.
\end{aligned}}
\tag{LK7}
\]
All coefficients are nonnegative integers. For \(m=1\), the contraction coefficient is zero. There are no arbitrary unequal-color restrictions, and no purported positive Gibbs measure on the flow space.

The relevant graph in each noncontracted term is compatible: deleting an even bundle keeps the degree boundary, while replacing an odd bundle by one edge keeps it. The contracted term is compatible with the pushed-forward four occurrences. Loops newly created from outside edges satisfy LK3. Iterating LK7 and removing loops expresses the signed functional of every weak multigraph on at most \(n\) vertices as a nonnegative linear combination of compatible simple-graph functionals on at most \(n\) vertices. Each step either lowers the edge count without increasing the vertex count, or lowers the vertex count, so this procedure terminates.

This is a graph-uniform reduction of the general corner problem to simple graphs with physical coincidences. It does not assert the sign of the final simple-graph terms when their vertex count is unbounded.

## 5. Why cycle rank controls the size of the reduced graph

Start from the nontrivial connected case in Section 2. Contract all bridges. Remove loops using LK3, and repeatedly suppress unmarked degree-two vertices using LK4, removing any newly created loops. Bridge contraction gives a lower bound for the original \(\Delta\); the other steps give equality up to positive factors. The resulting graph is either a single vertex or a connected bridgeless loopless multigraph in which every unmarked vertex has degree at least four. The cycle rank never increases. Suppression of a degree-two vertex in a bridgeless graph leaves every remaining edge on a cycle, including a possible length-two cycle or loop, so no unexamined bridge case is introduced.

In the nontrivial reduced graph write \(r\) for its current cycle rank, \(o\) for its number of odd-degree vertices, \(b_*\) for its number of vertices of degree at least three, and \(d_2\) for its number of degree-two vertices. By LK1, each odd vertex uses at least one of the four occurrences \(y,b,c,d\), hence \(o\le4\). Every odd vertex has degree at least three; every even vertex counted by \(b_*\) has degree at least four. Euler's identity gives
\[
2r-2=\sum_{v}(\deg v-2)\ge 2b_*-o,
\qquad b_*\le r-1+\frac o2.
\tag{LK8}
\]

Every remaining degree-two vertex is marked. At most one such vertex can be accounted for solely by the occurrence \(x\). Any other degree-two marked vertex carries a positive even number of the four occurrences \(y,b,c,d\), hence at least two. After the odd vertices have consumed at least \(o\) occurrences, there are at most \(4-o\) left. Consequently
\[
d_2\le 1+\frac{4-o}{2}=3-\frac o2.
\tag{LK9}
\]
This bound allows \(x\) to coincide with any other label; overcounting that one possible vertex only weakens the upper bound. Combining LK8--LK9 gives the terminal-size estimate
\[
\boxed{\quad |V_{\rm reduced}|=b_*+d_2\le r+2.\quad}
\tag{LK10}
\]

An edgeless single-vertex graph has \(x=y=b=c=d\) and \(\Delta=0\), so it is already harmless. The bound applies after the actual physical coincidences from bridge contraction have been retained. Replacing the list of four occurrences by its XOR support in LK9 would erase the information needed to prove it.

In particular, cycle rank at most three reduces to at most five vertices. Thereafter parallel elimination never increases the vertex count, so Section 6 supplies a complete finite base. The bridge sign direction is exactly the needed one: a nonnegative contracted value gives a nonnegative original value.

## 6. Complete finite base on five vertices

Every graph on at most five vertices, with all five physical labels present as occurrences, can be embedded in a five-vertex graph by adding unmarked isolated vertices. Relabel its distinct marked vertices in order of their first occurrence in \((x,y,b,c,d)\). The resulting marked list is a restricted-growth string: its first entry is zero and every later entry is at most one plus the earlier maximum. There are exactly 52 such strings, the set partitions of five labelled occurrences. The remaining unmarked vertices may occupy the unused labels. Enumerating **all** simple graphs on the five vertices then covers every placement, including repeated moved sources and every coincidence among the three unchanged sources.

The complete graph has ten possible edges. For each of the 52 marked strings, the prescribed boundary in LK1 is an even set. The binary incidence map of \(K_5\) has rank four, so exactly \(2^{10-4}=64\) of its 1,024 edge subsets have that boundary. The complete base therefore has
\[
52\cdot64=3,328
\tag{LK11}
\]
cases. This includes disconnected graphs and isolated vertices; the enumeration does not discard them by a connectivity assumption.

The new [exact checker](../check/even_source_low_rank_batch17.py) computes each case twice:

1. An edge-by-edge convolution assigns one of the three nonzero group values to every edge and counts the complete vector boundary. The eight actual signed charge counts give \(\Delta\).
2. A separate subset enumeration runs through all first-color sets \(F\), computes their binary boundary, constructs the complementary graph with a disjoint-set algorithm, and adds the appropriate \(2^{r(E\setminus F)}\) connectivity weights in LK2.

The algorithms agree in every case. The output [complete certificate](../check/even_source_low_rank_batch17_result.json) stores every restricted-growth string and every one of its 64 graph masks, together with \(\Delta,A,C\). It is not a saved PASS flag or a histogram standing in for uncomputed cases. The global value table is:

| \(\Delta\) | Cases | \(\Delta\) | Cases | \(\Delta\) | Cases |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1774 | 2 | 731 | 4 | 250 |
| 6 | 286 | 8 | 51 | 10 | 97 |
| 12 | 3 | 14 | 76 | 18 | 12 |
| 20 | 3 | 22 | 12 | 24 | 4 |
| 26 | 3 | 28 | 3 | 30 | 13 |
| 38 | 6 | 54 | 4 |  |  |

There are 1,554 positive values, 1,774 zeros, and no negative values. All arithmetic, including the final signed sum, uses unbounded Python integers. Before this base is evaluated, the checker reconstructs the deliberately incompatible FC15 example with value \(-2\); thus an unsigned conversion or a counter operation that silently discards negative values cannot pass its preflight.

The checker additionally calibrates the exact reduction rules on the strict bridge examples, a series subdivision, one through three added loops, and odd/even parallel bundles with nonzero contraction terms. The main theorem depends on the analytic rules, not on their finite calibration. The complete final author execution exited zero and wrote the displayed result. It did not import or execute the old HC block checker or the old FC seven/eight-vertex screens. A separate post-freeze execution by the nonauthor reviewer is not pre-certified here.

It follows from the finite base and LK7 that every compatible weak multigraph on at most five vertices has \(\Delta\ge0\). Combining Sections 2--5 now proves:
\[
\boxed{\quad
r(W)\le3,\ \partial E(W)=y\triangle b\triangle c\triangle d
\quad\Longrightarrow\quad A_W\ge C_W.
\quad}
\tag{LK12}
\]
All physical marked coincidences, loops, parallel edges, unmarked tree attachments and arbitrary subdivisions are included. This is an exact finite certificate with a proved finite reduction, not a proof-assistant formalization.

## 7. The resulting all-coupling source Harnack theorem

Let \(H\) carry a finite zero-field ferromagnetic pair-interaction Ising model, with arbitrary finite \(J_e\ge0\), and set \(t_e=\tanh J_e\). As usual let \(Z_S(t)\) be the high-temperature sum with boundary \(S\), and let \(Q(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)\). The numerator of the desired difference is
\[
\begin{aligned}
P={}&Z_\varnothing^3[Q(y,b,c,d)-G_{xy}Q(x,b,c,d)]\\
={}&Z_\varnothing
 (Z_{yb}Z_{cd}+Z_{yc}Z_{bd}+Z_{yd}Z_{bc}-Z_\varnothing Z_{ybcd})\\
&-Z_{xy}
 (Z_{xb}Z_{cd}+Z_{xc}Z_{bd}+Z_{xd}Z_{bc}-Z_\varnothing Z_{xbcd}).
\end{aligned}
\tag{LK13}
\]
Each edge exponent is uniquely \(p_e+2q_e\), with both bits in \(\{0,1\}\). The exact multi-affine interpolation of each squared-variable polynomial is
\[
P(t)=\sum_{p,A}B_{p,A}\,t^p
       \prod_{e\in A}t_e^2\prod_{e\notin A}(1-t_e^2).
\tag{LK14}
\]
An incompatible parity group is zero. In a compatible group, contract the connected components of the actual strong set \(A\) and retain the weak edges \(p\setminus A\), including all loops and parallel edges created by contraction. FC8 gives
\[
B_{p,A}=4^{r(A)}\Delta_W,\qquad
r(W)=r(p\cup A)-r(A)\le r(H).
\tag{LK15}
\]
The rank identity counts isolated vertices on the original graph and then its strong components as vertices of the quotient. More explicitly,
\(k(W)=k(p\cup A)\), \(|V(W)|=k(A)\), and
\(|E(W)|=|p\setminus A|\); substitution proves the equality. Deleting edges from \(H\) cannot increase the cycle-space dimension, so \(r(p\cup A)\le r(H)\). This supplies the required comparison for every corner, not only for the square-free one.

If \(r(H)\le3\), LK12 therefore makes every \(B_{p,A}\) nonnegative. All basis weights in LK14 are nonnegative on \(0\le t_e<1\), and \(Z_\varnothing>0\). We obtain the new finite theorem:
\[
\boxed{\qquad
Q(y,b,c,d)\ge G_{xy}Q(x,b,c,d)
\quad\text{on every finite }H\text{ with }r(H)\le3.
\qquad}
\tag{LK16}
\]
There is no bound on the number of vertices, no assumption of equal couplings, and no omission of physical marked coincidences. Zero couplings are allowed. The same proof covers components of cycle rank at most three separately.

The previously established one-vertex joining theorem, [HC §3](even-source-harnack-blocks-batch15.md), and its [complete review](review-even-source-harnack-blocks-batch15.md) were freshly read. Using that already proved interface, graphs assembled by one-vertex joins of the new rank-at-most-three pieces are also Harnack-valid. This extends the admissible blocks to arbitrary subdivisions of theta and cycle-rank-three graphs, with marks anywhere in those subdivisions. The joining corollary is about the physical Harnack inequality; it does not claim that our rank-three proof alone certifies every separate corner after an arbitrary number of joins.

The reduction also localizes a possible counterexample to the general corner conjecture. If any compatible multigraph had \(\Delta<0\), component reduction, the bridge inequality, series suppression, and a negative term from the positive expansion LK7 would eventually give a connected, bridgeless, loopless simple counterexample with no unmarked degree-two vertex. The finite base forces it to have at least six vertices, and LK10 then forces cycle rank at least four. The reduction has not proved that such a graph exists.

## 8. An analytic cactus product formula

There is a separate sign proof for a compatible cactus weak graph, even with arbitrarily many cycles. Work first in its connected case. A cactus here has edge or cycle blocks, including a loop or a pair of parallel edges as a cycle block. For a cycle block \(B\), let \(\pi_B(z)\) be the unique attachment vertex on \(B\) seen from \(z\) in the block tree; it is \(z\) itself when \(z\in B\). Put
\[
a_B=\mathbf1_{\{\pi_B(y),\pi_B(b),\pi_B(c),\pi_B(d)\}
                    \text{ is a singleton}}.
\]
An even first-color set is an arbitrary union of whole cycle blocks and contains no bridges. Leaving a cycle in the complement contributes rank weight two; deleting its whole edge set contributes weight one and is allowed by the positive connectivity condition exactly when \(a_B=1\). Thus \(A_W=\prod_B(2+a_B)\).

To describe \(C_W\), fix a simple \(x\)-to-\(y\) path. On every bridge it traverses, the first color is forced to occupy that bridge. Let \(\varepsilon\) be one if deletion of those bridges leaves \(x,b,c,d\) in the same bridge-side component, and zero otherwise. On each cycle block along the block-tree route from \(x\) to \(y\), the first color uses one of its two terminal arcs; the complement retains the other arc and has no cycle-rank factor from that block. Let \(n_B\in\{0,1,2\}\) count the retained arcs containing all of \(\pi_B(x),\pi_B(b),\pi_B(c),\pi_B(d)\). A loop is never on this route.

For a cycle block outside the route, \(\pi_B(x)=\pi_B(y)\), so its \(C\) factor is the same \(2+a_B\) as in \(A\). The independent cycle choices and the block-tree connectivity criterion therefore give the exact formulas
\[
\boxed{
\begin{aligned}
A_W&=\prod_B(2+a_B),\\
C_W&=\varepsilon
 \prod_{B\text{ outside the }x\text{--}y\text{ route}}(2+a_B)
 \prod_{B\text{ on the route}}n_B
\ \le A_W.
\end{aligned}}
\tag{LK17}
\]
Indeed \(n_B\le2\le2+a_B\), and \(0\le\varepsilon\le1\). Empty routes, \(x=y\), arbitrary repeated marks and loops are included. The disconnected reduction in Section 2 completes all cactus weak graphs.

This is a corner certificate for the actual weak cactus, with a global allocation of its two cosets. The old HC theorem already proved physical Harnack on cactus Ising graphs by a different analytic mechanism; it is not counted again as a newly proved physical graph class. The theta capacity obstruction FC §5.3 lies outside the cactus hypothesis, and remains a valid failure of the naive path-removal injection. Our low-rank theorem handles that theta graph through the general reductions and finite base rather than repairing the failed injection.

## 9. Cross-scale boundary, peer intake, and source depth

The mathematical statements above concern finite zero-field ferromagnetic graphs. They do not justify replacing the exterior of a critical lattice block by arbitrary pair couplings on a low-rank graph. In particular, a cube with its full ambient critical environment need not have the finite interaction structure covered by LK16.

On an actual Harnack-valid graph, the original two-current connection probability retains its old normalization
\[
p_{ab\mid cd}=\frac{Q(a,b,c,d)}{2G_{ab}G_{cd}},
\qquad
p_{yb\mid cd}\ge G_{xy}^{\,2}p_{xb\mid cd}
\tag{LK18}
\]
when the denominators are positive. The factor is the already proved HC16 consequence of Harnack and \(G_{xb}\ge G_{xy}G_{yb}\). The exact square-necklace example HC17--HC18 makes it sharp even on graphs with arbitrarily many genuine cycles. Both that example and the complete HC review were freshly read; this batch does not present the same sharpness example as new evidence. The new rank theorem does not remove the loss from a macroscopic chain of source moves.

The peer checkpoint is main \(49750f735354bbf8060266fbb64bbda159d47dee\), tree \(e9f07d21b10bb536e9bd32f2b5fc0c6282f28ca4\). At its exact blobs I read the following complete objects:

* Defect unit's [homogeneous physical color transport](../../critical-3d-ising-conformal-limit-defect/work/homogeneous-physical-color-transport.md), its [primary review](../../critical-3d-ising-conformal-limit-defect/msg/homogeneous-physical-color-transport-review.md), and its [second review](../../critical-3d-ising-conformal-limit-defect/msg/homogeneous-physical-color-transport-second-review.md). The actual two-replica spin coupling, majority choice of cluster signs, and finite-source entropy telescope retain both physical spin laws. At fixed depth, the transverse estimate remains logarithmic, and its full growing-depth tail is unproved. Its free-color FK coupling is not a coupling of the nonzero charged flow counts in LK2 or a new transfer law for the original pair-pair currents.
* Defect unit's [separating-cut nonmonotonicity manuscript](../../critical-3d-ising-conformal-limit-defect/msg/pair-cut-response-nonmonotonicity.md) and its [complete review](../../critical-3d-ising-conformal-limit-defect/msg/pair-cut-response-nonmonotonicity-review.md). Their exact punctured-cube star formula retains the partition denominator and shows that the tangent pair and three-leg response can increase under cooling, even for the stated finite cubic graph, uniform critical initial couplings and source-excluding separating cut. This blocks a coefficient-one structure-only cooling shortcut; it does not refute a theorem for the actual infinite critical collar.

Those full reads supplied scope and failure information, not hidden premises of LK3--LK17. The primary proofs of the peers' adopted allocation FKG, canonical-state stability, infrared estimate, GKS and pairing inequalities were not newly re-audited here. The canonical combined pair-current bridge paper and parity-source information-transfer paper were identified in the fixed tree but were not fetched or adopted. There is no new external-primary theorem in the finite algebra above.

The local AGENTS guide and complete original problem were freshly read; AGENTS2 was not read. The complete FC main, FC review and Python driver, and complete HC main and HC review were read. The old C++ screen and old saved large-screen outputs were not freshly read or rerun. Earlier arithmetic repair information was read in the complete FC proof and review and motivated the permanent negative preflight in the new checker.

The actual source hashes, fixed-commit links, read depths, scratch probe transcription, final author execution and frozen artifact identities are preserved in the flow17 source ledger for the batch source index. All new work is confined to this unit's batch-17 files and scratch records; no old proof, navigation file, other unit, shared rule, Git ref or Forum message was changed by this author.

The next unresolved combinatorial question is the sign on the reduced simple cores of cycle rank at least four. Advancing the original critical objective additionally requires a law-correct original mean or cross-scale mechanism whose normalized gain survives the losses in LK18. This manuscript supplies neither a positive Binder limit nor the fixed pure-power, full-real-mesh, all-moment and Möbius conclusions in the original problem.
