# Double-current / FK partitions and the cactus support characterization

Unit: Ising 3.3.7. Batch 044 author candidate v1. Authors and formation contributors: root / Lacia and audit_response. Independent review and author acceptance are pending. The original three-dimensional critical non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Finite comparisons and a graph-class characterization

Throughout, \(G=(V,E)\) is a finite simple graph with a finite vertex set, free boundary conditions, zero field, and finite couplings \(J_e\ge0\). Put
\[
x_e=\tanh J_e,\qquad p_e=1-e^{-2J_e}=\frac{2x_e}{1+x_e}.
\tag{DPS1}
\]
Each unoriented edge is counted once. Let \(\mathsf D_J\) be the support law of two independent vacuum currents with weights \(\prod_e J_e^{n_e}/n_e!\), and let \(\phi_J\) be the free FK law with parameters \(p_e\) and cluster weight \(2\). A zero-coupling edge is always absent under both laws; the current convention is \(0^0=1\).

For an edge set \(\omega\), write \(\Pi(\omega)\) for its partition of all vertices into connected components, including isolated vertices. Write \(\pi\preceq\tau\) if every block of \(\pi\) is contained in a block of \(\tau\). A partition upper set is closed under coarsening. Stochastic partition order means comparison of probabilities of every such upper set. The couplings below additionally realize the stated orders on a common probability space.

**Finite-graph theorem.**

1. For every fixed partition \(\pi\) of \(V\), the actual laws satisfy
   \[
   \mathsf D_J(\Pi\preceq\pi)\ \ge\ \phi_J(\Pi\preceq\pi).
   \tag{DPS2}
   \]
   These are comparisons of principal downsets, not a claim of full partition stochastic order.
2. If \(|V|\le3\), then the full partition law of \(\mathsf D_J\) is stochastically finer than that of \(\phi_J\). This includes all nonuniform couplings and all missing-edge cases. A monotone coupling of these partitions exists.
3. If \(G\) is a cactus graph, meaning that each edge belongs to at most one simple cycle, then there is an explicit coupling
   \[
   \omega_D\sim\mathsf D_J,\quad \omega_F\sim\phi_J,
   \qquad \omega_D\subseteq\omega_F.
   \tag{DPS3}
   \]
   Thus full edge-support domination, and hence partition domination, hold on this class. Conversely, a finite simple graph with full support domination for every assignment of finite strictly positive couplings must be a cactus. Therefore cactus graphs are exactly the graphs with full support domination for every finite nonnegative coupling assignment, and also exactly those with it for every finite strictly positive assignment.

Every simple graph on at most three vertices is a cactus, so assertion 2 is logically a special case of the stronger support coupling in assertion 3, not a separate extension of the covered graph class. Its direct proof checks every partition upper set and illustrates exactly which information must supplement assertion 1.

The general finite-graph partition comparison is not resolved here. The theta support-order obstruction in DFO is consistent with all three assertions: a theta graph is not a cactus, and containing a cycle is not determined by the vertex partition.

## 2. Normalizers and the two actual support representations

For \(S\subseteq V\), let
\[
Z_0(S)=\sum_{\partial n=\varnothing\text{ on }G[S]}
              \prod_{e\in E(G[S])}\frac{J_e^{n_e}}{n_e!}.
\tag{DPS4}
\]
Write \(Z_0(G)=Z_0(V)\), and set \(Z_0(\varnothing)=1\). Taylor expansion followed by the uniform spin average gives
\[
Z_0(S)=2^{-|S|}\sum_{\sigma\in\{-1,1\}^S}
       \exp\!\left(\sum_{e=uv\in E(G[S])}J_e\sigma_u\sigma_v\right).
\tag{DPS5}
\]
All sums over current multiplicities converge absolutely, since there are finitely many edges and their exponential series converge. Thus this calculation is valid also when some \(J_e=0\).

