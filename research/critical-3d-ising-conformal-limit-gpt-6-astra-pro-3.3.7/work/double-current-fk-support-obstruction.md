# Double-current / FK support obstruction

Unit: Ising 3.3.7. Authors: root / Lacia and peer032. First complete author candidate; independent review and author acceptance are pending. The original three-dimensional critical conformal-limit problem remains **OPEN**.

## 1. Statement and exact law

Let \(G=(V,E)\) be a finite simple graph, with free boundary conditions, zero field, and the Ising weight \(\exp(J\sum_{\{i,j\}\in E}\sigma_i\sigma_j)\), where \(0<J<\infty\). Each unoriented edge occurs once. Set
\[
x=\tanh J\in(0,1),\qquad p=1-e^{-2J}=\frac{2x}{1+x}. \tag{DFO1}
\]
A vacuum current \(n\in\mathbb N_0^E\) has probability proportional to
\[
{\bf1}_{\{\partial n=\varnothing\}}\prod_{e\in E}\frac{J^{n_e}}{n_e!}. \tag{DFO2}
\]
Write \(\mathsf D_J\) for the law of \(\{e:n_{1,e}+n_{2,e}>0\}\), for two independent currents with this law. Write \(\phi_J\) for the free FK law with edge parameter \(p\) and cluster weight \(2\), including isolated vertices in its cluster count.

For measures on edge subsets, \(\lambda\preceq\zeta\) means that \(\lambda(H)\le\zeta(H)\) for every increasing event \(H\). The proposed graph-uniform comparison \(\mathsf D_J\preceq\phi_J\) is false.

**Theorem.** Take three internally vertex-disjoint paths between distinct terminals \(a,c\), of lengths \(n,l,m\ge2\), and no other edges. This is a simple theta graph. Put
\[
u=x^n,\quad v=x^l,\quad w=x^m,\quad
Z=1+uv+uw+vw. \tag{DFO3}
\]
For the increasing event \(H=\{\text{the sampled edge set contains a cycle}\}\),
\[
\mathsf D_J(H)-\phi_J(H)
=\frac{2uvw(1-u)(1-v)(1-w)}{Z^2}>0. \tag{DFO4}
\]
Thus every such graph and every finite positive \(J\) supplies a counterexample to the stated domination. This is a finite-graph assertion about support laws.

## 2. Complete support representations

Let \(\mathcal E(G)\) be the even subgraphs, and let \(\eta\) have law
\[
\ell_x(\eta)=Z_G(x)^{-1}x^{|\eta|},\qquad
Z_G(x)=\sum_{\eta\in\mathcal E(G)}x^{|\eta|}. \tag{DFO5}
\]
All Bernoulli edge sets below are independent of the even subgraphs and of each other. The needed classical representations are
\[
\phi_J=\mathcal L(\eta\cup B_x),\qquad
\mathsf D_J=\mathcal L(\eta_1\cup\eta_2\cup B_{x^2}), \tag{DFO6}
\]
where \(\eta_1,\eta_2\) are independent \(\ell_x\). The second formula is a double-current representation, not the single-current-plus-Bernoulli FK formula.

Here is a self-contained verification of both formulas. Summing a current over its edge parities gives factors \(\sinh J\) on odd edges and \(\cosh J\) on even edges. Its parity subgraph is therefore \(\ell_x\). Conditional on this subgraph, the counts on distinct edges are independent; on an even edge the probability of a positive count is \(1-1/\cosh J\), while every odd edge is already present. Thus one current trace is
\[
\eta\cup B_{\,1-\operatorname{sech}J}. \tag{DFO7}
\]
Two independent traces give the second formula in DFO6, since the union of their independent Bernoulli sets has parameter \(1-\operatorname{sech}^2J=x^2\). Extending each Bernoulli variable to the already-present odd edges does not affect the union or its law.

For the first formula, the probability of an edge subset \(\omega\) under \(\eta\cup B_x\) is
\[
Z_G(x)^{-1}|\mathcal E(\omega)|x^{|\omega|}
(1-x)^{|E|-|\omega|}. \tag{DFO8}
\]
Indeed, for each even \(\eta\subseteq\omega\), its \(x^{|\eta|}\) weight times the Bernoulli requirements is the displayed edge factor. The cycle-space count is
\[
|\mathcal E(\omega)|=2^{|\omega|-|V|+k(\omega)}. \tag{DFO9}
\]
To verify the count, choose a spanning forest in \((V,\omega)\). Assign arbitrary binary occupancies to edges outside the forest. Leaf elimination on each tree uniquely assigns its remaining edge occupancies to make every vertex even; the last vertex constraint holds because the sum of parities in a component is even. There are \(|\omega|-|V|+k(\omega)\) freely chosen edges.

