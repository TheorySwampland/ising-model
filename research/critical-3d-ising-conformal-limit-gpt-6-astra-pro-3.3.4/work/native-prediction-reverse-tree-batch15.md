# A sharp reverse prediction comparison on trees and tree arrangements of cells

2026-10-08 UTC. Ising 3.3.4, batch 15. Author: native15. **Finite analytic result; non-author review pending.** This is a separate continuation after the mathematical freeze of [FH](native-first-hit-prediction-cost-batch15.md). The root suggested investigating a reverse comparison for arbitrary remaining graphs; the recursions and proofs below were subsequently derived by native15. No such arbitrary-graph reverse theorem is proved here.

For a finite zero-field ferromagnetic graph \(H\), a root \(t\notin B\), and a finite nonempty observed set \(B\), define
\[
 p_t(B)=P_H^{00}(t\leftrightarrow B),\qquad
 q_t(B)=G_H(t,B)G_H(B,B)^{-1}G_H(B,t).
 \tag{RT1}
\]
The currents are the original independent double vacuum, and \(q_t(B)\) is the finite spin linear-prediction energy. All couplings are finite and nonnegative. The already adopted HP theorem gives \(q_t(B)\le p_t(B)\) on every finite graph. The new family result proved here is
\[
 \boxed{\qquad q_t(B)\le p_t(B)\le2q_t(B)
                 \quad\hbox{on every finite forest.}\qquad}
 \tag{RT2}
\]
It also holds when the forest's edges are replaced by arbitrary finite two-terminal zero-field cells with disjoint interiors, provided the root and observed sites are junctions. The constant two is sharp over these finite models. Neither the number of targets nor the degree nor the depth enters the constant.

## 1. Exact two recursions on a rooted tree

Root the component of \(t\) at \(t\). Branches with no observed vertex can be removed. An observed vertex shields all its descendants from the root, so descendants below the first observed vertex on a branch may be removed too. For current connectivity this is a path statement. For the spin projection, given that first observed spin the descendant subtree is independent of the root side, and every descendant spin's conditional mean is its path-correlation times that observed spin. Its residual is orthogonal to the root and the other observed subtrees. Thus retaining those descendants would not change \(q_t(B)\).

It suffices to work with a rooted finite tree whose terminal observed sites form an antichain. Write \(\tau_i=\tanh J_i\) for the edge from the root to child \(i\), and let \(p_i,q_i\) be the same two quantities in that child's target subtree. Put \(p_i=q_i=0\) if the branch has no target, and \(p_i=q_i=1\) if the child is itself observed.

Every sourceless parity on a finite tree is empty. The individual current counts are therefore independent even counts on its edges, and their positive union edges are independent Bernoulli variables of parameters \(\tau_e^2\). Consequently
\[
 p_t(B)=1-\prod_i(1-\tau_i^2p_i).
 \tag{RT3}
\]
This is exact occupied-support percolation on the actual vacuum tree, not an approximation to it.

For the spin recursion put
\[
 r_i=\tau_i^2q_i,\qquad
 S=\sum_i\frac{r_i}{1-r_i}.
 \tag{RT4}
\]
Since \(\tau_i<1\), every denominator is positive. The exact Gram recursion is
\[
 \boxed{\qquad q_t(B)=\frac{S}{1+S}.\qquad}
 \tag{RT5}
\]

Here is its finite covariance derivation. Let \(G_i\) be the covariance matrix of the observed sites in branch \(i\), let \(u_i\) be their covariance vector with the child spin, and set \(v_i=\tau_i u_i\). The standalone branch marginal is unchanged after attaching it to the root. Distinct branches are independent given the root, with conditional means \(v_i\sigma_t\). Thus their combined covariance has the block form
\[
 G_B=D+vv^{\mathsf T},\qquad
 D=\operatorname{diag}_i(G_i-v_iv_i^{\mathsf T}).
 \tag{RT6}
\]
The rank-one Schur inequality gives \(v_i^{\mathsf T}G_i^{-1}v_i=r_i<1\); each block in \(D\) is positive definite. Direct rank-one inversion yields
\(v_i^{\mathsf T}(G_i-v_iv_i^{\mathsf T})^{-1}v_i=r_i/(1-r_i)\).
Applying the same identity to \(D+vv^{\mathsf T}\) proves RT5. Empty branches contribute no block. An observed root is the separate immediate case \(p=q=1\).

## 2. The factor two is preserved at every branching

Prove \(q\le p\le2q\) by induction from observed leaves. If \(q_i\le p_i\), RT3 gives
\[
 p\ge1-\prod_i(1-r_i).
\]
Set \(u_i=r_i/(1-r_i)\), so \(1-r_i=(1+u_i)^{-1}\). Since
\(\prod_i(1+u_i)\ge1+\sum_i u_i=1+S\),
the right side is at least \(S/(1+S)=q\). This reconstructs the lower direction on trees without importing a converse from HP.

