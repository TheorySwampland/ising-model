# Complete independent review of the source-flow small-core theorem

2026-10-08 UTC, batch 17. Reviewer: root. Author: flow17. **PASS for LK1--LK18 in their stated scopes and for the three frozen objects below.** No mathematical change to the author manuscript or final checker is required.

I assigned the independent even-channel continuation and asked for the bridge sign, all marked coincidences, corner-rank comparison and finite certificate to be checked. I did not derive the author's parallel-bundle formula, terminal-size bound or cactus product before the freeze, and did not contribute code. I am the prior FC reviewer; rereading that earlier review is source checking, not another independent vote for either FC or LK. My simultaneous CGF authorship concerns different mathematical objects.

The result is a proved finite-graph reduction plus a complete finite integer certificate. It gives source Harnack at arbitrary finite ferromagnetic couplings on every graph of cycle rank at most three, with no vertex-count bound. It also proves the stronger connected-coset sign on every actual weak cactus. It does not prove general source Harnack, a transport without the squared-correlation loss, or the original non-Gaussian conformal limit.

## 1. Exact objects and actual scope of this review

All paths in the table are relative to this unit. Before executing the checker I independently computed and matched every identity to the author freeze.

| Frozen object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [Author main](even-source-low-rank-reduction-batch17.md) | 28,262 / 292 | 62d40b67902b0994e5103c37d040ede7374c005387f6228cecb3eb2fef2438d9 | bceee19c04ec80931be3ba27ba1e095cf7cb46d1 |
| [Exact program](../check/even_source_low_rank_batch17.py) | 10,501 / 264 | 7bb01f97e412c489d2756db3d0d24a3ec5076bb2afcc3d691b51385d72c5c2d0 | d9dc644de1efe4951d80476dd87fcd90cb94242e |
| [Complete certificate](../check/even_source_low_rank_batch17_result.json) | 47,797 / 1 | bc2997beae130aaf1a6c3f49d8e3200f8f268f3433b1032616d9caac7c38260c | bfdf220fe2b506bd368025a326adf32d0ec80dd0 |

The full 292-LF main and full 264-LF Python program were actually read. I parsed and programmatically validated the entire result, including all 3,328 case rows, and read every reduction calibration and the entire histogram in the returned output. This is not a claim that every scalar of every row was manually inspected. The completeness and correctness of the certificate are supported by the inspected exhaustive algorithms and their single independently reproduced execution.

The [FC main](even-source-flow-corners-batch16.md), 247 LF, its [complete review](review-even-source-flow-corners-batch16.md), 96 LF, the [HC main](even-source-harnack-blocks-batch15.md), 224 LF, and its [complete review](review-even-source-harnack-blocks-batch15.md), 154 LF, were freshly read in full. A combined FC output was truncated in its source-history section; a separate 215--247 LF read completed that range. The HC reads were untruncated. Their exact retained baseline identities are included in the batch source index. I did not rerun either older large screen or the old block certificates.

The author's full HCT and PCN peer reads were read as source-scope statements in LK Section 9. I did not newly read those complete peer bodies or every ancestor for this review. They are not premises of the self-contained finite reduction, and this review does not independently certify their full theorems.

## 2. The connected-coset object has the right boundary

For each of the eight source triples, the XOR of the three binary color boundaries is the physical occurrence list \(y,b,c,d\) reduced modulo two. Thus the compatible weak graph has exactly
\(\partial E=y\triangle b\triangle c\triangle d\).
The five labels remain physical occurrences for connection tests, even when their XOR sources cancel.

I reconstructed the FC interface used by LK. On an edge of prescribed total occupation parity, summing its three color vectors in \(\mathbb F_2^2\) is a bijection: the only nonzero kernel element is 111, which changes parity. A strong corner edge therefore carries any group value; a weak edge carries any nonzero value. For each consistent strong component the two independent incidence equations have \(4^{r(A)}\) completions. The original-vertex parity constraint recovers all three replica boundaries. This gives the exact strong-contraction multiplier in LK15.

