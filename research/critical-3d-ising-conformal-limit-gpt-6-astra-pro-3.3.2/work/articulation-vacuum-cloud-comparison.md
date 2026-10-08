# Multiseed vacuum-cloud comparison through articulation vertices

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New author contribution by occupied_proof_review. Root asked whether the cactus cloud comparison could extend to general graphs, required a check of original sources rather than an assumed current FKG theorem, and then requested a complete account of the block factorization and deletion cases. The block-closure proof below was developed by this author. Root's directions and subsequent checks are contributor-side work, not independent review. At author freeze independent review of this new manuscript was pending; see the subsequently completed [non-author review](review-articulation-vacuum-cloud-comparison.md) and its distinct raw/canonical binding record. No new numerical test, graph enumeration or replay of the cactus calibrations was performed.

A deterministic-target hit comparison for original double-vacuum currents is preserved when graphs are joined through articulation vertices in a tree pattern. As a concrete consequence, the comparison holds whenever every block is a simple cycle or has at most four vertices. This includes all cacti and also graphs containing K4 or diamond blocks, whose cycles can share edges. The corresponding multiseed cloud has Var M <= 2 Lambda E M and its nonredundant predictable cost has Var A_* <= 8 Lambda E M. The proof needs only scalar hit probabilities in the blocks; it does not assert stochastic domination of their complete supports. General critical cubic graphs and the fluctuation of the coarser stopping-record mean remain outside the conclusion.

## 1. Finite law and the local property

Let H=(V,E) be a finite simple loopless graph with finite nonnegative pair couplings J_e, zero field and free boundary. A sourceless current n has weight product_e J_e^{n_e}/n_e! subject to even incident total at every vertex. Its partition function is Z_0(H). The value is one on an edgeless graph, regardless of the number of isolated vertices. Sample two independent original sourceless currents, and let C_x be the complete component of x in their positive union, including a singleton when x is isolated.

For deterministic geometric seeds T subset V and an observer g:V->[0,infinity), set
\[
 p_H(x,T)=P_H^{00}(C_x\cap T\ne\varnothing),\qquad
 M_H(T)=\sum_xg_x{\bf1}_{\{C_x\cap T\ne\varnothing\}},\qquad
 \mu_H(T)=E_H^{00}M_H(T).
 \tag{BT1}
\]
The seeds do not change either current's source boundary. A restriction to H[D] always uses fresh original vacuum currents on the induced graph with inherited couplings, the seeds T intersect D, and the observer g restricted to D. It is not a conditional restriction of the original H current without its appropriate complete-component conditioning.

