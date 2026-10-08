# Independent review of homogeneous physical color transport

Research date: 2026-10-08. This review reads the complete frozen source [homogeneous-physical-color-transport.md](homogeneous-physical-color-transport.md), equations (1)--(17), with SHA-256 71ab03fc6896843c7c430f4df7f302d5890de90cfea5ca5a3599d2be5c03f428.

**Verdict: PASS.** The finite joint-law construction, majority-root cost, annealed reduction, physical entropy bound, canonical passage, homogeneous two-point telescope, and finite-source consequence are valid as stated. No mathematical correction is required.

## Review provenance and boundary

This reviewer had no prior participation in the majority-root proof, its cross-layer reduction, or its homogeneous cross-pair telescope. The first examination of this proof was the complete saved manuscript after the stated freeze. The reviewer's authorship of the separate Hilbert endpoint-interface note is a different task and did not contribute to this proof.

The allocation FKG, finite FK domain monotonicity, physical finite-energy, canonical local-stability, and bulk infrared estimates are used at their accepted interfaces. Their old proofs and scans were not rerun. The cited earlier allocation and physical-slice papers were not reopened or re-audited. The new source's applications of those interfaces and every displayed new calculation were reconstructed directly.

## Exact finite joint law

Equations (1)--(2) use identical ferromagnetic horizontal couplings in the two layers and arbitrary real rung fields. Conditional on the allocation, the two nonzero colors have independent free Ising laws at couplings \(2J\). The corresponding FK parameter \(1-e^{-4J}\) is correct.

Extending the smaller induced graph by isolated vertices does not change its old-edge FK law: the new isolated-vertex factors cancel in normalization. Domain monotonicity can therefore be applied on a common finite vertex set with zero parameters on omitted edges. Under the resulting coupling, each old cluster lies in a unique enlarged cluster.

Conditional on both FK configurations, the lower cluster roots are independent fair signs. Simultaneous reversal of the roots in a fixed upper cluster reverses the nonzero weighted majority. Independent fair tie-breaking gives a fair upper root in the zero case as well. Different upper clusters depend on disjoint collections of lower roots and independent tie coins, so their upper roots are independent conditional on both configurations. Consequently each FK-spin marginal is the exact normalized free Ising law.

This conditional statement also addresses the full endpoint law after allocation coupling. The two color couplings are independent conditional on the ordered allocations. At endpoint zero, both of their marginal kernels depend only on its allocation \(A\); at endpoint one, both depend only on its allocation \(B\). Averaging the ordered allocation coupling therefore preserves the required product of the two conditional color laws at each endpoint. No unintended common-root correlation is introduced.

## Physical majority cost

At a common-allocation vertex, disagreement of its single active color changes both physical spins. Thus the physical cost in an upper cluster is exactly the total observed old weight minus the signed weighted sum aligned with the chosen upper root. This proves the equality in (4), including the factor associated with two physical spins.

Averaging first over a largest-weight root gives the first inequality in (4). The second inequality uses that the observed weights are nonnegative integers: when the largest weight is nonzero, it is at least one, so its products with all remaining weights already dominate their sum. This would require adjustment for arbitrary small real weights, but the source uses physical Hamming counts throughout.

The final pair sum counts each unordered observed old pair once precisely when it is connected in the upper FK configuration but disconnected in the lower one. Monotonicity makes this the difference of the two connection probabilities. The FK-spin correspondence then proves (5) with the exact free color correlations and no missing factor of two.

At a vertex whose allocation changes, the two physical spin products have opposite signs. Exactly one of the two individual physical spins must differ, independently of their chosen orientations. This proves (6), and combining the three disjoint site classes gives (7).

## Annealed endpoint reduction

The mixed color products have zero expectation conditional on the allocation, by the independent color spin-flip symmetries. Therefore \(M_i=S_i-T_i\) and the symmetry in its two arguments in (8) are correct.

The allocation integrand for \(S_i(a,b)\) is increasing under inclusion, including the indicator that both labels belong to the plus domain. The integrand for \(T_i(a,b)\) is decreasing. On the common old domain, the pair increment in (7) equals the corresponding full integrand increment; elsewhere it omits only nonnegative terms. Averaging therefore gives the stated off-diagonal increment of \(M\), entry by entry.

The allocation-change probability at one site is half the change of its allocation mean, and that mean is \(M_i(a,a)\). Thus the diagonal cost is one half of the diagonal increment. Symmetry of \(M\) turns the unordered off-diagonal sum together with this diagonal term into one half of the complete ordered sum. This verifies both the coefficient in (3) and entrywise nonnegativity of its right side.

## Physical entropy constant and canonical passage

For the actual folded cubic geometry, each physical spin has degree at most six and every incident physical coupling has magnitude at most \(\beta\). The single-spin exponent change is therefore bounded by \(12\beta\). Pairing full configurations with the same unobserved spins passes this odds bound through an arbitrary marginalization, so each observed log probability is \(12\beta\)-Lipschitz in physical Hamming distance.

The difference of the two observed log probabilities is consequently \(24\beta\)-Lipschitz. Its expectation difference under the two endpoint laws is precisely the Jeffreys divergence. Applying this to any coupling and then (3) gives the coefficient \(12\beta\) in (9). Applying Jensen to affinity in each entropy orientation gives the lower bound \(e^{-J/4}\), and hence the coefficient \(3\beta\) in (10).

The canonical passage fixes the finite observed set before exhausting symmetric free folded boxes. The accepted local convergence applies to both actual signed coupling fields. The right side contains only finitely many local correlations. Physical finite energy keeps every limiting observed atom positive, which justifies convergence of both finite entropy sums. Alternatively, the finite observed couplings have convergent subsequences on their finite state space. No conditional infinite-volume allocation or free-color specification is being assumed.

