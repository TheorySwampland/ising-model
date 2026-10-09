# Independent review of spatial FK compensation and covariance spectrum

Unit: **Ising 3.3.7**. Batch: **006**. Date: **2026-10-09 UTC**.
Reviewer: **root**. Author: **cluster_spatial006**.

## Verdict, role and frozen subject

**PASS, in the stated scope.** The complete [spatial-compensation.md](../work/spatial-compensation.md), SC1–SC37, its complete [handoff](spatial-compensation.md), and the complete new finite checker and stored output were read. The reviewer independently reconstructed the finite covariance inequalities, spectral event, approximation bound, real-scale packing, exterior-energy passage, spatial average and both exact failure examples. No mathematical correction was required; the author manuscript was left unchanged.

Root identified the already published peer growing-rank theorem during intake and asked the branch to avoid duplicating it. Root did not develop the new conditional-covariance proof, choose its constants or author the manuscript. This review therefore supplies a nonauthor check of this subject. Root's participation in the separate CA real-source calculation and GC local endpoint theorem is not being represented as independent review of those manuscripts.

| Frozen artifact | Bytes | SHA-256 |
|---|---:|---|
| work/spatial-compensation.md | 25,253 | aed373beb1a363614455943c8af8ea83a75e21ba31efe4d185020fd57b121eeb |
| msg/spatial-compensation.md | 9,994 | 441c5c99f0f23d836f849b892c827c40bf493c53c3b1c3b8adb0cffc7b9e2342 |
| check/spatial_compensation.py | 6,989 | f4e0091563c2522291208da4c5ac3779bcd882f7e6dd6bb356d1d1ba12ed14af |
| check/spatial_compensation.json | 1,466 | 6536a8269fd7b19b13866b44f045cfb952e606a9cc53a20d614d0fc73329dbda |

The subject Git blob is `ea5d3140c8e71b1b6b1d58efec5c799d04b5de90`. These identities were recomputed after reading. Artifact identity calculations are not counted as additional mathematical tests.

The result concerns the **realization-wise conditional covariance of a vector of positive spatial probes in the ordinary physical FK law**. It supplies new restrictions on possible spatial compensation. It does not supply a strict relative one-source compensation estimate or a positive fourth-deficit amplitude. The complete original problem remains **OPEN**.

## 1. Model and finite fourth-order identities

The finite starting law is genuine zero-field ferromagnetic Ising on a finite graph, with its ordinary one-replica Edwards–Sokal coupling. Every connected component, including an isolated vertex, has one independent fair color. The sources may overlap, but each coefficient is nonnegative. Their individual spin variances are normalized to one.

Write
\[
 U_{iC}=\sum_{x\in C}u_i(x),\qquad
 X_i=\sum_CU_{iC}\epsilon_C,\qquad
 Q_{ij}=\sum_CU_{iC}U_{jC},\qquad
 EQ_{ij}=\rho_{ij}.
\]
The matrix \(Q\) is positive semidefinite realization by realization; \(Q_{ij}\ge0\), \(EQ_{ii}=1\), and \(0\le\rho_{ij}\le1\). Positive semidefiniteness here is a statement about the actual cluster columns, not the averaged matrix alone.

The conditional fair-color expansion gives
\[
 E_\epsilon X_i^2X_j^2
 =Q_{ii}Q_{jj}+2Q_{ij}^2-2T_{iijj},
 \qquad T_{iijj}=\sum_CU_{iC}^2U_{jC}^2.
\]
Since \(Q_{ij}^2-T_{iijj}\) is the sum of nonnegative terms with two distinct cluster labels, the conditional fourth moment is at least \(Q_{ii}Q_{jj}\). The usual mixed fourth-spin Lebowitz inequality, contracted against the positive weights, is
\[
 EX_i^2X_j^2\le1+2\rho_{ij}^2.
\]
Thus \(\operatorname{Cov}(Q_{ii},Q_{jj})\le2\rho_{ij}^2\).

