# Independent review of mesoscopic exclusion for the original cubic source

2026-10-07 UTC, batch 11. Reviewer: entropy11. Author of the main object: observation11.

**Verdict: PASS for MC1–MC24, with MC21–MC24 remaining an explicitly conditional appendix.** No correction to the reviewed mathematical manuscript was required. The new unconditional statements are the source mass bound for the union of all three close-pair events and the resulting loss bound for the complete Gaussian cubic optimum. They do not prove a nonzero original magnetic fourth amplitude.

## 1. Reviewed versions, sources, and evidence boundary

The complete [mesoscopic-cubic-source.md](mesoscopic-cubic-source.md), including its appendix and source record, was read and independently reconstructed. Its reviewed version has **16,324 bytes / 299 LF**, SHA256 **6e25d89f8baf19463ee78ea96cee84472848fee115e86a92630c46d8034f14ce**, Git blob **9b5413d2908c8b08403910723066d1afa942fe0a**. This identity precedes any publication-status-only edit.

The finite Gaussian operator input is [OC](observation-critical-transfer.md), **34,718 bytes**, SHA256 **d741f5c62b88db8ea26808c3307829f89f7e99184b901fa018196c7f675d6067**, blob **6279eff8d6cbe2a07497fbffde17270511c9b711**. The reviewer previously read that entire mathematical object, independently reconstructed its proofs, and wrote [its complete non-author review](review-observation-critical-transfer.md). That review includes an independent exact rerun of the OC checker, giving the same 2,177 assertions and a byte-identical result. The present review uses the corrected, explicitly scoped OC theorem.

For the positive original-source envelope, the reviewer directly reread SO17–SO19 and the surrounding plane normalization, together with SO35–SO36. The [SO main](sparse-observation-equivalence.md) has 21,394 bytes, SHA256 **90b602c79259ad5b985f33e1be90400c46b7d74a91bd696524541df6eb8654e9**, blob **ce911f807040958e116d17113ce1d529c4325006**. The required inequalities were independently substituted into the present weights below. This does not claim a fresh full audit of every historical source of the SO positive quartic norm inequality.

For the all-real-scale input and the adoption check in §8, the reviewer read the complete peer 3.3.2 [AL main at the fixed source commit](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/all-scale-linear-observation.md): 23,495 bytes / 420 LF, SHA256 **c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817**, blob **102fe470303792220415117903743aed5a73e852**. The source tree is **bc88bef97e666436be5d298f290f406115721d8a**. Its all-real and strength-uniform calculations were checked directly; a peer review label was not used as a premise.

No standalone numerical checker was added for MC. Its new inequalities are consequences of a pointwise source bound, weighted counting, and an exact finite-dimensional compression. These proofs were checked directly. The OC finite checker calibrates the imported Gram algebra; it neither proves nor numerically tests the mesoscopic geometric estimate.

## 2. The original source and the pointwise envelope

The model and normalization in MC1–MC4 remain the original ones: a finite free outer box in the critical nearest-neighbor ferromagnet, the full Gaussian weights restricted only by that outer box, and a denominator \(\Gamma_{\lfloor N\rfloor}\) defined in the prescribed infinite free state. The denominator is held fixed during the outer limit. It is not replaced by the variance of the finite-box source.

Writing
\[
\mu_i=N^{-2}\rho_i,\qquad s=N/\sqrt{\lambda_N},
\]
gives
\[
\sum_i\mu_i s\,g_i\sigma_i
=\frac1{N\sqrt{\lambda_N}}\sum_i\rho_i g_i\sigma_i,
\qquad
k(i,j)=s^2G_H(i,j).
\]
The source tensor \(d=s^3\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)\) therefore has exactly the ordered-product norm stated in MC4. No \(1/6\) belongs in its definition.

The inherited uniform one-leg bound can be checked from its underlying scales:
\[
F_i=E_H[X\sigma_i]\le C_\rho\frac{\chi_{\lfloor N\rfloor}}{\Gamma_{\lfloor N\rfloor}},
\quad
\Gamma_{\lfloor N\rfloor}^2\asymp N^3\chi_{\lfloor N\rfloor},
\quad
\lambda_N\ge c_\rho\frac{\chi_{\lfloor N\rfloor}}N.
\]
Consequently
\[
sF_i\le C_\rho
\sqrt{\frac{\chi_{\lfloor N\rfloor}}{N\lambda_N}}
\le C_\rho.
\]
This uses the infinite-state susceptibility and finite-volume domination. No lower susceptibility bound for the finite free box is required.

