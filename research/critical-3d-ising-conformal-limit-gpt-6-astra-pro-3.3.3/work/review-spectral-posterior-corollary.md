# Independent review: spectral calibration of the existing posterior budget

2026-10-07. Ising 3.3.3. Root review of the complete non-root author manuscript. No mathematical repair is required. The result is a combination of credited SL, CR and SO interfaces, not a newly discovered finite posterior mechanism. The publication labels will be PS1–PS15, because SP1–SP18 already label the local-innovation Schur-gap note in this unit.

## 1. Frozen author object and reading scope

The complete 136-line manuscript `audit-old/posterior-pruning-review/spectral-posterior-corollary.md` was read, including the arbitrary-strength, outer-limit, signed-source and attribution sections. Its exact identity is 9,870 bytes, SHA256 `1c3627a9650bbb9a89fbaf99d8ab5f251ca5aa3b8daea67c87d8bd98428437d6`, Git blob `1a70a57685021d1e2a15754b8ae889d35d80df46`. Its frozen equation labels are SP1–SP15; references below use the publication labels PS.

Root reread the original finite SL argument and its first 113 lines at the current own object, including SL1–SL8 and the source/positivity boundary. At fixed [039ece10](https://github.com/TheorySwampland/ising-model/commit/039ece100963c83ee62a17f93c3b258c1e325609), the full SL object is `7fc53abfeee95250f5fd8c4670724ccffe7121cc`. SL1–SL6 already contain the nonlinear posterior budget, explicit unscaled and scaled linear trials, and complete maskwise linear comparison. The author separately reread all 263 SL lines and verified the exact fixed GitHub object. SL credits the finite erasure result of Unit 2 and the original Ding–Song–Sun pin inequality.

CR13/CR24 are from root's previously written and independently reviewed complete CR proof, fixed blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`. The SO deterministic normal-equation interface was previously covered by this unit's complete source audit; below it is independently derived by direct second-moment expansion. This review does not claim a fresh complete reading of every underlying historical paper or of every peer file. No proof is accepted merely from a review label.

## 2. Actual finite posterior and exact linear identities

For finite zero-field pair Ising with finite ferromagnetic couplings, every spin configuration has positive probability. Consequently any nonempty observed covariance principal matrix is positive definite. Zero-field spin-flip symmetry centers every linear target, and positive coefficients give F_i at least zero.

For each fixed mask, reveal sites in order. With all previous pins fixed, let d_i be the normalized half difference of the target conditional mean. Original DSS gives 0 at most d_i at most F_i. The increment is d_i times the centered new binary spin, so its conditional second moment is at most F_i squared. Orthogonality and independent-mask averaging give P at most S. This is the already published SL budget; no conditional covariance is substituted for the original zero-field F_i.

Expanding the explicit trial T_F gives E(X T_F)=S and E(T_F squared)=S+D. Since T_F is measurable in the complete record, the same cross moment holds with the full posterior M_B. Hence its squared error is P−S+D, and minimizing a scalar multiple gives P−S squared/(S+D). All zero conventions in PS3–PS4 are consistent, including the empty observation set. These formulas reproduce SL rather than strengthen its finite mechanism.

For arbitrary deterministic coefficients u, the record covariance matrix is

\[
C_B^{\mathrm{ann}}=\Pi^{1/2}(I-\Pi+K)\Pi^{1/2}.
\]

Its diagonal is π_i and its off-diagonal entry is π_iπ_jG_ij, exactly as required for the Bernoulli record. Its target cross vector is ΠF. Solving the normal equation gives u=Π^{-1/2}A^{-1}v and q=v^T A^{-1}v. This also proves the nonsymmetric equivalent equation [(I−Π)+GΠ]u=F; multiplication orders are correct.

Positive-probability coordinates make K positive definite, including when some probabilities equal one. Therefore A=I−Π+K is positive definite, even without a uniform lower eigenvalue. The optimized score satisfies E(XT_u)=E(T_u squared)=q. Projection then gives E|M_B−T_u| squared=P−q. Complete maskwise coefficients include this trial, and their true optimizer has error P−Q.

For U_i=σ_i+sqrt((1−π_i)/π_i)η_i, the full covariance is G+Π^{-1}−I=Π^{-1/2}AΠ^{-1/2}. Its target covariance is F, so its complete linear score is the same q. This is an identity of linear scores for Ising signal plus Gaussian noise. No equality of full posterior laws, nor a Gaussian signal assumption, is used.

## 3. Spectral inequalities and the direction issue

Actual covariance Cauchy–Schwarz gives FF^T at most VG in Loewner order. Congruence gives vv^T at most VK, and the norm of the rank-one left side is S. Thus S at most κV, without a trace or observation-count factor. Also A at most (1+κ)I, so A inverse is at least (1+κ) inverse times I. It follows that q is at least S/(1+κ). Combining the inclusions of trial spaces and the posterior budget proves every inequality in PS7.

There are two distinct error estimates:

\[
P-q\le S-q\le\kappa q,
\qquad
P-q\le S-q\le\frac{\kappa}{1+\kappa}S
                  \le\frac{\kappa^2}{1+\kappa}V.
\]

The first uses S at most (1+κ)q; the second uses q at least S/(1+κ). In particular the inequality κq at most κS/(1+κ) is not used and is generally false. PS9 presents the minimum and the final absolute bound separately, so its displayed statement is correct.

The independent scalar-trial derivation is also valid. Since F and G are nonnegative, D is nonnegative and at most F^TΠGΠF. Writing the last quantity as v^TKv bounds it by κS. Monotonicity of x/(S+x) then gives SD/(S+D) at most κS/(1+κ). This is a sufficient absolute estimate even without the SO optimized coefficient class.

## 4. Arbitrary strength and outer limits

For any nonzero smooth compact nonnegative plane profile, its positive lattice window is finite. On every real N for which that window is nonempty, the covariance norm λ_N is positive. The statement correctly restricts to these defined scales. The rational and exponential observation probabilities both satisfy π_i at most αρ_i/λ_N for every α greater than zero; they are distinct experiments.

For finite free H, compare covariance entries to the original infinite free critical state. For a signed vector z, first dominate its quadratic form by the infinite quadratic form at |z|. Factor Π^{1/2}=D_0ρ^{1/2}, where the norm of D_0 is at most sqrt(α/λ_N), and apply the definition of λ_N. This proves κ_H at most α without an invalid entrywise-to-Loewner step. There is no need here for the size, growth, infrared bound or asymptotic behavior of λ_N.

The functions κ and κ squared/(1+κ) are increasing on nonnegative κ, so PS12–PS13 follow for arbitrary strength. The bound may be weak at large strength, which is explicitly stated. For the positive Gaussian packet divided by its fixed infinite-state standard deviation, the finite-state variance is at most one. At fixed N its coefficient array is absolutely summable, its omitted tails vanish deterministically, the number of observed atoms and masks is finite, and limiting observed atoms remain positive by finite energy. All posterior energies and the exact finite-dimensional inverse scores therefore pass under free exhaustion before any N limit.

After that passage, dividing the absolute bound by α_N gives PS14 for every schedule α_N tending to zero. No assumption about convergence or positivity of q_N beyond the explicitly qualified relative assertion is hidden here. In particular an absolute estimate for P_N−q_N does not supply a lower bound for the fourth defect.

## 5. Signed targets and final acceptance

For signed sources, linear optimality and the exact trial equations persist. The positive-source revelation estimate uses the absolute coefficient envelope, however, so P at most S with the signed F cannot simply be imported. Splitting X into positive sources X_+−X_− and using linearity of the three projection/trial operators is valid. The L² triangle inequality gives the sum of their error square roots. Then

\[
(\sqrt{V_+}+\sqrt{V_-})^2\le2(V_++V_-)\le2\operatorname{Var}(X_{\rm abs}),
\]

because positive-source covariance is nonnegative. This verifies PS15 and its factor two. It does not prove the signed relative sandwich or allow Var(X) in place of the absolute envelope.

**Acceptance:** all PS1–PS15 mathematical statements pass. Publication should preserve the author proof and its fixed attribution, replacing only the introductory scratch status, consistently renaming the colliding SP labels to PS, and appending the adoption record. The long PL route had independently valid functional-inequality steps, but its final posterior approximation was already implied by SL and is not adopted here as a new finite theorem. The surviving conclusion is the uniform actual spectral corollary and the relative deterministic-score sandwich. The full Gaussian nonlinear posterior, all-degree tail, positive original fourth amplitude, fixed-power law and SCT remain open.


## Publication adoption

The complete frozen source has 70 lines, SHA256 8cf9b9462369b88e93e477b9cc0a663928eec9decfc03684592cb9b97f03021c, Git blob 1aba61dfac85804b904e958b6ff6de27c531e35f. Root read the entire source before adoption. The full preceding review is preserved without edits; only this adoption note is appended. Any scratch status in its historical text records the time of review.
