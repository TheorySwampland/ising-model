# Stopping cost review

Review date: 2026-10-08. Independent actual-file audit by bulk_bridge/fold_moment_audit. **Verdict: passed; no unresolved correction.**

The reviewer read the complete [canonical note](../work/stopping-core-cost.md), including all 31 numbered equations, and the three full proof sources: [separator cost and critical entropy](stopping-core-separator-cost.md), [neutral articulation entropy](stopping-articulation-entropy.md), and [deletion dipole](stopping-deletion-dipole.md). The relevant charge-stopping fiber, component-clearing, and clock-derivative interfaces were inspected in their current files. Accepted earlier proofs were not rerun.

The audited final versions are:

| File | SHA-256 |
| --- | --- |
| work/stopping-core-cost.md | ac9a44af99c248af6cd4c4ecf57bab9f217b70b33b813652b1868847ed12499f |
| msg/stopping-core-separator-cost.md | 1c5c482a909578028569af5a3ec6051ee737e072cef787ef6b8687702cd45591 |
| msg/stopping-articulation-entropy.md | c13d9ad4664577216d8e5c4ef43572f918cd2d4d65a25647d36805f2967c36bc |
| msg/stopping-deletion-dipole.md | ba05ca810ae42ed84551a3a06713da8df8e6660f05ffdb7db5c44a4dba308a1a |

The full canonical audit was completed at SHA-256 bf54de14b3cbc8edc86f4f608e121b5f8dd931451e85d7bfdfcd1dca7fe6d58e. The final version above adds only a closing paragraph linking this review and the focused critical-entropy review and recording the completed checks and corrections. That paragraph and the final hash were inspected; no theorem or equation changed, and no proof was rerun. All three source hashes remain unchanged.

During review, the author repaired a carriage-return corruption in the finite-domain annotation, renamed the local degree constant to \(m_*\) to avoid collision with the boundary-magnetization notation, and explicitly oriented the four calibration spokes outward from their hubs. The last clarification is necessary for the literal residue-one assignment to have source divergence \(-1\) under arbitrary reference orientations. Equivalently, an inward reference arrow would carry residue three. The edge degree, weight exponent, and bounds are unchanged. All saved corrections were inspected in the final source and canonical text.

## Deterministic separator estimate

The vacuum edge mean
\[
\mathbb E_{\nu_G^0}h(r_e)
=\frac{2t_e}{1-t_e^2}[G_G(x,y)-t_e]
\]
has the stated local upper bound \(2t_e/(1+t_e)\le m_*<1\). A retained edge has unchanged tangent under deletion, so GKS controls its mean difference; a deleted edge has zero remaining mean. This proves nonnegativity of the deletion cost, including the zero-coupling case.

The coefficient-one vertex screen has the correct inequality direction. The cleared vacuum union \(S_B\) contains \(B\), hence
\[
G_G(x,y)-G_{G\setminus B}(x,y)
\le G_G(x,y)-\mathbb E^{00}G_{G\setminus S_B}(x,y).
\]
The complete-component exchange identifies the right side with the source-current hitting mass. Its union bound over \(z\in B\), followed by switching, gives \(G_G(x,z)G_G(y,z)\) for each term. In the switched ensemble both source paths meet at \(z\), so the connection event is automatic. The undivided formula covers zero normalizers; repeated endpoint labels also cause no problem. No current positive-association premise enters.

Deleting the ambient inner boundary of a finite \(D\supseteq V(F)\) isolates every remaining restored edge from exterior response vertices. Thus restoring \(F\) after this vertex deletion changes only independent components disjoint from those vertices. This verifies the equality in canonical (8), even if \(D\) extends beyond the free box. The Green-product screen for exterior edges and the local \(m_*\) bound for edges meeting \(D\) consequently prove
\[
0\le\mathcal M_W(F)\le\mathfrak C_W(V(F))\le m_*|W|.
\]
The last inequality uses a finite \(D\) containing the response endpoints as well. The infimum ranges over a countable family, so the optimized functional is measurable on stopping records. Optimization occurs after applying a deterministic inequality; it requires neither independence nor a new source measure.

