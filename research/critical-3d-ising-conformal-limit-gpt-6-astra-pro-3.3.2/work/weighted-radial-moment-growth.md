# Strict growth of weighted radial moments

Date: 2026-10-06. Model: the prescribed infinite-volume free, zero-field nearest-neighbor Ising state on Z³ at βc. This note extends an already proved susceptibility argument to higher radial moments and combines its r=3 case with the separate native-path capacity theorem. It does not assert a new susceptibility theorem, an exponent, or a nonzero limiting Binder deficit.

## Statement and provenance

Write q(k)=G(ke₁), q(0)=1, χ_N=Σ_{|x|∞≤N}G(x), and, for each fixed real r≥2, define

\[
A_r(N)=\sum_{k=0}^{\lfloor N\rfloor}(k+1)^r q(k).
\]

Then, along all real N→∞,

\[
\boxed{\frac{A_r(N)}{N^{r^2/(r+1)}}\longrightarrow\infty.}
\tag{1}
\]

The prior first unit already proves χ_N≥cN^(4/3), and then χ_N/N^(4/3)→∞, in its [susceptibility bound](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) and [growth refinement](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md). The second proof's use of a fixed earlier scale to improve the infrared coefficient is the mechanism reused below. Those two statements are credited to that unit; the extension to r≥2 and its use at r=3 are written out independently here. The pinned source review records the complete rereading and Git blob hashes.

The important case for the new collision estimate is

\[
\frac{A_3(N)}{N^{9/4}}\longrightarrow\infty.
\tag{2}
\]

This is a statement about an integrated radial moment. It does not imply a pointwise bound q(N)≫N^(−7/4), because substantial radial mass can occur at smaller radii.

## Exact inputs

All constants below are finite and independent of N; they may depend on r and the fixed model. We use the following already audited inputs.

* Positivity and MMS: q is nonincreasing, G(x)≤q(|x|∞), q(k)≤Cχ_k/(k+1)³, and G(x)≥q(|x|₁). In particular χ_N≤CA₂(N).
* Native infrared bound: q(k)≤C/(k+1) and χ_N≤C(N+1)².
* The all-ratio sliding infrared comparison, with one constant rather than a factor incurred at each scale: χ_L/L²≤Cχ_K/K² for all integers L≥K≥1. This is the d=3 specialization of Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, equation (5.24), in the present fixed Ising model.
* Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, equation (1.13): for all sufficiently large integers n at βc,

\[
1\le Cq(n)\left(\chi_{4n}+nJ_{4n}\right),
\qquad
J_N=\sum_{k=0}^{\lfloor N\rfloor}(k+2)q(k).
\tag{3}
\]

The factor βc is absorbed in the fixed constant. At criticality the theorem's sharp length is infinite, so there is no additional upper bound on n. Equation (3) is an inequality; the proof never replaces it by an asymptotic equality. No IIC rate, power envelope, Gaussian tangent, or rotational invariance theorem enters.

Primary locations: [Duminil-Copin–Panis v2, Theorem 1.3 and its proof](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3); [Aizenman–Duminil-Copin v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6). The constants and state are those of these fixed hypotheses.

## Infrared interpolation at one observation scale

Let A=A_r(N)≥1. Splitting the radial sums at any real R≥1 gives

\[
A_2(N)\le C_rR^2+C_rR^{2-r}A,
\qquad
J_N\le C_rR+C_rR^{1-r}A.
\tag{4}
\]

For r=2 the first bound can simply be replaced by A₂=A. For r>2, the first head uses (k+1)²q(k)≤C(k+1), and its tail uses (k+1)²≤C_rR^(2−r)(k+1)^r. The second head uses (k+2)q(k)≤C, and its tail uses (k+2)≤C_rR^(1−r)(k+1)^r. The same inequalities remain valid when R>N: the tail is then empty. Thus taking R=A^(1/r) proves

\[
\chi_N\le C_rA^{2/r},\qquad
J_N\le C_rA^{1/r},\qquad
A\le C_r(N+1)^r.
\tag{5}
\]

The last bound follows by summing the infrared estimate. The restriction r≥2 is essential for the first interpolation. This note makes no assertion of that bound for 1<r<2.

For clarity, first put N=4n. Monotonicity of q yields

\[
A_r(N)\ge
q(n)\sum_{\lceil n/2\rceil\le k\le n}(k+1)^r
\ge c_rN^{r+1}q(n).
\tag{6}
\]

Inserting (5) and (6) into (3) gives

\[
1\le C_r\left[
\frac{A^{1+2/r}}{N^{r+1}}
+\frac{A^{1+1/r}}{N^r}
\right]
\le C'_r\frac{A^{1+1/r}}{N^r},
\tag{7}
\]

where the last inequality uses A^(1/r)≤C_rN. Consequently

\[
A_r(N)\ge c_rN^{r^2/(r+1)}.
\tag{8}
\]

Monotonicity of A_r and comparison with the largest multiple of four below N extend (8) to every sufficiently large real N.

## The coefficient improves along any putative extremal subsequence

Suppose (1) fails. After taking a subsequence of multiples of four, there are M<∞ and N_j→∞ with

\[
A_r(N_j)\le M N_j^{r^2/(r+1)}.
\tag{9}
\]

The reduction to multiples of four loses at most a fixed factor, since A_r is nondecreasing and the scale ratios tend to one. From (5),

\[
a_{N_j}:=\frac{\chi_{N_j}}{N_j^2}
\le C_rM^{2/r}N_j^{-2/(r+1)}\longrightarrow0.
\tag{10}
\]