Let \(\mathcal E(G)\) be the even edge subsets and define
\[
Z_\ell=\sum_{\eta\in\mathcal E(G)}\prod_{e\in\eta}x_e,
\qquad
\ell_x(\eta)=Z_\ell^{-1}\prod_{e\in\eta}x_e.
\tag{DPS6}
\]
Summing a current with fixed parity \(\eta\) gives factors \(\sinh J_e\) on odd edges and \(\cosh J_e\) on even edges. Therefore its parity law is \(\ell_x\). Given all parities, its edge counts are independent; an even edge is positive with probability \(1-\operatorname{sech}J_e\), and an odd edge is certainly positive.

Extend the Bernoulli variables independently also to odd edges, where they do not affect the union. Taking two independent currents yields
\[
\mathsf D_J=\mathcal L(\eta_1\cup\eta_2\cup B_{x^2}),
\qquad
\phi_J=\mathcal L(\eta\cup B_x),
\tag{DPS7}
\]
with all parity and Bernoulli samples independent, and with edgewise parameters. The double-current Bernoulli parameter is \(1-\operatorname{sech}^2J_e=x_e^2\).

For clarity the FK formula can also be checked directly. For fixed \(\omega\subseteq E\), each even \(\eta\subseteq\omega\) contributes
\[
Z_\ell^{-1}\prod_{e\in\omega}x_e
                   \prod_{e\notin\omega}(1-x_e).
\]
There are \(2^{|\omega|-|V|+k(\omega)}\) such even subgraphs. A spanning forest verifies this count: nonforest edge occupancies are free binary choices, and leaf elimination determines the forest occupancies; the last parity constraint in each tree follows automatically. Consequently the support probability is proportional to
\[
2^{k(\omega)}\prod_{e\in\omega}(2x_e)
                       \prod_{e\notin\omega}(1-x_e),
\]
which, using DPS1, is precisely normalized FK at the same \(J\). When an \(x_e=0\), the conclusion follows either directly on the positive-coupling subgraph or by the displayed finite formulas. No factor \(2J\), extra source, or altered boundary law is introduced.

We shall also use the ordinary FK normalizer
\[
\mathcal Z_{\rm FK}(G)=
\sum_{\omega\subseteq E}2^{k(\omega)}
       \prod_{e\in\omega}p_e\prod_{e\notin\omega}(1-p_e)
=2^{|V|}e^{-\sum_eJ_e}Z_0(G).
\tag{DPS8}
\]
Indeed, summing spins constant on each open cluster gives the first expression as
\(\sum_\sigma\prod_{e=uv}[(1-p_e)+p_e{\bf1}_{\{\sigma_u=\sigma_v\}}]\).
Each bracket equals \(e^{-J_e}e^{J_e\sigma_u\sigma_v}\), proving DPS8 with the same isolated-vertex convention.

## 3. Exact principal-downset comparison on every finite graph

Fix a deterministic partition \(\pi=\{S_1,\ldots,S_k\}\). Let
\[
E_\times(\pi)=\{uv\in E:u,v\text{ belong to different blocks of }\pi\},
\quad
s_\pi=\sum_{e\in E_\times(\pi)}J_e,
\quad
R_\pi=\frac{\prod_i Z_0(S_i)}{Z_0(G)}.
\tag{DPS9}
\]
The condition \(\Pi(\omega)\preceq\pi\) is exactly that every crossing edge is closed. If all crossing current counts are zero, the remaining vacuum-current sums factor over the induced blocks. Thus, for two independent currents,
\[
\mathsf D_J(\Pi\preceq\pi)=R_\pi^2.
\tag{DPS10}
\]
For FK, closing the crossing edges contributes \(e^{-2s_\pi}\); the remaining FK sums factor over the blocks. DPS8 then gives
\[
\phi_J(\Pi\preceq\pi)
=e^{-2s_\pi}\frac{\prod_i\mathcal Z_{\rm FK}(G[S_i])}
                         {\mathcal Z_{\rm FK}(G)}
=e^{-s_\pi}R_\pi .
\tag{DPS11}
\]
These are exact probabilities, not independent-spin approximations to a cluster law.

For every spin assignment, the crossing interaction is at most \(s_\pi\). Averaging the resulting pointwise exponential bound in DPS5 proves
\[
Z_0(G)\le e^{s_\pi}\prod_i Z_0(S_i),
\qquad R_\pi\ge e^{-s_\pi}.
\tag{DPS12}
\]
Multiplying by \(R_\pi>0\) proves DPS2. No correlation inequality or stochastic-order assumption is needed.

