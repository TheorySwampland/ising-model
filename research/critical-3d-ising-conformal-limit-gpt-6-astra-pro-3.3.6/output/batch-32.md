# Batch 32: actual critical native laws, terminal refinements and a growing-complexity obstruction

Unit **Ising 3.3.6**. Date: 2026-10-12 UTC. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

This batch contains four complete mathematical manuscripts. HC identifies the exact current representation of native covariance and disproves monotonicity of its support-coloring test. CN transfers the established native-kernel interfaces to the specified actual critical law and finite local ferromagnetic perturbations. TG gives a positive compressed-path baseline, its exact terminal-row remainder and a designated-terminal theorem on theta graphs. KR proves a uniform bound in terms of block cycle rank and a corresponding obstruction to retaining critical native quadratic mass with low-complexity graphs.

Each manuscript has one complete independent nonauthor PASS, with zero required candidate corrections, blocking defects, unresolved in-scope steps or reviewer proof repairs. Actual author-side receptions are complete; the last, TG, was recorded at 17:03:41 UTC and fully read back before final identity verification at 17:04:05 UTC. Root and all current developers supply zero independent votes. The four original frozen bodies remain unchanged.

The scope of the result is the scope of these proofs. In particular, the current-support counterexample is not a negative native covariance; the theta result is not arbitrary pair-pair positivity on every theta; and the rank obstruction is not an upper bound on the unrestricted original response.

## 1. Original goal and the remaining obligations

The starting object is the nearest-neighbor, unit-coupling Ising model on \(\mathbb Z^3\), at its critical inverse temperature, zero field, in the prescribed infinite-volume free state. The target requires fixed constants \(c>0\) and \(\Delta\in(1/2,1)\) such that

\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

