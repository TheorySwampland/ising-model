# Complete nonauthor review: six formal spins and eight matchings on a forest

Reviewer: root, Ising 3.3.3. Review date: 2026-10-08 UTC. The reviewed manuscript is the unchanged author-frozen [tree-sixth-matching-bound.md](../author/tree-sixth-matching-bound.md), Git blob 9c01b93f016fca9e264501d6833081fdd26eb731, 14,718 UTF-8 bytes /151 LF /zero CR, SHA-256 2662e9739cf11e54c7c40a6676ce0b1d8beddc0e5f5bca0350acd69bb651623c. Its actual separate freeze is 18b8b770bc62cbd42291c4f4b6f082646bef9f48, SHA-256 5b3c80d9b4d5637bef0988e25d78605097535be74bf10dc8e9f55423a7b53cb4.

**Decision: PASS for the complete stated theorem and its bounded companions. Required mathematical corrections: zero.** FT1–FT8 prove the sharp coefficient two on every finite free zero-field ferromagnetic forest and every family of eight distinct formal matchings. FT9 proves the named homogeneous six-cycle identity. FT10 is an exact general-law identity whose needed sign comparison remains unproved. This review does not promote that comparison to a general-graph theorem.

The author is new_unit_intake; transport_review is an author-side collaborator for the specified cycle, the old-majorant obstruction and the disclosed overlapping identities. Root assigned the research question and source-tensor motivation, received formula announcements, and read the recovered same-author 121-LF predecessor before reading this frozen 151-LF manuscript. Root did not supply the tree reduction, the two skeleton formulas, the eight-matching argument, the cycle computation or FT10. This is a complete nonauthor review with disclosed prior exposure, not a claim of first exposure only after freeze. The two author-side investigators are not counted as independent reviewers of this manuscript.

## RF1. Formal positions, independence and the cumulant

At zero field, only the even-block partitions contribute to a sixth joint cumulant. Their block sizes are six, two plus four, and two plus two plus two. The partition coefficient is respectively 1, -1 and 2. There are fifteen formal two-subsets and fifteen formal perfect matchings. Thus the displayed cumulant formula, including all multiplicities, is correct.

If the formal list uses at least two independent forest components, its joint moment generating function factors into functions of disjoint nonempty sets of formal variables. A mixed derivative of the logarithm across all six variables vanishes. This proves U6=0 in that case, regardless of repetitions within each component. Every matching product remains nonnegative. Restricting the proof to one tree therefore loses no case.

All labels are formal positions throughout. Equal physical vertices simplify a moment only after the labelled partition or matching has been selected. They never remove a formal edge, matching or multiplicity. This also makes the equality example of six copies of one symmetric sign valid: its sixth cumulant is 16 and each of eight matching products equals one. The coefficient two is therefore necessary within the theorem's actual class.

## RF2. Exact tree reduction and its boundary values

The map from a root sign and all edge signs to the tree spins is bijective. The zero-field Gibbs weight factors over edge signs, making them independent with means tanh J_e, independently of the uniform root sign. Expanding a product of an even number of marked spins gives FT3; the exponent is the parity of the number of formal marks on one side of each edge cut. For an even total, either side gives the same parity. Odd moments vanish.

For a repeated physical mark, adding a distinct pendant leaf for each formal occurrence gives six distinct terminal positions. At finite pendant coupling, summing that new leaf contributes a spin-independent factor to the old marginal. Letting its reliability tend to one identifies the new leaf with its marked spin. All finitely many relevant moments are polynomials in the reliabilities, so this use of the closed interval [0,1] is exact and requires neither a uniform-volume limit nor a field perturbation.

Pruning all branches with no labelled terminal includes repeatedly removing unlabelled leaves. An unlabelled degree-two vertex on the remaining tree can be suppressed because independent consecutive edge signs have product mean equal to the product of their means. A higher-degree vertex can be replaced by a trivalent tree of reliability-one bonds; all replacement spins are equal. These steps preserve the entire six-spin marginal. They cover physical marks in the original tree interior and multiple formal leaves at the same physical vertex.

After pruning and suppression, there are six labelled leaves and only trivalent internal vertices. If I is the internal count, the degree identity 6+3I=2(6+I-1) gives I=4. Their induced graph is a connected four-vertex tree of maximum degree three, hence either a star or a path. These are exactly the two skeletons used in the proof.

For each external leaf edge, its formal label belongs to precisely one block of each cumulant term and one edge of each matching. That leaf reliability therefore occurs to the first power in every complete product. Factoring the product L of all six leaf reliabilities is legitimate even at L=0: both sides vanish there. No division or exclusion of a zero-coupling face is used. Suppressing L in the subsequent formulas is an algebraic convention, not a change of model.

