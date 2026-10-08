# True component deletion and cloud variance on three-port cell trees

Research batch 16, 2026-10-08 UTC. Author: this unit's root. This manuscript is a new author contribution, pending separate complete non-author review at its first freeze. The finite first-discovery identity and constants are credited to the already published CF/BT proofs of unit 3.3.2. Its ST proof supplies the same architecture and its exact current factorization; ST's soft prediction theorem is not a premise of the new deletion argument. All other units were read-only.

The new point is a different sufficient condition from hereditary arbitrary-domain multihit monotonicity. A genuine component containing a junction can only damage a cell by removing at least one of its junctions. If the cell has at most three junctions, at most two survive. Its surviving terminal partition is therefore controlled by the original two-point GKS inequality. Independent cell restrictions then give a monotone coupling of terminal partitions on precisely these admissible deletions. With every seed and every nonzero observer weight at a junction, this yields the full multiseed variance bounds, even when each individual cell has arbitrarily complicated interior cycles.

This proves no unrestricted cubic comparison or positive critical fourth amplitude. In particular an interior observer cannot be treated as an interface without checking the three-junction bound again.

## 1. Original law, graph architecture and statement

Let H be a finite simple loopless graph, with free boundary, zero field and finite nonnegative edge couplings. Partition its edges into finite cells H_e. There is a fixed set J of junction vertices. Each cell has a specified set J_e of at most three junctions; its other vertices are private to that cell. Distinct cells meet only at their common designated junctions, and their bipartite incidence graph (junction nodes, cell nodes, and incidences u in J_e) is a forest. There are no other edges. Isolated junctions, disconnected cells, and zero couplings are allowed. A component of a cell meeting no junction is an unobserved independent factor. A cell with no junction may also be retained as such a factor.

Sample two independent original sourceless integer currents on H, each with the factorial weights and its own original vacuum partition function. Positive support means n_1+n_2>0, not parity of the sum. A complete component contains its root even when isolated. All spin covariances G_D below are those of the actual free zero-field Ising graph D with the inherited couplings.

Fix deterministic seeds T contained in J and nonnegative weights g supported on J. The seed list has distinct geometric vertices; repeated appearances would only be redundant. For a full positive-support component C put g(C)=sum_{z in C}g_z and define

\[
 M=\sum_C g(C){\bf1}_{\{C\cap T\ne\varnothing\}},\qquad
 \mu=E_H^{00}M,\qquad
 S=E_H^{00}\sum_C g(C)^2{\bf1}_{\{C\cap T\ne\varnothing\}},
 \qquad
 \Lambda=\|\operatorname{diag}(\sqrt g)G_H
                     \operatorname{diag}(\sqrt g)\|.
 \tag{CV1}
\]

The matrix may be restricted to J since all other weights vanish. This is the original spin covariance, not a covariance inferred from the sampled support. Explore seeds in a fixed order, skipping those already removed, and reveal each newly reached complete two-current component. On the true induced complement D_i at a reached step, let

\[
 X_i=g(C_{t_i}),\qquad
 m_i=E[X_i\mid\mathcal F_{i-1}]
       =\sum_{z\in D_i}g_zG_{D_i}(t_i,z)^2,
 \qquad A=\sum_i m_i,
 \qquad N=M-A.
 \tag{CV2}
\]

Skipped steps are zero. The full zero crossing record in BOTH currents is part of the filtration. The theorem is

\[
 \boxed{\quad \operatorname{Var}_H^{00}M\le S\le2\Lambda\mu,
 \qquad \operatorname{Var}_H^{00}A\le8\Lambda\mu.\quad}
 \tag{CV3}
\]

There is no dependence on the number of seeds, cells, junctions, private vertices, cycles inside a cell, or depth of the incidence forest. The constants 2 and 8 are inherited from CF/BT's general one-component estimate and martingale calculation; no optimality is claimed. The earlier forest constants 1 and 4 remain valid when H itself is a forest.

