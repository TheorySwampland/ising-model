# Two-port replacement and same-source overlap: designated nonauthor review

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Reviewer:** `/root/overlap_subdivision_review`.  
**Author:** `/root/repeated_sector_bounds`.

## 1. Verdict, frozen object and independence

**PASS for SOR1–SOR33 in the manuscript's precise finite-graph scope.** The two-port projection, exact additional-overlap formula, partition-interaction upper bound, path coefficients, conditional complete-graph construction, and articulation identities all survive independent reconstruction. No change to a mathematical statement, constant, source law or proof is required. The weak-transmission construction is approved as a conditional implication only: no network meeting its divergent premise has been produced. The universal same-source CO1 and the complete original three-dimensional problem remain OPEN.

The entire frozen manuscript was read, with no omitted return or unread proof section:

| Item | Reviewed object |
| --- | --- |
| Actual file | `/workspace/scratch/8adc72944d9b/same-source-overlap-revisit.md` |
| UTF-8 bytes | 33,577 |
| Literal LF | 528 |
| SHA-256 | `d1a78146d5979570206f6c40c5aa07d9880ab5fa508063af727c464065e426c0` |
| Git blob | `79851db16751bad231740225e0c1405f0baaf86b` |
| Mathematical labels | SOR1–SOR33 |

The author sent this exact freeze identity before the reviewer first opened the new manuscript. Its bytes and both hashes were independently checked before the first full read. Before that freeze the reviewer read only the task brief, rules, original problem and old sources; the reviewer neither opened the unfinished manuscript nor supplied any step of its formation. This is a nonauthor, nonblind proof review, not independent discovery of the author's result. The root's own reading is not counted as another designated review here.

Two interpretation points are made explicit in Section 12: the full Gaussian is a probe selected by the current research route, while the original target retains all real Schwartz tests; a zero effective one-point source uses SOR1's raw-zero convention. These clarify adoption of the unchanged frozen bytes and do not introduce new assumptions into SOR1–SOR33.

## 2. Rules, sources and actual reading boundary

