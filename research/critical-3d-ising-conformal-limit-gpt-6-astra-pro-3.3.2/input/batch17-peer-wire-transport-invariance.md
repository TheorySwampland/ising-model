# Series-wire invariance of contact transport and a bounded-degree lattice realization

Ising 3.3.1. Research date: 2026-10-07. Inspected remote baseline: `4aee7e7c22c3f93252381de6cf5e0e8a3b7bca15`. Original obligation investigated: O3. None of the original O1--O5 obligations is completed.

## Research decision and scope

The source-resolved transport relaxation can miss a positive limiting fourth defect on the critical complete graph. The open issue is what additional geometric information would make it useful for the prescribed lattice. This note identifies an exact invariance: replacing an interaction by a series chain with the same effective tangent preserves every fixed-source optimal contact cost, not merely the terminal spin law. Independently augmented contact is not invariant. A quantitative strong-tree expansion, followed by explicit cubic-lattice routing, realizes the preceding non-Gaussian gap on connected nearest-neighbor subgraphs of maximum degree three. The growing-degree qualification is removed, but the varying-coupling, sparse-source, and modified-domain qualifications are NOT removed.

Thus locality and bounded degree alone do not repair the transport relaxation. No assertion is made for homogeneous beta_c couplings on the complete cubic lattice with a fixed smooth source. The new results are finite probability identities and estimates, plus a fully specified auxiliary sequence. Series decimation, ferromagnetic alignment and routing are elementary mechanisms; no literature-wide priority is claimed for them. The new content is their action on the source-conditioned transport problem and the retained source normalization.

[Source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/wire-transport-invariance.json) | [Checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_wire_transport_invariance.py) | [Self-review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-wire-transport-invariance.md)

## 1. Original observables

Let G be a finite free zero-field pair Ising ferromagnet, with finite nonnegative couplings K_e. Omit zero-coupling edges. A current has weight product_e K_e^(n_e)/n_e!, parity boundary partial n, and source-A partition Z_G(A). Write Z_G=Z_G(empty), so the spin partition is 2^|G| Z_G.

For a feasible ordered pair a,b, Q_ab is the vertex-set law of the full marked component in the union of an ab-sourced current and an independent vacuum current. It contains BOTH marks, including when a=b and their parities cancel. With a fixed nonzero nonnegative source w, put

\[
 M=\sum_xw_x\sigma_x,\quad V=E_GM^2,\quad
 \lambda_{ab}=w_aw_bG_G(a,b)/V,\quad U(ab,S)=\lambda_{ab}Q_{ab}(S).
 \tag{1}
\]

Define c_ab|cd as the minimum meeting probability over all couplings of Q_ab and Q_cd, with both marginals fixed conditional on both source pairs. Let

\[
 \mathcal C_w=\sum_{ab,cd}\lambda_{ab}\lambda_{cd}c_{ab|cd},\quad
 \mathcal C_w^{\rm sym}=\frac1{V^2}\sum_{abcd}w_aw_bw_cw_d
 \max_{ab|cd,ac|bd,ad|bc}G_{ab}G_{cd}c_{ab|cd}.
 \tag{2}
\]

The maximum in (2) permutes all four labels. Zero-correlation channels contribute zero. The physical fourth defect and independent augmented contact are

\[
 \delta=\frac{3V^2-E_GM^4}{2V^2},\qquad
 \Theta=P_{Q_w\otimes Q_w}(S\cap T\ne\varnothing),\quad Q_w=\sum_{ab}\lambda_{ab}Q_{ab}.
 \tag{3}
\]

The inspected [source-resolved note](batch16-peer/pro/work/source-resolved-contact-transport.md), Sections 1--6, proves C_w<=C_w^sym<=delta, the fixed-channel switching bound c<=p, and marked-law stability |C(U)-C(U')|<=4 TV(U,U'), |C^sym(U)-C^sym(U')|<=12 TV(U,U'). Their normalization and repeated-mark conventions are retained here. The classical finite random-current inputs are ADC, arXiv:1912.07973v4, Section 3 and Appendix A. No four-dimensional limit is used.

## 2. Exact series replacement

