# Independent review of random natural-plane recovery and section mass

> Batch 91 adoption: the complete frozen independent review is preserved exactly below. See the [adopted author text](random-natural-plane-recovery-and-section-mass.md) and [source/adoption audit](../input/plane-recovery-and-markov-source-audit.md). This is one review, not a new vote for its ancestors.

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: retained_profile_continuation. Author of the reviewed RLS v1: current_six_degree_continuation. Root assigned the task and supplied source locations, without a new RLS proof step. This is a complete independent nonauthor review of RLS1–RLS22 and the intervening constructions, source restrictions and limit orders. It is not a new review of every ancestor theorem.

**Decision: PASS within the stated original-model and same-SQ scope. No mandatory mathematical or scope revision was found.** The four frozen author objects remain unchanged. The proved many-section statement concerns the original source-pair-plus-vacuum complete positive component C. It supplies no transfer to the first-current native odd set, no positive Binder floor, and no solution of the original non-Gaussian conformal-limit problem.

## 1. Audited objects, independence and source boundary

The author packet is the exact four-object orphan package in logical directory random-layer-recovery/. Its actual metadata names are source-identities.json and identity-protocol.json. They are not a guessed source-ledger.json or review-protocol.md. All four were fetched and read in full, independently hashed, and matched to the transmitted identities before the mathematical decision.

| Author object | Bytes | LF | Git blob |
| --- | ---: | ---: | --- |
| random-natural-plane-recovery-and-section-mass.md | 24734 | 287 | d7b48b4df52f8513ad7eb755c38e89c8b0f7e46d |
| source-identities.json | 27779 | 690 | e5381181a3a3b11c24583a61b0ffefa1b8e9c0f4 |
| identity-protocol.json | 8977 | 79 | bfc267fb1b1ca910a8262695274022ca2e345d2b |
| frozen-v1.json | 13435 | 258 | a7afec53d730a29026490747df3a33de6d75ce65 |

The main SHA-256 is 0bde156a71263b473cfd75e08dc3d096117cd9c36150932c8a1485b8cbe82ffb. The companion review ledger gives all four content identities, immutable source bindings, and this reviewer's actual reading ranges.

I did not see the RLS proof before its freeze and did not supply a proof step or a repair. Before freeze I read the existing PC/PCR fully and selected VPR/VPRR ranges as source preparation. After freeze I read the entire RLS packet, reconstructed its whole proof, freshly bound all 21 source entries, and additionally read the NW/NWR finite-current source in full. The exact preparation, new, retained and identity-only scopes are separated in the ledger.

My previous authorship of HG/CS/PD/D/IH/SHF/DX/AS/FP/UT/SPC/XC/PT/ZA and previous reviews including CT/NG/MNP remain historical roles. They give no new ancestor review vote. In particular my prior MNP review is not a review of RLS, and my prior FP authorship is not an independent FP certification. No source reader's complete-reading declaration is inherited as my own.

I have not read the author's postfreeze finite-union VPR candidate. It is not an input. No mathematical program, enumeration or received author helper was executed. A recovered, preexisting reviewer-owned UTF-8 identity routine was used solely for byte counts and hashes. No repository path, tree, commit, ref, peer file or Forum message was changed.

## 2. Exact critical state and translated-plane normalization: RLS1–RLS4

All algebra first fixes a real R at least one in the original critical free state on the cubic lattice. Let w(s,u)=g_s zeta_u, with the Gaussian coefficients of RLS1. Their absolute sums W1,W2 are finite. Thus X and every A_s are bounded random variables at this fixed R; this is stronger than mere formal second-moment convergence.

There is a direct construction of the plane covariance operator. The random vector v_u=sqrt(zeta_u) sigma_(0,u) belongs to ell² and has deterministic squared norm W2. The operator E(v tensor v) is positive trace class with trace W2. It is the claimed sqrt(zeta) G_P sqrt(zeta); its diagonal is positive, so its norm Lambda is strictly positive. No informal infinite determinant or infinite white-noise vector is used.

