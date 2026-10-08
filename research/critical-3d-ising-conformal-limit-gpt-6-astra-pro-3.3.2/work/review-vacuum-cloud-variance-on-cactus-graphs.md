# Complete non-author review of vacuum-cloud variance on cactus graphs

Review date: 2026-10-08 UTC. Reviewer: frontier_intake, unit Ising 3.3.2. Author reviewed: occupied_proof_review. Root requested the direction and checked the proposed parity parameters and constants; these are disclosed author-side inputs, not a separate independent review. This reviewer did not develop CF's cactus parity representation, its simultaneous domain coupling, the variance estimates or the activity-excess formulation.

The reviewer authored the earlier RC bridge with root's subsequent fixed-R moment-passage input, supplied an older scalar/Gram contribution to CK, and separately reviewed VC, HM/SMV-related interfaces and other unit work. Those prior roles are disclosed. Re-reading the reviewer's own RC is not an independent review of RC, and the CF author's earlier RC review is not an independent review of the new cactus theorem. The present report independently reconstructs the new CF argument from its actual complete raw.

**Verdict on the exact CF raw: PASS.** The entire 194-line author text, all fourteen displays and CF1--CF14 were actually read and reconstructed. No necessary mathematical correction was found. The exact support representation and simultaneous coupling are valid for the stated finite SIMPLE cactus class, and the claimed constants are correct: Var M<=2Lambda mu and Var A_*<=8Lambda mu; on forests the constants are one and four. The number of deterministic seeds is unrestricted. These are centered variance bounds, not full second-moment bounds without the square of the mean.

The argument proves a special-family sign mathfrak R<=0 and an explicit sufficient positive-excess budget for general graphs. It does not prove the analogous sign or budget for arbitrary graphs, cubic critical residuals, or the coarser stopping-record conditional means. The original collision normalization and critical problem remain open.

## 1. Actual object and exact source scope

The author first reported actual preservation and whole-object readback. The reviewer then fetched the actual blob directly and independently computed its identities.

| Object | Actual Git blob | ASCII/UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| Complete CF raw | 34b7ce66174d56689d80ee6afd39dea3148b97eb | 19278 / 194 | 5f97650150eecf51d7286a15f806c264283fdf418c3bab13a9144b03133f32cd |

The text was freshly read in complete ranges 1--100 and 101--194, with no omitted formulas or scope paragraphs. Its display count is fourteen and its tag sequence is exactly CF1 through CF14. It has a terminal LF and no CR. This raw review does not presume a future canonical or path publication.

The mathematical upstream identities used or checked are:

| Source | Actual Git blob | Bytes / LF | SHA-256 |
|---|---|---:|---|
| VC canonical | efe7657d54822b4c6b62abf35a541e13fc6df355 | 21238 / 240 | b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd |
| CK canonical | e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6 | 35663 / 352 | 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7 |
| HM canonical | 683f139532c1516043f5971380bff6611a320553 | 13510 / 159 | d0dc44c2c0cfc4928406f53b726c2054c8c031a828a317f2927e67315895567a |
| RC canonical | 8406b5d4be7b8753c5e75cc3c22d8ae6aa3b0fd1 | 20327 / 203 | 717f84cb2b041477cdff6d714dcf28456f62830b98426d00cc4e3e31831a2bbb |

VC, CK and HM were reused only from their previously actually fetched, exact-hash-matched strings. RC canonical was freshly fetched and independently hashed for this task. Its complete 203-line text was freshly read; this is an author-side source/scope check by the RC author, not another independent RC certification.

The present fresh VC reading was lines 1--103, covering the full finite filtration, complete-current factorization, one-component quadratic estimate, GKS/norm comparison, exact orthogonal identity and its immediate L2 consequences. VC's complete canonical and raw had already been reviewed by this reviewer earlier. The present bounded reread is not relabeled as a new complete VC review.

The present fresh CK reading was lines 159--238, including its deterministic finite vacuum setup, original two-observer estimate and its HP reconstruction, full component factorization, Gram bound and nearby independent-seed scope. The complete CK mathematical body and its raw/canonical relation had been read during prior VC/SX work, with the reviewer's earlier scalar/Gram contribution disclosed there. No new full CK or HP primary audit is claimed. The nontrivial two-visit inequality is retained at that proved source depth; it is not replaced by a guess about current-event association.