## Homogeneous geometry and both transverse tails

The fold in (11) is the actual coordinate fold through \(y=1/2\), without a gauge transformation. The open layers contain only positive bonds, and the original signed bonds are exactly the boundary rungs. At a boundary folded vertex, five same-layer neighbors plus its rung account for the physical degree bound used above.

Changing the entire selected row from negative to positive moves the step by one unit. The identity \(h^1_{r,x,z}=h^0_{r,x-1,z}\) in (12) and its pointwise order are correct. Canonical translation covariance gives the finite difference in (13), and the preceding entrywise monotonicity supplies its sign.

For the first transverse limit, translating both observed sites toward \(x=-\infty\) makes the local rung field uniformly positive. The limiting signed field is the homogeneous ferromagnet. For the other limit, the local rung field is uniformly negative; reversing the entire upper physical half gauges that limiting field to the positive one and changes the sign of exactly one factor in the cross-layer observable. Local stability therefore gives the two displayed limits with signs \(+\) and \(-\).

The physical displacement between the two observed sites is \((d,r+r'+1,0)\). Summing the nonnegative differences in (13) thus gives exactly \(2G_c(d,r+r'+1,0)\) in (14). This includes diagonal folded labels. The translation argument is applied only to the canonical infinite state, as required.

## Physical strip and finite-source consequence

For fixed depths and displacement \(d=x'-x\), the allowed finite \(x\)-sum in the strip is a sub-sum of the nonnegative series (14). Reindexing the complete ordered pair sum therefore gives (15) with coefficient \(24\beta\). Every physical spin in the observed rectangle is retained, and its orientation has not been quotiented out.

For \(d=0\), the physical displacement still has length at least one. For nonzero \(d\), its length is at least \(|d|\). The infrared bound consequently gives one diagonal term and twice the harmonic sum over \(1\le |d|\le2L\), proving (16), also when \(L=0\). The claimed logarithmic growth concerns \(L\to\infty\) at fixed finite depth range.

Every profile in (17) lies pointwise between the two homogeneous rung fields. The same allocation-color monotonicity applies without any reflection or translation assumption on that profile. Its cross-layer increments are therefore dominated entry by entry by those of the homogeneous endpoint, which proves (17) and the uniform finite-segment consequence.

Under the displayed fold, the finite source is exactly the specified physical rung product at \((1,0,z)\)--\((1,1,z)\), with coefficient \(2\beta\theta\). It is a bounded finite Gibbs tilt of the prescribed straight-twist law. Its support may grow while the strip estimate remains uniform. At unit amplitude, canonical local stability identifies the limiting coupling field with the homogeneous shifted endpoint, without introducing an infinite full-state likelihood.

## Scope and artifact check

The result supplies finite observed physical-strip entropy bounds for the actual homogeneous endpoints and their dominated finite-source profiles. The double depth sum remains present. The bound still grows logarithmically in the transverse window, so it gives no uniform entropy estimate for the infinite strip or complete plane. A physical entropy chain through already pinned spins is not justified by the free-root construction, and the source correctly leaves that step unavailable.

The source hash matches the freeze. Its displayed equation tags are exactly (1)--(17), both local source links resolve, and it has no trailing whitespace. This review writes only the new review file. It changes no author source, canonical theorem, navigation file, old verification, numerical scan, or commit.

## Canonical transfer and historical pointer audit

Research date: 2026-10-08. **PASS.** The primary proof reviewer read the complete actual [canonical theorem](../work/homogeneous-physical-color-transport.md), including all 17 equations and the complete proof, and compared it with the current reviewed message source. The canonical file has 14,491 bytes and SHA-256 637fdf830b0a674c5467eaad392fd865c7332a9cf8899f726dd60d17caaf402c.

The exact complete source-to-canonical comparison has only the declared relocation and provenance differences: the two earlier work links become sibling links, the two review links acquire the message-directory prefix, and the final paragraph links the canonical proof back to its reviewed message source. Every equation, hypothesis, coupling construction, constant, limiting argument, and scope statement in the mathematical proof is unchanged. All five canonical local links resolve. The separate full reading confirms the exact endpoint color laws, physical-spin cost, entropy coefficient, canonical passage, both transverse tail limits, and uniform finite-source consequence at their already reviewed scope.

The complete current Git diff of [physical-slice-response.md](../work/physical-slice-response.md) and [boundary-step-response.md](../work/boundary-step-response.md) was also read. Each file has exactly one added three-sentence pointer and no alteration of its earlier proof. Both pointers correctly describe the new majority-root physical-spin result as a bound on the sum of the two relative entropies for the homogeneous unit shift, of order \(O_{\beta,K,R}(\log(L+1))\) on a fixed-depth slice strip. Both retain uniformity in finite segment length and amplitude \(0\le\theta\le1\). Both explicitly leave a uniform entropy bound on the infinite strip and complete physical plane open. Neither pointer promotes the result to an unproved full-plane or conditioned-column estimate.

This addendum is appended to the existing independent review. Its original first 10,849 bytes, with SHA-256 3cf52f5e3ca9fb5162c469a723e7c388d40cd737e27b4aff688a2fb5ae2ea329, are preserved exactly. The entire separate second review, 12,808 bytes with SHA-256 4f8c6a9fa090ae003d155ba7bcc4ad15f8537826382c3305f39b75ba2d1910ff, is untouched. No author source, canonical theorem, historical pointer, navigation file, peer file, or commit was changed by this audit; no old proof or numerical scan was rerun.
