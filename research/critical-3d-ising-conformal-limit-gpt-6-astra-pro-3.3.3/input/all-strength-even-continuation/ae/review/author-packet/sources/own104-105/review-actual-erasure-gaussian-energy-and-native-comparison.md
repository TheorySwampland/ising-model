# Independent review of the actual erasure–Gaussian energy comparison
Publication navigation: [reviewed main](actual-erasure-gaussian-energy-and-native-comparison.md) · [batch report](../../../../../../../output/continuation-erasure-gaussian-native-comparison-2026-10-09.md) · [exact frozen originals](../../../../../../erasure-gaussian-intake/frozen-manuscripts.json). The complete verdict below concerns the unchanged author freeze named in the review.

2026-10-09 UTC. Ising 3.3.3. Reviewer: review_native_initial_cost (NI). Author under review: retained_profile_continuation. Logical review directory: review-erasure-gaussian-local-bias/.

**PASS for EGC1–26, the unnumbered arguments, and their stated fixed-dose/full-record applications. No mandatory mathematical or scope revision is required.** I independently reconstructed the two observation generators, the diagonal interpolation, the rational-mask coupling, the original-native one-spin input, the critical completions, and the natural-plane application. This is one new complete independent review of EGC, not a new vote for its ancestors.

The exact unchanged author main is 20,645 B /293 LF, SHA256 1ce45fac6563b2127938ef8d36d2861b083dc14c244aaf7a097480e814f216b5, blob 6b4dfcff1ace08f3f36cc6123cb2ca5912e04397. Its author source-and-freeze.json is 18,475 B /237 LF, SHA256 7266e226500bda6215f61dbd947b3da9d74622fcc7d96c58b91443c55fadfa10, blob cfc1ab0eb46b55599263c2aab51c9fe2c18f0b96. I fetched, identity-checked and read both complete objects before deciding the result.

I first saw EGC's proof after its author freeze. My earlier answer to the author's narrow historical-source question concerned what the old NI/NG/CS results actually stated; it supplied no EGC proof step. My old NI review, NG authorship, CS review and VPR review remain separate historical roles. Root's direction and scope requests are not a new proof contribution recorded by this manuscript; retained_profile_continuation is its sole new mathematical author. That author's earlier CS authorship and MNP independent review do not become independent EGC checks. Neither P33/TIP source intake nor the separately frozen TSD manuscript is an EGC premise.

## 1. Reading and source boundary
I freshly read the entire EGC293 and its metadata237; the full MNP421, NA368, NA review109, NP532 and CS220; and the following selected sources: MNP review LF1–69 and264–435, NP review LF1–142 and205–278, HP LF1–245, GN LF1–100. The full strings of all nine source objects were independently hashed. Eight canonical path/ref bindings were then fetched afresh and equalled those strings; the remaining MNP source is its exact immutable author blob. Partial reading is not promoted to a whole-paper review.
I freshly checked official DSS v3 at https://arxiv.org/html/2107.09243v3: finite hypotheses and statements at renderer LF45–84, the entire Theorem 1.1/Lemma 2.1 proof at115–262, and both Corollary 1.3 arguments at263–286. The version is 28 March 2022; the HTML template's later date is not a new version. No long primary text is copied into this review or its metadata. This fresh scope exceeds the author's declared selected DSS read and does not revise that history.
Other underlying current nonpercolation/continuity, GKS and SQ results remain the expressly adopted inputs of the inspected sources. I did not reopen all their primary ancestry or claim a repository-wide priority search. The MNP proof was read and its used chains reconstructed; its review label alone was not used as evidence. No author helper or mathematical/numerical program was run.

## 2. Original finite model, rate normalization and geometry: EGC1–5
The original covariance G is a genuine zero-field spin covariance. The nonnegative source w gives F=Gw and V>0. The deterministic q is kept throughout every posterior and deleted/pinned calculation.
Let d_i=sqrt(q_i)F_i. For any vector a on the observation coordinates, actual covariance Cauchy–Schwarz gives (a·d)^2≤V a^T K a with K=sqrt(q)Gsqrt(q). Taking a=d/||d|| when d≠0 proves A=||d||²≤rho V. This does not require source support inside the observer, nor a Loewner bound for posterior covariances. If d=0 the claim is immediate. Zero q everywhere is treated separately without taking a supremum over an empty set.
The geometry metadata U is jointly independent of the fresh spin/noise/clock sample; S is determined by U. Once its hard values are observed they are of course correlated with those spins. The parameter eta is the supremum of averaged squared one-spin posterior means, not an almost-sure pin-history bound. For no initial hard record, spin flip makes it zero.
At time t the Gaussian sufficient statistic is sqrt(tq_i)sigma_i+N_i. Independent Brownian bridges carry no further spin information, including in the presence of the initial hard record. Already pinned coordinates remain observed but add no prediction gain. The clock records retain every failure indicator. Conditional on the mask, clock times and any auxiliary flag decomposition carry no extra information about spins. These facts identify the actual energies in EGC5.

