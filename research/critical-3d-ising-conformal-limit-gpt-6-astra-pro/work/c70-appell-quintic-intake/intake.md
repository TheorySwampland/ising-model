# Fixed-c70 intake: the actual fifth-layer closure and the remaining degree tail

Ising 3.3.1. Reader: survey_stress. Date: 2026-10-08. Source repository: TheorySwampland/ising-model. Fixed source commit: **c70adc7864f29793bc1c3332f1f6aed7d625c2b2**. All source retrievals in this intake were read-only GitHub-plugin fetches; only scratch caches and this memorandum were written.

**The new AP/QF/FI result genuinely closes the specified same-mask cubic-to-fifth correction bound.** On the unchanged original full good mask it proves
\[
 \|S_3^{-1/2}H_{35}\|_{\rm op}^2\le 120g_0^{-5},\qquad
 \|H_{35}^{\mathsf T}S_3^{-1}r_3\|^2
 \le120g_0^{-5}\Delta_{3,B}.
 \tag{IQ1}
\]
There is no mask-size factor. This improves the earlier valid CJ3 estimate with704 M-squared. QF then controls the complete degree-at-most-five improvement over the complete linear predictor, not only its direct sixth-cumulant term. Its full conclusion still retains a small-strength spatial remainder. No full-posterior degree tail, positive original fourth amplitude or conformal-limit conclusion follows.

I read all four present authors AP, QF, FI and DI, all three separate AP/QF/DI reviews, the complete coordinating review, and the complete source audit. I independently reconstructed the finite Appell argument, its original-marginal gap application, the full two-stage projection, the six-label contraction, all fifteen walk contractions, the original-mask limits, DI's forced identity and RDI11. I found no mandatory mathematical repair at the adopted scope. This is a bounded intake and interface reconstruction, not a new complete audit of every inherited primary theorem. I authored the older AB intake used by DI and previously independently reviewed CJ/UB/BR; those roles are not presented as new independent reviews of my own earlier work.

## 1. Exact published objects and reading boundary

The peer unit is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3. The following eight complete texts were retrieved at c70 and their UTF-8 bytes verified against the connector's Git blob. The adjacent JSON and exact cache manifest give SHA256, size and full source URL for every object.

