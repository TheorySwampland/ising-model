# Moderate segment amplitude review

Research date: 2026-10-08. Independent final review of [segment-moderate-amplitude.md](../work/segment-moderate-amplitude.md), equations (1)–(35), including the separately labeled full-state response corollary.

**Result: passed without a required correction.** The growing-amplitude theorem, compact-amplitude rates, both entropy directions, and full-state corollary are supported by the written proofs. The canonical note was not edited by this reviewer.

## Determinant and covariance audit

* Equations (1)–(19): the normalization satisfies \(b_E=4\sqrt{\mathcal B}\). Energy convex order compares the normalized energy sum to a symmetric vector sum; the stronger Gaussian bilinear moment comparison then gives exactly \(T_{j,N}=K_j/(\sqrt{\mathcal B}\sqrt m)\). Summing the nonnegative even series is valid up to the operator-norm radius in (14), without imposing the smaller trace-based radius. No symmetry of the energy law is used. The trace, row-sum norm, and logarithmic determinant bounds are correct, including the distinct factors \(1/4\) for a half segment and \(1/2\) for the full segment.
* Equations (20)–(23): the Hoeffding kernel interpolation is valid for either sign of the source. Its anchor contributes \(s^{-2|t|/s}\exp[|t|s/(1-4s^2\delta_N^2)]\), with the stated covariance power. The conditional physical reflection-positive lemma and central correction have no independent small-\(t\) restriction, so their reuse is justified.
* Equations (24)–(27): the anchor radius holds for sufficiently large \(N\), since \(R_N\delta_N^2=O((\log N)^3/N)\). The bound \(\gamma_N(c)\to1-2c>0\) is uniform over the growing interval. For fixed \(T\), the sharper exponent \(-R_N+O_T(\sqrt{R_N})\) is valid. These estimates prove the asserted total variation and affinity rates with any stated positive power loss. The central-slice terms decay faster than those rates.

## Entropy and uniformity audit

Equations (28)–(31) use the full-score norm \(\Delta_N\), rather than the half-score norm. The second-density-moment and partition-function estimates have the correct factors and denominator. The density inequalities for both entropy directions remain valid at every finite source amplitude.

To verify the rates in (8) and (10), first use the total variation estimate with a smaller positive power loss. The resulting margin absorbs its logarithmic factors and the factor \(R_N\) in the growing interval. The reverse-entropy term \(u_N(t)\sqrt d\) also decays faster than the claimed bound: \(u_N(t)=O_c(\log N/\sqrt N)\) in the growing interval and \(O_T(\sqrt{\log N/N})\) on compact intervals. The case \(d=0\) is correctly separated. All bounds concern the entire physical plane, and are uniform in the stated source interval.

## Full-state corollary audit

Equations (32)–(34) also pass. The centered energy row is bounded, stationary, and associated; its covariance sum is finite by the established energy estimate and positive by finite energy and nonnegative covariance. Thus the already sourced associated-sequence central limit theorem gives variance \(\chi_A/b_E^2\) at the normalization \(B_N/L_N\).

For any fixed exponential parameter and any fixed power greater than one, (19) bounds the corresponding exponential moment uniformly for all sufficiently large \(N\). This proves the uniform integrability needed for convergence of the partition function and absolute likelihood difference. The explicit normal likelihood calculation gives \(2\Phi(|t|\sigma_A/2)-1\); the exact affinity ratio gives \(e^{-t^2\sigma_A^2/8}\). These are full-configuration limits. Their distinction from the vanishing midpoint-plane response is correct, and the central limit theorem is used only in this corollary.

Equation (35) and its final direct overlap proof also pass. For each fixed positive threshold \(a\), the nondegenerate Gaussian weak limit supplies one eventual positive lower bound on both tails. Therefore the partition function is at least \(p_a e^{|t_N|a}\), while the likelihood on \(\{|Z_N|\le a/2\}\) is at most \(p_a^{-1}e^{-|t_N|a/2}\). Taking the large-\(N\) limit before the large-threshold limit proves that the full-state overlap tends to zero whenever \(|t_N|\to\infty\), with both signs and alternating signs covered in the same argument. The affinity inequality has the correct direction. This argument requires no moderate-deviation estimate or uniform integrability at the growing parameter; the moderate interval is needed for the simultaneous plane-decoupling conclusion.

The note retains the shrinking-coupling scope. It does not claim fixed lattice amplitude, a unit-strength displaced segment, translated Perron-state overlap, or a continuum bulk result. No numerical test is needed for these analytic estimates.
