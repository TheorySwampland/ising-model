# Complete non-author review of the corner-flow and connected-coset reduction

2026-10-08 UTC, batch 16. Reviewer: root; author: fusion16. I assigned an independent continuation of the earlier unreviewed flow proposal and requested precise source scopes. I did not derive FC8, FC11, FC14 or the three failed shortcuts before the author freeze. This is the complete non-author review of the frozen mathematical manuscript and its final exact programs. The earlier HC and EH inputs retain their prior author/reviewer histories; they do not supply another independent review of FC.

**PASS for FC1--FC19 in their stated scopes.** FC8 and FC11 are exact finite identities, including strong contraction, weak loops and marked coincidences. FC14 is an analytic forest-corner theorem. The three failure examples are correct and do not refute physical source Harnack. The final corrected driver and both complete square-free screens independently replayed with output byte-identical to the frozen result. The general sign A_W>=C_W and the original critical problem remain open.

## 1. Actual complete objects reviewed

All paths below are relative to this unit. I read the complete 247-LF author manuscript, complete 242-LF Python source, complete 97-LF C++ source and complete 381-LF result. Identities were independently computed from the actual bytes.

| Object | UTF-8 bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| work/even-source-flow-corners-batch16.md | 21333 /247 | 298a56e79d8e9ac8626008308cffbadb7348750eb4314253914bd5baf588b56c | 1568d70553e045b15f1fdcd54c519542d0d99d2d |
| check/even_source_flow_corners_batch16.py | 10270 /242 | 0eaa3a06286d370c3dc7de4d960a77f17b477608912146e87556911af89a1e67 | 26f22c118b9e5d3fd7fcf62dbf5b6414995cc97a |
| check/even_source_flow_corners_batch16.cpp | 4387 /97 | ccd2257a742a55040475b3784651a08dee93976b4fb72da906974774f376c1cd | 4de862b929bc1650c0cfd87b7c7a87788d4e7ed1 |
| check/even_source_flow_corners_batch16_result.json | 5969 /381 | 3b17e2b526001e33b1c79ec6659f103fcb061f75da386c501d0a86fa7e31ead4 | 838e48a5e9c79857f07b5e5e697b1ba5bb8ee55c |

The replay command was `uv run python ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/even_source_flow_corners_batch16.py`, from the scratch root. Its stdout was saved separately as root16-fc-independent-replay.json; the process exited zero and its complete bytes equal the last row. I did not overwrite the author's result. The proof and replay checks are separately recorded in root16-fc-review-checks.json for incorporation in the batch source index.

The upstream peer PG/OI and the primary-paper reading claims in the author's Section 7 were read as part of the manuscript. I have not freshly read every embedded peer body, the Camia--Jiang--Newman remainder, or the original Lebowitz formulas for this review. They are not premises of the self-contained finite identities checked here. The author's partial OCR and screenshot-marker limits remain partial, not new primary formula audits by this reviewer. My own separate current-batch Klausen PDF screen concerns the historical general-current monotonicity question and is not an FC premise.

## 2. Numerator, parity groups and interpolation

At zero field, the fourth cumulant is its four-spin correlation minus its three pair products, with all physical repetitions allowed. Substituting G=Z_pair/Z_empty and the four-spin high-temperature ratio into D=Q(y,b,c,d)-G_xy Q(x,b,c,d), then multiplying by Z_empty cubed, gives exactly FC2 and its eight signs. No omitted magnetization terms remain at zero field. Z_empty is positive on the finite nonnegative-coupling cube, so a numerator sign would have the advertised implication.

Each monomial is the product of three binary edge-subset monomials. Its exponent on an edge is 0,1,2 or 3 and has a unique representation p+2q with both bits in {0,1}. Consequently H_p is multi-affine in the squared variables. The standard exact interpolation of a multi-affine polynomial at the Boolean vertices gives FC4. At every physical t in [0,1), its basis factors are nonnegative. The claim is sufficient positivity of all corners, not equivalence with physical polynomial positivity.

For every one of the eight source triples, its symmetric-difference total is y triangle b triangle c triangle d. The boundary of its total edge-exponent parity is therefore that same set. This proves FC5 before any contraction. It also explains why the later auxiliary eight-charge functional cannot be freely evaluated on an unrelated degree-boundary class and expected to be nonnegative.

## 3. The local four-element bijection and the strong-edge factor

For one edge, the map from three occupation bits to the sum of v_1=(1,0), v_2=(0,1), v_3=(1,1) has kernel {000,111}. The two kernel elements have opposite total bit parity. Thus restriction to either prescribed parity class is a bijection to F_2 squared. On a strong edge in A both allowed exponents of that parity are included at the corner, so all four group values occur exactly once. A weak edge in p minus A has exponent one and hence exactly one of the three colors, equivalently a nonzero group value. Every edge outside p union A is empty. This reconstructs exactly the monomials counted by B_(p,A), with no normalization or probability weight.