## 3. Normalized half-jump, with signed common pins: EGC6–8
On each finite realized background the unpinned law retains the original ferromagnetic pair couplings, restricted to the remaining induced graph, and has arbitrary real fields. DSS Theorem 1.1 permits these signed fields and a plus/minus infinite field at one still unpinned site. Its half-response is bounded by the zero-field half-response on that remaining graph. Spin flip identifies that latter quantity with its two-point function; zero-field domain monotonicity bounds it by original G. FKG gives the lower sign. Pinned target coordinates are constant; at i=j the half-response is exactly one.
This is a normalized response theorem. Dividing only Cov_h≤G by v_j would not prove it.
For unpinned j, the two conditional target means give the exact binary regression c_ij=v_j a_ij and c_j=v_j a_j^X. The target's nonnegative coefficients yield 0≤a_j^X≤F_j. Every finite unpinned posterior variance is positive: its finite Ising weights and Gaussian likelihood are strictly positive. For pinned j the manuscript assigns all reveal terms zero, so no 0/0 occurs.
Consequently c_ij²/v_j=a_ij²v_j≤G_ij², and
  c_j²/v_j−c_j²=(a_j^X)²v_j(1−v_j)
                 =(a_j^X)²v_j m_j²≤F_j²m_j².
These are exactly EGC8, with no inverse-variance moment assumption.

## 4. Two actual generators and averaged bias: EGC9–12
Fix finite geometry, observer and source first. For the Gaussian derivative at fixed h, condition initially on the genuine hard record at clock time h. The usual finite-mixture posterior in t has innovation coefficient sqrt(q_j)Cov(Z,sigma_j|O_t,h). Itô's isometry, or direct finite Gaussian differentiation, therefore gives the sum q_j E Cov². The extra conditioning is part of the same actual model; it is not an independently resampled background.
For the derivative in h at fixed Gaussian time t, unrevealed clock j has its unchanged rate q_j. Its absence is independent of the spins. A new reveal changes the conditional mean by a_j^Z(sigma_j−m_j), whose conditional squared increment is (a_j^Z)²v_j=Cov(Z,sigma_j)²/v_j. Already known coordinates have zero jump. The event of two simultaneous clocks is negligible at differential order in the finite system. Summing these increments proves EGC10. The complete failure flags are essential to this exact filtration.
For Z=sigma_i, each Gaussian contribution is at most q_j G_ij² because v_j≤1 and EGC6 holds; each reveal contribution has the same bound by EGC8. Integrate first along (t,0), then along (t,h), to obtain
  E m_i(t,h)²≤E m_i(0,0)²+(t+h)B_i.
This is an averaged true-law statement. When site i is revealed its posterior square is one, and its reveal probability is included; there is no contradiction with a small expectation.
For Z=X the reveal generator minus Gaussian generator is the nonnegative difference in EGC8. Using the last display only after averaging gives
  0≤(partial_h−partial_t)P_H(t,h)
     ≤sum_i q_i F_i² E m_i(t,h)²
     ≤A[eta+(t+h)B].
No factorization of correlated posterior factors was needed.

## 5. Finite-dose integration and rational-mask direction: EGC13–17
Along h↦(s−h,h), the derivative is precisely partial_h−partial_t. Its upper bound is constant in h, A(eta+sB), so the integral over length s is A(s eta+s²B). This proves the full exponential/Gaussian comparison, including s=0 by continuity. It is not a zero-dose Taylor estimate and does not infer later bias from its initial value alone.
For x=sq_i, rational probability is x/(1+x), while exponential probability is 1−e^(−x). Adding an independent extra flag with probability zeta=1−(1+x)e^(−x) gives union probability
  x/(1+x)+(1/(1+x))zeta=1−e^(−x).
