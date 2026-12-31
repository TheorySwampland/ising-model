# Ordered seed deletion and double-current boundary bounds

2026-10-09 UTC. Unit Ising 3.3.2. Author preparation by batch85_global_frontier, with root's source-equation and scope checks. This is a revised author-frozen raw prepared for renewed complete nonauthor review after an integer-radius defect was identified in the first raw. The earlier actual raw and its saved history remain unchanged. No external object, path, tree, commit, ref, or Forum write is authorized by this draft. Exact repository inputs and reading scopes are listed below. The original critical free nearest-neighbor Z3 non-Gaussian full conformal scaling-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-ordered-seed-vacuum-cavity-bound.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The finite result counts the complete double-current clusters that meet two vertex sets. An ordering of the first set gives an exact expression using vertex-deleted free-current laws and the square of a normalized Ising partition ratio. It then gives a first-exit upper bound expressed through two genuine cavity-domain spin correlations. The original infinite double-vacuum event is recovered through finite outer free boxes at each fixed window. The bound does not supply a scale-uniform annulus estimate.

## 1. Finite conventions and partition inequalities

Let H=(V,E) be a finite undirected loopless simple graph with finite nonnegative pair couplings j_e. There is no external field. Vertex subgraphs are induced and retain the same couplings. A deleted vertex can equivalently be kept as an isolated zero-field spin. For any vertex set A, define
\[
 Z_A=\sum_{\partial n=\varnothing,\ n\in{\mathbb N}^{E(A)}}
                \prod_{e\in E(A)}\frac{j_e^{n_e}}{n_e!}
     =2^{-|A|}\sum_{\sigma_A}
                \exp\!\left(\sum_{e\in E(A)}j_e\sigma_{e_-}\sigma_{e_+}\right),
 \qquad
 G_A(x,y)=\langle\sigma_x\sigma_y\rangle_A .
 \tag{OCB1}
\]
The empty partition is one. Isolated vertices contribute one. Correlations at equal retained endpoints are one; correlations between different components are zero. The same notation applies to graphs obtained by deleting edges while keeping the common vertex set. Write Z_H^B for the current partition with source set B, and P_H^B for its normalized law when Z_H^B>0. A current pair always means independent currents with the displayed individual laws. The cluster C_H(a) is the full vertex component of a in the support of n_1+n_2.

We use the finite switching identity in its elementary coloring form. Fix the total multiplicities M, regard its edge copies as distinguishable, and assign each copy to one of the two currents. Changing the first current's prescribed source set from B to the empty set has the same number of admissible colorings exactly when M contains a subcurrent with sources B. That feasibility condition means that each component of M has an even number of vertices of B. The binomial coloring weights recover the factorial current weights after summing over M. For two edge graphs F contained in H with the same retained couplings, every copy outside F is forced into the second current. Within F, changing the first source set from B to empty is again possible exactly when M restricted to F contains a subcurrent with sources B: toggle the colors of any one such subcurrent. This is a bijection of the admissible colorings, its inverse is the same toggle, and it leaves the total-current event unchanged. If there is no such subcurrent the source-B coloring count is zero. This gives the unequal-graph form used below as well as the common-graph form. In particular,
\[
 Z_H^B Z_H^D
 \le Z_H^\varnothing Z_H^{B\triangle D},\qquad
 \frac{\partial G_H(x,y)}{\partial j_e}
  =\operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_{e_-}\sigma_{e_+})\ge0 .
 \tag{OCB2}
\]
The covariance assertion follows from the first inequality with B={x,y} and D equal to the two endpoints of e; coincident endpoints are interpreted by symmetric difference. These are the usual finite zero-field GKS inequalities. They also show G_H(e_-,e_+)>=tanh(j_e) by comparison with the graph consisting only of e.

For disjoint vertex sets C,W in V, set
\[
 r_H(C,W)=\frac{Z_{H\setminus C}Z_{H\setminus W}}
                   {Z_H Z_{H\setminus(C\cup W)}} .
 \qquad 0<r_H(C,W)\le1 .
 \tag{OCB3}
\]
Here and below H minus a vertex set denotes the induced remaining graph. To prove the upper bound, turn on the couplings incident to C from zero to their original values. The increment of log Z in H is at least the increment in H minus W: for every common edge this follows from OCB2, and the extra C--W edges contribute nonnegative derivatives. At zero coupling the C vertices are isolated, so integration is precisely OCB3. No infinite partition function is used.