For the upper direction, suppose \(p_i\le2q_i\). If \(S\ge1\), then \(2q\ge1\), and \(p\le1\) suffices. If \(S<1\), every \(0\le u_i<1\), and hence \(0\le r_i<1/2\). RT3 then gives
\[
 p\le1-\prod_i(1-2r_i)
       =1-\prod_i\frac{1-u_i}{1+u_i}.
 \tag{RT7}
\]
For nonnegative \(u_i\) with sum \(S<1\),
\[
 \prod_i\frac{1-u_i}{1+u_i}\ge\frac{1-S}{1+S}.
 \tag{RT8}
\]
An elementary proof is to combine two variables at a time: for \(u,v\ge0\), \(u+v<1\), the product on the left is
\((1-w)/(1+w)\), where \(w=(u+v)/(1+uv)\le u+v\).
Because \(z\mapsto(1-z)/(1+z)\) decreases, it is at least
\((1-u-v)/(1+u+v)\). Induction gives RT8. Equivalently, use the superadditivity of \(\operatorname{arctanh}\) on a nonnegative sum smaller than one.

Combining RT7--8 proves \(p\le2S/(1+S)=2q\). Zero couplings and missing branches are included. If \(t\) and \(B\) occupy different connected components, both quantities are zero. This completes RT2 for every finite forest.

## 3. Arbitrary two-terminal cells on a tree

Let a finite tree \(\mathcal T\) have junction vertex set \(J\). Replace each edge \(e=\{u,v\}\) by a finite zero-field ferromagnetic cell \(H_e\), whose only junction vertices are its two distinct terminals \(u,v\). Cell interiors are pairwise disjoint and have no edges to other cells. Distinct cells meet only at a common junction prescribed by the tree. Inside each cell the graph and finite couplings may be arbitrary. The root \(t\) and observed set \(B\) are subsets of \(J\).

Integrating a cell's internal spins gives a positive two-terminal factor invariant under simultaneous spin flip. Its effective edge parameter is exactly
\[
 \widehat\tau_e=G_{H_e}(u,v)\in[0,1).
 \tag{RT9}
\]
The marginal spin law on all junctions is therefore the exact zero-field Ising model on \(\mathcal T\) with these parameters. In particular its \(q_t(B)\) is unchanged.

The current reduction requires a separate check. For any sourceless current on the full graph, all internal vertices of each cell have even current degree. The parities at its two terminals are equal. The set of tree edges whose cell terminal parity is odd is thus an even subgraph of \(\mathcal T\); it must be empty. Hence the current restricted to every cell is sourceless. Conversely arbitrary sourceless currents on the cells concatenate to a sourceless current on the full graph. Product factorial weights consequently make these restrictions independent, for each of the two replicas separately.

By ordinary singleton switching, the probability that a cell's two terminals join in its double-vacuum support is \(\widehat\tau_e^2\). These cell-connection events are independent across \(e\). A full current component joins two junctions precisely when every cell on their unique tree path joins its own terminals. Thus the junction hitting law is also exactly the double-vacuum law of the effective tree.

Both \(p_t(B)\) and \(q_t(B)\) have therefore been preserved, so RT2 extends to this class with arbitrarily complicated cells and arbitrarily many loops. This is a statement with observed sites restricted to junctions. It does not give RT2 for arbitrary marked sites in one cell, or for a network of cells whose junction graph has a cycle.

Any deterministic vertex deletion preserves the same structure on the surviving junctions after discarding unmarked components attached through at most one junction. If damage disconnects its two surviving terminals, their correlation and connection probability are zero. This observation permits the next first-hit application, when every initial port is a junction.

## 4. The constant cannot be improved below two

Take a complete \(b\)-ary rooted tree of depth \(n\), where \(b\ge2\) is fixed, every leaf is observed, and every edge satisfies
\[
 \tau^2=1/b.
 \tag{RT10}
\]
All couplings are fixed, finite and positive; the degrees are at most \(b+1\). Let \(p_n,q_n\) denote RT1 from its root to its leaves. Equations RT3 and RT5 give
\[
 p_0=q_0=1,\quad
 p_{n+1}=1-(1-p_n/b)^b,\quad
 q_{n+1}=\frac{q_n}{1+(b-1)q_n/b}.
 \tag{RT11}
\]
The second recursion solves exactly:
\[
 q_n=\frac1{1+(b-1)n/b}.
 \tag{RT12}
\]
For \(0<p\le1\), strict Bernoulli convexity gives
\((1-p/b)^b>1-p\), so the first recursion decreases to zero; zero is its only possible nonnegative limit. Taylor expansion at zero gives
\[
 p_{n+1}=p_n-\frac{b-1}{2b}p_n^2+O(p_n^3).
 \tag{RT13}
\]
It follows that
\((1/p_{n+1})-(1/p_n)\to(b-1)/(2b)\).
Cesaro averaging of these increments yields
\[
 n p_n\longrightarrow\frac{2b}{b-1},
 \qquad \frac{p_n}{q_n}\longrightarrow2.
 \tag{RT14}
\]
Thus any graph-uniform proposed inequality \(p\le Cq\) must have \(C\ge2\), even for this finite-tree family. It is the critical Bernoulli branching parameter of the vacuum support, not a statement at the three-dimensional Ising \(\beta_c\). The growing family is not the original infinite nearest-neighbor cubic graph.

