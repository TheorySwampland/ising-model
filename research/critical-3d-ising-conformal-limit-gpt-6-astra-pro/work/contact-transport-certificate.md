# A bounded transport lower certificate for the original fourth defect

Ising 3.3.1. Research date: 2026-10-07. Read-only baseline: `49de38a5dab790eb44688f978bf5aa303f2bb6f2`. Original obligation investigated: O3. No original O1--O5 obligation is completed.

## Research decision

The last two batches tested untruncated and truncated moments of a disjoint-component likelihood. Those results do not provide the missing original critical contact estimate. This continuation returns to the plan's direct physical-defect challenger: use the DOMINATED MARGINALS of the switched measure, not powers of its density, to obtain a bounded geometric lower certificate. The resulting max-flow problem is a classical finite transport construction, not a new graph-theoretic theorem. The project contribution is its exact insertion into the original common-source Ising law, its observation version, and an explicit collective finite witness. No universal reverse contact inequality is proved.

The certificate is sufficient, not equivalent to non-Gaussianity, and it can vanish on finite Ising models with positive fourth defect. A complete finite example strictly improves two existing simple lower certificates. Its count-only specialization, however, cannot have a positive critical limit; the one-visit identity proves that limitation. A successful critical application would need a genuinely geometric family of components rather than a count threshold or another likelihood-moment estimate.

[Checker](../checks/check_contact_transport_certificate.py) | [Source record](../input/sources/contact-transport-certificate.json) | [Self-review](review-contact-transport-certificate.md)

## 1. Unchanged source and a switched subcoupling

Let H be a finite free zero-field pair Ising ferromagnet with finite nonnegative couplings. Let w>=0 be nonzero, and define

\[
 M=\sum_xw_x\sigma_x,\quad V=E_HM^2>0,\quad
 F_x=E_H[M\sigma_x],\quad
 \delta=(3V^2-E_HM^4)/(2V^2).
 \tag{1}
\]

A Q sample has ordered endpoints a,b with probability w_a w_b G_H(a,b)/V, an independent ab-sourced current and a vacuum current on H, and their full marked union component K. Repeated endpoints retain their mark. Q below is the finite vertex-set projection, not the distribution of all integer counts. Let C be its support. Every member of C is nonempty and connected. Two INDEPENDENT Q samples meet with probability Theta. Delta is instead the physical meeting probability of TWO original sourced currents.

Write Z(U) for the vacuum current partition on an induced set U, W(U)=Z(U)^2, and V_U for the restricted-source variance in the genuine free induced model. Put W(empty)=1, V_empty=0. Complete-component factorization gives a nonnegative connected weight B(U) such that

\[
 W(U)V_U=\sum_{\varnothing\ne S\subseteq U}B(S)W(U\setminus S),
 \quad Q(S)=\frac{B(S)W(H\setminus S)}{W(H)V}.
 \tag{2}
\]

Both current counts on crossing edges are zero, and the external currents are vacuum currents. This proves the raw factorization with no multiplicity cutoff. For disjoint S,T define

\[
 R(S,T)=\frac{W(H)W(H\setminus(S\cup T))}
 {W(H\setminus S)W(H\setminus T)}.
\]

The inherited finite switching identity, expanded with (2), says

\[
 \nu(S,T)=\mathbf1_{S\cap T=\varnothing}Q(S)Q(T)R(S,T),
 \quad \nu(1)=1-\delta,
 \quad \nu_1(S)=\nu_2(S)=Q(S)s(S),
 \quad s(S)=V_{H\setminus S}/V\in[0,1].
 \tag{3}
\]

The last interval is ordinary GKS for a nonnegative-source variance. These are the same identities in `source-averaged-current-transfer.md`, Sections 1--2, and `partition-ratio-second-moment.md`, Section 1, inspected at the baseline. The underlying finite switching input is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3 and Appendix A. No dimension-four limit, CJN bond monotonicity, or R-moment bound is used. In fact, the new transport argument requires only the support, mass and marginal statements in (3), not R>=1.

Let r(S)=Q(S)(1-s(S)), so r>=0 and r(1)=delta. For delta>0,

