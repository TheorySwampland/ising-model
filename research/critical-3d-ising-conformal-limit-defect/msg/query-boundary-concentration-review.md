# Review of query-boundary concentration

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](query-boundary-concentration.md), equations (C1)–(C19), and reread its accepted [canonical input](../work/query-retained-cost.md) and [resampling source](query-boundary-resampling.md). Verdict: **PASS**. No mathematical correction is required.

## Review provenance

The reviewer did not write this manuscript. During development, the reviewer independently reconstructed and checked the disjoint-box conditioning, coloring, predictable block revelation, stopped exponential process, and resulting original-law probability bound. The thermodynamic-limit author later supplied the two-factor Laplace transfer, whose algebra the reviewer also checked before reading the completed file. Those formula checks are development contributions, separately disclosed here. This review audits the whole actual written argument and its interfaces; it is not a claim of independent discovery after publication.

After that full read, the author added the explicit definitions \(t_c=\tanh\beta_c\) in (C3) and \(a_c=t_c/(1-t_c^2)\) beside the cost constant preceding (C16). Both additions were reread in the actual source and agree with the accepted notation; no formula or conclusion was altered.

## Local geometry and product conditioning

The box in (C1) has thirty-six vertices and seventy-five internal edges. Its central endpoints are its only strict interior vertices; every edge incident to either is internal. The remaining boundary graph is connected. The stated anchor residues give thirty-six classes per orientation, hence exactly 108 classes. Two distinct anchors in one class differ by at least four lattice steps in the long direction or three steps in a transverse direction. Their corresponding vertex intervals are disjoint in at least one coordinate, so the vertex boxes are disjoint, not merely their central edges.

After conditioning the full finite flow outside the union of a class's internal edge sets, an edge joining different boxes is already fixed. Every remaining divergence equation involves the internal variables of at most one box. Thus both the edge weight and the feasible-assignment set factor over the boxes. Positive-probability exterior data make each factor feasible. Fixing the original tuple makes its endpoint coefficient constant, and fixing the independent seed leaves this residue law unchanged.

The deep condition excludes all source sites from every such box. No exterior edge touches a central endpoint, so each endpoint's forced divergence is zero. Feasibility makes the total forced boundary charge zero modulo four. A spanning tree on the boundary routes those charges with every central incident edge zero. One such assignment has weight at least \(t_c^{150}\), and the whole feasible partition sum is at most \(4^{75}\). Therefore (C4) holds uniformly with the same \(\kappa\), even after all the other boxes' exterior data have been fixed.

## Predictable revelation and stopping

The distinction between analytical information and the policy's exposed history is essential and is stated correctly. Once the exterior and previously entered blocks are known, the analysis can simulate the unchanged policy through every intervening query until its first query in an untouched block or its complete stopping. The next block's identity, when it exists, is determined before that block is revealed. Values analytically learned inside old blocks are supplied to the policy only when the policy actually queries their edges.

Untouched blocks retain their independent conditional laws. Adaptively choosing one by a measurable index therefore preserves its success probability lower bound \(\kappa\). Earlier success indicators are functions of already revealed blocks and cause no further conditioning on an untouched block. This establishes (C5).

One may take the stage-\(k\) analytical filtration to include the first \(k\) fully revealed blocks and the subsequent deterministic simulation up to the next fresh entry or stopping. Then \(\{K>k\}\) is measurable at that stage. On this event the conditional multiplier of (C6) is at most
\[
e^{a_\lambda}\bigl(1-\kappa+\kappa e^{-\lambda}\bigr)=1;
\]
on \(\{K\le k\}\) it is one. Thus the displayed stopped process is indeed a supermartingale. There are at most \(|\mathcal C|\) stages, including the case of no entry, so its terminal expectation is bounded by its initial value. This proves (C7) without integrability or unbounded-stopping concerns. The source correctly makes no binomial claim after conditioning on the adaptive terminal number \(K\).

## Boundary witness and class moment

On an entered inactive-interior block, each central endpoint's exposed residual charge stays zero at every prefix. A later zero query from a boundary vertex cannot change that fact. Neither central endpoint can be selected, so the central edge is unqueried in the final complete record. Queried zero residues elsewhere remain in that record.

The internal edge graph under contained-plaquette adjacency is connected, as in the accepted resampling proof. Consequently a path from the entered queried edge to the final unqueried central edge supplies a queried-to-unqueried transition in the final record. Its retained member lies inside \(E_e\subseteq W\). Different successful boxes of this class have disjoint internal edge sets, so these witnesses count distinct retained edges. This proves \(Y\le B\), with no incidence count substituted for \(B\).

A queried central edge implies entry to its box, giving \(N_{\mathcal C}\le K\). Since \(a_\lambda>0\) and \(\lambda>0\),
\[
a_\lambda N_{\mathcal C}-\lambda B
\le a_\lambda K-\lambda Y.
\]
This is the correct direction for (C8). Averaging the exterior restores exactly the original tuple-conditioned charged-flow law and seed. All post-entry records are generated by the same policy, so no old record is preserved while some of its query constraints are discarded.

## Hölder and critical passage

The classes partition the deep central edges, and Hölder with all 108 exponents equal to 108 gives (C9). Each class uses the same whole-window boundary count \(B\), so the product's boundary exponent is exactly \(-\lambda B\). Independence across classes is unnecessary and is not asserted.

At fixed \(R,W,\lambda\), the resulting observable is bounded above by \(\exp(a_\lambda|W|/108)\). The accepted complete-record total-variation convergence therefore passes this moment inequality to the original critical law. For the independent seed, the input law is first multiplied by the same seed distribution. The fixed ambient policy then stabilizes on the finite query neighborhood determined by each finite source component, as in the accepted resampling passage. This also gives joint convergence with the tuple and seed retained.