This comparison does not by itself establish full partition order. On the abstract three-point partition lattice, let \(\lambda\) put mass \(1/3\) at the discrete partition and \(2/3\) at the one-block partition, and let \(\zeta\) put mass \(1/3\) at each of the three pair-plus-singleton partitions. Every principal downset has at least as much \(\lambda\)-mass as \(\zeta\)-mass, but the top upper set has masses \(2/3\) and \(0\). These abstract measures are not claimed to be Ising representations. They demonstrate the logical insufficiency of the principal-downset test, which the next section resolves separately for the actual three-vertex laws.

## 4. Complete partition comparison for at most three vertices

With one vertex the statement is trivial. With two vertices and \(x=\tanh J\), the even subgraph is empty. Hence the connection probabilities are \(x^2\) and \(x\), respectively, and an ordinary Bernoulli inclusion coupling gives the conclusion.

For three vertices \(a,b,c\), insert any missing edges at zero coupling. Set
\[
x=\tanh J_{ab},\quad y=\tanh J_{bc},\quad z=\tanh J_{ca},
\quad T=xyz,\quad Z=1+T,
\quad s=xy+xz+yz,\quad s_2=x^2y^2+x^2z^2+y^2z^2.
\tag{DPS13}
\]
The even subgraph is either empty or the full triangle, with unnormalized weights \(1,T\). For independent Bernoulli edges with parameters \(x,y,z\), all three vertices are connected exactly when at least two edges are open, which has probability \(s-2T\). Any nonempty parity sample already connects all three vertices. DPS7 therefore yields the exact top-partition probabilities
\[
c_F=\phi_J(a,b,c\text{ all connected})=\frac{s-T}{Z},
\qquad
c_D=\mathsf D_J(a,b,c\text{ all connected})
      =\frac{2T+s_2-T^2}{Z^2}.
\tag{DPS14}
\]
For the second formula, both parity samples are empty with probability \(Z^{-2}\), and the residual Bernoulli connection probability is \(s_2-2T^2\).

The top probability has the required order, because
\[
Z^2(c_F-c_D)
=s-s_2+Ts-3T
=xy(1-z)(1-xy)+xz(1-y)(1-xz)+yz(1-x)(1-yz)
\ge0.
\tag{DPS15}
\]
This is a finite polynomial identity valid throughout \(x,y,z\in[0,1)\), including zero-coupling degeneracies.

The two-point comparison needed for the other upper sets can be checked without a separate switching input. Conditional on an empty parity sample, Bernoulli edges connect \(a,b\) if the direct edge is open or both other edges are open. Consequently
\[
\phi_J(a\leftrightarrow b)=\frac{x+yz}{1+xyz}=:r_{ab},
\qquad
\mathsf D_J(a\leftrightarrow b)=\frac{(x+yz)^2}{(1+xyz)^2}=r_{ab}^2.
\tag{DPS16}
\]
For the double-current calculation, the numerator is
\(Z^2-1+x^2+y^2z^2-x^2y^2z^2=(x+yz)^2\).
Since \(1+xyz-x-yz=(1-x)(1-yz)\ge0\), one has \(0\le r_{ab}\le1\). The other two pairs obey the same argument.

There are five partitions: bottom, the three pair states, and top. Apart from the empty and whole upper sets, an upper set consists of top together with any subset of the three pair states. All possibilities are now paid:

- No pair state: DPS15.
- One pair state: the relevant pair-connection event, DPS16.
- Two pair states, such as \(ab|c\) and \(ac|b\): their union with top says that \(a\) is not isolated. Its complement is the principal downset of \(a|bc\), controlled by DPS2.
- Three pair states: the complement is the discrete partition, also a principal downset controlled by DPS2.

Thus every partition upper set has at most as much double-current mass as FK mass. No inference from pair probabilities alone has been made.

