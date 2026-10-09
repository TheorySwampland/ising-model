# Independent review of local noise

Unit: Ising 3.3.7. Batch: 005. Reviewer: lattice_ward. Author of reviewed manuscript: root.

Decision: **PASS for LN1--LN17 with the manuscript's stated scope.** No mathematical correction was required.

## Reviewed object and independence

The complete [local-noise.md](../work/local-noise.md) was read and checked at SHA256
435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a,
17,136 bytes. This review applies to that exact mathematical draft; a later status or reference edit should be audited separately.

The reviewer independently investigated a Ward contact score in this batch. Before this review, root and the reviewer discussed the broad use of bounded local averages and conditional centering. Root also suggested a parity/Hoeffding simplification for the reviewer's Ward-field moment bound. Those exchanges are disclosed rather than described as untouched independence. The reviewer did not formulate LN1--LN17 or their infrared/weighted proofs. This is a nonauthor check of the entire local-noise argument and its source hypotheses. It is not an independent review of the reviewer's own Ward manuscript.

## 1. Signed infrared input and the critical free-state passage

The reviewer opened the complete primary PDF of Aizenman--Duminil-Copin--Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3), identified on its first page as version 3, 29 June 2014. The relevant read scope was Section 1.4, Proposition 1.3 and the listed nearest-neighbor reflection-positive interaction, and Section 3.3 from (3.13) through (3.19), including the zero-mode and free-boundary discussion.

For the unit nearest-neighbor interaction, the paper's energy \(E(p)\) is exactly \(2\sum_i(1-\cos p_i)=\varepsilon(p)\). The finite periodic estimate is a quadratic-form estimate for arbitrary real test vectors with an explicit zero-mode term. Section 3.3 removes that term at fixed \(\beta<\beta_c\) before taking the critical limit.

The signed-vector issue was checked explicitly. An entrywise comparison of free and periodic two-point functions cannot justify a signed quadratic inequality; the manuscript does not use that invalid implication. Instead every periodic thermodynamic subsequential limit at subcritical \(\beta\) is the unique Gibbs state, hence its finite covariance entries equal those of the infinite free state. For a fixed finite signed vector, entrywise convergence then gives convergence of its entire quadratic form. The continuum reciprocal-energy integral is finite in dimension three.

The critical limit is also valid without assuming a zero-mode conclusion at criticality. For each pair \(x,y\), finite-volume free correlations are increasing in volume and in \(\beta\), and continuous in \(\beta\). Thus
\[
 \sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}^{\rm f}(x,y)
 =\sup_\Lambda\sup_{\beta<\beta_c}G_{\Lambda,\beta}^{\rm f}(x,y)
 =\sup_\Lambda G_{\Lambda,\beta_c}^{\rm f}(x,y).
\]
This is the exact prescribed critical free covariance. On \(\beta\in[\beta_c/2,\beta_c)\) the infrared constant is bounded uniformly. Passing finitely many signed entries gives LN1. No unproved identification of arbitrary critical states is required for this argument.

## 2. Susceptibility upper bound

The shifted Gaussian convolution identity SD13--SD14 in the already approved [scale-density.md](../work/scale-density.md) was checked at the point where it is used. If \(|z|_\infty\le R\), each Gaussian convolution is bounded below by a constant times \(R^3\), uniformly for real \(R\ge1\), so positivity of \(G\) gives
\[
 v_R^TGv_R\ge cR^3\chi_R.
\]

The Poisson-sum upper bound is valid also at the faces and corners of the Brillouin zone. A finite number of nearest translates can have equal distance there, which only changes the constant; factoring a weaker Gaussian exponential leaves a uniformly summable tail. Therefore
\[
 v_R^TGv_R\le CR^6\int e^{-cR^2|k|^2}|k|^{-2}\,dk\le CR^5.
\]
The power \(R^5\) was checked by the change of variables \(k\mapsto k/R\). Combining with the lower bound gives \(\chi_R\le CR^2\).

The use of an infinite Gaussian source is justified: at each fixed \(R\), covariance sums converge absolutely by \(G\le1\) and \(\ell^1\) summability; Fourier transforms of truncations converge uniformly and the reciprocal dispersion is integrable. The argument makes no pointwise \(G(x)\le C/|x|\) claim.

## 3. FKG comparison and weighted averaging

The coordinate-oscillation argument in LN3 was independently expanded. For
\(U=\sum_i\ell_i(F)\sigma_i\) and \(V=\sum_j\ell_j(H)\sigma_j\),
all of \(U\pm F,V\pm H\) are increasing because every discrete derivative is nonnegative. The two equal-sign FKG inequalities add to
\(2\operatorname{Cov}(U,V)+2\operatorname{Cov}(F,H)\ge0\);
the two opposite-sign inequalities add to
\(2\operatorname{Cov}(U,V)-2\operatorname{Cov}(F,H)\ge0\).
All cross terms cancel exactly. This proves the stated absolute bound without parity or monotonicity of \(F,H\).

For provenance the reviewer also read Joel Lebowitz's original [1972 author-hosted PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_90.pdf), Section I, Lemma 1 and its monotone-domination proof. That paper is a valid antecedent for the comparison mechanism. The manuscript includes the entire finite-function argument it actually needs.

For LN5, the envelope \(e_N(x)=N^{-3}(1+|x|_\infty/N)^{-M}\) has a uniformly bounded lattice sum for every real \(N\ge1\), \(M>3\). Splitting the convolution into the two regions in which one argument has size at least half the displacement proves LN6. A fixed shift is absorbed by a constant, including when \(N\) is near one.

