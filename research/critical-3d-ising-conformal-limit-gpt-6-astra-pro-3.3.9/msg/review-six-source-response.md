# Independent review: all even source response on a unique cycle

Unit Ising 3.3.9. Batch 09. Reviewer multi_terminal. Date 2026-10-09 UTC.

**Decision: mathematical PASS in the stated finite structural scope. No revision requested.**

The reviewed complete manuscript is [six-source-response.md](../work/six-source-response.md), by cycle_scale:

- 26,023 bytes, 416 LF.
- SHA256: 6b0882b188b04de8363a0551e0a1031d29a34d1606cc251a3e367caaee0ffdf8.
- Git blob: 21eef4243721a455933591a0d37cbc00df896a25.

Those bytes were independently read in full, the main derivations reconstructed below, and the frozen identity checked. The author manuscript was not modified. The reviewer did not contribute to the source coefficient proofs SR-A, SR-B or SR-C.

**Authorship boundary.** Section 8 cites this reviewer's separate CCR10--CCR12 cactus-scale theorem. Its coefficient and pressure results do not depend on that theorem. This review checks the accuracy of that citation's stated scope; it is not counted as independent review of the reviewer's own CCR proof. Root separately performed and reported its complete nonauthor reconstruction and PASS, with that separate formal review gate retained.

## 1. Scope is preserved throughout

The graph is finite and simple, with free boundary, zero external field and finite nonnegative pair couplings. The source set \(A\) consists of distinct vertices but may contain either response endpoint. The designated edge \(e=uv\) has \(u\ne v\); a prospective edge has coefficient zero in the same legitimate pair direction.

The proved topology is that removing \(e\) leaves at most one simple \(u\)-to-\(v\) path. The rest of the graph may contain arbitrarily complicated finite blocks attached to that path through single vertices. It is not required that the whole graph be a cactus. A fixed ambient graph satisfying the condition continues to satisfy it at all intermediate coefficient choices. This is the correct hypothesis for the later coupling integration.

The theorem settles every even degree in that topology. It does not claim general six-source EF13 on a graph with multiple preexisting endpoint routes, nor infer all even degrees from a sixth-order check.

## 2. The common edge-removal factor is exact

Let \(a=G_A^0\), \(b=G_{A\triangle\{u,v\}}^0\), and \(g=G_{uv}^0\) in the graph with coefficient \(J_e=0\). For \(t=\tanh J_e\),
\[
 G_A^t=\frac{a+tb}{1+tg}.
\]
Differentiation gives
\[
 \partial_{J_e}G_A^t
 =(1-t^2)\frac{b-ga}{(1+tg)^2}
 =\frac{1-t^2}{(1+tg)^2}C_{e,0}(A).
\]
This is the same factor for every \(A\), including endpoint overlaps, and is positive at every finite coupling. No denominator vanishes because \(g\ge0\) and \(0\le t<1\). It also holds at \(t=0\), or when some correlation is zero.

If an inequality uses only some specified actual source pairs at \(t=0\), multiply by this common factor. Each resulting pair covariance is precisely its covariance at \(t\). Each remaining even moment can then be increased from \(G^0\) to \(G^t\) by GKS; every pair covariance multiplying it is nonnegative. Thus SR6 transfers without a factor depending on the source degree or a division by a source moment. This reduction does not change a multiply connected deleted graph into a bridge.

## 3. The block pairing bound keeps the source normalizers

For an odd \(D\) in a zero-field block with distinguished port \(p\), the asserted inequality is
\[
 G(D\triangle\{p\})
 \le\sum_{a\in D}G(pa)G(D\setminus\{a\}).
\]
When \(p\in D\), the \(a=p\) summand is exactly the left side, since \(G(pp)=1\).

Otherwise put \(S=D\cup\{p\}\). Let \(Z(T)\) denote the unnormalized current partition with boundary \(T\), and \(Z_0=Z(\varnothing)>0\). For two currents with boundaries \(S,\varnothing\), every component of their combined positive support contains an even number of \(S\)-marks. The component containing \(p\) therefore contains at least one \(a\in D\). The exact two-current switching identity is
\[
 Z(S)Z_0\,{\mathbb P}^{S,\varnothing}(p\leftrightarrow a)
 =Z(pa)Z(D\setminus\{a\}).
\]
Indeed switching along a \(p\)-to-\(a\) path changes the split source boundaries to \(pa,S\setminus\{p,a\}\); in that split, the two endpoints of the \(pa\) current are necessarily connected in its support. Divide by \(Z_0^2\) and sum the union bound over \(a\) to obtain SR7--SR8 with precisely the manuscript's normalization. If \(Z(S)=0\), the desired bound follows directly from a zero left side and nonnegative right side.

