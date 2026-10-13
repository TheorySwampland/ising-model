# Batch 044: exact cut comparisons and the cactus support characterization

Unit: **Ising 3.3.7**. Mathematical authors and formation contributors: **root / Lacia and audit_response**. Scientific status: the complete DPS044 v1 has received one new complete noncontributor review by peer032, scoped **PASS**, and both contributors have actually accepted that review. There were no mathematical or source revisions. This report does not record a future publication or a future reading of this report.

## 1. Outcome and relation to the original target

This batch resolves a finite graph-class question and an exact comparison interface. It does **not** resolve the original three-dimensional nearest-neighbor critical Ising problem: a fixed normalization for an all-real-mesh non-Gaussian conformal scaling limit, the required Schwartz moments and complete OS/conformal properties remain OPEN.

For finite simple graphs at zero field and free boundary, the two compared laws use the **same** nonnegative, finite, possibly nonuniform edge couplings. The first is the support of two independent vacuum currents; the second is FK with cluster weight two. The accepted conclusions are:

- On every such graph, every principal downset in the vertex-partition order has at least as much double-current probability as FK probability. Its two probabilities and their comparison are explicit.
- On at most three vertices, all partition upper sets are checked directly and a finite monotone partition coupling is constructed. Every such simple graph is already a cactus; this calculation is a consistency check inside that class, not another extension of the covered graph class.
- On every cactus, an explicit coupling puts the entire double-current edge support inside the FK support, for every finite nonnegative coupling assignment.
- Conversely, every noncactus finite simple graph has **some** finite strictly positive coupling assignment for which an increasing support event has larger double-current probability. Thus the universal-support graph class is exactly cactus.

General stochastic domination of the **vertex partitions** on arbitrary graphs is still unresolved here. A support obstruction is not a partition obstruction. No infinite-volume, critical-lattice, source-conditioned or physical-plane response consequence is asserted.

The complete proofs are in [DPS044](../work/double-current-fk-partition-small-classes.md), eight sections and DPS1–26. The [new complete review](../work/review-double-current-fk-partition-small-classes.md) and [actual author handoff](../msg/double-current-fk-partition-small-classes.md) bind the exact objects recorded in §8.

## 2. Same-coupling finite laws and all normalizers

Let \(G=(V,E)\) be finite and simple. Every unoriented edge is counted once. For \(0\le J_e<\infty\), put
\[
x_e=\tanh J_e,\qquad p_e=1-e^{-2J_e}=\frac{2x_e}{1+x_e}.
\]
The current weight is \(\prod_eJ_e^{n_e}/n_e!\), with \(0^0=1\), and each current has empty parity boundary. An edge of coupling zero is absent almost surely. Let \(\mathsf D_J\) denote the union-support law of two independent such currents and \(\phi_J\) the free FK law with edge parameters \(p_e\) and cluster weight two. Isolated vertices are included in every vertex partition.

For an induced vertex set \(S\), the vacuum current normalizer is
\[
Z_0(S)=\sum_{\partial n=\varnothing\text{ on }G[S]}
             \prod_e\frac{J_e^{n_e}}{n_e!}
=2^{-|S|}\sum_{\sigma\in\{-1,1\}^S}
             e^{\sum_{uv\in E(G[S])}J_{uv}\sigma_u\sigma_v},
\qquad Z_0(\varnothing)=1.
\]
The spin **average**, rather than an unnormalized spin sum, is essential. Expanding the exponentials and averaging the spins retains exactly the empty-boundary currents. All series converge absolutely because the graph and couplings are finite.

Let \(\ell_x\) be the even-subgraph law with weight \(\prod_{e\in\eta}x_e\), and \(Z_\ell\) its normalizer. Summing the odd and even multiplicities gives the actual current parity law \(\ell_x\). Conditional on all parities, counts are independent; an even edge is positive with probability \(1-\operatorname{sech}J_e\), and an odd edge is already present. Hence
\[
\mathsf D_J=\mathcal L(\eta_1\cup\eta_2\cup B_{x^2}),
\qquad
\phi_J=\mathcal L(\eta\cup B_x),
\]
where all parity samples and the indicated Bernoulli edge sets are independent. The double-current Bernoulli parameter is \(1-\operatorname{sech}^2J_e=x_e^2\). Neither formula substitutes a current at \(2J\) for the specified law.

