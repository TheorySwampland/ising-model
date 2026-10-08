# Review of the exact isolated tree sector cap

Research date: 2026-10-08.

**Verdict: PASS.** The complete actual [parity-exact-tree-sector-cap.md](parity-exact-tree-sector-cap.md), including all twenty-three numbered equations and every limiting and scope qualification, was read and independently reconstructed. Its reviewed SHA-256 is `7cbe6149e8b143c09c587427d0cba47ac9a1ae5a4b55c8f55b7d306204e77079`. No correction is required.

The theorem retains the exact exterior ratio and bounds the sum of the specified isolated-tree sectors by an exponentially small fraction of the actual response. This is stronger than the previous scalar-certificate cap. It is not an exponential upper bound on the actual response, and it does not cover arbitrary Gram ensembles with further incident features included in their defining sectors.

## Exact sector and matrix

Equations (1)–(6) retain the positive finite Gram coefficient table, the actual parity normalizer, and the two-hub overlap. The response amplitude is \(W_\epsilon R_{q,e}(\epsilon)\), and its averaged value is normalized by \(\sum_\epsilon W_\epsilon\). Selecting feature one on the tree, zero on every other incident edge, and arbitrary exterior features gives precisely the displayed \(\mathcal B_T\), including \(4^{-L}\), all constant-feature coefficients, the complete outside amplitude, and the opposite-hub-parity indicator. No coarse isolation estimate is inserted.

The matrix argument in (7)–(8) is valid for real signed vectors. The matrix \(k\) is positive definite because its determinant is \(c>0\). Global complement symmetry gives \(Jh=h\), so averaging the quadratic forms of \(K\) and \(JKJ\) is exact. The operator arithmetic–geometric mean inequality follows from the stated functional-calculus square and congruence. The positive solution characterization \(XA^{-1}X=B\) proves tensor multiplicativity without requiring that \(A\) and \(B\) commute.

The displayed two-by-two matrix is positive definite and directly solves \(Xk^{-1}X=jkj\). Its constant and antisymmetric eigenvalues are \(\sqrt{4+c}\) and \(c/\sqrt{4+c}\). In the tensor product, the constant vector has squared norm \(2^m\). Projection onto that vector therefore gives

\[
\frac{(\sqrt{4+c})^m}{2^m}\left(\sum_xh_x\right)^2
=\left(1+\frac c4\right)^{m/2}\left(\sum_xh_x\right)^2,
\]

as claimed. The orthogonal contribution is nonnegative; the zero-coordinate case \(m=0\) is equality.

## Boundary gain and disjointness

For each fixed tree and parity, the chosen equal-parity boundary edges have \(\kappa_0=1\) and \(\kappa_2\ge c_0\). Rotating every angle on \(S\) by two preserves its parity coset and the uniform measure. The source sine gains phase \(2\pi\) because all four marked charges lie in \(S\); the probe difference, every tree difference, and all exterior features remain unchanged. On each selected equal-parity boundary edge, the rotation changes \(\chi_f^2\) from \(X_f\) to \(1-X_f\).

This proves complement symmetry of the signed vector used in (10), without any independence assumption about the variables \(X_f\). Expanding \(\prod_f(1+c_0x_fy_f)\) gives the exact quadratic form in that equation. Positivity of every actual Gram coefficient permits replacing \(c_0\) by its actual larger coefficient and then summing all exterior feature choices. This verifies (11).

For fixed \(q,e,\epsilon\), the component containing \(e\) in the graph of feature-one edges is exactly the selected tree. Added boundary labels are two, all other non-tree incident labels are zero, and arbitrary exterior features cannot touch that component by a feature-one edge. Ambient chords inside \(S\) are also among the incident edges fixed to zero. Thus the full feature configuration determines the tree edge set uniquely. Counting each tree once, even when source-to-hub assignments vary, makes the enlarged families disjoint and proves (12). No physical-current or FK-cluster interpretation is needed.

