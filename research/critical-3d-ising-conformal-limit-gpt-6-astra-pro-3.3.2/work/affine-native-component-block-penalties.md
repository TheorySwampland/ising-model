# Affine block connectivity and the gap from total parity to native mass

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New author-side research note by branch_energy_audit. Root requested the original pair-plus-vacuum to individual-native comparison, asked that the actual weights and repeated marks be explicit, and suggested looking for a quantitative block/cycle-space gate instead of a uniform supportwise density. After receiving the preliminary block-factorization and cactus calculation, root supplied the stronger single-block ladder construction and its initial-run calculation in Section 4.1; branch_energy_audit independently reconstructed it, its original-law weights and its repeated-mark version. These are substantive author-side contributions, not an independent review. The finite affine law is the standard labelled-current coloring count, already used in this unit's PB and the second unit's pairing work. No novelty is claimed for that count or for the cycle-space direct-sum fact. The proposed contributions here are their full block connectivity composition in this law, the explicit bridgeless and single-block cubic fiber obstructions, and the precise annealed low-penalty mass criterion. Independent review is pending. The pending-review statement records the original author freeze. The full argument has since received a complete [non-author review](review-affine-native-component-block-penalties.md), with its exact original review preserved before the later canonical-binding appendix. Prior author and input roles remain unchanged.

## 1. Original law and what is being compared

Let H be a finite simple loopless graph, with free boundary, zero field and finite nonnegative couplings J_e. Write w(n)=product_e J_e^(n_e)/n_e!, Z_0(H)=sum_{boundary n=empty}w(n), and G_H(a,b)=Z_{a triangle b}(H)/Z_0(H). Fix f>=0, not identically zero, and V_f=sum_{a,b}f_af_bG_H(a,b)>0. The ORIGINAL pair-source-plus-vacuum law is
\[
 Q_{f,H}(a,b,n_1,n_2)
 =\frac{f_af_b}{V_fZ_0(H)^2}w(n_1)w(n_2)
   {\bf1}_{\{\partial n_1=a\triangle b,\ \partial n_2=\varnothing\}}.
 \tag{AF1}
\]
This is the ordered endpoint law f_af_bG_H(a,b)/V_f followed by the actual independent currents. Zero-weight choices are omitted; no division by a vanishing correlation is needed in AF1.

Let k=n_1+n_2 and K be the full positive-support component of a. The physical root a is retained for a=b. Put eta=odd(n_1), B=odd(k), and
\[
 S=C_a(\eta),\qquad
 N_g=\sum_{z\in S}g_z,\quad
 M_g=\sum_{z\in K}g_z,\quad
 O_g=\sum_{\substack{z\in K\\z\text{ incident to }B}}g_z
 \quad(g\ge0).
 \tag{AF2}
\]
The native object is S, including the isolated root if eta has no incident edge. It is not K, the total odd component, the union of both odd graphs, or the component of a in the second color. Always N_g<=M_g and O_g<=M_g; neither N_g<=O_g nor O_g<=N_g is asserted.

PQ proves large total-odd mass under this exact Q law, using the retained WC mass lower tail and a no-joining exploration. It leaves an additional vacuum present. The present question is whether its conclusion can inform N_g without changing this law.

## 2. Exact conditional parity and full integer weights

First fix a,b and the entire finite total current k with positive AF1 weight. Set E_+={e:k_e>0}. For any prescribed first parity eta subset E_+, each positive edge satisfies
\[
 \sum_{\substack{0\le j\le k_e\\j\equiv\eta_e\ (2)}}
       {k_e\choose j}=2^{k_e-1}.
\]
These equal edge factors show that eta is uniform over the affine class
\[
 \Omega_{a,b}(E_+)=
 \{\eta\subset E_+:\partial\eta=a\triangle b\}.
 \tag{AF3}
\]
Its cardinality, when compatible, is 2^{|E_+|-|V(H)|+c(E_+)}, where c includes isolated vertices. Compatibility follows automatically from boundary k=a triangle b: a and b lie in the same support component if distinct. A spanning forest solves the incidence equations and the nonforest edges are the free binary coordinates. For a=b the class is the even cycle space, with no source root deleted.

Given eta, the integer allocations on different positive edges are independent binomial(k_e,1/2) variables restricted to that parity; their normalized probabilities are binomial(k_e,j)/2^{k_e-1}. The second parity is EXACTLY eta triangle B. It is not an independent second uniform parity. This kernel reconstructs the original colored law conditional on k.

