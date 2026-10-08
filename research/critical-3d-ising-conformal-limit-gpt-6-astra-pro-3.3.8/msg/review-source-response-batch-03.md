# Independent review of the all-real source and reset-bracket proof

Unit Ising 3.3.8, batch 03. Reviewer: root. Author: source-response branch. Date: 2026-10-08 UTC.

**Reviewed complete manuscript:** [source-response-batch-03.md](../work/source-response-batch-03.md), SHA-256
517cc4ab0a11c95ec9b17673245382989471cd91dcd3650ac90fec102783037d.

**Decision:** pass at the displayed scope; no required mathematical correction. Root coordinated the research directions and discussed consequences, but did not write this manuscript's pressure, entropy or reset-bracket proofs. The review below separately reconstructs them. It does not count the author's finite calibration as an independent proof of the critical estimates.

## Pressure and its quantifiers

For every fixed boundary and real tilt, the conditional cell remains a finite ferromagnetic pair-Ising model with real, possibly signed fields. DSS and conditional FKG apply at that tilted field. Schur's estimate bounds the scalar variance by the same deterministic \(a_C\); integrating along an arbitrary real displacement gives a centered subgaussian bound at every tilt.

Integrating its two-sided tail gives \(E_tY^4\le16a_C^2\). Combining this with \(E_tY^2\le a_C\) gives \(|E_tY^3|\le4a_C^{3/2}\), and summing the independent conditional cells yields \(|K_r'''(t)|\le4S_r\). Taylor integration gives exactly the constants \(2/3\), \(2\), and \(4\) in SR4. This is an all-real bound, not a local expansion with a hidden compact-source constant.

For each fixed physical scale the Schwartz source is absolutely summable and hence bounded. The cell truncations converge uniformly as random variables, and their moment-generating functions and fixed derivatives converge on compact real source intervals. The summable uniform third-derivative bound then passes to the infinite collection of cells. A countable exhaustion of the real source line gives the claimed simultaneous version. Nothing differentiates an integer grid choice or the physical scale.

## Same-grid entropy and nested pressure

The relative-density formula SR10 compares two laws on the identical observed-grid sigma-field. With \(h(u)=\log E_{\widehat\pi_t}e^{u\rho}\), the range \(\rho\in[-\delta,\delta]\) implies \(h''(u)\le\delta^2\). The two entropy expressions have the correct orientations:
\[
 D(\pi_t\Vert\widehat\pi_t)=\int_0^1u h''(u)\,du,\qquad
 D(\widehat\pi_t\Vert\pi_t)=\int_0^1(1-u)h''(u)\,du.
\]
Both are at most \(\delta^2/2=2S_r^2|t|^6/9\). Pinsker, with total variation equal to the supremum over events, gives \(\mathrm{TV}\le\delta/2\). The proof does not compare a discrete full-source law directly with a continuous Gaussian law.

The conditional total-variance term in SR12 is necessary and retained. The tower equality for \(e^{K_r}\) is exact, and bounding the two endpoint remainders before taking logarithms proves SR14 with \(\delta_r+\delta_s\). No sum over intermediate grids is needed. SR15 contains \(E[Q_r\mid\mathcal F_s]\); it correctly avoids a false positivity claim for a difference of realized conditional variances.

## Actual conditional-cell reset calculation

The auxiliary process resamples each whole conditional cell at rate one. Conditional stationarity and independent clocks give \(\mathcal L U=-U\). A reset has conditional squared jump \(q_C+U_C^2\), so SR18 is the predictable bracket of the displayed martingale.

For the centered square of one cell source, the time covariance is exactly \(e^{-|u-v|}\) times its static variance. Integrating over the square \([0,T]^2\) gives \(2(T-1+e^{-T})\). Independent cells therefore give the equality in SR19, and the fourth-moment bound gives its factor \(32\). The final bound uses \(\sum a_C^2\le A_r\sup a_C\) and \(T-1+e^{-T}\le\min(T,T^2/2)\).

The conditional Dirichlet convention has no missing factor: \(-E[X\mathcal L X\mid\mathcal F_r]=Q_r\), while the pointwise carré du champ is half the squared-jump rate. Summable absolute source weights and bracket expectations justify countably many independent reset cells and the stated \(L^2\) martingale passage.

This resampling clock is an auxiliary construction. The proof supplies neither a mixing estimate for single-site Glauber dynamics nor a relation between its time and physical dilation.

## Failed inference and finite verification

The rejected \(Q_r>1\) upper-tail proposal for a nonnegative unit-variance probe is indeed vacuous: its empty event follows directly from the pointwise DSS covariance upper bound after multiplication by nonnegative source coefficients. For signed probes, that step has only the absolute/Schur envelope, not necessarily the original signed variance. The correction is retained openly.

The entire reset checker and its result were read. Its 900 exact rational assertions cover one signed source tilt, the finite conditional reset generator, squared-jump rate, centered-square eigenfunction, two-cell tensorization, and Dirichlet convention. The generator eigenfunction determines the time covariance analytically; no time discretization is used. Root did not rerun this already successful targeted check or any old checker, since the independent analytic reconstruction above leaves no concrete numerical risk requiring another execution.

The fixed pure-power normalization, retained physical-scale law, full-sequence uniqueness and complete non-Gaussian conformal target are not proved by this manuscript. Its quantitative pressure and bracket estimates are adopted with those limitations.

