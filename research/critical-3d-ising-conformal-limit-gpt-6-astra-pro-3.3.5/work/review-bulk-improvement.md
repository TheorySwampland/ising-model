# Independent review: finite-range pairs and local improvements

Date: 2026-10-07. Reviewer: research lead, independently of the author of [bulk-improvement.md](bulk-improvement.md). The complete manuscript and its finite check were read. The result is correct with its stated bounded-range, bounded-source, and nonzero interior-coefficient assumptions. A wording clarification makes the physical inverse-temperature range explicit as \(0\le\beta<\infty\).

## Conditional pair proof

The coefficients in the observable are first collected by unordered spin pair. This is essential: a telescoping zero cannot be assigned a positive coefficient-square mass by counting an uncollected expansion. For range \(R\), at most \(N_R=|B_R|-1\) observable pairs meet any site. Counting both endpoints and their radius-\(R\) neighborhoods gives the stated safe coloring bound \(q_R=1+2|B_R|N_R\). A color class retains at least a fraction \(1/q_R\) of the collected square mass.

Distinct retained pairs have all endpoint distances greater than \(R\ge1\). Consequently, after conditioning on their exterior, both the nearest-neighbor Hamiltonian and the range-\(R\) quadratic observable split into separate two-spin blocks. This is a finite-set DLR argument and remains valid in the specified infinite-volume free state. It does not change the interaction range of the Ising model.

Each two-spin block meets at most twelve Hamiltonian edges. Its conditional exponent has oscillation at most \(24\beta\), so its density relative to the uniform four-state measure is at least \(\kappa_\beta=e^{-24\beta}\). For a block polynomial \(P=cst+\alpha s+\gamma t\), minimizing the squared distance to constants and using the three orthogonal uniform Walsh functions gives

\[
\operatorname{Var}(P\mid\mathrm{out})
\ge \kappa_\beta(c^2+\alpha^2+\gamma^2)
\ge \kappa_\beta c^2.
\]

The unconditioned variance follows by conditional independence and total variance. The characteristic-function argument is separate and is needed for non-tightness: with \(|P|\le M_R\) and an independent conditional copy \(P'\), the estimate \(1-\cos u\ge2u^2/\pi^2\) for \(|u|\le\pi\) gives

\[
\left|\mathbb E(e^{itP}\mid\mathrm{out})\right|
\le\exp\left[-2\kappa_\beta t^2c^2/\pi^2\right],
\qquad |t|\le\pi/(2M_R).
\]

The square root is taken after the independent-copy estimate; this checks the factor two in the final exponent. Multiplication over blocks and averaging the exterior gives exactly Proposition 1.1. As the square mass diverges, every fixed sufficiently small nonzero frequency has limiting modulus zero. A tight subsequence would have a probability characteristic-function limit continuous at zero, an impossibility. Deterministic centering changes only the phase. Divergent variance alone is not used for this conclusion.

## Exterior terms and improvement support

Proposition 2.1 conditions on the exterior of selected interior pairs, not merely on the exterior of the physical region. An arbitrary real observable depending only on spins outside that physical region is therefore fixed in the conditional integral. Its size, variance, and correlations with the raw stress have no bearing on the modulus estimate. The coefficient lower bound for at least a constant times \(a^{-3}\) interior pairs supplies the uniform exponential decay.

For the improvement, the central difference is skew-adjoint in lattice counting measure. Two differences therefore transfer to the compact source with a plus sign. Every constant component of the source has exactly zero second difference wherever the stencil stays in its constant region. There is no continuum Taylor approximation in this step.

If \(U_0\Subset U\), the physical gap between \(U_0\) and the source transition is positive. The assumption \(a\ell_a\to0\), with the extra two lattice steps from the stencil, ensures that every local observable with a nonzero transferred coefficient depends only on spins outside \(a^{-1}U_0\). The improvement is thus an exterior term of Proposition 2.1. Its coefficient may diverge arbitrarily with the mesh, since its dependence on the retained spins is identically zero. The same proof works for finitely many positive-order finite-difference counterterms whose local support radii shrink in physical units.

The source must contain a constant region where the collected raw coefficients retain the stated lower bound. Non-derivative mixing that cancels those coefficients, a support radius that does not shrink in physical units, or a definition solely through contact-renormalized Schwinger insertions is outside the theorem. The result consequently does not rule out a continuum stress tensor or prove the nonexistence of a trace improvement.

## Reproducible verification

The reviewer independently ran `uv run --no-project check/bulk_improvement.py`. All assertions passed. The eight-site path calculation covers all 256 spin configurations and sixteen exterior conditions, preserving the exact block factorization for a range-two observable. Its minimum conditional variance is \(4483/4050\), above the deliberately conservative bound \(17/65536\). The periodic thirteen-cubed calculation verifies the summation-by-parts sign with a nonzero value \(3/2\), and checks that all twenty-seven interior single-spin flips leave the improvement unchanged. The exact support proof above covers arbitrary simultaneous changes; the finite flip check is not its substitute.

The report is [bulk_improvement.json](../check/bulk_improvement.json). These finite examples verify coefficient organization, signs, and support separation. They do not estimate a critical exponent, a continuum stress, or a Ward-defect decay rate.