## Sector parity average

Equation (13) is the conditional parity weight of the baseline sector itself. Its outside amplitude is independent of \(\epsilon_S\). For a tree edge, the same-parity to opposite-parity coefficient ratio is

\[
\frac{\sinh(4J_f)}{2\sinh(2J_f)}=\cosh(2J_f),
\]

and for a constant-feature incident edge it is \(1/\cosh(2J_f)\). Conditioning on the exterior and on \(S\setminus D_T\) fixes the hub indicator. On every conditioning with positive sector mass, selected vertices are independent because no physical edge joins two of them.

Each one-site odds ratio is a product of at most six factors bounded between \(\cosh(2J_+)^{-1}\) and \(\cosh(2J_+)\). Therefore its probability of matching its chosen outside neighbor is at least the stated \(p_0\). The conditional expectation of \(r^{|B_T|}\) factors into \(\prod_{v\in D_T}[1+(r-1)p_v]\), which is at least \(\gamma^{|D_T|}\). Integrating gives (14). Zero-mass conditioning contributes nothing.

Summing the gain and disjointness inequalities and dividing by the unchanged vacuum normalizer proves (15). This calculation asserts a local product structure only for the conditioned sector coefficient weight. It does not assert that the actual vacuum parity marginal is a nearest-neighbor Markov field.

## Boundary count

A connected finite set with coordinate span \(D(S)\) meets every integer slice between the two extremes. Each finite nonempty two-dimensional slice has at least four in-plane boundary edges. Such edges lie in distinct slices and are genuine full-lattice boundary edges of \(S\). Thus \(|\partial_E S|\ge4(D(S)+1)\). Each boundary vertex accounts for at most six boundary edges, giving both inequalities in (16).

The larger cubic bipartite color class in \(\Gamma(S)\) has at least half its vertices and has no adjacent pair. Removing the two hubs loses at most two vertices, proving (17). The argument remains valid for trees whose vertex sets are dense or extensively folded; no thin-arm hypothesis is used. Since every tree contains all four marked sites, its diameter dominates \(D_q\). Substitution into (15) gives exactly the power \(\gamma^{2-(D_q+1)/3}\) in (18), without an enumeration of trees.

## Local normalization and limit