For the weak graph, fixing the first-color subset \(F\) leaves a binary color-2 coset on \(E\setminus F\), with multiplicity \(2^{r(E\setminus F)}\) when its component parity constraints hold. The relevant complement contains an even number of four physical occurrences in each component. The component of the distinguished occurrence has either one or three of its partners; three pair terms minus the empty-source term therefore leave either zero or two. This proves \(2(A-C)\), with the opposite sign for the moved-source coset. Repeated marks satisfy this argument exactly. In particular \(x=y\) gives \(A=C\), not a spurious positive special case.

This identity is a count, not an association inequality for a current or four-state spin law. Its boundary condition cannot be dropped. The negative preflight deliberately lies outside that condition and is used only to verify signed arithmetic.

## 3. Disconnected components, loops and series reduction

If \(y,b,c,d\) are not in one original component, \(A=0\). Any admissible \(x\triangle y\) subset would place \(x,y\) in one original component; a nonzero \(C\) term would also place \(x,b,c,d\) there. These facts would put all four positive occurrences in one original component, a contradiction. Hence \(C=0\). If only \(x\) is outside their component, the odd coset is empty and the sign is immediate.

When all five labels lie in one component, the even first-color subsets on every other component are free of marked connection conditions. Their positive factors \(\sum_F2^{r(E\setminus F)}\) multiply both \(A\) and \(C\). All isolated vertices are retained in the cycle-rank formula, so inserting an isolated unmarked vertex multiplies by one. Reducing to the relevant connected component is therefore valid.

A loop has three independent nonzero group values and no charge. In the coset expression it contributes two when kept in the complement and one when deleted, giving the same factor three. Removing it preserves the sign even at a marked vertex.

At an unmarked vertex of degree two, the vector charge is zero in every signed term. Its two incident nonzero values must be equal, which is precisely the group value on the replacement edge. This is a bijection for each full charge, not merely an inequality for the signed sum. The replacement may be a loop; the preceding rule then applies. A degree-two vertex carrying physical marks is correctly retained even if its total four-mark parity is even: individual table charges can still be nonzero.

## 4. The bridge inequality has the useful direction

For a bridge with two sides \(U,V\), any prescribed first-color boundary forces its membership by the parity of that boundary on \(U\). This recovers the endpoint boundary constraint that appears to be lost when the two bridge endpoints are identified.

For an even \(F\), the bridge is absent from \(F\) and present in the complement. Contracting an actual complement edge preserves both its cycle rank and its connection equivalence relation on the physical marks. The lift from the contracted even coset is unique. Thus \(A_W=A_{W/e}\).

In the \(x\triangle y\) coset, the bridge is included exactly if it separates \(x,y\). The same lift is a bijection with the transported coset. When the bridge is in the complement, the argument above applies. When it has been deleted, its endpoints lie in different complement components because it was a bridge in the entire graph. Identification decreases both the complement's vertex count and its component count by one and therefore preserves \(r\). The original connection event implies the contracted connection event; the reverse implication can fail. Every weight is unchanged and a connection can only be added. Thus
\[
 C_W\le C_{W/e},\qquad \Delta_W\ge\Delta_{W/e}.
\]
This is the direction needed to prove positivity from a contracted graph. It is not an equality or a claim of monotonicity under arbitrary contraction.

The exact tree calibration has \(A=1,C=0,\Delta=2\) before contraction and \(A=C=1,\Delta=0\) after it. Attaching the independent cycle at the center multiplies the positive count by three and gives \(C:0\to3\). These two tests reconstruct the strictness at ranks zero and one. The analytic proof, rather than either test, handles arbitrary bridge sides and all repeated physical labels.

## 5. Positive parallel-bundle expansion