Opening an edge either leaves a cluster partition unchanged or merges two clusters. The merge increases each \(Q_{ii}\) by twice a product of nonnegative masses. Hence \(Q_{ii}\) and \(Q_{jj}\) are increasing functions of the ordinary FK edge configuration. Its \(q=2\) association supplies the separate lower bound. The resulting stronger diagonal estimate is
\[
 \boxed{0\le\operatorname{Cov}(Q_{ii},Q_{jj})\le2\rho_{ij}^2.}
\]
No association claim for a signed source is used.

Subtracting the three unconditional pairings in the same conditional fourth expansion gives
\[
 \kappa_4(X_i,X_i,X_j,X_j)
 =\operatorname{Cov}(Q_{ii},Q_{jj})
   +2\operatorname{Var}(Q_{ij})-2ET_{iijj}\le0.
\]
The separate nonnegative diagonal covariance now permits
\(\operatorname{Var}(Q_{ij})\le ET_{iijj}\).
To control this tensor, the all-four-on-one-cluster term is a nonnegative sub-sum of \(E_\epsilon X_i^3X_j\). Consequently
\[
 E\sum_CU_{iC}^3U_{jC}\le EX_i^3X_j\le3\rho_{ij},
\]
and the same holds after exchanging \(i,j\). Cauchy–Schwarz on the FK measure times cluster counting measure gives
\[
 ET_{iijj}\le3\rho_{ij},\qquad
 EQ_{ij}^2\le\rho_{ij}^2+3\rho_{ij}.
\]
All repeated source labels and overlapping source supports are covered by these contracted finite identities. The proof never divides by a possibly zero spin correlation.

Finally \(Q_{ii}=E_\epsilon X_i^2\), so conditional Jensen and the one-source fourth bound give
\(EQ_{ii}^2\le EX_i^4\le3\), and \(\operatorname{Var}Q_{ii}\le2\). These inputs agree with the claimed finite formulas.

## 2. Trace event, eigenvalue count and approximation class

Let \(B=\sum_{i<j}\rho_{ij}\le m/8\). Using \(\rho_{ij}^2\le\rho_{ij}\), the previous inequalities yield exactly
\[
 E\operatorname{tr}Q=m,\qquad
 \operatorname{Var}(\operatorname{tr}Q)
 \le2m+4\sum_{i<j}\rho_{ij}^2\le\tfrac52m,
\]
and
\[
 E\operatorname{tr}(Q^2)
 \le3m+2\sum_{i<j}\rho_{ij}^2+6B\le4m.
\]
Chebyshev gives \(P(\operatorname{tr}Q<m/2)\le10/m\); Markov gives \(P(\operatorname{tr}(Q^2)>32m)\le1/8\). For \(m\ge80\), their common complementary event has probability at least \(3/4\).

On that event, the eigenvalues below \(1/4\) have total mass at most \(m/4\). The others therefore carry at least \(m/4\). Cauchy–Schwarz and \(\sum_j\lambda_j^2\le32m\) imply that their number is at least \(m/512\). This real inequality is consistent with the later integer use of \(\lfloor m/512\rfloor\); it does not assert a fractional count.

For each integer \(k\ge0\),
\[
 \sum_{j>k}\lambda_j
 \ge \operatorname{tr}Q-\sqrt{k\operatorname{tr}(Q^2)}
 \ge m/2-\sqrt{32km}.
\]
It is at least \(m/4\) if \(k\le m/512\). All constants \(80,32,512\) were recomputed directly.