The own-unit `ENTRY.md`, `input/problem.md` and `input/README.md` were read in full. The repository `AGENTS.md` was read through the GitHub plugin at the supplied exact blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`; no local rule file was available. `AGENTS2.md` was not read. No other unit, predecessor, repository rule, remote ref or Forum post was written.

The following old manuscripts and their indicated reviews were read completely, including separate reads to recover any initially truncated tool return. Their actual local identities were checked:

| Old source | Bytes | Git blob | Review reading |
| --- | ---: | --- | --- |
| `work/current-overlap.md` | 15,353 | `2a39967fcbdedaebbd4f9980b56d8ae45b0037d0` | Complete `msg/review-current-overlap.md`, blob `529ddaec346c9291192769c9bc4a51d9e207a6cc` |
| `work/vacuum-remainder.md` | 24,710 | `312368442b5a17f28a5d4bffe5090e8d60bc96e9` | Complete `msg/review-vacuum-remainder.md`, blob `4c700ddb5825bf14d7f12895f6d0e86716db442e` |
| `work/cycle-response.md` | 33,494 | `5d06af4454db46bb8221e930a08a7d7127522035` | Complete `msg/review-cycle-response.md`, blob `77e868a5d27cd8482109bd0a8c0d689e88dadcee` |

The DG interface was additionally read through DG14, including the complete fixed-mark switching proof, normalization, direct-source lower bound and the distinction between source removal and graph deletion. The actual `work/deletion-geometry.md` has 25,881 bytes and blob `6588e76bc55a0061e3d1ac96c1085ee57b11a698`, as recorded by the author. This review does not claim to have reread the full DG manuscript or its full review. The later `cycle-scale.md` was inspected only for navigation and is not a premise.

The adopted old inputs are the exact retained-mark law, DG one-point switching, the complete-component activity, the CO/VR identities and their inequality direction. The forest and CY theorems establish the credited frontier but are not used to justify arbitrary cyclic-network parity factorization. No additional peer monotonicity theorem, primary-paper result, search snippet or critical estimate was silently adopted through the old citations.

## 3. Same source, full components and all normalizers: SOR1–SOR3

The two experiments retain exactly
\[
\pi_w(a,b)=w_aw_bG_H(a,b)/V,
\qquad (\partial n_1,\partial n_3)=(a\triangle b,\varnothing),
\]
with an independent second copy and its own independent vacuum. The set is the full positive-support component. A repeated pair still has a physical root, although its parity boundary is empty. Positive even counts remain part of the component.

The coefficient convention is consistent throughout:
\[
D=-\kappa_4(M_w)/2,
\qquad \delta=D/V^2,
\qquad K_4=2\delta,
\qquad \mathscr R=V^2(I-\delta).
\]
Thus an unbounded ratio to \(\delta\) also refutes a comparison to the full normalized fourth deficit, with the stated factor two. No normalized quantity from a different source or graph is substituted for the original one.

For disjoint nonempty ordered \(A,B\), the old complete-component factorization gives
\[
Q(K=A)Q(K'=B)=\mu(A,B)r(A,B)^2,
\quad \sum\mu=1-\delta,
\quad I-\delta=\sum\mu(1-r^2).
\]
These are precisely the VR measures: \(\mu\) is the raw positive two-sourced-current avoidance measure, not the independent-component law conditioned on avoidance. Its mass is not one. Every partition is positive, so \(r>0\), and GKS gives \(r\le1\). The new proof neither reverses that direction nor divides by \(1-\delta\).

## 4. Exact arbitrary-network projection: SOR4–SOR7

The graph construction has the needed restrictions. Each network has two distinct retained terminals, no other retained vertex, disjoint interior vertices, and no external entrance into its interior. The coarse graph is simple; the union of these replacements remains simple. All interior source weights are zero. Disconnected vacuum components of a network are allowed and only contribute partition factors.

### Spin integration

Spin-flip symmetry makes a network's terminal weight a constant times \(1+q\sigma_u\sigma_v\). Summing over the two free terminal spins identifies its coefficient with \(q=G_B(u,v)\). Since this equals \(\tanh J_e\), independent integration over the interiors produces exactly the original coarse spin law. Consequently the entire retained spin marginal, all source moments, \(V,D,\delta\), and every ordered pair-prior weight agree. This is stronger than matching two moments and does not change any source weights.

### Counting the current restrictions

For one physical current whose sources lie in the retained vertex set, every internal network vertex has even current degree. The handshaking parity identity then forces the two terminal parities to agree. The restriction therefore has exactly one of the two boundaries \(\varnothing\) and \(\{u,v\}\). Their complete weight sums are
\[
Z_B,\qquad qZ_B.
\]
On an effective edge the corresponding sums are \(\cosh J_e\) and \(q\cosh J_e\). The quotient \(Z_B/\cosh J_e\) is the same in both sectors. Multiplying over all networks leaves a constant independent of the admissible coarse parity vector, whose vertex boundary is the prescribed original source set. This proves its exact coarse law. Given the vector, restrictions on different networks are independent because both the weights and the remaining constraints factor. This reasoning is valid with any number of internal cycles; it does not assume a unique parity solution inside a network.

For a sourced-plus-vacuum pair, declare a coarse edge open when its terminals connect in the union of its two restricted currents. If either terminal parity is odd, connection is forced by the two-source handshaking argument. If both are even, the restrictions are independent vacua, and fixed-mark switching gives port connection probability \(q^2\). On one effective edge two even currents occupy the edge with that same probability, since both counts vanish with probability \(\operatorname{sech}^2J_e=1-q^2\).

Thus the joint coarse parity and union-indicator law, not merely each open-edge marginal, agrees with the original current pair. The conditional independence needed for that joint assertion was supplied above. Reachability of retained vertices in the expanded graph is equivalent to coarse reachability, because there are no other network entrances. The retained root, including a diagonal root, therefore gives SOR7.

The text correctly limits the claim to this pair union and projection. It does not claim a deterministic preservation of each individual current's positive support. Its optional reconstruction of effective integer counts from the matching parity/union law is legitimate and is unnecessary for the theorem.

If \(q=0\), the ports belong to different positive-coupling components. The odd partition vanishes, each coarse union edge is closed, and two components entering through opposite ports cannot intersect inside that network. Assigning zero contribution is correct even if either port has a large vacuum decoration.

## 5. Conditional internal intersection and multiplicity: SOR8–SOR10

For independent double-vacuum components rooted at \(u\) and \(v\), each reaches the other terminal with probability \(q^2\). These two reach events are independent. Their union has probability \(2q^2-q^4\) and implies intersection at a terminal. On their complement the experiments remain independent under their separate closed-port conditions. Hence
\[
I_B^{\rm vac}=2q^2-q^4+(1-q^2)^2\alpha_B.
\]
The denominator is strictly positive for finite positive-connected networks, and \(0\le\alpha_B\le1\). Interchanging the terminals interchanges the two independent copies, so orientation causes no extra coefficient.

Now fix disjoint projected components \(A,B\). An expanded marked component can enter a network only through a terminal in its projection. An internal intersection therefore requires one terminal in \(A\) and the other in \(B\). If one component contains both terminals, the other contains neither and cannot enter. No network outside \(E(A,B)\) contributes.

For a crossing edge, the coarse union indicator in each copy must be closed; otherwise its two endpoints would belong to the same projected component, contrary to disjointness. This also forces all four restricted currents to have even terminal parity. Within that network, the fine component is exactly the local port component in a double vacuum conditioned not to connect the terminals. External excursions cannot add another entrance because the opposite terminal is absent from the projection.

Conditioning first on all coarse parities and union indicators makes the relevant fine restrictions independent across networks and across the two experiments. Their conditional intersection probabilities are the fixed \(\alpha_e\). The resulting product depends only on \(E(A,B)\), so subsequent averaging over the remaining coarse information preserves it. This independently proves
\[
I_{\widetilde H}-I_H
=\sum_{A\cap B=\varnothing}Q(A)Q(B)
\left[1-\prod_{e\in E(A,B)}(1-\alpha_e)\right].
\]
All crossing edges are retained exactly once in this product. There is no tree adjacency assertion, no single-edge assumption and no lost factor for ordered components. With no crossing edges the product is one, correctly giving zero increment. An unexpanded edge has \(\alpha=0\). The exact monotonicity \(I_{\widetilde H}\ge I_H\) is specific to this replacement and its zero-source interiors.

## 6. Partition direction and uniform transmission condition: SOR11–SOR14

Delete the direct \(A\)-to-\(B\) edges to form \(H_0\). The partitions of \(H\setminus A\), \(H\setminus B\) and \(H\setminus(A\cup B)\) do not change. In the full graph, restoring one edge multiplies the current partition by
\[
\cosh J_e\,[1+q_eG_{\rm previous}(u,v)]\ge\cosh J_e.
\]
GKS applies at every restoration. Together with the old \(r_{H_0}\le1\), this proves the required direction
\[
r_H(A,B)^2\le\prod_{e\in E(A,B)}(1-q_e^2).
\]
Reversing this inequality would invalidate the new bound; the manuscript uses the correct direction.

Put \(x_e=q_e^2/(1-q_e^2)\) and \(b_* =\max\alpha_e/x_e\), excluding zero transmissions with their zero contributions. Every quantity is nonnegative. The complete chain is
\[
1-\prod(1-\alpha_e)
\le\sum\alpha_e
\le b_*\sum x_e
\le b_*\bigl[\prod(1+x_e)-1\bigr]
\le b_*(r^{-2}-1).
\]
The third inequality follows by expanding the product and retaining its linear terms. Multiplication by the actual independent-component weight \(\mu r^2\) and summation gives exactly
\[
I_H\le I_{\widetilde H}\le I_H+b_*(I_H-\delta).
\]
No unweighted number of crossing edges remains. This is the point that pays arbitrary coarse multiplicity.

If the positive contributing replacements have \(q_e\ge q_0>0\), then \(b_*\le q_0^{-2}-1\), giving SOR13. Small transmissions on unexpanded edges cause no problem because their \(\alpha_e\) vanish. With no contributing positive edges, \(b_*=0\). When \(\delta=1\), the old \(\mu\) has zero mass, both overlaps are one, and the formula is literal.

An independently proved coarse bound \(I_H\le C\delta\) consequently transfers with constant \(1+q_0^{-2}(C-1)\). Its dependence on \(q_0\) is explicit and cannot be represented as a universal arbitrary-graph constant. No coarse reverse comparison is proved by SOR14 itself.

## 7. Paths and all coefficients: SOR15–SOR19

For a vacuum pair on a path the even parities are fixed, so the edge occupancies are independent Bernoulli variables with probabilities \(p_j=t_j^2\). Write \(P=\prod p_j=q^2\), \(s=\sum(1-p_j)\), and \(a_i=\prod_{k<i}p_k\).

If the first closed edge of the left copy is \(i\), its occupied vertex tail ends at vertex \(i-1\). If the right copy's last closed edge is \(j\), its occupied tail begins at vertex \(j\). Thus their intersection requires \(j<i\), not \(j\le i\). The first case has weight \(a_i(1-p_i)\). For the right copy all edges from \(i\) onward must be open and at least one earlier edge closed, giving weight \((P/a_i)(1-a_i)\). Their product is \(P(1-p_i)(1-a_i)\). Summing and using \(\sum a_i(1-p_i)=1-P\) gives
\[
P\{s-(1-P)\}
\]
before the separate closed-port conditioning, whose probability is \((1-P)^2\). This proves SOR16, including its denominator and the absence of an additional orientation factor.

Two analytic endpoint checks are useful. For one edge, \(s=1-P\) and \(\alpha=0\). For two edges, the numerator becomes \(P(1-p_1)(1-p_2)\), exactly the event that the left copy uses its first edge and closes the second while the right copy closes the first and uses the second. Their meeting vertex is the sole internal vertex.

The bounds \(1-P\le s\le-\log P\) give the stated \(\alpha_\infty\). To check the stronger estimate, set
\[
g(q)=q^{-1}-q+2\log q,
\qquad g'(q)=-(1-q)^2/q^2\le0,
\quad g(1)=0.
\]
Thus \(-2\log q\le q^{-1}-q\) on \((0,1)\). Substitution into the numerator gives exactly \(\alpha_\infty(q)\le q/(1+q)<1/2\). In particular \(\alpha_{\rm path}/q\le1\), which excludes the later divergent premise for all finite paths and all varying path parameters.

For fixed \(q\), equal segments give \(s=L(1-q^{2/L})\to-2\log q\). They approach the supremum allowed by the upper bound. The coarse component probabilities are fixed by SOR5–SOR7, and the sum over \(A,B\) is finite for a fixed coarse graph, so termwise convergence proves SOR18 without an infinite-source or thermodynamic argument. Zero-transmission networks retain the earlier zero-contribution convention.

Finally,
\[
1+\alpha(1-P)/P=s/(1-P)
\le -\log P/(1-P).
\]
The last function decreases on \((0,1)\), because its derivative has numerator \(1-1/P-\log P\le0\). The maximum over \(P\ge q_0^2\) is therefore \(-\log(q_0^2)/(1-q_0^2)\). Substitution into the already established SOR12 yields SOR19 with the stated constant. The proof covers coarse cyclic edges; the internal path parity argument does not impose a forest condition on the coarse graph.

## 8. The conditional genuine same-source lift: SOR20–SOR24

The assumed input is precisely an actual network family with \(\alpha_B/q_B\to\infty\). It is not supplied by the manuscript. Since \(\alpha_B\le1\), such a family must have transmissions tending to zero, so the later restriction \(q\le1/8\) is available. The construction is then explicit for each such network.

For
\[
m=\lfloor(4q)^{-1}\rfloor+1,
\quad H_m=K_m,
\quad J=\operatorname{arctanh}q,
\quad w_i=1,
\]
one has \(m\ge3\), \((m-1)q\le1/4\), and \(m\ge(4q)^{-1}\). The high-temperature path bound is justified as written: every edge subset with boundary \(\{x,y\}\) contains a simple joining path; removing it leaves an even edge subset. Dropping disjointness restrictions on the remainder enlarges the positive sum and yields the full even-subgraph partition. Overcounting paths is an upper bound, not an identity. Summing simple paths from a fixed vertex on \(K_m\), bounded by \((m-1)^\ell\) at length \(\ell\), gives
\[
F_i\le\sum_{\ell\ge0}[(m-1)q]^\ell\le4/3,
\qquad m\le V\le4m/3.
\]
The diagonal correlation supplies the lower bound on \(V\).

The fourth-deficit bound uses only the old direction \(\delta\le I\) and the independent overlap union bound:
\[
D\le V^2I
\le V^2\sum_iQ(i\in K)^2
=\sum_iF_i^4
\le m(4/3)^4.
\]
Consequently \(0<\delta\le(4/3)^4/m\le(1024/81)q\). The strict lower inequality follows from the old direct-source bound \(D\ge\sum_iw_iF_i^3>0\). This argument does not assume a Curie–Weiss asymptotic, a critical exponent, or a small fourth cumulant obtained by approximation.

The singleton probabilities are actual probabilities under the complete original source law. The internal singleton activity is exactly one, including its diagonal physical mark, so
\[
Q(K=\{i\})=Z_{H_m\setminus\{i\}}^2/(VZ_{H_m}^2).
\]
The current partition is the spin partition divided by \(2^{|V|}\); therefore integrating one spin gives the stated multiplier \(E\cosh(J\sum_{j\ne i}\sigma_j)\), with no extra factor two. Since
\[
J/q\le(1-q^2)^{-1}\le4/3,
\quad (m-1)J\le1/3,
\]
the multiplier is at most \(\cosh(1/3)\). Together with \(V\le4m/3\), this yields \(Q(K=\{i\})\ge3\operatorname{sech}^2(1/3)/(4m)\).

After replacing every coarse edge by a copy of the hypothesized network, distinct projected singletons \(\{i\},\{j\}\) have exactly one crossing network. SOR10 supplies its conditional extra hit probability \(\alpha_B\). There are \(m(m-1)\) ordered choices, giving
\[
I_{\widetilde H_m}
\ge \frac9{16}\frac{m-1}{m}\operatorname{sech}^4(1/3)\alpha_B
\ge\frac9{32}\operatorname{sech}^4(1/3)\alpha_B.
\]
Division by the unchanged strictly positive \(\delta\) gives coefficient \(729/32768\) in SOR24. Every source pair sector remains in the original law; using singleton events for a lower bound does not condition or replace that law. The expanded source is also diffuse in the stated sense \(\max_x w_x/\sqrt V\le m^{-1/2}\to0\).

Thus the conditional implication really would refute universal finite-graph CO1, including its factor-two convention. It does not assert an actual counterexample or prove its network premise. Growing degree, varying couplings and source-free auxiliary interiors keep this implication separate from the prescribed three-dimensional fixed-coupling model.

## 9. One-articulation projection with all source sectors: SOR25–SOR26

Let the two graphs meet only at \(v\). A nonnegative source split assigns its original common-vertex weight once; alternatively its linear expansion can be tracked by a nonnegative split between the two sides. Spin-flip symmetry makes the integrated weight of either side independent of the sign of \(\sigma_v\). Each side retains its free marginal, and the sides are conditionally independent given that spin.

For \(X_i=M_{w_i}\), this gives
\[
E[X_i\mid\sigma_v]=\sigma_v F_i,
\qquad E[X_i^2\mid\sigma_v]=V_i,
\qquad E[X_1X_2]=F_1F_2.
\]
SOR25 and its effective variances follow directly. The missing projection mass is nonnegative because \(F_j^2\le V_j\) by Cauchy–Schwarz.

The three pair sectors in the projection have the correct raw coefficients:

1. Both source marks on the retained side give its original sourced-plus-vacuum experiment. The other side is vacuum and cannot connect distinct retained components through one vertex.
2. One mark on each side has current boundaries transferred through \(v\), while its correlation factors as \(G_i(a,v)G_j(v,b)\). Summing the outside mark gives \(F_j\) in each of the two orders, including a mark physically equal to \(v\).
3. Both marks on the outside side reach \(v\) with total raw mass \(F_j^2\), by the exact fixed-mark switching identity. Their independent retained-side restriction is a double vacuum rooted at \(v\) on this hit event. This is the effective diagonal source coefficient. On its complement the projection is empty.

Current restrictions factor because the parity at the sole articulation is forced by the exclusive-side source parities; there is no additional interface choice left to correlate the restrictions. These three sectors sum to the raw law of \(w_i+F_j\delta_v\), proving SOR26 with precisely its factor \(V_i(\widetilde w_i)/V_H\). Repeated roots and zero effective sources are not discarded.

## 10. Matching overlap and cumulant subtraction: SOR27–SOR30

If two complete components intersect in both sides, each connects their two intersection locations through \(v\). Conversely, if both components contain \(v\), they intersect in both sides. Thus the intersection of the two side-hit events is exactly the common-root event, whose probability is \(F^4/V_H^2\). Applying SOR26 independently to the two copies proves the raw overlap identity with one subtraction of \(F^4\).

The fourth-cumulant subtraction was checked separately. Conditional independence gives
\[
E[X_1^2X_2^2]=V_1V_2,
\qquad E[X_1X_2]=F_1F_2.
\]
The corresponding \(2+2\) fourth kernel is \(F_1^2F_2^2\); its smearing multiplicity is six. The \(3+1\) kernel is \(F_2A_1\), and the other orientation is \(F_1A_2\), each with multiplicity four. Hence
\[
D_H=D_1+D_2+4F_2A_1+6F_1^2F_2^2+4F_1A_2.
\]
The repeated-label identities on one side yield
\[
D_i(w_i+s\delta_v)
=D_i+4sA_i+6s^2F_i^2+4s^3F_i+s^4.
\]
Adding these polynomials at \(s=F_j\) and subtracting \((F_1+F_2)^4\) leaves exactly the preceding expression. This independently proves SOR28, so subtracting from the overlap identity gives the raw remainder addition SOR29.

For \(m\) branches, any intersection of at least two side-hit events is the same common-root event. Its total inclusion-exclusion coefficient is \(-(m-1)\), giving the overlap part of SOR30. The cumulant part also has that coefficient. One direct check is to write \(Y_i=\sigma_vX_i\). Their laws are independent of \(\sigma_v\), and the \(Y_i\) are mutually independent. With \(F=\sum_iEY_i\), ordinary cumulant addition gives
\[
D_H=F^4-2F\sum_i\kappa_3(Y_i)-\tfrac12\sum_i\kappa_4(Y_i).
\]
The effective source on branch \(i\) makes its corresponding variable \(Y_i+F-F_i\) have mean \(F\), with the same third and fourth cumulants. Summing its raw defect therefore counts \(F^4\) exactly \(m\) times, proving the stated subtraction. This verifies the finite iteration and all multiplicities without a distinct-label restriction.

Moving source weight at the common vertex from one branch to another changes its \(F_i\) by the same amount; the effective weight \(w_i(v)+F-F_i\) is unchanged. Thus the result does not depend on how that original weight was assigned.

## 11. Zero-source attachments and the rooted-margin failure: SOR31–SOR33

For a zero-source attached side, the effective source is \(F\delta_v\). When \(F>0\), both physical marks are \(v\), every sampled component contains \(v\), and two such components overlap with probability one. Its variance is \(F^2\), and its raw defect and overlap are both \(F^4\). When \(F=0\), SOR1's raw-zero convention gives the same raw values without defining a normalized component law. Substitution into SOR25, SOR27 and SOR28 proves SOR31 in both cases.

The geometric explanation is exact: any intersection inside a one-port decoration forces both original components to contain its attachment vertex. Therefore it cannot create an intersection absent from the retained graph. Applying the unchanged projection to each of two separately specified terminal roots also preserves the double-vacuum intersection in SOR8, its port connection probability and hence \(\alpha\). This justifies the exclusion of arbitrary zero-source one-port decorations of paths from the divergent \(\alpha/q\) mechanism.

For source-bearing branches, summing \(\mathscr H_i\le C D_i\) and using the \((m-1)F^4\) subtractions gives exactly
\[
I_H\le C\delta_H+(C-1)(m-1)F^4/V_H^2.
\]
The extra term has not been paid by SOR29 and cannot be dropped.

On the proposed single-edge rooted test, direct expansion gives
\[
D=\alpha^4+\beta^4+4t\alpha\beta(\alpha^2+\beta^2)
  +6t^2\alpha^2\beta^2,
\qquad F_v=\alpha+t\beta.
\]
Their difference is the SOR33 polynomial
\[
D-F_v^4=4t(1-t^2)\alpha\beta^3+(1-t^4)\beta^4.
\]
The previously proved raw remainder is \(2t^2(1-t^2)\alpha^2\beta^2\). At fixed \(0<t<1\) and \(\beta>0\), its ratio to that positive margin is asymptotic to \(t\alpha/(2\beta)\), hence diverges. This is a correct counterexample to the rooted-margin strengthening. It leaves the actual forest comparison and CO1 intact.

## 12. Scope clarifications and final adoption boundary

At frozen line 507, Section 8 says the prescribed original model has a “positive full Gaussian source.” The root confirmed during this review that the full Gaussian is the fixed probe selected by the current response/overlap route, not an alteration of `input/problem.md`. This sentence is adopted with that explicit interpretation. The related line 228 warning about setting internal weights to zero concerns that probe. The original mathematical target still includes every real Schwartz mixed moment, and a theorem for a selected nonnegative probe cannot replace those quantifiers.

At frozen line 473, the statement that a one-point effective source has normalized overlap one is applied when \(F>0\). Its \(F=0\) case is governed by the manuscript's already explicit SOR1/SOR26 raw-zero convention. SOR31 itself is valid without a positivity assumption on \(F\), as shown above. These two interpretation points require no amendment of the frozen mathematics; a reception note can record them explicitly.

The new unconditional results are the exact finite two-port projection and internal-overlap formula, their partition-interaction bound, the explicit path formulas and stability, and the articulation identities. The comparison after replacement requires its effective-transmission lower bound and an independently paid coarse comparison. The complete-graph result requires an actual family with divergent \(\alpha/q\), which remains missing. Neither result bounds the original general-graph partition remainder universally.

The internal vertices are source-free by hypothesis. The note supplies no procedure that removes a positive original probe from lattice sites while preserving the required source law. Its varying-coupling, growing-degree conditional graphs are not the original nearest-neighbor free boxes. Its fixed-coarse auxiliary limit is not a full real-mesh field limit.

No actual critical positive fourth amplitude, non-Gaussian limiting law, fixed pure-power normalization, unique full real-mesh limit, all-Schwartz mixed-moment convergence, full scalar OS axioms or clustering, separated-point smooth kernels, or complete finite-image Möbius/SCT covariance follows. The manuscript correctly leaves the complete original problem OPEN.

## 13. Verification record

All proof checks above are analytic reconstruction of the frozen general-parameter identities, including the path first/last-closure count, the high-temperature path bound, singleton normalization, ordered-pair coefficient, and articulation cumulants. No simulation, current enumeration, floating-point scan, symbolic checker, old mathematical checker or external-paper audit was run. Administrative byte/hash checks used `uv run python` as required and are not mathematical test evidence.

Only this scratch review file was written by the reviewer. The author manuscript and all old sources were left unchanged. The root may adopt SOR1–SOR33 with the exact conditions and scope recorded here; this PASS is not a vote that CO1 or the original three-dimensional target has been solved.
