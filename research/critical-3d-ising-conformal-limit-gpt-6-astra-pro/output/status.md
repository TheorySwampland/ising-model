# Research status

Updated 2026-10-03. The [fixed critical-lattice proposition](../input/problem.md) remains unresolved. Pure-power normalization, unique full field convergence, non-Gaussianity and special conformal covariance have not been established by this unit. Auxiliary comparisons and method obstructions do not settle that conjunction.

## Critical-model specialization of the fourth-cycle bound

The [critical-scale corollary](../work/critical-fourth-cycle-scales.md) now discharges the unnormalized pointwise hypothesis of the cycle estimate. The checked primary MMS and sliding-scale infrared inequalities apply in dimension three. Inner-cube averaging, GKS domain monotonicity and continuity at fixed finite volume give `G_c(x,y)<=K/(1+||x-y||_infty)` for every critical free subgraph and the specified infinite free state. Consequently `tr(C_N^4)<=C N^4`, and the complete output at s=alpha/N has fourth-tensor squared norm at most `36 C alpha^4`, uniformly in N. No exact critical exponent is assumed or obtained.

The inverse-bubble normalization still requires care: B_N<=C N is available here, but B_N>=cN is not proved. A separate sufficient normalized envelope with power `3/2<p<9/4` gives `tr(C_N^4)<=C_p B_N^4` without requiring B_N comparable to N. That envelope remains an input. Conversely the exact diagonal cumulants give `||kappa_4(Y_(alpha/B_N))||_F^2>=4 alpha^4 |D_N|/B_N^4`; a uniform bound on this full tensor necessarily requires B_N of order at least |D_N|^(1/4). Neither result controls the mixed source tensor or the full posterior remainder. See [primary-source record](../input/sources/ising-infrared-bound.json).

## Latest: finite-degree prediction and its summation obstruction

The [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md) proves, for every finite-support input X, square-integrable target H and independent Gaussian channel Y_s=sqrt(s)X+Z,

\[
 I_{\le d}(s)\le\sum_{k=1}^d\frac{s^k}{k!}\|\kappa(H,X,\ldots,X)\|_F^2.
\]

It controls the optimal simultaneous linear projection onto all centered polynomials of degree at most d, at every s>=0. The tensor has one target insertion and k input insertions. The proof combines an exact polynomial cumulant identity with a Gaussian-noise lower bound on the full feature Gram matrix. It is not an all-measurable-function information bound.

For the Ising source square, quartic polynomial prediction is at most `2s^2BA+s^4||Gamma_4||_F^2/24`. The first fixed-volume residual beyond degree d is `s^(d+2)||Gamma_(d+2)||_F^2/(d+2)!` for even d. Neither the mixed-tensor growth nor these Taylor remainders are proved uniform at the critical inverse-bubble scale.

A single interacting Ising edge shows that the nonnegative infinite cumulant majorant diverges for every fixed s>0. Its mixed repeated-index tensors contain the derivatives of tanh, and their factorial growth prevents the summands from tending to zero. Actual information remains finite. This disproves the unmodified summation route, not the finite-degree theorem or the critical-limit conjecture. An exact two-coordinate BMS resummation gives a convergent positive series in bounded likelihood statistics and a geometric tail; no all-coordinate extension is claimed.

## Latest: the complete fourth output tensor has a cycle-trace bound

The [fourth-cycle theorem](../work/overlap-fourth-cycle-control.md) proves, on every finite zero-field ferromagnetic graph, for X_i=sigma_i sigma'_i and C=G circ G,

\[
 \|\kappa_4(X)\|_F^2\le36\operatorname{tr}(C^4),
 \qquad\|\kappa_4(X)^{[2]}\|\le6\|C\|^2.
\]

The second norm is the ordered-pair matrix norm, without a PSD assumption. Both signs are controlled by GKS and the ordinary four-spin Wick bound. Independent Gaussian convolution multiplies this tensor by s^2, so the full-coordinate squared tensor norm is at most `36s^4 tr(C^4)`.

Under the extra pointwise input `G(x,y)<=K/(1+||x-y||_infty)` on a cubic box of side L, a written discrete convolution proof gives `tr(C^4)<=24*1320^2*K^8*L^4`. Thus the entire noisy fourth tensor has a volume-independent O(alpha^4) squared norm at s=alpha/L. The generic convolution argument treats the pointwise input as a hypothesis; the critical-scale corollary above now supplies that input for the specified model. Neither argument establishes an exact critical exponent. The four-slot pure overlap cumulant must not be substituted for the five-slot mixed source tensor Gamma_4 above.

