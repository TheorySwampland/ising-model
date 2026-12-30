# Targeted read-only refresh: 6a32221c2060

Reviewed 2026-10-06 by the independent conformal/source agent. The pinned peer commit is 6a32221c206051b56da3ad854809823ecfca0572, parent e31752d27c01e6aeeb1c8fe7573df25caf94681d. This is a targeted proof audit, not certification of its entire 24-file batch. No peer file was changed and no peer checker was rerun.

**Disposition.** The Gaussian contact lower bound, strict weighted radial-moment theorem, and the main native source-distance capacity certificate pass the proof checks specified below. The useful improvement to this unit's arbitrary-normalizer budget comes from the older plain-unit susceptibility theorem they reuse:
\[
\chi_N/N^{4/3}\to\infty
\quad\Longrightarrow\quad
d_n=o(a_n^{13/6})
\]
along every already existing spin tangent. Neither the new Gaussian contact bound nor the higher radial moments supply a new all-scale pointwise power lower bound. The new defect rates still permit a Gaussian tangent.

## 1. Precisely inspected files

The following files were fetched at the displayed immutable commits. Each path in the first table is under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/ at commit 6a32221c206051b56da3ad854809823ecfca0572.

| File | Exact Git blob | Audit scope |
|---|---|---|
| [gaussian-contact-quantitative-lower-bound.md](https://github.com/TheorySwampland/ising-model/blob/6a32221c206051b56da3ad854809823ecfca0572/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-contact-quantitative-lower-bound.md) | a93bbafffbda2a45ba906b0027a70df1b13f0aba | Complete main proof and its susceptibility dependency |
| [weighted-radial-moment-growth.md](https://github.com/TheorySwampland/ising-model/blob/6a32221c206051b56da3ad854809823ecfca0572/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-radial-moment-growth.md) | f34ecf77115343006fe9d0a84569de8c71fc78d3 | Complete radial-growth proof; composition with the native capacity certificate |
| [native-path-capacity-anchor.md](https://github.com/TheorySwampland/ising-model/blob/6a32221c206051b56da3ad854809823ecfca0572/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md) | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | Sections 1--4 main certificate, §5.1 intrinsic-distance consequence, §5.4 radial consequence, §§6--7 power and geometry scope |
| [gaussian-variance-spectral-coercivity.md](https://github.com/TheorySwampland/ising-model/blob/6a32221c206051b56da3ad854809823ecfca0572/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md) | ce6428a42e71719f82be04bd3fba0740b01685df | Dependency audit: Gaussian completion, variance comparison, theta product, and exact DLR contact identity. Its separate strict-curvature/overlap theorem is not newly certified here |
| [review-susceptibility-growth-adoption.md](https://github.com/TheorySwampland/ising-model/blob/6a32221c206051b56da3ad854809823ecfca0572/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md) | 22771a99697143861cf82558d14db4f56ecc305f | Read for provenance; the underlying proofs were independently checked rather than accepted from this review |

The following older proofs were read in full at commit 21bffd256553e5c1d07b0ba5a71c80418b238a84, under research/critical-3d-ising-conformal-limit/work/:

| File | Exact Git blob |
|---|---|
| [susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) | 4e52753101323f8d104c95965d2e9829aebdff97 |
| [susceptibility-growth-refinement.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b |

The adopted finite native/augmented comparison has exact blob 2054dd3117b45bc616415c53e01df5fb7f92c416 at that same older commit. Its full relevant proof was already fetched and independently checked in [the immediately preceding refresh](concurrent-refresh-e31752d27c01.md). No two-augmented comparison is supplied by it.

## 2. Primary hypotheses and the old strict susceptibility theorem

The actual primary input is [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1, Theorem 1.3 and equation (1.13):
\[
1\le C q(n)\big[\chi_{4n}+nJ_{4n}\big],
\quad q(n)=G(ne_1),\quad
J_N=\sum_{k=0}^N(k+2)q(k).
\tag{A1}
\]
Its sharp length is infinite at the critical point, so all sufficiently large integer scales are covered in the prescribed nearest-neighbor \(d=3\) state. The factor \(\beta_c^{-1}\) is a fixed constant. The paper's derivation (1.14)--(1.19) and its reflected-current Ising proof in §2 were reopened, including the component partition factorizations, reflected source switches, GKS deletion bound, and final finite-volume passage.

There is a useful precision concerning its spectral footnote: this audit does not require an individual positive measure for the off-axis sequence \(v_j=G((j,x_\perp))\). The positive two-site spectrum gives such a measure for \(q(j)+v_j\). Coordinate monotonicity and MMS imply
\[
0\le v_j-v_{j+1}
\le[q(j)+v_j]-[q(j+1)+v_{j+1}]
\le Cj^{-1}q(\lfloor j/2\rfloor).
\]
Telescoping on the reflected segment \(j=x_1,\ldots,2n-x_1-1\), \(x_1>n/2\), proves precisely the additive-gradient estimate (1.17) used to obtain (A1). This is the same positive-spectrum mechanism already proved in this unit's adaptive spectral note.

The other nontrivial input is [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6, equation (5.24):
\[
\chi_L/L^2\le C_{\rm IR}\chi_K/K^2,\qquad L\ge K\ge1.
\tag{A2}
\]
This single-constant, all-ratio statement holds in \(d>2\). Its proof first works below criticality and passes by continuity. The known intermediate Fourier-volume display issue is not used as a separate inequality; the final theorem and its correctly scaled calculation are the adopted input. The four-dimensional Gaussian limit result in the same paper is irrelevant here.

The old plain proofs correctly compare the infinite-state susceptibility with
\[
\chi_N\asymp\sum_{k\le N}(k+1)^2q(k).
\tag{A3}
\]
The lower comparison uses \(\ell^1\) shells contained in the box; the upper uses max-norm shells. Thus the lower direction is not reversed. Infrared interpolation gives \(J_N\le C\sqrt{\chi_N}\), and (A1) gives \(\chi_N\ge cN^{4/3}\).

For the strict refinement, set \(b_K=\chi_K/K^2\). The valid optimized split is
\[
J_N\le J_K+C\sqrt{b_K\chi_N}\quad(N\ge K).
\tag{A4}
\]
If \(\chi_{N_j}\le MN_j^{4/3}\), (A2) makes \(b_N\to0\) on every later scale, with no iteration of constants. Hold \(K\) fixed, let \(N\to\infty\) in (A4) divided by \(\sqrt{\chi_N}\), then let \(K\to\infty\). This proves \(J_N=o(\sqrt{\chi_N})\). At \(n_j=\lfloor N_j/4\rfloor\), (A1) contradicts \(X_j=\chi_{4n_j}=O(n_j^{4/3})\), since
\[
1\le C\left(X_j^2/n_j^3+X_jJ_{4n_j}/n_j^2\right)\longrightarrow0.
\]
This verifies \(\chi_N/N^{4/3}\to\infty\). The constants, floor operations and order of limits are valid. No quantitative rate for the divergent factor, near-critical uniform refinement, radial covariance, or power-law ansatz is adopted.

## 3. Gaussian contact lower bound

The exact completion of squares for \(w_N(x)=e^{-|x|^2/(2N^2)}\) gives
\[
\overline H_N=V_N/\mathcal A_N
=\sum_zG(z)e^{-|z|^2/(4N^2)}r_N^{o(z)}.
\tag{A5}
\]
The half-shift ratio \(r_N\) is the ratio \(\theta_4(0,q)/\theta_3(0,q)\), \(q=e^{-\pi^2N^2}\). [NIST DLMF, equations (20.5.3)--(20.5.4)](https://dlmf.nist.gov/20.5) were reopened. Their products give \(0<r_N<1\) and \(dr_N/dN>0\); the differentiated logarithmic series converges uniformly on compact positive scale intervals. No lattice-parity term has been suppressed.

Differentiation of (A5), with a dot denoting \(\partial_{\log N}\), gives exactly
\[
k_N-j_N
=\frac{M_{2,N}}{4N^2\overline H_N}
+\frac{\dot r_N}{2r_N}\frac{P_N}{\overline H_N}.
\tag{A6}
\]
Both terms are nonnegative. The infrared shell bound gives
\(\sum_{\|z\|_\infty\le R}h_N(z)\le C_0(1+R)^2\).
For \(\overline H_N\ge8C_0\), take \(R^2=\overline H_N/(8C_0)\). Since \(R\ge1\), at most half the mass lies inside that ball. The remaining half has Euclidean squared radius at least \(R^2\). Thus
\[
M_{2,N}\ge \overline H_N^2/(16C_0),\qquad
k_N-j_N\ge\overline H_N/(64C_0N^2).
\]
This is a correct half-mass estimate with a real cutoff, and does not require proving that this cutoff lies below \(N\).

Gaussian shell summation and (A2) give
\(\overline H_N\asymp\chi_{\lfloor N\rfloor}\) for every large real \(N\). The old strict growth therefore proves the peer conclusion
\[
N^{2/3}(k_N-j_N)\to\infty.
\tag{A7}
\]
The DLR identity is also normalized correctly: \(\mathbb E[D_x\sigma_y]=\kappa\mathbf1_{\{x=y\}}\) makes \(\mathbb E[T_N\dot Y_N]=j_N-k_N\). All source sums and scale derivatives are absolutely summable at each fixed real scale, so finite-source truncation is legitimate.

The center \(j_N\to3/2\) is the volume normalization, not the unknown magnetic scaling exponent. Equation (A7) gives neither a fixed positive limiting response nor control of drift about that unknown exponent. It does not independently strengthen the susceptibility growth used as its premise.

## 4. Weighted radial growth

For each fixed real \(r\ge2\), the peer defines
\[
A_r(N)=\sum_{k=0}^{\lfloor N\rfloor}(k+1)^rq(k).
\]
The infrared head and weighted tail splits are valid:
\[
\chi_N\le C_r A_r(N)^{2/r},\qquad
J_N\le C_r A_r(N)^{1/r},\qquad
A_r(N)\le C_r(N+1)^r.
\tag{A8}
\]
For the first inequality the tail exponent \(2-r\) is nonpositive; this is why the stated restriction \(r\ge2\) matters. If the chosen cutoff exceeds \(N\), its empty tail and the head bound still make the argument valid.

At \(N=4n\), monotonicity gives
\(q(n)\le C_rA_r(N)/N^{r+1}\). Inserting this and (A8) into (A1) yields
\[
A_r(N)\ge c_rN^{r^2/(r+1)}.
\]
On a putative extremal sequence with the reverse upper bound, (A8) makes \(\chi_N/N^2\to0\); (A2) again promotes this to the full sequence. With fixed \(K\), the improved radial split gives
\[
J_N\le J_K+C_rb_KR+C_rR^{1-r}A_r(N).
\]
Taking \(R=(A_r(N)/b_K)^{1/r}\), then the same successive limits, gives \(J_N=o(A_r(N)^{1/r})\) on that sequence. In the resulting contradiction inequality, the first term has exponent \(-1/(r+1)\); the other has a bounded prefactor times this little-o ratio. Both tend to zero. Monotone bracketing by multiples of four handles every real \(N\). Therefore
\[
A_r(N)/N^{r^2/(r+1)}\to\infty
\tag{A9}
\]
passes independently.

This remains an integrated radial statement. A large sum can be supplied by radii below its endpoint. In particular, \(A_3(N)\gg N^{9/4}\) does not imply \(q(N)\gg N^{-7/4}\). Even the immediate conversion using \(A_r(N)\le (N+1)^{r-2}A_2(N)\) gives only
\[
\chi_N\gg N^{1+1/(r+1)},
\]
which is weaker than \(4/3\) for every \(r>2\). Thus the higher moments do not improve the present arbitrary-tangent normalizer by that direct route.

## 5. Main native-capacity result compared with e31752

The finite certificate uses the same correctly distinguished experiments already audited in the previous refresh:
\[
\delta\ge\frac1{4V}\mathbb E_{Q_w}\operatorname{Cap}_{G_H}(F;S).
\]
The new note reconstructs the one-/two-visit switching calculation and retains a negative correction. Smearing its fixed-source relation gives
\[
\mathbb P(x,y\in K)\le
\frac{2G_H(x,y)F_xF_y-G_H(x,y)^2F_x^2}{V}.
\]
The normalization is correct. On symmetrizing the quadratic trial expression, \(F_x/F_y+F_y/F_x\ge2\) permits replacement of \(2G_H\) by \(2G_H-G_H^2\). Its entries lie between \(G_H\) and \(2G_H\); the nonnegative trial denominator remains positive without asserting positive semidefiniteness of that entrywise kernel.

Its geometric witness is also valid. The first vertex of a path on max-norm shell \(j\) has radius \(j\); reverse triangle inequality gives distance at least \(|i-j|\) between shells \(i,j\). These selected vertices all lie in the required ball even if the remaining path later leaves it. This radial transversal is an alternative to the fixed-exit coordinate transversal in e31752.

The substantive refinement is to retain the full original source-distance sum rather than only one separated pair event:
\[
\delta_{f,N}\ge\frac{c_f}{N^3}
\sum_{\|z\|_\infty\le \rho_fN}
G(z)\frac{1+\|z\|_\infty}{1+2\sum_{j\le\|z\|_\infty}\Gamma(j)}.
\tag{A10}
\]
It applies to any fixed nonnegative nonzero Schwartz source and all sufficiently large real scales. In fact MMS gives \(\Gamma(j)=q(j)\). The finite outer-box argument keeps actual finite source laws until taking \(L\to\infty\) at fixed \(N\). Absolute summability handles the initially unbounded Schwartz source; the potential lower bound is needed only at finitely many selected possible vertices. No nonlocal current event is passed to a limit.

The intrinsic-distance consequence \(\delta_{f,N}\gtrsim\chi_N^{3/2}/[N^3\log(2+\chi_N)]\) is justified by the same infrared half-mass split, now at radius proportional to \(\sqrt{\chi_N}\). Combining (A10) with (A9) at \(r=3\) is also valid. The block-of-three comparison uses \(q(k)\le q(3j)\) for \(3j\le k\le3j+2\), so it does not assume an unknown fixed-ratio bound for \(q\). This yields
\[
N^{3/4}\log(2+N)\,\delta_{f,N}\to\infty.
\tag{A11}
\]
It improves the earlier unconditional quantitative rate but remains compatible with \(\delta_{f,N}\to0\).

Under a separately assumed two-sided power \(1<p\le3/2\), its \(N^{1-p}\) lower bound has the same capacity scale as e31752. Its final geometric obstruction is stronger than a mere vertex-count example: an even-sided Hamiltonian cycle filling a cube of side \(N^{p/3}\), with an attached length-\(N\) path, has exactly the two marked odd-degree vertices. Nonnegative capacity subadditivity gives capacity at most \(C(N+N^{p^2/3})=O(N)\), despite order \(N^p\) vertices and macroscopic diameter. A straight subpath gives the matching lower bound under the summable upper power envelope. This confirms that actual native spatial spreading, rather than admissible mass and diameter alone, is still missing. It is not a statement about the typical native shape.

This targeted review does not newly certify the separate strict-axial-logarithmic theorem cited in §5.2, the canonical Lee--Yang theory behind the zero-coordinate consequences, every scalar response note, or all remaining files of the 24-file batch. The elementary zero-coordinate implication is algebraic if that canonical representation is supplied, but its source chain is not part of this adoption.

## 6. Adopted consequence for this unit

The application is written in [susceptibility-tangent-budget.md](../work/susceptibility-tangent-budget.md), with the exact older source blobs and a complete proof. For a positive plateau probe, actual infinite-state covariance positivity gives
\[
\operatorname{Var}X_n(H)\ge
c\,d_n^2a_n^{-3}\chi_{\lfloor c'/a_n\rfloor}.
\]
Scalar tightness and the Ising fourth-moment bound make the left side bounded. Thus the adopted old strict growth proves
\[
d_n=o(a_n^{13/6}),\qquad
d_na_n^{-3/2}=o(a_n^{2/3}).
\]
The exact characteristic Ward remainder improves to \(o(a_n^{7/6})\), and the Boolean correction has the two orders \(o(a_n^{4/3})+o(a_n^{3/2})\). These are errors of the lattice-to-continuum trace approximation, not vanishing estimates for the limiting symmetry response.

No reviewed sealed main note was rewritten. The older susceptibility theorem is credited to its original unit; the present application only generalizes its normalizer consequence to arbitrary already convergent scalar normalizations. The Gaussian contact and weighted capacity results remain useful constraints, but none supplies the missing full spin limit, its non-Gaussianity, a stronger pointwise power envelope, or special-conformal Ward cancellation.
