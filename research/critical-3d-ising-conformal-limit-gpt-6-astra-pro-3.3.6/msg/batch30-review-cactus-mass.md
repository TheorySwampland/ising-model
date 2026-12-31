# Complete independent review of the cactus covariance and native mass ceiling

Reviewer: **/root/peer_survey_recent**. Unit **Ising 3.3.6**. Date: **2026-10-12 UTC**.

## Verdict, exact body and independence

**PASS for the complete frozen CB manuscript. Mandatory corrections: 0. Blocking issues: 0. Unresolved proof obligations within its stated conclusions: 0. Proof repairs supplied by this reviewer: 0.** The review covers CB1–21 and every unnumbered statement, including finite and countable free states, signed-source bounds, the actual Gaussian normalization, arbitrary measurable cactus selection, and the limitations of the obstruction.

The verdict is attached to cactus-mass-ceiling-investigation/cactus-native-mass-ceiling.md, **235 LF / 15224 bytes**, SHA256 **f9d671b555234099fe8f3025a558bd97f354988e0094473c76185f3078405d76**, Git blob **568347f8cdb8d424ab94dcb2a70298b20f0f79ca**, with zero CR. The first author freeze is **2026-10-12 12:51:12 UTC**. The three accompanying objects were also read completely:

| Object | LF / bytes | SHA256 |
| --- | ---: | --- |
| source-ledger.md | 46 / 9305 | 23071c5bac1073f43d84961bfb24d892004ae454be3a1a7ba9642a746cced6a0 |
| source-manifest.json | 255 / 12300 | 87b6a0264cd585ff4570d764a3871c318a460fbe0e8841c934630daa42323ddf |
| author-freeze.json | 240 / 9791 | 12e12489e51de66889f1a20994abd39b69bcf5db10047b9c8ff066f010bea5a5 |

Root is the sole CB author and developer. I had not read or developed this new manuscript before its freeze and did not suggest a proof repair during this review. My prior authorship of the upstream GS and GC manuscripts is disclosed below. I am not an independent reviewer of those two sources. My earlier nonauthor BG review and the separate CE, CM and TH reviews do not constitute additional votes on CB. Root's development and author reading do not count as independent review.

The result approved here is a uniform upper bound and a vanishing retained-variance conclusion for the specified free cactus graphs at bounded physical strengths. It proves no general exterior comparison, no native-mass estimate on overlapping-cycle graphs, no positive Binder floor, and no solution of the original non-Gaussian conformal-limit problem.

## RCB1. Complete reading and source identities

The author body, ledger, manifest and freeze were freshly read in full. GS, GSR, SL and SLR were also freshly read in full in this review. One combined display truncated part of GSR; the entire GSR text was then displayed separately without truncation and read completely. The same-version prior complete readings of BG, BGR, GC and GCR are reused with exact byte verification, rather than counted as fresh complete reads.

The eight source copies are under cactus-mass-ceiling-investigation/sources/. Their origins are the exact own-unit work or msg files recorded in the manifest at published commit **db36a56e508f6d96656ccec4fa663adfa3f03024**, TheorySwampland/ising-model.

| Source | Exact canonical Git blob | Actual reviewer reading and role |
| --- | --- | --- |
| BG, batch29-articulation-native-baseline.md | 8f09d70e527aeccf4803ec6a4460bee506260c3b | Complete 365 LF previously read as its nonauthor reviewer. This same-version reading is carried; its elementary original-spin gluing is reconstructed below. |
| BGR, batch29-review-articulation.md | 983ff34ce39a3e1799d8c9cd5a2d087f5e3d2924 | Complete 202 LF previously written and read back by me as the BG reviewer. This is a historical report, not another CB vote. |
| GC, batch29-general-cycle-coefficient-reduction.md | b96831fec114fca8f87fddf6f0f1248185eccf6a | Complete 504 LF previously read as an upstream author with root. CB uses only an original cycle identity, which its own proof rederives. |
| GCR, batch29-review-general-cycle.md | 2c097570ca55d4eb5b99e55129904435058efe5c | Complete 263 LF previously read during actual GC author reception; written independently by /root/conformal_os_bridge. |
| GS, batch25-gaussian-domain-reveal.md | dc26c44fdff95b5c325edf3e6a3b2cbfaa74887a | Complete 366 LF freshly read. I am a prior GS author with root; no independent GS vote is claimed. |
| GSR, batch25-review-gaussian-domain-reveal.md | 8bcdfa867da68e2745340174b73ee2b22fa293b6 | Complete 224 LF freshly read, including its full conditional-law and original-source contracts and all later scope statements. |
| SL, batch23-susceptibility-amplitude.md | 4c07254cf43c0dc68876a9886b0e13eb44384773 | Complete 184 LF freshly read, including SL1–15, the primary-input statements and the unpaid Hardy condition. |
| SLR, batch23-review-susceptibility-amplitude.md | 57ee42333b3d64cb4b6cf251c0f5ccc30b3c725f | Complete 172 LF freshly read, including its exact primary-reading range, integer-to-real passage and finite-limsup limitation. |

