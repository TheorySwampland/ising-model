# Critical three-dimensional Ising limit: research status

Updated 2026-09-29. The [full joint proposition](../input/problem.md) remains unresolved. No proof of its specified non-Gaussian conformal limit, and no strict negation for its exact model and existential quantifiers, has been established in this unit.

**Source correction.** The [sixth-pass cumulant audit](../work/cumulant-monotonicity-audit.md) confirms a counterexample to an auxiliary lemma in the published CJN monotonicity proof. It does not disprove the monotonicity statement. The fifth-pass thermal deductions using that statement are now conditional pending an independent repair; the other established results below do not use it.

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

**Fixed local odd observables have the same leading field.** For every fixed local spin-flip-odd observable \(O\), the [local odd projection theorem](../work/local-odd-projection.md) constructs a constant \(\lambda_O\) such that

\[
b_a\sum_x f(ax)\bigl(O_x-\lambda_O\sigma_x\bigr)
\longrightarrow0\quad\text{in every finite }L^r,
\qquad f\in\mathcal S.
\]

This is unconditional. Bounded insertion of current parities, together with Panis's proved three-dimensional mixing theorem, gives the two-cluster ratio limit and a residual covariance \(o(G(x))\); the susceptibility and pairing bounds then give the field statement. The [precise source version is archived](../input/arxiv/2406.15243v2/metadata.json). Under a covariance upper bound of exponent less than two, the same projection holds for plane averages with their natural normalization. In particular, the earlier boundary cubic has a strictly negative, identified spin component. Fixed support and fixed coefficients are essential: this does not establish the growing-boundary approximation required by the Markov route.

**Unconditional control across finite scales.** For the truncated infinite-volume susceptibility \(\chi_N=\sum_{|x|_\infty\leq N}\langle\sigma_0\sigma_x\rangle\),

\[
cN^{4/3}\leq\chi_N\leq CN^2,
\qquad
c_\psi a^{5/2}\leq b_a\leq C_\psi a^{13/6}.
\]