For each of the three pairings, the finite four-point inequality bounds the positive-source sum separately. Thus
\[
-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)
\le2F_iG_H(j,k),
\]
and likewise after permuting \(i,j,k\). Taking the minimum after these three summations is valid; no interchange of a minimum with a signed sum is used. Multiplication by \(s^3\), followed by \(sF_i\le C_\rho\), gives MC9:
\[
0\le-d(i,j,k)\le C_\rho
\min\{k(i,j),k(i,k),k(j,k)\}.
\]
Repeated formal labels are covered by the same finite inequality as in OC. Positivity of the magnetic coefficients is essential both for the sign and for this envelope.

## 3. Weighted close-pair counting and the admissible distance scales

For the event \(|i-j|_\infty\le L\), use the \(k(i,k)\) member of the minimum. Then
\[
\begin{split}
\sum_{i,j,k}\mu_i\mu_j\mu_k
|d(i,j,k)|^2\mathbf1_{\{|i-j|_\infty\le L\}}
&\le \frac{C_\rho}{N^2\lambda_N^2}
\sum_i\rho_i
\left(\sum_{|i-j|_\infty\le L}\rho_j\right)
\left(\sum_k\rho_kG_H(i,k)^2\right).
\end{split}
\]
The scale factor is \(N^{-6}s^4=N^{-2}/\lambda_N^2\). It is important that the other pair covariance, involving the unrestricted third point, was selected; bounding only the close-pair covariance would not give the same summation.

The three remaining bounds are uniform:
\[
\sum_i\rho_i\le C_\rho N^2,\qquad
\sum_{|i-j|_\infty\le L}\rho_j\le C_\rho(L+1)^2,
\qquad
\sum_k\rho_kG_H(i,k)^2\le C_\rho\log(2+N).
\]
For the last one, finite-volume domination and the critical infrared bound give \(G_H(i,k)^2\le C(1+|i-k|)^{-2}\); a planar annulus of radius \(r\) contains \(O(r+1)\) lattice points. The sum is logarithmic, and the diagonal contributes only a constant. The other two bounds are elementary weighted lattice counting and are valid for real \(L\ge0\).

Each of the three pair events has this estimate. Adding them proves
\[
\|d\,\mathbf1_{D_{N,L}}\|^2
\le C_\rho\frac{(L+1)^2\log(2+N)}{\lambda_N^2}.
\]
Intersections of pair events do not need to be disjoint for this upper bound. In particular the result controls any one close pair, not merely triples of small diameter; the repeated-label union is contained when \(L=0\).

The all-real lower bound \(\lambda_N\ge c_\rho N^{1/3}\) implies that every \(L_N=N^\gamma\), \(0<\gamma<1/3\), has vanishing close-pair mass, with the stated squared error. The sharper strict divergence is not needed for those powers. For
\[
L_N=\lambda_N/[\log(2+N)]^{3/2},
\]
the cutoff diverges, and
\[
\frac{(L_N+1)^2\log(2+N)}{\lambda_N^2}
=O_\rho([\log(2+N)]^{-2}).
\]
The upper bound \(\lambda_N\le C_\rho N\) also gives \(L_N/N\to0\). The additional \(+1\) is absorbed because \(L_N\to\infty\).

These checks validate MC10–MC14 for all sufficiently large real scales and uniformly in the containing outer box. Substituting \(L=\eta N\) does not give a uniform vanishing bound as \(\eta\downarrow0\) from the available bounds on \(\lambda_N\). Thus the theorem excludes a growing range of lattice distances while leaving a shrinking physical range beyond it untreated.

## 4. Exact compression after the full linear elimination

The far-triple indicator is symmetric under permutations of all three indices. Multiplication by it is therefore an orthogonal projection \(P\) on the symmetric ordered tensor space. Its rank may depend on \(N,L\); the estimates do not use that rank.

The allowed feature class keeps every linear coefficient \(g\), while restricting only the cubic coefficient to \(\operatorname{ran}P\). Normal ordering a far triple produces linear contraction terms, but those belong to the retained complete linear feature class. Thus the restriction does not accidentally remove their linear compensations.

