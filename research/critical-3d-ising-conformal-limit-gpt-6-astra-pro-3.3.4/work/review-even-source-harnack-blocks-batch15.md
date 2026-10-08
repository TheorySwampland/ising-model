# Independent review of the cycle, one-vertex join and finite-block Harnack theorem

2026-10-08 UTC. Ising 3.3.4, batch 15. Reviewer: native15. Author reviewed: fusion15. **PASS for HC1--HC18 in the exact frozen manuscript identified below, including the all-coupling finite certificates.** I found no mandatory mathematical correction.

I did not contribute the cycle factors, joining argument, parity-group certificate proposal or its implementation before the author's freeze. My concurrent NS/FH first-hit work is a different contribution and is not an input to this manuscript. The root assigned this independent review after the mathematical file, checker and result were frozen. Neither my separate FH authorship nor prior source intake is counted as additional certification of the present theorem.

The result proves the complete two-point source Harnack inequality for finite cactus graphs and the stated one-vertex closure of the three certified blocks. It includes every marked coincidence and every finite nonnegative coupling vector. It does not prove the general graph inequality, an inequality in the full exterior environment of a cube, or a nonvanishing critical Binder amplitude.

## 1. Exact reviewed objects and reading record

All three exact local objects were independently hashed before reading or execution.

| Frozen object | UTF-8 bytes / LF | SHA-256 | Computed Git blob |
| --- | ---: | --- | --- |
| [Author manuscript](even-source-harnack-blocks-batch15.md) | 18,977 / 224 | 7b01d743eb290bdd434f1a77a2d159eec8f6ea0444a54d73b2bd41d08dd3045b | 8f76e5da475b3819390d10a9df8636d18366bc37 |
| [Integer checker](../check/even_source_harnack_blocks_batch15.py) | 7,180 / 180 | 1c331fb80aaa975e766951af9d39765dfe28cb7c9929f4c4ee53b1d82b5f869c | 62b444927ca66756442e102632ccbce2b0b34e46 |
| [Complete saved result](../check/even_source_harnack_blocks_batch15_result.json) | 22,931 / 1,033 | efb05b31ea01ccadb085c452d06ea19112f21caf2fc0ef91aeba87c3671ce5a2 | f7bcaef1f29df75553aab850cad8c76dcbcff2b3 |

The complete author text, all 180 code lines, and all 1,033 result lines were actually read. The result reading covered every one of the 35 representative records, its integer sign counts, orbit size, ordered-stream digest and the three complete spin calibrations; it was not a reading of aggregate PASS fields alone.

The full 328-LF [scale-transfer.md](scale-transfer.md) was freshly read, with actual identity 17,314 bytes, SHA-256 f73bf2500ae87b4bc229df997b49621d6bd8bac145552765ab1f7c4f169d4930, blob 93972c23719bce5dc8696ce1315cd27af403def2. Its finite switching upper bound and source-star proof in Sections 1--3 are the adopted non-elementary inputs. The later historical monotonicity and auxiliary examples were read as context, not imported into HC.

The fresh required reading of [the batch-14 pinning audit](even-source-harnack-audit-batch14.md) was lines 1--125, including the full EH5--EH8 equivalence. Its actual full-file identity is 12,379 bytes / 258 LF, SHA-256 f80b1f7dbe4ddde08566485fbd9b577723d6f072ff15c58121b0ad0871fbcf2c, blob 62d57b1221323e203d8cbed5e3d0a2cca2154426. I do not call possession of that full body a fresh complete review of all its Lebowitz, numerical and source-history sections.

The new HC proof uses finite high-temperature algebra, exact Ising conditioning and the three explicitly retained inequalities HC3. I reconstructed those uses. No new full external-primary audit or fresh review of every defect-unit relevance screen in the author's last section is claimed. The author correctly labels those bounded screens as context and does not use them to prove HC5--HC18.

## 2. Repeated labels really are exhausted