The present fresh HM reading was lines 66--110, containing the exact complete-component mean, sequential remainder and different-component/covariance identities. The complete 159-line canonical had just been read during the SMV/TR source work. Its restricted incident-edge theorem or finite numerical cases are not premises of CF's cactus monotonicity. No HM code was rerun and none of its primary-literature depth is adopted as a new read here.

The new parity and cactus graph argument is self-contained in CF and is independently reconstructed below. No extra external paper, repository survey, small-graph fixture, current truncation or numerical search is needed or was performed. CF's source declarations about the author's own earlier reviews are treated as role/history records rather than mathematical premises.

## 2. Original finite law and centered quantities

H is a finite simple loopless graph with finite nonnegative pair couplings, zero field and free boundary. T is a deterministic set of distinct geometric vertices and g is nonnegative. All components are those of the complete positive support of two independent original sourceless currents; isolated vertices remain components. The graph may be disconnected and the observer may vanish anywhere, including at seeds.

M is the total g-mass of the union of components meeting T. Its mean is mu. The same-component ordered-pair contribution is S=E sum_{C hits T}g(C)^2. Lambda is the operator norm of diag(sqrt g)G_H diag(sqrt g), where G_H is the ORIGINAL spin covariance on H. Nothing in CF6 changes the definition of that matrix or replaces it by a covariance of an auxiliary percolation model.

A_* is obtained by a deterministic ordering of distinct seeds, exposing each newly reached complete component exactly once. Covered seeds have zero mass and zero drift. The initial sigma-field includes the entire fixed seed list. The true remaining graph at a later step is the induced vertex complement of all components already exposed, with original surviving couplings and observer coefficients. The variable is exactly the existing VC predictable cost, not an initial-bubble sum counting one component several times.

All moments are finite: the finite graph has bounded total observer mass and at most |T| drift steps. There is no limiting random graph or source-retuning argument in the proof. The theorem bounds Var M and Var A_*, so it allows a large deterministic seed mass. Replacing either variance by its uncentered second moment would drop a possibly large mu^2 and is not justified; CF expressly avoids that claim.

## 3. Exact parity factorization on a cactus

For one sourceless current, sum each edge count over its specified parity. Even counts sum to cosh J_e; odd counts sum to sinh J_e=cosh J_e t_e. Thus the odd-edge set has weight product_{e in eta}t_e, restricted to even subgraphs, divided by the sum of those weights. The common product of cosh factors cancels. This is a full summation of original factorial current weights, with no current cutoff or approximate graph law.

Conditioned on a positive-weight parity subgraph, counts on different edges are independent subject to their individual parity constraints. On an odd edge the count is positive. On an even edge its probability of count zero is 1/cosh J_e. For J_e=0 an odd parity has zero weight and is never used as a conditional law. This establishes CF4 and the exact conditional support facts underlying CF6.

I checked why a cactus even subgraph is precisely a union of its complete simple cycles. Every bridge has indicator zero, by summing parity on either side of its cut. In a leaf cycle block, all vertices other than its possible articulation vertex have degree two in that block, forcing all its edge indicators equal; the resulting contribution at the attachment is even. Peeling the finite block forest proves that each cycle is either wholly chosen or absent. Equivalently the edge-disjoint cycles are a binary cycle-space basis and no cancellation can occur between them.

The cactus definition used is adequate: in a finite simple graph, the condition that each edge lies in at most one simple cycle gives the block structure of bridges and simple cycles, with cycles sharing at most articulation vertices. A figure-eight is allowed; cycles sharing an edge, or a configuration producing additional overlapping cycles, are not. Isolated vertices and disconnected components do not change the parity expansion.

Because the cycles are edge-disjoint, the weight of a union of them is the product of their tangent products w_C. Its normalizer is therefore product_C(1+w_C), and every color independently selects each cycle with probability r_C=w_C/(1+w_C). The two original currents are independent, so their cycle selections are independent across colors as well.

For a given cycle, L_C is the OR of the two color selections. Its parameter is 1-(1-r_C)^2=1-(1+w_C)^{-2}. It is not the XOR parameter: when both currents select the cycle, the TOTAL parity can be even but every cycle edge remains occupied. Using OR is essential for the positive-support law. The independent cycle selections imply independence of all L_C, even when cycles share an articulation vertex.