For a bundle of \(m\) non-loop parallel edges, group symmetry makes its total-value count equal to \(a_m\) at zero and \(b_m\) at each nonzero element. Appending one edge gives
\(a_{m+1}=3b_m\), \(b_{m+1}=a_m+2b_m\), with \(a_0=1,b_0=0\). Solving gives exactly
\[
 a_m=(3^m+3(-1)^m)/4,\qquad b_m=(3^m-(-1)^m)/4.
\]
For even \(m\), the total-value function is \(\mathbf1_{\{0\}}+b_m\mathbf1_K\); for odd \(m\), it is \(\mathbf1_{K\setminus\{0\}}+(b_m-1)\mathbf1_K\). This is a pointwise positive decomposition of counts on the four-element group.

The zero-value constraint deletes the bundle, the nonzero constraint retains one ordinary weak edge, and the unrestricted group value merges the two endpoint charge equations. For each outside assignment with the merged constraint, the intervening unrestricted value is uniquely determined. Consequently the coefficient of the contracted term is \((3^m-1)/4\) in the even case and \((3^m-3)/4\) in the odd case. There is no extra group-size factor.

Deleting an even bundle, or replacing an odd bundle by a single edge, preserves the degree boundary. In the contracted term, both the graph boundary and the four physical occurrences are pushed through the same identification. New loops are retained with their factor three. The expansion is therefore inside the compatible class at every term.

Each nontrivial step reduces the number of edges or the number of vertices; the case \(m=1\) has zero contraction coefficient and is not an infinite recursive operation. Iteration yields a nonnegative combination of compatible simple graphs without increasing the vertex count. This is a reduction for all weak multigraphs, not a sign theorem for an unbounded final simple graph.

The full execution checks even multiplicities 2, 4, 6 with coefficients 2, 20, 182 and odd multiplicities 1, 3, 5 with coefficients 0, 6, 60. The contraction term is nonzero in the stated fixtures. Those are useful calibrations, while the group-count argument is the proof.

## 6. The physical-mark count proves a finite core

After all bridges are contracted, loop deletion and unmarked series suppression preserve bridgelessness. Every remaining edge still lies on a cycle; a resulting length-two cycle or loop is handled explicitly. A nontrivial connected reduced graph has minimum degree two. Its unmarked vertices have even degree by compatibility and, after suppression, degree at least four.

Let \(o\) be the number of odd vertices, \(b_*\) the number of vertices of degree at least three, and \(d_2\) the number of degree-two vertices. The four occurrences \(y,b,c,d\) imply \(o\le4\). The Euler excess satisfies
\[
 2r-2=\sum_v(\deg v-2)\ge o+2(b_*-o)=2b_*-o.
\]
Thus \(b_*\le r-1+o/2\). Each remaining degree-two vertex is marked. At most one can be supplied solely by \(x\); every other even-degree marked vertex uses at least two of the four other occurrences. The \(o\) odd vertices have already used at least \(o\) such occurrences, so \(d_2\le1+(4-o)/2\). This remains an upper bound if \(x\) coincides with another mark. Addition yields
\[
 |V_{\rm reduced}|\le r+2.
\]
Erasing repeated occurrences and counting only their XOR support would not justify this estimate. The proof correctly retains the full list. A single isolated vertex after the connected reductions has every physical occurrence at the same point and gives \(\Delta=0\).

The cycle rank cannot increase in these preliminary operations. Therefore every connected nontrivial case with \(r\le3\) reaches at most five vertices. The parallel-bundle step then retains that vertex bound, even if one did not track the ranks of its individual terms. This last observation is enough for the theorem and prevents an unnecessary rank assumption on the final five-vertex graphs.

## 7. Complete finite coverage and independent replay

On at most five vertices, relabel the distinct physical marked positions in order of first appearance in \((x,y,b,c,d)\). They form one of the 52 restricted-growth strings of length five. All other vertices are unmarked and may be put in the remaining positions; adding isolated unmarked vertices reaches exactly five vertices without changing either coset count. Enumerating every simple graph on the five positions therefore covers every reduced graph, not only configurations with five distinct marks.