For the FK formula, the number of even edge subsets of a fixed \(\omega\) is \(2^{|\omega|-|V|+k(\omega)}\), as verified by leaf elimination on a spanning forest. Each such subset has the same contribution \(\prod_{\omega}x_e\prod_{E\setminus\omega}(1-x_e)/Z_\ell\), giving exactly FK's open-to-closed weight ratio. The full FK normalizer is
\[
\mathcal Z_{\mathrm{FK}}(G)
=2^{|V|}e^{-\sum_eJ_e}Z_0(G).
\]
Indeed, summing spins constant on open clusters gives edge brackets
\((1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}
 =e^{-J_e}e^{J_e\sigma_u\sigma_v}\).
These formulas retain all isolated-vertex factors and permit zero couplings directly.

## 3. What every deterministic partition cut proves

Write \(\Pi(\omega)\preceq\pi\) when every connected component of \(\omega\) lies inside a block of the deterministic partition \(\pi=\{S_1,\ldots,S_k\}\). This is refinement order. The event is exactly that all edges crossing different blocks are absent. Define
\[
s_\pi=\sum_{\substack{uv\in E\\u,v\text{ in different blocks}}}J_{uv},
\qquad
R_\pi=\frac{\prod_iZ_0(S_i)}{Z_0(G)}.
\]
For currents, forced zero crossing counts have weight one and leave independent vacuum sums on the blocks. For FK, closed crossing edges contribute \(e^{-2s_\pi}\). Substitution of the normalizers above proves the exact formulas
\[
\mathsf D_J(\Pi\preceq\pi)=R_\pi^2,\qquad
\phi_J(\Pi\preceq\pi)=e^{-s_\pi}R_\pi.
\]
For each spin assignment the crossing interaction is at most \(s_\pi\). Bounding that factor before taking the uniform spin average gives
\[
Z_0(G)\le e^{s_\pi}\prod_iZ_0(S_i),
\quad R_\pi\ge e^{-s_\pi},
\quad \mathsf D_J(\Pi\preceq\pi)\ge\phi_J(\Pi\preceq\pi).
\]
No independence of the original coupled spin law is assumed: block factorization occurs only after the crossing factor is removed or bounded.

Principal downsets are not a sufficient set of stochastic-order tests. On the abstract three-point partition lattice, put mass \(1/3\) at bottom and \(2/3\) at top for a law \(\lambda\), and mass \(1/3\) at each of the three pair states for \(\zeta\). Every principal downset has at least as much \(\lambda\)-mass as \(\zeta\)-mass, whereas the upper set consisting of top alone has masses \(2/3\) and \(0\). This is a logical counterexample between abstract partition laws, not an Ising counterexample.

## 4. All three-vertex upper sets, with the inclusion of graph classes made explicit

Fill missing edges with zero coupling. For three vertices, write
\[
x=\tanh J_{ab},\quad y=\tanh J_{bc},\quad z=\tanh J_{ca},
\quad T=xyz,\quad Z=1+T,\quad
s=xy+xz+yz,\quad s_2=x^2y^2+x^2z^2+y^2z^2.
\]
The only parity states are empty and the full triangle, with weights \(1,T\). The probabilities of the one-block partition are therefore
\[
c_F=\frac{s-T}{Z},\qquad c_D=\frac{2T+s_2-T^2}{Z^2}.
\]
The denominators retain the one- and two-parity-sample normalizations. Direct expansion gives
\[
Z^2(c_F-c_D)
=xy(1-z)(1-xy)+xz(1-y)(1-xz)+yz(1-x)(1-yz)\ge0.
\]
For a fixed pair, the actual connection probabilities are
\[
\phi_J(a\leftrightarrow b)=\frac{x+yz}{1+xyz}=:r_{ab},
\qquad
\mathsf D_J(a\leftrightarrow b)=r_{ab}^2\le r_{ab}.
\]
The last inequality follows from \(1+xyz-x-yz=(1-x)(1-yz)\ge0\). The other pairs are obtained by permutation.

