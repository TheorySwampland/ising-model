# Junction longitudinal localization review

Research date: 2026-10-08. **Verdict: PASS.** The research lead read the complete actual [source](junction-longitudinal-localization.md), reconstructed every equation (1)–(20), and checked the inherited interfaces in the plane, conditional-junction, and Ward-response notes. The source's final wording that the bridge error is bounded by the profile deficit, and its explicit \(K_{\rm IR}\ge1\), were also read. No correction remains.

The reviewer assigned the research question but did not develop the new binary-field, longitudinal-tail, or compact-operator arguments. This audit is separate from the source's disclosed developmental checks. No old verifier, numerical scan, or mathematical proof was rerun.

## Spatial tail

Every anchor-to-probe separation is at least \(\max\{r,|x-1|,|z-1|\}\). The arbitrary-pair signed energy theorem permits the depth probes, which need not be interaction bonds, and repeated vertices. With \(K\ge1\), the cap in (2) also covers the coincident case.

The two longitudinal tails contribute the factor four in the finite-strip bound. The transverse complement is controlled by the existing depth-uniform modulus. The infimum in (3) is nonincreasing, and choosing \(M=\lfloor\sqrt N\rfloor\) proves (4) with the stated constant twelve. No power rate for critical plus-boundary magnetization has been inserted.

Both plateau differences in (5) start at longitudinal distance \(N+1\) from the anchor. The conditional discrepancy mean is exactly \(R/v_0\), so the expected-count and complete-allocation-tail total-variation bounds (6)–(7) follow from one ordered coupling. The relocated-junction factor \(s/2\) is also correct. These are allocation marginals, without an inferred physical-spin coupling or infinite-halfspace factorization.

## Binary covariance lemma

Conditional FKG and conditional stochastic order make all three terms of (8) nonnegative. Under a tilt \(hZ\), the derivative of \(p_h\) is \(2p_h(1-p_h)\). The three mixing weights have logarithmic derivatives \(2(1-p_h)\), \(-2p_h\), and \(2(1-2p_h)\). Their absolute values are at most two, proving (9). Its covariance-zero case uses the nonnegative coefficient decomposition; no division by zero is required. Repeated coordinates and deterministic conditioning are handled correctly.

Cumulant symmetry then proves the minimum in (10). This is an absolute bound, not allocation GHS or conditional-covariance ordering. Finite modular field tilts preserve the lattice condition, while finite local convergence passes the bounded moment statements. The source explicitly distinguishes arbitrary allocation tilts from critically dominated nearest-neighbor physical sources.

The actual anchor midpoint has equal probabilities of \(X_1=\pm1\). Its third cumulant is half the conditional covariance difference because the conditional-mean product terms cancel. Its anchor covariance is \(R/v_0\). Thus the factor \(4/v_0\) in (12) follows exactly; the original junction's quadratic correction has not been dropped.

## Half-diagonal and profile

Bounding the minimum in (12) by the farther anchor gives

\[
\sum_{r\ge L}|\Delta(r,r+k)|
\le\frac4{v_0}\sum_{j\ge L+k-1}K_j.
\]

This uses no monotonicity of \(K_j\). The inverse-square tail and the domain \(L+k\ge3\) give (13) and (15).

The inherited exact relocation identity has the sign
\(C_J(r,r+k)-C_J(r-1,r-1+k)=b\Delta(r,r+k)\).
Its finite telescoping base is \(C_J(1,1+k)=K_k\). The accepted profile identity is \(a-m_j=s\sum_{i\ge j}K_i\). Combining these with \(sv_0=2b\) gives precisely the profile-error bound \(2[a-m_{L+k-1}]\) in (14).

The improved absolute truncation does not identify the signed half-diagonal at the inverse-square scale. Taking this upper envelope to be \(o(k^{-2})\) still requires \(L/k^2\to\infty\), where the retained growing junction covariance has no established comparison at the required scale. The source preserves that limitation.

## Compact difference form

Squaring (12) and using \(\min(R(a),R(c))^2\le R(a)R(c)\) gives (16). The exact plane masses and \(sv_0=2b\) reduce its coefficient to \(4\sqrt{g_rg_q}/b\). Cauchy–Schwarz on the product index set proves (17), defining only the difference form on infinite \(\ell^2\) profiles.

The two omitted regions in (18) cover every removed matrix entry. Their overlap can be counted twice for an upper bound. Substituting the transverse and longitudinal response tails gives the constants in (19) and (20). Finite rectangles then converge in Hilbert–Schmidt norm, proving compactness. Positivity, trace class, and existence of either individual infinite-profile covariance are correctly left unclaimed.

All new conclusions are at the actual critical junction. Neither native inverse-square little-o decay nor the vector's second inverse-gap endpoint is reported as proved.

## Canonical promotion

The research lead inspected the complete source-to-canonical diff for [the promoted theorem](../work/junction-longitudinal-localization.md) and the exact added paragraph in [junction-conditional-response.md](../work/junction-conditional-response.md). The mathematical text and all twenty equations are identical to the reviewed source. The only canonical changes are destination-relative links and the review-status paragraph. Those links and the final status paragraph were read and checked. This comparison verifies the whole promotion without rerunning the proof.

The single historical pointer states the absolute half-diagonal tail, profile-error bound, longitudinal plane modulus, and compact difference-form scope correctly. It keeps the unresolved growing-covariance and spectral endpoint limitations. Both the canonical promotion and the pointer pass without correction.