The same statements hold after conditioning only on the complete rooted total record (a,b,K,k|_{E(K)}), including every zero edge within K and every zero crossing edge. Exterior color sums factor as Z_0(H\setminus K)^2. For connected K the probability of this complete record is exactly
\[
 \frac{f_af_bZ_0(H\setminus K)^2}{V_fZ_0(H)^2}
 \left(\prod_{e\in E(K)}\frac{J_e^{k_e}}{k_e!}\right)
 2^{\sum_e k_e-|K|+1}.
 \tag{AF4}
\]
Here positive k edges connect all of K, boundary k=a triangle b, and the empty product convention includes K={a} when a=b. Zero crossing counts are already imposed. The power in AF4 follows by multiplying 2^{sum k-|E_+|} by the affine-class cardinality 2^{|E_+|-|K|+1}. Summing over the exterior yields precisely the original V_f normalization, not a collision normalization.

Consequently the conditional first-native law depends on the marked support graph (K,E_+) and (a,b), but not on the positive count sizes or on B beyond compatibility. Define
\[
 q_K^{a,b}(z)
 =\frac{|\{\eta\in\Omega_{a,b}(E_+):a\leftrightarrow z
                                      \text{ in }\eta\}|}
        {2^{|E_+|-|K|+1}},\qquad
 X_g(a,b,K)=\sum_{z\in K}g_zq_K^{a,b}(z).
 \tag{AF5}
\]
Reflexive connectivity gives q(a)=1, and q(b)=1 for distinct endpoints. The physical root convention covers a=b. Here K in q and X denotes its full positive EDGE graph, not merely its vertex set. Since every compatible total-count fiber on that same edge graph has the same uniform first-parity law, mixing those fibers proves the same law conditional only on (a,b,K as a marked positive edge graph). More precisely, conditional on (a,b,the complete positive EDGE graph K), the first odd graph on K is independent of the internal total counts, and hence independent of B restricted to K. This is conditional independence of first PARITY and TOTAL counts, not independence of the original two integer currents after observing their sum. The second parity remains eta triangle B. The total odd graph B need not be conditioned on to specify the first affine kernel.

There is also a finite component-count formula. For U subset K containing a, let c_{a,b}(U) be the number of edge subsets of E_+[U] that are connected on all of U and have boundary a triangle b; set this number to zero unless the boundary belongs to U. For distinct a,b this requires b in U. For a=b and U={a}, count the empty graph as connected and set c_{a,a}({a})=1. With beta(A)=|E_+[A]|-|A|+c(E_+[A]) and beta(empty)=0,
\[
 Q_{f,H}(S=U\mid a,b,K,k)
 =\frac{c_{a,b}(U)\,2^{\beta(K\setminus U)}}{2^{\beta(K)}}.
 \tag{AF6}
\]
Indeed all eta-crossing edges of U are zero, its internal graph is one of the counted connected graphs, and its exterior is any even subgraph. These choices are bijective. Formula AF6 is a count in a uniform affine fiber, not the connected-current activity of a newly chosen Ising model. In particular setting a formal tangent parameter to one in a combinatorial count does not change the physical J in AF1.

## 3. Exact composition along the block tree

Use the vertex-block decomposition of the connected support graph (K,E_+): maximal vertex-biconnected blocks, with bridges included as two-vertex blocks. The incidence graph between blocks and articulation vertices is a tree. A singleton K is handled separately by q(a)=1.

Choose any simple a-b support path gamma, or gamma=empty if a=b. Every even subgraph is a binary sum of simple cycles, as follows by repeatedly removing a simple cycle from any nonempty even subgraph. Every simple cycle lies in one vertex block. The cycle space therefore is the DIRECT SUM of the cycle spaces on the disjoint block edge sets. It follows from AF3 that
\[
 \eta=\gamma\triangle\bigtriangleup_D\zeta_D,
 \qquad \zeta_D\text{ independent uniform cycle-space elements of block }D.
 \tag{AF7}
\]
The choice of gamma changes representatives, not the resulting law. Equivalently eta restricted to D is uniform on boundary A_D=partial(gamma intersect E(D)). The local boundary is empty off the block path from a to b, and has its two path ports on that path. Endpoints within a block count as its path ports. For a=b every local boundary is empty.

