# Independent review: conditional laws under covariance-row pruning

2026-10-07. Ising 3.3.3. Non-author review by the old-unit/source-audit investigator. This is a scratch review; no author manuscript, repository file, peer file, or index was changed. The complete 202-line author manuscript was read, not only its statement. All BL1–BL16 and the outer-limit section were independently recomputed.

**Verdict:** no mandatory mathematical repair found. Accept BL1–BL16 with exactly the zero-field reference law, absolute-coefficient envelopes, small fixed covariance-adapted intensity, target-specific weak metrics, and limit orders stated in the author text. The result does not supply a field limit, total-variation experiment equivalence, or a fixed-degree posterior approximation.

## 1. Frozen objects and actual reading scope

Author: `/workspace/scratch/321656ef29d0/bounded-lipschitz-posterior-pruning-candidate.md`.

- 13,834 bytes, 202 lines.
- SHA256 `d84e08ced2caa051507624aa2f8be01cc010ad6b93040acb8bddf6323809f572`.
- Git blob `1c3060240a725e4fdf49db3cdeffb7903c17591b`.
- Read in full, including the finite-source and absolutely summable-source outer passages.

The complete published CR1–CR30, including source provenance and the repaired pin scope, was read from the local working copy and independently matched to GitHub's fixed object at commit `039ece100963c83ee62a17f93c3b258c1e325609`:

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/covariance-row-pruning.md`, Git blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`, 22,312 bytes. The exact retrieved copy is `covariance-row-pruning-at-039ece10.md` in this review directory. One terminal LF introduced while transporting that copy was removed from this new scratch file; the final bytes match the published blob and local working copy exactly.

Published TR1–TR9 were reread to check the original normalized pin input and the martingale and true-marginal interpretations. The original DSS theorem and its proof were already directly audited in the preceding source work. This review imports that accepted original theorem through TR/CR; it does not newly reread every line of DSS or revalidate the withdrawn alternative Appendix C argument. Nor does this review re-prove every historical infrared/susceptibility source. It recomputes CR's complete use of those explicit inherited inputs. CR's complete non-author review exists at the same publication commit; its acceptance label was not used in place of the CR argument.

## 2. Ordered coupling and the normalized Lipschitz half jump

Fix any common prior pin pattern, possibly mixing signs, and a still-unpinned site i. The two conditional systems with opposite pins at i have the same nonnegative couplings. A common-site, common-uniform heat-bath update preserves coordinatewise order. Starting with any ordered pair, the joint finite chain remains in the ordered subset. An invariant subsequential average has each marginal equal to the required unique finite Gibbs law; finite couplings ensure irreducibility of the unpinned marginal chains. Thus the ordered coupling exists without an infinite-volume choice.

For each signed linear source, pointwise in that coupling,

\[
|X_k(\sigma^+)-X_k(\sigma^-)|
\le \sum_x |w_{k,x}|(\sigma_x^+-\sigma_x^-).
\tag{RBL1}
\]

The original DSS normalized pin inequality bounds the expectation of each nonnegative spin difference by twice the **original zero-field** covariance G(x,i). This remains true after the common arbitrary-sign pins. If x is previously pinned its difference is zero; if x=i its difference is two and G(i,i)=1. No source/observation disjointness is needed.

Apply the coordinatewise Lipschitz bound before expectation and sum the deterministic nonnegative weights l_k. This gives precisely BL3–BL4 with

\[
Z=\sum_x\left(\sum_k l_k|w_{k,x}|\right)\sigma_x,
\qquad F_i^Z=E_0[Z\sigma_i].
\tag{RBL2}
\]

Neither X_k nor Φ needs to be increasing, odd, or centered. Φ is finite on every finite-model source value because a real globally Lipschitz function is finite everywhere. The author's actual hypothesis is a zero-field reference μ. The same coupling works with additional fields, but replacing the reference F_i^Z by the covariance of an arbitrary nonzero-field measure would require a different assertion and is not done in BL.

The point of using normalized half jumps is essential: if m is the conditional mean of σ_i and d its target half jump, the new revelation increment is exactly d(σ_i−m). Its conditional square is (1−m²)d²≤d². There is no division by a vanishing conditional spin variance.

## 3. Finite masks and the covariance budget

For fixed T⊂B, reveal B\T in a deterministic order after all T spins. Orthogonality of binary martingale increments gives the sum of their expected squares. RBL2 is uniform over every pattern appearing in this filtration. Therefore the first bound in BL5 follows for every fixed mask without assuming the retained indicators independent.

The original mask B is independent of the full spin configuration, and T is a function of B alone. For each particular B, the law of hidden spins conditioned on σ_T is the ordinary spin conditional law for that deterministic set T. Mixing over B with the same T does not alter this law. This proves

\[
E[\Psi\mid B,\sigma_T]=E[\Psi\mid T,\sigma_T],
\tag{RBL3}
\]

