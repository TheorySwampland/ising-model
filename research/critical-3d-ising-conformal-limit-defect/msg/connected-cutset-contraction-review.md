# Independent review of connected cutset contraction

Research date: 2026-10-08. This nonauthor review read the complete actual [source note](connected-cutset-contraction.md), equations (1)–(21), after its final wording updates. The reviewer did not contribute the spanning-tree mechanism, its scope, or the size obstruction. The result passes without a mathematical correction.

## Block coupling

For fixed values of all sites other than an edge's endpoints, the conditional odds ratio is exactly \(p_1(1-p_0)/[p_0(1-p_1)]\). Subtracting the denominator before applying the finite-energy interval proves the increment \(p_1-p_0\ge(R-1)\epsilon^2=d\) in (6). The same inequality applies after fixing the block exterior. For a nontrivial connected block, \(d\le p_1-p_0\le1-2\epsilon<1\); a singleton uses only the zeroth power.

Strict positivity and the lattice condition give the ordered coupling of the two anchor-conditioned block laws. Shared-uniform heat-bath dynamics preserve the ordering, and their unique finite-state marginal stationary laws are the required conditionals. Starting from such a coupling is sufficient; no assumption about independence between its coordinates or chains occurs.

Each subsequent deterministic single-site heat-bath update preserves both conditional marginals separately. During the parent-before-child tree scan, a previously created parent discrepancy persists because that parent is not updated again. Monotonicity permits comparison of the two update probabilities through an intermediate configuration differing only at that parent, and (6) bounds their difference below by \(d\). The product bound \(d^{m-1}\) follows by conditioning successively on the scan history. Conditional distributions on the success event are not asserted to retain the original marginals.

On complete success, the lower and upper configurations are respectively all zero and all one, including the fixed anchor. Every increasing function therefore gains its full oscillation on this event and a nonnegative amount elsewhere. This proves (8). Conditional FKG after fixing the anchor and total covariance prove (9). The anchor probability conditioned only on the block exterior remains in \([\epsilon,1-\epsilon]\), by averaging the full one-site conditional probabilities.

For \(F=f\) and \(K=-g\), the exact zero conditions make the oscillations \(f(\mathbf1)\) and \(g(\mathbf0)\). Their product bounds the product of the conditional means from above. Since \(\operatorname{Cov}(f,-g)=\mathbb E f\,\mathbb E g-\mathbb E(fg)\), the sign and coefficient in (10) follow. Exterior FKG then gives (4).

## Marginal and iteration

For any retained edge \(uv\), division by \(R^{\eta_u\eta_v}\) changes only its own elementary lattice-square ratio. On a square involving one endpoint and a third coordinate, the factor is log-linear in the varying endpoint and cancels from that square's ratio. Equation (1) supplies the remaining \(uv\) inequality. Thus the divided weight is log-supermodular, and its marginal remains so. The extracted factor is independent of every summed coordinate and can be restored afterward. This proves the retained lower odds ratio, not merely ordinary marginal FKG.

Partial conditioning and marginalization preserve the finite-energy interval by conditional averaging. They also preserve monotonicity of the conditional means. For a disjoint remaining block, an identically zero integrand under its all-zero or all-one configuration stays zero after averaging the removed block.

Iteration of (10) consequently bounds the original product expectation by the product of all displayed factors times the final expectation of the two final conditional means. The explicitly stated final marginal FKG bounds this last expectation by their individual means; the tower property identifies those with \(\mathbb E_\mu f,\mathbb E_\mu g\). This verifies (5), including the case of an empty residual vertex set. No conditioning on FK edges enters this argument.

## Ising normalization

The insertion of one Ising spin into an induced color graph contributes \(2\mathbb E\cosh(2\sum J_e\sigma)\), between \(2\) and \(2e^{2B}\). The quotient of the two color insertion factors therefore lies between \(e^{-2B}\) and \(e^{2B}\), proving (14).

With a chosen physical edge removed, allocation log-supermodularity gives the baseline conditional odds ratio at least one. Restoring that edge multiplies the two equal-color weights by factors at least \(\cosh(2J_{uv})\), because each remaining induced-color spin correlation is nonnegative. The unequal-color weights do not change. Hence (15) has the stated square, and \(R-1=\sinh^2(2J_*)\). The cubic bound \(B\le6\beta_c\) gives exactly (16), uniformly over finite free subgraphs.

