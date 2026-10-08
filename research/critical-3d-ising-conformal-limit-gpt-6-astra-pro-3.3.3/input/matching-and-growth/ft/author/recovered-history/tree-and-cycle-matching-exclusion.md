# Six-label matching exclusion: a complete forest subcase and a targeted cycle calculation

Author-side exploration by `new_unit_intake`, initiated by the coordinating root's fixed-matching question. This is not an independent review. The general finite-graph conjecture remains unproved here. No claim is made for a scale-uniform original 3D source-tensor bound.

Let `G_ij=E sigma_{x_i} sigma_{x_j}` in a finite free zero-field ferromagnetic Ising graph. There are six **formal positions**, even when physical marks repeat. Let `M_6` be their fifteen perfect matchings and `w_M=product_{ij in M} G_ij`. For a fixed matching `M_0`, put

`D(M_0)=sum_{M: M intersect M_0 is empty} w_M`.                                      (FE1)

There are eight summands. The proposed general statement is `|U_6|<=C D(M_0)` with a universal constant. This note proves `C=2` on every finite forest, including repetitions, and gives an exact verification on one genuine cyclic model that distinguishes failure of the old majorant from failure of the proposed bound. Neither result settles the general graph statement.

## 1. The proven forest statement is slightly stronger

For any finite free zero-field ferromagnetic forest, any six formal labels and **any collection A of eight distinct formal perfect matchings**,

`0 <= U_6 <= 2 sum_{M in A} w_M`.                                                   (FE2)

Thus FE1 satisfies the desired bound. The coefficient 2 is optimal when repeated labels are allowed. If all labels denote one spin, `U_6=16` and each of the eight products is 1.

The proof does not use a sign theorem for general-graph sixth cumulants, nor fourth-Ursell thermal monotonicity. It uses the exact free-tree spin law and finite combinatorics.

## 2. Reduction to a six-leaf binary tree

On a finite free zero-field tree, choose a root. Its spin is uniform, and the bond signs `eta_e=sigma_u sigma_v` are mutually independent with means `t_e=tanh J_e in [0,1)`. Therefore every even labelled moment equals the product of `t_e` over edges whose one-side cut contains an odd number of its formal positions. This formula remains continuous at `t_e=1` and at zero coupling.

If the six marks are spread over independent connected components, their joint cumulant vanishes. Otherwise discard components and branches containing no mark. Introduce one separate formal leaf for each occurrence of a mark, attached to its physical vertex by a bond of reliability 1. These six leaves carry six distinct positions and are exactly equal to their original physical spins. This deterministic identification can equivalently be obtained by taking the attached finite couplings to infinity after writing finite moment identities. The original spin marginal is unchanged by adding free dangling leaves at every finite coupling.

After removing unmarked branches, suppress every unmarked degree-two vertex. The resulting bond reliability is the product of the two old reliabilities, by independent bond signs. Resolve an unmarked vertex of degree greater than three into a binary tree of deterministic reliability-1 bonds; this only duplicates that vertex's spin. These operations preserve every moment of the six formal leaves. They include coincident original positions and marked vertices lying internally on the original tree.

The resulting unrooted full binary tree has six leaves, four degree-three internal vertices, and three internal edges. Its internal-vertex tree has either the shape of a three-edge star or a three-edge path: these are the only trees on four vertices of maximum degree three. Let the six leaf-edge reliabilities be `ell_1,...,ell_6` and `P=product_i ell_i`. Every term of the sixth cumulant and every perfect-matching weight contains each leaf reliability exactly once. It suffices to prove FE2 after removing the common nonnegative factor P. If P=0 both sides of FE2 vanish, without division.

Consequently only the balanced three-cherry skeleton and the caterpillar skeleton remain. Internal reliabilities may lie in the closed interval `[0,1]`; formulas below are polynomials and contain no division by them.

## 3. Balanced three-cherry skeleton

The three pairs of leaves meet parent spins A, B and C. Their three internal edges to the central vertex have reliabilities a, b and c. After suppressing the leaf factors, the formal list is `A,A,B,B,C,C`.

For any three centered zero-field Ising spins, independently of their graph,

`U_6(A,A,B,B,C,C)=16 G_AB G_AC G_BC`.                                               (FE3)

This follows directly from the sixth cumulant formula. The six-spin moment is 1. The sum of the fifteen pair-times-four-spin terms is `3+4(G_AB^2+G_AC^2+G_BC^2)`. The sum of the fifteen perfect-matching products is `1+2(G_AB^2+G_AC^2+G_BC^2)+8G_AB G_AC G_BC`. In `U_6=S_6-sum G S_4+2 sum w_M`, the constant and square terms cancel.

