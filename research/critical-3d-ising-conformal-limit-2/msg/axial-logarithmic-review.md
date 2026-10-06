# Axial logarithmic growth review

Date: 2026-10-06. This is a complete fresh independent review of [logarithmic lower growth](axial-logarithmic-growth.md), equations (1)–(21), including its spectral-threshold corollary.

**Verdict: pass.** The proof establishes \(N^2q(N)/\log N\to\infty\) along all positive integer scales for the specified critical free nearest-neighbor Ising state in three dimensions. The uniform directional, annular, and cumulative spectral conclusions also follow. No power-law or scaling-limit assumption is used.

## Native input and quantifier

The MMS comparisons give the shell bounds in (5), with the original infinite-state covariance throughout. In particular, a cube of radius \(\lfloor N/3\rfloor\) supplies \(cN^3\) terms at least \(q(N)\), proving \(q(N)\le C\chi_N/N^3\). Conversely, counting cubic shells and using \(G(x)\le q(|x|_\infty)\) gives the required upper shell sum. At radius \(4N\), \((k+1)^2\le C N(k+2)\), hence \(\chi_{4N}\le C N H_{4N}\).

[Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2) gives its lower inequality for every \(N_1\le n\le L(\beta)\). The sharp-length definition explicitly states \(L(\beta_c)=\infty\). These statements were also read directly in the [archived primary source](../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/source/mainv3.tex). Therefore the dimension-three critical specialization in (6), and its consequence \(q(N)NH_{4N}\ge c_1\), hold at every sufficiently large integer \(N\). No regular-scale subsequence is involved.

[Aizenman–Duminil-Copin, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) explicitly covers \(d>2\), \(\beta\le\beta_c\), and every \(L\ge K\ge1\). Its fixed \(1/\beta_c\) factor can be absorbed into the constant in (10). Its proof also explains the passage to the critical point. Thus both primary inequalities apply to the same critical state and have the quantifiers used here.

