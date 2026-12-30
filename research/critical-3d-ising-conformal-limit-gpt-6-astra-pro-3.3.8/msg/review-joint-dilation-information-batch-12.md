# Independent review of joint physical-scale information, batch 12

Unit **Ising 3.3.8**. Reviewer: **audit_geometry**.
Date: 2026-10-11 UTC. **Verdict: PASS for the exact stated scope.**

## 1. Frozen material and independence

The complete author manuscript
[joint-dilation-information-batch-12.md](../work/joint-dilation-information-batch-12.md)
was read and independently checked. This verdict binds its exact UTF-8
bytes:

* byte count: 27113;
* LF count: 725;
* SHA-256:
  bd1beb460264f2902426ffe22c7b46d151efd37c017c20e7248f8fa8efb7cc2c.

The complete
[joint-attempt-batch-12.md](joint-attempt-batch-12.md) was also read:

* byte count: 15863;
* LF count: 276;
* SHA-256:
  362a23aa02b0eb1cdda6a679257c72ae61c6aab4fd24aebf454cf63a27a75def.

The reviewer did not participate in forming this joint proof. The
reviewer was separately developing the periodic conditional-elimination
manuscript when root assigned this review. Assignment messages, the
author's proposed conclusions and root's own check are not used as
proof. The first complete read matched the subsequently announced
frozen hash. All calculations below concern that frozen manuscript,
not a scalar theorem silently substituted for it.

No amendment to the author text is required for this verdict. No
mathematical program or old checker was run. A text-only hash/length
operation verified custody; the mathematical verification is analytic.

## 2. Accepted statement and its boundaries

For a fixed finite vector \(X_t\) and its actual velocity \(V_t\) in
the unchanged original critical Ising state, assume a common
nonnegative summable coefficient envelope for both, with variance
\(H_t\le H_0\). For every fixed positive-definite diagnostic noise
matrix \(D\), the residual from the moving Gaussian covariance score
satisfies
\[
 \mathcal R_D(t)\le C_{m,H_0,D}\min(1,\Delta_t)^2.
\]
The covariance \(C_t=EX_tX_t^{\mathsf T}\) may be singular. Its actual
derivative is retained, and the exact energy identity is
\[
 \mathcal J_D
   =\mathcal G_D-\tfrac14Q_t(B_t)+\mathcal R_D.
\]

This is a finite-vector estimate at fixed strictly positive noise.
There is no uniform claim for growing dimension or vanishing noise,
and no identification with a finite spin-query record. The defect
belongs to an envelope that also covers the velocity. The reference
Gaussian-probe defect is substituted only after the paid scale or
tail estimates in Section 7. The original-model information length,
fixed amplitude and non-Gaussian conformal limit remain open.

## 3. Envelope moments and fixed-source Lee--Yang input

JI4 follows without signed-source Lee--Yang. Expansion of an even
moment of a signed source and positivity of even spin moments bound
it by the corresponding moment of the positive coefficient envelope.
Ordinary Wick domination then gives the Gaussian envelope bound.
The same reasoning applies to the combined \((X,V)\) vector.
Consequently the fourth, eighth and higher moments used in the
information tails are uniformly bounded.

At each fixed nonnegative summable source, the random variable is
bounded by its coefficient \(\ell^1\) norm. The paired Hadamard
product therefore has no quadratic Gaussian factor. The identities
\(\sum\lambda_j=H/2\) and \(\sum\lambda_j^2=\Delta/12\) give
\[
 |\kappa_{2n}(Y)|
 \le \frac{(2n)!}{n}(\Delta/12)^{n/2},\qquad n\ge2.
\]
Finite free-box and finite-source passages, then deterministic
\(\ell^1\) tails, preserve that fixed-source statement. JI5 does not
assert the same zero geometry for a signed or complex source.

The four-point sign includes repeated labels. It makes a smaller
nonnegative source have a no-larger fourth defect. If the envelope
is nonzero, a repeated diagonal quadruple already makes its defect
strictly positive. If the envelope is zero, all observables and
velocities vanish, so the zero-defect information conclusion is
immediate.

## 4. All-order polarization and the analytic velocity series

The order-dependent constants were recomputed. At degree \(d=2n\),
the Lagrange denominator is \(d^{-d}j!(d-j)!\), and each numerator
factor at \(-1\) is at most two. Therefore the sum of absolute
interpolation coefficients is bounded by
\[
 4^d d^d/d!\le12^d.
\]
This proves the signed diagonal JI6 from the nonnegative interval.

In JI7, the sign polarization has prefactor \(1/(2^d d!)\).
There are \(2^d\) terms, and each diagonal source has envelope
\(d r_t\). Its fourth defect scales by \(d^4\), hence its
\(d\)-cumulant bound scales by \(d^d\). The additional factor is
thus \(d^d/d!\le e^d<3^d\), giving \(36^d\) for real mixed
sources. Expansion into real and imaginary parts contributes at
most \(2^d\) terms and gives \(72^d\) in JI8. The individual
envelope factors scale as exactly \(\prod a_i\). After division
by the cumulant factorial these constants remain exponential.