The all-ratio sliding estimate now forces a_K→0 on the entire integer sequence: given ε>0, choose one j with Ca_(N_j)<ε and apply the same constant to every K≥N_j. No repeated multiplication of constants occurs.

Fix an earlier integer K. MMS and the sliding estimate give, for every integer k≥K,

\[
q(k)\le C\frac{\chi_k}{k^3}
\le C\frac{a_K}{k}.
\tag{11}
\]

A second radial split, retaining the fixed head J_K exactly, yields for R≥K,

\[
J_N\le J_K+C_ra_KR+C_rR^{1-r}A_r(N).
\tag{12}
\]

Take R=(A_r(N)/a_K)^(1/r). Since a_K>0 and (8) holds, this choice is at least K for every sufficiently large N, with K fixed. It is harmless if R>N. Therefore

\[
\frac{J_N}{A_r(N)^{1/r}}
\le\frac{J_K}{A_r(N)^{1/r}}
+C_ra_K^{1-1/r}.
\tag{13}
\]

First let N=N_j→∞, using (8) to remove the fixed numerator. Then let K→∞. Equation (10) and the all-ratio consequence imply

\[
J_{N_j}=o\left(A_r(N_j)^{1/r}\right).
\tag{14}
\]

This order of limits is the strict-growth mechanism. It supplies no prescribed rate for the little-o term.

## Contradiction and the full real sequence

Use (3), (5), and (6) once more, but now retain (14):

\[
1\le C_r\left[
\frac{A_r(N_j)^{1+2/r}}{N_j^{r+1}}
+
\frac{A_r(N_j)^{1+1/r}}{N_j^r}
\frac{J_{N_j}}{A_r(N_j)^{1/r}}
\right].
\tag{15}
\]

Under (9), the first term is O(N_j^(−1/(r+1))), and the prefactor of the final ratio is bounded by M^(1+1/r). Both terms tend to zero, contradicting (15). Thus the ratio in (1) tends to infinity on multiples of four and hence, by the same monotone bracketing, on all positive real scales.

## Consequence for the native-path collision estimate

The separate [native-capacity proof](native-path-capacity-anchor.md) supplies, for each fixed nonzero nonnegative Schwartz probe f, constants c_f,ρ_f>0 such that

\[
\delta_{f,N}\ge
\frac{c_f}{N^3}
\sum_{|z|_\infty\le\rho_fN}
G(z)\frac{|z|_\infty+1}{\mathcal R(|z|_\infty)},
\qquad
\mathcal R(d)=1+2\sum_{j=1}^{d}\Gamma(j),
\quad \Gamma(j)=\sup_{|z|_\infty\ge j}G(z).
\tag{16}
\]

Here δ_(f,N)=B_(f,N)/2 and B_(f,N)=3−E(Y_(f,N)^4), where Y is the variance-one spin smear. Equation (16) uses the original native odd component and an independent full-domain sourced-plus-vacuum component. It does not replace the former by its augmentation.

The infrared estimate gives R(d)≤C log(2+d). On the shell |z|∞=k, MMS gives G(z)≥q(3k). Thus, for a fixed ρ′_f>0 chosen smaller than ρ_f,

\[
\sum_{|z|_\infty\le\rho_fN}
G(z)\frac{|z|_\infty+1}{\mathcal R(|z|_\infty)}
\ge\frac{c_f}{\log(2+N)}A_3(\rho'_fN).
\tag{17}
\]

To justify the radial comparison without a ratio assumption on q, group the k-indexed sum for A₃ into consecutive blocks of three. In each block beginning at 3j, q(k)≤q(3j), while (k+1)³≤C(j+1)³. Every such block is accounted for by the shell j, which has at least c(j+1)² vertices and an additional factor j+1. Finitely many head terms are absorbed by the positive z=0 contribution. The smaller fixed ρ′_f keeps the final block inside the available shells.

Combining (2), (16), and (17) proves

\[
\boxed{N^{3/4}\log(2+N)\,\mathcal B_{f,N}\longrightarrow\infty.}
\tag{18}
\]

The power of N and the logarithm are part of a lower bound on a quantity which may still tend to zero. Equation (18) is compatible with a Gaussian tangent and does not imply a positive infimum of B_(f,N).

The prelimit positive-source Lee–Yang representation has masses p_(j,N)≥0 with Σ_jp_(j,N)=1 and B_(f,N)=3Σ_jp_(j,N)². To retain the infinite Schwartz source correctly, fix N: its weights are absolutely summable, so |Y_(f,N)|≤||w_N||₁/sqrt(V_(f,N)). Its real MGF grows at most exponentially in |t|. A nonnegative Gaussian coefficient in the canonical product would instead give a positive quadratic contribution to log M(t), so that coefficient is zero at this fixed scale. The weaker inequality Σ_jp_(j,N)≤1 would already suffice for the following conclusion. Namely, p_(1,N)≥B_(f,N)/3. If r_(1,N)=sqrt(2/p_(1,N)) denotes the smallest positive imaginary MGF zero distance in variance-one units, (18) gives

\[
\boxed{r_{1,N}=o\left(N^{3/8}\sqrt{\log(2+N)}\right).}
\tag{19}
\]

It bounds how quickly the first normalized zero can escape. It does not make that zero bounded, identify a limit for any ordered root, or control the centered response needed for fixed pure-power amplitude.

## Remaining estimate

The path gives only a one-dimensional set with controlled G-energy. A scale-independent non-Gaussian anchor would require substantially more capacity under the actual native law, or another lower bound with a positive limiting value. Neither the strict integrated moment estimate nor the first-zero escape bound supplies that missing random geometry. The fixed normalization and full-sequence field problem remain open.
