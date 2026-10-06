# Common-source augmentation controlled by a tree decomposition

Ising 3.3.1. Research date: 2026-10-07. Inspected remote baseline: `4060cc9aa992a3ab9456849165191a791faffa8e`. Original obligation investigated: O3. The prescribed critical three-dimensional conformal-limit proposition remains unresolved.

The previous forest, periodic-cycle and articulation results leave interacting source-bearing cycles. This note takes a different route: retain the original graph and current laws, and lift their connected components to subtrees of a deterministic tree decomposition. A weighted subtree intersection estimate controls contact by the largest original bag-hitting probability. Combining it with the original one-visit identity and the already derived DSS hidden-site bound gives a uniform vanishing modulus on every bounded-treewidth family. Bags may share several vertices; cycles may share edges or faces. No Ising measure is put on a spanning tree, no spin is removed, and no cycle is integrated into an effective edge.

The finite combinatorial estimate is a weighted elimination argument for subtree intersection graphs. It is proved in full below; no literature-wide novelty is claimed for that graph-theoretic mechanism. The new project connection is to the unchanged common-source random-current law. All-field covariance maximization is an external theorem, not proved by the finite regressions.

[Source record](../input/sources/tree-decomposition-contact.json) | [Exact checker](../checks/check_tree_decomposition_contact.py) | [Self-review](review-tree-decomposition-contact.md)

## 1. Original experiment and the finite theorem

Let H=(V_H,E_H) be any finite free zero-field pair ferromagnet with arbitrary finite nonnegative couplings. Zero-coupling edges may be omitted when specifying the graph. Let w>=0 be nonzero and put

\[
 M=\sum_xw_x\sigma_x,\quad V=E_HM^2,\quad F_x=E_H[M\sigma_x],
 \qquad \delta=\frac{3V^2-E_HM^4}{2V^2}.
 \tag{1}
\]

Write Q_w for the following law of a nonempty marked vertex component K. Draw an ordered pair (a,b) with probability w_a w_b G_H(a,b)/V; draw an ab-sourced current and an independent sourceless current on H; retain the positive-support component of the marked a in their union. Repeated labels retain the mark even when the parity boundary cancels. Infeasible channels have zero weight. Let

\[
 \Theta=P_{Q_w\otimes Q_w}(K_1\cap K_2\ne\varnothing).
 \tag{2}
\]

Thus Theta uses FOUR currents in two independent augmented samples, while delta is the physical meeting probability of TWO original sourced currents. The finite switching/disentangling identities give 0<delta<=Theta<=1 for this nonzero positive source. The upper bound delta<=1 also follows from E M^4>=V^2. No fixed endpoint channel is identified with the source average.

A tree decomposition consists of a finite tree T and vertex bags B_t subset V_H such that every graph vertex occurs in at least one bag, every positive-coupling edge has both endpoints in a bag, and the bags containing any given vertex form a connected subtree of T. Empty bags are allowed. The bag-size bound is k=max_t |B_t|; its width is k-1. No minimum-width algorithm is assumed.

For a chosen deterministic decomposition define

\[
 \beta_T=\max_{t\in T}Q_w(K\cap B_t\ne\varnothing),\qquad
 b_T=\min\left\{1,\max_{t\in T}\sum_{x\in B_t}\frac{F_x^2}{V}\right\},
 \quad r_k=\min\{1,k\sqrt\delta\},
 \quad \phi(b)=2b-b^2.
 \tag{3}
\]

**Theorem 1 (original finite graph).** For every such tree decomposition,

\[
 \boxed{\delta\le\Theta\le\phi(\beta_T)\le\phi(b_T)\le\phi(r_k).}
 \tag{4}
\]

In particular, with the usual treewidth tw(H),

\[
 \boxed{\Theta\le
 2r-r^2,\qquad r=\min\{1,(\operatorname{tw}(H)+1)\sqrt\delta\}.}
 \tag{5}
\]

All source coefficients, correlations and probabilities in (3)--(5) belong to the ORIGINAL graph H. A decomposition can be selected from H,w and their deterministic spin correlations. It must not be selected after seeing either sampled current component. The theorem is not a Gibbs factorization across the bags, nor a claim that two bag traces intersect only when the original components intersect.

The first two upper comparisons use only connected sets and the one-visit identity; the final conversion to delta uses DSS. No cyclic extension of the stronger source-star invariant is assumed.

