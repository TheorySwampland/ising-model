# Critical three-dimensional Ising limit: research status

Updated 2026-10-02. The [full joint proposition](../../../problem.md) remains unresolved. No proof of its specified non-Gaussian conformal limit, and no strict negation for its exact model and existential quantifiers, has been established in this unit.

The current batch is complete and reviewed. Research is paused at Owner's request; the pause handoff records the completed work and remaining obligations. The goal is not marked complete.

**Source correction and repair.** The [sixth-pass cumulant audit](../../../../../critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md) confirms a counterexample to an auxiliary lemma in the published CJN monotonicity proof. It does not disprove the monotonicity statement. An independently reviewed [current-component proof](../../../../../critical-3d-ising-conformal-limit/work/current-hessian-bound.md) restores the weighted thermal inequality with its original constants. Monotone domination of the fourth defect under weakened couplings and the auxiliary-coupling comparison remain conditional; the repaired Hessian bound does not prove those stronger assertions.

## Established partial result

**Necessary exponent restriction.** If the target holds, then

\[
\frac12<\Delta_\sigma\leq\frac34,
\qquad
\lim_{|x|\to\infty}c^2 |x|_2^{2\Delta_\sigma}
\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}=1,
\]

where the second limit is uniform in direction.

The exponent restriction is proved in exponent obstruction. Boundedness of one nonnegative smeared variance, combined with Messager–Miracle-Solé inequalities, forces a global two-point upper bound of exponent \(2\Delta_\sigma\). The critical bubble-divergence theorem of [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2) then excludes \(\Delta_\sigma>3/4\). Separated bump tests give the matching lower bound and exact axial amplitude. The source is [archived with checksums](../../../../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/metadata.json), and the derivation passed independent review. This narrows the allowable interval; it does not refute the original existential claim.

The [two-point regularity argument](../../../../../critical-3d-ising-conformal-limit/work/two-point-regularity.md) upgrades that axial conclusion to the uniform asymptotic above. It derives an additive gradient estimate directly from reflection positivity and MMS, then identifies all possible off-origin covariance limits from the assumed smeared covariance. The relevant estimates from Aizenman–Duminil-Copin apply in dimension three despite the paper's four-dimensional main theorem; the [inspected version is archived](../../../../../critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/metadata.json).

