# Independent review: third-normal shear spectrum

Date: 2026-10-09. Reviewer: root / Lacia. Author reviewed: /root/reflection_stress.
Scope: the complete [shear-contact-spectrum.md](shear-contact-spectrum.md), C1–C26, including the revised polarization hypotheses of C22–C23 and the body-source necessity statement after C20.

**Disposition: approved within the stated scope.** This is an exact canonical-spectrum construction, two necessary-and-sufficient tests for unproved critical bounds, a conditional band-transfer estimate, and an actual tube obstruction to a universal exact-contact inference. It is not a proof that the critical inverse moment is finite, that the low-energy fourth power holds, or that a raw stress norm is bounded.

## 1. Canonical zero transverse momentum

The starting uniform multiplier estimate is the already reviewed actual C2. Fubini gives a common full-measure transverse set on which all countably many Fourier coefficients obey C6 and all positive transfer-tail representations C5 hold. The mass of σ_p is c_4(p), hence is uniformly bounded. On [0,1], sequential weak compactness therefore applies along any good sequence p→0.

Every subsequential limit has moments κ-hat_(n+4), n≥0. Polynomials are uniformly dense on [0,1], so these moments determine one finite measure. This proves both existence and sequence independence of σ_0; no assertion about a nonnormalizable plane-wave OS vector is required. The seed at height two produces separation four, with no coordinate-anchor shift for e3; the tail exponent n−4 is correct.

On λ≥1/2, multiplying by λ^(−4) converts the tail to a Poisson mixture. The lower half of the spectrum produces a geometrically decaying Fourier tail; finitely many lower coefficients add a trigonometric polynomial. This remainder is smooth as a function of s=1−cos t, including both endpoints: derivatives of the Chebyshev polynomials grow only polynomially in degree, which is summable against the geometric tail.

A λ=1 atom would be a positive Dirac component of the spectral measure of the bounded ordinary density. The smooth remainder cannot cancel it, so it is absent. The mixture is monotone as s decreases to zero. Essential boundedness and continuity away from zero force a finite inverse-first moment and a continuous value at zero. None of this gives the inverse-third moment.

## 2. The two sharp scalar criteria

Direct subtraction of the Poisson kernel at s=0 gives C10. After division by s its positive integral increases monotonically to I3. The smooth remainder has a bounded derivative. Thus a finite O(s) modulus is equivalent to I3<∞, and the derivative is exactly R'(0)−I3. If it diverges, the quotient tends to minus infinity; a finite scalar contact cannot hide this divergence.

After subtracting this unique linear s coefficient, the positive remainder is

$$
J(s)=\int \frac{4\lambda^2(1+\lambda)s^2}
{(1-\lambda)^3((1-\lambda)^2+2\lambda s)}\,d\nu .
$$

For s=ε² and 0<1−λ≤ε, this kernel is at least c/ε. The O(s^(3/2)) upper bound consequently forces mass O(ε⁴). Conversely that mass estimate implies

$$
\int_{\delta\le\varepsilon}\delta^{-3}d\nu=O(\varepsilon),\qquad
\int_{\delta\ge\varepsilon}\delta^{-5}d\nu=O(\varepsilon^{-1}),
$$

by dyadic summation; these give J(ε²)=O(ε³). The smooth remainder is O(ε⁴). The factors λ^(−4) are bounded above and below on the relevant half interval, so replacing ν by σ_0 preserves both criteria. This verifies necessity and sufficiency, with no sign assumption on a residual covariance after subtraction.

If the inverse-third moment happens to be finite, C14 makes the constant ordinary contact disappear in any strictly separated reflected source pairing. Cauchy–Schwarz for the residual multiplier, followed by actual reflection positivity, gives a Dirichlet upper bound. It remains O(R), not O(1), for the stated raw body source.

## 3. The transverse order is not silently gained

For the geometric normal profile with first layer 2+m, a reflected pair has lag 4+2m+j+k. Thus its actual positive spectral kernel is λ^(2m)/(1−rλ)². The ordinary multiplier difference bound controls the cross form by C s(p)/(1−r²); it does not require σ_p−σ_0 to be positive.