## 2. Exact product law at the level needed

For either sourceless integer current, the restriction to each cell is sourceless. To see this, prune a leaf cell of a finite incidence tree. All its private vertices have even restricted degree. Every junction except its possible attachment to the unpruned graph has all remaining incident edges in this cell; cells previously removed contributed even degree at their attachments. Thus every vertex but possibly the last attachment has even cell degree. The parity sum on a finite graph forces the last degree even as well. Disconnected pieces of the cell do not alter this argument. Remove it and continue. Conversely, independently specified sourceless cell currents concatenate into a sourceless global current.

The admissible integer configurations are therefore a product, and factorial edge weights and vacuum normalizers factor over the cells. This holds separately for the two independent colors. Shared isolated vertices contribute current partition one, with no factor two from spin counting. If an edge coupling is zero its count is identically zero; no impossible odd event is conditioned upon.

For a cell let Pi_e be the random partition of J_e induced by connectivity in its full two-current positive support. Its blocks can use private vertices. The Pi_e are independent. The partition of J induced by the full H support is the join of these independent local equivalence relations. Every junction-to-junction path decomposes into paths inside cells, and conversely each cell relation is realized by such a path. This proves the exact join description. We use no stochastic ordering of all occupied edges.

The same statements hold after any deterministic edge or vertex deletion: keep the ORIGINAL cells and their actual surviving graphs. Their incidence graph is a subforest; a cell can become disconnected, and surviving private pieces may be independent factors. This is the ST factorization reconstructed here, not its soft two-port inequality or a claim about a cyclic incidence graph.

## 3. The admissible deletion lemma

Call a deterministic removed vertex set C admissible if

\[
 C\cap V(H_e)\ne\varnothing
       \quad\Longrightarrow\quad C\cap J_e\ne\varnothing
 \quad\hbox{for every cell }e.
 \tag{CV4}
\]

Empty C is admissible. In particular it contains no vertices of a zero-junction cell. This hypothesis concerns the fixed decomposition and the actual removed vertices. It is not asserted for an arbitrary set of private vertices.

For such C, every damaged cell has at most two surviving junctions. Write J'_e=J_e minus C. In the original cell law let Pi_e restricted to J'_e mean restriction of the original equivalence relation. That relation may connect two surviving junctions through a removed junction; this is legitimate in the larger graph H. In the smaller cell H_e minus C let Pi'_e be its true vacuum terminal partition. Then there is a coupling under which

\[
 \Pi'_e\preceq\Pi_e|_{J'_e}
 \quad\hbox{for every }e,
 \tag{CV5}
\]

where the order is refinement: any two vertices joined on the left are joined on the right.

Here is the entire local argument. An undamaged cell has exactly its original partition, so use equality. In a damaged cell with zero or one surviving junction the relation is deterministic. If the two distinct surviving junctions are u,v, the smaller partition has only one Bernoulli choice. Its joining probability is

\[
 p'_e=G_{H_e\setminus C}(u,v)^2
       \le G_{H_e}(u,v)^2=p_e.
 \tag{CV6}
\]

The equalities are original double-vacuum singleton switching; the inequality is ordinary two-point GKS after restoring the deleted vertices and their edges, with the same finite nonnegative couplings. The larger probability describes the RESTRICTION of its original terminal partition, including paths through any third original terminal. A shared uniform variable couples the two Bernoulli choices. This also works if a surviving cell is disconnected, or either probability is zero. Whole-cell disconnectedness alone does not set the terminal covariance to zero: only disconnection of this retained pair does so.

Choose these local couplings independently. The smaller partitions then have their exact product law, and the larger restricted partitions have the marginals of the exact original product law. If desired each larger restricted partition can be extended to the full Pi_e by its ordinary finite conditional distribution. This preserves the full original product law. Taking joins and restoring the removed junctions can only add connections. Hence for every surviving junction x and any original target set T contained in J,

