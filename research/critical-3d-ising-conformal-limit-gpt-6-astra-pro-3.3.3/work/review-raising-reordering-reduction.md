# Review of the finite raising-reordering reduction

Publication note: this reproduces the entire frozen review (15,471 bytes / 162 lines; SHA256 b17e6825888a83292b1b8aa7dbd362464ebe909de88a323ed64c0072e283b211; Git blob c0116f66092faf1bb5b5b8f21b9a28854aba4fc3), with only this note added. Author adoption changes status/provenance only; no mathematical repair is required. Exact reading and participation boundaries remain as written. [Source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) accompany the complete chain. The independent numerical checker and its exact output are archived in [input/raw-degree](../input/raw-degree/README.md); no actual-model uniform estimate is inferred from them.

2026-10-07. Reviewer: audit_native_reflection, Ising 3.3.3. The reviewed author object is `audit-old/raw-degree-tail-probe/raising-reordering-reduction.md`, 16,266 bytes / 287 lines, SHA256 `b8e5d58fd52b6b596574d7261494824346bdf5ab4bfdbc67216a9fbf0011d5e7`, Git blob `af4189eb18131f8afc080ee3d5d43c4a230fc33a`. It was read in full and remains unchanged.

**Conclusion:** no mathematical correction is required. RY1–30 prove their stated finite identities, the conditional reordering/frame/energy implications, and the particular actual unpinned first-layer estimate. They do not supply the missing uniform mixed-block hypothesis RY8. No raw-degree tail for the actual retained law, or CP17, follows unconditionally from this manuscript.

The participation boundary matters. I authored the separate RA single-coordinate certificate and contributed to the earlier restriction/frame discussions. Both branches also discussed the mixed algebra and independently reconstructed the first-layer current-deletion mechanism before locating its already published form. I did not write or edit the RY manuscript. The reordering argument with varying layer bounds and the reciprocal whole-flag / heat-bath duality were independently reconstructed during this review. My separate field-Hessian module HF is not a premise of RY. This document does not label my own RA proof, or every earlier collaborative observation, as a wholly nonparticipant audit. The root is conducting its own complete review of the combined chain.

## 1. Exact mixed algebra, with preservation blocks retained

For a full-support binary law, multiplication by a coordinate raises raw degree by at most one. Self-adjointness supplies the lower bandwidth. Thus the decomposition \(M_v=C_v+B_v+C_v^*\) and its degree-separated products are exact for a general law, including a pinned law.

The degree-two block of \(M_v^2=I\) gives \(C_v^2=0\), its degree-one block gives \(C_vB_v+B_vC_v=0\), and its degree-zero block gives
\[
 C_v^*C_v+C_vC_v^*+B_v^2=I.
 \tag{RV1}
\]
Likewise, commutation of the multiplication operators gives the three blocks RY4. These are graded identities, not the usual mixed-coordinate canonical anticommutation relations.

With \(K_{uv}=C_u^*C_v-C_vC_u^*\), direct adjunction gives \(K_{uv}^*=K_{vu}\). Subtracting the degree-zero commutation equation gives
\[
 K_{uv}-K_{vu}=-[B_u,B_v],\qquad
 K_{vv}=I-B_v^2-2C_vC_v^*\preceq I.
 \tag{RV2}
\]
Hence the entire block matrix is self-adjoint even when its individual off-diagonal entries are not. This is exactly the distinction required for arbitrary pins. The negative preservation square in RV2 is discarded only in the favorable direction. The proof never pays the number of sites times a bound on \(B_v^2\).

In a spin-flip invariant law, the degree-\(i\) orthogonal layer has parity \((-1)^i\), because its opposite-parity part already belongs to the lower raw space. Therefore \(B_v=0\) and each \(K_{uv}\) is self-adjoint. RY only invokes this stronger statement in its explicitly unpinned portions.

## 2. Reordering and the actual operator norm being bounded

The map \(\mathcal A_r:(h_v)_v\mapsto\sum_v C_vh_v\) takes a direct sum of copies of \(E_r\) to \(E_{r+1}\). Its range Gram is \(N_{r+1}\), and its domain Gram has entries \(C_u^*C_v\). Reordering each entry separates the form into the two terms of RY12.

