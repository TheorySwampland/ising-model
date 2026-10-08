# Complete nonauthor review of the general fixed-matching sixth-Ursell theorem

Reviewer: root, Ising 3.3.3. Date: 2026-10-08 UTC. The complete unchanged author manuscript is fixed-matching-sixth-ursell-and-initial-fourth-budget.md, Git blob 5e3351da943f6e806f4743979ae4b14213e9fb6f, 24,049 UTF-8 bytes /277 LF /zero CR, SHA-256 7b97e16a1bf3b76d537179850143491c6752a769ad8fb7785d3388e09b740d1e. The first actual author freeze is 1ad354625ad0013c8ede81a93bb45f93756b98a2, SHA-256 d16178d388b31ddd6a1808c1c043dc19eb9365ca8ff96dea113e944068687019.

**Decision: PASS for F1–F25 and the complete stated scopes. Required mathematical corrections: zero.** The direct charged-replica proof gives 9/4 without the fourth-clock input. The separately credited fourth-clock theorem gives the sharp constant 2 through the new fixed-matching organization in F24–F25. The source-tensor applications are valid initial-time statements; the already published QL composition has stronger constants than the independent 9/4 application.

The author is transport_review. Root assigned the research question, received formula announcements and supplied immutable source paths for the prefreeze frontier comparison. Root supplied no step of either pairing proof or its contraction. Root first read the complete written F1–F25 manuscript after its actual freeze, with the disclosed earlier formula exposure. This is one complete nonauthor review, not a blind first-exposure claim. Reading old peer reviews and checking source identity add no separate review votes.

## RG1. The actual finite law and every formal multiplicity

Zero field removes every odd block in the six-variable moment-cumulant expansion. The surviving partition sizes are 6, 4+2 and 2+2+2, with cumulant coefficients 1, −1 and 2. There are fifteen formal two-subsets and fifteen formal perfect matchings. This proves F3 with the stated conventions.

For a fixed reference matching, another matching that shares two reference edges necessarily shares the third. Exactly six other matchings share one edge: choose that edge in three ways and pair the other four positions in either of the two nonreference ways. The remaining eight share none. Thus F4 has the exact partition 1+6+8.

All these statements concern six labelled positions, not six distinct physical vertices. Repeated physical sites cancel inside an individual spin moment only after its formal block is selected. They do not cancel cumulant arguments or matching counts. A self-loop in the physical Hamiltonian is constant; parallel interactions combine into one nonnegative coupling. Neither operation changes the proof. Disconnected graphs and zero edges are included without any division by a correlation.

## RG2. The complete local trace and the two global signs

The Fourier orthogonality needed in F6 is

Σ_{α=1,3,5} ζ^{α(r−s)} = 3 1_{r=s}, for r,s∈{0,1,2}.

Hence the interaction has coefficient 1/3, t⁵ is the complex conjugate of t¹, and t³ is real. These conventions agree with the exact SI source, which was read in full.

The local calculation was reconstructed directly. The two states with t¹=0 have t³=±3. In the other six states, t¹=2ζᵏ, t⁵=2ζ⁻ᵏ and t³=(−1)ᵏ⁺¹ for k=0,…,5. For p+r>0 their average is

(−1)ᵠ 2^{p+r} (1/8) Σ_{k=0}^5 ζ^{k(p−r+3q)},

which is exactly F7. When p=r=0, the two exceptional states contribute the missing ±3 terms: the odd moment vanishes, and the even moment is (3+3ᵠ)/4. At q=0 this is one. No exceptional empty-product case is lost.

Expand the finite replicated interaction into its three edge terms. Scalar coefficients and inverse factorials are nonnegative. Each charge-3 edge contributes two local t³ factors; a source split with exactly three charge-3 labels therefore makes the total charge-3 count odd. Whenever all local traces are nonzero, their signs multiply to minus. Local traces with only t³ factors have even count whenever nonzero, so they obey the same sign accounting. Every integrated term is real before any inequality is asserted.

The uniform trace differs from the unweighted finite trace only by a positive constant. All Fourier modes are bounded and there are finitely many spins and edges, so the expansion is absolutely convergent at each finite coupling vector. The normalization is the actual positive three-copy partition function Z(J)³. It follows that I_B≥0, including coincident physical labels. This proves F8 without a current switch or a magnetic-posterior premise.

For the inherited sixth sign, the signed replica cycle multiplies t¹ by ζ and preserves the full law. Every proper nonempty subproduct of fewer than six t¹ factors has expectation zero. Replica independence and cumulant multilinearity give cum(t¹,…,t¹)=3U6; thus E∏t¹=3U6. Six charge-1 sources have an even total charge-3 count in the same expansion. This reconstructs the needed U6≥0, with no appeal to all-order Shlosman signs or normalized fourth-cumulant monotonicity.

