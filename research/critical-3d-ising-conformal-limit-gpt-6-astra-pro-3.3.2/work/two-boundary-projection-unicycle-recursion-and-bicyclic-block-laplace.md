# Two-boundary projections, unicycle raw recursion, and scalar deletion on blocks with two independent cycles

**Ising 3.3.2. TB manuscript, from unchanged author-v1, 2026-10-12 UTC. Author: /root/same_width_independent_review, acting as a forming researcher. This manuscript has received its own [complete independent review and actual author acceptance](review-two-boundary-projection-unicycle-recursion-and-bicyclic-block-laplace.md).** It is separate from the frozen cactus manuscript CR and from all completed DG, DL and WR reviews. The coordinating investigator proposed the arbitrary-probe unicycle route and its theta consequence. The author supplied the positive quadratic conditional-projection argument, its explicit path formulae, the complete attached-leaf closure, and the resulting block and scalar statements. The investigator and /root/inverse_loss_frontier supplied and checked the more general two-boundary-component formulation. The inverse investigator also supplied the earlier finite-five-site activity route. These are formation contributions, not review votes.

This manuscript proves the raw correlation recursion for every source cardinality on any finite graph whose blocks have at most two independent cycles, and proves the corresponding complete-hole scalar Laplace comparison. In particular this includes theta blocks, which are not cactus blocks. The principal intermediate statement is stronger: on every finite connected graph with at most one cycle, the raw recursion holds for the covariance against an arbitrary pair of physical vertices, whether or not that pair is an edge. A separate source-specific lemma works on arbitrary graphs when the components containing the probe have at most two boundary source vertices. None of these statements asserts the general raw recursion on an unrestricted graph or on the three-dimensional cubic lattice. The original conformal-limit problem, original-row inverse-loss estimates, and critical uniformity remain open.

## 1. Model, statements, and the distinction between a probe and an edge

All finite models below are free, zero-field Ising models on finite simple graphs with finite nonnegative pair couplings. A coupling J_e includes any inverse-temperature factor. For a set A of distinct physical vertices and a possibly repeated probe pair a,b, write

\[
 G(A)=E\sigma_A,\qquad \sigma_A=\prod_{i\in A}\sigma_i,
 \qquad G(\varnothing)=1,\qquad
 D_{ab}(A)=\operatorname{Cov}(\sigma_A,\sigma_a\sigma_b).
 \tag{TB1}
\]

Products always reduce by sigma_i squared equal to one. Thus G(i,i)=1, and D_aa(A)=0. A source pair in a sum means a two-element subset of A and is counted once. An arbitrary probe need not be an allowed edge. The strong raw property is

\[
 \mathcal S(H):\qquad
 D_{ab}(A)\le
 \sum_{\{i,j\}\subset A}D_{ab}(i,j)G(A\setminus\{i,j\})
 \quad\text{for all even }A\text{ and all }a,b\in H.
 \tag{TB2}
\]

The weaker edge property P(H) requires TB2 only when {a,b} is an allowed edge, including a zero-coupling edge. In that case D_ab(A)=partial_{J_ab}G(A). The raw remaining moment in TB2 is literal; it is not replaced by its Wick upper bound. Empty A gives zero, and a two-element A gives equality. GKS gives nonnegativity of all displayed raw even moments and all covariances of spin products used below, including their physical-label collisions.

**The assertions.** First, a conditional-projection criterion proves TB2 for a specified A,a,b on any finite graph. Second, every finite tree and every finite unicycle, including arbitrary attached finite trees, satisfies S. Third, every finite connected graph with cycle rank at most two satisfies P, and P is preserved by articulation gluing and disjoint union. Consequently every finite graph all of whose blocks have cycle rank at most two satisfies P. For each such graph H, every nonnegative source f, every deterministic vertex hole C, and D=H\setminus C with its induced free couplings, this gives

\[
 0\le \log L_H(tf)-\log L_D(tf_D)
    \le \frac{t^2}{2}\bigl(V_H(f)-V_D(f_D)\bigr),
 \qquad t\in\mathbb R,
 \tag{TB3}
\]

where L_H(tf)=E_H exp(t sum_i f_i sigma_i) and V_H(f)=E_H(sum_i f_i sigma_i)^2. The restriction is on the graph blocks, not on the number of physical source sites. A countable fixed-ell-one version is proved in Section 8. We do not claim S for all these two-cycle blocks.

## 2. A positive quadratic conditional projection is sufficient

Fix an even physical set A and an arbitrary pair probe Y=sigma_a sigma_b. Suppose there is an exact conditional expectation

\[
 E[Y\mid\sigma_A]=c_0+
       \sum_{\{p,q\}\subset A}c_{pq}\sigma_p\sigma_q,
 \qquad c_{pq}\ge0.
 \tag{TB4}
\]

There is no required sign for c_0. All expectations, covariances and the marginal of sigma_A in the next argument are those of the original full graph H. No covariance inequality under a signed fixed boundary is assumed.

