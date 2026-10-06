# Independent review: global Gaussian-smoothed contact-score approximation

Reviewer: `full_sequence`. Date: 2026-10-06.
Reviewed author file: `dlr-score-gaussian-smoothing-addendum.md`.

**Verdict:** all displayed estimates and their stated scope pass
independent review. No correction is requested. The weighted global
estimate is stronger than the earlier compact-uniform fixed-smoothing
statement, and its denominator handling is valid.

## 1. Slowly shrinking smoothing on fixed compact sets

The normalized spin variable has \(\mathbb E Y_N^2=1\), so
\(\mathbb P(|Y_N|\le2)\ge3/4\). On this event and for
\(|u|\le R\), the Gaussian convolution kernel is at least

\[
(\sqrt{2\pi}\varepsilon)^{-1}
\exp[-(R+2)^2/(2\varepsilon^2)].
\]

This verifies (S.6), including its prefactor. Division of the already
proved absolute numerator estimate gives precisely (S.7). If
\(\varepsilon_N\sqrt{\log N}\to\infty\), the adverse
exponential factor is \(N^{o(1)}\) on each fixed compact set and
all inverse smoothing powers are at most fixed powers of \(\log N\).
The native estimate on \(b_N\) then makes every term vanish. This
is an actual denominator bound; no density lower hypothesis is hidden
in the argument. The same slowly shrinking sequence works for each
fixed compact interval, without claiming uniformity as the interval
radius tends to infinity.

## 2. Weighted Cauchy does not require independence

At each real \(u\), writing \(\gamma=\gamma_\varepsilon(u-Y_N)>0\),
Cauchy--Schwarz applied to \(R/\sqrt\gamma\) and
\(\sqrt\gamma\) gives

\[
|\mathbb ER|^2
\le \mathbb E(|R|^2/\gamma)\,\mathbb E\gamma.
\]

The second factor is exactly \(p_{N,\varepsilon}(u)\).
Tonelli then proves (S.9). The random amplitude in \(R\) may be
correlated with \(Y_N\). This is crucial for applying the estimate
to the local DLR coefficient and its finite-difference error.

The Gaussian square-completion identity is

\[
\frac{\gamma_\varepsilon(v+s)^2}{\gamma_\varepsilon(v)}
=e^{s^2/\varepsilon^2}\gamma_\varepsilon(v+2s).
\]

After setting \(G=(v+2s)/\varepsilon\) and
\(a=s/\varepsilon\), the derivative polynomial has expectation

\[
\mathbb E[((G-a)^2-1)^2]=2+4a^2+a^4.
\]

Both the positive exponential sign and the factor
\(\varepsilon^{-4}\) in (S.11) are correct. Taking square roots
with \(|s|\le2|\delta_x|\) gives the claimed uniform shifted
weighted derivative norm.

## 3. The exact finite difference at the actual spin value

With \(z=u-Y_N\), \(\delta_x=b_Nw_x\), and actual spin
\(\sigma_x\), the conditional values of the Gaussian argument are
\(z+\delta_x\sigma_x\mp\delta_x\). Their half difference is

\[
-\delta_x\int_0^1
\gamma_\varepsilon'(z+2\delta_x\sigma_xt)\,dt.
\]

This identity holds for either spin sign and either sign of the
coefficient. Subtracting \(-\delta_x\gamma_\varepsilon'(z)\)
gives

\[
r_x(u)=-2\delta_x^2\sigma_x
\int_0^1t\int_0^1
\gamma_\varepsilon''(z+2\delta_x\sigma_xtv)\,dv\,dt.
\]

Thus (S.12)--(S.13) have the right sign, coefficient, and shifts.
The original discrete derivative is independent of the actual spin
used to express it, even though the two rewritten pieces separately
depend on that spin. No approximation of the conditional center by
the actual configuration has been left without a remainder.

Minkowski in the weighted \(L^2\) space and the verified Gaussian
identity give

\[
\left(\int\frac{r_x(u)^2}{\gamma_\varepsilon(u-Y_N)}\,du\right)^{1/2}
\le C\delta_x^2\varepsilon^{-2}
e^{2\delta_x^2/\varepsilon^2}
(1+\delta_x^2/\varepsilon^2).
\]

The prefactor \(\delta_x^2\) results from
\(2\delta_x^2\int_0^1t\,dt\), as in the author proof.

## 4. Global summation and normalization

Inserting the finite difference into the DLR identity gives

\[
q+p'=-\mathbb E[(\overline v_N-1)\gamma_\varepsilon'(u-Y_N)]
 +\sum_x\frac{w_x}{\kappa b_NA_N}\mathbb E[v_xr_x(u)].
\]

The sign of the first term is correct. The first weighted norm is
\(\varepsilon^{-1}\|\overline v_N-1\|_2\le C/(N\varepsilon)\)
because the integral of \(\gamma'^2/\gamma\) is
\(\varepsilon^{-2}\). For the remainder, weighted Cauchy followed
by Minkowski permits the sum of the individual norm bounds. Its
coefficient is

\[
\sum_x\frac{|w_x|\delta_x^2}{\kappa b_NA_N}
=\frac{b_N\sum_x|w_x|^3}{\kappa A_N}
\le\frac{b_N\|\psi\|_\infty}{\kappa}.
\]

This verifies (S.16), including its leading factor
\(b_N\varepsilon^{-2}\), not a factor involving an additional
volume power. The left side is exactly

\[
\int\frac{|q(u)+p'(u)|^2}{p(u)}\,du
\]

under the square root, so it is the global \(L^2\) norm of the
stated conditional-score difference. There is no division by an
unknown minimum of the density.

For \(h_N=N\varepsilon_N\to\infty\), the error terms obey

\[
(N\varepsilon_N)^{-1}=h_N^{-1}\to0,\qquad
\frac{b_N}{\varepsilon_N^2}=rac{b_NN^2}{h_N^2}\to0,
\quad
\frac{b_N}{\varepsilon_N}=rac{b_NN}{h_N}\to0.
\]

The exponential and polynomial corrections therefore tend to one.
The claimed condition (S.17) follows from the retained native bound
\(b_NN^2\to0\), with no unproved exponent input.

## 5. Interpretation remains limited to the same smoothed law

The density score identity
\(S_{N,\varepsilon}(U)=\varepsilon^{-1}\mathbb E[Z\mid U]\)
is exact and gives \(\|S_{N,\varepsilon}(U)\|_2\le\varepsilon^{-1}\).
For fixed smoothing, the global approximation therefore controls the
conditional projection of the otherwise divergent score. For
shrinking smoothing, it compares two quantities belonging to the same
changing smoothed law. The bound permits the norm of the score itself
to grow as \(\varepsilon_N^{-1}\).

The addendum correctly does not infer convergence to an unsmoothed
density score, absolute continuity of a scalar tangent, convergence of
Fisher information, or selection of a unique scalar spin law. Its
global weighted and compact-uniform conclusions use different norms
and different shrinking-scale conditions; neither is silently
substituted for the other. No scalar normalization or contact-dilation
response has been closed by the smoothing estimate.
