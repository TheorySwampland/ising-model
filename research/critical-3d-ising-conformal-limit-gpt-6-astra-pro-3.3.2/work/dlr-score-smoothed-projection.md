# Gaussian smoothing of the DLR contact score: shrinking-scale and global bounds

Continuation of the score structure proof, 2026-10-06. The two estimates below replace the restricted smoothing conclusion in its original Section 7. They use the same exact DLR identity and the established covariance bound for a fixed even local observable. No new density assumption, spin limiting law, or pure-power normalization is imposed.

The root agent proposed both improvements. This note independently derives the denominator estimate, the Gaussian weighted derivative norm, and the global finite-difference bound.

## 1. Definitions and inputs

Use the notation of the score structure proof:

\[
w_x=\psi(x/N),\quad A_N=\sum_xw_x^2,\quad
Y_N=b_N\sum_xw_x\sigma_x,\quad \mathbb EY_N^2=1,
\]
\[
T_N=\frac{\sum_xw_xD_x}{\kappa b_NA_N},\qquad
\overline v_N=\frac{\sum_xw_x^2v_x}{\kappa A_N}.
\tag{S.1}
\]

The reference probe is the unit's prescribed nonnegative, smooth, compactly supported probe with a positive plateau. All sufficiently large real \(N\) are allowed. The prior proofs give

\[
\mathbb E\overline v_N=1,\qquad
\|\overline v_N-1\|_2\le C_\psi N^{-1},\qquad
b_N=o\!\left(N^{-2}(\log N)^{-1/2}\right).
\tag{S.2}
\]

In particular \(b_NN^2\to0\). The middle assertion in (S.2) follows from the \(C(1+|z|)^{-2}\) covariance envelope for the fixed even observable \(v_x\); the unnormalized weighted variance is \(O(N^4)\), and \(A_N\asymp N^3\).

Let \(Z\) be an independent standard Gaussian. For every \(\varepsilon>0\), set

\[
U_{N,\varepsilon}=Y_N+\varepsilon Z,\quad
p_{N,\varepsilon}(u)=\mathbb E\gamma_\varepsilon(u-Y_N),\quad
q_{N,\varepsilon}(u)=\mathbb E[T_N\gamma_\varepsilon(u-Y_N)],
\tag{S.3}
\]

where \(\gamma_\varepsilon\) is the centered Gaussian density of variance \(\varepsilon^2\). The density \(p_{N,\varepsilon}\) is strictly positive. Define its negative logarithmic derivative

