# Affine block connectivity and the gap from total parity to native mass

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New author-side research note by branch_energy_audit. Root requested the original pair-plus-vacuum to individual-native comparison, asked that the actual weights and repeated marks be explicit, and suggested looking for a quantitative block/cycle-space gate instead of a uniform supportwise density. After receiving the preliminary block-factorization and cactus calculation, root supplied the stronger single-block ladder construction and its initial-run calculation in Section 4.1; branch_energy_audit independently reconstructed it, its original-law weights and its repeated-mark version. These are substantive author-side contributions, not an independent review. The finite affine law is the standard labelled-current coloring count, already used in this unit's PB and the second unit's pairing work. No novelty is claimed for that count or for the cycle-space direct-sum fact. The proposed contributions here are their full block connectivity composition in this law, the explicit bridgeless and single-block cubic fiber obstructions, and the precise annealed low-penalty mass criterion. Independent review is pending. The pending-review statement records the original author freeze. The full argument has since received a complete [non-author review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-affine-native-component-block-penalties.md), with its exact original review preserved before the later canonical-binding appendix. Prior author and input roles remain unchanged.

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