This ratio is the partition ratio already present in ABP, with its A=H minus W and K=C. The probability interpretation there uses two different current domains. In the complete-cluster calculation below its square appears because both exterior currents have a vacuum partition. There is no extra FK edge exponential in OCB3: a current edge forced to have multiplicity zero has weight one. The additional edge exponential in FBR's FK exact-cluster ratio belongs to that different FK normalization.

## 2. A finite first-exit bound with inherited couplings

Let a be a vertex, let B be a target set, and let S contain a and be disjoint from B. Then
\[
 P_H^{\varnothing,\varnothing}(a\leftrightarrow B)
 \le
 \sum_{\substack{u\in S,\ v\notin S\\uv\in E}}
       \tanh(j_{uv})\,G_S(a,u)\,G_H(a,v).
 \tag{OCB4}
\]
Replacing tanh(j_{uv}) by j_{uv} gives the coefficient used in the stated lattice version of the first-exit lemma in the primary one-arm paper. The proof below is finite, accommodates arbitrary inherited nonnegative couplings and holes, and makes the path order explicit. This is a reconstruction and application of standard switching and backbone mechanisms, not a claim of priority for a new general first-exit principle.

### 2.1 Backbone weights and the order at the cut

Order all edges crossing S--S^c before all edges internal to S; order the remaining ties deterministically. Starting at the first source of a current with two sources, inspect incident unexplored edges in this order until finding an edge of odd multiplicity, traverse it, and remove the inspected edges from further exploration. Stop on first reaching the second source. A visited vertex other than that endpoint cannot be a terminal dead end: after the entering odd edge is removed, it has an odd number of remaining odd edges. Thus the finite exploration terminates. Its selected odd edges form an edge-self-avoiding trail; repetitions of a vertex before the endpoint are allowed.

For an admissible explored segment gamma, let D_gamma be all inspected edges, including the selected odd edges. Put
\[
 A(\gamma)=
    \prod_{e\in\gamma}\sinh j_e
    \prod_{e\in D_\gamma\setminus\gamma}\cosh j_e,
 \qquad
 \rho_H(\gamma)=A(\gamma)\frac{Z_{H\setminus D_\gamma}}{Z_H}.
 \tag{OCB5}
\]
Deleting D_gamma here means deleting its edges. If gamma ends on its first visit to its endpoint, this is its complete backbone weight. For endpoints x,y the admissible complete weights sum to G_H(x,y), with the empty path of weight one when x=y. Factorization into the inspected and remaining current coordinates proves OCB5 directly. The remaining current after a complete path is sourceless; after a prefix from x to v of a backbone ending at y, it has sources {v,y}.

For an edge e not selected by gamma, differentiation of log rho gives either G_{H minus D_gamma}(e)-G_H(e)<=0 if e was not inspected, or tanh(j_e)-G_H(e)<=0 if e was inspected and even. Consequently deleting edges outside gamma can only increase rho. Also, if gamma followed by the edge uv is a consistent segment, factorial factorization gives
\[
 \rho_H(\gamma\circ uv)
 =\rho_H(\gamma)\rho_{H\setminus D_\gamma}(uv),
 \qquad
 0\le\rho_{H\setminus D_\gamma}(uv)\le\tanh(j_{uv}).
 \tag{OCB6}
\]
For the final bound delete every edge other than uv; its one-edge backbone weight is exactly tanh(j_{uv}). Zero couplings follow by continuity and contribute no selected odd edge.

Let gamma followed by uv be the prefix up to the first exit from S. The endpoint u has not occurred earlier in that prefix. Indeed, on an earlier visit to u all its still-available cut edges would have been inspected before any internal edge: an odd one would already have caused exit, while otherwise all were removed as even. Therefore no later exit from u would remain possible. In particular gamma is a genuine complete backbone ending on its first visit to u, including the empty gamma when u=a. This observation avoids identifying an arbitrary returning trail prefix with a complete endpoint backbone. Deleting all edges outside S in OCB6 and summing over the possible gamma gives
\[
 \sum_{\gamma:\ a\to u\ {\rm before\ the\ first\ exit}}
       \rho_H(\gamma\circ uv)
 \le \tanh(j_{uv})\sum_{\gamma:\ a\to u\ {\rm complete\ in}\ S}
                          \rho_S(\gamma)
 =\tanh(j_{uv})G_S(a,u).
 \tag{OCB7}
\]

### 2.2 Last target and first exit

