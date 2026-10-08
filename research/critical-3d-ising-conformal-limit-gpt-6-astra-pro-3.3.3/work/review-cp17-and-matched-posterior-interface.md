# Complete review of the CP17 matched-posterior interface

Adopted in Ising 3.3.3, batch 47. Root read the complete 197-LF author and this complete 155-LF review, and freshly read the exact full peer CP main at commit2476bd3b. The historical review treats CI7 as an assumption; its subsequent fulfillment by the separately reviewed LC theorem is a coordinating composition, not retroactively attributed to this review. [Exact original and roles](../input/density-and-record-source-audit.md).

Ising 3.3.3, 2026-10-08. Reviewer: native/reflection investigator. The complete CI manuscript, sections CI1--CI9 and displays CI1--CI13, is accepted in its stated conditional scope. No mathematical correction is required. In particular CI7 remains an explicit unproved premise, and the result is not identified with the original plane, retained-record, or all-bounded-Lipschitz CP17.

## 1. Exact author object and participation boundary

The reviewed object is audit-old/cp17-matched-interface/cp17-and-matched-posterior-interface.md: 19,416 bytes / 197 LF, SHA256 292b5505e11a4fcda4d70c550dbc99d26aaf7a17bc2f647be4afe461682137c3, Git blob 350308debd630a423c4ae5c3a00f879b7fe2d627. I read all saved lines, the adjacent source-identities.json and frozen.json, and independently reconstructed every new finite-coordinate, convergence, conditional-projection and signed-target step. The author object was not modified.

I did not participate in deriving CI. I am an author of the older EG, MG, FO and SB inputs, and contributed the matched-reference mechanism used inside MP. Therefore their source/application checks here are not new non-author audits of those older modules. The present non-author review concerns the new CI composition and its explicit signed extension. MP's separately recorded nonparticipating review remains its independent full audit.

Direct source reading in this review:

* CP main, all 264 LF, from the author's exact b5100e502dd7992167b082c2df8dceed98168c08 cache; blob 6502f046c222f34dda3718408c8605705b318bc5, SHA256 6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b. This is the text attributed by CI to original commit 0114906b853b3c24112d5ec7b465352d0a11ee36. The equality of the two retrieved source versions is recorded by CI; I verified the current cached identity and did not perform another remote fetch of the old version.
* MP, all 344 LF, audit root-matched-posterior/matched-reference-complete-posterior.md, SHA256 e4646ca5bde77efde081e7cc8262527d0374c7f0bda9f1e6edce71242f10b438, blob 127cceec0237fb45a268d9e091e5bb049ea618d5. The initial batched output was truncated; the remaining material was separately reread. The inherited MP bound is distinguished from the new CI proof.
* Published EG, complete 321 LF, blob 473ae7988c6debac984b1eced2f4721bf2a90513, SHA256 ee00c3530866211d24d21f0fe1d6e171da652ffd55a2de3757cb57a841fcedea. Its primary DSS provenance is retained; no new complete primary-paper audit is claimed.
* Published BL through BL14, and the opening of its later scope discussion, local lines 1--180; blob 62bc3cac670f491badd8eb0ee1c277a9f7852b0b. This checks the actual compact plane profile, retained-record measurability and nonlinear target class. BL's later Bayes-decision extensions are not premises.
* Published SB lines 1--130, containing the original Gaussian source, SQ selector, infrared bound and complete normalization statements SB1--SB12; blob b8d267416c47a9aa9f248b79839e96772333d1fd.
* Published FO lines 170--285, including FO17--FO25 and the entire scalar-to-absolute-source induction used in the signed extension; blob 86757448b5cd6219ddf1c062a62f7247c12813b3. Earlier proof provenance is retained. I did not recertify its primary Lee--Yang source anew.

The two CP review files listed in the author's manifest were not needed as premises and are not represented as a new full read by this reviewer. The original CP proof itself was read and rederived.

## 2. CP condition and use of MP

