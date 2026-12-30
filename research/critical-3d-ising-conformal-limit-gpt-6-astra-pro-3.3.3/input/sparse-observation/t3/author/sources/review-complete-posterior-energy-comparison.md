# Full review of the erasure/Gaussian posterior-energy comparison

Adopted in Ising 3.3.3, batch 43. Root read this complete final review and the full author v3; the old-unit/audit [GLM review](../../../../selected-physical-spins-gaussian/review/preparation/source/work/review-gaussian-likelihood-moment-budget.md) additionally reconstructs all EG steps, including EG10a, without participation in that sharpening. [Exact reviewed sources](../../../../gaussian-channel/frozen-manuscripts.json) retain the version history and role boundary. Original review below is unchanged.

2026-10-08 UTC. Ising 3.3.3. Reviewer: current/mixing investigator. The original author is the native/reflection investigator. This is a complete review of the finite theorem, its actual-lattice calibrations and all limiting passages, with the participation boundary below.

**Accepted final target:** audit-native/erasure-gaussian-bridge/complete-posterior-energy-comparison-v3.md, 20,843 bytes / 319 LF, SHA256 971634dbe952dd2986eeff62ae3bc920eefbca124041c817623243e385f8f11a, Git blob 4c3fd1324ea4520d5c8db7f81c025a2a9916fa5c. The complete 319-line v1 was read in two consecutive ranges, followed by the complete v1/v2 and v2/v3 diffs and both revision metadata files. V1 has 20,677 bytes / 319 LF, SHA256 7ee1f7f236a3a804a35c1cb9048b217ed36b3d74b1b236cbda4d7099b71e2b51, blob 553e4cdc094bff925817b6f071ddae1a8124c37f. V2 has 20,786 bytes / 319 LF, SHA256 1d22b75c55877ad362b685a0b5090034544b37e5b51717bb17c8c076c1b54684, blob bba4b05892bca2be959414906e1fe30b585e3c4d. No author file was edited by this reviewer.

**Verdict:** all EG1–EG16 claims are accepted in v3. There are no remaining mandatory mathematical repairs. Two necessary domain clarifications were made in v2: the opening asymptotic comparison now explicitly requires bounded κ and refers to relative nonzero posterior energies; the plane profile is explicitly nonzero. V3 additionally corrects two strength-budget summaries to sufficient conditions; no failure of the actual comparison is inferred when the displayed upper bound does not vanish. These changes do not change any equation or proof.

**Participation boundary:** I did not participate in the author's original EG1–EG10/EG3 channel comparison. During its first complete review I suggested the improved negative bound now labelled EG10a and gave its short proof. The author and root independently recomputed that step; root reported completion after reading the complete formal manuscript and manifest. This document checks consistency of EG10a but does not present that module as a non-participating independent review of my own suggestion. The prior SO/PS common linear benchmark keeps its source attribution. Earlier own-unit CR/SQ/GH work is credited reuse with the prior review chain, not reclassified as a new independent discovery.

## RE1. Same prior, complete records, exact finite domain

The original prior is a finite zero-field pair-ferromagnetic Ising law with finite couplings. The target is a nonnegative spin-linear combination X; its original mean is zero and V=EX². Every erasure bit is independent of spins, and all absence flags are observed. The matched Gaussian signal at coordinate i is √s_i σ_i+Z_i with s_i=π_i/(1−π_i), not s_i=π_i. Both experiments use the same spin prior, but they are different statistical experiments.

The finite theorem permits all observation geometries, arbitrary overlap with the positive target, and arbitrary predictor complexity. Its initial assumption 0≤π_i≤1/2 is used only in the displayed uniform constants s_i≤2π_i and s_i−π_i≤2π_i². Zero-probability coordinates may be omitted; their Gaussian record would only be independent noise. The empty-set and zero-target cases are correctly treated separately.

P_E and P_G are squared L² norms of conditional expectations, hence complete posterior explained variances. They are also V minus the respective optimal quadratic risks. No claim about a coupling, joint L² convergence of the two posterior random variables, posterior-law convergence, total variation or Le Cam distance follows merely from comparing these two scalar energies. The manuscript preserves this distinction.

## RE2. Normalized arbitrary-field DSS input

I directly reopened the primary PDF https://arxiv.org/pdf/2107.09243v3 and read its finite setup, Theorem 1.1/(1.3), Corollary 1.3 and the binary conditional calculation (3.1)–(3.2). The original theorem permits mixed-sign background fields and infinite fixed-spin fields. This is a fresh check of the needed primary hypotheses and derivation, not a fresh audit of the entire original proof.