\[
 \boxed{\pi_\mathrm{sw}(S,T)=\nu(S,T)+r(S)r(T)/\delta}
 \tag{4}
\]

is a SYMMETRIC PROBABILITY COUPLING with both marginals exactly Q. Its meeting probability is at most delta, because nu is supported on disjoint pairs and the added product has mass delta. At delta=0, nu itself is already such a disjoint probability coupling. There is no claim that (4) is a physical current law or an independent pair law. It is an explicit mathematical coupling built from a switched identity.

## 2. An optimal bounded lower certificate

For a family A subset C let

\[
 N(A)=\{T\in C:\exists S\in A,\ S\cap T=\varnothing\}.
 \tag{5}
\]

This is its DISJOINTNESS neighborhood, not its intersection neighborhood. Define

\[
 \mathfrak d(Q)=\min_{\pi\in\Pi(Q,Q)}\pi(S\cap T\ne\varnothing),
 \tag{6}
\]

where Pi(Q,Q) is the set of all couplings with both marginals Q. All spaces in this section are finite.

**Theorem 1.** The following are exact:

\[
 \boxed{\mathfrak d(Q)=\max_{A\subseteq C}[Q(A)-Q(N(A))]
 =\max_{\substack{\mathcal F\subseteq C\\
             S\cap T\ne\varnothing\ \forall S,T\in\mathcal F}}
 [Q(\mathcal F)-Q(N(\mathcal F))].}
 \tag{7}
\]

The empty family gives value zero. With H(F)=C minus N(F), the latter objective is Q(F)+Q(H(F))-1. Every member of H(F) intersects EVERY member of F; it is not merely required to hit their union. F is a pairwise intersecting family and need not have a common vertex.

For the original Ising law,

\[
 \boxed{0\le\mathfrak d(Q)\le\delta\le\Theta.}
 \tag{8}
\]

The first new physical lower comparison follows from (4). The last comparison is the inherited finite marginal disentangling inequality. No samplewise inclusion in a naive four-current regrouping is asserted.

### Proof of the finite transport formula

Take two copies of C. A source connects to left state S with capacity Q(S), right state T connects to a sink with capacity Q(T), and a left-right arc of capacity 2 is present exactly when S and T are disjoint. A feasible flow is a subcoupling on disjoint pairs with marginal budgets Q. Its mass is at most one. A maximizing flow exists by compactness of this finite closed bounded polytope. In its residual graph the sink is not source-reachable, or else a positive residual path would increase the flow. The source-reachable vertices define a cut whose capacity equals the flow: arcs leaving the reachable set are saturated, and arcs entering it carry zero net residual-reverse flow.

This is the standard max-flow/min-cut argument (Ford--Fulkerson, 1956); the preceding proof also covers real capacities without assuming an irrational augmenting-path algorithm terminates. In a minimum cut of capacity at most one, no capacity-two middle arc can be cut. If A is its set of left vertices, its right vertices therefore contain N(A). The least cut cost for this A is 1-Q(A)+Q(N(A)). Hence the maximum avoiding flow has mass

\[
 m_*=1-\max_A[Q(A)-Q(N(A))].
\]

Any full coupling's avoiding mass is at most m_*. Conversely complete a maximizing flow by a product coupling of its two residual marginals. The residual marginals have equal total mass 1-m_*. They cannot put positive mass on a disjoint pair, since that would allow more flow on its unsaturated capacity-two arc. Thus the completion meets with probability exactly 1-m_*, proving the first equality in (7). Symmetrizing the maximum flow, permissible because the relation is symmetric and both marginals have the same budget, gives a symmetric optimal completion as well.

For the second equality, start with any A and put F=A minus N(A). Symmetry of disjointness implies F is pairwise intersecting: otherwise one of its elements would belong to N(A). Moreover N(F) is contained in N(A) minus A, because a member of A disjoint from F would put that F element in N(A). Therefore

\[
 Q(A)-Q(N(A))=Q(F)-Q(N(A)\setminus A)
 \le Q(F)-Q(N(F)).
\]