**Consequence.** For any sequence of these finite experiments, if delta_N->0 and k_N sqrt(delta_N)->0 for some valid bag-size bounds k_N, then Theta_N->0. For uniformly bounded treewidth, delta_N->0 if and only if Theta_N->0. The bound is O(k sqrt(delta)) in its nontrivial regime, without a logarithm. This is not a uniform linear estimate or an optimal Ising exponent claim.

## 2. Weighted subtree contact lemma

Let S_1,S_2 be independent samples from one probability law on nonempty connected vertex subsets of a finite tree T. Put b=max_t P(t in S). Then

\[
 \boxed{P(S_1\cap S_2\ne\varnothing)\le2b-b^2.}           \tag{6}
\]

Here the sample space is finite after identical vertex sets are combined, even if an application originally has infinitely many current-count records.

**Proof.** Root T. Every nonempty subtree A has a unique vertex g(A) of minimum depth, its gate: the unique tree path between two hypothetical distinct shallowest vertices would pass through a shallower vertex in A. List the distinct subtrees A_1,...,A_m in nonincreasing gate depth, breaking ties arbitrarily, and let p_i=P(S=A_i)>0.

If j>i and A_i intersects A_j, take a vertex of intersection. Both gates are ancestors of it; the later gate is no deeper, so the path from g(A_j) to the intersection contains g(A_i). Hence EVERY later neighbor of A_i contains g(A_i). Including A_i itself gives

\[
 p_i+\sum_{j>i:A_i\cap A_j\ne\varnothing}p_j\le b.
 \tag{7}
\]

Let R_i=sum_{j>i}p_j. The contact probability, including self-pairs, is therefore at most

\[
 \sum_i\left[p_i^2+2p_i\min\{R_i,b-p_i\}\right].         \tag{8}
\]

Because p_i<=b, for every term one has

\[
 p_i^2+2p_i\min\{R_i,b-p_i\}
 \le2\int_{R_i}^{R_i+p_i}\min\{b,s\}\,ds.                \tag{9}
\]

For R_i+p_i<=b there is equality. For R_i>=b the right minus left is p_i^2. In the intermediate case it is p_i^2-(b-R_i)^2>=0. These cover every endpoint equality as well. The intervals [R_i,R_i+p_i] partition [0,1] up to endpoints, so (8)--(9) sum to

\[
 2\int_0^1\min\{b,s\}\,ds=2b-b^2.
\]

This proves (6). No independence between individual vertex visits is used. Only the TWO samples are independent and identically distributed. \(\square\)

An additional exact check identity is useful. Put p_t=P(g(S)=t) and h_t=P(t in S). The two subtrees intersect exactly when at least one gate belongs to the other subtree. Both inclusions hold exactly when their gates coincide. Thus

\[
 P(S_1\cap S_2\ne\varnothing)=2\sum_t p_t h_t-\sum_t p_t^2.
 \tag{10}
\]

Equation (10) alone gives the weaker 2b bound; the weighted elimination establishes the subtraction b^2.

The envelope is asymptotically sharp for GENERAL subtree laws. On a star with m leaves, choose the whole star with probability a in (0,1), and each singleton leaf with probability (1-a)/m. Then

\[
 b=a+(1-a)/m,\quad
 P(S_1\cap S_2\ne\varnothing)=2a-a^2+(1-a)^2/m,
\]
\[
 \phi(b)-P(S_1\cap S_2\ne\varnothing)
 =(1-a)^2(m-1)/m^2\longrightarrow0.                       \tag{11}
\]

This is not asserted to be an Ising source-component law. It certifies the combinatorial envelope, not sharpness of (5). Connectedness and independence are indispensable: the three equally weighted sets {0,1},{1,2},{0,2} all meet pairwise and have b=2/3, contradicting 1<=8/9 if disconnected sets on a path were admitted. Identical, dependent uniform singleton samples give contact one with b=1/m.

## 3. Lift actual components without changing their law

For a connected nonempty vertex set K of H define its bag trace

\[
 \mathcal T(K)=\{t\in T:B_t\cap K\ne\varnothing\}.
 \tag{12}
\]

This is a connected nonempty subtree. Indeed each x in K contributes its nonempty connected bag subtree; for adjacent x,y in a connecting path inside K those two subtrees overlap in a bag containing their edge. Their union is consequently connected. The running-intersection and edge-cover conditions are both used. A list of small bags that merely covers the edges does not suffice.

If K_1 cap K_2 is nonempty, a common vertex occurs in a bag, so their traces intersect. The converse is unnecessary and may fail. The independent original samples induce independent identically distributed traces. Applying (6) gives Theta<=phi(beta_T).

