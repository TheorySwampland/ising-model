# Logarithmic lower growth of the critical two-point function

Date: 2026-10-06. Author: Lacia. For the specified critical free nearest-neighbor Ising state in three dimensions, this note improves the inherited strict pointwise lower bound by a logarithm. The proof combines the actual axial transfer spectrum, the critical reflected inequality, and the sliding infrared comparison. It assumes neither a power law nor a scaling limit. The full research target remains open.

## Statement

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
\qquad q(n)=G(ne_1),
\qquad \chi_N=\sum_{|x|_\infty\le N}G(x).
\]

Then, along all positive integers tending to infinity,

\[
\boxed{\frac{N^2q(N)}{\log N}\longrightarrow\infty.}
\tag{1}
\]

Consequently,

\[
\boxed{
\frac{|x|_\infty^2G(x)}{\log|x|_\infty}\longrightarrow\infty
\quad\text{uniformly as }|x|_\infty\to\infty,
\qquad
\frac{\chi_{2N}-\chi_N}{N\log N}\longrightarrow\infty.
}
\tag{2}
\]

For the actual axial transfer measure defined below, with cumulative mass \(M(s)=\mu([0,s])\), there is also the threshold consequence

\[
\boxed{\frac{M(s)\log(1/s)}{s^2}\longrightarrow\infty
\quad(s\downarrow0).}
\tag{3}
\]

Equation (1) strengthens \(N^2q(N)\to\infty\) from the inherited [annular growth refinement](../../critical-3d-ising-conformal-limit/work/annular-growth-refinement.md). Equation (3) improves the lower spectral envelope in [the axial spectral route](scale-conformal.md). Neither assertion gives regular variation or a limiting amplitude.

## Native input

The MMS inequalities and the infrared bound give

\[
q(|x|_1)\le G(x)\le q(|x|_\infty),\qquad
q(n+1)\le q(n),\qquad
q(n)\le\frac{C}{n+1},
\tag{4}
\]

\[
\chi_N\asymp\sum_{k=0}^N(k+1)^2q(k),\qquad
q(N)\le\frac{C\chi_N}{N^3},\qquad
\chi_N\le CN^2.
\tag{5}
\]

These are the original infinite-state correlations summed over a box, not correlations of a finite-box Gibbs measure.

Set

\[
H_r=\sum_{k=0}^{\lfloor r\rfloor}(k+2)q(k).
\]

[Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2) states the reflected pointwise lower bound for every \(N_1\le n\le L(\beta)\). Its sharp-length definition explicitly gives \(L(\beta_c)=\infty\). At \(\beta=\beta_c\) and \(d=3\), therefore,

\[
q(N)\,[\chi_{4N}+NH_{4N}]\ge c_0
\quad\text{for every sufficiently large integer }N.
\tag{6}
\]

The fixed factor \(\beta_c^{-1}\) is absorbed into \(c_0>0\). The statement and critical quantifier are preserved in the [archived primary source](../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/source/mainv3.tex). By the shell bound in (5), \(\chi_{4N}\le CNH_{4N}\), so

\[
\boxed{q(N)NH_{4N}\ge c_1>0}
\tag{7}
\]

at all those scales. No selection of regular scales is made.

Axial reflection positivity supplies a probability measure \(\rho\) on \([0,1]\) with \(q(n)=\int u^n\,d\rho(u)\). Push its restriction to \((0,1]\) forward by \(s=-\log u\). The resulting positive measure \(\mu\) has mass at most one and satisfies

\[
Q(t)=\int_{[0,\infty)}e^{-ts}\,d\mu(s),\qquad
Q(n)=q(n)\quad(n\ge1),\qquad
M(s)=\mu([0,s]).
\tag{8}
\]

A possible atom of \(\rho\) at zero is irrelevant for positive separations; \(q(0)=1\) will be retained separately. The infrared bound implies \(\mu(\{0\})=0\), \(Q(t)\le C/(1+t)\), and

\[
M(s)\le eQ(1/s)\le Cs.
\tag{9}
\]

