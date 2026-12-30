# An unconditional bound on finite-scale susceptibility

Written 2026-09-29. This note derives a bound for the exact critical free state from the archived Duminil-Copin–Panis inequality. It makes no claim of novelty relative to the literature and does not assume a critical exponent or a scaling limit.

The subsequent [growth refinement](../../../../../../../../critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) strengthens the critical lower bound below to \(\chi_N/N^{4/3}\to\infty\) and \(b_a=o(a^{13/6})\). Its strict divergence is not asserted uniformly for the near-critical extension in this note. The [mass representation](../../../../../../../../critical-3d-ising-conformal-limit/work/radial-mass-representation.md) also gives asymptotic scale-ratio bounds with constant one, while the [contact criterion](../../../../../../../../critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md) identifies the additional strict doubling estimate needed to exclude all white-noise tangents.

## Statement

Let

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\quad
q(k)=G(ke_1),\quad
\chi_N=\sum_{|x|_\infty\leq N}G(x).
\]

There are model-dependent constants \(c,C>0\) such that, for every integer \(N\geq1\),

\[
cN^{4/3}\leq\chi_N\leq CN^2.
\tag{1}
\]

This is the susceptibility obtained by summing the infinite-volume two-point function over a box. It is not the susceptibility of a finite box Gibbs measure. The distinction avoids silently changing the boundary condition or the measure.

For the variance normalization in [the compactness route](../../../../../../../../critical-3d-ising-conformal-limit/work/compactness-route.md), with its fixed compact nonnegative test \(\psi\geq1\) on \([0,1]^3\), (1) implies

\[
c_\psi a^{-13/3}\leq
V_a=\mathbb E\left[\sum_x\sigma_x\psi(ax)\right]^2
\leq C_\psi a^{-5},
\qquad
c_\psi' a^{5/2}\leq b_a=V_a^{-1/2}\leq C_\psi' a^{13/6}
\tag{2}
\]

for sufficiently small \(a\). These are bounds across all small scales, not asymptotic equalities.

## Imported inequality

The input consists of nonnegative correlations, the MMS inequalities

\[
q(|x|_1)\leq G(x)\leq q(|x|_\infty),\qquad q(k+1)\leq q(k),
\]

the infrared bound \(q(k)\leq C/(k+1)\), and, for sufficiently large \(n\),

\[
q(n)\geq
\frac{c_0}{\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)}.
\tag{3}
\]

All hold for the specified model at criticality. Equation (3) is [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2); the MMS and infrared inputs are its footnote 1 and equation (1.6). See the archived TeX. The fixed factor \(\beta_c^{-1}\) is absorbed into \(c_0\).

## Radial sum comparison

Define

\[
F_N=\sum_{k=0}^N(k+1)^2q(k),\qquad
H_N=\sum_{k=0}^N(k+2)q(k).
\]

The number of sites with \(|x|_1=k\) is comparable to \((k+1)^2\), including \(k=0\), and this shell lies inside \(\Lambda_N\) when \(k\leq N\). The MMS lower inequality therefore gives \(\chi_N\geq cF_N\). Conversely, the \(\ell^\infty\) shell at radius \(k\) has \(O((k+1)^2)\) sites and the MMS upper inequality gives \(\chi_N\leq CF_N\). Thus

\[
cF_N\leq\chi_N\leq CF_N.
\tag{4}
\]

