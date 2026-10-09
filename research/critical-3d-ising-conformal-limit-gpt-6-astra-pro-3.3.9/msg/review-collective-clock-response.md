# Review of collective clock response

Unit: Ising 3.3.9. Batch 09. Reviewer: root. Date: 2026-10-09.

Decision: **PASS for CCR1–CCR15 and the stated source-scale consequences.**

## Frozen manuscript

Root read the complete manuscript, reconstructed all its mathematical arguments, and checked the final source-scope edit:
[collective-clock-response.md](../work/collective-clock-response.md).

- 27,782 bytes; 369 LF.
- SHA-256: b2b222a36d7e61dab2ed87d708f95ca14ba74153f1b0eedb69e2818f31ec0132.
- Git blob: 5eedf3a01c38ba8874eb444f7c01d0ac08c59212.

The author is multi_terminal. Root is the designated nonauthor reviewer. cycle_scale also read and independently reconstructed the scale section, but that reading is not used as the required independent review: its parallel branch had already found a weaker cactus estimate. No root proof contribution was supplied to the author before this review.

## Finite response

1. A branch attached through one binary root has equal zero-field conditional partition functions for its two root signs. Thus the core retains its own actual free marginal and the branches are conditionally independent. Splitting the pinned branch log MGF into its even and odd parts gives CCR1, including the even normalizing factor and the nonlinear core field.

2. Pinning a root induces nonnegative finite neighboring fields, so the reused finite pair-Ising GHS input gives the required negative third cumulant even with arbitrary internal cycles. The root source is assigned once to the core. Expanding the odd field as \(ha-h^3b/6\) gives cross coefficient \(-b\cdot Ga/6\) at order h⁴. Hence \(D_H=D_\Gamma(a)+4b\cdot F-C_4\) has the correct coefficient and sign. The branch fourth cumulant C₄ is not assumed nonpositive.

3. Only core couplings vary. Therefore a,b,C₂,C₄ are fixed, and differentiating CCR3 gives CCR4 exactly. The correction is a covariance of two spin products with nonnegative source coefficients, so GKS gives its sign. The constant C₄ cancels in the difference. This does not license dropping it from the absolute fourth defect.

4. For a branch joined through one bridge of transmission t, the pinned external-root density on its free component is exactly \(1+t\sigma_u\). Its first three moments give
\[
 -\kappa_3^+(M)=tD_u-2t^3F^3
 =2t(1-t^2)F^3+tX,\qquad
 X=-\kappa_{3\,|\,\sigma_u=+1}(M)\ge0.
\]
A source at u becomes a constant after pinning and presents no repeated-index exception. The finite lower certificate Q and the remaining pinned term in CCR6 follow without using a mixed sixth-cumulant sign.

5. The leaf example was checked analytically. Increasing the other core-edge transmission by s makes the response change sβ, so the branch correction is precisely \(8st(1-t^2)\alpha^3\beta\). This checks the retained cubic effective field term without numerical enumeration.

## Original normalization

The already reviewed whole-space source potential supplies \(F_j\le C_f\chi_n\) at every branch endpoint. The exact core source allocation gives
\[
 \sum_jt_jF_j\Delta F(r_j)
 \le a\cdot\Delta F=\Delta V_H\le V_N.
\]
Thus \(Q_H/V_N^2\le C_f\chi_n/N^3\le C_f/N\). This is an upper bound only for the independently paid cubic-GHS certificate. The complete branch correction and the original fourth defect are not upper-bounded by that argument.

CCR9 is a legitimate sufficient input: the displayed pinned curvature belongs to a specified physical positive-pinned finite law, its source is unchanged while the core changes, and all weights are specified two-point responses. The original fourth-kernel/source order and fixed-source free exhaustion give \(K_N\ge\mathcal A_N\). Its positive uniform lower bound is still absent. The manuscript correctly distinguishes this target from the old tautological whole-clock telescoping sum.

## Graph scale

The two-point block factorization was reconstructed from conditional independence at each articulation and equal partition sums for its two signs. Off-route branches contribute constants. The successive internal block distances add to the full graph distance; an external shortcut between two vertices of one block would contradict the block-cut decomposition.

On one cycle the exact two-point function is \((A+B)/(1+AB)\). If the shorter distance is ℓ, each transmission product is at most \(t^\ell\), giving
\[
 G\le 2t^\ell/(1+t^{2\ell})
 =\operatorname{sech}(\ell|\log t|)
 \le[\operatorname{sech}|\log t|]^\ell.
\]
The last inequality is convexity of log cosh. Multiplication over blocks gives CCR10. Its ambient three-dimensional row sum is exactly
\[
 ((1+\rho)/(1-\rho))^3=e^{12\beta_c},
 \qquad \rho=\tanh(2\beta_c).
\]
No numerical estimate of βc, or hypothesis \(2\tanh\beta_c<1\), is needed. Isolated vertices, zero couplings removed before classification, different components, and the diagonal are all included.

For arbitrary blocks of rank at most R, the already credited cycle-space bound \(2^Rt^d\) is paired with the strict finite-energy bound \(\tanh(6\beta_c)\). Root checked both ranges of the minimum bound and the R=0 case. Exact block factorization then yields a row sum at most \(C_{\beta_c}(R+1)^3\), uniformly over the total number of blocks. The variance bound and \(0\le D_H\le2V_H^2\) give CCR15.

The maximum block rank condition is global. It does not prove that the rank is source-local, and a large remote block need not preserve any source variance. Nor is growing block rank sufficient. These distinctions are correctly retained alongside the earlier, different, source-local total-rank condition.

## Peer source and correction

Root independently read the complete 3.3.5 cactus source reduction at intake commit 96ba7624f113684ccb593facf70e3261f019304d, blob 5fc30b31bf8891e5d46d31cc6d03dfef65c094da. Its theorem concerns an observed-subtree posterior tensor budget under a at-most-three-port condition; it supplies no original cubic source-variance scale bound used here. Its unreviewed TP/UR ancestry is not adopted. One source paragraph was clarified to distinguish the author's metadata-only intake from root's later complete reading. No mathematical amendment was required.

The 3.3.6 cycle compensation manuscript was completely read by the author and is recorded as motivation, not as a proof of its still-open cycle inequality or of CCR9. The actual proof here uses finite conditional MGFs and the already established FT/GHS/source-scale interfaces with attribution.

## Verification cost and target boundary

All checks were analytic. The old exact many-bridge counterexamples and old programs were not rerun. A byte identity check confirms the reviewed final manuscript. No general multiple-terminal branch reduction or unproved normalization estimate was inserted. The original positive critical amplitude and the complete conformal scaling-limit target remain open.

