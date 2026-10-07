# Separated profile response review

Research date: 2026-10-08. Independent final review of [separated-profile-response.md](separated-profile-response.md), including equations (1)–(33), the refinements (18a)–(18c), and the bounded-source complement (32a)–(32c).

**Result: the mathematical argument passes without a required correction.** The two profiles are nonnegative, while their scalar coupling amplitudes may have either sign. All conclusions retain that scope. The response note was not edited by this reviewer.

## Source and matrix audit

The normalization and physical coupling map in (1)–(6) are consistent: centering cancels from the connected logarithm, and the cross-covariance coefficient is \(4K_{\rm IR}^2/b_E^2=1/(16\kappa)\). Disjoint support removes contact terms but does not itself make the covariance small.

Equations (7)–(10) follow from energy convex order and the stronger Gaussian bilinear moment comparison, retaining its operator-norm radius. The energy law need not be symmetric. The weighted trace bound is Young's inequality for the squared kernel. The operator estimate is valid for nonconsecutive supports as well as intervals: the maximal row sum is bounded by the displayed harmonic expression, and multiplication by \(\|w\|_\infty\) gives the weighted estimate.

## Signed interpolation audit

Equations (11)–(18) retain the derivative product \(ts\) in the Hoeffding identity. Thus the covariance and connected logarithm have the sign of \(ts\), including possible zero. The anchor Cauchy–Schwarz estimate works for opposite signs, and its powers of \(\lambda\), \(|ts|\), and the covariance bound give exactly (14). The logarithm estimate for negative covariance correctly requires an error below one; the same-sign estimate does not.

The refinement (18a)–(18c) also passes. Disjoint support gives \(\|z\|_2^2=t^2+s^2\). In the union covariance space, each embedded positive summand has the same nonzero spectrum as its individual matrix, by the \(CC^*\)/\(C^*C\) correspondence. Hence the stated operator triangle inequality is valid. For equal coupling signs, the joint determinant bounds the positive anchor covariance. For opposite signs, the covariance is negative and its absolute value is bounded by the product of the marginal moments. Both routes yield the common bound (18b), with the stated denominator and factor \(1/2\).

## Amplitude and separation audit

The choice \(\lambda=h/\sqrt{2R}\) gives exactly the exponent in (22). Its radius is \(4R\delta^2<1\), and its limiting exponent is \(1-\sqrt2c\). The theorem is uniform over the full signed disk, including profiles whose scalar amplitudes approach zero at different rates. The finite-slack condition (23) and exponent (24) are correct.

The interval formulas (25)–(28) use the minimum site distance \(D\), with adjacent intervals corresponding to \(D=1\). Both the harmonic and distance bounds in (26) are correct. The unequal-length, polynomial-gap, and stretched-exponential-gap substitutions give the stated covariance logarithms, operator-radius limits, and physical amplitude scales.

For (30)–(31), the asymptotics are \(R\sim\kappa L/[128(\log L)^2]\) and \(\delta^2\le(4/\kappa+o(1))(\log L)^2/L\). Thus \(\limsup4R\delta^2\le1/8\), so the chosen slack \(\eta=1/4\) is valid eventually. With \(c=1/4\), the exponent is \(1-7/(12\sqrt2)>5/12\). The stated \(1/\log L\) physical amplitude and error bound follow. The shape-profile extension (32) has the correct norm factors.

## Fixed amplitude audit

The Hoeffding kernel is supported on the bounded ranges of the two scores, proving (32a) at every finite amplitude. Using \(|a_j|\le2\) and the physical normalization gives exactly the coefficient \(16\beta^2K_{\rm IR}^2\) and exponent \(4\beta(|\theta|\|w\|_1+|\phi|\|v\|_1)\) in (32b).

For equal length \(L\) and \(|\theta|,|\phi|\le\Theta\), the gap in (32c) cancels the exponential growth in this bound and leaves \(16\beta^2K_{\rm IR}^2\Theta^2L^2e^{-2\varepsilon L}\). This legitimately covers \(\theta=\phi=1\), the two exact finite segment rung flips, at the stated exponential separation.

The conclusion is signed connected free-energy control, equivalently the partition-ratio statement (33). It is not total variation factorization for arbitrary observables in the full regions. The separately discussed asymptotic singularity of individual equal-block tilts follows from the already established nondegenerate energy block limit and the fixed-threshold likelihood argument; it does not require a moderate-deviation theorem. No tilted-state covariance or infinite convolution bound has entered the proof.
