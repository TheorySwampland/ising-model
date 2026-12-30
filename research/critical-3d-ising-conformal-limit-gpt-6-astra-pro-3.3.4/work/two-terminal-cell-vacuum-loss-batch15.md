# Vacuum-loss positivity on forests of two-terminal Ising cells

2026-10-08 UTC. Ising 3.3.4, research batch 15. Author: root. This is a new self-contained finite reduction and consequence within this investigation; nonauthor review is pending. It supplies an exactly solvable class with arbitrary cycles inside its cells and arbitrarily many positive source locations. It supplies no uniform estimate for the critical cubic lattice.

The source of the question is the actual averaged squared-loss quantity in 3.3.2's [BA](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/averaged-vacuum-loss-calibration.md), read with its complete review. BA's bounded exact calculations are not premises here. The source-restriction conventions and distinction between source monotonicity and graph monotonicity agree with the fully read [TS](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-source-vacuum-loss-positivity.md) and [FS](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/four-source-vacuum-loss-positivity.md). TS/FS permit arbitrary graphs but at most three/four positive source locations; the class below permits arbitrary source support on its junctions but restricts the graph architecture. No exhaustive historical-priority claim is made for tree reduction or current factorization.

## 1. The exact graph class and unchanged observable

Let L be a finite set of junction vertices and let T=(L,E_T) be a simple forest. Replace each edge e=uv by a finite loopless Ising cell H_e with specified distinct terminals u,v. Its interior vertices are disjoint from L and from all other cell interiors. Different cells intersect only at shared terminals prescribed by T. Allow any finite graph, parallel edges, finite nonnegative couplings, and disconnected components inside a cell. Additional cells attached at a single junction are permitted. They contain no other junctions. Write H for the resulting graph, with free boundary and zero field. All nonnegative source coefficients f are supported on L. In particular a positive source is not permitted at an interior vertex of a two-terminal cell. Zero-weight junctions and all zero-source cell vertices remain actual vertices.

For every induced domain A of H, keep its original couplings and restrict the original coefficients. Let G_A be its spin covariance, extended by zero at absent vertices, and use two independent original sourceless integer currents in H[A]. Their complete positive-support component C_z includes an isolated root z. Set

\[
 V_A=\sum_{a,b\in A} f_af_bG_A(a,b),\quad
 \Gamma_z^A=E_A^{00}(V_A-V_{A\setminus C_z})^2,\quad
 \Psi_A=\sum_{z\in A}f_z\Gamma_z^A,
 \tag{TC1}
\]
\[
 \mathfrak B_f(A)=\sum_{w\in A}f_w
 \left(\Psi_A-E_A^{00}\Psi_{A\setminus C_w}\right).
 \tag{TC2}
\]

Every inner Gamma in a remaining-domain Psi uses fresh original currents on that actual induced domain. The square in TC1 is inside its expectation. Empty-domain and absent-root values are zero. These are exactly the BA2/TS2/TS5 definitions; no source collision conditioning, spin-boundary projection, or parity-only component has been substituted.

**Theorem.** If A is an induced subdomain of H, and z is a junction, then

\[
 \Gamma_z^A(f)\le\Gamma_z^H(f).
 \tag{TC3}
\]

More strongly, the difference is a polynomial in the junction coefficients f with nonnegative coefficients. For every induced A the averaged quantity obeys the stronger bubble-weighted bound

\[
 \boxed{\quad
 \mathfrak B_f(A)\ge
 \sum_{z,w\in A\cap L} f_z f_wG_A(z,w)^2\Gamma_z^A
 \ge\sum_{z\in A\cap L}f_z^2\Gamma_z^A
 \ge\sum_{z\in A\cap L}f_z^6.
 \quad}
 \tag{TC4}
\]

The first two differences in TC4 also have nonnegative coefficients as polynomials in f. The final lower bound is strictly positive for a nonzero source. None of these constants depends on the number of junctions, cell sizes, degrees, or finite couplings within this class. They are inequalities for the displayed unnormalized quantities, not a positive lower bound after critical susceptibility normalization.

## 2. Spin reduction and vacuum-current reduction are both needed

For an edge cell with both terminals retained in A, put

\[
 u_e(A)=G_{H_e[A\cap V(H_e)]}(u,v),\qquad 0\le u_e(A)<1.
 \tag{TC5}
\]

The strict upper bound follows from positive finite spin atom probabilities for two distinct retained terminals. If the two retained terminals are disconnected, u_e=0. If a terminal is absent, omit that quotient edge. Integrating the cell's internal spins at fixed terminal spins gives a factor of the form c_e(1+u_e\sigma_u\sigma_v), with c_e>0. Indeed simultaneous spin flip makes the four fixed-terminal partition values depend only on the product, and their normalized product expectation is precisely u_e. A one-terminal cell gives a constant independent of its terminal spin by spin flip. Cells with no retained terminals give scalar factors. Consequently the joint spin law of the surviving junctions is exactly the free Ising law on the induced quotient forest, with edge tangents u_e(A). Thus for retained junctions a,b,

