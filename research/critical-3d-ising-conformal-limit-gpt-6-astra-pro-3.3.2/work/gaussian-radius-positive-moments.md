# Gaussian radius positive moments and the limiting variance drift

Date: 2026-10-06. Supplement to the frozen batch12-amplitude-gaussian-radius-memory.md. The model is the same prescribed critical free nearest-neighbor Ising state on Z^3, and every observation width N is real. No frozen file is changed.

## 1. Statement

Use

\[
H_N=\sum_{z\in\mathbb Z^3}G(z)e^{-|z|^2/(4N^2)},\qquad
\pi_N(z)=\frac{G(z)e^{-|z|^2/(4N^2)}}{H_N},\qquad
X_N(z)=\frac{|z|^2}{4N^2}.
\tag{PM1}
\]

This is the pair-displacement radius law from GM2, not a spin-field law or a one-endpoint law. For every fixed 0<theta<1,

\[
\boxed{\sup_{N>0}\mathbb E_{\pi_N}e^{\theta X_N}
\le(1-\theta)^{-3/2}.}
\tag{PM2}
\]

Thus every fixed positive real power X_N^r is uniformly integrable, even without regular variation.

Assume the Gaussian variance regular variation GM7, with alpha>1:

\[
V_{\lambda N}/V_N\longrightarrow\lambda^{3+\alpha}
\quad\hbox{for each fixed }\lambda>0.
\tag{PM3}
\]

Then, for every fixed real r>0 and p>0,

\[
\boxed{
\mathbb E_{\pi_N}X_N^r\longrightarrow
\frac{\Gamma(\alpha/2+r)}{\Gamma(\alpha/2)},\qquad
\mathbb E_{\pi_N}(|z|/N)^p\longrightarrow
2^p\frac{\Gamma((\alpha+p)/2)}{\Gamma(\alpha/2)}.}
\tag{PM4}
\]

The same conclusions hold for the actual pair displacement law with weights w_N(x)w_N(y)G(x-y)/V_N. In particular,

\[
\boxed{h_N:=\partial_{\log N}\log H_N\longrightarrow\alpha,\qquad
k_N:=\tfrac12\partial_{\log N}\log V_N
\longrightarrow\kappa:=\frac{3+\alpha}{2}.}
\tag{PM5}
\]

The convergence of k is an already retained consequence of regular variation; Section 5 identifies its earlier proof. This supplement gives the direct positive-radius proof and the full positive-moment formula.

## 2. Exact width ratios give unconditional exponential control

By direct multiplication of the Gaussian weight,

\[
\mathbb E_{\pi_N}e^{\theta X_N}
=\frac{H_{N/\sqrt{1-\theta}}}{H_N}.
\tag{PM6}
\]

The derivative bound 0<=h_N<=3 in GM13 is exact. To recall its short proof, positivity of the real-space sum gives h_N>=0, while for s=N^2 the covariance spectral probability measure gives

\[
\frac{H_{\sqrt s}}{(4\pi)^{3/2}s^{3/2}}
=\int_{\mathbb T^3}\sum_{m\in\mathbb Z^3}
e^{-s|p+2\pi m|^2}\rho_G(dp).
\]

The right side is a decreasing positive Laplace transform. Differentiation on compact positive s intervals is justified by a smaller positive exponential parameter. Its logarithmic derivative gives h_N<=3. Integrating this bound between N and N/sqrt(1-theta) proves PM2.

For every r>0 there is a finite C_(r,theta) such that, for every L>=0,

\[
\begin{aligned}
\mathbb E_{\pi_N}[X_N^r\mathbf1_{\{X_N>L\}}]
&\le C_{r,\theta}e^{-\theta L/2}
\mathbb E_{\pi_N}e^{\theta X_N}\\
&\le C_{r,\theta}(1-\theta)^{-3/2}e^{-\theta L/2}.
\end{aligned}
\tag{PM7}
\]

Indeed x^r e^(-theta x/2) is bounded on [0,infinity), and on x>L one has e^(theta x/2)<=e^(theta x)e^(-theta L/2). This proves uniform integrability of every fixed positive real power, with an explicit tail bound. It is uniform over the actual infinite-state observation widths, not an interchange of growing finite volumes.

## 3. Gamma identification and convergence of all positive moments

Square completion and Poisson summation give

