# Independent review of the cluster flow

**Unit:** Ising 3.3.7, batch 004.  
**Reviewer:** spectral_bridge.  
**Date:** 2026-10-08 UTC.  
**Verdict:** **PASS** for CF1–CF28 in the frozen manuscript below, after correction of the missing plus sign in CF22. The optional positive-density application passes as an application of the stated scale-density input; the separate full review of that input remains distinct.

## Reviewed artifact

| Artifact | SHA-256 |
| --- | --- |
| `work/cluster-flow.md` | `92f41f134ad944beadc26ee00dd306d8a802365d8dab28342879bd23e771a708` |
| `check/cluster_flow.py` | `76b270f60ef8f4946eac473263fa0c1cf1d259b558143a1efc8c80507b0ad394` |
| `check/cluster_flow.json` | `633631f20ccfdbc0cd50468c1b5127df5ec00cdd207898a5955ac82addfada40` |
| Optional application input `work/scale-density.md` | `09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1` |

The reviewer read the entire mathematical manuscript, the entire checker and saved output, and the handoff. The manuscript's adopted ordinary-FK definitions agree with the retained `cluster-stein.md` conventions. The source-state identification and positive-source Lee-Yang moment bounds were previously reviewed and were not re-audited without a new concern.

## 1. Conditional observation and the repeated-label Wick bound

For a finite symmetric entrywise nonnegative `A`, the observable
`U=E[σᵀ A σ | ω]` has variance at most that of the spin quadratic form. This first contraction does not require `A` to be positive semidefinite. In applying the four-spin Wick inequality term by term, what is required is `A_xy A_zt≥0`; that follows from the assumed nonnegative source and pair mask. The proof retains this distinction.