Intersecting families are among all families, so the two maxima agree. No half-integrality assertion or unverified solver output is needed. This proves (7), and (4) proves (8).

### Bounded observable form

Define h_F=1 on F, -1 on N(F), and 0 otherwise. Then h_F(S)+h_F(T)<=0 on every disjoint pair. More generally,

\[
 \boxed{\mathfrak d(Q)=\max\{E_Q h:\ -1\le h\le1,
        \ h(S)+h(T)\le0\text{ whenever }S\cap T=\varnothing\}.}
 \tag{9}
\]

For any coupling pi, disjoint pairs contribute at most zero to h(S)+h(T), and meeting pairs at most two. Hence E_Qh<=pi(meeting). Formula (7) supplies an attaining h_F. Alternatively (3) directly gives

\[
 2\sum_S Q(S)s(S)h(S)=\sum_{S,T}\nu(S,T)[h(S)+h(T)]\le0,
 \quad E_Qh\le\sum_Sr(S)=\delta.
 \tag{10}
\]

Only a bounded one-component observation has to be estimated once an admissible witness is specified. The inequality is not obtained by reversing an upper comparison. It gives an independent sufficient lower certificate, but does not prove any positive critical expectation.

## 3. Stability and certified observations

For laws Q,Q' on a common finite alphabet of vertex sets,