For the first term, the independent calculation is
\[
 \begin{split}
 R(h)&=\sum_{u,v}\langle C_v^*h_u,C_u^*h_v\rangle\\
 &\le\frac12\sum_{u,v}
       (\|C_v^*h_u\|^2+\|C_u^*h_v\|^2)\\
 &=\sum_u\langle h_u,N_rh_u\rangle.
 \end{split}
 \tag{RV3}
\]
The two square sums agree after exchanging the names of the indices. It is not necessary that \(R(h)\) be nonnegative. Together with RV2 and the additional off-diagonal hypothesis RY8, this proves
\[
 \|\mathcal A_r\|^2\le\|N_r\|+1+L_r,
 \qquad
 N_i\preceq\left[\sum_{r<i}(1+L_r)\right]I.
 \tag{RV4}
\]
The equality of the nonzero spectra of \(\mathcal A_r^*\mathcal A_r\) and \(\mathcal A_r\mathcal A_r^*\) justifies the norm step. There is no estimate from a trace or an average eigenvalue.

The scalar majorant version RY9 is sufficient by the elementary quadratic bound \(2ab\le a^2+b^2\) and the symmetry of the majorant. It is deliberately stronger than necessary: RY8 only asks for an upper bound on the full off-diagonal block matrix. Neither version is proved from the current actual-model input.

Applying the frozen RA lower singular-value estimate gives
\[
 \sum_vP_{D_{v,i}}\preceq d_iI,
 \qquad d_i=c_0^{-1}\sum_{r<i}(1+L_r).
 \tag{RV5}
\]
The constant \(c_0\) belongs to the one-site conditional variance, and is not silently replaced by a marginal variance. In an unpinned spin-flip law RA gives exact equality \(A_{v,i}A_{v,i}^*=P_{D_{v,i}}\), but the general pinned implication correctly retains \(c_0^{-1}\).

## 3. Variable layer budgets and the full-form induction

I reread all 260 lines of DU, including its conditional restriction identity and the cancellation of cross terms between adjacent global layers. On fixing one spin, a vector in \(E_i\) has local degrees only \(i-1\) and \(i\). The only potential overlap between restrictions of different global degrees is between neighbors; after averaging the pinned spin value, its inner product is the original zero inner product. This is why the induction bounds the form of a general \(f\), rather than merely the compression of the generator to a high-degree layer.

For any increasing weights \(\lambda_i\), the averaged local lower bound yields
\[
 \mathcal E_\nu(f)\ge
 \sum_i\frac{n\lambda_i-d_i(\lambda_i-\lambda_{i-1})}{n-1}
                       \|P_if\|^2.
 \tag{RV6}
\]
Combining this with the global gap at weights \((n-1)/n\) and \(1/n\), and taking \(d_i\Delta\lambda_i=g_0\), proves RY18. The base case is valid because \(d_1\ge1\) and therefore \(\lambda_1\le g_0\).

For the product option, with \(a\in(0,1)\), \(b=1-a\), direct solution of the recurrence gives
\[
 \lambda_i=\frac{ag_0}{b}
 \left[\prod_{j=1}^i(1-b/d_j)^{-1}-1\right].
 \tag{RV7}
\]
The factors are positive because \(d_j\ge1>b\). The initial weight \(ag_0/(d_1-b)\) is at most \(g_0\). The convex combination in RY19 has numerator \(n\lambda_i-d_i\Delta\lambda_i+ag_0\), which is exactly \((n-1+a)\lambda_i\). This verifies the full form without assuming any invariance of the raw flag under heat-bath evolution.

Both divergence criteria are exact for the displayed deterministic sequences: the harmonic sum is immediate; for the product use
\[
 b/d_i\le-\log(1-b/d_i)
       \le b/((1-b)d_i).
 \tag{RV8}
\]
Thus bounded \(L_r\) suffices, and the weaker bound \(L_r=O(\log(r+2))\) still gives a divergent \(\sum d_i^{-1}\). A merely superlinear polynomial upper bound on \(d_i\) gives no such guarantee. The author accurately presents the latter as failure of this available bound to establish divergence, not as a proof that the actual reciprocal series converges.

