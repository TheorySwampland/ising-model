# Batch 23: critical susceptibility amplitude and a fixed scalar boundary

Unit **Ising 3.3.6**, 2026-10-12 UTC. This batch continues the verified [B22 publication](../msg/publication-batch22.json). The complete original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. The actual-model advance

For the prescribed infinite-volume critical free state on the cubic lattice, let
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\qquad
\chi(R)=\sum_{\|x\|_\infty\le R}G(x),\qquad
L=\limsup_{R\to\infty}\frac{\chi(R)}{R^{3/2}},\quad
\ell=\liminf_{R\to\infty}\frac{\chi(R)}{R^{3/2}}.
\]
The sum truncates the covariance of this one infinite state; its Gibbs measure does not change with \(R\).

The complete [SL manuscript](../work/batch23-susceptibility-amplitude.md), SL5–SL6, proves that one model-dependent \(c_*>0\) satisfies
\[
\boxed{L\ge\sqrt{c_*}>0.}
\]
If, in addition, \(L<\infty\), it proves
\[
\boxed{0<\ell\le L<\infty,\qquad \ell L\ge c_*.}
\]
Thus an eventual upper bound \(M R^{3/2}\) forces an eventual lower bound of the same order, with constant of order \(1/M\). Without that additional upper bound, the result gives arbitrarily large good scales. In particular it excludes a global asymptotic \(\chi(R)=o(R^{3/2})\), including an eventual upper bound \(C R^{3/2}/(\log R)^a\) for \(a>0\). It does not establish a positive \(\ell\) when \(L=\infty\).

No covariance exponent, pure power law, regular variation, non-Gaussianity, or continuum limit is assumed in this proposition. The integer-to-real-radius passage is part of the proof.

## 2. Why the amplitude result follows

The directly checked primary input is Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3, equation (1.13). With \(g(k)=G(ke_1)\) and \(H_N=\sum_{k=0}^N(k+2)g(k)\), it gives
\[
g(n)\,[\chi(4n)+nH_{4n}]\ge c_D
\]
for every sufficiently large integer at \(\beta_c\). The finite-temperature restriction \(n\le L(\beta)\) imposes no finite cutoff at \(\beta_c\). MMS gives \(g(n)\le K_M\chi(n)/n^3\).

If \(L<\infty\), fix \(M>L\) and then a finite \(K\) after which \(\chi(k)\le Mk^{3/2}\) holds at every integer. Keep the entire initial contribution \(A_K=\sum_{k<K}(k+2)g(k)\). The tail satisfies
\[
H_{4n}\le A_K+12K_M M\sqrt n,\qquad
\chi(4n)\le8Mn^{3/2}.
\]
Consequently
\[
c_D\le K_M\frac{\chi(n)}{n^{3/2}}
\left[(8+12K_M)M+\frac{A_K}{\sqrt n}\right].
\]
First let \(n\to\infty\) with \(M,K\) fixed. Only afterwards send \(M\downarrow L\). This order pays the finite initial contribution without assigning it a uniform bound. It also rules out \(L=0\). The case \(L=\infty\) makes the positive-limsup conclusion immediate and supplies no liminf estimate.

The original equal-status unit already proved an all-scale \(4/3\) lower bound, strict \(\chi(R)/R^{4/3}\to\infty\), and a limsup statement for the logarithmic growth exponent. SL strengthens the last statement to a positive limsup amplitude and identifies its finite-limsup consequence. Those earlier results and their independent adoption are credited in the [formation/source record](../input/batch23-intake.md); no literature-priority claim is made.

## 3. The remaining all-scale estimate

Set \(F_N=\sum_{k=0}^N(k+1)^2g(k)\). MMS shell comparisons give \(F_N\asymp\chi(N)\). Exact finite summation by parts yields
\[
H_N=a_NF_N+\sum_{k<N}(a_k-a_{k+1})F_k,\qquad
a_k=\frac{k+2}{(k+1)^2},\quad
a_k-a_{k+1}=\frac{k^2+5k+5}{(k+1)^2(k+2)^2}.
\]
Thus
\[
H_N\asymp\frac{\chi(N)}{N+1}
+\sum_{k<N}\frac{\chi(k)}{(k+1)^2}.
\]
A sufficient new original-model estimate is a uniform Hardy bound
\[
\sum_{k<N}\frac{\chi(k)}{(k+1)^2}
\le K_H\frac{\chi(N)}{N+1}.
\tag{B23-H}
\]
It would absorb the second term in the DCP denominator and prove \(\chi(R)\ge cR^{3/2}\) at every sufficiently large real \(R\).

One sufficient relative-growth hypothesis is
\[
\chi(k)\le A\left(\frac{k+1}{N+1}\right)^p\chi(N),
\qquad p>1,\quad 0\le k\le N,
\]
with constants independent of both indices and every sufficiently large \(N\). Neither this hypothesis nor B23-H has been proved for the actual model. The already paid sliding estimate
\(\chi(N)/N^2\le C\chi(k)/k^2\) lower-bounds earlier mass for fixed terminal mass; it does not provide the needed upper bound.

B23-H is sufficient for this scalar route. It is not asserted necessary for every possible proof, and the full geometric reflected inequality (1.12) is not declared exhausted.

## 4. One fixed profile separates the remaining scalar quantifiers

