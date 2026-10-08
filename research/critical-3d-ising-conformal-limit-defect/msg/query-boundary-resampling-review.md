# Review of query-boundary resampling

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](query-boundary-resampling.md), equations (B1)–(B24), including the updated abstract, inner-band argument, and final scope. Verdict: **PASS**. No mathematical correction is required.

## Review provenance

This reviewer did not author the local resampling proof. The reviewer first read and audited the written (B1)–(B13), independently checked the proposed inner-band argument at formula level, and then read the complete updated actual manuscript after (B14)–(B24) were added. The earlier formula check is a development contribution to that addition, separately disclosed here; the present review covers its written proof and original-law interfaces.

## Original conditional law and first entry

The box in (B1) has \(4\cdot3\cdot3=36\) vertices and \(27+24+24=75\) internal edges. Its two strict interior vertices are exactly the central edge's endpoints. Every edge incident to either endpoint is internal to this box. The remaining thirty-four vertices form a connected boundary graph.

In finite volume, fixing the original ordered endpoint tuple and the full residue field outside \(E_e\) leaves precisely the product weight in (B5), constrained by the remaining divergence equation. The original product endpoint coefficient is constant under this conditioning. An independent policy seed does not change that conditional residue law.

For a fixed seed, the unchanged nonanticipating rule sees identical histories under any two feasible interior completions until its first query in \(E_e\). Hence both the event of entering and the first entering edge are determined by the conditioned data. The complete record after entry need not agree, and the proof does not assume that it does. This is the correct distinction needed to avoid altering a record while dropping its zero-query constraints.

## Feasible inactive interior

The deep-box condition excludes all source sites from \(B_e\). Since the two interior vertices have no exterior incident edge, their forced internal divergence is zero. The forced boundary charges sum to zero modulo four by feasibility. Routing them on a fixed spanning tree of the connected boundary graph therefore produces a feasible completion with all edges incident to the two interior vertices zero.

That completion has weight at least \(t_c^{150}\). There are at most \(4^{75}\) internal assignments, each of weight at most one, proving the stated uniform \(\kappa\). The estimate also holds after conditioning on the independent seed.

On this completion event, each central endpoint has zero exposed residual charge at every prefix: its initial charge is zero and every incident revealed residue is zero. Neither endpoint can be selected, so their common central edge is never queried. Zero edges between a boundary vertex and an interior vertex may still be queried from the boundary side; those queries do not invalidate the argument and remain in the new complete record.

## Plaquette connectivity and overlap

The internal edge graph with adjacency through a contained elementary plaquette is connected. Two perpendicular incident grid edges have their fourth plaquette corner inside the rectangular box because coordinate constraints are independent. Two collinear incident edges can be joined through a perpendicular incident edge; all three side lengths permit such an edge. Ordinary grid connectivity then yields the claimed edge connectivity.

On \(H_e\cap A_e\), this graph contains a queried edge and the unqueried central edge. A path between them has a first queried-to-unqueried transition. Its unqueried member is a retained boundary edge in \(E_e\subseteq W\). Exterior measurability of \(H_e\) and the conditional completion bound consequently prove (B7) with its stated direction.

The overlap bound \(108\) is valid. Membership of a fixed endpoint \(y\) in a proposed central box permits four anchor values in the long direction and three in each other direction, for each of three central orientations. Requiring the whole fixed edge to be internal only reduces this count. Thus summing indicators of nonempty boundary intersections and then their cardinalities counts any retained edge at most \(108\) times, proving (B8). It is not a count of plaquette incidences substituted for distinct retained edges.

## Critical passage and window boundary

At fixed \(R,W\), the relevant counts are bounded by constants times \(|W|\). The accepted complete-record total-variation passage therefore suffices. The same fixed policy is used as a function of exposed history and its seed throughout the exhaustion. Each finite source component determines a finite query neighborhood, eventually contained in the outer box, so this ambient query map stabilizes. Taking a product with a fixed independent seed law and then the record image preserves the limiting argument. No conditional law of an unconstructed infinite exterior residue field is used.

The midpoint shift from a central edge to any internal edge of \(B_e\) is at most \(3/2\). The same bound holds for a box vertex relative to the central midpoint. The fixed positive source gap therefore makes the boxes source-free at large \(R\). The union-of-boxes description of \(\Omega\) has finitely many planar boundary faces; a fixed-width lattice strip around their dilates has \(O(R^2)\) edge midpoints. This proves the boundary error in (B10)–(B11). The source correctly retains that error rather than assuming every original window edge is deep.

The accepted retained plaquette floor applies record by record, so (B12) follows with factor \(c_\square\kappa/108\). Rearrangement gives (B13). The resulting relation between the two correction budgets does not assert that either budget is small.

## Auxiliary inner band

