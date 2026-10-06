# Independent review: strict weighted radial moment growth

Date: 2026-10-06. Reviewer: source_audit.
Reviewed complete draft: weighted-radial-moment-growth.md, including the subsequent Schwartz-source clarification.
Reviewed SHA256: **ef2528c6064d131c5ff2ad042df9f87672e953335beac4748f9433f908a20636**.
No changes were made to the author's draft.

## Verdict and scope

The complete proof of
\[
A_r(N)/N^{r^2/(r+1)}\longrightarrow\infty,
\qquad
A_r(N)=\sum_{k\le\lfloor N\rfloor}(k+1)^rG(ke_1),
\quad r\ge2,
\]
passes independent review for the specified critical free nearest-neighbor Ising state in dimension three. The parameter r is a fixed real number; constants may depend on r.

The subsequent deduction from the stated path bound (16) to the Binder lower bound (18) and first-zero escape bound (19) also passes. Equation (16) is a separate current theorem, whose proof is not contained in this draft. This review checks the weighted result and that conditional composition; the native-capacity proof receives its own independent review.

The proof reuses the original unit's strict susceptibility mechanism. Its r=2 conclusion is existing peer work, which has a separate complete adoption audit. The present draft makes this provenance clear.

## 1. Exact-model premises

The source covariance is fixed throughout:
\(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\).
All radial sums are sums of that infinite-state covariance. No finite-box susceptibility is substituted.

The primary denominator is [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, equation (1.13)](https://arxiv.org/html/2404.05700v2):
\[
1\le Cq(n)\big(\chi_{4n}+nJ_{4n}\big),
\quad J_N=\sum_{k\le N}(k+2)q(k).
\]
The theorem applies at every sufficiently large n at criticality, since its sharp length is infinite there. I reopened the theorem and its proof through (1.19) during the accompanying susceptibility audit.

The all-ratio infrared comparison is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6). Its scope and normalization are already independently reviewed in this unit. It supplies one uniform comparison constant for every pair of scales. The proof does not iterate a potentially growing product of constants.

MMS gives the needed shell comparison \(\chi_N\le CA_2(N)\), the decreasing axial sequence, and \(q(k)\le C\chi_k/(k+1)^3\). The infrared upper bound \(q(k)\le C/(k+1)\) holds in the same state. No assumed power law, covariance tangent, radiality of a limiting field, or IIC theorem is used.

## 2. One-scale interpolation

For r>2, split at R≥1. The head of A₂ is at most \(CR^2\); on the tail,
\[
(k+1)^2\le C_rR^{2-r}(k+1)^r.
\]
For J, the head is at most CR and the tail satisfies
\[
(k+2)\le C_rR^{1-r}(k+1)^r.
\]
Thus
\[
A_2\le C_r(R^2+R^{2-r}A_r),\qquad
J\le C_r(R+R^{1-r}A_r).
\]
The same displays remain valid when R exceeds N because the tail is empty. At r=2, \(A_2=A_r\) is used directly. Choosing \(R=A_r^{1/r}\), which is at least one, proves
\[
\chi_N\le C_rA_r^{2/r},\qquad J_N\le C_rA_r^{1/r}.
\]
The direct infrared sum gives \(A_r\le C_r(N+1)^r\).

The restriction r≥2 is correctly stated. The first interpolation is not obtained with the required direction for general 1<r<2.

## 3. Initial lower bound and scale rounding

Take N=4n. On \(n/2\le k\le n\), monotonicity gives \(q(k)\ge q(n)\), and the weighted sum is of order \(n^{r+1}\). Hence
\[
q(n)\le C_r A_r(N)/N^{r+1}.
\]
Combining this upper bound with the positive lower denominator inequality is legitimate and yields
\[
1\le C_r\left[
A_r^{1+2/r}/N^{r+1}+A_r^{1+1/r}/N^r
\right].
\]
The first summand is at most a fixed multiple of the second because
\(A_r^{1/r}/N\le C_r\). Thus
\[
A_r(N)\ge c_rN^{r^2/(r+1)}.
\]
Passing from a real N to the largest multiple of four below N uses only monotonicity; the ratio of the two scales tends to one. There is no hidden regular-variation assumption.

## 4. Strictness

Assume a bounded subsequence of the target ratio. It may be reduced to multiples of four with a bounded change in its upper constant. By the interpolation,
\[
\chi_{N_j}/N_j^2
 \le C_rM^{2/r}N_j^{-2/(r+1)}\to0.
\]
The all-ratio infrared comparison promotes this to
\(\chi_K/K^2\to0\) along every integer K: for any error choose one sufficiently small earlier ratio and apply the same comparison to all subsequent scales.

