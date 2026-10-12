# Research status

Opened 2026-10-06 at repository commit `af2cfee`. The complete [target](../input/problem.md) is **unresolved**. Reading and initializing the unit does not complete the research goal.

Owner requested a pause after the 2026-10-08 batch. Its completed proofs and reviews are saved in commits `6532e28`, `18cfbfb`, and `2997cb5`; the outstanding research obligations remain unchanged.

## Original obligation

| Obligation | Required evidence | Current position |
| --- | --- | --- |
| Normalization | One constant `c > 0` and exponent `Delta_sigma in (1/2,1)` for the specified critical infinite-volume free state | Not proved. The complete target now necessarily has `1/2 < Delta_sigma < 3/4`, by the independently reviewed endpoint exclusion below. A constant pure-power amplitude remains unproved. |
| Full convergence | Convergence as every mesh tends to zero in `S'(R^3)`, with every specified mixed Schwartz moment | Not proved. Inherited tangent results have narrower quantifiers. |
| Non-Gaussianity | A non-Gaussian limiting marginal for a real Schwartz test | Not proved. Finite negative cumulants and decaying lower bounds are insufficient. |
| OS property | Regularity, Euclidean invariance, symmetry, reflection positivity, and clustering for the resulting limit | The full-test linear growth condition is proved for any already obtained field-law limit. All actual susceptibility/positive-smear normalized tangents are independently certified Euclidean invariant with affine-plane polynomial reflection positivity and the already adopted Schwartz clustering property. The requested fixed-power full-sequence target field remains unconstructed. |
| Conformal property | Smooth separated correlations, unit Riesz two-point amplitude, and covariance under every allowed Möbius map | Not proved. Similarity covariance or rotational invariance alone is insufficient. |
| Alternative resolution | A rigorous negation for this exact model and existential exponent/normalization | Not obtained. Counterexamples to auxiliary claims do not negate the target. |

## Evidence boundary

The inherited version boundary is Batch 3.2 at `5318328d10ccb2f469af4134f4d691abe71783bb` and Batch 3.3 at `f529cc566b7aaeec43d44eae9048e4701b6af027`, as specified by [the input](../input/README.md). Batch 3.3 has pending overlays beyond its front status page. Newer claims require a new commit locator and dependency assessment before adoption.

The endpoint Gaussianity argument and its all-order repair are additionally adopted from `4f7591a97d75f42cfaecf7561740dfea227d8fd7`, merged at `1f41f2bf68aa9701dfd1c5e3e26a1e5f2d86e336`, after the [fresh independent adoption review](../msg/endpoint-gaussianity-review.md). This review includes the dimension-specific multiscale proof, its finite primary-source inputs, and the repaired Lee–Yang deduction. The literal upper expression in ADC (6.44) is not an adopted all-order input.

The CJN auxiliary constrained-sign assertion has a recorded counterexample. The complete cumulant coupling-monotonicity statement is not thereby disproved, but its disputed proof is not an established input here. The current Hessian repair has a narrower conclusion. The [source reassessment](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/reassessment-2026-10-04.md) records the distinction.

Two inherited route restrictions matter immediately: the [fixed-dilation boundary obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-dilation-boundary-obstruction.md) rules out full-sequence smallness of its sufficient boundary criterion at fixed dilation; the [cycle budget](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-budget-variance-capture.md) rules out variance capture by independent preselected networks with the stated low cycle rank. Their existing self-review and finite-check scope is retained; neither is newly independently certified by this initialization.

## Completed investigation

The predecessor's [endpoint Gaussianity theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bubble-marginal-endpoint-gaussianity.md), checked in the [independent adoption review](../msg/endpoint-gaussianity-review.md), gives a new restriction directly on the complete target. Under `G(x)` comparable to `(1+|x|)^(-3/2)`, a three-dimensional annular current argument proves a logarithmically improved separated four-point tree bound. Collision estimates and the repaired Lee–Yang source inequality then make every normalized compact positive source asymptotically Gaussian, with signed mixed Wick errors tending to zero. The proof reconstructs source mixing and uses only the scoped finite current inputs from ADC; its four-dimensional limiting theorem is not imported. The target at `Delta_sigma = 3/4` would supply the required envelope and hence violate its own non-Gaussian requirement. Together with the earlier bubble obstruction, the necessary interval is now **`1/2 < Delta_sigma < 3/4`**. No exponent existence, positive defect within that interval, or negation of the original existential target follows.

The independently reviewed [tightness alternative](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md), at the same pinned commit, needs only an all-scale axial upper bound `G(n e_1) <= C n^(-3/2)`. That bound is equivalent to all-scale tightness of one fixed nonzero positive compact smear at normalization `N^(-9/4)`, and the critical Duminil-Copin–Panis inequality supplies the matching lower envelope. The resulting field family is tight in the strong Schwartz dual; every subsequential limit is a nonzero centered Gaussian field, with all mixed Schwartz moments converging. Under this envelope, any convergent sequence with an arbitrary deterministic positive scalar normalization likewise has a Gaussian limit, possibly zero. Full convergence still requires covariance convergence. Thus the endpoint contradiction already follows from the target's full law convergence and non-Gaussianity, without its separate moment or normalized-covariance assumptions. An upper bound on only selected scales does not suffice, and the actual model's all-scale endpoint envelope remains unproved.

The [marked odd-component theorem](../msg/native-pairing.md) strengthens the inherited odd-union comparison. A reversible path switch proves that the three correctly weighted source pairings retain at least two-thirds of physical current meeting as direct intersection of the two individual marked odd components. The constant is sharp on finite total-current allocation fibers. For a nonnegative source, let `delta = -kappa_4(M)/(2 Var(M)^2)` and let `theta` be that direct intersection probability under the original source-pair distribution. Then

