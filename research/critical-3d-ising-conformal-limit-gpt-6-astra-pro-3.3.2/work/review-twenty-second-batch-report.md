# Review of the twenty-second batch report and handoff scope

Unit **Ising 3.3.2**, 2026-10-07 UTC. Published starting point: 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a.

**Verdict:** the frozen root report and five new overview sections accurately preserve the proved constants, normalization, actual record laws, source attributions and remaining original-target gaps. No mathematical or scope repair is requested at the hashes below.

This reviewer did not author the root report or the bulk observation manuscript and checked those independently. This reviewer **did author the macroscopic-spread manuscript**. Its comparison with the summaries below is an author scope check, not another independent mathematical review of MS. The complete non-author mathematical review of MS is the separately bound review by early_unit_audit. These roles are not interchangeable.

## 1. Exact files and actual reading

| File | Bytes | SHA256 |
|---|---:|---|
| work/review-twenty-second-batch-root.md | 17672 | 956cf2178397ee750b076db8bfe17c74e28e5a7b086d06a0c2dbacdededfdb19 |
| README.md | 93903 | 76085ce8e00f192fa43084b155bd3fe0d105a2f253f5b8df399fe71c1c01baad |
| ENTRY.md | 10500 | d31b3b1ada3b1dfc9c2385913a68e6fa686400b15a00a0c8545bd2a6acd2ef2b |
| output/status.md | 186303 | 3b0bd9620c583fc44a4ea6e49be1596281995f8b4d20f034189bc5112a92e76f |
| work/source-audit.md | 104006 | fda70f5d1e9fc18702fbb6ab58d5481e32a92683360e6d6e37fca81d6b7f7f4d |
| checks/README.md | 24695 | dce7230d2dd7ef998c43777c0d847ce0e30a1ad3c5c1be562da92423b7ff1149 |
| work/bulk-gaussian-reveal-calibration.md | 24237 | 4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef |
| work/review-bulk-gaussian-reveal-calibration.md | 15229 | 9e4a84c29a0d6adc8c3877e471ef39d59262632a81e17e4a16fd995ff3beb8ad |
| work/normalized-fourth-macroscopic-spread.md | 15413 | f047ea493edce954fb42ea079de8446dd004d58236955dd31993ae8931809f1c |
| work/review-normalized-fourth-macroscopic-spread.md | 12960 | 09fc13690b69d0ffc0197bd5dcebaafabd4adfd53ffab986164e4871c1063204 |

The root report, both final main proofs and both final review texts were read completely. The root table's four rows agree with the actual bytes of the two proofs and their two reviews. The five overview readings cover their entire new batch-22 sections: README's latest batch, ENTRY's current continuation, status B22.1–B22.6 and its continuation paragraphs, source-audit's twenty-second-batch section, and checks/README's twenty-second-batch section. The target and adjacent historical boundaries were checked for consistency.

Whole-file hashes also cover retained historical text. They do **not** mean that the entire long historical README, status, source-audit or checks history was newly reread. The root's preservation and publication procedures remain separate metadata checks. This reviewer did not recreate a remote candidate tree or certify a publication that had not yet occurred.

The bulk antecedent search is accurately described as the author's bounded read of four likely related manuscripts. This review does not turn that search into a full audit or a priority claim. Its general Gaussian cubic algebra and random-mask inverse remain credited peer inputs; the conditional-noise polynomials remain the unchanged, previously checked AL identities.

## 2. Bulk normalization, exact resolvent and the amplitude

The summaries consistently retain the complete original Gaussian magnetic weight and its original infinite-state variance. The operator normalizer is \(F_N(0)\), not a replacement magnetic variance or a new standardized source. From
\[
w_N(x)\lambda_N\le F_N(x)\le\lambda_N
\]
one obtains \(\lambda_NW_{2,N}\le V_N\le\lambda_NW_N\). Thus \(n_N,\nu_N,r_N\) have the required fixed two-sided bounds, and \(T_\Lambda(1)=\sqrt{\nu_N}X_\Lambda\) holds exactly even in a source-cutoff free box.

The weighted covariance operator is positive and self-adjoint, with nonnegative row sums at most one. The Hilbert contraction follows by weighted Schur; the separate supremum contraction justifies the alternating Neumann series. No positivity of the resolvent coefficients is asserted.