For a two-set {p,q} contained in A, let R=A\setminus{p,q} and g=G(p,q). Direct spin multiplication and GKS give

\[
 \begin{aligned}
 &(1-g^2)G(R)-\operatorname{Cov}(\sigma_A,\sigma_p\sigma_q)\\
 &\hspace{18mm}=g\bigl(G(A)-gG(R)\bigr)\ge0.
 \end{aligned}
 \tag{TB5}
\]

By TB4 and TB5, D_ab(A) is at most sum_{pq} c_pq Var(sigma_p sigma_q) G(A\setminus{p,q}). On the other hand, for each two-set {i,j} contained in A,

\[
 \begin{aligned}
 D_{ab}(i,j)
 &=\sum_{\{p,q\}\subset A}
       c_{pq}\operatorname{Cov}(\sigma_i\sigma_j,\sigma_p\sigma_q)\\
 &\ge c_{ij}\operatorname{Var}(\sigma_i\sigma_j).
 \end{aligned}
 \tag{TB6}
\]

The last step is the original zero-field GKS inequality, term by term. Multiply TB6 by its own nonnegative G(A\setminus{i,j}) and sum over {i,j}. The matching diagonal terms pay the preceding upper bound for D_ab(A). This proves TB2 for the specified A and probe. In particular, when a,b themselves belong to A, one pair is already sufficient by TB5. The conditional-projection criterion is source-specific, and does not assert that an arbitrary graph has S.

### 2.1 A two-boundary condition produces the projection

Condition on all spins at A. The components K of H\setminus A are conditionally independent. Define the boundary source set of K to consist of the vertices of A joined to K by an allowed edge. Suppose that every such component containing at least one of a,b has at most two boundary vertices. Components containing neither probe have no restriction. If a or b already belongs to A its spin is simply a conditioned source spin.

For a component with two distinct boundary vertices i,j, form an auxiliary finite graph K^+ consisting of that component, those two boundary vertices, and the edges internal to the component and from it to the boundary. It has zero field. A possible edge entirely inside {i,j} can be omitted: with the boundary fixed it contributes only a constant and does not change the conditional law in K. Marginalizing the rest of the original H is not how K^+ is defined. Its boundary correlation g=G_{K^+}(i,j) generally differs from G_H(i,j).

Every configuration of this finite auxiliary Ising graph has positive weight. Therefore |g|<1 even if some allowed couplings are zero. Global spin-flip symmetry implies that for a single spin x in K its conditional mean is alpha sigma_i+beta sigma_j. Computing the two boundary correlations solves for the coefficients:

\[
 \begin{aligned}
 \alpha&=\frac{G_{K^+}(x,i)-gG_{K^+}(x,j)}{1-g^2}\ge0,\\
 \beta&=\frac{G_{K^+}(x,j)-gG_{K^+}(x,i)}{1-g^2}\ge0.
 \end{aligned}
 \tag{TB7}
\]

For example, the first numerator is Cov_{K^+}(sigma_x sigma_j,sigma_i sigma_j), so its sign follows from ordinary GKS in the auxiliary zero-field graph. For one boundary vertex i the conditional mean is G_{K^+}(x,i) sigma_i, with a nonnegative coefficient. With no boundary it is zero. These formulae could also be obtained from spin flip and FKG, but the displayed GKS calculation fixes the precise measure and signs.

If both probes lie in the same component with two boundary vertices, their even conditional product must have the form c_0+c_1 sigma_i sigma_j. Its nonconstant coefficient is

\[
 c_1=\frac{\operatorname{Cov}_{K^+}
                  (\sigma_a\sigma_b,\sigma_i\sigma_j)}{1-g^2}
       \ge0.
 \tag{TB8}
\]

No sign for its constant term is needed. With one or no boundary an even conditional product is constant. If the probes lie in different components, conditional independence multiplies their nonnegative linear conditional means. The product is a constant plus nonnegative pair terms on A; coincident boundary labels contribute to the constant by sigma_i squared equal to one. A probe that already lies in A multiplies the other conditional mean and gives the same conclusion. If both lie in A, the projection is their spin product. All cases yield TB4, hence TB2. When A is empty the comparison is already zero and does not need a separate projection proof.

This lemma applies even when the relevant components contain many cycles, provided their incidence with this particular source set meets the two-boundary condition. It says nothing for a component touching three or more source vertices. In particular six generic sources in a connected cubic complement do not meet this sufficient condition.

### 2.2 Explicit path formulae and the simple-cycle base

For transparency, on an interval between two consecutive boundary source vertices i,j, let l and r be the products of tanh couplings on the subpaths i to x and x to j. Direct multiplication of the one-dimensional transition kernels gives

\[
 E[\sigma_x\mid\sigma_i,\sigma_j]
   =\frac{l(1-r^2)}{1-l^2r^2}\sigma_i
      +\frac{r(1-l^2)}{1-l^2r^2}\sigma_j.
 \tag{TB9}
\]