The right-hand two-point factors are raw moments in a free zero-field block. No positive-field connected-pair inequality is used at this step.

## 4. Unique-path geometry and the true conditional block law

If the deleted graph has a unique simple endpoint path \(P=(p_0,\ldots,p_m)\), each edge of \(P\) is a bridge there: any alternative route across that edge would give a second endpoint path. Removing all \(P\) edges produces disjoint blocks \(B_k\), one containing each \(p_k\), with no other edges between them. Internal cycles remain entirely inside these blocks.

For a spin product \(\sigma_D\) in one such free block,
\[
 E(\sigma_D\mid\sigma_{p_k}=s)
 =E[\sigma_D(1+s\sigma_{p_k})]
 =q_k(D)s^{|D|\bmod2}.
\]
The first equality uses \(P(\sigma_{p_k}=s)=1/2\), and global spin flip selects exactly the term specified in SR12. In particular the amplitude is nonnegative by GKS, even when \(D\) contains the port. Conditioning never divides by that amplitude.

The block partition for fixed port sign is constant in that sign. Integrating the block interiors therefore leaves the actual free path law on the ports, with the original edge transmissions. For source blocks \(A_k\), the full source product projects to
\(\prod_k q_k\) times the port product with odd source counts. Its covariance with \(\sigma_u\sigma_v\) has the same factor, proving both identities in SR14. These are exact zero-field marginal identities, not a replacement of a pinned law by a free law.

If an external independent component carries an odd number of source marks, both terms of the left covariance vanish there. Otherwise its even moment is a common nonnegative factor in every pair term retained within the endpoint component. Thus the manuscript handles all disconnected cases without assuming these factors are positive.

## 5. Path algebra and the two extreme odd blocks

On a zero-field path, the even source set \(S\) has one parity edge set \(F_S\), and its moment is \(t_{F_S}\). Toggling the two endpoints of the full path changes that set to \(P\setminus F_S\). Direct subtraction therefore gives
\[
 C_{e,0}^{\rm path}(S)
 =t_{P\setminus F_S}(1-t_{F_S}^2).
\]
For a segment \(Q\) containing \(F_S\), the pair covariance for its endpoints times the toggled source moment is exactly
\[
 t_{P\setminus Q}(1-t_Q^2)t_{F_S\triangle Q}
 =t_{P\setminus F_S}(1-t_Q^2)
 \ge t_{P\setminus F_S}(1-t_{F_S}^2).
\]
The equalities are products of disjoint edge sets and hold when transmissions vanish. The inequality uses only \(F_S\subset Q\) and transmissions in \([0,1]\).

When \(S\) is nonempty, its even cardinality makes its leftmost and rightmost vertices distinct. Their segment contains the whole parity set \(F_S\). For each actual source in the left extreme odd block and each in the right one, the corresponding pair term factors as in SR15. Summation within each block produces exactly the two block pairing sums, each at least its conditional amplitude by SR7. The other block amplitudes are common and nonnegative. The path comparison then proves SR-A. If \(S\) is empty, the left covariance is zero and needs no pairing.

In the no-path case, at zero edge coefficient the endpoints lie in independent components. Only odd source counts on both sides can produce a nonzero covariance. The cross-pair sum factors into the two SR7 sums. This reproduces the established bridge theorem and extends by the common edge factor. There is no unpaid cyclic case at this boundary.

## 6. A source at \(u\) need not survive parity projection

This is the important distinction in SR-B. The actual source \(u=p_0\) may lie in a block with an even number of sources, so one cannot assume \(p_0\in S\). The manuscript instead proves
\[
 q_0(A_0\setminus\{u\})=q_0(A_0).
\]
I checked both cases separately:

- If \(|A_0|\) is odd, both are \(G_{B_0}(A_0\setminus\{u\})\).
- If \(|A_0|\) is even, both are \(G_{B_0}(A_0)\).

For nonempty even \(S\), its rightmost point \(p_r\) has \(r\ge1\). The segment from \(p_0\) to \(p_r\) contains \(F_S\), regardless of whether \(p_0\) belongs to \(S\). Removing the actual pair \(u,a\), \(a\in A_r\), changes the projected set to
\(S\triangle\{p_0,p_r\}\). It is a symmetric difference, not invariably set deletion.

