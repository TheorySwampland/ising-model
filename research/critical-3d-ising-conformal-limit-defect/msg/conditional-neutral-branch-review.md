# Conditional neutral branch review

Research date: 2026-10-08. Independent actual-file audit by `bulk_bridge/fold_moment_audit`, requested by the research lead. Status: **passed; no unresolved correction**.

The reviewer read [the canonical proof](../work/conditional-neutral-branch.md), [the full filled-root derivation](filled-root-neutral-branch.md), and [the positive inclusion calibration](neutral-inclusion-calibration.md) in full. This includes the author's saved clarification of the source-to-source path through every terminal-core vertex. The relevant local occupation, fourth-deficit monotonicity, complete-record, internal-flow, and diagonal free-graph screen interfaces were inspected in their current files. Their previously accepted proofs were not rerun. No numerical scan, navigation edit, or commit was made.

## Conditional comparison

The normalization is consistent with the adopted four-charge law: \(Q_G=2\mathcal A_G/\Psi_0(G)\), the nonzero-residue skeleton \(K_{\rm sk}\) is contained in the filled collision component \(K\), and the latter has the original collision-conditioned two-current marginal.

For an induced remainder \(D\) containing the deterministic root \(a\), the local occupation comparison and monotonicity give exactly

\[
\mathcal H_a^{\rm sk}(D)
\le\mathcal H_a(D)
\le\sum_{i=1}^4F_i^D(a)q_i^D(a)
\le\sum_{i=1}^4F_i^G(a)q_i^G(a)
\le4\mathcal H_a(G).
\]

The comparison retains the original nonnegative source coefficients, restricted only to surviving vertices. Coincidences between the pivot and a physical source are covered by the adopted local occupation and fourth-deficit statements. The zero-deficit remainder is treated by its zero unnormalized mass, without introducing an undefined conditional law.

For a complete neutral union record on \(B\), the record's zero net attachment flux preserves the charged divergence on \(D=G\setminus B\). Because all sampled marks are outside \(B\) and its occupied connection to the remainder is only through \(a\), the record lies in the charged skeleton exactly when the remaining charged skeleton contains \(a\). Dividing the charged and vacuum record masses therefore gives

\[
\frac{b(\mathcal A_D/\mathcal A_G)\rho_D(a\in K_{\rm sk})}
{b\Psi_0(D)/\Psi_0(G)}
=\frac{\mathcal H_a^{\rm sk}(D)}{Q_G}
\le4\rho_G(a\in K).
\]

This factors residue records only. Zero-residue edges can carry filled decorations crossing the boundary of \(B\); those decorations are integrated out, and filled membership is never transported through this factorization. The filled occupation appears only in the separate domain comparison above. This distinction removes the main potential conditioning error.

For a nonempty finite target set \(F\), the components after deleting \(a\) that contain its vertices form a unique unordered collection. Under the charged event they are source-free; under the vacuum law the corresponding complete records partition \(F\subseteq C_a^0\). Repeated targets in one component introduce no multiplicity. Summing the record comparison proves the stated inclusion inequality. The charged event implies \(a\in K\), so division by its positive probability is legitimate.

Expansion of occupation powers involves only nonempty inclusion events with nonnegative coefficients. Thus the factor remains four for every positive integer moment. The exponential comparison correctly retains the empty term as \(1+4(\mathbb E e^{\lambda Y}-1)\). General increasing-event stochastic domination is not inferred from these inclusion moments.

## Critical estimate and limit

The vacuum residue support is contained in the double-vacuum current support, so its two-point inclusion is at most \(G_G(a,z)^2\le G_c(a,z)^2\). With \(K_*=2K_{\rm IR}\), the shell sum gives

\[
4K_*^2\sum_{r=1}^{\lfloor L\rfloor}
\frac{24r^2+2}{(1+r)^2}
\le104K_*^2L.
\]

Every neutral branch has at least two active attachment edges, because a single nonzero residue cannot have zero net flux. A cubic root therefore has at most three such branches. Summing single-record comparisons gives the expected-count factor \(4\cdot3=12\). The credited screen explicitly allows the diagonal marked pair \((a,a)\), where \(G_G(a,a)=1\), and its six reflected distances are \(2L\). Thus its factor \(12K_* /(1+2L)\) yields \(144K_* /(1+2L)\le72K_*/L\), as stated. The required free outer box contains the open cube and its external boundary.