Replace each positive edge e=uv of G by a finite simple path P_e from u to v. The path interiors are mutually disjoint and contain no old vertex, no source weight, and no magnetic field. They have no further interaction edges. Give the path edges finite positive couplings k_f satisfying

\[
 \prod_{f\in P_e}\tanh k_f=\tanh K_e=:t_e.
 \tag{4}
\]

Let G^wire be this expanded graph. The original source remains on the old vertices and is zero on the new vertices.

**Theorem 1 (exact invariance).** The retained spin marginal is precisely the original G spin law. For every feasible source pair,

\[
 \mathcal L_{Q^{\rm wire}_{ab}}(K\cap V(G))=Q^G_{ab}.
 \tag{5}
\]

For every two feasible pairs, including repetitions,

\[
 \boxed{c^{\rm wire}_{ab|cd}=c^G_{ab|cd}.}
 \tag{6}
\]

Consequently delta, V, C_w and C_w^sym are all unchanged. The old unlabelled transport deficiency d(Q_w) is unchanged as well. In contrast, independent augmented contact only has Theta_wire>=Theta_G in general, and strict inequality occurs even on a subdivided single edge.

### 2.1 Spin and current traces

Summing the internal spins of a path gives a positive constant times 1+t_e sigma_u sigma_v. Multiplying over paths proves the full retained spin marginal, not only its two-point function. In particular the endpoint probabilities lambda in (1) are unchanged.

In a single current, every new degree-two vertex is sourceless. Its two adjacent edge parities must therefore agree. Along a whole path the parity is a single bit eta_e. The summed weights of the all-even and all-odd sectors are respectively product_f cosh k_f and product_f sinh k_f. Their ratio is t_e. Hence the law of the projected parity graph is exactly the old graph's high-temperature parity law, with the prescribed old source pair. Given all parities, integer edge counts are independent with their corresponding even/odd Poisson-series weights.

For the two currents defining Q_ab, if either parity bit on a path is odd, every path edge is positive in the union. If both bits are even, the union edge indicators along that path are independent Bernoulli variables with

\[
 p_f=1-\operatorname{sech}^2 k_f=\tanh^2 k_f.
 \tag{7}
\]

All of these indicators are independent between different paths conditional on the parity graphs. A path connects its old endpoints precisely when all its edges are open. In the even-even sector this probability is product_f p_f=t_e^2, exactly the old double-current edge-opening probability in that sector. This proves equality of the coarse parity/full-connection law and then (5). The same argument applies to two sourced currents, although equality of physical spin moments already proves preservation of delta.

The trace equality does not identify the entire integer counts or all internal connected components. Internal closed-wire excursions must still be handled when comparing contact.

### 2.2 A conditional wire-decoration lemma

Condition one expanded rooted component on its old-vertex trace S. If exactly one endpoint u of a path uv lies in S, that path does not connect its old endpoints. Both individual parity bits on it are then forced to be even. Its full union bond configuration has the product-Bernoulli law (7) conditioned NOT to be all open. The part belonging to the rooted component is exactly the open run from u.

Moreover these configurations for distinct boundary paths are independent of one another and of all remaining coarse data, conditional on S. To verify this last statement without assuming unconditioned current-edge independence, first condition on the complete coarse parity and full-connection record. A boundary path has the same forced even-even/closed coarse state in every such record consistent with S. The conditional fine law just described is the same in every record and factors over paths. Integrating over the coarse records preserves that product law. Source marks may be anywhere among the old vertices, including repeated roots, but not in a path interior.

For a path with both endpoints outside S there is no rooted fine component on it. For a path with both endpoints in S the fine rooted set may omit internal unrooted pieces; its conditional law need not be simplified. This distinction is needed below.

### 2.3 Lift an arbitrary avoiding coupling

Projecting any expanded coupling onto old vertices gives the correct old Q_ab,Q_cd marginals, and old-trace intersection implies actual intersection at an old vertex. This gives c_wire>=c_G.

