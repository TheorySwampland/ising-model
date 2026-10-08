# Soft two-port prediction and trees of three-terminal cells

Research date: 2026-10-08. Unit Ising 3.3.2. Author: occupied_proof_review, with root's author-side direction and covariance-compression proposal. Root requested the comparison with peer FH/RT, proposed isolating the exact soft-target certificate instead of using hard-target comparison or cloud monotonicity alone, and supplied the subtree-noise compression to check. The present writer derived the two-port certificate from the complete-root deletion identities and reconstructed the cell-tree closure. Neither contributor supplies the independent review of this manuscript. Independent review was pending at author freeze; see the subsequently completed [non-author review](review-soft-two-port-prediction-cell-trees.md) and its separate exact raw/canonical binding.

Peer RT already proves q_t(B)<=p_t(B)<=2q_t(B) on forests and trees of two-terminal cells, as well as on every finite graph when an observed separator of size at most two suffices. In particular its arbitrary-graph two-HARD-target result is not new here. The new local statement is stable under two noisy descendant observations, with their original covariance strengths. This gives the same sharp factor two on tree arrangements of arbitrary THREE-terminal cells, when root and observed sites are junctions. All comparisons concern the original double-vacuum law and the actual spin Gram matrix on the same finite graph.

The result does not prove the comparison on every graph, on every graph from the earlier BT cloud-monotonicity class, or on the unrestricted critical NS remainder. It supplies a finite first-hit mean comparison in its stated class, not a positive critical Binder amplitude.

## 1. The finite quantities and the retained hard-target boundary

Let H be a finite graph, with finite nonnegative ferromagnetic couplings, zero field and free boundary. Let G be its spin covariance. Under two independent original sourceless currents write C_x for the complete positive-support component of x, including a possible isolated singleton. For a deterministic observed set B,
\[
 p_H(x,B)=P_H^{00}(C_x\cap B\ne\varnothing),\qquad
 q_H(x,B)=G(x,B)G(B,B)^{-1}G(B,x).                              \tag{ST1}
\]
Use p=q=0 when B is empty, and p=q=1 when x belongs to B. At finite coupling every spin atom has positive probability, so the Gram matrix of distinct observed spins is positive definite. Thus the inverse is well-defined. The quantity q is the squared norm of the best LINEAR spin prediction, not the full conditional predictor. The retained HP12--13 theorem gives q<=p on every finite graph; the new work below proves a reverse direction on a stated architecture.

For orientation, take B={u,v}, with x,u,v distinct, and set
a=G(x,u), b=G(x,v), c=G(u,v). Then 0<=a,b,c<=1 and c<1. The already proved RT18 argument is
\[
 p_H(x,\{u,v\})\le a^2+b^2,\qquad
 q_H(x,\{u,v\})=\frac{a^2+b^2-2abc}{1-c^2}
                 \ge\frac{a^2+b^2}{1+c}.
                                                                    \tag{ST2}
\]
Hence p<=2q for two hard targets on ANY such finite graph. The singleton case is p=q=G(x,u)^2. RT also proves that an observed separator of at most two sites may replace a larger B; the separator must be contained in B. No new hard-target theorem is claimed by restating ST2.

The insufficiency for a cell closure is precise. Subtrees attached to different cell junctions do not normally observe those junction spins exactly. Their prediction energies can be strictly between zero and one, while their current-hit probabilities can be up to twice those energies. Hard-target ST2 does not by itself compare this pair of soft inputs.

## 2. A three-site current inequality from the true deleted graph

Retain distinct x,u,v in an arbitrary finite H. Put
d=P_H^{00}(x,u,v all belong to one component).
Expose the complete double-vacuum component C_x and set A=H\setminus C_x. Define Y=G_A(u,v), extended by zero if either endpoint is removed. The exact finite identities are
\[
 E^{00}Y=c-ab,\qquad
 E^{00}Y^2=c^2-d,\qquad
 0\le Y\le c.
                                                                    \tag{ST3}
\]
The first identity is HP's complete-component clearing formula combined with the singleton rank-one identity. For the second, singleton switching gives P_H^{00}(u connected to v)=c^2. On that event either their common component contains x, with probability d, or it avoids C_x. In the latter case both endpoints survive, and conditional on the COMPLETE record of C_x the two unrevealed currents are fresh vacuums on the actual induced A; their u-to-v connection probability is G_A(u,v)^2. Averaging gives exactly the second equality. If an endpoint is deleted its zero convention agrees with this partition. The last inequality is finite GKS under restoring the removed couplings.