The coefficient envelope is exactly
\[
|\operatorname{coeff}_x T(g_\alpha)|
\le(1-\alpha)^{-1}\operatorname{coeff}_x X.
\]
It controls the absolute mixed fourth cumulant because the original four-defect tensor is nonnegative entrywise, including repeated labels. The observed constant direction is exactly proportional to \(X\), so the mixed amplitude is \(\nu_N^{3/2}B_\Lambda\). The residual \(b_\alpha\) lies in magnitude between one half and three halves of that amplitude for \(0<\alpha\le1/3\). This removes the independent mixed-source lower-bound premise; it does not establish a lower bound on \(B_N\).

The complete Gaussian linear predictor is the exact resolvent. Its score with the normal-ordered cubic therefore has gain \(b_\alpha^2/S_\alpha\), without the old truncation loss. The cubic is not assumed orthogonal to the full linear space. Its residual score is computed against \(X-L^G\). The variance formula retains all four Gaussian-noise degrees and gives
\[
S_\alpha=6n_\Lambda^3\alpha^{-3}(1+O(\alpha)),
\qquad k_\alpha=O(\alpha^3B_\Lambda).
\]
The reported strict positive gain comparable to \(\alpha^3B_\Lambda^2\) is consequently correct as a finite-scale fact. Neither the main proof nor the overviews promote it to a positive all-scale amplitude.

## 3. Complete reveal baseline and its absolute error

For precision \(t_x=\alpha w_x/\lambda_N\) and reveal probability \(t_x/(1+t_x)\), the first two conditional moments match exactly. Each realized mask retains its own covariance inverse. The finite-energy bound and the peer residual identity compare the entire mask-dependent linear class, not only deterministic-coefficient trials.

The bulk square sum is \(O(N)\), uniformly in its center. The near portion is the three-dimensional infrared square shell sum; on the far portion the square is \(O(N^{-2})\) and the whole Gaussian mass is \(O(N^3)\). Multiplying by \(\alpha/\lambda_N\) and retaining \(Q^G\le\alpha\) gives
\[
0\le Q^R-Q^G\le C\alpha^2\varepsilon_N,
\qquad \varepsilon_N=N/\lambda_N.
\]
There is no planar logarithm or selected-scale condition in this particular estimate.

The conditional third and fifth Bernoulli cumulants keep their remaining spin factor. Recomputing their volume normalization gives \(d_N^\ell\alpha^{-2\ell}T(\cdots)\) at order \(2\ell+1\), where here \(d_N=\lambda_N/N^3\). The sixth-moment difference retains \(10\kappa_3^2\), the signal correlations and the fourth-moment normal-ordering correction. This observation \(d_N\) is distinct from MS's signed-gradient response, as the root report and status explicitly state.

Retaining \(k_\alpha=O(\alpha^3B_\Lambda)\) bounds the unbaselined score difference by \(C\alpha B_\Lambda d_N\). Subtracting both complete linear optima and dividing by \(\alpha^3\) leaves
\[
C\left(\alpha B_\Lambda^2+
\frac{\varepsilon_N}{\alpha}+
\frac{B_\Lambda d_N}{\alpha^2}\right).
\]
The summaries keep the random-inverse term. Without it the comparison would have incorrectly acquired relative precision in a vanishing signal.

The calibrated coefficient \(6r_N^{-3}\) exactly cancels the original leading factor \(\nu_N^3/(6n_N^3)\). The schedule \(\alpha_N=N^{-1/6}\), with the actual all-scale susceptibility lower bound and \(B_N\le2\), gives the claimed \(CN^{-1/6}\) absolute error and its logarithmic integral. The expected reveal count and largest bounded-test coefficient have the displayed \(N^{5/6}\) to \(N^{3/2}\), strict little-o upper, and \(N^{-1/3}\) bounds.

The introduction's earlier word “relative” was repaired before freezing. All current summaries now say **absolute**. Dividing by \(B_N^2\) would leave
\[
\alpha+\frac{\varepsilon_N}{\alpha B_N^2}
+\frac{d_N}{\alpha^2B_N},
\]
which the retained weak Binder bound does not make small. In particular the \(O(\alpha^2)\) complete-linear mismatch cannot be discarded against an \(O(\alpha^3)\) signal at fixed \(N\) as \(\alpha\downarrow0\).

A positive tail value for the calibrated score is equivalent, via the vanishing absolute error, to a positive tail value for the original \(B_N\). No such value is supplied. The heat consequence retains that missing value. Scale-integrability of this observation error is not GS12 or a proof of convergence of the signed physical scale primitive.

## 4. Full records and fixed-scale limits

The full reveal mask is finite almost surely at each fixed \(N,\alpha\), because its probability sum is finite. The proof also establishes exponential count moments and vanishing moments for its observation tails. These additional bounds, together with bounded fixed-parameter reveal coefficients, are what justify the sixth moments and polynomial scores. Almost-sure finiteness alone is not used as uniform integrability.

