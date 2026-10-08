# Complete nonauthor review of microscopic plane information decoupling

2026-10-08 UTC, batch 16. Reviewer: fusion16. Author: plane16. **PASS for MD1--MD24 at the stated original-SQ, fixed-scale and actual-law scopes. No additional mathematical revision is required.** I read the complete 294-LF v2 and independently reconstructed its spatial estimate, hard-pin/hybrid channel argument, binary information chain, complete-output limit, microscopic consequences and newly credited DV application. The original non-Gaussian conformal-limit problem remains open.

The exact reviewed [main](plane-local-information-decoupling-batch16.md) has **21,119 UTF-8 bytes /294 LF**, SHA-256 **e079cabd2f337b63fca287e0d064b407db69d9a8bea83eeee4d19b99b976c338**, computed Git blob **27a4d51347d7a26d81faa8c1a2ec03e69b7fbe42**. I did not formulate the MD argument or its DV corollaries before author freeze. Root assigned this independent review after separately reading the main; that reading does not replace or add a second vote to this review. Root's earlier authorship of QT and earlier PC review remain their disclosed historical roles.

The proved new spatial bound is log-free on the existing SQ list. It gives vanishing mutual information with a deterministic microscopic spin collection whenever alpha_R times its cardinality is o(sqrt R). This improves PC's single-spin scale-first risk to exactly one. The late DV application improves quantitative calibrated covariance errors and admits the stated growing-dose windows; neither concentration nor calibration makes the remaining mean screen zero.

## 1. Frozen versions, source roles and the exact experiment

I read all of v2, the complete author revision record and the entire v1-to-v2 diff. I mechanically compared both complete version strings. Sections 1--6 are byte-identical, as are all MD1--MD21 displayed formulas. The only changes are the introductory version/history paragraph, the new credited DV section with MD22--MD24, and the final source paragraph. Three explicit replacements give v2 from v1, and their inverses recover v1. The supplied unified diff equals an independently generated complete diff.

The pre-DV v1 is 16,658 bytes /251 LF, SHA-256 511b5104717846302fc517bb020923578ba056ca42efca7df86f235c8dfea80f, computed blob 53c509b3681901d9f4d25957516d66b99618ce36. Its chronological creation before the late DV intake is the author's disclosed history; no separate per-file creation clock was captured there. The present binding certifies the actual unchanged mathematical prefix and exact addition, not an external priority claim or a separately repeated full semantic review of v1.

The state and scales are unchanged. G is the prescribed zero-field critical free nearest-neighbor covariance. R is on the already selected original SQ tail, with the same Gaussian bulk weights, lambda_R and V_R. The complete QT and PC mains and their complete reviews were newly read. Their original-SQ estimates and PC6 supply

\[
cR^{3/2}\le\lambda_R\le CR^2,\qquad
V_R\asymp R^3\lambda_R,\qquad
\lambda_R^\zeta\asymp_\zeta\lambda_R/R .
\]

All profile assertions are on a sufficiently large tail, where a fixed nonzero compact positive patch contains lattice sites. For the Gaussian profile, the positive covariance operator is well defined at each fixed R by the summability of its Gaussian weights. Its Schur upper estimate and fixed positive-patch lower estimate in PC6 concern the actual full-plane norm. A testing patch is not substituted for that norm. For either admitted profile, sum_z zeta(z/R) is comparable to R squared and zeta is bounded. Division by the same lambda_R^zeta gives q_R^* at most C_zeta R^(-1/2) and sum_i q_R,i comparable to R cubed/lambda_R.

The Gaussian channel has one independent standard noise per positive-rate site. The rational erasure probability is alpha q_i/(1+alpha q_i), and all success and failure flags remain in the record. A compact profile observes its actual patch, while the Gaussian profile observes the complete lattice plane. These observations are original independent local channels, without an extra smoothing, a retained-mask replacement or any Binder-vanishing premise.

