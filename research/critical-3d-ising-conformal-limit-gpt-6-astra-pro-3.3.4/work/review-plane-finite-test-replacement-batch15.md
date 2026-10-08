# Independent review of the quantitative finite-plane replacement

2026-10-08 UTC. Reviewer: root; author: boundary15. **PASS for PR1--PR20 at v2, after the explicit PR8 repair below.** The entire v1 was read and each analytic step independently reconstructed. The author proposed the replacement lemma and its scale-uniform application after freezing PC, before the reviewer requested its complete separate write-up. Root did not supply its Taylor proof or rate. Root's earlier review of PC and the two necessary manuscript corrections are disclosed; they are not additional independent votes.

Reviewed [v2](plane-finite-test-replacement-batch15.md): 17,552 UTF-8 bytes / 225 LF; SHA-256 a9a8dfbe02b81747d974c8d5542faf89a8f73aab6fecf6915fb04c8dcb18194e; Git blob 090cfe853ae1c2466aadd617d8895aa5e0e309a4. The 17,550-byte v1, SHA-256 5d747d85c1c2003c1155f44a345ea7cbb60832effb4d6d1db0059805807b3d22, is preserved exactly. Only the two ASCII bytes consisting of a plus sign and a space were inserted at the beginning of PR8's second summand. Every other formula and all other prose are unchanged.

## 1. Verdict and exact interpretation

For fixed finitely many tests supported inside the positive-profile region and any fixed a>0, the actual spin/finite-noisy-record joint laws satisfy

\[
 \sup_{\alpha\ge a}d_{TV}\bigl(
 \mathcal L(\sigma,\widehat{\mathbf T}^{E}+\epsilon N),
 \mathcal L(\sigma,\widehat{\mathbf T}^{G}+\epsilon N)\bigr)
 \le \min\{1,C_a\epsilon^{-3}R^{-1/2}\}.
 \tag{RPR1}
\]

Both sides retain the entire same spin input. The observation being compared is only the specified smoothed finite statistic of its own complete channel. This proves a stronger, quantitative comparison than a finite-dimensional central limit theorem, but no sufficiency assertion for the complete record. It needs neither Binder vanishing nor a Gaussian continuum limit.

With an actually added epsilon_R tending to zero more slowly than R^{-1/6}, the finite-record comparison and the stated bounded or fourth-moment target energy comparisons tend to zero. At fixed positive strength and a nondegenerate limiting test-noise covariance, the actual vanishing-smoothed records have the limiting Gaussian-perturbed trace energy. No unsmoothed discrete erasure energy limit follows. These restrictions are essential and are kept in the adopted text.

## 2. Gaussian convolution and conditional replacement

The density of epsilon times a standard d-dimensional Gaussian has directional third derivative L1 norm bounded by C_d epsilon^{-3} times the direction's length cubed. This follows by rotating to one coordinate and scaling; the remaining constant is a finite third-Hermite absolute moment. Taylor's integral remainder is valid in L1 because translations preserve that norm.

In one replacement, the sum U of other summands is independent of the variable replaced. Expanding the smoothed density through degree two leaves equal expected constant, linear and quadratic terms for two centered variables with the same covariance matrix. The L1 error is therefore bounded by the sum of their third absolute moments times C_d epsilon^{-3}. Average over U and telescope over the finite summands. Dividing by two matches the manuscript's total-variation convention. Singular and zero covariance matrices pose no difficulty, since the smoothing density is nondegenerate.

Condition on the entire original spin configuration. Each erasure error is a centered independent flag variable in a fixed vector direction, multiplied by a fixed sign. Its covariance is exactly b_z b_z^T/(alpha q_z), independent of that sign. The sum is exactly the Gaussian estimator's covariance from PC16. The replacement Gaussian variables can therefore be chosen independently of the whole spin field. Translating both conditional laws by the same true finite plane test does not change their total variation. These facts verify that the comparison is between the two actual estimator kernels, not between an artificial source-weighted experiment and the desired one.

## 3. The mandatory PR8 correction and the uniform rate

The original display omitted the plus sign between its two intended upper-bound terms. Read literally it defined their product, which is not an upper bound for an individual erasure increment. The later PR11 calculation already used their sum. This review required the missing plus sign to be inserted and the original version retained.

For an independent reconstruction, set A_R=R/sqrt(V_R), K=sup||g|| and zeta_*=min_support zeta>0. If the flag fails, its centered factor has absolute value one, so the increment norm is at most A_R K. If the flag succeeds, that factor is (1-pi)/pi=1/(alpha q), giving the upper bound A_R K lambda_plane/(alpha zeta_*). Taking a fixed constant C at least K max(1,zeta_*^{-1}) proves the repaired bound