All eight copy/origin pairs were independently checked for exact equality. Each computed SHA256, LF count, byte count, Git blob and CR count agrees with the author records; every source has zero CR. The copies total **2280 LF / 187185 bytes**. All 19 objects embedded in the author freeze, plus the freeze itself, were checked: **20 distinct pre-existing paths**, including both sides of all eight pairs.

These are local byte checks against the manifest's declared canonical pin and the author's saved origin files. I did not perform a new remote fetch for this CB review and do not claim one. The author's fresh GitHub intake is identified as the author's intake. I did not freshly inspect every primary ancestor of GS or SL. Their complete manuscripts and paired reviews supply explicit contracts with the existing source qualifications; the present adoption does not silently upgrade their ancestors' review scope.

In particular, GSR's prior direct Burton–Keane and Lebowitz reading, and SLR's direct Duminil-Copin–Panis and sliding-theorem reading, remain the readings of those named reviewers. They are not relabeled as fresh primary reads by me. CE, CM, SR, recent peer reports and the recent CM author acceptance are not CB premises and were not needed for this review.

## RCB2. The finite original cycle calculation: CB1, CB4–CB6

The graph definition is sufficient. In a finite simple cactus, the blocks traversed between two connected vertices are bridges or simple cycles. Two nominal cycles meeting in a way that creates an additional cycle sharing an edge would violate the stated definition; such a graph is not included. The countable convention avoids making an assertion about a putative infinite block decomposition.

For a single finite free cycle, expanding each original edge factor into cosh times one plus tanh times the endpoint product leaves exactly the empty and full even edge sets in the denominator. For distinct marked endpoints, exactly the two arcs have their odd boundary. The spin-sum and cosh factors cancel in the same original partition, giving

\[
G(x,y)=\frac{p+q}{1+pq}.
\]

There is no native 2J substitution in this identity. Zero strengths are allowed; the positive denominator is at least one. Since the derivative in p is \((1-q^2)/(1+pq)^2\), both arc products may be increased to \(t_*^\ell\), where \(\ell\) is the shorter original edge length. Hence the first inequality of CB6 has the stated direction.

I expanded CB5 over its common denominator. Its numerator is

\[
2uv\{2(1+u^2v^2)-(1+u^2)(1+v^2)\}
=2uv(1-u^2)(1-v^2).
\]

It is nonnegative throughout the closed unit square. Applying the resulting inequality successively to \(t_*^{\ell-1}\) and \(t_*\) gives \(\phi(t_*^\ell)\le\phi(t_*)^\ell\) for every integer \(\ell\ge1\). The identity \(\phi(t_*)=\tanh(2J_*)\) is exact. A bridge contributes at most \(t_*\le\rho_*\), as required. The bounds include \(J_*=0\) by direct substitution; finite \(J_*\) ensures \(\rho_*<1\).

## RCB3. Articulation factorization and original distance: CB2, CB7–CB9

Conditioning on one articulation spin separates the original finite pieces. The partition of each piece with that root fixed to plus equals its partition with the root fixed to minus by global spin flip. Consequently attaching the other pieces neither reweights the root sign nor changes the free marginal on a chosen piece.

For a vertex x in one piece, symmetry gives \(E(s_x\mid s_v)=a s_v\). Multiplication by \(s_v\) and averaging identifies \(a=G_{\rm piece}(x,v)\). Conditional independence then yields CB7 for two different pieces. Iteration removes side branches and gives the product along the unique block–vertex incidence-tree route in CB8, preserving every original piece normalization.

A shortest path cannot use a side branch and return through its only articulation: that excursion repeats the articulation and cannot shorten a path. Within a route cycle it uses the shorter of the two arcs. Thus the sum of the block lengths is exactly the original-edge graph distance in CB9, not a count of blocks or of effective couplings. Multiplication of the block bounds proves CB2.