For a fixed cubic coefficient, minimizing over the full linear coefficient gives the same Schur form as in OC, now restricted to \(\operatorname{ran}P\). The correct quadratic operator is
\[
P\widehat S_\alpha P\big|_{\operatorname{ran}P};
\]
its inverse is generally different from \(P\widehat S_\alpha^{-1}P\). MC18 uses the former and the projected residual \(Pe_\alpha\), with exactly the factor \(\alpha^3/6\).

Since \(\widehat S_\alpha\succeq I\) and
\(\|\widehat S_\alpha-I\|\le C_\rho\alpha\), the compression has the same two estimates on its range. Its inverse norm is at most one. Furthermore
\[
\|Pe_\alpha-Pd\|\le C_\rho\sqrt{V_*}\alpha,
\qquad \|Pd\|\le C_\rho\sqrt{V_*}.
\]
The elementary estimate for its quadratic form gives
\[
\left|\alpha^{-3}(Q^G_{3,\mathrm{far}}-Q^G_1)
-\frac16\|Pd\|^2\right|\le C_\rho V_*\alpha.
\]
This also covers a zero-dimensional range by the zero-value convention.

Subtracting this estimate from the full OC25 estimate and using the orthogonal identity
\[
\|d\|^2-\|Pd\|^2=\|(I-P)d\|^2
\]
gives
\[
\alpha^{-3}(Q^G_3-Q^G_{3,\mathrm{far}})
\le \frac16\|(I-P)d\|^2+C_\rho V_*\alpha.
\]
The lower bound zero follows separately from inclusion of the feature spaces. MC12 then gives exactly MC20 after absorbing the uniform original-source variance constant.

The proof controls the loss of the complete Gaussian cubic optimum. It does not assume the optimal tensor is pointwise bounded, does not compare just a fixed trial, and does not identify the restricted optimum with the full posterior.

## 5. Limits, simultaneous strength, and the logarithmic error

At fixed real \(N\), the observation set is finite. The projection \(P_{N,L}\) is fixed during the free outer-volume limit. The original Gaussian coefficients have a summable tail, so all required source moments converge. The imported positive Gaussian Gram lower bound controls the inverses for each fixed \(\alpha>0\). Thus one first passes the finite source, Gram, residual and restricted inverse to the prescribed infinite free state.

Only afterward choose deterministic \(L_N\) and \(\alpha_N\). The estimate is uniform, so any \(\alpha_N\to0\) together with MC13 yields
\[
Q^G_{3,N}-Q^G_{3,\mathrm{far},N}=o(\alpha_N^3)
\]
through all real \(N\). No convergence of the growing tensor spaces or of the full observation law is being assumed.

For the displayed choice \(L_N=\lambda_N/\log(2+N)^{3/2}\) and \(\alpha_N=\log(2+N)^{-2}\), the normalized loss is \(O_\rho(\log(2+N)^{-2})\), whose integral against \(dN/N\) converges on a tail. This is the error for a Gaussian coefficient restriction. It is neither a sparse-mask deletion budget nor a statement that complete Bernoulli and Gaussian cubic optima agree.

## 6. The row-value-tail appendix and its two missing inputs

MC21 is an additional uniform tail condition on the values of the covariance density, not a consequence of its bounded row norm. Finite-volume domination can indeed reduce it to the infinite covariance: for fixed \(M\), the map \(t\mapsto t\mathbf1_{\{t>M\}}\) is nondecreasing on \([0,\infty)\). The statement retains a supremum over real scales and outer boxes; it does not fix the scale before sending \(M\to\infty\).

Let \(C_0\) be the pointwise constant in MC9. If \(|d|>C_0M\), all three pair kernels exceed \(M\). On that event,
\[
|d(i,j,k)|^2\le C_0^2 k(i,j)k(i,k).
\]
Dropping the remaining \(j,k\) restriction, summing \(j\) and \(k\) independently, and using the uniformly bounded total measure gives
\[
\begin{split}
\|d\,\mathbf1_{\{|d|>C_0M\}}\|^2
&\le C_0^2\sum_i\mu_i
\left[\sum_j\mu_j k(i,j)\mathbf1_{\{k(i,j)>M\}}\right]^2\\
&\le C_\rho r(M)^2.
\end{split}
\]
This establishes MC22 and its claimed uniform integrability if MC21 holds. The square on \(r(M)\) is justified by using both independent pair sums, not by a Cauchy–Schwarz step losing one of them.

