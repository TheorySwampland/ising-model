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

The [marked odd-component theorem](../msg/native-pairing.md) strengthens the inherited odd-union comparison. A reversible path switch proves that the three correctly weighted source pairings retain at least two-thirds of physical current meeting as direct intersection of the two individual marked odd components. The constant is sharp on finite total-current allocation fibers. For a nonnegative source, let `delta = -kappa_4(M)/(2 Var(M)^2)` and let `theta` be that direct intersection probability under the original source-pair distribution. Then

\[
\frac23\delta\le\theta\le\delta.
\]

The [independent review](../msg/native-pairing-review.md) checks the injection, repeated marks, original current weights, and the critical infinite-volume passage. The latter uses the primary source's absence of infinite sourced-double-current paths and an explicit cylinder-event escape bound. A positive critical-scale lower bound for `theta` is still missing; the comparison alone does not prove non-Gaussianity. The [initial geometry assessment](../msg/native-geometry.md) also records the exact external-coupling response of colored-fragment capture, whose sign remains unresolved, and preserves the distinct [fixed-channel and first-moment obstructions](../msg/native-intersection-review.md).

The [native vacancy identity](../msg/native-capacity.md), with [independent review](../msg/native-capacity-review.md), now gives a lower bound for occupation by the original single sourced parity component. Avoidance of a deterministic set equals the average surviving source variance after deleting the sourceless parity components touching that set. In particular, occupation dominates deterministic vertex-deletion loss. Exact bond reweighting then bounds the native mean mass below by a constant times the local coupling derivative of the logarithmic source variance. The resulting second-moment and weighted-capacity criteria retain a missing growing-scale response or native occupation estimate. The augmented component's larger mean cannot be substituted for it. Explicit path and four-cycle calculations rule out two proposed shortcuts to sharper native two-visit bounds.

The [decoration analysis](../msg/native-crossing.md), with [independent review](../msg/native-crossing-review.md), keeps the full cubic graph and actual critical coupling. Given the two odd graphs, the remaining union edges are independent Bernoulli bonds with parameter `tanh(beta_c)^2`; an exact disjoint-corridor estimate follows. A positive-probability sector of two separated macroscopic odd paths has exponentially small conditional connection through those decorations. Its original source-weighted probability is itself exponentially small, so this rules out a uniform conditional gluing step without refuting positive annealed meeting.

The [plane-information theorem](../msg/boundary-information.md), with [independent review](../msg/boundary-information-review.md), proves a restriction on the boundary-posterior route. Under `G(x) <= C(1+|x|)^(-2 Delta)`, a fixed bulk test separated from the plane and any finite diagonal Gaussian plane record satisfy

\[
\mathbb E\bigl[\mathbb E(U_a\mid Y_a)^2\bigr]
\le C_f a^{2\Delta-1}\sqrt{B_a},
\qquad B_a=\|A_aG A_a\|_{\mathrm{HS}}^2.
\]

Thus bounded `B_a` captures vanishing bulk information when `Delta > 1/2`. Retaining a positive amount requires `B_a` at least of order `a^(2-4 Delta)` and forces divergent likelihood entropy relative to standard white noise. The target's full covariance convergence would supply the power envelope. This does not rule out covariance-matched references or a source-specific posterior theorem; the separate uniform boundary-saturation estimate is still missing.

The [saturation reduction](../msg/boundary-saturation.md), with [independent review](../msg/boundary-saturation-review.md), addresses that separate estimate. Posterior association bounds the missed boundary-predictor variance by a linear envelope built from actual free-half-space sensitivities. On an observed patch `I`, its exact upper bound is `sum_I ell_i^2/s_i + ell_out^T G ell_out`. A specified half-space correlation bound with exponent `q = 2` would give the uniform error `C/alpha + C R^(-2 Delta)` for natural-strength observations in a patch of radius `R`. This hypothesis is unproved and stronger than the available bulk comparison. An exponent `q > 2` would contradict the nondegenerate reflected covariance under the target scaling. The sufficient sensitivity norm and tail condition are stated separately from this pointwise parametrization.

