# Review of the boundary-score slab theorem

Review date: 2026-10-08. **PASS.** The `tilted_slab_gluing` reviewer read the complete actual [source note](slab-boundary-score-entropy.md), including equations (1)–(16), and independently reconstructed the conditioning, likelihood, entropy, infinite-profile, and finite-segment arguments. No mathematical correction was required. The already established even-boundary lemma, critical signed canonical-state stability, and line-coupling equivalence theorem were read at their relevant interfaces and used as inputs; their old proofs were not rerun.

## Conditional boundary estimate

For an exterior bond at distance \(a\ge1\) from the complete observed slab, the union of the two radius-\(a-1\) endpoint balls is finite and disjoint from that slab. Its vertex boundary may touch the slab. This is permitted by the finite-region DLR equation: the slab sigma-algebra is contained in the exterior sigma-algebra of the chosen finite region.

The actual [even-boundary input, equation (7)](../work/even-response-bound.md#even-boundary-lemma), bounds the oscillation of the bond-product expectation by twice the probability that both endpoints lie in the upper wired boundary cluster. That probability is at most either endpoint's boundary-connection probability, hence at most \(m_c(a-1)\). Thus the source's factor \(2m_c(a-1)\) in (6) is correct. It does not assume two independent arms or replace the two-contact event by a squared magnetization.

The DLR kernel's expectations over all prescribed boundary assignments lie in one deterministic interval. The tower property in (7) averages values in that interval, even when conditioning on the entire infinite slab. It therefore preserves the interval's length. Interior bond products are slab measurable and have oscillation two. Multiplication by the actual coupling increments \(d_j\), the triangle inequality for oscillations, and summation give exactly \(\Omega_h(d)=2\sum_j|d_j|w_h(j)\) in (8).

The zero-coupling extension justifies the stated finite-free-graph and free-cylinder scope: add independent spins outside the physical graph and set omitted couplings to zero, then use the same finite full-lattice comparison regions. No transverse collar or signed covariance inequality with pinned boundary spins is used.

## Likelihood and information bound

For finite support, \(A_d\) is bounded and the actual full law is its normalized bounded exponential tilt. A fixed regular conditional law under the baseline gives a conditional exponential differentiable at every real interpolation parameter. The source explicitly handles simultaneous versions by intersecting the full-measure sets for rational parameters and extending by continuity. All finite-source slab laws are equivalent, so the reference null sets agree. This validates the integrated conditional-score argument on the complete slab, including equation (9).

The deterministic partition normalization cancels when subtracting log densities at two observed configurations. Integration over the unit interval therefore gives essential oscillation at most \(\Omega_h(d)\). Normalization \(P_0e^f=1\) places zero between the essential infimum and supremum of \(f\), giving the absolute bound and both density bounds in (3).

The Jeffreys identity uses the signed measure \(P_1-P_0\), whose mass is zero. Its action on \(f\) is bounded by \(\operatorname{osc}(f)\operatorname{TV}(P_0,P_1)\), so (10) and the linear term in (5) have the stated coefficient one. Each directed entropy is also at most \(\Omega_h(d)\).

For the quadratic terms, Hoeffding's bound uses the oscillation \(\Omega_h(d)\), not the weaker range obtained from \(|f|\le\Omega_h(d)\). Apply it to \(f\) under \(P_0\), using \(P_0e^f=1\), and to \(-f\) under \(P_1\), using \(P_1e^{-f}=1\). This gives \(\Omega_h(d)^2/8\) for each direction and \(\Omega_h(d)^2/4\) for their sum, exactly as in (4)–(5). The max-relative-entropy conclusion follows from the two essential density bounds.

## Infinite profile

For two nested finite truncations, the difference \(f_m-f_n\) is the actual projected log density of \(P_m\) relative to \(P_n\). The finite comparison can use \(\mu_n\) as its baseline because its coupling field and the interpolation remain critically dominated. Its normalized likelihood therefore has absolute essential value at most the weighted tail budget. Since \(P_n\) and \(P_0\) are equivalent, this is exactly the common-reference \(L^\infty(P_0)\) estimate in (11).

Weighted absolute summability makes these log densities Cauchy in that space. Their uniformly bounded exponentials converge to a positive density of mean one, with bounded inverse, and the observed laws converge in total variation. The deterministic coupling fields stabilize locally, so critical signed uniqueness and local stability identify every finite observed marginal with that of \(\mu_{\kappa^1}\). Cylinder events generate the countable-spin slab sigma-algebra, which identifies the entire observed limit. Essential oscillation passes to the uniform log-density limit. This proves the infinite-profile form of (3)–(5) without an infinite exponential density on complete configurations.

## Segment budget and sparse consequence

An amplitude increment \(a\) changes an actual rung coupling by magnitude \(2\beta|a|\). Multiplying by the coefficient two in \(\Omega_h\) yields \(4\beta|a|\) per interior rung and \(4\beta|a|m_c\) per exterior rung. A uniform segment changes both exterior halves; an endpoint-to-mixed comparison changes one exterior half and its central block. These counts give all three formulas in (13). At the midpoint, \(|r-s|=|r-t|=|t-s|/2\), yielding (14) with no missing central-boundary factor.

For (15), the first \(R\) terms of \(M_n\) are at most one, and all later terms have magnetization at most \(m_c(R)\). Taking \(R=\lfloor\sqrt n\rfloor\) gives the displayed bound because \(R/n\le n^{-1/2}\). Thus \(M_n=o(n)\), and \(h=o(N)\) makes every budget in (13) subextensive, uniformly over the stated amplitudes. This does not imply an \(O(\log N)\) estimate or a nonzero limiting affinity.

With sparse indices numbered \(j\ge1\), (16) gives \(\Omega_h\le4\beta\sum_jm_c(k_j-h-1)\le\varepsilon\). Every selected bond changes by \(2\beta\), so the sum of squared complete-configuration coupling increments diverges. The statement of the [line-coupling equivalence theorem](../work/line-coupling-equivalence.md#statement) applies to this same row geometry and supplies complete-configuration mutual singularity. This is consistent with the bounded mutually equivalent slab densities and both small slab entropies.

## Scope

The source separates the finite-segment laws from the homogeneous infinite-line family, preserves the weighted-summability hypothesis for infinite changes, and does not identify physical Perron and segment spectral measures. It states no comparison with the older reflected quadratic-form sufficient condition for sparse slab absolute continuity. The audit found no missing conditioning hypothesis, entropy triangle assumption, or exchange of unproved infinite-volume factorizations. Only this review note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical actual-file review

**PASS.** The complete promoted [canonical theorem](../work/slab-boundary-score-entropy.md) was subsequently read in full, including all sixteen equations, and compared with the reviewed source. All hypotheses, estimates, derivations, infinite-profile identifications, and scope statements are preserved. The sparse heights are explicitly indexed by \(j\ge1\), so the geometric-series normalization in (16) is unambiguous. The four adjusted dependency links resolve to the same established inputs; the remaining difference is the source and review attribution paragraph.

This is the independent reviewer's actual-file audit of the canonical theorem, in addition to the source audit above. It confirms the finite-region DLR mechanism, common conditional versions, exact entropy constants, uniform log-density tail limit, mixed-source budgets, subextensive regime, and sparse complete-configuration singularity interface. No mathematical or editorial correction to the promoted theorem was needed.
