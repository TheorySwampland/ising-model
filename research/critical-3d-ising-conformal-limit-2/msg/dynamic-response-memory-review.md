# Response and memory audit

Date: 2026-10-06. This review checks [positive heat-bath response and Gaussian memory](dynamic-response-memory.md), equations (1)–(24), including the native spatial-mass bounds, conditional Gaussian Markov exclusion, Gaussian comparison, and correction tradeoff. It takes the [accepted local correction theorem](dynamic-block-corrector.md) and its [independent review](dynamic-block-review.md) as inputs.

**Verdict: pass.** The conclusions follow with the hypotheses stated in the note. No mathematical correction was needed. A sentence about one-time Gaussian marginals was clarified during review. The audit concerns validity, not literature novelty.

## Native response

The shared-clock monotone heat-bath coupling makes \(S_t\sigma_x\) increasing. The conditional identity \(\mathbb E[\eta_0F]=\mathbb E[v_0D_0F]\) consequently proves \(K_t(x)\ge0\), including at zero. Reversibility justifies moving \(H\) onto the cylinder \(\sigma_0\), so the derivative formula does not require an unsupported differentiation of an infinite spatial sum. FKG gives the additional nonnegativity of \(C_t(x)\).

The spectral inequalities in (6)–(7) are valid for every finite signed smear. The accepted block estimate supplies the large-time power, and the bare energy handles small time. For the normalized box indicator, its overlap with a translate is exactly the product in (8); these weights increase pointwise to one. Monotone convergence therefore gives both spatial-mass bounds and summability. All boxes are observables in the same prescribed infinite-volume state. No finite-volume susceptibility replacement or temporal mixing is used.

The total response mass is nonincreasing because each approximating quadratic form is nonincreasing under spectral calculus. This argument asserts no pointwise time monotonicity for \(K_t(x)\). Tonelli proves (9) directly from nonnegative response.

## Gaussian Markov exclusion

The passage from finite-dimensional law convergence to covariance convergence is justified. The static upper envelope uniformly bounds the variance of the absolute-value smear. The Ising four-spin pairing bound and stationarity then give uniform fourth moments at every accelerated time, so products of two smears are uniformly integrable. Nonnegative native covariance loss therefore survives the limit as a positive distribution in the spatial displacement. The approximate-identity argument after (12) correctly converts the two-smear positivity statement into distributional positivity.

The classification uses joint Gaussianity and the Markov property of the complete observed field. On its first Gaussian chaos, conditional expectation defines a contraction semigroup in the static covariance Hilbert space. Spatial translation invariance gives a scalar Fourier multiplier; reversibility makes the semigroup self-adjoint, and smearwise continuity gives strong continuity. Thus its multiplier is \(e^{-t\omega(k)}\) with \(\omega\ge0\). Rotation invariance and the stipulated exact space-time scaling force \(\omega(k)=D|k|^z\). This classification makes no assumption of pointwise random Fourier modes.

For \(z<2\), (14) follows directly from the accepted block relaxation estimate and forces deterministic-time freezing. For \(z\ge2\), the strict inequality \(\alpha=3-p<2\) gives \(r=z-\alpha>0\). The bound by \(AD|k|^r\) is integrable against every Schwartz test, so the derivative in (15) exists as a tempered distribution. It is positive because each difference quotient is positive. A positive distribution is a locally finite positive measure, whereas homogeneity of its multiplier gives \(Q(\lambda E)=\lambda^{-r}Q(E)\). Applying this identity to any centered closed ball contradicts local finiteness and inclusion of shrinking balls unless its mass is zero. Hence \(Q=0\), incompatible with \(D>0\).

The hypotheses are essential to the stated scope. The result does not infer a continuum Markov property from microscopic Markov dynamics, or joint Gaussianity from Gaussian one-time marginals. It also does not infer exact dynamic scaling or rotational invariance merely from the static covariance. At the excluded endpoint \(p=1\), the choice \(z=2\) gives \(r=0\), and a positive multiple of a Dirac mass would not contradict the measure argument. The note correctly leaves that endpoint and logarithmically modified accelerations outside this theorem.

## Massive-mode comparison

The integral in (17) has the static constant displayed in (18): substituting \(s=|x|^2/(4u)\) gives the factor \(4^{\nu-1}\Gamma(\nu+1/2)/\pi^{3/2}\). Since \(0<\nu<1\), this covariance is locally integrable and has finite variance after compact smooth or Schwartz smearing. The Fourier convention in (21) is consistent with covariance convolution multipliers.

Inserting the Laplace representation of \(s^{-\nu}\) proves the second expression in (21). Its positive mass measure yields a well-defined Gaussian direct integral of stationary local massive Ornstein–Uhlenbeck fields. This proves positive definiteness jointly in space and time, stationarity, and reversibility. The construction distinguishes the Markov mass-indexed system from its observed projection.

For each nonzero Fourier frequency, the normalized projected covariance is a nondegenerate probability mixture of exponentials. Strict Cauchy–Schwarz therefore gives \(b_{2t}(k)>b_t(k)^2\), violating the covariance semigroup identity of a stationary Gaussian Markov field. The annular interpretation makes this argument independent of exceptional frequencies.

Differentiation at positive time gives exactly \(\kappa t^{-\nu}h_t\). Its total mass, the integrated covariance loss, and diffusive scaling agree with (19)–(20). The example thus attains the native large-time powers while satisfying spatial response positivity.

## Correction and limit

Bounding \((|k|^2+u)^{-1}\le u^{-1}\) in the omitted mass integral proves the error estimate in (24). For the retained modes, the linear Dirichlet energy cancels the stationary covariance denominator and equals the mass intensity \(\kappa\Lambda^\nu/[\nu\Gamma(\nu)]\) times \(\|f\|_2^2\). Setting \(\Lambda=\varepsilon^{-2}\) yields exactly the stated powers.

For the native rescaled smear, \(\|h_a\|_{\ell^2}^2=O(a^{3-p})\). At acceleration \(a^{-2}\), the block error and energy are respectively \(O((am)^{3-p})\) and \(O((am)^{1-p})\), confirming the comparison with \(\varepsilon=am\). The truncated Gaussian observable is local in the enlarged mass-indexed system; its recoverability from the projected field is not asserted.

The comparison does not reproduce microscopic finite-spin structure, the microscopic response mass bound at zero, or the force/martingale cancellation theorem. The response bounds and conditional exclusion therefore constrain possible dynamical limits while leaving a Gaussian static law compatible with the results established here.