For an observation coordinate i not directly pinned, apply Theorem 1.1 with h_i=∞ and h_j=0 elsewhere. Existing pins at other sites are allowed by the theorem's condition min{|g_j|,h_j}<∞. At i the background is finite. FKG gives the lower sign of the half-jump; the theorem bounds it by its original zero-field value G_ki for a target spin σ_k. Sum with the original nonnegative target coefficients to obtain the upper F_i for X. The k=i contribution is exactly one, matching G_ii=1. A pinned target coordinate contributes no conditional jump and causes no problem.

For any binary spin with mean m, put v=1−m². Exact conditional regression gives
\[
\operatorname{Cov}_\nu(X,\sigma_i)
=v\,\frac{E_\nu[X\mid\sigma_i=1]-E_\nu[X\mid\sigma_i=-1]}2.
\]
This verifies EG4 with the variance factor retained. Corollary 1.3 alone, which only bounds the unnormalized covariance, would not justify dividing by an arbitrarily small v; the proof actually uses the stronger half-jump theorem. No positive lower bound on v is assumed.

The background produced by the hybrid experiments is precisely of this admissible form: revealed spins are pins, Gaussian likelihoods are single-site real fields, and absence flags add no field. The reference F and G remain those of the original zero-field law throughout.

## RE3. Binary filtering and the two one-coordinate bounds

Condition on a background O which excludes coordinate i's channel. Since every newly added observation depends only on σ_i, conditional regression of X onto that spin is affine:
\[
E[X\mid O,\sigma_i]=E[X\mid O]+a(\sigma_i-m).
\]
The target-energy increment of any such channel is therefore a² times the spin's increment, without assuming independence between a and m. Erasure with its observed flag gives exactly πa²v.

For Y_t=tσ+B_t the likelihood ratio depends only on Y_t; the full observation path has the same posterior as the endpoint. Bayes gives m_t=tanh(atanh(m)+Y_t). The innovation Y_t−∫_0^t m_u du is a continuous observation-filtration martingale with quadratic variation t, hence Brownian. Applying Itô gives dm_t=(1−m_t²)dW_t. All coefficients are bounded; the endpoint cases m=±1 give zero increments directly.

Itô isometry gives M(s,m)=E(m_s−m)²=∫_0^s E(1−m_t²)²dt. For f(z)=(1−z²)², f''=−4+12z², so |Lf|≤4 on [−1,1]. Thus |M−sv²|≤2s². At s=π/(1−π), π≤1/2, the elementary comparison contributes at most πm²+2π², and 2s²≤8π². This recovers every constant in EG7.

The scalar Gaussian linear trial has target covariance √s v and observation variance 1+sv; it gives M≥sv²/(1+sv). Substituting the matched s yields the exact cancellation
\[
\pi v-\frac{sv^2}{1+sv}
=\frac{\pi v m^2}{1+sv}\le\pi m^2.
\]
This verifies the stronger erasure-minus-Gaussian side EG8 for all π<1. It explains why that direction has no diagonal π² term.

For the EG10a strengthening which I suggested, M'=E v_t²≤E v_t=v−M, because E m_t²=m²+M. Hence M≤v(1−e^(−s))≤sv. Therefore
\[
a^2(M-\pi v)\le F_i^2(s-\pi)v
\le F_i^2\pi s\le2F_i^2\pi^2.
\]
The inequality is valid even when the left side is negative. It needs no background-smallness assumption. The manuscript retains EG3 as its original correct weaker bound and explicitly credits the later suggestion.

## RE4. Hybrid background means and full-posterior telescope

At each coordinate j≠i, a hybrid background has exactly one channel, either erasure or Gaussian. Its conditional spin density has no extra pair interaction: the Gaussian factor is exp(√s_jY_jσ_j−s_jσ_j²/2), and σ_j²=1 makes the quadratic term constant. This is why original arbitrary-field DSS applies. An arbitrary compression of these records would not have this property automatically.

Reveal the other channels in a fixed deterministic order while predicting σ_i. Conditional on each past record, the normalized half-jump is at most G_ij. An erasure increment is at most π_jG_ij²; a Gaussian increment is at most s_jG_ij² because M≤s. The martingale variance decomposition adds these increments from original mean zero. Consequently E|E[σ_i|O]|²≤Σ_E π_jG_ij²+Σ_G s_jG_ij²≤2β_i. No independence between posterior means at different sites is asserted. Excluding i from this background is essential and is done explicitly.

