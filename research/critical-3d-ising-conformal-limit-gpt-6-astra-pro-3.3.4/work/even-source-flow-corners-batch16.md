# Exact flow and connected-coset reductions for source Harnack

2026-10-08 UTC. Ising 3.3.4, batch 16. Author: fusion16. This manuscript proves two finite combinatorial identities, a forest-corner consequence, and exact obstructions to three stronger proof shortcuts. It does **not** prove the general source Harnack inequality. The additional complete finite screens test only a specified family of square-free coefficients, not all couplings of a seven- or eight-spin Ising model. Author freeze; independent review remains separate.

The unreviewed continuation after [HC](even-source-harnack-blocks-batch15.md) proposed the first flow reduction. Here it is derived from the three binary replicas with all parity, contraction, loop and marked-coincidence details. The second, connected-coset identity and the explicit failed-injection example are new in this batch. The earlier exploratory record is provenance, not an adopted proof.

## 1. The finite question and its exact numerator

Let \(H=(V,E)\) be a finite zero-field pair-interaction Ising graph with finite \(J_e\ge0\), and put \(t_e=\tanh J_e\). Source sets use symmetric difference, while the five physical labels \(x,y,b,c,d\) remain a list and may coincide. Write
\[
 Z_S(t)=\sum_{F\subseteq E:\,\partial F=S}\prod_{e\in F}t_e,\qquad
 G_{uv}=Z_{u\triangle v}/Z_\varnothing,
 \quad Q(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d).
 \tag{FC1}
\]
The prospective inequality is \(D=Q(y,b,c,d)-G_{xy}Q(x,b,c,d)\ge0\). Direct substitution into the four-spin cumulant gives the already established HC numerator
\[
\begin{aligned}
P=Z_\varnothing^3D={}&
Z_\varnothing(Z_{yb}Z_{cd}+Z_{yc}Z_{bd}+Z_{yd}Z_{bc}-Z_\varnothing Z_{ybcd})\\
&-Z_{xy}(Z_{xb}Z_{cd}+Z_{xc}Z_{bd}+Z_{xd}Z_{bc}-Z_\varnothing Z_{xbcd}).
\end{aligned}
\tag{FC2}
\]
Each edge exponent lies between zero and three. Its unique decomposition into \(p_e+2q_e\), with \(p_e,q_e\in\{0,1\}\), yields
\[
 P(t)=\sum_p t^pH_p(t^2),\qquad
 B_{p,A}=H_p(\mathbf1_A)=\sum_{q\subseteq A}c_{p,q},
 \quad H_p(s)=\sum_qc_{p,q}s^q .
 \tag{FC3}
\]
The \(H_p\) are multi-affine. Consequently
\[
 P(t)=\sum_{p,A}B_{p,A}\,t^p
       \prod_{e\in A}t_e^2\prod_{e\notin A}(1-t_e^2).
 \tag{FC4}
\]
Thus nonnegativity of every \(B_{p,A}\) is a sufficient finite certificate for \(D\ge0\). It is stronger than nonnegativity of \(P\) on the physical cube. HC proved this certificate on three finite blocks, together with an independent analytic cactus theorem; no general coefficient sign was supplied there.

For all eight terms of FC2, the symmetric difference of the three replica source sets is the marked boundary \(y\triangle b\triangle c\triangle d\). Hence
\[
 \partial p\ne y\triangle b\triangle c\triangle d
 \quad\Longrightarrow\quad H_p\equiv0.
 \tag{FC5}
\]
Every later corner statement assumes the compatible boundary in FC5.

## 2. A complete nowhere-zero flow identity

Let \(K=\mathbb F_2^2\), and identify its three nonzero elements with
\(v_1=(1,0),v_2=(0,1),v_3=(1,1)\). Think of a monomial in one term of FC2 as a three-color occupation of each edge: color \(j\) is present exactly when that edge belongs to the \(j\)-th high-temperature subset.

At a fixed parity group and corner, an edge of \(A\) admits the four color subsets of cardinality parity \(p_e\). An edge of \(p\setminus A\) admits exactly one color. An edge outside \(p\cup A\) is empty. The map sending a color subset to the sum of its \(v_j\)'s is a bijection from each fixed-parity collection of four subsets onto \(K\): its kernel on \(\mathbb F_2^3\) is \(\{000,111\}\), whose two elements have opposite cardinality parity.

