# Independent review of the rare three-site self-source calibration

Research batch 23. Unit Ising 3.3.2. Non-author proof review by the peer-unit investigator. The complete manuscript [rare-three-site-selfsource-calibration](rare-three-site-selfsource-calibration.md), RT1–RT33 and all prose, was read and its displayed derivations independently reconstructed. No mathematical repair was required.

The reviewed final object has 16,990 bytes, SHA-256 54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61, Git blob dd00307533bbee8818ddef0743aa6a9aa72fa120. Relative to the initial 16,958-byte object with SHA-256 28e2eae960d2a334865ca4844399a3d458ffa8f9ee1b4a36ba6ca2c0ed867a78, the only change is the precise peer-source reading range: §4 is identified as read through SC24. The mathematical RT1–RT33 body is unchanged. This review binds the final object.

## 1. Inputs and what was independently checked

The reviewer previously fully reconstructed the unchanged Gaussian-source and full-mask estimates BG1–BG31 in bulk-gaussian-reveal-calibration, SHA-256 4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef, and the relevant original susceptibility and peer SO/WT dependencies as documented in batch21-heat-intake. The checkerboard finite-energy lower bound for every finite covariance submatrix, the full Gaussian potential F_w≤λ, the comparison V≈λW, and the original all-real Binder lower rate are the inputs used here.

For this review, RT1–RT33 were reconstructed directly, including the exact original source, inverse inclusion weights, full mask-conditioned linear projection, forced-triple fourth-cumulant identity, repeated-index correction, weighted bubble variance loss, count factorial tail, and fixed-scale infinite-support passage. The original historical sources listed in RT§8 were not freshly reread in full. Their bounded reading ranges are an attribution record, not a claim that this review independently re-audits every historical result. No continuum theorem depending on (P), (R), or a selected limiting law is used.

## 2. The original complete linear baseline and the sign of the cubic signal

For each mask the Gram inverse is controlled by G_B≥ηI. The complete mask-linear projection L_B is the genuine projection in the original spin Hilbert space; it includes all mask sites and its coefficients may depend on the complete mask. The absence flags carry no spin-dependent information because selection is independent of the spin configuration. Zero-field symmetry eliminates an extra mask-only affine term.

The ordered distinct cubic uses six copies of each unordered triple. Residualizing it against the entire mask-linear span gives, exactly,
\[
2E[XP]-EP^2-\mathcal Q_1=b^2/S.
\]
This identifies the gain of a particular cubic direction with one deterministic optimized coefficient, not the full cubic optimum. The later lower bound for the full cubic class follows only by inclusion of trial spaces.

For a fixed distinct triple I, the bound
\[
|E[(X-P_DX)\sigma_I]|\le1
\]
is valid for every D containing I: the target residual variance is at most EX²=1 and σ_I²=1. The three inverse inclusion factors cancel exactly under forced selection. With m the actual Poisson-binomial mean, the probability of at least one extra observation is at most m. Hence RT13's error is at most 2m(Σa)³, which has the correct scale α γ^{-5/2}. It never assumes a sign for the inverse covariance coefficients.

The residual is orthogonal to each member of I, so all three disconnected fourth-moment pairings vanish. This yields the RT14 sign
\[
c_I(I)=-K_4(X,i,j,k)+\sum_{l\in I}(G_I^{-1}F_I)_lK_4(l,i,j,k).
\]
The repeated identity K_4(i,i,j,k)=2G(i,j)G(i,k) is exact even without geometric separation. The three-site inverse bound gives coefficients O(√γ). Summing their absolute repeated-label contribution gives
\[
C\sqrt\gamma\sum_i a_iF_i^2\le C\gamma .
\]
The observation-slot coincidences missing from the original self-source B have total at most 6Σ_i a_i²F_i²≤CN^{-3}. Thus the RT18 bound
\[
|b+B|\le C(\gamma+\alpha\gamma^{-5/2})
\]
has the correct sign, normalization, and full original source.

## 3. The exact size-three variance and the larger-mask tail

For exactly three selected sites I, the covariance of their product with the three individual spins is z_I=(G_{jk},G_{ik},G_{ij}). Its residual variance is exactly
\[
v_I=1-z_I^{\mathsf T}G_I^{-1}z_I.
\]
It lies in [0,1], with 1−v_I≤η^{-1}Σ_{pairs}G_{ij}². The conditional covariance here is the original Ising covariance of these finite observables; no Gaussian three-site law is used.

The factor in RT21 was independently recalculated. Squaring the six ordered cubic copies gives 36. The probability of the single mask I contains one factor Π_{x∈I}π_x and one absent-site product. Consequently the three selected inverse weights after squaring are a_x²/π_x, and
\[
\alpha^3\prod_{x\in I}\frac{a_x^2}{\pi_x}
=(\lambda/V)^3\prod_{x\in I}w_x(1+t_x).
\]
There is exactly one absent-site product, as written.