The finite current one-visit identity, Aizenman--Duminil-Copin Eq. (A.10), after the exact G-weighted source contraction is

\[
 Q_w(x\in K)=\frac{F_x^2}{V}.
 \tag{13}
\]

The sourced-current denominator cancels the G(a,b) in the pair law. It holds on diagonal source channels with their marks. Union bounding within each deterministic bag gives beta_T<=b_T. Since phi is increasing on [0,1], this proves the first two upper comparisons in (4).

The result is valid for arbitrary current-count laws with the displayed support properties because only their projected finite vertex-set law is used. In particular no total-variation convergence of infinite currents, Markov property of current restrictions across a separator, or induced-source cancellation is required.

## 4. Reconstruct the hidden-site consequence of DSS

For completeness, the precise adopted deduction is rederived. Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3, Eq. (1.4), proves on every finite pair ferromagnet

\[
 \operatorname{Cov}_g(\sigma_a,\sigma_b)\le G_H(a,b)
 \quad\text{for EVERY signed field vector }g.             \tag{14}
\]

The analytic function on the left is maximized at zero. Its Hessian is kappa_4(sigma_a,sigma_b,sigma_i,sigma_j), hence its negative is positive semidefinite. Contract the fixed a,b legs with the nonnegative coefficients w_a w_b to obtain

\[
 T_{ij}=-\kappa_4(\sigma_i,\sigma_j,M,M)\succeq0,\qquad
 T_{xx}=2F_x^2,\qquad w^TTw=2\delta V^2.
\]

Writing D_x=-kappa_4(sigma_x,M,M,M), matrix Cauchy--Schwarz gives

\[
 D_x^2\le4\delta V^2F_x^2.                               \tag{15}
\]

The additional pinned third-cumulant inequality D_x>=2F_x^3 can be obtained from classical GHS, or entirely from (14) as follows. For finite nonnegative fields g, add a free ghost spin * with couplings g_i to i. Conditioning it plus gives the field-g model. Apply the negative-fourth-cumulant Hessian to the fixed pair (*,b). Its ghost column is 2m_b m_i and its ghost diagonal is 2m_b, where m_i=E_g sigma_i. Its ghost Schur complement is exactly [-kappa_{3,g}(sigma_b,sigma_i,sigma_j)] and is positive semidefinite. The case m_b=0 follows from the principal submatrix or by continuity. Contracting with nonnegative w gives kappa_{3,g}(M,M,M)<=0. Send the field at x to plus infinity and use zero-field spin flip:

\[
 \kappa_{3,x+}(M,M,M)=-D_x+2F_x^3\le0.
\]

All limits here involve finitely many bounded spins. If F_x>0 combine this with (15), divide and square; if F_x=0 use its zero interpretation. Thus, including sites with w_x=0,

\[
 \boxed{F_x^4\le\delta V^2,\qquad F_x^2/V\le\sqrt\delta.} \tag{16}
\]

This is the same scoped deduction already recorded in `field-curvature-and-pinning-budget.md`, Sections 2--4, and the preceding cycle-cut proof. The external theorem is not re-proved here; historical labels are not independent verification. Equation (14) is an entrywise all-signed-field statement; a covariance Loewner order for arbitrary signed fields or a bond-deletion order is NOT inferred. The ghost argument preserves ferromagnetic couplings.

For every bag of size at most k, (16) gives sum_B F_x^2/V<=k sqrt(delta). Capping at one and applying phi proves the rest of (4), then minimizing the integer bag-size bound proves (5).

## 5. Genuine multi-vertex interfaces now covered

The theorem is not restricted to articulation trees or two-terminal root channels. For example, the two-row ladder with columns (a_i,b_i), all horizontal and vertical edges retained, has the following path of bags:

\[
 \{a_i,b_i,a_{i+1}\},\quad\{b_i,a_{i+1},b_{i+1}\},\qquad i=1,\ldots,m-1.
 \tag{17}
\]

The bags have size three, cover all edges, and the bags containing any vertex are consecutive. Thus the unchanged ladder with arbitrary finite ferromagnetic couplings and ANY common nonnegative source satisfies (4) with r=min{1,3 sqrt(delta)}. It can contain arbitrarily many source-bearing squares sharing edges. Its feedback vertex number grows with its length, so the previous bounded-feedback-vertex criterion does not supply this statement.

