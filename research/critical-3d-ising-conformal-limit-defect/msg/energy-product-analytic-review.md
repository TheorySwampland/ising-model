# A signed energy product bound on a graph without a K4 minor

Research date: 2026-10-08. This analytic follow-up proves the full positive-reference bound on every finite graph without a \(K_4\) minor, with arbitrary inhomogeneous signed couplings. The proof uses the classical boundary Pfaffian identity and a graph embedding lemma. It does not settle the corresponding assertion on general graphs or the uniform comparison with the full three-dimensional critical propagator. No enumeration was performed and no historical novelty is claimed.

## Statement

Let \(G=(V,E)\) be a finite graph, with free boundary and zero external field. Give its edges finite real couplings \(\kappa_e\), and let \(J_e\ge |\kappa_e|\) be nonnegative comparison couplings. Write

\[
G_J(a,b)=\langle\sigma_a\sigma_b\rangle_{G,J}.
\]

For two edges \(e=xy\), \(f=uv\) with four distinct endpoints, the target inequality is

\[
\boxed{\quad
\left|\operatorname{Cov}_{G,\kappa}
(\sigma_x\sigma_y,\sigma_u\sigma_v)\right|
\le G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\quad}
\tag{1}
\]

Equation (1) holds if \(G\) has no \(K_4\) minor. More locally, it holds if the two edges belong to different blocks, or if their common two-connected block admits a planar embedding with both edges on the boundary of one face. Blocks attached elsewhere in the graph may be arbitrary.

In particular, all weighted signed ladders, all outerplanar graphs, and all unions of internally vertex-disjoint paths joining two hubs obey (1). Neither frustration nor overlapping cycles alone supplies a counterexample. A counterexample must place both probe edges in a block containing a \(K_4\) minor; even that condition is only necessary, not sufficient.

## Cofacial energy pair

Suppose first that a planar embedding has the four distinct endpoints in cyclic order \(x,y,u,v\) on one face. The boundary Pfaffian identity gives

\[
\langle\sigma_x\sigma_y\sigma_u\sigma_v\rangle_\kappa
=G_\kappa(x,y)G_\kappa(u,v)
-G_\kappa(x,u)G_\kappa(y,v)
+G_\kappa(x,v)G_\kappa(y,u).
\tag{2}
\]

