# A strict all-scale susceptibility refinement

Written 2026-09-29. For the exact critical free nearest-neighbor Ising state in three dimensions, the reflected susceptibility inequality and the sliding-scale infrared bound imply

\[
\boxed{\frac{\chi_N}{N^{4/3}}\longrightarrow\infty.}
\tag{1}
\]

This strengthens the constant lower bound in [the susceptibility note](susceptibility-bound.md) by an unbounded factor. The argument supplies no universal rate for that factor, no larger power, and no regular-variation conclusion. No claim of novelty relative to the literature is made.

## Input

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
q(k)=G(ke_1),\qquad
\chi_N=\sum_{|x|_\infty\leq N}G(x),\qquad
H_N=\sum_{k=0}^N(k+2)q(k).
\]

These are sums of the infinite-volume critical covariance, rather than susceptibilities of finite-volume Gibbs states. The MMS comparisons, axial monotonicity, and infrared bound give

\[
\chi_N\asymp\sum_{k=0}^N(k+1)^2q(k),\qquad
q(N)\leq C\frac{\chi_N}{N^3},\qquad
cN^{4/3}\leq\chi_N\leq CN^2.
\tag{2}
\]

The last lower bound, the shell comparison, and fixed-factor doubling were proved in [the susceptibility note](susceptibility-bound.md). For sufficiently large integers \(n\), [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2) gives

\[
q(n)\geq\frac{c}{\chi_{4n}+nH_{4n}}.
\tag{3}
\]

The additional input is [Aizenman–Duminil-Copin, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6): for all integers \(L\geq K\geq1\),

\[
\frac{\chi_L}{L^2}\leq C_{\mathrm{IR}}\frac{\chi_K}{K^2}.
\tag{4}
\]

The theorem applies to nearest-neighbor ferromagnets in every dimension above two, including the specified Ising state at \(\beta_c\); its factor \(\beta_c^{-1}\) is included in \(C_{\mathrm{IR}}\). The [archived primary TeX](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex) labels it `prop_mon_chi` and the inequality `eq:multi chi`.

## Refined interpolation

Put \(a_K=\chi_K/K^2>0\). Equations (2) and (4) imply, for \(k\geq K\),

\[
q(k)\leq C\frac{a_K}{k+1}.
\tag{5}
\]

For integers \(K\leq r\leq N\), split the sum defining \(H_N\) at \(K\) and \(r\). Bound the middle part by (5), and the last part by the weighted sum in (2). This gives

\[
H_N\leq H_K+C a_Kr+C\frac{\chi_N}{r}.
\tag{6}
\]

Choose \(r\) comparable to \(r_*=(\chi_N/a_K)^{1/2}\) when \(r_*\leq N\). Since \(\chi_N\geq\chi_K=a_KK^2\), one has \(r_*\geq K\), so integer rounding changes only the absolute constant. When \(r_*>N\), bound the whole sum beyond \(K\) directly by \(Ca_KN\leq C\sqrt{a_K\chi_N}\). Therefore, uniformly for \(1\leq K\leq N\),

\[
\boxed{H_N\leq H_K+C\sqrt{a_K\chi_N}.}
\tag{7}
\]

In particular, if \(\chi_N/N^2\to0\), then

\[
H_N=o(\sqrt{\chi_N}).
\tag{8}
\]

Indeed, for any fixed \(K\), divide (7) by \(\sqrt{\chi_N}\). The first term tends to zero by (2), and the resulting upper limit is at most \(C\sqrt{a_K}\). Let \(K\to\infty\).

## Proof of the refinement

Suppose (1) fails. Then there are a finite \(M\) and integers \(N_j\to\infty\) such that

\[
\chi_{N_j}\leq M N_j^{4/3}.
\tag{9}
\]

Consequently \(\chi_{N_j}/N_j^2\to0\). The sliding bound (4) promotes this subsequential statement to

\[
\frac{\chi_N}{N^2}\longrightarrow0
\quad\text{as }N\to\infty:
\]