More generally, take the full nearest-neighbor tube {1,...,b}^2 times {1,...,m} in Z^3, with m>=2. Bags consisting of TWO consecutive cross-sections, arranged on a path, have size 2b^2 and satisfy all decomposition axioms. Hence

\[
 \boxed{\Theta\le\phi(\min\{1,2b^2\sqrt\delta\}).}         \tag{18}
\]

No edge is removed. For b=2 this includes arbitrarily long chains of cubic cells sharing ENTIRE FACES, with source on arbitrary vertices and independently variable couplings. These are finite free tube models, not marginals of the infinite three-dimensional critical state. For each fixed b, their vanishing-defect sequences have vanishing augmented contact. When b grows, b^2 sqrt(delta)->0 is sufficient; it has not been proved for isotropic critical boxes.

There is also a cleaner bounded-feedback consequence. If deleting k vertices leaves a forest, start with its size-two edge bags (and singleton bags for isolated vertices) and add all k deleted vertices to every bag. Connect decomposition components into one tree, and include a bag of just the deleted set if necessary. This gives maximum bag size at most k+2. Therefore (4) removes the previous entropy logarithm on this class:

\[
 \Theta\le\phi(\min\{1,(k+2)\sqrt\delta\}).                \tag{19}
\]

The earlier source-sensitive deletion theorem remains useful and is not refuted or modified; a chosen cut can have a smaller actual source cost than a worst bag bound. Forests and isolated cycles retain their sharper already proved linear comparisons.

## 6. A quantitative obstruction and the original critical target

Equation (4) can be inverted without any critical assumption. For EVERY deterministic tree decomposition,

\[
 \boxed{\beta_T\ge1-\sqrt{1-\Theta},\qquad
 (\operatorname{tw}(H)+1)\sqrt\delta
 \ge1-\sqrt{1-\Theta}.}                                  \tag{20}
\]

Thus a family with Theta>=theta_0>0 and delta->0 must develop unbounded decomposition width, at least [1-sqrt(1-theta_0)]/sqrt(delta)-1. This is a necessary complexity statement, not an independent positive lower bound on Theta.

For the original critical cubic source, the missing assertion remains a modulus independent of source scale and of growing three-dimensional interfaces. An isotropic box can be decomposed into two-layer bags, but those bags grow in size like the square of its side. Substituting such a growing width into (5) does NOT make Theta tend to zero merely from delta->0. A finite-width tube is not a harmless approximation to the full critical Gibbs law. No vanishing omitted-current or boundary error for that replacement is established here.

The weighted version b_T in (3) leaves a precise alternative: exhibit a deterministic decomposition whose ORIGINAL maximum bag-hit/source cost tends to zero on a hypothesized vanishing-defect branch. No such decomposition is proved for the actual critical lattice, and (20) shows why an independent positive augmented-contact theorem would obstruct it. The inherited sub-bubble power-law collision criterion is not a premise of any new theorem in this note.

This resolves the common-source vanishing comparison on bounded-width graphs without doing a separate current-sector elimination for each cyclic block. It supplies neither a uniform all-graph linear comparator nor a positive physical critical defect. O1--O5 remain open.

## 7. Evidence and publication boundary

The checker pins the unchanged source-fan finite spin/current oracle by SHA-256 before import. Independent spin sums give V,F and the fourth defect; exact current weights in the zero, positive-even and odd classes sum ALL integer multiplicities and give the actual source-weighted augmented component law. The six physical fixtures include an unequal ladder, several source-bearing triangles sharing an edge, K4, an isolated source component, a hidden source-free center and a zero-coupling branch. They check the one-visit formula, each hidden-site bound, the original-to-trace inclusion, every running-intersection condition and the full weighted elimination inequality.

Separately every labeled tree on at most five vertices is tested with two different exact rational subtree laws, giving 292 probability laws. Each law is evaluated by a direct pair sum, an independent gate-membership expression and the elimination integral. A star family checks geometric sharpness algebraically. Disconnected-set and dependent-sample counterexamples remain explicit failures; invalid bags are rejected. Several larger tubes are checked ONLY as combinatorial decompositions, not by a claim of large-spin enumeration.

These are finite regressions, not proofs of the external DSS theorem or a critical limit. The general results rely on the written argument above. Review is self-review and independent finite computation, not independent-agent, external-referee or proof-assistant certification. All peer units remain read-only and equal-status. Ordinary Git failed local DNS; publication uses a checked remote parent if the GitHub write action succeeds. A full checkout/consistency run and central generated-view regeneration are not claimed; no verifier is weakened. Actual branch operations and replay hashes are recorded after execution.