Conversely take an old optimal coupling of traces S,T. If S and T intersect, sample any fine conditional decorations; contact is certain. If S,T are disjoint, treat each path joining a vertex of S to a vertex of T as follows: draw ONE product-Bernoulli configuration conditioned not all open, and use its two opposite endpoint components for the two samples. These components are disjoint because a closed edge separates them. Each sample has the exact conditional one-ended law in Section 2.2. Use independent draws on distinct shared boundary paths. Other decorations can be sampled with their true conditional laws, independently between samples; their paths cannot create cross-contact because they have endpoints in at most one of S,T. Paths with both endpoints in S have neither endpoint in T and vice versa.

The conditional product statement in Section 2.2 ensures that sharing these draws does not change either component marginal. Old vertices and mutually disjoint path interiors exhaust the expanded graph, so the fine components avoid each other on every old avoiding pair. This coupling has exactly the old contact cost, proving (6). The identical argument applies to the unlabelled mixture because its conditional boundary-path law is the same after integrating source marks. Equations (1)--(2) then prove both source-certificate equalities.

For independent fine samples, their traces are independent old samples and any old contact survives, so Theta_wire>=Theta_G. Strictness is calibrated by a path replacing one edge: if its per-edge double-even open probabilities are p_1,...,p_l and p=product p_i, in the repeated-root channel uu|vv,

\[
 c=p_{\rm physical}=p,\quad
 \eta_{\rm edge}=p(2-p),\quad
 \eta_{\rm wire}=p\left[1+\sum_{i=1}^l(1-p_i)\right].
 \tag{8}
\]

The latter formula follows by the first failed edge from one end; it is also the inspected forest relay identity. For l>1 and all p_i in (0,1), the last value is strictly larger than the middle value. Thus the theorem is about the optimized coupling, not independent current geometry.

## 3. Strong-tree expansion with explicit uniform errors

Now replace each vertex v of an arbitrary finite G by a disjoint finite tree T_v. Attach every old incident interaction edge to a chosen vertex in T_v, retaining its original coupling and incidence with the other block. Choose a representative r_v in each tree and put source w_v there; all other new sites have source zero. Every internal tree edge has coupling J>0. Let b be the TOTAL number of internal tree edges, set

\[
 \alpha=(\tanh J)^b,\qquad
 \varepsilon_J=\min\{1,\,1-\alpha^2+b\operatorname{sech}J\}.
 \tag{9}
\]

Write G^J for the resulting finite free graph. Inflating an old vertex set means taking the union of all its full vertex-block trees, with its old marks mapped to the representatives.

**Theorem 2 (uniform expansion).** The joint marked Q law on G^J is within epsilon_J in probability TV of the inflated old law U, with BOTH source probabilities and conditional component laws included. The same bound holds for each fixed feasible source pair. Moreover

\[
 \boxed{|\delta_{G^J,w}-\delta_{G,w}|\le\varepsilon_J,}
\]
\[
 \boxed{|\mathcal C_{G^J,w}-\mathcal C_{G,w}|\le4\varepsilon_J,\qquad
 |\mathcal C^{\rm sym}_{G^J,w}-\mathcal C^{\rm sym}_{G,w}|\le12\varepsilon_J.}
 \tag{10}
\]

These estimates are uniform in the old graph, all its finite nonnegative couplings, the nonnegative source weights and small source-pair probabilities. The only size appearing in the error is b. No source probability is divided out.

### 3.1 External current marginal

Fix all counts on the old interaction edges. On T_v, the residual parity consists of the incident external count parities and any representative source occurrences. It is feasible if and only if the total parity in the block agrees with the old vertex's required parity. For a feasible even residual set on a tree there is a UNIQUE edge parity configuration, with l_v occupied parity edges, 0<=l_v<=|E(T_v)|. Summing the internal counts gives

\[
 (\cosh J)^{|E(T_v)|}(\tanh J)^{l_v}.
\]

Consequently each current's external raw law equals the old raw law times the common constant (cosh J)^b and a factor a(n) in [alpha,1]. This includes arbitrary source placements at representatives and repeated marks.

For one sourced-plus-vacuum marked experiment the external joint raw mass is w_aw_b times the two old current weights times a(n_1)a(n_0). Summing source marks and counts normalizes it. Relative to the old joint marked experiment, its density is