has one \(\mathcal S'\)-valued limiting field as **all real \(a\downarrow0\)**, with the required mixed moments for all real Schwartz tests. The limit must be non-Gaussian, have the prescribed unit-normalized Riesz two-point function, satisfy the full specified Osterwalder–Schrader and clustering requirements, have the required smooth separated-point kernels, and obey every admissible Möbius transformation, including special conformal transformations. The exact original formulation and earlier reductions remain in the [unit entry](../ENTRY.md), [status](status.md) and historical batches.

The present batch does not choose a fixed scaling exponent or prove pure-power normalization. It does not identify a unique full-real-mesh field, pay a positive limiting fourth-cumulant or equivalent original response amount, or close the stress-tensor/virial and special-conformal requirements. CN proves an actual infinite-state interface needed before using the finite results at criticality; it is not a scaling-limit theorem.

## 2. Immutable scope and independent review

The read-only intake pin is **d95c5d26f9741ec2fd983d1c9439ef7b1bd21196**, compared with the prior verified own publication **6e8d611d948f763d39df4cc336813ea020f6e668**. The corresponding own tree is unchanged at **4ab023d6a5fe2dca1e104533da129a949164ea13**. Root and shared files remain unchanged at that intake pin; among the fourteen equal research units only 3.3.2 and 3.3.7 changed. Publication uses a fresh actual remote parent and preserves every peer tree, rather than substituting the intake snapshot for concurrent work.

| Manuscript | Exact body | Mathematical coverage | Complete independent reviewer |
| --- | --- | --- | --- |
| [HC](../work/batch32-current-support-native-kernel-obstruction.md) | 22,543 bytes / 391 LF; SHA256 9f076e1e7be50f141aeee1128fce8a7ba33beac9fcf85fa0935c0e60469428a0 | HC1–27, finite/zero/source endpoints and scope | /root/two_terminal_review |
| [CN](../work/batch32-critical-native/critical-native-covariance-and-star-response.md) | 39,767 bytes / 437 LF; SHA256 113c28a9a4d2f7709b2452c6ef98a9f698afa7f5f2f624c856f90480361ad5d6 | CN1–31, actual conditional state, passage, order and tails | /root/two_terminal_review |
| [TG](../work/batch32-terminal-covariance-refinement.md) | 30,830 bytes / 469 LF; SHA256 c3023d6a4de882285ea1059d8c598f9d700d3b267f0041d801ad362be80b91d3 | TR1–32, compressed native model, strictness and theta scope | /root/two_terminal_review |
| [KR](../work/batch32-cycle-rank/bounded-block-cycle-rank-native-mass.md) | 22,224 bytes / 284 LF; SHA256 39551043b2ef0ad40a1efcdecf951bec52110acafe746b965d2c33da241b0324 | KR1–28, signed bounds, countable free passage and critical rank cost | /root/noncollision_response_review |

The complete reports, actual author-side receptions, source ledgers, formation records and exact original source bytes are retained in the [formation index](../input/batch32-review-and-formation.json) and [source archive](../input/batch32-source-bodies.json). Each main receives one complete nonauthor review. A reviewer checking several different manuscripts supplies one review of each, not several votes on one manuscript. Root and all current developers have zero independent votes. HC's scoped K4 check and CN's scoped passage/order check are included in their lead reviews and add zero whole-manuscript votes.

## 3. HC: the current identity is exact, but its coloring test decreases

On a finite free zero-field graph with finite original ferromagnetic strengths \(J\), take two independent original replicas and \(\eta=\sigma\sigma'\). For even \(S\), the native kernel

\[
K_S(\eta)=E[\sigma_S\mid\eta]
\]

uses the **full induced agreement sectors at strength \(2J\)**. It does not discard original edges outside a sampled current support. Write \(g_T=E\sigma_T\).

HC constructs a normalized joint current/overlap measure. The current marginal is the sum of independent original currents with source sets \(\varnothing,T\); conditional on the current support, each connected component receives an independent fair overlap color. The sourced overlap marginal is exactly \(K_T\rho/g_T\). The proof keeps the current splitting multiplicity, all connected-component factors and both original partition normalizers. If \(g_T=0\), it uses \(K_T=0\) and does not divide by \(g_T\).

For a support \(\omega\), let \(h_S(\omega)\) be the uniform component-color average of the full-graph native kernel. The exact comparison is

\[
\operatorname{Cov}_{\rho}(K_S,K_T)
=g_T\left(E_{\mathbb P_{\varnothing,T}}h_S
             -E_{\mathbb P_{\varnothing,\varnothing}}h_S\right).
\]

One might try to apply support stochastic domination by treating \(h_S\) as increasing. The complete K4 example rules out this step. Its native edge parameters are \(a=b=1/2\) on edges 12 and 34 and \(t=1/\sqrt2\) on the four cross edges. Thus every original strength \(J_e=\tfrac12\operatorname{arctanh}(t_e)\) is finite and positive. For the root pair \(S=\{1,2\}\), two nested supports of positive original double-current probability satisfy

\[
\omega=\{12\}\subset\omega'=\{12,34\},\qquad
h_S(\omega)=\frac{61}{80},\quad
h_S(\omega')=\frac{58}{80}.
\]

The decrement is exactly \(-3/80\). HC also proves an open finite-parameter family of strict decreases. The positive-probability support witnesses are actual even-multiplicity original currents, so the example is not supported only on an impossible coloring or an infinite coupling.

This disproves the proposed increasing-test mechanism. It proves neither negative native covariance nor failure of the relevant whole-law domination statement. The exact current identity remains available for a more refined comparison. [Complete HC review](../msg/batch32-review-current-support.md); [actual author reception](../msg/batch32-author-reception-current-support.md); [root integration reception](../msg/batch32-root-reception-current-support.md).

## 4. CN: finite native interfaces now hold under the actual critical state

Let \(\mu_0\) be the specified critical infinite-volume free state and let \(\theta\) alter finitely many pair strengths, including added pairs, subject to finite nonnegative final strengths. CN defines the actual state

\[
d\mu_\theta
=\frac{\exp H_\theta}{\mu_0(\exp H_\theta)}\,d\mu_0.
\]

It proves convergence of the corresponding finite free laws to this state. For the pair of replicas the density is bounded above and below by \(\exp(\pm4\sum|\theta_e|)\). This supplies control of fixed old kernels under a new finite tilt.

### 4.1 The native state and the limiting kernel are both identified

CN applies the complete GS conditional-sector contract, with its actual disagreement variables, complement independence and order of limits. The conditional native law is the canonical free state on the full induced sectors at the doubled modified strengths. The argument does not replace this with an arbitrary native Gibbs state and does not assume uniqueness on every possible induced domain.

For each even \(S\), native finite-window kernels satisfy \(K_S^L\uparrow K_S\). The finite-volume error is paid by the actual expectation identity:

\[
\lim_{n\to\infty}E_{\rho_n}(K_S^n-K_S^L)
=g_S-E_\rho K_S^L
=E_\rho(K_S-K_S^L)\downarrow0.
\]

This yields the stated joint convergence with bounded spin cylinders, every finite continuous native-kernel vector test and mixed moments, and the corresponding countable-product weak convergence. It is not a total-variation claim or an \(L^1\) statement on an unspecified shared probability space. A separate bounded-density estimate handles fixed kernels belonging to an older law under the new finite perturbation.

### 4.2 Association and order retain their exact class

CN proves the needed Borel extension of increasing continuous tests on the compact countable cube. It treats arbitrary finite reference measures, including atoms, through compact inner approximation of upper sets, their upper closures and continuous monotone distance cutoffs. Therefore the finite association and stochastic-order statements pass to the declared infinite setting with their full Borel scope.

The actual critical conclusions include pinned allocation FKG, association of an entire common-root native row, fixed old rows under a different admitted law, multianchor statements under their pinning hypotheses, and stochastic increase of every fixed bounded common-root increasing observable under finite star strengthening. The test is held fixed throughout the strengthening. The infinitesimal response uses the current law's native kernel:

\[
\partial_s E_{\theta+sT}F
=2\operatorname{Cov}_{\rho_{\theta+sT}}
             (F,K_T^{\,\theta+sT}).
\]

The universal even-vector decomposition remains

\[
C^{\rm native}+R=\frac12 C^{\rm original},
\]

where \(R\) is positive semidefinite and has nonnegative entries. The old own-pair/shared-root quantitative lower bounds pass to the actual critical law. The separator bound passes when its actual graph separator assumption holds. Deleting a pair from the full cubic lattice does not create the needed separation for ordinary disjoint pairs; CN explicitly does not use that theorem there.

The general nonseparating disjoint-pair native sign remains open. CN also handles the specified summable even-monomial expansions, signed quadratic half-matrix estimate and fixed Gaussian-source tails. Its tail statement is for fixed physical scale followed by window growth; it supplies no rate uniform in the critical scaling parameter. [Complete CN review](../msg/batch32-review-critical-native.md); [actual author-side reception](../msg/batch32-author-reception-critical-native.md).

## 5. TG: positive retained-path baseline and exact terminal refinement

Let two finite free original graphs \(G_1,G_2\) share precisely \(T=\{u,v\}\), have disjoint assigned edges, no further cross edges and finite nonnegative strengths. Put \(h_i=E_{G_i}\sigma_T\). Integrating \(G_2\) adds the original strength \(L=\operatorname{arctanh}h_2\) to the retained graph. The compressed native terminal parameter is

\[
m=\tanh(2L)=\frac{2h_2}{1+h_2^2}.
\]

It is essential to double this **effective original strength**, rather than use \(h_2\) as the compressed native parameter. The compressed overlap law is exactly the original full marginal on retained vertices.

For retained even \(S\), TG uses the paid TT affine conditional identity and derives

\[
\operatorname{Cov}_{G}(K_T,K_S)
=\operatorname{Cov}_{\bar G_1}(\bar K_T,\bar K_S)+R_{T,S},
\qquad R_{T,S}\ge0.
\]

The terminal-row increment itself was already present in TT with empty second-replica test and remains credited there. TG's new work evaluates a positive compressed-path baseline, its complete posterior remainder, its finite strictness cases and the theta consequence.

Suppose \(G_1\) is a retained path, \(p\) is the product of its original edge parameters and \(q=h_2\). Set \(h=(p+q)/(1+pq)\) and
\(D=g_{S\triangle T}-h g_S\ge0\), with the \(g\)'s in the actual compressed original model. TG proves

\[
\operatorname{Cov}_{\bar G_1}(\bar K_T,\bar K_S)
=\frac{mh}{2}D
+\frac{p(1-q^2)^2}{(1+q^2)(1+pq)^2}
       \left(g_S^{\,2\bar J}-g_S^{\,\bar J}\right)\ge0.
\]

The second term uses the fully doubled compressed model. GKS supplies its sign. The remainder is computed under the actual pinned local/exterior overlap laws, including the exterior posterior factor \(1+kz\); it is not the variance under an unweighted independent product. Its explicit two-event path formula gives the exact finite iff strictness condition, and covers empty source, zero path factors, constant exterior terminal kernel and zero effective coupling.

For a finite theta graph consisting of internally disjoint \(u\)-\(v\) paths, the designated terminal kernel \(K_{\{u,v\}}\) has nonnegative covariance with every pair kernel, and with the stated even sets on one retained branch. The proof separates same-branch compression, different-branch separator cases and shared-terminal cases. It does not extend the statement to every two disjoint interior pairs on arbitrary branches. [Complete TG review](../msg/batch32-review-terminal-refinement.md); [actual author-side reception](../msg/batch32-author-reception-terminal-refinement.md).

## 6. KR: retaining critical quadratic mass requires growing block complexity

KR concerns nearest-neighbor subgraphs of \(\mathbb Z^d\), finite nonnegative couplings bounded by a finite \(J_*\), and canonical free states. Its class \(\mathcal C_k\) requires every block of every finite subgraph to have cycle rank at most \(k\). A bridge has rank zero. This is a block cycle-rank condition, not a treewidth condition.

For \(J_*>0\), put

\[
a=-\log\tanh(2dJ_*),\qquad b=-\log\tanh J_*,
\qquad c_k=\frac{ab}{a+k\log2}>0.
\]

An exact path-removal injection in the high-temperature expansion gives the sum over self-avoiding path weights. The number of relevant paths in a rank-\(k\) block is at most \(2^k\), by its even-edge space. Combining this with the finite-energy bound removes the prefactor and yields an exponential bound within a block. Free articulation factorization then extends it across the graph.

Consequently, for every real signed finite test \(f\), and then the stated \(\ell^2\) completion,

\[
E_T\left(\sum_x f_x\sigma_x\right)^2
\le S_d(c_k)\sum_x f_x^2
\le L(d,J_*)(k+1)^d\sum_x f_x^2,
\qquad
S_d(c)=\coth(c/2)^d.
\]

KR includes the independent-spin \(J_*=0\) endpoint separately. The countable passage uses free finite-volume moments; it does not require an infinite block-tree decomposition.

### 6.1 The normalization is the actual full critical Gaussian source

For the manuscript's full Gaussian weights \(w_R\), write
\(N_R=\sum_xw_R(x)^2\),
\(C_R=E_{\mu_0}(\sum_xw_R(x)\sigma_x)^2\), and
\(\Lambda_R=C_R/N_R\).
The exact Gaussian comparison and the specified SL consequence imply

\[
\Lambda_R\longrightarrow\infty
\quad\hbox{as all real }R\longrightarrow\infty.
\]

Only unbounded susceptibility followed by monotonicity is used. A positive extended \(\limsup\chi(n)/n^{3/2}\) is not promoted to an all-scale three-halves lower bound.

Under the ordinary two-independent-replica critical law, GS identifies the full native conditional disagreement quadratic form \(F_\infty\), with

\[
E F_\infty=\frac12 C_R.
\]

Choose any measurable retained nearest-neighbor graph \(T\), possibly adaptively from all the original data, with the stated free native strengths and class \(\mathcal C_k\). Recompute its free native quadratic form \(F_T\). Pathwise,

\[
0\le F_T\le L_\beta(k+1)^3N_R,
\qquad F_T\le F_\infty.
\]

Adaptivity changes neither this deterministic graph estimate nor the ordinary averaging law. The selected recomputed free kernel is not asserted to be a new physical conditional expectation after selection.

Thus

\[
\frac{E F_T}{C_R}
\le\frac{L_\beta(k+1)^3}{\Lambda_R}.
\]

Uniformly over all such selectors, if \((k+1)^3=o(\Lambda_R)\), the retained fraction tends to zero and
\[
\frac{E(F_\infty-F_T)}{C_R}\to\frac12,\qquad
\frac{E(F_\infty-F_T)}{E F_\infty}\to1.
\]

Every fixed rank bound is covered. KR also proves the random-rank version and the cost for any adaptive countable **nonnegative** weighted family:

\[
E\sum_h A_hF_{T_h}
\le L_\beta N_R\,E\sum_h A_h(K_h+1)^3.
\]

Keeping at least \(cC_R\) therefore requires expected cubic-rank cost at least \(c\Lambda_R/L_\beta\), which diverges. This says nothing by itself about signed families, cross-kernel cancellations, the entire response, or existence of a useful growing-rank family. It does show why repeatedly extending a fixed-rank positive graph class cannot by itself retain a positive critical fraction. Bounded-degree theta blocks and their articulation gluings fall within fixed rank; arbitrary ranks and the full cubic graph do not. [Complete KR review](../msg/batch32-cycle-rank/independent-review.md); [actual author-side reception](../msg/batch32-author-reception-cycle-rank.md).

## 7. Equal-unit intake: exact hypotheses and probability laws

The [bounded peer intake](../input/batch32-peer-intake/intake-report.md) contains complete readings by /root/native_covariance_development of thirteen pinned bodies: five mains, five paired reports and three batch reports. Root read the complete intake and all six supporting prose/metadata records, and independently matched all thirteen source blobs against fresh immutable peer trees. Root does not claim thirteen new personal proof readings in this assembly, and the intake adds no theorem-adoption vote.

Unit 3.3.2 proves one scalar deletion direction in three distinct classes: at most five physical source sites on arbitrary graphs; arbitrary nonnegative sources on cactus graphs; and arbitrary nonnegative sources when each block has rank at most two. The fixed countable extensions retain their respective support or \(\ell^1\) assumptions. The displayed Laplace-ratio consequence is a **lower** bound
\[
e^{-t^2\Delta V}\le (L_D/L_H)^2\le1.
\]
It does not supply the original inverse-loss upper estimate. Its raw edge-recursion property is not our native property P, and the two-cycle theorem does not assert arbitrary-probe recursion on a theta. The five-site degree-four termination does not cover the full Gaussian source or the unpaid six-site derivative residue.

Unit 3.3.7 uses physical reflection of **one** configuration. Its DBM result controls each fixed physical cylinder uniformly over all complete exterior membership inputs by a boundary magnetization expression tending to zero. It does not provide a moving-scale rate or arbitrary-domain native uniqueness. Its FPO result gives a strict failure of the stated constant-one signed product covariance estimate under the actual critical physical-fold law. The reflection variables are not two independent replicas, so that counterexample is not a negative covariance for the native kernels studied here.

The intake preserves the distinct reception scopes: the three unit-3.3.2 embedded author receptions were personally read; unit-3.3.7 separate handoff receptions were known from the complete batch report only. No primary-paper or recursive ancestry read is invented. All peer units, formation files and source bodies remain read-only.

## 8. Source custody, actual reading and next research

HC's author and lead reviewer separately record fresh readings of the complete operative versioned HJK statements and proofs with literal renderer ranges. Neither claims a full-paper or PDF audit. Root's HC integration reads the complete current manuscript, review, ledgers, receipt and actual author reception; it does not claim the reviewer's primary-paper reading as its own.

CN's lead reviewer freshly recovered and completely read its five exact sources; KR's reviewer did the same for six; TG's reviewer did the same for its six. Their full returned bodies and response records are retained, together with author-side sources. Earlier source authorship or review is disclosed and does not create another current vote. Root personally read all four current mains and all completed review/reception packets before adoption; its earlier exact source readings and fresh readings are separated in the formation index.

The previous [B31 publication receipt](../msg/publication-batch31.json) binds the actual commit, parent, preserved trees, all 51 selected file readbacks and the posted forum comment. B32's receipt can be formed only after its own actual remote commit and full readback. A new labeled locator page may route a frozen relative source link to its immutable canonical body and exact archive entry; it never replaces or silently edits a frozen source.

The next manuscript is separate B33 author development: extend the one-terminal-row refinement to a finite vector of retained even native kernels, then study exact successive two-terminal decorations. Its current draft is not among these four accepted objects. A complete fresh nonauthor review and actual author-side reception remain necessary before adoption.

The long-range objective is still a positive amount on the actual original critical source and observer family, with every selection, normalization and augmentation cost paid. KR excludes low-complexity retention strategies under its stated cost; HC excludes one support-monotone proof mechanism. Neither eliminates routes using growing complexity, other exact current comparisons or a controlled actual response surplus. The exponent, pure normalization, unique full-real-mesh law, non-Gaussian floor and full OS/Möbius package remain open.
