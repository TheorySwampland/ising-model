# Root reconstruction and scope of research batch 22

Unit **Ising 3.3.2**, 2026-10-07 UTC. This report continues the actual published batch-21 commit **76bb137fbaa4b37527ad948e6eb10d8d02e0b08a**. The original fixed-power, full-sequence non-Gaussian conformal-limit proposition is unresolved.

The batch proves two actual-model statements: a full Gaussian-profile observation score calibrated to the original \(B_N^2\), and macroscopic spread of the normalized four-point defect on a positive logarithmic density of scales. Root read both complete final proofs, both complete non-author reviews, and independently reconstructed the steps described here. The [source record](../input/batch22-resumption.md) distinguishes the new work from retained inputs and bounded antecedent searches.

| Final manuscript or independent review | Bytes | SHA256 |
|---|---|---|
| work/bulk-gaussian-reveal-calibration.md | 24237 | 4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef |
| work/review-bulk-gaussian-reveal-calibration.md | 15229 | 9e4a84c29a0d6adc8c3877e471ef39d59262632a81e17e4a16fd995ff3beb8ad |
| work/normalized-fourth-macroscopic-spread.md | 15413 | f047ea493edce954fb42ea079de8446dd004d58236955dd31993ae8931809f1c |
| work/review-normalized-fourth-macroscopic-spread.md | 12960 | 09fc13690b69d0ffc0197bd5dcebaafabd4adfd53ffab986164e4871c1063204 |

## 1. Exact target and normalization

The microscopic state remains the prescribed infinite free, zero-field, unit-coupling nearest-neighbor critical Ising state on \(\mathbb Z^3\). Let
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
W_N=\sum_xw_N(x),\quad
V_N=E(w_N\cdot\sigma)^2,\quad
X_N=(w_N\cdot\sigma)/\sqrt{V_N},\quad
B_N=-\kappa_4(X_N)=3-EX_N^4.
\]
Every large real width is permitted; this is not a selected integer sequence. The fixed-scale quantity \(B_N\) is strictly positive, with \(B_N\le2\). The retained stronger weak lower estimate \(N^{3/4}\log(2+N)B_N\to\infty\) is not replaced by a constant lower bound. Neither normalizing a fourth tensor by \(B_N\) nor calibrating an observable to \(B_N^2\) produces such a constant.