Enumerate B as b_1,...,b_m. Let E_l^F(v) mean that v has no connection to {b_{l+1},...,b_m} using the total current restricted to the edge graph F. Empty target tails impose no condition. The last target connected to a, followed by switching, gives
\[
 P_H^{\varnothing,\varnothing}(a\leftrightarrow B)
 =\sum_{l=1}^m G_H(a,b_l)^2
              P_H^{ab_l,ab_l}(E_l^H(a)).
 \tag{OCB8}
\]
A zero correlation contributes zero without defining a source law of zero normalizing mass. For each first-current backbone prefix eta=gamma followed by uv up to first exit from S, write F=H minus D_eta. The prefix supplies a path from a to v. Hence E_l^H(a), together with that prefix, implies E_l^F(v). The conditional remaining first current has sources {v,b_l} on F, whereas the second current retains sources {a,b_l} on H. The contribution is bounded above by
\[
 \rho_H(\eta)\,G_F(v,b_l)G_H(a,b_l)\,
                 P_{F,H}^{vb_l,ab_l}(E_l^F(v)).
 \tag{OCB9}
\]
This also covers b_l=v, using an empty first source set. OCB9 is first understood as an undivided current mass: if G_F(v,b_l)=0, its contribution is zero and no normalized first source law is assigned. In OCB10 the corresponding restricted-F connection is impossible, so that contribution is also zero. A prefix with positive rho contains a positive-coupling path from a to v and hence G_H(a,v)>0; prefixes of zero weight are discarded. Thus every normalized law actually used has a positive denominator.

Apply switching with first graph F and second graph H. The same expression becomes
\[
 \rho_H(\eta)\,G_H(a,v)\,
 P_{F,H}^{\varnothing,av}
       \big(v\leftrightarrow b_l\ {\rm in}\ (n_1+n_2)|_F,\ E_l^F(v)\big).
 \tag{OCB10}
\]
For fixed eta the law in OCB10 does not depend on l. Its events are disjoint, since they identify the last target connected to v in F. Their sum is at most one, rather than necessarily one. Sum over l, then apply OCB7. This proves OCB4, including disconnected domains and singleton retained components. No monotonicity of the double-current support law was invoked.

## 3. Complete clusters and an exact ordered-seed identity

Let U and B be disjoint vertex sets in H. Let N_{U,B} count the full components of the double-current support that meet both U and B. In particular, N_{U,B} is not the number of components seen only after restricting the currents to a smaller observation box.

For a nonempty C containing a, let A_C be the sum of w(n_1)w(n_2) over two sourceless currents on H[C] whose union has vertex set C as one connected component. For a singleton set this connectedness condition holds and A_C=1. Exact equality C_H(a)=C forces every edge from C to H minus C to have multiplicity zero in both currents. The two exterior currents are then free and sourceless. Therefore
\[
 P_H^{\varnothing,\varnothing}(C_H(a)=C)
     = A_C\frac{Z_{H\setminus C}^{\,2}}{Z_H^{\,2}} .
 \tag{OCB11}
\]
This is an exact event calculation, not an increasing-event comparison. The same two-current exterior factor is already explicit in PT8-PT11 and VCB7-VCB8. In PT take its source v to be a unit mass at the retained physical vertex a: the two coincident marks have empty parity, both currents are vacuum, and both source variances are one. PT's squared-ratio component expression then gives the single-seed building block used here. Inserting the nonnegative component function 1_{C meets B} into that component sum and summing over the greatest-index seed produces OCB12. Neither the complete-component factor nor the squared ratio is claimed anew.

Enumerate U as a_1,...,a_m. Put W_i={a_{i+1},...,a_m} and D_i=H minus W_i. Each component counted by N_{U,B} has exactly one greatest-index seed. For C disjoint from W_i, divide OCB11 by the identical formula on D_i. The internal connected factor is unchanged and the quotient is r_H(C,W_i)^2. Summing gives
\[
 \boxed{\quad
 E_H^{\varnothing,\varnothing}N_{U,B}
 =\sum_{i=1}^m
     E_{D_i}^{\varnothing,\varnothing}
       \left[{\bf1}_{\{C_{D_i}(a_i)\cap B\ne\varnothing\}}\,
              r_H(C_{D_i}(a_i),W_i)^2\right].
 \quad}
 \tag{OCB12}
\]
The component inside each summand is sampled under the displayed cavity law, and the partition ratio is evaluated at that component. These variables are not taken from an unchanged pair on H. A component with zero connected weight contributes zero on both sides.