## RF3. Balanced skeleton

After removing L, the formal list is A,A,B,B,C,C, with pair correlations ab, ac and bc between the three parent spins. The pair-times-four sum has three within-cherry contributions equal to one and four contributions for each squared cross correlation. This gives the first sum of FT4.

The fifteen matchings consist of the original three cherries, six matchings with exactly one within-cherry edge, and eight with none. Their products give the second sum of FT4. In the cumulant, the constant and square terms cancel, leaving 16a²b²c² exactly.

Each internal cut separates two positions. A matching crosses it zero or twice; it cannot cross once. On [0,1], its factor is consequently at least the reliability squared. Each matching product is at least a²b²c², and any eight distinct matching products pay half the cumulant. This proves the sign and upper bound, including a zero internal reliability.

## RF4. Caterpillar and all eight-element families

The reduced list A,A,B,C,D,D is on a four-site chain with consecutive correlations a,b,c. Its sixth moment is b. In the pair-times-four sum, AA, DD and BC contribute 3b. The two AB and two AC formal pairs contribute 4a²b; the two BD and two CD pairs contribute 4bc²; the four AD pairs contribute 4a²bc². These are all fifteen pairs and give FT6.

The middle cut separates three positions from three. Three-crossing matchings are exactly the six bijections across that cut, each with product a²b³c². A single-crossing matching chooses one cross edge and the two remaining within-side pairs. The nine products are b once, a²b twice, bc² twice and a²bc² four times. Substitution into the full cumulant expansion leaves 4a²bc²(1+3b²), with no omitted repeated-position term.

Among any eight distinct matchings, at most six have three middle crossings, so at least two have one. A one-crossing product is at least a²bc²; a three-crossing product is at least a²b³c². The final difference is exactly

\[
a^2bc^2\{n+(8-n)b^2-(2+6b^2)\}
=a^2bc^2(n-2)(1-b^2)\ge0.
\]

This argument covers every eight-element family directly. The author's checker enumerates only the thirty fixed-reference cases on the two skeletons; the stronger arbitrary-eight theorem is supplied by this combinatorial argument, not by reinterpreting those thirty cases as an exhaustive enumeration of all eight-subsets. Boundary values a,b,c in {0,1} are harmless. FT1–FT8 are complete.

## RF5. Independent analytic verification of the six-cycle identity

FT9 concerns one fixed graph and one reference matching. A separate hand expansion in this review verifies its integer-polynomial identities without running the author's checker. Let Z=1+t⁶ and g_d=(t^d+t^{6-d})/Z.

The sixth moment has numerator 2t³. For the fifteen pair-times-four terms, classify the removed pair by its cyclic distance:

| Distance | Number of formal pairs | Pair numerator | Four-point complement numerator |
| --- | ---: | --- | --- |
| 1 | 6 | t+t⁵ | t²+t⁴ |
| 2 | 6 | t²+t⁴ | 2t³ |
| 3 | 3 | 2t³ | t²+t⁴ |

The complement numerators follow from the two complementary edge subsets with the required four odd vertices. Consequently, before the final factor Z, the pair-times-four numerator is

\[
6t^3+24t^5+24t^7+6t^9.
\]

For the matching sum, the five distance types have counts

\[
(1,1,1):2,\quad(1,1,3):3,\quad(1,2,2):6,
\quad(2,2,3):3,\quad(3,3,3):1.
\]

There is one matching with all three opposite pairs. For each chosen opposite pair, the other two nonopposite pairings give one type (1,1,3) and one type (2,2,3). Among the remaining eight matchings without an opposite pair, two are alternating nearest-neighbor matchings; the other six have type (1,2,2). Thus this classification exhausts all fifteen without numerical sampling. It gives

\[
Z^3\sum_M w_M
=2t^3+12t^5+24t^7+44t^9+24t^{11}+12t^{13}+2t^{15}.
\]

Combining this with 2t³Z² and the preceding pair-times-four numerator times Z yields

\[
Z^3U_6=24t^7+80t^9+24t^{11}.
\]

For the stated reference {01,25,34}, the eight allowed matchings have products 4g₁g₂²+2g₁²g₃+2g₂²g₃. Expansion gives exactly the FT9 polynomial for Z³D. Their difference is 16t⁵(1-t⁴)². Since Z>0 throughout the physical interval and its closed endpoint, this proves the stated sign. The weak-coupling ratio U6/D is 3t²+O(t⁴).