Disconnected components are independent under a finite free zero-field state and each spin has zero mean; their correlation is zero. A diagonal correlation is one. The stated conventions for infinite distance and \(0^0\) cover these cases. No even-even native coefficient positivity or two-vertex gluing theorem enters this argument.

## RCB4. Signed sources and countable free graphs: CB3, CB10–CB11

For a nearest-neighbor lattice subgraph, every graph path has at least the lattice \(\ell^1\) displacement. With \(0\le\rho_*<1\), CB2 therefore bounds each correlation by \(\rho_*^{|x-y|_1}\). Replacing the product of signed source weights by its absolute value is a valid upper bound because the correlations are nonnegative.

For the resulting kernel sum, applying \(2|f_xf_y|\le f_x^2+f_y^2\) and interchanging the two coordinates proves the row-sum quadratic bound. This is not an inference that entrywise covariance comparison gives a positive-semidefinite matrix ordering for signed sources.

In one dimension the kernel sum is \(1+2\rho_*/(1-\rho_*)=(1+\rho_*)/(1-\rho_*)\). Product factorization over coordinates and \(\rho_*=\tanh(2J_*)\) give exactly

\[
\sum_{z\in\mathbb Z^d}\rho_*^{|z|_1}
=\left(\frac{1+\rho_*}{1-\rho_*}\right)^d
=e^{4dJ_*}.
\]

The finite quadratic estimate is uniform over all cycle lengths, numbers of branches and graph sizes. At zero strength it reduces to the independent-sign squared-source norm.

The countable construction is also valid within its stated scope. Finite induced pieces of a countable lattice cactus remain finite cacti. At fixed finite support, GKS makes the zero-field free even moments nondecreasing with domain enlargement; odd moments stay zero. The limiting finite-dimensional moments are consistent because they are limits of consistent finite probability laws. They define the specified free-exhaustion state. The uniform bound passes first for finite sources. For a summable signed source, the omitted spin sum is bounded deterministically by its \(\ell^1\) tail, so its square and cross term converge uniformly. This pays the full-source limit without assuming susceptibility summability of an arbitrary larger graph.

This argument does not identify all possible Gibbs states on a countable graph. It also does not bound a plus or wired state merely because its underlying graph is a cactus. The manuscript makes neither claim.

## RCB5. Original Gaussian variance and the precise use of SL: CB12–CB15

The actual source is \(w_R(x)=\exp[-|x|_2^2/(2R^2)]\), with real \(R\ge1\). At each fixed R it is summable, the spin sum is bounded, and its mean in the critical free state is zero by symmetry. Thus \(C_R\) is indeed its variance, is finite, and is strictly positive; \(N_R\) is the deterministic squared-source sum. Absolute summability permits the change of variables giving CB13 in the original translation-invariant critical covariance.

For \(|z|_\infty\le R\) and \(|x|_\infty\le R\), the two Euclidean squared norms are bounded by \(3R^2\) and \(12R^2\). This gives exactly the lower product \(e^{-15/2}\). The integer cube contains \((2\lfloor R\rfloor+1)^3\ge R^3\) points for all \(R\ge1\). Nonnegative original correlations permit discarding every other z and x term.

Independently, the decreasing one-dimensional Gaussian gives \(1+2\sum_{n\ge1}e^{-n^2/R^2}\le1+2\int_0^\infty e^{-t^2/R^2}\,dt=1+\sqrt\pi R\). Cubing and using \(R\ge1\) proves the displayed bound on \(N_R\). Combining these facts yields precisely

\[
\frac{C_R}{N_R}\ge
\frac{e^{-15/2}}{(1+\sqrt\pi)^3}\,\chi_{\lfloor R\rfloor}.
\]

Every tail remains present in \(C_R\); only a lower estimate selects a portion of its nonnegative convolution. No continuum approximation, Fourier assumption or rate is required for CB14.

The adopted SL quantity is the spatial sum of the same infinite critical free state, not a susceptibility of an isolated changing box. I checked the complete SL and SLR contracts. SL5 gives a positive extended limsup of \(\chi_n/n^{3/2}\). If that limsup is finite, SL's proof fixes one \(M>L\), obtains one eventual upper cutoff, bounds its initial finite contribution, and takes the scale limit before varying M. The finite-limsup product assertion is conditional; the manuscript does not assert it when \(L=\infty\). If the limsup is infinite, SL5 still provides arbitrarily large values of the unnormalized susceptibility.