Combining OCB3, OCB4 and the pointwise inequality 1_{U connects to B}<=N_{U,B} yields, for every family of sets a_i in S_i contained in V(D_i) minus B,
\[
 \boxed{\quad
 P_H^{\varnothing,\varnothing}(U\leftrightarrow B)
 \le E_H^{\varnothing,\varnothing}N_{U,B}
 \le \sum_{i=1}^m
       \sum_{\substack{u\in S_i,\ v\in V(D_i)\setminus S_i\\uv\in E(D_i)}}
           \tanh(j_{uv})\,G_{S_i}(a_i,u)\,G_{D_i}(a_i,v).
 \quad}
 \tag{OCB13}
\]
OCB12 retains the exact suppression factor. OCB13 deliberately discards it for a bound using only two-point functions. Its proof does not replace an arbitrary double-current cluster by a stochastically smaller one.

## 4. What the deletion improves, and what seed counting does not improve

Fix one separating set S containing U and disjoint from B, and use S_i=S minus W_i. Every edge of the inner sum in OCB13 is an original edge from S to H minus S with neither endpoint deleted. Finite GKS gives both G_{S minus W_i}(a_i,u)<=G_S(a_i,u) and G_{H minus W_i}(a_i,v)<=G_H(a_i,v). Thus the ordered cavity sum is no larger than
\[
 \sum_{a\in U}\sum_{\substack{u\in S,\ v\notin S\\uv\in E(H)}}
       \tanh(j_{uv})\,G_S(a,u)\,G_H(a,v).
 \tag{OCB14}
\]
The comparison concerns these explicit upper bounds. It does not assert general domain monotonicity of double-current support events.

The improvement can be strict in an actual finite free cubic box at the prescribed beta_c. Take H to be a cube containing 0, e_1, 2e_1 and their required incident edges; set U=S={a,b} with a=0, b=e_1, order a before b, and take B=H minus U. The first summand deletes b. If c=2e_1, the unpeeled first-seed sum in OCB14 includes the positive term tanh(beta_c)G_S(a,b)G_H(a,c)=tanh(beta_c)^2 G_H(a,c), whereas that edge and term are absent after b is deleted. All retained terms decrease or remain equal by GKS; the second-seed summand is unchanged. This proves a strict finite refinement. It is not a claim that the refinement has a uniform size as the observation scale increases.

For a cubic seed set, placing its interior vertices before all boundary vertices makes every interior contribution to OCB12 vanish whenever the target lies outside the cube: the later seed set still contains the whole vertex boundary and separates that interior seed from the target. The same zero appears in OCB13 if each S_i contains the surviving interior component. This is also obtained by starting with the vertex boundary as the seed set. Reducing a volume count to a boundary count in this way is an elementary first-hit reduction, not a new power-law estimate.

The additional retained information is the actual deleted-domain correlation in each later-seed cavity. No lower bound on the deletion effect follows from strictness in a fixed finite example. In particular the ratio r_H<=1, the factor tanh(beta_c), and the reduced number of seed vertices are not themselves a scale-uniform annulus probability estimate.

## 5. Fixed-window passage from outer free boxes

Return to the original nearest-neighbor critical free Ising state on Z3. For real r>=0, B_r={x in Z3: |x|_infinity<=floor(r)}. All retained lattice edges have coupling beta_c. Let t>=2 be an integer, let U be any finite subset of B_{t-1}, and take H_L=B_L with L>=t. The target in H_L is B_L minus B_{t-1}. Fix an ordering of U and, for each i, a deterministic set
\[
 a_i\in S_i\subset B_{t-1}\setminus W_i,\qquad
 D_{i,L}=B_L\setminus W_i .
 \tag{OCB15}
\]
The graph underlying S_i is induced. These choices are fixed while L tends to infinity.

The event that U reaches B_L minus B_{t-1} is equivalent to reaching the layer partial B_t using edges in B_t, by stopping a path on first exit from B_{t-1}. It is a finite-window event. Its limiting law is the restriction of two independent infinite-volume vacuum currents, not two currents sampled with free boundary on B_t.

For clarity, the local-current passage can be checked directly. For a fixed finite edge set F and 0<=z_e<=1,
\[
 E_{B_L}^{\varnothing}\prod_{e\in F}z_e^{n_e}
 =\left\langle\exp\!\left(
       \sum_{e\in F}\beta_c(z_e-1)\sigma_{e_-}\sigma_{e_+}
                          \right)\right\rangle_{B_L}^{\mathrm f},
 \qquad
 E_{B_L}^{\varnothing}\sum_{e\in F}n_e
       =\sum_{e\in F}\beta_c G_{B_L}(e_-,e_+)
       \le\beta_c|F|.
 \tag{OCB16}
\]
The first expression is a bounded finite-spin observable, so it converges in the free-volume limit. The second supplies tightness on the finite list of integer coordinates. Every subsequential limit has the displayed probability generating function, which uniquely determines a law on that countable space. This proves convergence of the finite-coordinate probabilities and, by tightness, convergence in total variation. The two independent marginals therefore converge in product total variation. This argument is used only for each fixed F.