In the balanced skeleton, `G_AB=ab`, `G_AC=ac` and `G_BC=bc`, so

`U_6/P=16 a^2 b^2 c^2`.                                                          (FE4)

Each internal edge cuts off exactly two formal leaves. A perfect matching crosses that cut either zero or twice. Its internal factor is therefore `a^r b^s c^t` with `r,s,t in {0,2}`. Since a,b,c lie in `[0,1]`, each such weight is at least `a^2 b^2 c^2`. Any eight distinct matchings have sum at least `8a^2 b^2 c^2`, proving FE2 in this shape. The argument also works if an internal reliability is zero.

## 4. Caterpillar skeleton

Label the leaves so that the two end cherries are `{0,1}` and `{4,5}`, and the two middle vertices carry leaves 2 and 3. Internal edge reliabilities in order are a,b,c. Their one-side cuts contain 2,3,2 formal leaves, respectively. After suppressing leaf factors, the formal spins can be written `A,A,B,C,D,D` on the chain `A--B--C--D` with correlations a,b,c across successive bonds.

The six-spin moment is b. Directly summing all fifteen pair-times-four-spin terms gives

`sum G S_4 = 3b+4a^2 b+4b c^2+4a^2 b c^2`.                                      (FE5)

The fifteen matching products give

`sum w_M = b+2a^2 b+2b c^2+4a^2 b c^2+6a^2 b^3 c^2`.                             (FE6)

For example, in FE5 the formal pairs AA, DD and BC each contribute b; AB and AC together contribute `4a^2 b`; BD and CD together contribute `4b c^2`; the four AD pairs contribute `4a^2 b c^2`. Thus the repetitions are not removed from the cumulant formula. Substituting FE5–6 gives

`U_6/P=4a^2 b c^2(1+3b^2)`.                                                       (FE7)

The middle edge separates three leaves from three. Every perfect matching crosses this cut once or three times. Exactly `3!=6` matchings have three crossings; the other nine have one. For any selection of eight distinct matchings, let n1 and n3 be these crossing counts. Then `n1+n3=8`, `n3<=6`, and `n1>=2`.

The two even cuts have at most two crossings each. Hence a one-crossing middle matching has weight at least `P a^2 b c^2`; a three-crossing middle matching has weight at least `P a^2 b^3 c^2`. It follows that

`sum_{M in A} w_M >= P a^2 b c^2 (n1+n3 b^2)`

`                   >= P a^2 b c^2 (2+6b^2)=U_6/2`.                               (FE8)

The second inequality is `(n1-2)(1-b^2)>=0`. Equations FE7–8 prove FE2, including a,b,c equal to zero or one. Together with the reduction this proves the full finite-forest subcase. It is not merely a check of a few numerical tree parameters.

For the particular eight-element complement of a reference matching, stronger crossing counts are available: the number of three-crossing middle matchings is four if `M_0` has one middle crossing and two if it has three. They are not needed for FE8.

## 5. A targeted genuine cycle, and what it does not refute

Take the homogeneous six-cycle on physical vertices 0,...,5, with `t=tanh J in [0,1)` and all six labels distinct. Use

`M_0={01,25,34}`.                                                                 (FE9)

The reduced high-temperature partition polynomial is `Z_0=1+t^6`. For a boundary set B, its moment numerator is the sum of `t^{|E'|}` over the edge subsets with boundary B; there are exactly 64 edge subsets to consider. This yields the exact polynomial identities

`Z_0^3 U_6 = 24t^7+80t^9+24t^11`,

`Z_0^3 D(M_0) = 8t^5+12t^7+24t^9+12t^11+8t^13`,

`Z_0^3 (2D(M_0)-U_6) =16t^5(1-t^4)^2 >=0`.                                    (FE10)

Thus this actual cyclic Ising family also satisfies the proposed `C=2` bound, uniformly in t. As t tends to zero, `U_6/D` is asymptotic to `3t^2`, not divergent. FE10 is a proof for this named one-parameter family because the polynomial identities are exact and the remaining factor has an explicit sign. It is not a general cyclic-graph theorem.