For each adjacent pair in the coordinate-replacement telescope, all other channels and their unconditional law are identical. Condition on this common record O, apply the pointwise bound a²≤F_i² before averaging, and use the preceding mean-square estimate. This proves
\[
P_E-P_G\le2\sum_i\pi_i F_i^2\beta_i.
\]
Using EG7 gives the author's original absolute error; using the independently checked stronger negative estimate gives
\[
-\sum_i\pi_i s_iF_i^2\le P_E-P_G
\le2\sum_i\pi_iF_i^2\beta_i.
\]
The complete posterior optimizer is already built into conditional expectation. There is no restriction to polynomial predictors, no exceptional mask, no clipping, and no independence assumption about the optimizer or conditional regression coefficients.

The joint covariance block of X and the original spin vector gives FFᵀ≼VG_I. After congruence by √Π, the left matrix is rank one with operator norm S_F. Thus S_F≤κV. Taking traces instead would give a generally much worse and unsuitable dimension factor; the manuscript correctly uses the operator norm.

Both experiments contain a common deterministic linear benchmark. In normalized coordinates Z_E,i=ξ_iσ_i/√π_i and Z_G,i=√π_iY_i/√s_i, the covariance is exactly I−Π+K and the target covariance is √ΠF. Its matrix is positive definite since π_i≤1/2. Because I−Π+K≼(1+κ)I, the common optimal linear score q is at least S_F/(1+κ), and neither full posterior score is smaller than q. Therefore EG11a follows. If S_F=0, all active F_i vanish; sequential half-jump bounds imply both scores are zero, so no 0/0 ratio is used.

## RE5. Optional output curvature

For finite I, differentiating the Gaussian-mixture output density gives
\[
\nabla^2\log p=-I+\sqrt S\,\operatorname{Cov}_{\sqrt S y}(\sigma_I)\sqrt S.
\]
The conditional covariance is positive semidefinite, giving the lower −I bound. Arbitrary-field FKG gives nonnegative entries and DSS bounds them by G_I. For a signed vector, first take its coordinatewise absolute value in this entrywise envelope; then use the operator norm of √S G_I√S. This proves the upper bound in EG12. It is not an entrywise-to-Loewner assertion.

Consequently κ_s<1 yields strong log-concavity of each finite full Gaussian output. The manuscript correctly does not turn this into a raw-degree Jackson theorem or smooth-record sufficiency. In particular, projecting the Gaussian record to a lower-dimensional subspace can introduce nonlocal quadratic spin interactions in its likelihood, so the sitewise field proof cannot simply be reused after compression.

## RE6. Actual spatial budgets and normalization

For the bulk Gaussian profile, the previously established convolution maximum F_profile(i)≤λ_R gives a weighted Schur bound ||√w G∞√w||≤λ_R. With s_i=αw_i/λ_R this is κ_s≤α. Since π_i≤s_i, diagonal contraction gives κ≤κ_s. Finite free covariance comparison is used through its nonnegative entry envelope and quadratic forms at absolute vectors, not a false Loewner comparison.

The three-dimensional infrared bound gives the uniform square sum Σ_j w_jG_ij²≤CR: inside a radius-R ball sum the bound C(1+r)^−2 in three dimensions, and outside use R^−2Σw≤CR. This works for arbitrary centers. It yields π*≤α/λ_R and β2≤CαR/λ_R. Combining with κ≤α gives exactly the two-sided EG13, including its improved negative O(α²V/λ_R) side. The positive target need not be the profile that calibrates the mask.

The original SQ lower bound λ_R≥cR^(3/2) supplies the displayed O(α²VR^−1/2) error on that exact sequence. The relative energy error is O((1+α)αR/λ_R), hence tends to zero uniformly over bounded positive strength schedules there. Dividing instead by α³V costs 1/α: the sufficient condition is αλ_R/R→∞. There is no claim of cubic-scale equivalence for arbitrarily fast vanishing strengths. The finite explicit λ error does not require the SQ selection.

For a nonzero nonnegative smooth compact plane profile, λ_R is the infinite-state weighted covariance operator norm on its finite support. Therefore the matched s calibration again gives κ_s≤α and κ≤α. The plane infrared square sum is O_ρ(log(2+R)), giving EG14. Nonzero ρ ensures λ_R>0 on a sufficiently large real-scale tail; π≤1/2 is ensured by max s≤1 on that same calibrated tail.