The compression statement uses a geometry-measurable Hilbert–Schmidt map \(M\) from the countable color coordinates into \(\mathbb R^m\), with rank at most \(k\). Conditional on the geometry, the colors are still independent and fair, and
\[
 E_\epsilon\|U\epsilon-M\epsilon\|^2=\|U-M\|_{\rm HS}^2.
\]
If \(P\) projects onto the range of \(M\), then
\(\|U-M\|_{\rm HS}^2\ge\|(1-P)U\|_{\rm HS}^2\).
The latter is \(\operatorname{tr}((1-P)Q)\), at least the sum of the eigenvalues after the first \(k\). This projection argument proves the stated approximation bound also for infinitely many color columns. It requires no finite-rank assumption about \(EQ\).

Thus the conditional error is at least \(m/4\) on the same event, and its unconditional expectation is at least \(3m/16\). The error may be infinite, in which case the inequality remains true. Random coefficients must be chosen from geometry before sampling colors. A nonlinear or color-dependent encoding is not covered. Retaining one scalar linear observable exactly as one factor remains possible; the theorem is about a simultaneous vector.

## 3. Original-model realization at every real width

The spatial input is the already reviewed own CC13:
\[
 \rho_n(z)\le C_0/L\quad
 (n\ge1\text{ real},\ \|z\|_\infty\ge Ln,\ L\ge12).
\]
It concerns translates by actual integer lattice vectors of the same variance-normalized positive Gaussian source in the prescribed infinite critical free state. No hypothetical critical exponent or finite-box equality of translated variances is used.

The manuscript chooses \(m=\ell^3\), \(\ell\ge5\), \(D=d_0\ell^2\) with \(d_0\ge\max(12,52C_0)\), and the smallest dyadic integer
\[
 M\ge4\sqrt3\,\ell(D+1).
\]
Therefore \(M<8\sqrt3\,\ell(D+1)\le A m\) for one fixed \(A\). Every real \(N\ge A m\) gives a real \(n=N/M\ge1\). With \(q=\lceil Dn\rceil\), the chosen centers are integer vectors, so translation invariance gives exact equal probe variances at that same real \(n\).

Two centers indexed by grid points \(i,j\) are at least \(Dn\|i-j\|_\infty\) apart. The full cubic shell at radius \(h\) has \(24h^2+2\) points; summing its reciprocal radius up to \(\ell-1\) gives at most \(13\ell^2\). It follows that
\[
 \sum_{i<j}\rho_{ij}
 \le\frac{13C_0}{2d_0}m\le m/8.
\]
This uses the row sum and then divides by two; no extra factor of \(m\) is lost.

The center norm is at most \((\sqrt3/2)\ell(D+1)n\le N/8\). Completing the square in the ratio of Gaussians gives the pointwise envelope
\[
 e^{-\|x-z\|^2/(2n^2)}
 \le\exp\!\left(\frac{\|z\|^2}{2(N^2-n^2)}\right)
             e^{-\|x\|^2/(2N^2)}
 \le e^{1/6}e^{-\|x\|^2/(2N^2)}.
\]
The dyadic susceptibility comparison retained from CC, together with \(V_s\asymp s^3\Xi(s)\), yields \(V_N/V_n\le CM^6\). The normalized sum of the \(m\) probes consequently lies below \(K_m a_N\) with \(K_m\le CmM^3\le Cm^4\). This deliberately coarse comparison is sufficient; no optimized exponent is claimed.

The grid parameters and widths of these auxiliary probes may depend on \(m,N\). Their integer rounding can jump as the real scale changes. This is harmless for a uniform inequality at every real scale. It is not a convergence theorem for one scale-independent family of test functions. The finite spectral theorem applies in any finite model satisfying its actual covariance assumptions; this Gaussian realization is proved only in the original infinite state.

## 4. Exterior energy and the infinite-state passage

For finitely many physical columns, Cauchy–Binet gives
\[
 e_s(\lambda_1,\ldots,\lambda_m)
 =\sum_{|I|=s}\sum_{C_1<\cdots<C_s}
          \det(U_{i,C_j})_{i\in I}^{\,2}.
\]
The positive eigenvalue count therefore bounds this collective energy below by
\(4^{-s}\binom{\lfloor m/512\rfloor}{s}\)
on the spectral event, for each integer \(1\le s\le\lfloor m/512\rfloor\). Multiplication by the event probability gives the expectation bound. Empty ranges for small \(m\) are not converted into a nonzero exterior assertion.