For two ordered interior probes a,b, let l,m,r be the subpath products on i to a, a to b, and b to j. Then

\[
 E[\sigma_a\sigma_b\mid\sigma_i,\sigma_j]
 =\frac{m(1-l^2r^2)}{1-l^2m^2r^2}
   +\frac{lr(1-m^2)}{1-l^2m^2r^2}\sigma_i\sigma_j.
 \tag{TB10}
\]

For distinct source endpoints and finite couplings, the denominator is positive. An empty subpath has product one; a subpath containing a zero coupling has product zero. No division by an individual tanh coupling is used. TB9 and TB10 are explicit examples of TB7 and TB8, not additional assumptions about arbitrary components.

On a simple cycle, removal of a nonempty even source set A leaves intervals, each with at most two boundary source vertices. Thus Section 2.1 applies to every probe pair. This includes two-source sets, source/probe collisions, sources occupying all vertices, and zero couplings on the cycle. Every finite simple cycle has S. A single vertex has S trivially. The attached-leaf result next also builds every tree from a single vertex.

### 2.3 Three boundary sites already require another argument

The two-boundary coefficient argument is sufficient rather than necessary for the raw inequality. A separate analytical formation note by /root/inverse_loss_frontier gives a strict obstruction to extending that coefficient argument to three boundary sites. The author of the present manuscript wholly read that note and independently checked its displayed conditional-spin algebra before using the following boundary example.

Take the six vertices b=(0,0,0), c=(1,0,0), a=(2,0,0), x=(0,1,0), y=(0,0,1), z=(3,0,0) and their induced nearest-neighbor graph. Its five edges are bc, ca, bx, by, az. Give all edges the same finite coupling beta greater than zero, put A={a,x,y,z}, and use the absent probe pair a,b. The complement on {b,c} touches precisely the three source vertices a,x,y. Summing c with the four source spins fixed gives

\[
 E[\sigma_a\sigma_b\mid\sigma_A]
   =\sigma_a\tanh(h\sigma_a+\beta\sigma_x+\beta\sigma_y),
 \qquad h=\tfrac12\log\cosh(2\beta)>0.
\]

The term beta sigma_a sigma_z cancels from this conditional distribution. The coefficient of the physical source pair sigma_x sigma_y in the unique multilinear expansion is

\[
 \begin{aligned}
 c_{xy}
 &=\tfrac14\{\tanh(h+2\beta)+\tanh(h-2\beta)-2\tanh h\}\\
 &=-\frac{\sinh(2h)\sinh^2(2\beta)}
       {[\cosh(2h)+\cosh(4\beta)][\cosh(2h)+1]}<0.
 \end{aligned}
\]

All sixteen source configurations have positive marginal probability, so another almost-sure quadratic representation cannot change this coefficient. This is a failure of the coefficient premise TB4, not of TB2: the graph is a tree and the attached-leaf proof below covers its arbitrary probe directly. The predecessor note also pays that four-source raw comparison by the previously available SB fourth-order result, independently of the present tree proof. This example explains why the leaf argument is needed even though the cycle base has an elementary two-boundary projection.

## 3. The pointed raw Gaussian inequality, including collisions

We will use, on any finite zero-field ferromagnet, for B odd and any physical vertex b,

\[
 G(B\mathbin\triangle\{b\})
       \le\sum_{i\in B}G(i,b)G(B\setminus\{i\}).
 \tag{TB11}
\]

If b belongs to B, the term i=b is already exactly the left side, and the other terms are nonnegative. If b does not belong to B, take two independent currents with source sets B union {b} and empty. In their union, the component of b contains another source i in B, since each component contains an even number of sources. Consequently one is at most sum_{i in B} 1_{b connected to i} pointwise. With Z(S) the unnormalized current source partition, the ordinary switching identity is exactly

\[
 Z(B\cup\{b\})Z(\varnothing)
   P^{B\cup\{b\},\varnothing}(b\leftrightarrow i)
      =Z(\{b,i\})Z(B\setminus\{i\}).
 \tag{TB12}
\]

Summing and dividing by Z(empty)^2 proves TB11. Impossible sectors can be read unnormalized, or reached by continuity from strictly positive couplings; no division by a vanishing source correlation is required. This is the ordinary pointed raw Gaussian inequality. It is not a derivative of a Wick bound or a comparison of three-current and two-current connection events.

## 4. Attaching one leaf preserves the strong property

Let H have S and attach a new leaf ell to v in H by a finite nonnegative coupling. Put q=tanh J_{v ell}. In the extended zero-field graph H^+, the old spin law is exactly the law on H and

\[
 \sigma_{\ell}=\eta\sigma_v,
 \qquad \eta\text{ independent of all old spins},
 \qquad E\eta=q,\quad\eta^2=1.
 \tag{TB13}
\]

This remains exact for q=0. We show S(H^+) for every even source set A and every probe. Equal probe endpoints have zero covariance, so assume they are distinct.

