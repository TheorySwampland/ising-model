# Kink reposition response review

Research date: 2026-10-08. **Verdict: PASS.** The complete actual file [kink-reposition-response.md](kink-reposition-response.md), equations (1)–(28), including the added pressure bridge (18a)–(18c), was read and checked. No mathematical correction is required. The established signed comparison and canonical uniqueness results are used as inputs.

## Sharp move and admissible comparison

The cut convention is consistent: kink \(j\) separates \(\kappa^{j-1}\) on \(z\le t_j\) from \(\kappa^j\) on \(z>t_j\). Moving it right by \(h>0\) replaces exactly rows \(t_j+1,\ldots,t_j+h\) by the left field. In the isolated junction, the sharp \(S\)-product ratio is therefore \((\Lambda_{j-1,W}/\Lambda_{j,W})^h\). The left Perron equation is used in the numerator and the right one in the denominator; their identical overlap cancels. Negative \(h\) reverses the replacement and gives the same signed power. Thus the pressure term in (4), (7), and (8) has the correct sign.

The source rows lie strictly between the two neighboring cuts. The isolated and actual backgrounds agree there, while their differences are supported only at rows \(w\le t_{j-1}\) and \(w>t_{j+1}\). The two interpolation supports are disjoint. On each support, interpolation runs between two allowed palette fields, so every mixed coupling stays in \([-\beta_c,\beta_c]\). No sum of independently varied increments is applied to the same row.

The absolute coefficient sum is \(b_j\) on each moving-source row and at most \(B_*\) on each remote row. Each pair of transverse edges has endpoint separation at least the longitudinal row separation. The two crossed propagator products therefore give exactly the coefficient \(2K^2b_jB_*\) in (9).

The limit order in the saved source is sufficient: first integrate with finitely many source and remote rows in finite free volumes, then remove volume boundaries at fixed sources, and finally exhaust the remote rows. Canonical continuity applies to the bounded finite insertion, and the half-line row sum is finite. No prescribed-boundary form of the signed covariance comparison is needed.

## Half-line sum and joint move

For \(h>0\), the nearest remote distances from row \(t_j+r\) are \(L+r\) on the left and \(R-r+1\) on the right. Midpoint integration of the convex functions \(x^{-2}\) and \(x^{-1}\) gives

\[
\sum_{n=d}^{\infty}n^{-2}\le(d-\tfrac12)^{-1},
\qquad
\sum_{r=1}^{h}(L+r-\tfrac12)^{-1}
\le\log[(L+h)/L].
\]

The right sum is bounded by \(\log[R/(R-h)]\). For \(h=-s<0\), the changed rows are \(t_j-s+1,\ldots,t_j\); the two bounds become \(\log[L/(L-s)]\) and \(\log[(R+s)/R]\). Their sum is exactly the absolute logarithmic expression in (6). Infinite exterior gaps contribute zero, and the one-kink case is the exact isolated identity.

The proposed order for joint moves is legal. For two neighboring cuts moving right, the right cut moves first; for two moving left, the left cut moves first. Oppositely moving cuts either make additional room or shrink the gap toward its final value. In all four cases the intermediate gap is at least the minimum of its initial and final values. This proves the claimed bounds by \(g_i\), including moves that pass a neighbor's old location after that neighbor has moved.

Integrating each changing reciprocal gap bounds its logarithm by \(|h_j|/g_i\). Summing the two sides and composing the finite Gibbs tilts gives exactly (13), with no extra factor from the number of moves. The isolated pressure terms telescope to (4). The word and all actual sign fields remain fixed, so this composition preserves the local transition at every kink.

## Canonical and growing geometry limit

The common finite packet error in (15) is uniform in free transverse width because its comparison kernel can be bounded by the full positive critical propagator. Fixed-packet local convergence followed by the longitudinal limit proves the pressure differences and their cocycle. At fixed cuts, (3) is a finite positive bounded insertion, so passage to the canonical full-space state is valid even when the two exterior plateau fields differ.

For actual translated straight lines, the already established zero unit-translation pressure gives equal canonical plateau pressures. A retained finite transverse gauge change also has zero pressure: applying its gauge map on a length-\(N\) prism leaves only a bounded number of cap bonds, so its logarithmic cost divided by \(N\) vanishes. This is consistent with retaining the complete branch-path sign fields, rather than equating line position with sign-field closure.

In the explicit alternating example, there are \(2R\) actual transitions and every initial gap is \(R^2\). Since each displacement has magnitude at most one, every final gap is at least \(R^2-2\). With \(b_j=B_*=2\beta\), (13) gives the displayed upper bound \(32\beta^2K^2R/(R^2-2)\). The sign-field word closes after an even number of alternations, and the full-space pressure term is zero. Hence (18) is an actual uncorrected canonical ratio tending to one.

The new pressure bridge (18a) uses the canonical junction estimate with source norm at most \(B_*\) and endpoint support contained in \(A_*\). Its constant is therefore

\[
C_*=2(e^{B_*}-1)|A_*|.
\]

Summing that pairwise pressure error with coefficients \(h_j\) proves (18b). For the alternating example, \(\sum_j|h_j|\le2R\), so \(R\,m_c(r_W)\to0\) removes the remaining finite-cylinder pressure term. The integer buffer in (18c) exists by critical uniqueness, satisfies \(r_R\ge R\), and gives \(R\,m_c(r_R)\le R^{-1}\). In the reflection-compatible binary strips, the finite eigenvalues agree exactly and no buffer condition is needed to cancel their pressure difference. The source correctly retains the pressure caveat for other joint limits.

## Compact excursion and infinite array

The ratio \(H_{I_h}(J)/H_I(J)\) is the finite tilt by \(U_h\) in the background already containing \(I\cup J\). On \(I\setminus I_h\), the interpolation removes \(V\) from a row of field \(\kappa^1\); on \(I_h\setminus I\), it adds \(V\) to a row of field \(\kappa^0\). The remote source is on \(J\), disjoint from both intervals. All mixed fields are therefore admissible.

The isolated ratio is exactly one by longitudinal translation invariance of the straight background, irrespective of the two plateau pressures. The source is supported on \(D=I\triangle I_h\), with \(|D|=2\min(N,|h|)\). Applying the same two-product comparison gives (21), and counting source and remote rows gives the coefficient \(4K^2b^2\min(N,|h|)|J|\) in (22).

Comparing \(J_0\subset J\) uses only the additional remote source on \(J\setminus J_0\), so (25) has the same coefficient. Its row sum is absolutely finite for every finite \(D\). Finite external-set approximants converge to the canonical infinite background on the two bounded probe insertions in (20); their denominators stay uniformly positive. Thus the limit is the actual canonical response, not an independently postulated interaction sum.

For the periodic example, \(J\) is the remote part of a periodic array with the probe slot omitted; \(I\cup J\) is the complete periodic baseline. The condition \(M\ge2(N+|h|)\) puts interval \(I+jM\) at distance at least \(M|j|/2\) from both possible probe positions. Counting the \(N\) rows in each remote interval and both signs of \(j\) gives the constant \(64\) in (27). The bound \(\sum_{j>r}j^{-2}\le1/r\) gives the constant \(32\) in (28). These estimates are uniform in free transverse width, so finite-array exhaustion and transverse exhaustion may be interchanged at fixed probe and array geometry.

The source's limitations are preserved: the theorem controls ratios with identical local transitions or rigidly translated bounded excursions. It does not assert a summable force for an unbounded ribbon, a width-uniform individual overlap, or an absolute infinite insertion product.
