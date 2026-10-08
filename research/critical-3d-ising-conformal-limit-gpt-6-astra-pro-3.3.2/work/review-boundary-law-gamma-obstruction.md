# Complete non-author review of the boundary-law Gamma obstruction

Review date: 2026-10-08. Research batch 34, Ising 3.3.2. Reviewer: branch_energy_audit. I did not author BL. I authored SB and PA, previously contributed OL/WB, and separately reviewed BG. Those roles are disclosed; this is not a new independent review of those earlier contributions. Before receiving the full BL manuscripts I independently checked the author's reported two-source star/triangle values. That preparatory arithmetic did not substitute for the complete manuscript reads and reconstruction recorded here.

Verdict: PASS on both the notation-corrected final author manuscript and the complete final canonical manuscript. No mathematical correction is required. The two finite models have identical complete marked boundary spin laws but different original double-vacuum squared variance losses, including different source-weighted losses for a source positive on every marked vertex. The resulting obstruction has exactly the boundary-only representation scope stated in the manuscript.

## 1. Exact objects and actual source-reading scope

I freshly fetched and completely read all 147 lines of the corrected final author manuscript: Git blob a178f1f09254cda466d4e28820dfbb83ba3b6f79, 10,374 UTF-8 bytes / 147 LF, SHA-256 b573e12891b8536a5d8b90081900ba7371129403c8fe3ed03442f47952323982.

I separately fetched and completely read all 147 lines of the canonical work/boundary-law-gamma-obstruction.md: Git blob 3bd0471a46ccb252e8bc204d42078f05269c7007, 11,640 bytes / 147 LF, SHA-256 be89f657435387f54ad875446043afbbce20e9ea94756c032ce187fd2a1eb8de.

I fetched and completely read the binding ledger, Git blob 814f0315152f7a44106c2eba8abf40f44e66fc45, 15,478 bytes / 48 LF, SHA-256 6bd4585e801ceeb254d60b8c80fc63f0133ee0a7c7327447060e7c1300498e46. It includes the entire earlier 147-line author text as a JSON string. I read that embedded text and independently recomputed its identity: 10,361 bytes / 147 LF, SHA-256 b4b12bdec1eb47b3d3866f709a20bf88e9763387ed6d0ddba45314804c904e6d, computed Git blob 34d2aaaf25203f8c25c2d8d4973eff0ff18ce212. This is an identity of the actual embedded text, not a claim that I fetched that earlier draft as a separately stored Git object.

Every mathematical input needed for BL is supplied and proved in the manuscripts themselves. The published SM/PO/PA links establish notation and comparison context only. I retained a complete earlier SM read, a complete PO read during PA, and my PA authorship; I do not claim a new full audit of those linked publication versions in this review. Neither the BG theorem, switching, a clock inequality, SC, numerical screening, nor the newly mentioned even-current component result is used below. No external asymptotic result is required.

## 2. Definitions, source restrictions and physical laws

BL1--BL2 concern finite free zero-field Ising graphs with finite nonnegative pair couplings. The source is deterministic and nonnegative, and it is restricted, without renormalization, to each actual induced remainder. Gamma_z is the expectation of the squared variance loss; the square is explicitly inside the expectation brackets in both reviewed final manuscripts. Gamma_f is the original source-weighted sum of these expectations.

The sampling law consists of two independent actual sourceless integer currents on the given graph. Their law does not depend on the observer source f. The root component uses their entire positive union support and retains the root even when it is isolated. It is not an odd-edge component, an FK cluster, a finite-count approximation, an endpoint-source mixture or a collision-conditioned law.

The two examples use the same three distinct marked vertices B={a,b,z}. The star has one additional unobserved vertex c with source coefficient zero. The phrase positive boundary source does not assert a positive source at c. These conventions permit both f=delta_a+delta_b, for which the observer coefficient f_z is zero, and f'=delta_a+delta_b+delta_z, for which all three marked coefficients are positive.

## 3. Complete equality of the marked spin law

In the star, condition on sigma_c. Each leaf spin is independent of the other leaves conditional on sigma_c and has mean s sigma_c, with s=sqrt(2/3). Therefore every distinct marked pair has correlation s^2=2/3. This uses the actual star Gibbs law; integrating the center is used only to identify its boundary marginal, not to redefine induced remainders later.

For the triangle with edge tangent r=1/2, the zero-boundary high-temperature subgraphs are the empty edge set and the full three-edge cycle. Thus the spin partition function is 2^3(cosh J)^3(1+r^3). A two-point numerator has the direct edge and the complementary two-edge path, giving r+r^2 after the same common factors. Their ratio is (r+r^2)/(1+r^3)=2/3.

