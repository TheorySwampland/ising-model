# Critical three-dimensional Ising limit: research status

Updated 2026-09-29. The [full joint proposition](../input/problem.md) remains unresolved. No proof of its specified non-Gaussian conformal limit, and no strict negation for its exact model and existential quantifiers, has been established in this unit.

## Established partial result

**Necessary exponent restriction.** If the target holds, then

\[
\frac12<\Delta_\sigma\leq\frac34,
\qquad
\lim_{|x|\to\infty}c^2 |x|_2^{2\Delta_\sigma}
\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}=1,
\]

where the second limit is uniform in direction.

The exponent restriction is proved in [exponent obstruction](../work/exponent-obstruction.md). Boundedness of one nonnegative smeared variance, combined with Messager–Miracle-Solé inequalities, forces a global two-point upper bound of exponent \(2\Delta_\sigma\). The critical bubble-divergence theorem of [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2) then excludes \(\Delta_\sigma>3/4\). Separated bump tests give the matching lower bound and exact axial amplitude. The source is [archived with checksums](../input/arxiv/2404.05700v2/metadata.json), and the derivation passed independent review. This narrows the allowable interval; it does not refute the original existential claim.

The [two-point regularity argument](../work/two-point-regularity.md) upgrades that axial conclusion to the uniform asymptotic above. It derives an additive gradient estimate directly from reflection positivity and MMS, then identifies all possible off-origin covariance limits from the assumed smeared covariance. The relevant estimates from Aizenman–Duminil-Copin apply in dimension three despite the paper's four-dimensional main theorem; the [inspected version is archived](../input/arxiv/1912.07973v4/metadata.json).

For this Ising field family, convergence in law alone forces the necessary moment bounds: the pairing inequality and Paley–Zygmund rule out diverging variances in a tight family. Consequently law convergence implies all the requested mixed-moment convergence. The moment clause adds no independent obstacle after the specified law limit has been constructed.

**Nonzero subsequential field with variance normalization.** Fix a nonnegative smooth compactly supported \(\psi\geq1\) on \([0,1]^3\), and set

\[
b_a=\left(\mathbb E\left[\sum_x\sigma_x\psi(ax)\right]^2\right)^{-1/2}.
\]