The two alternating nearest-neighbor matchings are edge-disjoint. Every single-edge exclusion leaves at least one, so the old twelve-term minimum is at least g₁³. Its ratio to D diverges as a constant times t⁻². This proves failure of that particular comparison of majorants and gives no failure of the actual cumulant estimate. The named cycle varies a coupling; it is not the fixed three-dimensional critical model.

## RF6. Exact general-law identity and the unresolved sign

For three specified formal pairs, their product-variable third cumulant is S6 minus the three reference-edge times four-point terms plus twice the reference matching weight. Of the other fourteen matchings, six share exactly one reference edge and eight share none. Among the twelve formal cross edges, each one-shared-edge product appears twice. Expanding FT10 with those multiplicities reproduces 2D-U6 exactly.

The identity only needs zero field for the six-spin cumulant expansion. Repeated physical marks are still permitted. In a ferromagnet its twelve covariance braces are nonnegative by GKS, including when products cancel repeated physical signs.

The triangle example is a valid warning about the remaining sign: for three independent symmetric spins, the three products ab, bc and ca have zero means and pair moments, but product one. Their third cumulant is positive. Therefore the first term on the right of FT10 cannot simply be discarded. The manuscript correctly leaves the comparison between this cumulant and all twelve covariance terms open.

This does not prove or disprove the sharp general-graph bound, an upper bound with a larger finite constant, or the separately needed general sixth-Ursell sign. It also does not replace a cyclic Ising law by a spanning-tree law. These limits are part of the PASS decision.

## RF7. Original-source application and prior attribution

NK1–NK12 were freshly read at local-source lines 1–172. The whole source was also rebound to its actual immutable path at SP commit 8f8818508af9247df89665fea8f7cfb003cb0f07, where its blob is e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd. NK5 excludes one formal edge, leaving twelve matchings; NK11–NK12 turn its square into six-cycle products. These are already established comparisons and are not claimed here as new general-graph bounds. The rest of that 527-LF source was not newly read in this review.

TD was read completely, 341 LF, during the preceding SP source work and retained here; its whole immutable path was rebound at the same SP commit to b6ec61138ded51f671da8538cf6f76382b84dc97. This review does not add a new complete TD review or external sixth-sign audit. The source-ended chain application remains conditional on a general-graph exclusion estimate for the actual original law. The forest proof supplies no such transfer.

Root made a bounded external literature lookup before reviewing the freeze. The official Sylvester body was unavailable through the opened publisher page; selected Newman and Boel–Kasteleyn material supplied no new premise for this proof. The finite forest theorem and the analytic cycle verification above use no external sign or thermal-monotonicity theorem. No inaccessible source or search snippet is treated as a proof.

## RF8. Computation, recovered history and review scope

The complete 181-LF author checker was statically read. Its integer polynomial operations retain negative coefficients rather than using Counter subtraction that discards them. It recursively constructs the fifteen formal matchings, keeps moment parity separate from matching multiplicity, and uses the correct factors Z², Z and 1 in the cumulant numerator. The cycle boundary calculation uses exactly the six graph edges. Its two skeleton cases and the fully doubled three-site case have the declared formal scope.

The entire structured data of the 1,850-LF saved report were read through a lossless compact rendering: global metadata, all four fixtures, all thirty reference cases and every polynomial, count and certificate. This was a reading/formatting operation. **Reviewer mathematical program runs: zero; checker replays: zero; independent checker implementations: zero.** RF2–RF6 are direct mathematical reconstructions, including the alternative analytic cycle expansion.

The author's recovered record confirms two failed imports before calculation, two successful inline calculations and one successful saved-checker execution. It also preserves an older byte-identical report whose generation operation has not been recovered. The present review does not infer another execution from file timestamps and does not certify an exact all-history total. Both same-author manuscript versions and both report objects are preserved. Their agreement supplies no additional independent proof or review.

The complete current 151-LF manuscript, source ledger, execution history and freeze were read. The recovered 121-LF predecessor was read before the final manuscript; this exposure is disclosed above. Every bound object was separately checked for exact identity. Whole-byte preservation of the two source manuscripts is distinct from the bounded semantic source scopes in RF7.

There is one complete nonauthor review of this manuscript in this packet. Root's author-question role, prior exposure, and administrative identity checks are not concealed; transport_review's author-side participation is not counted as a review. No mandatory mathematical, scope or source-attribution correction is requested. All original author bytes, historical pending statements and execution uncertainty should remain unchanged, with adoption recorded separately.

The original research objective remains open: an actual fixed positive non-Gaussian amplitude, the single fixed pure-power normalization, all-real-mesh unique field and mixed-moment limit, the prescribed OS properties and full admissible Möbius/SCT covariance are not established by this forest and cycle result.
