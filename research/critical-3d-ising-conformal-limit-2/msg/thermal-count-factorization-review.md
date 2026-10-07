# Thermal count factorization review

Date: 2026-10-07. **Verdict: pass.** The complete [proof](thermal-count-factorization.md), equations (1)–(18) and the additive-score supplement, was read independently. The full-count mixing input is the selected theorem already checked in the [normalization frontier review](normalization-frontier-review.md); its primary sources were not unnecessarily recertified. The accepted uniform centered-current and overlap estimates in [growing energy projection](growing-energy-odd-projection.md) were read at their used scope.

## Imported geometry

Equation (4) follows from the actual joint-TV theorem PM3 and local endpoint comparison PM29. With \(L=\lfloor d/3\rfloor\), the second block lies in the observed exterior for the stipulated large \(L\). Decouple the first block from that entire exterior, replace its marginal by the rooted IIC marginal, project to the second block, and apply the endpoint comparison there. This gives the asserted product of the two original IIC marginals with one uniform \(C(\log L)^{-1/2}\) error.

The proof uses a fixed number of original sources and the full integer-count records. It does not infer joint TV from rectangular mixing or apply the theorem on a graph whose couplings have already changed.

## Thermal change of measure

The likelihood \(W_j\) is exactly the additive-coupling factorial likelihood. Its deterministic critical centering cancels in the normalized current density (9), while remaining essential in its uniform moment estimate. The logarithmic expansion for \(|W_j(z)|^4\) has total centering error at most
\[
C|z|^2R_j^3/\chi_{R_j}^2
=C|z|^2R_j^{2p-3}\le C|z|^2.
\]
Thus the accepted centered-count exponential bound applies on a common small complex disk. The fixed-source finite-volume passage and the fixed-support IIC passage retain uniform integrability. Fourth moments suffice for the product likelihood's second moment by Hölder, including unequal block radii.

The uniform analytic expectations equal one at zero. Cauchy estimates on a larger disk therefore give their positive lower bounds on a smaller common real parameter square. This covers both actual and comparison normalizers. The spin partition expectations \(M_j\) are at least one by Jensen; the two-block vacuum denominator also has this exact lower bound because its exponent is critically centered.

The weighted-TV lemma (12) is sound. The bound
\[
\int W\,d|Q-Q'|
\le \left(\int W^2\,d(Q+Q')\right)^{1/2}
     \left(2\operatorname{TV}(Q,Q')\right)^{1/2}
\]
controls the raw weighted measure and its normalizer. Applied to \(W_1W_2\), it gives the claimed \((\log L)^{-1/4}\) full-law rate. The separately tilted IIC measures have the stated actual fixed-support construction.

## Exterior conditioning and amplitude

The comparison exterior \(\widehat P_E^{\,\theta_2}\) is correctly distinguished from the exterior marginal under both perturbations. After the first weighted joint-TV comparison, projection controls their marginal discrepancy. Replacing the comparison exterior by the actual one costs at most a second copy of the error. Disintegration then proves (11) with expectation under the actual perturbed exterior law. No estimate uniform over individual exterior configurations is asserted.

The pushforwards use the same measurable local-count map on both sides. This includes \(U_j\) and
\[
\partial_\theta\log W_j
=\chi_{R_j}^{-1}\sum_e b_{j,e}
 \left[\frac{n_e}{\beta_c+\theta b_{j,e}/\chi_{R_j}}-G_c(e)\right].
\]
It does not automatically compare observables separately recentered by each law's own mean. Nor does it identify a conditional Ising-spin energy distribution.

The correlation identity (14) retains its sourced and vacuum partition factors. Since PM is stated with at least one sourced color, the unused auxiliary sourced color is correctly appended before projecting to the vacuum record. Weighted vacuum factorization therefore gives \(M_1M_2\), while sourced factorization gives \(F_1F_2\). The resulting amplitude is precisely
\[
f_1f_2=\frac{F_1F_2}{M_1M_2}.
\]
This verifies (15), including signed small perturbations and the actual rooted-amplitude interpretation.

## Growing derivative field

The enlarged radius range and the displayed error in (17) pass independent reconstruction. Split at
\[
d_N=\left\lceil\max\{4R^{600},N^{1/2},2L_0\}\right\rceil.
\]
For larger displacement, the outer radius \(\lfloor|z|_\infty/2\rfloor\) satisfies the imported mixing hierarchy and leaves the second block outside. Its logarithm is bounded below by a fixed multiple of \(\log N\). The full joint-record TV comparison is thus at most \(\varepsilon_N=C/\sqrt{\log N}\).

The derivative insertions \(U_j-\lambda_R\) have uniform exponential tails. Truncating both at height \(T\) bounds the comparison error by
\[
C\varepsilon_N T^2+Ce^{-cT}
\le C\frac{(1+\log\log N)^2}{\sqrt{\log N}}.
\]
Both the actual sourced law and the product IIC law have the required tail bounds. Under the latter, the untruncated product expectation is zero by the definition of \(\lambda_R\).

The overlap-safe covariance bound (16) controls all smaller displacements. Its contribution is at most \(C(d_N/N)^{3-p}\), giving the first two terms in (17), with the fixed-cutoff term absorbed. Hence every \(R_N=o(N^{1/600})\) has vanishing residual variance. The accepted uniform higher moments and common Schwartz seminorm then give all finite \(L^q\), mixed-moment, and strong-\(\mathcal S'\) conclusions.

The rate distinction is correct: exponential tails of the derivative count insertion justify the logarithmic truncation estimate; finite thermal likelihoods use fixed moment bounds and the Hölder-TV rate. The statement concerns absolute disappearance at the spin normalization. Dividing by \(\lambda_R^2\), or using the composite's own variance normalization, would require a further lower bound dominating the displayed error.

The theorem strengthens submacroscopic thermal count control. It proves no macroscopic fusion, positive limiting rooted coefficient, energy-variance vanishing, Gaussian exclusion, or unrestricted boundary conditioning. No mathematical correction is needed within its stated scope.