Since Y^2<=cY, one obtains
\[
 \boxed{\qquad d\ge abc.\qquad}                                  \tag{ST4}
\]
This uses a first and a second moment of a correlation on the same genuine complement. It does not assume positive association of current events, multihit deletion monotonicity, any higher Ursell input, or independence of different components. Zero correlations and zero couplings cause no division. The same three-site bound is compatible with earlier own three-source deletion calculations; no priority claim is made for it.

## 3. The full two-soft-port certificate

For strengths s,t in [0,1], define the algebraic prediction energy
\[
 Q_H(s,t)=\frac{a^2s+b^2t-2abc\,st}{1-c^2st}.
                                                                    \tag{ST5}
\]
The formula includes s=0 or t=0, and Q_H(0,0)=0. When both strengths are positive, it is exactly
G(x,{u,v})[G({u,v},{u,v})+diag((1-s)/s,(1-t)/t)]^{-1}G({u,v},x).
The denominator is positive because c<1. Strength one is a noiseless observation of its actual junction spin; strength zero is an omitted port.

This matrix formula makes Q_H nondecreasing in each strength: increasing a positive strength decreases the nonnegative diagonal noise matrix, and matrix inversion reverses the positive-definite order. Zero-strength endpoints follow by continuity or the displayed formula. This is an order statement about finite Gram matrices, not a stochastic comparison of currents.

Independently of the cell currents, declare u available with probability r_u and v available with probability r_v, using independent Bernoulli variables. The resulting hit probability is exactly
\[
 H_H(r_u,r_v)
 =a^2r_u+b^2r_v-d\,r_ur_v
 =E_{\mathrm{Bern}(r_u,r_v)}
       p_H(x,\{u:\zeta_u=1\}\cup\{v:\zeta_v=1\}).
                                                                    \tag{ST6}
\]
This follows by inclusion-exclusion and ordinary singleton switching. It is nondecreasing in each availability probability, either by a common-uniform Bernoulli coupling or directly because d<=min(a^2,b^2). The independent Bernoulli variables will later describe independent descendant subtrees; no independent-cluster hypothesis is being made inside H.

**Soft certificate.** For every s,t in [0,1],
\[
 \boxed{\quad
 H_H(\min(1,2s),\min(1,2t))\le2Q_H(s,t).
 \quad}                                                         \tag{ST7}
\]
More generally ST7 bounds H_H(r_u,r_v) whenever 0<=r_u<=min(1,2s) and 0<=r_v<=min(1,2t).

To prove it, put s'=min(s,1/2) and t'=min(t,1/2). By ST4,
\[
 \begin{aligned}
 H_H(2s',2t')
 &\le2a^2s'+2b^2t'-4abc\,s't'\\
 &=2(1-c^2s't')Q_H(s',t')
 \le2Q_H(s',t')\le2Q_H(s,t).
 \end{aligned}                                                   \tag{ST8}
\]
The middle factor lies in (0,1], and Q_H is nonnegative because it is a projection energy in its Gram representation. The first expression H_H is also nonnegative. This proof includes absent ports, zero covariance, and noiseless inputs without taking an inverse at strength zero. For one port the exact expressions are H_H(r_u)=a^2r_u and Q_H(s)=a^2s, so the same certificate is immediate.

ST7 is stronger than using ST2 separately on the possible hard target sets and averaging: the prediction energy in ST7 uses the descendant information strengths before any random target is chosen. The certificate concerns exactly the OR of two soft descendant hits and its compressed linear predictor.

## 4. Why the noisy Gram formula is the actual subtree compression

Consider a finite zero-field graph made by attaching disjoint descendant graphs H_u to a parent cell at distinct single vertices u. Their interiors are disjoint and have no cross edges or second attachment to the cell. Let B_u be the observed vertices in H_u, and define
Y_u=Proj_span{sigma_b:b in B_u} sigma_u, with q_u=E Y_u^2.
Attaching a zero-field graph through one vertex does not change its standalone spin marginal: summing the other side gives a spin-flip-invariant constant independent of that attachment spin. Thus the q_u and Y_u coefficients can be computed in the actual standalone descendant graph.

