# Second technical review of the symmetric sparse plane likelihood theorem

Research date: 2026-10-08. This review checks the actual saved manuscript [symmetric-sparse-plane-renyi.md](symmetric-sparse-plane-renyi.md), equations (1)--(26), separately from its author and the primary reviewer. The reviewed source has SHA-256 `bc35a12ed6e25d8528809b226414f98143e115787c83a0a90e08db0cea40ef43` after the explicit positive integer domain clarification and before any subsequent status-only edit.

**Verdict: PASS.** The proof establishes mutual absolute continuity and the stated likelihood moments for the actual canonical complete-plane restrictions under the stated sparse reflected physical coupling changes. The Rényi and finite-source susceptibility consequences follow with the displayed orders, constants, and measures. No mathematical correction is required.

## Review boundary

This reviewer participated in checking the developing mechanism, clarified the orientation of inverse moments, and suggested spelling out the positive integer source domain. The actual saved manuscript was subsequently audited in full. This is a second technical review, not a claim of complete independence from development; the separately assigned primary review supplies the independent nonauthor review.

The signed energy product estimate, the critical infrared bound, canonical existence and local stability, the complete-configuration line-coupling criterion, and the matching-law higher susceptibility theorem are used at their accepted interfaces. Their earlier proofs and numerical scans were not rerun. The higher-moment input was checked directly against equations (1), (23)--(25) of [plane-susceptibility-higher-moment.md](../work/plane-susceptibility-higher-moment.md), which states its applicability to every original reflected critically dominated background.

An additional independent check of the reverse construction confirmed that local stability identifies the limiting canonical law, while summability of the density increments supplies the absolute continuity and moments. The two functions have distinct roles; local stability alone is not used to infer absolute continuity.

## Physical pair and canonical passage

Equations (1)--(2) describe two individual reflected horizontal rungs at each selected positive integer height and observation of every physical spin in the central plane. No quotient of the observation appears. Admissible endpoints make the whole independent two-parameter coupling rectangle admissible, including negative increments.

For (8)--(9), conditional independence holds in a finite symmetric nearest-neighbor box after its entire central plane is fixed. Reflection fixes each observed plane spin and identifies the two conditional source means. Thus the paired observed density is exactly the square of the normalized conditional half-source mean divided by its second moment. Its normalization is at least one by the ordinary second-moment inequality.

In (10), the mixed logarithmic derivative is the actual signed energy covariance multiplied by the square of the physical increment. Both cross-contraction distances are at least twice the height. The accepted energy comparison therefore gives the factor \(K^2/(2a^2)\), and the increment bound gives \(L=2\beta^2K^2\). The lower bound for the logarithm uses the reflected conditional calculation, without assuming a sign for the covariance throughout the rectangle.

For (11), the independent-copy variance identity transfers the Lipschitz bound of squaring on the positive bounded interval to a variance bound. The half-source range gives the factor \(4e^{8\beta}\), and the normalization can be discarded because it is at least one. Since the height is a positive integer, \(e^{L/a^2}-1\le Le^L/a^2\), giving exactly \(C_0=4e^{8\beta+L}L\). Equation (12) follows separately from the paired source oscillation \(4|\delta|\le8\beta\).

The canonical passage is sound: first restrict to finitely many observed plane spins, pass their positive finite-energy atom probabilities by local convergence, then exhaust the plane. The uniform second-moment estimate makes the finite-observation likelihood martingale bounded in \(L^2\). The uniform positive lower and upper density bounds also pass. This establishes (11)--(12) for the actual full-plane laws without an assertion of infinite-plane conditional independence.

## Likelihood telescope and reverse construction

Equations (13)--(16) use the actual preceding plane law in the change of measure. The crucial power is \(R_{n-1}^{p-1}\), because one copy of \(R_{n-1}\) is absorbed into that law. The remaining power is bounded by \(e^{c(p-1)(n-1)}\), while the bounded local increment reduces its \(p\)-th moment to its second moment with factor \(b_c^{p-2}\). Taking the \(p\)-th root and applying Minkowski gives the summand in (3) and the tail bound in (16) for every real finite \(p\ge2\).

