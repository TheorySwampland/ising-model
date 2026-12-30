# Independent review of the quantitative matched-reference cubic reduction

2026-10-08 UTC. Ising 3.3.4, batch 13. Reviewer: cumulants13. **Non-author review of MF.** I did not write the MF manuscript or supply its new combination. I independently reconstructed it after the root's proposed argument and the late peer source intake, checked its parameter and reference changes, and gave review comments about the moment margin and fixed-strength scope.

**Verdict: PASS for the exact MF v2 bound below, including MF1–MF13 and all stated source, window and scale passages.** I read the entire manuscript and the complete current MG/MP main texts and coordinating audit. No mandatory mathematical repair was found in v2. This review also reconstructs the particular finite MG/MP mechanisms used by MF; it does not replace the peers' separate full non-author reviews or claim their provenance as this unit's discovery.

MF provides an explicit uniform quantitative bound at all sufficiently small strengths, with an entire higher-tail error of order \(\alpha^2\) after cubic normalization. Its fixed-positive-strength limit is deliberately distinguished from the stronger qualitative Binder-vanishing implication already proved by the peer MP theorem. Neither statement supplies a positive limiting Binder amplitude or the original complete conformal-limit solution.

## RMF1. Exact object, version history, and peer source identities

Reviewed [matched-cubic-complete-response.md](matched-cubic-complete-response.md), v2:

- **13507 bytes / 211 LF**
- SHA256 **7f138e15c64aba199023056acbfc3ee902ec83a052283a7fec7ccb3315f1f533**
- Git blob **244b1c4cd61d409eafc6149454be5d3f7b95822e**
- Author: root; posterior13's separately rediscovered variable-amplification combination is disclosed in the manuscript as a contribution check, not a non-author review.

I first read v1, then checked the complete diff and reread all of v2. Root's preserved v1 has 13246 bytes / 211 LF, SHA256 de4f971178eb4d8666521f406475f365442d1325f80902a722106d760c04dee2, blob 26fb020f95da3afc9633d9e4b5b857a0d5531caa. The changes are eight restored LaTeX spacing-command backslashes, the explicit \(4\eta<1\) parenthesis, and the posterior13 contribution sentence. No mathematical theorem or estimate changed. This PASS refers to v2.