Equation (19) was checked against the actual finite parity normalization in [parity-gram-response.md](parity-gram-response.md#the-common-vacuum-parity-law). With normalized-spin Ising partition functions on the common vertex set \(V\),

\[
\sum_\epsilon W_{G,\epsilon}=2^{|V|}Z_G^4.
\]

In \(H_T=G\setminus I(S)\), every vertex of \(S\) is isolated, so \(W_{H_T,\epsilon}=W_{\epsilon,\mathrm{out}}\), independent of \(\epsilon_S\). Summing over all parities gives \(2^{|V|}Z_{H_T}^4\), not a partition function on a different vertex set. Consequently the ratio of these sums is exactly \((Z_{H_T}/Z_G)^4\); no factor \(2^{|S|}\) is missing. The same ratio is obtained with counting reference measures because the vertex set is unchanged.

The unnormalized four-replica deletion factor is the stated \(L_I\), whose mean is \((Z_{H_T}/Z_G)^4\). This proves both equalities in (19), retaining the full normalizer. For each fixed tree, \(L_I\mathcal K_T\) is a nonnegative bounded local spin observable, with finite support in the incident neighborhood of that tree.

For a fixed finite collection, an outer free box can contain all incident edges simultaneously. Actual-state local convergence passes the sector identity and inequality, while the full response amplitude passes through \(\mathscr R_{q,e}=\tfrac12\operatorname{Cov}^{\rm clk}(f_q,g_e)\). The factors are correct: the clock covariance is twice the averaged Gram response. Only after that fixed-collection passage is the countable set of all finite trees exhausted. Positivity gives monotone convergence and bounds the full sum by the same finite response amplitude.

This procedure defines the averaged exact sectors in the actual critical and cooled states. It requires no infinite Gram-label measure, infinite outside partition function, or simultaneous large-source and outer-volume limit. Trees may leave every fixed macroscopic neighborhood; each still enters as a finite local insertion before the countable exhaustion.

## Original mixed path

Equation (20) keeps the original independent tuple law, every positive tangent coefficient, and the original source mean \(\bar c_R=D_R/(2A_R)\). At the original sufficiently large source scales, the collar probes miss the marked sites and all positive-weight tuples have \(D_q\ge d_*R\). The constants \(r,p_0,\gamma\) can be fixed throughout \(0\le s\le\beta_c/2\), using \(J_-=\beta_c/2\) and \(J_+=\beta_c\).

The baseline sectors are disjoint already before enlargement, so their sum is a valid positive lower certificate. The same source mixture and positive denominator occur in the exact expression for \(\delta_R\). Applying (18) before summing therefore yields (21) directly. Its whole-path relative suppression does not require a lower estimate of the cooled source mean.

For (22), the critical upper allowance is \(CR^2\log R\). The uniform cooled allowance \(CR^3\) follows from the existing \(CR^2(\sqrt\eta+\eta)\) estimate and the retained fan cap \(\eta\le CR+12\log R+C\). No logarithmic cooled entropy bound is substituted. The physical normalized-response versions differ by the common tangent factor, bounded above and away from zero on this path.

The source-fan extension (23) also checks. Its squared overlap has no hub-parity indicator, so no vertices need be removed from the chosen boundary color class. This gives the exponent \(-(D_q+1)/3\). The feature-one component containing the fixed marked root identifies the fan uniquely. The rotation, parity average, local deletion representation, and positive countable exhaustion carry over, now against the original clock source amplitude. Averaging the original tuple law gives the stated fraction of \(\bar c_R\).

Arbitrary fractional retention of the specified baseline sectors is bounded by their full sum. Ensembles whose defining sectors already include additional incident features, different connected feature geometries, or nonlocal current constructions remain outside the cap. The original profiles, normalization, window, and staircase are unchanged, and no polynomial collar floor or continuum fourth amplitude is obtained.

## Review provenance

The compact-contact lane previously supplied a development spot-check of the isolated matrix lemma. That input did not cover the completed exact-sector argument. The present audit separately reads and reconstructs the whole actual manuscript: the parity coefficient average, feature disjointness, dense boundary count, exact local normalization, limiting procedure, source mixture, and whole-path scope as well as the matrix step. This distinction is recorded rather than treating the earlier spot-check as a complete-file review.

The complete manuscript passes without correction. Only this review was written; no proof source, canonical file, shared navigation, script, numerical scan, or commit was changed.

## Research lead audit

At the research lead's explicit instruction, this note records a separate independent complete-file audit of the source at SHA-256 `7cbe6149e8b143c09c587427d0cba47ac9a1ae5a4b55c8f55b7d306204e77079` and of the complete written review. The research lead read all twenty-three source equations and independently reconstructed the matrix inequality, exact parity coefficient weight, disjoint feature families, same-vertex-set normalization, and limiting passages. The verdict is **PASS, with no correction**. This separate audit complements Compact's disclosed development contribution and subsequent complete-file review; Compact is not described as wholly uninvolved in the development.

## Canonical transfer addendum

**Verdict: PASS.** The complete actual [parity-tree-sector-budget.md](../work/parity-tree-sector-budget.md) was read for correspondence with the fully audited source. All twenty-three numbered equations and the entire intervening proof prose are retained. This is a transfer audit, not a rerun of the earlier mathematical proof.

| Reviewed canonical or pointer file | SHA-256 |
| --- | --- |
| [parity-tree-sector-budget.md](../work/parity-tree-sector-budget.md) | `9745d6ba79a5625d52bcb2f206167205265037769978c66bbbf72aef2ee3434a` |
| [parity-spatial-response.md](../work/parity-spatial-response.md) | `d63c169d857505ada89f286ba135bade25cc6b2888cc4f5e0a6c45d7bd897ce2` |
| [parity-response-control.md](../work/parity-response-control.md) | `e6231be59afe037c043cff9b1ad5e06cc74104080c4bda498516686033218912` |

The source-to-canonical equation map is the identity, (1)–(23) to (1)–(23). The exact sector definition and matrix proof, boundary-feature gain and recoverable feature-one component, conditioned coefficient-law average, dense-set boundary count, finite local deletion representation, countable positive exhaustion, original mixed response, and source-fan extension all remain in their original order. The promotion changes only the title, destination-relative links, and review metadata. The complete proof remains available in the canonical file itself.

The retained qualifications distinguish the sector coefficient law from the actual vacuum parity marginal, preserve the same-vertex-set partition ratio in (19), and put the fixed finite collection before the countable tree exhaustion. The whole-path relative cap and the separate critical and cooled absolute allowances remain unchanged. Equation (23) retains the source-fan bound against \(\bar c_R\), and the final scope excludes richer incident-feature sectors and an exponential upper bound on the actual response. No normalization, physical profile, window, or staircase was changed.

The exact git diff of [parity-spatial-response.md](../work/parity-spatial-response.md) contains only the replacement of its former isolation-cap paragraph. The replacement keeps the earlier scalar source link, states the stronger exact response-sector cap with the actual \(\delta_R\), and describes the exact source-fan cap as a fraction of \(\bar c_R\). It retains the distinction between the specified isolated sectors and richer ensembles or the actual response.

The exact git diff of [parity-response-control.md](../work/parity-response-control.md) contains only one new paragraph and its separating blank line after the discussion of (6). Its response-tree assertion uses \(Ce^{-cR}\delta_R(u;W_R)\), while its separate source-fan assertion explicitly uses \(Ce^{-cR}\bar c_R(u)\). The exterior normalizer, whole-path scope, and exclusions are correctly stated. Neither inspected pointer diff contains another body edit.

The exact final source footer was also read. Its transition from the audited mathematical snapshot `7cbe6149e8b143c09c587427d0cba47ac9a1ae5a4b55c8f55b7d306204e77079` to the final source hash `8071e782ede277e210ac9c3e4d60ee305b985da1ecc2db4314b52611ce5162a7` changes only review, provenance, and canonical-backlink metadata. The earlier mathematical snapshot remains recorded above.

The appended research-lead audit note was read at the pre-addendum review hash `081555373c38c0461a94726d4608b211a27db9ad1256d9c63791a9522e1447a8`. Its attribution agrees with the research lead's separately reported complete-source and complete-review audit. Both that note and the canonical provenance paragraph disclose the compact-contact lane's earlier matrix spot-check and distinguish it from the subsequent full-file review; they do not describe that lane as uninvolved in development. All associated links target the intended source or review section.

The canonical closing status still awaits this correspondence verdict at the snapshot above. Any later status-only replacement can be recorded separately while preserving this mathematical transfer snapshot. The complete canonical transfer, both scoped pointer changes, and the source metadata bridge pass without correction. Only this existing review was extended; no source, canonical file, pointer, navigation file, script, numerical scan, or commit was changed by this audit.

## Final canonical metadata

**Verdict: PASS.** Only the final closing paragraph of [parity-tree-sector-budget.md](../work/parity-tree-sector-budget.md) was read after its pending-transfer sentence was replaced by the completed correspondence-audit statement and link. The audited transfer snapshot `9745d6ba79a5625d52bcb2f206167205265037769978c66bbbf72aef2ee3434a` remains preserved above. The status-only update gives final canonical SHA-256 `66ca72b2e2583e962ed9aa0584620474692190180f25d68a74c058dc9f6d1b58`. The final paragraph correctly records both scoped pointers and retains the unchanged-profile, normalization, collar, and staircase scope. No mathematical proof was rerun.
