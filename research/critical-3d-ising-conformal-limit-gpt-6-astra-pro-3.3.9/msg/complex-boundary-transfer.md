# Complex-boundary transfer handoff

Date: 2026-10-09, Asia/Shanghai. Ising 3.3.9, second batch.

Completed [complex-boundary-transfer.md](../work/complex-boundary-transfer.md). Only the two new files for this follow-up were written; no old file was modified and no additional test was run.

## Accepted derivation

The complete preceding moment-transfer note was read. Its MT9 proves nonnegative even-moment differences independently of the real generating-function comparison. Therefore the complex extension follows by the absolute convergence and triangle inequality for that nonnegative-coefficient series:

\[
|L(z)-L_{\mathrm f}(z)|
\le L(|z|)-L_{\mathrm f}(|z|)
\le e^{v|z|^2/2}\{\cosh(B|z|)-1\}.
\]

This is an estimate for entire functions, not for complex logarithms. It specifically uses MT9 plus MT12.

Set
\[
F(\zeta)=L(\zeta/\sqrt v),\quad
f(\zeta)=L_{\mathrm f}(\zeta/\sqrt v),\quad
\varepsilon=B^2/v.
\]

For a disk \(|\zeta-i y_0|<\rho<y_0\), put \(S=y_0+\rho\). If finite free input certifies \(m\ge1\) zeros inside, with multiplicity, and a contour minimum

\[
d_*>
\frac{\varepsilon S^2}{2}e^{(1+\varepsilon)S^2/2},
\]

then Rouché gives the same \(m\) actual zeros there. The actual Lee--Yang product uses positive raw zeros \(i y_j\), counted with multiplicity:

\[
r_j=y_j^{-2},\qquad
K=12\sum_jr_j^2/V^2,\qquad V/v\le1+\varepsilon.
\]

Every transferred zero contributes at least \(v^2/S^4\). Hence the independently checked constant is

\[
\boxed{K_{\mu_c}\ge\frac{12m}{S^4(1+\varepsilon)^2}.}
\]

The sharper real error \(e^{S^2/2}(\cosh(\sqrt\varepsilon S)-1)\) can replace the displayed polynomial-exponential envelope.

## Reviewable input

The finite contour procedure keeps its two tasks separate:

1. For \(n\) equispaced circle nodes with certified values \(a_k\le|f(\zeta_k)|\),
\[
\min_\Gamma|f|\ge
\min_k a_k-\pi\rho e^{\rho^2}/n.
\]
The derivative bound is \(|f'(\zeta)|\le e^{(\operatorname{Re}\zeta)^2}\), proved by Cauchy--Schwarz and the finite normalized-source subgaussian bound.
2. The integer count is computed by the argument-principle integral, with a separate derivative bound on its integrand. The displayed error \(\pi J_*/n\), plus interval evaluation error, is sufficient. A real interval containing exactly one known positive integer certifies that count. No polygon-winding homotopy is invoked.

The note includes a conservative fixed normalization \(v_0\) for a rigorous \(\beta_c\) interval. The finite free contour must remain nonzero uniformly across that interval; count at one coupling then transfers by continuity. No monotonicity of complex zeros in \(\beta\) is assumed. With \(\alpha_+=v_+/v_0\), \(\varepsilon_+=B_+^2/v_0\), the conclusion becomes \(12m/[S^4(\alpha_++\varepsilon_+)^2]\).

## Sign test and limitation

The simpler condition

\[
f(it)+\frac{\varepsilon t^2}{2}e^{(1+\varepsilon)t^2/2}<0
\]

forces \(F(it)<0\), hence an actual zero before \(it\), and gives
\(K\ge12/[t^4(1+\varepsilon)^2]\).

Even-multiplicity zeros need not change the characteristic function's sign. The exact example
\(f(\zeta)=\cosh(\zeta/\sqrt2)^2\) records that limitation without adding a numerical check.

The old zero-mechanism handoff and its associated review were read. The two correct canonical directions are

\[
12/R_1^4\le K\le6/R_1^2.
\]

The new lower bound uses the left direction; the earlier finite-response consequence \(K\ge k\Rightarrow R_1\le\sqrt{6/k}\) uses the right direction. There is no inconsistency or reversed inequality.

## Scope

The result is a finite-to-original error certificate, not just an equivalence reformulated for original zeros. Its two inputs are actual finite free contour data and an ordinary finite plus-boundary amplitude on the same source-enclosing domain.

For fixed source, an arbitrarily deep domain makes the boundary error small, but it does not control \(S_N\), the contour margin, or domain depth on growing source scales. The note explicitly retains that missing uniform amplitude. No original field convergence, pure-power normalization, or conformal covariance is claimed.

Primary complex-analysis reference directly retrieved:
[NIST DLMF, Section 1.10(iv)](https://dlmf.nist.gov/1.10#iv), including the argument principle and Rouché's theorem; retrieval reference turn90search0. Root can open the URL if a final web citation is wanted.