Contract each connected component of \((V,A)\), including isolated vertices. Let \(\pi:V\to\bar V\) denote that contraction. The **weak graph** \(W\) consists of the edges in \(p\setminus A\), with their endpoints mapped by \(\pi\). Edges remain individually labelled; parallel edges and loops are retained. Put
\[
 r(A)=|A|-|V|+k(A).
 \tag{FC6}
\]
For a \(K\)-valued charge \(q\) on \(\bar V\), let \(N_W(q)\) count assignments of a nonzero \(K\)-value to every edge of \(W\), with incident values summing to \(q\) at each vertex. A loop has zero boundary and three independent choices.

For an ordered triple \((S_1,S_2,S_3)\), its contracted charge is
\[
 q_S(C)=\sum_{j=1}^3v_j\,|S_j\cap C|\pmod2.
 \tag{FC7}
\]
Repeated physical insertions cancel only when forming the sets \(S_j\). Equivalently, the formula can sum the physical occurrences modulo two. The eight triples and their signs are:

| \(j\) | \(\varepsilon_j\) | \(S_1\) | \(S_2\) | \(S_3\) |
| --- | ---: | --- | --- | --- |
| 1 | \(+1\) | \(\varnothing\) | \(yb\) | \(cd\) |
| 2 | \(+1\) | \(\varnothing\) | \(yc\) | \(bd\) |
| 3 | \(+1\) | \(\varnothing\) | \(yd\) | \(bc\) |
| 4 | \(-1\) | \(\varnothing\) | \(\varnothing\) | \(ybcd\) |
| 5 | \(-1\) | \(xy\) | \(xb\) | \(cd\) |
| 6 | \(-1\) | \(xy\) | \(xc\) | \(bd\) |
| 7 | \(-1\) | \(xy\) | \(xd\) | \(bc\) |
| 8 | \(+1\) | \(xy\) | \(\varnothing\) | \(xbcd\) |

**Corner identity.** For every finite \(H,p,A\) in the stated compatible scope,
\[
 \boxed{\quad
 B_{p,A}=4^{r(A)}\,\Delta_W,\qquad
 \Delta_W=\sum_{j=1}^8\varepsilon_jN_W(q_{S_j}).
 \quad}
 \tag{FC8}
\]

To prove this, fix all weak nonzero edge values. Their boundary determines the remaining charge required on the strong edges \(A\). A solution on a connected strong component exists exactly when its total required charge is zero. These component conditions are precisely the prescribed weak-graph boundary in FC7. If consistent, each of the two binary coordinates has an affine solution space of dimension \(r(A)\), giving exactly \(4^{r(A)}\) completions.

It remains to check that vector boundary and total edge parity recover all three individual replica boundaries. Their possible discrepancy at a vertex lies in the kernel \(\{000,111\}\); the total-parity condition FC5 rules out \(111\). Thus all three source constraints hold, with no extra factor or missing condition. The edgewise fixed-parity bijection then recovers exactly one allowed color subset on every strong edge. Summation over the eight terms proves FC8.

This argument includes a strong component containing several physical marks, a strong cycle, weak loops created by contraction, and any original marked coincidences. There is no planarity assumption and no positive Gibbs interpretation of the flow count.

## 3. Reduction to two connected binary-coset sums

In this section write \(x,y,b,c,d\) for the contracted physical labels, allowing coincidences. The weak graph satisfies
\[
 \partial E(W)=y\triangle b\triangle c\triangle d.
 \tag{FC9}
\]
For an edge subset \(R\subseteq E(W)\), let \(r(R)=|R|-|\bar V|+k(R)\), with all isolated vertices retained in the component count. Write \(\mathcal J_R(a,b,c,d)\) for the event that those four **physical occurrences** lie in one connected component of \((\bar V,R)\).

Define two nonnegative integers
\[
\begin{aligned}
A_W&=\sum_{\substack{F\subseteq E(W)\\\partial F=\varnothing}}
       2^{r(E\setminus F)}\,\mathbf1_{\mathcal J_{E\setminus F}(y,b,c,d)},\\
C_W&=\sum_{\substack{F\subseteq E(W)\\\partial F=x\triangle y}}
       2^{r(E\setminus F)}\,\mathbf1_{\mathcal J_{E\setminus F}(x,b,c,d)} .
\end{aligned}
\tag{FC10}
\]
The letter \(C_W\) here is a finite integer count, not a component or an FH stopping cost.