There is also a direct finite coupling argument. Denote the masses of the three pair states by \(d_i,f_i\), and top masses by \(c_D,c_F\). First couple all \(c_D\) top mass to FK top, and couple \(\min(d_i,f_i)\) at each identical pair state. The remaining double-current pair mass is
\(\sum_i(d_i-f_i)_+\). Applying the already-proved upper-set inequality to top and precisely those pair states with \(d_i>f_i\) gives
\[
\sum_i(d_i-f_i)_+\le c_F-c_D .
\tag{DPS17}
\]
Couple these remaining pair states to the remaining FK top mass. All remaining double-current mass is at bottom and can be sent to the remaining FK states, with exactly the required total mass. Every assignment is to a coarser partition. This constructs a monotone coupling without assuming a general transport theorem.

## 5. An explicit support coupling on one cycle

Let \(G\) consist of one simple cycle, with arbitrary edge parameters \(x_e\in[0,1)\), and set
\[
X=\prod_{e\in E}x_e.
\tag{DPS18}
\]
The only even subgraphs are empty and the whole cycle; the latter has probability \(X/(1+X)\). Call the set of closed support edges a cut set \(C\).

Under FK, \(C\ne\varnothing\) requires the parity sample to be empty and then at least one Bernoulli-\(x_e\) edge to be absent. Under double current, both parity samples must be empty, and at least one Bernoulli-\(x_e^2\) edge must be absent. Hence
\[
\phi_J(C\ne\varnothing)=\frac{1-X}{1+X}
=\frac{1-X^2}{(1+X)^2}
=\mathsf D_J(C\ne\varnothing)=:\alpha.
\tag{DPS19}
\]
Conditional on this event, FK's cut set is independent Bernoulli with edge probabilities \(1-x_e\), conditioned to be nonempty. Double current's cut set has probabilities \(1-x_e^2\), with the same nonempty conditioning. The parity samples and Bernoulli sets in DPS7 are independent, so this conditional description retains the actual normalizers.

Here is the coupling of the conditional cut laws. Let \(\mathbb P_0\) be the product law of two independent cut sets \(C_1,C_2\), each Bernoulli with probabilities \(1-x_e\). Use the conditional law \(\mathbb P_0(\,\cdot\mid C_1\cup C_2\ne\varnothing)\), and define
\[
C_D=C_1\cup C_2,\qquad
C_F=
\begin{cases}
C_1,&C_1\ne\varnothing,\\
C_2,&C_1=\varnothing.
\end{cases}
\tag{DPS20}
\]
The union has the required Bernoulli probabilities \(1-x_e^2\), conditioned to be nonempty. For every nonempty fixed edge set \(S\),
\[
\mathbb P_0(C_F=S\mid C_1\cup C_2\ne\varnothing)
=\frac{\mathbb P_0(C_1=S)+X\,\mathbb P_0(C_2=S)}{1-X^2}
=\frac{\mathbb P_0(C_1=S)}{1-X}.
\tag{DPS21}
\]
Thus \(C_F\) has exactly the required FK conditional cut law, and \(C_F\subseteq C_D\) pointwise.

Finally, with probability \(1-\alpha\), give both support laws the whole cycle. With probability \(\alpha\), use DPS20 and take complements in the cycle edge set. By DPS19–21, the resulting marginals are the actual support laws, and
\[
\omega_D=E\setminus C_D\subseteq E\setminus C_F=\omega_F.
\tag{DPS22}
\]
This is a coupling of full supports, not merely of the terminal connection indicator or the vertex partitions.

All denominators in this construction are valid: finite \(J_e\) and a nonempty cycle imply \(X<1\). If any coupling is zero, then \(X=0\), \(\alpha=1\), and the same formulas apply directly. No infinite-coupling or limiting argument is needed.

## 6. Independent block assembly on a cactus

Let \(G\) be any finite simple cactus, possibly disconnected and with isolated vertices. Its simple cycles have pairwise disjoint edge sets. Every remaining edge is a bridge in its connected component.

Every even edge subgraph decomposes into edge-disjoint simple cycles: follow an unused edge in a nonempty even component until a closed walk appears, extract a simple cycle, remove its edges, and continue; removal preserves even degrees and the graph is finite. Since each edge of a cactus belongs to at most one simple cycle, an even subgraph is exactly a union of a subset of the cactus cycles. Conversely, any such union is even, including at articulation vertices. In particular, no bridge belongs to an even subgraph.