The new peer checkpoint is commit [26ebc3e8e93ce3faa28c11520a2e28e4aba868c7](https://github.com/TheorySwampland/ising-model/commit/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7), complete tree **6ec83cf6e6d01aa934d2c44a650fbce18c035067**. I independently checked each of the following actual cached byte strings against its entry in that tree:

| Source in 3.3.3/work/ | Bytes / LF | SHA256 | Git blob | Actual reading and role |
|---|---:|---|---|---|
| [MG](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-moment-budget.md) | 18016 / 358 | 14016e019a6b269dc71bbb59a37ccc318af2f558ad8c59c2ec0eb516baf1c0c4 | 669969ee848daa645285c6cedcfd8b4a15bc8824 | Complete published body; applied finite Fisher, Hessian, tilt, moment and triangle arguments independently reconstructed |
| [MP](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md) | 22379 / 346 | 560f40dd1d5c66b40a1bd54f798f0e28e45e29961aa9560721618bc30ed90531 | 048f2557b0e8d47fe43b66fd553752cd8e736916 | Complete published body; exact matrix transfer, finite source budget and matched third-layer interface independently reconstructed |
| [Coordinating chain audit](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-chain.md) | 11796 / 94 | 04c5be48eab265fdf713306e0e6c7f5a9f86d61c81b9d9928e1343aacbaecc39 | 098d11446cb7d3ce8fcd18875f32ca1933eef24a | Complete; contribution/adoption record, whose author participated in MG and authored MP |

The caches are root13-late-matched-reference-moment-budget.md, root13-late-matched-reference-complete-posterior.md, and root13-late-review-matched-reference-chain.md in scratch. They were fetched through the GitHub plugin by root and remained read-only. The two separate peer review bodies and their frozen archive were not freshly read by this reviewer; the coordinating audit's account of them is not presented as another independent review.

## RMF2. The model and the two reference measures

The source, prior and sequence are unchanged: the critical free zero-field nearest-neighbor Ising state, full positive Gaussian weights \(w_x=e^{-|x|^2/(2R^2)}\), original SB/SQ integer radii, \(X=\sum_xw_x\sigma_x\), \(\lambda=E[X\sigma_0]\), \(V=EX^2\), and \(\delta=-\kappa_4(X)/(2V^2)\). The actual diagonal precision is \(s_i=\alpha w_i/\lambda\), matched erasure probability \(s_i/(1+s_i)\), and all microscopic observations and absence flags remain retained.

For a finite observation set, let \(u=\sqrt S\,\sigma\), \(A=Euu^T\), \(f=EXu\), \(C=I+A\). The actual output law is \(p=\mathcal L(u+Z)\); the new Gaussian reference is \(Q=N(0,C)\). Whitening \(z=C^{-1/2}Y\) is a finite invertible change of coordinates. It neither changes the prior to a Gaussian prior nor compresses the record.

The complete physical Gaussian linear predictor is \(b\cdot Y\), \(b=C^{-1}f\). In whitened coordinates it is \((C^{-1/2}f)\cdot z\). Thus, with matched likelihood \(\nu\) and residual numerator \(r\), the exact identity
\[
\Delta_G=P_G-q_G
=E_p\big|E[X\mid Y]-b\cdot Y\big|^2
=\int r^2/\nu\,d\gamma
\]
holds. The matched reference covariance is essential to the new moment budget; the earlier pure-noise square-trace estimate remains valid in its own reference.

## RMF3. Independent reconstruction of the applied MG budget

The retained primary spin input is DSS under arbitrary real fields, together with FKG:
\[
0\le \operatorname{Cov}_{H}(\sigma_i,\sigma_j)\le G_{ij}.
\]
Its finite setup and named theorem/corollary were directly checked earlier in this batch as recorded in RCP2. No fresh whole-paper DSS proof audit is claimed here. Every Gaussian posterior used below changes only fields because the precisions are diagonal and \(\sigma_i^2=1\).

The Brownian reveal martingale for \(\sigma_i\) starts at zero and has innovation coefficients \(\sqrt{s_j}\operatorname{Cov}_t(\sigma_i,\sigma_j)\). Therefore
\[
P_i=E|E[\sigma_i\mid Y]|^2\le\sum_js_jG_{ij}^2.
\]
The exact score relative to the matched Gaussian is
\[
\nabla_Y\log(p/Q)=\sqrt S\,m(Y)-AC^{-1}Y.
\]
Its coordinatewise squared norm is \(\sum_is_i(P_i-q_i)\), where \(q_i\) is the Gaussian linear prediction energy for \(\sigma_i\). The two summed terms satisfy
\[
\sum_is_iP_i\le\operatorname{Tr}A^2,\qquad
\sum_is_iq_i=\operatorname{Tr}(A^2C^{-1}).
\]
Subtracting gives \(J(p\Vert Q)\le\operatorname{Tr}(A^3C^{-1})\le\operatorname{Tr}A^3\). The cancellation precedes the estimate; no unsupported bound on the full covariance of the posterior means has been introduced.

If \(B=\sqrt S\,\operatorname{Cov}_Y(\sigma)\sqrt S\), its positive entries are bounded by those of \(A\), and taking absolute values of a test vector gives \(0\preceq B\preceq\kappa I\), \(\kappa=\|A\|\). The whitened relative Hessian is
\[
\nabla^2h=C^{1/2}BC^{1/2}-A,\qquad h=\log\nu.
\]
For \(\kappa<1\), its upper bound is \(\kappa C-A\preceq\kappa I\), and its lower bound is \(-A\succeq-\kappa I\). This does not assert \(B\preceq A\).

At likelihood tilt one, \(E_1|\nabla h|^2\le(1+\kappa)\operatorname{Tr}A^3\). On a fixed interval of tilts with \(\max(q,t)\kappa<1\), Poincaré and
\(\nabla|\nabla h|^2=2(\nabla^2h)\nabla h\) give
\[
\left|\frac{d}{ds}E_s|\nabla h|^2\right|
\le \frac{2\kappa}{1-\max(q,t)\kappa}E_s|\nabla h|^2.
\]
Gronwall transports the actual Fisher anchor to the reference and all required tilts. Applying Poincaré once more bounds the second derivative of \(\log E\nu^s\). The exact values at \(s=0,1\) are both zero, giving the positive and inverse moment bounds of MG18–MG19.

The distinction from the earlier noise-reference negative moments is respected: matched inverse moments require the displayed smallness margin for their order. The weak inverse second moment and the strong positive fourth moment are both within the chosen margins.

For the same SQ kernel, the triangle trace is bounded by a nested discrete shell sum. With smallest pair distance \(r\) and largest distance \(D\), \(1\le r\le D\lesssim R\), the measure cost is \(C(r/R)^3(D/R)^3\), while the kernel cost is \(C(R/r)^{3/2}(R/D)^3\). Their product is \(C(r/R)^{3/2}\), whose nested dyadic sum is finite. The \(r=1\) bin includes exact contacts; large \(D\) leaves two bounded kernel factors and an integrable single factor. This verifies the needed scale-uniform
\[
\|A\|\le\alpha,\qquad \operatorname{Tr}A^3\le K\alpha^3
\]
without removing or misusing the logarithm in the separate square-trace estimate.

## RMF4. Exact matrix degradation at variable amplification

Choose one \(0<\eta\le1/64\), then \(\alpha_0\le\eta/[6(1+\eta)]\), and set \(\rho=\eta/\alpha\). The stronger channel uses precision \(\rho S\) on the same prior and target. The physical degradation
\[
Y_1=\rho^{-1/2}Y_\rho+\sqrt{1-\rho^{-1}}\,Z'
\]
is exact conditional on every spin configuration. In the two finite whitened reference coordinates it has cross-covariance
\[
M=\rho^{-1/2}C^{-1/2}C_\rho^{1/2},\qquad C_\rho=I+\rho A.
\]
These matrix factors are functions of \(A\), so they commute and \(M\) is symmetric. Thus the same Gaussian kernel is reversible with respect to the standard reference. Its operator square satisfies
\[
M^2=\frac{I+\rho A}{\rho(I+A)},\qquad
\|M\|^2\le\frac{1+\eta}{\rho}
\le1/6.
\]

The target numerator and likelihood transfer separately by \(\Gamma_M\). For the linear part, Gaussian integration by parts gives
\[
\Gamma_M(z\nu_\rho)
=Mz\,\Gamma_M\nu_\rho+(I-M^2)\Gamma_M\nabla\nu_\rho.
\]
Since \(M\bar f_\rho=C^{-1/2}f\), subtracting the weak optimizer yields
\[
r=\Gamma_M\{r_\rho+a_\rho\cdot\nabla\nu_\rho\},
\qquad a_\rho=(I-M^2)\bar f_\rho.
\]
The correction has the stated positive sign. No inverse-\(M\) bound or hidden power of \(\rho\) enters. The reference conditional expectation is the correct adjoint of the physical degradation because of the symmetric Gaussian coupling.

## RMF5. The source estimate stays uniform as \(\rho=\eta/\alpha\) grows

The joint covariance block gives \(ff^T\preceq VA\), hence \(|f|^2\le\alpha V\). DSS for the original nonnegative target bounds its posterior gradient in physical coordinates by the vector \(\sqrt\rho\,f\). Whitening costs \(\sqrt{1+\eta}\); the stronger linear predictor costs at most \(\sqrt\rho\,|f|\). Consequently the odd residual \(g_\rho\) has Lipschitz constant at most
\[
(\sqrt{1+\eta}+1)\sqrt\rho\,|f|
\le C\sqrt{\eta V}.
\]
Its reference mean is zero by parity. Gaussian Poincaré applied to \(g_\rho\), then to \(g_\rho^2\), gives \(Eg_\rho^2\le L_g^2\) and \(Eg_\rho^4\le5L_g^4\).

For the stronger covariance, \(\|\rho A\|\le\eta\) and \(\operatorname{Tr}(\rho A)^3\le K\eta^3\). The fixed margin \(4\eta<1\) therefore gives \(E\nu_\rho^4\le C_K\). The transported Fisher anchor gives \(M_0=E|\nabla h_\rho|^2\le C_K\eta^3\). A further reference Poincaré estimate yields
\[
E|\nabla h_\rho|^4
\le M_0^2+4\eta^2M_0
\le C_K(\eta^6+\eta^5).
\]
Its proof uses the operator Hessian bound and the Fisher anchor, rather than a pointwise estimate involving the observation dimension.

Also \(|a_\rho|^2\le|\bar f_\rho|^2\le\eta V\). Cauchy–Schwarz now gives
\[
\|\nu_\rho g_\rho\|_2^2\le C_K\eta V,
\]
\[
\|a_\rho\cdot\nabla\nu_\rho\|_2^2
\le C_K\eta V(\eta^6+\eta^5)^{1/2}
\le C_K\eta V.
\]
Hence \(\|B_\rho\|_2^2\le C_K\eta V\). All constants in this step can indeed be chosen uniformly for \(0<\eta\le1/64\). The eventual tail constant may involve \(\eta^{-4}\); MF displays that dependence and then fixes \(\eta\) once. There is no uniformity claim as \(\eta\downarrow0\) for the final tail constant.

## RMF6. Entire degree-at-least-five tail in the actual weighted norm

The numerator \(r\) is odd and its first Hermite coefficient vanishes by exact physical linear regression. The Gaussian operator commutes with each total-degree projection. Thus
\[
r-\mathsf H_3r=\Gamma_M\Pi_{\ge5}B_\rho.
\]
The right-hand side is the entire higher tail; no limiting raw-spin degree theorem is needed.

Since \(\|\sqrt3M\|\le1/\sqrt2<1\), factor
\(\Gamma_M=\Gamma_{I/\sqrt3}\Gamma_{\sqrt3M}\).
The already independently checked Gaussian \(L^2\)-to-\(L^4\) hypercontractive inequality, followed by the degree-five tensor multiplier bound, gives
\[
\|r-\mathsf H_3r\|_4^2
\le(3\|M\|^2)^5\|B_\rho\|_2^2
\le C_K3^5(1+\eta)^5\eta^{-4}\alpha^5V.
\]
The exponent is five after squaring the degree-five multiplier; parity excludes degree four. This calculation is equally valid for the matrix contraction, since its tensor power on the \(n\)th chaos has norm at most \(\|M\|^n\).

The weak matched inverse second moment satisfies \(E\nu^{-2}\le C\) for all \(0<\alpha\le\alpha_0\). Hölder therefore gives
\[
\int |r-\mathsf H_3r|^2/\nu\,d\gamma\le C\alpha^5V.
\]
This pays the full denominator in the appropriate reference. An unweighted \(L^2\) tail has not been used as if it were the posterior energy.

## RMF7. Independent checks of the exact matched cubic coefficient

I checked MF11 by two finite identities. For the shorter one in MF, put
\(\mathcal R=X-b\cdot Y\), \(H=C^{-1/2}\), \(z=HY\).
The actual covariance of \(z\) is \(I\) and \(E[\mathcal R z_i]=0\). Therefore
\[
E[\mathcal R H_{ijk}(z)]
=\kappa_4(\mathcal R,z_i,z_j,z_k).
\]
Indeed the three Wick subtractions and the three fourth-cumulant pair products all vanish by the same linear orthogonality. Now
\(\mathcal R=X^\circ-b\cdot Z\), \(z=Hu+HZ\), and the spin/noise vectors are independent. Cumulants of their sum add; the Gaussian fourth cumulant is zero. This proves
\[
T_{ijk}=\kappa_4(X^\circ,(Hu)_i,(Hu)_j,(Hu)_k).
\]

The alternative generating identity from MP23 is
\[
\mathcal F_\gamma r(t)=
e^{-t^THAHt/2}
\{E[X^\circ e^{t^THu}]-(Hb)^Tt\,Ee^{t^THu}\}.
\]
Its bracket has no constant or first-order coefficient, since \(EX^\circ u=b\). The Gaussian prefactor consequently creates no additional cubic term. The third derivative of the bracket gives the same fourth cumulant. Both checks keep the weak optimizer \(b=C^{-1}f\), rather than substituting the stronger one into this low-layer tensor.

The ordered-index Hermite norm is exactly \(\frac1{3!}\sum_{ijk}T_{ijk}^2\), with every repeated index included. This is the same multiplicity calculation checked in RCP4. Since \(\|H\|\le1\), tensor contraction does not enlarge the Hilbert–Schmidt norm.

For source control the previously checked weighted Neumann bound \(|w_x^\circ|\le Cw_x\) is sufficient. The sharper positivity sentence in MF is also valid for this source. In a finite source set containing the observations, its normalized residual vector satisfies \((I+K_0)z=\mathbf1\), where \(K_0\ge0\) and \(\|K_0\|_{\infty\to\infty}\le\alpha<1\). Then
\[
z=(I-K_0^2)^{-1}(\mathbf1-K_0\mathbf1)\ge0,\qquad
z=\mathbf1-K_0z\le\mathbf1,
\]
and hence \(z\ge(1-\alpha)\mathbf1\). This proves \((1-\alpha)w\le w^\circ\le w\); it does not assert that the inverse matrix is entrywise positive on arbitrary vectors.

The retained fourth-current/SB source interpolation thus yields
\[
\|\mathsf H_3r\|_2^2
\le C\alpha^3V\delta^{2/3}.
\]
Here \(\delta\) is the defect of the original full source, not that of its residual. Third-chaos hypercontractivity and the weak inverse moment give the same upper bound in the weighted norm. The weighted two-term square inequality proves the Gaussian part of MF1. No higher Ursell sign or fixed-degree FO hierarchy enters this quantitative derivation.

## RMF8. Erasure transfer and the ordered limits

The erasure comparison is the previously reviewed original EG/GLM bound
\[
|P_E-P_G|\le C\alpha^2V\sqrt L/R.
\]
Its single-pin and arbitrary-field hypotheses remain unchanged by the proof's auxiliary Gaussian reference. The actual experiments still have the original diagonal precision and rational erasure probability.

The complete mask-adaptive erasure linear class contains the common deterministic benchmark \(q_G\). Thus \(Q_{1,E}\ge q_G\), and
\[
0\le\Delta_E\le|P_E-P_G|+\Delta_G.
\]
Division by \(\alpha^3V\) gives exactly the erasure error in MF1. Equality of the linear optima or of the posterior laws is not assumed.

The finite proof can use a fixed positive source cutoff containing the finite observation set in a larger free box. Keep \(R,\alpha\), and hence \(\rho\), fixed. The prescribed infinite-state covariance supplies uniform operator and triangle-trace bounds by finite-free domination. First exhaust the free box; fixed finite Gaussian mixtures and their target densities converge. The physical energies converge by the bounded-source mixture estimate, while each fixed cumulant tensor and positive covariance matrix converges. The finite source cutoff is then restored using its deterministic \(\ell^1\) tail and projection contraction.

At that stage the state and the full source are the prescribed infinite ones, so the SB fourth tensor applies without a finite-domain monotonicity premise. Equivalently, the finite fourth-moment mass converges as in PC §8. Only then increase the observation set. The physical conditional means converge by the \(L^2\) martingale theorem, and finite linear spaces increase to their full closed span. The erasure mask remains the original complete mask.

One can pass the scalar finite-window energy inequality directly. There is no need to make window-dependent whitenings into a single martingale or assert that the countable Gaussian noise lies in \(\ell^2\). No countable gradient of the strengthened likelihood is required. After these passages the scale and the chosen strength schedule vary; \(\rho\) may differ between experiments while remaining fixed during each passage. Constants are uniform in the finite window, free box, \(R\) on the retained tail, and \(0<\alpha\le\alpha_0\).

## RMF9. Enlarged Binder-only interval, balance, and limiting quantifiers

Using the separately reviewed same-source, same-SQ native floor \(\delta_R\ge c_0R^{-1/2}\), one has \(R^{-1/3}\le C\delta_R^{2/3}\). The proposed interval
\[
\sqrt L\,R^{-2/3}\le\alpha\le R^{-1/6}
\]
is nonempty eventually because the lower/upper ratio is \(\sqrt L\,R^{-1/2}\to0\). Its upper endpoint tends to zero, so it lies below the one fixed \(\alpha_0\) on a uniform eventual tail. Each of the two MF1 errors is at most \(R^{-1/3}\), proving the claimed enlarged Binder-only upper bounds.

For the balanced schedule \(\alpha_R=R^{-1/3}L^{1/6}\), the ratios to the lower endpoint and from the upper endpoint are respectively
\[
(R/L)^{1/3}\longrightarrow\infty,\qquad
(R/L)^{1/6}\longrightarrow\infty.
\]
Both errors equal \(R^{-2/3}L^{1/3}\); their ratio to \(\delta_R^{2/3}\) is at most \(C(L/R)^{1/3}\to0\). MF12–MF13 are therefore correct. The earlier BF interval is a subset of this one, so its already frozen conclusions remain valid.

More generally, the uniform MF1 inequality proves Gaussian normalized-gain vanishing whenever \(\delta_R\to0\) and \(\alpha_R\to0\) on the retained radii. Erasure also requires \(\alpha_RR/\sqrt L\to\infty\). The strength need not be chosen using the unknown defect.

At fixed positive \(\alpha\), MF1 leaves a fixed \(C\alpha^2\) remainder. The peer MP theorem separately proves the qualitative vanishing statement by fixing a degree, taking the Binder-vanishing scale limit, and then increasing that degree. MF explicitly preserves this distinct order of limits and gives the peer theorem its correct scope and priority. No existence of a Binder-vanishing subsequence is asserted.

## RMF10. Certificate boundary and source record

The new combination passed here is variable amplification of the peers' matched-reference channel, retaining only the cubic tensor and estimating the entire higher tail uniformly at small actual strength. MG's matched Fisher cancellation, its moment theorem, its triangle budget, and MP's exact matrix Gaussian transfer remain credited peer results. The earlier PT/PC pure-noise proofs remain frozen and valid; MF does not recast them as prior proofs of the peers' fixed-strength theorem.

The source and version record cumulants13-matched-review-sources.json includes the late complete-tree binding, historical MF v1/v2 difference, actual reading depths, the adopted native-floor certificate, and this review's output identity. The older [PC/PT/SW review](review-full-posterior-cubic-reduction.md) and [BF review](review-binder-only-complete-response.md) retain their own exact frozen objects and roles. This reviewer did not edit any author manuscript, frozen earlier review, or other unit, and made no commit or forum post.

The native floor is used with the limited provenance and reading scope already recorded in RBF1; its complete primary-paper history and checker execution are not newly repeated here. The Gaussian hypercontractive constant was fully reconstructed earlier in RCP7. The new MG/MP main bodies and their coordinating audit were read completely; their separate non-author reviews and publication archive were not newly read. No numerical experiment was used for any uniform tail or limiting assertion.

No independent positive normalized complete gain, positive Binder liminf, fixed pure-power full-mesh field limit, or full Möbius covariance has been proved by this combination. These remain the original research frontier beyond the reviewed upper response bounds.