**Connected-coset identity.**
\[
 \boxed{\qquad \Delta_W=2(A_W-C_W).\qquad}
 \tag{FC11}
\]

For a proof, identify each weak nonzero value with its unique color \(1,2,3\), and fix the first-color subset \(F\). Put \(R=E(W)\setminus F\). Its remaining edges must receive color 2 or 3. A prescribed color-2 boundary \(S\) has exactly \(2^{r(R)}\) such assignments if every connected component of \(R\) contains an even number of occurrences from \(S\), and has none otherwise. This is the ordinary binary incidence-map coset count, including loops.

For the first four terms in the table, \(\partial F=\varnothing\) and \(\partial R=y\triangle b\triangle c\triangle d\). Every component of \(R\) therefore contains an even number of the four physical occurrences. The component containing the occurrence \(y\) contains either one or three of its three partners \(b,c,d\). A source pair \(yb\), \(yc\), or \(yd\) is feasible precisely when that partner belongs to the same component as \(y\). Thus the number of feasible positive pair terms is one if the four occurrences are split and three if all are connected. The empty color-2 source in term 4 is always feasible. Their signed count is exactly
\[
 2\,2^{r(R)}\mathbf1_{\mathcal J_R(y,b,c,d)}.
 \tag{FC12}
\]
This reasoning counts physical occurrences before reducing modulo two, so it also covers every coincidence.

For the last four terms, \(\partial F=x\triangle y\), hence \(\partial R=x\triangle b\triangle c\triangle d\). The same argument, with three negative pair terms and the positive empty-source term, gives
\[
 -2\,2^{r(R)}\mathbf1_{\mathcal J_R(x,b,c,d)}.
 \tag{FC13}
\]
Summing over \(F\) proves FC11. In particular \(x=y\) makes the two sums identical. No inequality has been used in this reduction.

Equations FC8 and FC11 concentrate the general certificate question into the precise comparison \(A_W\ge C_W\). The first-color source changes from empty to \(x\triangle y\); simultaneously the marked point whose connection is required changes from \(y\) to \(x\). Standard two-color switching only counts unrestricted affine fibers and does not by itself compare these two connected fibers.

## 4. A proved forest-corner consequence

If the weak graph \(W\) is a forest, then
\[
 \boxed{\quad \Delta_W\in\{0,2\},\qquad B_{p,A}\in\{0,\,2\cdot4^{r(A)}\}.\quad}
 \tag{FC14}
\]
Indeed the only even subset \(F\) of a forest is empty, so \(A_W\) is a zero-one connection indicator. If \(x\ne y\) and they are disconnected, the second sum has no term. If they are connected, its only possible subset is their unique path \(P\); \(C_W\) is again zero or one. Whenever \(C_W=1\), the graph \(W\setminus P\) connects \(x,b,c,d\). Restoring \(P\) connects \(y\) to that same component, and \(A_W=1\). If \(x=y\), the sums coincide. This proves FC14 for all marked coincidences.

The conclusion applies to an individual corner whenever its actual weak contraction is a forest, even if the original strong components have cycles. It does not assert that all corners of an arbitrary cyclic original graph have this geometry.

## 5. Three exact failed shortcuts

### 5.1. The degree-boundary condition cannot be removed

Take five distinct marked vertices and
\[
 E(W)=\{xd,yb,yc\}.
 \tag{FC15}
\]
Its odd boundary is \(x\triangle b\triangle c\triangle d\), not the boundary in FC9. Direct enumeration of the three independently colored edges gives the eight **signed** counts
\[
 (0,0,0,0,-1,-1,0,0),\qquad \Delta_W=-2.
 \tag{FC16}
\]
For instance term 5 forces the edge colors on \(xd,yb,yc\) to be \(3,2,3\); term 6 similarly has one coloring. Every other term is inconsistent. Thus there is no universal nonnegative eight-charge inequality without FC9. This graph is deliberately outside the corner scope and is not an Ising Harnack counterexample.

### 5.2. Arbitrary unequal-color restrictions destroy the sign

Now use six distinct vertices \(x,y,b,c,d,v\) and
\[
 E(W)=\{xv,vy,xb,cd\},\qquad
 \operatorname{color}(xv)\ne\operatorname{color}(xb),\quad
 \operatorname{color}(xb)\ne\operatorname{color}(cd).
 \tag{FC17}
\]
Here FC9 holds. At the unmarked degree-two vertex \(v\), the edges \(xv,vy\) must have the same color. In edge order \(xv,vy,xb,cd\), the eight-term unconditioned signed counts are
\((1,0,0,-1,-1,0,0,1)\), summing to zero. After the two restrictions, the only surviving contribution is term 5, with coloring \((1,1,2,3)\). Therefore the restricted sum is \(-1\).