Write G^f_{Z3 minus W_i}(x,y) for the cofinal free-spin limit in the induced lattice complement of W_i. It exists by finite GKS, including the usual zero values on disconnected components, and retains beta_c on every surviving edge. Each boundary list in OCB13 is fixed and finite, and its only L-dependent factor increases to this correlation. Consequently
\[
 \begin{split}
 P_{\infty,\infty}^{\varnothing,\varnothing}
          (U\leftrightarrow {\mathbb Z}^3\setminus B_{t-1})
 &\le {\cal F}_{\pi,{\cal S}}(U,t),\\
 {\cal F}_{\pi,{\cal S}}(U,t)
 &:=\tanh(\beta_c)
     \sum_i\sum_{\substack{u\in S_i,\ v\notin S_i\cup W_i\\u\sim v}}
           G_{S_i}^{\mathrm f}(a_i,u)
           G_{{\mathbb Z}^3\setminus W_i}^{\mathrm f}(a_i,v).
 \end{split}
 \tag{OCB17}
\]
Here pi is the seed ordering and script S is the chosen family. The complement event has probability at least [1-F_{pi,script S}(U,t)]_+.

The full-cluster count in OCB12 can merge clusters outside B_t and is not a function of E(B_t). We do not pass that nonlocal identity to infinity to prove OCB17. Instead we use OCB12 and OCB13 at finite L, pass the crossing indicator by its first-exit cylinder characterization, and pass the finite spin-correlation sum separately. No monotonicity of the crossing probabilities in L, no replacement of the infinite current marginal by a finite-box vacuum law, and no nonpercolation assumption are needed in this passage.

For fixed U,t there are finitely many orderings and admissible S_i. One can optimize OCB17 over these choices after obtaining it for each choice. This is a finite deterministic optimization, not an assertion of an unproved random-domain Markov property.

## 6. Deterministic annuli and the dimensional check

For integers m>=1 and t>=m+2, let
\[
 a(m,t)=P_{\infty,\infty}^{\varnothing,\varnothing}
                  (B_m\not\leftrightarrow{\mathbb Z}^3\setminus B_{t-1}),
 \qquad U=\partial B_m=B_m\setminus B_{m-1}.
 \tag{OCB18}
\]
Every path from B_m to the target visits U, so replacing B_m by U leaves this event unchanged. OCB17 gives a(m,t)>=[1-F_{pi,script S}(U,t)]_+ for every admissible choice.

There are exactly 24m^2+2 vertices in U. To check what is paid by already available bulk estimates alone, choose an integer ell with m<ell<=t-1 and take S_i=B_ell minus W_i. The unpeeled upper sum OCB14 has exactly 6(2ell+1)^2 cut edges. For each such oriented cut edge uv and each a in U, |u-a|_infinity>=ell-m and |v-a|_infinity>=ell+1-m. These statements use integer m and ell. The original bulk bound recorded in FBR before FBR18, G(x)<=C/(1+|x|_infinity), together with spin GKS, only evaluates that sum by
\[
 {\cal F}_{\pi,{\cal S}}(\partial B_m,t)
 \le
 \frac{6\,\tanh(\beta_c)C^2(24m^2+2)(2\ell+1)^2}
      {(1+\ell-m)(2+\ell-m)} .
 \tag{OCB19}
\]
For integer choices m=m(R) and ell=ell(R) that are both of order R, with ell-m bounded below by a fixed positive constant times the real observation scale R, the right side is O(R^2). Thus the elementary boundary first-hit reduction and the known bulk two-point upper bound do not establish a useful fixed-ratio bound. OCB19 is only a dimensional audit of this coarse evaluation: it neither proves growth of the actual cavity sum nor disproves a positive noncrossing probability. We do not adopt the discarded full-space product majorant as a solution of the boundary-cost problem.

The ADS nonpercolation theorem gives, in the critical state, decay of the probability that each fixed finite seed reaches distance t as t tends to infinity. Its infinite-cluster uniqueness and Cauchy--Schwarz argument does not supply a rate for the seed partial B_m when m itself grows proportionally to R and t is a single fixed multiple of R. In ADS the initial current pair is free times plus; at beta_c the spin-state uniqueness and the fixed-edge generating-function identity identify their current limits with the same critical free current. This legitimizes the qualitative application to the double-free pair and does not add a quantitative moving-annulus estimate.

