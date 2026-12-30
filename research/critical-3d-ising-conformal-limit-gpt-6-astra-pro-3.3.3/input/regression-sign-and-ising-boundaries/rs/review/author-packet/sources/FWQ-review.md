# Complete nonauthor review of FWQ: full-target linear squares in finite source windows

Publication navigation: [FWQ batch report](../../../../../../output/continuation-full-predictor-window-moments-2026-10-09.md) · [reviewed main](../../../../../../work/full-target-linear-square-in-logarithmic-windows.md) · [four exact frozen originals](../../../../../full-predictor-window-intake/frozen-manuscripts.json). Only this navigation was added; frozen author/reviewer text and historical status remain unchanged.

Ising 3.3.3. Reviewer: retained_profile_continuation. 2026-10-09 UTC. Verdict: **PASS; mandatory mathematical corrections 0, mandatory scope/normalization/limit corrections 0.** This review independently reconstructs FWQ1–24 and every unnumbered claim at the stated original-law and conditional-SQ scope. It supplies one FWQ review and no new review vote on any ancestor.

The accepted new result pays the fourth moment of the difference between two actual linear predictors, and therefore upgrades the existing supported-target square approximation to the full-target square for quantitative finite windows. It does not make raw even information vanish. Neither existence of the stipulated defect-zero branch nor the original non-Gaussian conformal-limit goal is proved.

## 1. Exact objects, first exposure and independence

The sole new-proof author is review_native_initial_cost (NI). The root supplied the task and source/scope navigation, not a construction or repair. The frozen main is blob 4ed3d4fdf67a2f17d864eb5d7be48b3ea7753f7e, 17,454 UTF-8 bytes / 256 LF, SHA256 eabd64355a6ef46a5a64322d1c9fcfafaf0ed05a8e5a14af6f67eb57df38840e. Its source-and-freeze.json is blob 69b6eb6b45d56c8232f6682dc0a414d0dc2bb69d, 24,413 bytes / 537 LF, SHA256 18871a37fac4373810bf01a3264f5eb8be14097f18a745fb81ba7116a2fe17d9. Both exact strings were fetched and independently hashed; both were read completely. No author object was edited.

The author pair was reported completely frozen at 06:33:52 UTC. My first actual fetch/new-proof access interval was 06:36:40–06:36:41 UTC. Before that I had the problem topic but no FWQ construction, draft, or proof input. I supplied no author repair. The historical roles are not erased: I authored WTC and PAT, coauthored PFT/UT/CS, and have earlier independent-review roles in related work including IFP. NI authored IFP and earlier reviewed UT/WTC/CS/SWQ. My old NLC/OC authorship concerns a different experiment and is not an FWQ premise.

Immediately preceding this task I had discussed an exploratory FKG/quotient comparison. Root correctly distinguished an original-output-averaged energy comparison from an unsupported per-output global-defect assertion. I accepted that correction. The exploratory statement was not frozen or supplied as an FWQ proof input, and neither its per-output wording nor the quotient experiment is used in this review. Thus independence here means no contribution to the new FWQ proof, not absence of all prior research in the area.

New full source reads in this review are NQ241, its complete review138, NC207, its complete review127, and WTC188: 901 LF. Selected fresh reads are UT1–95 and AE19–155: 232 LF. Exact immutable paths and four identities are in the companion metadata. NQ/NC proof and complete-review claims were checked from their bodies, not inferred from their PASS labels. My old UT/WTC/PAT authorship is not an independent certification of those ancestors. Deeper current/SQ/PAT/IFP ancestry is retained through these precisely identified inputs, not represented as freshly audited in full.