LN3 reduces the variance to finitely many positive shifted covariance sums. Their inner ball contributes \(CN^{-3}\chi_N\le C/N\). The dyadic annuli contribute
\(CN^{-1}2^{j(2-M)}\), a summable series. Thus the variance is \(O(N^{-1})\), and the stated \(L^2\) rate is \(O(N^{-1/2})\). Signed weights are handled by their absolute envelope; no positivity of the actual profile is assumed. Uniform fixed-\(N\) convergence of the weighted local sum justifies the covariance rearrangement. The proof also handles the stated finite collection of shifted Schwartz products.

## 4. Local-force consequences

The Gaussian normalized weights \(a_x^2/S_N\) satisfy the LN4 envelope; division by the fixed \(\nu>0\) changes only a constant. Therefore LN8 follows directly from LN5.

The previously approved critical lower bound gives \(V_N\ge cN^4\), so \(\epsilon_N^2\le CN^{-4}\) and \(r_N\le\epsilon_N^2\). Substitution into the precise previous trapezoid bound SB24 gives LN9 with its stated test class. The pointwise coefficient is the actual
\(b_x=1-\sigma_xm_x\), not its conditional average \(1-m_x^2\).

For LN10 the reviewer checked the exact previous identity SB28:
\[
 E[(B_N-Y_N)(Y_N^3-3Y_N)]
 =D_N+3\operatorname{Cov}(\Gamma_N/d_N,Y_N^2)-2r_N.
\]
Since \(EY_N^2=1\) and \(EY_N^4\le3\), the covariance is bounded by \(\sqrt2\,\gamma_N\). This gives the claimed \(O(N^{-1/2})\) error. The subsequent combination with SD7 and the actual SD26 logarithmic cutoffs preserves the endpoint-law convention and adds the two errors. It supplies no sign or positive amplitude.

These are new consequences of the quantitative local average; the prior batch's already approved finite algebra was not rerun.

## 5. Cylinder carré and generator factors

For a heat-bath clock of rate one, the actual spin-flip rate is \(b_x/2\). The pointwise carré of two functions is therefore
\[
 \Gamma(F,H)=\sum_x\frac{b_x}{4}
                  [F(\sigma^x)-F(\sigma)]
                  [H(\sigma^x)-H(\sigma)].
\]
For a linear source the jump is \(-2\sigma_x a_x\). This reproduces exactly the coefficient \(b_xa_{x,i}a_{x,j}\) and hence the deterministic noise matrix in LN13 after multiplying by \(\theta_N=V_N/(\nu N^3)\). The reference variance cancels; no individual normalization of each probe is silently introduced.

The deterministic Riemann-sum error is \(O(N^{-1})\) for Schwartz products at all real \(N\). The random part has the \(O(N^{-1/2})\) rate from LN5. Bounded first derivatives multiply this random error without requiring independence or a higher covariance norm.

For \(C_b^2\) cylinders the product of the two first-order Taylor expansions has pointwise remainder
\(C(|\boldsymbol a_x|^3+|\boldsymbol a_x|^4)\).
The weighted lattice sums are
\[
 \theta_N\sum_x|\boldsymbol a_x|^3\le CV_N^{-1/2},
 \qquad
 \theta_N\sum_x|\boldsymbol a_x|^4\le CV_N^{-1}.
\]
Using \(V_N\ge cN^4\) gives \(O(N^{-2})\), smaller than the local-average error. The remainder is uniformly bounded in the spin configuration, so the manuscript's \(L^2\) strengthening of LN14 is valid, not merely its displayed \(L^1\) conclusion.

For LN16, the second-order Taylor term at a flip is
\(2\boldsymbol a_x^TD^2\Psi\,\boldsymbol a_x\).
Multiplication by \(b_x/2\) gives Hessian coefficient exactly one. The third-order remainder has the same \(O(N^{-2})\) bound, and replacing the random matrix by its deterministic limit costs \(O(N^{-1/2})\) in \(L^2\). The drift term is retained exactly.

There is no domain gap at a fixed \(\ell^1\) source. Truncated linear sources converge uniformly. For a bounded-derivative cylinder, its generator sum is absolutely bounded by a fixed constant times \(\sum_x|\boldsymbol a_x|\); differences between truncated generator sums converge uniformly by the same summability and the continuity/Lipschitz estimates on the derivatives. The closed generator construction already adopted in this unit therefore includes the cylinder. No dynamic scaling limit is used in this argument.

## 6. Limit and scope

For a convergent finite source vector, the integrand in LN17 is bounded continuous. LN14 plus ordinary weak convergence therefore proves precisely the displayed convergence of energies on the prescribed cylinder lifts.

This does not establish Mosco convergence, closability of the eventual form, convergence of the drift, semigroup convergence, or a stationary stochastic PDE. The manuscript expressly keeps those requirements open. In particular a constant local noise matrix and a different physical covariance are compatible with Gaussian fields having a nonlocal drift, so no non-Gaussianity certificate is inferred.

The failed proposed even-observable \(G^2\) comparison is not used in the proof. The incorrect initial arXiv guess and failed PDF path are transparently recorded as retrieval failures. No numerical testing is necessary for the analytic claims reviewed here; none was performed.

## Final assessment

LN1--LN17 pass with the exact model, boundary prescription, signed-profile class, real-scale quantifier, source normalization, flip-clock convention, and limitations stated in the frozen manuscript. The quantitative \(N^{-1/2}\) local averaging estimate and the \(N^{-2}\) deterministic cylinder jump error are established. The original spin conformal-limit problem remains open.