## 2. MD6--MD10: the full initial disk and the log-free square row

The far part of QT10 is essential. Choose ONE sufficiently large radius R0 from the already fixed SQ list. For all r=|u|_infinity at least R0 it gives

\[
G(u)\le C\lambda_{R_0}R_0^{-2}(1+r)^{-1}.
\]

The coefficient is a fixed finite number. On the finitely many remaining distances use G<=1 and enlarge the same constant. This proves MD8 at every lattice distance. There is no radius depending on u, no new selected subsequence, and no assumed pointwise power asymptotic.

At the current SQ radius multiply this all-distance estimate by the corresponding near or far QT10 estimate. Positivity of G legitimizes multiplication of its two upper bounds, yielding exactly

\[
G(u)^2\le C
\begin{cases}
\lambda_R R^{-3/2}(1+r)^{-5/2},&r\le R,\\
\lambda_R R^{-2}(1+r)^{-2},&r\ge R .
\end{cases}
\]

There is one power of lambda_R, not two. This is the improvement over simply squaring the weaker infrared envelope or squaring QT10 alone. The diagonal r=0 is included and controlled by the existing lower bound on lambda_R/R^(3/2).

For a target at normal distance d and horizontal center x_parallel, the plane distance is max(d,|z-x_parallel|_infinity). When d>=1, the FULL disk of horizontal radius d has (2d+1)^2 sites, each weighted by (1+d)^(-5/2). Its contribution is at most C(1+d)^(-1/2). Outside that disk the two-dimensional shell has 8n sites and the tail sum of n(1+n)^(-5/2) is of the same order. At d=0, retain the origin and sum the convergent remaining shells. This proves MD10 uniformly in the horizontal center. Counting only a shell at the initial three-dimensional radius d would miss the disk; the manuscript does not make that error.

For d<=R, bound zeta by its supremum in the near part and sum MD10 over the whole plane. Dividing by the ORIGINAL lambda_R^zeta makes that contribution at most C_zeta [R(1+d)]^(-1/2). For the far part, (1+r)^(-2)<=C/R^2 and the complete profile mass is at most C_zeta R^2. Its contribution is at most

\[
C_\zeta\frac{\lambda_R R^{-2}}{\lambda_R^\zeta}
\le C_\zeta/R,
\]

which is absorbed by the near displayed bound when d<=R. If d>=R, every term is far; bounding (1+r)^(-2) by (1+d)^(-2) instead gives C_zeta R(1+d)^(-2). These calculations verify both branches of MD7 and its uniform consequence MD6, including arbitrary horizontal positions and the full Gaussian tail.

This is a bound for EACH response row b_R(x). Summing it over another full rate distribution introduces sum_i q_i, which is not bounded uniformly in R by these hypotheses. It does not prove that the full squared covariance trace tends to zero. The improvement remains on the original SQ list because it uses QT's current-R near envelope and PC's same-list calibration.

## 3. MD11--MD12: actual arbitrary-pin hybrid backgrounds

