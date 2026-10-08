# Quantitative replacement for finite smoothed plane tests

2026-10-08 UTC, batch 15. Author: boundary15. **Candidate for complete nonauthor review.** This addendum strengthens the finite-test comparison in [PC15–PC21](plane-channel-trace-recovery-batch15.md). It leaves the original complete Gaussian and rational-erasure experiments, the spin law, the Gaussian bulk normalization and the existing SQ list unchanged. Only the explicitly displayed finite statistics are randomized by an added independent Gaussian smoothing.

The bound below compares the joint laws of the entire original spin configuration and these smoothed finite statistics, uniformly over all strengths bounded away from zero. It implies prediction-energy comparison for every bounded spin target, without assuming that the bulk field converges or is Gaussian. A vanishing-smoothing consequence for a fixed-strength macroscopic limit is then proved separately. Neither statement asserts that the unmodified discrete erasure statistic has convergent unsmoothed prediction energy, or that the finite statistics are sufficient for the complete original record.

## 1. Exact objects and the finite smoothing lemma

Use either profile admitted in PC1–PC6: nonnegative nonzero smooth compact \(\zeta\), or the full-plane Gaussian \(\zeta(x)=e^{-|x|^2/2}\). The compact case keeps its actual patch, while the Gaussian case keeps the whole plane. The original natural rates are
\[
q_{R,z}=\zeta(z/R)/\lambda_R^\zeta,
\qquad s_{R,z}=\alpha q_{R,z},
\qquad \pi_{R,z}=s_{R,z}/(1+s_{R,z}),
\tag{PR1}
\]
and PC's same-SQ bounds are
\[
V_R\asymp R^3\lambda_R,\qquad
cR^{3/2}\le\lambda_R\le CR^2,\qquad
\lambda_R^\zeta\asymp_\zeta\lambda_R/R.
\tag{PR2}
\]
Fix a finite vector \(\mathbf g=(g_1,\ldots,g_d)\) of real \(C_c^\infty(\Omega)\) functions, where \(\Omega=\{\zeta>0\}\). The matrix \(M_{\mathbf g}^{ab}=\int g_ag_b/\zeta\) is initially allowed to be singular. The common compact support of the tests has a positive lower bound for \(\zeta\).

For clarity the estimators from PC15 are written as vectors:
\[
\widehat{\mathbf T}^{G}_{R,\alpha}
=\frac R{\sqrt{V_R}}\sum_z\mathbf g(z/R)
\frac{Y^G_{R,\alpha,z}}{\sqrt{\alpha q_{R,z}}},
\qquad
\widehat{\mathbf T}^{E}_{R,\alpha}
=\frac R{\sqrt{V_R}}\sum_z\mathbf g(z/R)
\frac{B_z\sigma_{(0,z)}}{\pi_{R,z}}.
\tag{PR3}
\]
The sums contain finitely many terms at each fixed \(R\); zero terms off the test support involve no division by zero. All flags in the original erasure record are retained, and PR3 does not use a retained-mask rule.