Every nonempty proper upper set is top together with a subset of the three pair states. Zero pair states uses the displayed top inequality; one uses a pair-connection event; two is a nonisolation event, whose complement is a principal downset; three has the discrete partition as complement, again a principal downset. Thus all upper sets have been checked, not only pair connections.

An explicit partition coupling follows by first matching top mass and the minimum of the two masses at each identical pair state. If \(d_i,f_i\) are the pair masses, the upper-set inequality for top and \(\{i:d_i>f_i\}\) gives \(\sum_i(d_i-f_i)_+\le c_F-c_D\). Send that excess double-current pair mass to FK top; all remaining double-current mass is bottom and can be sent to the remaining FK states. Every assignment coarsens the partition.

This calculation includes zero-coupling cases. One or two vertices are immediate from the empty support or the Bernoulli probabilities \(x^2\le x\). Since every simple graph on at most three vertices is a cactus, this direct result is contained in the stronger support coupling below.

## 5. Explicit nonuniform support coupling on all cactus graphs

First take one simple cycle and let \(X=\prod_ex_e<1\). Its even subgraph is empty or the whole cycle. Writing \(C\) for closed support edges, the actual nonempty-cut probabilities coincide:
\[
\phi_J(C\ne\varnothing)=\frac{1-X}{1+X}
=\frac{1-X^2}{(1+X)^2}
=\mathsf D_J(C\ne\varnothing)=:\alpha.
\]
Conditional on nonemptiness, FK cuts are Bernoulli with parameters \(1-x_e\), conditioned to be nonempty; double-current cuts have parameters \(1-x_e^2\) with the same conditioning.

Under an unconditioned product reference law, let \(C_1,C_2\) be independent Bernoulli-\((1-x_e)\) cut sets. Condition their union to be nonempty. Use \(C_D=C_1\cup C_2\), and use \(C_F=C_1\) if \(C_1\ne\varnothing\), otherwise \(C_F=C_2\). For every nonempty \(S\), its conditional FK candidate mass is
\[
\frac{\mathbb P(C_1=S)+X\mathbb P(C_2=S)}{1-X^2}
=\frac{\mathbb P(C_1=S)}{1-X}.
\]
This is exactly the required FK conditional law. The union is exactly the required double-current conditional law, and \(C_F\subseteq C_D\).

Use this conditional construction with probability \(\alpha\), and give both supports the entire cycle with probability \(1-\alpha\). Taking complements yields the complete correct support marginals and \(\omega_D\subseteq\omega_F\). Finite couplings ensure valid denominators; if some coupling is zero, \(X=0\) and the same construction applies directly.

On a cactus, every even edge subgraph is a union of its edge-disjoint simple cycles. To see this, repeatedly extract a simple cycle from any nonempty even component and remove it; even degrees persist and the finite procedure terminates. The cactus condition identifies every extracted cycle with one of the distinct cycle blocks. Conversely their unions are even, including at articulation vertices. Thus
\[
Z_\ell=\prod_{\text{cycles }C}(1+X_C),
\]
and parity occupations of distinct cycles are independent with probabilities \(X_C/(1+X_C)\). Bridges never occur in a parity subgraph. The Bernoulli factors also split over disjoint edges.

Couple each cycle by the construction above and each bridge by one uniform variable giving Bernoulli inclusion \(x_e^2\le x_e\). Take all block couplings independently. This gives the full correct joint marginal laws, not just separately correct block marginals. Their unions satisfy support inclusion. Disconnected components and isolated vertices cause no further constraint.

## 6. Why cactus is exactly the universal-support graph class