Because the attachment spin is fair and every spin linear combination is odd, the projection identities give
\[
 E[Y_u\mid\sigma_u]=q_u\sigma_u,\qquad
 E(Y_u-q_u\sigma_u)^2=q_u(1-q_u).
                                                                    \tag{ST9}
\]
The residual Y_u-q_u sigma_u has conditional mean zero given sigma_u. Spatial Markov factorization through the single attachment makes it orthogonal to EVERY parent-cell spin. Distinct descendant residuals are also mutually orthogonal: conditional on all parent-cell spins their descendants are independent and the residual conditional means are zero. Only these exact covariance facts, not independent Gaussian or independent spin noises, are used.

There is no missing information from the other observed directions of a subtree. If L is a linear combination of its observed spins orthogonal to Y_u, then
Cov(L,sigma_u)=Cov(L,Y_u)=0, because Y_u is the projection of sigma_u. Oddness gives E[L|sigma_u]=0. Such L is orthogonal to the parent cell, to every other subtree's observed span, and to Y_u. Hence this whole orthogonal complement contributes nothing to predicting a parent-cell spin. If q_u=0, the entire observed span has this property and that port may be omitted. If q_u=1, Y_u=sigma_u in L2 and no residual noise remains.

For q_u>0 set Z_u=Y_u/q_u. Their Gram matrix and covariance with a parent-cell spin x are
\[
 E Z_uZ_v=G_{\rm cell}(u,v)\ (u\ne v),\qquad
 E Z_u^2=1/q_u,\qquad
 E[\sigma_x Z_u]=G_{\rm cell}(x,u).
                                                                    \tag{ST10}
\]
Thus the exact linear-prediction energy from all descendant observations is
G_cell(x,S)[G_cell(S,S)+diag((1-q_u)/q_u)]^{-1}G_cell(S,x),
with zero-strength ports omitted. For at most two exit junctions this is precisely ST5. All covariances are those of the same parent cell; integrating its singly attached descendants leaves that cell's spin marginal unchanged. This justifies the noisy-observation interpretation without changing the physical source or spin law.

## 5. Trees of cells with at most three junctions

Here is the architecture in which the local certificate closes.

Take a finite set J of junction vertices and a finite collection of finite cells H_e. Each cell has a specified set J_e of at most THREE junctions; all its other vertices are private to it. Cell edge sets are disjoint. Distinct cells meet only at junctions and never share an edge. Their bipartite incidence graph, with nodes J and the cells and edges u--e for u in J_e, is a forest. There are no edges outside cells. Isolated junctions and disconnected cells are allowed. Cells with no junctions have no role in a marked junction component. Inside each cell the graph and the finite nonnegative couplings may be arbitrary.

Let x belong to J and let B be any subset of J. Then
\[
 \boxed{\quad q_H(x,B)\le p_H(x,B)\le2q_H(x,B).\quad}              \tag{ST11}
\]
This includes arbitrary loops inside cells. It requires the marks to be junctions. Promoting an interior observed site to a junction is allowed only if the resulting cell still has at most three junctions and the incidence graph still satisfies the definition.

### Exact current and spin factorization

For either original sourceless current, the restriction to every cell is sourceless. To prove it, root the finite incidence forest and prune an outermost cell after any cells farther from the root have been removed. Every junction of this cell except possibly its attachment to the remaining forest has all its remaining incident edges in this cell, so its cell degree is even. Previously pruned cell restrictions have even terminal parities and hence do not change this assertion. All private vertices also have even degree. The parity sum over the cell is even, forcing the last attachment degree even as well. Remove that cell and repeat. Conversely arbitrary sourceless currents on the cells concatenate to a sourceless current on the full graph. Product factorial weights and the corresponding product normalizer therefore make the cell restrictions independent, separately for each of the two original replicas. An isolated shared vertex contributes the current normalizer one; there is no extra factor two from repeated appearance of a junction.

The spin version follows from the ordinary finite spatial Markov property and zero field. Conditional on a junction spin, branches attached there are independent. Integrating any singly attached branch is a constant in that spin by global flip. More generally a fixed parent cell has its standalone spin marginal after all external singly attached branches are integrated. These facts are used for Gram calculations only. They are not current FKG or a coupling of full occupied supports.

### The two kinds of recursive node

Root the incidence tree containing x at x. At a junction u, let p_u and q_u refer to the union of all descendant cells and their observed junctions. If u is observed, set p_u=q_u=1; if no descendant observation is reachable, both are zero. Other connected components of the full graph contribute neither hit probability nor root prediction.