In particular the infrared bound gives \(\chi_N\leq CN^2\), and monotonicity gives \(N^3q(N)\leq CF_N\leq C'\chi_N\).

The same argument gives a fixed-scale doubling bound. For each fixed \(A\geq1\),

\[
F_{\lfloor AN\rfloor}
\leq F_N+q(N)\sum_{k=N+1}^{\lfloor AN\rfloor}(k+1)^2
\leq C_A F_N.
\]

Hence \(\chi_{\lfloor AN\rfloor}\leq C_A'\chi_N\). This uses monotonicity, not a regular-variation assumption.

## Interpolation bound

For an integer cutoff \(1\leq r\leq N\), split \(H_N\). The infrared bound controls its first part by \(Cr\). In the second part, \((k+2)\leq C(k+1)^2/r\), so

\[
H_N\leq C\left(r+\frac{\chi_N}{r}\right).
\]

Take \(r=\lceil\sqrt{\chi_N}\rceil\) if this is at most \(N\). If it exceeds \(N\), the direct bound \(H_N\leq C(N+1)\leq C'\sqrt{\chi_N}\) suffices, adjusting constants at small \(N\). Since \(\chi_N\geq G(0)=1\), in every case

\[
H_N\leq C\sqrt{\chi_N}.
\tag{5}
\]

## Proof of the lower bound

Set \(X=\chi_{4n}\). The comparison \(q(n)\leq CX/n^3\), (3), and (5) give

\[
c n^3\leq X^2+nX^{3/2}.
\]

The infrared upper bound \(X\leq Cn^2\) implies \(X^2\leq C'nX^{3/2}\). Consequently \(X\geq cn^{4/3}\). Taking \(n=\lfloor N/4\rfloor\), using monotonicity of \(\chi_N\), and adjusting the positive constant for finitely many small \(N\) proves (1).

## Near-critical extension

The same lower bound holds uniformly below criticality up to the sharp length. Let \(\beta\in[\beta_c/2,\beta_c)\), write \(\chi_n(\beta)=\sum_{x\in\Lambda_n}G_\beta(x)\), and let \(L(\beta)\) have the threshold-\(1/2\) definition in [Duminil-Copin–Panis, Definition 1.1](https://arxiv.org/html/2404.05700v2). MMS and the infrared bound have uniform constants in this parameter interval. For all sufficiently large \(n\leq L(\beta)\), the proof's equation (1.19), before reindexing its axial argument, gives

\[
c\leq Cq_\beta(\lfloor n/4\rfloor)
\left[\chi_n(\beta)+nH_n(\beta)\right].
\]

Put \(X=\chi_n(\beta)\). The same shell comparison gives \(q_\beta(\lfloor n/4\rfloor)\leq CX/n^3\), \(H_n(\beta)\leq C\sqrt X\), and \(X\leq Cn^2\). Thus \(n^3\leq C[X^2+nX^{3/2}]\leq C'nX^{3/2}\), proving

\[
cn^{4/3}\leq\chi_n(\beta)\leq Cn^2
\quad(1\leq n\leq L(\beta)),
\qquad
L(\beta)\leq C\chi(\beta)^{3/4}.
\]

The small scales are absorbed using \(\chi_n\geq1\); for the last inequality take \(n\) comparable to \(L(\beta)\). This is unconditional for the specified nearest-neighbor model. The [conditional boundary proof](../../../../../../../../critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md#sharp-length-from-local-susceptibility) improves the interpolation and length exponent when a stronger critical covariance power upper bound is assumed. It keeps that additional hypothesis explicit.

## Normalization consequence

For the spin sum over an integer cube of side \(N\), its variance is

\[
Q_N=\sum_{z\in\mathbb Z^3}G(z)
\prod_{i=1}^3(N-|z_i|)_+.
\]

Thus \(Q_N\leq N^3\chi_N\). Restricting to \(|z|_\infty\leq\lfloor N/2\rfloor\) gives \(Q_N\geq cN^3\chi_{\lfloor N/2\rfloor}\geq c'N^3\chi_N\), where the last step uses the just-proved doubling comparison. Positive coefficients and \(G\geq0\) compare the smooth-test variance \(V_a\) from below with a cube of side \(\lfloor1/a\rfloor\), and from above with a containing cube of side \(O(1/a)\), multiplied by \(\|\psi\|_\infty^2\). Hence

\[
V_a\asymp a^{-3}\chi_{\lfloor1/a\rfloor}.
\tag{6}
\]

The constants depend on the fixed test. Combining (6) with (1) proves (2).

## Limitation and further consequence

The result does not give \(\chi_N\asymp N^{3/2}\), nor any sharp pointwise lower bound \(G(x)\geq c|x|^{-3/2}\). The upper exponent \(2\) in (1) is also not asserted to be sharp for this model.

Critical bubble divergence adds a separate statement about an unbounded sequence of scales:

\[
\limsup_{N\to\infty}\frac{\log\chi_N}{\log N}\geq\frac32.
\tag{7}
\]

Indeed, if this limsup were less than \(3/2\), then for some \(p<3/2\) and all large \(N\), \(\chi_N\leq N^p\). The comparison \(q(N)\leq C\chi_N/N^3\) and MMS would imply \(G(x)\leq C(1+|x|)^{p-3}\), whose square is summable in three dimensions, contradicting [Theorem 1.8 of the same source](https://arxiv.org/html/2404.05700v2). This argument proves a limsup restriction, not a lower bound at every scale with exponent \(3/2\).

Equations (1), (2), and (7) constrain normalization without assuming uniqueness. They do not select one exponent, remove slowly varying corrections, identify the limiting covariance, or prove any non-Gaussianity or continuum symmetry.

## Check on a proposed stronger inference

A comparison family shows why the scalar inputs above alone do not immediately give a uniform lower bound with exponent \(3/2\). For \(R\geq2\), define

\[
q_R(k)=\frac{e^{-k/R}+R^{-1}}{(1+R^{-1})(k+1)},\qquad k\geq0.
\]

These profiles are not asserted to be the critical Ising correlation. They obey \(q_R(0)=1\), monotonicity, and \(q_R(k)\leq(k+1)^{-1}\), with constants independent of \(R\). They are even completely monotone sequences: \((k+1)^{-1}=\int_0^1t^k\,dt\), and multiplication by \(e^{-k/R}\) rescales the positive measure's argument. A uniform classical lower bound also holds, \(q_R(k)\geq c(k+1)^{-2}\): split \(k\leq R\) and \(k\geq R\).

Define \(F_R,H_R\) from these profiles by the same sums as before. Truncated geometric sums give, uniformly in \(R\geq2\) and \(N\geq0\),

\[
\begin{aligned}
H_R(N)&\asymp\min(N+1,R)+(N+1)/R,\\
F_R(N)&\asymp\min((N+1)^2,R^2)+(N+1)^2/R.
\end{aligned}
\tag{8}
\]

For the first comparison use \(1\leq(k+2)/(k+1)\leq2\). For the second, \(\sum_{k\leq N}(k+1)e^{-k/R}\asymp\min((N+1)^2,R^2)\): below \(R\) the exponential is bounded below, and above \(R\) a lower bound follows by restriction to \(k\leq\lfloor R\rfloor\), while the full geometric derivative bounds the sum from above. The remaining polynomial sum is explicit.

For \(1\leq n\leq R\), \(q_R(n)\geq c/(n+1)\) and \(H_R(4n)\geq cn\). For \(n\geq R\), \(q_R(n)\geq c/[R(n+1)]\) and \(H_R(4n)\geq cR\). Thus in both regimes \(n q_R(n)H_R(4n)\geq c\), and consequently

\[
q_R(n)\geq\frac{c}{F_R(4n)+nH_R(4n)}
\]

with a constant independent of \(R\). Nevertheless, at \(N_R=\lfloor R^{3/2}\rfloor\),

\[
F_R(N_R)\asymp R^2\asymp N_R^{4/3},\qquad
\frac{F_R(N_R)}{N_R^{3/2}}\asymp R^{-1/4}\longrightarrow0.
\]

Therefore no uniform \(3/2\) bound for this family follows from the listed scalar inequalities with their uniform constants. This is not a counterexample to a model-dependent eventual bound for any one profile, to additional lattice identities, or to the research target. It identifies the limitation of this particular interpolation argument.

## Review

An independent agent checked the complete derivation, the free-state source applicability, the volume and shell comparisons, and the normalization consequence. The same agent supplied and checked the comparison family. No numerical experiment is used as proof.