including the full geometric information in B. Hence the finite comparison really concerns the two specified experiments.

For each possible site i, its row test Y_i omits its own Bernoulli indicator and is independent of that indicator. Chebyshev gives

\[
P(i\in B\setminus T)
\le \pi_i v_i/(q-m_i)^2\le \pi_i v/\delta^2.
\tag{RBL4}
\]

The final budget in BL5 is a genuine covariance argument. For every real vector a,

\[
(a^TF^Z)^2=\operatorname{Cov}(Z,a\cdot\sigma_I)^2
\le\operatorname{Var}(Z)\,a^TG_Ia.
\]

Thus F^Z(F^Z)^T≼Var(Z)G_I. After multiplication by Π^{1/2}, the left matrix has operator norm Σ_iπ_i(F_i^Z)². Taking operator norms gives BL5 without a dimension factor. This is not the generally invalid inference from an entrywise covariance majorant to Loewner order.

Starting revelation from no spins gives the centered posterior variance in BL6. For each retained site, the heat-bath conditional variance of the posterior is bounded by (F_i^Z)² using the same half jump with the remaining T spins fixed. Summing and averaging gives the second BL6 quantity. No heat-bath spectral gap, effective pair Hamiltonian, or degree decomposition is used.

## 4. All real critical scales and constants

CR's window argument was checked in full. Positivity of a compact profile on a square of side comparable to N, the weighted covariance Rayleigh quotient, and translation Cauchy–Schwarz control every O(N) tangential row sum by Cρλ_N. Summing normal slices yields χ_floorN≤CρNλ_N. The inherited actual χ_R/R^{4/3}→∞ and the infrared upper bound therefore give λ_N/N^{1/3}→∞, λ_N≤CρN, and ε_N→0 for every real N→∞.

For π_i≤αρ_i/λ_N, the row mean is Oρ(α), and the planar infrared square sum is O(log N); hence v≤Cραε_N. The finite-box weighted covariance operator norm is at most α: first bound its quadratic form at |u| using the entrywise infinite covariance, then apply the defining infinite-window norm. This is again a norm comparison rather than a Loewner comparison.

With q=1/2 and m≤1/4 the row margin is at least 1/4. Multiplying the two budgets gives exactly Cρα²ε_N Var_H(Z), with no hidden dependence on source count or Lipschitz constants outside Z. The non-loss posterior and Dirichlet estimates have α Var_H(Z). Fixed α≤α_0 and large N are the intended regime; the theorem does not take α to infinity.

Because Z and every X_k^{abs} are centered under the zero-field reference, the ordinary L² triangle inequality gives BL8. Positivity of the covariance entries also gives Var(X_k)≤Var(X_k^{abs})≤s_k². For a positive source divided by its infinite-state standard deviation, finite-free/infinite ferromagnetic monotonicity supplies s_k=1. No fixed-power normalization is inferred.

## 5. Countable coordinates and the random supremum

Each a_k is strictly positive, the total sum is at most one, and Σa_ks_k is finite. Thus d is a metric, induces coordinatewise convergence on K, and K is compact: truncate its summable metric tail and grid the finitely many remaining coordinates. A d-Cauchy sequence converges coordinatewise, and the same tail estimate proves d convergence to its coordinatewise limit in K.

For f(0)=0 with Lip_d(f)≤1, |f|≤Σa_k≤1. Setting coordinates beyond m to zero makes a uniform error at most Σ_{k>m}a_k. Because tanh is one-Lipschitz on the real line, the truncated observable has coordinate Lipschitz weights a_1,…,a_m. Its positive source envelope has variance square root at most Σ_{k≤m}a_ks_k≤S. Conditional expectation is an L² contraction, so the truncation error in the difference of posterior means is at most twice that uniform tail. Taking m→∞ proves BL11 with exactly its stated bound.

Uniformity in f alone would not justify the record-dependent supremum. The author separately and correctly uses compactness of the Lipschitz class in the uniform norm. An explicit net proof is: choose a d-grid of mesh θ, quantize the values of f at the grid to intervals of length θ, and take one representative in the class for each occupied quantization pattern. Two representatives with the same pattern differ everywhere by at most 3θ. Taking θ≤η/3 gives a finite η-net contained in the class. Its cardinality depends only on η and the fixed metric, never on N,H or a realized record.

For every pair of probability laws,

\[
D(P,Q)\le2\eta+\max_{j\le M_\eta}|P f_j-Q f_j|.
\tag{RBL5}
\]

Squaring and using max_j b_j²≤Σ_j b_j² gives 8η²+2Σ_j b_j², exactly the constants in BL13. Finite or countable nets make the supremum measurable. Lipschitz functions are uniformly dense in continuous functions on a compact metric space; constants can be subtracted and Lipschitz constants rescaled. Therefore D separates measures and metrizes weak convergence. Conversely weak convergence is uniform on a finite net followed by η→0.