I freshly reread AL's exact first 190 lines, including AL1–AL5 and the complete translation/Cauchy window argument, and separately reread CR17–CR21. A positive profile patch gives a lattice square of side comparable to R. Its plane variance is bounded by λ_R times its size; covariance with every translated square is no larger. Positivity and finite covering then give χ_floor(R)≤C_ρRλ_R. The inherited all-scale χ_R/R^(4/3)→∞ proves λ_R/R^(1/3)→∞, and hence λ_R/log R→∞ on all real scales. This input is inherited from the original susceptibility result and the published plane argument, not produced by EG. No Riesz or pure-power premise is inserted.

The opening v1 sentence omitted κ from its asymptotic summary. The proven finite relative bound contains (1+κ)max(β2,π*); π* and β2 alone tending to zero would not justify that summary if κ were unbounded. V2 explicitly adds bounded κ under the stated calibrations, where κ≤α0 already holds. The second v2 correction adds the necessary nonzero profile assumption. Its complete diff contains only these two changes. The complete v2/v3 diff changes only the two bulk/plane strength summaries: αλ_R/R→∞ and αλ_R/log R→∞ are sufficient for the respective displayed cubic-scale error bounds to vanish, not proven necessary conditions for the actual posterior-energy difference. V3's formulation matches the mathematics and this review's calculation above.

## RE7. Free-volume and complete-observation limits

At fixed finite magnetic and observation supports and fixed channel parameters, finite spin atom probabilities converge under free outer-box exhaustion. Their limiting full support makes the erasure posterior score a continuous finite sum. For Gaussian observations, p_H and n_H are finite mixtures with fixed Gaussian means/covariances. Pointwise convergence holds and n_H²/p_H≤||X||∞² p_H≤||X||∞² times a fixed finite sum of Gaussian densities. This is an integrable dominating function, proving EG15 without a limiting-optimizer assertion.

At fixed width the positive source cutoff has a deterministic ℓ¹ coefficient-tail bound. Conditional expectation is a contraction, so both energies and the positive source budgets pass to the summable source. For countable observation sets, use one independent erasure-bit family and one independent Gaussian-noise family. Increasing finite sigma-fields give L² martingale convergence of posterior means in both experiments. In the bulk erasure case Σπ<∞ also makes the realized set finite almost surely; no assertion that the Gaussian noise is an ℓ² vector is required.

The finite-window upper budgets are uniformly bounded by the same κ, π* and β2 and their nonnegative sums converge. This passes the inequalities to the complete countable experiment without applying DSS directly to a hypothetical infinite external-field posterior. Only afterward may R and the chosen strength schedule vary. Finite-support outer exhaustion, summable-source removal, observation-window limit and scale limit are not interchanged. The compact plane window is finite at each R, so its observation step is simpler.

## RE8. Source identities, scope and final assessment

All five cached source files were independently hashed against the author's full manifest; every SHA256, byte count and Git blob matched. Fresh reads for this review include the complete formal EG v1, complete v1/v2 and v2/v3 diffs, complete source manifest, AL lines 1–190, GHSC lines 1–105, CR17–21 and the directly reopened DSS primary scope above. Earlier complete SO/CR/SQ and independent review chains retain their recorded boundaries; this is not a new full audit of every primary susceptibility proof.

| Input | Exact Git blob | Use in this review |
|---|---|---|
| CR at 039ece100963c83ee62a17f93c3b258c1e325609 | a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433 | Original normalized influence/rank-one provenance; fresh plane window calculation |
| SO at 7836e7516166b4fda2a4a293a7bea261830cfa1e | ce911f807040958e116d17113ce1d529c4325006 | Credited common linear covariance, explicitly recomputed here |
| SQ at 995e3259167d8cbda3e8b6b28ae0d73178d0737a | 77a199ed444beac95363118679e9e1748b455c94 | Same original SQ sequence and λ lower bound |
| GHSC at the same pin | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Positive-definite Gaussian convolution maximum and source calibration |
| AL at 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a | 102fe470303792220415117903743aed5a73e852 | All-real-scale plane norm growth with original susceptibility identity |

The accepted theorem is an actual complete-posterior **energy** comparison. It uses the original prior and every microscopic coordinate, without a good-mask or fixed-degree restriction. Its contribution is the hybrid one-channel proof and explicit scale/strength error; it does not supply a high-frequency information remainder, a full polynomial-degree tail, positive Binder amplitude, F or special conformal invariance. The nonauthor verdict covers the author's original proof and applications; EG10a's review contribution is explicitly disclosed and separately coordinated.

No required repair remains after v3. No numerical calibration is a premise. Final saved-file readback and immutable identities are recorded in the adjacent frozen metadata; author v1, v2 and v3 were not modified by this reviewer.