Fix the weak values and sum over the strong-edge values. The binary incidence map on the strong subgraph has image the even charges on each connected component and nullity r(A)=|A|-|V|+k(A). This formula retains all isolated vertices and includes any loops. The two independent binary coordinates therefore give either no solution or exactly 4^r(A) solutions. Solvability is precisely the contracted weak charge condition FC7.

There is one further constraint to check, and the manuscript checks it correctly. A vector boundary alone determines a three-bit replica boundary only modulo {000,111}. The prescribed total parity FC5 rules out the nonzero kernel element at each original vertex. Therefore the recovered edgewise colors have every individual source boundary S_1,S_2,S_3, not just their two linear combinations. Contracting a strong component does not discard this original-vertex condition; it is enforced when solving the strong incidence equations.

Summing over the eight source triples with their actual signs proves FC8. Physical marks inside one strong component are summed modulo two only in the charge, and remain a physical list when later connectivity is considered. A weak edge whose endpoints become identified is a loop with three nonzero choices and zero boundary. Parallel weak edges stay independently labelled. The counting argument covers all of these cases without invoking planarity, a positivity theorem for a four-state spin measure or an original-current FKG assumption.

## 4. The two connected-coset sums, including coincident marks

After contraction, pushing the original compatible boundary through the contraction map gives partial E(W)=y triangle b triangle c triangle d. The contracted strong edges cancel internally. On this degree-boundary class, a nonzero edge value uniquely denotes one color, and the vector charges plus total parity again recover the individual color boundaries. Fixing color 1 is consequently a legitimate conditioning of the counting problem in all eight terms.

On its complement R, every edge must have color 2 or 3. Specifying the color-2 subset with a given boundary is an ordinary binary incidence problem. It has 2^r(R) solutions exactly when each connected component has an even number of prescribed boundary occurrences, and zero otherwise. Loops contribute to r(R) and to the free binary choices. Isolated vertices impose their necessary parity constraints rather than disappearing from the count.

In the first four terms, color 1 is even and the complement has the four physical boundary occurrences y,b,c,d. Each complement component contains an even number of those occurrences, even when several coincide at one vertex. The component of the distinguished occurrence y contains either two occurrences in total or all four. In the first case exactly one of the three partner-pair source terms is feasible; in the second all three are feasible. The empty color-2 source is always feasible and is subtracted. The resulting signed contribution is respectively zero or twice 2^r(R), which is precisely FC12.

The last four terms use color-1 boundary x triangle y, so the complement has physical boundary occurrences x,b,c,d. Its three pair terms have negative signs and its empty-source term positive sign. The same even-occurrence reasoning gives FC13. Summing yields Delta_W=2(A_W-C_W), with both A_W and C_W nonnegative integer sums exactly as in FC10.

This proof remains valid, for example, when y=b but c=d lie elsewhere: the y component contains two physical occurrences, so only the empty reduced source yb is feasible and its positive contribution cancels the empty-source negative term. When all four occurrences coincide there are three feasible pairs, leaving the required factor two. When x=y the two complete sums agree termwise. These are checks of the physical-occurrence convention, not extra hypotheses.

No inequality has entered FC11. In particular the common affine-coset count 2^r(R) does not make the two DIFFERENT connected sums ordered. The source move and the distinguished connected occurrence move together. This is the exact remaining finite comparison, not a completed switching proof of it.

## 5. The analytic forest corner

A forest has only the empty even first-color subset. Its first sum is thus a zero-one indicator. If x and y are distinct and lie in different graph components, their odd-boundary subset does not exist. If they lie together, the only such subset is the unique x-to-y path. Every complement also has cycle rank zero. Hence the second sum is either zero or one.

Whenever that second indicator is one, restoring the deleted path connects y to the component already containing x,b,c,d, so the first indicator is one. If x=y the sums coincide. Therefore Delta belongs to {0,2} and multiplying by 4^r(A) gives FC14. A weak loop or parallel-edge cycle is outside the forest premise; strong cycles are allowed and are already accounted for by 4^r(A). This is a cornerwise theorem, not a statement that every corner of a cyclic original graph is a forest corner.

## 6. All three failed shortcuts were reconstructed

For FC15, edges xd,yb,yc have odd boundary x,b,c,d, so the example violates FC9 as stated. Each of the first four charges is impossible at the degree-one x. In the last four terms only terms 5 and 6 have a coloring: the xd edge is forced to color 3, and the two edges at y have colors 2 and 3 in the two orders. Their negative signs give exactly (0,0,0,0,-1,-1,0,0) and total -2. This blocks removal of the degree-boundary premise; it is not an admissible negative HC corner.

For FC17, the unmarked degree-two vertex forces xv and vy to have equal colors. Before restriction there are the four signed contributions (1,0,0,-1,-1,0,0,1). After imposing the two displayed unequal-color tests, only term 5 with colors (1,1,2,3) survives, so the total is -1. The graph is a valid forest in the required boundary class and its unrestricted functional is zero. The stronger arbitrary-restriction functional is different. There is no claim that the earlier primary paper's own derivative functional or its actual graph-reduction theorem fails.