For an edge which is even in both colors, the probability of no count in either is cosh^{-2}J_e. Its occupied probability is therefore t_e^2. Conditional on the two parity subgraphs, these support decisions are independent across all edges not already forced. Their distribution does not depend on parity choices on remote cycles.

One may consequently introduce independent B_e~Bernoulli(t_e^2) on every edge, independently of all L_C. On a cycle edge define Y_e=B_e OR L_C; on a bridge define Y_e=B_e. If L_C=1, the artificial B_e on that cycle is ignored and imposes no condition on the real counts. If L_C=0, both colors are even along the whole cycle and the B_e have exactly their conditional support law. This verifies the JOINT distribution of every support edge, not just its one-edge marginals.

No assertion is made that the auxiliary variables themselves are original counts, that coloring remains independent after observing support, or that total-odd/native connectivity is preserved. The purpose of CF6 is exactly the occupied double-vacuum support law. If a cycle contains a zero-coupling edge, w_C=0 and its switch is always off; the edge's B_e is zero. The remaining edges have the correct even-current support noise. Such a combinatorial cycle may be kept in the list without causing any spurious connection.

## 4. Simultaneous true-domain comparison

An induced subgraph of a cactus is again a cactus. Its simple cycles are exactly the original cycles all of whose vertices survive; deleting vertices can break a cycle into path fragments but cannot create a new cycle. Couplings on every surviving edge remain their original values. An intact cycle therefore has the same w_C and switch law as in H.

Use the SAME independent B_e and L_C collection for every deterministic induced domain D. On a surviving edge retain its B_e. Retain a cycle's L_C only when that entire original cycle is intact in D; otherwise ignore the old switch on EVERY remaining fragment. The parity/support proof applied to H[D] shows that this construction has the ORIGINAL free double-vacuum support law on H[D].

That last point is essential. The surviving fragments of a cut cycle should not retain the old forced-cycle variable; that would give a conditioned/restricted full-graph law, rather than the true free law in the smaller graph. CF7 turns off precisely that unavailable cycle selection and retains the correct independent even-count noise.

For D contained in D', every edge open in Y^D remains open in Y^{D'} on the common edge set. A B_e opening survives automatically; a switch opening in D comes from a cycle intact in D and hence intact in D' with the same switch. A cycle intact only in D' can add openings but never remove them. This proves the stated simultaneous inclusion for all deterministic domains, including disconnected domains and deleted seeds.

A surviving observer vertex connected in Y^D to T intersect D is connected in Y^H to T under this coupling. With g>=0 and g restricted to D, summing these indicators proves the deterministic-domain mean comparison mu_{H[D]}(T intersect D)<=mu_H(T). In fact the support inclusion is stronger, but no wider graph-class comparison is claimed.

When C_z is a sampled component, this inequality can be applied to each deterministic vertex set C that it may equal. It bounds the numerical function R_z=mu_{H\C_z}(T\C_z) by mu. It does NOT say that conditioning the original B_e,L_C variables on the discovered component leaves the same monotone coupling. The conditional fresh law after discovery is separately supplied by original-current factorization. CF correctly keeps these two arguments distinct.

## 5. Exact square split and the cactus variance constant

Reveal the complete two-current record of C_z, including both zero crossing counts. Factorial weights then leave exactly two fresh independent vacuum currents on H[V minus C_z]. Summing the internal record gives the same complement law conditional on its vertex set. The remaining observer and seeds are the true restrictions, and no ghost field or alternative ambient graph appears.

If I_z indicates that C_z meets T, the original cloud mass is g(C_z)I_z plus the mass of other seeded components. Given C_z, the expected latter mass is R_z. Expanding the square by the first ordered observer root z gives
EM^2=S+sum_z g_z E[I_zR_z].
The diagonal and all within-component ordered pairs belong to S. Grouping roots in each physical component gives exactly the component sum in CF9, with factor g(C), not a root-count correction. There is no missing factor two: the expression already counts ordered observers.

For a cactus, the deterministic mean comparison bounds every R_z by mu, so the different-component sum is at most mu sum_z g_z E I_z=mu^2. Therefore Var M<=S and mathfrak R=Var M-S<=0. No sign for each Cov(I_z,R_z), independence of different components or arbitrary-event switching is used. The old HM identity ER_z=mu-q_z alone would not suffice; CF supplies the additional pointwise numerical comparison from its exact cactus coupling.