For z in K, traverse the unique block-tree route from a to z. In each block D on this route let u_D,v_D be the entry and exit vertices, using a or z at an endpoint of the route. Ignore a trivial entry=exit. Define the EXACT finite block probability
\[
 \kappa_D(u_D,v_D;A_D)
 =\frac{|\{\xi\subset E(D):\partial\xi=A_D,\
                      u_D\leftrightarrow v_D\text{ in }\xi\}|}
        {|\{\xi\subset E(D):\partial\xi=A_D\}|}.
\]
The denominator is positive because gamma provides a compatible local representative. Then
\[
 \boxed{\quad
 q_K^{a,b}(z)=
 \prod_{D\text{ on the }a\text{--}z\text{ block route}}
                   \kappa_D(u_D,v_D;A_D).
 \quad}                                                        \tag{AF8}
\]
To prove the connectivity equivalence, any support path from a to z must pass through those articulation ports in order. An excursion into an off-route branch can return only through the same articulation vertex; it cannot connect two distinct vertices of the current block. Thus an eta path exists if and only if every displayed within-block connection exists. Independence in AF7 then proves the product. This argument concerns connectivity of the first odd graph; it does not merge the second color into it.

On a bridge the factor is zero for empty local boundary and one when the bridge carries the two local source ports. On an uncharged cycle, two distinct vertices connect if and only if its entire cycle is selected, so its factor is exactly 1/2. If the two queried vertices are the two local sources of a charged block, their factor is one by parity. General blocks retain their actual finite affine probabilities; no uniform positive lower bound for those probabilities is postulated.

Define the rooted block penalty by the sum of -log kappa along this route, with -log0=infinity, and cost(a)=0. Formula AF8 gives q(z)=exp(-cost(z)), with exp(-infinity)=0. This is an exact, block-local computable quantity of the ACTUAL total support, not effective resistance of a substituted network. The example below shows why a bound using only the absence of bridges or a fixed minimum edge cut cannot replace it.

## 4. A bridgeless cubic fiber with bounded native mass

For an integer L>=1 put C_j equal to the unit square with vertices
(j,j,0),(j+1,j,0),(j,j+1,0),(j+1,j+1,0), for j=0,...,L. Retain its four lattice edges. Consecutive squares share precisely one diagonal corner; nonconsecutive squares have disjoint vertex sets. Their union K_L has 4+3L vertices, maximum support degree four, and NO bridge. Set a=(1,1,0), b=(1,0,0), adjacent vertices of C_0. In any finite free cubic box containing K_L, prescribe the total current:
\[
 k_{ab}=1,\quad k_e=2\ (e\in C_0\setminus\{ab\}),\quad
 k_e=1\ (e\in C_j,\ 1\le j\le L),\quad
 k_e=0\text{ on all other edges touching }K_L.
 \tag{AF9}
\]
Extra lattice edges, if present, receive zero total count; the environment couplings themselves need not be removed or weakened. Then boundary k={a,b}. Its total positive root component is K_L, and its total-odd vertex set is {a,b} together with all off-root squares:
\[
 M_{\bf1}(K_L)=4+3L,\qquad O_{\bf1}(K_L)=2+3L.       \tag{AF10}
\]
All edges of K_L lie on a support cycle. Thus the obstruction below does not use an even bridge that deterministically excludes the entire decoration.

The first odd graph in C_0 selects either the single edge ab or the complementary three-edge a-b arc, with probability 1/2 each. On each C_j for j>=1 it independently selects the whole cycle with probability 1/2 and otherwise selects none. Let U be the number of vertices in the selected root arc, equal to 2 or 4 with equal probabilities. Let J_L be the number of initial consecutive selected cycles among C_1,...,C_L, stopped before the first missing cycle. Then U and J_L are independent and
\[
 \begin{gathered}
 Q(J_L\ge j\mid a,b,K_L,k)=2^{-j}\quad(0\le j\le L),\\
 Q(J_L=j)=2^{-(j+1)}\ (0\le j<L),\qquad Q(J_L=L)=2^{-L},\\
 \boxed{\quad N_{\bf1}=U+3J_L,\qquad
 E[N_{\bf1}\mid a,b,K_L,k]=6-3\,2^{-L}.\quad}
 \end{gathered}                                                  \tag{AF11}
\]
After the first missing cycle, later selected cycles are disconnected from a even if they have many edges. This is why unrooted odd occupation is not a substitute for native mass. In particular
Q(N_{\bf1}>=4+3j | record)<=2^{-j} for 0<=j<=L. AF11 supplies the exact full distribution; no simulation or enumeration is involved. The expected fraction of total-odd mass is at most 6/(2+3L), tending to zero.