\[
 P_{H\setminus C}^{00}(x\leftrightarrow T\setminus C)
       \le P_H^{00}(x\leftrightarrow T),\qquad
 \mu_{H\setminus C}(T\setminus C)\le\mu_H(T).
 \tag{CV7}
\]

The second inequality sums nonnegative weights on surviving junctions and then adds the nonnegative terms from deleted observers on the right. These are comparisons of two original unconditioned laws on their specified graphs. The coupling need not coincide with a restriction of any previously sampled current. No private-source renormalization, current FKG, general covariance Loewner comparison, or unrestricted deterministic-domain multihit theorem enters.

More generally CV5--CV7 remain valid if the original cells have more junctions but every damaged cell in this particular admissible deletion has at most two surviving junctions. The uniform theorem CV3 uses at most three originally because a newly removed component may remove just one terminal of a cell; there must then still be at most two survivors.

## 4. Why every relevant complete component is admissible

Let C be a connected vertex set in H containing at least one junction. Suppose it contains a private vertex v of H_e. Choose a path contained in C from a junction in C to v. If it starts at a junction of H_e, that junction is already in C intersect J_e. Otherwise take its last entrance into H_e. Cells have disjoint private vertices and meet only at designated junctions, so that entrance is at a junction of H_e lying in C. Thus any cell touched through a private vertex has a removed junction. A touched junction itself belongs to J_e by definition. This proves CV4. A connected C of this kind cannot touch a zero-junction cell.

The path is a path of the ACTUAL graph; no assertion about a spin or current probability is needed. In particular, a complete positive-support component reached from a junction is such a connected set. Isolated reached junctions also satisfy CV4. A union of any number of these components is admissible, since the property is preserved under unions.

At a later exploration step keep the original cells restricted to the true remaining graph and keep their surviving junctions. This again has at most three junctions per cell. The next complete component starts at a surviving seed junction and is connected in this actual remaining graph, so the same argument applies. An untouched private component has no observer or seed and need not be removed. This verifies admissibility at every step of CV2, with no random favorable-geometry event.

The implication does not state that every deterministic domain is admissible. For example deleting one private vertex inside a cell while retaining all its junctions generally violates CV4. We have proved precisely what complete components rooted at the marked junctions require.

## 5. Ordered pairs and the nonpositive different-component remainder

For any finite graph, expose the entire original positive two-current component C_z of a root z. The record includes both zero crossing counts. Its complement is exactly two independent original vacuum currents on H minus C_z, with the true restricted seeds and observer. This follows by factorization of the integer weights conditional on the internal record. Summing that record retains the same complement law conditional on its vertex set. Set I_z=1{C_z intersects T}.

Expanding the square by ordered observer pairs gives the exact general identity

\[
 E M^2=S+
    \sum_z g_z E\left[I_z\,
          \mu_{H\setminus C_z}(T\setminus C_z)\right].
 \tag{CV8}
\]

The first term includes all pairs in one component, including diagonals. The second includes all different-component ordered pairs; there is no missing factor two. Any z with g_z>0 is a junction. Its C_z is admissible whether or not it meets a seed. By CV7 each displayed remaining mean is at most mu. Consequently

\[
 E M^2\le S+\mu^2,\qquad
 \mathfrak R:=\operatorname{Var}M-S\le0.
 \tag{CV9}
\]

This is a pointwise numerical bound on the true remaining mean for each possible component set, proved using a separate coupling of original cell laws. It is not inferred from the mere fact that sampled crossing currents are zero. It does not require a sign for a covariance of two random support events or independence between different random components of one cell.

Relative to CF14 and BT13, the new input is CV7 on the admissible component deletions. Those variance identities and their constants are explicitly reused. BT's stronger hereditary comparison on every deterministic domain is sufficient but unnecessary for this argument.

## 6. Single-component control and predictable cost

The retained general two-visit estimate is