CP17 is a condition for every required bounded Lipschitz target, with a finite coordinate measurable in the same retained record and auxiliary independent noise. The hierarchy from full separating boundary to original sparse record, retained record and finite coarsening has three separate projection losses. BL controls only the middle one in its declared plane calibration. CI states these distinctions accurately.

The MP input uses the bulk Gaussian profile, the same SQ sequence, the actual variance V_R and fixed positive alpha. Its conclusion is conditional on a subsequence of that list satisfying delta_R to zero. CI does not assert such a subsequence exists, intersect it with another selector, change to fixed-power normalization, or send alpha to zero while invoking a fixed-alpha conclusion.

For either complete channel, deterministic linear scores are actual measurable functions of the record and have energy q with E(XL)=E(L squared)=q. The erasure score allows deterministic coefficients across masks. It is correctly distinguished from the potentially larger mask-adaptive linear space. The latter distinction does not affect the lower score trial used in CI.

## 3. Exact rational matching of the finite smooth coordinates

Write s=s_x and pi=s/(1+s). The erasure coordinate is
\[
 \xi_x^E=\frac{1+s}{\sqrt s}B_x\sigma_x.
\]
Conditioning on the full spin configuration,
\[
 E(\xi_x^E\mid\sigma)=\sqrt s\,\sigma_x,\qquad
 \operatorname{Var}(\xi_x^E\mid\sigma)
 =\frac{(1+s)^2}{s}\pi(1-\pi)=1.
 \tag{RCI1}
\]
The centered noises are conditionally independent. Thus its unconditional diagonal variance is 1+s and its off-diagonal covariance is sqrt(s_x s_y)G_xy, exactly as for the Gaussian record. The target covariance is the same vector f. The retained (1+s) factor is essential.

For compact h, the sum defining Z_R(h) has finite lattice support. The erasure value is computable from the flagged original record. Neither a countably infinite Gaussian vector in ell2 nor a mask-adaptive coefficient is introduced.

The finite h_i Gram matrix under mu_R converges by Gaussian-weighted Riemann summation to its continuum matrix. Linear independence of smooth functions and the strictly positive Gaussian density make the latter positive definite. Thus the noise part alone proves the fixed-k lower bound C_Rk >= c_k I for large R. Dependence on k is allowed.

The covariance block inequality ff^T <= V A yields ||f|| squared <= alpha V. Therefore q/V<=alpha. The finite span is contained in the full deterministic linear space, so
\[
 q_{R,k}\le q_R/V_R\le\alpha,\qquad
 \|C_{R,k}^{-1}a_{R,k}\|^2\le \alpha/c_k.
 \tag{RCI2}
\]
These are operator-norm and quadratic-form estimates, without a trace loss.

## 4. Noisy-score trial and order of limits

Let d=C_Rk inverse times a_Rk. The variational linear score using coefficient d on Z_Rk+epsilon eta has value
\[
 2a^\top d-d^\top(C+\varepsilon^2I)d
 =q_{R,k}-\varepsilon^2\|d\|^2.
\]
The optimal noisy-coordinate linear energy is at least that value and at most q_Rk. This proves CI8 including its epsilon squared, rather than epsilon, dependence.

Adjoining independent eta to the full record does not change its posterior of U. The noisy coarsening is measurable in that enlarged record, so nested orthogonal projections give exactly
\[
 E|M_R-E[U_R\mid Z_R^{(k)}+\varepsilon\eta]|^2
 =E M_R^2-E|E[U_R\mid Z_R^{(k)}+\varepsilon\eta]|^2.
\]
The nonlinear noisy predictor dominates the linear trial. Adding and subtracting q_R/V_R and q_Rk yields CI9 with the stated three errors.

Only the first error is supplied by MP. The second is precisely CI7; density for each separate R is insufficient to bound its scale limsup. The last disappears at fixed k after the scale limit. Thus the permitted order is scale first on the same Gaussianizing SQ subsequence, epsilon second at fixed k, and k last. No supremum in k is moved inside the scale limit.

