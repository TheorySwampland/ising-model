# Independent review: Gaussian latent posterior weak comparison

Adopted in Ising 3.3.3, batch 48. Root read all 325 LF of the author and all 153 LF of this review. Old disclosed an earlier LC finite-noise contribution; the new LP degradation, conditional weak comparison and profile extension were not coauthored. [Precise roles and sources](../input/finite-strength-general-target-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. Reviewer: audit_old_unit. This is a new scratch review of the exact frozen LP author manuscript, not a revision of that manuscript or of another unit.

**Verdict: no mandatory mathematical correction.** LP1–LP30 prove the two declared conditional bulk-Gaussian statements: complete-record posterior bounded-Lipschitz comparison for uniformly dominated linear target arrays, and finite smooth noisy-record sufficiency for bounded-Lipschitz functions of a fixed-profile target vector. They do not prove the Binder-vanishing hypothesis, latent total variation, an erasure statement, or the original separating-boundary CP17.

## RLP1. Object, source scope, and participation

The complete author file is audit-mixing/gaussian-latent-interface/latent-posterior-weak-comparison.md: 19,928 bytes, 325 LF, SHA256 e1d0ff43de0d91c1d6b687ff3d1313bcafbd779adac1ca98965ddad0490225c7, Git blob 874ecce1306acf6325fd6580a2c6813066a99954. I read all 325 lines directly and reconstructed every displayed LP argument. The adjacent author source and frozen manifests were also read.

I did not propose, develop, or edit the new LP degradation, conditional characteristic-function comparison, uniform bounded-Lipschitz argument, or profile extension. I authored the earlier CI interface and supplied LC's finite-noisy-linear-regression observation, which are disclosed dependencies or context. I previously independently reviewed LC's full spatial argument. Thus the elementary finite-noise projection interface is previously participated input, not a newly independent invention in this review. The new LP proof is independently reviewed here.

My separately frozen LG manuscript concerns erasure/Gaussian energy comparison for general Lipschitz targets. It is not an input to LP, and LP was frozen before its author read LG. Neither manuscript's proof depends on the other's verdict.

Necessary direct reads in this review were:

| Source | Exact identity | Scope directly checked here |
|---|---|---|
| BD, root-matched-density/binder-sensitive-output-density.md | 14,132 bytes / 224 LF; SHA256 20249e59e3ec931c10828d5c1984a5f853d33cfeb95461f31706dd3501a27f84; blob cb6dcf8ea559d35912acd9b4d1eb788937adafd6 | Entire manuscript, including fixed-order absolute cumulant interpolation, matched density coefficients, complete tail, and countable limit |
| MG, audit-native/matched-gaussian-likelihood/matched-reference-moment-budget.md | 17,495 bytes / 356 LF; SHA256 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde; blob 07c3e6f2085bc0dad4bbc566dd7fe5249176dff4 | Entire manuscript; finite Fisher/Hessian/tilt proof and complete countable equivalence |
| Published FO, work/fixed-odd-degree-binder-budget.md | 27,308 bytes / 370 LF; SHA256 62e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7; blob 86757448b5cd6219ddf1c062a62f7247c12813b3 | Fresh lines 1–305, including complete FO4–FO22 inputs needed for BD; the later polynomial-regression theorem is not needed here |
| LC, audit-mixing/smooth-linear-record/smooth-common-linear-record-compactness.md | 18,144 bytes / 296 LF; SHA256 c76c8d34a36d2700fa7f63210432bae7cb02f9081b31205357e4dc147455b3aa; blob c1869fe4c12ea2f4df12fe9d55f34cb740ce2627 | Earlier complete 296-line independent spatial review retained; fresh lines 1–265 cover the width comparison, translations, approximation, and noise interface |
| Earlier LC independent review | 14,472 bytes / 130 LF; SHA256 6a2fe503d9f948ba5c588999bddcd0035429bd13cd350b717c08f291ca9a8658; blob 1c64a97f9df1eda4e8ac8921833eba751a21d25e | Identity and participation record retained; not a substitute for rechecking the required proof |
| CI, audit-old/cp17-matched-interface/cp17-and-matched-posterior-interface.md | 19,416 bytes / 197 LF; SHA256 292b5505e11a4fcda4d70c550dbc99d26aaf7a17bc2f647be4afe461682137c3; blob 350308debd630a423c4ae5c3a00f879b7fe2d627 | Previously authored context; its erasure CLT and signed MP extension are not LP premises |

The source manifest accompanying this review binds the actual local bytes. Earlier primary DSS and SQ source audits are retained at their established scopes; I do not claim that this review freshly rereads their complete primary proofs. In particular no later simplified DSS appendix or withdrawn labelled spectator assertion is substituted.

## RLP2. The imported complete-output theorem is strong enough

LP needs total variation of the entire stronger output law at the fixed precision \(\rho\alpha\), not merely finite-dimensional convergence or a target-regression bound. BD supplies precisely this. I checked the strengthening of FO18 used there:
\[
F_r=(W/\lambda)^r|\kappa_{2r}|,\qquad
\int F_r\,d\mu^{2r}\le C_r\delta,\qquad
\int F_r^{2+1/r}\,d\mu^{2r}\le C_r.
\]
The first estimate is the absolute common-source mass FO20, not a sign assumption on higher cumulants. For the second, the fractional matching majorants have degree two at every formal vertex and edge exponent at most \(2-2/(r+1)\). Multiplication by \(1+1/(2r)\) leaves each pair exponent at most \(2-1/(r+1)<2\). A cluster with \(a\ge3\) labels has total exponent at most \(a(1+1/(2r))\), and its spatial margin is
\[
3(a-1)-\tfrac32a(1+1/(2r))>0.
\]
The smallest case \(r=2,a=3\) has margin \(3/8\). FO's discrete tree proof therefore covers exact physical coincidences and the Gaussian tail. Interpolation gives \(\int F_r^2\le C_r\delta^{1/(r+1)}\), with no endpoint covariance claim.

The covariance-matched Fock transform cancels all pair blocks. Each fixed nonconstant density coefficient has at least one cumulant block of size four or more. The preceding tensor bounds give the finite-chaos term in BD3. Independently, degrading a stronger original diagonal channel gives \(\nu_1=\Gamma_M\nu_\rho\), with \(3\|M\|^2<1\). MG's same-SQ triangle estimate yields \(\|\nu_\rho-1\|_2^2\le C\alpha^3\). The resulting geometrically weighted complete tail is uniform in the observation window and independent of any all-order growth bound on FO constants.

MG's proof was also directly checked: the exact Fisher subtraction gives \(\sum_i s_i(P_i-q_i)\le\operatorname{Tr}A^3\), the relative whitened Hessian lies between \(-\kappa I\) and \(\kappa I\), and likelihood-tilt Poincaré propagates this budget from the actual tilt. Its countable martingale uses unwhitened coordinate densities, not inconsistent finite whitenings.

Thus BD's full-law conclusion follows by first taking the actual infinite spin marginal at each finite window, then exhausting windows with an available moment above order two, then taking the SQ scale limit at fixed degree and finally degree to infinity. In LP, \(\rho\alpha\) is explicitly restricted to BD's range. Calling BD at that strength proves \(\tau_R\to0\) on exactly the same Binder-vanishing SQ subsequence.

## RLP3. Original target normalization and countable linear means

For each target, covariance positivity and \(|v_i^a|\le C_aw_i\) give
\[
K_{aa}=E(T_R^a)^2\le C_a^2,\qquad \operatorname{Tr}K\le B_0.
\]
This uses the original positive variance \(V\), not a possibly tiny signed target variance. The covariance Cauchy–Schwarz inequality between \(\sqrt S\sigma\) and \(T_R^a\) implies \(B_aB_a^\top\preceq K_{aa}A\) on finite coefficient vectors. Consequently \(\|B_a\|_2^2\le\alpha K_{aa}\), so every complete regression coefficient \(C^{-1}B_a\) is in \(\ell^2\).

The series defining \(m_R\) converge in \(L^2\) under both actual and matched laws because both have covariance \(C\), with \(I\preceq C\preceq(1+\alpha)I\). The residual covariance \(H=K-B^\top C^{-1}B\) is positive semidefinite, as follows either from the block covariance quadratic form or from ordinary least-squares orthogonality. No nonsingularity of \(H\) is needed.

## RLP4. Exact stronger-channel degradation

At fixed \(R\), \(S\) is strictly positive. For the columns \(D_a=S^{-1/2}v^a/\sqrt V\),
\[
\|D\|_{\rm HS}^2
=\frac{\lambda}{\alpha V}\sum_{i,a}(v_i^a)^2/w_i
\le B_0/(c_0\alpha).
\]
Choosing fixed \(\theta>0\) as in LP12 is therefore possible whenever \(B_0>0\); if \(B_0=0\) the targets vanish. This choice is uniform over all allowed arrays, though it is not uniform as \(\alpha\downarrow0\).

For \(\mathcal L=\rho^{-1/2}(I,\theta D^\top)^\top\), the computation
\(\mathcal L^*\mathcal L=\rho^{-1}(I+\theta^2DD^\top)\preceq I\)
is correct. A contraction also satisfies \(\mathcal L\mathcal L^*\preceq I\), so the proposed additional Gaussian covariance is positive. The last \(d\) rows are \(\ell^2\); their input series have a common \(L^2\) version under \(p_\rho\) and \(Q_\rho\). For example one can select a common almost-sure subsequence of partial sums under the finite measure \(p_\rho+Q_\rho\). MG equivalence gives the same conclusion. This defines one measurable Markov kernel for both laws.

Conditional on the spins, the mean of \(\mathcal L Y_\rho\) is exactly \((\sqrt S\sigma,\theta T_R)\). The original transformed noise and the added independent noise have total covariance \(I\), are jointly Gaussian, and remain independent of the spins. Thus the full weak noise and the \(d\)-dimensional target noise are mutually independent standard noises. LP15 is exact, including its independence assertion; it is not just covariance matching.

The argument is entirely on the completed countable experiment. Positivity of every finite submatrix defines the extra Gaussian family, so no trace-class covariance or \(\ell^2\)-valued white-noise sample is required. At fixed \(R\), the source sums also converge absolutely. No DSS statement about a nonlocal posterior precision is invoked.

## RLP5. Matched joint Gaussian law and conditional characteristic functions

The pushed Gaussian covariance is obtained by \(I+\rho\mathcal L A\mathcal L^*\). Its blocks are \(C,\theta B,I+\theta^2K\), because \(AD=B\) and \(D^\top AD=K\). A Gaussian latent vector can be realized as \(T^Q=B^\top C^{-1}Y+H^{1/2}N\), with independent \(N\); adjoining an independent target noise gives exactly the pushed reference. This remains valid for singular \(H\).

Data processing bounds the joint \((Y,U)\) total variation and its \(Y\)-marginal by \(\tau_R\). For each fixed Fourier frequency,
\[
g_t(U)=e^{|t|^2/(2\theta^2)}e^{it\cdot U/\theta}
\]
has finite uniform norm and integrates over the target noise to \(e^{it\cdot T}\). The corresponding conditional expectations are therefore the actual and Gaussian posterior characteristic functions.

The measure argument in LP20 is valid without dividing by a small likelihood. For the complex weighted marginals,
\[
\|m_t p_Y-n_t Q_Y\|_{\rm var}\le2\|g_t\|_\infty\tau_R,
\qquad
\|n_t(Q_Y-p_Y)\|_{\rm var}\le2\tau_R.
\]
The triangle inequality gives the asserted \(L^1(p_Y)\) bound; \(|m_t-n_t|\le2\) gives the asserted \(L^2\) bound. The formula for \(n_t\) defines a simultaneous bounded version under both laws through the common linear means. Constants may grow exponentially with frequency, but every frequency is fixed before the scale limit. No inverse problem at growing frequency is used.

## RLP6. Uniform posterior bounded-Lipschitz comparison

The compact cutoff and periodic extension preserve a common modulus of continuity for the entire unit bounded-Lipschitz class. Product Fejér convolution is positive and normalized, hence every approximating trigonometric polynomial remains globally bounded by one. Its degree can be chosen uniformly in the test function, its frequency set is finite and fixed, and each Fourier coefficient has modulus at most one.

On the central cube the approximation error is at most \(e\); outside it both the test and polynomial have modulus at most one. This gives LP21 after summing the finite characteristic-function discrepancies. A countable determining subclass makes the metric and its supremum measurable; the same uniform inequality applies to it.

For the actual posterior tail \(a\), \(E_pa^2\le E_pa\le B_0/L^2\). For the Gaussian posterior tail \(b\), \(0\le b^2\le1\), so its expectation changes by at most \(2\tau_R\) when \(Q_Y\) is replaced by \(p_Y\). Under \(Q_Y\), the latent covariance is \(K\), giving the same \(B_0/L^2\) estimate. These arguments need only second moments; no hidden posterior moment convergence is assumed.

Squaring LP21 and applying finite-dimensional Cauchy–Schwarz yields LP23 with constants independent of the particular target arrays. With \(L,e,\theta\) fixed, send \(R\) along the stated subsequence, then \(L\to\infty\) and \(e\to0\). This proves LP7 uniformly in the arrays. It does not prove total variation of unsmoothed targets or their posteriors. The author explicitly excludes that stronger and generally false finite-lattice inference.

## RLP7. Fixed-profile spatial approximation

The extension from LC's profile one to finitely many fixed bounded Lipschitz profiles is legitimate. The convolution identity transfers a lattice translation onto \(wh\), and
\[
|w_{j+e}-w_j|\le(C/R)w_{\sqrt2R}(j),\qquad
\lambda_{\sqrt2R}\le2^{3/2}\lambda_R.
\]
The width comparison follows from the positive periodized Gaussian Fourier multiplier and the positive spectral measure of \(G\); it holds for every real \(R\ge1\). Thus LP25 uses no differentiability of \(G\) and no extra power law.

Writing \(T^{\rm op}\) for the positive weighted convolution operator, the exact coefficient identity follows from \(A=\alpha U T^{\rm op}U^{-1}\):
\[
B_a=\sqrt\alpha\,c_R\,U T^{\rm op}\varphi_{a,R},\qquad
C^{-1}B_a=\sqrt\alpha\,c_R\,U(I+\alpha T^{\rm op})^{-1}T^{\rm op}\varphi_{a,R}.
\]
Iteration gives the sup bound and the scaled Lipschitz bound growing at most linearly with the iterate number. The absolutely convergent Neumann series therefore gives uniform bounds for all the profiles \(H_{a,R}\). The factor \(c_R\) is bounded by the original \(V\asymp W\lambda\) calibration.

A smooth partition on a fixed large macro ball approximates all these uniformly Lipschitz bounded profiles, with bounded coefficients. The Gaussian tail controls its complement uniformly in real \(R\). Successive finite unions give a single countable family of fixed smooth compact tests. The record energy of an approximation error is at most \(1+\alpha\) times its coefficient \(\ell^2\) norm, yielding \(C\alpha e_J\).

The best finite linear prediction of \(T\) is also the projection of its complete linear mean \(m_R\): \(T-m_R\) is orthogonal to every linear record. Hence LP27 follows from the explicit trial approximation and is not merely a bounded-operator compactness assertion. Arbitrary dominated arrays do not have the needed profile regularity, and the manuscript does not extend LP27 to them.

## RLP8. Finite noise and nonlinear prediction loss

After removing fixed functional dependencies, the finite smooth-test Gram matrix converges by Riemann sums to a positive matrix under the continuous Gaussian spatial weight. Consequently its actual record covariance is bounded below by \(c_JI\) for every sufficiently large \(R\), at fixed \(J\). A lower bound uniform in \(J\), or for small \(R\), is neither claimed nor needed.

The total full linear target energy is at most \(\alpha B_0\) by RLP3. The coefficient matrix of the finite predictor therefore has squared Hilbert–Schmidt norm at most \(\alpha B_0/c_J\). Evaluating that predictor on \(Z_J+\epsilon\eta\) adds exactly \(\epsilon^2\) times this coefficient norm. Re-optimizing can only reduce the error.

This error is also the distance from the complete linear mean: the residual \(T-m_R\) is orthogonal to the noisy linear subspace because \(\eta\) is independent and centered. Thus LP28 has the stated normalization, with no extra target-residual term and no assumption of a Gaussian actual target.

For each unit bounded-Lipschitz \(F\), its convolution \(\Phi_{R,F}(x)=E F(x+H_R^{1/2}N)\) is bounded by one and one-Lipschitz. Use the full \(H_R\) in the finite-record trial, as the author does. Then
\[
|\Phi_{R,F}(m_R)-\Phi_{R,F}(m_{R,J,\epsilon})|
\le |m_R-m_{R,J,\epsilon}|.
\]
The finite Gaussian conditional covariance need not equal \(H_R\), and the trial need not be the finite Gaussian posterior.

On adjoining independent \(\eta\), the full conditional expectation remains \(E[F(T)\mid Y]\). Its projection onto the finite noisy sigma-field is precisely \(E[F(T)\mid Z_J+\epsilon\eta]\). The energy difference in LP10 is therefore their squared \(L^2\) distance, bounded by the distance to any finite-record trial. Combining this projection fact with the previous inequality and LP7 gives LP30 uniformly over \(F\). This is a genuine nonlinear finite-record conclusion.

The required order is scale first, then noise to zero at fixed \(J\), then \(J\to\infty\). With that order the potentially small \(c_J\) is harmless. The trial's decoder may depend on \(R\); the stated energy conclusion does not require a fixed continuum decoder or convergence of \(K_R,H_R\).

## RLP9. Quantifiers and scope retained for adoption

1. The original free critical state and the same Gaussian source, \(V,W,\lambda\), and SQ sequence are used throughout. No intersection with a different record selector and no variance renormalization has occurred.
2. The full laws are constructed at fixed \(R,\alpha\) after finite outer exhaustion and source/window limits. BD's cumulant input is used only in that resulting infinite spin state. The new degradation acts on these already completed countable laws.
3. \(\alpha>0\), \(\rho=4\), and \(\theta>0\) are fixed before the critical scale limit. BD is called at \(\rho\alpha\), and its small-strength restriction is explicit. Uniformity over strengths bounded away from zero is allowed; an arbitrary shrinking-strength schedule is not proved.
4. LP7 permits arbitrary deterministic dominated target arrays, varying with \(R\), with fixed dimension and envelopes. LP10 additionally requires fixed bounded Lipschitz macro profiles. Its test family is fixed in \(R\), though linear coefficients and nonlinear trial decoders may vary.
5. LP7 compares regular conditional laws in a weak metric; LP10 compares exact full and finite posterior energies. Neither is an assertion that the original spin field has a unique Gaussian limit, or that latent conditional laws converge in total variation.
6. No erasure law, nonlocal Gaussian posterior field, or mask replacement is used. LG, CI's erasure CLT, and MP's positive-target theorem are not logical premises of LP7 or LP10.
7. The conclusion is conditional on \(\delta_R\to0\). It does not prove the existence of such a subsequence, the original positive critical fourth amplitude, fixed-power full convergence, conformal covariance, or boundary CP17.

The proof is accepted within those quantifiers. No implementation or numerical checker is necessary for these finite-Hilbert, Gaussian, and approximation identities. The author file is left unchanged. This review's source manifest and frozen metadata record the exact saved bytes after complete readback and a control-character scan.