For uniform coupling beta>0 on the containing cubic box, AF4 gives the exact positive probability of this specified rooted total record:
\[
 Q_{f,H}(a,b,K_L,k)=
 \frac{f_af_bZ_0(H\setminus K_L)^2}{V_fZ_0(H)^2}
                      2^{L+1}\beta^{7+4L}.                       \tag{AF12}
\]
Here sum k=7+4L, there are exactly three edges of count two, and the number of labeled allocations is 2^{L+4}; hence the factorial 2^3 produces the coefficient 2^{L+1}. Any nonnegative f with f_af_b>0 gives a genuine positive-weight fiber of the ORIGINAL law, including a restriction of a positive Gaussian. Choosing f=g=1 on the finite K_L makes AF11 a same-source mass obstruction on that fiber. Uniform critical beta_c is allowed in AF12. The probability need not be bounded below uniformly in L.

The second odd graph is eta triangle B. On off-root cycles it selects the complementary cycle bits. In C_0 it is empty when the first color chooses ab and is the full cycle when the first color chooses the other arc. Thus with probability 1/4 the vacuum native root component is an isolated {a}: choose the first short arc and select C_1 in the first color. This is compatible with both original sourced endpoints remaining in the FIRST native component and with the large total odd set. No assertion about either individual color is deduced by exchanging it with their union.

Physical coincident marks can be included without changing the mechanism. Prescribe k_e=1 on EVERY edge of C_0,...,C_L and zero on the other incident edges, and take (a,a). Then boundary k=empty; both colors are vacuum currents, but the physical root is retained. All L+1 cycle bits of the first parity are independent fair bits. If X_0 is the root-cycle bit and J_L is as above, then
\[
 \begin{gathered}
 N_{\bf1}=1+3X_0+3J_L,\quad
 E[N_{\bf1}\mid a,a,K_L,k]=\tfrac{11}{2}-3\,2^{-L},\\
 Q(N_{\bf1}=1\mid a,a,K_L,k)=\tfrac14,\quad
 O_{\bf1}=M_{\bf1}=4+3L,\\
 Q_{f,H}(a,a,K_L,k)=
 \frac{f_a^2Z_0(H\setminus K_L)^2}{V_fZ_0(H)^2}
                    2^{L+1}\beta^{4(L+1)}.
 \end{gathered}                                                  \tag{AF13}
\]
This is the repeated physical root case of the actual pair law, not an artificially discarded diagonal.

The examples disprove a graph- or support-uniform conditional comparison E(N|record)>=cO with c>0, and disprove a uniform conditional lower quantile of a fixed positive fraction of O. They do so even with a bridgeless, maximum-degree-four support embedded in a uniform-coupling cubic box. They DO NOT disprove an annealed critical lower bound, a Gaussian-source average, or the original conjecture. They contain no assertion that O is of susceptibility order on an event of nonvanishing original probability. For a Gaussian at R=L+1, its weights on these vertices lie in [exp(-1),1], so the weighted conditional numerator remains at most six while O is at least exp(-1)(2+3L); this is still only a fiber statement and is not a susceptibility-scale event.

For fixed L and fixed summable positive source scale, the event also survives a genuine outer-box passage with positive probability. Indeed the normalized spin-partition representation of Z_0 implies Z_0(H\setminus K_L)/Z_0(H)>=exp[-sum_{e touching K_L}J_e]. The sum is finite, bounded by 6 beta |K_L| in a cubic box. Also V_{f,H}<=V_{f,infinity}<infinity. These give a strictly positive bound in AF12 or AF13 uniform in the outer box for this FIXED finite record; the complete-record limit used in PQ preserves it. This does not provide any bound uniform in L or in a growing source scale.

## 4.1 A stronger obstruction inside one biconnected block