The same C_Rk and a_Rk work for both channels, so the missing deterministic approximation is shared. This does not make full-record coordinates measurable in a pruned record. CI explicitly retains that separate construction requirement.

## 5. Same-normalization joint extraction

The source bound |f(x/R)|<=C_f w_x, nonnegative G, V_R comparable to W_R lambda_R and ordinary Wick domination give uniform second and fourth moments for Xi_R(f), also for the full Gaussian profile. The fourth bound for a signed compact source follows by taking its coefficient absolute values before ordinary moment domination. The factors c_R stay in a fixed compact positive interval.

For a countable list, one can choose coordinate compact intervals with summable exceptional probabilities. Their product is compact in the countable product topology. This proves tightness and a joint subsequence for the target, declared spin coordinates and c_R, entirely within the same given SQ sequence. No unknown exponent is needed.

Every fixed product of two coordinates is uniformly integrable by their fourth moments. Consequently the fixed covariance matrices and target cross vectors converge along that extraction. It is not asserted that these limits are independent of the extracted subsequence.

The Gaussian coordinate has the exact decomposition
\[
 Z_R^G(h)=\sqrt\alpha\,\Xi_R(wh)+W_R(h),
 \qquad E W_R(h)W_R(g)=\langle h,g\rangle_{\mu_R}.
 \tag{RCI3}
\]
The deterministic coefficient is correct because sqrt(mu_x s_x)=sqrt(alpha)w_x/sqrt(W lambda). Its noise is independent of the spins at every R, and its finite covariance matrices converge to the Gaussian L2(mu) Gram matrices. This identifies every fixed joint Gaussian-record limit.

## 6. Uniform conditional CLT for the actual erasure noise

For a fixed real linear combination h of the test functions, a centered erasure summand is exactly
\[
 \zeta_{R,x}
 =\sqrt{\frac{\lambda_R}{\alpha W_R}}\,h(x/R)
       \big[(1+s_x)B_x-s_x\big]\sigma_x.
 \tag{RCI4}
\]
When s_x<=1 its absolute value is at most
\[
 b_R=\sqrt{\lambda_R/(\alpha W_R)}\,\|h\|_\infty.
\]
Thus b_R tends to zero at fixed alpha, using lambda_R<=CR squared and W_R comparable to R cubed. This bound is uniform over all spin configurations. The sum of conditional variances is exactly sum_x mu_R(x)h(x/R) squared and has a finite deterministic limit.

For any fixed Fourier parameter t, Taylor expansion of each conditional characteristic function has third-order remainder at most |t| cubed E(|zeta| cubed)/6. Summing these remainders costs at most a constant times b_R times the total variance, which tends to zero uniformly in the spins.

After the factors are uniformly close to one, replacing their product by the exponential of the summed logarithms costs at most a constant times the maximum single variance times the total variance, plus the already vanishing remainder. The maximum variance is bounded by b_R squared. This proves uniform convergence of the conditional characteristic function to its deterministic Gaussian limit. Cramer--Wold gives the fixed vector version.

Uniformity permits multiplication by any bounded function of the R-dependent spin coordinates before averaging. Together with their joint weak convergence it proves stable convergence to Gaussian noise independent of the limiting spin coordinates, rather than merely an unconditional scalar CLT.

For the conditional fourth moment of a sum of independent centered summands,
\[
 E\left[(\sum_x\zeta_x)^4\mid\sigma\right]
 \le3(\sum_x E[\zeta_x^2\mid\sigma])^2
       +b_R^2\sum_xE[\zeta_x^2\mid\sigma].
 \tag{RCI5}
\]
This proves the required noise fourth-moment bound and, combined with the spin bounds, uniform integrability of fixed record covariance products. Hence both experiments have the same limiting finite joint spin/record laws on this selected sequence. It is not a coupling of their full posterior means or an equivalence of the complete experiments.

## 7. Posterior continuity and the declared countable record

