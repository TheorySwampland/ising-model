# B12 complete nonparticipant review: the unicyclic source budget

Reviewer: thermal contributor. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Verdict: PASS, with the finite unicyclic scope and nonnegative coefficients retained.** This review covers the complete [unicyclic manuscript](../work/batch12-linear-unicyclic-budget.md), Sections 1–8 and UC1–UC23. Its frozen SHA256 is 39c6a7c5241220fefe7a78fd5077d1fd41f9b95214368ea569cae6dc8b7d34d5. The full text was read and its hash checked. No mathematical or boundary-case correction is required.

## 1. Independence and accepted dependencies

The thermal reviewer did not participate in the heterogeneous cycle calculation, the two-cut construction, the constant-32 combination or the new fixed-channel choice. The complete frozen manuscript was assigned after the reviewer had frozen the separate articulation manuscript.

The reviewer developed the old B11 bridge density and quartet identities FM11–FM13. Those are algebraically the same shared background as UC12–UC13 after writing the quartet kernel as minus one half of the fourth Ursell function. This prior contribution is disclosed: UC12–UC13 is reconstructed here to check its new use, but it is not counted as a newly independent proof of the B11 bridge result. The genuinely new one-cycle derivative, exhaustive attached-tree use of that identity, common two-cut cover and budget combination receive the present full nonparticipant review.

The following accepted B11 inputs keep their existing proof and review status:

| Input | Frozen SHA256 | Use here |
| --- | --- | --- |
| [LF forest budget](../work/batch11-linear-forest-budget.md) | 109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3 | Nonnegative formal tree quartets and the unnormalized constant-2 source inequality |
| [VO positive optimization](../work/batch11-positive-linear-optimization.md) | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 | Positive linear/diagonal/obstacle equivalence, attainment and the general finite-ferromagnet logistic comparison |
| [FM bridge background](../work/batch11-thermal-forest-monotonicity.md) | 1801fe626ea26b9468987012e895d2ce0f296adee7321df28356be42b38b7fd0 | Provenance comparison for the exact bridge formulas, not a general cyclic monotonicity premise |

The charged six-point intake, newly reported Defect clock result and summary-only peer cactus claims are not premises of UC1–UC23. The coordinator's suggestion to change the fixed channel strength is explicitly development input in the author manuscript and does not count as an independent review.

## 2. Model, finite inverse and unchanged normalization

Deleting zero edges before counting cycles leaves a disjoint union of trees and genuinely unicyclic components, with every retained edge parameter strictly between zero and one. The finite spin law has full support. So does the overlap vector, and a nonzero linear form cannot vanish on every sign configuration. Since each overlap coordinate has mean zero, this proves the strict positive definiteness of the finite matrix c used in UC2. Empty observation sets are separately assigned value zero.

LF's normalized forest inequality multiplies by that forest's own source variance squared to give exactly UC6. This operation leaves only the unnormalized response F, fourth deficit K and probe variance V. Comparison between a cut tree and the original graph therefore does not require a comparison of their source variances. The final division is by the original graph's C squared. This is essential and is maintained throughout Sections 3–6.

All source and probe coefficients used in comparison are nonnegative. The theorem does not extend its positive optimization conclusion to signed probes. The claimed equivalence of UC3 and UC4 is precisely VO2 applied to the actual finite c and s: after division by C squared, UC4 bounds every positive linear signal squared by 32 delta times its own variance; homogeneity and VO identify the optimum with the obstacle and admissible diagonal optima.

## 3. Independent reconstruction of the cycle formulas and derivative

On a simple cycle the even high-temperature subgraphs are the empty set and the complete cycle, giving the denominator 1+P. For two positions the two arc sets have weights A and B. For four formal positions in cyclic order the two source sets have weights AC and BD. With repeated labels these expressions remain valid by symmetric-difference parity; empty arcs have weight one, and the formal positions stay in the fourth cumulant.

For completeness, using A,B,C,D in cyclic order, the numerators of the three pair products over the common denominator \((1+ABCD)^2\) expand as

\[
\begin{aligned}
N_{12,34}&=AC+A^2BD+BC^2D+AB^2CD^2,\\
N_{13,24}&=AB^2C+A^2BD+BC^2D+ACD^2,\\
N_{14,23}&=BD+ACD^2+AB^2C+A^2BC^2D.
\end{aligned}
\]

The four-spin moment numerator over that same denominator is