\[
 \frac{a(n_1)a(n_0)}{E_U[a(n_1)a(n_0)]},\qquad
 \alpha^2\le a(n_1)a(n_0)\le1.
 \tag{11}
\]

In particular the density is at least alpha^2 and the probability TV is at most 1-alpha^2. This proof handles changing source-pair masses directly, rather than bounding each normalized two-point function separately.

Conditional on the external counts, the vacuum current's internal parities are fixed and all internal counts are independent in their parity classes. An odd count is positive surely; an even count is zero with probability sech J. A union bound makes the probability that some internal tree edge is zero at most b sech J. When none is zero, every block is connected in that vacuum current and the entire rooted component is exactly the inflation of its coarse external component. Combine this event with (11) to prove the stated joint-law bound. The same argument at fixed source pair proves the conditional version.

For physical contact use the two SOURCED currents and their original joint source law, whose raw external factor is again a(n_1)a(n_2). Its density comparison has the same bound. If all internal edges of the first current are positive, the full two-current connectivity is exactly the contracted one. Its conditional even/odd count estimate is identical, proving the first line of (10). No assertion of samplewise ordering between physical and independently augmented contact is used.

### 3.2 Certificate stability with moving source masses

For completeness the inherited marked-law estimate in (10) can be checked from the rectangular Hall formula. If U_a and V_b are unnormalized label slices of masses m_a,n_b, their unnormalized minimum contact equals

\[
 L_{ab}(U,V)=\max_A\{n_b U_a(A)-m_a V_b(N(A))\}.
 \tag{12}
\]

For fixed V_b each expression is the integral against U_a of a function bounded in absolute value by n_b. Hence the change in L is at most n_b ||U_a-U'_a||_1. Summing labels and changing both arguments costs at most 4 TV(U,U'). Source labels of zero mass cause no division. The symmetric certificate sums maxima of three pairing entries; bounding a difference of maxima by the sum of the three absolute changes costs at most three times as much. Inflation preserves intersection exactly, so applying these estimates to the joint-law bound proves (10). No optimality of the constants is claimed.

### 3.3 Retained spin law and all fixed moments

Let E_J be the event that all internal block edges have aligned spins. GKS gives G_{G^J}(x,y)>=tanh J on each such edge. Therefore

\[
 P(E_J^c)\le\frac b2(1-\tanh J)\le b e^{-2J}.
 \tag{13}
\]

Conditional on E_J the representative spin law is EXACTLY the original G spin law: every block has one common sign, the internal energies are constant, and all old interaction energies are unchanged. This proves a representative-spin TV bound b e^{-2J}. For a normalized source X=M/a with |X|<=B, the difference of its q-th absolute moment is at most 2B^q b e^{-2J}. This will transfer every fixed moment in the sequence below. The GKS use is only pair-correlation monotonicity, not signed-Ursell bond monotonicity.

## 4. Explicit degree-three cubic routing

Every finite graph can first be expanded to maximum degree three. For a vertex of positive degree d, use a path of d port vertices, one old incident edge at each port, and source at its first port. An isolated vertex uses a singleton. The number b of internal edges is sum_v max(deg(v)-1,0). This is a strong-tree expansion, NOT an exact finite-J identification with G.

Here is an explicit nearest-neighbor embedding by subdivision for any finite graph of maximum degree three. Number its vertices i and put their images at (10i,0,0). Assign up to three incident half-edges distinct two-step spokes to (10i-2,0,0), (10i,2,0), and (10i+2,0,0). All spoke endpoints have distinct x coordinates. For edge e, raise both of its spoke endpoints vertically to height 10(e+1), move them in y to 4, and join them horizontally at that height and y=4. These moves give its wire.

Different edge routes have distinct horizontal heights. Their vertical risers have distinct x coordinates and y in {0,2}; horizontal crossings run at y=4. Their short y-segments have an x coordinate unique to their own half-edge. Thus wire interiors are pairwise disjoint and avoid all branch vertices. Each wire is simple and consists of nearest-neighbor steps. Retain ONLY the prescribed wire edges. Unused neighboring lattice vertices or edges are not silently added; the resulting graph need not be induced on its vertex set.

If an old edge with tangent t in (0,1) has routed length l, give each of its l edges coupling