Neither restricted edge pair contains a direct \(xy\) edge or a loop; indeed this graph has neither. Thus simply forbidding those edges in the proposed restrictions would not rescue this stronger assertion for our eight-term functional. The example blocks a proposed induction that repeatedly conditions arbitrary edge pairs to have different colors and assumes each resulting signed subproblem is nonnegative. The unrestricted graph is a forest and satisfies FC14. No physical Ising inequality is refuted.

### 5.3. Removing a first-color path is not a weighted injection

Take three internally edge-disjoint paths \(P_1=xy\), \(P_2=xuy\), \(P_3=xvy\), and attach the three leaf edges \(xb,xc,xd\). The resulting graph has seven vertices, eight edges and the correct odd boundary.

The even first-color sets are empty and the three pairwise unions \(P_i\cup P_j\). All their complements connect \(y,b,c,d\). The empty set has complement cycle rank two and weight four; the three other sets each have weight one. Hence \(A_W=7\).

The first-color sets with boundary \(xy\) are \(P_1,P_2,P_3\), and \(P_1\cup P_2\cup P_3\). Their complements connect \(x,b,c,d\). The first three have rank one and weight two each; the last has weight one. Thus \(C_W=7\) and \(\Delta_W=0\).

For each of the three single-path first-color configurations, removing its \(xy\) path sends it to the **same empty first-color set**. Their combined input weight is \(6\), while that output has weight \(4\). Although adding the removed path to the complement preserves the needed connection and does not decrease its cycle rank, those pointwise facts do not provide an injection, even when the binary-coset multiplicity is included. A different global allocation would be needed.

## 6. Exact calibration and the bounded finite screens

The [Python driver](../check/even_source_flow_corners_batch16.py) implements the three-replica high-temperature numerator using tuples of exponents, separately implements \(K\)-flow dictionary convolution, and independently sums the two binary-coset expressions. All three evaluations agree on **928 complete parity/corner instances** over six fixtures. The fixtures include strong cycles, weak loops, merged marks, \(x=b\), \(y=b\), repeated unchanged marks, and \(x=y\). The driver additionally reconstructs every count in FC15–FC17 and the seven-vertex failed-injection example.

The companion [C++ counter](../check/even_source_flow_corners_batch16.cpp) evaluates \(\Delta_W\) for simple weak graphs by exact character orthogonality:
\[
 N_W(q)=4^{-(n-1)}
 \sum_{\substack{s:\,V(W)\to K\\s_{n-1}=0}}
 (-1)^{\sum_v s_v\cdot q_v}
 \prod_{uv\in E(W)}
 \begin{cases}3,&s_u=s_v,\\-1,&s_u\ne s_v.\end{cases}
 \tag{FC18}
\]
All charges in the table sum to zero, so fixing one vertex's character divides out the four global translations and gives the displayed normalization, also on disconnected graphs. A loop would contribute three, though the large screen uses simple graphs only. The local factor \(-1\) is why this Fourier expression is not an ordinary positive-weight four-state Gibbs model.

For each \(n=7,8\), the first five vertices are \(x,y,b,c,d\). Choose the edges among the first \(n-1\) vertices arbitrarily, then determine every edge to the last vertex by the required degree parity FC9. The last vertex's parity follows because the target odd boundary has even size. This enumerates each compatible simple graph exactly once, giving \(2^{(n-1)(n-2)/2}\) graphs.

| Vertices | Compatible simple weak graphs | Positive \(\Delta_W\) | Zero | Negative | Maximum |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7 | 32,768 | 30,972 | 1,796 | 0 | 28,836 |
| 8 | 2,097,152 | 2,047,760 | 49,392 | 0 | 5,227,902 |

The algorithm sums the character signs of the eight charges before grouping states by their equal-spin edge masks. It uses signed 64-bit integers throughout the normalization. For \(n\le8\), every absolute intermediate character sum is bounded by
\(8\cdot4^7\cdot3^{28}<2^{63}\), so no overflow occurs. Before each large run it verifies an exact negative count, an exact positive count and a zero count. The saved [result](../check/even_source_flow_corners_batch16_result.json) contains complete fixture records and a digest of each fully computed ordered histogram; the checker reconstructs all histogram entries and every graph count before producing the digest.

