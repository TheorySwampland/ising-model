# Independent complete review of actual minimum-matching decay

Unit **Ising 3.3.10**. Reviewer: /root in this unit. Date: 2026-10-12 UTC.

**Verdict: scoped PASS, with no REQUEST CHANGES / mathematical R1.** The exact reviewed [MCD manuscript](../work/matching-certificate-decay.md) is **22,511 UTF-8 bytes / 288 LF**, Git blob **b0f6b97ae9723bcc3c5920208a81fdf66f039a2d**, SHA256 **c1eab1bd170b5d523b756ba533dfbb5225ddb454ac7541fe0630e50ef94383bc**. The whole mathematical object was actually read, LF1–145 and LF146–288, covering all eight sections and MCD1–27. Its scratch, initial-freeze and repository-main copies have the same bytes.

The result is an upper bound on the actual original-vacuum / fresh-deleted-FK **minimum-matching lower certificate**. It is not an upper bound on the true covariance loss. Its fixed-source exhaustion conclusion and conditional Gaussian example are correctly restricted. The required positive correlated-obstacle response and original non-Gaussian conformal-limit problem remain OPEN.

## 1. Independence and exact direct-source scope

The formation author is /root/native_response_continuation. This reviewer requested examination of the actual certificate, received developing statements and proof outlines, and listed issues to check; it did not supply the mixed-plaquette counting proof, cycle-orbit factorization, isolation argument, matching estimate, candidate text or a development repair. This is a noncontributor review, not a blinded review. The reviewer's earlier contribution to OP and IID does not make it an author of this new proof: neither is a mathematical premise of MCD. The MCD author supplies no independent vote. Only this complete review is counted for MCD.

The direct PM source is [peer 3.3.8 PM36][PM], fixed at `ac74e3002f425b522a0f48041e188390f34f3bf0`: **19,878 bytes / 524 LF**, blob **4e3f9737daefded8f2596191bc3c884f931dbda1**, SHA256 **8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389**. This same reviewer previously actually read all 524 LF while reconstructing OP's finite theorem and fixed-finite-deletion passage. In the present MCD review it re-fetched the immutable GitHub source, checked its blob, and compared the complete returned text with that previously read local copy, byte for byte. This is renewed identity verification, not a claim of another new full PM read.

The adopted PM items are its complete odd-cluster minimum, the exact original-vacuum / fresh-FK product expectation, its one-sided response comparison and the fixed-finite-K summable-source law. The author also reconstructed the finite vacuum marginal directly in MCD24. PM's history application, its HC/SP/MH ancestors and separate review are not adopted or newly audited here. No theorem is accepted because of a unit number, author identity, publication status or another PASS label. GKS/free exhaustion and the finite FK conditional-edge formula remain explicit standard background; the new geometric and probabilistic estimates are checked below.

## 2. Exact law, retained source and the comparison direction

For fixed finite O, K(O) consists of **all** original NN bonds incident to O. H retains the original induced graph on its complement and represents each removed vertex as isolated. The observable uses z=w1_(O-complement), so those isolated deleted spins have zero source mass. The nonnegative summable source may itself be zero; the upper estimate then vanishes without division. Otherwise its total mass W is finite and bounds every realized sum of odd-cluster masses.

The auxiliary vacuum is the original full-graph sourceless high-temperature **edge-bit** law with finite weights t^|eta|, t=tanh(beta). It is not a source-marked current and is not a vacuum on H. The fresh FK configuration is independently sampled on H with q=2 and p=1-exp(-2 beta). Each law is normalized before taking their product. Source weights change only the cluster-mass observable, not either law.

A=partial(eta intersect K) is a finite even set. The number N of A-odd clusters is finite and even, including when an infinite FK cluster exists. All such clusters, including zero-mass ones, participate in the minimum. PM's retained-source comparison gives exactly
\[
 0\le\mathcal C(O;w)\le V_E(z)-V_H(z)\le V_E(w).
\]
The last inequality uses the nonnegative pair correlations, z<=w and V_H(z)>=0. Thus MCD5's direction is correct. A small upper bound on its left-hand side provides no upper bound on the middle response. The manuscript never reverses that implication.

## 3. Mixed-plaquette supply for every finite deletion geometry