Translation invariance holds in the limiting original state. On the translated plane s the restricted original weight is g_s zeta; multiplication of the weighted covariance by g_s gives norm g_s Lambda. Consequently
\[
 \frac{g_s\zeta_u}{g_s\Lambda}=\frac{\zeta_u}{\Lambda}=q_u. \tag{RR1}
\]
There is no residual g_s in the physical precision. This cancellation is necessary for both the noise variance and the sampled-layer theorem.

The plane sum has variance K0=<sqrt(zeta),K_plane sqrt(zeta)> at most Lambda W2. Cauchy–Schwarz between A_s and A_t, each of second moment K0, gives
\[
 V=\sum_{s,t}g_sg_t E(A_sA_t)\le W1^2 K0\le W1^2\Lambda W2. \tag{RR2}
\]
Hence D_R=W1² Lambda W2/V is finite and at least one for every fixed R. These inequalities do not assert outer-box translation invariance.

The only uniform scale input is the already established same-SQ comparison in PC/NP: V comparable to R³ lambda_R, Lambda comparable to lambda_R/R, with W1 comparable to R and W2 comparable to R². It yields D_R bounded above by one finite D_* on that SQ tail. The lower lambda_R bound also yields Lambda at least c sqrt(R) there. These are inherited calibration theorems; neither a fourth-deficit-collapse hypothesis nor an all-real uniform calibration is added.

## 3. Copied original channels and the summable test: RLS5–RLS8

The ordered list S_1,...,S_M is IID with p_s=g_s/W1 and independent of the one original spin configuration. Every observation copy has its own independent Gaussian noise, or independent Bernoulli flag, indexed by (j,u). Repeating a physical plane repeats the same spins, not a new spin configuration. All flags, including failures, are retained in the erasure experiment.

For the Gaussian estimator, write its error about A_(S_j) as
\[
 \sum_u\frac{\zeta_u}{\sqrt{\alpha q_u}}N_{j,u}.
\]
Its squared coefficient sum is Lambda W2/alpha. Thus the centered noise series converges in L². The signal sum converges absolutely. This proves the full Gaussian-plane estimator directly, extending PC's finite-test mechanism with an explicit convergence argument.

For erasure, the centered error is
\[
 \sum_u\zeta_u\sigma_{(S_j,u)}(B_{j,u}/\pi_u-1).
\]
Conditionally on all spins and locations its terms are independent and centered, and
\[
 \frac{1-\pi_u}{\pi_u}=\frac1{\alpha q_u},\qquad
 \operatorname{Var}(\widehat A_j-A_{S_j}\mid\sigma,\mathbf S)
 =\frac{\Lambda W2}{\alpha}. \tag{RR3}
\]
Cross terms vanish conditionally even though the physical spins are correlated. The centered partial sums are Cauchy in conditional and ordinary L². Since sum pi_u is at most alpha W2/Lambda, only finitely many successes occur almost surely. This fact is consistent with, and does not replace, the complete flag sigma-field.

The two experiments have identical estimator error covariance, not identical full output laws. No erasure likelihood identity is invoked later. The source PC15–17 is credited for the finite-test estimator and exact rational-erasure variance; no noise limit theorem or posterior convergence from weak convergence is needed in RLS.

## 4. Independent layer sampling and the exact risk: RLS9–RLS10

Fix the whole spin field temporarily. The numbers A_s are now deterministic. Therefore A_(S_j) are IID under the location randomness, of conditional mean X/W1. This is the correct conditional independence and does not assert independence between planes under the spin law.

Separate the estimator error into the location-sampling error and the centered channel errors. The latter have zero conditional expectation given spins and locations, so their cross terms with any sampling term vanish. Different copied channel errors have zero covariance even when two locations coincide. The resulting exact risk is
\[
 \begin{aligned}
 E|\widehat X_M-X|^2
 &=\frac1M E\left[W1^2\sum_s p_s A_s^2-X^2\right]
   +\frac{W1^2\Lambda W2}{M\alpha}\\
 &=\frac{W1^2 K0-V}{M}
   +\frac{W1^2\Lambda W2}{M\alpha}.
 \end{aligned}\tag{RR4}
\]
This verifies the subtraction of V, both constants and the nonnegativity of the sampling term. All sums are integrable because |A_s| is at most W2.