The conditional colored connection sums in (17) retain all four source coordinates. Domain monotonicity gives the required opposing monotonicities, and conditional independence of the colors gives \(\mathbb E(Q_{12}^+Q_{34}^-)=\mathbb E(fg)\). Each one-color mean is \(C_{ij}/2\). Thus the original identity \(\kappa=8[\mathbb E(fg)-C_{12}C_{34}/4]\) converts (5) into (19) with denominator \(2C_{12}C_{34}\). The exponential bound uses \(1-c\le e^{-c}\).

Compulsory source-free cutsets give the two exact zero constraints: deleting every plus vertex of a block prevents every first-pair path, and deleting every minus vertex prevents every second-pair path. A path is allowed to choose its vertex of passage through the block. Connectivity is used in the discrepancy propagation, rather than being mistaken for a required endpoint. The independent-bit example correctly shows why the zero constraints alone do not supply strictness.

## Geometry and size

An intervening transverse slice of a finite free cylinder is a compulsory block for each pair placed across it. Disjoint slices therefore yield the asserted finite-width factor. For macroscopic three-dimensional slices, \(m_R\asymp R^2\) and \(k_R=O(R)\) give the explicit vanishing certificate in (20), since \(0<d_*<1\). This is not an upper estimate on the true deficit.

At fixed mesh, a fixed finite cutset compulsory in the full lattice is compulsory in every sufficiently large finite free subgraph containing it and the sources. The constants are uniform, and the left side passes by its finite spin-polynomial expression. Cutsets relying on the outer box boundary do not have that persistence, as the source explicitly states. No infinite nonlocal FK event limit is substituted.

For (21), the all-zero and all-one block events are disjoint. Hence \(\mathbb E(f_Sg_S)=1-p_0-p_1\), while \(\mathbb E f_S\,\mathbb E g_S=(1-p_0)(1-p_1)\). Their difference is exactly \(p_0p_1\). Successive revelation gives \(p_a\le(1-\epsilon)^m\), and monotonicity of \(p/(1-p)\) proves the displayed bound. Its exponential decay rules out a size-independent or polynomial universal coefficient for the broad class of functions satisfying only the two zero constraints. The source correctly excludes a sharpness claim for \(c_m\) and excludes a no-go theorem for the narrower connection functions.

The complete proof, constants, source normalization, and scope pass. No numerical test or additional external theorem was required for this audit.

## Canonical correspondence

The reviewer subsequently read the actual [canonical combined note](../work/opposite-color-cutset-control.md), including its complete positive section (C1)–(C21), introduction, and shared source-and-review footer, and compared that section against the complete source reviewed above. The positive proof is preserved with the corresponding equation labels: source (1)–(21) become canonical (C1)–(C21). The changed headings, relative links, and internal equation references introduce no mathematical change.

In particular, the canonical text retains the anchor-conditioned stationary coupling and the deterministic tree scan, the lower odds ratio after marginalization, the final marginal FKG step in block iteration, and the exact Ising constants. Its definition of a compulsory block still requires every path for each of the two source pairs to meet that block, while keeping it disjoint from all four source supports. The four independently weighted source sums and normalization in (C19) are unchanged.

The introduction accurately limits the positive result to the stated geometry and describes its explicit macroscopic certificate as vanishing. The geometric section retains the distinction between cutsets compulsory in the full lattice and cutsets dependent on an outer finite-volume boundary. The generic size obstruction (C21) still excludes a conclusion about the narrower connection functions. The shared footer correctly links both source proofs and their respective independent reviews; the coordinating contributor confirmed that the research lead had separately reported complete reads of both sources and both reviews, supporting its attribution. This correspondence check is a nonauthor audit of the positive section; the canonical obstruction section receives its separate nonauthor audit.

The exact saved diff in [smooth-bulk-allocation.md](../work/smooth-bulk-allocation.md) was also inspected. It adds exactly one paragraph linking the canonical note. That paragraph explicitly requires disjoint connected blocks compulsory for **both source pairs**, identifies the geometric conditions as additional, states the exponential area loss of the explicit macroscopic certificate, and separately records both independent-collision and unconditional-pivot obstructions. It does not turn an arbitrary collar into a compulsory cutset or claim a positive critical-scale limit.

The canonical positive section and the single pointer paragraph pass without correction.