Writing \(X_C=\prod_{e\in C}x_e\), the even-subgraph normalizer and law therefore factor as
\[
Z_\ell=\prod_{C}(1+X_C),\qquad
{\bf1}_{\{C\subseteq\eta\}}\text{ are independent Bernoulli }
                  \left(\frac{X_C}{1+X_C}\right).
\tag{DPS23}
\]
This establishes the required block independence directly, without transferring a domain Markov property to double currents. The independent Bernoulli factors in DPS7 also separate over all disjoint edge blocks.

For each cycle block, use the explicit coupling in §5. For each bridge \(e\), both parity samples are absent, so the two actual support marginals are Bernoulli \(x_e^2\) and Bernoulli \(x_e\); one uniform variable gives inclusion. Take these couplings independently over all cycle and bridge blocks. DPS7 and DPS23 guarantee the correct full marginal laws. Taking the union of their edge sets proves DPS3. Isolated vertices need no sampling and remain present as singleton vertices in the resulting partitions.

This proof allows arbitrary finite nonnegative, nonuniform couplings. The converse requires an actual support event and is proved next.

### Necessity for universal support domination

Suppose that a finite simple graph is not a cactus. By the definition used above, there are two distinct simple cycles sharing an edge. Let one be \(C\). The second cycle has an edge outside \(C\): otherwise a simple cycle contained in the edges of \(C\) would be \(C\) itself. Traverse the second cycle and choose an excursion between consecutive visits to vertices of \(C\) which contains an edge outside \(C\). Its endpoints \(a,c\) are distinct, its interior vertices are outside \(C\), and it is a simple path. Together with the two \(a,c\) arcs of \(C\), it forms a theta subgraph: three internally vertex-disjoint paths with common distinct endpoints. Each path has length at least one. Simplicity of the ambient graph implies that at most one of the three paths has length one.

Keep only this theta subgraph at positive coupling initially; give every other edge coupling zero. Write \(P_1,P_2,P_3\) for the three paths and put
\[
u=\prod_{e\in P_1}\tanh J_e,\qquad
v=\prod_{e\in P_2}\tanh J_e,\qquad
w=\prod_{e\in P_3}\tanh J_e,\qquad
s=uv+uw+vw,\qquad Z=1+s .
\tag{DPS24}
\]
Choose all theta couplings finite and strictly positive, so \(u,v,w\in(0,1)\). An even subgraph has constant occupancy along each path, by parity at every degree-two interior vertex; endpoint parity then allows exactly zero or two entire paths. This reasoning applies without change to a path of length one, since it then has no interior constraints. Thus the four parity weights are \(1,uv,uw,vw\). This is the only path-length information needed.

Let \(H_\theta\) be the event that at least two of these three specified paths are entirely open. It is an increasing edge-support event on the whole graph. On the theta subgraph it is also exactly the event that the support contains a cycle. A nonempty parity sample already forces \(H_\theta\). Conditional on all parity samples being empty, the three path-completion events in the Bernoulli factor of DPS7 are independent, with probabilities \(u,v,w\) for FK and \(u^2,v^2,w^2\) for double current. Consequently
\[
\phi_J(H_\theta)=\frac{2(uv+uw+vw-uvw)}{Z},
\qquad
\mathsf D_J(H_\theta)
=\frac{Z^2-1+u^2v^2+u^2w^2+v^2w^2-2u^2v^2w^2}{Z^2}.
\tag{DPS25}
\]
For example the FK numerator is the nonempty-parity weight \(s\), plus the empty-parity Bernoulli probability \(s-2uvw\); the double-current expression separates the event that at least one parity sample is nonempty from the Bernoulli completion event. All zero-coupling outside edges are absent, and their vertices introduce no change to these normalized edge laws.

Subtracting the two expressions gives the exact strict difference
\[
\mathsf D_J(H_\theta)-\phi_J(H_\theta)
=\frac{2uvw(1-u)(1-v)(1-w)}{Z^2}>0.
\tag{DPS26}
\]
To check the factorization, let \(t=uvw\) and \(s_2=u^2v^2+u^2w^2+v^2w^2\). The numerator of the difference is
\(s_2-s^2+2t+2ts-2t^2\), and
\(s^2-s_2=2t(u+v+w)\).
This yields \(2t[1-u-v-w+uv+uw+vw-uvw]\), as claimed. These are the DFO theta formulas, now with their unused length-at-least-two restriction explicitly removed by the parity argument above.