The estimator is measurable in the actual complete record including the sampled locations. Orthogonal projection therefore gives normalized posterior variance at most D_R(1+alpha^-1)/M. The trivial bound one can also be imposed. This uses the actual Ising posterior rather than a Gaussian covariance reference.

The uniform conclusion is exactly the fixed-alpha, increasing-M one displayed in RLS10. The estimate holds separately for every finite M with one D_*, so it also permits any chosen M on the SQ scales. No theorem limited to fixed M is covertly extrapolated. Substitution alpha=T/M gives only D_*(1/M+1/T), correctly excluding a claim of recovery at a fixed finite total natural dose. Repetitions count in the total precision M alpha W2/Lambda.

## 5. Signed Gaussian-envelope targets: RLS11–RLS12

Let |b(s,u)| at most B g_s zeta_u, with deterministic b and fixed B. The Horvitz–Thompson factor 1/p_(S_j) makes each copied estimate conditionally unbiased for the full X_b. Positivity of every p_s and q_u eliminates division-by-zero issues; b=0 is harmless. No lower bound for Var(X_b) is introduced.

The exact same conditional variance calculation gives
\[
 E|\widehat X_{b,M}-X_b|^2
 =\frac1M\left(\sum_s\frac{E(A_s^b)^2}{p_s}-EX_b^2\right)
  +\frac1{M\alpha}\sum_{s,u}\frac{b(s,u)^2}{p_sq_u}. \tag{RR5}
\]
Here E(A_s^b)^2 denotes E[(A_s^b)²], not the square of its zero mean. The first term is a genuine sampling variance.

Entrywise nonnegative G implies E[(A_s^b)²] at most B² g_s² K0 after taking absolute coefficient values. Thus the sampling sum is at most B² W1² K0. Also
\[
 \sum_{s,u}\frac{b(s,u)^2}{p_sq_u}
 \le B^2 W1\Lambda\sum_{s,u}g_s\zeta_u
 =B^2W1^2\Lambda W2. \tag{RR6}
\]
RR2 now gives RLS12. The posterior normalization is always the original V, including zero or nearly zero target variance. Summing these scalar bounds for a fixed finite family pays its Euclidean squared error without asserting covariance independence or reconstruction of all microscopic spins.

The infinite location sum is justified without a hidden integrability assumption: |b(s,u)|/p_s is at most B W1 zeta_u. Its signal sum and conditional noise variance are uniformly finite over s at fixed R. This also justifies actual location truncations.

## 6. Compact normal windows and exact bias orthogonality: RLS13–RLS15

Under p_K the estimate has conditional mean X_K given the entire original spin field. Write it as X_K+E_K, where E[E_K|sigma]=0. Therefore E[E_K(X_K-X)]=0, and
\[
 E|\widehat X_{M,K}-X|^2
 =E(X-X_K)^2+\frac{W_{1,K}^2K0-V_K}{M}
                  +\frac{W_{1,K}^2\Lambda W2}{M\alpha}. \tag{RR7}
\]
There is no factor two from a triangle inequality. The target remains the full X and the denominator remains V; only the independent sampling distribution was truncated.

Let a_x=w_x times the indicator |s|>KR. Since 0<=a<=w and G is entrywise nonnegative,
\[
 E(X-X_K)^2=\sum_xa_x(G*a)_x
 \le\lambda_R\sum_x a_x. \tag{RR8}
\]
The one-dimensional Gaussian tail, W2 comparable to R², and V at least c R³ lambda_R give eta_K(R) at most C exp(-cK²) on the SQ tail. This bound is uniform over K at least one. Separately the terms |s|<=R give W_(1,K) at least cR, and hence sup_s p_(K,s) at most C/R.

This proves the compact bias and sampling bounds before the scale limit. It never replaces Q_R by the source law of X_K. The normal window restriction says nothing about a transverse compact support.

