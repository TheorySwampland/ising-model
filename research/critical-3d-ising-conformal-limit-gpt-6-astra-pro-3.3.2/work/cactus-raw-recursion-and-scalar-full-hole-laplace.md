# Raw correlation recursion and scalar full-hole Laplace comparison on cactus graphs

**Ising 3.3.2. Adopted CR, from complete author-v2, 2026-10-12 UTC. Author: /root/same_width_independent_review, acting here in a new formation role. This is the author-side theorem adopted after the [complete independent review and actual author acceptance](review-cactus-raw-recursion-and-scalar-full-hole-laplace.md).** The previous WR review and its completed author reception are separate, unchanged objects. The coordinating investigator supplied the tree-edge observation and requested the general raw recursion; /root/inverse_loss_frontier supplied the five-site activity argument and the stated current-reduction frontier. The author derived the arbitrary-pair tree bound, the cycle extension, the articulation closure and the bounded full-source conclusion below. All these contributions are formation-side.

The scalar proposal WR46 is proved here on every finite cactus graph, for an arbitrary nonnegative source and an arbitrary deterministic vertex hole. There is no restriction on the number of distinct source sites. The same comparison passes to fixed nonnegative ell-one sources on a locally finite cactus in its free state. The graph restriction is material: the three-dimensional cubic lattice has blocks with overlapping cycles. This manuscript does not prove WR46 on that lattice, the general six-point raw recursion, an original-row inverse-loss upper bound, or the original non-Gaussian conformal limit.

## 1. Finite model and the two assertions

Let H be a finite free, zero-field Ising graph. Its finite pair couplings J_e are nonnegative, and its Gibbs density is proportional to exp(sum_e J_e sigma_a sigma_b). There is no separate inverse-temperature factor in a derivative with respect to J_e. For a set A of distinct physical vertices, write

\[
 G_H(A)=E_H\sigma_A,\qquad \sigma_A=\prod_{i\in A}\sigma_i,
 \qquad G_H(\varnothing)=1.
 \tag{CR1}
\]

For an edge e={a,b}, including one whose coupling is zero, put dot G_H(A)=partial_{J_e}G_H(A). The ordinary finite Gibbs derivative gives

\[
 \dot G_H(A)
   =G_H(A\mathbin\triangle\{a,b\})-G_H(A)G_H(a,b).
 \tag{CR2}
\]

The edge endpoints may coincide with source vertices; the symmetric difference in CR2 is literal. The activity expansion below needs source sets, so no assertion about an extra multiplicity in a list of repeated source occurrences is required. Repeated spin products in a Gibbs derivative are reduced by sigma_i^2=1. An absent allowed edge is handled by the right derivative at zero, which equals the finite analytic derivative there.

The raw recursion at e is

\[
 \boxed{\qquad
 \dot G_H(A)\le
   \sum_{\{i,j\}\subseteq A}
       \dot G_H(i,j)G_H(A\setminus\{i,j\}),
       \qquad |A|\text{ even}.
 \qquad}
 \tag{CR3}
\]

Its right side contains the actual remaining raw moment. It is not a Wick polynomial in two-point functions. GKS gives nonnegativity of every zero-field even moment and of every derivative in CR2. The assertions for A empty and for a two-set are respectively zero and equality.

Here a finite cactus means a graph obtained from single vertices, single edges and simple cycles by repeated identifications at one vertex and by disjoint unions. Equivalently, its nontrivial blocks are edges or simple cycles. This definition allows isolated vertices, attached trees, several cycles meeting at articulation vertices, disconnected components, and zero couplings on allowed edges. It excludes blocks containing overlapping cycles. A single vertex satisfies CR3 trivially.

For f>=0, set

\[
 X_f=\sum_i f_i\sigma_i,\quad
 V_H(f)=E_HX_f^2,\quad
 L_H(tf)=E_He^{tX_f},\quad
 B_H(f,t)=\frac{t^2}{2}V_H(f)-\log L_H(tf).
 \tag{CR4}
\]

If C is any deterministic vertex set and D=H\setminus C is its induced free complement, retain exactly f_D. Define Delta_C(f)=V_H(f)-V_D(f_D). The scalar conclusion is