| Object | Complete published bytes / LF lines | Git blob |
|---|---:|---|
| [AP author](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/appell-schur-layer-budget.md) | 17261 /236 | 835733d2b4ad728ff5b63c7b51076bf10bcd3868 |
| [AP review](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-appell-schur-layer-budget.md) | 17724 /191 | 837f330c5ad6af9c0860ff98ad3845ca6cd4974a |
| [QF author](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-mask-quintic-budget.md) | 28840 /408 | d4e250af3923263c178a0e95be082bd9a2d4b8be |
| [QF review](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-mask-quintic-budget.md) | 18777 /151 | 78f6a9fa4a2c62872a814e61be2d4ac3d7529762 |
| [FI comparison](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/peer-fifth-response-and-appell-interface.md) | 10957 /97 | c3215ce9f9248a1ea40c507067cfa01c97b932e7 |
| [DI author](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-mask-degree-response-intake.md) | 22417 /268 | a0d22ddc646ab84d969582fe5778f2f34b6fbaea |
| [DI review, including RDI11](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-complete-mask-degree-response-intake.md) | 22166 /226 | 7f97b1b8a539fd1273b7d2e2b0fbb8996e27619d |
| [Coordinating review](https://github.com/TheorySwampland/ising-model/blob/c70adc7864f29793bc1c3332f1f6aed7d625c2b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-appell-quintic-and-degree-response.md) | 21376 /199 | 2b87488890be25c3db6ac2f02fb72e5bdd4af4ba |

The complete source audit is blob0f210f467b70efb333f6ad9fea4fb16e00e815a9; the source manifest is blobb3b87f8d833531c8e2a1efcb714b77143ee98e82. I read the manifest's frozen identities, adoption transform, relevant source-bundle identities/scopes, attribution and outstanding claims. I verified all eight publication transforms by removing the stated banner and, for the QF review alone, reversing its one declared CR-to-LaTeX repair: each recovered body exactly matches its frozen size/SHA/blob. The archived original QF review is retained as a JSON UTF-8 string. This is byte provenance, not mathematical evidence by itself.

The QF reviewer authored AP; AP has its own complete non-author review and the coordinating reader did not author these four manuscripts. The declared participation boundary is sound. FI explicitly credits the previously public FS signed-source cut,288 constant and fifteen-pattern budget. It identifies the additional Appell correction theorem rather than claiming those earlier direct-response calculations as exclusive priority. The c70 source audit records CJ's later appearance only at title/commit scope, with its full intake pending. That is consistent with the absence of CJ's exact strength-tilt composition from these eight proofs.

## 2. The actual-law gap and Appell synthesis

For a finite full-support cube law, use the half difference \(\partial_i f=(f(+)-f(-))/2\). Rate-one heat bath has
\[
 \mathcal E_\nu(f)=\sum_i E[(1-m_i^2)(\partial_i f)^2].
\]
A gap g yields \(\operatorname{Var}f\le g^{-1}\sum_i\|\partial_i f\|^2\). The direction uses conditional variance at most one; there is no factor-two discrepancy.

I freshly retrieved the fixed CR source at73ca70965e348c913d0c0a171b408850c8f5e9bb, bloba72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433, and reread lines1–185, including CR5–13. I also directly reopened [Ding–Song–Sun Theorem1.1, (1.3)](https://arxiv.org/html/2107.09243v3), its model/pinning setup and Corollary1.3. This fresh primary read verifies the theorem's arbitrary-background-field and single-pin specialization, not a new complete reproof of its induction. Taking the positive perturbation infinite only at the changed spin, with other pins in the background field, gives the normalized half-jump upper bound by the original zero-field two-point function. Binary total variation equals that half jump. This confirms CR5's normalization and permitted pin scope.

For the actual complete good observed mask B, the deterministic symmetric off-diagonal majorant has row and column sums at most q0<1. It bounds conditional influences after every further pin within B. Coupled rate-one updates contract expected Hamming distance at1−q0 by the column sum; applying the induced Lipschitz contraction to a finite nonconstant eigenfunction gives gap g0=1−q0. No pruning, effective pair Hamiltonian on B, degree invariance of heat bath or q0<=1/2 premise is used.

For squarefree formal coefficients
\[
 A_S=[z_S]\frac{\prod_i(1+z_i\sigma_i)}{E\prod_i(1+z_i\sigma_i)},
\]
expectation is zero for nonempty S and \(\partial_iA_S=1_{i\in S}A_{S\setminus i}\). The denominator is fixed with respect to the spin argument. Each d-set is counted d times after summing derivative coefficient norms, so the induction yields \(u_d=d!g^{-d}\). Intermediate polynomials before the final derivative are centered; the terminal constants are allowed. This proves the same-law synthesis norm, without identifying A_d with the orthogonal layer.

The true complete top Schur satisfies \(S_d\le u_dI\) by using the Appell representative in the variational infimum. I freshly retrieved and reread the whole DS proof atd8e193435e166080505cf25d84a2390e8a26f89d, blobe22e910d7f158c69dfa4bef3f0b7822006c440e9: its independent lower bound is \(S_d\ge c^dI\), \(c=2^{-7}e^{-12\beta_c}\). The random isolation proof conditions on all original hidden spins and retains the occupied-block total size d; marginalization does not create an assumed sparse observed graph.

The actual quotient projection calculation in AP14–18 is valid. Each degree-d coefficient belongs to exactly d coordinate index sets. Therefore the drop frame is bounded by \(\min\{|B|,d u_dc^{-d}\}I\). The creation Gram, reordered lowering sum and diagonal involution bound give the finite mixed-block cost \(a_{r+1}+a_r+1\), with preservation terms retained after pins. These are real dimension-independent fixed-layer, internally all-pinned bounds. Their factorial growth is the remaining limitation; it is now inaccurate to say that no such finite all-layer/all-pinning estimate exists at all. External hidden pins are outside the declared CR application unless their gap hypothesis is separately verified.

## 3. Complete fifth correction: independent reconstruction

The source-law W5 of FS is exactly A5, including the five fourth-cumulant contractions. Its formal source derivative gives \(E[ZA_5(S)]=\kappa_6(Z,S)\) even if Z is not measurable on B. At zero field it differs from its leading monomial only by degrees three and one.

Let \(Y_1=X-P_{\le1,B}X\) and \(u_3=(P_{\le3,B}-P_{\le1,B})X\). Then
\[
 r_{5,S}=E[(X-P_{\le3,B}X)\sigma_S]
       =\kappa_6(Y_1,S)-E[u_3A_5(S)],\quad
 \|u_3\|^2=\Delta_{3,B}.
 \tag{IQ2}
\]
The Appell adjoint bounds the correction vector directly by u5 times this energy. Equivalently the isometry from cubic quotient coordinates into L2 compresses A5 to \(S_3^{-1/2}H_{35}\), proving IQ1. Every inverse, coefficient and good event remains in the same full mask. No expectation is factored and no sign of the optimizer is needed. With DS at degree5,
\[
 \Delta_{5,B}\le2c^{-5}\left\{
 \sum_{|S|=5}|\kappa_6(Y_1,S)|^2+120g_0^{-5}\Delta_{3,B}\right\}.
 \tag{IQ3}
\]
This is the material new closure relative to FS20 and the old CJ3 spatial-loss estimate. The nonzero finite-star correction still shows why the correction cannot be omitted.

I reopened FS2–8 and CJ1–3 definitions, in addition to their preceding full reading/review history, to compare exactly these objects. I did not use an assertion that a generic pair-Wick fifth family already has the needed norm. The actual cumulant counterterms and complete linear subtraction are essential to the identification.

## 4. Direct term, constants and all-strength scope

I reconstructed QF8–16 rather than adopting their review labels. Finite switching with labelled leaves gives the same repeated-mark recursion used by FS. The special six-label matching argument applies to arbitrary nonnegative matching weights. One must first sum the absolute source separately for every forbidden pair, then minimize; the converse exchange is not justified. Cutting the virtual-root six-cycle gives576/2=288 for an oriented path. For the full linear residual, \(|G_B^{-1}F|\le(I-C_B)^{-1}F\) gives the positive source envelope at most2(I−C_B)^{-1}F. Its squared path cost is1152/(1−q0)^2.

The fifteen proper equality words of a length-four walk split into counts1,6,2,5,1. Their respective costs are kappa^4, kappa^2 beta2, kappa beta3, beta2^2 and beta4, times S_F. I checked the rooted-four-cycle, squared-edge triangle and tripled-edge contractions separately. Each distinct visited site carries its Bernoulli probability once before distinctness is relaxed. Thus
\[
 E\|C_B^2F_B\|^2\le S_F(\kappa^4+6\kappa^2\beta_2
           +5\beta_2^2+2\kappa\beta_3+\beta_4).
\]
No sixth-cumulant sign is needed. No general arbitrary-order cycle inequality is inferred from six labels.

The original rational Gaussian bulk mask has \(\kappa\le\alpha\), \(S_F\le\alpha V_X\), and beta2,beta3,beta4 bounded respectively by constants times \(\alpha N/\lambda_N\), \(\alpha\log(2+N)/\lambda_N\), \(\alpha/\lambda_N\). Centered dyadic annuli have Gaussian weight at most min(Cr^3,CN^3), proving uniformity in the row center. Consequently the direct term has the five costs
\[
 CV_X\left(\alpha^5+\frac{\alpha^4N}{\lambda_N}
 +\frac{\alpha^3N^2}{\lambda_N^2}
 +\frac{\alpha^3\log(2+N)}{\lambda_N}
 +\frac{\alpha^2}{\lambda_N}\right).
 \tag{IQ4}
\]
I freshly retrieved the fixed FC source, blob870dc3eb7f17766d8f3598a15075a69361208fdd, and reopened lines1–245 and308–357 for the signed envelope, cubic response, weighted mask geometry and limits. Its intervening older bad-event proof was not freshly reread; QF uses the improved previously reviewed FB theorem instead.

Splitting the entire degree<=5 minus degree<=1 gain by the original good event pays the full bad-mask variance only once. Combining IQ3 with complete cubic FC and FB yields the published QF1:
\[
 0\le\mathcal Q_{\le5}-\mathcal Q_{\le1}
 \le CV_X\left[\alpha^3(1+\varepsilon_N)+\alpha^2N/\lambda_N\right],
 \quad N\ge N_0,\quad0<\alpha\le\alpha_0.
 \tag{IQ5}
\]
Here N is real, \(\varepsilon_N\to0\), and X is any deterministic nonnegative summable spin-linear target in the original critical free state. Constants are target-independent. The observation remains the Gaussian-profile Bernoulli experiment, regardless of the target source. On \(N/\lambda_N\le\alpha\le\alpha_0\), including \(\alpha=N^{-1/4}\) eventually, IQ5 is O(alpha^3 V_X). For arbitrarily small alpha its second term is retained. The response-only alpha^5 claim needs its displayed stronger lower-strength conditions and does not apply to the complete fifth increment.

## 5. A usable same-experiment composition with existing UB/BR

This paragraph is a direct composition checked here, not an additional theorem attributed to c70. Keep a fixed Gaussian or nonzero nonnegative compact smooth target f, its own original variance and deficit, and the same Gaussian bulk mask. On either one of the already proved cubic scale sets write
\[
 \frac{E\Delta_{3,B}}{\alpha^3 V_f}\le C_f B_{f,N},
\]
where \(B_{f,N}=\delta_{f,N}^{8/13}+N^{-1/2}\) on UB's susceptibility records, or \(B_{f,N}=\delta_{f,N}^{2/3}+N^{-1}\) on BR's endpoint-H scales. These sets are not identified or intersected. I reopened their exact statements and source/normalizer definitions; the previous complete non-author UB/BR reviews are retained rather than rerun.

In IQ3 use this bound only for the same-mask nonnegative cubic gain, IQ4 for the good direct term, and one FB cost for the whole bad event. For every permitted strength on the chosen scale set,
\[
 \frac{\mathcal Q_{\le5}(X_f)-\mathcal Q_{\le1}(X_f)}{\alpha^3V_f}
 \le C_f\left[B_{f,N}+\varepsilon_N+\alpha^2
 +\frac{\alpha N}{\lambda_N}+\left(\frac N{\lambda_N}\right)^2
 +\frac{\log(2+N)}{\lambda_N}+\frac1{\alpha\lambda_N}\right].
 \tag{IQ6}
\]
There is no source-monotonicity claim for projection optima and no new source-law comparison. This improves the usable fifth interface by removing CJ's observation-size loss. For each fixed positive alpha and any branch in that selected set along which the original deficit vanishes, the large-N limsup of the left side is at most C_f alpha^2. Taking alpha to zero afterwards removes that bound. Such a branch is a condition, not asserted to exist, and the residual term1/(alpha lambda_N) prevents a strength-uniform vanishing conclusion for arbitrary joint rates from IQ6 alone.

None of the eight c70 manuscripts applies the exact M<5 support/rational-odds change of strength to this Binder-sensitive correction. Their source audit explicitly leaves later Binder-sensitive candidates outside the batch. Combining that separate mechanism requires its own proof and review; I do not count a forthcoming candidate as part of this accepted intake.

## 6. All-degree response, genuine finite progress and the obstruction that remains

DI correctly retains the complete original mask in
\[
 \operatorname{Tail}_d\le C\alpha^3\varepsilon_NV_X
 +\sum_{k>d}c^{-k}\mathcal R_k,
\quad
 \mathcal R_k=\sum_{|S|=k}\pi_S E[1_{\mathsf G(B^{(S)})}
                       |r_{S,B^{(S)}}|^2].
 \tag{IQ7}
\]
The forced tuple conditions only the independent mask. Its full good indicator and optimizer against every lower raw degree remain inside. Unforced FB probability cannot replace each forced bad probability. Fixed-scale summability \(V_X(e^{m/c}-1)\), with m=sum pi, is valid and may grow with N; it is not a uniform tail bound.

The non-author DI review's RDI11 is a genuine additional consequence. Let \(Q_k\) synthesize true orthogonal quotient representatives, with \(Q_k^*Q_k=S_k\le u_kI\). Then \(r_k=Q_k^*P_kX\), so \(\|r_k\|^2/u_k\le\|P_kX\|^2\). Summing before averaging gives
\[
 \sum_{k\ge1}\frac{\mathcal R_k}{u_k}
 \le E[1_{\mathsf G}\|E[X\mid\sigma_B]\|^2]
 \le\min(1,\alpha)V_X,
\qquad u_k=k!g_0^{-k}.
 \tag{IQ8}
\]
For the second bound, sequential DSS posterior jumps cost at most F_v^2; averaging gives sum pi_v F_v^2<=alpha V_X by the rank-one covariance operator bound. This is not a trace estimate or an assertion that Appell representatives are already orthogonal.

The weights in IQ8 decay factorially, while IQ7 needs growing c^{-k}. A bound on that weighted sum permits its mass to occur at arbitrarily high degree as dimension grows; it does not establish the tail needed in IQ7. This is a failure of the deduction, not an actual Ising counterexample. Likewise the proved drop constants d_k=k k!/(c g0)^k have a convergent reciprocal series, so they do not give a degree weight Lambda_k diverging under the DU/RY induction.

DI12 remains conditional on a uniform full Dirichlet/raw-degree form for the same q0 class and allowed pins. If proved, it would give \(\operatorname{Tail}_d/V_X\le C\alpha^3\varepsilon_N+\alpha/\Lambda_{d+1}\). A fixed-degree alpha^3 bound as alpha goes to zero would additionally require Lambda_{d+1} of order alpha^{-2}. The exactly computed product-dimer all-pins family has such a Jackson theorem while its ordinary top Schur decays exponentially; this correctly separates the two notions, without extrapolating product structure to actual critical marginals.

## 7. Limit order, attribution and stopping boundary

All finite proofs first fix N, alpha, finite source support and a finite observation window. The mask probabilities and good rule always use the original infinite-state covariance; finite free covariances are dominated by it. Fixed finite moments and nondegenerate finite Grams then pass the outer free-box limit. A positive summable source cutoff is removed by its deterministic l1 tail and projection contraction. Finally one coupled full mask is finite almost surely at each fixed N,alpha and eventually equals its observation restriction. Bounded projection energies and the stated fixed-scale response majorants give the needed dominated convergence. Only then are N and alpha varied. No simultaneous growing-volume/growing-degree optimizer limit is inferred.

The accepted new critical-model result is complete fixed-degree control, and the accepted finite interface is the original-law correction estimate IQ1. Native odd currents, sourced-plus-vacuum components, two-current collision laws, physical plane experiments and ordinary-fold allocation histories are not identified anywhere in this use. The new result offers no positive Gamma lower bound, contact entropy control, positive nonlinear excess, nonzero original Binder amplitude or proof of O1–O5.

All eight theorem/review texts and their declared publication transform have been read or verified as stated. Earlier NK/current, FC geometry, FB, and raw-degree reductions retain their precise previous reading boundaries. I did not freshly reread the whole ADC/DSS primary proofs, every susceptibility/IR source, the full historical TC chain, or the peer's numerical scripts/outputs. No gate, old checker or numerical enumeration was run; the peer's saved finite checks remain supporting calibration, not a premise substituted for the analytic proof. The cached preceding-publication receipt was read as provenance context, not independently re-audited in full here. Later c371/b444 contact or other unpublished candidates are outside this fixed-c70 intake.