For the distant-window estimate, enlarging every covering cube by one step contains the entire query endpoint set \(U\subseteq\mathcal N_1(A)\). A radius-\((r+1)\) cube has inner shell
\[
24(r+1)^2+2\le26(r+1)^2.
\]
The inner boundary of a union lies in the union of these shells. With \(r\le\lfloor L/4\rfloor\) and \(L\ge4\), every enlarged-cube vertex stays at distance at least \(L-r-1\ge L/2\) from the window. Each Green factor is therefore at most \(2K_*/L\). The coefficient is exactly \(2\cdot26\cdot4=208\), as displayed in canonical (13). The explicit interior-window term remains essential without the separation assumption.

## Actual critical entropy

The separate [critical-passage review](stopping-core-critical-entropy-review.md) was read in full. Its independent check agrees with the present reconstruction.

At fixed source scale, finite \(W\), and finite cooling time, the exposed and residual degrees occupy disjoint parts of \(W\). Hence both the record numerator \(e^{-uT_{F,W}}\Phi_{\Lambda\setminus F}(u)\) and the full charged normalizer ratio lie in \([e^{-2|W|u},1]\). Their quotient and its logarithm have precisely the bounds in canonical (15); no extra factor from counting the same window twice is needed.

For a fixed record, the complete finite query neighborhood eventually lies in the outer box. Removing its finite edge set is a bounded positive local spin tilt, and the subsequent finite cooling is another such tilt. The residue-partition ratio includes the corresponding finite hyperbolic-cosine factors; all have positive local limits. The normalizer retains its uniform positive lower bound. This justifies pointwise convergence on every positive limiting record atom without a lower bound uniform over all possible deleted sets.

Baseline total-variation convergence combined with the uniformly bounded record likelihood gives total-variation convergence of the cooled record law. Applying the same argument to the uniformly bounded logarithm gives convergence of the actual reverse record KL, not merely its lower semicontinuity. Extending finite-volume quantities off their support within the same bounds does not affect this argument.

The vacuum means and costs lie in \([0,2|W|]\), and the local reverse vacuum entropies lie in \([0,2|W|\tau]\). Thus varying record averages and finite-parameter integrals pass by total variation and dominated convergence. The finite-source derivative is a bounded local-spin expression at fixed scale. Full-flow entropies are correctly retained only as local exponential-family scalar limits; no unconstructed infinite exterior-flow KL is asserted.

The entropy signs are consistent:
\[
L(\tau)=\tau\delta_0+
\mathbb E_{\zeta_0}[B_0^\varnothing(\tau)-B_0^F(\tau)]
-\mathcal K(\tau),
\]
\[
B_0^\varnothing(\tau)-B_0^F(\tau)
=\tau\mathcal M_W(0,F)-\int_0^\tau\mathcal M_W(u,F)\,du.
\]
Every record average uses the original critical law. Discarding the nonnegative cost integral, then using the bounded optimized separator functional, gives canonical (19) with the stated positive part. Each fixed-domain bound is passed to the limit before taking its infimum; no infimum or expectation is improperly interchanged with a limit. No moment assumption on the core size or covering content is required.

## Hamiltonian calibration

The planar snake cycle works for every even \(n\ge2\). Alternating the two distinct splice edges joins the layer cycles successively, preserves the bottom edge \(vw\), and works also for \(n=2\). Removing that edge gives the required Hamiltonian path. The independently checked geometry agrees with the written construction.

After the outward-spoke clarification, all four source divergences are \(-1\), each hub has total divergence \(2+1+1=0\pmod4\), and the interior path vertices have zero divergence. The path has \(n^3-1\) edges of degree two and the four spokes have degree one, giving the exponent \(2n^3+2\). Extra ambient edges remain present with residue zero.

Every active-edge cut separates either one or two physical marks from the others. If a charge-stopping exposed field omitted such an edge, summing its divergence on one side of the cut would leave a nonzero charge modulo four. Therefore every query rule exposes all active edges, and the resulting stopping core is exactly the stated \(n^3+4\)-vertex set. The complete configuration has positive finite-volume weight, so its deterministic query record has positive probability.

The distant response edge lies inside the specified free box and has distance \(n^2\) from the core. The old footprint is bounded above and below by constant multiples of \(n^{-1}\). The enclosure \([-2,n]^3\) contains \(\mathcal N_1(A_n)\), has boundary
\[
(n+3)^3-(n+1)^3=6(n+2)^2+2,
\]
and stays at distance at least \(n^2-1\) from both response endpoints. Canonical (23) correctly uses the standing \(K_{\rm IR}/(1\vee d)\) version of the infrared bound. Its \(O(n^{-2})\) certificate is therefore valid. The claim compares two upper certificates on positive-probability records, and does not assert a matching lower bound for the true cost or typicality of those records.

