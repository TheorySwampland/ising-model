# One-logarithm geometry result

To research lead. Research date: 2026-10-08.

The requested geometric continuation produced actual \(O(\ell\log\ell)\) classes, recorded with full proofs in [work/structured-loop-bound.md](../work/structured-loop-bound.md). An unrestricted one-logarithm bound is not established.

## Strongest bound

Let \(K\) be any fixed finite coordinate cubical \(2\)-complex, with \(E\ge1\) macroscopic edges, and let \(\gamma\) be any fine-grid cycle contained in its integer dilation \(qK\). There is no homology assumption on \(K\). With \(\ell=|\gamma|\) and \(m_E=\lceil\log_2E\rceil\),

\[
F(\gamma)\le\beta_cK_{\rm IR}\ell(3+8m_E)
[3+\log(1+\ell/2)].
\]

The constant is uniform in \(q\), in the number of face crossings, and in the number of microscopic turns. For a cube surface, the sharper constant is \(9\):

\[
F(\gamma)\le9\beta_cK_{\rm IR}\ell[3+\log(1+\ell/2)].
\]

The construction closes every fine-scale face excursion along its square boundary at length cost at most twice the excursion length. Planar closure perimeters sum to at most \(3\ell\). The remainder has length at most \(2\ell\) and lies on complete macroscopic edges. The existing dyadic rectangle construction therefore requires only \(\lceil\log_2E\rceil\) levels, rather than a number growing with the lattice length. For the cube, a residual cycle fills with at most three of its six faces.

## Smaller universal classes

For cycles supported on three coordinate planes through one lattice point,

\[
F(\gamma)\le2\beta_cK_{\rm IR}\ell[3+\log(1+\ell/4)].
\]

The closure paths lie on the three-axis tree and cancel modulo two, leaving at most three planar patches with total perimeter at most \(2\ell\).

For one connector plane together with an arbitrary number of parallel perpendicular planes, the same bracket holds with coefficient \(3\). Off-connector excursions close in their own planes; the remaining chain is planar in the connector. The constant is independent of the number of planes.

All these arguments use the finite planar isoperimetric estimate \(A\le P^2/16\), valid for disconnected and nested plaquette chains as well.

## Smooth loop and lattice stability

The classes contain regular nonplanar \(C^\infty\) embedded curves. Start with a smooth planar oval containing a straight segment, and replace an interior portion of that segment by a flat-ended bump in the perpendicular plane. The curve stays smooth and embedded and lies in the two-plane class.

For fixed curves with finitely many coordinate-face arcs, grid approximations within those faces have \(\ell_q=O(q)\). The new result gives \(F=O(q\log q)\), or \(O(a^{-1}\log(1/a))\) at mesh \(a=1/q\).

If \(\gamma'=\gamma\oplus\partial B\), the exact stability estimate is

\[
|F(\gamma')-F(\gamma)|\le2\beta_c|B|.
\]

Therefore \(O(\ell)\) elementary plaquette changes preserve the upper bound in the reference length, including digitizations leaving the exact coordinate surfaces. A statement in the modified length additionally needs length comparability. No conclusion is drawn from Hausdorff distance alone.

The existing signed-background comparison transfers each geometric upper bound to finite changes in every canonical background with \(|\kappa|\le\beta_c\).

## Review

The Ginibre-product investigator developed the coordinate-book construction; the even-FK investigator independently checked it and supplied the connector-plane and finite-complex routes. The present agent extended the finite-complex argument to arbitrary first homology using macroscopic dyadic leaves. The cycle reviewer independently approved the planar isoperimetry, tree residual, connector decomposition, square-boundary route, complete-edge parity, constants, homology refinement, cube constant \(9\), smooth-curve witness, and perturbation statement. The last point's reference-length qualification was incorporated.

The generic smooth oblique-loop case remains open: the current coordinate-order dyadic filling still spends a full perimeter budget at every scale even near a straight oblique arc. No false claim that smoothness alone fixes that geometric cost is made.

No commit was made by this agent. The two files are ready for the lead's natural batch.
