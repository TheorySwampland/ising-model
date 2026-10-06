# Research status

Opened 2026-10-06 at repository commit `af2cfee`. The complete [target](../input/problem.md) is **unresolved**. Reading and initializing the unit does not complete the research goal.

## Original obligation

| Obligation | Required evidence | Current position |
| --- | --- | --- |
| Normalization | One constant `c > 0` and exponent `Delta_sigma in (1/2,1)` for the specified critical infinite-volume free state | Not proved. Susceptibility normalization and selected subsequences do not establish a constant pure-power amplitude. |
| Full convergence | Convergence as every mesh tends to zero in `S'(R^3)`, with every specified mixed Schwartz moment | Not proved. Inherited tangent results have narrower quantifiers. |
| Non-Gaussianity | A non-Gaussian limiting marginal for a real Schwartz test | Not proved. Finite negative cumulants and decaying lower bounds are insufficient. |
| OS property | Regularity, Euclidean invariance, symmetry, reflection positivity, and clustering for the resulting limit | Some conditional and tangent results are inherited; no complete target limit has been constructed. |
| Conformal property | Smooth separated correlations, unit Riesz two-point amplitude, and covariance under every allowed Möbius map | Not proved. Similarity covariance or rotational invariance alone is insufficient. |
| Alternative resolution | A rigorous negation for this exact model and existential exponent/normalization | Not obtained. Counterexamples to auxiliary claims do not negate the target. |

## Evidence boundary

The inherited version boundary is Batch 3.2 at `5318328d10ccb2f469af4134f4d691abe71783bb` and Batch 3.3 at `f529cc566b7aaeec43d44eae9048e4701b6af027`, as specified by [the input](../input/README.md). Batch 3.3 has pending overlays beyond its front status page. Newer claims require a new commit locator and dependency assessment before adoption.

The CJN auxiliary constrained-sign assertion has a recorded counterexample. The complete cumulant coupling-monotonicity statement is not thereby disproved, but its disputed proof is not an established input here. The current Hessian repair has a narrower conclusion. The [source reassessment](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/reassessment-2026-10-04.md) records the distinction.

Two inherited route restrictions matter immediately: the [fixed-dilation boundary obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-dilation-boundary-obstruction.md) rules out full-sequence smallness of its sufficient boundary criterion at fixed dilation; the [cycle budget](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-budget-variance-capture.md) rules out variance capture by independent preselected networks with the stated low cycle rank. Their existing self-review and finite-check scope is retained; neither is newly independently certified by this initialization.

## Completed investigation

The [plane-information theorem](../msg/boundary-information.md), with [independent review](../msg/boundary-information-review.md), proves a restriction on the boundary-posterior route. Under `G(x) <= C(1+|x|)^(-2 Delta)`, a fixed bulk test separated from the plane and any finite diagonal Gaussian plane record satisfy

\[
\mathbb E\bigl[\mathbb E(U_a\mid Y_a)^2\bigr]
\le C_f a^{2\Delta-1}\sqrt{B_a},
\qquad B_a=\|A_aG A_a\|_{\mathrm{HS}}^2.
\]

Thus bounded `B_a` captures vanishing bulk information when `Delta > 1/2`. Retaining a positive amount requires `B_a` at least of order `a^(2-4 Delta)` and forces divergent likelihood entropy relative to standard white noise. The target's full covariance convergence would supply the power envelope. This does not rule out covariance-matched references or a source-specific posterior theorem; the separate uniform boundary-saturation estimate is still missing.

The [axial spectral reduction](../msg/scale-conformal.md), with [independent review](../msg/conformal-audit.md), reduces the complete pure-power covariance requirement to one native asymptotic: `G(n e_1) ~ A n^(-p)`, where `p = 2 Delta_sigma` and `c = A^(-1/2)`. Its converse imports the pinned inherited radiality theorem; the new review does not recertify that theorem. Equivalently, the axial transfer spectral mass must satisfy `M(s) ~ A s^p / Gamma(p+1)`. The actual spectral bounds and bubble divergence remain much weaker. The Duminil-Copin–Panis lower inequality has growing slack for `1 < p < 3/2`, so it cannot be treated as an equation fixing the exponent. No required asymptotic or full-law uniqueness has been proved.

The [primary-source update](../msg/source-frontier.md) found no route-changing theorem among the inspected papers. Its useful scope checks include the still-open polynomial three-dimensional one-arm upper bound and the strict supercritical hypothesis of a recent macroscopic-cluster theorem. Search coverage is explicitly bounded and is not evidence that no proof exists elsewhere. Imported bibliographic records should use the correct name Romain Panis.

## Current investigation

Native current allocation and covariance-matched observation methods are receiving focused follow-up. [Coordination](../msg/research-direction.md) records the concrete questions. The original obligations above remain open.