\[
(AC+BD)(1+ABCD)=AC+BD+A^2BC^2D+AB^2CD^2.
\]

Subtracting the three pair numerators gives minus twice
\(AC(B^2+D^2)+BD(A^2+C^2)\), proving UC9 with its sign and normalization. The checks at four identical labels, two identical pairs, three identical labels and a repeated pair with two other labels give respectively \(1\), \(G_{xy}^2\), \(G_{xy}\) and \(G_{xy}G_{xz}\) for the kernel. Thus coincidence cases are covered rather than excluded by the cycle order.

For a specified cut edge one can rotate the formal cyclic order so the edge is in a nonempty D arc. Write the numerator as

\[
N(D)=ACB^2+B(A^2+C^2)D+ACD^2,\qquad p=ABC.
\]

The derivative numerator after reducing the denominator to \((1+pD)^3\) is
\(N'(D)(1+pD)-2pN(D)\). Its constant and linear coefficients are exactly

\[
B(A^2+C^2-2A^2B^2C^2),\qquad
AC\{2-B^2(A^2+C^2)\}.
\]

Both are nonnegative on the required unit cube. Varying the chosen edge to zero varies only D, and D=0 yields the tree-path kernel \(ACB^2\). This proves UC10–UC11 for each specific cycle cut, without assuming global Ursell monotonicity.

The two-point comparison UC8 follows separately from
\[
\frac{A+B}{1+AB}-A=\frac{B(1-A^2)}{1+AB}\ge0.
\]
Attached paths multiply correlations by their fixed path products when the anchors differ. For points in the same attached tree, summing the rest of the graph leaves the one-boundary-spin factor constant by zero-field reversal, so their correlation is unchanged. Both statements apply after the specified cycle cut.

## 4. Exhaustive attached-tree reduction

For a bridge joining two free zero-field graphs, dividing its edge factor by its expectation gives precisely \(1+t\sigma_u\sigma_v\): both endpoint means are zero and the product reference law is independent. This verifies UC12 with no omitted partition factor.

For four positions on the left, all terms are left marginal terms. For three on the left and one on the right, the factor \(tG^R_{vd}\) multiplies the four-spin term and each of the three pair products. For two on each side, the four-spin term equals the within-side pair product; these cancel in the fourth Ursell function, and the two remaining products are equal. The kernel is therefore the displayed nonnegative product with \(t^2\). These derivations allow repeated positions and give UC13.

Orienting each bridge away from the cycle supplies the required exhaustive split. If an outward subtree contains four positions, the cycle never enters the quartet. If it contains three, the nonnegative fixed tree quartet is multiplied by a two-point response which increases when the cut cycle edge is restored. If it contains two, the two right-side response factors increase and the other factors stay fixed. These are direct arguments for the original quartet; they do not recursively assume a new monotonicity statement for a graph already containing the cycle.

In the remaining case, no outward edge has two formal positions beyond it. The paths from the off-cycle positions to their cycle anchors consequently share no outward edge. Removing each such path by the one-plus-three bridge identity extracts identical nonnegative factors before and after the cut. The remaining four positions lie on the cycle, possibly at repeated anchors, where UC11 already applies. Empty branches integrate out. This covers all configurations of four formal source positions, including repeated positions off the cycle.

The resulting quartet comparison can be smeared because every product of the four original weights is nonnegative. Multilinearity of the fourth cumulant gives exactly \(K_H\ge K_T\). This is UC14 for the original rank-one source; the comparison has not changed its four weights or its variance normalization.

## 5. The common two-cut cover, including highly unequal edges

The metric lengths \(-\log t_e\) are positive and have finite total L. If an edge has length at least L/2, choosing it twice makes every arc containing that edge long enough. Otherwise an interior point and its antipode can avoid the finite set of vertices, and they belong to distinct edges since neither edge can contain a half-circle.

The two gaps between these complete selected edges each have length at most L/2: each is contained in one of the two half-circles between the selected interior points. An arc containing both whole selected edges therefore has complement in one of these gaps, and itself has length at least L/2. No lower bound on any individual coupling or any upper bound on the number of cycle vertices enters this construction.

For a pair of distinct cycle vertices, if the cuts occupy different complementary arcs, the two cut-tree correlations are the two arc products and UC15 is equality. If the cuts occupy the same arc, that arc contains both whole cut edges and has length at least L/2. Its product is at most the other arc product. Both cut trees retain the larger product, proving UC15. The double choice of a single long edge falls exactly in this second case. For coincident vertices the claimed inequality reduces to \(1\le2/(1+P)\).

The argument uses a single pair of cuts determined only by the edge parameters, valid for every vertex pair simultaneously. Extending to the attached trees uses fixed path factors for distinct anchors and the unchanged correlation for the same anchor. Thus source summation genuinely gives UC16 with one common pair of comparison models, rather than choosing trees depending on a source summand.

## 6. Constants, disconnected components and strict deficit

Squaring UC16 and summing against the nonnegative probe coefficients gives
\[
L_H\le\frac{2}{(1+P)^2}(L_1+L_2).
\]
The entrywise inequality \(G^{Tj}\le G^H\) gives \(V_j\le V_H\), because every coefficient \(a_i a_j\) is nonnegative. No Loewner ordering is used. UC6 and UC14 then give \(L_j\le\sqrt{2K_HV_H}\), so
\[
L_H^2\le\frac{32}{(1+P)^4}K_HV_H.
\]
This verifies the precise sharper constant as well as the universal constant 32. Every quantity at this stage is unnormalized and refers to the same source weights.

For disconnected components, zero field and component independence imply \(F_i\) contains only its own component source and cross-component correlations vanish. Hence \(L=\sum_bL_b\) and \(V=\sum_bV_b\). Fourth cumulants add, so \(K=\sum_bK_b\). The Cauchy–Schwarz step in UC19 is exactly
\(\sum_b\sqrt{K_bV_b}\le\sqrt{(\sum_bK_b)(\sum_bV_b)}\).
There is no component-count factor. A source-free component can have positive probe variance, but has \(F_b=K_b=L_b=0\); this causes no undefined component source normalization.

A nonzero nonnegative source remains nonzero on every cut comparison tree: at a vertex of positive weight, its response is at least that weight. Finite positive definiteness makes its precision energy strictly positive. LF then gives \(K_T>0\), and UC14 transfers this to its unicyclic component. The tree case is LF itself. Thus the manuscript's strict \(\delta>0\) claim for a nonzero source is justified.

## 7. Actual logistic observation and its constants

VO11 supplies the two source-tail inequalities for any finite zero-field ferromagnet and nonnegative linear coefficients with variance at most one. It has no forest restriction. The replica identity \(E(dT)=L_H/C\) and UC4 give \(E(dT)^2\le32\delta\).

For the normalized odd bit, global overlap reversal makes the two outputs equiprobable, leaves the even source mean equal to one, and gives odd source means \(yb_\theta\). The even product \(fg\) has the same conditional expectation as its unconditional expectation. Therefore the output-wise covariance is exactly \(b_\theta^2-\delta\), as in UC21; the computation preserves the original complete-allocation f and g.

At \(\theta=1/6\), the upper constant is \(32/36=8/9\), proving the strictly negative upper bound \(-\delta/9\). For the positive optimizer supplied by VO, its signal is \(\sqrt{\mathcal O_I}\), and the lower source-tail coefficient is
\[
\frac16\left(1-\frac3{36}\right)=\frac{11}{72}.
\]
Its square is \(121/5184\), which verifies both ends of UC23. If the optimum is zero, the zero statistic is legitimate and all signal bounds read zero. The proof does not assert that one third remains a valid strength throughout the cyclic class, or that \(\mathcal O_I\) has a general positive lower bound in terms of \(\delta\).

## 8. Review conclusion and limits

Accepted: the original nonnegative source budget is at most 32 times the fourth deficit for every finite graph whose positive-edge components are trees or unicyclic, uniformly in heterogeneous finite couplings, cycle length, source positions, observer positions, attached trees and number of components. A fixed normalized logistic observation at strength one sixth then has strictly negative original source covariance for every nonzero source.

The proof gives a controlled cyclic class, not a result on a connected graph with two or more cycles. It does not handle signed sources or probes, infinite couplings, a critical infinite-volume passage, the general Gaussian positive-time source-Hessian budget, or the conformal scaling limit. Its new cut comparison does not rely on the separately reported general fourth-clock theorem.

No numerical scan, mathematical checker or old failure replay was used for this review. Verification consists of the explicit cycle expansion and derivative, complete branch-case analysis, common-cut geometry, original-source normalization and channel calculations above. The reviewed manuscript and all earlier mathematical files remain unchanged.