If neither a source nor a probe uses ell, everything is an old-graph statement. If A does not contain ell and the probe is ell,b, both the left covariance and every source-pair covariance in TB2 are q times their old-graph counterparts for the probe v,b; remaining moments are unchanged. The old S property pays the comparison, including b=v where the old probe is constant.

Next suppose ell belongs to A and the probe lies entirely in H. Put B=A\setminus{ell}, so B is odd, and F=B triangle {v}, which is even. The left covariance is q D_ab^H(F). If v does not belong to B, a pair in F not containing v is the same actual pair in B, with its remaining moment multiplied by q. A pair {v,i} in F is replaced by the actual pair {ell,i}: its covariance is q D_ab^H(v,i), while its remaining moment is G_H(B\setminus{i}). These are precisely the old S terms multiplied by q. If v belongs to B, then F=B\setminus{v}; use only pairs in F, for which the remaining full moment is q G_H(F\setminus{i,j}). All other actual terms are nonnegative. This proves the comparison for an old probe.

The remaining case is ell in A and the probe ell,b, with b in H. Keep B,F as above and write c=G_H(v,b), M=G_H(B triangle {b}). The exact left side is

\[
 \begin{aligned}
 D^{H^+}_{\ell b}(A)
 &=M-q^2G_H(F)c\\
 &=(1-q^2)M+q^2D^H_{vb}(F).
 \end{aligned}
 \tag{TB14}
\]

For a source pair {ell,i}, i in B, its exact covariance and remaining moment are

\[
 \begin{aligned}
 D^{H^+}_{\ell b}(\ell,i)
    &=(1-q^2)G_H(i,b)+q^2D^H_{vb}(v,i),\\
 G_{H^+}(A\setminus\{\ell,i\})&=G_H(B\setminus\{i\}).
 \end{aligned}
 \tag{TB15}
\]

For a pair {i,j} contained in B, their product in the raw right side is

\[
 D^{H^+}_{\ell b}(i,j)G_{H^+}(A\setminus\{i,j\})
   =q^2D^H_{vb}(i,j)
       G_H\bigl((B\setminus\{i,j\})\mathbin\triangle\{v\}\bigr).
 \tag{TB16}
\]

Summing the (1-q^2) terms of TB15 pays the first term in TB14 by TB11. If v is not in B, then F=B union {v}; the q^2 terms in TB15 and TB16 are exactly the complete old S right side for source F and probe v,b. They pay the second term in TB14. If v is in B, use only TB16 pairs in F=B\setminus{v}; those terms already contain the old S right side, and all remaining q^2 terms are nonnegative by GKS. In particular i=v in TB15 has the constant pair (v,v) and zero old covariance. If b=v the old probe is constant everywhere and the same argument works. No division by q, c, a source moment, or an edge product has occurred. This completes every case and proves the attached-leaf closure.

Every finite tree is obtained by successive leaf attachments from a vertex. Every finite connected graph with exactly one cycle is obtained by attaching finite trees to its unique simple cycle. Sections 2 and 4 therefore prove S on all finite trees and unicycles, for all even physical source sets and arbitrary pair probes. These graphs may carry zero couplings on their allowed edges.

For completeness, disjoint unions preserve S. If a probe is in one component, either a source parity in another component makes the left side zero, or the component comparison multiplies by nonnegative even moments of the other components. If the probe endpoints are in two different components, their correlation is zero; only odd source parities in both components can give a nonzero left side. The two applications of TB11 give the comparison from source pairs crossing the two components, exactly as in the bridge calculation in Section 5. All additional terms are nonnegative. Thus S also holds on every finite graph each of whose connected components has at most one cycle.

## 5. From an absent edge to every block with at most two independent cycles

### 5.1 The exact common derivative factor

Fix an allowed edge e={a,b}; put its coupling to zero while keeping all other couplings fixed. Let G_0 be the resulting correlation and write u=tanh J_e, c=G_0(a,b), a_A=G_0(A), and b_A=G_0(A triangle {a,b}). Finite Gibbs multiplication gives

\[
 G_{J_e}(A)=\frac{a_A+u b_A}{1+uc},\qquad
 \partial_{J_e}G_{J_e}(A)
       =\frac{1-u^2}{(1+uc)^2}(b_A-a_Ac).
 \tag{TB17}
\]

The derivative factor is positive and common to every source set. If TB2 for the probe a,b holds in the zero-edge graph, then multiplying it by this factor and using GKS, G_{J_e}(A\setminus{i,j}) at least G_0(A\setminus{i,j}), proves the actual-edge raw recursion for every finite J_e at least zero. The zero-edge covariance and each pair covariance are nonnegative. This reduction does not presume that S survives addition of an arbitrary edge; it gives P at the one restored edge only.

### 5.2 A bridge is paid on arbitrary components

