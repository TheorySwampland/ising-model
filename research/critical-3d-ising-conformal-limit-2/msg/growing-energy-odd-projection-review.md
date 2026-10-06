# Review of the growing block energy projection

Date: 2026-10-06. Reviewer: Lacia, native-geometry branch. Workspace baseline: `34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3`. Verdict: the complete [growing energy projection proof](growing-energy-odd-projection.md), equations (1)–(24), passes. The reviewer read the entire main note, the complete inherited [quantitative current-mixing proof](../../critical-3d-ising-conformal-limit/work/quantitative-current-mixing.md), and the [native energy estimate](native-energy-independence.md) supplying its centered spin exponential bound. The source response, current partition identity, complex overlap calculation, truncation estimate, and field passage were reconstructed independently. No simulation or finite enumeration was used.

The result permits a structured odd observable \(\sigma_0Z_R\) with \(R\le N^{1/(4A_p)}\), with arbitrary bounded deterministic bond coefficients in that block. After subtracting its IIC spin amplitude, its smeared residual vanishes quantitatively in \(L^2\), in every finite \(L^q\), and in law in strong \(\mathcal S'\). The proof requires the stated two-sided critical power bounds and \(1<p<3/2\), but no Gaussian scaling limit.

## Source response for every fixed source cardinality

The three-point kernel estimate (8) is valid uniformly in both source positions. Since \(u,v\) are neighbors, the triangle inequality implies
\[
(1+|a-b|)^p\le C_p\big[(1+|a-u|)^p+(1+|v-b|)^p\big].
\]
The upper and lower critical envelopes then give (8), including coincident or neighboring sources. The sum of either power over any translated radius-\(R\) cube is at most \(C R^{3-p}\), uniformly in its reference point. One elementary verification splits at distance \(R\): the inner shell sum is \(O(R^{3-p})\), and the remaining \(O(R^3)\) points each contribute at most \(R^{-p}\). Bounded degree and the fixed number of cubes consequently give (9).

The finite-matrix Riccati comparison is legitimate. The index set contains all heated-bond endpoints and the source endpoints under consideration, so differentiating its restricted covariance loses no term. GKS and Lebowitz give the entrywise differential inequality with a nonnegative adjacency matrix. The quadratic vector field \(C\mapsto CA_DC\) is cooperative on matrices with nonnegative entries. Its majorizing solution starts from the infinite critical covariance restricted to that finite index set, which dominates the original finite free covariance.

The series for \(Q(t)\) has nonnegative entries. Iterating (9) gives
\[
(C_0A_D)^jC_0\le M_{k,R}^{\,j}C_0,
\]
so the series converges and solves the matrix equation before \(tM_{k,R}=1\). Differential comparison therefore establishes (10). This uses finite matrices throughout. It does not require an inverse or a bounded operator realization of the full infinite critical covariance.

After free exhaustion with all endpoints and heated windows fixed, the small-heating two-point ratio is bounded by two. For \(2r\) distinct source sites, Wick in the heated state and GKS in the original critical state give
\[
\frac{G_{\rm heat}(S)}{G_c(S)}
\le 2^r\frac{\sum_\pi\prod_{\{a,b\}\in\pi}G_c(a-b)}
{G_c(S)}
\le 2^r(2r-1)!!.
\]
Thus (11) does extend to every fixed source cardinality. Repeated source labels are first reduced by symmetric difference; the empty boundary has ratio one. No source separation is needed.

For a real signed perturbation, all couplings remain positive and its source correlation is bounded by that of the corresponding small all-positive heating. This comparison is correctly restricted to the source correlation factor. Applying it to the entire uncentered partition ratio would lose the cancellation needed below.

## Exact centered current law

With the scalar insertion \(h_e\) from (12), exponentiating current counts changes the coupling to
\[
J_e=\beta_c e^{h_e/\beta_c},
\qquad \Delta J_e=J_e-\beta_c.
\]
The source partition ratio therefore gives exactly
\[
\mathbf E_c^S e^{\sum_eh_e(n_e/\beta_c-G_c(e))}
=\frac{G_J(S)}{G_c(S)}
E_c e^{\sum_e\Delta J_e(\sigma_{u_e}\sigma_{v_e}-G_c(e))}
e^{\sum_e(\Delta J_e-h_e)G_c(e)}.
\]
There is no omitted endpoint normalization or extra hyperbolic factor. The last exponential is essential: the coupling change is exponential in the count insertion and is not equal to its linear part.

For a fixed small real parameter cube, \(|\Delta J_e-h_e|\le C|h_e|^2\). The union contains \(O_k(R^3)\) selected edges, so the total correction is \(O(R^3/\chi_R^2)=O(R^{2p-3})\), uniformly bounded in the stated strict interval. The centered spin expectation retains the actual signs. Assigning each selected edge to one of its containing blocks produces a fixed number of bounded signed profiles; their exponential bounds follow from the imported estimate and Hölder after shrinking the parameter cube. Overlap only changes constants depending on the number of blocks.

Together with the source ratio, this proves a uniform exponential neighborhood for every signed linear combination of the \(U_j\). Summing over its finitely many sign choices yields (15). The center is the original sourceless mean \(\beta_cG_c(e)\), as the main note now states explicitly; it is generally not the mean under \(\mathbf P_c^S\).

The order of limits is sound. The finite heated numerator is compared with the infinite critical covariance, and free exhaustion is taken at fixed windows and fixed source locations. No position-uniform finite-volume lower bound on the source correlation is assumed. At this fixed stage the positive denominator converges, and the partition centering converges to its original critical value. Bounds at slightly larger parameters supply uniform integrability of the local count exponentials. Only after passage is the resulting uniformity in source and window positions asserted. The local IIC limit is then taken at fixed \(R\), with the same exponential control, proving existence and the uniform bound of \(\lambda_R\).

## Overlapping thermal insertion

Equations (16)–(18) correctly handle the factorial correction that would be missed by multiplying ordinary count insertions on a repeated edge. Direct current expansion gives
\[
\frac{E_c[\sigma_S e^{\sum_jz_jZ_j}]}{G_c(S)}
=e^{-\sum_ew_eG_c(e)}
\mathbf E_c^S\prod_e(1+w_e/\beta_c)^{n_e}.
\]
This identity uses additive complex coupling changes on the left; the integer powers on the right are unambiguous. At fixed support the spin expression is entire.

On a sufficiently small polydisk, set \(r_e=\beta_c\log|1+w_e/\beta_c|\). Taking the absolute value gives precisely the real centered count expectation in (17), multiplied by
\[
\exp\!\left(\sum_e[r_e-\operatorname{Re}w_e]G_c(e)\right).
\]
The logarithmic remainder is \(O(|w_e|^2)\), and its sum has the same uniform bound as above. The profile \(\chi_Rr_e\) is small and real on the fixed union of blocks, so the established signed count estimate applies after the same assignment of overlapping edges. It supplies an integrable domination for the infinite-current identity as well as the uniform polydisk bound.

Cauchy's formula now bounds each fixed mixed thermal derivative by \(C_{k,m,B}G_c(S)\). This includes coincident windows and repeated edges without any separate combinatorial approximation. Applying the bound to the even number of anchor spins in a product of residuals gives (19) and (20). Ordinary Wick domination is used only for those original anchor spins, with repeated labels retained in the labeled pairing bound.

The constants may grow with moment order and source cardinality. They give every fixed moment required for interpolation; they do not imply a Gaussian exponential envelope for the smeared growing composite. The main note preserves this distinction.

## Quantitative mixing and field passage

For separated windows the two energy insertions use distinct edges, so the simpler current product identity (22) is exact. A repeated spin label at an incident edge is handled by the ordinary source toggle. Translation of the second window gives sources \(0,-x\); the direction-independent IIC limit has the same amplitude \(\lambda_R\).

The inherited mixing input is used within its actual quantifiers. Its one-sided source comparison is a total-variation bound on the inner restriction. Its inner/outer conclusion is event mixing, not total variation of a joint law against a product. The proof uses the latter only through layer-cake integration of bounded truncations.

For truncation height \(T\), the mixing error is \(C\varepsilon T^2\). The joint exponential estimate controls the discarded product tails by \(Ce^{-cT}\). The same bound in the IIC law and the one-sided comparison control each marginal mean relative to \(\lambda_R\). Taking \(T\) to be a sufficiently large multiple of \(1+\log(1/\varepsilon)\) proves the sharper error \(\varepsilon[1+\log(1/\varepsilon)]^2\) in (23). No bound on an untruncated observable is inferred directly from event mixing.

The support condition and fixed lower cutoff ensure that the translated outer window lies outside the mixing cutoff. In the field proof, the far region starts at \(|x-y|_\infty=N^{1/2}\), while \(R^{A_p}\le N^{1/4}\); these strict separations hold for every sufficiently large \(N\). Thus no small-distance overlap is treated using (22).

On the near region, (19) and the Schwartz lattice sum give
\[
N^{-6+p}N^3\sum_{|z|_\infty\le N^{1/2}}G_c(z)
\le C N^{-(3-p)/2}.
\]
On the far region, \(\log(|x-y|/R)\ge c\log N\), so (23) has the stated logarithmic bound. The full weighted covariance sum in (24) is uniformly bounded. For example, split displacement at \(N\), use the shell sum and \(\|f\|_\infty\) on the near part, and use \(N^{-p}\) with the two lattice \(L^1\) norms on the far part. A common Schwartz seminorm with decay exponent greater than three bounds both.

This proves the uniform \(L^2\) estimate (5). The moment bound (20) then supplies every fixed higher even moment uniformly in \(R\) and the profile. Interpolation proves all finite \(L^q\) limits. Hölder also permits ordinary spin smears in a mixed product, since their fixed moments are bounded by the ordinary Ising pairing estimate; any such product containing a residual has expectation tending to zero.

The same common covariance seminorm gives equicontinuity of the residual characteristic functionals. Their pointwise limit is one by the \(L^2\) result. The inherited strong-dual Schwartz-space Lévy criterion therefore supplies convergence in law to zero in strong \(\mathcal S'\), without assuming a spin-field limit.

## Scope

The theorem is a quantitative extension for the specified centered block energy insertion. Its source and block counts are fixed in every exponential estimate. It does not control an unbounded source sector generated by adaptive exploration, nor correlations in a random deleted graph. The profile family may grow as the stated power because the new estimates are uniform in \(R\), not because a fixed-support theorem is applied at a changing support.

No mathematical correction is required. The proof does not establish a limit or vanishing of \(\lambda_R\), susceptibility-scale component mass, a positive quartic, or Gaussian exclusion. Its claimed structured projection and moment conclusions are fully supported.
