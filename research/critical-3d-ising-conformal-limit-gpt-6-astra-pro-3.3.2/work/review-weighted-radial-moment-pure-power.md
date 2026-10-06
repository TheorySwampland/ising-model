# Independent review of the strict weighted radial moment bound

Date: 2026-10-06. Reviewer: the pure-power research branch. Reviewed document: `/workspace/scratch/721cd34a7607/weighted-radial-moment-growth.md`, SHA256 `ef2528c6064d131c5ff2ad042df9f87672e953335beac4748f9433f908a20636`. No changes were made to its body. The complete deterministic proof and its composition with the separately stated native-capacity inequality pass this independent review.

## 1. State and source scope

All covariances in the proof belong to the prescribed infinite-volume free critical nearest-neighbor Ising state in dimension three. The parameter \(r\ge2\) is fixed and real; constants may depend on \(r\). The argument does not require existence of an anomalous exponent.

I reopened [Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3 and the proof through (1.19)](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3). At \(\beta_c\), the sharp length is infinite, and the theorem supplies precisely

\[
1\le Cq(n)\bigl(\chi_{4n}+nJ_{4n}\bigr),
\qquad J_N=\sum_{k\le N}(k+2)q(k),
\]

for all sufficiently large integers \(n\). The two positive denominator terms must both be retained at the initial substitution. The draft does so.

I also reopened [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6 and its proof](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6). The statement supplies one constant for all pairs \(L\ge K\ge1\) at the fixed critical point. Its intermediate Fourier normalization has the previously recorded prefactor correction; the final theorem used here has the stated direction. That direction makes smallness of \(\chi_N/N^2\) at selected earlier scales propagate to all later scales.

The MMS inputs also have the required direction: \(G(x)\le q(|x|_\infty)\) gives \(\chi_N\le CA_2(N)\); the lower comparison on a cube of radius \(k/3\) gives \(q(k)\le C\chi_k/(k+1)^3\). Neither comparison asserts a two-point asymptotic.

## 2. The interpolation and initial lower bound

Let \(A=A_r(N)\). The infrared head of \(A_2\), split at \(R\), is \(O(R^2)\), while its tail is at most \(C_rR^{2-r}A\). For \(J_N\), the corresponding bounds are \(O(R)\) and \(C_rR^{1-r}A\). Choosing \(R=A^{1/r}\) is valid since \(A\ge1\). If the cutoff exceeds \(N\), the tail is empty and both upper bounds remain true. At \(r=2\), using \(A_2=A\) directly avoids any endpoint ambiguity. Thus

\[
\chi_N\le C_rA^{2/r},\qquad J_N\le C_rA^{1/r},\qquad A\le C_r(N+1)^r.
\]

For \(N=4n\), decreasing \(q\) on \(n/2\le k\le n\) yields \(q(n)\le C_rA/N^{r+1}\). Substitution into the actual DCP inequality consequently gives

\[
1\le C_r\left(\frac{A^{1+2/r}}{N^{r+1}}+\frac{A^{1+1/r}}{N^r}\right).
\]

The first term is bounded by a fixed multiple of the second because \(A^{1/r}/N\le C_r\). This proves \(A_r(N)\ge c_rN^{r^2/(r+1)}\). Monotonicity then extends it from multiples of four to all large real scales. No comparison of \(q\) at proportional arguments is hidden in this step.

## 3. Why the lower bound is strict

Assume a bounded subsequence \(A_r(N_j)\le M N_j^{r^2/(r+1)}\). The preceding interpolation implies

\[
\frac{\chi_{N_j}}{N_j^2}\le C_rM^{2/r}N_j^{-2/(r+1)}\longrightarrow0.
\]

For each desired error, select one such earlier scale and apply the all-ratio infrared theorem to every later integer scale. This proves \(a_K:=\chi_K/K^2\to0\) on the whole integer sequence; no repeated product of comparison constants arises.

For a fixed integer \(K\), MMS and this same comparison give \(q(k)\le Ca_K/k\) for all \(k\ge K\). Retaining the finite head \(J_K\), splitting at \(R\ge K\), and choosing \(R=(A_r(N)/a_K)^{1/r}\) gives

\[
\frac{J_N}{A_r(N)^{1/r}}
\le\frac{J_K}{A_r(N)^{1/r}}+C_ra_K^{1-1/r}.
\]

Positivity of \(a_K\) makes the cutoff well-defined, and the initial lower bound makes it eventually at least \(K\). It need not be smaller than \(N\). First take \(N=N_j\to\infty\), then \(K\to\infty\). This establishes the required \(J_{N_j}=o(A_r(N_j)^{1/r})\) with the correct order of limits.

In the final DCP substitution, the susceptibility term has exponent

\[
\frac{r(r+2)}{r+1}-(r+1)=-\frac1{r+1},
\]

and therefore tends to zero under the supposed upper bound. The other term is a bounded prefactor times the displayed little-o. Their sum cannot remain at least one. This rules out every bounded subsequence of the normalized moment, so the conclusion is divergence to infinity, not merely an unbounded limsup. The real-scale conclusion follows by the same monotone bracketing.

## 4. The Binder and first-zero consequences

This review treats the native-capacity inequality numbered (16) in the reviewed note as the separately proved current input. It does not replace its native odd component by an augmented component. Given that exact input, its composition with the weighted moment theorem is valid.

The infrared estimate gives \(\mathcal R(d)\le C\log(2+d)\). A shell of maximum-norm radius \(j\ge1\) has \(24j^2+2\) sites, every covariance on it is at least \(q(3j)\), and its additional radial weight is \(j+1\). Partitioning \(A_3\)'s index into triples \(3j,3j+1,3j+2\) gives

\[
\sum_{k=3j}^{3j+2}(k+1)^3q(k)\le C(j+1)^3q(3j).
\]

This is the needed direction. The origin absorbs the finite head, and a smaller fixed cutoff handles the final block. Hence the separate current bound gives

\[
\mathcal B_{f,N}\ge\frac{c_fA_3(\rho'_fN)}{N^3\log(2+N)},
\qquad
N^{3/4}\log(2+N)\,\mathcal B_{f,N}\longrightarrow\infty.
\]

For each fixed prelimit \(N\), a Schwartz source is absolutely summable and its spin sum is bounded. In the already proved Lee--Yang representation, a positive Gaussian coefficient would force quadratic real-axis logarithmic growth, contradicting this bounded-variable exponential growth. Thus the draft's \(\sum_jp_{j,N}=1\) is justified at each fixed scale; this equality is not asserted to persist in a tangent's Gaussian coefficient. The elementary inequality \(\sum_jp_{j,N}^2\le p_{1,N}\sum_jp_{j,N}\) then gives

\[
r_{1,N}\le\sqrt{6/\mathcal B_{f,N}}
=o\!\left(N^{3/8}\sqrt{\log(2+N)}\right).
\]

The all-real-scale quantifiers and constants depending on the fixed nonzero positive Schwartz probe are preserved throughout.

## 5. Scope of the advance

The result is an actual integrated-moment constraint, with an actual restriction on how quickly the first normalized zero can escape. It does not imply \(q(N)\gg N^{-7/4}\), a positive limiting Binder deficit, boundedness of the first normalized zero, regular variation, or a constant variance amplitude. The reviewed draft explicitly retains these limitations. No further regression test is needed for the deterministic interpolation and order-of-limits arguments reviewed here.
