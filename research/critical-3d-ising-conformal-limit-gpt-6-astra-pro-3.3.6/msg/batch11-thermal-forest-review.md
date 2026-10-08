# Complete independent review of the B11 forest and bridge response

Unit: Ising 3.3.6. Reviewer: linear-source contributor. Date: 2026-10-09, Asia/Shanghai.

**Verdict: PASS for FM1–FM14 and all stated finite scopes.** No mathematical revision is requested.

Reviewed manuscript: [batch11-thermal-forest-monotonicity.md](../work/batch11-thermal-forest-monotonicity.md).

Complete mathematical freeze read and checked: `1801fe626ea26b9468987012e895d2ce0f296adee7321df28356be42b38b7fd0`.

## Independence and coverage

The reviewer did not develop this manuscript, its inserted-edge derivative formula or the bridge argument. The separately developed LF manuscript also derives a tree four-point identity from independent edge spins, before this review began; that shared elementary representation is disclosed and is not a second vote on LF. The present review independently reconstructs the normalized derivative for an arbitrary inserted pair, the full geometry case split, the bridge formulas, and the inherited tensor consequence. No graph enumeration or author-written test was used as a substitute for review.

The whole manuscript was read, including its source audit, scope warnings and initial-time qualification. The relevant original thermal-decomposition proof was also read through TD20, including the 24-chain counting, the S6 use, and the constants 2304 and 2496. Its already reviewed classical S6 input is retained as background; this review is not represented as a new full review of Sylvester's primary proof.

## 1. Physical differentiation, FM1–FM5

The definition differentiates a finite normalized spin law. For any even formal list A,

\[
\partial_{xy}G_A=G_{A\triangle\{x,y\}}-G_AG_{xy}.
\]

Root and edge products are an independent parametrization of a free zero-field tree. Canceling spin multiplicities modulo two gives the odd-cut set `E_A`, so multiplication by the path product for `xy` cancels exactly the common path edges. Therefore

\[
G_{A\triangle\{x,y\}}
=G_AG_{xy}\prod_{e\in P_{xy}\cap E_A}t_e^{-2},
\]

which reconstructs FM5. The formula only describes the derivative at the tree baseline. It does not require the graph at positive inserted coupling to remain a tree, so it applies to absent edges and to existing edges alike. All `t_e` used in this division are strictly between zero and one in this part of the proof.

The source-square expansion has coefficient `2 w_x w_y` for each unordered distinct source pair; its diagonal is constant. Thus FM3 has the correct coefficient and does not differentiate the external baseline variance normalization.

## 2. Four-observation geometry and cancellation, FM6–FM9

For four distinct marked vertices, the central edges with two marks on each side form a path, possibly with no edges. The remaining marked hull consists of four arms. Internal marked vertices and collinear configurations are accommodated by zero-length arms. Choosing the pairing that joins marks on each side produces two edge-disjoint paths `Q_1,Q_2`.

The independent-edge moment expansion gives the four-point moment `H`, the noncrossing pair product `H`, and the two other pair products `H c²`. Hence `U_4 = −2 H c²`, with the factor of two fixed by the two crossing pairings. This recovers FM6 without inferring an absent-edge derivative from that monomial.

Writing `A = ρ_ab(P)` and `B = ρ_cd(P)`, the derivative of the four-point moment minus the noncrossing pair product, divided by `G_xy`, is

\[
H[(AB-1)-(A-1)-(B-1)]=H(A-1)(B-1).
\]

The other two pair products give exactly the four cross ratios and their four normalization subtractions in FM7. No normalization term has been omitted.

When `A = 1` or `B = 1`, the first term is zero and every cross ratio is at least one, which proves the sign. When `A > 1` and `B > 1`, the insertion path must visit both disjoint observation-pair paths. It traverses the complete central segment. A simple path cannot use both arms of one observation pair and also travel toward the other pair; that would create three path branches at the same junction. Thus, after relabeling within each pair, the four cross ratios are exactly