For countably many columns, \(U\) is Hilbert–Schmidt because its squared norm is \(\operatorname{tr}Q<\infty\). Truncation of a fixed enumeration of columns gives entrywise and trace convergence of the Gram matrices. Their finite-dimensional elementary symmetric functions converge by continuity. The sums of squared minors increase to the full sum, proving the same identity without a cancellation or conditional-convergence issue.

The required moments are finite: conditional Jensen bounds \(E(\operatorname{tr}Q)^s\) by \(E(\sum_iX_i^2)^s\), and the finite number of positive-source Ising moments is bounded by the usual Gaussian pairing inequality. The result bounds a sum over cluster tuples; it does not designate one tuple or prove one cluster mass is macroscopic.

The prescribed infinite FK–spin coupling and its fair colors are the already established CC interface. For each fixed Gaussian source, the coefficients are in \(\ell^1\). Truncating the source gives deterministic bounds on the omitted cluster masses and on every entry of \(Q\). The finite inequalities pass first through genuine free boxes and source truncations, using the induced finite-support partition and spin-moment limits, and then through the fixed \(\ell^1\) source. The subsequent probability event is derived afresh from the limiting moment inequalities. There is no inference that probabilities of arbitrary spectral boundary events automatically converge, and no use of whole-cluster confinement.

## 5. Spatial averaging and exact excluded shortcuts