The pair itself has amplitude one at the \(u\) block and amplitude \(G_{B_r}(p_ra)\) at the other chosen block. The remaining source product has the unchanged \(q_0\), by the identity just checked. Consequently SR18 has exactly the stated product over all \(k\ne r\); no \(q_0\) factor is lost or squared. Apply the last block's SR7 sum and the path segment inequality to finish SR16.

For a bridge with \(u\) a source, the \(a=u\) term in the left block's pairing inequality is already equality, so only the opposite block sources need be summed. The proof therefore covers both endpoint-in-source possibilities, including the arbitrary-graph already-known case \(u,v\in A\), without depending on that older case as a missing step.

## 7. The tree corollary really uses one actual pair

Let \(F\) be the parity edge set of the actual source \(A\) in the deleted tree, \(P\) the endpoint path, and \(T=F\cap P\). If \(T\) is empty, the left covariance is zero. Otherwise the first and last edges of \(T\) determine its extreme positions along \(P\).

At the left endpoint of the first such edge, remove that edge from the parity forest \(F\). The resulting component at that endpoint contains an odd number of actual \(A\)-marks, by the parity boundary rule. Because no earlier \(P\) edge lies in \(F\), and because an off-path tree route cannot return to another vertex of \(P\), that component can reach an actual mark \(i\) using only \(F\)-edges off \(P\). The same construction at the rightmost edge gives a distinct mark \(j\). Their path \(Q\) satisfies
\[
 Q\setminus P\subset F,\qquad T\subset Q\cap P.
\]
If \(u\) is a source, replacing the left mark by \(u\) preserves both inclusions and still gives a distinct pair.

To check SR21 without implicit cancellation, inspect edges in the product
\(C_{e,0}(ij)G_{A\setminus\{i,j\}}\). Off \(P\), the condition \(Q\setminus P\subset F\) leaves exactly one copy of each edge of \(F\setminus P\). On \(P\), the condition \(F\cap P\subset Q\) leaves exactly one copy of each edge of \(P\setminus F\) and none from \(F\cap P\). The sole remaining scalar is \(1-t_{Q\cap P}^2\), at least \(1-t_T^2\). This proves the displayed exact product and the single-pair lower bound, including zero transmissions. Positive \(J_e\) is again paid by the common edge factor.

## 8. Full field denominator and actual pressure integration

For arbitrary finite nonnegative fields on \(Q\), expanding
\(e^{h_i\sigma_i}=\cosh h_i(1+\tanh h_i\,\sigma_i)\) gives the exact common denominator
\[
 Z_Q^*=\sum_{A\subset Q,\ |A|\ {\rm even}}r_A G_A\ge1.
\]
The difference between the actual-field edge expectation and its zero-field value is
\(\sum_A r_AC_e(A)/Z_Q^*\). Every even coefficient is controlled by SR-A, including those of degree higher than six.

After choosing the unordered source pair, its remaining even set ranges over \(Q\setminus\{i,j\}\). Thus the regrouped numerator is at most
\[
 \sum_{i<j}r_ir_jC_e(ij)Z_{Q\setminus\{i,j\}}^*
 \le Z_Q^*\sum_{i<j}r_ir_jC_e(ij).
\]
The last inequality uses inclusion of nonnegative terms in the **same full** denominator. The factors \(\prod_i\cosh h_i\) cancel exactly. This proves SR23 at all finite nonnegative fields, not just through a Taylor order.

For \(h w\), \(w\ge0\), global spin flip reduces negative \(h\) to positive \(h\), and
\[
 \partial_{J_e}V_0(M_w)=2\sum_{i<j}w_iw_jC_e(ij).
\]
Diagonal spin squares have no response. The inequality
\(|\tanh(hw_i)|\le |h|w_i\) therefore gives precisely the factor \(h^2/2\) in SR24.

For ordered coupling fields on a fixed ambient graph, a coordinatewise nondecreasing path changes only the edges whose endpoint coefficients differ. Each of these has the structural property by hypothesis, at every intermediate law. The field vector is held fixed. Integrating
\[
 \partial_{J_e}p_J(\boldsymbol h)
 =\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}
       -\langle\sigma_u\sigma_v\rangle_0
\]
and the identical coupling derivatives of the zero-field \(G_{ij}\) proves SR25--SR26. Arbitrary fixed complicated blocks are allowed. The result is an actual pressure comparison. The author correctly does not differentiate this pressure inequality in \(h\) to infer a magnetization or susceptibility order.

## 9. Open-case, source and scale boundaries

