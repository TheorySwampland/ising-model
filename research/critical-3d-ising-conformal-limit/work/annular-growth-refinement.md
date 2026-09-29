# Strict pointwise and annular growth

Written 2026-09-29. For the specified critical free nearest-neighbor Ising state, the reflected inequality and sliding-scale infrared bound give a strict improvement of the classical pointwise lower bound:

\[
\boxed{|x|_\infty^2G(x)\longrightarrow\infty
\quad\text{uniformly as }|x|_\infty\to\infty.}
\tag{1}
\]

A stronger susceptibility-dependent version also holds. It does not supply a larger polynomial exponent or a positive lower bound on the relative susceptibility increase under doubling. The argument below isolates the smaller-scale weighted sum that remains in the attempted contact-exclusion proof. No claim of novelty relative to the literature is made.

## Input and statement

Put

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
q(n)=G(ne_1),\qquad
\chi_N=\sum_{|x|_\infty\leq N}G(x),\qquad
H_N=\sum_{k=0}^N(k+2)q(k).
\]

All sums use the infinite-volume critical covariance. The [susceptibility proof](susceptibility-bound.md) established MMS shell comparisons and fixed-factor doubling:

\[
\begin{gathered}
\chi_N\asymp\sum_{k=0}^N(k+1)^2q(k),\qquad
q(N)\leq C\chi_N/N^3,\qquad \chi_N\leq CN^2,\\
\chi_{\lfloor AN\rfloor}\leq C_A\chi_N\quad(A\geq1\text{ fixed}).
\end{gathered}
\tag{2}
\]

The primary reflected bound is [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2): for sufficiently large \(N\),

\[
q(N)\geq\frac{c}{\chi_{4N}+NH_{4N}}.
\tag{3}
\]

The additional input is [Aizenman–Duminil-Copin, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), in its dimension-three critical scope:

\[
a_L\leq C_{\mathrm{IR}}a_K\quad(L\geq K\geq1),
\qquad a_N:=\chi_N/N^2.
\tag{4}
\]