The new diagonal covariance estimate and CC13 imply
\[
 0\le\operatorname{Cov}(Q_n(z),Q_n(z'))
 \le C\min\{1,n^2/\|z-z'\|_\infty^2\}.
\]
In a cube of radius \(R\ge n\ge1\), the sum over displacements of size at most \(n\) is \(O(n^3)\). The remaining shells contribute \(O(n^2R)\). Dividing the double sum by the square of the number of sites yields \(O(n^2/R^2)\), and hence the stated \(L^2\) error \(Cn/R\). Integer rounding of real \(R,n\) changes only fixed constants.

This averages **local conditional variances**. It is not the conditional variance of one width-\(R\) source, which also contains cross terms between distant subregions.

If \(\|Q_i-Z\|_2\le\epsilon\), write \(Z=Q_i+e_i\). Expanding \(\operatorname{Cov}(Q_1+e_1,Q_2+e_2)\), using \(\operatorname{Var}Q_i\le2\) and centered-error norms at most \(\epsilon\), gives
\[
 \operatorname{Var}Z\le2\rho_{12}^2+2\sqrt2\,\epsilon+\epsilon^2.
\]
No assumption on \(EZ\) is missing. When two probes separate by arbitrarily many widths and both approximation errors vanish, a common nonconstant global variance factor is excluded. A spatially varying random covariance field can still pass this test.

The two-spin failures were reconstructed directly. With edge-open indicator \(I\) of mean \(t\),
\[
 Q=\begin{pmatrix}1&I\\ I&1\end{pmatrix},\qquad
 E\det Q=1-t<1-t^2=\det EQ\quad(0<t<1).
\]
Thus an averaged determinant cannot substitute for conditional rank. The two signed sources \(\sigma_1+\sigma_2\) and \(\sigma_1-\sigma_2\) have raw conditional variances \(2(1+I)\) and \(2(1-I)\); their covariance is \(-4t(1-t)\). Dividing by their true variances \(2(1+t)\) and \(2(1-t)\) gives \(-t/(1+t)\), proving why the positive-source association hypothesis cannot be removed. Signed linear combinations of an already constructed positive-probe Gram matrix are a different, permitted operation.

## 7. Source and verification scope

The complete mandatory repository guide and own three input documents were read in this batch; AGENTS2 was not read. The existing own CC and CF manuscripts and their nonauthor reviews were fully read and approved in batch 005. Their exact identities remain unchanged at the present intake commit `4c5ab3950fe35f0e3679c61fe2e936183966ab2c`:

| Existing interface | Git blob |
|---|---|
| work/cluster-compensation.md | 533f069123e2a9672cab88ee6a677559beac9a84 |
| msg/cluster-compensation-review.md | 5bb1cd5a6d5668310eca997a2fb61020277fc467 |
| work/cluster-flow.md | 3bbcf2a7fa8a0cf0cc532bb0f3aebc57521ad987 |
| msg/cluster-flow-review.md | 9c034958ac83ab0abe693ec0f72c5afab22b245f |

This review checks the new use of those interfaces. It does not claim another fresh review of the entire original infrared or critical-continuity papers. The approved primary-source normalization corrections and limit order in CC remain in force.

Root newly read the **complete** peer Ising 3.3.9 `work/cluster-tensor.md` (CT1–CT33), blob `c46394a5e6eb8caabb447512cee2a50e268081a2`, and the complete actual `msg/review-cluster-tensor.md`, blob `43cb141d008a1136d9d5c395686164e2a894ff88`, at the same intake commit. The retrieval was completed in bounded parts after an initially overlong combined output truncated the tail; the final missing tail and whole review were explicitly read. The mixed-color tensor formulas CT27–CT28 were independently reconstructed above. The packed-grid idea and the already published polynomial physical-column theorem retain their peer attribution. CT1 and its finite-boundary ancestry are not premises of the new SC spectral theorem; no fresh full audit of that ancestry is claimed. The peer review certifies CT1–CT32, not the separate CT33 ancestry.

The primary Fortuin–Kasteleyn–Ginibre paper, *Correlation Inequalities on Some Partially Ordered Sets*, Commun. Math. Phys. 22 (1971), DOI [10.1007/BF01651330](https://doi.org/10.1007/BF01651330), was opened directly. Its Proposition 1 and complete proof on pp. 91–93, and its random-cluster specialization on pp. 100–102, were read. The latter uses the component-count supermodularity, an edge-product factor and \(q\ge1\); at \(q=2\), \(p_e=1-e^{-2J_e}\), it is exactly the physical law used here. [Primary PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). Root retrieval: `turn197view0` together with its preceding open. Only the finite FK association is being imported.

The complete checker was statically inspected. It enumerates the six-cycle spin and FK laws at the two stated rational values \(\tanh J=1/7,2/5\), with six cyclic positive probes. The FK conversion \(p=2t/(1+t)\), all component masses, common raw variance normalization, determinant elimination, conditional fourth identities and trace formulas match the analytic definitions. Its single author-run output records 128 spin atoms, 128 edge configurations, 72 pair bounds, 72 conditional fourth identities, 512 Cauchy–Binet identities and 6 trace bounds, followed by 3 exact edge-failure checks, all with `fractions.Fraction`. The reviewer did not rerun this or any old checker. No numerical critical coupling, critical asymptotic or spectral-event probability was tested by that program.

## 8. Adoptable conclusion and remaining task

SC1–SC37 can be adopted with their stated hypotheses. The genuinely new original-model content is the diagonal square-correlation restriction, a positive-probability conditional spatial spectrum with a geometry-adaptive linear approximation lower bound, collective exterior energy, and quantitative spatial averaging of local conditional variance.

The fourth-order one-source balance
\[
 D_N=2E S_{4,N}-3\operatorname{Var}S_{2,N}
\]
still lacks a uniform strict relative margin. The spectral event and the exterior-energy lower bound do not decide that balance. No fixed pure-power normalization, full real-mesh field convergence, non-Gaussianity, OS/clustering for the original limit, smooth continuum kernels or Möbius covariance is proved by this PASS. Future work needs new evidence about the spatially varying fourth-order compensation, rather than another repetition of the stopped physical-column tail theorem.
