# Second technical review of polynomial sparse plane transport

Research date: 2026-10-08. This review checks the complete frozen source [polynomial-sparse-plane-transport.md](polynomial-sparse-plane-transport.md), equations (1)--(34), with SHA-256 b84af2fccba52e16534700867dc6b50fac0f0bcb67e945dfc259cce9c004dc7f.

**Verdict: PASS.** All 34 displayed equations and the two additional geometry conclusions are consistent. No mathematical correction or source edit is required.

## Review provenance and boundary

This reviewer participated in developing the argument before the manuscript was frozen, including the squared Hellinger tail estimate, entropy and logarithmic-moment bounds, the polynomial tail constant, and the moment-transport rate. The subsequent audit reads the actual complete saved source, but it is a development-participating technical review. It is not presented as the separate nonparticipating review reserved by the research lead.

The signed energy comparison, canonical existence and local stability, and matching-law susceptibility moment estimate are used at their accepted interfaces. Their old proofs and numerical scans were not rerun. The accepted earlier sparse likelihood theorem was not rerun or altered. This audit concerns the new derivation and its use of those interfaces.

## Physical profile and finite-source affinity

Equations (1)--(4) consistently define reflected individual rung changes, the actual canonical complete-plane restrictions, the nonnegative quadratic tail budget, and the normalization of Hellinger distance. In particular, the convention is the integral of the squared difference of square-root densities, without an additional factor of one half. Finiteness of the full quadratic budget implies that its double tails tend to zero.

For (6)--(7), fixing the entire central plane in a finite symmetric nearest-neighbor box makes the upper and lower source factors conditionally independent. Reflection fixes that conditioning configuration and identifies their conditional means. This gives the displayed observed density and the mixed product identity with the unnormalized conditional means used in the manuscript. The affinity formula follows by taking the positive square roots of the densities.

The rectangle identity (8) has the correct sign and corners. The full rectangle remains inside the admissible physical coupling class, even when different increments have different signs. The signed energy comparison and the two crossing distances give exactly (9). The affinity itself supplies the nonnegative integrated quantity; no pointwise positivity of the signed covariance is needed. The relation between affinity, order-one-half Rényi divergence, and squared Hellinger distance then gives (10), including its constants.

The stated canonical passage first restricts to finitely many observed spins, uses contraction of the divergence under that restriction, and then exhausts the plane. The common-dominating-measure martingale passage is valid without assuming absolute continuity in advance. The alternative bounded finite-source Gibbs-density argument is also compatible with the accepted canonical uniqueness interface. No infinite-plane conditional factorization is used afterward.

## Both actual likelihood limits

The finite sources in (11) have positive bounded densities. Equation (12) is a comparison between the actual canonical laws with the corresponding finite physical profiles. The same common reference law can be used for all their square roots, so the finite-source Hellinger estimate gives the claimed \(L^2\) Cauchy property.

The limit of the nonnegative square roots remains nonnegative and has norm one. The stated Cauchy--Schwarz inequality therefore gives convergence of the densities in \(L^1\), preserving total mass. Canonical local stability identifies this limit with the final physical profile on every plane cylinder and hence on the entire plane sigma-algebra. This proves (13), including its tail estimate.

For (14), every restoration step starts from an actual reflected critically dominated background. The reverse increments have the same absolute values, and the same quadratic tail budget applies. Local stabilization identifies the limiting measure with the original canonical state. Consequently the two plane laws are equivalent, and the two limiting densities are reciprocal only after both measures are identified. This argument does not require a positive uniform lower bound on the forward infinite-profile likelihood.

## Event, entropy, and logarithmic-moment bound

The complete finite paired source has oscillation at most \(4\sum_{j\le n}|\delta_j|\), so the range bounds in (15) follow with \(c=8\beta\). Applying the elementary squared-sum inequality to the square-root densities gives (16) with the correct reference measure in each direction.

On the event in (17), the finite-prefix square root is at most half the limiting square root. Its squared discrepancy therefore bounds one quarter of the limiting density on that event. This verifies the squared, rather than square-root, quadratic budget in both log-likelihood tails.

For (18), the scalar inequality \(\log x\le x-1\) gives \(h(x)\le(x-1)^2\); the bound by nine times the squared square-root discrepancy follows on the stated interval. On the upper tail, discarding the negative part of \(h(x)-x\log x\) is valid. The layer-cake calculation in (19) includes both the threshold term and the integral above that threshold, giving exactly (5) in each direction.