At each fixed original source scale, total-variation convergence of the filled component, endpoints, and internal residue record controls root membership, fixed inclusion events, finite-window occupation powers, and the branch count bounded by three. The passage first uses undivided inequalities and then divides by \(p_R(a)>0\). The lower-limit formulation for finite-box vacuum moment bounds is valid; it assumes no infinite vacuum residue law. No source-scale limit is combined with this outer-volume passage.

## Terminal partition and footprint

The exact disjoint identity

\[
K_{\rm sk}\setminus C_{\rm term}
=\bigsqcup_{a\in C_{\rm term}}\mathcal N_a
\]

is valid for the stated terminal block core. Every omitted block-tree branch has one core attachment and no physical mark. Conversely, every vertex of a retained two-connected block lies on a simple path between two distinct relevant marked vertices or entrances, by the two-fan property. Extending through distinct block-tree directions reaches distinct physical marks. Leaf blocks, a singleton retained block, bridges, marked articulations, and articulation vertices lying inside a retained block are all covered. Four distinct physical marks exclude a terminal subtree consisting only of one articulation node.

If a component after deleting a core vertex \(a\) contains another core vertex \(v\), a simple marked-to-marked path through \(v\) has at least one segment from \(v\) to a physical mark avoiding \(a\). That component is not neutral. This proves both exactness and disjointness of the partition.

For deterministic \(A\) and nonnegative finite \(q\), the footprint step is the pathwise inequality

\[
\sum_{z\in\mathcal D_A}q(z)
=\sum_{a\in A}\mathbf1_{\{a\in C_{\rm term}\}}X_a(q)
\le\sum_{a\in A}X_a(q).
\]

The deterministic attachment estimate therefore applies directly. Its budget is the expected filled occupation of \(A\); no independence, adaptive-root conditioning, or replacement by expected terminal-core size is used. The same deterministic-set restriction is correctly retained for the long-branch union bound.

The author's final footprint extension was read in both proof files after it was saved and also passes. Truncating any nonnegative \(q\) to increasing finite sets and applying monotone convergence gives the extended-valued inequality. For the actual finite-edge-window weight \(q_W(z)=\sum_{e\in W}(1+d_\infty(z,e))^{-2}\), the product \(q_W(z)G_c(a,z)^2\) is \(O(\|z\|_\infty^{-4})\) outside a ball containing the fixed root and window. Cubic shells have \(O(r^2)\) vertices, so the resulting tail is summable. The expected neutral footprint is therefore finite for finite deterministic \(A,W\); no unrestricted attachment sum or uniform source-scale bound follows.

## Positive calibration

The finite square-and-two-path derivation also passes. The source-leaf factor is \(c=t^4\); the one-plus-three leaf arrangement gives \(Q=2cG(x,y)\). The vacuum parity polynomial is the even-subset polynomial of \(w,w,u,v\), and its square gives the residue normalizer. Skeleton exclusion contributes \(w\), whereas terminal-core exclusion contributes \(w(1+uv)^2\), so the two conditioning denominators are correctly distinguished.

The neutral set has exactly the two values \(\varnothing\) and \(B\). Its nonempty charged numerator is \(cw(2uv+u^2v^2)\). The nine nonzero pairs of added-path residues give the stated vacuum inclusion numerator, including the old-square factors for nonzero net residue. Inclusion concerns the original path vertices; degree-two contraction is used only to evaluate weights and retained-vertex connectivity.

Direct expansion verifies the nonnegative identity comparing \(D_{\rm core}\) with \(\mathcal H^2/h^2\). Together with \(Z_B\ge Mh^2\), it proves \(p_{\rm sk}\le p_{\rm core}\le q_B\), and the displayed thinning coupling proves inclusion-order stochastic domination on this family. The long-path ratio, arbitrary relative rates \(u,v\downarrow0\), both path lengths, \(|B|=6L+3\), and radius \(L+1\) agree with the fixed cubic geometry.

The earlier complete-record obstruction imposes zero-edge constraints. It is therefore consistent with this positive inclusion calculation and does not refute the new filled-root theorem.

## Review scope

The author-independent reviewers `neutral_calibration_audit` and `terminal_partition_audit` separately checked the finite calibration and terminal partition/footprint, respectively; both passed without corrections. The coordinating reviewer independently reconstructed the conditional normalization, record partition, moment argument, critical constants, limit passage, and calibration algebra.

The supported result is the factor-four filled-root conditional inclusion and moment theorem, its critical radius estimate, and the expected filled-occupation budget over deterministic attachment sets. General skeleton- or terminal-core-conditioned domination, an adaptive-subset budget, an improved critical radius exponent, source-scale tightness, and a positive critically normalized fourth amplitude remain unproved. The proof does not claim otherwise.

## Separate occupation-obstruction audit

