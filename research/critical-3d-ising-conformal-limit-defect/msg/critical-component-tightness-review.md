# Review of the logarithmic component escape gain

Review date: 2026-10-08. This independent audit covers the complete saved canonical manuscript [critical-component-tightness.md](../work/critical-component-tightness.md), and equations (1)–(6) of its [input-audit companion](critical-component-tightness.md): the imported axial logarithmic theorem and its transfer through the already proved critical component-set law. It does not independently audit the reflection counterexamples developed by this reviewer in the companion discussion.

**Verdict: passed.** The actual saved critical-state claims, constants, quantifiers, radius normalization, fractional-moment passage, and slab consequence are valid. No mathematical correction to this audited scope is required.

## Imported input

The complete [peer logarithmic proof](../../critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md) and [peer written review](../../critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-review.md) were read. Their current Git blobs are respectively `0a0d1e4c64b273769ea159a0fe6bb0673b133044` and `6d2b4afb961fede3e4ab1ffa19ce7fec8f324690`. The critical scalar argument passes independent reconstruction:

\[
\boxed{\frac{n^2q(n)}{\log n}\longrightarrow\infty,
\qquad q(n)=\langle\sigma_0\sigma_{ne_1}\rangle_{\beta_c}^{\mathrm f}.}
\tag{1}
\]

The primary statements were checked directly in the archived [Duminil-Copin–Panis source](../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/source/mainv3.tex), blob `7e18b97eb4538fc1d83ae9ba254943aa3584d56c`, and [Aizenman–Duminil-Copin source](../../critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex), blob `4a7775548d758d56ab0d6e93a64aa1cf1ab923bf`. These are credited theorem inputs; this audit reconstructs the peer's new scalar deduction from them.

### State and critical quantifier

Duminil-Copin–Panis define the finite law using only interactions internal to the finite domain and then take its infinite-volume limit. This matches the prescribed free state. Their sharp-length definition explicitly states \(L(\beta_c)=\infty\), and Theorem 1.3 applies at every \(N_1\le n\le L(\beta)\). In dimension three at the fixed critical parameter it therefore gives

\[
q(n)[\chi_{4n}+nH_{4n}]\ge c,
\qquad H_N=\sum_{k=0}^{N}(k+2)q(k),
\tag{2}
\]

at every sufficiently large integer scale. MMS shell counting gives \(\chi_{4n}\le CnH_{4n}\), hence \(q(n)nH_{4n}\ge c'>0\). No regular-scale subsequence or susceptibility exponent is introduced.

The Aizenman–Duminil-Copin sliding infrared theorem is stated for every nearest-neighbor ferromagnet in dimension \(d>2\), every \(\beta\le\beta_c\), and every \(L\ge K\ge1\). At fixed \(\beta_c\), its constant gives

\[
a_L\le C a_K,
\qquad a_N=\chi_N/N^2.
\tag{3}
\]

The title's four-dimensional main theorem does not restrict this auxiliary input to dimension four. All susceptibilities here truncate the original infinite-state correlation sum; they are not finite-box Gibbs susceptibilities.

### Transfer measure and atom

The archived spectral proposition and its transfer-matrix proof give the positive axial representation below criticality. A direct critical free-state passage is available: the correlations of finite free boxes are continuous in \(\beta\) and increase with the box. Commuting the two increasing suprema gives

\[
\lim_{\beta\uparrow\beta_c}G_\beta^{\mathrm f}(x)
=\sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}(x)
=\sup_\Lambda G_{\Lambda,\beta_c}(x)
=G_{\beta_c}^{\mathrm f}(x).
\]

The positive transfer measures in the variable \(u\in[0,1]\) have mass \(q(0)=1\). Weak compactness and continuity of all monomials therefore give a probability \(\rho\) with \(q(n)=\int u^n\,d\rho(u)\) at criticality. This supplies the required state identification without assuming a limiting spectral density or gap.

Restricting \(\rho\) to \((0,1]\) and sending \(u\mapsto-\log u\) gives a measure \(\mu\) of mass at most one. A possible atom at transfer eigenvalue \(u=0\) disappears only from the positive-separation moments. Accordingly, \(q(0)=1\) is retained separately. The infrared estimate implies that \(\mu\) has no atom at \(s=0\), since \(q(n)\to0\). Monotonicity between positive integers gives

\[
Q(t)=\int e^{-ts}\,d\mu(s)\le C/(1+t),
\qquad M(s)=\mu([0,s])\le eQ(1/s)\le Cs.
\]

These conventions justify exactly the peer's constant \(2\) in

\[
H_{4N}=2+\int\sum_{k=1}^{4N}(k+2)e^{-ks}\,d\mu(s).
\tag{4}
\]

### Spectral cutoff and strict limit

The kernel in (4) is bounded by \(C\min\{N^2,s^{-2}\}\) on the whole positive half-line. The large-\(s\) part follows from exponential decay of the geometric-series sum, so no unbounded spectral tail is omitted. For \(\delta=L/N\), positivity gives \(M(\delta)\le e^Lq(N)\), and consequently

\[
H_{4N}\le2+CN^2e^Lq(N)
+C\int_{[\delta,\infty)}s^{-2}\,d\mu(s).
\tag{5}
\]

The layer-cake bound

\[
\int_{[\delta,\infty)}s^{-2}\,d\mu(s)
=2\int_\delta^\infty r^{-3}\mu([\delta,r])\,dr
\le2\int_\delta^\infty r^{-3}M(r)\,dr
\]

handles atoms at \(\delta\) directly. If \(M(s)=o(s)\), splitting at a fixed small cutoff makes this \(o(\delta^{-1})\); finiteness of \(\mu\) controls the remainder at infinity.