The difference formula is in this direction only. Since zeta'=x e^(−x), 0≤zeta≤x²/2 for all x≥0. There is no small-x restriction.
Reveal the extra flags sequentially after the rational record. Given the previous pins, EGC8 bounds a newly disclosed spin's target gain by F_i². Its flag remains independent of the spins. Repeatedly revealing an already known spin costs zero. The union plus its flag labels has the same spin prediction as the exponential union, because the labels are independent of spins conditional on the union mask. Hence
  0≤P_H^exp−P_H^rat≤sum_i zeta_i F_i²
     ≤(s²/2)sum_i q_i² F_i²≤A s² q_*/2.
Combining the last inequality with EGC13 yields exactly the asymmetric signed interval EGC17. It does not order rational erasure and Gaussian experiments for every target, nor assert TV or Blackwell equivalence.

## 6. Native subtraction uses both endpoints: EGC18
The Gaussian or rational base record without hard pins is independent of U. By nested conditional projection,
  J^bullet=P_H^bullet−P_0^bullet.
This is the actual added-information energy with the same U and fresh spins in each experiment, not a difference between independently sampled posterior random variables.
Write D_H=P_H^rat−P_H^G and D_0=P_0^rat−P_0^G. Their ranges are
  −As²q_*/2≤D_H≤A(s eta+s²B),
  −As²q_*/2≤D_0≤As²B.
Thus D_H−D_0 has upper bound A[s eta+s²(B+q_*/2)] and lower bound −As²(B+q_*/2). Taking absolute values gives EGC18 with its stated single error constant, not a doubled one. No monotonicity of J in dose, or of the difference of projections as the observer grows, is assumed.

## 7. Initial native bias and every repeated physical mark: EGC19–21
The sampled geometry is the complete marked odd component of one original sourced current with ordered pair mass w(a)w(b)G(a,b)/V. It is independent of the spin sample being predicted. A repeated pair keeps its marked root; positive even edges and a fresh vacuum do not enlarge the actual hard set.
For any deterministic observed set, HP's signed-field component factorization and partition-ratio variance remainder give the nonnegative-source prediction bound by a full augmented hitting probability. NP states and proves this in the original independent-native average. NA compares one original native component with an independent full-domain augmented target component:
  prediction/V_target≤theta_native,aug≤2 delta_mixed−delta_mixed².
The inspected NA proof retains the surviving-source factor V_D/V_target, the two exterior partition ratios, and the first current's even crossing factors. Cauchy–Schwarz is applied after those exact ratios are present. This is not a theorem about two augmented components.
Set the target source to one physical spin sigma_i. Then its variance is one and
  E[X_w² sigma_i²]=V,  E[X_w sigma_i]=F_i.
In the mixed fourth-defect definition the two V terms cancel, leaving delta_(w,delta_i)=F_i²/V. This calculation includes the two coincident target occurrences; erasing them as marked observables would be wrong. It is in [0,1] by Cauchy–Schwarz.
The zero-field spin mean is zero, so the relevant prediction variance is exactly its squared posterior mean. Therefore EGC20 follows and
  eta_R≤sup_i 2F_i²/V_R≤2lambda_R²/V_R.
This local bound needs no same-source Binder collapse. The auxiliary augmented target appears only inside the proved comparison and never replaces the native hard record.

## 8. Genuine critical and countable passage
The finite proofs first hold with finite source, finite observer and finite initial pins. For fixed such restrictions, positive finite spin atoms pass under genuine free outer exhaustion. Applying the same independent Gaussian or hard channel preserves convergence of joint distributions. For bounded target Z, its projection energy is sup_(|f|≤||Z||infinity) E[2Zf−f²], so joint-TV convergence supplies energy convergence without a uniform posterior-denominator assumption.
One may condition on U, average with boundedness, and retain unestimated initial local biases until the original spin state is reached. Equivalently, use the already constructed independent infinite current geometry throughout these finite spin calculations: S∩Lambda_L takes only finitely many possible sets. No current event conditions the fresh spin law.
At each fixed R, the source is summable, so target cutoff errors are deterministic l1 tails. Increasing finite hard-pin sigma-fields and then Gaussian/reveal observer sigma-fields gives L2 projection convergence. For each finite pin restriction its one-spin squared projection is at most that of the complete hard record after averaging, so the complete eta_R bounds all stages. The nonnegative A sums and common B,q_* bound all observer restrictions.
For native averaging, NP Section 7 and NA's critical passage retain first-current parity in the localizing record, first fix source pairs and free outer boxes, then remove endpoint cutoffs with the exact error 1−V_(w|L)/V_w. The auxiliary vacuum used for tightness is integrated out. These inputs justify EGC20 on the same complete S_w law. The scale limit is last.
The exponential and rational masks have finitely many reveals almost surely at fixed R and finite dose because sum q_i is finite; all absence flags nevertheless belong to the record. The full Gaussian noise is not assumed l2-valued. No infinite-dimensional SDE is obtained by interchanging limits: the already integrated inequalities pass. Bounds uniform in the deterministic dose variable on [0,T] allow sup_s of the numerical energies. EGC does not claim E sup_s for its hard-record process.