The optional conditional statement after (C10) is justified: multiply the finite conditional inequality by an arbitrary bounded nonnegative measurable function of tuple and seed, pass the bounded joint expectation, and use the characterization of conditional expectation. The unconditional (C10) already suffices for every later result. All full-exterior conditioning occurred in finite volume; an infinite exterior-flow conditional distribution is never assumed.

## Joint tail and original staircase

With \(\theta=a_1/216\), the moment exponent at \(\lambda=1\) is \(2\theta N_{\mathrm{deep}}-B\). On the event in (C12), it is at least \(\theta n\). Markov's inequality therefore gives exactly the claimed joint lower tail, also for real \(n\ge0\).

The source uses the already accepted inner-band experiment at the original staircase. Its inputs in (C13) preserve the same four profiles, original critical record law, unchanged \(W_R\), and unchanged \(\tau_R\). The auxiliary inclusion \(I_R\subseteq W_R^{\mathrm{deep}}\) removes the collar-boundary subtraction only for these inner-band queries.

From \(T_{F,I_R}\le2N_{I_R}\), the sign of the exponential comparison is
\[
e^{-2\tau_RN_{I_R}}\le e^{-\tau_RT_{F,I_R}}.
\]
At \(n_R^*=\log R/\tau_R\), the Markov factor is \(e^{2\tau_Rn_R^*}=R^2\), so (C14) follows from \(CR^{-4}\). Combining this count tail with (C12) gives (C15). Its second error is at most \(R^{-2}\) eventually because \(\tau_R\to0\). Strict thresholds and the weak event in (C12) handle noninteger counts without rounding.

The pathwise comparison \(\mathfrak R\ge\mathcal M^{\mathrm{ret}}\ge c_\square B\) has the correct direction for both lower-tail inclusions in (C16). Both final costs remain in the original response window under the original critical law.

## Direct retained-loss Laplace transfer

For \(a=a_1/108=2\theta\), \(p_R=a/(a+2\tau_R)\), and \(q_R=2\tau_R/(a+2\tau_R)\), both exponents lie in \((0,1)\), sum to one, and satisfy \(q_Ra=2\tau_Rp_R\). Thus the equality inside (C17) holds pointwise. Hölder bounds its two factors by (C10) and the inherited inner-band estimate, yielding \((CR^{-4})^{p_R}\).

Because \(\mathcal M^{\mathrm{ret}}\ge c_\square B\),
\[
e^{-(q_R/c_\square)\mathcal M^{\mathrm{ret}}}
\le e^{-q_RB}.
\]
The larger observer obeys the same upper bound on its negative exponential. This proves both parts of (C18) with the stated coefficient; that coefficient defines a Laplace observable and does not retune the original thermal experiment.

At the threshold in (C19), \(q_R\theta/\tau_R=p_R\). The Markov factor is therefore \(R^{p_R}\), leaving exactly \(C^{p_R}R^{-3p_R}\). Since \(p_R\to1\), eventually \(p_R\ge2/3\); also \(C^{p_R}\le\max\{1,C\}\). The claimed \(O(R^{-2})\) consequence follows, with the same result for the observer.

## Scope

The manuscript establishes the actual-law exponential moment, its joint lower tail, the original-staircase retained-loss probability bound, and the direct Laplace transfer. It retains complete adaptive histories and queried zeros. It assumes no independence of entries, of color classes, or conditional on a terminal adaptive count.

The scale \(\log R/\tau_R\) is the guaranteed thermal-contact scale. The actual positive entropy term \(S(\tau_R)\) can be larger. The reviewed results give no fixed-fraction comparison with that unknown term, no sign for the refunded entropy bracket, no obstruction to the full compensated method, and no continuum fourth amplitude. The source states these limits correctly.

Only this new review file was written. No source, canonical, pointer, navigation, peer file, numerical experiment, or commit was changed by the reviewer.

## Canonical promotion addendum

On 2026-10-08 the joint-source reviewer checked the exact source-to-[canonical manuscript](../work/query-boundary-concentration.md) correspondence, the updated source and canonical provenance footers, and the exact tracked diff of [query-retained-cost.md](../work/query-retained-cost.md). Verdict: **PASS**, with no unresolved correction. This was a promotion-fidelity audit of the previously passed proof, not a repeated derivation.

The source-to-canonical diff consists exactly of two relative-link adjustments and the concluding provenance paragraph. Every equation (C1)–(C19), its supporting argument, both explicit constant definitions, the original-law and original-staircase conventions, and the complete scope restriction are preserved. The resampling link now resolves from `work/` to its source in `msg/`, and the inner-band link resolves to the neighboring canonical query-retained-cost manuscript. The source's new canonical backlink and the canonical manuscript's source and review links point to the corresponding artifacts.

The provenance records that the thermodynamic-limit and hub authors independently derived the fresh-box mechanism, that the hub author sharpened the coloring to 108 classes, and that the research lead subsequently supplied a parallel route suggestion. It separately records the thermodynamic-limit author's two-factor Hölder transfer and the research lead's full source-and-review verification. This preserves the distinction between development, later parallel suggestion, and full actual-file verification; the reviewer's earlier formula contributions remain disclosed above.

The tracked query-retained-cost diff is exactly one new opening paragraph. It points to the concentration theorem, states the exponential-moment advance and the retained-loss floor \(c\log R/\tau_R\) with probability \(1-O(R^{-2})\), and retains the same original law, window, and staircase. It explicitly limits the scale to guaranteed contact and makes no fixed-fraction comparison with the actual positive entropy term or conclusion about the refunded bracket. It introduces no stronger theorem claim.

Only this review addendum was written during the promotion audit. No canonical, source, pointer, navigation, peer file, numerical experiment, or commit was changed by the reviewer.