The same-component S is controlled by first discoveries rather than a union bound over seeds. In each true remaining graph D_i, the retained original-vacuum two-observer estimate gives P(t_i,z,w connected)<=2G(t_i,z)G(t_i,w)G(z,w). Multiplying by g_zg_w and summing yields 2v_i^T K_g(D_i)v_i, with v_i(z)=sqrt(g_z)G_{D_i}(t_i,z). Its squared norm is m_i, hence E[X_i^2|past]<=2Lambda_g(D_i)m_i.

Entrywise GKS under deletion and nonnegative matrix entries imply Lambda_g(D_i)<=Lambda. For a real vector a, compare its quadratic form first with that at |a|, then with the restored full graph, and finally use the full operator norm. This is not Loewner monotonicity of the covariance difference. The Gram bound for m_i is valid even when the observer weight at its seed is zero.

Every component meeting T is exposed once, so S=E sum_i X_i^2. Singleton switching and complete-factorization give E sum_i m_i=mu. Summing the conditional second-moment bound gives S<=2Lambda mu. Combining with Var M<=S proves the cactus mass-variance estimate. There is no factor proportional to |T| and no redundant S_T on the right.

The old two-observer bound includes repeated observers. In CK's reconstruction, two distinct observations use the exact two-spin predictor and its nonnegative HP remainder; the diagonal uses singleton switching directly. Coincidence of the seed with an observer and zero correlations are permitted. CF does not invent a distinct-label hypothesis or silently remove diagonal terms.

## 6. Forest improvement and predictable-cost constants

On a forest there are no cycle switches, so occupied edges are independent with probabilities t_e^2. The ORIGINAL Ising two-point function along one tree is the product of t_e over its unique path. This follows by transforming to independent tree bond variables and a free root spin, or from the unique high-temperature subgraph with the specified two-point boundary. It is zero across distinct deterministic tree components.

For t,z,w in the same tree, their connection event requires all edges of the minimal connecting subtree to be occupied. Every such edge occurs in exactly two of the three pairwise paths. The connection probability product t_e^2 is consequently G(t,z)G(t,w)G(z,w), with no factor two. This proves CF12 on every induced forest.

The repeated-label checks are exact. When all three sites coincide, both sides are one. If two coincide, the product is G(t,z)^2 and is precisely the double-vacuum singleton connection probability. If sites lie in different deterministic tree components or a required path has a zero-coupling edge, both sides vanish. Removing vertices leaves a forest, so the argument applies at every discovery step.

The quadratic-form calculation therefore gives E[X_i^2|past]<=Lambda_g(D_i)m_i for forests. Summing produces S<=Lambda mu. The same deterministic-domain comparison already proves Var M<=S, yielding the stated forest constant one. No optimality claim for these constants is needed.

For either graph class, X_i-m_i are centered martingale differences in the complete-component filtration. They are orthogonal, including skipped zero steps. Thus EN=0, EA_*=mu and q=EN^2=E sum_i(X_i-m_i)^2=S-s, with s=E sum_i m_i^2>=0. This is an exact identity, not a sign assumption on a covariance or an abstract deletion generator.

Center A_* by its true mean: A_*-mu=(M-mu)-N. The L2 triangle inequality gives sqrt(Var A_*)<=sqrt(Var M)+sqrt q. With b=2 on cacti or b=1 on forests, both Var M and q are at most S<=bLambda mu. Squaring yields Var A_*<=4bLambda mu, precisely eight and four. The sharper bound (sqrt S+sqrt(S-s))^2 is also valid. No covariance between A_* and N has been dropped.

If T is empty or g is identically zero, all masses and costs vanish. If mu=0 despite nonzero g elsewhere, M=0 almost surely by nonnegativity, and E sum_i m_i=0 with nonnegative drifts forces A_*=0 almost surely. The zero identities follow without dividing by mu or Lambda. An isolated seeded vertex contributes its deterministic observer mass; it is retained in M, S and the parity construction, and does not create an exception. Seed components that overlap are counted once, as required.

## 7. Exact general-graph activity remainder and its scope

For every fixed nonempty vertex set C, its probability of being a complete component is
c_H(C)Z_0(H[V minus C])^2/Z_0(H)^2.
The connected activity uses the two original sourceless currents on H[C]; its value is zero for impossible/disconnected supports and is one for a singleton. The denominator is the full two-current normalizer. Every crossing count is zero, and the complement retains its true induced law. There is no division by the number of roots in C.