Now assume the second extra input \(\liminf_N\|d_N\|^2\ge a>0\). Choosing one fixed \(M\) so that the tail bound is at most \(a/4\), the truncated tensor has squared mass at least \(a/4\) for all large \(N\). On this part \(d^2\le C_0M|d|\). Since \(-d\ge0\), there is no cancellation, and
\[
\int(-d_N)\,d\mu_N^3\ge a/(4C_0M).
\]
A fixed nonnegative smooth profile equal to one on \(\operatorname{supp}\rho\) has exactly this mixed amplitude. Its norm satisfies \(n_N=\|h\|_{\mathscr H_N}^2=\mu_N(I_N)\to\int\rho>0\).

The positive-source quartic norm inequality gives
\[
A_N^4\le[-\kappa_4(X_N)]\,[-\kappa_4(T_N(h))]^3,
\qquad -\kappa_4(T_N(h))\le2n_N^2.
\]
Thus \(D(X_N)\ge A_N^4/(8n_N^6)\). Dividing by \(2(E X_N^2)^2\), whose denominator is bounded above for the prescribed source, produces the positive original Gaussian magnetic deficit claimed in MC24. Scaling the magnetic statistic by \(\Gamma_{\lfloor N\rfloor}^{-1}\) cancels exactly in that deficit. The argument does not call the finite-box raw deficit a variance-normalized quantity.

Both additional inputs are indispensable to the stated implication: a positive full tensor norm is not proved, and its uniform squared-density integrability is not supplied by MC12. The star obstruction from OC is consistent with this appendix. In its probability-measure coordinates the same-star covariance density grows with the number of stars and retains a positive row contribution above arbitrarily high thresholds; it fails the proposed uniform row-value-tail condition.

## 7. Assessment for the original research problem

MC provides an actual critical-lattice exclusion absent from the generic star example: the full source cannot retain \(L^2\) mass on any close-pair union below the specified growing lattice cutoff. The compression converts this source statement into a loss estimate for a complete microscopic optimum using all far-triple coefficients.

The remaining concentration range is substantial. All three pair distances may exceed \(L_N\) yet remain \(o(N)\); MC12 gives no fixed-physical-distance tightness for these tensors. Nor does the argument prove that the complete cubic coefficient itself stays positive. The conditional appendix correctly separates these two missing questions.

The reviewed object advances a necessary geometric distinction without replacing the original source, introducing a selected-law Riesz premise, or transferring planar topology to three dimensions. It proves no fixed pure-power field normalization, non-Gaussian scaling limit, full-family uniqueness, Schwartz-moment convergence, or special conformal covariance.

## 8. Supplemental independent check of the all-scale adoption note

At root's request, the reviewer also read the complete [all-scale-observation-adoption.md](all-scale-observation-adoption.md), 15,318 bytes / 253 LF, SHA256 **cd9c81ef13bc2e90769b3a7911743b2586752c4ffce692e7ea87e40bbb08e80e**, blob **7f33e56b4f4781d92f6b667be628125a4d56ce50**. The check below covers the adopted AL source and all-scale statements AI1–AI14 and the finite two-step identity AI15. Its other historical source chains in §5 were read for scope but are not newly certified here.

**The original source remains intact.** AL and AI normalize the full Gaussian magnetic source by its original infinite-state standard deviation \(\sqrt{V_N}\). In finite volume they keep the same denominator, giving variance at most one; the outer limit has variance exactly one. SO/OC/MC use \(\Gamma_{\lfloor N\rfloor}\), with uniformly bounded ratios by the same full Gaussian/block comparison. These conventions are compatible for quadratic predictor scores up to the stated ratios and give the identical scale-invariant magnetic fourth deficit. The adoption note does not identify the two denominators or silently renormalize at an intermediate source cutoff.

**The full-real-scale deduction is valid.** The susceptibility-to-plane comparison uses translated positive patches in the same infinite state, including normal translations, to obtain \(\chi_{\lfloor N\rfloor}\le C_\rho N\lambda_N\). The strict susceptibility deduction and its fixed-\(K\), then large-\(N\) order were independently checked in the OC review. Flooring extends the input to all real radii. The weaker lower power already gives each displayed big-O error; no rate for the strictly divergent factor or a stronger susceptibility power is assigned.