The class must be closed under all the pinnings used by the dimension induction, with common \(L_r,c_0,g_0\). For the actual retained set, the known values \(g_0=1-q\), \(c_0=1-q^2\) refer to further pins **inside the original retained set**. The first follows from the already audited Dobrushin gap interface; the second follows from CR8. The unknown estimate is still RY8. Even if that estimate is later established, raw-degree approximation alone does not identify arbitrary degree-bounded coefficients with a fixed finite family of macroscopic noisy records.

## 4. First-layer actual input and its prior attribution

For an unpinned zero-field actual marginal, \(E_1\) is the span of the observed spins. Exact multiplication and subtraction of its constant component give, for signed linear \(h,k\),
\[
 \langle h,K_{uv}k\rangle
  =G_{uv}\langle h,k\rangle
       +\kappa_4(h,k,\sigma_u,\sigma_v).
 \tag{RV9}
\]
The already published paired-defect contraction says
\(0\preceq-\kappa_4(\cdot,\cdot,u,v)\preceq2G_{uv}G\).
Substitution gives exactly RY23, including signed coefficient vectors and repeated marked sites. If \(G_{uv}=0\), independent positive-coupling components give the zero slice; one may also pass by finite-coupling continuity. The source-row identity gives eigenvalue \(-G_{uv}\) on the indicated two-spin span.

The source contraction was read in full. It combines the arbitrary-field DSS covariance maximum, already credited to the plain unit, with the current-weighted covariance of the complement of the source component. Each deleted-domain covariance is PSD, but it need not be dominated by the original covariance on its own. The average and the independent positive-defect input are both needed. RY makes this attribution and distinction correctly.

Consequently an unpinned row bound gives the actual estimates for \(N_1\) and \(N_2\) in RY24. This is a new flag interpretation of an existing contraction, not an all-order field inequality. It supplies neither the corresponding result after nonzero pins nor the layers \(r\ge2\).

The four-spin parity check in RY25 is exact: all distinct two-point correlations vanish, whereas the degree-one mixed block interchanges the two remaining spins with coefficient \(\varepsilon\). Its fully conditioned half jumps have magnitude \(\varepsilon\), giving row \(3\varepsilon\). It therefore blocks a universal assertion based solely on unconditioned two-point correlations. Its fourth slice violates the actual ferromagnetic contraction input, so it is not a counterexample to the desired actual Ising statement or to a possible Dobrushin Jackson theorem.

## 5. Reciprocal flag and heat-bath duality

The normalization in RY26 is correct relative to counting measure. Indeed
\[
 \sum_\sigma\nu^\dagger(\sigma)|Jf(\sigma)|^2
       =\sum_\sigma\nu(\sigma)|f(\sigma)|^2.
 \tag{RV10}
\]
The transform also commutes with each multiplication operator. For \(f\in E_i(\nu)\), all counting-measure Fourier coefficients of \(\nu f\) of degrees below \(i\) vanish. Multiplication by the full parity complements every support; hence \(Jf\) has raw degree at most \(n-i\). Its inner product under \(\nu^\dagger\) with a lower monomial is a counting-measure Fourier coefficient of \(f\) at degree greater than \(i\), and is zero. Equal dimensions finish the exact flag reversal.

It follows, with no positivity assumptions, that creation becomes annihilation, preservation stays preservation, and
\[
 JK_{uv}J^{-1}=-K_{vu}^\dagger.
 \tag{RV11}
\]
The top-layer mixed block is therefore minus a **covariance** in the reciprocal law. Writing a two-point expectation instead would require spin-flip symmetry; the author includes this qualification.

On a fixed two-spin-value fiber, \(J\) maps the original innovation line to the reciprocal coordinate-independent line, and the original coordinate-independent line to the reciprocal innovation line. Both lines are orthogonal complements in their respective measures. Thus
\[
 JH_{\nu,v}J^{-1}=I-H_{\nu^\dagger,v},
 \qquad JH_\nu J^{-1}=nI-H_{\nu^\dagger}.
 \tag{RV12}
\]
This identity can be checked directly using the two normalized conditional probability vectors. It is a spectral duality, not an assertion that either generator preserves raw degree.

