# Review of the four-current allocation obstruction

Date: 2026-10-06. Reviewed [four-current-switch.md](four-current-switch.md) in full after its completion. The reviewer participated in the earlier obstruction search, then freshly audited the final statement, normalization, allocation counts, and quantifiers. This is a separate proof review, not a blind discovery, numerical scan, or proof-assistant certificate. No further subagent was used for this review.

## Finding

The fixed-total theorem is correct. On the stated doubled-corridor total current, the ratio of augmented collision mass to physical connection mass is \((L+3)/3\), including the complete same-nonnegative-source endpoint contraction available on that fiber. It exceeds \(2\) for \(L\ge4\) and is unbounded. This excludes a universal bounded-to-one allocation comparison preserving the total current and original weights. It does not contradict the forest theorem or refute the fully summed general-graph transfer inequality.

## Normalization check

For one ordered source pair, multiplying its probability \(h_ah_bG_{ab}/v\) by the sourced-current normalization \(Z_{ab}^{-1}\) and the sourceless normalization \(Z^{-1}\) gives \(h_ah_b/(Z^2v)\), because \(G_{ab}=Z_{ab}/Z\). Two independent samples therefore give the denominator \(Z^4v^2\) used in the note. For the physical event, colors 2 and 4 are unrestricted and sum to \(Z^2\); the remaining sourced-current meeting mass is \(Z^2v^2\delta\). Hence both identities in its equation (3) retain the original physical normalization.

The physical event in this audit is union connectivity in colors 1 and 3. It is not direct intersection of their individual marked components. This distinction matters in the aligned channel, where a connected corridor can alternate colors 1 and 3 arbitrarily.

## Allocation check

The cut parity constraints determine the possibilities independently on every backbone edge, since the underlying base graph is a tree.

* In the aligned channel, each color has even cut parity. With exactly two labeled links, both links must have the same color. Thus the full fiber has \(4^L\) allocations. Augmented collision requires the binary group word to be a prefix of \(\{1,2\}\) followed by a suffix of \(\{3,4\}\). The \(L+1\) choices of meeting vertex are disjoint, including the two endpoint choices; each group word has \(2^L\) individual-color realizations. Physical connection instead permits precisely colors 1 and 3 at each edge, also with \(2^L\) realizations.
* In either crossing channel, colors 1 and 3 each have odd cut parity. The two links therefore consist of one of each color, with two choices of the labeled-link assignment. Every such allocation satisfies both events. Each crossing fiber has \(2^L\) allocations.

In particular, the three total fiber cardinalities are unequal. No two-color equal-fiber assertion is used or available here. Summing the event counts gives exactly the ratio claimed in equations (7) and (9) of the reviewed note.

The subsequently added cyclic-support remark also checks: the two new degree-two vertices force all three unit triangle links to share one color, giving a factor four, and attachment at a single articulation vertex cannot change either meeting event.

For a split into four currents, the number of link colorings is \(\prod_e m_e!/\prod_jn_j(e)!\). Multiplication by \(\mathsf w(m)\) therefore recovers \(\prod_j\mathsf w(n_j)\) exactly. With uniform coupling, the four single leaf edges and the \(L\) doubled backbone edges give \(\mathsf w(m)=2^{-L}K^{2L+4}\), so the unnormalized three-channel masses stated after equation (8) are correct. Positive nonuniform couplings change only this common factor.

## Source and quantifier check

The four-color boundary identity forces the symmetric difference of the four formal endpoint occurrences to equal the four distinct leaf vertices. Since there are exactly four occurrences, each leaf must occur exactly once; repeated endpoints and endpoints elsewhere are impossible on this fixed-total fiber. Thus there are exactly \(4!=24\) feasible ordered endpoint tuples, divided into three pairings with eight tuples each.

Reversing either ordered pair leaves the corresponding marked source component unchanged, because the two distinct source endpoints are connected in the sourced current itself. Interchanging the two source pairs is realized by swapping colors \(1\leftrightarrow3\) and \(2\leftrightarrow4\). Both events are invariant under that swap. Therefore all eight orientations have the claimed equal mass and common source factor \(h_ah_bh_ch_d\). Positivity at the four leaves makes the denominator nonzero; arbitrary additional source weights do not contribute to this fiber.

The conclusion is a failure of a universal constant over the indicated family of finite positive-coupling graphs and fixed total currents. It does not assert that every total current is bad, or that the corresponding fully summed graph-level inequality fails.

## Boundary-sector refinement

The fixed-total count by itself proves that a successful argument cannot remain pointwise in the total current. The stronger statement in the reviewed note that compensation must include different total-boundary sectors also has a direct check, after summing all total currents in the four-distinct-leaf sector.

Keep the same underlying leaf-corridor tree and put \(t=\tanh K\in(0,1)\). The two aligned source paths consist of their respective two leaf edges, separated by \(L\) backbone edges. The inherited exact connector formula gives their correlation-weighted augmented contribution

\[
t^{2L+4}\bigl[1+L(1-t^2)\bigr],
\]

whereas their physical contribution is \(t^{2L+4}\). For either crossing pairing, the two deterministic source paths overlap on the backbone, so both meeting probabilities equal one and the product of the two source correlations is \(t^{2L+4}\). Consequently, even after summing every total current with this four-leaf boundary, the three-channel ratio is

\[
1+\frac{L(1-t^2)}3\longrightarrow\infty
\qquad\text{for fixed }t\in(0,1).
\]

The ordered-source and auxiliary-partition factors again cancel. This calculation uses the exact tree connector formula in the inherited [source-averaged transfer note](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), whose distinction between fixed endpoints and the full source average is retained. It confirms that merely summing different total currents while preserving this endpoint multiset cannot repair the obstruction. Other source multisets, hence other total-boundary sectors, are necessary for a universal same-source comparison in this example.

The inherited forest theorem supplies that compensation after the full sums. It remains logically consistent with every count and ratio above. No general cyclic-graph transfer estimate or critical-model conclusion is established by this review.