## 7. Original complete current and finite arbitrary-rate identity: RLS16

I reconstructed the required finite identity from NW2–NW7, including its normalized partition convention and diagonal physical marks. In a finite free graph H, the original ordered source-pair density is w_aw_b G_H(a,b)/V_H. A sourced current and an independent vacuum current have a complete marked positive component C, whose exterior currents contribute Z_(H\C)(0)². With W_w(C) the inside weight and a_C=Z_(H\C)(0)/Z_H(0),
\[
 V_H Q_H(C)=W_w(C)a_C^2,\qquad
 \operatorname{Var}_hX_w=\sum_CW_w(C)
       [Z_{H\setminus C}(h)/Z_H(h)]^2. \tag{RR9}
\]
When a=b, cancellation in the parity source does not erase the marked root, and the singleton term is retained. The signed-field identity is a finite absolutely convergent switching identity; it is not a probability measure on signed currents.

For finite observation I and arbitrary r_i>=0, the original density relative to standard Gaussian density phi_I is
\[
 p_0(y)=\phi_I(y)e^{-\alpha\sum_Ir_i/2}Z_H(h)/Z_H(0),
 \qquad h_i=\sqrt{\alpha r_i}\,y_i.
\]
The genuine complement alternative has zero signal at I intersect C, with free Ising signal only on H\C. Its likelihood ratio is precisely
\[
 D_{C,I}=e^{\alpha r(C\cap I)/2}
     \frac{Z_{H\setminus C}(h)/Z_H(h)}{a_C},
 \qquad E_{P_0}D_{C,I}=1. \tag{RR10}
\]
Fair independent spin signals on the deleted sites would introduce extra cosh factors and are not the alternative used here.

Insert RR10 into RR9 and average the actual posterior to obtain
\[
 \frac{E\operatorname{Var}(X_w|Y_I)}{V_H}
 =E_{Q_H}\left[e^{-\alpha r(C\cap I)}
                      E_{P_0}D_{C,I}^2\right]. \tag{RR11}
\]
The rate enters only through local fields and the deleted-signal exponential. No part of this exact algebra requires a single observation plane, a small strength, or a vanishing deficit. Jensen supplies E D²>=1 in the stated direction. This is the exact part of VPR, distinct from its small-error estimates.

## 8. True outer limit and full countable observations

Fix R, alpha and finite I first. Source restrictions in true free outer boxes converge to the original summable source and V. ID gives TV convergence of the entire marked current record, not just local weak convergence, and true free-complement marginal convergence for each fixed finite C. These two inputs are necessary to pass the average over the random deleted geometry.

An explicit density majorant verifies the output passage. Zero-field spin symmetry gives p_0 at least phi_I exp(-alpha sum_I r/2), and every zero-extended complement output is at most phi_I exp(sum_I sqrt(alpha r_i)|y_i|). Consequently
\[
 p_C(y)^2/p_0(y)\le
 \phi_I(y)\exp\left(\alpha\sum_Ir_i/2+
                         2\sum_I\sqrt{\alpha r_i}|y_i|\right). \tag{RR12}
\]
It is integrable, independent of C and of the outer graph at these fixed parameters. Fixed-C convergence and complete-record TV therefore pass the right side of RR11. Finite-mixture convergence and L² contraction on the summable target tail pass its left side. No infinite partition function is assigned a value.

Now Q_R is the actual infinite complete-current law. On the joint reference Q_R(dC)P_0(dY), keep C in the sigma-field and let I increase. The finite likelihoods form a nonnegative mean-one martingale. With Q_tot=sum r_i finite, RR11 implies
\[
 E_{Q_RP_0}D_{C,I}^2
 \le e^{\alpha Q_{\rm tot}}
 E_{Q_R}[e^{-\alpha r(C\cap I)}E_{P_0}D_{C,I}^2]
 \le e^{\alpha Q_{\rm tot}}. \tag{RR13}
\]
This is a fixed-R bound only. L² martingale convergence gives a joint density whose cylinders identify Q_R(dC)P_C(dY). Its disintegration is the required complete output likelihood for Q_R-almost every C. Squared densities converge in L¹. The survival factors converge uniformly in C since the rate tail is summable. Posterior projections converge in L². RR11 therefore passes exactly to RLS16.