## 5. First-hit costs in the proved class

Use the deterministic-order FH exploration on a fixed forest with ports \(A,B\). Every failed complete-component deletion leaves an induced forest and leaves \(B\) intact. Therefore each reached step satisfies
\[
 q_i\le p_i\le2q_i.
 \tag{RT15}
\]
The same holds for a tree arrangement of cells when all ports are junctions, by the deterministic deletion observation in Section 3. Summing along the actual stopped history and using the elementary one-success compensator identity gives
\[
 \boxed{\qquad
 \tfrac12 h_H(A,B)\le L_H(A,B)\le h_H(A,B).
 \qquad}
 \tag{RT16}
\]
This is a genuine reverse estimate for the FH conditional mean within the stated graph class, together with its already proved factorial upper moments. It is not a lower estimate under the unrestricted critical NS law.

For an original finite forest, every NS edge-deleted residual is still a forest and its ports are ordinary vertices. On the already-joined branch \(\mathcal C=1\). Averaging RT16 under the original NS law therefore gives
\[
 \tfrac12\delta_w\le E_{Q_w}\mathcal C\le\delta_w.
 \tag{RT17}
\]
This comparison still does not bound \(\delta_w\) away from zero; long source gaps on a tree already show that no such conclusion is available in this class. For a general original graph, the correct restricted statement applies only to NS records whose actual remainder and port locations meet Section 3. No probability lower bound for that family of records is proved here.

## 6. A separate small-separator observation

On any finite graph, suppose \(S\subseteq B\), \(|S|\le2\), separates \(t\) from every site in \(B\setminus S\). Then every current path from \(t\) to \(B\) first meets \(S\), so \(p_t(B)=p_t(S)\). The Ising spatial Markov property gives
\(E(\sigma_t\mid\sigma_B)=E(\sigma_t\mid\sigma_S)\).
An odd function of one or two Ising spins is linear in those spins; global flip symmetry therefore makes this exact predictor linear. It follows that \(q_t(B)=q_t(S)\).

If \(S=\varnothing\), independence gives \(p=q=0\). For two distinct sites \(S=\{u,v\}\), let \(a=G(t,u)\), \(b=G(t,v)\), \(c=G(u,v)\in[0,1)\). The elementary union bound and Gram computation give
\[
 p_t(S)\le a^2+b^2,\qquad
 q_t(S)=\frac{a^2+b^2-2cab}{1-c^2}
       \ge\frac{a^2+b^2}{1+c}.
 \tag{RT18}
\]
Hence \(p_t(B)\le(1+c)q_t(B)\le2q_t(B)\). For one site, equality \(p=q=G^2\) holds. In particular, the two nearest observed sites on the two arcs from a root in a simple cycle provide such a separator, so the factor-two reverse estimate holds for any observed set on a single finite cycle as well.

This small-separator mechanism requires the separator to be contained in the observed set. A root's unobserved neighbors cannot be substituted for \(S\) while keeping the same \(q_t(B)\).

## 7. Sources, scope and unresolved direction

This note derives its finite recursions directly from tree Ising covariances and the original vacuum-current factorization. It uses the already adopted singleton switching formula and the exact finite Gram definition from HP. After FH's mathematical v1 freeze I freshly read the remaining HP lines 245--474, completing the current reading of its 474-LF canonical. Its positive-semidefinite clearing matrix and limited Hellinger converse were checked as context. They do not themselves prove an arbitrary-set factor-two reverse estimate.

No claim of historical priority for tree-capacity or reconstruction comparisons is made; the purpose is an independently checkable proof for the exact \(p,q\) used in this unit. No external-paper theorem is required beyond the previously adopted finite current identity. No floating-point search, new critical exponent, continuum OPE or simulated critical amplitude is used.

The general finite-graph question \(p_t(B)\le Cq_t(B)\), with a universal constant, is still unresolved in this investigation. The calculations above show that loops confined to independent two-terminal cells are not by themselves an obstruction, and that any universal constant must be at least two. They do not justify deleting cross-connections of the actual NS remainder or replacing its current field by a tree. A quantitative original critical bridge would still have to control the remaining graph and the port geometry without changing the source law.