The first moment satisfies mu=sum_{C hits T}g(C)P(C is a component). The different-component second-moment term from CF9 is the same sum weighted additionally by the true remainder mean mu_{H\C}(T\C). Subtracting mu^2 therefore gives exactly CF14. This proves its activity identity independently, with the indicated sign and without a hidden root multiplicity or factor two.

Every activity weight and g(C) is nonnegative. The positive part of the total signed sum is consequently bounded by the sum obtained by replacing each bracket by its positive part. This latter sum is a sufficient actual-law excess budget; the theorem does not identify it with mathfrak R^+ or claim necessity. These two quantities should not be conflated.

If that sufficient sum is at most KLambda mu for a given family, the general same-component estimate gives Var M=S+mathfrak R<=(2+K)Lambda mu. Orthogonality still gives q<=2Lambda mu. The centered L2 triangle then yields Var A_*<=(sqrt(2+K)+sqrt 2)^2Lambda mu. These constants are correct and rely on exactly the stated additional bound. No general K is proved.

For a cactus every bracket is nonpositive by CF8. For a general graph ordinary GKS compares spin two-point functions, not a multiseed cloud mean on arbitrary deleted domains. It cannot supply that bracket sign by itself. With overlapping cycle-space generators, their symmetric difference cancels common edges and its tangent weight is not the product of the two separate cycle weights. The independent whole-cycle construction thus stops at the stated structural boundary.

This is a failure of this particular factorization outside the cactus class, not a counterexample to every possible graph comparison, variance estimate or averaged sign theorem. CF does not infer a general obstruction or a general negative remainder from the absence of its chosen coupling.

## 8. Conditional applications, critical boundary and final assessment

The theorem concerns fixed deterministic finite H,g,T under its original double-vacuum law. If exactly that kernel occurs conditional on another experiment, the theorem can be applied on each conditional cactus/forest graph and seed set. Its constants do not grow with the number of seeds. One must still retain the actual distribution of the graph, observer and seeds when averaging.

In particular, a bound on Var(M|alpha,T) does not control the square or variance of E[M|alpha,T], nor the coarser alpha-only conditional mean. Conditional variance plus mean fluctuations is the total variance; omitting the latter would change the second-moment problem. CF correctly keeps that missing budget separate.

The nearest-neighbor cubic graph contains overlapping cycles and is not a cactus. No claim is made that the stopping-record residuals of its finite boxes are cacti with useful probability. Choosing a spanning forest or cactus changes the current law and the spin covariance. The coupling proved for subdomains of a FIXED cactus does not compare an arbitrary cubic graph to a selected cactus in either direction. There is no infinite-volume passage or susceptibility-scale critical conclusion in this manuscript.

Any later connection to the original sourced collision experiment must preserve the ordered physical marks, stopping law, true residual graph and delta_R=D_R/(2V_R^2). The present result does not remove delta_R, prove a native first-current mass event, establish a full collision mass second-moment budget, or give positive Binder amplitude or the non-Gaussian conformal limit.

All CF1--CF14 claims and their assumptions have passed this complete reconstruction. No extra numerical test, finite-graph enumeration, simulation, count cutoff, source retuning, broad source search or remote write was performed by this reviewer. The proof is analytic and uses only the exact finite sources at the reading depths recorded above. No general literature-priority assertion is made.

At this raw-review freeze the report is a complete in-memory string. No review blob, path, tree, commit, ref or Forum action has been written. A subsequent actual canonical must be read and exactly bound; a separately authorized storage action would need its own readback record. Neither the reviewer's RC authorship nor root's parameter checks are being counted as an additional independent review of this new CF proof.

**PASS for the exact 19278-byte raw 34b7ce66174d56689d80ee6afd39dea3148b97eb, with the disclosed source, author and finite-graph scopes. No necessary correction identified.**

## 9. Final canonical reread and exact binding

This appendix was written only after the actual canonical and complete reversible map became available and were fetched, read in full, and checked against the previously frozen raw manuscript and review. The preceding 24,240 bytes /148 literal LF are retained exactly. Their SHA-256 is 819b49c9a43b4948b0d172c63fafce7f0987355934b87eaad8b8e712e5bf6bfa and their computed Git identity is 27829a073ee0fa46acaf7ad8bb194c5c4e32f2c9. That raw-review prefix was not separately saved as a remote object; its computed identity is not a claim of historical storage.