The min-index expression (20) is exact. A fixed ordered pair of indices occurs in precisely \(\min(i,j)\) tail budgets, and Tonelli applies to all nonnegative summands.

For every real \(k\ge2\), the low-likelihood bound used in (21) follows by writing \(x=y^2\), with \(1\le y\le2\), and using \(\log y\le y-1\). The upper-tail integral over each interval has coefficient \(t_{n+1}^k-t_n^k\). Summing that coefficient for a fixed index pair telescopes to the displayed min-index expression. The defining numerator measures and the restriction to positive log parts are both stated correctly. No positive likelihood moment of order above one is inferred from these logarithmic moments.

## Polynomial budget

For (22), positive integer \(D\) and real \(s>1\) give strictly increasing positive integer heights. In the first line of (23), there are exactly \(2(j-n)-1\) ordered index pairs above \(n\) with larger index \(j\). Replacing the denominator by the square of the lower bound for the larger height gives the displayed first inequality.

The remaining tail sum has exponent \(-1-\eta\). Its first term plus the integral beginning at \(n+1\) is at most \((1+\eta^{-1})(n+1)^{-\eta}\). Thus the stated \(A_s\) works for every integer \(n\ge0\), including zero.

Summing this bound proves (24) when \(\eta>1\). The corresponding logarithmic-moment series converges when \(\eta>k\). The quadratic dependence on \(D^{-1}\) is retained throughout. These statements also hold for finite truncations, and the manuscript correctly treats the thresholds as sufficient conditions for its budgets.

## Actual susceptibility transport

Equation (25) retains a finite source for each positive integer \(N\). The normalized susceptibility is computed in its defining original background. Dividing the accepted higher-moment estimate by its profile-uniform linear variance lower bound gives (26), with the displayed factor \(p^2\) and \(\varepsilon_N\).

For (27), first fixing the prefix length in the event bound and then sending it to infinity proves convergence under the opposite plane law. The reverse assertion uses the susceptibility defined in the final background and its own matching-law estimate. It does not identify the two susceptibility functions.

The first line of (28) is the second-moment Markov bound. In the second line, the chosen real moment order is at least two at the stated threshold, and the optimized ratio is exactly \(e^{-2}\). The constants \(\lambda\) and \(T\) are therefore correct.

The integer choice of prefix length in (29) gives the stated exponential term and polynomial term for every positive \(v\). Applying it to the matching-law tail proves (30). The substitution \(u=\lambda\sqrt{x}/L\) gives the beta integral (31), whose required condition is precisely \(\eta>2r\).

The small-\(x\) argument closes the remaining layer-cake integral. Below \(\varepsilon^{1/4}\), its contribution is bounded by \(\varepsilon^{r/4}\). On the remaining bounded interval, the second-moment estimate and the event modulus give the stated uniform bound once \(N\) is sufficiently large. This works also at \(r=1\) without omitting an integral or logarithmic factor. Combining the small and large parts gives (32), with \(\eta>2r\) equivalent to \(s>r+1\).

The displayed estimate is an \(r\)-th absolute moment, and its norm interpretation takes the \(r\)-th root. The reverse construction yields the same conclusion in the other physical direction. The two profiles remain fixed as \(N\) grows, and none of the increments needs to shrink.

## Denser geometry and scope

The added linear term in (33) ensures strictly increasing integer heights. Completing the square gives the stated comparison with every fixed polynomial exponent. The constants may depend on that comparison exponent, which is sufficient to transport every fixed susceptibility moment for the same profile and to obtain any prescribed negative power of the logarithmic rate. The height sequence is subexponential in its index. Both entropy costs and each fixed logarithmic-moment cost remain \(O(D^{-2})\).

For (34), the height function is strictly increasing before taking ceilings, with consecutive growth exceeding one for the specified positive exponent. The maximum-index bound reduces the full quadratic budget to the convergent series displayed in the source exactly when its stated sufficient condition holds. The resulting equivalence, Hellinger bound, and convergence in probability follow. The manuscript does not extend its entropy or unbounded-moment conclusion to that weaker geometry.

The homogeneous unit-strength mask has divergent full quadratic budget. The manuscript leaves its endpoint question, nonsymmetric profiles, and the bulk conformal limit outside the result. Complete-configuration absolute continuity is not claimed.

## Artifact check

The frozen source hash matches the supplied hash. Its displayed equation tags are exactly the consecutive integers (1)--(34). All four local source links resolve, and the source has no trailing whitespace. This review changes only its own message-stage review file; it makes no source, canonical, navigation, or commit change.
