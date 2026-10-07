# Independent review of unit-strength block localization

Research date: 2026-10-08. **Final verdict: PASS for the strengthened product-bound version.** This independent audit checked the complete updated [derivation record](unit-normalized-covariance.md), equations (1)–(19), using the proved [signed energy product bound, (18)](../work/signed-energy-product.md) and the physical slab projection theorem. A read-only check of the [canonical theorem](../work/unit-shift-localization.md) also verified its updated (2), (4), (4a), (9), and separation-regime prose. The new constants and separation regimes pass. The unchanged same-source argument retains its earlier approval and was not rederived for this update. One finite-volume clarification requested during the initial audit remains incorporated; no mathematical correction is outstanding.

## Admissible interpolation

Equations (1)–(10) have the correct geometry and constants. A length-\(L\) block and its reflection about its neighboring slab boundary have disjoint physical edge supports and endpoint separation at least \(2D\). Their two-parameter interpolation changes each affected coupling separately from \(-\beta\) to \(+\beta\), so every intermediate coupling has magnitude at most \(\beta_c\), and no magnetic field is introduced. The signed energy product theorem therefore applies throughout the interpolation square.

Each edge covariance is bounded by two crossed products of positive reference propagators. Every propagator distance is at least \(2D\), so the edge-pair bound is \(2K_{\rm IR}^2/(2D)^2\). The two source coefficients contribute \((2\beta)^2\), giving

\[
\eta_{L,D}=\frac{(2\beta)^2\,2K_{\rm IR}^2L^2}{(2D)^2}
=\frac{2K_{\rm IR}^2\beta^2L^2}{D^2}.
\]

Integration gives the connected logarithmic-ratio bound. Reflection positivity, equivalently the stationary-strip conditional-variance identity, supplies its nonnegativity. Thus the normalized reflected covariance is at most \(\delta_{L,D}=e^{\eta_{L,D}}-1\), without a lower bound on the individual source expectation. The sufficient condition \(D\ge\sqrt2K_{\rm IR}\beta L\) is exactly \(\eta_{L,D}\le1\), so the replacement \(\delta_{L,D}\le(e-1)\eta_{L,D}\) is valid.

The imported product theorem holds on each finite free physical graph. Its positive reference uses the full graph, and ferromagnetic domain monotonicity bounds each reference propagator by \(G_c\). No decoupled-layer reference, signed propagator substitution, or prescribed-boundary version of the comparison is used.

The requested clarification was to choose the finite free boxes invariant under the relevant longitudinal reflection. An arbitrary finite free box need not give equal reflected source means. The final text now imposes the required invariance and centers the longitudinal exhaustion on that reflection plane, so the squared denominator is correct before taking the strip limit.

## Physical projection and limit

Equations (11)–(14) correctly use the finite-strip Markov property: conditioning on the complete physical slab separates the two exterior half-lines. Each normalized boundary weight has variance at most \(\delta_{L,D}\). Same-sign allocation association gives \(Z=\mathbb E(UV)\ge1\), and the product-affinity estimate yields

\[
\operatorname{TV}(Q,P)\le\sqrt{2\delta_{L,D}},
\qquad
1-\mathcal A(Q,P)\le\delta_{L,D}.
\]

The finite-free comparison passes first to the stationary process at fixed transverse width. Local convergence then passes the projected estimate to each finite observed spin set in the actual infinite-volume slab. Exhausting that slab uses the conditional likelihood martingale and its square root. This retains every physical spin orientation and does not assume an infinite-boundary conditional-independence identity. No prescribed-boundary version of the zero-field comparison is needed.

## Entropy coefficient

Equations (15)–(17) are correct. The two blocks contain \(2L\) source edges, giving total source oscillation \(B=8\beta L\). Conditional averaging and normalization imply \(|\log R|\le B\). The scalar identity

\[
\frac{(r-1)\log r}{(\sqrt r-1)^2}
=(\log r)\coth\!\left(\frac{\log r}{4}\right)
\]

has continuous value \(4\) at \(r=1\) and increases with \(|\log r|\). Hence the symmetric entropy is at most

\[
2B\coth(B/4)(1-\mathcal A)
\le16\beta L\coth(2\beta L)\,\delta_{L,D}.
\]

This verifies all three constants in (3), with the strengthened \(\eta_{L,D}\) above. Since \(L\ge1\), the stated rates in (4) are \(\operatorname{TV}=O(L/D)\), \(1-\mathcal A=O(L^2/D^2)\), and symmetric entropy \(O(L^3/D^2)\). They hold uniformly in the slab thickness. Total variation and affinity converge when \(D/L\to\infty\), and both relative entropies vanish when \(D/L^{3/2}\to\infty\).

## Canonical one-sided addition

The canonical theorem's additional (4a) is correct. On each finite transverse strip, a single exterior block gives complete-slab density \(U\), rather than the two-sided product \(UV/Z\). Therefore

\[
\chi^2(Q^{\rm one}\mid P)=\operatorname{Var}_P U\le\delta_{L,D},
\qquad
\operatorname{Ent}(Q^{\rm one}\mid P)
=\mathbb E_{Q^{\rm one}}\log U
\le\log\mathbb E_PU^2
\le\log(1+\delta_{L,D})=\eta_{L,D}.
\]

For the complete infinite slab, first pass finite observed marginals by local convergence and data processing for \(\chi^2\). Their conditional densities form an \(L^2\)-bounded martingale when the observed sets increase, so the same \(\chi^2\) bound passes to the full slab; the displayed entropy inequality then applies to its density. This verifies the stronger one-sided forward-entropy regime \(D/L\to\infty\) without an infinite-boundary conditional-independence assumption. Neither reverse entropy nor the two-sided product density is assigned that stronger entropy regime.

## Same-source second moment

Equations (18)–(19) are unchanged from the initial approved version. The retained audit established their orientation and exponential lower bound: conditioning on the complement of one longitudinal parity leaves \(\lceil L/2\rceil\) independent endpoint spins, the other-neighbor field is bounded by \(5\beta\), and the midpoint field in the conditional ratio is bounded by \(6\beta\). Its exact conclusion is

\[
\frac{\mathbb E F_A^2}{(\mathbb E F_A)^2}
\ge
\left[1+\sinh^2(2\beta)\operatorname{sech}^2(6\beta)\right]^{\lceil L/2\rceil}.
\]

The original audit checked passage from the conditional product bound to the unconditional ratio by Jensen's inequality. This same-source calculation is consistent with the strengthened localization theorem: doubling a source on the same edges produces coupling \(3\beta\), whereas the separated reflected-source interpolation remains within the critical dominated interval. No new same-source calculation was run for this update.

## Scope

The proof establishes the claimed sufficient polynomial-separation regimes for actual finite unit-strength segment flips. It does not address a unit-strength source touching the observed slab or compare the two entire translated straight-line states. No critical boundary-magnetization rate, doubled-source critical comparison, endpoint pressure differentiation, or width-uniform spectral gap is used.

The initial approved proof used the weaker inverse-distance comparison and yielded \(D\gg L^2\) and \(D\gg L^3\) as sufficient regimes. Substitution of the now-proved signed energy product theorem improves precisely the reflected covariance estimate and the resulting rates; the projection, entropy coefficient, and same-source obstruction are unchanged.

Only this review file was changed for the updated audit; no theorem source, canonical work file, navigation file, script, or commit was changed.
