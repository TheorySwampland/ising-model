# Radial source record

Unit: Ising 3.3.9. Batch 09. Author: root. Date: 2026-10-09.

## Decision

The four new 3.3.7 radial manuscripts were read completely at the frozen intake commit recorded in [intake-09.md](intake-09.md). Their conditional-radius expansion suggested that a growing source might be controlled in its own norm before controlling the entire sign law.

The first route expanded the diagonal and off-diagonal errors in \(E(r_x-1)(r_y-1)\), using [RE2] with diagonal order \(T^{-1}\) and distinct-site order \(T^{-2}\). It would give \(Q/T+W^2/T^2\), but would import a higher-order uniform expansion.

The adopted proof is shorter and independent of that expansion. Conditional Brascamp–Lieb gives covariance operator norm at most \(1/(T-D-B)\), at every real linear tilt. The exact coordinate identity
\[
 (T+d_x)E r_x^2-\sum_yK_{xy}E r_xr_y=T+1
\]
first bounds the maximal second moment and then, together with the same variance bound, proves \(|E r_x-1|\le C/T\) uniformly in all sign configurations and all volumes. Conditional centering now gives the desired source L² error directly.

## Source and domain

Root obtained the public primary PDF of Carlen–Cordero-Erausquín–Lieb, arXiv:1106.0709v2, read the introduction's precise assumptions and the complete Section 2 proof. Equation (1.3) is stated on full Euclidean space. Its application to the positive orthant is not automatic: the manuscript gives a C² convex extension of the logarithmic barrier, keeps its uniform Hessian bound under every linear tilt, and passes partition functions and polynomial moments by a displayed Gaussian domination.

No theorem about a continuous critical path was imported. The matching result [RM13]–[RM16] is explicitly an optional positive-source, even-pinning route to exponential moment control. Both the positive-source restriction and the pinning restriction were checked against the examples and scalar zero classification. The main source estimate holds for arbitrary real sources and all sufficiently large real pinning strengths without a Lee–Yang assumption.

Root also obtained the Newman 1975 primary PDF and read the complete Section 3 including the graph coefficient proof, and its distinction between normalized and unnormalized correlations. This supports the batch source audit; it supplies no radial critical amplitude.

## New proof boundary

- The radial field and its actual annealed sign marginal are compared on their natural probability space. Replacing that sign marginal by the original critical Ising law inside the expectation would be wrong.
- The conditional mean is generally nonlinear in the signs. Its pressure lies below the radial pressure by at most \(h^2Q/(2s)\); this does not give the conditional mean a Lee–Yang product.
- The complex error uses conditional centering and a second-order remainder. Its fourth-moment constant comes from a sub-Gaussian tail bound, not an invalid claim of coefficientwise Gaussian even moments.
- A locally uniform exponential moment hypothesis is retained for abstract entire transport. A second-moment bound alone is insufficient in that generality. For several sources the hypotheses are stated for the finite list, with Hölder and polarization supplying the mixed conclusion.
- A second, explicit interaction interpolation proves a sign density ratio with logarithmic oscillation \(O(\sum|J|/T)\). This separately pays a volume cost when returning to the original finite Ising law.
- The original cubic source has normalized radial error at most \(C[(T\chi_N)^{-1}+N^3/(T^2\chi_N)]\), independent of the containing volume. This is strictly a source-radius statement. The separately displayed crude original-Ising return needs \(T\gg|H|\).
- The finite-Ising diagonal approximation neither constructs a limit of the original field nor proves positive normalized fourth defect.

## Review

The full manuscript [radial-source.md](../work/radial-source.md) was assigned to patch_response for a non-author review. Specific risks named in the request: boundary extension, signed conditional couplings, the conditional-mean improvement, the complex remainder, and the two distinct scale costs. No old checker or numerical radial simulation was run.

A self-edit corrected a source section locator (CS Section 4) and made the finite-list hypotheses for mixed moments explicit before review. The actual derivative and convexity arguments, rather than exploratory numerics, are the proof.

The designated review is now complete: [review-radial-source.md](review-radial-source.md), mathematical PASS for RS1–RS28. Three review clarifications were incorporated: the optional matching route explicitly requires ferromagnetic J and its positive definite M-matrix; the growing-window field is explicitly the normalized-source parameter; and the sign-pressure comparison is written as a difference of two logarithmic exponential expectations under the actual tilted and untilted Ising laws. The estimates and their constants were not weakened. The final mathematical manuscript is 17,585 bytes / 350 LF, SHA-256 5cb66b1cbef2b2ab89afe8c8ae37f8bae2c371c54d4cf85cc9a4b9121a765eea, Git blob c6ef89e45d61e6128df3100fa21e0e5cd4a1a0c7. The reviewer independently read the relevant BL proof and the optional RM/RZ finite source restrictions.