For a finite nonempty B, each nonempty coordinate line contributes at least two boundary edges in its direction. This gives the first inequality in MCD7. The projection estimate is also fully justified: if a_xy, b_xz, c_yz are the three projection indicators, then
\[
 |B|\le\sum_{x,y}a_{xy}\sum_z b_{xz}c_{yz}
 \le\|a\|_2\left[\sum_{x,y}\left(\sum_zb_{xz}c_{yz}\right)^2\right]^{1/2}
 \le\|a\|_2\|b\|_2\|c\|_2.
\]
The final bound is Cauchy--Schwarz in z followed by factorization of the x,y sums. Squaring and applying arithmetic--geometric mean yields |boundary B|>=6|B|^(2/3). No regularity or connectedness of B is needed.

Take B=O union (O-e_1). Its indicator k(x) is exactly the membership in K(O) of the edge from x to x+e_1. A transverse difference k(x)!=k(x+e_j), j=2 or 3, puts an H-edge and a K-edge on the same corresponding plaquette, proving MCD9.

For the longitudinal difference, the two plaquettes P_12(x) and P_12(x+e_1) share a second-direction edge. If neither is mixed, each has a constant K/H membership, and the shared edge forces their constants to agree. Their two first-direction anchor edges must then agree as well. The contrapositive is precisely MCD10. Summing its two indicators counts each mixed P_12 at most twice; adding the transverse bounds gives
\[
 6|O|^{2/3}\le |\partial_E B|
 \le3M_{12}+M_{13}\le3M(O).
\]
This proves the displayed constant M(O)>=2|O|^(2/3), including disconnected, dense, thin or translated O. M(O) is finite because K(O) is finite.

In a mixed plaquette, traverse its cycle and find a transition between its K and H edge memberships. At the common vertex exactly one of the two cycle edges lies in K. Its incident H-edge proves that this vertex survives. Toggling that cycle therefore flips the parity of A at a retained marker, as required by MCD11.

The separation selection in MCD12 has a dimension-only constant: every plaquette has four vertices and bounded diameter, and only finitely many of the three oriented unit plaquettes can have a vertex within infinity-distance two of it. Greedily deleting this uniformly bounded conflict neighborhood produces at least a fixed fraction of all mixed plaquettes. Distances at least three make the selected cycles vertex-disjoint and their marker incident-edge sets disjoint. The proof does not assert that all original mixed plaquettes were disjoint.

## 4. Conditional product of actual vacuum cycle toggles

All selected local objects can be placed in the interior of one finite free box. Symmetric difference with any selected four-cycle preserves even parity at every vertex. Because the cycles have disjoint edge supports, their toggle group acts freely: its 2^m choices yield different edge-bit sets in each orbit. Choosing one representative is a way to enumerate a finite orbit, not a change of prior.

Within an orbit, the exact weight is the factor in MCD14. The outside-cycle factor is constant and each cycle contributes independently either t^k or t^(4-k). Normalizing the product gives independent bits **conditional on the orbit**. For k=0,1,2,3,4, both normalized alternatives have probability at least t^4/(1+t^4). Since 0<t<1 at each fixed beta>0, this is a strictly positive constant uniform over deletion set, box and orbit. It need not remain positive as beta tends to zero.

The retained marker parity is flipped by its own bit and by no other selected bit. Therefore the marker oddness indicators are conditionally independent with parameters in [a_beta,1-a_beta], irrespective of their base parities in the orbit representative.

The deleted-vertex check MCD16 is essential and correct: all edges incident to a removed vertex belong to K, and the original vacuum has even full degree there. Consequently such an isolated deleted vertex has A-parity zero. The proof does not count those vertices as odd zero-mass clusters. Its supply comes from surviving markers.

## 5. Fresh FK isolation and the two lower-tail estimates

In the finite q=2 free FK model on H, conditioning on all other bits leaves open probability p when the endpoints are already connected and p/[p+2(1-p)] otherwise. Both give closed probability at least 1-p. Averaging that full conditional lower bound also gives it after only partial revelation.

For a marker star S_r containing at most six H-edges, successively condition its edges to be closed. The product bound is at least (1-p)^6=e^(-12 beta), even conditional on every edge outside that star. A star with no H-edge has isolation probability one. This proves MCD17 with its exact ambient-degree normalization.