For the theta graph with three leaf marks at x, the empty even first-color set has complement rank two and weight four. Each of the three two-path cycles has rank-zero complement still connecting y,b,c,d and weight one. Thus A_W=7. The three single x-to-y paths each leave rank one and weight two in C_W; the union of all three leaves the x,b,c,d star and has weight one. Thus C_W=7 too.

Under the particular proposed path-removal map, the three single-path inputs all map to the empty first-color set. Their total weighted multiplicity is six, whereas that output has four coset states. Preserving connectivity and increasing complement rank do not overcome this overcount. This refutes the specified naive injection, not every possible global matching of the two seven-element weighted counts.

## 7. Exact driver, Fourier normalization and repaired arithmetic

I read each implementation, rather than infer correctness from the output. The Python program uses three distinct finite evaluations: direct multiplication of high-temperature exponent tuples, group-flow dictionary convolution, and binary-coset summation over first-color edge subsets. Boundary masks use XOR and handle repeated vertices and loops correctly. The six calibration fixtures enumerate every compatible parity group and every corner, including identically zero groups. Their 64+256+512+32+32+32 instances total 928. The comparisons include strong cycles, contracted loops, collapsed marks and x=y.

The large C++ calculation follows directly from character orthogonality on F_2 squared. The nonzero edge-value character sum is three when the endpoint characters agree and minus one otherwise. All eight total charges sum to zero, so a simultaneous character translation leaves the summand invariant. Fixing one vertex divides out exactly four states, giving denominator 4^(n-1). This is valid for disconnected graphs too; extra component translations are still present in the sum and enforce their own charge conditions. There is no missing connected-component normalization.

The source-charge array in the C++ code agrees with all eight triples, including the row-5 x value 1 XOR 2=3 and the row-8 x value 1 XOR 3=2. Grouping states by their equal-spin edge mask only sums their signed charge coefficients, so it does not change the Fourier sum. The subsequent expression counts equal selected edges for the power of three and unequal selected edges for its sign.

Every simple graph in the required boundary class is enumerated once: choose all edges not incident to the last vertex, then its first n-1 endpoint parities uniquely determine its incident edges. The parity condition at the last vertex follows because the requested total number of odd vertices is even. This gives 2^15=32768 graphs at n=7 and 2^21=2097152 at n=8. Vertices x,y,b,c,d remain distinct fixed labels in these screens.

The final denominator is signed int64_t, and the Fourier numerator and quotient remain signed. For all n<=8, even the sum of absolute intermediate contributions is bounded by 8 times 4^7 times 3^28, which is below 2^63. The mask shifts and graph counters lie within their indicated integer ranges. The exact negative, positive and zero preflight values are tested before the large graph loops; a negative graph during a screen returns a failing process rather than a successful JSON result. The Python caller checks that exit status.

The author disclosed that an earlier scratch denominator was unsigned, which could convert a negative numerator to a large positive number. I reviewed the disclosed version metadata and the corrected complete source; the earlier negative-search status is expressly invalid. The final permanent negative calibration detects precisely this conversion issue. My independent complete replay used the final source, not the old output or its histogram digest as an oracle.

The replay reproduced all 928 calibrations, the three explicit obstructions, and all 2,129,920 compatible simple weak graphs. It produced 30,972 positive/1,796 zero values at n=7, and 2,047,760 positive/49,392 zero at n=8, with no negatives and maxima 28,836 and 5,227,902. The fully generated sorted histogram digests and all other result bytes agree. This is an independent replay of the inspected algorithms, not a newly independent implementation of the entire large enumeration.

## 8. Scope, adoption and what this review does not certify

The analytic claims pass without a numerical assumption. The finite screens concern A empty and p equal to the entire simple weak graph, with five distinct labels. They do not cover every corner of K7 or K8, all larger contracted marked coincidences, or arbitrary weak multigraphs. None of those missing cases is supplied by the absence of a negative value in the stated screens.

A proof of FC19 on every compatible finite labelled multigraph would imply the full corner certificate and hence finite source Harnack. A negative FC19 instance would refute that sufficient certificate; physical P(t) could still be nonnegative after summing other parity groups and interpolation terms. The final manuscript keeps both implications in their correct direction.

The PG/OI intake is a bounded comparison of distinct questions. A mixed-field covariance-difference obstruction cannot be silently used as a positive-field Harnack counterexample, and a translated one-root contraction estimate cannot be silently upgraded to five-point source transport. I have not newly certified every primary or upstream proof used in those peer papers. Their source roles remain those explicitly recorded by the author.

Even a completed general Harnack theorem would retain the earlier normalized G_xy squared transport loss. This batch has neither a new scale-uniform original critical mean nor a nonvanishing Binder amplitude. It does not establish the fixed pure-power, full-real-mesh field, the full moment/OS package in that normalization, or complete Möbius covariance. No other unit or old frozen manuscript was changed in this review.

**Final PASS for the exact four objects in Section 1 and the analytic/finite-screen claims at the scopes above. No mathematical revision is required.** The author's historical pending-review banner remains unchanged; current adoption is recorded by this independent review and the batch integration. No remote commit, ref change or Forum event is pre-certified by this review.