\[
S_{N,\varepsilon}(u)=-\frac{p'_{N,\varepsilon}(u)}{p_{N,\varepsilon}(u)}.
\tag{S.4}
\]

The conditional expectation of \(T_N\) given \(U_{N,\varepsilon}=u\) has the continuous version \(q_{N,\varepsilon}(u)/p_{N,\varepsilon}(u)\).

## 2. Explicit denominator control with slowly vanishing smoothing

The bounded-derivative integration-by-parts estimate from the score structure proof yields

\[
\sup_u|q_{N,\varepsilon}(u)+p'_{N,\varepsilon}(u)|
\le C_\psi\left(
N^{-1}\varepsilon^{-2}
+b_N\varepsilon^{-3}
+b_N^2\varepsilon^{-4}\right).
\tag{S.5}
\]

For \(|u|\le R\), Chebyshev's inequality gives
\(\mathbb P(|Y_N|\le2)\ge3/4\). On that event,
\(|u-Y_N|\le R+2\). Consequently

\[
\boxed{
p_{N,\varepsilon}(u)\ge
\frac{3}{4\sqrt{2\pi}\,\varepsilon}
\exp\!\left(-\frac{(R+2)^2}{2\varepsilon^2}\right)
\quad(|u|\le R).
}
\tag{S.6}
\]

Dividing (S.5) by (S.6) proves the compact-uniform estimate

\[
\sup_{|u|\le R}
\left|\frac{q_{N,\varepsilon}(u)+p'_{N,\varepsilon}(u)}
{p_{N,\varepsilon}(u)}\right|
\le C_\psi\varepsilon
\exp\!\left(\frac{(R+2)^2}{2\varepsilon^2}\right)
\left(
N^{-1}\varepsilon^{-2}
+b_N\varepsilon^{-3}
+b_N^2\varepsilon^{-4}\right).
\tag{S.7}
\]

Thus, for every sequence

\[
\varepsilon_N\downarrow0,\qquad
\varepsilon_N\sqrt{\log N}\longrightarrow\infty,
\tag{S.8}
\]

the conditional expectation \(q_{N,\varepsilon_N}/p_{N,\varepsilon_N}\) differs from \(S_{N,\varepsilon_N}\) by a quantity tending to zero uniformly on every fixed compact interval.

Indeed \(\varepsilon_N^{-2}=o(\log N)\), so the exponential factor in (S.7) is \(N^{o(1)}\) for each fixed \(R\). All remaining inverse powers of \(\varepsilon_N\) are at most powers of \(\log N\) for large \(N\). The leading term then tends to zero as \(N^{-1+o(1)}\), while (S.2) makes the other two smaller. The same sequence, for example \(\varepsilon_N=(\log N)^{-1/4}\), works for every fixed \(R\).

This proves a shrinking-smoothing denominator bound; a separate lower-density assumption is unnecessary at these scales.

## 3. A weighted Cauchy inequality

For a random measurable function \(R(u,\omega)\), write \(Y=Y_N\), \(p=p_{N,\varepsilon}\). Pointwise Cauchy–Schwarz gives

\[
\frac{|\mathbb ER(u)|^2}{p(u)}
\le
\mathbb E\frac{|R(u)|^2}{\gamma_\varepsilon(u-Y)}.
\]

Integrating and using Tonelli gives

\[
\boxed{
\left\|\frac{\mathbb ER}{\sqrt p}\right\|_{L^2(du)}
\le
\left(
\mathbb E\int_{\mathbb R}
\frac{|R(u)|^2}{\gamma_\varepsilon(u-Y)}\,du
\right)^{1/2}.
}
\tag{S.9}
\]

There is no division by an unquantified minimum of \(p\). The estimate remains valid for signed \(R\), and no independence of \(R\) and \(Y\) is required.

The two Gaussian identities needed below are

\[
\int\frac{\gamma_\varepsilon'(v)^2}{\gamma_\varepsilon(v)}\,dv
=\varepsilon^{-2},
\tag{S.10}
\]
\[
\boxed{
\int\frac{\gamma_\varepsilon''(v+s)^2}{\gamma_\varepsilon(v)}\,dv
=\varepsilon^{-4}e^{s^2/\varepsilon^2}
\left[2+4(s/\varepsilon)^2+(s/\varepsilon)^4\right].
}
\tag{S.11}
\]

To verify the shifted identity, complete the square:

\[
\frac{\gamma_\varepsilon(v+s)^2}{\gamma_\varepsilon(v)}
=e^{s^2/\varepsilon^2}\gamma_\varepsilon(v+2s).
\]

Also
\(\gamma_\varepsilon''(v+s)
=\varepsilon^{-2}(((v+s)/\varepsilon)^2-1)\gamma_\varepsilon(v+s)\).
Changing variables to \(G=(v+2s)/\varepsilon\), a standard Gaussian, leaves
\(\mathbb E[((G-s/\varepsilon)^2-1)^2]
=2+4(s/\varepsilon)^2+(s/\varepsilon)^4\).

## 4. Exact finite differences at the actual spin configuration

Put \(\delta_x=b_Nw_x\) and \(z=u-Y_N\). The discrete derivative of
\(\gamma_\varepsilon(u-Y_N)\) in the spin at \(x\) is exactly

\[
H_x(u)
=\frac{
\gamma_\varepsilon(z+\delta_x\sigma_x-\delta_x)
-\gamma_\varepsilon(z+\delta_x\sigma_x+\delta_x)
}{2}.
\]

For either value of \(\sigma_x\), the fundamental theorem of calculus gives

\[
H_x(u)
=-\delta_x\int_0^1
\gamma_\varepsilon'(z+2\delta_x\sigma_xt)\,dt
=-\delta_x\gamma_\varepsilon'(z)+r_x(u),
\tag{S.12}
\]

where

\[
r_x(u)=
-2\delta_x^2\sigma_x
\int_0^1t\int_0^1
\gamma_\varepsilon''(z+2\delta_x\sigma_xtv)\,dv\,dt.
\tag{S.13}
\]

These formulas also hold for negative \(w_x\). The expression \(H_x\) is independent of the actual \(\sigma_x\), as a discrete derivative must be; its rewritten terms separately need not be.

Minkowski's inequality in the Gaussian weighted \(L^2\) space, followed by (S.11), yields the uniform configuration-wise bound

\[
\boxed{
\left(
\int\frac{r_x(u)^2}{\gamma_\varepsilon(u-Y_N)}\,du
\right)^{1/2}
\le
C\delta_x^2\varepsilon^{-2}
\exp\!\left(2\delta_x^2/\varepsilon^2\right)
\left(1+\delta_x^2/\varepsilon^2\right).
}
\tag{S.14}
\]

In fact every shift in (S.13) has magnitude at most \(2|\delta_x|\); the square root of (S.11) is bounded by
\(C\varepsilon^{-2}e^{2\delta_x^2/\varepsilon^2}(1+\delta_x^2/\varepsilon^2)\).
The prefactor \(2\delta_x^2\int_0^1t\,dt\) is exactly \(\delta_x^2\). No unbounded pointwise Gaussian derivative estimate has been substituted for this weighted calculation.

## 5. Global conditional-score approximation

The exact identity \(\mathbb E[D_xF]=\mathbb E[v_x\partial_xF]\), applied to the Gaussian source and combined with (S.12), gives

\[
q_{N,\varepsilon}(u)+p'_{N,\varepsilon}(u)
=-\mathbb E[(\overline v_N-1)\gamma_\varepsilon'(u-Y_N)]
+\sum_x\frac{w_x}{\kappa b_NA_N}\mathbb E[v_xr_x(u)].
\tag{S.15}
\]

For the first term, (S.9) and (S.10) give
\(\varepsilon^{-1}\|\overline v_N-1\|_2\le C_\psi/(N\varepsilon)\).
For each term in the sum, use (S.9), \(0<v_x\le1\), and (S.14).
Minkowski then permits summation of the resulting norms. Since

\[
|\delta_x|\le b_N\|\psi\|_\infty,\qquad
\frac{\sum_x|w_x|\delta_x^2}{\kappa b_NA_N}
=\frac{b_N\sum_x|w_x|^3}{\kappa A_N}
\le\frac{b_N\|\psi\|_\infty}{\kappa},
\]

the result is

\[
\boxed{
\left\|
\mathbb E[T_N\mid U_{N,\varepsilon}]
-S_{N,\varepsilon}(U_{N,\varepsilon})
\right\|_2
\le C_\psi\left[
\frac1{N\varepsilon}
+b_N\varepsilon^{-2}
\exp\!\left(C_\psi b_N^2/\varepsilon^2\right)
\left(1+b_N^2/\varepsilon^2\right)
\right].
}
\tag{S.16}
\]

Equivalently, the norm on the left is
\(\|(q_{N,\varepsilon}+p'_{N,\varepsilon})/p_{N,\varepsilon}\|_{L^2(p_{N,\varepsilon}\,du)}\).
This is a bound over the entire real line.

For fixed \(\varepsilon>0\), (S.16) tends to zero. It also tends to zero whenever

\[
\boxed{\varepsilon_N\downarrow0,\qquad N\varepsilon_N\longrightarrow\infty.}
\tag{S.17}
\]

To check the latter claim explicitly, put \(h_N=N\varepsilon_N\to\infty\). The first term is \(h_N^{-1}\). The second has leading factor
\(b_N/\varepsilon_N^2=(b_NN^2)/h_N^2\to0\);
also \(b_N/\varepsilon_N=(b_NN)/h_N\to0\), so its exponential and polynomial factors tend to one. The native estimate (S.2) therefore supplies all needed bounds.

The global weighted conclusion and the compact-uniform conclusion concern different norms. Condition (S.17) permits much smaller smoothing than (S.8), but does not by itself imply uniform pointwise convergence on a fixed compact where the densities might be small.

## 6. What is now proved, and what remains undetermined

The density score always has the conditional representation

\[
S_{N,\varepsilon}(U_{N,\varepsilon})
=\varepsilon^{-1}\mathbb E[Z\mid U_{N,\varepsilon}],
\qquad
\|S_{N,\varepsilon}(U_{N,\varepsilon})\|_2\le\varepsilon^{-1}.
\tag{S.18}
\]

Thus at each fixed smoothing scale the projection of the divergent microscopic score is globally approximated in \(L^2\) by a bounded density score. This strengthens the former local conclusion. Slowly shrinking smoothing has either the compact-uniform estimate (S.8) or the global weighted estimate (S.17), with all denominators accounted for.

For fixed \(\varepsilon\), along any scalar-law subsequence \(Y_N\Rightarrow Y\), Gaussian convolution gives locally uniform convergence of \(p_{N,\varepsilon}\) and its derivatives to the density and derivatives of \(Y+\varepsilon Z\). The limiting density score is therefore identified. Its form is valid for every possible law of \(Y\).

When \(\varepsilon_N\to0\), (S.16) compares two quantities belonging to the same \(N\)-dependent smoothed law. It proves neither convergence of those laws to a unique law nor convergence of their logarithmic derivatives to an unsmoothed density score. No absolute continuity, Fisher-information limit, or unsmoothed density lower bound is inferred. In particular, this improved conditional approximation still supplies no estimate of the nonzero contact-dilation response selecting \(b_{\lambda N}/b_N\) or a fixed pure-power amplitude.