**Both powers of the observation strength in the complete linear error are retained.** The exact mask-dependent residual inequality is bounded by
\[
\eta^{-1}\left(\max_j\sum_{i\ne j}\pi_iG_{ij}^2\right)q^G.
\]
Here \(\pi_i\le\alpha\rho_i/\lambda_N\) contributes one power of \(\alpha\), and \(q^G\le\alpha\) contributes the other. The square-plane infrared sum gives
\[
0\le Q^B-q^G\le C_\rho\alpha^2\varepsilon_N.
\]
Every principal observed covariance has the original checkerboard finite-energy lower bound. The random inverse is retained, and no inverse of an averaged covariance is substituted.

**The improved Bernoulli computation has the stated strength dependence.** Starting from \(\kappa_{k+1}=\pi(1-\pi)\partial_\pi\kappa_k\), the five polynomials printed in AI10/AL16 are correct. With \(b_N=(N\sqrt{\lambda_N})^{-1}\), substitution in the same-site conditional cumulant gives an even order \(2\ell\) of size \(d_N^{\ell-1}\alpha^{-(2\ell-1)}\), and an odd order \(2\ell+1\) equal to
\[
d_N^\ell\alpha^{-2\ell}
T\!\left(\prod_jg_j\,P_{2\ell-1}(t)\right).
\]
The remaining spin factor is essential: it is controlled by the original normalized positive-envelope moments, not a count of all sites. The source and the conditional odd cumulants need not be independent.

The direct sixth-moment expansion contains
\[
20m^3\kappa_3+15m^2\kappa_4+6m\kappa_5
+60mr\kappa_3+\kappa_6+15r\kappa_4+10\kappa_3^2.
\]
All terms are retained. Multiplication by the cubic score coefficient \(k_\alpha=O(\alpha^3)\), together with its square and the two linear coefficients, gives a reveal/Gaussian score discrepancy \(O(\alpha d_N)\). Subtracting the two complete linear baselines and dividing by \(\alpha^3\) gives exactly
\[
C\left(\alpha+\varepsilon_N/\alpha+d_N/\alpha^2\right).
\]
The Gaussian cubic variance formula and its \(\alpha^{-3}\) leading coefficient were checked against the complete AL text. Its linear truncation cost has order \(\alpha^5\), hence contributes only \(O(\alpha^2)\) after normalization.

For \(\alpha_N=N^{-1/6}\sqrt{\log(2+N)}\), the three errors have the claimed bound \(C N^{-1/6}\sqrt{\log(2+N)}\). The error is integrable against \(dN/N\). It is a calibration error for the specifically covariance-generated three-test trial, not the signed radial forcing and not a comparison of full nonlinear posteriors. The arrays \(v,Cv\) may vary deterministically with \(N\) and the finite outer box; no fixed-continuum-test rate is inferred.

**The magnetic normalization in AI14 is correct after the outer limit.** The positive-cone inequality gives
\[
\frac{D(X_N)}2\ge\frac94
\left(\frac{A_N^2}{6n_N^3}\right)^2
\]
because \(EX_N^2=1\) there. Combining this with the effective comparison error gives the positive-part formula in AI14. It does not give a lower bound on that positive part. The note expressly keeps AL32's additional heat comparison outside the freshly certified chain.

Finally, AI15 uses an unnormalized entropy integral \(J=\int\log W\,d\mu\), unlike the normalized \(J_m\) convention in CE. With \(\mu=1_DW^2P\) and \(\mu(1)=1-r\), direct density division gives exactly its factor \(1-r\) in the KL decomposition. Also
\[
h-r=\int_D(W^2-1)\,dP\le2\int_DW^2\log W\,dP=2J.
\]
The accepted and actual two-step total-variation equalities follow from the same support calculation recorded there. These formulas therefore agree with their credited peer baseline and with CE after the normalization conventions are matched.

**Supplemental verdict: PASS for the adoption interfaces just specified.** No extension to a complete sparse cubic theorem, finite-box susceptibility lower bound, fixed continuum three-test schedule, or original non-Gaussian amplitude is present in the reviewed AI statements.