The stars are disjoint, so previously observed isolation indicators are measurable outside the next star. Conditional expectation gives MCD18; it is a sequential success-probability bound and makes no independence claim about FK edges or stars. For L=sum I_r and s>=0, iteration indeed gives
\[
 E e^{-sL}\le(1-\delta_\beta+\delta_\beta e^{-s})^m.
\]
Using s=log 2 and 1-x<=exp(-x) bounds the lower-tail exponent by delta_beta*m*((log 2)/2-1/2), which is at most -delta_beta*m/8. Thus both constants in MCD19 are valid.

Now condition on the entire FK sample and the vacuum orbit. The initially independent product law leaves the vacuum toggle bits distributed as above. Among its L isolated markers, their oddness indicators are independent, with success probabilities at least a_beta. The same exponential estimate gives conditional probability at most exp(-a_beta L/8) of fewer than a_beta L/2 odd markers.

Split on L<delta_beta*m/2. On the complement, the threshold a_beta*delta_beta*m/4 is at most a_beta L/2, and the conditional error is at most exp(-a_beta*delta_beta*m/16). Each resulting odd isolated marker is a different singleton FK cluster. Hence N is at least their count and
\[
 P(N<b_\beta m)\le e^{-\delta_\beta m/8}
   +e^{-a_\beta\delta_\beta m/16}
 \le2e^{-c_\beta m}
\]
with the constants written in MCD20. The same bound already applies to the finite local marker count before passing from that count to N. This detail is used correctly in the infinite-volume argument.

## 6. Minimum matching is no larger than uniform matching

For fixed even N>=2, symmetry of uniform perfect matching makes the partner of a given index uniform among the other N-1 indices. The probability of a given unordered pair is 1/(N-1). Linearity of expectation therefore gives exactly
\[
 E_{\rm matching}\left[2\sum_{\{i,j\}}a_i a_j\right]
 =\frac{2\sum_{i<j}a_i a_j}{N-1}
 =\frac{(\sum_i a_i)^2-\sum_i a_i^2}{N-1}.
\]
The minimum is no larger than this average, proving MCD21. This is a deterministic bound on the realized masses; the random matching is an auxiliary way to evaluate an average, not an asserted coupling of the FK clusters. For N=2 it reduces to the sole cost 2a_1a_2; for N=0 the stipulated cost is zero and no denominator is used. In every case the elementary bound W^2 remains available.

When m>=2/b_beta, the good tail event implies N-1>=b_beta*m/2. Using W^2 on its complement yields MCD22. For the bounded remaining range 1<=m<2/b_beta, the trivial W^2 estimate can be absorbed in C_beta/(1+m). The exponentially small term also has a finite uniform bound after multiplication by 1+m. Combining m>=c_geom M and M>=2|O|^(2/3) then gives MCD23 and MCD4 with constants independent of O and w. An empty O has K=A=empty and zero certificate, as separately stated.

## 7. Infinite free laws: passing only the needed local estimate

MCD24 follows directly by splitting each finite even edge set into B on K and its outside set with parity boundary(B). The outside partition sum is Y_H times the free spin moment with that parity. The common Y_H cancels in the normalized ratio. The denominator contains the B=empty term equal to one. No normalizer or factor from the source is omitted.

At fixed finite K, bounded GKS-monotone free spin moments converge as the free box grows. The finite sum and positive denominator therefore yield each limiting vacuum K-pattern probability. Taking the finite consistency equations to the limit provides consistent marginal laws. This is the original free vacuum used by PM; no arbitrary-vacuum uniqueness or finite-component claim is required.

The fresh free FK configurations on the increasing H-boxes admit an increasing coupling. Each individual edge bit then stabilizes, and any fixed finite pattern converges. The product of the vacuum K(O)-marginal and the FK marginal on finitely many marker stars converges because the samples are independent in every box and in the limiting definition.

The isolated-odd-marker count J is a function of exactly these finite local records. The two-stage estimate in Section 5 above therefore passes to the limit without passing N itself or its whole cluster partition. In the infinite configuration, every counted isolated marker remains a distinct odd cluster, so N>=J still holds. Its number remains finite and even because A is finite and even, irrespective of infinite FK clusters.