The same reviewer subsequently read [skeleton-occupation-domain-obstruction.md](skeleton-occupation-domain-obstruction.md) in full and reconstructed its eleven numbered equations. Status: **passed**. This additional audit leaves the positive three-file review above unchanged. The final inspected source has SHA-256 0b58ecf7384be93ad39e72e83ac85029d2831cc605409fadfca3b211857dd993.

One geometric sentence originally described the distance from the interior of \(P_0\) to the other paths too broadly: the first and last interior vertices are intentionally adjacent to the common endpoints. The author corrected it to the other two path interiors, explicitly specified integer \(m\ge1\), and clarified that the port-correlation formula concerns the constructed midpoint ports. The reviewer inspected all three saved changes. No equation or mathematical construction required correction.

The vacuum theta calculation is exact. Port connection requires nonzero residues on both designated paths; the complement has weight \(1+4x^2+2x^4\), whereas the total weight is \((1+3x^2)^2\). Removing the third path gives active-cycle weight \(2x^2+x^4\) and total weight \((1+x^2)^2\). Subtraction yields

\[
p_\circ-p_\theta
=\frac{2x^4(1+4x^2+x^4)}
{(1+x^2)^2(1+3x^2)^2}>0.
\]

This compares an actual connection event. It does not import zero-edge constraints from the earlier complete-record obstruction.

The explicit template has 23 vertices and 24 edges, with three equal length-eight paths. In the alternating chain, consecutive boundary rows are perpendicular, meet only at the intended port, and introduce no unwanted nearest-neighbor edge. The interior-layer separation and nonconsecutive-block separation also hold. Each of the four fixed source sites has only the initial port as its neighbor. The graph counts \(22m+5\) vertices and \(24m+4\) edges, and the deleted-graph counts \(15m+5\) vertices and \(16m+4\) edges, are correct. The seven deleted third-path interiors per block contain no port or source.

Articulation factorization applies because each vacuum piece has zero total divergence modulo four at its attachment. The four charged leaf residues contribute \(t^4\) and total hub divergence zero modulo four. The remaining chain consequently has its product vacuum law, so both graphs have \(Q=2t^4\). Reaching the final deterministic root requires crossing every block, with no bypass. Therefore

\[
\mathcal H_{a_m}^{\rm sk}(G_m)=2t^4p_\theta(t^8)^m,\qquad
\mathcal H_{a_m}^{\rm sk}(D_m)=2t^4p_\circ(t^8)^m.
\]

Both masses are positive. Their quotient diverges exponentially for every fixed finite \(\beta>0\). Although the root varies with \(m\), it is the same deterministic vertex in each graph/subgraph comparison; this suffices to refute a constant uniform over graphs and roots. The four source positions and weights remain fixed throughout.

The filled comparison has a direct verification in the original pair-current law. The odd source-leaf edges force both pair currents through the initial hub, so their joining condition is automatic. Peeling the source-free articulation chain makes each current's restriction to every block sourceless. Edge weights then give independent double-vacuum-current blocks. For the specified midpoint ports, each old half-path has tangent product \(\sqrt x\): the ordinary Ising even polynomial is \(1+3x^2\), and its port-source polynomial is \(2x+2x^2\). Thus

\[
g_\theta=\frac{2x(1+x)}{1+3x^2},\qquad
\frac{\rho_{G_m}(a_m\in K_{\rm sk})}{\rho_{G_m}(a_m\in K)}
=\left[\frac{2+7x^2}{4(1+x)^2}\right]^m\longrightarrow0.
\]

Switching supplies the block filled-connection probability \(g_\theta^2\); the strict inequality follows from \(2+8x-3x^2>0\) for \(0<x<1\). The midpoint assumption is satisfied by the displayed cubic template.

The terminal core is always exactly the four forced source bridges and their common hub. The final root never belongs to it. The deletion is an arbitrary induced-domain deletion and is not asserted to be an admissible neutral-branch removal at that root. Consequently, this example refutes neither a terminal-core occupation comparison nor skeleton- or core-conditioned neutral inclusion. It refutes the claimed uniform induced-domain comparison for skeleton occupation and a uniform constant-factor identification of skeleton and filled occupation. It supplies no obstruction specific to the full homogeneous infinite critical model.

The author-independent reviewers theta_geometry_audit and theta_filled_audit separately passed the induced geometry and terminal-core scope, and the source normalization, port correlation, and filled factorization, respectively. The coordinating reviewer independently reconstructed the residue polynomials, strict difference, source normalization, product law, and filled ratio. No numerical scan, navigation edit, or commit was performed.