This argument explicitly handles possible mass escape in likelihood coordinates; cylinder convergence alone would not suffice. It does not use any scale-uniform unweighted chi-square estimate or presume the high-dimensional observation lies in ell². The construction is for fixed summable rates and fixed finite strength.

## 9. Repeated physical layers and the product space: RLS17–RLS19

For a fixed ordered list of M layers, physical site (s,u) has n_s copied coordinates. A finite orthogonal rotation sends their common signal to the normalized all-ones direction, producing signal coefficient sqrt(alpha n_s q_u). Every other direction is independent standard noise. Under a deleted component the same transformation works: at a deleted site all directions are pure noise; at a retained site there is the same aggregate complement signal.

Thus the original and deleted copied experiments both factor into the aggregate physical channel of rate r(s,u)=n_s q_u and an identical independent ancillary-noise law. The identity and likelihood second moment are unchanged. Apply this site by site on finite observers, then on the countable product. Repetition adds precision; it does not add independent spins.

The total rate is exactly M W2/Lambda, independent of the locations. Hence the fixed-R full-record construction applies for every list with one finite anchor. The list is independent metadata; condition on it before using the identity, then average. No infinite collection of layer locations is used at once.

For finite C define m_s(C)=sum_(s,u in C)q_u and rho_alpha=sum_s p_s(1-exp(-alpha m_s)). Nonempty marked C and strictly positive q,p imply 0<rho_alpha<1. Its tangential sums cover the whole physical section with Gaussian weights.

Conditional on C alone, the IID locations give
\[
 E_{\mathbf S}e^{-\alpha\sum_{j=1}^M m_{S_j}(C)}
 =\left(\sum_s p_s e^{-\alpha m_s(C)}\right)^M
 =(1-\rho_\alpha(C))^M. \tag{RR14}
\]
This is independence of the added sampling locations, not independence of current visits or sections. Combine the lower side of RLS16 with RR4 and projection to obtain
\[
 E_{Q_R}(1-\rho_\alpha)^M
 \le D_R(1+\alpha^{-1})/M \quad\text{for every integer }M\ge1. \tag{RR15}
\]
The same original Q_R is used for every M. It is neither reweighted by rho nor conditioned on successful observations. The erasure risk was separately proved, but Gaussian observations alone are sufficient for RR15.

## 10. Small-value tail and subunit negative moments: RLS20

Let A=D_R(1+alpha^-1) and L=8A. For 0<epsilon<=1/4, M=floor(1/(2epsilon)) obeys M>=1/(4epsilon), while Bernoulli's inequality gives (1-epsilon)^M>=1-M epsilon>=1/2. Restrict RR15 to rho<=epsilon:
\[
 \tfrac12 Q_R(\rho_\alpha\le\epsilon)\le A/M\le4A\epsilon.
\]
The constant eight is correct. For epsilon>1/4, L epsilon>=2 because D_R>=1, so the same bound is trivial.

For 0<p<1, using the strict distribution function in the layer-cake identity avoids any atom convention:
\[
 E\rho^{-p}=1+p\int_0^1t^{-p-1}Q_R(\rho<t)\,dt
 \le1+pL\int_0^{1/L}t^{-p}\,dt
          +p\int_{1/L}^1t^{-p-1}\,dt
 =L^p/(1-p). \tag{RR16}
\]
This exactly matches RLS20. The argument does not cover p=1, exponential negative moments, or an original native component. At each fixed alpha,p the bound is uniform on the same SQ because D_R<=D_*.

## 11. Compact coverage and the many-section event: RLS21–RLS22