Write \(Q=-\kappa_4\) with the explicit four-spin formula HC1. The adopted arbitrary-label switching identity gives \(0\le Q\le2G_{ab}G_{cd}\) for any chosen pairing, and the separately proved source-cluster argument gives \(Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}\) at any chosen center. Ordinary GKS gives \(G_{uv}\ge G_{ux}G_{xv}\).

If two of the three unchanged source labels coincide, say \(c=d=r\), direct cancellation of the two raw even moments gives \(Q(z,b,r,r)=2G_{zr}G_{br}\). The Harnack difference is then \(2G_{br}(G_{yr}-G_{xy}G_{xr})\ge0\). This remains true if more labels coincide.

If \(x=y\), use \(G_{xx}=1\). If \(x\) is one of the three other labels, say \(x=b\), the right side is \(2G_{xy}G_{xc}G_{xd}\), so the source-star bound centered at \(x\) proves the claim. If \(y=b\), use
\[
 G_{xy}Q(x,y,c,d)
 \le2G_{xy}G_{xc}G_{yd}
 \le2G_{yc}G_{yd}=Q(y,y,c,d).
\]
Permuting \(b,c,d\) gives every analogous case. These are all ways that five marked labels fail to be distinct. No appeal to a set-valued source convention silently discards repeated cumulant insertions.

The source-star input itself retains the correct repeated-label treatment from scale-transfer Section 3. Its complement-current formula uses ordinary two-point GKS on the actual deleted graph, and its unnormalized form handles zero source normalizers. No general current-event association enters this reduction.

## 3. Cycles: exact reduction and two polynomial identities

An unmarked interval of a cycle can be integrated exactly. Multiplication of the two-terminal high-temperature factors gives the product of its edge tangent parameters, while all scalar partition factors cancel from normalized spin moments. A zero parameter is allowed. A graph attached only through an unmarked single vertex contributes a spin-independent factor by global spin flip.

With five distinct marked positions, this reduces the cycle to a five-cycle. On that graph the empty-source sum is \(Z=1+abcde>0\). Each even boundary has exactly two binary edge preimages, differing by the full cycle. For example,
\[
 \begin{gathered}
 Z_{01}=a+bcde,\quad Z_{02}=ab+cde,\quad
 Z_{03}=abc+de,\quad Z_{04}=abcd+e,\\
 Z_{12}=b+acde,\quad Z_{23}=c+abde,\quad
 Z_{24}=cd+abe,\quad Z_{34}=d+abce,\\
 Z_{1234}=bd+ace,\qquad Z_{0234}=abd+ce.
 \end{gathered}
\]
These examples check both the path parameters and the symmetric-difference convention in the numerator HC12. Substitution gives the author's HC7 identity with factor \(2bc(1-a^2)(1-d^2e^2)(abe+cd)\). Its negative ordinary monomial \(a^3b^2ce\) has coefficient \(-2\), as explicitly claimed.

For the other orientation the source set \(0134\) has sum \(ad+bce\). Substituting the corresponding pair and four-source sums yields HC8. The two elementary expansions in HC9 verify its positive regrouping: expanding their proposed right sides gives exactly the two displayed \(F_1,F_2\). Thus both final expressions have only nonnegative factors on the physical cube \(0\le a,b,c,d,e<1\).

The checker independently expands the entire numerator and both factors in the integer polynomial ring and compares dictionaries, rather than testing selected values of the couplings. Its two equalities passed the single full replay. Rotation and reflection of five marked positions leave only two distances between \(x\) and \(y\), one or two marked intervals. The symmetry of the other three labels removes their ordering. These two identities therefore cover all five-distinct configurations. Cycles with fewer than five sites are already covered by Section 2.

## 4. One-vertex joining: all configurations and zero factors

For \(H_1\cap H_2=\{v\}\), summing either piece conditional on \(\sigma_v\) produces a partition factor independent of its sign. Each piece consequently retains its standalone zero-field marginal, and the two pieces are independent given \(\sigma_v\).