The preceding chain has articulation vertices. Root supplied the following additional construction, showing that their absence still does not give a uniform local kappa lower bound. Let H_L be a two-row square ladder with vertices u_j=(j,0,0), v_j=(j,1,0), j=0,...,L, both rows of horizontal edges, and all L+1 vertical rungs. Set a=u_0, b=v_0. The perimeter is a simple cycle visiting EVERY vertex, so H_L is vertex-biconnected; its maximum degree is three. It is a single block with L independent square faces.

Specify k=1 on all 2L horizontal edges and on the rightmost rung u_L v_L; specify k=2 on each other rung, INCLUDING the left edge ab. Give all other edges touching these vertices zero total count in the containing cubic box. Then
\[
 \partial k=\{a,b\},\quad
 K=V(H_L),\quad |K|=2(L+1),\quad
 O_{\bf1}=M_{\bf1}=2(L+1).
 \tag{AF14}
\]
Every vertex is incident to a total-odd horizontal edge. The total-odd EDGE graph is the perimeter path from a along the upper row, down the right rung and back to b; it does not contain the other rungs. Thus equality in AF14 is a vertex-mass statement, not equality of the total-odd and positive-support edge sets.

The square face boundaries form a basis of the cycle space: they are L independent vectors (each face has its own upper horizontal edge), and the rank is (3L+1)-2(L+1)+1=L. With gamma={ab}, AF3 becomes eta={ab} triangle sum_j xi_j boundary(face_j), where the L bits xi_j are independent Bernoulli(1/2). A horizontal edge in face j is present in eta exactly when xi_j=1. The left rung has parity 1-xi_1, the right rung xi_L, and each interior rung has parity xi_j triangle xi_{j+1}.

Let J_L be the initial run of ones among xi_1,...,xi_L, with J_L=0 if xi_1=0. When J_L=0 the first-native component consists only of the left source edge. When J_L=j>=1, its edges are the upper and lower sides of the first j faces and the rung at column j; the left rung is absent. This is a simple a-b path. Any later run of ones forms a cycle separated from the first component by at least one zero face, whose two horizontal edges are both absent. Their vertex sets cannot overlap the initial component. Consequently
\[
 \boxed{\quad
 N_{\bf1}=2(J_L+1),\qquad
 Q(J_L\ge j\mid a,b,K,k)=2^{-j}\ (0\le j\le L),\qquad
 E[N_{\bf1}\mid a,b,K,k]=4-2^{1-L}.
 \quad}                                                        \tag{AF15}
\]
In particular q_K^{a,b}(u_j)=q_K^{a,b}(v_j)=2^{-j} for j>=1, whereas q(a)=q(b)=1. All the exponentially small factors in these probabilities occur INSIDE ONE vertex-biconnected block. Therefore no universal lower bound for the block kappa appearing in AF8 follows just from biconnectivity, bounded degree, or a minimum a-to-z edge cut of two.

The total count is 4L+1 and exactly L edges have count two. Thus AF4 gives the actual record weight
\[
 Q_{f,H}(a,b,K,k)
 =\frac{f_af_bZ_0(H\setminus K)^2}{V_fZ_0(H)^2}
                       2^L\beta^{4L+1}>0                       \tag{AF16}
\]
for uniform beta>0 and f_af_b>0. The allocation cardinality before dividing factorials is 2^{2L}, not 2^L; dividing by (2!)^L produces AF16. As in AF12, unused lattice edges retain the same physical coupling but are assigned zero total count. Thus this single-block obstruction is an admissible fiber at beta_c in genuine finite free cubic boxes.

For repeated physical marks (a,a), change ONLY the left rung total count to one. Now the total-odd graph is the full perimeter cycle, boundary k is empty, and the first parity is the sum of the fair face boundaries without the added ab. If xi_1=0 the marked native component is the isolated {a}; if J_L>=1 it is the boundary cycle of the initial run. Hence
\[
 \begin{gathered}
 N_{\bf1}=2(J_L+1)-{\bf1}_{\{J_L=0\}},\quad
 E[N_{\bf1}\mid a,a,K,k]=\tfrac72-2^{1-L},\quad
 Q(N_{\bf1}=1\mid a,a,K,k)=\tfrac12,\\
 Q_{f,H}(a,a,K,k)=
 \frac{f_a^2Z_0(H\setminus K)^2}{V_fZ_0(H)^2}
                         2^L\beta^{4L}.
 \end{gathered}                                                  \tag{AF17}
\]
All 2(L+1) vertices still are total-odd incident. The second parity is complementary in the face bits; it is not independently regenerated. The same finite-fiber versus annealed distinction and the fixed-record outer-box argument after AF13 apply. With Gaussian source f_R and R=L+1, the weights on this ladder lie between exp(-1) and one. The conditional weighted native mean remains at most four while total-odd mass is at least 2exp(-1)(L+1); this again gives no susceptibility-scale, nonvanishing-probability counterexample.