\[
 P_D^{00}(t,z,w\hbox{ in one component})
   \le2G_D(t,z)G_D(t,w)G_D(z,w).
 \tag{CV10}
\]

It includes all repeated labels and zero correlations. This is the established CK/VC input reconstructed and applied in CF and its full review; this manuscript does not claim a new full CK-primary audit. Given the true remaining domain, multiplication by g_zg_w and summation yields E[X_i^2|past]<=2 Lambda_g(D_i)m_i. GKS gives entrywise domination of G_D by G_H after extension by zero. Taking absolute values of a Rayleigh vector for the nonnegative weighted matrix proves Lambda_g(D_i)<=Lambda. This is an operator-norm comparison and does not assert Loewner domination of the covariance matrices.

Every seeded component is discovered exactly once. Original singleton switching and complete-component factorization give E A=mu and

\[
 S=E\sum_i X_i^2\le2\Lambda\mu,\qquad
 E N=0,\qquad
 E N^2=S-E\sum_i m_i^2\le2\Lambda\mu.
 \tag{CV11}
\]

The centered increments are orthogonal martingale differences. It is not asserted that A and N are orthogonal. Since A-mu=(M-mu)-N, the L2 triangle inequality and CV9--CV11 give

\[
 \operatorname{Var}A
 \le\left(\sqrt{\operatorname{Var}M}+\sqrt{E N^2}\right)^2
 \le8\Lambda\mu.
 \tag{CV12}
\]

This proves CV3. The sharper intermediate bound (sqrt(S)+sqrt(S-E sum_i m_i^2))^2 is also valid. On a forest the exact three-point connection equals the product in CV10 without the coefficient two, yielding the already established constants one and four. Empty seeds, zero observer, or mu=0 have the appropriate zero identities. On an edgeless graph with seeded positive observer mass, M=A is deterministic and both variances vanish, but S need not vanish.

## 7. Actual residual kernels and the boundary of the gain

There is also an unrestricted-graph two-seed corollary of the same ordered-component identity. On ANY finite original free zero-field ferromagnetic graph, allow arbitrary nonnegative observer weights on all vertices, but assume |T|<=2. On the event C_z meets T, at most one target t survives. If none survives its remaining mean is zero. Otherwise singleton switching and GKS give

\[
 \mu_{H\setminus C_z}(\{t\})
 =\sum_{w\notin C_z}g_wG_{H\setminus C_z}(t,w)^2
 \le\sum_wg_wG_H(t,w)^2
 =\mu_H(\{t\})\le\mu_H(T).
 \tag{CV13}
\]

Thus CV8--CV12 prove Var M<=2 Lambda mu and Var A<=8 Lambda mu on every such graph, without any cell or junction restriction. This statement needs the comparison only on the event I_z=1; it asserts nothing about arbitrary deleted components avoiding T. It includes T empty, one target and all repeated observer labels. If used conditionally in a critical source experiment, the ACTUAL geometric seed set must have at most two elements before its vacuum continuation. Replacing a larger set by two chosen representatives can discard cloud mass and gives no such comparison for the original larger cloud. This corollary does not make the many-seed CK budget vanish. Its deduction is recorded here as an author-side supplement to the new three-port theorem, without an external-priority claim.

One may apply CV3 conditionally whenever a separately proved experiment leaves two ORIGINAL vacuum currents on an actual finite graph having the specified architecture, with every surviving seed and nonzero observer at its junctions. Edge deletions can be included from the start by restricting each original cell. Subsequent actual components then satisfy the argument above. All random stopping records and source weights must remain when such conditional inequalities are averaged.

In particular the formula does not assert that the original critical cubic NS residuals have this architecture. One cannot declare sampled closed edges absent interactions, choose a spanning cell tree, or promote arbitrary interior ports and observers without rechecking the three-junction constraint. The new class is different from BT's blocks of size at most four or simple cycles: it allows arbitrary dense interiors behind at most three junctions, but restricts all marked observers and seeds to those junctions. It also differs from ST's reverse first-hit result: the local input here is just the surviving TWO-terminal partition comparison, not its two-soft-exit Gram inequality.