Replace p by p_K in RR14, keeping the original Q_R and X. RR7 gives
\[
 E_{Q_R}(1-\rho_{\alpha,K})^M\le\eta_K(R)+A/M.
\]
The same integer choice yields Q_R(rho_(alpha,K)<=epsilon)<=2eta_K+8A epsilon. At zero, letting M increase and bounded convergence gives the stronger Q_R(rho_(alpha,K)=0)<=eta_K. An atom at zero may remain; no compact-window negative moment is claimed.

To verify the high-probability statement, fix 0<xi<1, set alpha=1, choose K with 2sup eta_K<=xi/2, then epsilon<=1/4 with 16D_*epsilon<=xi/2. These constants are chosen before the scale changes. The compact clipped mass exceeds epsilon with probability at least 1-xi.

On that event let E_C={s:m_s(C)>epsilon/2}. Outside E_C the clipped summand is at most epsilon/2, while inside it is at most one. Therefore
\[
 \rho_{1,K}\le p_K(E_C)+\epsilon/2,\qquad
 p_K(E_C)>\epsilon/2. \tag{RR17}
\]
Since every atom p_(K,s) is at most C/R, there are at least c_xi R distinct such s inside |s|<=K_xi R. Each has
\[
 \sum_{u:(s,u)\in C}\zeta_u=\Lambda m_s(C)>
                                 (\epsilon/2)\Lambda.
\]
Decrease the common constant to handle both thresholds and integer rounding. This proves RLS22 exactly. Because zeta<=1 and Lambda>=c sqrt(R) on the SQ, each counted section contains at least c'_xi sqrt(R) distinct vertices.

The statement is about the complete sourced-plus-vacuum component, with arbitrary prescribed high probability obtained by xi-dependent thresholds and window. It does not give a fixed transverse compact patch, a first-color odd path, a native information floor, or a lower stopping-response amplitude. No fourth-deficit assumption entered RR1–RR17.

## 12. Source comparison and the exact remaining boundary

The directly used source chain is PC/NP calibration, NW's finite actual-output identity, and ID's actual complete-current and complement passage, as already combined in VPR's exact section. I reread the relevant VPR fixed-R passage and checked the canonical/raw two-line adoption bindings. The later deficit-zero VPR theorem, NPC response estimates and MNP native process are not premises of RLS16 or RR15.

The author's historical claims of source reading are recorded as author claims only. This review freshly verifies all 21 source identities, but its semantic comparison is bounded: selected AM hard-grid statements and AMR, selected BC finite-FK replacement and short-cluster statements plus selected BCR, and WT/WTR physical-twist law/complete-plane scope. Those passages substantiate the differences asserted in RLS. They do not turn this review into a full new review of AM/BC/WT or their primaries.

AM conditions on a deterministic hard microscopic grid at a fixed observation scale and bounds the discarded field; it does not supply the random noisy-layer experiment here. BC retains a random conditional FK covariance in a joint finite probe law; it is not a deterministic Gaussian prior substitution. WT couples actual signed-twist physical plane laws in a weighted Hamming cost, not the present original critical noisy observations. NPG15's inherited full-bulk linear MMSE estimator is credited, rather than claimed as a new RLS result. NPC's bounded modifiers of one prescribed plane do not by themselves prove the present random-layer estimate.

The proof obtains the needed multicoordinate identity directly at fixed R with arbitrary summable rates; it does not infer a multi-plane small-error theorem from one-plane marginals. In particular no postfreeze finite-union continuation, pending source, Forum reply or fresh rate for a late stopping denominator is used.

All passages occur first at fixed R, M and alpha: true free outer boxes, summable source/current construction, then complete observations and actual location summation. Translation invariance is used only in the resulting original state. The uniform D_* and eta estimates are subsequently invoked on the existing SQ tail. The all-M finite-scale estimate justifies its own M-to-infinity and small-epsilon choices, without interchanging an unproved growing-M scaling limit.

No mandatory revision is requested. The four author objects must remain frozen. The accepted result is actual random-layer recovery and a C-only clipped section-mass tail, not original native recovery, a positive Binder constant, exclusion of a Gaussianizing branch, fixed-power full-sequence field convergence, or non-Gaussian conformal covariance.
