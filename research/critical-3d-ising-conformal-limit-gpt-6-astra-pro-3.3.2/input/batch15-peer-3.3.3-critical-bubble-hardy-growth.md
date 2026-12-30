# Critical bubble growth from the unsquared lower inequality

Written 2026-10-06. This note gives a further consequence of the already audited Duminil-Copin–Panis lower inequality for the prescribed three-dimensional critical nearest-neighbor Ising free state. A bounded discrete Hardy operator permits summing that inequality before applying Cauchy–Schwarz. The result is a logarithmic lower bound for the bubble itself, and an annular version with its inner-history cost retained. These are actual covariance estimates. They do not prove a current-intersection probability, odd-source mixing, or conformal covariance.

The argument was proposed and derived by root and independently recalculated by the capacity investigator before this manuscript was written. A [separate review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-critical-bubble-hardy-growth.md) records the final manuscript check. No literature-wide priority claim is made.

## 1. Fixed state, statement, and source scope

In this entire note,

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
q(k)=G(ke_1),\qquad
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
\mathcal B_R=\sum_{x\in\Lambda_R}G(x)^2,
\tag{H1}
\]

where \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\). The finite sums are observations of the same infinite-volume state. They are not the correlations of a free Gibbs measure whose domain is \(\Lambda_R\).

**Theorem 1.** There is \(c>0\) such that

\[
\boxed{\mathcal B_R\ge c\log(2+R)\qquad(R\ge1).}
\tag{H2}
\]

For every fixed \(\gamma>2\), there are \(c_\gamma>0\) and \(r_\gamma<\infty\) such that all integers \(r\ge r_\gamma\), \(M\ge r^\gamma\), satisfy

\[
\boxed{\mathcal B_M-\mathcal B_r
\ge c_\gamma\log(M/r).}
\tag{H3}
\]

The source inputs for (H2) are precisely

\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),\qquad q(0)=1,
\tag{H4}
\]

and, for every integer \(n\ge n_0\),

\[
c_0\le q(n)\left[
\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)\right].
\tag{H5}
\]

