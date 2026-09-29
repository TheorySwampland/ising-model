# Critical three-dimensional Ising limit: research status

Updated 2026-09-29. The [full joint proposition](../input/problem.md) remains unresolved. No proof of its specified non-Gaussian conformal limit, and no strict negation for its exact model and existential quantifiers, has been established in this unit.

## Established partial result

**Necessary exponent restriction.** If the target holds, then

\[
\frac12<\Delta_\sigma\leq\frac34,
\qquad
\lim_{n\to\infty}c^2 n^{2\Delta_\sigma}
\langle\sigma_0\sigma_{ne_1}\rangle_{\beta_c}^{\mathrm f}=1.
\]

The full proof is in [exponent obstruction](../work/exponent-obstruction.md). Boundedness of one nonnegative smeared variance, combined with Messager–Miracle-Solé inequalities, forces a global two-point upper bound of exponent \(2\Delta_\sigma\). The critical bubble-divergence theorem of [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2) then excludes \(\Delta_\sigma>3/4\). Separated bump tests give the matching lower bound and exact axial amplitude. The source is [archived with checksums](../input/arxiv/2404.05700v2/metadata.json), and the derivation passed independent review. This narrows the allowable interval; it does not refute the original existential claim.

For this Ising field family, convergence in law alone forces the necessary moment bounds: the pairing inequality and Paley–Zygmund rule out diverging variances in a tight family. Consequently law convergence implies all the requested mixed-moment convergence. The moment clause adds no independent obstacle after the specified law limit has been constructed.

**Nonzero subsequential field with variance normalization.** Fix a nonnegative smooth compactly supported \(\psi\geq1\) on \([0,1]^3\), and set

\[
b_a=\left(\mathbb E\left[\sum_x\sigma_x\psi(ax)\right]^2\right)^{-1/2}.
\]

The fields \(X_a(f)=b_a\sum_x\sigma_xf(ax)\) have subsequential limits in the strong space \(\mathcal S'\), with convergence of every mixed Schwartz moment along the same subsequence and \(\mathbb E X(\psi)^2=1\). A lattice block cover bounds all smeared variances by the one chosen variance. The Ising pairing inequality then supplies uniform exponential-moment bounds, tightness, and moment determinacy. The limits inherit translations, cubic symmetry, a fixed-seminorm factorial moment bound, and coordinate reflection positivity. See [compactness route](../work/compactness-route.md) for the independently reviewed proof and precise imported theorems.

This normalization is a partial construction. Neither \(b_a\sim c a^{3-\Delta_\sigma}\) nor equality of different subsequential laws has been proved. The variance-normalized construction is not substituted for the required limit.

## Conditional reduction

* [Symmetry reduction](../work/symmetry-reduction.md): full convergence with the prescribed pure power already implies dilation covariance, continuous translation invariance, and uniqueness of a successful exponent and positive normalization. The requested separated two-point function then determines the entire covariance; no two-point contact term can survive its homogeneity.
* [Compactness route](../work/compactness-route.md): a global two-point power upper bound and convergence of the separated correlation hierarchy suffice for full law and moment convergence. Pairing bounds control all collision regions. Within these Ising limits, the target's separated two-point formula and association already give polynomial clustering. Smoothness, rotations, conformal identities, and a non-Gaussian witness still need proof.
* [Non-Gaussian route](../work/non-gaussian-route.md): a normalized smeared fourth cumulant equals minus twice the squared variance times an averaged sourced-current connection probability. A positive limiting connection probability gives a non-Gaussian witness. Special Ising comparison inequalities make fourth-cumulant detection complete for these moment limits, although it is not complete for arbitrary probability laws.
* [Conformal bridge](../work/conformal-bridge.md): smooth scalar special-conformal Ward identities, together with similarity covariance, imply the full finite Möbius rule on exactly the specified domain. The proof accounts for intermediate poles by choosing paths avoiding a finite set. Establishing those Ward identities for the lattice limit remains open here.

## Failed shortcut

The [formulation audit](../work/formulation-audit.md) found no contradiction in the Möbius domains or Schwartz formulation. It constructs Gaussian comparison fields satisfying the normalized continuum covariance, conformal rule, reflection positivity, regularity, and clustering for every requested exponent. These fields show why those continuum properties alone do not force non-Gaussianity; they are neither Ising limits nor counterexamples to the target.

The random-current route also identifies a direction error to avoid: intersection estimates after adding sourceless currents can give an upper bound on the connection event that detects the fourth cumulant. A lower bound on that enlarged event does not supply the needed lower bound on the original one. Marginal Gaussianity theorems for long-range models do not eliminate the endpoint \(\Delta_\sigma=3/4\) for nearest-neighbor coupling.

Published scale-to-conformal arguments require additional control of renormalized local composite operators. The [source audit](../work/conformal-bridge.md) identifies the explicit matching assumption; convergence of fixed smeared magnetization moments does not prove it. The [rigorous frontier](../work/rigorous-frontier.md) records applicable newer lattice results and distinguishes them from numerical, bootstrap, or different-model results.

## Next research target

The most useful next construction step is control of normalization across scale ratios, followed by a uniqueness mechanism for variance-normalized limits. A full logarithmic exponent would still allow slowly varying corrections, so it would not alone establish the requested constant times a pure power.

In parallel, the non-Gaussian route should seek a lower bound on the exact sourced-current connection probability, with all four endpoints at macroscopic separations. The reflected-current method behind the new two-point bound and the available incipient infinite-cluster construction are possible sources of estimates, but no transfer to the needed intersection bound has been justified.

The conformal route should target a lattice-to-continuum Ward identity or controlled local vector-operator estimate. Assuming the candidate CFT or identifying numerical exponents does not discharge this obligation. The [research ledger](../work/research-ledger.md) tracks each original requirement and the review evidence.