The one-arm paper's first-exit statement applies in d>=2, while its chosen-domain estimate used to derive a polynomial upper bound for the double-current point arm is explicitly proved in d>=4. Neither that chosen-domain estimate nor its logarithmic four-dimensional version is imported into OCB19 or assumed available in three dimensions.

## 7. A direct root-mass sufficient condition

The cavity bound can be evaluated at the actual random seed K^+, avoiding a separate deterministic inner-cube confinement hypothesis. This is a sufficient-condition reduction; its remaining average has not been estimated.

Let R>=1 and T>=R be real, t=floor(T)>=2, and sample the original free FK-Ising law in B_T=B_t, with q=2 and edge parameter 1-exp(-2beta_c). Let K=K_{B_T}(0), W_R(K)=|K intersect B_R|, and
\[
 \chi_{R,T}^{\mathrm f}=\sum_{x\in B_R}G_{B_T}^{\mathrm f}(0,x),
 \qquad
 d\nu_{R,T}^{\mathrm f}
     =\frac{W_R(K)}{\chi_{R,T}^{\mathrm f}}\,d\phi_{B_T}^{\mathrm f}.
 \tag{OCB20}
\]
The root diagonal is retained, so both the mass and denominator are positive. Let K^+ be K together with its nearest neighbors in Z3, and define, using currents independent of K,
\[
 q_T(K)=P_{\infty,\infty}^{\varnothing,\varnothing}
             (K^+\not\leftrightarrow{\mathbb Z}^3\setminus B_{t-1}),
 \qquad
 Q_{R,T}=E_{\nu_{R,T}^{\mathrm f}}q_T(K).
 \tag{OCB21}
\]
These are the actual laws and quantity in VCB; neither the FK source bias nor the current marginal is changed.

If K^+ meets the target then q_T(K)=0, including its zero-length connection. Assign b_T(K)=1 in that case. Otherwise define
\[
 b_T(K)=
   \min\!\left\{1,\ 
        \inf_{\pi,{\cal S}}{\cal F}_{\pi,{\cal S}}(K^+,t)\right\}
   \quad\hbox{when }K^+\subset B_{t-1}.
 \qquad
 q_T(K)\ge1-b_T(K),\quad
 Q_{R,T}\ge1-E_{\nu_{R,T}^{\mathrm f}}b_T(K).
 \tag{OCB22}
\]
The infimum ranges only over the finite collection of seed orderings and deterministic sets in OCB15. If no admissible family exists, the cost is defined to be one; when K^+ is contained in B_{t-1}, singleton S_i={a_i} already ensure that the family is nonempty. The empty seed set, if considered outside the root-cluster application, has cost zero. At each fixed t there are finitely many possible K, so the selected values are measurable and no uniform optimizer theorem is required. The sets can depend on K but are not chosen after observing the independent currents. The near-boundary cases contribute one to the cost; they are not silently discarded.

It follows that the concrete condition
\[
 \exists\,c\ge16,\ \theta\in[0,1),\ R_0\ge1\quad
 \forall\,R\ge R_0\ {\rm real}:\qquad
 E_{\nu_{R,cR}^{\mathrm f}}b_{cR}(K)\le\theta
 \tag{OCB23}
\]
would give Q_{R,cR}>=1-theta for the same single c and for all those real scales. This condition uses two-point functions in specified inherited-coupling domains and the original free FK root-mass law. It does not separately assume both a root-set confinement probability and a deterministic annulus noncrossing probability. It is stronger than merely knowing that each fixed K has a positive q_T(K), and it is not proved here.

For the link back to the existing original-model boundary problem, FBR26 gives the exact infinite-root-mass confinement factorization. With VCB's separately supplied pointwise comparison exp(-L_T(K))>=q_T(K) as an additional input, it yields
\[
 \nu_R(K_\infty(0)\subset B_{cR})
 \ge (1-\delta_{R,cR})Q_{R,cR}
 \ge (1-C_B/c)(1-\theta)
 \tag{OCB24}
\]
under OCB23, where FBR24 pays delta_{R,cR}<=C_B/c. If the same c appearing in OCB23 also satisfies c>=max(16,2C_B), the last bound is at least (1-theta)/2. No enlargement of c is assumed to preserve OCB23 without proof. The first implication uses VCB and FBR; the new finite-current argument above does not re-prove that input or claim a new independent review of it. No positive Binder constant follows here without the other original-model ingredients required by the relevant route.

