# Independent review: automatic bounds on an existing spin tangent

Reviewed 2026-10-06 by the root researcher, independently of the author of [automatic-spin-tangent-moments.md](automatic-spin-tangent-moments.md). The reviewed SHA256 is `f0788cffaabdd1bb95112420ed00d0dbeb0a6f08106dd8843878197dee64ff03`.

**Disposition: passed.** This is a useful removal of hypotheses from the contact and Ward arguments along an assumed convergent spin subsequence. It supplies no subsequence, exponent, or conformal cancellation on its own. Its standard ingredients and prior use in the equal-status pro unit are credited explicitly.

## 1. Repeated sites and the moment comparison

The source-switching identity is checked before applying the union bound. In a finite current pair with sectors \((A,\varnothing)\), the component containing a chosen source contains another source. Switching those two marks gives exactly
\[
g_A\,P^{A,\varnothing}(a\leftrightarrow b)
=G_{ab}g_{A\setminus\{a,b\}}.
\]
The normalization is correct; it is not a truncated-correlation identity. The finite labelled-copy proof works with a path chosen from the fixed total current and is a weight-preserving bijection of color fibers. The case of a zero partition sum is disposed of without using a nonexistent conditional law. This is the usual specialization of ADC, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3, and the complete specialization is retained in the reviewed note.

The argument for repeated labels is valid. If the first label has another copy, pairing it with that copy contributes precisely the original correlation, since \(G_{xx}=1\). Otherwise the remaining even multiplicities are removed modulo two, and one original label can represent each surviving source. The other pairing terms are nonnegative. Induction gives all ordinary Wick bounds, including every lattice diagonal.

For signed test coefficients, the comparison is made term by term in the expanded even moments. It does not assert a pointwise order of signed spin sums. This distinction is needed and is respected throughout.

## 2. Tightness, envelopes, and entire transforms

For a fixed positive test, spin-flip symmetry gives mean zero. The fourth-moment bound and Paley–Zygmund give the stated probability at least \(1/12\) above \(\sqrt{V_n/2}\). An unbounded subsequence of variances would violate scalar tightness, so the variance bound follows even when no moment convergence was assumed.

The positive Schwartz envelope is fixed in the mesh index. The translated bump series is locally finite, has uniformly bounded overlap, and its coefficients decay faster than each power. Differentiating the bumps retains the same decay; no differentiability of an absolute value or of a supremum function is used. Each point lies in a cube whose coefficient dominates the required tests there.

The envelope variance controls all fixed even moments through the Wick bound. Choosing a strictly higher moment gives uniform integrability for every finite mixed polynomial and every specified product of absolute powers. Weak convergence of the evaluation vector therefore gives the claimed limits, including convergence of the variances.

For any finite real source combination, the same envelope gives a Gaussian exponential bound. It also bounds absolute values of complex-source exponentials by their real part. A slightly enlarged source compact set controls derivatives and supplies uniform integrability. Thus the entire transforms converge locally uniformly; no Gaussianity of the spin limit is inferred from this upper bound.

## 3. The real-mesh normalization count

The actual critical input \(G(z)\ge c(1+\|z\|_\infty)^{-2}\) was checked against the proof of ADC Corollary 5.8, equation (5.39), and the critical nearest-neighbor assumptions in [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md). The value at zero causes no difficulty.

A fixed physical ball contains at least a constant times \(a_n^{-3}\) sites for every sufficiently fine real mesh. All pairs in this ball are at distance at most a constant times \(a_n^{-1}\); every corresponding two-point function is therefore at least a constant times \(a_n^2\). Positive test coefficients let one keep these \(a_n^{-6}\) terms, giving
\[
\operatorname{Var}X_n(H)\ge c_Hd_n^2a_n^{-4}.
\]
The bounded variance hence forces \(d_n=O(a_n^2)\), with constants allowed to depend on the given tangent subsequence. In particular the vector score's small-singleton hypothesis is automatic there.

The substitution into the independently derived Ward remainder is arithmetically correct:
\[
d_n/a_n=O(a_n),\qquad
d_n^2/a_n^3=O(a_n),\qquad
d_n^3/a_n^3=O(a_n^3).
\]
This does not prove that the remaining order-one Ward trace vanishes. No result for a nonconvergent normalization family or for the full sequence follows merely from these subsequence bounds.

## 4. Validation scope

The checks above are analytic and include the infinite-volume and Schwartz summation orders. No numerical test is needed for the tightness-to-moment argument. The nontrivial finite Boolean algebra in the companion Ward estimates is checked separately. All original obligations O1–O5 remain open.
