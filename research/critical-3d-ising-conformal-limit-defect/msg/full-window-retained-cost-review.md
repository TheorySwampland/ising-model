# Development audit of full-window retained entropy cost

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](full-window-retained-cost.md), equations (F1)–(F13), including (F11a)–(F11b). The reviewer also checked the original [thermal geometry](../work/fourth-monotone-response.md#fixed-source-excluding-geometry), [plaquette floor](../work/retained-plaquette-cost-floor.md), [exact entropy and refund interface](../work/queried-edge-cost-refund.md), and [critical stopping-entropy passage](../work/stopping-core-cost.md#actual-critical-stopping-entropy). Verdict: **PASS**. No mathematical correction is required.

This is a full actual-file **development audit** by a contributor to the argument. It is not a nonparticipating independent review. The research lead's separate [nonparticipating actual-file review](full-window-retained-cost-independent-review.md) is complete and passes the frozen mathematical source without correction.

## Review provenance

The reviewer did not write the source manuscript. Before it was written, the reviewer independently found and checked the rectangle-plus-pendant repair, including its ambient-plaquette step, while the thermodynamic-limit author developed the same mechanism separately. The reviewer then checked the hub author's sharper 600-domain packing and the actual-entropy interface. The reviewer supplied the relative query-refund consequence now stated in (F11b). These are disclosed development contributions. The present audit covers the completed written argument, including its clipped-coordinate construction, rather than only those earlier formulas.

The completed source was reread after the author added the explicit constants and entropy definitions, source containment for the finite outer box, input links, nonnegativity of \(S\), and the seed-independent likelihood paragraph. All additions agree with the accepted interfaces and the checks below. No labeled formula or theorem constant changed.

## Clipped domain and pendant geometry

The fixed collar is a finite union of open axis-parallel boxes with positive side lengths. Their dilates therefore all contain the required consecutive integer coordinates once \(R\) is sufficiently large. This is uniform over the finite family. A target edge's midpoint belongs to a selected constituent box. Its transverse endpoint coordinates already belong to that box, and an interval longer than one cannot contain the midpoint while excluding both adjacent integer endpoints in the edge direction. Hence the selected endpoint \(v\) exists.

The integer bounds in (F2) correctly describe open intervals: \(L_j=\lfloor\alpha_j\rfloor+1\) and \(U_j=\lceil\beta_j\rceil-1\). Since \(U_j-L_j+1\ge d_j\), the clipped lower corner satisfies
\[
L_j\le\ell_j\le v_j\le\ell_j+d_j-1\le U_j.
\]
Indeed, clipping downward at \(U_j-d_j+1\) makes the upper endpoint \(U_j\); otherwise \(\ell_j\ge v_j-1\) and \(d_j\ge3\) suffice. Thus the written construction contains \(v\) and lies strictly inside the selected open box, even near its corners.

Every internal box-edge midpoint lies in that same box. The extra target edge belongs to \(W_R\) by its original midpoint condition. If its other endpoint is outside the vertex box, it lies one step beyond a face in direction \(i\), has exactly one neighbor in the box, and attaches at a boundary vertex. The pendant tip need not belong to the selected open box; the source does not require that. The box has seventy-five internal edges, so (F3) is correct.

The two strict interior vertices are adjacent in the four-vertex direction. Every lattice edge incident to either is internal to the box. Removing them leaves the connected thirty-four-vertex boundary graph, and a possible pendant remains attached to that graph. The physical source gap excludes sources from all box vertices for large \(R\); the pendant tip is only one lattice step farther away. All domain choices depend on deterministic geometry, not on the sampled flow or query record.

## Conditional completion and first entry

After conditioning the finite full flow outside \(C_e\), the original tuple, and the seed, the local residue weight has exactly the stated product form with forced divergence. Neither protected interior vertex has a source or exterior incident edge. All remaining forced charges lie on the connected boundary graph and sum to zero modulo four by feasibility. Tree routing therefore gives a valid completion that makes every protected incident edge zero.

There are at most \(4^{76}\) assignments, each of weight at most one, and one successful assignment has weight at least \(t_c^{152}\). This proves (F4) uniformly. The original endpoint coefficient is constant under the conditioning, and the independent seed does not change the local residue law.

Until the first query in \(C_e\), all exposed values are exterior. Thus every feasible completion gives the same history, next query, residual charge, and decision to stop or enter. The event \(H_e\) is exterior-measurable and contains \(\{e\in F\}\). On the inactive-interior event, each protected vertex's exposed residual charge remains zero at every prefix. Revealing another incident zero from its opposite endpoint cannot activate it. Hence the protected edge stays unqueried in the final record. This argument preserves all queried zero residues and compares complete records generated by the same policy.

## Ambient plaquette witness

The rectangular box's internal edges are connected by contained-plaquette adjacency. An optional pendant shares an ambient elementary plaquette with a perpendicular box edge at its attachment. Such a perpendicular edge always exists, including when the attachment is on a face, edge, or corner. The missing fourth vertex or edge may lie outside the resampling domain and response window; the retained-boundary definition imposes neither containment condition.

Consequently an entered successful domain contains a queried edge and the final unqueried protected edge in one ambient-plaquette adjacency component. A path between them has a final-record queried-to-unqueried transition, yielding a distinct retained response edge in \(C_e\). This proves every inequality in (F5).

The later cost floor is applicable to this ambient plaquette. It is present in the original homogeneous finite outer box, and the accepted comparison restores other deleted edges before using one queried witness. Its other edges need not be retained or belong to \(W_R\). Thus the geometry does not silently strengthen the hypotheses of the plaquette-cost theorem.

## Overlap and original-law limit

A box vertex differs from \(v\) by at most three integer steps in direction \(i\) and two transversely. Since \(v=x\) or \(x+\mathbf e_i\), the entire domain vertex set, including its possible pendant tip, lies in the support box (F6). Fixing one endpoint \(z\) of a candidate retained edge gives at most eight anchor values in direction \(i\) and five in each transverse direction. Hence there are at most 200 anchors per orientation and 600 in total. Requiring both endpoints or actual edge membership can only reduce this number.

Sum (F5) over all target edges and bound each nonempty-intersection indicator by its number of distinct retained edges. The overlap bound gives (F7) with coefficient \(\kappa_*/600\), without excluding any window boundary edge or differentiating an exponential estimate.

At fixed \(R\), both counts are bounded by \(|W_R|\). The accepted total-variation convergence of complete records therefore passes this inequality to the original critical law. The same independent seed law can be retained in the input product; the fixed ambient rule stabilizes on the finite query neighborhood determined by each finite source component. No conditional law of an infinite exterior residue field is used. Applying the accepted recordwise plaquette floor and observer comparison after this passage gives (F8).

## Exact entropy and policy seed

The actual entropy identity has the sign used in (F9):
\[
S(\tau)=\mathbb E_{\zeta_0}T_{F,W_R}
-\frac1\tau\int_0^\tau
\mathbb E_{\zeta_0}\mathcal M_{W_R}(u,F)\,du.
\]
Every expectation remains under the original critical record law. The homogeneous comparison gives \(\mathcal M_{W_R}(u,F)\ge v_{\mathrm{hom}}(u)N_W\), while \(T_{F,W_R}\le2N_W\). This proves (F9) for the same original window and fixed policy at every fixed positive \(\tau\).

The independent-seed extension preserves this exact identity, including the actual record relative entropy. For a fixed complete record \(\alpha=(\boldsymbol x,F,\eta)\), compatibility with a given seed is independent of the cooling parameter. Every compatible seed has the same exposed weight and vacuum fiber. Thus the likelihood ratio on the joint seed-record space is
\[
f_\tau(\alpha)
=\frac{D_0}{D_\tau}
\exp\left[-\tau T_{F,W_R}
+\int_0^\tau\mathcal M_{W_R}(u,F)\,du\right],
\]
which depends only on the record. Integrating against the unchanged seed law preserves this ratio. Equivalently, the conditional seed law given the record is unchanged by cooling, so joint and record-marginal relative entropies agree. Taking \(-\mathbb E_{\zeta_0}\log f_\tau\) gives precisely the identity above. The chosen policy and its entropy term are not replaced by another policy during the argument.

## Actual fraction and limiting coefficient

The accepted homogeneous estimates give \(0<\bar v_c(\tau)\le v_c<1\). Thus division by \(2-\bar v_c(\tau)\) is valid. Fourth-deficit monotonicity gives \(D_\tau\le D_0\), hence \(L\ge0\); genuine record relative entropy gives \(\mathcal K\ge0\), so \(S\ge0\). Combining (F8) with (F9) gives (F10), and replacing that denominator by two gives (F11) with the correct direction.

On the original staircase, \(L(\tau_R)\ge4\log R-\log C\), so \(S(\tau_R)>0\) eventually. The retained-loss and observer ratios are then well defined. Since \(\bar v_c(\tau_R)\to v_c\), the pointwise lower coefficient in (F10) converges to \(c_\square\kappa_*/[600(2-v_c)]\), proving the liminf in (F11a). This uses the actual \(S\), including its relative entropy, rather than substituting the guaranteed thermal lower bound for its denominator.

## Relative query-refund remainder

For \(d=c_\square\kappa_*/600>0\), (F8) gives \(\mathbb EN_W\le\mathbb E\mathcal M^{\mathrm{ret}}/d\). Multiplication by the nonnegative \(\epsilon_c(\tau)\), followed by the observer comparison, proves the complete chain in (F11b).

The two retained means are positive eventually, so division gives relative remainder at most \(\epsilon_c(\tau_R)/d\to0\). Thus each whole correction equals its retained mean times \(1+o(1)\). The accepted modulus supplies the stated \(O(\sqrt{\tau_R})\) relative rate. Using the larger explicit coefficient \(C\sqrt{\tau_R}\) directly in (F8) proves the same conclusion for that conservative correction. No count growth assumption or boundary-strip remainder is present.

## Full-count exponential moment

Within a fixed orientation and anchor residue class modulo eight longitudinally and five transversely, the integer support boxes in (F6) are vertex-disjoint. Hence the actual domains are vertex-disjoint as well. Conditioning the common exterior leaves independent feasible local laws: each unfixed divergence equation involves internal variables from only one domain, and all edges joining different domains are conditioned exterior edges.

The accepted analytical reveal construction applies to these deterministic domains. The next fresh domain is selected before its contents are revealed, and the policy continues to use only its ordinary query history. The total number of entries is a bounded stopping time for that analytical filtration. The conditional success probability is at least \(\kappa_*\); successful entered domains provide distinct final retained edges; each queried target edge requires entry to its domain. These are exactly the inputs to the stopped exponential supermartingale and the 600-factor Hölder step in (F12).

At fixed \(R,\lambda\), the final exponential is bounded by \(\exp(a_\lambda^*|W_R|/600)\), so the same original-law passage is valid. With \(\theta_*=a_1^*/1200\), its exponent at \(\lambda=1\) is \(2\theta_*N_W-B\), at least \(\theta_*n\) on the event in (F13). Markov gives exactly the stated joint tail. No terminal-count conditional binomial law or high-probability comparison with \(S\) is inferred.

## Scope

The source correctly strengthens the earlier guaranteed-contact floor to a fixed positive fraction of the actual entropy term in expectation. It also makes the query-refund remainder negligible relative to either retained mean. These lower bounds leave open a useful retained-cost upper bound with coefficient below one, and determine neither sign of the refunded bracket. They do not obstruct the full compensated method or prove a continuum fourth amplitude.

The original profiles, normalization, response window, staircase, complete stopping rule, queried zeros, and original-law averaging are retained. Only this review file was written by the reviewer. No source, canonical, pointer, navigation, peer file, numerical experiment, or commit was changed.

## Canonical integration addendum

On 2026-10-08 the joint-source contributor read the complete [canonical manuscript](../work/query-full-window-cost.md), including every proof paragraph, (F1)–(F13), and (F11a)–(F11b). The contributor also read the complete [nonparticipating independent source review](full-window-retained-cost-independent-review.md), the exact source-to-canonical diff, the source and canonical provenance footers, the updated review-opening link, and the exact three-file pointer diff. Verdict: **PASS**, with no unresolved correction. This is a contributor-authored **development audit** of the integration, not a further nonparticipating independent audit. The separate independent review passes the source proof without correction and records its reviewed source hash.

The canonical correspondence diff consists only of the title, concise opening paragraph, relative-link adjustments, and concluding provenance paragraph. All mathematical body text, labeled formulas, and scope restrictions are preserved. In particular, the clipped domain retains at most 76 edges, the inactive-interior probability remains \(\kappa_*=t_c^{152}/4^{76}\), and both overlap and packing remain 600. The actual entropy coefficient is still \(c_\square\kappa_*/[600(2-\bar v_c(\tau))]\), with the same limiting coefficient, relative query-refund consequence, full-window exponential moment, and joint tail. The seed-independent likelihood argument and equality of joint and marginal record relative entropies are retained in full.

The revised opening accurately summarizes the mean lower fraction of the actual entropy term, the relative query-refund remainder, and the full-count exponential consequence while leaving the compensated bracket's sign open. The source now links both the completed independent audit and the canonical manuscript. The canonical footer links the source, this contributor's development audit, and the separate nonparticipating review with their roles distinguished. All adjusted mathematical-input links resolve to the intended neighboring canonical files and sections.

The exact pointer diff has only the authorized three changes. The new opening paragraph in [query-retained-cost.md](../work/query-retained-cost.md) states removal of the boundary-strip error, the actual-\(S\) mean floor, and the relative remainder, while retaining the open fractional upper-bound and sign questions. The new opening paragraph in [query-boundary-concentration.md](../work/query-boundary-concentration.md) distinguishes the full-count moment and expectation-level actual-\(S\) floor from the older probability conclusion at the guaranteed-contact scale; it does not promote the joint tail to a high-probability fraction of \(S\). The replacement scope paragraph in [queried-edge-cost-refund.md](../work/queried-edge-cost-refund.md) correctly states \(\sqrt{\tau_R}\,\mathbb EN=o(\mathbb E\mathcal M^{\mathrm{ret}})\), also with the observer on the right, together with the positive actual-\(S\) retained-cost floor. It retains the unresolved useful fractional upper bound, certificate positivity, and continuum-amplitude questions.

Only this development-audit addendum was written by the contributor during integration. No independent-review, source, canonical, pointer, navigation, peer file, numerical experiment, or commit was changed by the contributor.