For a cell entered at its parent junction u, at most two other junctions v,w lead to descendant subtrees. The hit indicators in those descendant subtrees are independent of the parent cell and of each other under the ORIGINAL double-vacuum law, by the cell factorization. Their probabilities are p_v,p_w. A path cannot leave one exit subtree and re-enter the parent cell through a different junction because that would create a cycle in the incidence graph. Thus the cell-to-parent hit message is exactly H_cell(p_v,p_w) from ST6. Its prediction message is exactly Q_cell(q_v,q_w), by the complete subtree compression in Section 4. If the descendant messages satisfy p_v<=2q_v and p_w<=2q_w, ST7 proves the same factor-two inequality for these two cell messages. One or zero exit junctions follow from the stated degenerate cases.

At a junction u not itself observed, suppose its child-cell branches have hit probabilities h_i and prediction strengths r_i. They are independent in the current law, and their spin observations are independent conditional on sigma_u. Finite spin full support gives r_i<1 whenever the branch's observations do not include u. The exact recursions are the RT junction formulas:
\[
 p_u=1-\prod_i(1-h_i),\qquad
 q_u=\frac{S}{1+S},\qquad
 S=\sum_i\frac{r_i}{1-r_i}.
                                                                    \tag{ST12}
\]
For completeness the Gram matrix of the observations after projecting each branch toward sigma_u is a positive diagonal noise part plus one rank-one common-spin part. Rank-one inversion gives the second recursion. This is equivalently Section 4 with all attachments at the SAME junction. Zero-strength branches are omitted.

The factor two does not accumulate with depth or degree. If every h_i<=2r_i and S>=1, then p_u<=1<=2q_u. If S<1, put z_i=r_i/(1-r_i), so each z_i<1, r_i<1/2. Then
\[
 p_u\le1-\prod_i(1-2r_i)
 =1-\prod_i\frac{1-z_i}{1+z_i}
 \le1-\frac{1-S}{1+S}=2q_u.
                                                                    \tag{ST13}
\]
The product inequality follows by repeatedly combining two variables:
((1-z)/(1+z))((1-w)/(1+w))=(1-v)/(1+v), where v=(z+w)/(1+zw)<=z+w and z+w<1. The decreasing function (1-v)/(1+v) gives the required bound for each partial sum. This is the peer RT factor-preservation argument, credited and explicitly reused, not a new branching inequality.

Induction through these alternating cell and junction nodes proves the upper comparison in ST11. The lower comparison is the already adopted general HP theorem, or its projection consequence on each actual finite graph. An observed root has p=q=1 and causes no denominator problem.

Ordinary forests belong to the class, with each edge a two-junction cell. RT's fixed finite b-ary tree family, with tanh(J)^2=1/b and leaves observed, has q_n=1/(1+(b-1)n/b) and n p_n tending to 2b/(b-1). Hence p_n/q_n tends to two. The constant in ST11 is therefore sharp over this enlarged finite class. This is inherited sharpness from RT, not a new three-dimensional critical family.

## 6. True deletions, failure histories and port restrictions

Any deterministic vertex or edge deletion preserves the architecture after restriction. Keep the ORIGINAL cells and restrict their actual edges and vertices; replace J by its surviving junctions. A surviving cell may be disconnected, may lose any of its terminals, and may carry isolated private vertices. It still has at most three surviving junctions and the incidence graph is a subforest. Pieces meeting no junction are unmarked independent factors. Pieces attached through only one surviving junction have no effect on a junction-to-junction hit or prediction when integrated out. They may be retained in the current component; no extra passage from one junction to another is created by them.

It is terminal separation, not whole-cell disconnectedness, that forces a particular terminal correlation to vanish. For example, a connected pair of retained terminals plus an isolated private vertex still has its original nonzero terminal correlation. The proof above uses each ACTUAL surviving cell covariance and current law, so it never substitutes the undamaged cell or incorrectly assigns zero because some other piece is disconnected.

Now use the finite FH first-hit exploration with disjoint nonempty ports A,B contained in J. At a reached step, take its prescribed remaining seed t_i in A, and reveal its whole double-vacuum component C_i on the actual current domain D_i. Stop at the first hit of B. On failure delete C_i and continue, skipping removed seeds. Both zero crossing currents are included in the record, so the remainder is fresh independent double vacuum. Since failure means C_i avoids B, the entire target B survives to every later charged step. The domain D_i has the architecture just proved, with all remaining ports still junctions.