For a finite graph B with fixed couplings, consider the following hereditary local property:
\[
 \begin{split}
 p_{B[D]}(x,S\cap D)&\le p_{B[D']}(x,S\cap D')\\
 &\text{for all }D\subseteq D'\subseteq V(B),\
                  x\in D,\ S\subseteq V(B).
 \end{split}
 \tag{BT2}
\]
Induced subgraphs may be empty or disconnected, though the root must survive when a probability is written. Empty target sets give zero. If the root itself is a surviving target, the probability is one. No association or order on complete support configurations is part of BT2.

Use the usual block decomposition of H: nontrivial blocks are maximal two-vertex-connected subgraphs, and a bridge is a two-vertex block. Isolated vertices are kept separately. Different blocks share at most one articulation vertex, their edge sets are disjoint, and the bipartite incidence graph of blocks and all their vertices is a forest. Keeping non-articulation vertices as degree-one nodes is useful below. A connected component with no edges consists of one vertex node.

The abstract closure statement is: if every original block B of H satisfies BT2, then H itself satisfies BT2. Consequently, for every deterministic D subset V, every T and every g>=0,
\[
 \mu_{H[D]}(T\cap D)\le\mu_H(T).
 \tag{BT3}
\]
Sections 2--4 prove this closure without assuming anything beyond the original vacuum law and the local property. Section 5 verifies its hypotheses for simple cycles and all graphs on at most four vertices. Section 6 gives the variance consequences with the same true complement as in the published cactus note.

## 2. Exact independence across the fixed original blocks

First consider two edge-disjoint graphs H_1,H_2 that meet in exactly one vertex v, with no other cross edge. If n is sourceless on their union, its restriction n_1 to H_1 is even at every vertex other than possibly v. The number of odd-degree vertices in any finite integer-current graph is even, because the sum of its incident degrees is twice its total edge multiplicity. Thus n_1 is even at v as well. The same holds for H_2. Conversely, two even restrictions combine to an even current on the union.

The edge-factorial weights multiply. The even-current sum is therefore exactly a product, and the normalized restrictions are independent original sourceless currents. Peeling leaf blocks proves
\[
 Z_0(H)=\prod_{B}Z_0(B),\qquad
 P_H^0=\bigotimes_B P_B^0,\qquad
 P_H^{00}=\bigotimes_B P_B^{00}.
 \tag{BT4}
\]
Isolated vertices have no current coordinates and contribute the factor one. There is no correction factor for an articulation spin: BT4 is written for integer-current partition functions, not unnormalized spin partition functions with a separately counted spin at each copy of the articulation.

It is essential to retain this decomposition after a deletion using the fixed ORIGINAL blocks. Put B_D=B[V(B) intersect D]. Its edge set consists of the surviving original B edges. The B_D have disjoint edge sets and may intersect only at original articulation vertices that survive. Their incidence pattern is still a subforest of the original one, even when an individual B_D is disconnected. Applying the same leaf argument, or repeatedly removing graphs attached at at most one vertex, proves Z_0(H[D])=product_B Z_0(B_D) and the two normalized product-law factorizations in BT4 with B replaced by B_D.

One can verify the leaf step even for a disconnected B_D. All its nonattachment vertices have even restriction degree; the handshaking identity forces the possible attachment vertex to have even restriction degree too. Components not containing the attachment already have all their vertices internal. If the attachment was deleted, the whole cell is disjoint from the rest and factors immediately. Empty cells and repeated appearances of an isolated articulation vertex add no edge weight or normalization. Thus no reidentification of the surviving cells as the NEW maximal blocks is needed.

At J_e=0 the only positive-weight count is n_e=0. The argument remains exact without conditioning on a zero-probability parity. The proof also makes clear that independence is across fixed edge-block current variables, not across the random connected components inside one block.

## 3. Exact scalar messages on the block-incidence tree

Fix a surviving root x and orient the original block-incidence tree of its connected component away from the vertex node x. Every block B has one parent vertex v, called its entrance, and the other vertices u in V(B) minus {v} are child vertex nodes. Every vertex u can have several child blocks. The descendant graph below u consists of u and those child-block subtrees; it does not include the parent block.

For each deterministic domain D, define h_u^D to be the probability that u reaches at least one surviving seed in its descendant graph, using that descendant graph's original double-vacuum law. If u is deleted, define h_u^D=0 as a bookkeeping message: this is not a connection probability rooted at a nonexistent vertex. Let a_B^D(v) be the probability that the entrance v reaches a surviving seed in the portion consisting of the cell B_D and all its child vertex subtrees, excluding any seed located at v itself. Set a_B^D(v)=0 if v is deleted.

Because the child blocks have independent current variables, the exact vertex recursion is
\[
 h_v^D=
 \begin{cases}
 0,&v\notin D,\\
 1,&v\in D\cap T,\\
 1-\displaystyle\prod_{B\text{ child of }v}(1-a_B^D(v)),
       &v\in D\setminus T .
 \end{cases}
 \tag{BT5}
\]
An empty product is one, giving zero for a nonseed leaf and one for an isolated surviving seed. When multiple child blocks share the same entrance, the recursion uses their OR, not a sum of their probabilities or an assumption that a seed is discovered repeatedly.

For a block B entered at v in D, its different child vertex subtrees are mutually edge-disjoint and disjoint from B's edge variables. By BT4 their hit indicators eta_u^D are independent Bernoulli variables with parameters h_u^D. Put S_D={u in V(B) minus {v}:eta_u^D=1}; deleted u have parameter zero. The exact block recursion is
\[
 a_B^D(v)=E_{\eta}\,p_{B_D}(v,S_D),\qquad v\in D .
 \tag{BT6}
\]
This follows from graph topology as well as independence. Any path from v to a seed in a child subtree must first reach that subtree's attachment u through B. An excursion into a child subtree cannot connect two different vertices of B: such a connection would contradict the original block-incidence tree. Therefore the path event is precisely that the block component of v hits at least one active attachment. The same reasoning remains valid when B_D breaks into several pieces.

BT6 is an equality in the original restricted current law. The auxiliary Bernoulli notation describes the actual independent hit indicators of disjoint descendant block variables. It does not replace the current configuration inside B, declare different clusters there independent, or sample any spin law with fields generated by the messages.

## 4. Closure under articulation-vertex joining

Compare two deterministic domains D subset D'. Root at x in D and use the same original block-incidence tree for both. Induct upwards from its leaves. Suppose the already computed child vertex messages satisfy h_u^D<=h_u^{D'}. For the purpose of comparing the two scalar recursions, take independent uniform variables U_u and set
\[
 \eta_u^D={\bf1}_{\{U_u\le h_u^D\}},\qquad
 \eta_u^{D'}={\bf1}_{\{U_u\le h_u^{D'}\}},\qquad
 S_D\subseteq S_{D'} .
 \tag{BT7}
\]
Each marginal family has exactly the independent Bernoulli law required in BT6. This comparison couples only the scalar subtree-hit indicators. It is not a simultaneous monotone coupling of the complete block currents or of their random component partitions.