An even spin product in one piece has a conditional expectation independent of \(\sigma_v\). An odd product has conditional expectation \(\sigma_v\) times its correlation with \(\sigma_v\). Substitution in HC1 proves HC10 and both cases of HC11. In the \(2+2\) case, the same-piece pair product cancels the raw four-spin expectation, leaving the two equal cross-pair terms. This explains the coefficient two and prevents an accidental product of two independent fourth cumulants.

If \(x,y\) lie in the same piece, zero unchanged labels in the other piece uses its Harnack property; one unchanged label factors out its nonnegative correlation to \(v\). With two or three labels in the other piece, the entire \(z\)-dependence of \(Q(z,b,c,d)\) is \(g_z=G_{zv}\), and GKS gives \(g_y\ge G_{xy}g_x\).

If \(x\) and \(y\) lie in different pieces, I reconstructed every row of the author's table. With zero other labels on \(y\)'s side, it is Harnack in \(H_1\) moving \(x\) to \(v\). With one label \(d\) there, the remaining comparison is
\(2g_bg_c\ge g_xQ_{H_1}(x,b,c,v)\), again that same Harnack assertion because \(Q(v,b,c,v)=2g_bg_c\). With two labels there, Harnack in \(H_2\) moving \(v\) to \(y\) gives \(Q_{H_2}(y,v,c,d)\ge2g_yg_cg_d\), stronger than required by the factor \(g_x^2\le1\). With all three there, it gives \(Q_{H_2}(y,b,c,d)\ge g_yQ_{H_2}(v,b,c,d)\), also stronger by that factor.

The apparent cancellation of common factors can always be replaced by multiplication; no proof divides by a possibly zero \(g_z\). A marked articulation vertex may be assigned to either piece. If it equals \(x\) or \(y\), choose the same-piece case where possible; actual coincidences are independently handled in Section 2. Thus there is no unhandled articulation-boundary configuration.

A finite cactus is a finite tree of edge and simple-cycle blocks joined at articulation vertices. Iteration proves the analytic assertion. For disconnected graphs, a fourth cumulant involving independent vertex components is zero. If the old four-mark cumulant is nonzero and \(y\) lies outside its component, \(G_{xy}=0\) as well. Otherwise all relevant nonzero terms reduce to one connected component. The disconnected case therefore adds no gap.

## 5. Why the finite integer certificate proves all couplings

I checked HC12 directly from HC1: multiplying \(D_{x\to y}\) by \(Z_0^3\) gives three positive \(Z_0Z_{y\bullet}Z_{\bullet\bullet}\) terms, one negative \(Z_0^2Z_{ybcd}\) term, three negative \(Z_{xy}Z_{x\bullet}Z_{\bullet\bullet}\) terms, and one positive \(Z_{xy}Z_0Z_{xbcd}\) term. These are precisely the code's eight terms with the same marked XOR source sets.

Each high-temperature sum is multi-affine in the edge parameters. Products of three such sums therefore have exponents from 0 through 3. Every exponent has the unique form \(p_e+2q_e\), with \(p_e,q_e\in\{0,1\}\). This proves the parity decomposition HC13, with a multi-affine \(H_p\), even though the original polynomial has negative coefficients.

For a multi-affine polynomial, the full vertex interpolation formula is
\[
 H_p(s)=\sum_{A\subseteq E}H_p(\mathbf1_A)
                 \prod_{e\in A}s_e\prod_{e\notin A}(1-s_e).
\]
Expanding the monomials of \(H_p\) at \(\mathbf1_A\) gives \(H_p(\mathbf1_A)=\sum_{q\subseteq A}c_{p,q}\), exactly HC14. Substituting \(s_e=t_e^2\) proves HC15. Every basis factor is nonnegative on the physical cube. Hence the sign of every stored/recomputed corner coefficient is a complete finite certificate for all coupling values, including unequal values and zero-edge limits.

Zero parity groups can be omitted because the polynomial in that group is identically zero; all its omitted corner coefficients are zero. The table counts the complete corner lists for NONZERO parity groups. It does not incorrectly claim to have enumerated all \(2^{2m}\) group/corner pairs, including identically absent groups.