## 5. The actual annealed inequality which remains

Return to the prescribed infinite critical free cubic state, first constructing the original pair-plus-vacuum law at fixed real R as in PQ. Fix nonzero nonnegative Schwartz f and let f_R(z)=f(z/R). Its marked total component is finite almost surely under the adopted complete-record construction. AF3--AF8 hold on each positive-probability finite marked support record, by their exact finite conditional probabilities and the countable-record limit. One may retain first-color parity on K as well as its zero crossing edges: this is finite local information on each complete finite K; true finite-local current convergence and the same finite-component screen give the countable joint record law. Mixing integer fibers as after AF5 avoids any need to condition on unbounded counts or infinite exterior variables. No conditioning on an entire infinite exterior parity field is required.

Let N_R be the first-native f_R mass and M_R the full mass. Define
X_R=sum_{z in K}f_R(z)exp(-cost_K^{a,b}(z))
and, for deterministic h>=0, define
L_{R,h}=sum_{z in K}f_R(z)1{cost_K^{a,b}(z)<=h}.
All these are functions of the actual finite marked support, except that N_R also reads the original first color. The fixed-R masses are bounded by sum f_R. Therefore the finite conditional identity passes atomwise and by bounded convergence:
\[
 E[N_R\mid a,b,K\text{ as a positive edge graph}]=X_R,\qquad
 E N_R=E X_R,\qquad
 e^{-h}L_{R,h}\le X_R\le L_{R,h}+e^{-h}M_R.                       \tag{AF18}
\]
The integer total record may additionally be retained at finite volume; the conditional quantity used for passage reads only the complete positive support and endpoints. No source endpoint bias has been removed.

The retained original-law occupied second moment, reconstructed in PQ5, gives
E M_R^2<=C_f chi_R^2 and hence E M_R<=C_f'chi_R. Since N_R<=M_R, a positive native mean would already produce a positive native mass quantile. More precisely,
\[
 E N_R\ge c\chi_R
 \quad\Longrightarrow\quad
 Q_f(N_R\ge c\chi_R/2)\ge c^2/(4C_f).                             \tag{AF19}
\]
Indeed E[N_R 1{N_R>=c chi_R/2}]>=c chi_R/2 and Cauchy--Schwarz bounds this expectation by (E N_R^2)^{1/2} times the event probability's square root. Conversely any fixed positive chi_R-scale native quantile gives a positive mean by integration. This is a general elementary mean-to-quantile consequence of the already available occupied second moment, not a newly proved critical native estimate.

AF18 gives a structural equivalent for a positive mean along any prescribed unbounded sequence of real R. It is enough that for some FIXED finite h and c_0>0,
\[
 \boxed{\qquad
 \liminf_R \frac{E_{Q_{f,R}}L_{R,h}}{\chi_R}\ge c_0>0.
 \qquad}                                                        \tag{AF20}
\]
Then liminf E N_R/chi_R>=exp(-h)c_0 and AF19 applies. Conversely, if liminf E N_R/chi_R>=c>0, choose fixed h so that exp(-h)C_f'<c/2; AF18 gives liminf E L_{R,h}/chi_R>=c/2. Constants may be weakened to cover the finite beginning. Thus AF20 is equivalent to the missing positive native mean with its exact original endpoint bias retained. It is NOT proved by this note.

The improvement in formulation is that cost is a product of independent, explicitly specified local affine BLOCK kernels, rather than an unspecified uniform coloring density. The cactus example has cost j log2 at the j-th forward articulation and illustrates a real obstruction to discarding these factors. The ladder has the same growing penalty for its j-th column inside a SINGLE block; reducing the number of articulation blocks therefore does not bound the penalty. Bridge data alone miss it. Electrical resistance is not identified with this cost on general supports; on this particular square chain each opposite-corner square has unit resistance, but that special observation supplies no general comparison.