Each summable-source cluster mass is measurable as a countable nonnegative sum of connection indicators, whose connectivity events have finite path witnesses. The finite set of A-odd clusters can be enumerated measurably, for example by their first incident A-label under a deterministic order. Its finitely many matching costs are measurable and bounded by W^2. Thus the deterministic matching bound and expectation split apply directly in the limiting law. This proves the required infinite-source upper bound without a full-record total-variation assertion, an infinite-orbit conditional product, a pointwise matching limit, or an interchange with growing O or R.

## 8. Fixed-source exhaustion and the conditional Gaussian scale

For fixed w, the denominator 1+|O_n|^(2/3) diverges whenever the finite deletion cardinalities diverge. This gives MCD25 regardless of nesting or shape. For an infinite deterministic O and increasing finite windows exhausting the lattice, every finite subset of O is eventually present, hence |O intersect J_n| tends to infinity. The resulting raw finite-window certificate therefore tends to zero under its own correct changed fresh-FK law and unchanged original vacuum. No pointwise coupling between those changing FK laws is needed for this numerical bound.

This does not control the true retained covariance loss and does not exclude a finite-window supremum. It strengthens a merely abstract countable-matching warning by proving decay for these actual finite-window product laws, with the fixed-source limit explicitly specified.

The complete Gaussian sum bound W_R<=C R^3 follows from the one-dimensional integral comparison for a decreasing Gaussian and product factorization, for every real R>=1. Its variance V_R is positive by its diagonal. Combining MCD4 with the separate comparison C<=V_R gives the two minimum bounds in MCD26. Both inequalities have the correct direction when M>=2|O|^(2/3).

Under the **additional** hypotheses V_R>=aR^5 and |O_R|>=bR^2, the estimate is C R^6/(a R^5*b^(2/3)R^(4/3))=C_(beta,a,b)R^(-1/3). These are deterministic conditional hypotheses. The proof supplies neither the original critical amplitude bound nor an interlacement-window cardinality estimate. It makes no claim about the nonempty-window conditional law, a fixed alpha/R intensity, or an average over random O_R. Those restrictions are retained in MCD27 and its adjoining text.

## 9. Coverage, source limitations and final disposition

| Items | Independent finding |
|---|---|
| MCD1–5 | Correct original vacuum, fresh H-FK, masked nonnegative source, complete finite matching and one-sided response comparison |
| MCD6–12 | General finite-set projection bound, anchor-boundary count, mixed-cycle retained markers and bounded-conflict selection proved |
| MCD13–16 | Exact finite orbit factorization, uniform t^4/(1+t^4) probability and correct exclusion of deleted parity markers |
| MCD17–20 | Sequential FK isolation, conditional Chernoff bounds, independence only across the original two sampled laws, and uniform local-marker tail proved |
| MCD21–23 | Exact uniform-matching average, N=0/2 and bounded m handled, constants independent of shape, source and volume |
| MCD24 and Section 6 | Normalized local vacuum marginal, free FK local convergence, local tail passage and full-source measurable matching bound proved |
| MCD25–27 | Actual fixed-source exhaustion decay and all-real Gaussian upper bound, with the two stated extra hypotheses retained in the power-decay example |
| Section 8 | PM credit, actual reading depths and exclusion of IID/IT/NCO/OP and repaired-environment premises retained |

**PASS** for the entire 22,511-byte / 288-LF mathematical freeze, blob b0f6b97ae9723bcc3c5920208a81fdf66f039a2d. There is no requested mathematical revision. The author must personally read this complete report and accept its scope before recording adoption. Author reception, root publication integration and old PM/OP/IT reviews add no MCD independent votes. Any mathematical change requires review of the changed complete object.

This is a new obstruction to a particular sufficient lower-certificate route, not a counterexample to the original three-dimensional critical Ising target. A positive actual correlated-obstacle response, positive native weighted capacity, fixed pure-power normalization, all-real-mesh field and Schwartz-moment convergence, non-Gaussianity, full scalar OS/clustering, separated-kernel regularity and complete finite-image Möbius/SCT covariance remain unproved. No numerical calculation or simulation was used as mathematical evidence; text/hash/JSON operations check identity only. This reviewer writes this review and its scratch handoff record, and does not edit the candidate, peer files or unrelated frozen proofs.

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