The [latest ledger](../work/polynomial-cycle-ledger.md) records the rejected monotonicity dependency and the publication baseline. The two new exact checkers were run twice with identical reports. The polynomial suite passed 26 simultaneous regressions, 318 basis identities, 26 Gram PSD certificates, four leading-remainder identities, 14 repeated-index identities and 36 two-coordinate series/tail tests. The cycle suite passed 2,868 four-index inequalities, 18 signed operator PSD tests, 947 replica moments and 1,894 Gaussian-output cumulants, plus three lattice-kernel boxes. See [polynomial report](polynomial-cumulant-hierarchy-checks.json), [cycle report](overlap-fourth-cycle-checks.json) and their linked self-reviews. These are exact finite checks, not a critical-gap or all-order convergence certificate.

## Earlier quadratic and spectral criteria retained

The [quadratic-information theorem](../work/quadratic-overlap-information.md) proves `Var(X^T H X)<=8 B^2 ||H||_F^2` on every finite ferromagnetic graph, including signed H and arbitrary observation marginals. In the full Gaussian output the restricted quadratic Rayleigh gap is at least 10/7 at sB<=1/4. The complete even gap is not bounded by this restricted result.

For nonnegative M, V=E M^2, D_4=3V^2-E M^4, F_i=E[M sigma_i] and A=sum F_i^4, optimal quadratic prediction satisfies `I_e,2<=2s^2BA`. Its orthogonal remainder obeys `R_2(1/(4B))/V^2>=3A/(40BV^2)-D_4/(2V^2)`. A Gaussian fourth-moment branch with nonzero source ratio would therefore retain a nonzero nonquadratic posterior component. Nonlinear conditioning on all Y_iY_j can retain all even information and is not this polynomial projection.

The [even-gap window criterion](../work/even-spectral-gap-criterion.md) and [microscopic covariance criterion](../work/even-channel-curvature-criterion.md) retain their stated sufficient hypotheses. Their needed critical-model estimates are not proved. The [covariance-inflation families](../work/overlap-covariance-inflation.md) rule out certain all-graph shortcuts, not the specified homogeneous critical cubic model.

## Earlier covariance and graph results retained

The [determinant theorem](../work/overlap-determinant-stability.md) proves `Cov_h(X)<=B(1+2T)/(1-T)^(5/2) I` for `T=|h|^T C|h|<1`, and a complex zero-free region at T<3/4. At T<=1/4 the covariance is at most 4B. Its deterministic field cube is too small for the earlier full microscopic information criterion; the computed scale mismatch is not removed by this batch.

The [operator amplification certificate](../work/overlap-operator-amplification.md) disproves sharp constant-one tilted covariance domination on a 40-site complete graph and an explicitly constructed inhomogeneous induced cubic graph. It does not disprove a larger-constant, critical-model-specific bound.

The [Gaussian-readout theorem](../work/gaussian-readout-admissibility.md) gives the exact induced-cubic posterior-FKG precision criterion and its dimensional obstruction; [optimal completion](../work/optimal-gaussian-completion.md) constructs a minimal admissible augmentation of a weak block average. The extra microscopic contrasts remain uncontrolled.

[Terminal compression](../work/terminal-compression-comparison.md), [balanced-square partitions](../work/partition-dilation-balanced-squares.md), [overlapping-cycle obstructions](../work/overlapping-cycle-obstructions.md), [star and attachment bounds](../work/weighted-star-tree-attachments.md), [source recursion](../work/tree-source-message-recursion.md), and [tree/cycle noise comparison](../work/cycle-syndrome-information-comparison.md) retain their finite-model scope. No general critical-graph source-profile information bound follows automatically from them.

Earlier formerly local batches are published; the [first restoration mapping](../input/restored-batches-2026-10-03.json) and [second mapping](../input/restored-continuation-B-2026-10-03.json) supersede historical unpushed wording. Their previous verification records are retained in the linked notes and were not rerun during the latest polynomial/cycle batch.

## Remaining mathematical obligation

Control the full nonquadratic source posterior at inverse-bubble strength, or prove the full even spectral-gap window bound, without an unverified fourth-Ursell monotonicity assumption. Finite-degree control and the pure fourth tensor alone do not accomplish this. The divergent repeated-index majorant suggests resumming local responses before estimating interactions between distinct sites; only the two-coordinate resummation is proved here.

Evidence consists of written proofs, labeled self-review and reproducible exact local computation. No independent-agent, proof-assistant or literature-wide novelty claim is made. The predecessor and all repository paths outside this unit remain unchanged.