The target still requires one \(\Delta\in(1/2,1)\) and one fixed positive pure-power amplitude, full convergence for all real meshes in \(\mathcal S'\), all real Schwartz mixed moments, non-Gaussianity, the specified scalar OS conjunction including clustering, smooth separated correlations and every allowed finite-image Möbius transformation. The two present results address neither the complete normalization problem nor that full conjunction.

## 2. Bulk observation: the source is the original Gaussian itself

The [BG proof](bulk-gaussian-reveal-calibration.md) uses the observation weight \(\rho=w_N\) on all of \(\mathbb Z^3\). Its operator normalizer is \(\lambda_N=(G*w_N)(0)\), which is comparable to the already controlled cube susceptibility. Set
\[
\nu_N=\frac{V_N}{N^3\lambda_N},\qquad
n_N=\frac{W_N}{N^3},\qquad
r_N=\frac{\nu_N}{n_N}.
\]
The exact Gaussian potential comparison \(w_N(x)\lambda_N\le(G*w_N)(x)\le\lambda_N\) gives \(W_{2,N}/W_N\le r_N\le1\); all three scalar normalizers have fixed two-sided bounds. This uses the original \(V_N\), not a newly adjusted finite-box variance.

The natural observation Hilbert space is \(\ell^2(N^{-3}w_N)\). Its covariance operator is positive self-adjoint and has nonnegative row sums at most one. Weighted Schur and the separate supremum-norm estimate therefore give both contractions needed in the proof. For a finite free box, the cut-off source still uses the same infinite-state \(V_N\); its variance is at most one. The identity
\[
T_\Lambda(1)=\sqrt{\nu_N}\,X_\Lambda
\]
holds exactly even before the free-volume limit. Consequently the mixed fourth amplitude in this observation direction is exactly \(\nu_N^{3/2}B_\Lambda\). The unknown mixed profile in batch 21 has been replaced by the original pure source.

At precision \(t_x=\alpha w_N(x)/\lambda_N\), the reveal probability \(t_x/(1+t_x)\) matches the Gaussian channel's first two conditional moments exactly. The finite mask covariance retains the checkerboard lower eigenvalue bound. The peer's random-inverse argument consequently compares the entire mask-dependent linear optimum with the complete Gaussian linear optimum. The bulk infrared square sum is
\[
\sup_y\sum_x w_N(x)G(x-y)^2\le CN.
\]
Inside distance \(N\), shell summation gives \(CN\); outside, \(G^2\le CN^{-2}\) and the full source mass is \(O(N^3)\). This is uniform in the center, including centers outside the Gaussian core. Thus
\[
0\le Q^R-Q^G\le C\alpha^2\varepsilon_N,\qquad
\varepsilon_N=N/\lambda_N=o(N^{-1/3}).
\]
The comparison does not concern the complete nonlinear posterior.

The exact resolvent \(g_\alpha=(I+\alpha C)^{-1}v\) replaces the truncated linear predictor. Its Neumann series converges in the supremum norm because the row norm is at most one. The resulting coefficient envelope is
\[
|\operatorname{coeff}_xT(g_\alpha)|
\le(1-\alpha)^{-1}\operatorname{coeff}_x X.
\]
No positivity of the resolvent coefficients is asserted. Entrywise positivity of the negative fourth tensor, including repeated labels, then bounds the mixed cumulant with \(T(g_\alpha)\) by the pure amplitude divided by \(1-\alpha\). For \(0<\alpha\le1/3\), the normal-ordered cubic has a residual score comparable to that original amplitude. Exact Gaussian linear optimality makes its optimally scaled gain exactly \(b_\alpha^2/S_\alpha\), where
\[
S_\alpha=6n_\Lambda^3\alpha^{-3}(1+O(\alpha)),
\qquad k_\alpha=b_\alpha/S_\alpha=O(\alpha^3B_\Lambda).
\]
There is no \(\alpha^5\) linear-truncation loss. Therefore the actual Gaussian gain is comparable to \(\alpha^3B_\Lambda^2\), even when that finite-scale amplitude is small.

The conditional Bernoulli third and fifth cumulants retain their spin factor. The full sixth-moment partition formula includes both the squared third cumulant and its correlations with the signal. Root and the non-author review reconstructed the bulk volume factors from the retained exact polynomials. Preserving \(k_\alpha=O(\alpha^3B_\Lambda)\) makes the unbaselined score error \(O(\alpha B_\Lambda d_N)\), where \(d_N=\lambda_N/N^3\le C/N\). Here this \(d_N\) is a microscopic observation scale; it is unrelated to the gradient response denoted \(d_N\) in the MS manuscript.

After subtracting the two complete linear optima, the actual bound is
\[
\left|\alpha^{-3}\mathfrak G^R_{N,\Lambda}
-\frac{\nu_N^3B_\Lambda^2}{6n_\Lambda^3}\right|
\le C\left(\alpha B_\Lambda^2+
\frac{\varepsilon_N}{\alpha}+
\frac{B_\Lambda d_N}{\alpha^2}\right).
\tag{R22.1}
\]
The random-inverse term is retained. Omitting it would incorrectly claim relative precision on a vanishing fourth amplitude.

## 3. Full infinite records and the simultaneous schedule

At each fixed \(N,\alpha\), \(\sum_x\pi_x<\infty\), so the actual infinite reveal mask is finite almost surely. Its count has every exponential moment. Tail factorial moments vanish as the observation window expands; the reveal coefficient of every bounded test is uniformly bounded at those fixed parameters. These facts justify sixth moments and all polynomial scores, not merely almost-sure existence of the record.

Under the unitary map to counting \(\ell^2\), the finite covariance kernel is \(\lambda_N^{-1}\sqrt{w_x}G_\Lambda(x,y)\sqrt{w_y}\). Entrywise convergence and summable \(w_xw_y\) domination give Hilbert–Schmidt convergence. The resolvent and cross vector converge in the observation Hilbert space; the uniform supremum envelope upgrades coordinate convergence to weighted \(\ell^1\) convergence. This passes the spin factors by finite truncation and the free-state local limit. For each realized full mask the finite inverse stabilizes to a bounded finite matrix; its optimized energy is at most the target variance. Dominated convergence therefore passes the complete mask-dependent optimum.

For the Gaussian record, the weighted noise series converges in \(L^2\) for every Hilbert-space test, and the spin part is absolutely summable. Its covariance norm is equivalent to the Hilbert norm. Its range is closed and the coordinate tests are dense, identifying the complete closed linear span of the countably many primitive observations. This proves that the infinite resolvent remains the complete Gaussian linear optimum. It is not an unproved interchange of an infinite supremum and a cutoff limit. No nonlinear posterior convergence is used.

Consequently R22.1 holds in the actual infinite state. Define
\[
\mathcal S_N(\alpha)=6r_N^{-3}\alpha^{-3}\mathfrak G_N^R(\alpha).
\]
With the same source at every real \(N\) and \(\alpha_N=N^{-1/6}\),
\[
|\mathcal S_N(\alpha_N)-B_N^2|\le CN^{-1/6},\qquad
\int_{N_0}^\infty|\mathcal S_N(\alpha_N)-B_N^2|\frac{dN}{N}
\le CN_0^{-1/6}.
\tag{R22.2}
\]
Measurability follows from the explicitly constructed fixed-scale limits. No selected sequence is integrated. The expected number of revealed sites is finite at every width and lies between constants times \(N^{5/6}\) and \(N^{3/2}\), with a strict little-o upper refinement. No rate is assigned to an unspecified susceptibility slowly varying factor.

The result is an **absolute** calibration. Dividing its strength-uniform estimate by \(B_N^2\) would leave the unresolved terms
\[
\alpha+\frac{\varepsilon_N}{\alpha B_N^2}
+\frac{d_N}{\alpha^2B_N}.
\]
The existing weak Binder lower bound does not make these small. Likewise, a positive tail lower bound for the calibrated score is equivalent to a positive tail lower bound for \(B_N\), but neither is supplied. The scale-integrable calibration error is not the signed Gaussian scale forcing GS12. The fixed-scale strictly positive Gaussian cubic gain cannot simply be transferred to arbitrarily small-strength reveals, since its complete-linear mismatch is order \(\alpha^2\).

## 4. The normalized fourth endpoint law must spread on many scales

The [MS proof](normalized-fourth-macroscopic-spread.md) retains the actual positive tensor
\[
K_4(x_1,x_2,x_3,x_4)=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4}),
\quad 0\le K_4\le2,
\]
and the probability with weights \(\prod_iw_N(x_i)K_4/(V_N^2B_N)\). Every ordered repeated tuple is present. This probability is not the sourced-plus-vacuum component mixture in the clock theorem. The invariant relative radius is
\[
U_N=\frac1{4N^2}\sum_{i<j}|X_i-X_j|^2,\qquad q_N=E_{\Pi_N}U_N.
\]

