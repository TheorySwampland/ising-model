# Complete nonauthor review: forest even variance below the norm threshold

Reviewer: transport_review. Author: foundation_audit. Unit: Ising 3.3.3. Date: 2026-10-08 UTC.

**PASS for the complete FG1–FG22 manuscript and its stated corollaries and scope. No mathematical or required wording correction is requested.** The proof supplies a degree-and-coupling dependent linear bound for every nonnegative source on a finite free forest satisfying the strict norm gap. It supplies no universal all-coupling forest constant, no sparse-observation t²A budget, and no result obtained by replacing the original critical cubic law by a tree.

## Exact object and independence

The reviewed main file is `forest-even-variance-below-l4-threshold.md`, 13,618 bytes, 269 literal LF, zero CR, SHA256 `38a35737d1870fc31336927c49cddb25965b065aef612a0a52204f839073ee6d`, Git blob `a02e0b7860c3d7ffe6a30e7f191f4450d227e927`. The complete main text, all FG formulas, all untagged mathematical assertions and the entire source/validation prose were read. The supplied freeze's fifteen object identities were checked, and all sixteen files including that freeze were copied byte for byte to this review's `author-packet/` before replay. The author objects were not modified.

The reviewer earlier supplied an author-side constant calculation for the separate FSR edge-source theorem. That prior role is disclosed; it is not a review of FSR and not a development contribution to FG. The reviewer did not develop FG10, FG13, its operator-norm argument, the Efron–Stein synthesis, its checker, or its chosen fixture. Before this review, root and the author announced the norm-gap candidate and role boundaries, but the reviewer supplied no proof suggestion. The unrelated general-graph F6 manuscript is authored by this reviewer; it is neither an FG premise nor an independent review of FG. This document contributes one complete nonauthor FG review, not additional votes for any predecessor.

## Original allocation and the auxiliary bond comparison

The exact tree law was independently checked from root spins and edge increments. In the original free spin law, edge products are independent with means g_e. Two independent copies consequently give independent allocation edge signs with means g_e² and plus probabilities (1+g_e²)/2. Given the complete allocation, the remaining first-copy spin correlation along an agreement edge is tanh(2J_e)=2g_e/(1+g_e²), and it is zero along a disagreement edge. A connected agreement path has equal endpoint allocation signs, so the two conditional square moments agree. This gives the original undivided source polynomial M=Vm in FG8, including every diagonal/empty path and every zero source weight.

The random factors Z_e have E Z_e=g_e and E Z_e²=2g_e²/(1+g_e²). The inequality E Z_e²≤g_e follows from 2g_e≤1+g_e². It holds throughout [0,1], including zero. Because the graph is a forest, all path factors use each edge at most once before squaring. In a product of two path monomials, exponents are therefore zero, one or two. Independent Bernoulli(g_e) factors have the same first moments and larger second moments. Nonnegative source coefficients justify termwise comparison of the two squared polynomials. Their means both equal the unchanged original V, so subtracting that same V² proves FG10. There is no comparison of separately normalized or altered source laws.

The auxiliary Bernoulli(g_e) cluster construction indeed has the original one-copy Ising spin marginal on a forest. Given a parent sign, an open edge preserves it; a closed edge begins a new independent fair cluster sign. Hence a child agrees with its parent with probability (1+g_e)/2. The root and the resulting edge increments have the usual independent tree construction. This is the free one-copy FK law; the independent bond probability is tanh J_e, rather than the Edwards–Sokal opening parameter conditional on spins.

The distinction from FI is substantive and correctly stated. FI observes the complete pair allocation q and a free FK graph on its agreement graph at coupling 2J. Its density rho is a conditional projection on that finer record. The present Q/V is defined under a different single-copy bond law. FG does not assert that Q/V is that rho or that its record refines q. Its comparison is the explicit path-polynomial moment argument above, which needs no backwards information inequality.

## Root-cluster second moments

For a rooted branch, R=w_root+sum B_j R_j has independent branch pairs. Directly computing the variance of each term gives

\[
\operatorname{Var}(B_jR_j)
=g_j\operatorname{Var}(R_j)+g_j(1-g_j)(ER_j)^2.
\]