If a finite simple graph is not a cactus, two distinct simple cycles share an edge. The second has an edge outside the first. Take an excursion on the second between consecutive visits to vertices of the first, containing such an outside edge. Its endpoints are distinct and its interior avoids the first cycle. Together with the first cycle's two arcs it gives a theta subgraph with three internally vertex-disjoint paths.

Each path has length at least one; simplicity permits at most one length-one path. Assign finite positive couplings to theta edges and zero to all other edges. Set
\[
u=\prod_{e\in P_1}\tanh J_e,\quad
v=\prod_{e\in P_2}\tanh J_e,\quad
w=\prod_{e\in P_3}\tanh J_e,\quad Z=1+uv+uw+vw.
\]
Parity at the degree-two interior vertices makes each path either entirely even or entirely odd, and the common endpoints permit zero or two odd paths. A length-one path has no interior constraint and is already one occupancy variable, so the same argument applies. The parity weights are \(1,uv,uw,vw\); all three products lie strictly between zero and one.

Let \(H_\theta\) be the increasing event that at least two of these **specified** paths are fully open. A nonempty parity sample forces this event. When parity samples are empty, the disjoint paths complete independently with probabilities \(u,v,w\), or \(u^2,v^2,w^2\). The actual probabilities are
\[
\phi_J(H_\theta)=\frac{2(uv+uw+vw-uvw)}{Z},
\]
\[
\mathsf D_J(H_\theta)
=\frac{Z^2-1+u^2v^2+u^2w^2+v^2w^2-2u^2v^2w^2}{Z^2}.
\]
Their difference factors exactly as
\[
\mathsf D_J(H_\theta)-\phi_J(H_\theta)
=\frac{2uvw(1-u)(1-v)(1-w)}{Z^2}>0.
\]
This is the DFO theta calculation with the path-length extension paid explicitly, not obtained by silently changing the former statement.

All support-event probabilities on a fixed finite graph are quotients of finite polynomials in \(x_e\), with positive denominators \(Z_\ell\) or \(Z_\ell^2\). They are continuous in finite edge couplings. Keep the theta couplings fixed and raise each outside coupling to the same sufficiently small \(\varepsilon>0\); the strict difference for the fixed event \(H_\theta\) persists. If there are no outside edges, the initial assignment is already strictly positive.

Writing \(\preceq_{\rm edge}\) for stochastic support inclusion, the accepted characterization is therefore
\[
G\text{ is cactus}
\iff \bigl[\ \forall\,J\in[0,\infty)^E,\ 
                  \mathsf D_J\preceq_{\rm edge}\phi_J\ \bigr]
\iff \bigl[\ \forall\,J\in(0,\infty)^E,\ 
                  \mathsf D_J\preceq_{\rm edge}\phi_J\ \bigr],
\]
where every component of each coupling vector is finite. On a noncactus graph the proof constructs a bad assignment. It does **not** prove failure for every assignment, or for homogeneous coupling on the entire graph.

## 7. Limits, source credit and the remaining original-model interface

Full support and vertex partition are different observables. A spanning tree and a connected cyclic support can induce the same partition, while \(H_\theta\) or cyclicity distinguishes their supports. Neither the theta obstruction nor the universal support characterization is a counterexample to general partition domination. The exact principal-downset formulas and individual pair comparisons also do not establish that domination. No meet-of-independent-FK-partitions identity or double-current FKG property is assumed.