\[
 \boxed{\qquad
 0\le\log L_H(tf)-\log L_D(tf_D)
       \le\frac{t^2}{2}\Delta_C(f),
       \qquad t\in\mathbb R.
 \qquad}
 \tag{CR5}
\]

The proof first establishes CR3 on cactus graphs, and then uses the full positive activity denominator. Only ordinary GKS and GHS, an explicitly displayed elementary current-switching identity, and finite tree algebra are used. No general higher-cumulant coupling monotonicity or qualified CJN input is adopted.

## 2. One varying edge is hardest when its coupling is zero

This reduction is valid on every finite ferromagnetic graph. Fix all couplings except that of e={a,b}, and let H_0 be the model on the same vertices with J_e=0. Write

\[
 v=\tanh J_e,\qquad c=G_0(a,b),\qquad
 a_A=G_0(A),\qquad b_A=G_0(A\mathbin\triangle\{a,b\}).
\]

Multiplying the zero-edge Gibbs density by cosh J_e (1+v sigma_a sigma_b) gives exactly

\[
 G_{J_e}(A)=\frac{a_A+v b_A}{1+vc},\qquad
 \dot G_{J_e}(A)
 =\frac{1-v^2}{(1+vc)^2}(b_A-a_Ac).
 \tag{CR6}
\]

The positive factor in the derivative is the same for every A. By GKS,

\[
 d_A:=b_A-a_Ac\ge0,\qquad d_{ij}\ge0,
 \qquad G_{J_e}(A\setminus\{i,j\})
               \ge G_0(A\setminus\{i,j\}).
 \tag{CR7}
\]

Thus, if the zero-edge model satisfies

\[
 d_A\le\sum_{\{i,j\}\subseteq A}
                       d_{ij}G_0(A\setminus\{i,j\}),
 \tag{CR8}
\]

then CR3 holds at every finite J_e>=0 with the other couplings fixed. Conversely, validity for all J_e includes J_e=0. This is an exact reduction of the all-coupling assertion to an absent-edge covariance comparison. It does not assert that CR8 is true on an arbitrary zero-edge graph.

## 3. An arbitrary-pair covariance bound on a tree

**Tree lemma.** Let T be a finite tree, A an even set of vertices, and a,b two distinct vertices, whether or not adjacent. Then either Cov_T(sigma_A,sigma_a sigma_b)=0, or there is a pair of distinct marks i,j in A such that

\[
 \boxed{\quad
 \operatorname{Cov}_T(\sigma_A,\sigma_a\sigma_b)
 \le
 \operatorname{Cov}_T(\sigma_i\sigma_j,\sigma_a\sigma_b)
                       G_T(A\setminus\{i,j\}).
 \quad}
 \tag{CR9}
\]

This is stronger than the sum over pairs needed in CR8. The covariance probe may join nonadjacent vertices of the tree.

**Proof.** Root the tree at an arbitrary vertex. The root spin is an independent symmetric sign, and the edge signs eta_e=sigma_x sigma_y are mutually independent with E eta_e=t_e=tanh J_e. For each even A there is a unique edge set F=F_A whose odd-degree vertices are A: an edge belongs to F exactly when either side of its removal contains an odd number of A marks. Multiplying spin products along the rooted tree gives

\[
 \sigma_A=\prod_{e\in F}\eta_e,\qquad
 G_T(A)=t_F,\qquad t_S:=\prod_{e\in S}t_e,
 \quad t_\varnothing=1.
 \tag{CR10}
\]

Let P be the unique a-to-b path and K=F\cap P. Independence of the edge signs yields

\[
 \operatorname{Cov}_T(\sigma_A,\sigma_a\sigma_b)
   =t_{F\setminus P}t_{P\setminus F}(1-t_K^2).
 \tag{CR11}
\]

If K is empty, the covariance is zero. Suppose K is nonempty. Orient P from a to b. Take the first edge and the last edge of K. Within the F-component of the first such edge, delete that edge and take the resulting component containing its endpoint nearer a. This component has an odd number of A vertices, since exactly one removed F edge crosses its boundary. Choose an A vertex i in it. The F path from i to this first-edge endpoint lies off P, apart from its endpoint: otherwise uniqueness of paths in T would force an earlier P edge into F. The same argument at the last K edge supplies j in the component on its b side, with an F path ending there and otherwise off P.