## RG3. Charge-partition coefficients and the eight-transversal average

For a fixed split B of size three, the total charge is 12. Putting all six positions in one replica yields Σ_r ζ^{12r}=3.

For a pair e and its four-position complement, let a_e be the pair charge. The coefficient is

Σ_{r≠s} ζ^{r a_e+s(12−a_e)} = |Σ_r ζ^{r a_e}|²−3.

It is 6 when both positions are charge 3 and −3 otherwise. The possible pair charges are 6, 4 and 2. This independently verifies the two pair rows in the table.

For a three-pair matching, either every edge crosses B|Bᶜ and all pair charges are 4, or one pair lies in B, one in Bᶜ and one crosses, giving charges 6,2,4. Assigning the pairs to three distinct replicas yields respectively 6 or 3(ω+ω²)=−3, with ω=e^{2πi/3}. Multiplication by −1/3 gives F9 exactly.

In an M0 transversal, no reference pair lies inside B, while either endpoint of a nonreference pair is selected independently with probability one half. Its inclusion probability is one quarter. The union of M and M0 is an alternating multicycle decomposition. The reference, one-shared-edge and avoiding cases have respectively three, two and one cycles, so their crossing probabilities among the eight transversals are 1, 1/2 and 1/4. A doubled shared edge is a two-cycle and must be counted; the proof does so.

These probabilities give F10 with coefficients −2, −1/2 and 1/4 on C0, Cb and D. For each nonreference e, the untouched reference pair and the residual pair in the other two reference blocks form a unique one-shared-edge matching. GKS applied to the four remaining formal positions gives B_e at least that matching weight. There are twelve such e and every bad nonreference matching is counted twice, proving F11.

Substituting F10 into F3 leaves

U6 ≤ (9/4)D − (3/4)Σ_nonref B_e + (3/2)Cb ≤ (9/4)D.

All coefficients, inequality directions and cancellations are correct. This directly pays the general finite-graph result F1. It does not assert the coefficientwise constant-2 inequality considered in the old exploratory packet.

## RG4. Original source contraction and the source-ended chain count

Choose M0={ab,ij,kl} before summing the source vertices a,b. An avoiding matching must join the three reference blocks in a triangle. It therefore has one source leg ending in {i,j}, one ending in {k,l}, and a final edge joining the two unused observation partners. For each of the four endpoint choices there are two assignments of the source labels. Multiplication by w_a w_b and nonnegative summation consequently produces exactly the factor 9/2 in F15.

The source remains X=Σwσ, its variance remains C=V, and its two endpoint responses remain F. No source-source variance factor is left on the right; it would produce a different and inadequate contraction. Repeated source or observation sites still carry the same eight formal matching terms.

The product-cumulant identity F17 and nonpositivity of each smeared fourth cumulant imply (D_XU4)_+≤U6(X,X,J). Multiply the nonnegative sixth cumulant by the three Wick upper products for G_J and use the matching estimate tailored to each Wick split. Three splits times four endpoint choices give twelve unoriented four-position paths. The inherited S counts both orientations, so the factor 9/2 on twelve paths equals 9/4 on S. This verifies F19, including all coincident-index multiplicities.

With x_i=u_i s_i, the squared norm of one oriented chain is exactly

Σ_{i,j,k,l} u_i²u_j²u_k²u_l² s_i s_l G_{ij}²G_{jk}²G_{kl}² = xᵀM³x ≤ xᵀx=A.

Taking the triangle inequality over its 24 permutations gives ||S||≤24√A. This is the original physical covariance contraction. No observation trace or pointwise-to-Loewner inference is used.

## RG5. Exact source tensor, inherited negative side and derivative constants

The thermal decomposition has the correct six formal subtractions. For a split ab|cd, the source covariance coefficient is e_ab=Cov(X²,σ_aσ_b)/C, and the allocation source tensor has raw subtraction e_ab G_ab G_cd². Differentiating the three paired products in U4 gives the six terms e_ab G_cd in the normalized source direction, yielding P+R exactly as in F16.

GKS and Lebowitz give 0≤e_ab≤2√(s_a s_b). Applying the four-spin covariance bound to P gives each path and its reverse with the correct coefficient, hence 0≤P≤S. For the negative thermal side, the nonnegative sixth cumulant and the four-point minimum bound give −R≤2S: for each Wick pairing, average the chosen fourth-cumulant minimum over the two opposite endpoints. There are three Wick pairings, four first endpoints and two opposite endpoints, which are the 24 oriented chains, each with coefficient 2. These are inherited TD arguments and were not originated by this manuscript.

For R≥0 the new positive-side estimate gives 0≤P+R≤13S/4. For R<0, put N=−R; then 0≤N≤2S and 0≤P≤S, so |P−N|≤max(P,N)≤2S. Therefore F21 is valid, with

