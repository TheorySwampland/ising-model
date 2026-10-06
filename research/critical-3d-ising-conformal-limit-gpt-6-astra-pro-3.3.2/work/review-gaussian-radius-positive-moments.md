# Independent review: positive Gaussian displacement-radius moments

Reviewer: source branch. Date: 2026-10-06.

## Verdict and exact reading scope

The proof PM1–PM10 is accepted with the range conventions recorded below. The complete input was read:

- batch12-law-gaussian-radius-positive-moments.md, 7467 bytes, SHA256 296344e027245008e3548a593e3f881c08f6b3e91a43933fd1f4e2515106d596.
- The native definitions and the complete supporting arguments GM9–GM15 were reread in batch12-amplitude-gaussian-radius-memory.md. That complete file has 22726 bytes and SHA256 7a8f4501ce388170d3d6ccc8c21b43463e2ceac11dbba473b594151e4e8d88fd. This review does not claim a fresh audit of all later GM sections.
- The own-unit source-audit.md section “Regular variation, amplitude, and law shape are distinct,” and the amplitude discussion surrounding (6.2) in fourth-moment-variance-reconstruction.md were reread. The old scale-drift source was not freshly reread by this reviewer.

No numerical test is needed for these exact positive-sum arguments. No frozen source file was changed.

## 1. The all-width exponential estimate is exact for the specified law

All arguments concern the actual critical covariance, with \(0\le G(z)\le1\), \(G(0)=1\), and positive definite \(G\). Gaussian summability permits differentiation for every positive real width, uniformly on compact positive-width intervals. A positive covariance spectral measure, without any density assumption, gives

\[
\frac{H_{\sqrt s}}{(4\pi)^{3/2}s^{3/2}}
=\int_{\mathbb T^3}\sum_m e^{-s|p+2\pi m|^2}\rho_G(dp).
\]

