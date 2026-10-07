# Root reconstruction of the source dissipation and deletion batch

Research batch 19, 2026-10-07. Unit: Ising 3.3.2. The previous batch is published at `91c43611e02727505384054bbc1d41f7e1c51496`, on top of concurrent 3.3.3 commit `4a7eb47e3617168dc00c4e2498d2d0b64eee5a16`. This review records root's analytical reconstruction of the new main manuscripts. Independent peer reviews and exact artifact identities are separate evidence. The original fixed-power, full-sequence, non-Gaussian conformal-limit proposition remains open.

## 1. Reading and adoption scope

Root read the complete new [lattice dissipation](lattice-deficit-dissipation.md), [source-weighted overlap comparison](source-weighted-overlap-boundary.md), and [true-deletion horizon](true-deletion-horizon.md) manuscripts, including the later explicitly identified additions. The first two were independently authored by different branches. The deletion and dissipation manuscripts also received complete third-branch reviews. Root independently reconstructed the algebra below rather than treating those review decisions as proof.

The full pinned `3.3.4/work/critical-deficit.md` overlap-domain argument and `3.3.1/work/fixed-dilation-boundary-obstruction.md` were read and checked by root for the overlap adoption. Both are at starting main `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`; their blobs are respectively `fdc3e22b4d135bb8796917258e0f8cd6c9df0bc4` and `a15204b0c2d0a716c2b4483eaa3aec4c3701cac2`. Root also read the complete `-2/msg/annealed-defect-deletion.md`, blob `be85bd3cfddb178eba4159f32a548f4b1445fdb7`, and reconstructed its component-activity cancellation.

For the dissipation chain, root reread UC1–UC15, including the complete UC11 positive-envelope proof and UC13 Gaussian convolution proof; the new finite-tilt manuscript; the prior PR20–PR31 scalar response; the central signed/continuous-center energy chain; and the specific AP1–AP8 two-pin residual statements and finite decomposition. This does not claim a fresh full rereading of every historical dependency in the 700-line pinning manuscript. The complete own-unit fourth-cumulant Hessian and two-pin Loewner calculation was reconstructed in batch 18.

Primary sources freshly checked for the used claims are:

* Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), finite Corollary 1.3 and its Theorem 1.1/Lemma 2.1 proof. This supplies the scalar arbitrary-field comparison used by the separate own-unit Loewner deduction.
* Aizenman–Duminil-Copin–Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Corollaries 1.4–1.5 and Appendix B, Proposition B.1. The latter explicitly applies on a general locally summable ferromagnetic graph, which is needed for a realized color domain. It supplies uniqueness from vanishing plus magnetization, with no critical one-arm rate.
* Srivastava–Szegedy, [arXiv:1407.5991v1](https://arxiv.org/html/1407.5991v1), Theorem 2 and Lemma 3; and Newman, [CMP 41 (1975), Theorem 1 and Proposition 2](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). The source theorem permits zero/nonnegative source coefficients; bounded-source, paired Hadamard factorization and local uniform free-volume convergence give the scalar product actually used here. The possible Gaussian factor is retained under normalized limits. No mixed higher-cumulant sign is imported from a conjecture in that paper.

The source index records file identities and these reading boundaries. Other units were read-only throughout.

## 2. Complete log-MGF deficit: Hessian and integer translations

Let F(h)=⟨h,Gh⟩/2−log E₀exp(M_h), for nonnegative summable h. A fixed source makes the spin sum bounded, so direct differentiation gives

\[
D^2F(h)[r,r]=\operatorname{Var}_0(M_r)-\operatorname{Var}_h(M_r),
\]

for every signed summable r. The imported positive-field Loewner comparison is exactly the sign needed to make this Hessian nonnegative. Convexity is asserted only on the positive source cone. The zero value and zero derivative at h=0 prove F≥0 on that cone.

For a probability mixture of integer translations, stationarity makes each translated value equal to F(h), and Jensen gives F(p*h)≤F(h). A countable mixture is passed by assigning its omitted tail mass to the identity translation, then using ℓ¹ continuity. The state is unchanged. This is a contraction of deterministic source profiles, with their actual raw variance retained.

The dissipative identity has one potentially consequential factor. For the Bregman remainder B(k,h), translation invariance gives

\[
B(\tau_{-e}h,h)=B(h,\tau_eh).
\]

Adding it to B(τ_eh,h) produces

\[
\int_0^1D^2F((1-t)h+t\tau_eh)
[\tau_eh-h,\tau_eh-h],dt.
\]

The two one-sided Taylor weights combine to weight one. There is no extra factor two. With Δ_d=Σ_i(τ_i+τ_{−i}−2I), the resulting nonnegative dissipation is exactly the manuscript's 𝒟(h), and DF(h)[Δ_dh]=−𝒟(h). The bounded ℓ¹ generator then gives the exact heat-source identity dF(e^(sΔ_d)h)/ds=−𝒟(e^(sΔ_d)h).

The positive interpolating fields and signed tested differences are legitimate distinct quantifiers. No finite free box is assumed stationary in taking the covariance-comparison limit.

## 3. Normalization, the actual Gaussian residual and all powers of its error

For g_s=e^(sΔ_d)g₀, stationary covariance gives

\[
\langle g,G\Delta_dg\rangle=-\sum_i\operatorname{Var}_0(M_{\tau_i g-g}).
\]

Differentiating f_s=g_s/√v_s therefore adds λ_sf_s, with λ_s=−(1/2)∂_s log v_s≥0. For H_s(z)=z²/2−log Eexp(zM_f), and D_s(z)=z²−z∂_z log Eexp(zM_f), the exact normalized equation is

\[
\partial_sH_s(z)=\lambda_sD_s(z)-\mathscr D(|z|f_s).
\]

Both displayed main terms are nonnegative before the subtraction. Raw source convexity cannot discard the first term.

For the original sampled Gaussian f_N=b_N exp(−|x|²/(2N²)), root checked the exact decomposition

\[
\partial_{\log N}f_N=N^2\Delta_df_N+\lambda_Nf_N+r_N,
\qquad \langle f_N,Gr_N\rangle=0.
\]

Set E_N=N²(Δ_c−Δ_d)f_N. The required scalar subtraction is r_N=E_N−⟨f_N,GE_N⟩f_N, and λ_N=c_N+⟨f_N,GE_N⟩. These signs follow by differentiating the original variance one, not by choosing a new normalization.

The Taylor remainder of the centered lattice difference has coefficient 1/6 multiplying the sum of the two fourth-derivative integrals. A constant fourth derivative gives the familiar 1/12 coefficient. For Gaussian derivatives, this yields |E_N|+|r_N|≤C N^(−2)b_Nw_(αN), for any fixed 1<α<√2. The width must be strictly below √2 to justify the endpoint score domain:

\[
w_{\alpha N}^2/w_N=w_{\beta N},
\qquad \beta^2=\alpha^2/(2-\alpha^2).
\]

The actual Fourier transform of a sampled Gaussian is a positive alias sum; termwise comparison gives ŵ_(βN)≤β³ŵ_N. Its square integrated against the stationary positive covariance spectral measure gives V_(βN)≤β⁶V_N. This proves ‖r_N/f_N‖_(L²(ν_N))≤CN^(−2), and legitimizes the new endpoint pairing.

The full error is ε_N(z)=z²⟨r_N/f_N,A_(N,|z|)1⟩. UC11 is applied with positive tilt source f_N and signed test source **N²r_N**, both dominated by a fixed multiple of b_Nw_(√2N). UC13 retains that multiple to fourth power and bounds its raw fourth defect by CB_N. Thus the residual covariance loss is CN^(−4)t²B_N; its average is CN^(−4)z²B_N. Positive-form Cauchy–Schwarz multiplies this by q_N(z)≤z²B_N/6 and by the external z⁴. Taking a square root gives

\[
|\epsilon_N(z)|\le C N^{-2}|z|^4B_N.
\]

Every scale and real tilt in this bound is actual. The diagonal fourth defect is strictly positive at each finite scale, so the error divided by |z|⁴B_N has logarithmic integral at most C/(2N₀²). No positive limiting Binder anchor is used.

The Lee–Yang scalar terms x−log(1+x) and 2x²/(1+x) further give 2H≤D≤4H and H≥Bz⁴/[24(1+z²√(B/12))]. Root checked the two elementary differences and the constant 24 directly. This makes the error in ∂log H logarithmically integrable, uniformly on 0<|z|≤Z. The difference of the two main ratios still has no such bound.

This is a new exact integer-translation source representation. The older continuous-center Gaussian balance, normalization compensation, and absolute exponentially small remainder were already proved. The older remainder was also relatively integrable once its retained Binder lower bound was used; no false earlier gap is created to motivate the new representation.

## 4. Original-source weighting of the actual overlap domain

The overlap law is the marginal of **two independent original-temperature critical replicas**. On a finite graph its set weight is Z_(2β)(S)Z_(2β)(Sᶜ)/Z_β². The source proof's vertex-insertion expansion proves set log-supermodularity. Pinning exterior overlaps to plus, then increasing only plus-color exterior tree couplings, creates the exact original plus-state reference. Increasing couplings of both colors would change this reference and is not used.

The actual active-boundary doubled-domain response is bounded by that reference response. Monotone bracketing gives the unweighted bound E_ν D_(B,W)^±≤Σ_Wm_B^+(x). Critical magnetization continuity, countability over sites and the general-graph extremal-state squeeze prove uniqueness on almost every realized color domain. That uniqueness is what identifies the full-overlap conditional law as the product of the two zero-field domain laws; finite DLR alone would leave a phase-selection issue.

For the original variance-one X, the source-square overlap density is ρ₂=E[X²|η]. Conditional Jensen and the actual Wick moments give ‖ρ₂‖_p≤2p. For 0≤F≤1 and ε=E_νF,

\[
E_{\nu_2}F\le2p\epsilon^{1-1/p}.
\]

Choosing p=max(2,⌈log(e/ε)⌉) proves the stated 4e ε log(e/ε) bound. It remains uniform over arbitrary support and source scale. The complete density normalizer is the original variance one.

The one-color variance weight is normalized by a factor **two**. With U_±=(X±X′)/√2, exact independent even-moment expansion gives

\[
E U_\pm^{2p}
\le2^{-p}\sum_{j=0}^p\binom{2p}{2j}
(2j-1)!!(2p-2j-1)!!=(2p-1)!!.
\]

This separately proves the needed moment inequality; a pointwise sub-Gaussian MGF bound would not by itself imply coefficientwise moment domination. Given the overlap, E[U_±²|η]=2Var_(S±,2β)(Σf_xs_x), using zero conditional means from the unique symmetric state. Its expectation is one, exactly as required.

For the endpoint-averaged complete odd Taylor weight, the probability density is E[X sinh(zX)|η]/M′(z), with M′(z)≥z. Its pointwise majorant X²exp(Z|X|), followed by conditional Jensen and Cauchy–Schwarz, gives

\[
\|\rho_z^{\rm odd}\|_p\le4\sqrt2\,p e^{pZ^2}.
\]

The chosen integer p in the manuscript gives the explicit ε log(e/ε) exp(2Z√log(e/ε)) envelope. Root checked both bounds on p and every outside constant. The density includes all repeated source occurrences and every factorial. It is an averaged spin/overlap density, with no claimed equality to a fixed-root ghost-current experiment.

For the actual one-replica real tilt, conditional simultaneous spin flip turns exp(zX) into cosh(zX) inside the overlap conditional expectation. Differentiating its original quotient yields exactly

\[
\partial_zE_{\nu_z^{\rm tilt}}F
=\frac{M'(z)}{M(z)}
(E_{\nu_z^{\rm odd}}F-E_{\nu_z^{\rm tilt}}F).
\]

No endpoint denominator or random-domain variance is substituted. Absolute continuity preserves the probability-one zero-field domain-uniqueness event, but it does not identify field-tilted internal domain kernels with the original zero-field kernels.

## 5. Boundary coupling and its exact scale limitation

For finite-support f≥0, the two-color monotone bracket gives E|X−X_B|≤4Σf_xm_B^+(x) at the original normalization. The reconstructed finite law is the original-overlap mixture of free doubled-domain kernels. It is not identified with an original-temperature free Ising law on B. Nonnegative even source expansions preserve the ordinary sub-Gaussian bound for this mixture.

Qualitative critical continuity permits the explicitly defined least-radius buffer which makes the error target e^(−N²), but supplies no effective radius rate. Root checked that the source-square and complete odd transfer costs remain summable for that choice. Arbitrarily accurate finite approximations to each marginal do not compare two different scale marginals.

The fixed-dilation obstruction was checked separately. It uses two no-edge-separated domains to prove G((2R+2)e₁)≤m_(ΛR)^+(0)², followed by an exact positive-source variance row bound. Critical bubble divergence and MMS force unbounded χ_r/r^a for a<3/2. Successive record scales and the floors N=⌊m/[8(L+1)]⌋ yield the stated positive limsup for the sufficient boundary-mean criterion. This does **not** lower-bound the actual boundary coupling error. The ordered limit with L sent to infinity afterward remains distinct.

The Gaussian tail examples in the source-weighting manuscript only delimit what normalized moment information and an arbitrary error statistic can imply. They are not Ising overlap counterexamples. The hypothetical one-arm power estimate in its conditional buffer section is not adopted as a theorem.

## 6. True history: lower loss and source-uniform sharpness

The exact occupancy identity is Q_(w,A)(x∈K)=F_A(x)²/V_A, for the complete sourced-plus-vacuum positive-support component. Repeated marks are retained. Deterministic GKS gives V_A−V_(A\K)≥Σ_(x∈K)w_xF_A(x). Taking this actual expectation and applying Jensen with weights w/W gives expected one-step loss at least V_A²/W_A².

With v_j=EV_j and the original W fixed, v_(j+1)≤v_j−v_j²/W². Its reciprocal recursion gives EV_m≤V/(1+mγ), γ=V/W². The pointwise potential recurrence similarly gives the stated square-root survival denominator. Zero variance is handled by absorption before any inverse is taken.

For the stopping result, the expected squared source-mass drop is at least V_j. Therefore W_j²+Σ_(i<j)V_i is a nonnegative supermartingale. Stopping at τ_a∧m and using V_i>(1−a)V before τ_a gives Eτ_a≤1/[(1−a)γ]. No invalid replacement of EΣ_(j<τ)D_j by D₀Eτ is used.

The sparse-source example remains in the same βc cubic model. Choose n source sites with pair correlations at most ε_n=n^(−6). GKS bounds every induced remainder. Exact occupancy then makes the chance of removing two or more source sites at one step at most 3kε_n, so a conditional union bound controls the full n-step loss profile. The repeated-label expansion

\[
EM^4=3n^2-2n+(12n-16)S_2+24S_4
\]

is exact. Wick/GKS bound the off-diagonal terms and give δ_n=1/n+O(n^(−6)). The genuine variance-loss profile converges to j/n at times j≈tn. This proves the order mδ→0 is sharp uniformly over arbitrary nonnegative sources, without changing the lattice state. These increasingly separated spikes are not one fixed smooth macroscopic test profile.

For the original Gaussian source, the finite-experiment inequalities are passed at fixed N and a fixed finite history by compactness of the normalized statistic vector in [0,1]^(m+1). Initial W,V,D converge under source truncation by the deterministic ℓ¹ tail. Only afterward do the scale and chosen finite horizon grow. This preserves the inequalities without pretending that an infinite random-domain history has been uniquely constructed.

The stronger candidate E[D_(A\K)/V_(A\K)]≤D_A/V_A is explicitly **unproved**. Root checked its exact global activity symmetrization, the extinction term and the factor 1/2. In the weak-edge-plus-isolated-spin example, a(S)=5/11, b(S)=49/11, c(S)=49/5, and the exhibited summand is exactly −8/33. This refutes only a termwise ordering proof, not the candidate's total sum. Even the candidate would improve only the factor in the existing mδ horizon and would not resolve its source-scale obstruction.

### 6.1 The response with both endpoints surviving

Root also read and reconstructed the complete added H28–H35. For the actual sampled component K and its remainder B=A\K, decompose the variance loss into J_A(K), the sum of the original covariance pairs with at least one deleted endpoint, and

\[
C_A(K)=\sum_{x,y\in B}w_xw_y[G_A(x,y)-G_B(x,y)]\ge0.
\]

Let Γ_A=E_Q C_A(K)/V_A and s_A=Σ_xw_xF_A(x)³/V_A². Since J_A lies between Σ_KwF and twice that quantity, exact occupancy gives

\[
s_A\le\delta_A-\Gamma_A\le2s_A.
\]

The denominator is V_A²Z_A² in the complete activity sum: one V_A comes from the original pair-source experiment and the other from the relative response. The current law has not been replaced by an augmented independent-cluster experiment. The positive row-survival response R_A satisfies δ_A=s_A+R_A. Its single-pin cubic identity is already contained in `review-cycle-cut-contact.md`, Section 4; the new fact is its identification with this actual deletion response, not the old pinned-GHS algebra.

For the original Gaussian source, the positive lattice-Gaussian Fourier transform and covariance spectral measure give F_N(x)≤F_N(0)≤Cχ_N. With V_N≥cN³χ_N this yields s_N≤Cχ_N/N³≤C/N and hence

\[
0\le\delta_N-\Gamma_N\le C/N.
\]

The fixed-N, fixed-history compactness passage adds the bounded statistic C_A(K)/V_A to the finite vector. Every subsequential scalar response obeys the displayed estimate. It is not a claim of a unique infinite Gaussian deletion history; the possible scalar ambiguity is itself at most the displayed error. At a stopped actual remainder with V_A≥(1−a)V_N, GKS gives the same bound with Cγ_N/(1−a). Finite thresholds are passed with slack before taking the fixed threshold limit.

The relative integrability of (δ_N−Γ_N)/δ_N, for measurable selections or using their common integrable majorant, is an explicit reuse of the old AP5–AP6 projection estimate, because B_N=2δ_N and P_N is comparable to χ_N/N³. It supplies no new lower bound on Γ_N. Establishing a scale-uniform positive surviving-pair covariance response remains the substantive missing non-Gaussian input.

## 7. Original obligations and the first missing sign

The new dissipation formula leaves

\[
\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)
\]

as the original Gaussian macroscopic response, up to the proved integrable error. Its sign is exactly the sign problem in z²⟨a_N,A_(N,z)1⟩. Spatial reflections make both the radial score and this response even; they do not order them radially. Positive semidefiniteness controls a quadratic form, not the sign of this centered mixed pairing.

For pointwise domination at every N and all sufficiently small tilts, or an error controlled uniformly on the common z⁴ scale, the fourth-order test requires d_N≥c_NB_N/3 modulo the stated controlled error. This necessary Taylor test is not inferred from a separately integrable error for each fixed z; that inference would require uniformity as z tends to zero. The old two-pin decomposition isolates the surviving R_N/B_N; its positivity, upper bounds and positive long-time mean do not prove this pointwise threshold or a signed Cauchy primitive. The new finite-tilt centered lower covariance bound also bounds dissipation from above, so it does not supply the missing lower bound. The complete [sign-gap analysis](gaussian-dissipation-sign-gap.md) and its [independent review](review-gaussian-dissipation-sign-gap.md) state these distinct quantifiers.

These are explicit mathematical limitations, not counterexamples to the fixed Gaussian path. Even a Gaussian scalar convergence theorem would leave a determining positive source family, mixed Schwartz cylinders, the independent pure-power amplitude, a positive non-Gaussian witness and the special conformal hierarchy to establish. The first variance requirement is still convergence of log V_N−(6−2Δσ)log N for one proved Δσ and a finite nonzero amplitude. Nothing in this batch identifies that exponent or amplitude.

## 8. Concurrent odd-source input and the complete Taylor consequence

Root read the full 607-line 3.3.3 proof `growing-odd-source-factorization.md` at commit `4a7eb47e3617168dc00c4e2498d2d0b64eee5a16`, blob `2268ef099a200e597928b4e40fbc6f11e1f01a4e`, and the complete new [transfer manuscript](complete-taylor-source-transport.md). The independent input auditor also read its full quadratic exterior and regular-annulus predecessors. Root's review reconstructs the finite reflected specialization, odd inverse tilt, marked-partition exception, common annular mixture and exponent budgets; it does not claim a fresh full root rereading of every ancestral proof.

The source-rooted folded event has unnormalized mass Z_(b,θa), with coefficient one. The original first-face hit is a subset of that folded event. Passing each fixed face cylinder through its symmetric free exhaustion before summing gives G_ab P(C_a exits Λ_S)≤C/S. Dividing once by the short-source correlation and retaining the quadratic comparison's second inverse correlation gives H⁴/S. With regular annuli available for γ>3/2, the interval γd<e<1/4 yields the improved exterior root range ν<1/6. The prior H⁵/S and ν<1/10 are superseded for this exact rooted input.

For the odd mixture, Ω_x h_W λ_x is a positive submeasure of ν_x with lost mass E[M_W/ĤK_W]. Normalizing costs at most k. The oscillation 1−1/k of the common inverse tilt gives exactly k(k−1) in the Ω difference. On the event of no nonroot source-bearing component hitting W, wiring W reproduces the original marked port partition. The two exceptional probabilities remain in the TV bound. The strict inequalities a<νb, b<κ/2 give a<1/36; the local annular constraints 2δ<α and γα<a give δ<1/108. None of these statements jointly couples the inner first color with the exterior total record.

For CT1–CT7, root independently counted the complete positive Taylor weights. The order-m denominator is the original H_u(z), and one-distinguished-spin Wick bounds yield the tail T_Z(K). Summing each repeated pair before estimating leaves the original odd series, so its normalizer cancels exactly:

\[
E_{\mathcal Q_{N,u}^{z}}\sum_{i<j}\mathbf1_{p_i=p_j}
=\frac{z^2}{2}\sum_x f_N(x)^2.
\]

In the near-source-label count, the root is Wick-paired either with the restricted source Y_B or with one of the 2ℓ other X factors. The latter has exactly 2ℓ(2ℓ−1)!! pairings. Summing the series gives CT4, and the actual Gaussian covariance bounds give C[R²/χ_N+R³/N³]. This argument neither assumes independent labels nor silently erases canceled marks.

On a common good list, its length is bounded, all ports are remote and distinct, and the same f_N weights occur at both roots. The uniform odd-spin ratio controls the conditional list tilt; then GO5 compares the common-index conditional exterior/partition laws. Restoring every discarded original record gives CT7. Choosing R=N^r, r<2/3, and a<1/36 permits every 0<ζ<1/54. First N tends to infinity at fixed K, then K tends to infinity. The resulting complete-source o(1) is uniform over 0<z≤Z. No uniform growing-order constant or all-order inverse-logarithmic rate is asserted.

Root reopened the primary finite reflection in Duminil-Copin–Panis v2, Lemma 2.3, the exact fixed-source infinite passage in Aizenman–Duminil-Copin v4, Section 3.1 footnote 3 and (3.10), and the current-IIC statement and construction in Panis v1, Theorem 3.1. These source scopes do not import a three-dimensional IIC-intersection lower bound from the dimension-four proposition that follows it.

The independent transfer review adds two valid uses of CT7 that root checked against the actual PT7 and PT21–PT23 identities. The occurrence-count tail controls E[m 1_(m>J)] uniformly. Since 1≤K_u≤m and K_u is measurable from the complete indexed marked partition, truncation gives Ω_u−Ω_v=o(1). The exact Ω_u=z(Gf_N)_u/m_(N,u)(z) then gives the same small-window statement for d_(N,z)=1−1/Ω; the reciprocal is of the expectation, not an expected reciprocal.

For a single edge inside the observation buffer, tilting the actual source-color parity by Ψ_e/r_z and resampling only that edge preserves the ordered labels and all exterior total counts. Consequently every bounded function F of that preserved record satisfies Cov_(Q_u)(Ψ_e,F)/r_z=E_(Q_v)F−E_(Q_u)F, and CT7 controls this particular covariance. This calculation does not require arbitrary local/exterior independence. A function of the full original marked partition need not be preserved by the edge resampling. The separately observed retained-color multiple-hole response in HI43 still has its different joint-law and signed-measure requirements.

The new transport is over a small root window at one fixed Gaussian scale. It cannot be summed along order N/h windows to control the original macroscopic radial forcing. The stronger rooted input improves the HI fourth exterior tail to CM⁸/N, but leaves the signed, retained-color, multiple-hole remainder HI43 and its required L⁻² cancellation unproved.

## 9. Later peer intake and final reading boundary

Root read the complete [3.3.5 concurrent audit](../input/batch19-peer-3.3.5-audit.md) and [native-transfer interface review](review-peer-3.3.5-native-transfer.md). The first branch read and reconstructed the five named new main proofs plus the two-point upgrade; the second checked the full-cylinder native positive transfer and the given-law normalization transfer. Root did not claim a new full rereading of all those peer manuscripts or their continuous-angle ancestry. The documented proof scopes give additional homogeneous-state upper bounds and conditional upgrades, with HQ explicitly unadopted. A small fixed-Schwartz thermal perturbation does not give an O(1) random-hole response lower bound. No new premise closing the present Gaussian sign or Γ_N lower response was found in this bounded intake.

The batch establishes the written source-static/true-history results and an actual lattice-scale interface. It does not certify the original joint proposition.