The ten edges of \(K_5\) have an incidence map of rank four over \(\mathbb F_2\). Every even prescribed degree boundary has exactly \(2^{10-4}=64\) preimages. Each of the 52 physical patterns has such a boundary. Hence precisely \(52\cdot64=3328\) cases suffice. No connectedness filter removes any case.

The first inspected algorithm convolves a dictionary of complete two-bit vertex charges edge by edge. Each edge has its three nonzero choices. XOR handles both endpoint incidence and repeated physical source occurrences; a loop has zero shift but three multiplicities. The eight signed source charges agree with the manuscript's table. The invariant that the sum of multiplicities is \(3^{|E|}\) is checked.

The second algorithm enumerates every binary first-color subset, computes its scalar boundary, and uses an independent disjoint-set construction on its complement. Its rank is \(|E\setminus F|-n+k\), retaining isolated vertices and loops. It adds the weight separately to the even and moved cosets when the corresponding four marks lie in one component. When \(x=y\), the two boundary conditions coincide, but two separate conditional additions correctly evaluate both \(A\) and \(C\).

For each case the two algorithms must agree on \(\Delta=2(A-C)\), and the signed value must be nonnegative. Ordinary unbounded Python integers are used throughout; the Counter is only an unsigned-frequency histogram keyed by already computed signed integers. No Counter subtraction discards negative mathematical coefficients. The deliberately incompatible three-edge fixture produces the exact signed summands \((0,0,0,0,-1,-1,0,0)\) and \(-2\), before the finite base.

I executed the frozen final checker once, under uv, at 2026-10-08 14:53:40 UTC, saving its stdout separately as root17-lk-independent-replay.json. It exited zero with no stderr; the reported execution interval was about 0.283 seconds. Its 47,797 bytes are exactly the author's saved certificate bytes. This was a replay of the two inspected implementations, not a third independently written enumeration.

I additionally parsed every row of that output and checked integer types, graph-mask distinctness and range, physical-pattern distinctness, restricted-growth constraints, degree compatibility, \(\Delta=2(A-C)\), \(A\ge C\ge0\), the 64 masks per pattern and the full histogram. These semantic checks do not rerun the graph-flow algorithms. They confirm that the serialized complete certificate is the one the proof requires.

The complete histogram agrees with the manuscript: 1,774 zero values and 1,554 positive values, no negatives, maximum 54. All loop, series, bridge and parallel calibrations agree. Exact identities, timings, full-result scope and the one-execution count are recorded in root17-lk-review-checks.json. No optional larger-rank screen or older checker was run.

## 8. All-coupling implication, joins and minimal counterexample

The numerator \(Z_\varnothing^3[Q(y,b,c,d)-G_{xy}Q(x,b,c,d)]\) has exactly the eight terms in LK13. Each edge exponent is 0 through 3 and splits uniquely as \(p_e+2q_e\). Multi-affine interpolation in \(t_e^2\) gives the nonnegative physical basis weights of LK14. All incompatible parity groups are identically zero.

For a compatible corner, the actual weak quotient retains every \(p\setminus A\) edge. Its vertices are the \(k(A)\) strong components and its component count is \(k(p\cup A)\). Therefore
\[
 r(W)=|p\setminus A|-k(A)+k(p\cup A)
     =r(p\cup A)-r(A)\le r(H).
\]
The last inequality uses monotonicity of cycle-space dimension under adding edges to the same vertex set. It covers strong cycles, weak loops, disconnected corners and merged labels. Thus for \(r(H)\le3\), every corner is nonnegative by the proved weak-graph reduction and finite base. Since \(Z_\varnothing>0\), source Harnack follows at every \(0\le t_e<1\). There is no bound on the number of original vertices, no assumption of uniform couplings and no need for five distinct physical labels.