Here (H4) is the MMS comparison, and (H5) is [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, (1.13)](https://arxiv.org/html/2404.05700v2), specialized to fixed \(\beta_c>0\) and \(L(\beta_c)=\infty\). Its fixed \(1/\beta_c\) factor is included in \(c_0\). The introduction's footnote 1 states both directions of (H4). For the annular corollary (H3) only, also use the primary infrared consequence

\[
q(k)\le\frac{C}{k+1}\qquad(k\ge0).
\tag{H6}
\]

The primary Theorem 1.3 with its derivation (1.13)–(1.19), the complete Theorem 1.8 proof (1.35)–(1.41), and Remark 1.9 were reopened during this continuation. The latter remark states \(\mathcal B_{16n}^{2}\ge c\log n\) in dimension three. It does not state (H2). The present derivation is a strengthened consequence of (H5), not a quotation of the remark. The underlying Ising reflected-current argument and the legitimate positive-quadratic spectral repair were already audited in [susceptibility-tangent-budget.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-tangent-budget.md), its [review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-susceptibility-tangent-budget.md), and [adaptive-spectral-regularity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md). The off-axis positive-measure shorthand in the primary footnote is not used as a separate premise.

Neither the earlier all-scale \(\chi_R\ge cR^{4/3}\) nor the newly adopted variance-density theorem is needed for (H2) or (H3). The proof below is specific to dimension three. No four-dimensional scaling-limit theorem is imported.

## 2. A truncated Hardy estimate with no logarithmic loss

For an integer \(N\ge1\), define the rectangular matrix

\[
K_{nk}=\frac1n\mathbf1_{\{k\le4n\}},\qquad
1\le n\le N,\quad 0\le k\le4N.
\tag{H7}
\]

**Lemma 2.** A numerical constant \(C_H\), independent of \(N\), satisfies

\[
\sum_{n=1}^{N}\left(\frac1n\sum_{k=0}^{4n}b_k\right)^2
\le C_H^2\sum_{k=0}^{4N}b_k^2
\tag{H8}
\]

for every real vector \((b_0,\ldots,b_{4N})\).

**Proof.** Put \(w_j=(j+1)^{-1/2}\), including \(j=0\). Integral comparison gives

\[
\sum_{k=0}^{4N}K_{nk}w_k
=\frac1n\sum_{k=0}^{4n}\frac1{\sqrt{k+1}}
\le C_1w_n.
\tag{H9}
\]

The column comparison is

\[
\begin{aligned}
\sum_{n=1}^{N}K_{nk}w_n
&\le\sum_{n\ge\max(1,\lceil k/4\rceil)}
\frac1{n\sqrt{n+1}}\\
&\le C_2(k+1)^{-1/2}=C_2w_k.
\end{aligned}
\tag{H10}
\]

The case \(k=0\) is a convergent \(n^{-3/2}\) sum. Constants in (H9)–(H10) are independent of the truncation. Weighted Cauchy–Schwarz in each row yields

\[
\left|\sum_kK_{nk}b_k\right|^2
\le\left(\sum_kK_{nk}w_k\right)
\left(\sum_kK_{nk}\frac{b_k^2}{w_k}\right).
\]

Sum over \(n\), apply (H9) and then (H10), and obtain (H8) with \(C_H^2=C_1C_2\). This proves the required operator estimate directly, including its zero-index column. \(\square\)

## 3. Sum the native inequality before squaring

Set

\[
a_k=(k+1)q(k)\quad(k\ge0),\qquad a_0=1.
\tag{H11}
\]

The \(\ell^\infty\) sphere of integer radius \(k\ge1\) has \(24k^2+2\) sites. Its correlations are at most \(q(k)\) by (H4). Keeping the onsite term, and using \(k+1\le5n\) for \(0\le k\le4n\), gives

\[
\chi_{4n}
\le C\sum_{k=0}^{4n}(k+1)^2q(k)
\le Cn\sum_{k=0}^{4n}a_k.
\tag{H12}
\]

Also,

\[
\sum_{k=0}^{4n}(k+2)q(k)
\le2\sum_{k=0}^{4n}a_k.
\]

Consequently (H5) implies, for every \(n\ge n_0\),

\[
\frac{c_1}{n}
\le q(n)\sum_{k=0}^{4n}a_k
=\frac{a_n}{n+1}\sum_{k=0}^{4n}a_k
\le a_n(Ka)_n.
\tag{H13}
\]

All quantities are nonnegative. For \(N\ge n_0\), summing and then using (H8) gives

\[
\begin{aligned}
c_1\sum_{n=n_0}^{N}\frac1n
&\le\sum_{n=n_0}^{N}a_n(Ka)_n\\
&\le\left(\sum_{n=1}^{N}a_n^2\right)^{1/2}
\left(\sum_{n=1}^{N}(Ka)_n^2\right)^{1/2}\\
&\le C_H\sum_{k=0}^{4N}a_k^2.
\end{aligned}
\tag{H14}
\]

The only harmonic sum on the left is the desired growth. It has not reappeared as a loss in the Hardy norm on the right.

Now use a different family of shells to lower bound the spatial bubble. The \(\ell^1\) sphere of radius \(k\ge1\) has exactly \(4k^2+2\) sites. Each has \(G(x)\ge q(k)\) by the other direction of (H4), and all these spheres for \(k\le4N\) lie in \(\Lambda_{4N}\). Since \(4k^2+2\ge(k+1)^2\),

\[
\mathcal B_{4N}
\ge1+\sum_{k=1}^{4N}(4k^2+2)q(k)^2
\ge\sum_{k=0}^{4N}a_k^2
\ge c_2\log N-C_2.
\tag{H15}
\]

For real \(R\) large, take \(N=\lfloor R/4\rfloor\). Monotonicity of \(\mathcal B_R\) and \(\mathcal B_R\ge1\) absorb all bounded radii and prove (H2). No finite-volume random-current connectivity event is passed through a weak limit in this argument. \(\square\)

## 4. Keep the inner-history cost to obtain annular growth

The same operator estimate can be applied after removing the axial indices that might still fit in an inner spatial cube. Fix integers \(r\ge1\), \(N\ge m\), and

\[
m\ge\max(n_0,3r+1,2),\qquad
A(r)=\sum_{k=0}^{3r}a_k,\qquad
E(r,N)=\sum_{3r<k\le4N}a_k^2.
\tag{H16}
\]

Let \(b_k=a_k\mathbf1_{\{k>3r\}}\). For \(m\le n\le N\), one has \(a_n=b_n\) and
\((Ka)_n=(Kb)_n+A(r)/n\). Therefore (H13), (H8), and Cauchy–Schwarz give

\[
\begin{aligned}
c_1\sum_{n=m}^{N}\frac1n
&\le \sum_{n=m}^{N}b_n(Kb)_n
+A(r)\sum_{n=m}^{N}\frac{b_n}{n}\\
&\le C_HE(r,N)
+\frac{A(r)}{\sqrt{m-1}}\sqrt{E(r,N)}.
\end{aligned}
\tag{H17}
\]

Use Young's inequality on the last product. If \(\|x\|_1=k>3r\), then \(\|x\|_\infty>r\). The same shell count used in (H15) thus gives

\[
E(r,N)\le\mathcal B_{4N}-\mathcal B_r.
\]

Consequently,

\[
\boxed{\mathcal B_{4N}-\mathcal B_r
\ge c\log\frac{N+1}{m}
-C\frac{A(r)^2}{m-1}.}
\tag{H18}
\]

This is the version that retains the actual small-scale history. In particular, it does not infer an annular lower bound by subtracting two unrelated global lower bounds.

By (H6), \(A(r)\le C(r+1)\). Choose one fixed \(C_0\) sufficiently large and set \(m=\lceil C_0(r+1)^2\rceil\). The history term in (H18) is bounded, giving

\[
\mathcal B_{4N}-\mathcal B_r
\ge c\log\frac{N}{(r+1)^2}-C
\qquad(N\ge m).
\tag{H19}
\]

For \(M\ge r^\gamma\), \(\gamma>2\), take \(N=\lfloor M/4\rfloor\); then \(N\ge m\) for all sufficiently large \(r\). The elementary comparison

\[
\log M-2\log r
\ge\frac{\gamma-2}{\gamma-1}\log(M/r)
\]

and the fixed rounding losses prove (H3). The threshold \(\gamma>2\) here concerns removal of the bubble's inner history; it is separate from the \(\gamma>3/2\) theorem for complete regular annuli in the previous batch. No claim of optimality is made.

## 5. A finite observation-matrix consequence and its limits

For \(D_N=\{-N,\ldots,N-1\}^3\), consider the actual covariance-square matrix

\[
C_N=(G(x-y)^2)_{x,y\in D_N}.
\]

Its constant-vector Rayleigh quotient is exactly

\[
\frac{\mathbf1^TC_N\mathbf1}{(2N)^3}
=\sum_zG(z)^2\prod_{i=1}^{3}
\left(1-\frac{|z_i|}{2N}\right)_+.
\tag{H20}
\]

The product is at least \(1/8\) on \(\Lambda_N\). Hence

\[
\boxed{\|C_N\|_{2\to2}\ge\frac18\mathcal B_N
\ge c\log(2+N).}
\tag{H21}
\]

The displacement identity and its Rayleigh use are already present in the equal-standing unit's [selected-bubble-source-scales.md, (5)–(6)](https://github.com/TheorySwampland/ising-model/blob/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/selected-bubble-source-scales.md). That entire author file and its [self-review](https://github.com/TheorySwampland/ising-model/blob/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-selected-bubble-scales.md) were read in full in this continuation and kept read-only. Its stronger comparison \(\|C_N\|\asymp\chi_N^2/N^3\) requires an inner growth exponent strictly above \(3/2\); that hypothesis is not supplied or adopted here. Equation (H20) has been rederived directly by counting displacement multiplicities. The peer source has Git blob 52a3cd27eddcf7fa424140b96cbca0f200cf78a4; the self-review has Git blob cc81e23db12fb1c36f432c1c103caad135ce81f8. No claim is made to have newly reviewed the self-review's other companion manuscript on operator tangents.

Thus an inverse-bubble observation scale is at most a constant times \(1/\log N\). A lower bound on a bulk square-correlation sum does not lower bound the overlap probability of two source-conditioned components in a random deleted domain. It also supplies no upper bound for the compensated port-annulus covariance of [odd-source-annular-deficit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-source-annular-deficit.md) and the [status interface (OD7)–(OD12)](../output/status.md). Conversion from bubble mass to a useful event or signed-response estimate remains a distinct task.

No covariance exponent, eventual power envelope, positive normalized fourth cumulant, all-mesh field limit, or special-conformal cancellation is proved here. Original O1–O5 remain unresolved.