(9/4)²·24²=2916, and (13/4)²·24²=6084.

This includes the complete ordered tensor, not just distinct indices or its negative part. If A=0, the same inequalities force all the relevant tensor entries to vanish; no separate normalization by A was used.

CH and its complete review were freshly read in full. Its true likelihood ratio is consistent with the present observation because Z_i²=u_i² is constant. From F_{jj}=−2ψ_jF_j and dO=dW+ψ' dt, the labelled Leibniz rule yields the actual posterior cumulant recursion. At time zero the odd source and coordinate derivative tensors vanish. The next Itô calculation gives

V_m''''(0)=||L||²+24 tr(M²H²)+12 tr(MHMH)−6Q[H,H].

The two cross Wick contractions in the exact quadratic-variance identity give Q[H,H]=Var(ZᵀHZ)−2tr(MHMH). Both matrix traces are bounded by ||H||² when 0≤M≤I; with ||H||²≤4A the remaining contribution is at most 192A. Thus 6084+192=6276, as in F22. This is an upper derivative bound; division by 24 produces the fourth Taylor coefficient. Neither its absolute value nor a uniform remainder is being certified.

## RG6. Independent check of the actual fourth-clock premise

The complete 303-LF CK manuscript was fetched at immutable ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a and read, including the later corollaries. Only its finite equations (2)–(16) are needed here. The original source contains one CR byte; that byte is preserved in the author packet and source identity record.

For one vertex, matched-parity pairs (a,b) in Z8² number 32. The map ((a+b)/2,(a−b)/2) modulo four has exactly two preimages for each of the sixteen ordered clock-state pairs. It gives the product uniform clock law. The sum/difference trigonometric identity turns a product of cosine-character sums and differences into 2^m(−1)^r F(a)F(b). Grouping by their common parity class produces the stated sum of squares. If r is odd, inversion preserves each class and reverses F; every inner sum vanishes. If r is even, the squares are nonnegative. This proves the needed positivity for arbitrary integer charges and repeated factors.

For J≥|K|, the mixed two-model exponent has coefficients J+K and J−K multiplying the respective sums and differences. They are nonnegative. Its absolutely convergent expansion retains the actual positive mixed clock partition function. The target sum and target difference are both nonnegative, yielding the absolute normalized character comparison. This is a comparison of normalized expectations, not just partition numerators.

The bijection z=e^{−iπ/4}(σ+iτ)/√2 maps two original Ising replicas to the four clock states and gives σ_iσ_j+τ_iτ_j=2cos(θ_i−θ_j). Expanding the charge-four real character gives −U4/2. This identity is polynomial in formal spin arguments and remains valid when sites coincide. The finite proof therefore supplies |U4,K|≤−U4,J. It does not use the disputed general-order auxiliary inequality.

In particular −U4 increases with each positive pair coupling. Analyticity gives the needed right derivative at zero, including when a previously absent edge is added. If its two endpoints are physically identical, the perturbation is constant and its derivative is zero. The author has used exactly this finite implication. CK's later signed-state and conditioned-current claims are not additional inputs to F25, and this review gives no new review vote for those claims.

## RG7. The sharp constant 2 and its exact scope

Differentiate the four-spin cumulant in the normalized tilt e^{hσ_aσ_b}. The derivative of a log moment generating function gives the cumulant with the product variable σ_aσ_b. Expanding that product cumulant with the two source positions kept separate gives one six-variable cumulant and the eight displayed products of a two-point function and a fourth cumulant. Odd singleton terms vanish at zero field. This yields F24 with coefficient one for each source choice and observation endpoint.

This identity also handles repeated source positions. For example, at a=b the left derivative vanishes because σ_a²=1, while the formally retained six-point and eight product terms cancel. No lower-order cumulant is substituted for the six-point one.

Fix ab|ij|kl. If the first selected observation endpoint p lies in one observation pair, the other source leg must be bounded against either endpoint q of the opposite pair. Each of the two standard four-point bounds has coefficient two. Their average therefore has coefficient one on each of the two products. The four possible first endpoints and two choices of first source leg produce sixteen terms.

An avoiding matching has exactly two source-to-observation edges. It appears once when its source-a edge is chosen first and once when its source-b edge is chosen first. No other choice gives that matching. Thus each of the eight avoiding matchings occurs exactly twice, proving F25.

The four-point minimum bound includes all repeated patterns. With multiplicities 4, 3+1, 2+2 and 2+1+1, the negative fourth cumulant is respectively 2, 2G_ab, 2G_ab² and 2G_abG_ac. The last minimum uses G_abG_ac≤G_bc from GKS; the other bounds are immediate. Hence none of the collision cases is excluded from F25.

Six formal copies of one symmetric spin have U6=16, while every matching product equals one. The right side is 2·8=16, so the constant two is optimal in the theorem's actual repeated-label class.

The statement concerns the eight matchings avoiding one specified reference matching. The separately reviewed forest theorem is stronger in its combinatorial quantifier: on a forest it permits an arbitrary family of eight distinct matchings. F25 does not claim that stronger general-graph quantifier. It also does not settle a coefficientwise inequality for every fixed total multigraph. The distinction is correctly retained.

## RG8. Current source frontier and attribution

The complete QL main, 290 LF, was freshly read, as were lines 1–85 of its 250-LF combined P26 review. Those selected lines contain all of its QL review and the source/role header; the remaining SG/RG/AN/IP review sections were not semantically read for this review. QL's clock-based sign R≤0 combines with the inherited 0≤P≤S and −R≤2S to give |L|≤2S, ||L||²≤2304A and V_m''''(0)≤2496A. The current manuscript correctly records those stronger existing initial constants.