The actual canonical is 4420fa71dc1320f2a055146d6facc5179abcfe73, 20,205 ASCII/UTF-8 bytes /194 LF, SHA-256 c89d92fa8f70bd60023b20f082a82a98bfd7aa7b19e5c6491ea606b3560d351c. I reread its complete 1--100 and 101--194 ranges, including every proof and source-scope paragraph. The actual complete map is c9cca4409b2f1d47642e6b4563be6a5c2910195d, 9,823 ASCII/UTF-8 bytes /97 LF, SHA-256 1aabc1ac54521eabf0aff9524a136052ce31dd762e171e67e8c2621d7ff1c6d0; I read all 97 lines, including all six complete from/to strings and the later preservation record. Both returned texts were checked against their stated bytes, literal LF, SHA-256 and local Git-blob identities.

I independently applied every recorded replacement to the actual raw 34b7ce66174d56689d80ee6afd39dea3148b97eb and obtained the complete actual canonical byte for byte. Each from-string occurred once. Applying the six inverse replacements, whose to-strings also each occurred once, restored the complete actual raw byte for byte. The only changed logical lines are 3, 186, 188, 190, 192 and 194. This is a whole-string comparison, not acceptance of the map's own verification booleans.

Line 3 preserves the author and root-contributor roles, distinguishes the historical pending-review stage from this subsequent non-author review, and adds the review and source-index navigation. Lines 186, 188, 190 and 192 add the retained VC, CK, HM and RC links without changing any assertion about the author's reading depth or contribution. Line 194 preserves the original in-memory freeze statement and appends the later actual raw preservation and root's contributor-side full read. No source identity, theorem hypothesis, graph class, current law, parameter, constant, displayed equation or proof step changed.

All 14 complete displayed-math blocks are byte identical and in the same order. The complete tag sequence CF1--CF14 is byte identical. In particular, the parity switch is still the OR of the two color choices; the independent even-edge noise still has parameter tanh(J_e)^2; a cut cycle loses its whole-cycle switch while retaining its original surviving edge noise; and the complement estimate still concerns the true free induced graph. The canonical does not replace this domain construction by a conditioning operation on an already sampled full-graph support.

The final reread retains the mathematical conclusions and boundaries established above: cactus cloud variance is at most 2 Lambda mu and predictable-cost variance at most 8 Lambda mu; the forest constants are 1 and 4. The signed different-component remainder is nonpositive on these graph classes. CF14 remains an exact general-graph activity representation followed by a sufficient positive-deletion-excess bound, with that positive budget unproved in general. It is not promoted to an equivalent budget or a general sign theorem.

The canonical correctly leaves the conditional mean fluctuations separate from conditional cloud variance. Its finite cactus construction supplies no claim that the actual cubic stopping residual has that graph class, no susceptibility-scale bound on the coarse conditional mean, and no removal of the sourced collision normalization delta_R. General second moments and the original critical non-Gaussian conformal-limit problem remain open. No new numerical replay, enumeration, broad source search or stronger upstream certification was added during this final binding.

The actual source-reading scopes and contribution disclosures in the preserved prefix remain the scopes of this complete review. I am a non-author of the new CF argument, but an author of the earlier RC bridge and a contributor to CK's scalar/Gram input. Root's question, cycle-parameter and constant checks, and full raw reread are contributor-side work, not an additional independent CF review. The map records root's raw read at 2026-10-08 07:35:54 UTC and the author raw's actual preservation readback at 07:26:49 UTC; those provenance statements are kept distinct from this reviewer's own fetched-text verification.

The planned canonical path is work/vacuum-cloud-variance-on-cactus-graphs.md, this review's path is work/review-vacuum-cloud-variance-on-cactus-graphs.md, and the planned source index is input/batch48-source-index.json. These navigation targets do not by themselves assert a tree, commit, ref or publication. At this final freeze I have created no review blob and made no remote write. Any later specifically authorized preservation and readback must be recorded separately without editing this frozen review.

**FINAL PASS for the exact canonical 4420fa71dc1320f2a055146d6facc5179abcfe73 and CF1--CF14, within the finite original-law, graph-class and source-reading scopes above. No necessary mathematical or scope correction was identified. The original 24,240-byte /148-LF raw-review prefix is unchanged.**