For every fixed η, the right side of BL13 is uniform in H and vanishes apart from 8η² as N→∞. Then η→0 gives BL14. No exchange of a growing net with N is used. If S=0 the same argument applies, with zero posterior difference for every test in the class.

The state space is the explicitly declared compact tanh-coordinate encoding. It is not automatically the topology of tempered distributions, and including the boundary points ±1 in K is legitimate. This does not claim that subsequential laws avoid those points or that the original observables have any fixed limit.

## 6. Bayes risks, finite vectors, and polynomial targets

For each bounded loss l(a,·) with Lip_d≤1, subtracting the constant l(a,0) puts its variation in the test class. Consequently its posterior integral differs by at most D, uniformly over a. Taking infima changes the bound by no more than D. For finite or countable action spaces these infima are measurable; measurable ε-optimal choices recover the ordinary infimal Bayes risks. Since (T,σ_T) is a function of (B,σ_B), the original experiment can always emulate a retained-record decision. This proves the nonnegative risk ordering and the upper bound BL15. The class may be chosen arbitrarily subject to this fixed Lipschitz restriction; the result does not control arbitrary microscopic measurable losses.

For the finite-vector version, clip each coordinate to [−R,R]. This map is one-Lipschitz for the ℓ¹ metric. The bounded, one-Lipschitz class on that compact cube has a finite uniform η-net with representatives in the same class, extended globally by composition with clipping. Each representative therefore meets BL2 with all l_k=1. Cauchy–Schwarz and the net bound give the square-root term in BL16 with no missing factor of two.

For any test bounded by one, clipping changes its posterior expectation by at most twice the posterior tail probability of max|X_k|>R. Averaging both record tails gives at most four times the unconditional tail. Zero mean, Var(X_k)≤s_k², and the union/Chebyshev bound give 4Σs_k²/R², exactly the final term in BL16. The stated order N→∞, then η→0, then R→∞ is valid; the alternative order R fixed, η fixed at each N also gives the same conclusion. Since d_BL≤2, convergence of its expectation implies convergence of its second moment.

For a fixed polynomial, the Ising even-moment upper bounds applied to positive coefficient envelopes give uniform moments of every fixed order for every X_k. Mixed moments follow from Hölder. More explicitly, the globally bounded Lipschitz function P(clip_R x) agrees with P(x) on the cube, while its square error is bounded by a polynomial of fixed degree on the tail. A moment of sufficiently larger fixed order makes its L² error vanish uniformly as R→∞, including the growing value of P on the boundary of the cube. Conditional expectation contractions transfer the error to both posterior means. Apply BL7 to the fixed clipped polynomial first, let N→∞, and then remove R. This is the posterior mean of a fixed polynomial target; it is not a best polynomial predictor theorem.

## 7. Fixed-N outer limit and scope

At fixed N, every target coefficient array is assumed absolutely summable and restrictions use the same normalization. The omitted source tail is deterministically bounded by its coefficient ℓ¹ tail, so finite source truncations approximate each coordinate uniformly over all spin configurations. Free-box convergence of finite spin laws then gives every bounded continuous cylinder expectation, including insertion of a fixed observed spin atom. Compactness and the summable coordinate metric extend this to all continuous functions on K.

The observation set I_N is finite. Finite energy keeps each limiting observed spin atom positive. Dividing the convergent inserted expectations by these positive atom probabilities yields weak convergence of each conditional target law. There are finitely many masks and atoms at this fixed N. Compactness and the finite Lipschitz nets turn each weak convergence into D convergence, so expectations of D² pass to the outer limit. No quantitative rate in H or simultaneous N/H limit is needed. Finite-vector and polynomial targets use their stated source tails and uniform moments in the same passage.

BL14 is first a uniform-in-H bound, and hence remains true after this proper fixed-N exhaustion. The paper does not identify posteriors living in different Gibbs spaces as directly L²-convergent random variables. It compares the two experiments on the same finite or fixed-N limiting probability space.

The accepted new contribution is preservation of the complete target posterior in a declared weak probability metric, together with the Lipschitz-target budget and restricted decision implication. It remains target-specific. It neither turns the retained microscopic record into finitely many macroscopic tests nor proves full nonlinear scaling, fixed-power uniqueness, a nonzero fourth amplitude, an unconditioned Markov limit, or special conformal covariance. No mandatory edit is requested.


## Publication adoption

The complete frozen source has 129 lines, SHA256 67b852e54ccc5f9c5a7b3580f065f4c54bac411d7ca40acf146d8d6b8c4098ae, Git blob 49480300f3e7525da17f89898b2ab9809046d008. Root read the entire source before adoption. The full preceding review is preserved without edits; only this adoption note is appended. Any scratch status in its historical text records the time of review.