\[
 k=\operatorname{atanh}(t^{1/l})<\infty.                 \tag{14}
\]

Theorem 1 applies exactly. All source weights remain at the representatives; subdivision vertices have zero source. Every interaction is now a nearest-neighbor interaction and maximum degree is at most three. This construction does not keep the couplings homogeneous, bounded uniformly in size, or at beta_c.

For a separate finite calibration, a degree-three graph whose edges are to have the same effective tangent can be routed with all wires of the same even length. The branch images all have the same parity, so every initial wire length is even. Choose an even L at least their maximum and add an extra excursion in the y>=4 region at its own height to the horizontal portion of each shorter wire, adding exactly L-l steps in increments of two. Distinct heights and the absence of risers at y>2 preserve disjointness. Applying this to K4 and assigning one common finite positive coupling k to every wire edge gives an effective homogeneous K4 tangent t=(tanh k)^L. The preceding all-t K4 gap is therefore realized EXACTLY on a homogeneous finite cubic subgraph. It is a finite strict gap, not the asymptotically vanishing-certificate example of the next section, and the graph still omits ambient interactions.

## 5. A non-Gaussian local-model sequence missed by the certificate

Start with the canonical critical Curie-Weiss graph on n>=3 vertices, K_n=1/n, with all n source weights equal to one. Replace each vertex by its n-1-port path and put J_n=n on all internal path edges. Then

\[
 b_n=n(n-2),\qquad
 \varepsilon_n\le4b_ne^{-2n}+2b_ne^{-n}=O(n^2e^{-n}).
 \tag{15}
\]

The estimate uses 1-x^k<=k(1-x), 1-tanh n<=2e^{-2n}, and sech n<=2e^{-n}. Route the resulting degree-three graph using Section 4, assigning couplings by (14), and call the finite nearest-neighbor graph H_n. Denote by w_n the source equal to one on its n specified representatives and zero on every other vertex. The graph is connected. Every retained interaction is positive and finite for each n. Source labels are the n representatives, independently sampled with the ACTUAL G-weighted law of H_n.

Put M_n^loc=sum_rep sigma_x and use its OWN variance to define delta_n^loc, C_n^loc and C_n^{sym,loc}. The preceding [exchangeable-gap theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/exchangeable-transport-gap.md), Sections 1--5, at blob `3c884e31998fc3c058417c750cf06839396a956b`, supplies the correctly normalized complete-graph limits. Combining its inspected proof with (10), (13), and exact subdivision gives

\[
 \boxed{n^{-3/4}M_n^{\rm loc}\Rightarrow Y,\qquad
 P(Y\in dy)=\frac{e^{-y^4/12}dy}{\int e^{-z^4/12}dz},}
 \tag{16}
\]

with convergence of every fixed absolute moment, and

\[
 \boxed{\delta_n^{\rm loc}\to\delta_*>0,\qquad
 \sqrt n\,\mathcal C_n^{\rm loc}\to2v_0,\qquad
 \sqrt n\,\mathcal C_n^{\rm sym,loc}\to2v_0.}           \tag{17}
\]

Here v_0=sqrt(12) Gamma(3/4)/Gamma(1/4), delta_*=(3/2)(1-v_0^(-2)). The classical quartic Curie-Weiss limit is attributed to Ellis--Newman; Chatterjee--Shao arXiv:0907.4450v3, Section 2/Theorem 2.1 confirms K=1/n and n^(3/4). It is not a new limit theorem claimed in this batch.

For the moment passage, |n^(-3/4)M_n^loc|<=n^(1/4). By (13), the difference from the complete-graph q-th absolute moment is at most 2 n^(q/4)b_n e^(-2n), which tends to zero for EVERY fixed q. Subdivision preserves the representative spin law exactly. No finite numerical data are used to infer (16)--(17). The complete-graph transport limit is C_n=C_n^sym~2v_0/sqrt(n); (10),(15) make its error o(n^(-1/2)).