CP12 was checked directly from its proof. The Gaussian convolution densities and bounded-target numerators converge locally uniformly; the limit density has a positive minimum on compact sets; tightness handles tails using a squared-numerator-over-density bound. No global inverse-density assumption is needed.

For U_R, continuous clipping gives a uniform L2 approximation because of its fourth moments. Conditional expectation is an L2 contraction; the associated energy difference is bounded by the approximation norm times the sum of the two target L2 norms. Thus CP12 extends to the unbounded linear target as stated in CI.

At fixed k, covariance convergence and the positive Gram lower bound also give convergence of q_Rk. Under CI7, these increasing finite-span limits identify the limit of q_R/V_R. CI2 then identifies the full posterior energy. Sending epsilon to zero in the finite limiting record and then k to infinity uses the Markov degradation bound and increasing-coordinate L2 martingale convergence from CP. Equivalently, CI9 and CP12 squeeze the complete energy to the countable limiting record's posterior energy.

This is an energy/sufficiency statement for the specified linear target and declared bulk record. Clipping used to prove fixed-noisy-record continuity does not promote it to sufficiency for every nonlinear clipped target. CI correctly keeps that distinction.

## 8. Signed target extension checked

Let |v_x|<=Cw_x, with normalization V_w and defect delta_w. The variance is at most C squared V_w. For every field or pin background, normalized DSS applied after taking coefficient absolute values gives
\[
 \left|\frac{\operatorname{Cov}(X_v,\sigma_i)}
                   {1-m_i^2}\right|\le C F_{w,i}.
 \tag{RCI6}
\]
Consequently the Gaussian target-gradient bound used in MP has the positive envelope C f_w. Its matched residual is still odd, and its reference L2/L4, stronger-channel and Hermite-tail estimates keep the same proof with C squared V_w on the right.

For the regression residual coefficients, sqrt(S)b equals S G times the residual coefficient vector on the observed sites. Dividing by w_x yields exactly CI13, with the observation indicator on the x row and the magnetic weight w_y on the y column. Finite source restriction does not enlarge that row norm. Thus the Neumann series gives |widehat v_x|<=Cw_x/(1-alpha) without assuming a nonnegative inverse.

FO22 keeps the root coefficient absolute value inside its source sum. It therefore applies to this signed residual with the factor C squared/(1-alpha) squared, while the controlling defect remains delta_w. MP's fixed-degree formal cumulant identities and cancellation of pair blocks are linear in the target and remain exact. This validates the signed Gaussian extension used here.

For erasures, EG was originally stated for positive targets. CI supplies the necessary new justification: replace its pointwise half-jump bound by RCI6; every replacement error is multiplied by its square; the same hybrid background estimate depends only on G. The telescope is therefore bounded with C squared F_w,i squared. Its rank-one sum is calibrated by V_w, not by a possibly much smaller signed variance. Fixed-support outer limits, summable signed source tails and increasing observation windows retain the same contraction arguments.

The common linear score covariance calculation does not require a positive target. Thus its normalized budget is at most C squared alpha, and CI6--CI9 extend with that replacement. Fixed smooth compact spin-linear targets satisfy the required envelope. No analogous conclusion is claimed for every nonlinear Lipschitz function.

## 9. Final scope

The logical diagnostic U standard Gaussian with full record sigma(U squared) and constant declared coordinate is correct: the linear posterior is zero, whereas the bounded Lipschitz function cos U is already measurable and has nonzero variance. It only distinguishes the mathematical claims; it is not an actual Ising counterexample.

The CI manuscript establishes a conditional finite-smooth coarsening theorem, a same-normalization stable record limit, and an explicit signed spin-linear extension. It does not establish CI7, retained measurability of the full coordinates, recovery from a complete separating boundary, the all-bounded-Lipschitz CP17 class, positive Binder amplitude, fixed-power full field convergence, or special conformal covariance. The mathematical claims and exclusions in the frozen author text match this review.