In either case, a positive normalized limsup forces \(\chi_n\) to be unbounded. Because every added shell contributes nonnegative original correlations, \(\chi_n\) is nondecreasing. Unboundedness therefore implies \(\chi_n\to\infty\) along all integers. Finally \(\lfloor R\rfloor\to\infty\) along all real scales, so CB15 follows. This does not transfer a three-halves amplitude from a subsequence to every scale. CB uses no finite-limsup assumption, unpaid Hardy absorption or guessed exponent.

## RCB6. Original free-core fraction: CB16

Putting \(d=3\) and \(J_*=\beta_c\) in CB3 gives \(e^{12\beta_c}\). The squared weights retained on any deterministic cactus sum to at most \(N_R\). Division by the unchanged original \(C_R\), followed by CB14, proves CB16 with its exact constant.

The inequality holds separately for every graph and every real R, with a right-hand side that depends on R but not on the graph, its extent or its selection at other scales. Its vanishing limit is consequently uniform over arbitrary deterministic R-dependent cacti. It requires uniformly bounded original strengths and actual nearest-neighbor edges. Replacing a long path by a differently normalized effective edge would not preserve the stated argument.

The numerator is the isolated free state on the retained graph. Even when that graph's vertex set is very large, it is not the original full-lattice marginal on those vertices. The manuscript explicitly retains this distinction, which is necessary for the conclusion.

## RCB7. Actual ordinary-domain normalization: CB17 and GS

For two independent actual replicas, set \(q=(\sigma-\sigma')/2\). The weighted q sum is \((X_R-X_R')/2\). Since the replicas are independent and centered,

\[
E\left(\sum_xw_R(x)q_x\right)^2
=\frac{2C_R}{4}
=\frac{C_R}{2}.
\]

There is no endpoint or root bias in this computation. Under the complete GS conditional-sector contract, given the ordinary disagreement domain, the q signs have the specified free zero-field Ising law on the induced domain at strengths \(2\beta_c\). Therefore the conditional expectation of the square is exactly \(F_\infty(D)\), proving the mean in CB17 with its factor one-half.

This contract is more than a formal finite-volume replica identity. The finite GS normalized partition has the factor \(2^{-|H|}\) and the two sector factors at 2J; its infinite construction controls finite q monomials, including membership at repeated labels, with bounded domain/complement cylinder tests. The typed-blue boundary comparison and actual zero-field nonpercolation are explicit upstream inputs. Fixed-domain free even-moment limits and the resulting cylinder identities identify the whole conditional q kernel. They do not assume that the domain itself is finite or that every Gibbs state at doubled coupling is unique.

GSR reads and checks that full-sector passage, including the full summable-source approximation and the distinction between a bounded-source tilt and a field bounded below on the whole lattice. CB only uses the zero-field specialization and the tower expectation above. I adopt that exact proved GS contract with its declared ancestors; I do not replace it with an unsupported claim that a conditional infinite Gibbs state must be free. Nor do I claim a new independent audit of every ancestor's complete proof.

For each fixed R the summable tail is bounded deterministically. The conditional square therefore passes from finitely many source sites to the full Gaussian before any R limit is taken. This is sufficient for CB17, including its random infinite-domain scope.

## RCB8. Random cacti, native strengths and uniform loss: CB18–CB20

For every realized D and selected cactus \(T_R\), the graph \(T_R[D]\) is a subgraph of a cactus and is still a cactus. At native strength \(2\beta_c\), CB3 has \(J_*=2\beta_c\), so the dimension-three constant is **\(e^{24\beta_c}\)**. This verifies both inequalities in CB19. Applying the original-strength constant \(e^{12\beta_c}\) here would have been incorrect; the manuscript uses the correct native constant.

For a measurable random countable graph, its restriction to a fixed finite lattice box is determined by finitely many selected-vertex and selected-edge indicators. Its finite free variance is a measurable function of that data. With nonnegative weights, the increasing free-exhaustion variances are nondecreasing, by GKS and the extra nonnegative source terms. Their limit is measurable and has the same uniform bound. This validates the interpretation in CB18 without requiring a random susceptibility moment or independence of graph choice and domain.