\[
 L_{R,\alpha}=C A_R+(C/\alpha)A_R\lambda_R^\zeta.
 \tag{RPR2}
\]

The sum of conditional third absolute moments is at most this L times the total variance trace. For the replacement rank-one Gaussian, its third absolute moment is E|N|^3 times its variance trace to the three-halves power. Each such trace is at most L^2, so its summed third moments have the same bound up to that fixed constant. The total trace is at most C/alpha. This proves PR11 with the two terms A_R alpha^{-1} and A_R lambda_plane alpha^{-2} exactly as written.

The original-SQ normalization gives A_R at most C R^{-5/4}, while A_R lambda_plane is at most C sqrt(lambda_R)/R^{3/2}, hence at most C R^{-1/2}. Bounding alpha^{-1} and alpha^{-2} by fixed constants for alpha at least a proves the rate, uniformly over all such finite strengths and all spin configurations. The sum of tests is finite at each scale, so no hidden infinite triangular-array interchange enters the Taylor argument. The countable spin product has the same marginal on both sides; integrating each event's observation section gives the entire spin/record joint-TV bound.

The exact v1-to-v2 comparison verifies that this correction is solely the insertion of the two bytes before PR8's second term. It repairs a displayed mathematical definition, not merely punctuation. The proof in the final adopted object uses the corrected sum throughout. No numerical simulation was needed to diagnose or verify it.

## 4. Energy bounds and the one-third truncation exponent

For a target bounded by B, its conditional mean is an admissible optimizer in the variational formula over decoder functions bounded by B. The integrand 2Ff-f^2 lies in the interval [-3B^2,B^2], whose length is exactly 4B^2. With the stated total-variation convention, this gives the constant 4B^2 in PR16. Taking suprema over targets and strengths is legitimate because the preceding bound holds for the whole common spin input, with no target-dependent exceptional set.

For uniformly bounded fourth moments, truncation at B changes the target in L2 by at most M_4^{1/2}/B. Conditional-projection contraction and uniformly bounded target L2 norms change each energy by at most C/B. The bounded-target comparison costs C B^2 t, where t is the joint-TV upper bound clipped at one. Optimizing B of order t^{-1/3} yields C t^{1/3}, and hence the stated epsilon^{-1}R^{-1/6} estimate. When t is not small, the target second-moment bound supplies the harmless constant upper bound. This proves PR17 without invoking continuity of unbounded conditional means under bare weak convergence.

## 5. Vanishing smoothing and the fixed-strength continuum assertion

The condition R^{1/6}epsilon_R tending to infinity makes epsilon_R^{-3}R^{-1/2} tend to zero. The added noise nevertheless remains present in every actual finite erasure observation. At a fixed scale its raw statistic has finite atomic support, whereas the Gaussian statistic has an absolutely continuous law when its covariance is positive definite. Their unsmoothed total variation is one in that case; the manuscript does not infer otherwise from its central limit theorem.

For a fixed alpha>0, PC's same-subsequence norm limit and the Riemann sum give D_R tending to the positive-definite D_alpha when the selected tests are linearly independent in L2(1/zeta). The Gaussian statistic already contains an independent Gaussian noise with this covariance. Adding epsilon_R^2 I still leaves covariance matrices converging to D_alpha, with smallest eigenvalues eventually bounded below. The Gaussian densities then converge uniformly in their displacement argument. Joint convergence of the target and true trace vector gives pointwise convergence of the target-weighted and unweighted convolved densities. Tight observation laws control tails, exactly as in the checked PC fixed-smoothing proof. Uniform fourth moments remove target truncation.

This proves the Gaussian energy limit directly, and PR17 transfers it to the actual vanishing-smoothed erasure record. The limiting covariance's positive definiteness does not make the finite erasure law continuous. The theorem also keeps alpha fixed before R: although replacement is uniform for alpha at least a, the macroscopic convolution argument is not uniform when alpha grows and its limiting covariance degenerates. The later continuum limit of alpha to infinity can be justified separately by fixed bounded Lipschitz variational trials, not by changing the lattice limit order.

## 6. Source and adoption scope

The direct input is PC v2, which root independently reviewed completely with its declared authored QT ancestry and bounded CS/HG source depth. The entire PR v1 and the exact PR v2 change were read here. The new finite derivative, replacement, rate and target-truncation arguments are proved and checked in full above; no additional external theorem or numerical evidence was used. The exact author snapshots, source ledgers and repair record are preserved in the batch source index.

The result supplies a genuine common finite-test experiment and target-uniform quantitative replacement after specified smoothing. It does not bound the information discarded from a complete channel, prove PC28, make the hard-to-trace excess vanish, or give a nonvanishing original fourth amplitude. The prescribed full non-Gaussian conformal-limit problem remains open.