The complete PT main, 278 LF, was also read. Its trace-dependent bound and its connected spectator example concern a specified intermediate single-leg majorant. In the example the actual R_+ is zero. Its signed flattening example concerns matrix positivity of a sixth-cumulant arrangement. Neither example refutes the actual matching bound or the initial tensor estimate. The PT review was not read here; no new PT review is counted.

The direct 9/4 proof keeps its own value as an explicit charged-replica averaging argument. The sharper constant-two composition uses CK and does not present its availability as a new proof of M4. Sylvester/SI owns the replica sign mechanism; CK owns the fourth comparison; TD owns the source decomposition and chain bounds; CH owns the derivative recursion; QL already composes the strongest initial constants. All roles in the frozen development record are consistent with the observed sequence.

The author's source ledger records full readings of ten source objects. This review does not inherit those counts automatically. Its precise complete, selected, retained and identity-only scopes are recorded separately. No claim is made that root opened the original Ginibre, Sylvester or Shlosman proof in this review. The self-contained finite mechanisms were checked directly from the supplied manuscripts.

## RG9. Critical passage, admissible strengths and the remaining obstacle

At fixed finite source and observation supports, all cumulants and tensor entries are finite moment polynomials or ratios with positive baseline variance. They pass from genuine finite free boxes to the prescribed critical free state.

The final admissible u remains fixed. Finite-box G is entrywise bounded by its limiting G, making M_box entrywise bounded by M. For a real vector v, vᵀM_box v≤|v|ᵀM|v|≤||v||². Each M_box is already a covariance matrix and therefore positive semidefinite. This supplies the actual operator bound without asserting positive semidefiniteness of M−M_box.

For any fixed nonnegative summable source, the source truncations converge uniformly in spin configurations with deterministic error bounded by the omitted ℓ1 tail. Variances, finite F values and all needed two-source cumulants therefore converge, with an eventual positive variance denominator. This restores the complete Gaussian source at each fixed real R before scale varies. No uniform source-tail rate or infinite-volume derivative of a changed Hamiltonian is needed.

The initial Gaussian derivative is justified directly by the fixed bounded source and finite observation vector. Uniform constants in its first few derivatives do not control the higher remainder. At positive time the actual allocation posterior is not the zero-field pair-ferromagnetic law to which F1 or F25 applies. The fourth hard-reveal coefficient also has the previously isolated Gram projection correction. Neither point has been resolved by this manuscript.

## RG10. Evidence and final decision

The complete main, author freeze, source manifest, development record and review request were read. All twenty bound author objects were checked against the freeze. Every one of the ten original source paths was freshly matched in the true tree at ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a, and its complete immutable API body was compared byte-for-byte with the packet copy.

The old current-coloring checkpoint, its complete 89-LF code, all 349 LF of the exact report, and its execution ledger were read. The older four-point status retains the earlier full reading. The code was read statically and was not run. Its single K3,3 total-current monomial execution remains author evidence only. The tree author's separate recovered execution history is not imported into this packet or counted as another general-graph verification.

**Root mathematical programs: zero. Checker replays: zero. Independent checker implementations: zero.** The work above is a direct full mathematical reconstruction, including both matching counts, the local trace, the actual clock normalization, source contraction and the derivative accounting. Identity scripts, copying and JSON parsing are administrative operations.

There is one complete nonauthor review of F1–F25 in this packet. No mathematical, source-attribution or scope correction is required. Keep all original frozen bytes and historical pending statements unchanged; later adoption should bind this separate review to the author object.

The original research conjunction remains open: this theorem does not establish a fixed positive critical non-Gaussian amplitude, a single fixed pure-power normalization giving the unique all-real-mesh field and all mixed Schwartz moments, the complete prescribed OS package or full admissible Möbius/SCT covariance.