This proves FG12 with coefficient g_j on the child variance, not g_j². Iterating along the path from v to a nonroot vertex z contributes the product of the previous path probabilities times g_z(1-g_z)a_z². Thus the complete path factor is exactly G_vz(1-g_z), proving FG13. No edge or orientation is omitted. The cavity potential satisfies 0≤a_z≤F_z under the original nonnegative weights. Adding the root term F_v² and using G_vv=1 gives H≤G(F²) entrywise. Distinct physical tree components contribute zero off-block correlations and require no connector convention here.

## Correlation factorization and the strict norm gap

Rooting each nonsingleton tree at a leaf ensures every vertex has at most b=max(1,Delta−1) children, including the root. For the downward operator U, direct summation gives ||U||_p≤g b^(1/p). Hölder applied to each parent's sum of child values gives ||U^T||_p≤g b^(1−1/p). Both estimates use counting measure; no branching weights are silently inserted.

The innovation identity sigma_z=g_z sigma_parent+epsilon_z has conditional mean-zero innovations and conditional variance 1−g_z² in an ancestor-first order. The root spin and all innovations are pairwise uncorrelated. Solving the triangular recursion therefore gives exactly

\[
G=(I-U)^{-1}D_0(I-U^T)^{-1},
\]

with root diagonal one and nonroot diagonal 1−g_z². This is a covariance factorization of the original spin field; it is not a Gaussian-law substitution. Nilpotence makes both inverses finite sums. Under g b^(3/4)<1, both geometric majorants converge for p=2 and p=4, and ||D_0||_p≤1. The stated C_p in FG3 and FG16 follows without missing a root-degree factor.

Combining entrywise nonnegativity with these operator bounds gives

\[
\|H\|_2\le C_2\|F^2\|_2
=C_2\|F\|_4^2
\le C_2C_4^2\|w\|_4^2.
\]

The exponent four on C_4 after squaring is correct. The strict inequality in the norm threshold is genuinely used. The argument makes no assertion at equality or after the norm gap closes.

## Product-bond variance and the physical fourth defect

For a finite product Bernoulli measure, the variance tensorization in FG18 equals the sum of the single-coordinate conditional variances. Its coefficient is g_e(1−g_e), with no missing factor two. The manuscript's orthogonal product-component proof verifies the inequality even with deterministic zero coordinates omitted.

Deleting one forest edge separates its two sides. Opening it merges exactly the two endpoint clusters, so the increment of Q is 2 R_a|b R_b|a. These two cut-side masses are independent. Hence the resampling energy is 4 sum g_e(1−g_e) H_a|b H_b|a. Under the natural restriction of a full bond configuration, nonnegative weights imply H_a|b≤H_a. The elementary product bound then gives

\[
4\sum_e g_e(1-g_e)H_aH_b
\le2\gamma(g)\sum_e(H_a^2+H_b^2)
\le2\Delta\gamma(g)\|H\|_2^2.
\]

The factor 2Delta in L is therefore correct. This is where a finite degree bound enters after the correlation-norm step.

The exact original cavity identity (16) of `source-averaged-current-transfer.md` was read and reconstructed from its displayed finite cavity expansion. The linear cavity coefficient is the cut-side source potential. The cubic coefficient propagates with g_e and receives g_e(1−g_e²) times the cube of the incoming potential. Summing the third derivative against the original source counts each edge orientation once and yields precisely FG21. The normalizations are K=3V²−EX⁴ and delta=K/(2V²); no augmented-cluster collision quantity is substituted for either.

Every term in that cavity formula is nonnegative, and F_x≥w_x. Thus K≥2 sum w_x⁴ and sum w_x⁴/V²≤delta. Combining this with FG10 and FG20 proves FG4 with exactly

\[
L(\Delta,g)=2\Delta\gamma(g)C_2^2C_4^4.
\]

The proof preserves the same V at each step. It never changes the original ordered endpoint prior, conditions away repeated marks or normalizes a source on only one side of a cut.

## Boundary cases, scope and source-reading limits

An edgeless graph has m=1 and Delta=0 gives L=0. If g=0, all path factors on nonempty paths vanish, m=1 and gamma=0. Isolated vertices, disconnected components and zero weights are retained throughout. For Delta=1 or 2, b=1 and every fixed g<1 has a finite constant; this is not a uniform constant as g tends to one. Global source rescaling cancels through V² as it should. The color corollary follows from the inherited Var(f)=delta+2Var(m), and further independent noise contracts the even variance without producing an additional factor t².