The classical support representations are credited to the primary context in Frederik Ravn Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, [arXiv:2006.15897v2](https://arxiv.org/pdf/2006.15897v2), formulas (2)–(4) and the displayed later comparison arguments. Audit_response's actual prior PDF-text read was LF0–451 during the DFO review. Peer032 separately records his own prior necessary ranges in the DPS review. Neither record is a whole-paper or image-pixel reading.

Own [DFO](../work/double-current-fk-support-obstruction.md), blob 5d91c7ea7391ae48fb69445b58cf8659984307c7, is the exact theta antecedent; its previously complete review and actual accepted handoff retain their original scope. DPS provides every finite normalization and coupling argument anew for this object's full audit. The separately read Hansen–Jiang–Klausen agreement-domain \(2J\) representation is contextual only, not a same-\(J\) domination premise. No exhaustive novelty search or historical-priority claim is made.

The nearest original-model question remains a **same-positive-source averaged** transfer from augmented four-current collisions to native two-current meeting or deletion loss on graphs with overlapping loops. The present cactus theorem neither supplies that transfer nor transports a forest result back to the full cubic law. Diagonal source marks, the original source normalizer and the actual source law must remain intact in that separate problem. The brief source-averaged exploration during review waiting is not an adopted new theorem in this report.

No assumption H2, Gaussian branch or energy hypothesis is used in the finite results, and none of those hypotheses is established here. The original critical field's fixed normalization, all-real mesh limit, Schwartz moments, non-Gaussianity and full OS/Möbius–special-conformal requirements remain unpaid. The accepted result is the finite comparison and graph-class characterization itself.

## 8. Exact reviewed objects and actual acceptance record

| Object | Bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| Main, eight sections / DPS1–26 | 24,097 / 310 | 50101c1def2e854c969f840544d00a5bbdedcaba | 40d19c53330fa8b5a02690970aea96d589464d68c0ca244a44d9528c43533ccf |
| New complete peer032 review, eleven sections | 22,429 / 148 | 746f83ea3ab599cad321ec6c0945cb9576b9cb52 | be074b7f83ea02fd4ebb1a83768bc56a98c369008a768fbc4625498d1cdb6006 |
| Final accepted handoff | 12,988 / 83 | 3b162de9ecf4713a40d8185de49ad339984593ea | ecf02674a27498990c1fbe951fd209eefc8538d39fdc699c2e93a48d779434de |
| Exact original pre-review prefix | 10,258 / 69 | febc77657f27394d38dd4a4ceed5147ce5344252 | 3b702ce9e5b05822d92595cb583377fb373d68b97f139fec2af4ad5de225d8a3 |

Audit_response actually read the final main LF1–170/171–310, followed by its metadata and the separate clock **2026-10-13 03:53:24 UTC**. The saved 69-LF handoff was then read completely; both complete identities and the separate clock **03:55:00 UTC** completed the author freeze. Root's whole main and handoff reading and metadata check were followed by **03:56:08 UTC**. Those are contributor readings, not independent votes.

Peer032 performed this object's sole new complete noncontributor review, covering every DPS1–26 display, all unnumbered proofs and the whole submitted handoff. His complete saved review readback, target/review identities and separate clock completed at **04:05:28 UTC**. The verdict is scoped PASS, zero mandatory mathematical changes, zero mandatory source changes and no revision round. His disclosed DFO source-author and separate related-object roles are not portrayed as blind independence from all background.

Audit_response actually read all eleven review sections in LF1–80/81–148 and checked main/pre/review identities before the separate clock **04:06:39 UTC**. Only then did the author accept the complete scoped PASS without reservation and append LF70–79. The added text was actually read back, and final/prefix69/main/review identities checked, before **04:07:17 UTC**. Peer032 actually verified this acceptance and the exact prefix at **04:07:56 UTC**, creating no new vote.

Root actually read the entire review and the author's new acceptance, checked main/review/final-handoff identities and the original 69-LF prefix, then took the separate clock **04:09:54 UTC**. Root accepted without reservation as a contributor, with no revision and no extra independent vote. That already-completed reception was subsequently recorded only in handoff LF80–83.

Audit_response actually read that last addition and checked the final 83-LF handoff, main, review, and exact original 69- and 79-LF prefixes; the separate clock was **04:10:45 UTC**. The final handoff in the table is the result. Main and review remained at their original reviewed bytes throughout.

Root contributed the direction, graph-class scope and necessity construction; audit_response contributed the principal-downset and three-point proofs, cycle/cactus coupling and full written hand-check. Both are contributors, so their receptions do not add independent votes. This report records the one completed review and the two actual author decisions. It records no future report reception, commit, manifest count, Forum post or publication.