Fix K and write \(a_K=\chi_K/K^2\). For k≥K,
\(q(k)\le Ca_K/k\). The next split yields
\[
J_N\le J_K+C_ra_KR+C_rR^{1-r}A_r(N),\qquad R\ge K.
\]
Taking \(R=(A_r/a_K)^{1/r}\) is admissible for all sufficiently large N with K fixed, since the already proved lower bound makes \(A_r(N)\to\infty\). The cutoff need not be at most N. Therefore
\[
\limsup_{j\to\infty}J_{N_j}/A_r(N_j)^{1/r}
 \le C_ra_K^{1-1/r}.
\]
Let K tend to infinity only after taking this upper limit. This proves the required little-o, with no convergence rate asserted.

In the final denominator inequality, the first term under the hypothesized bound is
\[
O\!\left(N_j^{\,r(r+2)/(r+1)-(r+1)}\right)
 =O(N_j^{-1/(r+1)}).
\]
The second is a bounded prefactor times \(J_{N_j}/A_r(N_j)^{1/r}\), hence tends to zero. This contradicts the fixed positive left side. The proof consequently establishes divergence of the ratio, not merely its unboundedness.

Monotone bracketing then establishes the stated all-real sequence. Constants in the earlier fixed-K comparison are independent of N and K except for the explicit \(a_K,J_K\); this is exactly what the argument needs.

## 5. Composition with the stated native-path estimate

Assume the separately stated path bound:
\[
\delta_{f,N}\ge \frac{c_f}{N^3}
\sum_{\|z\|_\infty\le\rho_fN}
G(z)\frac{1+\|z\|_\infty}{\mathcal R(\|z\|_\infty)}.
\]
The infrared bound gives
\(\mathcal R(d)\le C\log(2+d)\). The shell at \(\ell^\infty\) radius j has order \((j+1)^2\) points, and MMS bounds every covariance there from below by q(3j). Its contribution is thus at least a constant times
\((j+1)^3q(3j)/\log(2+N)\).

The comparison with A₃ is correctly oriented. Partition its index k into blocks beginning at 3j. In that block,
\(q(k)\le q(3j)\) and \((k+1)^3\le C(j+1)^3\). Therefore each block is dominated by a constant times the corresponding shell lower bound, before the common logarithmic factor. Choosing a smaller fixed positive \(\rho'_f\) keeps the last block within the available shells. The head k=0,1,2 is controlled by the positive origin contribution. No ratio \(q(3j)/q(j)\) is assumed bounded below.

It follows that
\[
\mathcal B_{f,N}
 \ge \frac{c_f A_3(\rho'_fN)}{N^3\log(2+N)}.
\]
Since \(A_3(M)/M^{9/4}\to\infty\) along all real M, the claimed
\[
N^{3/4}\log(2+N)\,\mathcal B_{f,N}\to\infty
\]
is correct. This statement remains compatible with \(\mathcal B_{f,N}\to0\).

## 6. Lee–Yang consequence and limit of the conclusion

For each prelimit nonnegative Schwartz probe, fix N before taking any limit. Its lattice coefficients are absolutely summable, so the spin sum is a bounded random variable even though the set of nonzero coefficients can be infinite. Its MGF has a real exponential bound \(M(t)\le e^{C_N|t|}\). In the already reviewed Lee–Yang canonical product, every real quadratic factor is at least one. A positive Gaussian coefficient would therefore force \(\log M(t)\ge c t^2\), contrary to the bound for large real t. Thus the Gaussian coefficient is zero at fixed N, and the variance-normalized masses satisfy \(\sum_jp_{j,N}=1\). This fixed-scale argument does not assert that the Gaussian coefficient remains zero after sending N to infinity. The fourth deficit is
\(\mathcal B_{f,N}=3\sum_jp_{j,N}^2\).

Since \(p_{1,N}\) is the largest mass,
\[
\sum_jp_{j,N}^2\le p_{1,N}\sum_jp_{j,N}=p_{1,N}.
\]
Thus
\[
r_{1,N}=\sqrt{2/p_{1,N}}\le\sqrt{6/\mathcal B_{f,N}}
 =o\!\left(N^{3/8}\sqrt{\log(2+N)}\right).
\]
The constants, direction, and little-o are correct.

This bounds the permitted escape rate of the first normalized zero. It does not bound that zero uniformly, rule out a Gaussian subsequential limit, prove convergence of ordered roots, or remove a slowly varying variance normalization. The final limitations in the draft accurately preserve those distinctions.

No new regression test was needed for this deterministic interpolation proof. The review is an analytic check, separate from the finite-graph checks and the separate native-capacity proof.
