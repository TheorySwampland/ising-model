# Ising 3.3.7

## Current state

The complete target in [input/problem.md](input/problem.md) remains open. This unit follows [ENTRY.md](ENTRY.md). Batch 001 starts from remote main \(\mathtt{c9944366f9ac6b5638989af62821d8ec0cfbe0e9}\) and explores distant mathematical connections before consulting related proofs.

Read [the batch report](output/batch-001.md) for the result, scope, route decision, and next missing estimate.

| Result | Status | Complete proof |
| --- | --- | --- |
| Critical quadratic-source moment bounded by sharp multiples of the standardized fourth deficit to power \(-1/4\); uniform finite-source crossover | Proved for actual symmetric Lee–Yang probability laws, including original Ising nonnegative sources. The source-scale uniform bound is not proved. The order and lower constant are inherited from the literature; the upper envelope and sharp upper constant are refined. | [Zero spectrum and quadratic source](work/zero-spectrum.md) |
| Positive fractional Poisson decoder, projection energy \((1-\Delta)R^{-2\Delta}\), and strict finite-rank Gaussian boundary-state hierarchy | Proved covariance/realization theorem. Its application to a continuum Ising boundary state retains an unproved information-transfer assumption. | [Boundary prediction and rank](output/plane-rank.md) |
| Fisher information equals \(G(2Re_1)\); Shannon information is \(G(2Re_1)/2\) with vanishing explicit relative error | Proved in the specified critical state, using the inherited whole-plane factorization and established critical continuity. No decay exponent is obtained. | [Local-source information](work/information-flow.md) |

## Continuation

The most important missing estimate in the quadratic-source formulation is, for at least one fixed nonzero nonnegative smooth probe,
\[
 \sup_{0<a<a_0}
 \mathbb E_{\mu_{\beta_c}^{\mathrm f}}
 \exp\!\left[
   \frac{\big(\sum_xf(ax)\sigma_x\big)^2}
        {2\,\mathbb E(\sum_xf(ax)\sigma_x)^2}
 \right]<\infty.
\]
The proved inequality identifies this with a uniform positive fourth deficit. A new Ising estimate is needed; another zero reparameterization or a theorem only for the added Curie–Weiss interaction does not supply it.

For the boundary route, the unproved step is approximation of the full microscopic plane conditional mean by the declared macroscopic boundary algebra, uniformly in lattice spacing. The exact positive decoder is now available. Its risk is computable, but optimizing over all microscopic linear coefficients before taking the limit can recover extra information. The sign of this variational bound must be retained.

Fixed pure-power normalization, full-mesh uniqueness, all mixed-moment convergence, off-diagonal regularity, non-Gaussianity, the complete OS conjunction, and special conformal covariance are not established by this batch.

## Record

- [Independent plane review](msg/plane-projection-review.md).
- [Information-route handoff and independent quadratic-source audit](msg/information-flow.md).
- [Zero-spectrum handoff](msg/zero-spectrum.md).
- [Source ledger](input/source-001.json), with exact peer versions and reading scopes.
- [Plane calculation](check/plane_rank.py) and [output](check/plane_rank.json).
- [Finite-Ising quadratic-source calculation](check/quadratic_tilt.py) and [output](check/quadratic_tilt.json).
- [Batch manifest](output/manifest-001.json), containing file identities, review scope and the initial remote snapshot.

The calculation output checks constants and finite examples; all infinite statements rely on the written proofs and their explicit assumptions. The numeric parameter values are test values, not estimates of the unknown Ising exponent or critical coupling.

All unit-owned work from the three agents is retained. Other research units and shared repository files are read-only. Publication uses the current remote tree as a base and an expected-parent check; this local directory is a connector-backed isolated snapshot, not a complete Git checkout.