The fields \(X_a(f)=b_a\sum_x\sigma_xf(ax)\) have subsequential limits in the strong space \(\mathcal S'\), with convergence of every mixed Schwartz moment along the same subsequence and \(\mathbb E X(\psi)^2=1\). A lattice block cover bounds all smeared variances by the one chosen variance. The Ising pairing inequality then supplies uniform exponential-moment bounds, tightness, and moment determinacy. The limits inherit translations, cubic symmetry, a fixed-seminorm factorial moment bound, and coordinate reflection positivity. See [compactness route](../work/compactness-route.md) for the independently reviewed proof and precise imported theorems.

This normalization is a partial construction. Neither \(b_a\sim c a^{3-\Delta_\sigma}\) nor equality of different subsequential laws has been proved. The variance-normalized construction is not substituted for the required limit.

**Unconditional control across finite scales.** For the truncated infinite-volume susceptibility \(\chi_N=\sum_{|x|_\infty\leq N}\langle\sigma_0\sigma_x\rangle\),

\[
cN^{4/3}\leq\chi_N\leq CN^2,
\qquad
c_\psi a^{5/2}\leq b_a\leq C_\psi a^{13/6}.
\]

The [susceptibility proof](../work/susceptibility-bound.md) combines the reflected-current lower inequality with an interpolation bound for axial sums. It uses no exponent assumption. These are bounds, not a selected exponent or amplitude. Susceptibility-normalized two-point functions also have locally uniform limits away from the origin along subsequences; [regular scales ensure a nonzero such profile](../work/two-point-regularity.md#compactness-without-an-exponent). Uniqueness and isotropy of these profiles remain unproved.

## Normalization reduction

The reviewed [normalization-flow theorem](../work/normalization-flow.md) gives a concrete sufficient target: convergence of the variance-normalized laws along both \(a=2^{-n}\) and \(a=3^{-n}\) implies full convergence as \(a\downarrow0\). The two limiting laws need not be assumed equal. The exact normalized dilation action and density of the two logarithmic scales force them to agree.

Even just two scalar variance limits, at dilations two and three of the normalization test, force regular variation

\[
b(a)=a^\kappa\ell(1/a),\qquad
\frac94\leq\kappa\leq\frac52,
\]

with \(\ell\) slowly varying. Covariance uniqueness additionally forces existence of the logarithmic lattice exponent. None of these hypotheses has yet been proved for the exact model. Even if the full normalized law exists, the target still requires \(\ell(L)\) to tend to a positive finite constant. Convergence of a series of logarithmic scale-ratio errors is an explicit sufficient and, under the derived regular variation, necessary amplitude criterion.

## Conditional reduction

* [Symmetry reduction](../work/symmetry-reduction.md): full convergence with the prescribed pure power already implies dilation covariance, continuous translation invariance, and uniqueness of a successful exponent and positive normalization. The requested separated two-point function then determines the entire covariance; no two-point contact term can survive its homogeneity.
* [Compactness route](../work/compactness-route.md): a global two-point power upper bound and convergence of the separated correlation hierarchy suffice for full law and moment convergence. Pairing bounds control all collision regions. Within these Ising limits, the target's separated two-point formula and association already give polynomial clustering. Smoothness, rotations, conformal identities, and a non-Gaussian witness still need proof.
* [Non-Gaussian route](../work/non-gaussian-route.md): for a nonnegative test, the smeared fourth cumulant equals minus twice the squared variance times an averaged sourced-current connection probability. A positive limiting connection probability, with nonzero limiting variance, gives a non-Gaussian witness. Special Ising comparison inequalities make fourth-cumulant detection complete for these moment limits, although it is not complete for arbitrary probability laws.
* [Conformal bridge](../work/conformal-bridge.md): smooth scalar special-conformal Ward identities, together with similarity covariance, imply the full finite Möbius rule on exactly the specified domain. The proof accounts for intermediate poles by choosing paths avoiding a finite set. Establishing those Ward identities for the lattice limit remains open here.
* [Lattice Ward route](../work/lattice-ward-route.md): an exact signed spin-flip identity constructs a local score for rotations and special conformal transformations. Its discretization and product errors vanish for the target exponent range. Vanishing of the score's expectations against the specified smeared products would give the required Ward identities. This inserted cancellation is an explicit remaining estimate, not an established property.

## Failed shortcut

The [formulation audit](../work/formulation-audit.md) found no contradiction in the Möbius domains or Schwartz formulation. It constructs Gaussian comparison fields satisfying the normalized continuum covariance, conformal rule, reflection positivity, regularity, and clustering for every requested exponent. These fields show why those continuum properties alone do not force non-Gaussianity; they are neither Ising limits nor counterexamples to the target.

The random-current route also identifies a direction error to avoid: intersection estimates after adding sourceless currents can give an upper bound on the connection event that detects the fourth cumulant. A lower bound on that enlarged event does not supply the needed lower bound on the original one. Marginal Gaussianity theorems for long-range models do not eliminate the endpoint \(\Delta_\sigma=3/4\) for nearest-neighbor coupling.

The [normalization countercheck](../work/normalization-countercheck.md) constructs positive-mass Gaussian lattice comparison fields. One has a unique conformal variance-normalized limit but requires a logarithmic normalization; another has a circle of distinct normalized limits. They preserve the stated positivity, association, moment, and open-half reflection properties, but are not Ising spin systems. Thus the existing broad structural estimates alone do not settle either uniqueness or the constant amplitude.

The [second current audit](../work/current-lower-bound.md) gives exact finite-path counterexamples to a general lower transfer from conditioned FK intersection to current connection. It also derives the identity \(\kappa_4=3\operatorname{Var}(M_2)-2\mathbb E M_4\) for rescaled FK cluster masses: large clusters can be canceled by conditional-variance fluctuations. Mandatory FK separator intersections and a strict mass-fluctuation deficit are valid sufficient routes, but their required bounds on the critical lattice remain unproved.

The [Ward-score obstruction](../work/lattice-ward-route.md#autocorrelation-obstruction) excludes a proposed heat-bath norm estimate: for every nonzero compactly supported smooth vector field and fixed \(\beta>0\), the raw score has integrated autocorrelation \(\Theta(a^{-5})\), uniformly over sufficiently large free boxes. A six-spin coefficient and conditional variance over separated blocks give the lower bound; the exact signed-generator identity gives the matching upper bound. Each local score summand has zero correlation with spin products avoiding its central site; smearing still sums contact terms. The inserted cancellation needed for conformal symmetry is still possible; a global norm bound on this raw score cannot establish it.

Published scale-to-conformal arguments require additional control of renormalized local composite operators. The [source audit](../work/conformal-bridge.md) identifies the explicit matching assumption; convergence of fixed smeared magnetization moments does not prove it. The [rigorous frontier](../work/rigorous-frontier.md) records applicable newer lattice results and distinguishes them from numerical, bootstrap, or different-model results.

## Next research target

The most useful next construction step is control of normalization across scale ratios and convergence on two geometric mesh sequences. After identifying a normalized limiting shape, the logarithmic scale errors still need a convergent sum. A logarithmic exponent alone does not establish the requested constant times a pure power.

In parallel, the non-Gaussian route should seek a lower bound on the exact sourced-current connection probability, with all four endpoints at macroscopic separations. The reflected-current proof retains a deleted-domain correlation before a monotonicity bound discards it. A useful new estimate must retain that information or control the FK separator or mass-fluctuation quantity. The IIC limit with fixed roots does not yet provide the needed bound with all root separations growing together.

The conformal route should target the restricted inserted Ward cancellation, potentially through a projected or renormalized score or a stress identity that controls the contact terms. The excluded raw-score norm estimate must not be reused. Assuming the candidate CFT or identifying numerical exponents does not discharge this obligation. The [research ledger](../work/research-ledger.md) tracks each original requirement and the review evidence.