Take r=1−ε and m=floor(1/ε). On λ≥1−ε the kernel is at least c ε^(−2). Assuming the scalar fourth-power mass bound, its σ_0 integral is O(ε²): the positive depth m suppresses all high-energy mass. Without this depth, that assertion would be false in general. Multiplying the cross-form error by ε² gives exactly ε s(p), not ε²s(p).

In two transverse dimensions,

$$
\varepsilon\int_{|p|\le\varepsilon}|p|^2\,dp=O(\varepsilon^5),
$$

whereas the axis term integrates to O(ε⁶). This verifies C19–C20 and identifies the missing order correctly. A fifth-power upper bound is not a lower bound or proof of divergence.

For a smooth source at positive normal distance cR, summation by parts gives R³ times exponential normal decay and arbitrarily high transverse decay. Joint block mass O(ε^α) then gives norm squared O(R^(6−α)). Conversely a fixed nonnegative product bump has spectral amplitude at least cR³ on a sufficiently small block δ≤c0/R, |p|≤c0/R. A uniform O(1) bound for all such body sources therefore forces sixth-power mass. This justifies the revised necessity claim, with constants changed by c0.

## 4. Local heat-bath subtraction and the shift

The local contact input can be rederived directly. For H=Σ_x(I−E_x), conditional Bernoulli covariance gives

$$
E[(H\psi)A]=\sum_x E[\operatorname{Cov}_x(\psi,A)]
=\tfrac12\sum_xE[r_x\,\delta_x\psi\,\delta_x A].
$$

If the two flip supports are disjoint the expression is zero. A local score has at most a one-step enlarged spin dependence, so all cross and score-score covariance changes after subtraction have finite displacement support. Their Fourier correction is a genuine finite polynomial.

For interpretation as the same positive spatial transfer tail, the revised text explicitly imposes the e3-even and transverse polarization characters on the subtracted observable, via prior finite-group projection of its potential. That hypothesis matters; it is no longer optional. Taking an even safe tail start N' yields moments c_(N'+n), n≥0. Uniqueness therefore gives σ'_p=λ^(N'−4)σ_p, including its canonical zero fiber. The factor cannot be omitted. At zero it may remove a pure finite-lag contribution, while near one it preserves the two low-energy criteria.

For each growing source radius L_R=o(R), an even N'_R=O(L_R+1) keeps the same characters and exact tail identity. On λ≥1−1/R the factor lies between (1−1/R)^(N'_R−4) and one, and the lower factor tends to one. Coefficients may be large; the equality uses support, not a coefficient norm. It does not extend a physical support gap to radius comparable with R, or improve any OS response already exactly preserved by locality.

The dynamic heat-bath generator H and spatial transfer T3 have different spectral spaces. No identification of their atoms or inverse moments is made.

## 5. Tube calibration is a genuine model with limited scope

For each even L≥4, the NN tube transfer matrix is a positive diagonal congruence of a tensor product of 2×2 matrices with positive eigenvalues 2 cosh β and 2 sinh β. It is positive definite, and its Perron vector is strictly positive.

The plane sum q is nonzero on the two diagonal-defect configuration: substituting σ=1−2η cancels its constant and linear terms, leaving exactly one positive diagonal pair and no negative diagonal pair, hence sum q=4. Reflection makes its equilibrium mean zero. The associated nonzero vector is orthogonal to the Perron vector and has a strictly positive quadratic pairing with every finite positive transfer power. This verifies C26 without diagonalizing a huge matrix.

All fixed-width tube spectral gaps can be positive while no uniform infinite-width estimate is known. The example rules out an exact finite-contact identity deduced solely from that local geometry. It does not determine the critical infinite Z³ κ, its nonzero response, or any continuum stress amplitude.

## 6. Changes requested and final boundary

The reviewer requested two clarifications: make polarization preservation mandatory before C22, and either justify or weaken the sixth-power necessity wording. The author added the precise hypotheses and the product-bump lower bound. Both are now checked.

No finite enumeration of old identities was repeated. The new analytic scalar subtractions, measure-uniqueness step, normal-gap profile, powers of ε, support shift and genuine tube positivity were independently rebuilt as above. The unresolved estimates remain exactly those listed in §8 of the manuscript.