Writing \(x_i=a+v_i\), \(v_1=0\), is an exact ordered lattice change of variables. Gaussian square completion gives a conditional discrete common-center sum
\[
\Theta_N(\bar v)=\sum_{a\in\mathbb Z^3}e^{-2|a+\bar v|^2/N^2}.
\]
The complete Poisson series, including its phase, has logarithmic derivative \(3+O(e^{-cN^2})\) uniformly in \(\bar v\). Direct differentiation of the actual raw fourth source sum therefore gives
\[
\partial_{\log N}\log(V_N^2B_N)=3+q_N+O(e^{-cN^2}).
\tag{R22.3}
\]
This uses the actual conditional center and needs no replacement by a continuous center. The separate Radon–Nikodym comparison with the old rooted relative law is also explicit; its exponentially small error absorbs the crude nine-dimensional polynomial moment bound.

The previously proved flow is \(12-12d_N/B_N+e_N/B_N\), with \(d_N\ge0\) the fourth gradient response and an exponentially small \(e_N\). Its sign comes from the fixed-pair Hessian, not entrywise negativity with signed coefficients. The old weak Binder lower bound makes \(e_N/B_N\) absolutely logarithmically integrable. The old primitive and growth bounds already give the mean interval
\[
\frac16\le\liminf\operatorname{av}_{\log}(d_N/B_N)
\le\limsup\operatorname{av}_{\log}(d_N/B_N)\le\frac{49}{144}.
\]
Root rechecked its arithmetic from \(V_N\le CN^5\), \(V_N/N^{13/3}\to\infty\), \(B_N\le2\), and the retained lower Binder exponent. These endpoints are credited old estimates.

Combining with R22.3 yields
\[
q_N=9-12d_N/B_N+\eta_N,\qquad
\int|\eta_N|\frac{dN}{N}<\infty,\qquad
\frac{59}{12}\le\liminf\operatorname{av}_{\log}q_N
\le\limsup\operatorname{av}_{\log}q_N\le7.
\]
Since \(0\le q_N\le9+|\eta_N|\), the set \(E_a=\{q_N\ge a\}\) has lower logarithmic density at least
\[
\frac{59/12-a}{9-a}\quad(0<a<59/12).
\]
In particular \(E_2\) has lower density \(5/12\). This is a statement about a set of real widths, not every individual large width.

