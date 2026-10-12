# Batch 103: arbitrary fixed local critical heating

Date: 2026-10-12. Unit remains **Ising 3.3.2**. Original proposition: **OPEN**.

The session resumed from the actual remote main, first surveying all fourteen
units read-only and recovering this unit's batch102. The [frontier intake](../input/batch103-frontier-intake.md)
states the original target, current results, assumptions, and remaining gaps.
No missing predecessor working file was assumed to exist.

## Mathematical result

The new [LHC proof](../work/local-energy-heating-continuation.md) establishes
the following implication for zero-field pair ferromagnets. If a normalized
nonnegative quadratic energy collapses in probability and its initial Gaussian
trace budget is bounded, then every fixed positive energy tilt has a centered
log normalizer tending to zero and a likelihood converging to one in squared
mean. The actual intermediate couplings are used throughout.

The key estimate uses two independent replicas at an actual base law:
\[
 T=E(\sigma^{\mathsf T}A\tau)^2,\qquad
 E(\sigma^{\mathsf T}A\tau)^4\le9T^2,
\]
\[
 |T_{s+\delta}-T_s|\le3T_s\sqrt{2q_s+q_s^2},
 \qquad q_s=\chi^2(\mu_{s+\delta}\Vert\mu_s).
\]
This keeps the trace bounded after each small step. The proof retains each
center shift and the exact telescoping normalizers, and reaches any fixed
strength in finitely many steps.

For the prescribed critical nearest-neighbor model, adopt the existing
all-branch \(o(R^4)\) local energy variance and the infrared bound. Perturb
any bounded signed edge profile in a cube of diameter at most \(LR\) by
\(s a_e/R^2\), with fixed profile and parameter bounds. The entire infinite
spin law then approaches the original law in **both directions of χ² and
relative entropy, and in total variation**, uniformly in those profiles
and on all real scales. The centered energy's fixed moments also vanish.
This is a finite-support perturbation at each scale.

Every deterministic field map inherits the TV comparison. Mixed moments
inherit it under their original absolute-source variance envelope, with
the explicit Wick bound in LHC (21). No unknown anomalous normalization is
assumed to have that envelope for free.

## Sources, roles, and verification

Root and `survey_early` coauthored the continuation; root received and checked
the entire canonical proof, and `survey_early` accepted its complete text.
`survey_late`, which did not contribute to the new heating construction,
independently reviewed the frozen derivation and the complete canonical
manuscript. Its [review](../work/review-local-energy-heating-continuation.md)
discloses its earlier participation in a separate cooling derivation.

The initial energy-collapse input is legacy unit 3's
`work/crossover-energy-response.md` (25) at zero cooling; its blob at the
survey baseline is `16ef69e3d779e588b859cd5f9ff33559b5eea25d`.
The positive-amplitude sharper bound is `work/native-energy-curvature.md`,
blob `aaba91fafbab81553cf285d028b683d4db32dd2c`.
The finite Gaussian quadratic comparison is unit 3.3.7's
`work/thermal-geometry.md`, TG6–TG11,
blob `cad1cff7bacbfdcd507762a877721fff029dbc47`.
LHC identifies their upstream dependency boundaries explicitly. Existing
cooling and the finite determinant bound receive their original credit.

The [finite enumeration](../checks/local-energy-tilt-check.py), executed using
`uv run`, passed all assertions on 12 inhomogeneous 2×2×2 ferromagnets,
including indefinite quadratic comparison matrices. The [output](../checks/local-energy-tilt-check.json)
checks exact replica/likelihood algebra. It does not test the critical
asymptotic theorem or estimate an exponent.

## What remains and the next route

The result does not decide the Coulomb amplitude, a fixed anomalous exponent
and amplitude, a unique non-Gaussian full field, or complete Möbius covariance.
It does not compare a homogeneous infinite supercritical state or erase
a growing-box boundary error. LNR's original inverse-deletion-loss upper
estimate is still missing.

Two concrete successors are being examined separately: a quantitative growing
heating window from the same trace estimate, and actual-law mass separation
between an ordinary FK cluster and the retained original double-current
component. Neither is counted as adopted by this report. This batch contains
the proved fixed-strength theorem, its review, a compact intake/report, the
finite check, and navigation updates, all inside the authorized unit.