The [strict susceptibility refinement](susceptibility-growth-refinement.md#refined-interpolation) consequently gives

\[
H_N\leq H_K+C\sqrt{a_K\chi_N}\quad(1\leq K\leq N),
\qquad
a_N\to0\ \Longrightarrow\ H_N=o(\sqrt{\chi_N}).
\tag{5}
\]

Under these established exact-model inputs,

\[
\boxed{
N\sqrt{\chi_N}\,q(N)\longrightarrow\infty,
\qquad
\frac{(\chi_{2N}-\chi_N)\sqrt{\chi_N}}{N^2}
\longrightarrow\infty.
}
\tag{6}
\]

In particular, (1) holds and \((\chi_{2N}-\chi_N)/N\to\infty\). These statements concern all sufficiently large scales, with no claimed divergence rate.

## Infrared-amplitude dichotomy

Equation (4) implies exactly the following alternative:

\[
a_N\longrightarrow0,
\quad\text{or}\quad
\liminf_{N\to\infty}a_N>0.
\tag{7}
\]

Indeed, if the lower limit is zero, choose \(K\) with \(C_{\mathrm{IR}}a_K<\varepsilon\). The same bound then applies to every \(a_L\) with \(L\geq K\), proving convergence to zero. This argument does not claim that \(a_N\) converges in the second branch.

In the first branch, fixed-factor doubling and (5) give

\[
\frac{\chi_{4N}+NH_{4N}}{N\sqrt{\chi_N}}
\leq C\frac{\sqrt{\chi_N}}N
+C\frac{H_{4N}}{\sqrt{\chi_{4N}}}
\longrightarrow0.
\tag{8}
\]

The first limit uses \(a_N\to0\), and the second uses (5). Equation (3) therefore proves the first conclusion in (6).

In the second branch there are constants \(a_*,B>0\) such that \(a_*N^2\leq\chi_N\leq BN^2\) for all sufficiently large \(N\). Choose a fixed integer \(A\) with \(a_*A^2>2B\). Then

\[
(a_*A^2-B)N^2
\leq\chi_{AN}-\chi_N
\leq |\Lambda_{AN}|q(N)
\leq C A^3N^3q(N).
\tag{9}
\]

The middle inequality follows from the MMS upper bound \(G(x)\leq q(|x|_\infty)\) and monotonicity of \(q\). Thus \(q(N)\geq c_A/N\); together with \(\chi_N\geq a_*N^2\), this again proves \(N\sqrt{\chi_N}q(N)\to\infty\).

## Annulus and direction

Every point in \(\Lambda_{2N}\setminus\Lambda_N\) has \(|x|_1\leq6N\), so the MMS lower inequality gives

\[
\chi_{2N}-\chi_N\geq cN^3q(6N).
\tag{10}
\]

By fixed-factor doubling, \(\sqrt{\chi_N/\chi_{6N}}\) stays bounded below. Therefore

\[
\frac{(\chi_{2N}-\chi_N)\sqrt{\chi_N}}{N^2}
\geq c\sqrt{\frac{\chi_N}{\chi_{6N}}}
\bigl[6N\sqrt{\chi_{6N}}q(6N)\bigr]
\longrightarrow\infty.
\]

The harmless fixed factor six is absorbed into \(c\). This proves the second assertion in (6).

Since \(\sqrt{\chi_N}\leq CN\), the first assertion in (6) implies \(N^2q(N)\to\infty\). For \(R=|x|_\infty\), MMS gives \(G(x)\geq q(|x|_1)\geq q(3R)\), so

\[
R^2G(x)\geq\frac19(3R)^2q(3R)\longrightarrow\infty
\]

uniformly in the direction. Similarly, the upper bound on \(\chi_N\) turns the second assertion in (6) into \((\chi_{2N}-\chi_N)/N\to\infty\).

## A necessary white-noise boundary budget

Axial monotonicity also gives fixed-factor doubling for \(H_N\). Indeed,

\[
H_{\lfloor AN\rfloor}
\leq H_N+C_A N^2q(N)\leq C_A'H_N,
\]

because the last half of the sum in \(H_N\) is at least \(cN^2q(N)\). The shell comparison in (2) gives \(\chi_N\leq C(N+1)H_N\). Consequently (3) has the simpler consequence

\[
q(N)\geq\frac{c}{NH_N}.
\tag{11}
\]

Suppose a susceptibility-normalized sequence has pure-contact covariance,

\[
\nu_{N_j}:=\chi_{N_j}^{-1}\sum_xG(x)\delta_{x/N_j}
\longrightarrow\delta_0.
\tag{12}
\]

An annulus with \(N/6<|x|_\infty\leq N/3\) contains \(cN^3\) sites, each with \(|x|_1\leq N\) and hence \(G(x)\geq q(N)\). Its normalized mass tends to zero in (12). Thus

\[
\frac{N_j^3q(N_j)}{\chi_{N_j}}\longrightarrow0.
\]

Together with (11), this forces the more specific necessary condition

\[
\boxed{\frac{\chi_{N_j}H_{N_j}}{N_j^2}\longrightarrow\infty.}
\tag{13}
\]

The [contact criterion](contact-white-noise-criterion.md#necessary-plateau-behavior) already gives \(a_{N_j}\to0\) for any sequence with a positive contact coefficient. Equation (4) makes \(a_N\to0\) along the full sequence, so (5) applies globally. In the pure-contact case, write (13) as

\[
\left(\frac{\chi_{N_j}}{N_j^{4/3}}\right)^{3/2}
\frac{H_{N_j}}{\sqrt{\chi_{N_j}}}\longrightarrow\infty,
\qquad
\frac{H_{N_j}}{\sqrt{\chi_{N_j}}}\longrightarrow0.
\tag{14}
\]

Thus the susceptibility's growing factor must compensate for a vanishing interpolation factor. No contradiction follows: neither factor has a proved rate. The weighted mass defining \(H_N\) may remain at distances \(o(N)\), beyond the information supplied by convergence on fixed annuli.

## Why the finite-size criterion does not close the estimate

The primary sharp-length criterion uses

\[
\varphi_c(S)=\beta_c
\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
G_S^{\mathrm f}(0,x),
\]

where \(G_S^{\mathrm f}\) is the finite-domain covariance. At criticality \(\varphi_c(\Lambda_r)\geq1\); this is stated explicitly in [the criticality discussion preceding Duminil-Copin–Panis Theorem 1.3](https://arxiv.org/html/2404.05700v2). GKS comparison with the infinite-volume covariance gives only

\[
1\leq\varphi_c(\Lambda_r)
\leq6\beta_c(\chi_r-\chi_{r-1}).
\tag{15}
\]

Averaging over \(N<r\leq2N\) bounds the minimum flux by \(6\beta_c(\chi_{2N}-\chi_N)/N\). This upper-bound approach would require smallness relative to \(N\) to prove contraction. Pure-contact convergence instead supplies smallness relative to \(\chi_N\); (6) shows that the absolute annular mass divided by \(N\) actually diverges.

There is a separate shifted-source issue in Simon–Lieb iteration. Let \(A_N=\Lambda_{3N}\setminus\Lambda_N\), and let \(v\notin\Lambda_N\) be adjacent to \(\Lambda_N\). An outward translated orthant of a cube of radius \(N\), based at \(v\), lies inside \(A_N\). Reflection symmetry gives that orthant at least one eighth of the mass \(\chi_N\), including harmless repetitions on coordinate planes. Hence

\[
\sum_{z\in A_N}G(z-v)\geq\chi_N/8.
\tag{16}
\]

Along (12), the origin-centered sum over the same annulus is \(o(\chi_N)\). Replacing the continuation kernel rooted at the exit vertex by that origin-centered estimate is therefore invalid. A useful criticality argument would need new finite-domain or exit-kernel control.

## Scope and review

These are exact-model deductions, with no power-law, Gaussian-limit, or radiality assumption. They improve an absolute lower bound and the necessary conditions for white-noise tangents, but do not prove eventual uniform relative susceptibility growth, contact exclusion, regular variation, or convergence of the field laws. They make no uniform near-critical claim.

Independent agents checked the two infrared branches, uniform directional passage, stronger annular limit, and the finite-size and shifted-source obstruction before writing. A complete independent written review and the research lead passed these arguments, the direct weighted boundary-budget condition, every fixed-scale comparison, and the annular and orthant geometry.