\[
 G_A(a,b)=\prod_{e\in[a,b]_T}u_e(A)
 \tag{TC6}
\]

if their quotient path survives, and zero otherwise. The empty product for a=b is one. This argument does not assert that the entire current law follows from the spin marginal.

For that separate assertion, take one sourceless integer current on H[A] and restrict it to each edge cell. Its boundary can occur only at its retained terminals. If there are two terminals, the boundary is either empty or the two terminals together; with one or no terminal it is empty. At a junction the sum modulo two of incident cell boundary bits is zero. The nonzero boundary bits would therefore form an even subgraph of a forest. Such a subgraph is empty, as deletion of a leaf shows inductively. Each cell restriction is consequently sourceless. Conversely any collection of sourceless cell currents gives one global sourceless current. Factorization of the factorial weights proves exact independence of the cell currents. The same holds separately for each of the two colors.

Within an edge cell the event that its two terminals are connected in the union of its two genuine vacuum currents has probability u_e(A)^2, by the ordinary finite double-vacuum two-point switching identity. These events are independent over cells. Any connection between junctions has to cross all intervening cells in the quotient forest. Thus their component partition is exactly the component partition of independent bond percolation on that forest, with

\[
 p_e(A)=u_e(A)^2.
 \tag{TC7}
\]

All integer counts, zero crossing edges, and unmarked components have been integrated in this identity. In particular p_e is not tanh of the effective coupling and is not its first power.

## 3. Actual complete-component deletion commutes with this reduction

Fix a junction root z, a full vacuum draw in A, and its complete component C_z. Its deleted junction set K=C_z\cap L is the percolation cluster of z in TC7. If a cell has both terminals outside K, then C_z contains no vertex of that cell. To see this, a support path from the junction z into the cell must enter through one of its terminals: cell interiors are disjoint and the only interfaces to the rest of H are these terminals. That first terminal would belong to C_z. A separate component of the cell with no terminal cannot be reached from z either.

Therefore every quotient edge whose two junctions survive is represented by its entire original retained cell, with unchanged tangent u_e(A). A cell incident to a deleted junction may be partly deleted internally, but its remaining graph has at most one surviving junction. Each of its pieces is a zero-field, zero-source one-terminal decoration or a component with no junction. Integrating it out gives only constants. In particular it cannot produce an effective external field at the surviving junction. It follows that

\[
 V_{A\setminus C_z}
 =V^{\rm forest}_{L_A\setminus K}(f;u(A)),\qquad L_A=A\cap L,
 \tag{TC8}
\]

where the quotient is the induced surviving forest with its original edge tangents. This is an equality for every actual component record, not merely a comparison after averaging.

The same reasoning applies to the complete spin covariance on all surviving junctions. Fresh vacuum currents in the actual remaining graph again reduce to fresh independent percolation with the same remaining edge parameters. Consequently V, every junction-rooted Gamma, Psi and the fully averaged B in TC1--TC2 agree exactly with their quotient-forest versions. Deletion of a cell interior before starting also causes no difficulty: first form H[A], reduce it using TC5, and then apply this argument inside that fixed graph.

## 4. The positive unique-path loss and domain comparison

On a free Ising forest with tangents u_e, draw independent bonds with probabilities u_e^2 and let K_z be the component of z. For a realized cluster, TC6--TC8 give

\[
 V_L-V_{L\setminus K_z}
 =\sum_{a,b\in L} f_af_b
 \left(\prod_{e\in[a,b]}u_e\right)
 \mathbf1\{[a,b]\cap K_z\ne\varnothing\}.
 \tag{TC9}
\]

Pairs in distinct deterministic tree components contribute zero. The path includes its endpoints, including the one-vertex path when a=b. If two surviving endpoints have an intact path disjoint from K_z, their correlation is unchanged; otherwise it is zero in the complement. This proves the formula, including removed diagonals and ordered off-diagonal pairs.

For an induced A of the original cell graph, finite GKS comparison in each cell gives u_e(A)\le u_e(H) on every surviving quotient edge. Couple the two percolations using one independent uniform random variable for each original quotient edge. Since their open probabilities are the squares of these tangents, the smaller-domain root cluster is contained in the larger-domain cluster whenever z survives. Every surviving quotient path is the same path as in the original forest, its product of tangents is smaller, and its intersection indicator in TC9 is smaller. If an endpoint or root is absent, the corresponding smaller-domain coefficient is zero.

