# Research status

Unit: Ising 3.3.6. Opened 2026-10-09. Initial current-main read: `58f69d8277dea1d611613445dac54b24bf2ee52d`. Frozen predecessor: `11f4cb071a9f4fc96087f31676fd34b64c152979`. The [full intake](../input/intake.md) records the complete entry read and concurrency boundary.

The complete original non-Gaussian conformal scaling-limit proposition is **unresolved**. No rigorous negation for the exact prescribed model has been obtained.

## Accepted finite and critical progress

| Result | Strongest claim and scope | Evidence |
| --- | --- | --- |
| Physical source information | Same-smearing allocation source has entropy at most \(\log(3-\delta)\le\log3\), and every likelihood moment is bounded by \((2k-1)!!\). The full-allocation reveal gives the original nonnegative fourth-deficit telescope in finite volume and in the actual critical free state. The infinite conditional factorization is proved by an averaged free-FK boundary coupling and actual colored-cluster nonpercolation. | [Proof](../work/query-bridge.md), [independent review](../msg/query-bridge-review.md), exact finite `check/query-bridge-check.py`. |
| Two-observation response | Exact odd projection minus an explicit even-mode square; for sufficiently separated vertices, a two-site lower certificate follows with the original source. No many-site sum is inferred. | Equations (30)–(34) in the [same proof](../work/query-bridge.md). |
| Critical collar response | Original-average physical response and support-bridge count are at least \(cR^{-6}\); its inherited logarithmic fourth-response floor is \(cR^{-23}\). The original weights, window, tangent coordinate, and free-limit order remain. | [Proof](../work/endpoint-bridge.md), [independent review](../msg/endpoint-bridge-review.md). |
| Axial limitation | A positive spectral sequence obeys the given axial reflection and envelope inputs, but violates a uniform \(d_n\ge cg_n/n\). No complete spatial Ising realization is claimed. | E15–E16 in [the endpoint proof](../work/endpoint-bridge.md), same independent review. |
| Energy-record boundary | A real finite cubic ferromagnet has a negative complete-parity/physical-energy source insertion. Along an exact tree family, full positive source-law KL tends to zero while the fixed pair-normalized fourth amplitude loses any prescribed power. | [Proof](../work/energy-bridge.md), [independent review](../msg/energy-bridge-review.md), exact `check/energy_bridge_exact.py`. |
| Generic soft-source limitation | A symmetric product construction retains conditional association and all the numerical likelihood-moment ceilings, while both self-information budgets stay positive and the mutual deficit tends to zero. It is an abstract calibration, not the actual Ising source. | [Proof](../work/soft-source-information-boundary.md), [independent review](../msg/soft-source-information-review.md). |

## Completion obligation

| Original requirement | Current position |
| --- | --- |
| Exact critical nearest-neighbor free state | Retained as the target; auxiliary finite graphs are labeled separately. |
| Existential pure-power exponent and normalization | Not established. |
| Full-mesh convergence in \(\mathcal S'(\mathbb R^3)\) | Not established. |
| Every real Schwartz mixed moment | Not established for the required full limit. Finite likelihood moments are a different object. |
| Non-Gaussian limiting spin law | No positive macroscopic fourth-deficit lower bound has been proved. |
| OS regularity, Euclidean invariance, symmetry, reflection positivity, clustering | Not established as a package for the target limiting field. |
| Smooth separated correlations and exact Riesz two-point normalization | Not established by this unit. Peer conditional regularity is not silently assumed. |
| Full admissible Möbius covariance | Not established. |
| Rigorous negation of this exact statement | Not obtained. |

## Next estimate

The most useful new reduction is the physical source with its marks integrated out. It removes an auxiliary logarithmic source-certification cost, but still needs a quantitative comparison between its odd response and common even fluctuation. The exact two-site formula offers a starting point; all generic information-only shortcuts remain insufficient.

The energy branch is separately testing whether the one-source/three-source geometry of the original collar changes physical-energy positivity on a minimal loop. The endpoint branch should now seek a new spatial/reflection input or a controlled amplitude transfer; the volume-count improvement alone has reached its natural limit.

No new evidence supports enlarging the generic finite-graph sweeps. Their code and outputs are retained in the [attempt record](../msg/global-transfer-attempt.md), with no theorem claim. The [research direction](../msg/research-direction.md) records these decisions and the next unresolved question.

## Publication

The [first batch record](batch-01.md) fixes the accepted proof scope and independent review boundary. Publication uses the observed current `main` tree, adds only this unit's new paths, and advances the branch without force under an expected-head check. Concurrent work remains in the parent tree. A later batch records the resulting commit identifier, which cannot be embedded in the commit that creates this record.