Global spin flip makes all one-spin and three-spin boundary moments zero in either model. For three binary coordinates the characters consisting of the constant, three single spins, three pair products and the triple product form the complete Fourier basis. The equal moments therefore give exactly
\[
\mu_B(\sigma)=\frac18\left[1+\frac23(\sigma_a\sigma_b+\sigma_a\sigma_z+\sigma_b\sigma_z)\right].
\]
For an aligned assignment the pair-product sum is 3, giving 3/8. For any of the other six assignments it is -1, giving 1/24. The probabilities are positive and sum to 2(3/8)+6(1/24)=1. This reconstructs BL3--BL6 as equality of the full joint law, not merely equality of pair correlations without additional justification.

## 4. Exact original-current component tables

On the star, the empty source boundary at each leaf forces its incident count to be even in each current. Conversely any three even counts satisfy all source constraints, including the center. Their weights factor, and the one-edge even sum is cosh J. Thus in each current an edge count is zero with probability sech J; for the union of two currents the occupation probability is 1-sech^2 J=s^2=2/3. Occupations on the three different edges are independent.

Expose zc first. If it is absent, the root component is {z}, with probability 1/3 regardless of ac and bc. If it is present, the other two independent occupations give respectively
\[
P(C_z=\{z,c\})=\frac23\left(\frac13\right)^2=\frac2{27},
\quad
P(C_z=\{z,c,a\})=P(C_z=\{z,c,b\})=\frac23\frac23\frac13=\frac4{27},
\]
and P(C_z=S)=(2/3)^3=8/27. Along with 1/3 these probabilities sum to one. This is the exhaustive BL7 table.

On the triangle, the parity constraints leave precisely two parity subgraphs: empty and the full cycle. Summing all even or all odd counts factors the one-current partition function as
(cosh J)^3[1+(tanh J)^3].
The empty parity has probability 1/(1+r^3)=8/9; the cycle parity has probability 1/9. The two currents' parity choices are independent.

If either parity is the cycle, every edge has a positive count in that current, so the union is connected. The probability of this case is 1-(8/9)^2=17/81. Conditional on both parities being empty, which has probability 64/81, all edge counts are independent even-count variables, and the union occupations are independent Bernoulli(r^2)=Bernoulli(1/4).

For the singleton {z}, only az and bz must be absent; ab can be occupied or absent. Its probability is (64/81)(3/4)^2=4/9. For the specified pair {z,a}, az must be occupied and both bz and ab absent, giving (64/81)(1/4)(3/4)^2=1/9; the pair {z,b} has the same probability. The remaining probability is 1/3 for the whole triangle. Alternatively, in the both-empty parity fiber at least two occupied edges occur with probability 3(1/4)^2(3/4)+(1/4)^3=10/64; adding its weighted contribution to 17/81 gives 1/3. This reconstructs every entry and the normalization of BL8.

These factorizations explicitly sum the complete unbounded integer-count law. Conditioning on parity is a finite exact decomposition used and then averaged out; no extra conditioning remains in Gamma. The singleton and pair events do not erroneously require internal edges outside the root component to vanish when those edges are irrelevant.

## 5. Two-source losses on the actual induced graphs

For f=delta_a+delta_b, the common full-graph variance is V=2+2(2/3)=10/3. The current component law is still the sourceless law reconstructed above.

In the star, deleting {z} leaves the original two-edge a-c-b path, so G(a,b)=s^2=2/3 and the remaining variance is 10/3. Deleting {z,c} leaves two isolated sources, with variance 2. Deleting either three-vertex rooted component leaves one source, with variance 1. Deleting the whole star gives zero. The five losses are therefore exactly
(0,4/3,7/3,7/3,10/3).

Averaging their squares with BL7 gives
\[
\Gamma_z^S(f)=\frac{32+392+800}{243}=\frac{136}{27}.
\]
The zero-loss singleton contributes zero but retains its full probability. This verifies BL9.

In the triangle, deleting {z} leaves the original edge ab with tangent r=1/2, giving variance 2+2r=3. It would be incorrect to carry the original boundary correlation 2/3 into this induced two-vertex graph. The pair components leave variance 1, and the full component leaves zero. The four losses are
(1/3,7/3,7/3,10/3).
Consequently
\[
\Gamma_z^T(f)=\frac{4+98+300}{81}=\frac{134}{27},
\]
which verifies BL10 and the strict difference 2/27.

The mean losses, directly from the same two tables, are both 16/9. Thus the distinction arises in the second moment of the actual losses, not in an unnoticed difference in the full-graph variance or its first clearing loss. This consistency check uses the explicit tables only; it introduces no switching premise.

## 6. Positive marked source and the weighted quantity

For f'=delta_a+delta_b+delta_z, the common full variance is 3+6(2/3)=7. Every rooted component contains z, so after its deletion the surviving source agrees exactly with the surviving a,b source in section 5. The induced-domain variances consequently stay the same, while every loss increases by the deterministic amount 7-10/3=11/3.