The pin identities SR27--SR28 were checked directly by spin-flip conditioning: for \(B=A\setminus\{u\}\), \(u\in A\), \(v\notin A\), the even product expectation is unchanged by pinning \(u\), while odd expectations acquire that \(u\) factor. This gives the displayed connected covariance under positive induced fields exactly.

The candidate SR29 is stronger than what follows from the raw block pairing bound. GHS alone is not used to extract coefficients of a ratio, and the general three-current ghost-avoidance step is explicitly left unproved. The distinctions between a failure of SR29, a failure of EF13, and a failure of the actual-field ratio bound are correct.

I read the complete predecessor six-source-coefficient.md and the complete edge-field.md. Their endpoint-overlap and bridge results, the all-even sufficient condition EF13, the original five-field-site restriction and the normalization conventions agree with this manuscript. I also read gaussian-response-source.md, completing an initially shortened combined return with a separate read of its opening 94 lines. Its Newman normalization obstruction is consistent with Section 7: raw pair factors and an unnormalized remainder derivative do not justify the connected coefficient claim. I did not separately reread Newman's original PDF in this review and do not count the author's source audit as a fresh primary-proof audit by this reviewer. No Newman theorem is needed for SR-A--SR-C or SR23--SR26.

The cactus statements quoted in Section 8 match CCR10--CCR12 exactly: all retained coefficients in \([0,\beta_c]\), arbitrary finite cactus block structure, \(\rho=\tanh(2\beta_c)\), all-vertex row at most \(e^{12\beta_c}\), nonnegative source restriction bounded by fixed \(f(x/N)\), all sufficiently large real \(N\), and normalization by the original \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\). The convergence is of the comparison graph's variance and raw fourth certificate in the original scale. No bound on the original fourth deficit or construction of its conformal limit is inferred. The separate nonauthor gate for CCR is stated at the top of this review.

## 10. Static diagnostic audit; no repeated run

The new probe and its output were read in full and their identities checked:

- tools/six-source-response-probe.py: 3,404 bytes, 75 LF; SHA256 bc7d565a70ecd301161480f6156f3924baaf6beb1ca950f45686c0543f63cedd; blob b683b24386830b3e22fa99d63ada59f23dd4d08d.
- output/six-source-response-probe.json: 406 bytes, 23 LF; SHA256 c8eea5d63c2753b6002e022039806cefccf7d96c49ca3058abe36a0420d68dae; blob b28d599f1790195c22caa179accbc57bb19e76b7.

The source mask 63 is \(\{0,\ldots,5\}\), the edge mask 65 is \(\{0,6\}\), and the edge is excluded from every sampled bond list. The script therefore tests exactly one endpoint overlapping a six-source set in seven visible spins. It compares both the fifteen-pair full EF13 sum and the five pairs containing source 0.

With spins \((-1)^{\text{bit}}\), the stored sign array is their actual pair product. Every retained transmission has numerator in \(\{1,\ldots,99\}\) and denominator 100, so each factor \(100+a\sigma_i\sigma_j\) is strictly positive and represents a finite ferromagnetic coupling. The Walsh transform computes every unnormalized spin moment \(N_A\) in integers. The left covariance times \(Z^3\) is
\[
 (N_{A\triangle e}Z-N_A N_e)Z,
\]
while the corresponding right pair term is
\[
 (N_{\{i,j\}\triangle e}Z-N_{ij}N_e)\,
 N_{A\setminus\{i,j\}}.
\]
These are exactly the implemented expressions. No normalization by the number of configurations is missing: it cancels in every moment ratio.

The retained output reports 1,600 completed trials for seed 3399006, and no violation of either candidate. Its fields agree with the script. This static audit checks the diagnostic's intended quantity and scope; it does not independently reproduce the experiment, turn its negative search into a theorem, or verify every sampled trial without running it. Neither this probe nor the old 3,500-case probe was rerun.

## Decision

The finite coefficient proofs and their full-field pressure consequence are complete in the displayed unique-cycle structural class. Endpoint overlaps, disconnected components, zero couplings, zero block amplitudes, the common added-edge normalizer and the full field denominator are all retained. The remaining general multiple-cycle and positive-field connected-pair problems are not silently assumed.

The proof is suitable for adoption at its frozen identity after this review is recorded alongside root's separate CCR review for the cited scale paragraph. It gives a new exact finite response class and a clear next topology to investigate. It does not establish an original critical positive amplitude, a normalized first-zero bound, a full real-mesh field limit, OS completion, or conformal covariance.