These marks are distinct. Their tree path Q=P_{ij} contains the complete segment of P from the beginning of the first K edge to the end of the last K edge. In particular,

\[
 K\subseteq Q\cap P,\qquad Q\setminus P\subseteq F.
 \tag{CR12}
\]

The statement about an odd number of marks also covers the case where the chosen side is a single marked endpoint. It uses parity of physical marks in the forest F and makes no positivity or nonzero-product division assumption.

Removing i,j from A changes its odd-edge set to F triangle Q. Combining CR10 with the two-product covariance formula gives

\[
 \begin{split}
 &\operatorname{Cov}_T(\sigma_i\sigma_j,\sigma_a\sigma_b)
                          G_T(A\setminus\{i,j\})\\
 &\qquad=t_{Q\setminus P}t_{P\setminus Q}
                 (1-t_{Q\cap P}^2)t_{F\mathbin\triangle Q}\\
 &\qquad=t_{F\setminus P}t_{P\setminus F}
                                    (1-t_{Q\cap P}^2).
 \end{split}
 \tag{CR13}
\]

For the last equality, CR12 implies F\setminus Q is outside P and Q\setminus F is inside P. The edge sets contributing to the products therefore match exactly, with no omitted multiplicities. Since every t_e is in [0,1) and K is contained in Q\cap P, we have t_{Q\cap P}^2<=t_K^2. CR13 is at least CR11. This proves CR9, including zero couplings, without dividing by any t_e. \(\square\)

When a,b are an actual tree edge, K is either empty or that edge. The selected pair may be chosen with its whole path in F, so the displayed comparison is equality for that term. This is the tree-edge observation communicated by the coordinating investigator. CR9 also handles the nonadjacent pair required after cutting a cycle edge.

## 4. Simple cycles satisfy the full raw recursion

Let H be a simple cycle and let e={a,b} be any of its edges. At J_e=0, the remaining allowed graph T is a path and hence a tree. CR9 bounds the absent-edge covariance by one source-pair term, and GKS makes all the other pair terms nonnegative. Thus CR8 holds. CR6--7 carry this inequality to every finite value of J_e.

Consequently CR3 holds for every edge and every even source set on a simple cycle, with no restriction on the number of marks. The same argument works for an edge on the sole cycle of a connected graph whose removal leaves a tree; the articulation argument below also handles all attached branches and all bridge edges in that graph.

For a single edge, CR3 is immediate, since its only nonempty even source set is the pair of its endpoints. Trees can alternatively be obtained from the articulation closure below. Both the edge and cycle assertions include zero couplings by the written formulas or finite continuity.

## 5. The pointed raw correlation inequality used at an articulation

We record the elementary inequality needed to lift an effective articulation mark back to actual source marks. In any finite ferromagnetic graph K, if B is odd and v is not in B, then

\[
 \boxed{\qquad
 G_K(B\cup\{v\})
   \le\sum_{j\in B}G_K(v,j)G_K(B\setminus\{j\}).
 \qquad}
 \tag{CR14}
\]

Here the right side uses actual remaining moments, not a complete Wick expansion.

For completeness let Z(S) be the integer-current source partition, summing prod_e J_e^{n_e}/n_e! over all nonnegative integer currents with source boundary S. Then G(S)=Z(S)/Z(empty). For two currents with boundaries B union {v} and empty, the complete positive-count component of v must contain another odd source j in B. Hence

\[
 1\le\sum_{j\in B}\mathbf1\{v\leftrightarrow j}
 \quad\text{under the }(B\cup\{v\},\varnothing)\text{ law}.
 \tag{CR15}
\]

The source-switching identity is

\[
 Z(B\cup\{v\})Z(\varnothing)
   P^{B\cup\{v\},\varnothing}(v\leftrightarrow j)
   =Z(vj)Z(B\setminus\{j\}).
 \tag{CR16}
\]

It follows by fixing the sum of the two currents and swapping the colors along a v-to-j path. The path exists on the displayed event; the total-current weight and the number of colorings are retained. The source split on the right itself forces this connection. All sums use actual positive-count edges, including positive even counts. Multiplying CR15 by its source partition and using CR16 proves CR14 after division by Z(empty)^2. Zero source-partition sectors follow by continuity or directly by their zero contribution. This is an elementary one-connection identity, not an arbitrary-event switching assertion or a claim of current positive association.

