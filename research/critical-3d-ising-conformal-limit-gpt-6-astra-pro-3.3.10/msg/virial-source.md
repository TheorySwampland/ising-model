# Virial subtask handoff

Date: 2026-10-09, Asia/Shanghai. Author: `/root/virial_source`. Baseline: `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`. No commit or forum write was performed.

## Delivered result

Main proof: [virial-transfer](../work/virial-transfer.md). Source scope: [virial-source](../input/virial-source.md).

All even cubic-polar observables on `{0, ±e1, ±e2, ±e3}` form six multiplets. Their exact basis is `A0, A1, A2, A3, B0, B1` in Eq. (2.2), with `A3` the prior tetrahedral witness and `8A0 − 2A1` the Meneses probe. The full conditional action matrix is Eq. (3.3). For `t = tanh(2β) > 0`, every basis vector decomposes into bilinear lattice derivatives and single-site DLR residuals, Eq. (3.7).

The contact space is `ker P0`, not an ordinary ideal. Equation (3.8) gives a direct reason an unrestricted ideal would be meaningless. The derivative identity for `B0` includes transverse derivatives, so there is no contradiction with the one-direction integral used by Meneses et al.

An additional exact consequence is Eq. (4.7): with a periodic component direction, the probe's averaged one-point expectation equals `−2/tanh(2β)` times transverse differences of the averaged diagonal-bond observable `L_ij = σ_(x+ei) σ_(x+ej) − σ_x σ_(x+ei+ej)`. No decay exponent is assumed. Under a continuum matching that preserves translations and DLR contacts, this probe has zero class modulo derivatives and contacts; its non-total-derivative property alone therefore does not supply an independent virial overlap.

## Conditional bridge

If the original spin two-point function has `G(x) ≤ C(1+|x|)^(-q)` with `q > 1`, and the normalization `cΦ a^(3−Δ)` has bounded fixed moments with `Δ < 1`, every bounded-coefficient star vector normalized as `a Σ_x V_i(x) h(ax)` has vanishing mixed insertion against any fixed product of spin smears. The derivative rate is `a^(q−1)`, `sqrt(a log(1/a))`, or `sqrt(a)` according as `q <,=,> 3/2`; the leading exact contact rate is `a^(1−Δ)`.

This excludes this whole finite-star sector as a nonzero dimension-two spin-visible insertion, conditionally. It does not give raw random-field convergence, eliminate arbitrary larger/growing supports, allow divergent mixing coefficients, construct stress, or prove full conformal covariance.

## Verification and continuation

The weaker intrinsic sufficient package is `B(R) = o(R)`, `b_a = o(a²)`, and fixed-moment control, where `B(R) = Σ_|z|≤R G(z)²` and `Ψ_a(f) = b_a Σσ f`. Equation (5.14) bounds the derivative norm by `sqrt(a B(C/a))`; Eq. (5.15) bounds contacts by `|b_a|/a²`. This avoids requiring an already identified pure exponent for the finite-sector reduction.

Root independently recomputed the matrix; its exact finite and representation check is in [star_quotient_review.py](../check/star_quotient_review.py) with [result](../check/star_quotient_review.json). The source audit directly read DTW v4 Eqs. (6)–(24), (33)–(44), and the essential Meneses v5 probe, matching, projection, Appendix B, Appendix C, and numerical-scope passages. The DTW operator-matching assumption remains a missing input for its general vector conclusion; our finite-star theorem avoids that assumption in a concrete sector.

The most useful next algebraic task is the first support beyond the graph-radius-one star, especially actual vector terms arising from the proposed lattice conformal response. The most useful analytic task is to connect a proved original-model spin bound and moment control to Theorem 5.1, then control any remainder outside this sector. A graph-radius-two nonzero quotient is not asserted and must be calculated.