This proves failure of universal support domination if zero outside couplings are allowed. It also proves failure when the quantifier allows only strictly positive couplings. For a fixed finite graph, DPS6–7 express every support-event probability as a quotient of finite polynomials in the \(x_e\), with positive denominator because the empty parity weight is \(1\). The difference for the fixed event \(H_\theta\) is therefore continuous in all finite \(J_e\). Keeping the theta couplings fixed and raising every outside coupling from zero to the same sufficiently small \(\varepsilon>0\) preserves the strict positive difference DPS26. If there are no outside edges, no perturbation is needed. All couplings in the resulting counterexample are finite and strictly positive.

Together with the explicit cactus coupling, this proves both universal-coupling characterizations in §1. The necessity is an existence-of-a-coupling-assignment statement for each noncactus graph. It does not assert failure at every assignment, or at homogeneous positive coupling on an arbitrary full noncactus graph.

## 7. What is still missing on general graphs

The statements have different scopes: DPS2 is valid on every finite graph but tests only principal downsets; the direct three-vertex proof is an upper-set consistency check inside the cactus class; and universal full-support domination is characterized exactly by cactus graphs. The converse obstruction concerns full edge support. These facts must not be merged into a general partition theorem.

The failure of full support domination on a theta graph does not settle partition domination there or on general graphs. A spanning tree and a connected cyclic support can induce the same vertex partition, although the cycle event distinguishes them. Conversely, two-point probabilities \(G_{ab}^2\le G_{ab}\), or the exact comparisons in §3, do not substitute for all partition upper sets. No identity with the meet of two independent FK partitions is assumed.

All statements are finite, zero-field and free-boundary assertions at the same edge couplings. There is no uniform infinite-volume construction, critical-lattice comparison, source-conditioned transfer, or application to the original physical-plane response in this manuscript. The original fixed-normalization all-real-mesh non-Gaussian field limit, its required Schwartz moments, full OS properties and conformal covariance remain unpaid.

## 8. Sources, contributions, and review status

The support representations in §2 are classical. We credit Frederik Ravn Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, [arXiv:2006.15897v2](https://arxiv.org/pdf/2006.15897v2), introductory formulas (2)–(4), and the later uniform-even-subgraph and theta comparison context. Audit_response actually read the returned official PDF text LF0–451 during the DFO review, including the necessary statements and their displayed proofs. This does not claim a whole-paper or image-pixel reading. The finite calculations needed here have nevertheless been supplied in full.

Own [DFO](double-current-fk-support-obstruction.md), frozen blob 5d91c7ea7391ae48fb69445b58cf8659984307c7, provides the correctly bounded theta support-order obstruction. Its complete review is blob 8dc47cce17dbe77c94579af92e67ed78615475b6, and its actual accepted handoff is blob e636bb9ec37c0a05b9626a202008735a1afef640. Audit_response was that object's noncontributor reviewer, and verified its actual acceptance at 2026-10-13 03:23:10 UTC. This role becomes an author role for the present new proofs; the old review is not a vote on this manuscript.

The present bounded literature screen did not establish historical novelty or a general partition coupling. A newly inspected portion of Hansen–Jiang–Klausen's [arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2), §2 representations and Appendix B.2, concerns the actual double-current / XOR coupling and an agreement-domain \(2J\) conditional law. No same-\(J\) partition domination is inferred from it, and it is not needed in the proofs above.

Root proposed and delimited the partition-refinement question after the support obstruction, clarified the containment of the three-vertex class in the cactus class, and supplied the noncactus theta-embedding and positive-coupling perturbation direction of the characterization. Audit_response supplied the finite principal-downset calculation, the complete three-point upper-set proof, and the cycle/cactus coupling, and independently hand-checked the converse including paths of length one. No global priority claim is made for these elementary consequences. Both authors are contributors, so neither may provide this object's independent review. This v1 awaits a new complete noncontributor review; no verdict, author acceptance or publication is recorded in advance.