The reviewer separately checked all repeated-label cases of the four-cumulant. Patterns `4`, `31`, `22`, and `211` give respectively
\[
 -2,\quad -2G_{xy},\quad -2G_{xy}^2,\quad -2G_{xy}G_{xz}.
\]
Thus repeated marks and diagonal entries in the mask do not leave a gap. For distinct labels the required sign follows from finite-current switching: under the four-source plus sourceless-current sum, the three pairing indicators add to one plus twice the all-four-connected indicator. The reviewer independently retrieved Aizenman–Duminil-Copin, [arXiv:1912.07973](https://arxiv.org/pdf/1912.07973), identified the PDF as v4, and read Section 3.1–3.2 around equations (3.6)–(3.11). Equation (3.6) is the finite switching identity; the displayed (3.11) uses infinite-volume notation, and its finite counterpart follows directly from (3.6). Only the dimension-independent finite identity and its spin-moment limit are needed here. No four-dimensional estimate or current monotonicity assertion was imported.

Symmetry of `A` and `G` identifies each of the two Wick contractions with `Tr(AGAG)`. This establishes CF6–CF7, including the factor two. The alternate conditional-sign event argument is also valid for repeated formal labels.

For the infinite prescribed state, a finite compression of the covariance matrix is understood as the covariance of the original state restricted to those indices; it need not be the free Ising covariance of the compressed graph. Fixed finite collections obey the Wick inequality by finite-volume spin-moment convergence. The retained infinite Edwards–Sokal coupling supplies conditional fair colors. Positive fixed `ℓ¹` source truncation then converges uniformly, and the nonnegative four-index upper bound passes monotonically. This order of limits is sound.

## 2. Gaussian operator estimate

The positions of the square roots in CF10–CF12 are correct. Put `W=diag(w_N)`,
\[
 C=W^{1/2}GW^{1/2},\qquad B=W^{1/2}KW^{1/2},
 \qquad A=V_N^{-1}WKW.
\]
In finite compression, cyclic trace expansion gives
\[
 \operatorname{Tr}(AGAG)
 =V_N^{-2}\operatorname{Tr}(BCBC)
 =V_N^{-2}\|C^{1/2}BC^{1/2}\|_{\rm HS}^2.
\]
The final identity uses `C≥0` and `B=B*`; it does not require `B≥0`. The Hilbert–Schmidt ideal inequality then gives the square of `||C||` multiplying `||B||_HS²`, as stated.

To bound `C`, the discrete Gaussian `q_N=√w_N` has nonnegative Fourier transform by the displayed Poisson formula. Multiplying the positive Herglotz measure of `G` by that Fourier transform makes `G*q_N` positive definite. Therefore its absolute value is bounded by its value at zero, namely `Xi(N)`. Its direct convolution expression is also nonnegative. Each row sum of `C` is `q_N(x)(G*q_N)(x)≤Xi(N)`; symmetry supplies the column bound. The Schur argument never assumes that the unweighted covariance convolution is bounded on `ℓ²`.

For the short-pair mask, Cauchy-Schwarz for each translate gives
`||B||_HS²≤v_r sum w_N²`. The lower bound
`V_N≥e^(−3)N³ Xi(N)` and upper bound
`sum w_N²≤(1+sqrt(pi))³N³` follow from the stated Gaussian sums at all real `N≥1`. Combining them cancels both susceptibility factors, yielding CF13 with its printed constant. The same estimate for a deterministic symmetric sparse mask follows from
`2w_xw_y≤w_x²+w_y²` and the row/column count. The qualification about an independently randomized mask is appropriate.

## 3. Centered long-pair and small-cluster control

CF14 follows from conditional Jensen applied to `E[Y_N²|ω]=S2`, and the positive-source fourth-moment bound. Thus `Var S2≤2`.

Writing `L=S2−U`, the variance difference is bounded by
`Var U+2sqrt(2 Var U)`. The centered random variables differ exactly by `U−EU`, so CF15–CF16 follow. These statements only use concentration of `U`; they do not assume `EU→0`. This is sufficient to localize the fluctuating part of the variance cost to long source pairs at every real scale.

For small clusters, the pointwise domination `0≤A_r≤U` is valid because all pairs within a cluster of diameter at most `r` are included in the short-pair statistic. Also `T_r≤A_r²`. With `q²=EU²`, these imply
`||A_r||₂≤q`, `ET_r≤q²`, and
\[
 |\operatorname{Var}S_2-\operatorname{Var}B_r|
 \le2\sqrt2\,q+q^2.
\]
The fourth-deficit error is accordingly at most `6sqrt(2)q+5q²`; the coefficients in CF18 are correct. No sign of the small/large covariance is needed.

Conditional independent colors give both statements in CF19. The large-cluster field has variance `1−EA_r`, and its fourth moment is `3EB_r²−2EQ_r`, which proves CF20 after variance normalization. If `q≤1/2`, its normalization denominator stays bounded below by `1/4`; the claimed `O(q)` comparison follows using `0≤D_N≤2`. No preservation of the Ising or Lee-Yang class under deleting clusters is assumed.

## 4. Correction and optional scale-set application

The initially inspected CF22 omitted the plus sign between its two terms. The reviewer notified the author, who repaired it before the above freeze. The corrected estimate is
\[
 q_{N,r}\le\chi_{\lfloor r\rfloor}\sum_xa_N(x)^2+C(r/N)^{3/2}.
\]
It follows from `q=sqrt(m²+Var U)≤m+sqrt(Var U)` and CF21. The omission was in the displayed conclusion, and the now-frozen argument is consistent.

The application to `scale-density.md` needs only SD11, SD14, and SD20:
\[
 \chi_{\lfloor r\rfloor}\sum a_N^2
 \le C\frac{\Xi(r)}{\Xi(N)}
 \le C_\eta(r/N)^\eta
 \quad(N\in\mathcal E_\eta,\ 1\le r\le N).
\]
The reviewer checked this combination and the definitions/normalization in those displayed estimates. Since `0<eta<1<3/2`, the additional `O((r/N)^(3/2))` error is absorbed into `O((r/N)^eta)`. CF18 then has the stated error on that set. The positive-density theorem itself has a separate independent review; this review does not substitute for it. CF4–CF16 are entirely independent of the scale-set theorem.

## 5. Bridge identity and tree obstruction

For the single bridge, the disconnected zero-field law has density multiplier `1+t σ_u σ_v`. Expansion gives variance `V_X+V_Y+2t m_Xm_Y` and fourth moment
\[
 EX^4+EY^4+6V_XV_Y
 +4t\{m_YE[X^3\sigma_u]+m_XE[Y^3\sigma_v]\}.
\]
Subtracting from three times the new squared variance reproduces CF25, including the positive `12t²m_X²m_Y²` term. Nonnegative source coefficients and the mixed Wick inequality give `m_X,m_Y,h_X,h_Y≥0`. The statement concerns a raw deficit for a bridge between previously disconnected systems; it does not give monotonicity for arbitrary added edges or for variance-normalized deficits.

The tree spin recursion conditions on the root sign. Each child subtree contributes odd moments multiplied by `t` and unchanged even moments, and the two child variables are conditionally independent. The binomial formulas CF27 therefore hold. For ordinary tree FK, the edge probabilities reduce to independent Bernoulli `t`; every positive moment of a root-cluster leaf count is multiplied by `t` when its connecting edge is required open. CF28 removes the two open child root-cluster fourth masses and replaces them by the merged one. Closed child root clusters remain in the total. These are the correct recursions, including the depth-zero initialization.

The exact depth-four ratio in CF26 is recorded by the rational checker after an independent depth-two enumeration calibration. Its strict inequality refutes the proposed constant-one comparison on that finite homogeneous degree-three tree. The manuscript correctly does not identify the tree with the prescribed infinite cubic critical system and does not claim to refute all possible positive tree comparison constants.

## 6. Checker and remaining boundary

The checker was read in full. Its original spin weights `prod(1+theta σ_iσ_j)` and ordinary FK weights `2^(number of clusters) prod_open(2theta) prod_closed(1−theta)` are correctly normalized and correspond to the same couplings. The reweighted trace calculation uses rational square roots of its chosen window weights; it tests the matrix placement, not an approximation to the separate Gaussian Fourier proof. Its nonzero symmetric zero-diagonal adjacency masks are spectrally indefinite.

The saved result is PASS and reports 208 main spin atoms, 200 main FK atoms, 101 pair checks, 18 masks, and six small-cluster cases. It additionally reports nine depth-two tree moment checks and a separate single-bridge check. The finite masks use their declared finite graph distance, not the `ℓ∞` metric of the infinite theorem; their purpose is the finite quadratic identity and small-cluster inclusion. The all-scale lattice Fourier estimate and infinite-state passage are supplied by the proof, not those calculations. The reviewer did not rerun the already successful enumeration because no numerical discrepancy or executable defect remained to resolve.

No mathematical defect remains in the reviewed scope. CF4 is a substantive original-source concentration estimate. It does not prove a positive macroscopic fourth-deficit gap: both the large-cluster fourth mass and its variance compensation remain. The ordinary FK configuration law is not identified with the heat-bath endpoint law merely because their ordered source-mark marginals agree. Fixed-power normalization, full-mesh field convergence, the OS package, and complete Möbius covariance remain outside the proved result.

## 7. Final status update

After this review, the author replaced only the final manuscript paragraph, recording the completed PASS and adding the two review links. The final manuscript SHA-256 is `770364f508f81cadcc279067adcc7be0f45586884cf8a224fea912089c0c363b`. The mathematical freeze reviewed above remains `92f41f134ad944beadc26ee00dd306d8a802365d8dab28342879bd23e771a708`.

The reviewer verified this was the sole difference by replacing the final status paragraph with its previous text and recovering the exact mathematical-freeze hash. No mathematical or executable change occurred, so the PASS extends to the final manuscript without another proof audit or enumeration. The checker and saved-output hashes are unchanged.