Under the unitary map to counting \(\ell^2\), the covariance kernels have the summable squared majorant \(\lambda_N^{-2}w_xw_y\). This gives Hilbert–Schmidt, then operator-norm convergence at fixed \(N\). The cross vectors and resolvents converge in the observation Hilbert space; uniform supremum bounds and the Gaussian \(\ell^1\) weight upgrade their coefficients to weighted \(\ell^1\) convergence. Spin moments pass by a common finite truncation before free-volume convergence.

For a realized full finite mask, the corresponding matrices converge and remain uniformly invertible. Its conditional optimized energy is at most the target variance, which is at most one in the cutoff boxes. Dominated convergence therefore identifies the complete mask-dependent optimum. The proof does not exchange an unidentified infinite optimization with a weak field limit.

For Gaussian observations, every Hilbert test defines an \(L^2\) noise series and an absolutely summable spin series. The covariance norm is equivalent to the Hilbert norm. Its range is closed, while coordinate tests are dense, proving that the resolvent describes the entire closed linear observation span. No complete nonlinear posterior convergence is claimed.

The report correctly orders these passages: first fixed \(N,\alpha\), then the actual all-real-scale schedule. Measurable finite constructions and their pointwise limits justify the logarithmic integral without selecting an arbitrary subsequence.

## 5. Spread theorem: summary fidelity and non-author review boundary

The following is a comparison of the MS author's frozen result with the report. The independent mathematical reconstruction is the separately read non-author MS review, whose exact identity appears in §1.

The ordered endpoint law retains all tuples and divides by \(V_N^2B_N\). It is not the component law in the clock theorem. The common-center identity uses the full discrete theta sum; its phase and differentiated uniform error are present. The old rooted-relative law is separately compared by an explicit theta Radon–Nikodym factor. The report does not identify those laws without their error.

The old mean interval \(1/6\) to \(49/144\), the old common-center mechanism and the source-tail constant 81 keep their proper attribution. Combining them gives \(q_N=9-12d_N/B_N+\eta_N\) with an absolutely logarithmically integrable remainder. The lower mean \(59/12\), the upper bound \(q_N\le9+|\eta_N|\), and the stated density formula are correctly transcribed. At threshold two, the lower logarithmic density is \(5/12\), not a claim at every large scale.

The exponential tail is used to convert the mean lower bound into \(\Pi_N(U_N\ge1)\ge1/128\). The report retains the tail step, rather than inferring probability mass from a mean alone.

The tempered-kernel limit is first multiplied by the product Gaussian. The resulting endpoint measures converge weakly as probabilities, using local approximation and tail control. Only then is the closed-set inequality used, with the correct limsup direction. Thus there exists at least one normalized tangent with mass off the full four-point diagonal.

Every overview preserves the restrictions: at least one pair separates; not every pair or every partial diagonal is controlled. Not every tangent is asserted to spread this way. A given Gaussianizing subsequence need not intersect the positive-density set. If \(B_N\to0\) on the entire tail, the selected tangent is a noncontact first correction in the previous SD sense. No unnormalized non-Gaussian amplitude follows after division by \(B_N\).

## 6. Source boundaries, target and final checks

The report's immediate missing estimates agree with both proof bodies: tensor-sensitive control of the complete mask residual for a relative observation comparison, an independent positive original response, actual native capacity or sufficient component-likelihood transfer, and an original-variance surviving-pair jump. The same-source cubic removes an independent mixed-amplitude premise; it does not remove the original amplitude problem.

Fixed pure-power normalization, full-field uniqueness, all-real-mesh convergence and the final conformal/OS conjunction remain separately open. Neither bounded endpoint terms, source transport errors nor observation calibration errors are substituted for the true signed Gaussian scale primitive.

The five overview sections are additive summaries of this scope. Their reading and byte binding do not imply adoption of any concurrent peer file merely because publication preserves it. The source-audit correctly distinguishes the complete main reviews from the bounded antecedent search and the targeted third-reader spread check.

All ten bound files contain no control bytes other than newline. The four root-table rows match the two final proofs and two final reviews exactly. No new critical simulation, finite-current enumeration or mathematical program was run for this report review. The old exact noise polynomial checks are reused and were not rerun.

Remote candidate-tree verification, expected-head publication and changed-file readback remain the publishing agent's operations. A receipt is not predicted before publication. This reviewer changed no peer path, root guide or frozen main proof while performing this scope review.