If the series converges, \(L^p\) convergence implies \(L^1\) convergence to a nonnegative density of total mass one. Stabilization of the deterministic coupling fields identifies its values on every finite plane cylinder with the canonical final profile, proving (17).

For (18), the reverse reference law is the actual final profile. Restoring the first \(n\) pairs leaves a reflected admissible profile at every stage, so the identical one-pair estimate and telescope apply. These reverse fields stabilize locally to the original field. The limiting reverse density therefore represents the original plane law with respect to the final plane law. This proves mutual absolute continuity and the second bound of (4), with the same constant.

The manuscript correctly places the inverse centered moment under its defining law \(Q\). It does not identify forward and reverse finite truncations as reciprocal densities. Their limits are reciprocal after both limiting measures have been identified. The separately stated possible singularity of the complete-configuration laws concerns a different observation and causes no conflict.

## Geometry and entropy

Equations (3)--(7) are consistent: under the geometry (5), the series is \(D^{-2/p}\Xi_p\), and raising (4) to the \(p\)-th power gives \(B_p/D^2\). The negative quadratic exponent in the height sequence dominates the positive linear exponent for every fixed finite \(p\ge2\). The constants remain uniform in the admissible amplitudes, reflected background, and truncation length.

Equation (19) follows from the identity between the second density moment and one plus the centered second moment, in both orientations. Relative entropy and Rényi orders between one and two are bounded by that same second-order quantity.

For (20), Taylor's integral remainder on a nonnegative increment is bounded by \(\alpha(\alpha-1)/2\) times the square of the increment times \((1+|x|)^{\alpha-2}\). The displayed power inequality gives exactly the factor \(2^{(\alpha-3)_+}\). On a negative increment in the stated domain, the second derivative is bounded by \(\alpha(\alpha-1)\). Thus the stated constant works for every real \(\alpha>2\). Centering the density eliminates its linear term, and (7) at orders two and \(\alpha\) gives (21) in both orientations. Lower positive likelihood moment orders follow by Hölder; no centered \(D^{-2}\) estimate at orders below two is asserted.

The geometric-series calculation (22) is exact for positive integer \(D\) and integer \(q\ge2\). Its ratio is less than one precisely when \(\log q>4\beta(p-1)\). The manuscript treats this as a sufficient criterion for the density conclusion and does not infer failure of absolute continuity outside it. In particular, \(q>e^{4\beta}\) suffices at order two.

## Susceptibility consequence

Equations (23)--(26) retain a finite row source at each positive integer \(N\). Dividing the accepted matching-law bound by the linear lower variance gives (24), with a profile-independent constant.

The transport uses the second moment of the actual plane density and the baseline susceptibility moment of order \(2r\). The normalized baseline norm has power \(N^{-1/(2r)}\); raising it to the \(r\)-th power therefore gives \(N^{-1/2}[1+\log(2N)]^{3/2}\). This verifies (25) for every fixed real \(r\ge1\). Its \(L^r(Q)\) norm has power \(N^{-1/(2r)}\), exactly as distinguished in the following text. Both the numerator and denominator retain their defining baseline law.

The reverse transport uses the susceptibility computed in the final reflected background and the inverse density under \(Q\), so it is equally valid. Only a second density moment is required even when the susceptibility moment order is higher. Consequently the geometric spacing sufficient at order two also supports every fixed transported susceptibility moment. No homogeneous infinite source or fixed-strength homogeneous endpoint conclusion follows or is claimed.

## Artifact check

The actual source has exactly the consecutive equation tags (1)--(26), with no duplicate or missing tag. All five local source links resolve. The final source explicitly declares the positive integer domain before (23), as required by the finite-source input and by \(\log(2N)\). The result remains a message-stage theorem. This review changes no canonical theorem, navigation file, or commit.