The even series is controlled by \(\sum_{n\ge2}\xi^n/n\), with
\(\xi=72^2b(z)^2\sqrt{\Delta/12}\). It converges locally uniformly
on the connected complex \(\ell^1\) ball \(\xi<1\). Its
exponential agrees with the actual transform near zero, hence
throughout that domain. This proves an analytic logarithm on the
stated expanding domain; it does not claim global signed-source
Lee--Yang behavior.

An actual physical derivative inserts one \(z\cdot V\) into the
\(2n\)-cumulant and multiplies by \(2n\). Thus the derivative series
is bounded by \(2\sum_{n\ge2}\xi^n\), giving JI11. No envelope
or defect derivative is taken. Locally \(C^1\) coefficient maps
justify this identity near the origin. At a fixed time, both the
logarithmic transform derivative and the velocity series are
analytic on the already proved zero-free domain; analytic
uniqueness extends their equality there. A moving zero-free
domain is not presumed.

For \(z=\eta+iu\), the modulus retains
\[
 \exp[(\eta^{\mathsf T}C\eta-u^{\mathsf T}Cu)/2].
\]
The transform derivative includes \(z^{\mathsf T}\dot C z\).
Consequently JI12 has the stated degree-four and degree-six
factors with exactly the covariance damping used below.

## 5. Fixed positive noise: central denominator and actual tail

Differentiating the actual mixture gives the score
\[
 a(U)=E[V^{\mathsf T}D^{-1}G_D\mid U],
\]
with the stated positive sign. Uniform second moments bound its
Fisher energy, and uniform higher moments bound the polynomial
Gaussian score. Hence defects bounded away from zero are covered
by enlarging one fixed constant.

For small defects, \(\eta=(C+D)^{-1}y\) uses only
\(C+D\ge v_-I\). The entire-transform estimates JI19 together
with \(D>0\) pay the coordinatewise contour shift, including its
vertical sides. No lower eigenvalue of \(C\) is used.

Inside \(|y|^2\le K_0\log(e/\Delta)\), the frequency cutoff
\(|u|\le\Delta^{-1/8}\) lies inside the local analytic domain
for small enough defect. Multiplication of the local transform
bound, noise factor and inverse Laplace factor gives
\[
 e^{-y^{\mathsf T}(C+D)^{-1}y/2}
 e^{-u^{\mathsf T}(C+D)u/2}.
\]
Integration of the polynomial factors therefore produces the
matching density \(\gamma_{C+D}\), with uniformly bounded
determinant constants, in JI20.

The omitted frequencies use the actual transform instead of an
expansion outside its convergence domain. Relative to
\(\gamma_{C+D}\), their contribution has the bound
\[
 \operatorname{poly}(|\eta|,\Delta^{-1/8})
 \exp\{K|\eta|^2-c\Delta^{-1/4}\}.
\]
Here \(|\eta|^2=O(\log(e/\Delta))\), so this is smaller than
every fixed power of the defect throughout any fixed logarithmic
window. Thus JI20 includes the complete Fourier integrals and
holds for every fixed strictly positive \(v_-\).

The central lower bound \(p\ge\gamma_{C+D}/2\) follows from
\(\Delta(1+R_\Delta^4)\to0\). The exact identity
\[
 p(a-g)
  =(\partial_t p-\partial_t\gamma_{C+D})
       -g(p-\gamma_{C+D})
\]
then yields the central \(O(\Delta^2)\) information bound.
After squaring, the largest polynomial degree is twelve, whose
Gaussian moment is uniformly bounded.

On the complement, conditional Cauchy--Schwarz uses the actual
variable \(T=V^{\mathsf T}D^{-1}G_D\), whose fourth moment is
uniformly bounded. The coordinate subGaussian estimate gives
\(\mathbb P(|U|>R)\le2m e^{-R^2/(2S)}\). A second
Cauchy--Schwarz step bounds the tails of both score energies by
\(C e^{-R^2/(4S)}\). With \(K_0=16(S+1)\), this is smaller
than a constant times \(\Delta^2\). This proves JI17, uniformly
over a fixed compact spectral interval for \(D\).

No global inverse estimate involving the narrower noise density
is used to pay the information integral. The matching denominator
is used only where proved, and the complement is paid by the
original mixture. This distinction is correctly observed.

## 6. Exact fourth-tensor correction and its sign

Let \(\Sigma=C+D\) and
\(B=\Sigma^{-1}\dot C\Sigma^{-1}\). The fourth cumulant of
\(X+G_D\) equals that of \(X\). Expanding the quadratic score gives
\[
 E_p g^2
  =\tfrac12\operatorname{tr}[(B\Sigma)^2]+\tfrac14Q(B)
  =\mathcal G_D+\tfrac14Q(B).
\]
At the time of evaluation, keeping \(B\) fixed inside the
integral against \(\partial_t p\) gives
\[
 E_p(ag)=\tfrac12\operatorname{tr}(B\dot C)=\mathcal G_D.
\]
The zero integral of \(\partial_t p\) removes the constant
score term. This does not differentiate a moving \(g_t\) while
omitting its derivative.