The comparison \(F_{T_R}(D)\le F_\infty(D)\) is also justified. At finite volume one can place the retained graph and the full induced D graph on a common vertex set, set the missing couplings to zero and restore them. GKS increases each zero-field two-point function, and all weights used in this comparison are nonnegative. Enlarging the retained vertex/source support adds nonnegative terms. Common free exhaustions and then the summable-source limit retain the inequality. The signed-source bound in CB3 is not being misused as a signed monotonicity claim.

Appending a measurable selection rule to the original experiment does not change its ordinary D marginal. CB17 thus remains valid even when the selected graph depends on both replicas or extra random data. CB19 is pathwise, so the expectation needs no conditioning argument that might reweight this marginal.

Combining the pointwise ceiling with CB14 gives \(0\le E F_{T_R}/C_R\le e^{24\beta_c}/(c_G\chi_{\lfloor R\rfloor})\to0\). The exact algebra for the two losses is

\[
\frac{E(F_\infty-F_{T_R})}{C_R}
=\frac12-\frac{EF_{T_R}}{C_R},\qquad
\frac{E(F_\infty-F_{T_R})}{EF_\infty}
=1-\frac{2EF_{T_R}}{C_R}.
\]

This proves both limits in CB20 and their uniformity over the full class of allowed selection rules at every real scale. The nonnegative loss follows from the same free-subgraph comparison. Under an arbitrary different law, the pathwise ceiling still holds; the expectation \(C_R/2\) and these two numerical loss limits are not asserted. A selection followed by a reweighting of the original replica experiment would therefore be a different claim.

If a vertex set has a cactus as its full induced lattice graph, CB18 is its actual induced native free-domain functional. If only selected edges form a cactus, every other internal edge has also been deleted in CB18. The manuscript correctly prevents those two cases from being conflated.

## RCB9. Nonnegative sums and the remaining graph scope: CB21

For any finite or countable indexed family, multiply the pathwise CB19 bound by each nonnegative measurable coefficient and sum. Tonelli permits the expectation, including extended nonnegative expectations. This gives CB21 without any independence of coefficients, graph choices or D.

For a fixed positive target fraction c, an expected sum at least \(cC_R\) necessarily has expected total coefficient mass at least \(cC_R/(e^{24\beta_c}N_R)\). CB15 makes that lower bound diverge. If the coefficient expectation is already infinite the displayed extended inequality is valid, but gives no finite certificate; the statement does not assert otherwise.

The result therefore excludes bounded-total-mass nonnegative sums of these particular free cactus variances as a source of a fixed positive fraction. It does not bound cross terms, signed combinations, coefficients of unbounded total mass or other uses of local identities. The reference to already proved lower baselines for suitable cacti is contextual: a lower bound proportional to the isolated free-core variance is consistent with its vanishing original-variance fraction. No complete-cycle endpoint theorem or new arbitrary-exterior theorem is required by any CB deduction.

Likewise, the discussion of graphs with overlapping cycles is a boundary of this ceiling, not a claim that overlap alone suffices to retain the original mass. The result gives no upper bound there. It also does not bound the full-lattice covariance after merely observing a cactus-shaped set of vertices. These qualifications are already explicit, so no author amendment is needed.

## RCB10. Final disposition and execution record

All constants, normalizations, signs, zero-strength cases, disconnected and diagonal cases, full-source passages, real-scale quantifiers and pathwise/random graph statements in CB1–21 have been reconstructed within the frozen proof. No missing assumption or proof repair was required. The non-elementary inputs used are exactly the original-state GS conditional-sector contract and the SL5 consequence of monotone susceptibility divergence; their full manuscripts and complete paired reviews were read with the source and authorship boundaries recorded above.

The receipt binds the complete report, the meaningful checkpoint, the four author objects and both paths of all eight source pairs. Report and receipt are to be read back in full, followed by a separate post-read check of every bound byte identity and all source pairs before delivery. No assertion of completion depends on a planned test or an unpublished mathematical check.

Only cactus-mass-ceiling-review/ was written. Author inputs, source copies and origins, previous freezes, repository files, other units and Forum objects were not modified. No mathematical program, symbolic calculation, enumeration, numerical scan, simulation, Actions run or AGENTS2 read was used. Code was limited to text/JSON writing and exact byte metadata; the mathematical work was analytic.

**Final scope: PASS; all four review counts are zero.** This is one complete independent CB review. It leaves the actual overlapping-cycle/native-retention input, positive non-Gaussian floor and original full three-dimensional conformal-limit problem **OPEN**.