The preceding absent-edge comparison is automatically true if deletion of e disconnects its component. Work first in the connected component containing e, with an even source set A there; other disconnected factors are handled by the disjoint-union argument. Write the two resulting vertex sets as H_1,H_2 with a in H_1 and b in H_2, and A_k=A intersect H_k. The zero-field correlation G_0(a,b) is zero. If |A_1| and |A_2| are both even, the covariance D^0_ab(A) is zero. If both are odd, independence gives

\[
 \begin{aligned}
 D^0_{ab}(A)
    &=G_1(A_1\mathbin\triangle\{a\})
         G_2(A_2\mathbin\triangle\{b\}),\\
 D^0_{ab}(i,j)&=G_1(i,a)G_2(j,b)\quad(i\in A_1,\ j\in A_2),\\
 G_0(A\setminus\{i,j\})
    &=G_1(A_1\setminus\{i\})G_2(A_2\setminus\{j\}).
 \end{aligned}
 \tag{TB18}
\]

Multiply the two inequalities TB11 on the two components. Their right-side product is exactly the sum of the crossing-pair terms in TB18, and pays its first line. This includes a or b belonging to A and all vanishing correlations. Neither component is assumed to have S or P. TB17 now proves the raw edge recursion at every bridge in any finite ferromagnetic graph.

### 5.3 Connected graphs with cycle rank at most two

For a finite connected graph put r(H)=|E|-|V|+1, the dimension of its cycle space. Isolated vertices have rank zero. Take r(H) at most two. A bridge is covered by Section 5.2. Deleting a nonbridge edge leaves a connected graph of rank at most one; that zero-edge graph has S by Section 4. Apply TB17 at the deleted pair. This proves P(H) for every allowed edge and every even A.

In particular a theta graph, consisting of three internally vertex-disjoint paths with the same two endpoints, has rank two. Deleting any of its edges leaves a unicycle with possible attached paths, which is precisely the stronger statement proved in Section 4. This is an actual extension beyond cactus graphs. It does not assert the arbitrary-pair property S on a theta graph.

## 6. Articulation gluing and the graph class

We reproduce the needed edge-property closure so that the enlarged result is not justified by a two-separator analogy. Let H=H_1 union H_2 with intersection exactly the one vertex v and with no edges between the two remaining vertex sets. Assume P on both factors and suppose the varying edge e lies in H_1. Set S=A intersect H_1, B=A intersect (H_2\setminus{v}), epsilon=|B| modulo two, and S'=S triangle E_epsilon with E_0 empty and E_1={v}. Then S' is even. Spin flip at the one boundary vertex gives