When α/γ≤1, that product differs from one by at most m≤α/γ, and Π_I(1+t_x)=1+O(α/γ) uniformly over all triples. The elementary symmetric triple sum is
\[
\sum_{i<j<k}w_iw_jw_k=(W^3-3WW_2+2W_3)/6.
\]
The weighted v_I correction is at most CNW² by the original weighted bubble, so its relative size is O(N/W)=O(N^{-2}). It follows that
\[
\alpha^3S_3=6r^{-3}[1+O(N^{-2}+\alpha/\gamma)].
\]
The normalized factor is r^{-3}, not r^{-3/2}, and the coefficient is six, not thirty-six, after the unordered triple sum.

The larger-mask estimate also has the stated power. For j≥4,
\[
j^6\le C[(j)_4+(j)_5+(j)_6],
\]
so independent Bernoulli factorial moments give E[J⁶;J≥4]≤Cm⁴ when m≤1. Using |U_B|≤Cγ^{3/2}α^{-3}J³ and projection contraction within each mask yields
\[
\alpha^3S_{\ge4}\le C\gamma^3\alpha^{-3}m^4
 \le C\alpha/\gamma .
\]
This is an absolute normalized variance error. Since r is bounded above and below, it can be absorbed into the relative factor in RT28. The argument uses m≤α/γ; no equality between these quantities is asserted.

## 4. Real-scale relative rate and count budget

For α_N=N^{-6}, the actual susceptibility bounds imply
\[
\alpha_N/\gamma\le CN^{-13/3},
\qquad
\alpha_N\gamma^{-5/2}\le CN^{-11/6}.
\]
The retained strict Binder lower rate gives B_N^{-1}≤N^{3/4}log(2+N) on a full real tail. Therefore the two RT18 contributions divided by B_N have exponents
\[
N^{-1/4}\log(2+N),\qquad
N^{-13/12}\log(2+N),
\]
respectively. This verifies RT30, including the second exponent.

Since
\[
\mathcal R_N
=6r_N^{-3}\alpha_N^{-3}\frac{b_N^2}{S_N},
\qquad
\alpha_N^3S_N=6r_N^{-3}(1+\theta_N),
\]
one obtains the exact algebra
\[
\frac{\mathcal R_N}{B_N^2}
 =\frac{(b_N/B_N)^2}{1+\theta_N}.
\]
The relative error in RT31 follows once |θ_N|≤1/2, and its logarithmic integral is finite. This relative estimate is stronger than an absolute calibration error, but it still permits both B_N² and the calibrated score to vanish.

The count budget in RT33 was checked in both directions. Once max t_x≤1, m is comparable to α/γ. The bounds γ≤CN^{-1} and γ≥cN^{-5/3} give
\[
cN^{-5}\le m_N\le CN^{-13/3}.
\]
Thus the physical record is indeed rare, and the leading contribution comes from size-three masks. The unscaled cubic variance grows like N^{18}; the text correctly disclaims a uniform-in-scale moment bound or a Gaussian-record limit.

## 5. Infinite support, observability, and limiting order

At each fixed N,α, the mask count has exponential moments. The per-selected-site coefficient a_i/π_i is uniformly bounded over sites at that fixed scale. Therefore all required polynomial count bounds are integrable. For a receding deterministic tail, the corresponding Poisson-binomial count has mean tending to zero; its fixed moments tend to zero by the same factorial estimates. These bounds justify the cubic tail and score passages, rather than finite-a.s. support alone.

For a coupled sequence of finite observation windows, the realized mask eventually agrees with the full mask almost surely. Finite matrix projections therefore eventually agree when computed in the infinite spin law. In the stated finite-box realization, one first fixes the observation window and lets free boxes grow; the uniform η inverse bound passes finite covariances and finite spin moments. The original source is truncated only for approximation and its deterministic ℓ¹ tail is then removed while retaining V. The mask window is enlarged afterwards, using the count domination. This is the correct order for a full Gaussian source and a full finite-a.s. mask. It does not identify an infinite nonlinear posterior limit.

The scale measurability assertion is also justified by deterministic finite approximations on compact N intervals: Gaussian source tails and mask moment bounds are uniform there. The original covariance does not vary with N. The integral in RT32 therefore does not conceal a nonmeasurable choice of subsequential laws.

## 6. Review conclusion and remaining scope

RT1–RT33 establish the stated relative calibration for the particular original full-mask cubic predictor and its exact complete mask-linear baseline. All required original-source factors and mask laws remain unchanged. No missing mathematical correction was found.

The theorem does not prove a positive limiting fourth deficit, a full non-Gaussian field limit, a positive macroscopic heat response, the GS12 sign condition, a pure-power normalization, or conformal covariance. Its relevance is the removal of the separate Gaussian-versus-reveal linear mismatch in one actual observation experiment. A vanishing B_N remains compatible with every estimate in the manuscript.