\[
 \boxed{|\mathfrak d(Q)-\mathfrak d(Q')|\le2\|Q-Q'\|_\mathrm{TV}.}
 \tag{11}
\]

Extend the alphabet by zero-mass states if needed. This follows from (9), since the change in expectation of any function in [-1,1] is at most twice probability TV. The constant two is sharp: on two disjoint singleton states, probabilities (1/2,1/2) give deficiency zero, while (1/2+e,1/2-e) give deficiency 2e and TV e. Those laws can also be realized by appropriate nonnegative sources on two independent Ising spins. No contact upper theorem is implied.

More generally let O(K) be any deterministic finite record. Let C_obs(u,v) be a symmetric relation of CERTIFIED meeting: whenever C_obs(O(S),O(T)) holds, S and T intersect. Any coupling on full sets projects to a coupling of the observation laws with no larger certified meeting probability. The minimum certified-contact cost therefore satisfies

\[
 \boxed{\mathfrak d_\mathrm{obs}(O_*Q)\le\mathfrak d(Q)\le\delta.}
 \tag{12}
\]

The same flow construction works with permitted arcs equal to the complement of C_obs; permitted self-arcs are included where a record does not certify meeting with itself. Formula (9) then uses that permitted relation. A certified subset O(K) subset K is a simple example, with C_obs being nonempty intersection of the two observed subsets. An empty recorded subset is allowed and is disjoint even from itself. Refining a record while retaining valid certificates cannot weaken the optimum.

For an approximate observed law P with TV error at most e, any globally admissible h gives

\[
 \boxed{\delta\ge E_P h-2e.}                         \tag{13}
\]

Optimizing a witness over an empirical support does not license arbitrary labels on unseen records. Its constraint must hold on the complete possible observation alphabet. Nothing here supplies a sampling error certificate automatically, or permits adapting the witness to the particular current to which its expectation is applied.

## 4. An explicit collective finite witness

Take the four-cycle 0--1--2--3--0 and add one pendant vertex i+4 to each core vertex i. Each of the eight edges has K=log4. Put source one at the four leaves and zero on the four core vertices. This is a finite free eight-spin ferromagnet of maximum degree three, not a marginal of the infinite critical cubic lattice.

Let Z_c=|K intersection {0,1,2,3}| under its ORIGINAL Q law. Two disjoint components satisfy Z_c(K_1)+Z_c(K_2)<=4. Hence

\[
 h(K)=\begin{cases}1&Z_c\ge3,\\0&Z_c=2,\\-1&Z_c\le1\end{cases}
 \tag{14}
\]

is admissible in (9). No GKS, DSS or field perturbation is needed to justify this witness. Exact induced-spin partitions plus the complete-component recurrence, checked independently against raw current sums, give

\[
 \begin{array}{c|c}
 Z_c&Q(Z_c)\\\hline
 0&67073/992273\\
 1&17686800/3914983937\\
 2&58752000/3914983937\\
 3&1841130000/66554726929\\
 4&58915350000/66554726929
 \end{array}
\]

Therefore

\[
 \boxed{\delta\ge E_Qh
 =\frac{55957017071}{66554726929}>0.84.}             \tag{15}
\]

The exact flow certificate independently verifies that this h is optimal for the entire 63-state Q law, not only among count thresholds. The actual spin value is

\[
 \delta=\frac{400479528527}{436088340608}.
\]

For comparison, the previously proved source-star and largest hidden-site lower functionals evaluate respectively to

\[
 \frac{\sum_x w_x F_x^3}{V^2}=\frac{933904}{1140241},\qquad
 \max_x\frac{F_x^4}{V^2}
 =\frac{3705249228191170560000}{4429531676593757771041}.
\]

Both are strictly smaller than (15). The gaps are exactly

\[
 \frac{1445974495}{66554726929}>0,\qquad
 \frac{18954762730625844959}{4429531676593757771041}>0.
 \tag{16}
\]

Those two comparison inequalities were derived in the prior pinned-GHS and field-curvature notes. Their general proofs are not needed for (15): the new checker separately computes all displayed functionals and the physical fourth moment. This single finite strict improvement does not establish domination over those bounds on general graphs, let alone at criticality.

## 5. The original critical application and a count-only limitation

For a fixed nonnegative smooth compactly supported source f(x/N), in every actual finite critical free outer box the theorem gives delta_(N,R)>=E_(Q_(N,R)) h_(N,R), whenever the witness is admissible before sampling. Thus a positive lower limit of such bounded expectations, first uniformly over sufficiently large outer boxes at each fixed N and then uniformly at large N, would prove a positive original infinite-free-state defect. Delta_(N,R) passes to delta_(N,infinity) through finite spin moments. No full-current infinite-volume convergence, weak-to-TV inference, or random-domain uniqueness is required for this implication. No positive critical witness expectation is proved here.

The finite crown's success does NOT justify treating count thresholds as a promising critical solution. In fact their limitation can be proved directly from existing original-lattice bounds. Let a_x>=0 have finite nonzero total and define a normalized certified occupied mass Z_a(K)=sum_x a_x 1_(x in K)/sum_x a_x, in [0,1]. Disjoint components have Z_a(S)+Z_a(T)<=1. For the relaxation that uses ONLY this constraint, the exact transport deficit obeys

\[
 \boxed{\mathfrak d_\mathrm{mass}(\mathcal L(Z_a))
          \le2E Z_a\le2\sup_x F_x^2/V.}             \tag{17}
\]

Indeed every pairwise incompatible family of possible masses is contained in (1/2,1], since otherwise one of its own self-pairs is permitted. Its value in (7) is at most the probability of that interval, which is at most 2EZ_a by Markov. This proof includes all possible mass thresholds, any number of observed sites and nonuniform weights. It is not a bound on the full geometric certificate in (9).

For the prescribed critical source, the existing fixed-ratio sliding susceptibility comparison and positive source plateau give V_(N,infinity)>=c_f N^3 chi_N and sup_x F_(N,infinity)(x)<=C_f chi_N. To check the latter bound, near the source support enclose all displacements in a fixed multiple of Lambda_N. For distant x use MMS to bound each term by the axial correlation at a fixed multiple of N; the lower MMS comparison inside Lambda_N bounds N^3 times that value by a constant times chi_N. Fixed-scale sliding then absorbs the multiples. For each fixed N, free spin exhaustion supplies the variance lower bound in every sufficiently large actual outer box, and GKS gives its potential upper bound. Consequently

\[
 \sup_x F_(N,R)(x)^2/V_(N,R)
 \le C_f\chi_N/N^3\le C_f/N,                         \tag{18}
\]

using the d=3 infrared bound chi_N<=CN^2. All constants are independent of the mass weights a. Aizenman--Duminil-Copin Proposition 5.1 and Theorem 5.6 are used in their d>2, beta<=beta_c range, not the four-dimensional scaling theorem. Equations (17)--(18) rule out an order-one result from the count-only relaxation at every large source scale. They do not rule out a geometric intersecting-family witness whose components each occupy only a small fraction of every deterministic observation region.

## 6. Exact logical boundary and next test

The new certificate is NOT equivalent to Theta. As an elementary non-Ising comparison, on an m-by-m square take the uniform law on its m full rows and m full columns. All sets are connected. Couple a row to the next row cyclically, and a column to the next column; for m>=2 this is an avoiding coupling with the same marginals. Thus d=0. Independent draws, however, meet with probability 1/2+1/(2m). This is not claimed to be an Ising current law. It proves that a lower bound on independent intersections alone cannot establish the new deficiency without extra geometry.

The geometry-sensitive certificate can retain information completely absent from every individual visit and from the total occupied count. For an abstract example with m>=5, take vertices {i,j}, 1<=i<j<=m. Let F_i contain the m-1 vertices whose pair contains i; connect its vertices consecutively in a fixed order to form a path. The union host graph has degree at most four, each F_i is connected, and F_i intersection F_j is exactly the vertex {i,j}. The uniform law on the m sets therefore has d=1, while every vertex is visited with probability 2/m. Its occupied count is always m-1 out of m(m-1)/2 vertices, at most half; the count-only relaxation has d_mass=0. This is a finite connected-set construction, NOT an Ising current realization or a critical counterexample. It illustrates why (17) does not rule out a topology-sensitive certificate.

Even within Ising, n independent equal-source spins have delta=Theta=1/n but d=0 for n>=2, by deranging the singleton states. Therefore the transport certificate need not detect every positive finite defect or every non-Gaussian observable. It is the SHARP lower consequence of only the mass and marginal domination in (3): the maximum avoiding subcoupling attains mass 1-d, so those constraints alone cannot force a larger deficit. The exact Ising values of s and R contain additional information that this relaxation deliberately discards.

The finite positive witness illustrates a collectively interacting family with no singled-out root. Its count compression is useful for checking the method, but (17) closes off that simple critical specialization. The remaining proposed task is to construct and estimate a genuinely geometric admissible h for the original source law, using the exact separator signatures if useful. An expectation bounded away from zero would be a direct O3 result, whereas simply increasing the number of finite examples, optimizing unbounded likelihood moments, or proving another equivalent bounded-distance identity would not supply it. The alternative native-capacity route remains distinct. No O1/O2/O4/O5 claim is advanced.

## 7. Executed evidence and publication boundary

The new standalone checker hashes the unchanged induced-partition and separator-current files BEFORE importing either. On seven finite models it reconstructs Q from induced spin sums and complete-component factorization, then checks it against an independently organized raw-current computation with every integer multiplicity summed through zero/positive-even/odd classes. Direct spin sums compute delta and the comparison functionals. The switched subcoupling's mass, both marginal budgets, its explicit completion, the optimal flow, its cut and its bounded dual are independently checked as equalities or inequalities.

The crown uses 6561 single-current count classes; its 63 nonzero component states, 128 augmenting paths and all dual entries are exactly reconstructed. The flow and the count expectation give independent primal/dual certificates for the reported value. Abstract laws, including empty observations, are also checked by exhaustive enumeration of all Hall subsets and independently by augmenting paths. A projected law uses only certified intersections. A sharp continuity example and the dependent row/column coupling are retained. No floating tolerance or source normalization is changed.

An exploratory spectral calculation of a different completed deletion operator produced no proof and is not an input or a stated theorem. Finite output is not independent mathematical review. The evidence for this batch is complete finite derivation, self-review, exact rational certificates and independent finite probability computations; not independent-agent, external-referee, or proof-assistant certification. The general max-flow principle is classical and explicitly attributed.

Only new Ising 3.3.1 paths are included. Peer units and shared instructions remain read-only. Ordinary Git transport was attempted and failed local DNS. A full checkout, the full consistency checker and central view regeneration have not been obtained or claimed. No partial inventory or weakened verifier is substituted. The separately blocked previous publication is not retried. Successful publication and byte read-back, if available, are recorded after the actual operations.