## 6. Closure under joining at one vertex

**Articulation lemma.** Suppose H_1 and H_2 meet only at a vertex v, with no other cross edges, and each satisfies CR3 for every allowed coupling and every even source set. Then their union H satisfies CR3 with the same scope.

**Proof.** Consider first an edge e in H_1. Let A be even and write

\[
 S=A\cap V(H_1),\qquad
 B=A\cap(V(H_2)\setminus\{v\}),\qquad
 \epsilon=|B|\bmod2,\qquad
 E_0=\varnothing,\quad E_1=\{v\},\qquad S'=S\mathbin\triangle E_\epsilon.
 \tag{CR17}
\]

Thus S'=S for epsilon=0, and the set S' is even. Conditional on sigma_v, the two sides are independent. Spin flip in H_2 gives

\[
 E_{H_2}(\sigma_B\mid\sigma_v)=c_B\sigma_v^\epsilon,
 \qquad
 c_B=\begin{cases}
       G_{H_2}(B),&\epsilon=0,\\
       G_{H_2}(B\cup\{v\}),&\epsilon=1.
      \end{cases}
 \tag{CR18}
\]

The partition contributed by H_2 at a fixed sigma_v is independent of its sign. Thus the marginal on H_1 is its original free law, and

\[
 G_H(A)=c_BG_{H_1}(S'),\qquad
 \dot G_H(A)=c_B\dot G_{H_1}(S'),\qquad c_B\ge0.
 \tag{CR19}
\]

Apply CR3 in H_1 and multiply by c_B. Every pair i,j in S' avoiding v consists of actual A marks in H_1. For such a pair,

\[
 \dot G_H(i,j)=\dot G_{H_1}(i,j),\qquad
 G_H(A\setminus\{i,j\})
       =c_BG_{H_1}(S'\setminus\{i,j\}).
 \tag{CR20}
\]

Thus its entire contribution is exactly a term on the desired right side in H. If v is not in S', these terms already pay the bound.

If v is in S', there are two cases. If v is an actual A mark, then B is even. The pair {v,i} is itself an actual source pair, and CR20 with v in place of j remains valid. This pays the corresponding term exactly.

Otherwise v is not an actual A mark and B is odd. For each pair {v,i} in the H_1 recursion, lift its v slot to j ranging over B. The articulation factorization gives

\[
 \begin{split}
 \dot G_H(i,j)&=\dot G_{H_1}(i,v)G_{H_2}(v,j),\\
 G_H(A\setminus\{i,j\})
   &=G_{H_1}(S'\setminus\{i,v\})G_{H_2}(B\setminus\{j\}).
 \end{split}
 \tag{CR21}
\]

By CR14, the sum of the products on the right over j in B is at least

\[
 c_B\dot G_{H_1}(i,v)G_{H_1}(S'\setminus\{i,v\}).
 \tag{CR22}
\]

GKS pays the nonnegative factors that were pulled outside that sum. The lifted pairs are genuine distinct physical source pairs. They do not overlap the pairs wholly in H_1 used in CR20, and different i give different cross pairs. All the remaining pair terms in the full right side are nonnegative, so they may be added. This proves CR3 for e in H_1. The argument for e in H_2 is symmetric. It never divides by c_B, so zero correlation factors cause no exception. \(\square\)

The argument also covers the parity-cancellation case where v is an actual A mark but B is odd. Then v is absent from S'; all used pairs avoid v, and the unchanged factor in CR19 correctly includes the surviving original v mark and the odd branch factor together. No effective mark is silently counted as an extra physical source.

For disjoint unions the property is also preserved. If any component has an odd number of A marks, G_H(A) and its derivatives are identically zero. Otherwise the derivative in one component factors by the nonnegative raw moments in all other components; the within-component source-pair terms reproduce that factorization. Remaining terms are nonnegative.

**Raw recursion theorem.** Starting with the single-vertex, edge and cycle cases and applying the articulation lemma and disjoint-union observation finitely many times proves CR3 on every finite cactus, for every even source set and every allowed edge coupling. In particular, six and all higher even source sizes are included on this graph class.

## 7. The full activity denominator gives the scalar inequality

We now apply the activity method of the five-site formation manuscript FS to a graph on which CR3 holds at every source size. Let S={i:f_i>0}; it may have any finite cardinality. For t>=0 set u_i=tanh(tf_i), u_A=prod_{i in A}u_i, and

\[
 L_H(tf)=\left(\prod_{i\in S}\cosh(tf_i)\right)A_J(u),
 \qquad
 A_J(u)=\sum_{\substack{A\subseteq S\\ |A|\text{ even}}}G_J(A)u_A.
 \tag{CR23}
\]

All summands are nonnegative and the empty summand is one. The cosh factor is independent of J. Substitute CR3 into the coupling derivative of this exact finite activity polynomial and regroup by the differentiated pair:

\[
 \begin{split}
 \dot A_J(u)
 &\le\sum_{\{i,j\}\subseteq S}\dot G_J(i,j)u_iu_j
       \sum_{\substack{B\subseteq S\setminus\{i,j\}\\|B|\text{ even}}}
                                      G_J(B)u_B\\
 &\le A_J(u)\sum_{\{i,j\}\subseteq S}\dot G_J(i,j)u_iu_j.
 \end{split}
 \tag{CR24}
\]

Each inner sum is the restriction of the same full activity to subsets avoiding the differentiated pair. Its omission of nonnegative summands gives the second inequality. Division therefore uses the actual full denominator, not a Wick substitute.

Since u_i<=tf_i and the diagonal zero-field moments are one,

\[
 \partial_{J_e}\log L_J(tf)
 \le t^2\sum_{\{i,j\}\subseteq S}f_if_j\dot G_J(i,j)
 =\frac{t^2}{2}\partial_{J_e}V_J(f),
 \qquad \partial_{J_e}B_J(f,t)\ge0.
 \tag{CR25}
\]

Source removal is a different variation. GHS along the nonnegative field ray gives

\[
 E_{H,tf}\sigma_i\le t\sum_jG_H(i,j)f_j,
 \qquad
 \partial_{f_i}B_H(f,t)
   =t^2\sum_jG_H(i,j)f_j-tE_{H,tf}\sigma_i\ge0.
 \tag{CR26}
\]

For the first inequality integrate the field derivative of the magnetization from zero to t. Its covariance derivative is nonpositive by GHS in nonnegative fields, and its value at zero is G_H(i,j). This part is valid on every finite ferromagnetic graph and makes no cactus or source-support assumption.

To delete C, keep the original vertex set and first set to zero every coupling with at least one endpoint in C. This cut graph is still a cactus on the same allowed graph. Restoring each of those couplings to its original value integrates CR25, and hence

\[
 B_H(f,t)\ge B_{H^{\rm cut}}(f,t)
          \ge B_{H^{\rm cut}}(f1_D,t)=B_D(f_D,t).
 \tag{CR27}
\]

The second inequality reduces the nonnegative source on the isolated vertices of C, using CR26. At zero source those isolated spins have no Laplace or variance contribution, which proves the equality. This proves the upper inequality in CR5. It is not a conclusion from source monotonicity alone; the separate coupling comparison has been paid by CR3.

For the lower inequality in CR5, GKS makes all zero-field even moments increase as the cut couplings are restored, and makes the nonnegative-source Laplace transform increase when its coefficients are restored. The positive expansion CR23 gives the same conclusion directly. Empty C or D, zero sources, and zero couplings are covered. Spin flip makes the formulas even in t and supplies every real t.

**Finite scalar theorem.** CR5 holds for every finite cactus H, every deterministic vertex set C, every nonnegative source f, and every real t. The source may occupy every physical vertex. No leaf, connected-hole, or current-component assumption is used.

## 8. Fixed ell-one sources on a locally finite cactus

Let H now be a countable locally finite cactus with fixed finite nonnegative couplings and its infinite free zero-field state. Let C be any fixed deterministic vertex set, finite or infinite, and use the free state on the induced graph D=H\setminus C. Fix a nonnegative f in ell-one(H) and a finite real t before any exhaustion. Put W=sum_i f_i<infinity.

Use finite induced outer graphs H_n increasing to H, with f_n=f1_{H_n} and actual holes D_n=H_n\setminus C. These finite graphs remain cacti. The usual free-state local convergence follows from monotone zero-field even correlations and spin flip; no uniqueness for arbitrary boundary conditions is assumed. The same observation applies to D_n.

Bounded spins give |X_f|<=W. For a finite core F, the source tail contributes at most ||f1_{F^c}||_1, uniformly in all the finite and infinite states. Thus local convergence followed by that tail bound gives

\[
 V_{H_n}(f_n)\longrightarrow V_H(f),\qquad
 V_{D_n}(f_n1_D)\longrightarrow V_D(f_D),
 \tag{CR28}
\]
\[
 L_{H_n}(tf_n)\longrightarrow L_H(tf),\qquad
 L_{D_n}(tf_n1_D)\longrightarrow L_D(tf_D).
 \tag{CR29}
\]

For example the exponential tail error is at most |t|e^{|t|W}||f1_{F^c}||_1. The quadratic error is at most 2W||f1_{F^c}||_1. Each Laplace transform is at least one by spin flip and Jensen, so the logarithms pass continuously. Taking the limit of CR5 proves the same full-hole scalar comparison on this infinite graph, at the fixed source and couplings.

No susceptibility or component-law bound is used in this deterministic passage. In particular, it is not an infinite source-pair-plus-vacuum row theorem. For a cactus subgraph of the cubic lattice, the restriction of the complete lattice Gaussian w_R(x)=exp(-|x|^2/(2R^2)) is an ell-one source for every fixed R>0; retaining all cubic-lattice edges changes the graph class and is not permitted by this theorem.

## 9. What is still missing on a general graph

The exact reduction CR6 identifies the absent-edge covariance problem as the general frontier. The tree proof uses independent edge signs and the unique path P. The articulation proof removes only components attached through one vertex. Neither step controls a block with overlapping cycles.

There is also a simple arbitrary-graph boundary: when a and b both belong to A, the single pair {a,b} pays CR3. Indeed, with R=A\setminus\{a,b\} and c=G(a,b),

\[
 \dot G(a,b)G(R)-\dot G(A)
 =(1-c^2)G(R)-\{G(R)-cG(A)\}
 =c\{G(A)-cG(R)\}\ge0
\]

by GKS. Therefore a genuinely missing six-set case must have at least one edge endpoint outside that six-set. This observation is not a proof for such outside endpoints, and it does not make the full activity on a large source support automatic.

For comparison, let A be even and use strict positive connected couplings temporarily so that all displayed source laws exist. The general current identity is

\[
 \partial_{J_{ab}}G(A)
  =G(A\mathbin\triangle ab)
      P^{A\mathbin\triangle ab,\varnothing}(a\not\leftrightarrow b).
 \tag{CR30}
\]

On its nonconnection event, the components of a and b each contain an odd number of physical A marks. Removing one such mark from each makes the remaining source set even in every union component. The ordinary switching identity therefore gives the valid reduction

\[
 \partial_{J_{ab}}G(A)
 \le\sum_{\{i,j\}\subseteq A}
       G(A\setminus\{i,j\})G(ij\mathbin\triangle ab)
       P^{A\setminus\{i,j\},\,ij\mathbin\triangle ab}
                                (a\not\leftrightarrow b).
 \tag{CR31}
\]

This is the formation reduction communicated by /root/inverse_loss_frontier. It follows from a union bound over the allowed source pairs and one switching operation; the event is evaluated in the same two-current union on each side of that operation. It is not the target CR3 yet. One sufficient next comparison would be

\[
 P^{A\setminus\{i,j\},\,ij\mathbin\triangle ab}(a\not\leftrightarrow b)
 \le P^{\varnothing,\,ij\mathbin\triangle ab}(a\not\leftrightarrow b).
 \tag{CR32: unproved}
\]

No such general source comparison is adopted or proved here. Inserting a third current and then treating nonconnection in its enlarged union as the original pair-plus-vacuum event would change the observable. General stochastic domination by adding sources is also not an available premise.

There is an elementary boundary case when the second source boundary is empty. For any even B with nonzero source partition, switching and GKS give

\[
 P^{B,\varnothing}(a\leftrightarrow b)
    =\frac{G(ab)G(B\mathbin\triangle ab)}{G(B)}
    \ge G(ab)^2
    =P^{\varnothing,\varnothing}(a\leftrightarrow b).
 \tag{CR33}
\]

The possible second boundaries in CR32 also include two and four distinct vertices. CR33 cannot be applied to those laws by renaming them vacuum. It pays none of the missing cases by itself. Coincident physical edge/source marks are already handled by symmetric differences in CR30--33; zero source sectors follow by continuity at the unnormalized-identity level.

The five-site FS argument pays arbitrary graphs by using only the already proved fourth-deficit coupling monotonicity. Its six-point residue FS18 remains a correct statement of the next general obstruction. The sixth cumulant's sign does not control its coupling derivative. An all-even Wick-increment inequality with larger remaining Wick moments would likewise not replace CR3 or the denominator in CR24.

## 10. Sources, actual readings, formation history, and scope

The source-support activity proof in FS was read completely, all 255 LF, before writing this manuscript. SB was freshly read completely, all 258 LF, including its self-contained fourth-order clock comparison and its explicit general-order boundary. WR author-v4 had already been completely read in the immediately preceding independent WR task; that exact retained reading identifies WR46, its actual full-hole normalization, and the distinction from the two signed-kernel obstructions. This new formation note does not count itself as any independent review of FS or WR.

| Direct local object | UTF-8 bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- |
| intake/inverse_loss_frontier/five-site-scalar-deletion-laplace-bound-formation.md | 15,096 / 255 | 6e5816e6d8ab9abccb745b7c61ecdaa82720d025 | 2c85f93247307b9f199051a8445c08911fd8676eb94a4ace31577bd63851ab87 |
| intake/inverse_loss_frontier/sources/sb.md | 19,282 / 258 | 858e202d49151814556553d45359d31920710184 | a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09 |
| intake/polarized_loss_route/weighted-root-deletion-kernel-obstructions.md | 33,780 / 452 | aa666b8b7a3133644d03843adb673a228d5fd607 | 03596ca509fbd855e143ae7f2fd7ef967fb90ccac264495a8bb3f5433883c7ec |

These three are actual local byte identities independently computed during this formation task. The SB and WR source ledgers retain their earlier remote pins. No new remote retrieval of these three objects is claimed merely from computing a local identity. The selected literature lookups in this task did not provide an adopted general raw-recursion theorem. In particular, the directly consulted random-current discussion in Aizenman's [arXiv:2112.04248v3](https://arxiv.org/html/2112.04248v3), Sections 5.2 and 7, displays covariance and Wick-defect bounds; it is not cited as a proof of CR32 or of the full graph version of CR3. That was selected source reading, not a complete paper audit.

### Bounded comparison with three complete Ising 3.3.5 bodies

After the first complete CR proof was written, the coordinating investigator identified three exact peer bodies for comparison and supplied their fresh raw snapshots. I read each entire body, without relying on its entry-point summary: UR all 539 LF, CA all 413 LF and MCC all 629 LF. I independently computed the complete local hashes and then freshly fetched each complete file through the GitHub plugin at the same immutable pin. The returned actual blobs agree with the locally hashed full bodies. The unit has the same mathematical standing as every other unit; its label or any previous verdict is not a reason to adopt a claim.

All three paths below are in research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ at commit 4df1a13a71a6d8f7d496d51d2186f4be167560b3. The read snapshots are in intake/root_peer_scalar_sources/. They were read only and were not modified.

| Complete peer source | Bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- |
| [unicycle-source-reduction.md](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unicycle-source-reduction.md) | 33,153 / 539 | ec9163cb2a2863d9f61f79bc034c14acaa52fc2a | 35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8 |
| [cactus-source-reduction.md](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cactus-source-reduction.md) | 25,641 / 413 | 5fc30b31bf8891e5d46d31cc6d03dfef65c094da | 359d4dcfe3a229dd4d1bec2e45c00d3ca099242ae7396c57093548bd3eb935fa |
| [marked-current-coordinate-concavity.md](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/marked-current-coordinate-concavity.md) | 34,611 / 629 | 86d0f16336222865464e8bca02c16ef1ad3c6186 | 10f92a7c18e0d88577fe187853f7ee8f339df5696cd9fdd7f6d316a39c09240f |

UR proves an actual posterior fourth-square bound on a unicycle with arbitrary hanging trees when observations occupy at most three cycle-root components. Its quantitative tensor and response bounds retain the original adapted rates, original variance, actual observation law, and t-cubed response normalization. Separately, UR7 proves the zero-field fourth-deficit comparison after cutting any cycle edge for every physical quartet, including repetitions, with no observation restriction. Its explicit tree products, bridge parity, arc elimination and three-spin representation are already existing finite mechanisms. CR does not reclassify the tree-edge case or fourth-deficit monotonicity as a new general fact. Its arbitrary-pair tree covariance lemma and raw remaining-moment recursion are different statements from that fourth-deficit comparison.

CA extends the posterior source reduction to cacti when every retained cycle in the observation subtree has at most three ports. It constructs a positive conditional linear-source map and an exact retained-spin tree law, applies its tree budget once, and preserves the original source variance in the final normalization. These are claims about one source occurrence with observed spins and the actual posterior experiment. CA explicitly does not preserve arbitrary moments with several source occurrences by its conditional-source map. Its complete body contains no CR3 raw all-even coupling-derivative recursion or CR5 comparison for the full Laplace transform of an arbitrary source after a deterministic hole. CR has no observation-port restriction because it proves a different quantity. It does not extend CA's actual posterior budget to four or more observed ports per cycle.

MCC proves coordinate concavity, as a function of one posterior spin mean, for the original likelihood-weighted root-component average of every nonnegative increasing set mark on graphs glued from edges and triangles. It treats arbitrary real fields, derives a same-output score payment under the original component/Gram law, retains each pair normalizer, and obtains finite-time continuity for its fixed zero-field deletion-matrix tensor. It explicitly leaves the moving posterior covariance matrix and the actual posterior fourth tensor outside that payment. This is not a pointwise scalar full-hole Laplace comparison. CR permits simple cycles of arbitrary length and arbitrary nonnegative scalar sources, but does not assert MCC's marked coordinate concavity or score payment on that larger class.

The common articulation geometry and the elementary zero-field conditional-spin identities are credited as shared established mechanisms. The exact CR source-parity lift in CR17--22 concerns raw even source sets and the pointed inequality CR14; it neither imports MCC's field-dependent coordinate argument nor replaces its component/Gram law. No first-cactus-theorem or literature-wide priority assertion is made. This comparison is confined to the three complete pinned bodies and the stated direct own sources; their TP, TG, DC, RP and other ancestors are not newly re-reviewed merely because they appear in those bodies. None of their quantitative posterior theorems is a premise of CR3--5.

### Formation and completion boundary

The elementary current and tree arguments are written above so that the finite graph result does not depend on a broad source-monotonicity claim. Ordinary GKS and the finite nonnegative-field GHS inequality are the named adopted correlation facts; no new complete primary-paper audit of either is claimed here. SB's fourth-order theorem is relevant to the bounded comparison with FS, but no higher cumulant is needed to prove CR9, the cycle case, or the articulation closure.

This author did not run spin enumeration, current truncations, numerical searches, eigenvalue scans, or symbolic mathematical checks. Text tools were used to retrieve sources, write the proof, and compute file identities. The inverse_loss_frontier author separately reported a bounded exact-rational six-source search on general graphs; no output of that search was read or used as a premise of this manuscript. The earlier WR helper's numerical exploration of the scalar question is likewise not a proof input. This record therefore makes no false assertion that the wider formation history contained no computation.

Only intake/six_point_recursion_route was written in this new formation task. The WR report, its author's accepted manuscript, all peer and unit files, and all remote objects remain unmodified by this author. The complete independent review and actual author reception are preserved in the linked review record, together with the resolved example correction and exact accepted-object identities. It is not a review vote from the earlier WR reviewer role.

The conclusion is a graph-class theorem: arbitrary source cardinality and arbitrary true holes are paid on cactus graphs. It supplements the orthogonal FS result, which permits arbitrary graphs but at most five physical source sites. General six-site and all-even raw recursions on overlapping-cycle blocks, the full Gaussian scalar inequality on the cubic lattice, the unchanged original-row inverse-loss upper estimate, a positive-time budget, a Binder lower bound and the original unique non-Gaussian conformal scaling limit all remain unproved.