These screens concern **only** the square-free coefficient \(p=E(W),A=\varnothing\), with five distinct fixed labels and simple weak graphs. They do not check all corners on \(K_7\) or \(K_8\), contracted marked coincidences on those larger graphs, or arbitrary weak multigraphs. They therefore add evidence for the precise \(A_W\ge C_W\) conjecture without proving a seven- or eight-spin all-coupling Harnack theorem. The forest theorem and both identities are analytic and do not depend on these large screens.

### Author-side checker repair

During this batch's author audit, an initial scratch C++ version used an unsigned denominator in its final division. A negative numerator could consequently be converted to a large positive integer. Its results were not adopted. The exact old source and outputs were preserved; the denominator was changed to a signed integer, and both full screens were rerun. The numerical histograms happened to agree, but only the corrected calculation is evidence. A permanent negative-count calibration was then added, and the final complete driver was executed with the corrected counter. A later output-only change replaces the full printed histograms with their exact digests; the final driver was executed again after that change. The version ledger preserves these distinct actions rather than calling the original scratch run a valid negative search.

## 7. Fresh peer intake and precise source scope

The fixed repository checkpoint is main dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa, tree eac6d49022d2d148ba8cfea6e1bade0cf8bce6c2. At those exact blobs I fully read 3.3.2's pointwise-field-covariance-obstruction manuscript and its entire joint review, and 3.3.3's pointwise-fourth-deficit-and-collision-occupation manuscript and its entire review. Their effects on this problem are different:

* PG disproves a uniform pointwise comparison between a finite-field **difference of covariance matrices** and its zero-field deletion loss. Its bad fields have mixed signs, and the actual escort probability is separately paid. It is not a counterexample to the positive-field EH8 inequality equivalent to source Harnack.
* OI proves \(q_R(z)/D_R\le C_fR^{-3}\) globally, with a matching lower bound in a buffered positive core, for the three-source contraction of the fourth kernel in the original infinite critical state. It uses positive-cone contraction and integer translation averaging. It does not compare arbitrary five fixed sources, and the collision-conditioned conclusions retain their original \(\delta_R\) when unconditioned.

The full local HC author and native15 review were freshly read; the old block checker was not rerun. The earlier EH audit was freshly read through its positive-field reduction, exact Lebowitz bound and first star example; scale-transfer was freshly read through its finite transport and source-star sections. Those already reviewed spin inequalities are context, not hidden hypotheses of the elementary FC8–FC17 proofs.

A bounded primary-source screen read Lebowitz's 1974 paper through its six-page OCR, with formulas missing in that OCR; screenshot calls returned reference markers, so no new visual formula audit is claimed. The needed exact older formulas remain credited to the already reviewed EH source. Camia–Jiang–Newman, arXiv:2207.12247v2, was freshly read at parsed lines 30–390: finite zero-field hypotheses, Theorem 1, current representation, derivative partition functional and the first graph-reduction argument. The rest of its special-graph proof and final proof were not read in this batch. Its graph-reduction strategy motivated a test of the analogous unequal-color induction, but its derivative functional is not FC2; no theorem or unexamined extension from that paper is used to assert our sign. The exact FC17 counterexample concerns only the stronger auxiliary statement formulated here.

All repository identities, actual ranges, retained exploratory sources and checker repairs are recorded in the batch source ledger. No other unit, old frozen proof, shared rule, Git ref or Forum message was modified by this author.

## 8. Remaining proof task and original-model boundary

The new exact continuation target is
\[
 \boxed{\quad
 A_W\stackrel{?}{\ge}C_W
 \quad\text{for every finite labelled multigraph satisfying FC9,
 with all physical marked coincidences retained.}\quad}
 \tag{FC19}
\]
A positive answer would prove every compatible corner coefficient nonnegative via FC8 and FC11, and hence general finite source Harnack via FC4. A negative answer would refute that sufficient certificate mechanism; it would not automatically refute physical Harnack, because other parity groups and corners can compensate in FC4.

Even a general source Harnack theorem would still give the already identified normalized transport factor \(G_{xy}^2\), whose losses may accumulate. No positive original-law cross-scale average, nonvanishing normalized fourth amplitude, pure-power full-sequence limit, or Möbius covariance follows from the present finite reductions. No two-dimensional topological or continuum OPE input is used.