It follows that
\(\mathcal R_D=\mathcal J_D-\mathcal G_D+\tfrac14Q(B)\).
Thus the minus sign in JI27 is correct. Absolute contraction
against \(-U_4\) proves the entrywise fourth-tensor bound in
JI25. A general \(Q(B)\) need not have either sign; the
manuscript asserts none. The Gaussian covariance energy is
retained when passing to actual information.

## 7. Original-source applications and cutoff discipline

The tile estimate JI31 covers signed weights and nonsmooth
positive envelopes. On each tile, \(G\ge0\) bounds the
weighted \(L^2\) norm by its coefficient supremum times the
unweighted tile norm. A lower bound on the Gaussian in the
origin tile pays the denominator. Summing tile suprema gives
the uniform real-\(L\) estimate for a finite \(p_s\) seminorm,
\(s>3\). Applied to the Gaussian derivative it also bounds
the normalization slope.

One sufficiently large polynomially decaying positive envelope
therefore covers a fixed Schwartz vector and its actual
velocities with uniform variance. It remains only a proof
envelope; the original vector and normalizer are unchanged.

For a finite Gaussian list, a strictly broader Gaussian covers
fixed shifts and derivative polynomials. Positive four-point
Hölder interpolation at \(L,bL,BL\) yields
\((b^{-2}-B^{-2})/(1-B^{-2})\); bounded original normalizer
ratios then give JI32. GD19 provides the polynomial-Gaussian
logarithmic factor used in JI33.

For arbitrary fixed Schwartz lists, the envelope-tail \(L^4\)
estimate is \(O(R^{s-p})\). Factoring differences of second
and fourth moments gives JI35 with that power. The cutoff
envelope is at most \(C e^{4R^2}w\), hence its fourth defect
costs \(e^{16R^2}\), as in JI36. With
\(R^2=\log(D_*/d_L^g)/32\), that term is \(O(\sqrt{d_L^g})\).
The tail gives any prescribed inverse logarithmic power by
choosing \(p\) sufficiently large. Squaring via JI17 and
renaming the fixed exponent proves JI34.

The cutoff only estimates the envelope at one fixed time.
It is neither inserted into the actual observation and velocity
nor differentiated. No unbounded score norm is passed through
a source truncation.

## 8. Conditional information length

JI37 follows from the triangle inequality for \(a=(a-g)+g\),
the uniform fourth-moment bound for \(g\), and
\[
 \dot C_{ij}
   =\int(y_i y_j-\Sigma_{ij})a(y)p(y)\,dy.
\]
Cauchy--Schwarz in the last identity gives
\(\|\dot C\|_{\mathrm F}\le C\sqrt{\mathcal J_D}\).
This requires no small defect or covariance lower eigenvalue.

Under the separately assumed JI38, the square-root density
is Cauchy in \(L^2\). Its nonnegative limit has norm one, so
the smoothed laws converge in total variation. The original
vector laws are tight; injectivity of Gaussian convolution
on characteristic functions makes all unsmoothed subsequential
limits coincide. Uniform exponential moments pay every fixed
mixed moment. The conclusion holds on all real times.

The final field-level consequence additionally assumes the
length input on every finite prefix of a determining list
and adopts the previous strong-\(S'\) tightness and moment
envelopes. Neither that length nor fixed amplitude,
non-Gaussianity or Möbius covariance follows merely from the
proved information upper bound.

## 9. Sources actually checked

In addition to the two complete frozen new files, this
reviewer read:

* [GD04](../work/gaussian-defect-transfer-batch-04.md),
  Sections 1--4 through GD19 and the following Schwartz
  argument through its displayed source-tail bounds.
  This includes the full signed diagonal interpolation
  and fixed-source product passage used here.
* [RF04](../work/retained-joint-flow-batch-04.md),
  the positive four-point measure and full scale
  interpolation RF6--RF12, continuing through RF15.
* The complete pinned 3.3.1
  [Lee--Yang fourth-defect repair](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md).
  Its coefficientwise Gaussian lower-moment bound and
  ordinary Wick-gap contraction, including repetitions,
  support JI14.

These are explicit inherited interfaces. Every ancestor,
primary paper and old review in those chains was not freshly
reread, and their programs were not run. The literal
all-order formula with a smaller actual Ising lower moment,
which the repair rejects, is not used.

The scalar batch-11 information theorem was not used as a
proof of this joint result. The complete mixed and complex
expansion, matrix contour argument, actual mixture tail,
covariance score and fourth-tensor algebra were checked
directly. All accepted conclusions retain finite dimension,
fixed positive noise, the common source-and-velocity envelope,
and the separate original-model length and field obligations.