\[
c^{-2}AB,\quad c^{-2}A,\quad c^{-2}B,\quad c^{-2}.
\]

Substituting in FM7 produces

\[
H(AB-A-B+1)-H(AB+A+B+1-4c^2)
=-2H(A+B-2c^2),
\]

which proves FM9. This checks the case of a newly inserted edge that creates a cycle, rather than merely the already known existing-tree-edge monotonicity.

The strictness claim is also correct under its explicit positive-tree and four-distinct-mark hypotheses. If the insertion path shares no marked-hull edge, every ratio is one. If it shares an edge, either the positive `A,B` case applies or one of the four cross-pair ratios is strictly greater than one, because those paths cover the marked hull. A shared vertex without a shared edge creates no ratio change.

## 3. Repeated labels and disconnected or zero-coupling cases

Directly expanding the three pair products gives the four repeated-label identities in FM10: `−U_4` is respectively `2`, `2 G_ab`, `2 G_ab²`, and `2 G_ab G_ac`. Their derivatives have the required sign by the ordinary two-point GKS inequality in any finite ferromagnet. Inserted endpoints may coincide with observation labels; formal multiplicities were not discarded.

The continuity argument for a disconnected forest is legitimate. Connecting its positive-coupling components by a finite set of auxiliary edges of strength epsilon gives a positive tree without cycles. The inserted pair can be arbitrary throughout. Finite spin partition functions, their moments and the indicated first derivatives are continuous at epsilon zero. This passes FM2 without dividing by a vanished path product. Omitting or regularizing designated zero edges causes no additional assumption.

## 4. Bridge formulas, FM11–FM13

Removing a bridge gives two independent zero-field components. The density of the original graph relative to their product is `1 + t σ_v σ_w`: the expectation of the exponential bridge factor is `cosh J_e`, since the two endpoint means vanish separately. This normalization check is essential.

For a `4+0` observation split, the marginal on that side is independent of the bridge strength. For a `3+1` split, the four-point moment and each of its three subtracted pair products acquire the same factor `t G_dw^R`; the remaining bracket is precisely `U_4^L(a,b,c,v)`. For a `2+2` split, the four-point moment cancels the within-side pairing, and the two cross pairings give `−2 t² G_av^L G_bv^L G_cw^R G_dw^R`.

This derives every row of FM12, including formal repeated labels and the exchanged-side cases. The ordinary fourth-cumulant sign and nonnegative two-point functions give monotonicity in `t`, and `dt/dJ_e > 0`. The bridge remains a bridge when only that one coupling is increased, so integration along that perturbation is allowed. None of this justifies iterating arbitrary chord insertions in a graph that has acquired cycles; the manuscript explicitly separates those statements.

## 5. Source-tensor consequence, FM14

The inherited thermal decomposition has `L = P + R`, `0 ≤ P ≤ S`, and `||S|| ≤ 24 sqrt(A)`. Under the independently verified S6 sign its exact source-leg bound gives `−R ≤ 2S`. FM2–FM3 now supply `R ≤ 0` on every forest, so `0 ≤ −R ≤ 2S` and

\[
|L|=|P-(-R)|\le\max(P,-R)\le2S.
\]

Consequently `||L||² ≤ 48² A = 2304 A`. The reviewed connected-observation hierarchy adds `192 A` to bound the fourth derivative of the even posterior variance, yielding `2496 A`. Repeated tuples were already included in this tensor sum and are not added a second time.

The bridge-endpoint source case follows because its only nonconstant source-square perturbation is the bridge edge. These are initial zero-field derivative statements. No positive-time estimate, graph-size-uniform Taylor remainder or full critical cubic application is hidden in the argument.

## Review conclusion

The complete normalized-coupling argument is valid for its stated restricted models. It neither adopts the unresolved general fourth-Ursell monotonicity proof nor contradicts the recorded failure of that proof's auxiliary lemma. All FM1–FM14 statements pass at the mathematical freeze above. Any later edits limited to linking this review or updating status are metadata only and should be bound separately from this mathematical freeze.