The already reviewed source comparison gives \(E_{\Pi_N}\exp(\sum_i|X_i|^2/(4N^2))\le81\). It retains the raw fourth normalizer and has no inverse Binder loss. Since \(U_N\) is bounded by that total radius,
\[
E[U_N;U_N>64]\le81\cdot64e^{-16}<1/2.
\]
On \(E_2\), split the mean below one, between one and 64, and above 64. This gives
\[
\Pi_N(U_N\ge1)\ge1/128.
\tag{R22.4}
\]
The tail calculation is necessary: a mean lower bound alone would not force mass away from the full diagonal.

## 5. The limiting support statement and its limits

Batch 21 proved compactness of the normalized positive tempered kernel \(\mathfrak T_N=-\kappa_4/B_N\), with original variance normalization and \(\mathfrak T_N(g^{\otimes4})=1\). Choose an unbounded sequence in \(E_2\), then a convergent kernel subsequence. The Gaussian-weighted measures are exactly the rescaled probabilities \(\Pi_N\). Smooth approximation and the local mass bound give vague convergence, while the exponential tail and normalized Gaussian test retain total probability. The passage is therefore weak convergence of probabilities.

The set \(\{U\ge1\}\) is closed. The correct closed-set inequality is
\[
\int_{\{U\ge1\}}\prod_i g(u_i)\,\mathfrak T(du)
\ge\limsup\Pi_N(U_N\ge1)\ge1/128.
\]
This proves existence of at least one normalized fourth tangent with mass off the full four-point coincidence diagonal. A compact smooth witness follows after a fixed tail cutoff. Root and a separate targeted third reader both checked this weak-limit direction.

The result only forces at least one separated pair. It does not rule out two coincident pairs, a triple coincidence with a distant point, or mass on other proper partial diagonals. It does not say every tangent spreads this way. If \(B_N\to0\) on the entire tail, the selected tangent is a noncontact first correction to a Gaussianizing field sequence in the SD sense. A particular previously specified Gaussianizing subsequence need not meet \(E_2\). These quantifiers are preserved in the main manuscript and overviews.

The old mesoscopic collision estimate \(C(1+R)^3/(N^3B_N)\) still has an inverse amplitude loss at a fixed continuum fraction of the scale. No removal of that factor, smooth separated kernel, full rotation or conformal covariance follows. A normalized noncontact correction is fully compatible with a vanishing unnormalized fourth cumulant.

## 6. What is genuinely advanced and what remains to do

The observation calculation now has the original Gaussian source in every signal leg, an exact complete linear resolvent, a genuine full infinite observation record, and a strength/scale schedule with integrable absolute error. The spread result extracts a quantitative geometric consequence and a noncontact normalized tangent from already proved source-flow bounds. Both are unconditional results for the prescribed state within the retained audited inputs.

The immediate missing inputs remain substantive. For the observation route, the complete-linear mismatch currently prevents a relative comparison when \(B_N\) is small. A direct mask-residual cubic construction or a stronger tensor-weighted inverse estimate would need to keep its actual law and error budget. Even a successful relative calibration would still need a positive response bound to prove non-Gaussianity. For the current route, susceptibility-scale mass of an augmented component and a finite deletion-time bound have not produced native capacity, connected-support likelihood integrability or a positive original-variance surviving-pair covariance jump.

Independently, fixed-power amplitude and full-field uniqueness remain unresolved. The true signed Gaussian scale primitive cannot be replaced by the present observation error, absolute source-transport variation or a bounded endpoint identity. No result in this batch changes the open status of the original five obligations.

## 7. Review, preservation and publication record

The [bulk review](review-bulk-gaussian-reveal-calibration.md) and [spread review](review-normalized-fourth-macroscopic-spread.md) are by a non-author who read both complete manuscripts. The bulk introductory word “relative” was corrected to the precise absolute-error statement before final freezing. Root read the final versions completely and both review texts. The third-reader spread check is narrower and is identified as such.

All 496 earlier own files were verified against the actual published tree. Exactly five overview paths receive additive new sections; their entire historical bodies can be reconstructed byte-for-byte. Every other published own proof, review and metadata file is preserved. The declared new artifacts and their hashes appear in the [source index](../input/batch22-source-index.json); the [artifact report](../checks/batch22-artifact-report.json) covers identities, links and scope, not mathematical truth.

Publication uses a fresh main parent, a base-tree construction containing only declared own paths, a full recursive-tree comparison, a non-forced expected-head update and complete changed-file readback. No other unit, root guide or concurrent result is edited. A publication receipt is created after success, rather than predicting a commit hash in this frozen report. The already successful batch-21 receipt is included now. No new forum post is claimed in this source freeze.