The primary statement is Aizenman, Duminil-Copin, Tassion, and Warzel, [arXiv:1801.04960v2, Theorem 1.1, printed p. 3](https://arxiv.org/pdf/1801.04960v2), which explicitly allows arbitrary couplings on a finite planar graph. Their §1.4, equations (1.5)–(1.7), explains the four-point identity through the impossibility of avoiding intersection between paths joining alternating boundary terminals. The underlying result is attributed there to Groeneveld, Boel, and Kasteleyn.

There is no need to interpret signed current weights as probabilities. Alternatively, multiply the positive-coupling version of (2) by the squared high-temperature partition polynomial. This gives a polynomial identity in the edge variables \(t_e=\tanh\kappa_e\), valid on the open positive orthant and therefore identically. Dividing by the strictly positive squared physical partition function extends it to every finite real coupling field, including zero couplings.

Subtracting the first product in (2) and using the already proved [signed raw-moment comparison](../work/fk-domination.md) yields

\[
\begin{aligned}
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
&\le |G_\kappa(x,u)G_\kappa(y,v)|
+|G_\kappa(x,v)G_\kappa(y,u)|\\
&\le G_{|\kappa|}(x,u)G_{|\kappa|}(y,v)
+G_{|\kappa|}(x,v)G_{|\kappa|}(y,u).
\end{aligned}
\tag{3}
\]

Ferromagnetic coupling monotonicity then proves (1). The same argument applies to the other noncrossing pairing of four boundary points after relabeling. It is important that the energy pairing is noncrossing: for the alternating pairing, its product appears with the opposite sign in (2) and would not cancel in this way.

If both observed edges themselves lie on a simple face boundary, their endpoints necessarily form a noncrossing pairing. Hence (3) applies to any such cofacial pair of edges.

## Cofacial embedding lemma

**Lemma.** Let \(H\) be a finite two-connected graph with no \(K_4\) minor. Any two distinct edges of \(H\) admit a planar embedding in which both edges border one common face.

**Proof.** Subdivide the two chosen edges at new vertices \(p,q\), obtaining \(H'\). Subdivision preserves the absence of a \(K_4\) minor. Add the edge \(pq\).

Suppose \(H'+pq\) were nonplanar. By Kuratowski's theorem, it would contain a subdivision of \(K_5\) or \(K_{3,3}\). Such a subdivision must use \(pq\): otherwise it would already lie in \(H'\), forcing a \(K_4\) minor there. In the subdivision, \(pq\) lies on the path representing one edge of the relevant Kuratowski graph. Delete that entire path except for its branch endpoints. The remaining paths are all in \(H'\), and contracting their subdivisions gives \(K_5-e_0\) or \(K_{3,3}-e_0\) as a minor of \(H'\).

Both remaining graphs contain a \(K_4\) minor. For \(K_5-e_0\), delete either endpoint of the missing edge to obtain a \(K_4\) subgraph. For \(K_{3,3}-e_0\), write its parts as \(\{a,b,c\}\) and \(\{x,y,z\}\), with the missing edge \(cz\). The vertices \(c,z\) have degree two. Suppressing \(c\) adds the edge \(xy\); suppressing \(z\) adds \(ab\). The remaining four vertices \(a,b,x,y\) have those two edges and all four cross edges, so they form \(K_4\). This is a contradiction.

Thus \(H'+pq\) is planar. Delete \(pq\) from one of its planar embeddings. The two faces along that edge merge into one face incident to both \(p\) and \(q\). The graph \(H'\) is still two-connected, so its face boundary is a simple cycle. Each of \(p,q\) now has degree two, and the face boundary consequently traverses both halves of each corresponding subdivided edge. Suppressing \(p,q\) gives the required embedding of \(H\). \(\square\)

The proof also shows directly that adding one edge between existing distinct vertices of any \(K_4\)-minor-free graph cannot make the graph nonplanar. The midpoint construction is needed to turn that fact into a statement about two specified edges.

## Reduction through a cut vertex

Suppose \(G_1,G_2\) meet at exactly one vertex \(z\). For a zero-field signed Ising model, the partial partition function of either graph with \(\sigma_z\) fixed is independent of that fixed sign: reverse every spin in that graph. Moreover, every bond observable is invariant under that reversal. Conditional on \(\sigma_z\), the two sides are independent, and the conditional law of their bond observables does not depend on \(\sigma_z\). Their bond-observable families are therefore independent without conditioning.

Iteration along the block-cut tree has two consequences. First, energies on distinct blocks have zero covariance. Second, blocks attached to a chosen block multiply its spin weight by constants, so the marginal spin law on that block is precisely its free zero-field law. The same statement applies to the positive comparison model. In particular, its propagators between vertices of the chosen block agree with the propagators of the whole graph.

For the two probe edges in (1), either they lie in different blocks and the conclusion is immediate, or they lie in one common two-connected block. A bridge block contains only one edge and cannot contain both probes. If the graph has no \(K_4\) minor, the common block satisfies the embedding lemma. Its cofacial Pfaffian bound (3) proves (1) in that block and hence in \(G\).

## Direct two-hub check

There is also an elementary proof on a union of paths \(P_1,\ldots,P_m\) whose only shared vertices are their two hubs \(s,t\). This proof does not use the Pfaffian identity and provides an independent calibration of a family with overlapping cycles.

Put \(t_e=\tanh\kappa_e\), \(q_i=\prod_{e\in P_i}t_e\), and \(Q=\sigma_s\sigma_t\). For fixed hub spins, the partial partition function of path \(P_i\) is

\[
2^{|P_i|-1}\prod_{e\in P_i}\cosh\kappa_e\,(1+q_iQ).
\tag{4}
\]

Orient every path from \(s\) to \(t\). For an edge \(e=xy\) on \(P_i\), let \(a_e\) and \(b_e\) be the products of \(t\)'s strictly before and after \(e\), respectively, and put \(r_e=a_eb_e\). Empty products equal one. Differentiating (4) gives

\[
\mathbb E_\kappa[\sigma_e\mid Q]=A_e+B_eQ,
\qquad
A_e=\frac{t_e(1-r_e^2)}{1-t_e^2r_e^2},
\qquad
B_e=\frac{r_e(1-t_e^2)}{1-t_e^2r_e^2}.
\tag{5}
\]

All denominators are positive because the original couplings are finite. In particular,

\[
|B_e|\le |r_e|.
\tag{6}
\]

If \(e\) and \(f=uv\) belong to different paths, their energies are conditionally independent given \(Q\). Conditioning first on both hub spins proves this, and global reversal makes each conditional energy law depend only on \(Q\). Therefore

\[
|\operatorname{Cov}_\kappa(\sigma_e,\sigma_f)|
=|B_eB_f|\operatorname{Var}_\kappa(Q)
\le|a_eb_ea_fb_f|.
\tag{7}
\]

In the positive reference, the path from \(x\) through \(s\) to \(u\) gives \(G_{|\kappa|}(x,u)\ge|a_ea_f|\), while the path from \(y\) through \(t\) to \(v\) gives \(G_{|\kappa|}(y,v)\ge|b_eb_f|\). The comparison follows by the exact zero-field tree formula and ferromagnetic edge-addition monotonicity. Thus even one matching on the right of (1) dominates (7).

If both edges belong to the same path \(P_i\), integrate all other paths. They become one effective hub coupling

\[
K_{\rm eff}=\sum_{j\ne i}\operatorname{atanh}(q_j),
\qquad
|K_{\rm eff}|
\le\sum_{j\ne i}\operatorname{atanh}(|q_j|)=K_{{\rm eff},+}.
\tag{8}
\]

The resulting graph is a single weighted cycle, with a possible zero effective closing edge. The previously checked cycle bound proves (1) with comparison closing magnitude \(|K_{\rm eff}|\); monotonicity raises it to \(K_{{\rm eff},+}\), which is exactly the effective coupling obtained by integrating the paths in the full positive reference. Formula (5) already allows zero couplings without division by \(t_e\).

## Generic four-replica obstruction

The preceding proof does not extend by simply repeating the usual Ginibre positivity argument on a general graph. Pairing one \(J\)-replica with one \(\kappa\)-replica gives transformed couplings \(J+\kappa\) and \(J-\kappa\), both nonnegative, and explains raw-moment domination.

For the usual four-replica Hadamard transform, take two replicas at \(J\) and two at \(\kappa\). With the orthogonal transform

\[
\begin{pmatrix}a\\b\\c\\d\end{pmatrix}
=\frac12
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}
\begin{pmatrix}\sigma_1\\\sigma_2\\\tau_1\\\tau_2\end{pmatrix},
\tag{9}
\]

each edge has diagonal coefficient \((J+\kappa)/2\), and cross terms \(a_xb_y+b_xa_y+c_xd_y+d_xc_y\) with coefficient \((J-\kappa)/2\). Under the independent uniform single-site spin measure, however, \(\mathbb E[abcd]=-1/2\). Flipping the sign of \(d\) repairs this base fourth moment but changes the \(c,d\) cross-interaction coefficients to negative ones whenever \(J>\kappa\). Thus the standard argument cannot simultaneously claim positive interaction coefficients and nonnegative base monomial moments. This identifies a failure of that proof scheme, not a violation of (1).

The general signed product bound remains open in this investigation. The new disorder-cost triangle inequality also does not bound a mixed coupling Hessian by itself. The useful output here is a complete positive theorem for the \(K_4\)-minor-free class, rather than another finite search or a claim that the unrestricted problem has been resolved.

## Review

The parent finite-audit agent independently checked the cofacial embedding lemma, including the \(K_{3,3}-e\) contraction, the midpoint removal, simple face boundaries in a two-connected block, and the zero-field block independence. The primary Pfaffian theorem and its sign convention were inspected directly. The two-hub conditional-regression argument was derived independently of that identity. No pre-existing cube or ladder enumeration was rerun.