The earlier unit supplied a two-mass family demonstrating a failure of uniform scalar absorption across that family. Each fixed member eventually behaves differently; the family did not settle the eventual bound for one fixed profile.

The complete [HS manuscript](../work/batch23-fixed-hierarchy.md) joins that credited mechanism into a single fixed positive sequence:
\[
w_j=2^{-3^j},\quad L_j=w_j^{-4},\quad W=\sum_{j\ge0}w_j,\qquad
g_{\rm HS}(n)=\frac{\sum_{j\ge0}w_j e^{-n/L_j}}{W(n+1)}.
\]
Define \(F_N,H_N\) from this sequence as above. All constants are fixed for this one sequence. Positive summation gives
\[
F_N\asymp W^{-1}\sum_jw_j\min\{(N+1)^2,L_j^2\},\qquad
H_N\asymp W^{-1}\sum_jw_j\min\{N+1,L_j\}.
\]
For \(L_j\le n<L_{j+1}\), the \(j+1\) component supplies \(g_{\rm HS}(n)\), the \(j\) component supplies \(H_n\), and
\(w_{j+1}w_jL_j=1\). It follows that
\[
ng_{\rm HS}(n)H_n\ge c,\qquad
g_{\rm HS}(n)[F_{4n}+nH_{4n}]\ge c.
\]
Nevertheless the peak scales \(N=L_j\) and valley scales \(N_j=w_j^{-5}\) give
\[
\frac{F_{L_j}}{L_j^{3/2}}\gtrsim w_j^{-1}\longrightarrow\infty,
\qquad
F_{N_j}\asymp w_j^{-7},\quad H_{N_j}\asymp w_j^{-3},
\]
\[
\frac{F_{N_j}}{N_j^{3/2}}\asymp w_j^{1/2}\longrightarrow0,\qquad
\frac{N_jH_{N_j}}{F_{N_j}}\asymp w_j^{-1}\longrightarrow\infty.
\]
No model-dependent eventual Hardy absorption holds even for this one scalar profile. Its valley ratio is of order \(N_j^{-1/10}\), so adding any fixed logarithmic loss to the proposed all-scale \(3/2\) lower bound does not repair the scalar implication.

The construction also obeys normalization, positivity, monotonicity, complete monotonicity, the pointwise infrared upper bound with \((n+1)g_{\rm HS}(n)\to0\), a classical \(c/(n+1)^2\) lower bound, and the scalar shell inequality. Its sliding comparison is exact:
\[
\frac{F_L}{L^2}\le\frac{F_K}{K^2}\qquad(L\ge K\ge1).
\]
It retains strict all-scale \(F_N/N^{4/3}\to\infty\) and scalar bubble divergence. The proof checks these analytically, including the first hierarchy interval and all intervening scales.

The object is a scalar moment sequence. No spatial covariance, reflection-positive spatial field, Gibbs state or nearest-neighbor Ising realization is constructed. The stronger DCP geometric reflected inequality is not simulated. In particular HS does not imply that the actual cubic model has such valleys; it records the limitation of precisely the displayed scalar controls.

## 5. Relation to the original response and field goals

B16 MC15–16 and B17 BC2–5/BC29 already show that the specified bounded homogeneous crossover or affine boundary certificate needs a positive all-scale lower bound at the \(R^{3/2}\) susceptibility power. That is a necessary cost, not a sufficient non-Gaussianity theorem.

SL pays an actual amplitude limsup. HS shows why, within the checked scalar controls, the unbounded-limsup case still requires additional information. Neither manuscript supplies the full boundary-amplitude upper estimate or the moving-field exterior response budget in B22 TF35–37. No positive uniform Binder deficit is inferred.

The original fixed pure-power normalization, full real-mesh random-distribution convergence, all Schwartz mixed moments, non-Gaussianity, full OS and clustering package, smooth separated kernels, exact Riesz normalization and complete Möbius/SCT covariance remain unproved. The conditional finite-star OS result from B22 keeps its original assumptions.

The next response investigation concerns the actual positive-field two-replica disagreement law. Its prospective complete conditional sector and nonnegative response decomposition are separate research; no in-progress result from that investigation is an input to this batch. The present scalar boundary likewise does not settle what a stronger spatial current or disagreement-domain estimate can achieve.

## 6. Review, formation and publication boundary

The complete [SL review](../msg/batch23-review-susceptibility-amplitude.md) and [HS review](../msg/batch23-review-fixed-hierarchy.md) separately bind the exact frozen mathematical texts. Their precise independent verdicts, author acceptances, source reading scopes and hashes are recorded in the [intake](../input/batch23-intake.md) and [source manifest](../input/batch23-source-manifest.json). Formation labels inside unchanged proof files describe their pre-review stage; the intake and reviews determine adoption.

The coordinator read both manuscripts completely, recomputed their displayed estimates and read both final reviews completely before adoption. Coordinator development and integration are not counted as independent review. No mathematical program, simulation, exact finite enumeration or numerical fit entered either proof or review. Byte identity and publication checks are document verification only.

Only this unit's selected paths are to be committed against a freshly checked actual remote parent. B22's verified commit and Forum receipt are retained in this batch. The present batch's own publication receipt is produced only after actual full-file and tree readback and retained in the next natural batch. No unperformed publication or verification is certified by this report.