The representation is the native transfer representation from [Aizenman–Duminil-Copin, Section 5](https://arxiv.org/html/1912.07973v4#S5), with the critical free-state passage already checked in [the axial spectral route](scale-conformal.md#spectral-threshold-equivalence). No density of \(\mu\) is assumed.

Finally, [Aizenman–Duminil-Copin, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) gives the critical sliding infrared comparison

\[
a_L\le C_{\mathrm{IR}}a_K
\quad(L\ge K\ge1),\qquad a_N=\frac{\chi_N}{N^2}.
\tag{10}
\]

Only this established comparison, not an exact monotonicity of \(a_N\), is used below.

## Spectral cutoff

For \(N\ge1\), Tonelli gives the exact formula

\[
H_{4N}=2+\int S_N(s)\,d\mu(s),\qquad
S_N(s)=\sum_{k=1}^{4N}(k+2)e^{-ks}.
\tag{11}
\]

The term two is precisely the \(k=0\) contribution. Uniformly for \(s>0\),

\[
0\le S_N(s)\le C\min\{N^2,s^{-2}\}.
\tag{12}
\]

The first bound follows by dropping the exponentials. For the second, sum the infinite geometric series and its derivative when \(s\le1\); when \(s\ge1\), that sum is at most \(Ce^{-s}\le Cs^{-2}\).

For any \(L>0\), put \(\delta=L/N\). Splitting the integral and using \(M(\delta)\le e^{N\delta}Q(N)\) yields

\[
H_{4N}\le
2+CN^2e^Lq(N)
+C\int_{[\delta,\infty)}s^{-2}\,d\mu(s).
\tag{13}
\]

Endpoint atoms cause no problem: using \(M(\delta)\) for the lower interval only enlarges the bound. By positive layer cake,

\[
\int_{[\delta,\infty)}s^{-2}\,d\mu(s)
\le2\int_\delta^\infty M(s)s^{-3}\,ds.
\tag{14}
\]

Thus (9) bounds the last term in (13) by \(CN/L\). The stricter fact needed for (1) is

\[
M(s)=o(s)
\quad\Longrightarrow\quad
\int_{[\delta,\infty)}s^{-2}\,d\mu(s)=o(\delta^{-1}).
\tag{15}
\]

Indeed, for every \(\varepsilon>0\), choose \(s_0>0\) such that \(M(s)\le\varepsilon s\) for \(s\le s_0\). Equation (14) is then bounded by \(2\varepsilon/\delta+C_{s_0}\), where the remaining integral is finite because \(\mu\) is finite. Multiply by \(\delta\), let \(\delta\downarrow0\), and then let \(\varepsilon\downarrow0\).

## Strict logarithmic growth

Equation (10) gives the dichotomy

\[
a_N\longrightarrow0
\quad\text{or}\quad
\liminf_{N\to\infty}a_N>0.
\tag{16}
\]

If the lower limit is zero, choosing one sufficiently large \(K\) in (10) bounds all later \(a_L\) by any prescribed positive number. This proves the first alternative.

In the second alternative, choose \(a_*,B>0\) such that \(a_*N^2\le\chi_N\le BN^2\) eventually. Choose a fixed integer \(A\) with \(a_*A^2>2B\). By (4),

\[
(a_*A^2-B)N^2
\le\chi_{AN}-\chi_N
\le C_A N^3q(N).
\]

Hence \(q(N)\ge c_A/N\), which immediately proves (1) in this alternative.

Suppose now that \(a_N\to0\). Equation (5) gives \(Nq(N)\to0\). Monotonicity extends this to \(tQ(t)\to0\) for real \(t\to\infty\), and (9) consequently gives \(M(s)=o(s)\).

If (1) failed, there would be a finite \(K\) and an unbounded sequence of integers \(N\) with

\[
N^2q(N)\le K\log N.
\tag{17}
\]

On that sequence take \(L=\tfrac12\log N\) in (13). Since \(\delta=(\log N)/(2N)\to0\), equations (13), (15), and (17) give

\[
\begin{aligned}
H_{4N}
&\le 2+CK\sqrt N\log N
+o\!\left(\frac{N}{\log N}\right)\\
&=o\!\left(\frac{N}{\log N}\right).
\end{aligned}
\tag{18}
\]

It follows that \(q(N)NH_{4N}=o(1)\), contradicting (7). No bounded-ratio subsequence (17) exists, proving the all-scale limit (1).

## Direction, annulus, and threshold

For \(R=|x|_\infty\), MMS gives \(G(x)\ge q(3R)\). Substituting (1) at \(3R\) proves the first assertion in (2), uniformly in the direction of \(x\).

Every point in \(\Lambda_{2N}\setminus\Lambda_N\) has \(\ell^1\)-distance at most \(6N\). There are at least \(cN^3\) such points, so

\[
\chi_{2N}-\chi_N\ge cN^3q(6N).
\tag{19}
\]

Equation (1) at \(6N\) now gives the second assertion in (2).

For (3), monotonicity first extends (1) to

\[
\frac{t^2Q(t)}{\log t}\longrightarrow\infty.
\tag{20}
\]

For any \(s,t>0\), splitting the Laplace transform at \(s\) gives

\[
Q(t)\le M(s)+e^{-ts/2}Q(t/2).
\tag{21}
\]

Take \(t=4\log(1/s)/s\). Then (20) implies

\[
\frac{Q(t)\log(1/s)}{s^2}\longrightarrow\infty,
\]

whereas the infrared upper bound gives

\[
e^{-ts/2}Q(t/2)
\le C\frac{s^3}{\log(1/s)}.
\]

Subtracting this negligible tail in (21) proves (3).

## Scope and review

The argument concerns the exact critical free state and every sufficiently large scale. It uses neither Gaussianity, regular variation, angular tangent radiality, nor a spectral density. The newly retained gain comes from combining a logarithmic spectral cutoff with the strict infrared-amplitude alternative.

The bound does not exclude the candidate endpoint \(q(N)\sim A N^{-3/2}\), which satisfies (1). More generally every fixed power \(N^{-p}\) with \(p<2\) satisfies this new restriction. No pure-power normalization, full-law uniqueness, non-Gaussianity, or special conformal covariance is established.

Two independent preliminary audits passed the scalar spectral calculation and the full critical contradiction, including the zero-transfer atom and the all-scale primary quantifiers. The [complete independent written review](axial-logarithmic-review.md) then passed every equation, the directional and annular passages, and the strict spectral-threshold consequence. The author also read the complete proof and review; no mathematical correction was required.