Thus the loss polynomial in TC9 for A is coefficientwise bounded by the loss polynomial for H in this coupling. Both polynomials have nonnegative coefficients. Squaring preserves coefficientwise order, and averaging preserves it as well. TC8 identifies the averaged polynomials with the actual Gamma values, proving TC3 and its coefficientwise strengthening. This does not use FKG for double currents on a general graph. It uses the explicit independent-bond law on this quotient and the unique-path formula.

## 5. Averaging the root deletion yields TC4

Keep one induced A fixed. On a realization of C_w, TC3 applied with ambient graph H[A] gives, coefficientwise in f,

\[
 \Gamma_z^{A\setminus C_w}\le
 \mathbf1\{z\notin C_w\}\Gamma_z^A.
 \tag{TC10}
\]

The class of cell forests remains valid after any induced restriction, with the same junction set intersected with that restriction; zero-source decorations are retained. All current laws in this step are source-independent, so the coefficientwise comparison can be averaged against the actual C_w law. Multiply TC10 by f_z f_w, sum, and use the original two-point identity P_A^{00}(z\in C_w)=G_A(z,w)^2. The result is the first inequality of TC4. Its w=z terms give the second. Finally C_z always contains z, so its nonnegative loss is at least f_z^2 and Gamma_z^A\ge f_z^4, giving the final inequality. The proof also shows coefficientwise excessivity of Psi under this original component-deletion generator.

For any real p>0 the same comparison applies to E(V_A-V_{A\setminus C_z})^p and its corresponding source-weighted generator, because the realized losses are nonnegative and ordered. The coefficientwise statement is asserted only for positive integer p. The p=2 theorem is the one needed for BA's sixth-degree B.

## 6. A bypass prevents copying the pointwise forest proof to a cycle

The architecture restriction carries mathematical content. On the four-cycle with vertices a,b,x,y and edges ax,xb,by,ya, take every edge tangent to be 1/2. Let H be the full cycle, A=H\setminus\{y\} its axb path, and compare the realized root component C_x=\{x\}, which has strictly positive original double-vacuum probability in both graphs. Put f_a=f_b=1, f_x=\epsilon, f_y=0, where 0<\epsilon<1/6. Direct high-temperature sums give

\[
 G_H(a,b)=\frac8{17},\quad G_H(x,a)=G_H(x,b)=\frac{10}{17},
 \qquad G_A(a,b)=\frac14,\quad G_A(x,a)=G_A(x,b)=\frac12.
 \tag{TC11}
\]

The two exact losses on these component records are

\[
 \Delta_H=\epsilon^2+\frac{40}{17}\epsilon+\frac{15}{34},
 \qquad
 \Delta_A=\epsilon^2+2\epsilon+\frac12,
 \qquad
 \Delta_H-\Delta_A=\frac{6\epsilon-1}{17}<0.
 \tag{TC12}
\]

The extra bypass decreases the loss suffered by deleting x, despite increasing the unconditioned correlations. At \epsilon=1/12 the difference is -1/34. This example has three positive source locations in a single cycle. It falls outside the theorem's two-terminal source architecture. It disproves a pathwise deletion-loss monotonicity shortcut; it does not disprove averaged Gamma monotonicity or B positivity on this graph. In fact TS already proves averaged B positivity for this three-source example. It is not a counterexample to any claimed inequality on the actual infinite critical cubic model.

## 7. What this adds and what remains

The theorem upgrades the forest calculation to arbitrary two-terminal loop cells and arbitrarily many positive junction sources, with arbitrary unequal finite couplings. Both the original current component law and the actual induced-complement variance are reduced; reducing only the spin covariance would not have justified TC1--TC2. The stronger bubble factor in TC4 comes from retaining every removed source root rather than only the diagonal one.

The original critical full Gaussian source is positive at every cubic-lattice vertex. Its loops cannot be assigned two-terminal cells with no interior positive sources on a forest quotient. Random NS remainders also have no proved reduction of this kind. Consequently TC4 has not been transferred to the NS record average or to the collision-conditioned cloud budget. Even on an edgeless forest with m unit sources, V=m and B=m, so B/V^3=m^{-2}\to0; an unnormalized positive sixth-degree inequality is not itself a nonvanishing Binder amplitude.

The preceding attempted plane-channel extension is kept separate: QT gives vanishing maximal individual natural-plane precision and bounded normalized row norm, but its near-diagonal bound alone permits the squared-covariance trace budget to grow like R. A bounded bulk-profile output-TV theorem cannot be reused at plane height of order R without checking that missing input. No plane full-record sufficiency is inferred from this tree theorem or from a Gaussian finite-test limit.

All proofs here are finite. No current infinite-volume passage, critical scale asymptotic, all-real-mesh limit, non-Gaussianity, or Möbius covariance is asserted. The original full problem remains open. Exact finite checks, a nonauthor review and source identities will be linked in the batch integration record without changing this frozen proof body.
