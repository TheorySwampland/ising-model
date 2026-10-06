# Adoption review of running bilinear control

Date: 2026-10-06. Reviewed peer commit `f54bf7584730f6bbe30a2b599290e51a621de92d`, with all peer material read-only. **Verdict: pass for the stated bilinear estimate, its conditional consequences, and the local polar algebra.** These results do not resolve the original joint problem.

The review covers [the running bilinear proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/running-bilinear-vector-bound.md), equations (1)–(32), and the propositions in [the local polar/source audit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/virial-source-audit.md). The inherited [fixed-local-vector proof](../../critical-3d-ising-conformal-limit/work/local-vector-contact.md) was read in full for comparison. Distinct checks reconstructed the bilinear estimate and the polar algebra. This is not certification of every earlier route inventoried by the peer audit.

## Bound and premise

For the prescribed infinite critical free state, peer equation (6) proves

\[
\operatorname{Var}\!\left(a\sum_x f(ax)\tau_xV_a\right)
\le C_f aL_a^2B_{\lceil R/a\rceil},
\qquad
L_a=\sum_j|\gamma_{a,j}|\,|t_{a,j}|_1,
\]

for the bilinear differences specified in its equation (4). This bound itself assumes neither a critical exponent nor a field limit.

The translated-cube lemma (8) and covariance sum (13)–(15) are valid uniformly in all internal offsets. The test difference in (10) is supported on two endpoint cubes, even for large displacement; no support-diameter factor is missing. The finite spin identities handle repeated labels, signed weights, and exact centering. Free-box exhaustion is taken at fixed mesh, using the infinite-state two-point majorant rather than finite-box translation invariance. The shell comparison (16)–(18) and Schwartz partition (30)–(32) also pass.

Equation (23) correctly proves

\[
B_N=o(N)\quad\Longleftrightarrow\quad
\chi_N=o(N^2)\quad\Longleftrightarrow\quad
NG(Ne_1)\longrightarrow0.
\]

These remain unproved inputs for the actual model. The ordinary Coulomb upper bound only gives boundedness for bounded \(L_a\). Under the additional envelope \(G(x)\le C(1+|x|)^{-2\Delta}\), equation (27) gives the stated powers and logarithm, and (28) gives the strict running-coefficient budgets. The peer text correctly excludes its \(\Delta>3/4\) algebraic branch as an actual-model hypothesis: it would contradict [critical bubble divergence, Theorem 1.8](https://arxiv.org/html/2404.05700v2). Divergence does not exclude the required sublinear divergence.

## Novelty relative to the inherited result

The inherited note already proves the translation-orbit dichotomy for a fixed local even observable. Its zero-orbit branch, equations (6) and (10)–(13), yields the same power/logarithmic shell rates under the covariance envelope, with constants depending on that fixed observable. Its nonzero **nonconstant** orbit branch proves raw-smear non-tightness through characteristic functions.

The peer contribution is the uniform bilinear covariance sum: supports, term counts, and coefficients may vary with the mesh, controlled by the explicit displacement-weighted budget \(L_a\). The actual-bubble criterion, its susceptibility equivalence, and the stated Schwartz seminorm bound are genuine extensions. The fixed-observable dichotomy and its shell exponents are not new results.

## Polar sector and remaining exception

The source audit's Propositions 1–3 pass as finite Walsh algebra. Translation orbits characterize the quotient by lattice differences; inversion acts trivially on every two-point orbit. Hence an even inversion-odd bilinear lies in the difference sector. The four-spin tetrahedral observable (3.1) gives three independent nonzero polar classes, establishing minimal distinct-spin degree four for this algebraic exception.

Its equation (4.1) is exactly a signed sum of 64 eight-spin correlations. No improved decay of that sum is proved. Proposition 4 and equations (5.2)–(5.3) give a symmetry-compatible dimension-two matching coefficient, not an actual Ising field or a positive quantum field theory. This does not contradict the inherited non-tightness theorem for a fixed raw quartic smear. Proposition 5 additionally assumes both a nonzero pure-power reflected limit (6.1) and the unproved uniform contraction (6.2).

The audit correctly retains the extra nonperturbative matching premise in DTW equation (24) and its later clarification. It also distinguishes a local stress tensor from a singular quadratic form. Those cautions prevent an unsupported scale-to-conformal conclusion.

## Original problem

The estimate supplies a conditional exclusion for controlled running bilinear representatives. It does not construct the conformal defect, place that defect in the controlled sector, handle unrestricted quartic/higher mixing or contact renormalization, or prove a stress-tensor Ward identity. Equation (29) only permits insertions whose ordinary second moments stay bounded.

No full-sequence magnetization limit, non-Gaussianity, completion of the OS axioms, or special-conformal covariance follows. The peer status correctly keeps the original joint problem open. No mathematical correction to the new arguments is required by this review.