\[
 E_2[\sigma_B\mid\sigma_v]
       =c_B\sigma_v^{\epsilon},\qquad
 c_B=\begin{cases}G_2(B),&\epsilon=0,\\G_2(B\cup\{v\}),&\epsilon=1,\end{cases}
 \qquad G_H(A)=c_BG_1(S').
 \tag{TB19}
\]

The marginal on H_1 is its free law, and c_B is independent of J_e. Thus the derivative of the last expression is c_B partial_{J_e}G_1(S'). For pairs in S' avoiding v, the corresponding actual pair on H has the same covariance derivative and its remaining moment is c_B times the old remaining moment. A pair {v,i} is also exact if v is an actual source in A; in this case epsilon is zero.

If v belongs to S' but not to A, then B is odd and the source {v,i} in the factor comparison must be lifted. For each j in B use the actual pair {i,j}. The exact factorization is

\[
 \begin{aligned}
 \partial_{J_e}G_H(i,j)&=(\partial_{J_e}G_1(i,v))G_2(v,j),\\
 G_H(A\setminus\{i,j\})&=G_1(S'\setminus\{i,v\})G_2(B\setminus\{j\}).
 \end{aligned}
 \tag{TB20}
\]

Summing in j pays c_B times that old source-pair term by TB11 on H_2 and GKS for its derivative factor. These lifted pairs are distinct from the internal pairs and from each other. Every unused full right-side term is nonnegative. If v is an actual source and epsilon is one, it cancels from S' and no pair involving v is required. This covers all source parities. Interchanging H_1,H_2 covers edges in H_2. No coefficient c_B was divided out. Thus P is preserved by articulation gluing.

Disjoint union preserves P by factorization: a nonzero left derivative requires even source parity in every other component, after which the relevant component inequality multiplies by their nonnegative moments; otherwise the left side is zero. The unused full terms are again nonnegative.

A finite graph is assembled from its blocks by such single-vertex gluings, together with isolated vertices and disconnected unions. Here an edge bridge is an edge block and a nontrivial block is a maximal two-vertex-connected subgraph. If every block has cycle rank at most two, Section 5.3 supplies P on every block and the preceding argument proves P for H. In a finite simple graph the nontrivial possibilities are a simple cycle or a theta block. One can also use the rank condition directly without this description.

This graph class is closed under taking subgraphs. A two-vertex-connected block of a subgraph lies inside a block of the original graph, and its cycle space embeds into that original block's cycle space; hence its rank cannot exceed two. Bridges and isolated vertices cause no exception. In particular arbitrary vertex holes and finite induced exhaustions remain in the class. The result permits any number of blocks or total cycles, provided each block meets the stated restriction. It does not identify a two-vertex separator with an articulation vertex.

## 7. Complete positive sources give the scalar full-hole bound

Let f_i at least zero on the whole finite H, with no restriction on its support size, and initially t at least zero. Put u_i=tanh(t f_i) and u_A=product_{i in A}u_i, with empty product one. The exact zero-field expansion is

\[
 L_H(tf)=\prod_i\cosh(t f_i)\,\mathcal A_J(u),\qquad
 \mathcal A_J(u)=\sum_{A\text{ even}}G_J(A)u_A\ge1.
 \tag{TB21}
\]

At a varying allowed edge use P term by term, regroup the finite positive sums, and retain the full denominator:

\[
 \begin{aligned}
 \partial_{J_e}\mathcal A_J(u)
 &\le\sum_{i<j}(\partial_{J_e}G_J(i,j))u_i u_j
      \sum_{B\text{ even},\ B\cap\{i,j\}=\varnothing}G_J(B)u_B\\
 &\le\mathcal A_J(u)
            \sum_{i<j}(\partial_{J_e}G_J(i,j))u_i u_j.
 \end{aligned}
 \tag{TB22}
\]

Since u_i is at most t f_i and the derivative factors are nonnegative,

\[
 \partial_{J_e}\log L_H(tf)
      \le t^2\sum_{i<j}f_i f_j\partial_{J_e}G_H(i,j)
       =\frac{t^2}{2}\partial_{J_e}V_H(f).
 \tag{TB23}
\]

Consequently the scalar Gaussian gap B_H(f,t)=t^2 V_H(f)/2-log L_H(tf) is nondecreasing in every allowed coupling on a fixed graph in the class. This argument is the full finite source expansion; neither an order-six truncation nor a factorial remainder is being suppressed.

Source monotonicity is separate and uses ordinary GHS. Let m_i(tf) be the tilted mean. By GHS, each covariance in a nonnegative field is at most its value at zero. Integrating the mean along the nonnegative field ray gives

\[
 m_i(tf)=\int_0^t\sum_j f_j
             \operatorname{Cov}_{sf}(\sigma_i,\sigma_j)\,ds
       \le t\sum_jG_H(i,j)f_j,
 \qquad
 \partial_{f_i}B_H(f,t)=t^2(G_Hf)_i-tm_i(tf)\ge0.
 \tag{TB24}
\]

To compare H with its complete vertex hole D=H\setminus C, first decrease to zero every coupling incident to C while keeping all vertices, then decrease all f_i in C to zero. TB23 and TB24 show B_H(f,t) at least B_D(f_D,t); isolated zero-field vertices in C cancel exactly from normalized L and contribute zero to V. Reversing these operations, ordinary GKS and nonnegative-field magnetization show L_H(tf) at least L_D(tf_D). Equivalently the left inequality follows directly from the positive activity expansion and its coupling/source monotonicity. This proves TB3 for t at least zero. Zero-field spin flip gives L(tf)=L(-tf), and V is unchanged, so all real t follow. The full original f and the literal restriction f_D are used, with no renormalization after deletion.

## 8. The fixed-ell-one passage on a countable graph

Let H be a locally finite countable graph with finite nonnegative couplings. Assume every finite induced subgraph belongs to the block class of Section 6. Take its zero-field free state obtained from finite free induced exhaustions, a deterministic set C that may be infinite, D=H\setminus C, and a fixed f at least zero with W=sum_i f_i finite. The hole state is the free state on D. No susceptibility or critical scaling assumption is needed for this passage.

Choose an increasing finite induced exhaustion H_n and let D_n=H_n\setminus C and f_n=f restricted to H_n. Every finite pair satisfies TB3. For a fixed finite even spin set, its free expectation converges monotonically by GKS under enlarging the graph and its nonnegative couplings; odd expectations are zero. These moment limits determine the consistent finite-dimensional free spin distributions, both on H and on D. Since the sources have a common bound |X_{f_n}| at most W, truncating to a common finite support gives deterministic errors

\[
 |X_f-X_{f_n}|\le\sum_{i\notin H_n}f_i,\quad
 |X_f^2-X_{f_n}^2|\le2W\sum_{i\notin H_n}f_i,\quad
 |e^{tX_f}-e^{tX_{f_n}}|
      \le |t|e^{|t|W}\sum_{i\notin H_n}f_i.
 \tag{TB25}
\]

Use a fixed finite truncation first to apply local convergence, and then send its ell-one tail to zero. This proves convergence of V_{H_n}(f_n), L_{H_n}(tf_n) and the corresponding hole quantities to the full and hole free-state values. Symmetry gives every L at least one, so the logarithm passes continuously. Taking limits in TB3 proves its countable version at these fixed f,t and couplings. Arbitrary deterministic C does not change the tail bound, and D_n exhausts D.

This is not an infinite-volume derivative interchange or a statement uniform in a moving source, beta, or Gaussian width. There is no random-current root mixture in this limit argument, and no replacement of an original susceptibility row by a profile prior. The original cubic graph is not in the stated block class.

## 9. Scope, sources, and formation record

The new graph conclusion is P and the scalar TB3 on blocks with at most two independent cycles. The intermediate unicycle conclusion is the genuinely stronger S for arbitrary pair probes. The arbitrary-graph two-boundary lemma is only for the source and probe satisfying its displayed boundary condition. We do not infer S for theta blocks, P for arbitrary graphs, entrywise monotonicity of all cumulants, signed-source Gaussian-gap comparison, or a matrix order for any weighted deletion kernel. Nor do we infer an inverse-loss upper tail, a Binder lower bound, conformal covariance, uniqueness of scaling limits, or any missing estimate at beta_c.

The exact direct local predecessor is the preserved [preserved CR author-v1](../input/scalar-full-hole-formation/cactus-raw-recursion-and-scalar-full-hole-laplace-author-v1.md), author-v1, 33,648 UTF-8 bytes / 462 LF, Git blob `3803d21f11037f243ae5639e08ee74562da423df`, SHA-256 `d59e893c849048520f88319ecaa1650f0408bfd77f47953424dd4be4fa864c14`. It was wholly read by its author and frozen before this separate successor was written. At the start of this successor it was undergoing a new independent whole review; formation-side readings are not counted as that review. Its arbitrary-probe tree result and actual-edge cycle reduction motivated the question here. The exact edge factor, pointed raw inequality, articulation closure and scalar deduction are reconstructed above; a later CR prose revision cannot silently change this preserved proof object. During successor formation CR was revised only to specify a cubic-lattice subgraph in its fixed-Gaussian example, with its complete original v1 preserved at the path just given.

The source of the original scalar target is the frozen WR author-v4 `intake/polarized_loss_route/weighted-root-deletion-kernel-obstructions.md`, 33,780 bytes / 452 LF, Git blob `aa666b8b7a3133644d03843adb673a228d5fd607`, SHA-256 `03596ca509fbd855e143ae7f2fd7ef967fb90ccac264495a8bb3f5433883c7ec`, specifically its scalar WR46. The author of this successor had already wholly read that final version in the separate completed WR review and had verified its actual author reception. That historical review is not an independent vote on this successor.

The finite-five-site precursor supplied by /root/inverse_loss_frontier is [preserved finite-five-site formation text](../input/scalar-full-hole-formation/five-site-scalar-deletion-laplace-bound-formation.md), 15,096 bytes / 255 LF, blob `6e5816e6d8ab9abccb745b7c61ecdaa82720d025`, SHA-256 `2c85f93247307b9f199051a8445c08911fd8676eb94a4ace31577bd63851ab87`. It was wholly read during CR formation. It treats arbitrary graphs with at most five source sites using only the paid fourth-order derivative input and GHS. Here TB22 is the all-source version after the raw recursion has actually been paid on the specified graph class. Its unresolved six-point derivative residue is not assumed to have a sign.

The new boundary input for Section 2.3 is [preserved three-boundary formation text](../input/two-boundary-formation/three-boundary-positive-quadratic-projection-obstruction.md), 8,406 bytes / 129 LF, blob `4504b9826cfa89181c10dd39dad4b5d553ed60c9`, SHA-256 `7eb31bfa1e5bbbba689895ceb2715b92fcc556263983cac71e82895b238865f1`. The whole exact body was read and its raw identities recomputed during this successor formation, not during an independent review. Its analytical obstruction and original induced graph are reconstructed in Section 2.3. The input's use of SB for the four-source raw comparison is retained only as an accurately delimited source statement; the main tree theorem here has its own proof.

### 9.1 Bounded comparison with other unit work

Before this successor, the author personally read all three following exact peer bodies in full during CR formation and also independently fetched their full original contents with the GitHub plugin at immutable main commit `4df1a13a71a6d8f7d496d51d2186f4be167560b3`. Returned Git blobs were checked against the local raw bytes. Their local snapshots are read-only in `intake/root_peer_scalar_sources/`. This successor uses those retained complete readings; it does not claim a second new whole reading or an exhaustive search of every unit or ancestor.

| Peer work at the stated immutable commit | Exact byte identity | Scope distinguished from the present result |
| --- | --- | --- |
| [3.3.5 `work/unicycle-source-reduction.md`](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unicycle-source-reduction.md) | 33,153 B / 539 LF; blob `ec9163cb2a2863d9f61f79bc034c14acaa52fc2a`; SHA-256 `35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8` | Actual posterior fourth-square budget with at most three active cycle-root components, positive single-source projection, retained source variance and original observation normalization; also an unrestricted cycle fourth-deficit edge monotonicity lemma. It does not state the arbitrary-source raw pair-covariance recursion TB2 or the full-hole scalar TB3. |
| [3.3.5 `work/cactus-source-reduction.md`](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cactus-source-reduction.md) | 25,641 B / 413 LF; blob `5fc30b31bf8891e5d46d31cc6d03dfef65c094da`; SHA-256 `359d4dcfe3a229dd4d1bec2e45c00d3ca099242ae7396c57093548bd3eb935fa` | Finite cactus actual observation-law reduction, with at most three retained ports per cycle, preserving one source occurrence and a fourth-square budget. The positive single-spin interval formula is a shared elementary mechanism. The present criterion concerns a pair probe conditioned on its entire physical source set, and the leaf proof treats arbitrary source cardinality. It does not extend that older posterior-budget theorem to four ports. |
| [3.3.5 `work/marked-current-coordinate-concavity.md`](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/marked-current-coordinate-concavity.md) | 34,611 B / 629 LF; blob `86d0f16336222865464e8bca02c16ef1ad3c6186`; SHA-256 `10f92a7c18e0d88577fe187853f7ee8f339df5696cd9fdd7f6d316a39c09240f` | Mean-coordinate concavity of actual marked pair-plus-vacuum component weights on graphs glued from edges and triangles, and a fixed-zero-deletion-matrix tensor consequence with precise Gram/root weights. This is neither TB2 nor pointwise full-hole TB3. No current-law or observation conclusion from it is adopted here. |

During the present successor formation the coordinator additionally supplied the newer [3.3.5 `work/theta-marked-curvature-obstruction.md`](https://github.com/TheorySwampland/ising-model/blob/774e457522af712e2ed4eb56d7d2cbe8f9341ff6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/theta-marked-curvature-obstruction.md) at immutable commit `774e457522af712e2ed4eb56d7d2cbe8f9341ff6`. Its exact body is 22,800 bytes / 410 LF, blob `760da3ebdddf6b681c59a61b9aecc18e6a667c4e`, SHA-256 `fdc886542c41eb468285cf73abeec8405fd23c685f2fdfd7c928203c9e472f1f`. The present author read every line of that body, independently hashed the local snapshot, and freshly fetched its complete original contents with the GitHub plugin at that commit, whose returned blob matched. This is a source/scope reading rather than a new independent adoption review of TMC or its ancestors.

TMC supplies an exact finite-field negative coordinate-curvature example for one nonnegative increasing original current-component mark on a nine-vertex induced cubic theta graph. Its explicit equal couplings, complete connected current weights, repeated-root sector, strictly positive full-source refinement with original adapted rates, and actual-output support statement are part of its body. The bad mark asks that all eight old cycle vertices be in the component. TMC expressly does not identify that mark with the original deletion-matrix or Gram cone and does not turn an event of negative curvature into a negative actual average. The present TB2 and TB3 concern zero-field raw correlations and a deterministic complete-hole scalar Laplace difference; they do not imply that every increasing component mark has coordinate concavity at nonzero field. Thus the positive theta result here is compatible with the reported TMC obstruction, including on its displayed finite theta graph. No universal marked-curvature statement is repaired or adopted by this manuscript.

There is no claim of the first cactus, unicycle, theta, or source-reduction result in the repository or literature. These works have equal standing; the distinctions above are mathematical scope distinctions. Their earlier ancestors and review chains are not silently claimed to have been wholly re-reviewed in this successor.

### 9.2 Ordinary Gaussian bounds and the limits of the literature check

During the separate general-graph exploration between CR freeze and this manuscript, the author searched primary sources and opened Newman, *Gaussian correlation inequalities for ferromagnets*, Z. Wahrscheinlichkeitstheorie verw. Gebiete 33 (1975), 75–93, [official primary PDF](https://link.springer.com/content/pdf/10.1007/BF00538350.pdf). The viewed part covered the finite setup and Section 3 statements through the beginning of Theorem 1's proof, including Theorems 1–4 and Remark 3, not the entire paper. Its pointed ordinary Gaussian inequality is compatible with the self-contained TB11–12. Its adjective “strongly” concerns derivatives of explicitly unnormalized partition-function polynomials; that adjective does not by itself give the normalized raw derivative TB2. No unproved generalization from that paper is a premise here.

Other searches located the primary Lis Ashkin–Teller paper and a Lebowitz analyticity paper but no complete theorem/proof from either is adopted. Their title or abstract visibility is not recorded as complete reading. The earlier CR selected Aizenman discussion and abstract-only loop/current searches likewise furnish no general source-current stochastic domination here. In particular the sufficient specific nonconnection comparison CR32 remains unproved on a general graph; no three-current enlarged union is substituted for its original two-current event.

All mathematical work in this manuscript is analytical. The author ran no numerical search or mathematical computation program for this successor. This does not erase wider formation history: the inverse investigator previously reported a separate bounded exact rational six-source check with no found violation, and prior WR formation had finite numerical exploration. The author did not read or execute that exact-search script or its outputs, and none of those search outcomes is proof evidence for any assertion above. The concrete next frontier is an arbitrary-pair recursion on a graph with overlapping cycles, or an alternative general-graph estimate; neither is claimed completed here.