The order of limits is: fix R,T,K and each admissible family; take the outer current boxes to infinity; obtain OCB22 on the finite list of K; and only then ask for the all-real-scale uniform estimate OCB23 with one fixed c. Selecting an arbitrarily large T_R after fixing each R does not prove OCB23.

## 8. Source registry and actual reading scopes

All repository objects in this table are in TheorySwampland/ising-model. P332 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/, P333 uses the corresponding 3.3.3 prefix, and P335 uses 3.3.5. The current source comparison is bounded to the listed actual objects; it is not a new all-unit or literature-exhaustiveness audit. The next-batch repository baseline supplied by root is 7ca8a68d738704c3f54ce4b2f7c49c2868aa5200; earlier source-read times remain historical and are not relabeled as reads at that checkpoint.

| Source and use | Exact object identity | Actual reading scope for this work |
|---|---|---|
| P332/work/fk-root-mass-boundary-remainder.md (FBR): normalized partitions, standard partition inequality, the actual root-mass law, and the all-real-scale susceptibility deficit | b2aac4ce2837e5819dd7662f3d374d09bf049031; 28,997 B / 312 LF; SHA-256 d08944e048a64f07944d00151f54e509876eb9f8b26e609b2a7a0ede1bbfef73 | Fresh whole fetch and hash at 2026-10-09 10:33:33 UTC; complete LF1-312 read by 10:33:46. Its own BS/SPC and other ancestor scopes remain as stated in FBR and are not expanded into new whole-source claims here. |
| ABP exact author raw, corresponding to the mathematical body at P332/work/actual-boundary-parity-completion.md: the same normalized partition ratio and the distinction from the FK edge exponential | 7dc42fbd170bbd29cb6958fd9e6102e7e1b057e1; 38,534 B / 408 LF; SHA-256 1d4789ee50fbfba1b3654d8b2f26b151fc0bb3d8d0dce91495abdf523b6d5a6e | This agent coauthored and completely read the actual raw at 09:12:14; the whole actual object was freshly fetched and hash-matched at 10:33:33. OCB3 is also proved above. ABP's earlier parity/rank-counting and SPC inputs retain their explicit source-local reading scopes. |
| P332/work/vacuum-set-connection-completion-bound.md (VCB): q_T, Q, and the adopted exp(-L_T)>=q_T bridge used only in OCB24 | Canonical 765ed186afbae5e615000e8762f5c478e34c4028; 33,651 B /378 LF; SHA-256 e5d65cfb4c5c999c7fc8a3303737abd97aa60ebc468da462491f723001b625d3. Earlier author raw dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d; 32,675 B /378 LF; SHA-256 5ae5e610a4f3e29176afba45789e1e59fb25d2cfb4aab297bca0d6f349a6fd65. | The raw was fetched at 10:06:32 and fully read as frozen-author exploration input while review was pending. After publication, the actual canonical was freshly fetched and hashed at 10:42:32; its complete LF1-378 and the complete final review LF1-179 were then read. This is source intake, not a new independent review vote. The finite OCB1-19 results do not require VCB. |
| P332/work/review-vacuum-set-connection-completion-bound.md: the one existing complete VCB nonauthor review and exact binding | f4aa3b6b1389c1f0c6db12361c1ac8de52d619f6; 27,631 B /179 LF; SHA-256 2a7830221c9c2fed56ec68ae5c7275225d046732dc3143fb1acef06ca6cd6748 | Fresh actual whole fetch and hash at 10:42:32; complete LF1-179 read. Its reviewer is batch85_energy_bridge; this agent did not coauthor or review VCB. The original quantitative hypotheses remain unpaid. |
| P333/work/single-current-positive-component-prediction.md (PT): complete-component exterior squares and the existing r-squared avoidance expression | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76; 19,428 B /241 LF; SHA-256 be5bb8983baa2acb4712899459051ad18fad4468134a089de82aede881531edf | Fresh actual whole fetch/hash and complete LF1-241 read during this draft. PT8-PT11 are credited directly, including the retained coincident physical mark case. PT's authors are retained_profile_continuation and its own Ising 3.3.3 root; that source-local root is not identified with the present root. No new full ancestral-source or PT independent review is claimed. |
| P335/work/single-current-occupancy.md: the earlier partition inequality and arbitrary restricted-component deletion comparison | a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9; 21,081 B /460 LF; SHA-256 a9f495d7a02ec9c7dcdaaf86ba74a553eca7abeaa976fa39ddd4fe686d3fea34 | Actual whole fetch/hash; LF1-40,131-230,431-460 read. Equations (4.1)-(4.5) already prove the single-current version of the restricted-component comparison. No whole manuscript, numerical-example or complete-review reading is claimed. |