Equation (3) gives the dichotomy \(a_N\to0\) or \(\liminf a_N>0\). In the latter case, compare \(\chi_{AN}\) and \(\chi_N\) for one sufficiently large fixed integer \(A\). Their difference is at least \(c_AN^2\), while MMS bounds it above by \(C_AN^3q(N)\). Hence \(q(N)\ge c'_A/N\), proving (1) in that case.

In the first case, \(Nq(N)\le Ca_N\to0\), so \(tQ(t)\to0\) and \(M(s)=o(s)\). Failure of (1) supplies an unbounded sequence with \(N^2q(N)\le K\log N\). Set \(L=\tfrac12\log N\) in (5). The low-frequency term is at most \(CK\sqrt N\log N=o(N/\log N)\), and the high-frequency term is \(o(N/\log N)\). Thus \(H_{4N}=o(N/\log N)\), forcing \(q(N)NH_{4N}=o(1)\), in contradiction with (2). This excludes every bounded-ratio subsequence and proves the full all-scale divergence, not merely a limsup or a fixed logarithmic lower constant.

The peer's directional and annular consequences follow from MMS at \(3R\) and \(6R\). Its additional spectral-threshold consequence also checks by splitting \(Q(t)\) at \(s\) and taking \(t=4\log(1/s)/s\); that consequence is not needed for the component result.

## Transfer to component escape

Keep the original fixed source profiles and \(C_0\) from [collision-component-escape.md](../work/collision-component-escape.md), and let

\[
m_R=\min_{\|v\|_\infty\le2C_0R}G(v),\qquad
\kappa_R=\frac{R^2m_R}{\log R},\qquad
A_R=\frac{R^4}{\log^2R}.
\]

The factor \(\kappa_R\) here is the canonical manuscript's \(\lambda_R\); they have the same definition.

For \(n_R=\lceil6C_0R\rceil\), every vector in the minimum satisfies \(\|v\|_1\le n_R\), so MMS and axial monotonicity give \(m_R\ge q(n_R)\). Equation (1), together with \(n_R/R\to6C_0\) and \(\log n_R/\log R\to1\), therefore proves \(\kappa_R\to\infty\). The minimum includes the origin without causing any exception. This argument is entirely in the prescribed critical state; the resulting \(m_R\) is not substituted as a uniform lower bound in finite outer boxes.

The established critical component-set law has the actual tail bound

\[
\nu_R(K\not\subseteq\Lambda_L)
\le\min\{1,C/(Lm_R^2)\}
\]

for every integer \(L\ge2C_0R+1\), with a constant independent of both scales. Substitution is exact:

\[
\boxed{
\nu_R(K\not\subseteq\Lambda_L)
\le\min\left\{1,C\kappa_R^{-2}\frac{R^4}{L\log^2R}\right\}.
}
\tag{6}
\]

The factor tending to zero depends only on \(R\), so the gain is uniform over every allowed \(L\). No new event comparison or reflection inequality is inserted into this step.

For every fixed \(\varepsilon>0\), the radius threshold \(\varepsilon A_R\) eventually exceeds the source-scale lower threshold. After harmless integer rounding, (6) gives \(P(\mathcal R(K)>\varepsilon A_R)\le C_\varepsilon\kappa_R^{-2}\to0\). Thus \(\mathcal R(K)/A_R\to0\) in probability.

For \(0<p<1\), the existing moment estimate gives the stronger conclusion

\[
\frac{\mathbb E\mathcal R(K)^p}{A_R^p}
\le C_p\left(\frac{C_0R}{A_R}+\frac{m_R^{-2}}{A_R}\right)^p
=C_p\left(\frac{C_0\log^2R}{R^3}+\kappa_R^{-2}\right)^p
\longrightarrow0.
\tag{7}
\]

The range \(p<1\) is essential to the imported tail integration. No first moment or higher moment is claimed. The fixed-scale total-variation construction of the critical law has already been proved in the authoritative escape note; no simultaneous outer-volume and source-scale limit is required here.

## Slab and scope

Under the same separating-slab geometry as the authoritative escape theorem, the exact critical contact transform is \(\mathbb E_{\nu_R}\exp[-t|K\cap\Omega_{R,L}|/\ell]\). On \(K\subseteq\Lambda_L\), the crossing path gives at least \(\ell\) slab contacts. Therefore its upper bound is

\[
e^{-t}+C\kappa_R^{-2}\frac{R^4}{L\log^2R}
=e^{-t}+o\!\left(\frac{R^4}{L\log^2R}\right),
\]

uniformly in the permitted outer cutoff \(L\); it may be truncated at one. The vanishing coefficient is independent of \(t\). Each finite window and time is kept fixed during the outer-volume passage before the source scale changes.

This is a strict logarithmic improvement of the previously established radius-four upper scale. It gives no fixed polynomial exponent below four, no source-scale escape modulus, and no nonzero continuum fourth amplitude. The four sources and their normalization remain unchanged. The gain is credited to the peer axial theorem combined with the unit's existing exact component-law bound.

The canonical coefficient \(24K_{\rm IR}\) is exactly the inherited coefficient in the authoritative escape inequality; substitution introduces no extra factor. Its finite-free-box limsup moment statement is likewise supported by the already established moment estimate, with outer exhaustion taken first at fixed \(R\). The manuscript correctly notes that summing the logarithmic two-point lower bound does not improve the stronger susceptibility lower power already available.

No numerical test or new source choice was used. Only the present review file was edited; no navigation file or peer source was changed, and no commit was made.