Substituting DFO9 into DFO8 yields a constant independent of \(\omega\) times \(2^{k(\omega)}(2x)^{|\omega|}(1-x)^{|E|-|\omega|}\). Since \(p=2x/(1+x)\), this is precisely normalized FK with parameter \(p\). The derivation pays both normalizers and uses the same \(J\) throughout.

## 3. Theta event and the two exact probabilities

Every internal vertex on a path has degree two. Consequently an even subgraph must contain either the whole path or none of it. The terminal constraints require an even number of complete paths. The four possibilities are empty and the three two-path cycles, with weights \(1,uv,uw,vw\). Hence \(Z_G(x)=Z\) in DFO3.

Every cycle of a theta graph consists of two entire paths. An edge subset therefore contains a cycle exactly when at least two of its three paths are complete. This also proves directly that \(H\) is increasing.

Under independent Bernoulli edges of parameter \(x\), the three path-completion indicators are independent with probabilities \(u,v,w\). Inclusion-exclusion gives
\[
\mathbb P_{B_x}(H)=uv+uw+vw-2uvw. \tag{DFO10}
\]
In DFO6's FK representation, any nonempty \(\eta\) already supplies a cycle. If \(\eta\) is empty, its probability is \(1/Z\), and DFO10 applies without conditioning the Bernoulli set. Thus
\[
\phi_J(H)=1-\frac1Z+\frac{uv+uw+vw-2uvw}{Z}
=\frac{2(uv+uw+vw-uvw)}Z. \tag{DFO11}
\]
In the double-current representation, either nonempty \(\eta_i\) also forces \(H\). Both even subgraphs are empty with probability \(Z^{-2}\). In that case \(B_{x^2}\) has independent path-completion probabilities \(u^2,v^2,w^2\). Therefore
\[
\mathsf D_J(H)
=\frac{Z^2-1+u^2v^2+u^2w^2+v^2w^2-2u^2v^2w^2}{Z^2}. \tag{DFO12}
\]
This conditions only on independent even-subgraph samples, so it does not discard any cycle-parity sector or replace the actual double-current normalizer.

For completeness set \(s=uv+uw+vw\), \(t=uvw\). Then \(Z=1+s\) and
\[
u^2v^2+u^2w^2+v^2w^2=s^2-2t(u+v+w). \tag{DFO13}
\]
Subtracting DFO11 from DFO12, with denominator \(Z^2\), gives
\[
2t[1+s-u-v-w-t]
=2uvw(1-u)(1-v)(1-w). \tag{DFO14}
\]
Since \(0<u,v,w<1\), DFO4 is strictly positive. No asymptotic limit, numerical choice, enumeration program, or simulation is involved.

## 4. What the obstruction does and does not decide

The increasing event \(H\) proves the failure of \(\mathsf D_J\preceq\phi_J\) in the usual full edge-support order. The result is not a statement that double-current FKG fails or is unknown; that separate issue is unnecessary here. No reverse domination claim is part of this theorem.

This obstruction does not contradict the SPR041 theta/series-parallel inequality
\[
\mathbb P\!\left(C_{n_1+n_2}(a)\cap C_{n_3+n_4}(c)=\varnothing\right)
\ge(1-G_{ac})^4. \tag{DFO15}
\]
That inequality concerns two independent double-current root clusters and was proved by their own normalized recursions. It did not use the support domination refuted here. Nor does DFO4 disprove a possible general-graph extension of DFO15.

No theorem about four arbitrary sources, a macroscopic positive response, the original infinite critical \(\mathbb Z^3\) law, or its non-Gaussian conformal limit follows from this finite-graph counterexample. In particular, restricting or embedding a theta graph does not transfer this law comparison to the original full lattice state.

## 5. Sources, contribution, and review status

The primary source is F. R. Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, official [arXiv:2006.15897v2](https://arxiv.org/pdf/2006.15897), PDF dated June 7, 2021. Its introductory formulas (2)–(4) give the support representations used above. Its Theorem 4 and Corollary 5 prove the uniform-even-subgraph coupling and equality of individual cyclic-edge marginals; its §5 compares the full cyclic-edge laws on a theta graph.

Peer032 actually read the official PDF text LF0–110, 224–348 and 378–442 in this source screen; web refs were turn429view0 and turn430view0/1/2. The full needed representation and theta calculation have been proved above rather than taken from an OCR-only unverified formula. No pixels, whole-paper read, or source independent-review acceptance is claimed. Root's source reading is separate and is not inherited here.

The present explicit increasing-event difference is a hand-derived consequence of those classical representations. We credit their source and the prior theta comparison; this is not a claim of new foundational current/FK representation or exhaustive literature novelty. Root selected and bounded this route; peer032 located the primary statements and derived the displayed obstruction. Both are formation contributors. A new noncontributor review remains pending and will be arranged only after the full saved manuscript and handoff are read back and frozen.