Let p_i be that step's conditional hit probability and q_i its actual spin linear-prediction energy. By ST11,
\[
 q_i\le p_i\le2q_i,\qquad
 C_H(A,B)=\sum_{\text{reached }i}q_i,\qquad
 \frac12 h_H(A,B)\le E^{00}C_H(A,B)\le h_H(A,B).
                                                                    \tag{ST14}
\]
The stopped sum of the p_i has expectation h_H(A,B), the eventual bridge probability, because first-success indicators are disjoint. This proves the mean inequality. The existing FH proof further gives E C_H^k<=k! h_H and E(exp(s C_H)-1)<=h_H s/(1-s), 0<=s<1. Those upper-moment results are credited to FH; no union-of-all-components second-moment assumption is used. The realized cost can exceed one even on a failed trajectory.

In particular the same comparison holds on graphs all of whose original blocks are edges or triangles: take every vertex as a junction. This is an unconditional marked-vertex subclass of the earlier own BT block family. The new proof does NOT cover every BT block: a four-vertex block can have three exit junctions, and a cycle with many attached or observed junctions can have arbitrarily many exits. Its cloud deletion comparison alone supplies no replacement for the missing soft certificate.

More generally, the new theorem allows arbitrary three-terminal cells with complex interiors, whereas RT permitted two-terminal cells. These are strict architecture improvements under the marked-junction qualification. They cannot be obtained by erasing cross-connections of a general graph while keeping the same p/q comparison.

## 7. What this says in the original NS source experiment

This section uses the original-source construction exactly as stated in adopted FH Section 4. It is a finite conditional interface, not a new independent derivation of NS's entire original-law kernel or infinite-volume passage.

Under the original ordered two-pair source law, the NS initial parity/padding record leaves two original vacuum currents on the graph with ALL queried edges deleted. On its already-joined branch the FH continuation cost is one. On its unjoined branch there are deterministic port sets T_-,T_+ known from that record. Let h(alpha,xi) be the exact conditional bridge probability, so its original average is delta_w.

Define Good to include already-joined records and those unjoined records for which the ACTUAL edge-deleted graph admits the stated three-terminal-cell architecture with every port a junction. Good must be determined before its vacuum continuation is sampled. Nonnegative continuation costs and ST14 give
\[
 \frac12 E_{Q_w}[h(\alpha,\xi){\bf1}_{Good}]
 \le E_{Q_w}\mathcal C
 \le\delta_w,\qquad E_{Q_w}h(\alpha,\xi)=\delta_w.
                                                                    \tag{ST15}
\]
No lower probability or positive mean for Good has been proved. Even when every record is good, this only compares the cost with delta_w; it does not lower-bound either one away from zero.

For an original finite graph whose blocks are edges or triangles, choose J=V. Every queried-edge deletion stays in the class and every possible port is automatically a junction. Hence all records are good and
\[
 \tfrac12\delta_w\le E_{Q_w}\mathcal C\le\delta_w.
                                                                    \tag{ST16}
\]
For a graph built from larger three-terminal cells, original physical marks at junctions do not alone ensure the qualification: NS can query interior cell vertices and put them in the port sets. Such a record is covered only if its actual ports and remainder meet the theorem, possibly after a valid reclassification that still has at most three junctions per cell. This restriction is not removed by the theorem.

There is also an already known arbitrary-graph corollary: if the opposite FH target port set has size at most two, RT18 applies on every reached graph and gives its half-bridge mean comparison without any architecture condition. Replacing a larger target port set by a chosen one- or two-point subset generally decreases its bridge probability. Proving a bound for that subset does not compare with the original full NS bridge unless a separate capture estimate is supplied. A choice of ports depending on future vacuum edges would be another experiment.

Finally, no graph-family Binder floor follows even in the easiest allowed class. For m isolated vertices with unit source weights, the spins are independent, V=m, D=-kappa_4=2m and delta_w=D/(2V^2)=1/m. The accepted first-hit comparisons coexist with this vanishing amplitude. This is a finite normalization example, not a counterexample concerning the prescribed critical cubic state.

## 8. Exact sources and what was freshly read

FH, RT and their complete stated reviews were fetched by exact path at the peer's published commit 9ef3511d45c2f1bf62955e80a83684c4ecdfa8df. Let P334 denote research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/. The complete returned bytes were read and independently hashed:

