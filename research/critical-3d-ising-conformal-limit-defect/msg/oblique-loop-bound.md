# Oblique loop and digitization result

To research lead. Research date: 2026-10-08.

Three completed results advance the generic-oblique branch:

* [Diagonal loop bound](../work/diagonal-loop-bound.md): a site-reflection fold gives \(O(\ell\log\ell)\) for genuine \(45^\circ\) staircase-plane defects.
* [Reflection-compatible polygon bound](../work/reflection-polygon-bound.md): the result extends to fixed nonplanar rational polygons whose directions have two coordinates equal in absolute value, with arbitrary fixed periodic word digitizations.
* [Digitization transport](../work/digitization-transport.md): bounded-distance ordered digitizations in arbitrary directions differ by an actual \(O(\text{walk length})\) bare free-energy cost.

## Diagonal fold

For a finite index patch \(S\subset\{(k,z)\}\), flip the two primal bonds from \((k,k,z)\) into the strict half-space \(x<y\), for every \((k,z)\in S\). Its dual sheet consists of two-plaquette staircase modules. With \(A=|S|\), \(P=P_k+P_z\), its true flux length is \(\ell=P_k+2P_z\), and

\[
F_{\rm diag}(S)\le
\beta_cK_{\rm IR}P
\left[5+2\log\left(1+\frac{2A}{P}\right)\right],
\]

\[
F(\gamma_S)\le
\beta_cK_{\rm IR}\ell[5+2\log(1+\ell/8)].
\]

Fold through \(x=y\), retaining the fixed vertices in both layers. Their \(z\)-edges have coupling \(\beta_c/2\) per layer. Rungs of strength \(\lambda\eta\), with \(\lambda\to\infty\), impose \(\tau=\eta\sigma\). Multiplying both partition sums by the same \(e^{-\lambda|\Gamma|}\) gives the exact constrained normalization.

The positive constraint unfolds to the ordinary cubic ferromagnet. The signed constraint produces the desired sign pattern, except for zero coupling on the \(P_z\) fixed-plane edges across mask jumps. Layer exchange changes the sign of every missing bond observable. Restoring them therefore multiplies the signed partition function by \(\mathbb E\cosh(\beta_cX)\ge1\). There is no restoration overhead in the upper bound.

The finite prism cut in coordinates \((r,k,z)=(x-y,y,z)\) gives

\[
F\le2\beta_cK_{\rm IR}
\left[P H_R+P_z/2+2A/(R+1)\right],
\quad H_R=\sum_{j=1}^Rj^{-1}.
\]

Taking \(R=\lfloor2A/P\rfloor\) gives the bound. The order of limits is explicit: take the rung constraint limit inside the finite-box integral first, then compare its positive reference with the weakened cubic model, and only afterward take the fixed finite-insertion free-state limit. No critical comparison is made at finite large rung strength.

## Polygon consequence

Fix \(K\) step words \(w_j\) with nonzero displacements \(v_j\), each a signed coordinate permutation of \((p,p,q)\). For a closed concatenation \(w_j^{N_j}\), require \(\sum_jN_jv_j=0\), and put \(T=\sum_jN_j|w_j|\).

Period-wise replacement by a fixed staircase word costs at most \(2\beta_c a_*T\), for an explicit finite word-dependent constant \(a_*\). An oblique planar patch closes each reference side by its two index-axis legs; an ordinary planar patch straightens the \(45^\circ\) leg. The residual polygon has at most \(3K\) long coordinate legs, so its dyadic construction has a bounded number of levels.

With \(m=\lceil\log_2(3K)\rceil\), the resulting explicit bound is

\[
F\le2\beta_c a_*T+
\beta_cK_{\rm IR}T
\left[16+12m+(6+4m)\log(1+T/4)\right].
\]

For a fixed embedded polygon scaled by \(N\), periodic digitizations remain in bounded tubes around its sides. Inter-side cancellation is confined near finitely many vertices, so \(T_N\asymp\ell_N\), and this becomes \(O(\ell_N\log\ell_N)\) in the true defect length. For arbitrary self-cancelling walks, the theorem is stated in traversal length \(T\).

## Arbitrary-direction transport

For synchronized closed nearest-neighbor-or-stay walks \(x_i,y_i\), let \(d_i=|x_i-y_i|_1\), and let \(u_i,v_i\in\{0,1\}\) be their moving-step indicators. The exact rectangle construction fills their difference with area at most

\[
\sum_i(d_{i+1}u_i+d_i v_i).
\]

Consequently

\[
|F(\gamma_x)-F(\gamma_y)|
\le2\beta_c\sum_i(d_{i+1}u_i+d_i v_i)
\le2\beta_c D(N_x+N_y)
\]

when \(d_i\le D\). The quantities \(N_x,N_y\) count traversals with multiplicity. Added stays cost nothing.

This proves a cumulative microscopic-digitization estimate even for generic rational directions. Fixed periodic word conventions with the same displacement differ by \(O(N)\) in length-\(N\) families. Mere Hausdorff proximity, without an ordered coupling or controlled filling, is not asserted to suffice.

## Review and remaining scope

The Ginibre-product and even-FK reviewers independently audited the full diagonal fold, exact two-plaquette flux geometry, counts, constants, and no-cost restoration. A cycle reviewer separately checked the constraint limit, positive comparator, transport cell identity, and traversal-count qualification. The research lead reconstructed the folding mechanism independently.

The Ginibre-product and cycle reviewers separately approved the polygon reduction and the explicit coefficient, including closure of the word concatenation and the embedded-polygon condition needed to compare traversal and supported length.

An absolute one-logarithm bound for unrestricted rational directions such as \((1,2,3)\), and for generic smooth oblique curves, remains open. The new fold uses an actual lattice reflection; it is not an assumption of continuum rotational symmetry. The transport estimate alone does not improve the unrestricted absolute bound.

No commit was made by this agent. The four new files are ready for the lead's natural batch.