The componentwise extension is valid: if the four-spin cumulant splits across independent connected components it is zero; if the moved source lies outside the old connected component, the two-point multiplier vanishes. Otherwise all relevant nonzero terms lie in the same component. The earlier HC one-vertex joining theorem was fully reread and applies to the new admissible pieces. Its proof conditions on the actual articulation spin, retains both standalone zero-field marginals and never divides by a possibly zero correlation. Hence any finite articulation tree of Harnack-valid rank-three pieces is covered. This is a physical Harnack corollary; it is not a separate proof that every global corner of every such join is nonnegative.

For the possible-counterexample claim, a negative value remains negative after selecting its relevant component, after the bridge contraction inequality, and after removing positive loop factors or suppressing series vertices. In a positive parallel expansion at least one term must be negative. Repeat the reductions whenever new small-degree vertices or bridges appear. Their decreasing size measures force termination at a connected bridgeless loopless simple negative core with no unmarked degree-two vertex. The finite base forces at least six vertices; the size inequality then forces cycle rank at least four. This is a necessary location for a counterexample to the corner sign, not its existence and not a counterexample to physical Harnack.

## 9. The cactus formula is analytic and global

In a connected cactus, the binary cycle space consists precisely of independent choices of full cycle blocks; bridges cannot appear in an even subset. If a chosen cycle is removed from the complement, the four positive marks remain connected through that block exactly when their block-tree projections coincide. Keeping it contributes rank factor two, deleting it contributes one when allowed. The independent block choices give \(A=\prod_B(2+a_B)\).

For the moved coset, choose one simple \(x\)-to-\(y\) path. Its bridge edges are forced. If any such deletion separates \(x,b,c,d\), the entire negative count is zero, which is precisely the factor \(\varepsilon\). On a cycle on the block-tree route between \(x\) and \(y\), the two coset choices are its two endpoint arcs. The complementary retained arc has cycle rank zero; it is admissible exactly when it contains all four projected negative marks. The number of such arcs is \(n_B\in\{0,1,2\}\).

On a cycle off that route, the projections of \(x\) and \(y\) coincide. Its negative factor is therefore exactly the positive factor \(2+a_B\). Connectivity of the four marks in a cactus is equivalent to these local block conditions and the bridge conditions: the block tree has no second route that could repair a separated pair. Multiplying the local counts proves the exact formula in LK17. Since \(n_B\le2\le2+a_B\), it proves \(C\le A\) without a cycle-rank bound.

This proof includes a length-two parallel cycle, loops off the route, an empty route when \(x=y\), repeated marks and terminal attachment vertices. The disconnected reduction completes it. It does not use the failed theta path-removal injection. On the theta example the three path inputs of total weight six still cannot inject into the single empty output of weight four; the present proof leaves that failure intact and proves the low-rank sign by a different global method.

## 10. Critical-lattice scope and final adoption

The normalization of the actual pair-pair current connection is \(p_{ab\mid cd}=Q(a,b,c,d)/(2G_{ab}G_{cd})\). Source Harnack followed by ordinary two-point GKS gives the factor \(G_{xy}^2\), exactly as in HC16. I reread and reconstructed the old square-necklace example: opposite corners have correlation \(g=2t^2/(1+t^4)\), and moving the indicated mark multiplies the normalized connection probability by \(g^2\). Thus the new theorem does not improve that sharp loss. This older example is not counted as a new batch-17 result.

A finite low-rank graph embedded in \(\mathbb Z^3\) omits its actual critical exterior. Integrating that exterior need not produce only the pair couplings allowed by LK16. The new theorem cannot be applied to an ambient critical cube by choosing its internal couplings to equal \(\beta_c\). No continuum two-dimensional topology, OPE coefficient, original-current mean or positive limiting Binder defect is supplied.

**The three original frozen objects pass at the analytic and complete-finite-certificate scopes above.** No source, checker, result, old proof or other unit was modified. The historical author pending-review banner may remain frozen; adoption is this review and the batch integration. Publication and any Forum event require separate factual receipts and are not pre-certified here.