given \(\varepsilon>0\), choose one \(N_j\) for which \(C_{\mathrm{IR}}\chi_{N_j}/N_j^2<\varepsilon\); (4) bounds every subsequent ratio by \(\varepsilon\). Thus (8) applies.

Set \(n_j=\lfloor N_j/4\rfloor\) and \(X_j=\chi_{4n_j}\). For large \(j\), monotonicity and (9) give \(X_j\leq C M n_j^{4/3}\). Combining (3) with \(q(n_j)\leq C X_j/n_j^3\) from (2) yields

\[
c n_j^3\leq X_j^2+n_jX_jH_{4n_j}.
\tag{10}
\]

After division by \(n_j^3\), the first term on the right is \(O(M^2n_j^{-1/3})\), which tends to zero. The second satisfies

\[
\frac{X_jH_{4n_j}}{n_j^2}
=\left(\frac{X_j}{n_j^{4/3}}\right)^{3/2}
\frac{H_{4n_j}}{\sqrt{X_j}}
\longrightarrow0
\]

by (8). This contradicts (10), proving (1).

## Quantitative form

For sufficiently large \(n\), every \(1\leq K\leq4n\), and \(X=\chi_{4n}\), equations (3) and (7) give

\[
n^3\leq C\left[X^2+nXH_K+n\sqrt{a_K}\,X^{3/2}\right].
\]

At least one term is at least a fixed fraction of the left-hand side. Hence

\[
\chi_{4n}\geq c\min\left\{
n^{3/2},\ \frac{n^2}{H_K},\
n^{4/3}\left(\frac{\chi_K}{K^2}\right)^{-1/3}
\right\}.
\tag{11}
\]

The constants are independent of \(K\) and \(n\). If \(a_K\to0\), the coefficient of the last power can be made arbitrarily large by first fixing a sufficiently large \(K\). If \(\liminf a_K>0\), the simpler bound \(\chi_N\geq cN^2\) already implies (1). The small-\(a_K\) branch supplies no rate, so these alternatives give no unconditional rate in (1).

## Normalization consequence

Use the fixed nonnegative compactly supported smooth test \(\psi\) from [the compactness route](compactness-route.md), with \(\psi\geq1\) on a unit cube. Its variance and normalization are

\[
V_a=\mathbb E\left[\sum_x\sigma_x\psi(ax)\right]^2,
\qquad b_a=V_a^{-1/2}.
\]

The previously proved comparison \(V_a\asymp a^{-3}\chi_{\lfloor1/a\rfloor}\) and (1) imply

\[
\frac{V_a}{a^{-13/3}}\longrightarrow\infty,
\qquad
\boxed{b_a=o(a^{13/6}).}
\tag{12}
\]

Thus the field with coefficient exactly \(a^{13/6}\) is not tight even on the single test \(\psi\). Put \(Y_a=a^{13/6}\sum_x\sigma_x\psi(ax)\). Its variance diverges, while the Ising fourth-moment bound gives \(\mathbb EY_a^4\leq3(\mathbb EY_a^2)^2\). Paley–Zygmund applied to \(Y_a^2\) gives \(\mathbb P(|Y_a|\geq\sqrt{\mathbb EY_a^2/2})\geq1/12\), contradicting scalar tightness.

## Scope

The proof uses exact-model correlation inequalities, without covariance radiality, a power-law hypothesis, bubble divergence, or a scaling limit. It does not imply an all-scale \(N^{3/2}\) lower bound, a critical exponent, convergence of normalized laws, or exclusion of contact covariance tangents. In particular, the unbounded factor in (1) can remain much smaller than any positive power of \(N\). The argument concerns the fixed critical state and does not assert a uniform little-o refinement throughout a near-critical window.

## Review

The derivation and its quantitative interpolation were independently checked before writing. Two separate complete written reviews and the research lead passed the all-scale limit, the uniform cutoff and floor handling, the quantitative minimum bound, and the normalization and non-tightness consequences.