The official [DSS arXiv v3](https://arxiv.org/html/2107.09243v3), version dated 28 March 2022, was freshly opened. The substantive selected scope is its finite setup, Theorem 1.1/Corollary 1.3 statement at rendered lines 24–84 and the two Corollary 1.3 derivations at 263–286. I did not newly audit the entire finite induction or the whole paper. The HTML renderer's other date is not treated as a version change. Metadata stores URL/version/tool refs/ranges and a short paraphrase, not the retrieved paper text.

## 2. One original law and the two projections: FWQ1–5

All new estimates refer to the original critical zero-field nearest-neighbor cubic free state, with fixed finite beta_c. At fixed real R, the full Gaussian source is absolutely summable, hence X is bounded. Original w, lambda, V and q=w/lambda remain fixed when either target or observer is truncated. With S=sqrt(q)sigma and u=sqrt(lambda w), X=u·S and K=Cov(S).

The inherited positive convolution/Schur calibration is the original spin kernel, not G squared:
\[
0\preceq K\preceq I,\qquad
\lambda\sum w^2\le V\le\lambda W,\qquad
1\le\ell_R=\lambda W/V\le\ell_*.
\]
The all-real numerical bound on W/sum w² follows from ordinary lattice Gaussian sums; sum w² is bounded below by cR³. This yields V>=c lambda R³. The fixed critical infrared estimate used later is explicitly the one recorded in UT1. FWQ adds no new infrared input and does not extend an SQ conclusion to all radii.

For the actual finite output Z=sqrt(t)S_I+N_I, its covariance is I+tK_I. Its target covariance is sqrt(t)K_Iu_I for X_I and sqrt(t)Pi_IKu for X. Solving the coercive normal equations gives exactly FWQ4, including the external sqrt(t). The inverse has norm at most one. These are two projections in the same actual spin/noise L² space. There is no inverse of K, no replacement Gaussian spin field, and no equality of the two source covariance vectors.

Both targets are centered and their variances are at most V by positivity. The projection difference is centered. H_I, Theta_I and eta_I are deterministic and observer-dependent, while c_beta depends only on the fixed model. Empty I is treated separately and never requires a row maximum over an empty set. All moments are normalized by the original V, not by a possibly small supported-source variance.

## 3. Covariance floor and signed exponential bound: FWQ12–15

For a finite free cubic box, condition on every odd spin. There are no edges within the even parity class, so its spins are conditionally independent. Every local field has magnitude at most 6 beta_c, including at the free boundary. Conditional variances are at least nu_beta=sech²(6 beta_c). The conditional odd part of a·sigma is deterministic. Total variance therefore gives Var(a·sigma)>=nu_beta sum_even a_i². Interchanging parities gives the odd analogue. The maximum of the two lower bounds is at least their half-sum, proving the covariance floor with c_beta=nu_beta/2.

For any fixed finite coefficient support, the free-box covariance matrices converge to the original critical covariance. The floor survives that limit. There is no need to assert conditional independence for an infinite checkerboard specification. This is a lower bound on the original covariance of finite linear spin functions, not a Gibbs spectral-gap theorem, a posterior covariance floor at arbitrary fields, or an inverse-covariance sign claim.

DSS Corollary 1.3, together with FKG, supplies entrywise nonnegative tilted covariances bounded by their zero-field counterparts on each finite graph. For signed coefficients a, taking absolute coefficients before comparison gives
\[
f''(s)=\operatorname{Var}_{sa}(a\cdot\sigma)
 \le |a|^{\mathsf T}G_I|a|,\qquad f(0)=f'(0)=0.
\]
Integrating for positive or negative s proves the stated exponential proxy. Passing finite boxes at fixed support proves the original-state version. It would be unjustified to replace this proxy by a^T G_I a; FWQ does not do so.

For a symmetric nonnegative G_I, summing 2|a_i a_j|<=a_i²+a_j² gives |a|^T G_I|a|<=H_I||a||². Combining this upper bound with the original covariance floor proves FWQ14. The two estimates have compatible scope: the lower bound is needed only for the original zero-field signal variance.

For I contained in Lambda_L, I-i is contained in Lambda_{2L}. A sup-norm shell at integer radius n contains O((n+1)²) sites; the infrared summand is at most C/(n+1). Summing through floor(2L) proves H_I<=C(1+L²). Since c_beta is a positive fixed constant and Theta>=1, the displayed Theta log(e Theta) bound follows with log(2+L), including bounded L. This verifies exactly where finite spatial containment enters; an infinite observer is not silently assigned a finite row cost.

## 4. The variance-sensitive fourth moment: FWQ16–19

Let a centered D have variance v and a subGaussian proxy B=Theta v, Theta>=1. When v=0 the desired fourth moment is zero. Otherwise choose A²=2B log(2Theta). For |x|<=A, x⁴<=A²x²; for |x|>A, the excess formulation x⁴<=A²x²+(x⁴-A⁴)_+ also holds. Chernoff gives P(|D|>x)<=2exp(-x²/(2B)). Hence
\[
ED^4\le A^2v+8\int_A^\infty x^3e^{-x^2/(2B)}\,dx
 =A^2v+8B(A^2+2B)e^{-A^2/(2B)}.
\]
Since exp(-A²/(2B))=1/(2Theta), this equals 5A²v+8Bv. The remaining scalar coefficient is 10log(2Theta)+8, which is at most 16log(eTheta) for every Theta>=1. Thus the precise constant in FWQ16 is valid. Using only the proxy would produce a Theta² cost; the variance term is actually used and improves it to Theta log(eTheta).

Linearity of one orthogonal projection gives D=Lfull-Lin=P_lin X_o, so v<=r_I V. Writing d=bfull-bin yields exactly
\[
D=t\sum_{i\in I}\sqrt{q_i}d_i\sigma_i
       +\sqrt t\sum_{i\in I}d_iN_i.
\]
The coefficients are deterministic even though the outputs are random. Original spins and noises are independent, giving v=Var(a·sigma)+||c||² with the coefficients in FWQ18. The signed-signal proxy and the Gaussian noise proxy multiply. Because Theta_I>=1, their sum is at most Theta_I v. The moment lemma therefore gives
\[
ED^4/V^2\le16\Theta_I\log(e\Theta_I)(v/V)^2
 \le16\Theta_I\log(e\Theta_I)r_I^2.
\]
This is uniform over every finite strength without a strength-dependent spectral inversion. Zero strength, empty I and r_I=0 are covered by D=0, so none of the proof divides by a zero quantity. This proves FWQ6 rather than assuming an L⁴ contraction of linear projection.

## 5. From two linear predictors to their centered squares: FWQ20–21 and FWQ7

For the supported predictor, the correct signed-spin proxy implies the S_I signal proxy ||b||² because |b|^T K_I|b|<=||b||². Signal/noise independence gives t(t+1)||bin||². Spectral calculus applied to bin=(I+tK_I)^(-1)K_Iu_I gives the multiplier
\[
\frac{t(t+1)k^2}{(1+tk)^2}\le1,\qquad 0\le k\le1,
\]
since the denominator minus the numerator is 1+tk(2-k). Thus its proxy is at most ||u_I||²<=ell_* V. This is the actual NQ13/AE mechanism with the supported vector K_Iu_I; it is not incorrectly reapplied to Pi_IKu.

A centered variable with proxy B has fourth moment at most 16B² by direct Gaussian-tail integration. Hence E(Lin)^4<=16ell_*²V². The difference of the two centered squares is the centered version of 2Lin D+D². Centering contracts L², and
\[
(2LD+D^2)^2\le8L^2D^2+2D^4.
\]
Hölder, followed by the two proved fourth moments, yields exactly 32ell_*sqrt(eta_I)+2eta_I after division by V². No sixth moment for Lfull is asserted or required.

This pays the explicit NQ26 remainder. NQ already allowed replacing the scalar explained variance in its energy conclusion; FWQ's addition is the replacement of the actual random square, which requires and now receives this higher-moment estimate.

## 6. The inherited NQ input and the conditional uniform conclusion: FWQ8–11

I read NQ and its complete review in full, as well as NC and its complete review. NQ6/NQ18 gives precisely the supported-square approximation used in FWQ8, for every prescribed epsilon_R tending to zero, with original normalization and deterministic observers. Its proof uses UT4 for supported-target nonlinear-minus-linear energy at bounded strengths, the actual supported unbiased estimator at large strengths, actual sixth moments, NC's same-record centered covariance bound, and the positive omitted-source fourth moment. It does not make the full-target random-square upgrade that FWQ is proving.

The selected UT statement permits jointly varying deterministic signed target envelopes and bounded diagonal observer multipliers. Its source and original q are unchanged. The finite-window subclass needed here lies within that class. NC's compact/tail argument takes the original SQ branch limit at fixed T before T tends to infinity. Consequently FWQ8 carries the original stipulated UT/PAT/NC defect-zero SQ hypothesis, not a new selector or an assertion of existence.

By the infrared row-sum estimate eta_I<=C_beta r_I²(1+L²)log(2+L). For the stated family r_I<=epsilon_R and I subset Lambda_{L_R}, the same deterministic bound is zeta_R. Applying ||A+B||²<=2||A||²+2||B||² to the NQ residual and the centered-square difference proves
\[
2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R.
\]
These factors are correct. If both required deterministic quantities vanish, the supremum of the individual expected errors tends to zero. The convention for an empty admissible family avoids a spurious existence assumption.

The result allows arbitrary deterministic finite t_R along the specified branch because the estimates hold uniformly for all finite t. It does not exchange expectation with a pathwise time supremum, construct an infinite-strength output, allow output-selected windows, or apply a finite-window row estimate to arbitrary countable observers. Only the inherited NQ input includes countable observers; the new conclusion explicitly restricts to the finite subclass.

## 7. Discrete Gaussian tails, floor and the explicit windows: FWQ22–24

For real L>=1, m=floor L is an integer at least one and {|n|>L} means |n|>=m+1. Monotonicity of exp(-x²/(2R²)) gives the two-sided tail bound by twice its integral from m. On x>=m, 1<=x/m; integrating x exp(-x²/(2R²)) gives the stated 2R²/m Mills bound. The complete one-dimensional sum is at most 1+sqrt(2pi)R.

The complement of the three-dimensional cube is a union of three coordinate tail events. Summing with a union bound and the two remaining complete sums yields at most C R⁴/m exp(-m²/(2R²)) for R>=1. No independence of spins is involved; this is only a deterministic coefficient sum. Positivity and G*w<=lambda then give EX_o²<=lambda sum_out w. Dividing by the original V>=c lambda R³ proves the second bound in FWQ23.

Write A_R=sqrt((2+zeta)log R) and L_R=RA_R. Since 0<=L_R-m<1,
\[
m^2/(2R^2)=A_R^2/2+O(A_R/R+R^{-2}).
\]
For fixed positive zeta, the correction is bounded for R>=2 and tends to zero. For all sufficiently large R, m/R>=A_R/2. Substitution yields r<=C_zeta R^(-1-zeta/2)/sqrt(log R). Also (1+L_R²)log(2+L_R)<=C_zeta R²(log R)² for large R. Multiplying by the squared r bound proves eta<=C_beta,zeta R^(-zeta)log R. The finite remaining range can be absorbed into constants.

Thus the displayed family really satisfies the quantitative criterion. Its pointwise coefficient estimates hold at all real radii; the posterior limit still holds only on the unchanged specified SQ branch. No defect-rate/window-rate relationship is introduced. The coefficient 2+zeta is only sufficient, and no necessity or sharp-threshold statement is made.

## 8. Free-state passage, source restoration and remaining boundaries

The covariance floor and signed-field inequalities start in genuine finite free boxes at fixed finite coefficient support. Their constants depend only on the fixed coupling and support's row sum after passage. Local free-state convergence gives the original limiting inequalities. Finite tilted expectations converge by reweighting the fixed finite marginal; no arbitrary infinite field or false free-induced marginal on I is invoked.

At fixed R the source has a deterministic summable tail, so restoring it gives uniform-in-spin convergence and every required finite moment and source covariance. Original q, lambda and V are retained rather than recomputed during a cutoff. The finite observation covariance stays coercive; its inverse norm bound and normal equations justify convergence of both actual predictors at fixed I,t. Their finite Gaussian mixtures and moment bounds also justify the elementary projections. Alternatively FWQ17 is directly an orthogonal-projection identity in the completed original state.

These constructions precede the scale limit. Uniformity over deterministic finite I and finite t follows from common displayed estimates, not from an unjustified simultaneous outer-volume/scale passage. Repeated physical spin labels, including diagonal G_ii=1, remain inside the actual moment formulas. No current-source exclusion or distinct-label approximation is used.

The new criterion is stronger than r_I tending to zero alone. General unbounded observers with only that condition remain outside the proved fourth-moment bound. Hard pins, native transcripts, microscopic natural planes, adaptive windows and quotient records are absent from the theorem. There is no native-information floor, positive Binder amplitude, pure-power normalization, uniqueness across meshes, or conformal limit here. The approximation can retain nonzero raw-even energy through its centered linear square.

## 9. Attribution, execution and final decision

NQ owns the supported-target-square theorem and the precise missing full-predictor moment interface; NC owns its centered conditional-variance input. AE supplies the complete-bulk spectral moment mechanism, UT the deterministic target/mask input, and WTC the positive omitted-source variance estimate and related all-strength tensor scope. Those earlier roles are credited without adding new ancestor review votes. FWQ's added combination is the checkerboard covariance floor, finite spatial row cost, variance-sensitive tail integration and application to the actual projection difference.

The elementary floor and scalar moment lemma are checked here directly and carry no claim of broad bibliographic priority. SWQ, CS and the author's annular comparison are provenance/overlap mentions, not additional proof premises in my audit. I have not represented their entire contents as fresh reads. The author's exploratory inverse-covariance searches do not supply an adopted sign theorem.

No mathematical program, numerical enumeration, simulation, received helper, shell, or filesystem was executed in this review. Only self-authored administrative identity computations and exact remote retrieval/storage are used. The two frozen author strings remain unchanged. The new reviewer pair is prepared independently and must be completely re-fetched and matched before final handoff; its own terminal identities are reported separately, avoiding recursive self-hashes.

**Final decision: PASS, zero mandatory corrections.** Accept every FWQ1–24 and unnumbered claim at its explicit fixed-coupling, actual-law, quantitative-finite-window and conditional-SQ scope. This is one new independent nonauthor FWQ review, not a second vote on any ancestor and not a solution of the original problem.