\[
V_N=\pi^{3/2}N^3H_N(1+e_N),\qquad
|e_N|+|\partial_{\log N}e_N|\le Ce^{-cN^2}.
\tag{PM8}
\]

Thus PM3 implies H_(lambda N)/H_N tends to lambda^alpha. For s>=0,

\[
\mathbb E_{\pi_N}e^{-sX_N}
=\frac{H_{N/\sqrt{1+s}}}{H_N}
\longrightarrow(1+s)^{-\alpha/2}.
\tag{PM9}
\]

PM2 gives tightness. Every subsequential weak limit has the displayed Laplace transform, which identifies the unit-rate gamma law of shape alpha/2. For a self-contained uniqueness check, push a candidate nonnegative variable to exp(-X) in [0,1]. Its integer moments and total mass are determined by PM9; polynomial approximation on [0,1] identifies the pushforward measure and hence the original law.

Apply weak convergence to the bounded continuous truncation min(X^r,L^r). PM7 controls the error uniformly before the limit, and the gamma law has a finite r-th moment. Letting L tend to infinity yields

\[
\mathbb E_{\pi_N}X_N^r\to
\frac1{\Gamma(\alpha/2)}
\int_0^\infty x^{r+\alpha/2-1}e^{-x}\,dx,
\]

which is PM4. The formula for |z|/N follows from |z|/N=2sqrt(X_N).

For the actual pair displacement law pi_N^pair, GM9--GM11 give

\[
\frac{\pi_N^{\rm pair}(z)}{\pi_N(z)}
=\frac{1+\delta_N(z)}{1+e_N}
=1+O(e^{-cN^2})
\]

uniformly in z for sufficiently large N, on the support of pi_N. PM2 and PM7 therefore pass its exponential bound, uniform integrability, and all fixed positive moments to this law. In particular the difference of the r-th moments is O_r(exp(-cN^2)).

Finally h_N=2 E_pi X_N exactly. The case r=1 gives h_N->alpha, and differentiating PM8 gives k_N=(3+h_N)/2+O(exp(-cN^2)). This proves PM5 without differentiating a regular-variation limit directly.

## 4. The fixed amplitude remains an additional obligation

Put A_N=V_N/N^(3+alpha). In the actual model, for each fixed N_0>0,

\[
\boxed{
\int_{\log N_0}^{\log N}(k_{e^t}-\kappa)\,dt
=\frac12\log\frac{A_N}{A_{N_0}}.}
\tag{PM10}
\]

Consequently convergence of this signed improper integral to a finite real value is exactly equivalent to A_N converging to a finite positive constant.

Regular variation gives A_(lambda N)/A_N->1 for fixed lambda. PM5 additionally gives the pointwise drift k_N-kappa->0. The proof above supplies neither an integrable rate for that drift nor a Cauchy bound on its integrals over unbounded logarithmic intervals. PM10 therefore remains an open fixed-amplitude requirement in the actual Ising model.

This statement does not assert that A_N fails to converge. No alternative covariance or spin model is introduced. The full non-Gaussian field limit is also not determined by a two-point displacement-radius law.

## 5. Prior occurrence and exact novelty boundary

The current own-unit work/source-audit.md, under “Regular variation, amplitude, and law shape are distinct,” already records the equivalence of regular variation and convergence of the effective variance exponent k, and the separate signed-primitive amplitude criterion. That source record adopts the earlier equal-status unit's work/scale-drift.md.

For this supplement the complete pinned scale-drift.md was reread from the read-only source-audit-input copy. Its equations (3), (5), and (6) prove the drift equivalence for a fixed smooth plateau source: a uniform derivative bound compares k(t) to its average over a short interval; regular variation fixes that average; then the interval shrinks. Its equations (7)--(8) preserve the additional amplitude integral. The current own-unit work/fourth-moment-variance-reconstruction.md, Section 6, also retains the amplitude distinction.

Thus PM5 and PM10 must not be presented as new drift/amplitude principles. In the searched current own-unit work snapshot, the explicit positive-displacement exponential identity PM6, its all-width bound PM2, and the conditional all-positive-real-moment formula PM4 were not found as a previous recorded statement. The old work/gaussian-variance-spectral-coercivity.md does have uniform moments for its auxiliary spectral-energy law, a different probability measure.

The appropriate label is a short supplement to GM's already proved gamma-radius limit: it records the direct moment passage and makes the consequent h and k limits explicit. It establishes no new unconditional exponent or amplitude convergence theorem.