## Neutral articulation entropy

The articulation proof applies to finite graphs with the complete source support in \(S\), including a possible source at the shared vertex. Summing divergence over the neutral piece away from that vertex forces zero neutral attachment flux. The original endpoint-and-field law therefore factors as a charged source-side law times neutral vacuum law.

At termination, the exposed neutral restriction is itself vacuum and the exposed source restriction carries all original charges. Every pair of unqueried vacuum completions reproduces the same query transcript, including queried zeros. Thus the fiber is a product even when the deterministic query order alternates between pieces.

This product fiber validates both conditional entropy arguments. Holding the entire neutral input fixed gives the source-side kernel KL with remainder \(B_0^{S_\alpha}\); holding the entire source datum, including endpoints, fixed gives the neutral kernel KL with remainder \(B_0^{N_\alpha}\). Both averages use the original input laws. Consequently \(\mathcal R_S,\mathcal R_N\ge0\), their sum is the record entropy, and subtracting that record entropy cancels them exactly from the averaged deletion entropy. This cancellation is independent of the appendage and query order, while the two constituent terms need not be.

When only the neutral piece cools, the deficit is constant. The score identity therefore gives \(\mathbb E\mathcal M_W(0,F)=\mathbb E T_{F,W}\), and the integrated entropy identity has the signs in canonical (27). The result extends to the specified finite collection of separate one-vertex appendages; no extension to two-vertex attachments is made.

The induced cubic star-and-plaquette example is consistent with the stated vertex and edge order. Zero plaquette residue leads to querying its two hub edges; nonzero residue forces the whole cycle to be queried before stopping. In either case the remainder is a forest, and the record determines the residue. Its four-state law has normalizer \((1+q_u)^2\), mean window degree \(8q_u/(1+q_u)\), and the displayed strictly positive reverse KL for \(\tau>0\). The alternative source-spoke-first order stops before inspecting the plaquette. Thus the example genuinely refutes an order-uniform fractional discount of the raw deletion mean, while preserving exact compensated cancellation.

## Dipole refinement

Adding a deleted edge back to the Ising parity polynomial gives \(P_0(H_{j-1})=P_0(H_j)(1+t_{e_j}g_j)\). Applying the full window tangent derivative and telescoping produces canonical (29), including the direct indicator for a deleted edge in \(W\). If \(g_j=0\), the endpoints are disconnected on the positive-edge support, the correlation is identically zero under retained positive-coupling changes, and the term is correctly zero. These are precisely bridge deletions.

The auxiliary opposite-charge clock character equals \(g_j\). Converting its coupling derivative to \(t_f\partial_{t_f}\) gives
\[
\frac{2(1-t_fG_{H_j}(f))}{1-t_f^2}
=2-a_f^{(j)},
\]
so the coefficient in canonical (30) is correct. This is an auxiliary deterministic calculation at a fixed record; it changes none of the four original source coefficients and gives no averaged transport bound by itself.

The number of sequential nonbridge deletions is the ambient cycle-rank loss \(r_F\), independent of deletion order. Bridge factors equal one, each remaining factor is at most \((1+t_*)^2\), and cooling decreases the log partition ratio with derivative \(-\mathcal M_W(u,F)\). These facts prove the integrated bound (31). Empty deletion has zero cost as specified in the full source. The varying-coupling cycle example correctly separates integrated control from an endpoint bound; it is not presented as a fixed-critical cubic counterexample.

## Scope and provenance

The canonical note preserves the hypotheses, constants, signs, and scope of all three complete source proofs. The new critical result is an actual fixed-scale separator-cost certificate with genuine stopping-record relative entropy. The neutral articulation and dipole refinements are finite-graph identities. No source-scale upper bound, tightness theorem, capacity identification, or positive limiting fourth amplitude is proved.

The independent geometry reviewer stopping_geometry_audit checked the separator constants, Hamiltonian construction, charge cuts, and certificate comparison, with a further narrow Hamiltonian check. The separate thermodynamic-limit reviewer and its independent reader checked the critical entropy passage; their written review is linked above. The coordinating reviewer independently reconstructed every source and canonical equation, including the conditional articulation information terms and dipole tangent conversion.

Only this review was written. No source proof was edited by the reviewer, no old scan was rerun, and no navigation change or commit was made.
