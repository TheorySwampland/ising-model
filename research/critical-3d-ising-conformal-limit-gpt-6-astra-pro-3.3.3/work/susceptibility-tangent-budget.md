# Applying strict susceptibility growth to an arbitrary spin tangent

Written 2026-10-06. The read-only original unit already proved, for the actual critical free nearest-neighbor Ising state on \(\mathbb Z^3\),
\[
\frac{\chi_N}{N^{4/3}}\longrightarrow\infty,\qquad
\chi_N=\sum_{\|z\|_\infty\le N}G(z).
\tag{1}
\]
This note applies that older theorem to the arbitrary scalar normalizers in this unit's Ward construction. It strengthens the previously sufficient \(O(a^2)\) budget; it does not claim a new susceptibility theorem, a spin tangent existence theorem, or a conformal cancellation.

## 1. Source and proof adoption

Both complete original-unit proofs were reread at commit 21bffd256553e5c1d07b0ba5a71c80418b238a84:

| Source | Exact Git blob | Used conclusion |
|---|---|---|
| [susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) | 4e52753101323f8d104c95965d2e9829aebdff97 | Shell comparison, \(\chi_N\ge cN^{4/3}\), and positive-probe variance comparison |
| [susceptibility-growth-refinement.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Strict all-scale divergence (1); its own reference normalizer already satisfies \(b_a=o(a^{13/6})\) |

These are sums of the prescribed infinite-state covariance, not susceptibilities of changing finite-volume Gibbs laws. No near-critical uniform little-o statement is adopted.

The external inputs were reopened with their proofs and quantifiers:

* [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1 and Theorem 1.3, equation (1.13), give in \(d=3\)
  \[
  1\le Cq(n)\big(\chi_{4n}+nH_{4n}\big),\qquad
  q(n)=G(ne_1),\quad H_N=\sum_{k=0}^N(k+2)q(k).
  \tag{2}
  \]
  Its critical sharp length is infinite. Its proof uses the reflected-current lower inequality, MMS and a spectral additive-gradient estimate; its Ising proof in §2 and the derivation (1.14)--(1.19) were inspected. The fixed factor involving \(\beta_c\) is absorbed in \(C\).
* [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6, equation (5.24), supplies one constant for
  \[
  \chi_L/L^2\le C_{\rm IR}\chi_K/K^2,\qquad L\ge K\ge1.
  \tag{3}
  \]
  Its proof first works below criticality and passes by continuity. Its nearest-neighbor and \(d>2\) assumptions include this model. No four-dimensional Gaussian conclusion is used.

For precision about the spectral step in (2), no standalone positive measure for the off-axis sequence \(v_j=G((j,x_\perp))\) is assumed here. The already audited positive two-site spectrum applies to \(w_j=q(j)+v_j\). Coordinate monotonicity gives
\[
0\le v_j-v_{j+1}\le w_j-w_{j+1}
\le \frac{C}{j}q(\lfloor j/2\rfloor).
\tag{4}
\]
The last inequality follows by bounding \(e^{-jt}(1-e^{-t})\) by \(Cj^{-1}e^{-\lfloor j/2\rfloor t}\) in the positive measure for \(w\), then using \(v_h\le q(h)\). Telescoping (4) over \(j=x_1,\ldots,2n-x_1-1\), with \(x_1>n/2\), gives exactly the constant-form gradient estimate (1.17) needed by Duminil-Copin--Panis. Thus their needed implication is justified without treating a cross matrix element as its own positive spectral measure.

To record the strict-growth mechanism rather than merely cite its assertion, MMS and the infrared bound give
\(\chi_N\asymp\sum_{k\le N}(k+1)^2q(k)\),
\(q(N)\le C\chi_N/N^3\), and \(H_N\le C\sqrt{\chi_N}\).
Inserting these into (2) proves the first lower power in the source table. Put \(a_K=\chi_K/K^2\). Equations (3) and MMS imply
\[
H_N\le H_K+C\sqrt{a_K\chi_N}\qquad(N\ge K).
\tag{5}
\]
If \(\chi_{N_j}\le MN_j^{4/3}\) on a divergent sequence, (3) first forces \(a_N\to0\) on the entire integer sequence. Holding \(K\) fixed in (5), letting \(N\to\infty\), and only then \(K\to\infty\), gives \(H_N=o(\sqrt{\chi_N})\). With \(n_j=\lfloor N_j/4\rfloor\), \(X_j=\chi_{4n_j}\), (2) gives
\[
c n_j^3\le X_j^2+n_jX_jH_{4n_j}.
\]
The assumed bound \(X_j=O(n_j^{4/3})\) makes both terms on the right \(o(n_j^3)\), a contradiction. This proves the adopted all-scale divergence, with no rate assigned to its divergent factor. Fixed-factor floor changes are harmless.

## 2. Arbitrary normalizers on an existing tangent sequence

Let \(a_n\downarrow0\) be any real sequence, \(d_n>0\), and
\[
X_n(h)=d_n\sum_xh(a_nx)\sigma_x.
\]
Suppose \(X_n\) converges in law in strong \(\mathcal S'\) to some \(U\). The earlier [automatic-spin-tangent-moments.md](automatic-spin-tangent-moments.md) proves, by ordinary Ising pairing and Paley--Zygmund, that each fixed nonnegative probe has bounded variance, and that all fixed Schwartz moments converge. Only bounded variance of one positive plateau probe is needed below.

Choose \(H\in C_c^\infty\), \(H\ge0\), with \(H\ge h_0>0\) on a physical cube of positive side. For every sufficiently small real mesh, that cube contains an integer translate of a lattice cube \(Q_n\) of side \(L_n\asymp a_n^{-1}\). For a displacement \(\|z\|_\infty\le L_n/2\), there are at least \(cL_n^3\) ordered pairs of vertices of \(Q_n\) with difference \(z\). Positivity and translation invariance therefore give
\[
\operatorname{Var}X_n(H)
\ge c\,d_n^2 L_n^3\chi_{\lfloor L_n/2\rfloor}.
\tag{6}
\]
No lower bound is applied to a finite-box Gibbs covariance: every term in (6) belongs to the fixed infinite critical state.

Set
\[
\ell_n=
\frac{\chi_{\lfloor L_n/2\rfloor}}
     {\lfloor L_n/2\rfloor^{4/3}}\longrightarrow\infty.
\]
The bounded variance and (6) imply
\[
d_n^2a_n^{-13/3}\ell_n\le C.
\]
Consequently
\[
\boxed{d_n=o(a_n^{13/6}),\qquad
\epsilon_n=d_na_n^{-3/2}=o(a_n^{2/3}).}
\tag{7}
\]
These statements concern the already convergent sequence. A scalar-tight family on this one plateau probe would suffice for (7), by the same fourth-moment argument. No convergence of a hypothetical exponent or of a ratio of normalizers is used.

If \(U\) is nonzero, the infrared upper variance estimate and moment convergence still give \(d_n\ge c a_n^{5/2}\), as in [characteristic-ward-tangents.md](characteristic-ward-tangents.md). Thus the coarse nonzero-tangent budget is
\[
c a_n^{5/2}\le d_n=o(a_n^{13/6}).
\tag{8}
\]
It does not determine a pure power.

For a proposed fixed pure-power normalizer \(d_a=c_0a^{3-\Delta}\), \(c_0>0\), even scalar tightness on this positive probe requires
\[
3-\Delta>13/6,\qquad\text{hence}\qquad \Delta<5/6.
\tag{9}
\]
In particular equality is excluded: a fixed nonzero coefficient cannot satisfy the little-o relation at that power. For a nonzero tangent the preceding lower budget also requires \(\Delta\ge1/2\). These are necessary coarse restrictions only; they neither select \(\Delta\) nor prove existence at an allowed value. The representation parameter in a chosen Ward generator remains independent of an unspecified normalizer.

## 3. Substitution in the already proved Ward bounds

The configurationwise single-generator and contact estimates in [characteristic-ward-tangents.md](characteristic-ward-tangents.md), equations (10) and (14), have remainder
\[
O(d_n/a_n+d_n^2/a_n^3+d_n^3/a_n^3).
\]
Equation (7) gives the respective orders
\[
o(a_n^{7/6}),\qquad o(a_n^{4/3}),\qquad o(a_n^{7/2}).
\]
Therefore their combined error is
\[
\boxed{o(a_n^{7/6}).}
\tag{10}
\]
This improves the previously sufficient \(O(a_n)\) remainder without modifying the exact Boolean identities or any reviewed main proof.

For its deterministic Boolean commutator correction, equation (17) of that note,
\[
|\mathcal E_{A,B}e^{iX_n(g)}|
\le C(d_n^2a_n^{-3}+d_n^3a_n^{-5}),
\]
the two terms become
\[
\boxed{o(a_n^{4/3})+o(a_n^{3/2}).}
\tag{11}
\]
The separate \(L_C\) approximation by the continuum test operator acting on the same lattice field \(X_n\) is controlled by (10). Consequently the complete commutator characteristic trace differs from \(i\mathbb E[X_n(T_{[w,v]}g)e^{iX_n(g)}]\) by \(o(a_n^{7/6})\). No rate is asserted for the subsequent passage from that expression to its expectation under \(U\). The exact inner generators must still be retained before multiplication by raw adjoint scores, as required by the original combined-score identity.

These are bounds for the mesh error in the actual lattice Ward trace. They are not bounds saying that its limiting derivative is small. The order-one characteristic-functional response remains unidentified in dilation and special-conformal directions, and its vanishing is the outstanding symmetry question. Likewise (7) makes auxiliary white-noise independence automatic with a smaller singleton parameter, but gives no uniform rate for the ergodic pair self-averaging in that theorem.

The source refresh [concurrent-refresh-6a32221c2060.md](../input/concurrent-refresh-6a32221c2060.md) distinguishes the new peer radial/contact claims from this reuse of the older susceptibility theorem, and records the limited scope of that audit.