The cycle was proposed by transport_review to isolate a different obstruction. With `g_d=(t^d+t^{6-d})/(1+t^6)`, its eight-term sum is `D=4g_1g_2^2+2g_1^2g_3+2g_2^2g_3`, of order `8t^5`. For every single edge e of the complete six-label matching graph, at least one of the two disjoint nearest-neighbor cycle matchings avoids e. Thus the old twelve-term majorant satisfies `min_e W^{not e}>=g_1^3`, of order `t^3`. Its ratio to D diverges. This is a genuine obstruction to inferring FE1 by a uniform comparison of the old NK5 majorant with D, not a counterexample to FE1 itself.

Credit: the cycle choice and old-majorant obstruction are transport_review's author-side contribution; the exact U6/D polynomial calculation FE10 is by new_unit_intake. The forest reduction and FE2–8 were developed by new_unit_intake. Both investigators independently found FE3 before exchanging it; that overlap is author-side agreement and supplies no independent review vote.

## 6. The remaining general-graph issue

Write the reference pairs as A,B,C, and let `Y_A` be the product of the two spins in pair A, similarly for B,C. For a cross-edge e meeting two reference pairs, let f_e join the two unused positions of those pairs, and let T_e be the untouched third reference pair. Exact cumulant algebra gives

`2D(M_0)-U_6 = -cum(Y_A,Y_B,Y_C)`

`                 + sum_{12 cross-edges e} G_e [S_{complement(e)}-G_{f_e}G_{T_e}]`. (FE11)

Indeed the matchings containing a reference edge are the reference matching itself plus six matchings sharing exactly one reference edge. Every one-edge-sharing matching occurs twice among the twelve cross-edge products. Expanding the three-variable cumulant cancels precisely the remaining reference-matching product. This calculation retains formal positions and therefore permits repetitions.

Every bracket in FE11 is nonnegative by GKS. The three-variable cumulant of the bond products need not be nonpositive, so this does not prove the desired sign of the entire right side. Controlling that cumulant by the twelve explicit covariance terms would prove the sharp upper bound; such control is not proved here. The same FE11 algebra was reached separately by this author and transport_review and then exchanged; it is now a shared author-side exploratory identity, not an independent validation or an adopted general theorem.

The finite forest proof uses the conditional independence of bond signs. Cycles destroy that factorization, and replacing the graph by a spanning tree changes both the original law and the correlations in the proposed right side. GKS monotonicity for pair correlations alone does not compare the normalized sixth cumulant appropriately. Consequently FE2 cannot be transferred to actual 3D critical Ising by such a replacement.

The original proposed application contracts two source legs and multiplies by an observation-pair matching, with the aim of producing only source-ended Hamiltonian chains and bounding peer336 TD20's positive thermal part. FE2 proves neither that general-graph bound nor that contraction estimate for the original cubic lattice. The retained original Gaussian source, normalization and observation operator may not be changed to the forest subcase. Even a completed finite general-graph initial-tensor bound would not alone bound a positive-time filtering remainder or supply a non-Gaussian scaling amplitude.

## 7. Exact computation, sources and current status

`exact-fixtures.py` uses only Python integer arithmetic and Counter polynomials. Its saved report includes two six-leaf skeletons, all 15 reference matchings for each skeleton, the named homogeneous cycle with all 64 edge subsets, and the repeated-label identity FE3. It uses zero numerical parameter samples. The theorem FE2 is justified by the explicit analytic reduction and crossing argument above; finite checking is supporting evidence, not a substitute for the reduction. The saved script is author-side code, not independently reviewed code.

The earlier exploratory execution history, including two failed optional SymPy imports before any computation and the two successful standard-library calculations, is recorded separately. Those executions are distinct from the frozen SP manuscripts, whose historical zero-program status is unaffected. No existing proof, review, source archive, unit file or remote ref is modified.

The mathematical source reads used here are own NK1–NK12, including its explicitly one-edge-avoiding twelve-term bound and subsequent squared cycle lemma, and the complete peer336 `source-cumulant-thermal-decomposition.md`, including TD20 and its exact missing positive-part input. Their byte identities and actual line scopes are in the source ledger. An accidentally retrieved unrelated odd-derivative matching manuscript is not a premise. A bounded primary literature search located Sylvester's 1975 paper but the official Project Euclid body was blocked by a security page; its abstract/search snippets are not used as proof. No new claim about general-graph Ursell signs or thermal monotonicity is adopted from that inaccessible body.

Status: FE2 is a complete author-frozen forest result, and FE10 is an exact author-frozen cycle calculation, both awaiting review by a person who did not participate in this derivation. FE1 for arbitrary finite ferromagnetic graphs remains an open candidate in this exploration. No model-wide failure or success is inferred from the absence of a counterexample in these named structures.