Even an applicable conditional variance bound does not itself control the square of the conditional mean over the original source record. The full second-moment budget is E M^2=E Var(M|record)+E(E[M|record])^2. Later verified occupation estimates may address that second term in a specified source experiment, but they are not assumed or proved in this theorem. No susceptibility-scale second moment for the unrestricted critical model follows here.

Nor is a positive normalized fourth deficit produced by CV3. For m isolated spins and unit source weights, V=m and delta=-kappa_4/(2V^2)=1/m while the graph is in the theorem's class. This finite normalization example illustrates the missing amplitude premise; it is not an example against the prescribed critical model. The original pure-power, full-real-mesh, non-Gaussian full conformal-limit goal remains open.

## 8. Exact sources, independent scope and failed extensions

The following complete peer main/review bodies were actually fetched at commit dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa, tree eac6d49022d2d148ba8cfea6e1bade0cf8bce6c2, from research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/. Full content identities and actual reading ranges are preserved in the batch16 source record.

| Source | Actual Git blob | Bytes / LF | Role |
| --- | --- | ---: | --- |
| vacuum-cloud-variance-on-cactus-graphs.md | 4420fa71dc1320f2a055146d6facc5179abcfe73 | 20205 /194 | Complete main. CF9--CF14 give the ordered square, scalar/Gram budget and variance interface. The cactus coupling is not used as a comparison for our cells. |
| review-vacuum-cloud-variance-on-cactus-graphs.md | 1d7ece34ae17f5a1f6f8d344b50c24cba822b9b7 | 29716 /170 | Complete review and final binding, with its bounded ancestral reading distinguished. |
| articulation-vacuum-cloud-comparison.md | 7cd9821aef31265b326e36217820f5832faf5ba8 | 26054 /215 | Complete main. BT's hereditary-domain closure motivated identifying the weaker set of deletions actually needed in its variance argument. |
| review-articulation-vacuum-cloud-comparison.md | 3b77def6081aa013e265a94d0fe64358d7cecf40 | 33020 /171 | Complete review and canonical binding. No use of its recorded finite numerical cases. |
| soft-two-port-prediction-cell-trees.md | c7da28e9ea40c8ed6a71159061b5991c31205242 | 28621 /235 | Complete main. The same cell architecture, original vacuum factorization, true-deletion and junction qualifications; its soft comparison ST7 is not needed for CV. |
| review-soft-two-port-prediction-cell-trees.md | 81642314eb879b4777163f2a60dd40cb3482ee29 | 35834 /199 | Complete review and canonical binding, including the distinction between this unit's RT/FH and the peer's new ST. |

The new CV4--CV9 coupling and its component-access proof were derived by this unit's root after these reads. Reconstructing the peer sources is contributor-side input to CV, not an independent review of this new manuscript. The peer ST author's post-freeze virtual-star discussion is neither fetched nor used. Our published RT/FH and TC/TR interfaces were retained at their established scopes; a three-terminal current trace on an arbitrary cyclic quotient is not being assumed.

Three discarded shortcuts are recorded explicitly. First, merely knowing local pairwise connection probabilities increase would not order a partition with three or more surviving terminals; the proof uses the fact that every damaged cell has at most TWO survivors. Second, an arbitrary deletion of private vertices can damage a cell without reducing its terminal count; that deletion is excluded by CV4, while actual marked complete components satisfy it by a path argument. Third, independence of local original vacuum laws requires the incidence forest (or a separately established product law); it cannot be extended to a cyclic quotient by informal cell decimation.

No numerical fit, current-count truncation, random search or exhaustive literature-priority claim forms part of this proof. The new analytic argument is preserved for a separate complete review before adoption. At this author freeze no remote publication or Forum event is asserted.
