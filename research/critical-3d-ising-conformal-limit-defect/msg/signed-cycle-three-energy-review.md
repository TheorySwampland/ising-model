# Signed cycle three-energy review

Research date: 2026-10-08. Independent actual-file audit of [the signed cycle proof](signed-cycle-three-energy.md), equations (1)–(12), including the final exact sharpness example.

## Verdict

Pass. The coefficient-one Gaussian cycle bound is proved for three actual edge probes in a signed unicyclic graph, with repetitions allowed. The repeated-probe lemma holds on arbitrary finite graphs. The proof correctly leaves the general signed multicyclic and arbitrary-pair cases open.

## Check

The identity \(\operatorname{cum}(A,A,B)=-2\langle A\rangle\operatorname{Cov}(A,B)\) follows directly from \(A^2=1\). The eight labeled matching terms reduce to exactly (4). Signed two-point domination and the established energy covariance envelope therefore prove the repeated-probe conclusion without a coupling lower bound.

For three distinct cycle probes, the unicyclic high-temperature partition function has only its empty and full-cycle terms. Differentiation gives (7), with complementary-arc product outside the probes and no division by any probe tangent. Its largest absolute cycle-sign factor occurs for negative \(q\), yielding (8).

The routing count in (10) is exact as a lower bound: in each matching, retain the product of the three standard cyclic arcs and the product of their three complements. The intervening arcs occur once or twice respectively, while each probe edge occurs with multiplicity \(2\delta_i\) or \(3-2\delta_i\). Summing these two choices over all eight labeled matchings gives the displayed factor

\[
abc(1+p)(1+x^2)(1+y^2)(1+z^2).
\]

The common denominator is \((1+p)^3\). Coincident underlying endpoints do not invalidate the two-term expansion: an equal-endpoint propagator has numerator \(1+p\), representing the empty and full-cycle arcs. The labels and expansion choices remain distinct.

The scalar step also passes. The displayed second derivative of \(u\mapsto\operatorname{arctanh}(e^u)\) is positive. Jensen's inequality gives the first lower bound on the three inverse hyperbolic tangents; \((xyz)^{2/3}\ge xyz\ge p\) gives the second. Exponentiating proves exactly the ratio estimate (11). Zero probe weights follow by continuity, while \(abc=0\) forces the numerator cumulant to vanish directly in (7).

If all three probe tangents vanish and \(abc>0\), the remaining graph has three independent components containing two labeled endpoint occurrences each. Precisely one connected energy matching pairs within all three components, and its weight is \(abc\). The exact cumulant has the same absolute value. Thus the coefficient-one sharpness in (12) is valid, including adjacent probes and attached trees.

Distinct probes involving a bridge have zero mixed third derivative because the bridge appears only in its separate \(\log\cosh\) term. Finally, enlarging the nonnegative reference increases every propagator, so it increases every nonnegative matching product. These arguments complete all stated cases without assuming covariance derivative domination or signed source-flow monotonicity.