PQ's total-odd lower tail controls M_R and O_R, not L_{R,h}. It therefore does not prove AF20. The same caution applies to the previous native reserve and saturation identities below. Even AF20 plus a native mass quantile would not by itself provide the required spatial critical-energy/capacity event, a four-source collision lower bound, or full conformal-limit construction.

## 6. Read-only source intake and exact scope

The actual branch snapshot was main 73e17fa1bc2d211a5d5a35b440dbb3152821391b, tree 735c3a5ac6154601523de0c39574ebdb42e7879f, fetched on 2026-10-08. Its complete recursive tree had 4,075 entries and was not truncated. Every following path/blob mapping was obtained from that actual tree; all listed file identities were independently recomputed from complete fetched bytes. This is a bounded source intake, not a new whole-repository proof audit.

For this table P2 is research/critical-3d-ising-conformal-limit-2/; P3 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/; P335 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/; PD is research/critical-3d-ising-conformal-limit-defect/; P332 is this unit's usual research prefix.

| Source and exact blob | Bytes / LF | SHA-256 | Actual fresh reading / use |
| --- | --- | --- | --- |
| P3/work/native-parity-saturation.md, d11068bf10bdc84cd36ed00598d0e2853daa3841 | 11345 /179 | 444d2d1ff7afb269c2e30b559b92cde8480e0e00960c7ff2ba79426edaf37aa5 | Entire text. Single independent parity saturation, original-source loss and independence scope reconstructed for comparison. |
| P3/work/review-native-parity-saturation.md, 8bee903561032c276a4b6d2051401f40017005eb | 3951 /34 | 96d69e16c7b57771e1311296255d5bdfdaa466941e1be14dc4140ff01853a6af | Entire text; it identifies itself as a self-review, not a new nonauthor review. |
| P2/msg/native-component-laplace.md, 5a655cef5f95786339d43bf84fb954cc78f46f44 | 11791 /254 | 55af6ca479b269cc1e0b95f348dc8315ff2c3d77a5948ac68fa308b95b6c0e5c | Entire text, including later follow-up scope. Finite attenuation ratio and its unproved inverse-susceptibility drop distinguished. |
| P2/msg/native-component-laplace-review.md, 63e8fcd56b5988fa615f6219e7236cf22b68427c | 4603 /74 | 66767442720fac8206642d1bdbba7b82c99d66c8ea1314b5dedb6ef0e280db7a | Entire review; finite factorization, domain partition ratio and tail directions independently checked. |
| P3/work/frozen-parity-connection-flow.md, 0f60fdbc2e3675af83b253d90c84189efbd11a10 | 9679 /141 | cc46429d424cd718b38fe0ecbd5e0a02329e0c5292fa52fb421d2849cc8a303c | Entire text. Frozen two-parity union and even padding response are a different four-source experiment. |
| P3/work/rooted-parity-corridors.md, db7eac607c43c21d30ba95ae08e9966a66621fdd | 16249 /197 | 61f4996d329107f078637edbdd0778e0b0682d8ae269699a933a26f624df5a68 | Entire text. Existing unrooted local-loop obstruction and source-rooted reserve certificates credited; no critical abundance adopted. |
| P335/work/native-recovery-response.md, 10c281867c728bb5c10158758028b8c10d1fe722 | 15458 /351 | ee1491eb2d3af823e21d0545e1bc364bdda3e994d42f6bd493a5f3ea5b1c6c3d | Entire NR1--24 and scope. Two odd-graph UNION, accepted law, true reserve and depth-dependent contact budget reconstructed. |
| P335/work/native-recovery-review.md, ba429a42ef95e92ac39312e88647e27358ec0dd6 | 15218 /274 | f6ccd418f0dc0f0d0ba5870bb42a687d86da984d21692881bda4234ccd90716d | Entire review; its actual fresh ranges distinguished from its author's ranges. No ancestor AC/AD full audit claimed here. |
| PD/msg/overlap-cactus-obstruction.md, 9ff4289b15da413bb1f3d9c725c2cbae1ae8727f | 8410 /254 | 8273c32af29efb06d7263074a35d3e34a1da0b7ff278a4aad40c1e1c11a82533 | Entire text for bounded duplicate checking. Its cactus amplifies duplex overlap-spin transfer, not the present uniform affine native fiber. |
| P332/work/vacuum-cloud-variance-on-cactus-graphs.md, 4420fa71dc1320f2a055146d6facc5179abcfe73 | 20205 /194 | c89d92fa8f70bd60023b20f082a82a98bfd7aa7b19e5c6491ea606b3560d351c | Only lines 48--81 freshly read as a complete section, plus keyword-selected scope lines. Existing cactus cycle-basis fact credited. Its unconditional finite-J Bernoulli cycle probabilities differ from the fixed-k fair bits here; its full theorem and review were not freshly audited. |