The right side decreases with \(s\). A smaller positive Laplace parameter dominates its differentiated sum; real-space positivity independently gives \(H_N'\ge0\). Consequently \(0\le h_N\le3\) holds for every \(N>0\).

For \(0<\theta<1\), multiplication of the real-space weight proves the identity

\[
E_{\pi_N}e^{\theta X_N}=\frac{H_{N/\sqrt{1-\theta}}}{H_N}.
\]

Integrating the exact bound on \(h\) proves PM2, including its exact constant and its supremum over all positive widths. There is no regular-variation hypothesis in this step. For every \(r>0\),

\[
x^r e^{-\theta x/2}\le \left(\frac{2r}{e\theta}\right)^r.
\]

On \(x>L\), the remaining factor \(e^{\theta x/2}\) is at most \(e^{\theta x}e^{-\theta L/2}\). This proves PM7 with an explicit finite constant and proves uniform integrability of \(X_N^r\).

## 2. Gamma convergence and every fixed positive moment

For large \(N\), the retained square-completion identity gives

\[
V_N=\pi^{3/2}N^3H_N(1+e_N),\qquad e_N=O(e^{-cN^2}).
\]

Thus the assumed variance regular variation implies regular variation of \(H_N\) with index \(\alpha\). Its exact smaller-width ratio gives

\[
E_{\pi_N}e^{-sX_N}
=H_{N/\sqrt{1+s}}/H_N
\longrightarrow(1+s)^{-\alpha/2},\qquad s\ge0.
\]

PM2 gives tightness, and the displayed transform identifies the probability limit as the gamma law of shape \(\alpha/2\) and rate 1. The proof's uniqueness argument is valid: integer Laplace arguments give all polynomial moments of \(e^{-X}\) on the compact interval \([0,1]\), including its total mass, and polynomial approximation determines that pushforward measure.

For \(r>0\), apply weak convergence to \(\min(x^r,L^r)\) and then PM7. The limiting integral is

\[
\frac{\Gamma(\alpha/2+r)}{\Gamma(\alpha/2)}.
\]

Since \(|z|/N=2\sqrt{X_N}\), the second formula in PM4 has precisely the factor \(2^p\) and gamma argument \((\alpha+p)/2\). The argument covers every fixed positive real power, with no growing-power assertion.

## 3. The actual pair law: precise constants and width range

For \(z=x-y\), square completion gives the exact inner factor

\[
C_N(z)=\sum_xe^{-|x-z/2|^2/N^2}
=\pi^{3/2}N^3(1+\delta_N(z)).
\]

The nonzero Poisson terms are \(e^{-\pi^2N^2|m|^2}(-1)^{m\cdot z}\). Uniformly in \(z\), their absolute sum is exponentially small for \(N\ge1\). Therefore the actual displacement density is exactly

\[
\pi_N^{\rm pair}(z)
=\pi_N(z)\frac{1+\delta_N(z)}{1+e_N},
\qquad e_N=E_{\pi_N}\delta_N.
\]

For all sufficiently large \(N\), the denominator is uniformly separated from zero. Thus the relative density error is \(O(e^{-cN^2})\). PM2 bounds all fixed positive moments uniformly, so for each fixed \(r>0\)

\[
|E_{\pi_N^{\rm pair}}X_N^r-E_{\pi_N}X_N^r|
\le Ce^{-cN^2}E_{\pi_N}X_N^r
=O_r(e^{-cN^2}).
\]

This proves the stated actual-pair version of PM4 and its uniform integrability as \(N\to\infty\).

Two scope clarifications should stay explicit when this supplement is integrated:

- The exponentially small Poisson error and its derivative in PM8 have the inherited range \(N\ge1\), or sufficiently large \(N\). They are not estimates near \(N=0\).
- The exact all-width constant \((1-\theta)^{-3/2}\) in PM2 is for \(\pi_N\). Relative comparison gives for the actual pair law the large-width bound \((1+O(e^{-cN^2}))(1-\theta)^{-3/2}\). It does not by itself give the identical sharp constant for all widths.

If an all-width finite exponential bound for the actual pair law is desired, it follows without changing any limit statement. Its unnormalized exponential weight has quadratic exponent

\[
-\frac{|x+y|^2+(1-\theta)|x-y|^2}{4N^2}
\le-\frac{(1-\theta)(|x|^2+|y|^2)}{2N^2}.
\]

For \(0<N\le N_0\), use \(G\le1\), \(V_N\ge1\), and dominate the double sum by

\[
\left[\sum_xe^{-(1-\theta)|x|^2/(2N_0^2)}\right]^2<\infty.
\]

Combining this with the large-width comparison yields a finite all-width constant depending on \(\theta\); no equality with the PM2 constant is asserted. The same exponential-tail argument then gives all-width uniform integrability of fixed positive powers for the actual pair law.

## 4. Drift, amplitude, and novelty boundary

The derivative correction in PM8 is justified. Differentiating \(e_N=E_{\pi_N}\delta_N\) contributes \(E\dot\delta_N\) and \(\operatorname{Cov}_{\pi_N}(\delta_N,2X_N)\). The latter is at most \(2\|\delta_N\|_\infty E(2X_N)\le6\|\delta_N\|_\infty\); the former is \(O(N^2e^{-cN^2})\). Absorbing the polynomial preserves an exponential bound for large \(N\).

The identities \(h_N=2E_{\pi_N}X_N\) and
\[
k_N=(3+h_N)/2+\tfrac12\dot e_N/(1+e_N)
\]
therefore prove PM5 from the first positive moment. No derivative of a regular-variation limit is taken.

Finally, direct differentiation gives
\[
\partial_{\log N}\log\!\left(V_N/N^{3+\alpha}\right)
=2(k_N-\kappa).
\]
Integrating proves PM10, and finite convergence of this signed primitive is equivalent to a finite positive amplitude. Pointwise drift convergence supplies no summability rate.

As the proof states, regular variation implying convergence of the effective exponent and the additional signed-primitive amplitude criterion were already retained in this unit. This supplement records the positive displacement exponential bound and the direct passage to all positive real moments. It proves neither a new unconditional exponent nor convergence of the fixed amplitude or the full non-Gaussian field law.