The reviewer checked the added argument against the actual original [thermal-shell geometry and staircase](../work/fourth-monotone-response.md) and the accepted [complete-record cooling identity](../work/charge-stopping-core.md#cooling-and-compact-core-contact).

For \(z\in Z_R\), an edge touching the closed radius-\(r_R\) cube has midpoint within \(r_R+1/2\) of \(z\), including a boundary-crossing edge. Since \(z\) is within one lattice unit of \(R\partial P\), (B15) follows. The inequality \(r_R+3/2<2\eta R\) holds at large \(R\). Thus the original screening cubes and all their crossing couplings lie in \(I_R\).

Conversely, for \(e\in I_R\), every internal midpoint of \(B_e\) has boundary distance less than \(2\eta R+3/2<3\eta R\). Its vertices obey the same estimate, while source sites are at distance at least \(10\eta R\). Hence \(I_R\subseteq W_R^{\mathrm{deep}}\) exactly as stated, without a boundary-strip subtraction.

The screening proof uses only the fixed source-separating geometry, the original balls, homogeneous softening of their internal and crossing edges, and exterior domination by full wiring. All those inputs are unchanged in the auxiliary experiment. The same ball radius gives the same exponential constant \(\gamma=\eta/2\). The source-star denominator and endpoint coefficients also stay unchanged. Equations (B17)–(B18) therefore use the actual same staircase in (B19), giving (B20) without selecting a new parameter.

## Original-law contact and retained-loss floor

The finite complete-record cooling identity on \(I_R\) uses the same query rule and seed distribution. Its vacuum quotient is at least one by nonnegative deletion loss, so (B22) has the correct sign. At fixed \(R\), the exponential is a bounded record observable, and the deficit ratio is a finite local-spin quantity. The stated passage to the original critical law is therefore justified without an infinite vacuum-flow construction.

Jensen gives
\[
e^{-\tau_R\mathbb ET_{F,I_R}}
\le\mathbb E e^{-\tau_RT_{F,I_R}},
\]
and \(T_{F,I_R}\le2N_{I_R}\). These give the factor \(1/(2\tau_R)\) in (B23). Substituting \(I_R\subseteq W_R^{\mathrm{deep}}\) into (B12) gives exactly
\[
\frac{c_\square\kappa}{216}
\frac{4\log R-\log C}{\tau_R}
\]
in (B24). Both final costs are still evaluated on the original \(W_R\), under its original baseline critical record law.

## Scope

The auxiliary inner band is a proof experiment, not a replacement of the target thermal window or staircase. The result proves a retained-loss floor at the guaranteed logarithmic contact scale. The actual original-window quantity \((L+\mathcal K)/\tau_R\) may be larger, so the manuscript correctly draws no conclusion about the eventual sign of the refunded bracket or a useful fractional bound relative to that actual quantity.

The proof retains the original profiles, endpoint normalization, queried zero residues, and complete adaptive rule. No upper query-count rate, upper retained-loss rate, or positive continuum fourth deficit is claimed. No numerical experiment, author-file correction, navigation edit, peer-file edit, or commit was made. The sole written artifact of this review is this file.

## Canonical consolidation addendum

On 2026-10-08 the joint-source reviewer read the complete actual [canonical consolidation](../work/query-retained-cost.md), equations (1)–(25), and the exact two-file pointer diff for [queried-edge-cost-refund.md](../work/queried-edge-cost-refund.md) and [retained-plaquette-cost-floor.md](../work/retained-plaquette-cost-floor.md). The reviewer also read the independent [morphology-source review](query-morphology-cost-review.md). Verdict: **PASS**, with no unresolved correction.

This is a consolidation-fidelity review of both source streams, not independent discovery of their results. The present reviewer authored the morphology source, which received the separate hub review just cited. The resampling source received this reviewer's independent actual-file audit above, with the prior inner-band formula contribution disclosed there.

Canonical (1)–(12) preserve the morphology source's fixed collar, active queried crossing, disjoint coordinate arrays, distinct retained-edge count, and positive-part expectation bound. The binomial one-edge transform retains \(p_c=v_c/2\) and the lower coefficient \(v_c(1-p_c)/(2e)\). The actual staircase cap remains \(n_R\le\lfloor R\rfloor\), giving \(\tau_R\ge\beta_c/(2a_cR)\). The piecewise-linear minimization and its pathwise \(c_\square r_R\) consequence have the same domains and constants as the reviewed source.

Canonical (13)–(20) preserve the \(4\times3\times3\) box, its seventy-five edges, the feasible zero interior, the first-entry argument, and \(\kappa=t_c^{150}/4^{75}\). The overlap remains the valid bound \(108\). Conditioning fixes the original endpoint tuple and independent seed; the complete policy is explicitly the same function of history and seed during exhaustion and cooling. The finite-neighborhood stability explanation supports the stated total-variation passage. The \(O(R^2)\) collar-boundary subtraction is retained in precisely the comparison where it is needed.

Canonical (21)–(25) preserve the auxiliary inner band inside the original window, all original screening cubes and their crossing edges, and \(I_R\subseteq W_R^{\mathrm{deep}}\). The exponential constant is exactly the original \(\gamma=\eta/2\), so the same \(n_R,s_R,\tau_R\) are used in the \(CR^{-4}\) ratio bound. The finite complete-record cooling identity and Jensen give the stated \(1/(2\tau_R)\) factor, and the final retained-loss coefficient is \(c_\square\kappa/216\). The final costs remain in \(W_R\) under the original critical record law.

The review requested two domain clarifications: nonnegative \(\epsilon\) in the generic minimization and \(0<\tau\le1\) for the lower coefficient in the refund pointer. Both were applied by the author and reread in the actual files. The explicit revealed-residue notation \(\eta_e\) and the sufficiently-large-\(R\) sentence after (25) were also checked.

The exact diff in each existing file consists of one scoped pointer paragraph. Both links describe the new lower floors without supplying an upper budget, comparing them with the actual \(S\), or asserting the sign of the refunded bracket. The canonical scope preserves the same distinction between the raw linear floor, the guaranteed logarithmic-contact floor, and the potentially larger actual positive entropy term.

Only this addendum was written by the reviewer during promotion. No canonical, source, pointer, navigation, peer file, numerical experiment, or commit was changed by the reviewer.