Let \(N'\) be an independent standard Gaussian vector in \(\mathbb R^d\). For every actual scale, strength and \(\epsilon>0\), the compared records are
\[
Z^{C,\epsilon}_{R,\alpha}
=\widehat{\mathbf T}^{C}_{R,\alpha}+\epsilon N',
\qquad C\in\{G,E\}.
\tag{PR4}
\]
Separate independent copies of \(N'\) can be used for the two laws. Only its law and its independence matter. Define total variation as
\(d_{TV}(P,Q)=\sup_A|P(A)-Q(A)|\), equal to one half of the density \(L^1\) difference when densities exist.

**Lemma PR-L.** If \(X_1,\ldots,X_n\) are independent centered vectors with finite third absolute moments, and \(H_j\) are independent centered Gaussian vectors with \(\operatorname{Cov}H_j=\operatorname{Cov}X_j\), then
\[
d_{TV}\!\left(\mathcal L\left(\sum_jX_j+\epsilon N'\right),
\mathcal L\left(\sum_jH_j+\epsilon N'\right)\right)
\le C_d\epsilon^{-3}\sum_j\left(E\|X_j\|^3+E\|H_j\|^3\right).
\tag{PR5}
\]
Zero or singular covariances are permitted. All newly introduced Gaussian variables in the lemma are independent of each other and of the variables that they replace.

Here is a direct proof, including the smoothing dependence. The density \(\varphi_\epsilon\) of \(\epsilon N'\) has
\(\|D_v^3\varphi_\epsilon\|_{L^1}\le C_d\epsilon^{-3}\|v\|^3\), by rotation and scaling of the ordinary Gaussian density. Replace one summand at a time. Conditional on the sum \(U\) of the other summands, expand \(\varphi_\epsilon(y-U-x)\) to degree two in \(x\). The constant, linear and quadratic expectations agree for \(X_j\) and \(H_j\), because their means and covariance matrices agree. The integral Taylor remainder has \(L^1(dy)\) norm at most \(C_d\epsilon^{-3}E\|X_j\|^3\), and similarly for \(H_j\). Translations by \(U\) and by the remainder's intermediate shift do not change these derivative norms. Averaging over \(U\), summing the finitely many replacements and dividing the final \(L^1\) bound by two prove PR5. This is a finite analytic argument, not a limit theorem imported with unverified uniform constants.

## 2. A conditional replacement uniform over the original spins

Conditional on the complete spin configuration, the erasure estimator error is a sum of independent centered vectors
\[
X_{R,z}=b_{R,z}\sigma_{(0,z)}(B_z/\pi_{R,z}-1),
\qquad b_{R,z}=\frac R{\sqrt{V_R}}\mathbf g(z/R).
\tag{PR6}
\]
Their covariance matrices do not depend on those spins:
\[
\Sigma_{R,z}
=\frac{1-\pi_{R,z}}{\pi_{R,z}}b_{R,z}b_{R,z}^{\mathsf T}
=\frac{b_{R,z}b_{R,z}^{\mathsf T}}{\alpha q_{R,z}},
\qquad
\sum_z\Sigma_{R,z}=D_{R,\alpha},
\tag{PR7}
\]
where \(D_{R,\alpha}\) is exactly PC16. In particular
\(\operatorname{tr}D_{R,\alpha}\le C_{\zeta,\mathbf g}/\alpha\).
The conditional Gaussian estimator error in PR3 is exactly Gaussian with this same total covariance and is independent of the original spins.

For \(\alpha>0\) write
\[
L_{R,\alpha}=C_{\zeta,\mathbf g}\frac R{\sqrt{V_R}}
+ (C_{\zeta,\mathbf g}/\alpha)\frac{R\lambda_R^\zeta}{\sqrt{V_R}}.
\tag{PR8}
\]
Every conditional realization of every vector in PR6 has norm at most \(L_{R,\alpha}\). Indeed the flag failure factor has absolute value one, its success factor is \((1-\pi)/\pi=1/(\alpha q)\), and \(\zeta\) is bounded below on the test support. Thus
\[
\sum_zE[\|X_{R,z}\|^3\mid\sigma]
\le L_{R,\alpha}\operatorname{tr}D_{R,\alpha}.
\tag{PR9}
\]
For each site choose a Gaussian \(H_{R,z}\) with covariance \(\Sigma_{R,z}\), independently of all spins. It is a rank-one Gaussian, so
\(E\|H_{R,z}\|^3=c_3(\operatorname{tr}\Sigma_{R,z})^{3/2}\), with \(c_3=E|N|^3\). Since \(\operatorname{tr}\Sigma_{R,z}=E[\|X_{R,z}\|^2\mid\sigma]\le L_{R,\alpha}^2\),
\[
\sum_zE\|H_{R,z}\|^3
\le c_3 L_{R,\alpha}\operatorname{tr}D_{R,\alpha}.
\tag{PR10}
\]
All bounds are uniform over the complete spin configuration. No assumption on its law was used in PR6–PR10 beyond the original independent channel randomization and \(\sigma_i^2=1\).

Apply PR5 conditionally on those spins, and then translate both laws by the same true test vector \(\mathbf T_R\). The final Gaussian sum has exactly the conditional law of the Gaussian estimator error. This proves
\[
\sup_\sigma d_{TV}\!\left(
\mathcal L(Z^{E,\epsilon}_{R,\alpha}\mid\sigma),
\mathcal L(Z^{G,\epsilon}_{R,\alpha}\mid\sigma)\right)
\le C_{\zeta,\mathbf g,d}\epsilon^{-3}\frac R{\sqrt{V_R}}
\left(\alpha^{-1}+\lambda_R^\zeta\alpha^{-2}\right).
\tag{PR11}
\]
The conditional kernels are explicit finite mixtures, so this uniform assertion does not depend on arbitrary choices of versions on null spin configurations.

**Theorem PR-A.** For every fixed \(a>0\), uniformly on the original SQ tail,
\[
\boxed{\quad
\sup_{\alpha\ge a}d_{TV}\!\left(
\mathcal L(\sigma,Z^{E,\epsilon}_{R,\alpha}),
\mathcal L(\sigma,Z^{G,\epsilon}_{R,\alpha})\right)
\le \min\{1,C_{a,\zeta,\mathbf g,d}\epsilon^{-3}R^{-1/2}\}.
\quad}
\tag{PR12}
\]
Here \(\sigma\) means the entire original spin configuration, on its unchanged countable product space. For any measurable event in the spin/record product, integrate its record section against the two conditional kernels. PR11 bounds the difference uniformly, so averaging over the same spin law gives the joint bound. Finally PR2 yields
\[
\frac R{\sqrt{V_R}}\le CR^{-5/4},\qquad
\frac{R\lambda_R^\zeta}{\sqrt{V_R}}
\le C\frac{\sqrt{\lambda_R}}{R^{3/2}}\le CR^{-1/2},
\tag{PR13}
\]
which proves the uniform rate in PR12. This comparison does not require a bulk-law subsequence, Binder vanishing, or Gaussianity of a continuum field. The only dimension-dependent numerical scale in PR13 comes from the already proved original-SQ bounds.

## 3. Prediction energies for every bounded spin target

Let \(F_R=F_R(\sigma)\) be any measurable real spin target with \(|F_R|\le B\). It can depend on the entire spin configuration and can vary with \(R\). It cannot depend on the newly added channel randomness. Define
\[
P_C^\epsilon(R,\alpha;F_R)
=\|E[F_R\mid Z^{C,\epsilon}_{R,\alpha}]\|_2^2,
\qquad C\in\{G,E\}.
\tag{PR14}
\]
For any observation record \(Z\), completing the conditional square gives
\[
\|E[F_R\mid Z]\|_2^2
=\sup_{|f|\le B}E[2F_R f(Z)-f(Z)^2].
\tag{PR15}
\]
The optimizing conditional mean lies in this range. Each integrand lies in \([-3B^2,B^2]\), an interval of length \(4B^2\). Its expectation therefore changes by at most \(4B^2d_{TV}\) between the two joint spin/record laws. Taking the supremum on each side proves
\[
\boxed{\quad
\sup_{\alpha\ge a}\sup_{|F_R|\le B}
|P_E^\epsilon(R,\alpha;F_R)-P_G^\epsilon(R,\alpha;F_R)|
\le 4B^2\min\{1,C_{a,\zeta,\mathbf g,d}\epsilon^{-3}R^{-1/2}\}.
\quad}
\tag{PR16}
\]
The supremum over bounded spin targets is legitimate because PR12 compares their entire common input spin configuration. No inverse atom probability or assumption about a deterministic target half-jump enters PR16.

For later macroscopic use there is also a uniform integrability extension. If \(\sup_RE|F_R|^4\le M_4<\infty\), truncate \(F_R\) to \([-B,B]\). Then
\(\|F_R-F_R^{(B)}\|_2\le M_4^{1/2}/B\), while the target and its truncation have uniformly bounded \(L^2\) norms. Conditional-projection contraction therefore makes the change in each energy at most \(C_{M_4}/B\), uniformly in the record. Applying PR16 to the truncated target and choosing \(B\) of order \(t^{-1/3}\), where \(t=\min\{1,C_a\epsilon^{-3}R^{-1/2}\}\), gives
\[
\sup_{\alpha\ge a}
|P_E^\epsilon(R,\alpha;F_R)-P_G^\epsilon(R,\alpha;F_R)|
\le C_{M_4,a,\zeta,\mathbf g,d}
\min\{1,\epsilon^{-1}R^{-1/6}\}.
\tag{PR17}
\]
Only a harmless adjustment of constants is made when the right side before truncation is at least one. This is a consequence for the smoothed finite records, not an assertion about the complete posterior energies.

## 4. Actual vanishing smoothing and the fixed-strength macroscopic limit

Suppose \(\epsilon_R>0\) satisfies
\[
\epsilon_R\longrightarrow0,
\qquad R^{1/6}\epsilon_R\longrightarrow\infty.
\tag{PR18}
\]
For example \(\epsilon_R=R^{-1/12}\) is allowed. Then the joint total variation in PR12 and the energy differences in PR16–PR17 tend to zero, uniformly for all \(\alpha\ge a>0\). This is a sufficient window for this replacement estimate; it is not claimed to be a necessary smoothing threshold.

Crucially, \(\epsilon_RN'\) in this assertion is still actually added to the finite erasure statistic at each lattice scale. It has not been silently removed from that record. At a fixed scale the unmodified erasure vector has a finite atomic distribution, while the unmodified Gaussian vector has an absolutely continuous distribution if its covariance is positive definite. Their raw marginal total variation is then one, even at large \(R\). Vanishing smoothing is thus a substantive feature of PR18.

Now restrict to an already chosen bulk-law subsequence \(\Phi_R\Rightarrow\Phi\), with QT's same joint trace \(T_R\Rightarrow T\), and fix a strength \(\alpha>0\). Assume
\(M_{\mathbf g}=(\int g_ag_b/\zeta)_{a,b}\) is positive definite, equivalently the finite tests are linearly independent in this weighted \(L^2\) space. PC8 gives \(\tau_R\to\tau_\zeta>0\); PC16 then gives
\[
D_{R,\alpha}\longrightarrow D_\alpha
:=\tau_\zeta M_{\mathbf g}/\alpha\succ0.
\tag{PR19}
\]
Let \(F_R=F(\Phi_R(f_1),\ldots,\Phi_R(f_m))\), for fixed real Schwartz tests and a globally Lipschitz real \(F\). Denote the corresponding limiting target by \(F_\infty\). These targets have uniformly bounded fourth moments by the retained bulk moment bounds.

**Theorem PR-B.** For the actual records PR4 with \(\epsilon=\epsilon_R\) satisfying PR18,
\[
\boxed{\quad
P_C^{\epsilon_R}(R,\alpha;F_R)
\longrightarrow
\left\|E\left[F_\infty\mid
\mathbf T+Z_\alpha\right]\right\|_2^2,
\qquad
Z_\alpha\sim N(0,D_\alpha)\ \hbox{independent of }(\Phi,T),
\quad C\in\{G,E\}.
\quad}
\tag{PR20}
\]
There is no further field or plane subsequence in this statement. The strength is fixed before taking \(R\to\infty\).

For the Gaussian statistic, its error is already exactly independent Gaussian. After adding \(\epsilon_RN'\), its covariance is \(D_{R,\alpha}+\epsilon_R^2I\to D_\alpha\succ0\). The limiting noise is therefore still nondegenerate, even though the additional smoothing tends to zero. For a bounded truncation of the target, the Gaussian convolution proof of PC21 applies with these varying covariance matrices: their smallest eigenvalues are bounded below, their densities converge uniformly as functions of their displacement, and the numerator and denominator of the posterior-energy integral converge pointwise. Tightness of the convolved observation laws controls the tails. This proves the Gaussian energy limit. Remove target truncation by the uniform fourth-moment bound, then use PR17 and PR18 to transfer it to the actual vanishing-smoothed erasure record. This proves PR20.

In the Gaussian experiment the same nondegenerate convolution argument also permits omission of the additional finite-scale smoothing. In the erasure experiment PR20 continues to refer to the actual added \(\epsilon_RN'\); positive definiteness of the limiting covariance does not change the atomic nature of its finite raw statistic. No convergence of the latter's unsmoothed posterior energy is asserted.

The uniform-in-strength comparison PR12 should also not be confused with a uniform-in-strength version of the macroscopic energy limit PR20. If \(\alpha=\alpha_R\to\infty\), the covariance in PR19 can approach zero, and the fixed nondegenerate convolution argument no longer applies. One may separately increase \(\alpha\) after obtaining the fixed-strength limiting experiment. For that fixed limiting target and trace vector, the Gaussian noise tends to zero and bounded Lipschitz variational trials recover its conditional energy given \(\mathbf T\). Such an ordered continuum limit does not justify removing smoothing from the original discrete erasure statistic at varying lattice scales.

## 5. Consequences and limits of the comparison

PR12 is stronger than a finite-vector central limit theorem: it compares the joint input/output laws after a specified finite smoothing, so it controls prediction of every bounded spin target through that finite record. Its proof does not use positivity or ferromagnetism once the deterministic same-SQ normalization bounds are supplied. The original Ising law is nevertheless kept throughout the stated applications.

Both PR4 records are randomized functions of their own original complete channels. Since the added Gaussian vector is independent, their prediction energies are bounded above by the corresponding complete-channel energy. Neither PR12 nor PR20 bounds the difference between a complete channel and its finite coarsening. In particular they do not prove PC28, erase the hard-to-trace excess PC24, or imply its vanishing.

The microscopic obstruction PC29–PC31 is consistent with the present theorem. Individual spins can retain positive posterior uncertainty in the scale-first high-strength limit while every fixed smoothed trace experiment has the common law proved here. Conversely exact finite erasure values can contain information invisible under weak convergence; the explicit smoothing is what permits the stronger joint-law comparison. No change to the original Gibbs model, no conditioning on a rare spin event, and no interchange of the stated scale and strength limits is used.

## Sources, versions and validation

The direct input is the complete [PC manuscript](plane-channel-trace-recovery-batch15.md), version 2, **30,510 bytes / 361 LF**, SHA256 **aa9061946e9218df7a695f12be6becd991dee6e328336cd09d0404ab87d994e6**, Git blob **976edf3ed315f4355ad877cbfa6b2fbf8605a3aa**. Version 1 was completely read by root as a nonauthor reviewer. Root identified the unjustified word “Equivalently” after PC27: a bound involving the limsup of hard energies alone does not imply the separately true iterated channel-energy lower bound when hard energies oscillate. Version 2 replaces that word and gives its direct fixed-trial proof. The exact version history and the unchanged PC1–PC33 formulas are recorded separately. This addendum does not edit that PC mathematical body.

PC's exact source ledger retains the fixed-commit, full-body readings of QT and its review, and 3.3.3's CS/HG mains and reviews at commit 46affa8c776e616f28826c13a76d91343ebafb77. This addendum newly derives PR5 and PR9–PR20 in full. It does not claim a fresh reading of the cited sources' entire primary ancestry. The finite Gaussian derivative, Taylor, variational and truncation arguments are written explicitly, rather than delegated to a numerical experiment or an unverified theorem citation.

No simulation or lattice fit is used. Identity and structural checks use standard-library Python through uv run. Only this new unit manuscript and scratch provenance are written. The complete original problem remains open: no scale-independent positive Binder amplitude, full-mesh unique field, or non-Gaussian conformal-limit theorem follows from the present finite-record comparison.