| Source path and actual Git blob | Bytes / literal LF | SHA-256 | Reading and adopted role |
| --- | --- | --- | --- |
| P334/native-first-hit-prediction-cost-batch15.md, d58cd1afa26836cda0987c8c4b63189b32d84fb7 | 23893 / 309 | 18010da37662466f1f0bb63762fb6434063017f3f79c87dde930c53de8318151 | Entire main, FH1--30. Finite stopped-cost definitions, true-complement first-hit law, hazard compensation and its already proved original-source interface. |
| P334/review-native-first-hit-prediction-cost-batch15.md, 97191fa9be09211c590f55f70bf3d848be60182e | 13173 / 86 | cc429da01d47a962588eee1b8b0271dfd77cb3799dbdb46dfde0d5f9cd459106 | Entire review. Its bounded ancestor scopes are retained as stated, not upgraded here. |
| P334/native-prediction-reverse-tree-batch15.md, 89a8e019e8df056f0010b063d4f0e2edad2b0efb | 13605 / 182 | d6c41599d0b57e64470261a6bcd54c0a810517620374d19f27904374a3c601b1 | Entire corrected main, RT1--18. Hard two-target result, junction OR/odds recursion, factor-two preservation and inherited sharpness. |
| P334/review-native-prediction-reverse-tree-batch15.md, 89252a8c954b95225ab2b7026f66c598beaa2297 | 21002 / 144 | 3e57a673c265e9f98837e21ca5749ecf3ef22a25d8c0b18250fdff2fcbe00eaa | Entire review, including its literal terminal-disconnection correction and restricted scope of the separate TC clarification. |
| Original unit work/current-hit-prediction.md, 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | 23256 / 474 | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc | Entire main freshly read. HP12--13, 15b--15c and 18 supply the projection bound, complete-root clearing and singleton rank-one identities. The other limit/reflection conclusions are not new premises. |

The HP path is research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md. It was also fetched at actual commit 7375f3d992300d152cd9d1520b876c5309cb0c78, and its full path return agreed with the displayed exact blob. HP19 concerns a full NONLINEAR predictor when all other vertices are observed; it is not a general linear soft-port reverse theorem. RT18 already supplies the arbitrary two-hard-target conclusion. These scopes were checked before writing the new local certificate.

The prior own BT manuscript, articulation-vacuum-cloud-comparison.md, is the writer's frozen contribution at actual blob 2c4cb025a86b4fcbb5e7d895a985aa1fff6c4415, 25357 bytes / 215 LF, SHA-256 c80593a547cce98ec7b0387a5bb9f6fa35336c05f703dd7621d8db836be29536. The fixed-cell factorization and scalar hit messages developed there motivated this comparison, but its cloud-domain theorem alone is not a premise that proves ST7. Sections 2--6 give the complete new argument, including the missing Gram side, and do not depend on an unpublished extension of BT. This writer cannot independently review either own manuscript. BT's separate review and later canonical publication have their own records; the frozen raw is unchanged here.

The full NS, SMV, SX and TC ancestor manuscripts and their entire source chains were NOT freshly reread for this work. FH's exact finite original-source interface is adopted with its separately stated proof and review; Section 7 does not promote this intake into a new complete NS audit. The primary switching/GKS papers also retain their previous audits. No new numerical search, finite-fixture enumeration, simulation, fit or external literature-priority claim was used. All other units remained read-only.

The genuinely new finite mechanism is the two-soft-port certificate ST7 and its closure through arbitrary three-terminal cells. A local cell with three or more EXIT ports requires another certificate; neither the present calculation, RT's hard-target theorem nor BT's monotonicity supplies it. The actual critical NS mean, the unrestricted cubic reverse comparison, native gain, Binder floor and the prescribed non-Gaussian conformal scaling limit remain open.

At this draft stage the complete text exists in session memory only and has not been written to the remote repository. No new write permission is assumed. All previously frozen papers, including BT and PQ, remain unchanged. This paragraph records the author-freeze state. The exact raw was subsequently saved as actual blob 2375710019027b88b817115bae81eb43b17f545e, 28003 UTF-8 bytes /235 LF, SHA-256 29c5ef53e90745b7efde45726828e0c47107c34eabed22a2f920f56aa6222138, with complete actual readback at 2026-10-08 09:08:40 UTC. Root subsequently read all235 lines as the disclosed contributor. Post-freeze virtual-star observations are separate and are not inserted into this proof.