The star losses become (11/3,5,6,6,7), and the triangle losses become (4,6,6,7). Their squared averages are
\[
\Gamma_z^S(f')=\frac{121+50+288+392}{27}=\frac{851}{27},
\qquad
\Gamma_z^T(f')=\frac{64+72+147}{9}=\frac{283}{9}=\frac{849}{27}.
\]
These are exactly BL11. The rootwise difference remains 2/27; the equal first moments from section 5 also explain why adding the same deterministic loss leaves this difference unchanged.

Both complete graphs and f' are invariant under permutations of a,b,z. Hence all three marked-root Gamma values agree within each graph. The center's outer source weight is zero, so it contributes nothing to Gamma_f'. Multiplication by three gives
\[
\Gamma_{f'}(S)=\frac{851}{9},
\qquad
\Gamma_{f'}(T)=\frac{283}{3}=\frac{849}{9},
\qquad
\Gamma_{f'}(S)-\Gamma_{f'}(T)=\frac29.
\]
This proves BL12 without introducing a source at the hidden center. In particular, the weighted obstruction does not rely on a zero coefficient at any marked vertex.

## 7. Exact representation obstruction and limits

Fix any positive finite replica number m and any single graph-independent real-valued observable of the m boundary-spin configurations, with any dependence on the fixed common source coefficients and marked labels. Those configurations have the identical law mu_B tensor-power m in the star and triangle. The observable therefore has the same expectation in both. Because its state space is finite, no integrability or limit assumption is hidden in this argument.

The strict differences in BL9--BL12 contradict a universal identity equating such an expectation with Gamma_z or Gamma_f over the class in question. Independently, any deterministic functional receiving only the same complete boundary probability mass function must return the same value on the two models; it cannot produce their differing Gamma values. Thus the conclusion is stronger than the failure of one particular polynomial in pair correlations, but it has the manuscript's explicit information restriction.

The theorem does not exclude an observable supplied with internal graph or coupling parameters, a full-graph spin/clock representation, an observation of the hidden center, nonlocal current information, or inequalities rather than equality representations. The word fixed prevents changing the observable between the two models using unobserved graph data.

These models have different vertex sets and edge sets. Even after adding a zero-coupled isolated center to the triangle, one graph has positive star edges and the other positive triangle edges, so the coupling arrays are not ordered. No induced-domain inclusion with retained interactions identifies one construction with the other. Therefore the example neither proves nor refutes general Gamma domain monotonicity, a coupling derivative sign, the sign of averaged B, or the critical negative-part budget.

No asymptotic or infinite-volume limit occurs. Neither graph is asserted to be the fixed critical nearest-neighbor cubic model. The finite obstruction supplies no critical mass estimate, Binder bound or conformal-limit conclusion. The original target and the averaged-B critical budget remain open.

## 8. Exact final binding and earlier notation correction

I independently applied the three canonical replacements in the binding ledger to the fetched corrected author text. Each from-passage occurred exactly once, and the result was byte-for-byte the entire fetched canonical. Applying the inverse replacements in reverse order recovered the corrected author text byte-for-byte. They change provenance, context navigation and the historical manuscript-storage account; no proof text or displayed formula is changed between these two reviewed final objects.

The complete ordered lists of displayed blocks are identical: 12 displays. The complete ordered tag lists are also identical: BL1 through BL12. The full canonical reread found no additional mathematical claim beyond the corrected author manuscript.

Separately, I checked the embedded earlier author text and the single author_notation_revision. Its from-passage occurs once. Replacing it yields the corrected final raw text exactly, increases its length by 13 bytes, and leaves all other bytes unchanged; the inverse recovers the embedded earlier text exactly. Comparing the displays at that earlier step shows one changed block, BL2, and 11 unchanged blocks. The earlier placement of the square could be read as the square of the mean; the final placement explicitly means the expectation of the squared loss used in every derivation above. I do not call the older draft formula-identical to the corrected final raw.

All three fetched objects and the embedded historical text were independently hashed and byte/LF counted. No old frozen object was modified. The earlier text's no-write statement and the later canonical storage account describe different stages; this review does not silently rewrite either historical record.

The canonical source-index and review navigation links are not evidence that future metadata, report text, tree assembly, commits, ref updates or publication readbacks have already succeeded. Those operations are outside this mathematical and exact-binding review. The binding ledger's pending-review sentence records its earlier creation state; the complete final review is recorded here.

No numerical experiment was required or run for this review. The fractions were reconstructed analytically from the exact original-current component probabilities and induced-graph variances. This review used read-only repository operations and made no remote mutation. Final verdict remains PASS on both exact corrected final manuscripts, with no required mathematical or notation correction.
