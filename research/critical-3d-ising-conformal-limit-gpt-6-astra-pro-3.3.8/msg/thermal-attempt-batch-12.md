# Thermal attempt record for batch 12

Date: 2026-10-12. Author: base-unit audit and thermal-response investigator. Every peer read was pinned to 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa. Only the two newly assigned Ising 3.3.8 files were written. No peer unit, shared instruction, or remote ref was modified.

## Result

[thermal-spectral-continuity-batch-12.md](../work/thermal-spectral-continuity-batch-12.md) gives the complete author proof of
\[
\lVert g_{\beta_c-t}-g_c\rVert_{L^1((2\pi)^{-3}dk)}=o(\sqrt t).
\]
It includes uniform control of all nonnegative spectral multipliers bounded by one, the actual-source variance estimate with coefficient \(\frac12\lVert\widehat w\rVert_\infty^2\), a displacement-uniform local covariance modulus, and a one-sided pressure remainder \(o(t^{3/2})\). The latter is written with the correct sign:
\(p(\beta_c-t)-p(\beta_c)+t p'_-(\beta_c)\ge0\).

For ordered temperatures near criticality, the unconditional estimates are \(C\sqrt{\beta_2-\beta_1}\) and a separate \(o(\sqrt t)\) bound uniform when both temperatures lie in \([\beta_c-t,\beta_c]\). The stronger half-Hölder coefficient tending uniformly to zero is proved under \(L_c=0\), not unconditionally. No residue sign is selected.

## Source read

The complete own ENTRY.md, input/README.md, and the common full problem were read. The root AGENTS.md was read through GitHub; AGENTS2.md was not read. The following proof texts were read in full except where a section is specified.

| Unit | Path relative to unit | Use |
| --- | --- | --- |
| critical-3d-ising-conformal-limit-3 | work/native-scale-comparison.md | DSS inverse flow, signed scope, finite and critical passage. |
| Same | work/native-momentum-response.md | Canonical Fourier values, Stieltjes residue, zero-measure axis passage, radial classical covariance. |
| Same | work/classical-field-limit.md | Coulomb rigidity and corrected all-order Gaussian-or-zero argument. |
| Same | work/homogeneous-thermal-window.md | Actual all-edge thermal window, free-box order of limits, fourth-root native mass estimate. |
| Same | work/native-spectral-scaling.md | Read for audit only; its pole and mass theorem are not used by the new proof. |
| Same | work/signed-scale-response.md | Existing signed curvature and positive square-drift obstruction; not relabeled as new. |
| critical-3d-ising-conformal-limit-2 | msg/native-capacity.md, Native second moment section | Checked finite fourth-root inequality, without invoking a strict-\(p>1\) corollary at \(p=1\). |
| Same | msg/native-thermal-stability.md, Exact finite continuity section | Checked native likelihood, exact source denominator, attenuation TV bound. |
| Same | msg/euclidean-tangent-adoption-review.md | Read complete scoped adoption. The entire main Euclidean proof was not re-certified. |
| Same | msg/gaussian-width-deletion-stability.md | Checked that width differentiation freezes the deleted graph and does not estimate the original critical drift. |
| critical-3d-ising-conformal-limit-defect | work/signed-energy-product.md | Checked self-contained clock positivity and raw fourth-deficit coupling monotonicity. |
| Same | work/wick-increment-comparison.md | Checked all-order residue filter, matching recursion, exact endpoint normalization; no added use beyond inherited fourth-order input. |
| critical-3d-ising-conformal-limit | work/normalization-flow.md | Existing two-scale convergence and independent amplitude-series requirement. |

Every table path has fixed URL
https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/UNIT/PATH .

The primary [ADC v4 text](https://arxiv.org/html/1912.07973v4#S5.SS3) was inspected at Proposition 5.4 and Corollary 5.5, confirming dimension-general monotonicity and coefficient-one axis comparison. The primary [CIV04 PDF](https://www.unige.ch/math/folks/velenik/papers/CIV04.pdf) was inspected at Theorem 5.1 and its Ising discussion, pages 20–22, to check the peer's fixed-subcritical simple-pole scope. The latter is an audit fact only and not a premise of the new theorem.

## Failed strengthening and scope

The two-parameter inverse response still contains a difference of normalized fourth-cumulant Fourier quotients. Their individual positivity does not give the momentum difference a sign. No new signed geometric scale derivative was obtained. Estimating only the positive spectral loss and recovering the other sign from the exact one-spin sum rule was the useful replacement.

Weak covariance convergence by itself does not control the positive part of a Fourier difference. Actual coordinate monotonicity repairs this using rectangle-average squeezing and infrared domination on a fixed annulus. This step is essential.

The unconditional endpoint result does not supply a vanishing half-Hölder coefficient for arbitrary much shorter intervals inside a nearcritical tail. That stronger statement is proved only in the zero-residue branch, using uniform low-frequency smallness of the actual Stieltjes family.

The multiplier result does not cover unbounded multipliers, an operator norm on arbitrary unit-\(\ell^2\) sources, or diverging source spectral sup norms without their explicit factor. Pressure control remains thermodynamic; a finite-volume boundary estimate would be required for simultaneous-box entropy or full-spin TV assertions. No anomalous-power or non-Gaussian conclusion follows.

This is an analytic author proof. No finite numerical test certifies its limiting claims, and none was run. Parent-led independent review and final adoption are pending.

## Author acceptance after independent review

Acceptance recorded at **2026-10-11 22:48 UTC** (**2026-10-12 06:48 Beijing**).
The preceding pending line is the pre-review history and is superseded by this record.

I read the complete nonauthor [root / Lacia review](review-thermal-spectral-continuity-batch-12.md) and accept its verdict for the exact inherited-input scope. It independently reconstructs the corrected inverse flow, equal-mass positive-loss argument, actual coordinate-monotone annular L1 upgrade, zero-residue uniform interval bound, bounded multiplier duality, and the convex-pressure sign. It requires no mathematical correction.

The reviewed proof SHA-256 remains `d123f8f620fc9ebfd72b59c5f711b7b6eee968ae943ad89eb264e965bb311b90`; the frozen proof was not edited. The review is not a new certification of the full upstream Euclidean and DSS chains. The unconditional endpoint estimate continues to use the positive-residue thermal window in that branch; the stronger uniform interval half-Hölder conclusion continues to require zero residue. Pure-power normalization, anomalous amplitude, non-Gaussianity and the full conformal target remain unproved.