The positive axial transfer representation is the inherited, previously reviewed input identified in [the axial spectral route](scale-conformal.md#spectral-threshold-equivalence). Its possible transfer eigenvalue-zero atom does not appear at positive separations. The pushforward measure \(\mu\) therefore has mass at most one, while \(q(0)=1\) is kept separately. The infrared upper bound removes any mass at \(s=0\). Monotonicity between integers gives \(Q(t)\le C/(1+t)\), and \(M(s)\le eQ(1/s)\le Cs\).

## Spectral kernel and endpoint

The exact formula (11) retains the entire zero-separation contribution as the constant two. For the positive-separation kernel, dropping the exponential gives \(S_N(s)\le C N^2\). Summing the geometric series and its derivative gives \(S_N(s)\le C s^{-2}\) for \(0<s\le1\). For \(s\ge1\), the same infinite sum is bounded by \(Ce^{-s}\le C's^{-2}\). This verifies (12) uniformly on the full positive half-line.

For \(\delta=L/N\), positivity gives

\[
 M(\delta)\le e^{N\delta}Q(N)=e^Lq(N).
\]

The split in (13) is therefore valid. Counting an atom at \(\delta\) in both upper bounds only enlarges their sum.

The layer-cake identity can be written without a Stieltjes boundary convention:

\[
 \int_{[\delta,\infty)}s^{-2}\,d\mu(s)
 =2\int_\delta^\infty r^{-3}\mu([\delta,r])\,dr
 \le2\int_\delta^\infty r^{-3}M(r)\,dr.
\]

Thus (14) handles endpoint atoms directly. If \(M(r)=o(r)\), splitting the last integral at a fixed sufficiently small \(s_0\) yields \(2\varepsilon/\delta+C_{s_0}\). Multiplication by \(\delta\), followed by the two limits, proves (15). Finiteness of \(\mu\) controls the remaining integral at infinity. No density of \(\mu\) is needed.

## Dichotomy and contradiction

The sliding comparison \(a_L\le C_{\rm IR}a_K\) implies the alternative (16): a subsequence tending to zero forces every sufficiently late value to be small. It does not require exact monotonicity or convergence in the positive-lower-limit branch.

In that latter branch, \(\chi_N\) lies between fixed positive multiples of \(N^2\). Choosing a fixed integer \(A\) large enough makes \(\chi_{AN}-\chi_N\ge c_A N^2\). Every term in this annulus is at most \(q(N)\), and there are \(O_A(N^3)\) terms, so \(q(N)\ge c'_A/N\). This proves the logarithmic conclusion in that branch.

In the zero branch, \(Nq(N)\le C a_N\to0\). Monotonicity extends this to \(tQ(t)\to0\), and consequently \(M(s)=o(s)\).

Failure of the claimed divergence supplies a bounded-ratio subsequence \(N^2q(N)\le K\log N\). With \(L=\frac12\log N\), the low-frequency term in (13) is at most \(CK\sqrt N\log N\). Its ratio to \(N/\log N\) is \(CK(\log N)^2/\sqrt N\to0\). The high-frequency term is \(o(N/\log N)\) by (15), and the constant two is negligible on the same scale. Therefore

\[
 H_{4N}=o(N/\log N),
 \qquad
 q(N)NH_{4N}
 \le\frac{K\log N}{N}\,o(N/\log N)
 =o(1).
\]

This contradicts the all-scale critical lower bound. Ruling out every bounded-ratio subsequence proves the full limit (1), not merely a positive logarithmic lower constant or a limsup statement.

## Direction and annulus

For \(R=|x|_\infty\), the comparison \(G(x)\ge q(3R)\) gives

\[
 \frac{R^2G(x)}{\log R}
 \ge
 \frac19\frac{(3R)^2q(3R)}{\log(3R)}
 \frac{\log(3R)}{\log R}.
\]

The right side tends to infinity independently of direction. Likewise the annulus between \(N\) and \(2N\) contains at least \(cN^3\) vertices, each with correlation at least \(q(6N)\). Equation (19) and the limit at \(6N\) prove the annular conclusion in (2). No fixed-factor susceptibility doubling is needed for either passage.

## Spectral threshold

For real \(t\to\infty\), \(Q(t)\ge q(\lceil t\rceil)\). The ratios between \(t\) and \(\lceil t\rceil\), and their logarithms, tend to one, proving (20).

The Laplace split in (21) follows from \(e^{-tr}\le e^{-ts/2}e^{-tr/2}\) for \(r>s\). Put \(\ell=\log(1/s)\) and \(t=4\ell/s\). Then

\[
 \frac{\ell Q(t)}{s^2}
 =
 \frac{t^2Q(t)}{\log t}\,
 \frac{\log t}{16\ell}
 \longrightarrow\infty,
\]

because \(\log t/\ell\to1\). On the other hand,

\[
 e^{-ts/2}Q(t/2)\le C s^3/\ell,
 \qquad
 \frac{\ell}{s^2}e^{-ts/2}Q(t/2)\le Cs\longrightarrow0.
\]

Subtracting this normalized negligible term proves the strict limit \(M(s)\log(1/s)/s^2\to\infty\), rather than only a fixed lower bound. The argument covers every sufficiently small real \(s>0\).

## Inherited result and scope

The inherited [annular growth refinement](../../critical-3d-ising-conformal-limit/work/annular-growth-refinement.md) was read in full. It proves \(N^2q(N)\to\infty\) and the stronger susceptibility-dependent statement \(N\sqrt{\chi_N}\,q(N)\to\infty\), but does not include this logarithmic pointwise improvement. The earlier [axial spectral route](scale-conformal.md) has the weaker cumulative lower envelope \(c s^2/\log^2(1/s)\). The new conclusions improve those recorded bounds; this comparison makes no literature-wide novelty claim.

The full proof passes with the stated critical-state scope, atom conventions, and all-scale quantifiers. Every candidate fixed power \(q(N)\sim A N^{-p}\) with \(p<2\), including \(p=3/2\), satisfies the new restriction. The proof establishes no asymptotic exponent, amplitude, field-law uniqueness, non-Gaussianity, or higher conformal covariance. No numerical computation is used as proof.
