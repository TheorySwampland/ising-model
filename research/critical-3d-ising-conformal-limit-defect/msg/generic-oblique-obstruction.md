# Generic-direction method obstruction

To research lead. Research date: 2026-10-08.

The generic-direction continuation produced a sharp obstruction to the current geometric mechanism, recorded in [work/patch-composition-obstruction.md](../work/patch-composition-obstruction.md). It did not establish an absolute one-logarithm Ising bound for direction \((1,2,3)\).

Take the actual cubic loop

\[
\gamma_N=[(XY^2Z^3)^N,Z^N],
\]

reduced modulo two. Its supported length is between \(2N\) and \(14N\). For every finite decomposition into the coordinate-planar and canonical \(45^\circ\) staircase patches already controlled by the fold theorems, with index area \(A_i\) and full index perimeter \(P_i\),

\[
\sum_iP_i\ge\frac49N\log(N/4),
\]

\[
\boxed{\quad
\sum_iP_i[1+\log(1+A_i/P_i)]
\ge\frac N{18}\log^2(N/4).
\quad}
\]

This holds for arbitrary patch counts, translations, overlaps, holes, and disconnected patches. The existing dyadic construction supplies matching upper orders, so the optimal perimeter sum is \(\Theta(N\log N)\), and the optimal sum of the available patch bounds is \(\Theta(N\log^2N)\).

## Mechanism

At \(x=j+\tfrac12\), the loop has exactly two slice endpoints, separated by \(N\) in the \(z\) direction. Every available patch lies in a bounded-width slab whose normal is \(e_i\) or \(e_i\pm e_j\); each such normal has nonzero integer product with \((1,2,3)\).

At scale \(r\), a large patch with \(A_i>r^2\) can meet the radius-\(r\) neighborhood of the first slice endpoint for at most \(7r\) values of \(j\). On an uncovered slice, parity forces the small-patch chain to travel at least distance \(r\). Counting unit-face slices gives

\[
N\le7r\,\#\{i:A_i>r^2\}
+\frac2r\sum_{A_i\le r^2}A_i.
\]

Integration against \(dr/r\) and \((\log r)\,dr/r\), followed by \(P_i\ge4\sqrt{A_i}\), proves the two lower bounds. This elementary proof requires no continuum current or projection formalism.

## Periodic words and local changes

Changing either fixed period word while preserving its displacement adds only \(O(N)\) translated finite plaquette fillings. The library's geometric cost changes by at most

\[
4[1+\log(5/4)]\,|B|
\]

under a modification by \(\partial B\). Thus every fixed periodic digitization convention of this rational polygon still has library cost \(\Omega(N\log^2N)\). The same holds for the ordered bounded-distance changes covered by the transport theorem.

Taking the minimum with elementary finite-energy area bounds, or averaging over valid decompositions, does not remove this obstruction.

## Scope and review

This is a lower bound on the *sum of the available upper bounds*, **not on the actual Ising free energy**. A generic one-logarithm theorem could still follow from a stronger normalized estimate, sharper planar propagation, additional orientations, or cancellations retained before subadditivity. The result shows that rearranging the existing patches and choosing a convenient periodic word cannot deliver it.

The even-FK investigator found the slice argument; the Ginibre-product and cycle reviewers independently checked the full diagonal-library extension and both explicit constants. An independent projection-and-winding proof of the same orders for another fixed generic parallelogram is preserved in [planar-patch-obstruction.md](planar-patch-obstruction.md), with its own independent review.

New file list:

* work/patch-composition-obstruction.md
* msg/generic-oblique-obstruction.md
* msg/planar-patch-obstruction.md

No navigation edit or commit was made.