The claimed contrast with FD is correct: the earlier 2(sqrt(delta)−delta) estimate allows all finite forest couplings, whereas FG improves the rate to O(delta) with an additional common norm gap. The theorem is finite-forest mathematics. A sequence obeying a fixed degree/coupling gap has the same constant, but no spanning-tree deletion argument transfers it to the full critical cubic law. No part of this review interprets it as settling the original non-Gaussian conformal-limit problem.

The current review's precise predecessor reading is as follows. Complete bytes are archived for all supplied objects; this does not imply complete reading of every supplied ancestor.

| Source | Actual read in this review or immediately preceding task | Use |
|---|---|---|
| query-even-mode.md | LF1–340, containing complete T3–T20, statement/scope and start of the later regular-tree section | Exact original tree allocation law, source polynomial and arbitrary-source recurrence scope. Later T21–T36 arguments not freshly reviewed. |
| source-averaged-current-transfer.md | Complete 217 LF | Original normalization and full cavity derivation (14)–(17); its other current statements are not adopted as new FG premises. |
| fk-source-information-sharpening.md | Complete 236 LF | Exact paired observed domain, especially FI1–FI3, distinguished from Q. |
| fk-source-information-sharpening-review.md | Complete 201 LF | Domain/normalization guard and historical role; no additional FI review vote. |
| connected-observation-hierarchy.md | Complete same 281-LF object read in the immediately preceding F6 task; identity matched in this packet | CH1–CH6 component attribution; no need to rerun or count a new review. |
| forest-even-variance-defect.md | Complete 185 LF | Comparison of assumptions and rate; its proof is not an FG dependency. |
| query-even-mode-review.md, tree-threshold-appendix.md and its review, physical-even-mode-calibration.md and its review | Identity-checked and archived, not freshly read for this FG review | No fresh certification of their complete theorems or a complete-history priority claim. |

The author's own larger read history remains recorded as author-reported scope in its unchanged ledger. This review certifies the FG proof, not an exhaustive literature novelty claim. No new ADC/GHS/primary-paper audit or full ancestral current-law reconstruction is claimed.

## Static checker audit and one independent replay

The entire 223-LF checker and 77-LF report were read before execution. The frozen code SHA256 is `963dd76891d807fb350a76269f2ea37252297bafddbea659fc23ed5f1cdd57e3`, blob `5fc0f1edd0b4c8e0dd94b5c48850c0e5dbe68161`. It writes next to its own script, so an unchanged copy was placed in this review's separate `replay/` directory; no author output was overwritten.

Exactly one independent replay was performed:

```
uv run python forest-linear-gap-review/replay/check_forest_linear_gap.py
```

It exited with code 0 and printed PASS for one fixture and 16,384 ordered replica pairs. The generated report is byte-identical to the frozen author report: 1,576 bytes, SHA256 `618ab491f7f9deaee2108b0cc7995c0108ee30dd938cdf0304c5c8dfcc7a4cf6`, blob `4bf5e8d9e82434ee891ce3737203934f8e871a0f`.

The code enumerates one seven-vertex forest, 128 original spin states, 16,384 ordered pairs, all 128 allocation atoms and 32 bond bit patterns. The zero-coupling edge makes half the bond patterns zero probability; they are still enumerated. It checks the original conditional source polynomial at every allocation atom, both path-polynomial moments, all seven root second-moment identities, the cut-side energy, tensorization/degree ceiling, the exact cavity identity and the covariance factorization using rational arithmetic. Its gap check is the exact equivalent gmax⁴ b³=8/81<1. It is not a graph scan. The uniform geometric-series norm bound and the general theorem are certified by the analytic proof, not by this fixture or a numerical norm test.

The author ledger reports two development executions and discloses moving the zero edge to the separate component so the final branch has three positive couplings. This review leaves that historical record untouched and does not claim to have independently reconstructed the earlier execution. The independent replay count here is one, distinct from that author-reported history. No new checker or additional mathematical program was run. Copying, hashing and line-count authentication are identity operations, not mathematical tests.

**Final decision: PASS, with no required revision.** The accepted conclusion is exactly FG4 and its stated finite-forest consequences under FG1. The original critical cubic and positive-time posterior gaps remain outside the proved scope.
