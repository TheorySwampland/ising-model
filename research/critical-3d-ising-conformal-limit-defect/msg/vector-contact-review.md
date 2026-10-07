# Vector contact review

Date: 2026-10-08. Reviewed the complete [contact-response note](../work/vector-contact-response.md) once written. The input is the already proved straight-vector estimate \(0\le C(n)\le A/n^2\), with \(A=2v^2K_{\rm IR}^2\), together with stationarity and the positive longitudinal covariance. This audit checks the consequences of that input, not the spatial-folding theorem again. A separate read-only skeptic independently confirmed the constants and sign. No numerical scan was rerun.

## Verdict

The quadratic identity, Fourier multiplier, constants \(16\) and \(5\), covariance limit, and displacement power count are correct. The written restriction of the source partition function to \(\ell^1\) is sufficient because the local vector is bounded. The \(\ell^2\) discussion makes only an \(L^2\) random-sum claim, as required.

No theorem-level correction was necessary. A cosmetic inline-math issue was reported separately. The explicit distinction between covariance convergence and a central limit theorem is essential and is correctly retained.

## Quadratic form

Since \(C\in\ell^1(\mathbb Z)\), the variance operator is bounded on \(\ell^2\). For real finite-support \(h\),

\[
\operatorname{Var}\sum_kh_kV(k)
=C(0)\|h\|_2^2+2\sum_{n\ge1}C(n)\langle h,\tau_nh\rangle.
\]

The shift is an isometry, so subtraction from \(\chi\|h\|_2^2\) gives

\[
\mathcal Q(h)=\sum_{n\ge1}C(n)\|\tau_nh-h\|_2^2.
\]

Every summand is nonnegative. The series is bounded by \(4\|h\|_2^2\sum_{n\ge1}C(n)\), and the variance is at most \(\chi\|h\|_2^2\). These bounds justify both the \(L^2\) random-sum construction and passage of the identity through finite truncations. Positivity of \(C(n)\), not covariance summability alone, is what makes this particular contact-subtracted form nonnegative.

With Fourier measure \(d\theta/(2\pi)\), the shift-difference multiplier is \(2(1-\cos n\theta)\). Thus there is no missing factor of two in

\[
\psi(\theta)=2\sum_{n\ge1}C(n)(1-\cos n\theta).
\]

The exact identity

\[
\sum_{n\ge1}\frac{1-\cos n\theta}{n^2}
=\frac{\pi|\theta|}{2}-\frac{\theta^2}{4},
\qquad |\theta|\le\pi,
\]

gives the claimed upper bound \(A(\pi|\theta|-\theta^2/2)\). The derivation in the note via the integrated Abel-regularized sine series is valid. It controls \(\chi-S(\theta)\) at zero momentum; it is not a claimed two-point Lipschitz estimate for \(S\) throughout the Brillouin zone.

## Sampling constant

For \(h_a(k)=h(ak)\), the integration intervals \([ak,a(k+n)]\) cover almost every point exactly \(n\) times. Hence

\[
\|\tau_nh_a-h_a\|_{\ell^2}^2
\le a n^2\|h'\|_{L^2}^2.
\]

The cell estimate in the note also gives

\[
\|h_a\|_{\ell^2}^2
\le2a^{-1}\|h\|_{L^2}^2+2a\|h'\|_{L^2}^2.
\]

Set \(N=\lfloor1/a\rfloor\). The contribution of \(n\le N\) is at most \(AaN\|h'\|_2^2\le A\|h'\|_2^2\). For \(n>N\), use

\[
\sum_{n>N}n^{-2}\le N^{-1}\le2a,
\qquad
\|\tau_nh_a-h_a\|_2^2\le4\|h_a\|_2^2.
\]

The resulting tail is at most

\[
16A\|h\|_2^2+16Aa^2\|h'\|_2^2
\le16A\|h\|_2^2+4A\|h'\|_2^2,
\]

because \(a\le1/2\). Adding the short part yields exactly the stated \(16,5\) constants. The restriction on \(a\) and the floor in \(N\) have both been accounted for.

## Covariance limit

The cellwise Riemann estimate

\[
\left|a\sum_kh(ak)^2-\int h^2\right|
\le a\|(h^2)'\|_1
\le2a\|h\|_2\|h'\|_2
\]

combines with \(a\mathcal Q(h_a)=O(a)\) to give the stated diagonal error. Polarization justifies the mixed covariance limit.

A slightly more explicit mixed estimate follows without another assumption. Put

\[
M(h)=16\|h\|_2^2+5\|h'\|_2^2.
\]

The bilinear form associated to \(\mathcal Q\) obeys Cauchy–Schwarz because it is positive semidefinite. Therefore

\[
\left|\operatorname{Cov}(X_a(h),X_a(g))-\chi\int hg\right|
\le a\left[\chi\|(hg)'\|_1
+A\sqrt{M(h)M(g)}\right].
\]

This corroborates the covariance statement while making no assertion about convergence of laws or higher moments.

## Source sign and scope

For \(h\in\ell^1\), \(Y(h)\) is a bounded random variable, so its source moment-generating function exists and is differentiable near zero. Its mean vanishes, and

\[
\left.\frac{d^2}{dt^2}\log\mu_\eta(e^{tY(h)})\right|_{t=0}
=\operatorname{Var}Y(h).
\]

Subtracting the local quadratic term from this logarithm leaves second derivative \(-\mathcal Q(h)\). In the \(-\log Z\) free-energy convention, adding the corresponding positive contact counterterm leaves second derivative \(+\mathcal Q(h)\). These are statements about the second variation; no bound on the entire source functional or its higher-order Taylor coefficients is inferred.

Sampled Schwartz functions lie in \(\ell^1\) for every fixed mesh, so both source and quadratic statements apply to them. Mere membership in \(\ell^2\) would not by itself establish source exponential integrability, and the note avoids that overstatement.

Finally, multiplying the unsmeared lattice vector by \(a^{-2}\), then smearing with the line measure \(a\), gives \(a^{-1}Y(h_a)\). Its variance contact term is of order \(a^{-3}\), and the present residual upper bound is of order \(a^{-2}\). Thus the power count in the displacement section is correct and does not supply a finite displacement limit. The established result remains a contact covariance and quadratic source estimate in the straight-defect channel, distinct from the original bulk-field target.