Three additional fetched manuscripts were screened only by the following exact ranges; their full identities are recorded to separate byte verification from proof reading.

| Screened source and exact blob | Bytes / LF | SHA-256 | Actual read range; not an adopted proof input |
| --- | --- | --- | --- |
| P3/work/native-fusion-obstruction.md, 8f0bc64c468602890108eb3fdd737efedeb43df5 | 24826 /477 | d17b9c8633aa01c84adeb1a943d57f3c1a2e0930e317f36565801e6852c1cfd9 | Lines 1--28 and keyword matches at 80,183 only. |
| P3/work/native-saturation-heterogeneity.md, 3a02d3307e148577b2fb74f9062c83a0554d22dc | 12925 /184 | b337fde1f3f0170bb9edb5197c906c18fbd443a5d2c85c8d093733c6f1797222 | Lines 1--22 and keyword match at 111 only. |
| P3/work/parity-core-source-comparison.md, bd778a5e5004d84d410f5c8bedd07d272d1cf8bb | 11282 /148 | 8e904202682a40120c37ad93913455d30fc907db71709607a64b2e98d650e4ed | Lines 1--20 and keyword matches at 88,138 only. |

These three files were NOT fully read. No exhaustive repository or literature-wide novelty claim follows from this bounded screen.

The new conditional counting and block factorization in Sections 2--4 are proved directly above. The second unit's native-pairing.md and its review were fully read earlier for PB, and the same equal-affine-fiber count is retained here with a new direct proof; that prior reading is not represented as a new full read in this intake. PQ actual canonical is 83eab127ad905e48c92d79f2d596bb9473b0ec91, 32036 bytes /279 LF, SHA-256 255b5c7d685715a541c2289d1af643d5be4cf09facd1994cb8eea3fb3dd47463. This reviewer completed its full nonauthor reconstruction and exact canonical rereading immediately before this new author-side task; final review actual 6ff6b4f37fef91be733509e45b8094045b8f3393, 33868 bytes /230 LF, SHA-256 f544d93aee3b9294dbd93146ab97e018dd41a137bf41aacd6036e19b49d68c12, was saved and fully read back at 09:21:45 UTC. Those are actual immutable objects; path/ref publication of PQ was not independently checked for this note.

The source comparisons yield no missing bound for AF20. In particular, the native Laplace note needs a deterministic attenuated variance drop; saturation compares expected fresh-deletion loss in one independent even background; and NR captures contact near the UNION of both odd graphs under its specified accepted law. None identifies that union with the first native component or proves a constant affine density. Their finite results are useful on their stated laws but cannot remove the new block factors.

No numerical experiment, graph enumeration, current-count cutoff or script replay was performed in this task. All new calculations are finite exact identities and elementary distributions. This is an author contribution, not an independent review of itself or of all its sources. The full text is currently held in session memory only. No new remote object, repository path, tree, commit, ref or Forum message is written by this task. Existing PQ, PB, OSPO and other frozen texts are unchanged. The original non-Gaussian conformal scaling-limit target remains open. The memory-only and no-write statements preserve the original freeze history. The exact raw was subsequently saved as actual blob7a70077b9bc365489fbff6ecc288157916fcd1ac,32209 UTF-8 bytes/279 LF,SHA-256 b14bc2c45c42085676dd65adfe253cd5f05796f7a33d126dc3e6374c21d83272, and fully read back at2026-10-08 09:44:26 UTC. Its complete raw non-author review was separately saved as actual1f74d191add49ea4cea1da5ec64d46089a8e0acf,34465B/149LF,SHA-256 b3bbb979d6d94153f78959a16dac161ff715272c64e0d0700407d35b73693800, and fully read back at2026-10-08 10:00:36 UTC. Root's full raw and review-prefix reads are recorded as contributor-side in the binding map; path/ref publication remains a later action.