The exchangeable input itself was rechecked as follows. Outside a fixed pair, one Q_ab visit has probability g_n and two visits probability at most 2g_n^2. Permuting the n-4 unmarked vertices permits an opposite-ordering coupling with cost between 2g_n-2g_n^2 and 2g_n+8g_n^2. Its full repeated-label contribution is at most 6/n, and its distinct-label coefficient tends to one when n g_n tends to infinity. The Gaussian-integral representation of exp(M^2/(2n)) gives the quartic scalar law with all moments; sqrt(n) g_n tends to v_0. Thus the input preserves the original source average and is not an assumption that transport is sharp. Its explicit construction is essential here.

Since delta<=Theta for every finite graph, liminf Theta_n^loc>=delta_*. The same local sequence therefore has persistent physical and independent enhanced contact, but both refined transport lower bounds vanish. It rules out a graph-uniform converse delta<=omega(C^sym), omega(r)->0, EVEN after restricting to connected degree-three nearest-neighbor subgraphs in Z^3. It does not rule out a converse under the much stronger fixed homogeneous critical-state and fixed smooth-source assumptions.

## 6. Consequence for the prescribed problem

The original graph has ALL nearest-neighbor edges, constant unit interaction at beta_c, and source f(x/N) for ONE fixed smooth f. The construction above has a changing thin network, many missing ambient edges, strongly varying couplings (some diverging with n), and source zero on the many routing and block vertices. Its normalization uses the number of designated representatives, not a proven cubic-lattice scaling dimension. No assertion about the original Gibbs marginal, Euclidean invariance, OS axioms or Möbius covariance follows.

The exact result does sharpen the diagnosis of the transport approach: arbitrary couplings can preserve both source-conditioned marginals while coordinating hidden wire excursions to avoid contact. Adding local vertices and nearest-neighbor geometry need not remove that freedom. In a genuine critical application, the missing input must constrain source-preserving deletion/exterior response or exploit the actual homogeneous spatial law. Another embedding or degree restriction alone does not do it. The independent enhanced-versus-physical reverse comparison is NOT refuted. Native spatial capacity spread remains a genuinely different route. No positive critical fourth-defect estimate is obtained in this batch.

## 7. Executed verification boundary

The new checker reconstructs sourced-plus-vacuum component laws with a direct TOTAL-current enumeration. At rational t=a/b the edge classes zero, positive-even and odd have common-denominator weights b^2-a^2, 2a^2 and 2ab; multiply by 2 to the number of support components. The omitted common factor is independent of the source and cancels. The factor comes from binary allocation of total-current copies subject to a feasible boundary, whose number is 2^(total_count-|V|+number_of_components). For total boundary ab feasibility is automatic on its support. Thus this enumeration sums all integer multiplicities, rather than truncating them. Independently summed high-temperature spin polynomials verify every retained pair partition and the physical fourth moment. The already validated exact rectangular-flow routine is imported unchanged after its hash is checked; it is a credited dependency, not a newly independent optimizer.

Four series fixtures include a three-edge wire, an unequal triangle, a square with every edge subdivided, and two K4 edges subdivided. They compare ALL retained fixed-pair laws after tracing, every conditional source-channel cost, both source contractions, and the entire conditional one-ended boundary-wire distribution at each available trace. The independent-contact change is retained as a negative control. Four strong-edge fixtures, including a two-edge internal tree, compare actual spin and full marked laws against the inflated K4 law, including hidden zero-source vertices and changing source masses. There are 245 ordered fixed-channel comparisons, 131 conditional cut-wire laws, 40 separate single-current law replays and 2,592 exact external-count density identities. The routing checker verifies simple nearest-neighbor paths with disjoint interiors, including equal-length K4 padding; its larger networks are geometry tests only, not spin/current enumerations.

All general contraction, lifting, uniform-error and asymptotic claims rely on the written proof, not on the small fixtures. Evidence is complete derivation, mathematical self-review and separately implemented exact finite checks, not independent-agent, referee or proof-assistant certification. No inherited verifier or expectation is modified. Only Ising 3.3.1 files belong to this batch; peers and repository instructions remain read-only. Ordinary Git transport was attempted and failed DNS. A complete repository checkout, its consistency run and central generated-view rebuild have not been obtained or claimed. Actual repeated checks, publication and read-back hashes are recorded separately after execution.