Primary literature actually read:

- Diederik van Engelenburg, Christophe Garban, Romain Panis, and Franco Severo, [One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v2](https://arxiv.org/pdf/2510.23423v2). Complete switching/current definitions and backbone section at rendered PDF LF4049-4344, complete Lemma 6.1 statement and proof at LF5360-5587, and the chosen-domain proof and high-dimensional use at LF5093-5315 and LF5588-5659 were read. The all-d first-exit mechanism is credited to this source; Section 2 supplies the finite reconstruction with an explicit cut-first order and inherited-coupling coefficient. The source's last-target sum is used as an inequality when it is only bounded by one; paths before exit stay in S. No whole-paper or complete AF86 ancestor reading is claimed.
- Michael Aizenman, Hugo Duminil-Copin, and Vladas Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author PDF dated February 20, 2014. The current-convergence Theorem 2.3 statement at LF817-850, the complete infinite-cluster uniqueness argument at LF1039-1250, and Theorem 3.1 with its complete proof at LF1251-1349 were read. This reading supports only the qualitative comparison discussed in Section 6, not a quantitative moving-annulus premise.

The standard switching/coloring mechanism, the standard partition inequality, PT's complete-component squared exterior ratio, and the earlier restricted-component deletion comparison are not claimed as new. The distinct composition is the ordered representative count OCB12, its explicit cavity two-point bound with the independently reconstructed first-exit step, and the fixed-window application to the original root-mass quantity. The strict two-site example checks an improvement over the corresponding unpeeled analytic sum and supplies no asymptotic lower bound.

## 9. Remaining work and provenance of this draft

The remaining research task in this route is to bound the actual cavity sum, or its capped original-root-mass average, on one fixed macroscopic ratio. Neither ADS nonpercolation, the known bulk two-point estimate, nor a finite partition ratio supplies that estimate. The construction does not identify a pure-power field normalization, prove limiting-field uniqueness, establish a scale-uniform non-Gaussian Binder floor, or close Ward, special conformal, or Osterwalder--Schrader gaps.

Root has independently checked the cited first-exit source's displayed inequality direction and path-domain notation and requested the precise finite-window limit and dimensional scope. batch85_current_core performed independent finite route checking from a minimal synopsis of the seed strategy. Root reported its cautions about complete crossing-component counts, holes in the domain, and the absence of edges to deleted vertices in the cut; those cautions are retained in the author preparation. This activity is not a complete manuscript review and is not counted as an additional independent review vote. During the first complete nonauthor review, batch85_energy_bridge identified a must-fix in actual raw 4ad1727766d163948ad944f4713804ee19c1e37f at LF226: the intermediate radius ell was not declared integer although the exact cut count and distances were written in the integer form. The author accepts that defect. This revised raw explicitly restricts m,t,ell in Section 6 to integers and states the real-R dimensional check using integer choices. The 24 displayed formulas are textually unchanged, but their mathematical scope has been repaired; this is not a historical or navigation-only canonical change. The first raw and the earlier saved history 689103b14e15b4017de52e75fde1770da86f03a6 remain unchanged; the first review's complete defect record must also be preserved when received. The present author revision requires a renewed complete nonauthor review of the entire revised text; no pass or extra independent vote is claimed. No save of this revised raw has been attempted.

The first author raw was frozen at 2026-10-09 10:51:20 UTC and was subsequently saved and fully read back; that status is historical. Revised author freeze: 2026-10-09 11:03:27 UTC. The full revised body and all 24 displayed formulas OCB1-OCB24 have been read and checked; the integer-radius correction is an explicit postreview mathematical scope repair. The complete old raw, earlier drafts, and old-to-new correction map are independently backed up in memory. A renewed complete nonauthor review is pending. The original quantitative boundary, normalization, non-Gaussianity, uniqueness and conformal-limit gaps remain open. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 4bc7e69916bf72fa4a1244d756966dcf7f0a7e15 and fully read back at 2026-10-09 11:09:34 UTC. Its separately actual complete raw-review prefix is 00fc2fce9f03047bbfc0770d08fa045dd725a01e, 31003 B /158 literal LF, SHA-256 946b85e3b099d67f8f1413934cecd94318d66f119ef3d391bae854bf86065854, read back at 2026-10-09 11:16:48 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