The [covariance-matched calculation](../msg/matched-reference.md), with [independent review](../msg/matched-sobolev-audit.md), gives a concrete way past the standard-reference obstruction. For the actual diagonal Ising readout `Y_t = sqrt(t) A sigma + Z`, put `K = A G A`, and match the reference to `Q_t = N(0,I+tK)`. Its whitened Fisher information and relative entropy satisfy, at every finite strength,

\[
J_t\le t^3\operatorname{tr}K^3,
\qquad H(P_t\mid Q_t)\le\frac{t^3}{6}\operatorname{tr}K^3.
\]

The cubic budget is uniformly bounded for natural plane observations under the power envelope when `1/2 < Delta < 2/3`, and yields uniform likelihood and source-mark Sobolev bounds. A conditional OU argument would give full posterior convergence from strong spatial control at every fixed Hermite degree. The fourth and sixth unmarked degrees are proved under explicit Gaussian-trace moment hypotheses. All-degree control and uniform microscopic boundary saturation remain unproved. This is stronger than the inherited fixed-volume Taylor coefficient, but it is not a new non-Gaussianity theorem.

A [direct source criterion](../msg/matched-tensor-control.md), with [independent review](../msg/matched-compactness-review.md), now offers an alternative to controlling every tensor degree. At small fixed observation strength, conditional Poincaré bounds the complete source-posterior approximation error by the spatial tail of its random covariance profile. A same-realization spatial translation modulus would therefore prove full nonlinear-to-linear source prediction under the hypothetical Gaussian branch, throughout `1/2 < Delta < 1`. Neither small microscopic fields nor vanishing single-spin posterior means proves this modulus.

The [source-strength continuation theorem](../msg/source-strength-continuation.md), with [independent review](../msg/source-strength-review.md), closes the next step of this conditional program. Under the available matched Sobolev bounds, source prediction convergence on any open positive-strength interval propagates to every fixed finite strength. The proof keeps the source residual's score correction, applies extra Gaussian smoothing to obtain a uniformly bounded holomorphic family, propagates strong norm convergence, and removes the smoothing. It does not require convergence of the complete likelihood. For plane observations the present budget supplies this continuation when `Delta < 2/3`. Thus a small-strength interval of spatial compactness estimates would suffice for all finite strengths in that range; the modulus and microscopic saturation remain the two substantive missing estimates. Continuation supplies no uniformity as strength tends to infinity.

The [axial spectral reduction](../msg/scale-conformal.md), with [independent review](../msg/conformal-audit.md), reduces the complete pure-power covariance requirement to one native asymptotic: `G(n e_1) ~ A n^(-p)`, where `p = 2 Delta_sigma` and `c = A^(-1/2)`. Its converse imports the pinned inherited radiality theorem; the new review does not recertify that theorem. Equivalently, the axial transfer spectral mass must satisfy `M(s) ~ A s^p / Gamma(p+1)`. The actual spectral bounds and bubble divergence remain much weaker. The Duminil-Copin–Panis lower inequality has growing slack for `1 < p < 3/2`, so it cannot be treated as an equation fixing the exponent. No required asymptotic or full-law uniqueness has been proved.

The [primary-source update](../msg/source-frontier.md) found no route-changing theorem among the inspected papers. Its useful scope checks include the still-open polynomial three-dimensional one-arm upper bound and the strict supercritical hypothesis of a recent macroscopic-cluster theorem. Search coverage is explicitly bounded and is not evidence that no proof exists elsewhere. Imported bibliographic records should use the correct name Romain Panis.

## Current investigation

The primary next question is a positive marked odd-component intersection estimate using actual critical geometry and the original source-pair law. The new vacancy/response identity gives a native quantity to estimate; its required scale has not been established. A general cyclic-graph comparison with augmented-current collision remains a distinct possible bridge. The already inherited forest comparison does not resolve it. For the observation challenger, the selected target is the actual random posterior profile's spatial modulus on a small strength interval, together with a separate viable saturation mechanism. Another isolated Hermite degree, a repeated forest calculation, or a fixed-cutoff reconstruction would not supply those estimates. The spectral route remains available when a genuine threshold or normalization-drift estimate is identified. [Coordination](../msg/research-direction.md) records the handoff. Every original obligation above remains open.