I additionally reopened the primary [Ding--Song--Sun v3](https://arxiv.org/html/2107.09243v3). Its finite model permits nonnegative pair couplings and arbitrary signed background fields; Theorem 1.1 compares the magnetization difference at fields g+h and g-h with that at h and -h for a nonnegative perturbation h. I checked the stated condition preventing conflicting infinite fields, and Corollary 1.3's covariance conclusion. My fresh primary reading covered the returned parsed lines 0--161, with the relevant statements at 45--84; the latter part starts the proof but does not complete its induction. This is a fresh statement/hypothesis check, not a complete primary-paper proof audit.

In the finite MD experiment, remove every already hard-pinned site. Its contribution to surviving spins is a fixed real neighbor field. A previously revealed Gaussian coordinate contributes its actual finite likelihood field; an erasure failure contributes a spin-independent constant and a success creates a hard pin. Thus the remaining conditional law is precisely a pair ferromagnet with its unchanged nonnegative surviving couplings and arbitrary REAL background fields. It is not a zero-field model, and the proof does not pretend otherwise.

For a new unpinned i, apply the single-site positive perturbation M at i in this actual remaining graph, then let M tend to infinity. The zero-background two boundary means tend to plus and minus that graph's zero-field G_H(x,i). FKG gives the nonnegative sign of the jump, and zero-field GKS gives G_H(x,i)<=G(x-i). Hence the normalized target half-jump satisfies

\[
0\le a_{x,i}\le G(x-i).
\]

For i=x the half-jump is exactly one. If the target is already known after an earlier erasure, future gains are zero. Fixed sites can be removed before applying the comparison, so no undefined clash of infinite background and perturbation occurs. No division by a small current conditional variance, field-ray monotonicity or covariance matrix order is required.

Binary regression is exact in EACH such background. Conditional on the past A,

\[
E(\sigma_x\mid A,\sigma_i)
=E(\sigma_x\mid A)+a_{x,i}(\sigma_i-m_i).
\]

Since the fresh channel depends on the spins only through sigma_i, conditioning this identity on its output computes the new target-posterior increment. Its conditional squared size is a_(x,i)^2 times the scalar binary variance gain. This retains the actual background half-jump; it is not replaced by an independent average.

For erasure that gain is pi_i(1-m_i^2)<=s_i, because pi_i=s_i/(1+s_i). For Gaussian it is also at most s_i at EVERY finite precision. One direct verification uses the Brownian observation dY_t=sigma_i dt+dB_t up to time s_i, equivalent through its endpoint to the precision-s_i channel. The posterior mean satisfies dm_t=(1-m_t^2)dW_t for the innovation Brownian motion, giving

\[
E(m_{s_i}-m_0)^2
=E\int_0^{s_i}(1-m_t^2)^2dt\le s_i .
\]

A deterministic binary prior has zero gain and is covered by the same inequality. This verifies the scalar step without importing a small-precision Gaussian/erasure sandwich into an unrestricted-precision assertion.

The posterior means along the fixed site-reveal order form a martingale. Orthogonality of their increments and the deterministic majorant s_i G(x-i)^2 give MD12. Channels at the initial hard pins contain only independent randomization once the known spins are fixed and can be discarded. Including their nonnegative majorant terms on the right still gives the displayed bound. The construction is uniform in the finite pin set, its specified pattern, the finite observation restriction and the outer box.

## 4. MD13--MD15: the binary denominator and a linear cardinality cost

The lower conditional-variance bound is used BEFORE adding soft channels. Conditional on all other spins, an unpinned spin has mean tanh(sum of its incident couplings times neighbors). Its absolute field is at most 6 beta_c in the stated graph class. Averaging after conditioning only on a finite hard-pin pattern retains

\[
|m|\le\tanh(6\beta_c),\qquad
1-m^2\ge\nu=\operatorname{sech}^2(6\beta_c)>0.
\]

This argument does not claim the same lower bound after observing the target's own Gaussian coordinate. In the latter hybrid the variance can be very small, but the preceding half-jump proof never divides by it. The separation of these two conditioning stages is sufficient for the entropy chain.

For the binary probabilities p_plus/minus=(1 plus/minus m(Y))/2 and q_plus/minus=(1 plus/minus m)/2, the elementary inequality D(p||q)<=sum(p-q)^2/q evaluates exactly to

\[
D(p\Vert q)\le
\frac{(m(Y)-m)^2}{1-m^2}.
\]

Integrating over Y gives MD14, whose numerator is the mean square posterior change. There is no missing factor two. The denominator is strictly positive under each prior hard-pin atom.

Order the distinct sites of the deterministic set K. The mutual-information chain rule conditions the a-th spin on S and the ACTUAL hard prefix of the first a-1 target spins, and averages over its prefix patterns. For each such pattern, MD12 and the preceding variance lower bound hold with the same deterministic right side. Summing therefore gives

\[
I(\sigma_K;Y^C\mid\sigma_S=\eta)
\le\frac{\alpha}{\nu}\sum_{x\in K}\sum_{i\in I}q_iG(x-i)^2 .
\]

This is exactly MD15. It uses a hard conditioning prefix in a proof of the original joint information, not extra spin observations in the final output. Every prefix atom has positive probability by finite energy, and no bound uniform in the inverse probability of an entire growing pin pattern is used. The constant multiplying the sum is independent of that pattern and its cardinality.

## 5. MD16--MD17: finite input alphabets and complete output

At fixed R and finite alpha, first keep K, S and I finite. The actual finite spin atoms in free outer boxes converge to those of the prescribed infinite free state. Every finite hard-pin atom remains positive. Applying the same finite channel kernel to those conditional spin laws preserves total-variation convergence of the joint finite-input/output experiments.

For a FIXED finite input alphabet, conditional entropy is continuous under this joint total variation even when the output is a real Gaussian vector. For example, a common-part coupling bounds its entropy difference by a binary coupling-error entropy plus a constant times that error times the logarithm of the input alphabet size. This only needs to vanish at this fixed K. Thus MD15 passes to the actual infinite spin state without an unproved continuity of arbitrary conditional expectations under weak convergence.

Next enlarge the observation set on the same original noises or flags. For each possible sigma_K configuration, its posterior probability is a bounded martingale. All of these finitely many probabilities converge almost surely; the finite-alphabet entropy function is continuous and bounded by |K| log 2. Bounded convergence passes conditional entropy, and mutual information increases to that of the COMPLETE countable record. The nonnegative deterministic sum on the right increases to b_R(x).

In the Gaussian-profile erasure case, sum_i pi_i<=alpha sum_i q_i<infinity implies a finite success set almost surely. The complete failure flags are nevertheless retained. Gaussian outputs form a countable product and are not assumed to belong to ell squared. These constructions take place before varying R or the strength.

For each R, a prescribed K_R is still a finite input set, and a prescribed alpha_R is still a finite number. After the fixed-scale theorem has been proved, MD6 gives the uniform estimate

\[
I_\mu(\sigma_{K_R};Y^C_{R,\alpha_R})
\le C_\zeta\alpha_R|K_R|R^{-1/2}.
\]

Pinsker applies with the manuscript's total-variation convention and natural logarithms:

\[
d_{\rm TV}\bigl(\mathcal L(\sigma_K,Y),
\mathcal L(\sigma_K)\otimes\mathcal L(Y)\bigr)
\le\sqrt{I(\sigma_K;Y)/2}.
\]

This proves the claimed window alpha_R|K_R|=o(sqrt R). If every normal distance is at least epsilon R, both branches of MD7 give b_R(x)<=C_(zeta,epsilon)/R, proving the larger sufficient window alpha_R|K_R|=o(R). These conditions are sufficient bounds, not asserted sharp thresholds. The same estimates apply under any specified finite hard-pin background disjoint from K_R, using its actual conditional marginals.

No uniform input alphabet size is needed in the earlier outer-volume passage: the finite-scale theorem is completed before selecting a growing deterministic family. A target chosen from the observed flags or Gaussian noises is outside the theorem. In particular a selected successful erasure site has a known spin, so that adaptive extension would be false.

## 6. MD18--MD21: exact risk one and the genuine tilt hypothesis

Under the original zero-field state, the prior spin mean is zero and its variance is one. MD12 therefore gives posterior energy at most alpha b_R(x) and posterior variance at least 1-alpha b_R(x), proving MD18. For the full Gaussian plane the origin belongs to the hard record at every fixed scale, so its hard prediction energy is exactly one. The gap lies between 1-alpha b_R(0) and one and consequently tends to ONE for every fixed finite alpha.

The subsequent limit in a fixed finite strength M is still one, proving the first iterated limit in MD19. In the opposite order, the origin's own coordinate is enough at each fixed R: its Gaussian rescaled output has mean-square estimation error 1/(alpha q_R,0), and its erasure failure probability is 1/(1+alpha q_R,0). Both tend to zero as alpha tends to infinity because q_R,0>0. The second iterated limit is therefore zero. This sharpens the older PC30 lower constant to an exact scale-first limit in the same critical lattice model.

For a bounded local function A, the conditional expectation difference is at most 2||A||_infinity times the conditional total variation of the local posterior. Squaring and applying conditional Pinsker, then averaging, gives exactly MD20's factor 2||A||_infinity squared times the mutual information. The local entropy identity in the declared window is also immediate from the definition of mutual information.

For MD21 define the weighted averaged posterior by E_Y[L(Y)mu_K(.|Y)]. It is a probability measure because L>=0 and E L=1. Convexity of total variation and this normalization give

\[
d_{\rm TV}\bigl(E[L\mu_K(\cdot\mid Y)],\mu_K\bigr)
\le E\!\left[L\,d_{\rm TV}(\mu_K(\cdot\mid Y),\mu_K)\right]
\le\|L\|_2\sqrt{I(\sigma_K;Y)/2}.
\]

This checks both the factor one-half and the explicit L-squared hypothesis. It does not control arbitrary growing or poorly integrable output weights.

I read EH's actual main through LF 135 to check this specific comparison. EH2--EH3 define D=p_alternative/p_original, Xi=E_p D^2, and the likelihood-square escort has density L=D^2/Xi relative to the ORIGINAL output law. Its squared L2 norm is E_p D^4/Xi^2. Thus MD's warning is correct: an additional fourth likelihood moment or equivalent bound is required. No such estimate follows from the local mutual-information bound, and no fresh full EH proof audit is claimed here.

Fixed macroscopic plane tests involve order R squared microscopic sites; a bulk test involves order R cubed (or an infinite summable tail). They are outside the small-cardinality condition at fixed positive strength. Local posterior decoupling consequently does not prove that the complete output is asymptotically equivalent to its smooth trace statistics, that PC28 holds, or that the hard-to-trace excess vanishes. It also does not justify passing a growing weighted sum of nonlocal covariance changes through a fixed-local conclusion.

## 7. MD22--MD24: the receiving-site influence is the correct DV interface

I read the full 344-LF published DV main and full 373-LF review, including their adoption clarification and complete source/limit sections. Their exact full Gaussian rates agree with MD's Gaussian-profile rates, and their source envelope is the SAME original w_R/sqrt(V_R) envelope. I reconstructed the following interfaces rather than import just their PASS labels.

For a finite graph the normalized partition bar Z has the factor 2^(-|H|). Summing a spin cancels that reference factor and gives

\[
\rho_i(H)=\bar Z_{H\setminus i}/\bar Z_H
=\left[E_{H\setminus i}\cosh\!\left(\sum_{j\sim i}J_{ij}\sigma_j\right)\right]^{-1}.
\]

In the cubic model this ratio lies in [sech(6 beta_c),1]. Each fixed finite-hole quotient has a free outer limit, and a finite deletion telescope defines R(B). Under the ORIGINAL rational independent mask the hole set is finite almost surely because sum q_i<infinity. Its empty probability is at least exp(-alpha sum q_i)>0. Reweighting by 0<R(B)<=1 and normalizing thus gives DV's actual complete annealed law. It is not a spin posterior under a plane observation.

The full one-flag conditional odds under that law are alpha q_i rho_i(A), where A is the complete other-hole set. The no-other-hole value rho is homogeneous only after the fixed-hole free limit. MD uses exactly this infinite-state constant in the comparison with the independent dose rho alpha. No finite box is assigned a translation-invariant cavity reference, and no infinite partition function is used.

The needed deletion input includes every source contact. For x,y different from i, spin-flip symmetry identifies the conditional covariance given sigma_i as G_H(x,y)-G_H(x,i)G_H(y,i). The adopted arbitrary-field covariance domination compares it with the zero-field free covariance on H minus i. Together with zero-field GKS this gives a nonnegative deletion loss bounded above by G_H(x,i)G_H(y,i). At x=i or y=i, zero extension makes the bound equality, including x=y=i. At x=y different from i the loss is zero.

Scale the incident star at a second surviving site j from zero to full strength. Differentiating the two finite normalized partitions gives

\[
\log\rho_i(A\cup j)-\log\rho_i(A)
=\int_0^1\sum_{k\sim j}J_{jk}
\bigl[G_{H_s}(j,k)-G_{H_s\setminus i}(j,k)\bigr]\,ds .
\]

The term k=i is present; the deleted graph's corresponding derivative is zero. At star strength zero the isolated fair spin contributes one to the normalized partition. Domination by original G and original-edge GKS give G(j,i)>=G(j,k)G(k,i)>=tanh(beta_c)G(k,i). With at most six edges this yields the square bound C_beta G(i,j)^2, C_beta=6 beta_c/tanh(beta_c), uniformly in every finite hole background.

Differentiating alpha q_i r/(1+alpha q_i r) with respect to log r bounds its change by alpha q_i times that square. Hence the influence c_ij is at most C_beta alpha q_i G(i,j)^2. The factor belongs to the RECEIVING site i. Therefore summing over receiving i gives the column bound C_beta alpha K_q(j), where K_q(j)=sum_i q_i G(i,j)^2. MD's Gaussian-profile b_R(j) is precisely this object, and its supremum over j in the plane bounds the required K_q. Replacing q_i by q_j, or using a spin-marginal influence in place of these actual vacancy conditionals, would not justify the application.

For completeness, the finite DV spectral normalization is correct. Synchronous rate-one heatbath clocks and common uniforms make the expected Hamming distance contract at rate at least 1-C_beta alpha K_q under the column bound. A nonconstant eigenfunction has positive Hamming Lipschitz seminorm, so finite reversibility gives the same spectral gap and

\[
\operatorname{Var}F\le
\frac{\sum_i E\operatorname{Var}(F\mid B\setminus i)}
{1-C_\beta\alpha K_q}.
\]

No factor two, number-of-sites normalization, or infinite flag dynamics is introduced. At zero dose or an empty active window the variance is zero.

For real summable c,d, take absolute coefficients in the all-label deletion bound. It gives a single-hole oscillation at most ell_i=F_|c|(i)F_|d|(i). The conditional binary flag variance is at most alpha q_i ell_i squared. The preceding gap gives DV15's annealed variance, and the ordinary product conditional-variance inequality gives its independent variance at every finite dose. Real source signs do not receive a monotonicity assertion; their absolute envelope is used.

The countable passage is at fixed R and dose. Couple finite eligible windows by intersecting the complete independent finite mask with them; the masks agree eventually almost surely and the tail probability is at most alpha times the discarded q mass. Bounded quotient weights and the positive fixed-scale normalizer pass the annealed masks in TV. Every fixed mask is evaluated with the same actual free deleted-domain kernel after the outer limit. The covariance functional is bounded by ||c||_1||d||_1 at that fixed scale, so its first and second mask moments pass. A finite-window annealed law need not be the exact marginal of the complete one, and no such claim is used.

## 8. Exact dose calibration, source budgets and growing windows

The square cavity estimate also gives 0<=rho_i(A)-rho<=C_beta sum_(j in A)G(i,j)^2. The actual annealed marginal hole probability at j is at most alpha q_j. Averaging the preceding finite-set bound therefore gives E_hat[rho_i(B minus i)-rho]<=C_beta alpha K_q(i). The rational conditional is Lipschitz in rho_i with coefficient at most alpha q_i, proving the marginal excess over the independent rho alpha probability is at most C_beta alpha squared q_i K_q(i).

Its complete conditional probability lies between the deterministic independent thresholds at rho alpha and alpha. Averaging over the unknown future flags gives the same bounds conditional on an exposed prefix. Fresh common uniforms at each prefix then construct the actual ordered coupling B0 subset Ba subset B1, with the endpoint masks independent and the middle mask annealed. This uses true prefix conditionals, not a full other-flags conditional inserted without averaging. Weighted mismatch expectation is at most C_beta alpha squared sum_i q_i ell_i K_q(i), and deletion telescoping gives DV20.

For nonnegative c,d the deleted covariance decreases as holes are added, so D_(rho alpha)-A_alpha is nonnegative. For real sources its ABSOLUTE value is bounded by the same estimate with |c|,|d|. This step needs no contraction assumption and holds at every fixed finite dose. It controls a weighted covariance error, not the total variation of the two full masks.

The Gaussian source envelope in MD22 is a real restriction, satisfied at each fixed R by its stated c_R,d_R arrays. Original-state potential domination and V_R comparable to R cubed lambda_R give

\[
\ell_R^* \le C\lambda_R/R^3,\qquad
\sum_i q_{R,i}\ell_{R,i}\le C,\qquad
\sum_i q_{R,i}\ell_{R,i}^2\le C\lambda_R/R^3 .
\]

These are DV24 with the source-envelope constants retained. For example the middle bound follows by multiplying the first by sum q comparable to R cubed/lambda_R; the last is at most ell_R^* times the middle. The arrays may have either sign, may coincide, and may have nonzero coefficients on the plane or at holes because zero extension and the contact cases were included.

Insert the NEW MD6 bound K_q<=C R^(-1/2) into DV's actual denominator and actual calibrated error. If C2 alpha R^(-1/2)<1, the true denominator is at least 1-C2 alpha R^(-1/2), so replacing it by this smaller positive value gives the stated upper bound. This proves MD23 with numerator C1 alpha lambda_R/R cubed. Independently, DV20 at every finite dose gives MD24's C1 alpha squared R^(-1/2), with its nonnegative sign for nonnegative sources. No graph, source normalization, observation law or cavity constant has been changed.

For A_R=o(R^(1/4)), the maximum calibrated error is C A_R squared R^(-1/2), which tends to zero. Its annealed variance denominator is eventually bounded below, and both separate dose-specific variances are bounded by C A_R lambda_R/R cubed<=C A_R/R, also tending to zero. More generally choose a fixed c with C2 c<1. For alpha<=c sqrt R the denominator is uniformly positive and the variances are at most C alpha/R. These are bounds on suprema of the individual variances; they do not bound the expectation of a supremum along a coupled dose process.

All of these stronger rates use the SAME original SQ list. DV's earlier first logarithmic shell estimate remains an all-real-scale statement, while its decay conclusion and the present log-free replacement use the specified SQ inputs. No all-real-scale upgrade has been made. Calibration at growing doses and variance concentration remain compatible with a positive common deterministic covariance mean. They do not resolve DV27?/PD19? or justify exchanging the large-dose and scale limits.

## 9. Exact reading ledger and final scope

For MD I newly read the complete six source bodies in the first six rows below and the stated EH excerpt in the seventh row. Complete reading is distinct from a new audit of every primary or ancestor proof cited inside those sources. Their cached whole strings were independently hashed and matched to the corresponding untruncated fixed-tree metadata; I did not repeat the author's broad source inventory or claim a new whole-repository search.

| Actual source and fresh reading scope | UTF-8 bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| Own QT main, all 374 LF | 24214 / 374 | 79a987113f69385d415e1429f2cf3e8f1be4fb0be5badd9f907be342e1a8e088 | edeec517af62002f83b4e71ca8fd41cb6abe7e49 |
| Own complete QT review, all 300 LF | 17048 / 300 | 72b78ff807691d09dc9bc13ca5411107a6935e164021d05543e5e0475b837170 | 32c17b3fdb83243626c72199f1e124f67a4e4678 |
| Own PC main, all 361 LF | 30510 / 361 | aa9061946e9218df7a695f12be6becd991dee6e328336cd09d0404ab87d994e6 | 976edf3ed315f4355ad877cbfa6b2fbf8605a3aa |
| Own complete PC review, all 76 LF | 16151 / 76 | 8d798b561c342656d4132c3ea7034e91a634b70f7173ebe29a61fdcdd478fac7 | 0888155b1aacfb72a57a6d0d451d24da2796446f |
| 3.3.3 DV main, all 344 LF | 24669 / 344 | 4076ec612f786f57abfbfe4570974b95aa140e0e7d78e7a854bdc007fe9061ca | 9449ed6acda3b817c8e9f01a33c257e10e9cea57 |
| 3.3.3 complete DV review, all 373 LF | 30403 / 373 | 15b4da87ed0360ec60606fa93b0f04de435fbcc6ce98d104fb862ca6b3ae801d | 680ebe0a24e90a90e9ffe1fb39b57365d0227785 |
| 3.3.2 EH main, only LF 1--135 of 235 | 22226 / 235 | 852536c99a5553436a3adb48a046d96752bf670e28d82b39692aeb239f5b2d2e | fcadb26f846610e5e80834f49844d4d065aa0119 |

Own QT/PC and EH match checkpoint dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa, tree eac6d49022d2d148ba8cfea6e1bade0cf8bce6c2. DV main and review match the late checkpoint d7ce0b949db860c7a5d6458c148b97fc6431edb0, tree 1062834541385ebb7c738796d3343805fbea5c05. In particular the exact published DV banners preserve the all-real first shell bound versus same-SQ rate distinction; both banners and the review's full discussion were read. The root named as a DV coauthor belongs to that peer unit's session; that role is not an additional independent vote by the present coordinator.

The entire 460-LF author source ledger at input/batch-16-plane-source-ledger.json was read: 26,159 bytes, SHA-256 86b35a91f41ee952657906576d1d6178caf2224e0173e6eaac2c0baf6efbd5eb. Its reports of reading PD, PS, CL, NT, JD and their various reviews belong to the AUTHOR, not to this reviewer. Their actual bodies were not newly read for MD and their open recovery budgets are not adopted as premises here. The whole EH/PG combined review had been read earlier in my separate FC intake; that history is not a new complete EH review.

The primary DSS statement check is explicitly bounded in §3. The full DSS induction, the entire QT spectral/MMS/SQ history, the complete AV/CA ancestry, and the CS/HG/EC channel antecedents were not freshly read in full for MD. The needed scalar gain was independently derived above, the exact half-jump hypotheses were checked, and DV's actual mask/countable-limit proof was reconstructed from its complete main and review. No critical mixing theorem or new exponent is imported.

The separate fusion16-md-review-sources.json records actual read ranges, exact hashes, fixed-tree matches, primary URL/version/scope and the reviewer role. The full reversible v1/v2 check is in fusion16-md-mechanical-binding.json. All checks were analytic or byte/identity checks using uv run; no numerical mathematical experiment, old calibration replay or simulation was performed. The original problem, ENTRY and root AGENTS were already fully read for this batch. AGENTS2 was not read. Only this new review and scratch provenance were written; MD, FC, CP, old frozen files, other units and navigation remain unchanged.

**Final PASS for exact MD v2 and MD1--MD24.** The logarithmic loss is removed from the specified SQ square-row interface, and deterministic small microscopic configurations decouple from the original complete plane observations in the stated windows. The exact single-spin scale-first gap is one. The credited vacancy corollaries retain the receiving-site influence, normalized partition law, original Gaussian envelope and exact rho calibration. None of these results proves macroscopic trace sufficiency, the residual mean zero-tail, a nonvanishing original Binder amplitude, the full pure-power field limit, all original moment/OS obligations or complete conformal covariance.