For an entrance v in D, local BT2 and ordinary inclusion of deterministic target sets give, for every realized pair of these finite sets,
\[
 p_{B_D}(v,S_D)
 \le p_{B_{D'}}(v,S_D)
 \le p_{B_{D'}}(v,S_{D'}).
 \tag{BT8}
\]
The first inequality uses S_D subset V(B_D) and the two induced domains in BT2. The second is simply inclusion of hit events in one fixed probability law; it needs no FKG. Averaging proves a_B^D(v)<=a_B^{D'}(v). If v was deleted the assigned zero message gives the comparison immediately.

The vertex formula BT5 is increasing in each child-block probability and handles a newly surviving or newly surviving seeded vertex monotonically. Thus h_v^D<=h_v^{D'} completes the induction. At the root, h_x^D=p_{H[D]}(x,T intersect D), even if the deletion has broken the originally connected component into pieces. This proves BT2 for H. Original components other than the one containing x cannot affect this probability.

Deleting an articulation vertex sets its message to zero towards its parent, while disconnected descendants still carry their correct product laws. They contribute when one subsequently roots the calculation at a surviving observer in their own piece. No surviving vertex is discarded from the final cloud sum merely because its old path to the originally selected root was cut. We prove the pointwise comparison separately for each surviving observer x, as permitted by BT2.

Finally, summing the pointwise result against g_x for x in D, and adding the nonnegative contributions of removed observer vertices on the larger graph, gives BT3. The number and positions of seeds do not enter the argument. The same proof applies to any fixed tree-pattern decomposition into edge-disjoint cells with overlaps of at most one vertex, provided the cells satisfy the hereditary local property. Maximal blocks are a convenient canonical choice.

## 5. Concrete local inputs: small blocks and cycles

Here is a direct reconstruction of the small-block input from the published HM activity argument, not an inference from its old K4 numerical output. For a general finite graph F, root x outside S, and a fixed complete component C containing x but avoiding S, let c_F(C) be its nonnegative internal double-vacuum connected activity. Then
\[
 1-p_F(x,S)
 =\sum_{\substack{C\ni x\\C\cap S=\varnothing}}
       c_F(C)\frac{Z_0(F\setminus C)^2}{Z_0(F)^2}.
 \tag{BT9}
\]
For an edge e incident to a seed, e is not internal to any such C, so the activity does not depend on J_e. The ratio's logarithmic derivative is 2(G_{F\setminus C}(e)-G_F(e))<=0 by GKS, with the smaller correlation interpreted as zero when an endpoint is deleted. Thus the hit probability is nondecreasing in each seed-incident edge coupling. Continuity includes J_e=0.

For an edge incident to the root, expose instead the entire seed cloud C_S, not the root component. Write d_{F,S}(C) for the internal weight on C for which every component of C meets S, including isolated seeds. The exact alternative formula is
\[
 1-p_F(x,S)
 =\sum_{\substack{S\subseteq C\subseteq V(F)\\x\notin C}}
       d_{F,S}(C)\frac{Z_0(F\setminus C)^2}{Z_0(F)^2}.
 \tag{BT10}
\]
Now the root-incident edge is not internal to C, so the same partition-ratio derivative proves monotonicity for that edge. The activity in BT9 would not justify this second step; the different exposure in BT10 is necessary.

If F has at most four vertices, all couplings can be compared. When S is empty or contains x the event is trivial. When |S|=1, the exact switching identity p_F(x,{t})=G_F(x,t)^2 and GKS give monotonicity in every coupling, including edges that touch neither marked site. When |S|>=2 and x is outside S, the complement of {x} union S contains at most one vertex. Every nonloop edge therefore touches x or S, so BT9--BT10 cover every edge. We have proved
\[
 J'_e\le J_e\ \text{for all edges on a fixed }|V(F)|\le4
 \quad\Longrightarrow\quad p_{F,J'}(x,S)\le p_{F,J}(x,S).
 \tag{BT11}
\]
This is a finite analytic consequence, not new evidence supplied by enumerating K4.

To deduce local BT2, begin on F[D'] and turn off all edges incident to D' minus D. By BT11 this cannot increase its hit probability. Removed vertices become isolated. For a root x in D, an isolated removed seed cannot be reached, so the final probability is exactly p_{F[D]}(x,S intersect D). Vertices not in S also disappear harmlessly from the event. This proves hereditary BT2 for every graph on at most four vertices, with arbitrary finite nonnegative couplings, without assuming it is complete or connected.

For a simple cycle of any length, the published cactus comparison CF4--CF8 proves BT2. Its exact support representation uses independent edge noise with probability tanh(J_e)^2, and an independent full-cycle switch with probability 1-(1+product_e tanh(J_e))^{-2}. If a domain cuts the cycle, the switch is removed on every surviving fragment while the same edge noise remains. If the entire cycle survives, its switch remains with the same law. This is the actual vacuum law on each induced domain. An edge block and an isolated vertex are already covered by the small-graph argument. Zero couplings merely force the associated noise, and any cycle switch containing that edge, to zero.

Consequently every finite simple graph whose blocks are simple cycles or have at most four vertices satisfies BT2 and BT3. This is a strict extension of the cactus class: K4 and the four-vertex diamond are allowed blocks even though some of their cycles overlap in edges. A block with five or more vertices which is not a simple cycle is not covered merely because the whole graph can be drawn as several overlapping cycles. No general series-parallel or general planar theorem is asserted.

## 6. Cloud variance and nonredundant cost

For the original H law retain
\[
 S=E_H^{00}\sum_C g(C)^2{\bf1}_{\{C\cap T\ne\varnothing\}},
 \qquad
 \Lambda=\|\operatorname{diag}(\sqrt g)G_H
                         \operatorname{diag}(\sqrt g)\|_{\rm op}.
 \tag{BT12}
\]
The matrix G_H is the covariance of the original free spin law on H, not the covariance inferred by deleting sampled unoccupied edges. Reveal the complete two-current record on C_x. Zero crossing counts and the factorial weights leave two fresh original sourceless currents on H\C_x. Hence the published CF9 decomposition, valid on any finite graph, reads
\[
 E M_H(T)^2
 =S+\sum_xg_xE\!\left[
 {\bf1}_{\{C_x\cap T\ne\varnothing\}}\,
          \mu_{H\setminus C_x}(T\setminus C_x)\right].
 \tag{BT13}
\]
Every pair of observer vertices is ordered. Same-component pairs contribute S, and different-component pairs give the second term by the exact complement law. Revealing a sampled zero crossing does not, by itself, supply a deterministic graph-separation monotonicity theorem; the relevant comparison is the already proved BT3 for each possible deleted vertex set C_x.

For the concrete block class, BT3 gives mu_{H\setminus C_x}(T\setminus C_x)<=mu_H(T) for every such set. Thus the different-component term in BT13 is at most mu_H(T)^2, and Var(M)<=S. As in CF, no sign of each Cov(1{C_x hits T},mu_{H\setminus C_x}) is required.

Fix any deterministic order of the geometric seeds. Reveal a seed's entire component only if it has not already been exposed, using the true induced complement at each step. Let X_i be the newly discovered g-mass, m_i=E[X_i|past], A_*=sum_i m_i, and N=sum_i(X_i-m_i)=M-A_*. A skipped seed gives a zero step. The retained scalar two-visit estimate and covariance Gram bound from VC/CK, reconstructed in CF11, apply on each actual residual graph:
\[
 \begin{split}
 E[X_i^2\mid{\cal F}_{i-1}]&\le2\Lambda\,m_i,\qquad
 S=E\sum_iX_i^2\le2\Lambda\mu,\\
 E A_*&=\mu,\qquad
 E N^2=S-E\sum_i m_i^2\le S .
 \end{split}
 \tag{BT14}
\]
Here Lambda_g of the residual domain is at most Lambda_g(H): two-point GKS gives entrywise comparison, and a maximizing Rayleigh vector can be replaced by its absolute value for these nonnegative symmetric matrices. No operator-Loewner assertion is required. First discovery counts each cloud component once, so BT14 does not overcount it by the number of seeds it contains.

The martingale increments in N are orthogonal, but A_* need not be orthogonal to N. Using the L2 triangle inequality instead gives
\[
 \boxed{\quad
 \operatorname{Var}(M)\le2\Lambda\mu,\qquad
 \operatorname{Var}(A_*)\le
       \bigl(\sqrt{\operatorname{Var}(M)}+\sqrt{EN^2}\bigr)^2
       \le8\Lambda\mu .
 \quad}
 \tag{BT15}
\]
These are exactly the constants inherited from the general two-visit input. On forests the previously proved CF constant-one three-visit identity still improves them to one and four. No such improvement is claimed for arbitrary K4 or diamond blocks. Empty T, zero g or mu=0 give the corresponding zero identities. For edgeless components M=A_* is deterministic, so both variances vanish, although S can be positive when seeds carry positive mass; this explicit distinction is also checked in the non-author review. These are variance bounds, not an estimate EM^2<=C Lambda mu for an arbitrarily large deterministic seed mass.

## 7. What the extension does not prove

The extension avoids a complete-support coupling at the small blocks. It passes their exact hit kernels through independent scalar subtree indicators and ordinary inclusion in the target set. Those two facts are weaker than FKG for current events, stochastic domination of block partitions, or independence of random clusters within a block. The proof uses no such stronger assertions.

The general question remains whether BT2 holds on every finite graph. The singleton identity p(x,{t})=G(x,t)^2 does not settle multiple targets, because unions of connection events contain joint connection probabilities not determined by their singletons. A coupling between a double current and an FK or loop representation does not automatically provide an order-preserving kernel for these multiple-target events under a domain change. No identification with the intersection or union of two independent FK clusters is made here.

A sampled component in a cubic graph can contain many nonseed vertices and traverse a large block. The fact that its crossing current happens to be zero is not the deterministic graph-separation hypothesis of the existing restricted monotonicity lemmas. Likewise replacing the cubic residual graph by a chosen spanning cactus or a tree of small blocks changes the law and cannot bound the desired variance by this theorem without a further comparison.

Large three-dimensional cubic boxes have blocks beyond the allowed class. The theorem supplies no assertion that the actual stopping-record residual graphs belong to the class with sufficiently high probability. Even if they did, conditional variance control alone would not bound the variance of their conditional mean over the coarser stopping record. The original self-source collision weights and D/(2V^2) normalization remain necessary in any such average. No susceptibility-scale general current moment bound, positive Binder amplitude, pure-power scaling law or non-Gaussian conformal limit follows from BT15.

## 8. Source identities, actual reading and roles

The local cycle input and the exact variance interface are adopted from the already published CF manuscript at commit 4748908bcd2bf69f29c6a4c36d2f0b50e75d9115, path research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/vacuum-cloud-variance-on-cactus-graphs.md. I fetched that precise path at that commit and freshly read all 194 lines of the actual canonical content. Its blob is 4420fa71dc1320f2a055146d6facc5179abcfe73, 20,205 UTF-8 bytes /194 LF, SHA-256 c89d92fa8f70bd60023b20f082a82a98bfd7aa7b19e5c6491ea606b3560d351c. I am CF's author, not its independent reviewer. Its separate non-author review and publication do not independently review the new block closure in this note.

I reopened and freshly read all 159 lines of the exact HM canonical, work/vacuum-multihit-deletion.md, actual blob 683f139532c1516043f5971380bff6611a320553, 13,510 bytes /159 LF, SHA-256 d0dc44c2c0cfc4928406f53b726c2054c8c031a828a317f2927e67315895567a. The original root/seed activity arguments are HM2--HM6 and are fully reconstructed in BT9--BT11. I previously reviewed HM and supplied its disclosed observation that its K4 tests lie within the analytic root/seed or singleton cases. This note uses that proved scope, not the positivity of those finite outputs. No driver was run again.

CF11 and CF13 retain the nonredundant VC exploration and CK scalar input. Their exact objects remain VC efe7657d54822b4c6b62abf35a541e13fc6df355, 21,238 bytes /240 LF, SHA-256 b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd, and CK e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6, 35,663 bytes /352 LF, SHA-256 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7. They were reconstructed in the preceding RC/CF work at the scopes stated in CF; this manuscript does not claim another new full reading of those two sources or of HP's primary ancestors. The new proof contribution is BT4--BT8 and its closure application, with the local small-block proof and inherited variance constants displayed for completeness.

Before developing the closure, I freshly read the original Klausen article, "On monotonicity and couplings of random currents and the loop-O(1)-model", ALEA 19 (2022), 151--161, https://alea.math.cnrs.fr/articles/v19/19-07.pdf , extracted lines 0--468, covering its complete main Sections 1--5 but not the appendix. Question 1.1 and Table 1.1 leave general double-current set-connectivity monotonicity open at that article's date. Theorem 4.1's uniform-even-subgraph coupling does not itself supply the domain comparison needed here. Its stated counterexamples to other measures, and failure of a sufficient lattice criterion, are not adopted as double-current multihit counterexamples.

I also freshly read the complete statements and proofs of Lemmas 3.2--3.3 in Duminil-Copin, Lis and Qian, "Conformal invariance of double random currents II: tightness", https://www.ihes.fr/~duminil/publi/2021XORII.pdf , extracted lines 1090--1266. Lemma 3.2 requires deterministic separation of the changed edge from one target set by the other. This is consistent with the local activity argument above, but it cannot be applied to an arbitrary sampled component deletion merely from observed zero crossings. I did not read the complete 53-page paper or use its broad introductory association wording as a new theorem. A narrow two-query search was used to check this source boundary, not to certify an exhaustive contemporary literature survey.

No external primary result asserts the block-closure theorem for this manuscript by label; it is proved directly here. There is no literature-priority claim. All source laws and surviving seeds remain explicit. The complete author text is frozen in memory at this stage, pending separate full non-author review and any specifically scoped preservation. No remote blob, path, tree, commit, ref, issue or Forum write was made for this new manuscript, and no earlier frozen manuscript was changed. Subsequently the raw was saved as actual blob 2c4cb025a86b4fcbb5e7d895a985aa1fff6c4415, 25357 UTF-8 bytes /215 LF, SHA-256 c80593a547cce98ec7b0387a5bb9f6fa35336c05f703dd7621d8db836be29536, and fully read back at 2026-10-08 08:11:50 UTC. Root then read the full raw as the disclosed contributor. These later actions preserve the original freeze history.