Reciprocation swaps the two conditional probabilities at a given site. Conditional variances and absolute full-conditional TV influences are consequently unchanged. Pinning commutes with reciprocation after a scalar normalization, so the class formulated by these all-pinned conditions is closed. This does not preserve ferromagnetism. In particular the reciprocal of an observed marginal must not be treated as a ferromagnetic pair-Ising law, and the actual first-layer DSS bound cannot be iterated through this duality. The manuscript does not make that invalid inference.

## 6. Euler remainder and numerical calibration

For \(f=a_v+\sigma_vb_v\in E_i\), direct conditional squaring gives the first two lines of RY30. Their difference is exactly
\[
 \mathcal E_\nu(f)-i\|f\|^2
  =-\sum_v E[m_vb_v E(f\mid\sigma_{-v})].
 \tag{RV13}
\]
Although \(E[b_vE(f\mid\sigma_{-v})]=E[b_vf]=0\), insertion of \(m_v\) prevents that cancellation. The conditional expectation need not have bounded raw degree in the remaining variables. The manuscript correctly retains this signed remainder instead of applying a positive-target DSS estimate to it.

An independent numerical checker accompanies this review. It uses four generic, non-spin-flip-symmetric, full-support laws on four spins, with every nonempty partial pinning: 65 measures per base law. For each it directly constructs the raw flag and one-site heat-bath projection matrices. It checks the mixed algebra, reciprocal flag reversal, creation/annihilation reversal, heat-bath complement identity, and the reordering bound. It also computes common \(c_0,g_0,L_r\) across each full pinned family and checks the resulting harmonic and product full-form inequalities. These measured \(L_r\) are finite calibration inputs, not claimed uniform actual-model estimates.

The maximum algebra residual is \(3.30\times10^{-15}\), the maximum reciprocal-identity residual is \(2.10\times10^{-15}\), and the smallest harmonic/product form eigenvalues are respectively \(-1.18\times10^{-15}\), \(-1.55\times10^{-15}\), consistent with floating-point error. This is not certified interval arithmetic and is not used in the written proof.

## 7. Reading and remaining scope

- RY: all 287 author lines, object pinned above.
- DU: all 260 lines, SHA256 `2fc9b243cfc7900d93db0b1e60638f74b79b3a639e10a83a64bff87c7cc2a8a5`, blob `27bf161e1f034decd3925161021e6002cad9a15a`. The restriction/frame formulas were previously discussed with this reviewer; the full-form and variable-budget induction were recalculated here.
- RA: all 165 lines, SHA256 `5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c`, blob `69a97935846aab190f7358c29a066ba088aaea87`. This is this reviewer's author input, already separately reviewed by the current-mixing branch and root; it is not represented as a new non-author audit.
- Own `work/paired-defect-contraction.md`: all 189 lines directly reread, SHA256 `081428341cc4d66bddffe11aa16f2b7fb2da3460b8f6b6119f2f93bf8df9bdff`, blob `78faee3e63f61f4980f6e46d02acffaf2da3bc57`. Only the finite matrix contraction and source rows are used. Its conditional conformal section supplies no premise here. The historical primary/deletion dependency chain was not reopened in its entirety during this review.
- CR at the fixed `039ece10` cache: the finite definitions and CR1–13 were directly reread to verify the retained-set, internal-pinning, conditional-variance and source-energy scopes. The fixed cache has SHA256 `d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07`, blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`. No new full primary Wu/Dobrushin or DSS audit is claimed; their earlier audited interfaces are retained with the author's attribution.

The exact finite statements pass to a fixed finite observed set in the specified free-volume limit because finite energy preserves positive probabilities and all required finite Gram matrices remain invertible. This is not a uniform passage with degree or observation-window size changing at the same time. RY8 with a reciprocal-series-divergent budget remains unproved, and neither the finite algebra nor its checks establish the original non-Gaussian conformal scaling limit.