## 9. Bulk and natural-plane calibration: EGC22–25
The source bounds V_R comparable to R³lambda_R, cR^(3/2)≤lambda_R≤CR² and G(x,y)≤C/(1+|x−y|infinity) are taken on the stated existing SQ only. They are not an assumption on an unrelated collapsing subsequence.
For bulk q=w_R/lambda_R, the usual Gaussian-weight Schur bound gives operator norm at most one and EGC3 gives A_R/V_R≤1. The rates have q_*≤1/lambda_R. For a fixed compact nonnegative plane profile, or precisely MNP's admitted Gaussian plane profile, lambda_zeta is the actual plane covariance operator norm and is comparable to lambda_R/R. Thus the full weighted operator again has norm one, including off-plane zero rates, and A_R/V_R≤1 is valid even though X_R has bulk support.
For d=3 in bulk or d=2 on the plane, the total profile weight in a translated ball of radius r≥1 is at most C min(r^d,R^d). Dyadic shells of the squared infrared kernel (1+r)^(−2) give CR in d=3 and C log(2+R) in d=2; shells beyond R contribute CR and a bounded constant respectively. The diagonal shell is included. The estimate is uniform in the observer center and covers the full Gaussian tail, not merely a compact core. Dividing by the original normalizers gives EGC23–24.
Consequently eta_R≤C/R, B_bulk≤CR/lambda_R and B_plane≤C R log(2+R)/lambda_R tend to zero, as does q_*. EGC17–18 therefore prove normalized same-dose energy comparison uniformly on every fixed [0,T], without delta→0. Their plane error is O_(zeta,T)(R^(−1/2)log(2+R)); the bulk error lacks the logarithm.
The further rational-native vanishing uses MNP on its same SQ branch with the original delta_R→0. I read MNP's complete proof: its auxiliary target a=w_R+BR zeta_R retains the original S_w and V_R; its mixed-source defect cancels V_a exactly; the actual damped likelihood, finite-positive-measure continuation, and complete-record filtering bound give MNP12–14 at fixed T. Since w_R≤a, X_R/sqrt(V_R) is in the positive-envelope target class.
The EGC choice of k_R^G(T) explicitly includes MNP14's finite-T multiplier 15+24rho T+3rho²T². EGC18 then gives exactly EGC25. Neither the separate MNP auxiliary source law nor its independent augmented component is substituted for S_w. This final disappearance assertion, unlike the comparison error, does require the declared Binder-smallness branch.

## 10. Ordered targets, boundaries, and decision
For a bounded target satisfying EGC26, the plus/minus conditional Ising laws admit an ordered coupling at every actual finite background. Apply the target envelope inside that coupling: the absolute half-jump is at most L/sqrt(V_R) times the positive target half-jump, hence at most L F_i/sqrt(V_R). This remains true with mixed-sign common fields and already fixed pins. Binary regression and both observation generators hold for arbitrary bounded targets. Replacing A by L² A_R/V_R in the preceding proofs therefore gives the stated extension; the local spin bias estimate is unchanged.
Finite Lipschitz functions of the specified deterministic finite list of signed Gaussian-envelope probes have fixed-R summable target tails. MNP13–14 supplies their corresponding Gaussian-native bound. No arbitrary noise-dependent or adaptive target selection, growing target class, or arbitrary unsummable source is licensed by this passage.
I checked zero rates, s=0, empty initial pins, already pinned coordinates, repeated source/target labels, zero source gain, and the fact that the source may extend outside the observer. All are covered without zero-denominator operations. There is no hidden high-temperature, uniform Gibbs spectral-gap, or posterior small-field premise.
**Final PASS, zero mandatory changes.** The new result is a full same-finite-dose comparison in the actual original experiments and its precise rational-native consequence. It does not compare adaptive/pruned records, prove positive capture, remove the natural-plane zero spectral atom, recover an entire hard plane, exchange dose infinity with the scale limit, or solve the original non-Gaussian conformal-limit goal.
The author objects and every old source remain unchanged. Only this independent review and its exact source/freeze metadata are created as new orphan blobs. The metadata distinguishes fresh whole/partial reads, historical roles, primary scope, and actual complete readback from mathematical verification.
