# Root integration review: Ising 3.3.8 batch 02

Date: 2026-10-08 UTC. This record supplements the five individual independent proof reviews. It records the integration choices and the additional finite obstruction without rerunning already settled diagnostics.

## Proof boundaries checked by root

Root read the complete cell, contact/curvature, FK trajectory, cell trajectory and tetrahedral-source manuscripts. The full original ENTRY and two input texts were also read again; their model and quantifiers remain unchanged. Root authored the cell theorem and independently reconstructed the other manuscripts' relevant equations; the cell theorem itself was independently reviewed by the FK investigator.

For the contact kernel, root checked the fixed-period DLR identity, the zero Fourier mode and the factor \(L^3/r^3\), the sign of the gradient correction, and the fixed-grid dilation rule. Root also checked that the nested projection kernel is entrywise nonnegative for the specifically ferromagnetic conditional law, in addition to its Hilbert-space PSD order. Its phase average has a nonnegative Fourier increment by PSD, while its spatial coefficients are nonnegative by FKG; those two arguments cannot substitute for one another. The spectral sum is \(L^1\) by the sum of its diagonal masses, not by an assumption that \(G\) is summable at criticality.

For the FK path, root checked the exact same-law normalization jets, the dimension-independent Hilbert trace budget, the fourth-order line remainder, and the fixed retained set on a complete physical-scale interval. Root directly differentiated both the conditional characteristic function and the fourth cumulant: the response coefficients are \(12\) and \(-8\). The complete covariance velocity stays present even though its expectation is zero. The finite covariance-only example uses an actual dilation of one fixed probe.

The cell path corollary has a separate independent review. Root additionally checked that its maximum cell proxy comes from the cell volume \(r^3\), that the local Gaussian operator difference is the exact sum of positive rank-one spatial differences, and that no derivative of the adaptive spacing is taken. Its construction works for every fixed probe/jet choice without changing the Gaussian cell variables.

The detailed independent root algebra for the source theorem is in the separate source review. The positive theorem remains confined to the equal-weight quartet with the signed direction supported on that quartet. Its exterior identity does not receive the sign of its vacancy term from translation averaging.

## A compatible schedule

The report uses the dyadic-rounded spacing
\[
r_j=2^{\lfloor\log_2(2^j/(1+j))\rfloor}.
\]
After a finite initial segment this is at least two, is comparable to \(2^j/(1+j)\), and is nested: the quantity \(j-\log_2(1+j)\) increases by a number between zero and one, so its floor increases by zero or one. Thus \(r_j\mid r_{j+1}\).

Every individual approximation theorem allows this integer choice. On the scale interval \([2^j,2^{j+1}]\), the cell grid is held fixed. The cell and local covariance errors are respectively \(O((1+j)^{-3/2})\) and \(O((1+j)^{-2})\). Taking \(J_j=\lceil(1+j)^2\rceil\) makes the FK response error \(O((1+j)^{-2})\). Taking \(N=3\) in the convolution approximation makes its curvature error \(O((1+j)^{-3})\), which has a summable first logarithmic weight across these intervals.

This use of a common schedule is an application of the proved bounds. It supplies no estimate for the evolution of the remaining grid predictor, its random covariance, or the retained FK response.

## Independent check of the added fourth-moment obstruction

Root fully read the added cell-fourth-response note and reconstructed its computation. With \(\tanh J_{AS}=1/2\), \(\tanh J_{BS}=4/5\), the observed spins agree with probability \(7/10\). The conditional center mean is then \(13A/14\); in the other case it is \(-A/2\).

For \(P=wA+m\), the centered residual has third moment \(-2m(1-m^2)\). Expanding the conditional fourth moment around \(P\), with the same Gaussian variance, gives
\[
\Delta_4=8w\,\mathbb E[A m(1-m^2)]+2\mathbb E(1-m^4).
\]
The two conditional cases give
\(\mathbb E[A m(1-m^2)]=-9/392\) and
\(2\mathbb E(1-m^4)=2529/2744\), hence
\[
\Delta_4=2529/2744-9w/49.
\]
This yields the two opposite signs in the note. The common variance is \(w^2+w+1\); at \(w=6\) it is 43 and the original fourth moment is 1957. The 45 author assertions are finite exact calibrations and were not rerun without a discrepancy.

The obstruction is accepted as a method counterexample on a finite unequal-coupling ferromagnet. It does not refute an original critical-model assertion. Its role is to prevent a future unproved one-sided Binder inference from the absolute Gaussianization error.

## Failures and status

The source investigator's single additional six-body candidate at \(t=1/100,\varepsilon=1/625\) failed the requested four-point Lebowitz condition. It is retained as a failed attempt, not upgraded to a counterexample satisfying that condition. No parameter scan followed.

All claimed infinite-state results are analytic consequences of their displayed assumptions and audited sources. Finite checks, floating optimization non-findings, source boundaries and incomplete peer-overlap reads remain separately labelled. No exponent, nonzero fixed amplitude, full-sequence field law, non-Gaussian limit, or full conformal/OS conclusion is claimed.