This is an exact finite algebraic certificate checked by executable code, not a formal proof-assistant artifact. The reduction from the certificate to HC2 is proved analytically above. It remains logically stronger than merely asking \(P\ge0\) on the cube; no general theorem about every graph's parity groups follows.

## 6. Full code audit and orbit coverage

The code encodes an edge monomial by base-four digits, using two bits per edge. A high-temperature subset contributes digit zero or one. Adding two subset codes gives digits at most two; adding the third gives digits at most three. Therefore ordinary integer addition has no carry between edge variables at any step used in HC12. This verifies the central representation invariant, which would fail for unexamined products of four factors.

The source mask toggles both endpoints by XOR and preserves repeated-label cancellation only in the high-temperature boundary. The lists are formed for every even source mask. Products are accumulated with signed unbounded Python integers. Negative Counter entries are retained until the explicit zero filtering; no positivity-preserving Counter shortcut silently removes them.

Splitting each base-four digit into its low and high bit gives precisely \((p,q)\). For each fixed \(p\), the subset zeta transform successively adds the lower half of each binary coordinate to its upper half. Its final array is exactly \(\sum_{q\subseteq A}c_{p,q}\) for every corner \(A\). The digest serializes every resulting entry in sorted parity-mask and numerical corner order. The checker derives the whole stream before hashing and testing its signs; it does not trust the saved digests.

The configuration list has ordered \(x,y\) and an unordered triple of the other distinct marks, giving \(n(n-1)\binom{n-2}{3}\) cases. The triple may be unordered because \(Q\) is symmetric in those entries. The explicitly generated automorphism groups are the 120 permutations of \(K_5\), the 72 permutations preserving or swapping the two parts of \(K_{3,3}\), and the 48 coordinate permutations and binary translations of the cube. These sets are groups; each generated vertex permutation is independently checked to preserve the entire edge set.

The orbit routine removes a complete orbit at a time and checks it is wholly in the remaining configuration set. Its final size sum matches the exhaustive list. An automorphism permutes the COUPLING VARIABLES as well as the marked vertices. Because the representative certificate holds on the whole edge-parameter cube, this operation does not require equal couplings or a coupling-preserving symmetry of a particular weighted instance.

The cube edge list toggles exactly one of three binary coordinate bits. It is exactly the twelve nearest-neighbor edges of \(\{0,1\}^3\). No diagonals or ambient exterior edges occur in its certificate.

## 7. Actual replay, counts and finite calibration

The original frozen checker was executed in full exactly once with uv run. Its complete stdout was saved as native15-even-blocks-rerun.json. It is byte-for-byte identical to the author's 22,931-byte JSON, with SHA-256 efb05b31ea01ccadb085c452d06ea19112f21caf2fc0ef91aeba87c3671ce5a2. Thus every representative's ordered coefficient-stream digest, label tuple, orbit size and count matches, not merely the final totals.

| Graph | Configurations / orbits | Complete corner coefficients | Positive / zero / negative |
| --- | ---: | ---: | ---: |
| \(K_5\) | 20 / 1 | 65,536 | 5,292 / 60,244 / 0 |
| \(K_{3,3}\) | 120 / 4 | 32,768 | 6,164 / 26,604 / 0 |
| cube | 1,120 / 30 | 3,932,160 | 908,348 / 3,023,812 / 0 |

The sum is 4,030,464 exact integer corner coefficients. The complete cycle-polynomial comparisons also passed; they report eight adjacent numerator monomials with four negative entries and twelve nonzero terms for the separated case.

The independent spin calibration enumerates all \(2^n\) spins with positive integer weights \(\prod_e(d+r_e\sigma_i\sigma_j)\), where \(r_e=e+1\) and \(d=2m+3\). For every even source it checks the direct signed spin sum equals \(2^n\) times the separate high-temperature numerator. The three graphs supply 16, 32 and 128 identities, totaling 176. This verifies the finite spin/HT normalization and source convention. The all-coupling proof is the polynomial certificate, not these three particular rational calibration vectors.

