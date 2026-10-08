# Review of the periodic kink pressure cancellation

Research date: 2026-10-08. **Verdict: PASS.** The complete actual source [periodic-kink-ward.md](periodic-kink-ward.md), equations (1)–(15), was independently read and reconstructed. No mathematical correction is required. The result is a finite-difference pressure comparison; it does not require differentiating an infinite-volume pressure.

## Actual source and pressure

With the cut convention in the source, moving kink \(i\) one row right replaces its first right-plateau row by the left plateau. Thus the increment is exactly \(\delta_i=\kappa^{i-1}-\kappa^i\) on row \(z_i=t_i+1\). The rows are distinct modulo the period. A minimum cyclic gap of at least two permits any subset of these unit motions without crossing or deleting an intermediate plateau.

Every source interpolation is supported on distinct physical rows and is a convex interpolation between two admissible palette fields. The full mixed coupling field therefore remains critically dominated. The actual sign-field closure is retained; closure of marked line positions alone would not be sufficient.

At fixed transverse width, a finite changed sequence of complete periods has a transfer expression between positive exterior vectors. The positive period matrices have nonzero Perron amplitudes at those exteriors. Consequently its logarithm divided by the number of periods tends to the difference of the two period Perron log eigenvalues, as asserted after (3). The established periodic packet error is uniform in transverse width for each fixed period and packet. Fixed-insertion local convergence therefore identifies the finite-width pressure limit with the canonical pressure in (3).

## Periodized mixed comparison

For source types \(i\ne j\), copies with period-index difference \(r\) have longitudinal row distance \(|z_j-z_i+rT|\). Both endpoints of each transverse edge lie in that row, so each of the two crossed propagator products is bounded by \(K^2/|z_j-z_i+rT|^2\). The coefficient sum is \(b_i b_j\), giving the factor \(2K^2b_i b_j\) in (4).

Among two sets of \(N\) consecutive period copies, the number of ordered copy pairs with difference \(r\) is exactly \((N-|r|)_+\). Integrating the signed covariance comparison in finite free volumes, removing volume boundaries at fixed finite sources, and then dividing by \(N\) gives the normalized pair count \((1-|r|/N)_+\). The full periodized series is summable and bounds these counts uniformly. Taking the four packet pressure limits proves (5), including a previously inserted disjoint source set \(C\). This argument never applies a prescribed-boundary covariance inequality or assumes a pressure Hessian.

The kernel is symmetric under exchanging \(i,j\) and changing \(r\) to \(-r\). It has no zero denominator, since the two source phases differ modulo \(T\).

## Telescope and translation

Add the indices of \(S\) one at a time. At each step, (5) compares the newly added singleton with the union of the preceding indices. Each unordered pair is then counted once. This proves (6) with precisely \(\sum_{i<j}\mathcal K_{ij}\), without an extra factor or an accumulated dependence on the size of the preceding set.

The full periodic point set has adjacent spacings at least \(d\). Its \(n\)-th point in either direction is at distance at least \(nd\). Removing the other copies of type \(i\) only reduces that sum, so (7) is valid. Summing the row bound and dividing by two to count unordered pairs gives the constants \(4\zeta(2)\) and \(2\zeta(2)\) in (8).

Moving every cut by one row changes the actual field to \(\kappa(z-1)\). In finite width, its sharp period product is a cyclic rotation of the original product. The row factors are invertible, so these products are similar and have exactly equal Perron eigenvalues. Thus \(P_W(E)=0\). The fixed-period packet passage proves \(P(E)=0\) in the canonical state. This establishes (9) without an infinite partition-function quotient.

Equations (6), (8), and (9) give the signed cancellation (10). The absolute value is outside the sum; the proof does not establish the same estimate for \(\sum_i|F_i|\). Each isolated plateau contribution is \(\ell_{i-1,W}-\ell_{i,W}\), with the sign fixed by the added left-plateau row. These contributions sum to zero around the closed word, both in finite width and in the canonical limit. Hence the same cancellation applies after the individual plateau terms are subtracted.

The complementary relation (12) is the case \(I=S\), \(J=E\setminus S\) of (5), together with \(P(E)=0\). If the first subset preserves every palette occupancy, the complement does also because the full translation preserves all occupancies. Its zero plateau term is therefore exact, without assuming equal plateau pressures.

## Balanced individual increment

For the balanced binary word of period \(2d\), the actual transverse involution exchanges the two fields and reverses their one-bond source. Combining it with a longitudinal translation by \(d\) restores the background and sends one rightward unit kink move to the other. Canonical uniqueness gives equality of the corresponding pressures. The same symmetry applies in the stated compatible free cylinders, where the involution preserves the transverse set. It is not asserted for arbitrary finite free sets.

There are two source types at separation \(d\). Their simultaneous move is a translation, and their individual pressure increments agree. Therefore the two-source rectangle gives \(2|F_1|\le\mathcal K_{12}\). The exact series is

\[
\sum_{r\in\mathbb Z}|d+2dr|^{-2}
=\frac{2(1-1/4)\zeta(2)}{d^2}
=\frac{\pi^2}{4d^2}.
\]

Substituting \(b=2\beta\) gives exactly \(\pi^2\beta^2K^2/d^2\) in (14)–(15). The unit motion changes the duty cycle from \((d,d)\) to \((d+1,d-1)\), up to field exchange, while retaining the total period \(2d\). The condition \(d\ge2\) keeps both runs nonempty. The two compatible plateau pressures agree, and the canonical straight-line pressure difference vanishes, so this is an uncorrected physical pressure increment.

The absolute values of these particular increments are summable as \(d\) varies. This statement compares an imbalance move within each fixed period; it does not control the difference between the pressures of two different balanced periods. The source correctly distinguishes this symmetry consequence from an improved bound on every individual force or an isolated ribbon force.

All new claims are retained within the actual closed periodic sign geometry. The comparison proves neither a generic one-logarithm ribbon bound nor a continuum displacement normalization.