The [susceptibility proof](../work/susceptibility-bound.md) combines the reflected-current lower inequality with an interpolation bound for axial sums. It uses no exponent assumption. These are bounds, not a selected exponent or amplitude. Susceptibility-normalized two-point functions also have locally uniform limits away from the origin along subsequences; [regular scales ensure a nonzero such profile](../work/two-point-regularity.md#compactness-without-an-exponent). Uniqueness and isotropy of these profiles remain unproved.

The [near-critical extension](../work/susceptibility-bound.md#near-critical-extension) gives the same \(cn^{4/3}\leq\chi_n(\beta)\leq Cn^2\) uniformly for \(\beta\in[\beta_c/2,\beta_c)\) and \(n\leq L(\beta)\), where \(L\) is the source's sharp length with threshold \(1/2\). Hence \(L(\beta)\leq C\chi(\beta)^{3/4}\). This extension also uses no critical power-law assumption; \(\chi_n(\beta)\) remains a truncation of the infinite-volume covariance.

For a fixed nonzero compact smooth nonnegative shape \(f\), the local observable \(S_N=\sum_x f(x/N)\sigma_x\) in the infinite free state has an entire moment-generating function with imaginary zeros. The [Lee–Yang argument](../work/lee-yang-route.md#unconditional-gap-closing) gives an unconditional bound \(\rho_N\le C N^{-4/3}\) on its first positive zero distance. The variance-normalized distance \(R_N=\rho_N\sqrt{\operatorname{Var}S_N}\) is only bounded here by \(CN^{5/6}\). Keeping \(R_N\) bounded would be equivalent to a uniform fourth-cumulant gap; critical pinching of unnormalized zeros alone is insufficient.

## Normalization reduction

The reviewed [normalization-flow theorem](../work/normalization-flow.md) gives a concrete sufficient target: convergence of the variance-normalized laws along both \(a=2^{-n}\) and \(a=3^{-n}\) implies full convergence as \(a\downarrow0\). The two limiting laws need not be assumed equal. The exact normalized dilation action and density of the two logarithmic scales force them to agree.

Even just two scalar variance limits, at dilations two and three of the normalization test, force regular variation

\[
b(a)=a^\kappa\ell(1/a),\qquad
\frac94\leq\kappa\leq\frac52,
\]

with \(\ell\) slowly varying. Covariance uniqueness additionally forces existence of the logarithmic lattice exponent. None of these hypotheses has yet been proved for the exact model. Even if the full normalized law exists, the target still requires \(\ell(L)\) to tend to a positive finite constant. Convergence of a series of logarithmic scale-ratio errors is an explicit sufficient and, under the derived regular variation, necessary amplitude criterion.

The [scale-drift calculation](../work/scale-drift.md) identifies a differentiable lattice observable: with \(t=\log(1/a)\), \(A\psi=-x\cdot\nabla\psi\), and normalized covariance \(Q_t\), set \(k(t)=Q_t(\psi,A\psi)\). Regular variation is equivalent to \(k(t)\to\kappa\); a positive finite amplitude requires convergence of \(\int^\infty(k(t)-\kappa)\,dt\). Integrability of a signed characteristic-functional drift would also prove full law convergence. These critical estimates remain unproved. Exact finite Ising examples show that ferromagnetic inequalities alone do not give universal monotonicity of geometric variance ratios, the drift, or the Binder ratio.

The [near-critical comparison](../work/near-critical-normalization.md) gives an unconditional FK coloring coupling: for ordered ferromagnetic couplings, the mean squared difference of a nonnegative smeared spin sum equals its variance deficit; a common nonnegative envelope controls signed tests too. Thus a small normalized thermal covariance deficit transfers the full law and its moments. Assuming \(G_c(x)\le C(1+|x|)^{-p}\), \(1<p\le3/2\), the bubble bound supplies an explicit uniform thermal modulus and a quantitative approximation of the critical field by a nearby subcritical field. The available sufficient approximation window does not overlap the window where the sharp-length upper bound certifies a negligible correlation length. No critical scale-to-scale Cauchy estimate follows.

## Conditional reduction

* [Symmetry reduction](../work/symmetry-reduction.md): full convergence with the prescribed pure power already implies dilation covariance, continuous translation invariance, and uniqueness of a successful exponent and positive normalization. The requested separated two-point function then determines the entire covariance; no two-point contact term can survive its homogeneity.
* [Compactness route](../work/compactness-route.md): a global two-point power upper bound and convergence of the separated correlation hierarchy suffice for full law and moment convergence. Pairing bounds control all collision regions. Within these Ising limits, the target's separated two-point formula and association already give polynomial clustering. Rotations, conformal identities, and a non-Gaussian witness still need proof.
* [Non-Gaussian route](../work/non-gaussian-route.md): for a nonnegative test, the smeared fourth cumulant equals minus twice the squared variance times an averaged sourced-current connection probability. A positive limiting connection probability, with nonzero limiting variance, gives a non-Gaussian witness. Special Ising comparison inequalities make fourth-cumulant detection complete for these moment limits, although it is not complete for arbitrary probability laws.
* [Conformal bridge](../work/conformal-bridge.md): smooth scalar special-conformal Ward identities, together with similarity covariance, imply the full finite Möbius rule on exactly the specified domain. The proof accounts for intermediate poles by choosing paths avoiding a finite set. Establishing those Ward identities for the lattice limit remains open here.
* [Lattice Ward route](../work/lattice-ward-route.md): an exact signed spin-flip identity constructs a local score for rotations and special conformal transformations. Its discretization and product errors vanish for the target exponent range. Vanishing of the score's expectations against the specified smeared products would give the required Ward identities. This inserted cancellation is an explicit remaining estimate, not an established property.
* [Correlation measure](../work/correlation-measure.md): once the full covariance is the Riesz kernel, every even limiting moment has a nonnegative density bounded by its Wick sum. This excludes additional contact terms at every order and gives quantitative collision control. Non-Gaussianity can then be witnessed by four nonnegative probes with pairwise disjoint supports; it cannot reside solely at coincident points.
* [Projected Ward score](../work/projected-ward-score.md): observing finitely many smears with fixed positive Gaussian noise removes the raw microscopic divergence under the existing moment bounds. Along a convergent field subsequence, the projected squared norm has a finite, identified limit. Its vanishing is equivalent to the missing Ward identity for those probes; boundedness supplies no new rotational or conformal cancellation.
* [OS regularity reduction](../work/os-regularity-reduction.md): full rotational invariance, added to the already inherited moment regularity and reflection positivity, makes every limiting correlation function real analytic at distinct points. Smoothness is therefore no longer an independent obligation. Rotational Ward identities can first be integrated distributionally; no prior smoothness assumption is needed. This concerns the limiting distributions, not pointwise convergence of lattice correlations.
* [Boundary Markov route](../work/markov-non-gaussian-route.md): the Riesz covariance asymptotic justifies surface-trace moment convergence. A uniform approximation of microscopic conditional means by polynomials of smooth boundary traces would exclude Gaussian candidates with \(\Delta>1/2\): their two sides retain strictly positive conditional covariance after conditioning on that trace. The approximation estimate remains unproved, and finite-spin counterexamples show why conditional independence cannot be passed using moment convergence alone.
* [Boundary response bound](../work/boundary-regression-bound.md): in the exact nearest-neighbor geometry, Taylor expansion bounds the nonlinear conditional regression by fourth cumulants in half-boxes with random-sign boundary fields. These conditional quantities remain uncontrolled. A separate exact current inequality shows that microscopic collapsed fourth cumulants retain two-point-order contributions; their disappearance does not follow from Gaussian convergence of smooth bulk averages.
* [Current deletion comparison](../work/current-boundary-comparison.md): an established current identity expresses the original four-source connection probability as the expected relative correlation loss after deleting a sourced-plus-sourceless cluster. Under the target two-point power law, its bulk mass and covariance capacity have macroscopic lower bounds with positive probability below \(\Delta=3/4\), with an endpoint logarithmic loss for capacity. A lower bound on the Ising deletion response remains missing. Covariance capacity is not automatically a free Ising deletion formula.
* [Local deletion response](../work/current-deletion-response.md): a positive star expansion and replica inequality make single-vertex correlation loss comparable in both directions to a sum of local pair covariances in the punctured graph. Telescoping treats a finite deletion set. Independently sprinkling removed FK edges gives a positive lower bridge event, and a parity subset of the current cluster permits independent star attempts. These are exact Ising statements, but the needed macroscopic estimate in the free punctured-domain law is still absent. Local degree and a connected deletion complement alone do not supply a Gaussian-product lower bound.
* [Rotation response](../work/rotation-response-route.md): positive spectral convexity upgrades an assumed isotropic covariance limit to strong convergence of discrete derivatives away from coincidence. An exact fourth-cumulant identity then removes the covariance contribution and isolates a weighted angular derivative of the current connection probability. Its cancellation remains unproved. Without isotropy, the same argument gives strong local convergence of gradients along the previously constructed covariance-profile subsequences.
* [Thermal response](../work/thermal-response-route.md): conditionally on fourth-cumulant coupling monotonicity (CM4), a finite-free weighted current inequality bounds the squared response of a spin variance to local energy by its fourth-cumulant defect. Under the candidate two-point power law with \(1<p=2\Delta<3/2\), this would survive macroscopic normalization and exclude a nonzero Gaussian Wick-square energy identification under a Gaussian spin limit. The endpoint has a logarithmic loss. Transfer of a vanishing critical fourth defect to weakened deterministic couplings also uses (CM4). The [new source audit](../work/cumulant-monotonicity-audit.md) requires these deductions to remain conditional; no positive response lower bound is proved.
* [Magnetic-response route](../work/lee-yang-route.md#point-to-set-input-sufficient-to-close-this-route): at a candidate covariance exponent, an upper bound \(b(R)\le CR^{-\Delta}\) for center magnetization with a distant plus boundary would imply \(m_c(h)\le Ch^{\Delta/(3-\Delta)}\), a subquadratic limiting log mgf, and non-Gaussianity. The covariance gives lower response information, which has the opposite direction. The required boundary upper bound is not established.

The [conditional boundary estimate](../work/boundary-magnetization-bound.md) now gives a weaker upper bound from the assumed critical covariance upper power itself. For \(9/14<\Delta<3/4\),

\[
b(R)\le C R^{-(14\Delta-9)/(5-4\Delta)},
\]

while at \(\Delta=3/4\), \(b(R)\le CR^{-3/4}(\log R)^2\). The proof combines real-space bubble interpolation, a susceptibility differential inequality, the near-critical reflected-current estimate, and a finite-size boundary induction. This is conditional on the unproved covariance power bound. Below the endpoint its boundary exponent is smaller than \(\Delta\); at the endpoint the logarithmic factor remains. Under two-sided covariance scaling, the associated Lee–Yang estimate gives \(R_N\le C(\log N)^{3/2}\) and \(-\kappa_4(X_N)\ge c(\log N)^{-6}\) at \(\Delta=3/4\), where \(X_N=S_N/\sqrt{\operatorname{Var}S_N}\). These estimates still allow a Gaussian limit.

## Failed shortcut

The [formulation audit](../work/formulation-audit.md) found no contradiction in the Möbius domains or Schwartz formulation. It constructs Gaussian comparison fields satisfying the normalized continuum covariance, conformal rule, reflection positivity, regularity, and clustering for every requested exponent. These fields show why those continuum properties alone do not force non-Gaussianity; they are neither Ising limits nor counterexamples to the target.

The random-current route also identifies a direction error to avoid: intersection estimates after adding sourceless currents can give an upper bound on the connection event that detects the fourth cumulant. A lower bound on that enlarged event does not supply the needed lower bound on the original one. Marginal Gaussianity theorems for long-range models do not eliminate the endpoint \(\Delta_\sigma=3/4\) for nearest-neighbor coupling.

The [normalization countercheck](../work/normalization-countercheck.md) constructs positive-mass Gaussian lattice comparison fields. One has a unique conformal variance-normalized limit but requires a logarithmic normalization; another has a circle of distinct normalized limits. They preserve the stated positivity, association, moment, and open-half reflection properties, but are not Ising spin systems. Thus the existing broad structural estimates alone do not settle either uniqueness or the constant amplitude.

The [second current audit](../work/current-lower-bound.md) gives exact finite-path counterexamples to a general lower transfer from conditioned FK intersection to current connection. It also derives the identity \(\kappa_4=3\operatorname{Var}(M_2)-2\mathbb E M_4\) for rescaled FK cluster masses: large clusters can be canceled by conditional-variance fluctuations. Mandatory FK separator intersections and a strict mass-fluctuation deficit are valid sufficient routes, but their required bounds on the critical lattice remain unproved.

The [boundary regression obstruction](../work/boundary-regression-obstruction.md) gives an exact nearest-neighbor finite-cell comparison: its nonlinear boundary error stays positive under independent aggregation while every fixed macroscopic fourth cumulant vanishes. All linear boundary species are sampled uniformly; the uniform side average has zero covariance with every nonzero boundary Fourier mode. A local cubic boundary observable carries the information omitted by the Gaussian linear trace. The construction differs from the critical full lattice and its Riesz covariance, so it excludes a generic inference rather than the target itself. The accompanying rational check verifies the cell constants exactly.

The [Ward-score obstruction](../work/lattice-ward-route.md#autocorrelation-obstruction) excludes a proposed heat-bath norm estimate: for every nonzero compactly supported smooth vector field and fixed \(\beta>0\), the raw score has integrated autocorrelation \(\Theta(a^{-5})\), uniformly over sufficiently large free boxes. A six-spin coefficient and conditional variance over separated blocks give the lower bound; the exact signed-generator identity gives the matching upper bound. Each local score summand has zero correlation with spin products avoiding its central site; smearing still sums contact terms. The inserted cancellation needed for conformal symmetry is still possible; a global norm bound on this raw score cannot establish it.

Published scale-to-conformal arguments require additional control of renormalized local composite operators. The [source audit](../work/conformal-bridge.md) identifies the explicit matching assumption; convergence of fixed smeared magnetization moments does not prove it. The [rigorous frontier](../work/rigorous-frontier.md) records applicable newer lattice results and distinguishes them from numerical, bootstrap, or different-model results.

## Next research target

The most useful next construction step is control of normalization across scale ratios and convergence on two geometric mesh sequences. After identifying a normalized limiting shape, the logarithmic scale errors still need a convergent sum. A logarithmic exponent alone does not establish the requested constant times a pure power.

In parallel, the non-Gaussian route should seek a lower bound on the exact sourced-current connection probability, with all four endpoints at macroscopic separations. The reviewed deletion identity now isolates the required response of a free Ising correlation to removing a random current cluster. Its bulk mass and covariance capacity are already controlled under the candidate power law. The missing step is an Ising-specific lower response estimate, rather than another mass second-moment bound. An \(O(n)\)-site path kept a macroscopic distance from the probed endpoints has a vanishing deletion effect in this exponent range, and a Gaussian Schur-complement substitution fails even on a finite nearest-neighbor path. The IIC limit with fixed roots does not yet provide the needed estimate with all root separations growing together.

The boundary formulations offer two alternative targets: uniform approximation of the interior response by smooth boundary variables, or the matching upper bound on plus-boundary magnetization. The conditional upper bound above advances the second route on part of the exponent interval but does not close it. For the first, the fixed local odd projection is now justified, including the boundary cubic's nonzero coefficient. What remains is uniform control as microscopic supports and polynomial complexity grow with the boundary approximation. Zero-field bulk Wick convergence cannot replace that estimate or the random-sign conditional cumulant bound. The [one-arm source audit](../work/lee-yang-route.md#recent-source-boundary) concerns unconditional bounds and is consistent with this conditional progress.

The thermal route first requires a source-independent repair of its weighted inequality. Under its current additional monotonicity hypothesis, a positive limiting response of a squared spin smear to the specified local-energy perturbation below \(\Delta=3/4\) would exclude Gaussianity. A Wick-square identification cannot supply this lower bound without proving its normalization and overlap. At the endpoint, a logarithmic loss must also be addressed.

The conformal route should first target vanishing of the projected rotational Ward score at one fixed positive noise level, or the explicit angular current response at fourth order with corresponding higher-order control. Integrating the full rotational identity yields rotations, and the reviewed OS theorem then gives separated analyticity. Special-conformal cancellation, together with the required similarity covariance, would permit the finite Möbius passage. The excluded raw-score norm estimate must not be reused. Assuming the candidate CFT or identifying numerical exponents does not discharge these obligations. The [research ledger](../work/research-ledger.md) tracks each original requirement and the review evidence.