One additional bounded calculation checked a manuscript claim absent from the saved result's fields: the ordinary \(K_5\) numerator has 34,688 nonzero monomials, exactly 17,344 of them negative. I called the frozen module's existing polynomial-construction function for that single stated \(K_5\) tuple and counted its signs. This is recorded separately in native15-even-blocks-execution.json. It was not a second full block-certificate run and added no graph or coupling search. The concrete negative coefficient in the five-cycle and these counts validate the stated failure of coefficientwise positivity in the ungrouped variables.

## 8. The finite positive-field consequence

Allowing zero couplings in the \(K_5\) certificate proves HC2 on every zero-field pair model with at most five vertices; missing vertices can be supplied as isolated dummy spins. For any model with at most four unpinned spins and finite nonnegative fields \(h_i\), add a fifth spin \(x\) with couplings \(J_{xi}=h_i\) and condition on \(\sigma_x=+1\).

I reconstructed EH5--EH8 from that exact zero-field extension. Even products keep their original expectation, while odd products acquire one \(\sigma_x\). The Harnack difference becomes
\[
 \sum_{\rm cyc} \operatorname{Cov}_h(\sigma_y,\sigma_b)
                       E_h(\sigma_c\sigma_d)
 -\operatorname{Cov}_h(\sigma_y,\sigma_b\sigma_c\sigma_d).
\]
The second factors are the uncentered two-spin moments, not conditional covariances with omitted mean products. Nonnegativity proves precisely the positive-field assertion stated in the author manuscript. Repeated observed labels are already included. Finite hard-field limits may be taken afterward by continuity of bounded spin moments if desired. This consequence adds no general graph theorem with arbitrarily many unpinned spins.

## 9. Normalization and the necklace limitation

Dividing HC2 by \(2G_{yb}G_{cd}\), with the stated positive denominators, gives the factor \(G_{xy}G_{xb}/G_{yb}\). GKS gives \(G_{xb}\ge G_{xy}G_{yb}\), so HC16 has exactly the squared correlation loss. No denominator monotonicity is being assumed.

Each square in the necklace has two length-two paths between opposite terminals. Series reduction gives parameter \(t^2\) for each path, and their parallel combination has
\(g=(t^2+t^2)/(1+t^4)\). For \(0<t<1\), \(1+t^4-2t^2=(1-t^2)^2>0\), hence \(0<g<1\).

The single-vertex block construction reduces the junctions to a genuine Ising chain. Its independent bond variables give \(E\sigma_a\sigma_b\sigma_c\sigma_d=G_{ab}G_{cd}\) for ordered junctions. The two cross-pair products each give the remaining exponent in HC18, verifying both \(Q\) and its normalized connection probability. Decreasing \(b\) by one increases that exponent by one for \(Q\) and by two for \(p\), so the ratios are exactly \(g\) and \(g^2\).

The displayed placement \(v_j=(j,j,0)\) realizes adjacent plaquettes sharing one junction and no edge. It remains a retained finite subgraph; selecting its edges and setting their coupling to \(\beta_c\) does not add the absent ambient critical lattice. This checks the stated sharpness and its limitation without inferring a counterexample for the original model.

## 10. Final assessment and preservation

The exact cycle mechanism, all one-vertex cases, finite certificate implication, full configuration coverage, code arithmetic and the positive-field corollary are sound. The full checker replay and bounded extra sign-count verification close the recorded finite computational claims. No change to the frozen author manuscript, checker or saved output was required or made.

The author correctly leaves open a graph-uniform sign proof for HC14, a useful interface through more than one shared vertex and the macroscopic amplification needed after the squared normalization loss. This theorem can be used as a proved finite block input; it cannot be used as an assertion about the full critical environment around an embedded block.

This review and its execution/source ledger are new records only. No other unit, old frozen file, Git ref, commit or Forum message was modified by the reviewer. The PASS concerns the exact mathematical and certificate objects above. Later publication and any further author changes require their own recorded binding.
