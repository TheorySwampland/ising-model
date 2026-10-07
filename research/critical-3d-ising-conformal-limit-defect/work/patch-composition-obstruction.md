# A sharp obstruction to the present patch-composition method

Research date: 2026-10-08. This note proves a geometric obstruction for a fixed rational polygon with a side in direction \((1,2,3)\). Every finite decomposition of its lattice loop into the coordinate-planar and diagonal-staircase patches currently controlled by the Ising estimates has total patch perimeter at least order \(N\log N\), and total available patch bound at least order \(N\log^2N\).

This is **not a lower bound on the actual Ising free energy**. It shows that a better arrangement of these patches, including a different fixed periodic digitization, cannot by itself produce a one-logarithm bound. The unrestricted absolute Ising estimate remains unresolved at that strength.

## Loop and allowed patch

Identify the dual lattice with \(\mathbb Z^3\) by translation. Let \(X,Y,Z\) denote positive coordinate steps, and put \(W=XY^2Z^3\). For an integer \(N\ge4\), let \(\gamma_N\) be the edge chain modulo two of the closed walk

\[
W^N Z^N(W^{-1})^N Z^{-N}.
\tag{1}
\]

Its macroscopic side displacements are \(N(1,2,3)\) and \(Ne_3\). Its traversal length is \(14N\), and its supported length lies between \(2N\) and \(14N\), so the actual defect length is of order \(N\).

The allowed library consists of:

* finite coordinate-plane plaquette patches;
* finite whole-module patches in the canonical \(45^\circ\) staircase sheets from [diagonal-loop-bound.md](diagonal-loop-bound.md), including every lattice translate and cubic symmetry.

For an allowed patch \(S_i\), let \(A_i\ge1\) be its index area and \(P_i\) its full index boundary length. In a coordinate plane these are the physical plaquette area and edge perimeter. For a diagonal patch, one index square is the two-plaquette module used in the fold theorem. In either case,

\[
|S_i|_{\rm physical}\le2A_i,\qquad
4\sqrt{A_i}\le P_i\le4A_i.
\tag{2}
\]

The lower inequality is the finite planar isoperimetric bound, including holes and disconnected components. The upper one counts at most four boundary edges per index square. Define the geometry cost

\[
\mathcal W_i=P_i
\left[1+\log\left(1+\frac{A_i}{P_i}\right)\right].
\tag{3}
\]

The proved coordinate and diagonal infrared bounds are comparable to (3), up to fixed constants independent of the patch. The physical diagonal perimeter differs from its index perimeter by at most a factor two.

For **every** finite decomposition

\[
\gamma_N=\bigoplus_i\partial S_i
\tag{4}
\]

into these allowed patches,

\[
\boxed{\quad
\sum_iP_i\ge\frac49N\log(N/4),
\qquad
\sum_i\mathcal W_i\ge
\frac{N}{18}\log^2(N/4).
\quad}
\tag{5}
\]

There is no restriction on the number, locations, sizes, overlaps, or topology of the patches.

## Exact slices of the generic polygon

For \(j=0,\ldots,N-1\), slice at the half-integer plane

\[
H_j=\{x=j+\tfrac12\}.
\]

The loop has exactly two intersection points with this plane:

\[
p_j=(j+\tfrac12,2j,3j),\qquad
q_j=p_j+Ne_3.
\tag{6}
\]

The two \(Z\)-sides have integer \(x\) coordinates and do not meet these planes. The two long word sides each contribute one \(X\)-edge intersection per period. Reduction of any corner backtracking does not change (6), so it also establishes the supported-length lower bound \(2N\).

Slicing a unit plaquette chain at \(H_j\) gives a finite axis-aligned \(1\)-chain in the \(yz\) plane. Slicing commutes with boundary over \(\mathbb Z_2\): an \(xy\) or \(xz\) plaquette gives a unit segment, while a \(yz\) plaquette lies at integer \(x\) and misses the slice. Thus (4) gives a total sliced chain with boundary \(p_j\oplus q_j\).

Moreover each physical plaquette contributes length one to at most one of these half-integer slices. Consequently

\[
\sum_{j=0}^{N-1}
\operatorname{length}(S_i\cap H_j)
\le |S_i|_{\rm physical}
\le2A_i.
\tag{7}
\]

When chains overlap, their reduced slice length can only decrease.

## A slab can approach only few slice sources

Every allowed patch is contained in a slab

\[
|n\cdot x-b|\le1
\tag{8}
\]

for some real \(b\) and integer normal

\[
n\in\{e_1,e_2,e_3\}
\cup\{e_i\pm e_j:i<j\},
\]

up to overall sign. Coordinate planes have zero slab width. A canonical diagonal sheet oscillates by only one lattice unit in its defining coordinate sum or difference.

Every such normal is transverse to \(v=(1,2,3)\):

\[
\alpha=n\cdot v=n_x+2n_y+3n_z
\quad\hbox{is a nonzero integer}.
\tag{9}
\]

For \(r\ge1\), let \(Q_j(r)\subset H_j\) be the square of half-width \(r\) about \(p_j\), using the \(y,z\) coordinates. If the slab meets this square, then

\[
|\alpha j+n_x/2-b|
\le (|n_y|+|n_z|)r+1
\le2r+1.
\tag{10}
\]

The interval of possible integers \(j\) has length at most \(4r+2\), because \(|\alpha|\ge1\). It therefore contains at most \(4r+3\le7r\) integers. Each allowed patch can meet \(Q_j(r)\) for at most \(7r\) of the slice indices, uniformly in its translation and extent.

## The multiscale inequality

Fix \(1\le r\le R:=N/4\), and call a patch large when \(A_i>r^2\). Mark a slice index covered if a large patch meets \(Q_j(r)\). By (10),

\[
\#\{\text{covered indices}\}
\le7r\,\#\{i:A_i>r^2\}.
\tag{11}
\]

On an uncovered slice there is no large-patch segment inside the square. The small-patch slice chain has exactly one odd boundary point inside it, namely \(p_j\), because \(q_j\) is at distance \(N>r\). Parity therefore forces a path from \(p_j\) to the square boundary. Its length is at least \(r\).

Sum this requirement over the uncovered slices. The sum of the individual small-patch slice lengths dominates the length of their reduced sum. Equation (7) gives

\[
r\,\#\{\text{uncovered indices}\}
\le2\sum_{A_i\le r^2}A_i.
\]

Together with (11),

\[
\boxed{\quad
N\le
7r\,\#\{i:A_i>r^2\}
+\frac2r\sum_{A_i\le r^2}A_i,
\qquad 1\le r\le N/4.
\quad}
\tag{12}
\]

This is a statement about every valid finite filling, not about a particular construction. Self-intersections of slice chains and cancellations of patch boundaries are already included in its parity argument.

## Integration and constants

Set \(a_i=\sqrt{A_i}\ge1\). Integrating (12) against \(dr/r\) yields

\[
N\log R\le9\sum_i a_i.
\tag{13}
\]

Indeed the large-patch contribution for one \(a_i\) is at most \(7a_i\), and its small-patch contribution is at most

\[
2a_i^2\int_{a_i}^{\infty}\frac{dr}{r^2}=2a_i.
\]

Truncating either integral to \([1,R]\) only improves these upper bounds. Since \(P_i\ge4a_i\), (13) gives the first inequality in (5).

Next integrate (12) against \((\log r)\,dr/r\). The large-patch term is at most \(7a_i\log a_i\), while the small-patch term is at most

\[
2a_i^2\int_{a_i}^{\infty}
\frac{\log r}{r^2}\,dr
=2a_i(\log a_i+1).
\]

Thus

\[
\frac N2\log^2R
\le\sum_i a_i(9\log a_i+2).
\tag{14}
\]

For fixed \(A>0\), the function

\[
p\longmapsto p[1+\log(1+A/p)]
\]

is increasing: its derivative is \(1+\log(1+t)-t/(1+t)>0\), where \(t=A/p\). With \(P_i\ge4a_i\),

\[
\begin{aligned}
\mathcal W_i
&\ge4a_i[1+\log(1+a_i/4)]\\
&\ge a_i(1+\log a_i).
\end{aligned}
\tag{15}
\]

For the second inequality, \((1+a/4)^4\ge1+a\ge a\), and \(4\ge1\). Therefore \(a_i(9\log a_i+2)\le9\mathcal W_i\). Equation (14) proves the second inequality in (5). When \(N=4\), both displayed lower bounds are zero and remain valid.

## Sharpness for this method

Define \(\mathfrak P(\gamma)\) as the infimum of \(\sum_iP_i\) over allowed finite patch decompositions, and define \(\mathfrak C(\gamma)\) similarly with the weights (3). The library includes all elementary plaquettes, so these infima are finite for every finite closed cubic chain.

The already proved dyadic construction uses only coordinate rectangles and has total perimeter \(O(\ell\log(2+\ell))\) and total weight \(O(\ell\log^2(2+\ell))\). Combining that upper construction with (5) and \(|\gamma_N|\asymp N\) gives

\[
\boxed{\quad
\mathfrak P(\gamma_N)=\Theta(N\log N),
\qquad
\mathfrak C(\gamma_N)=\Theta(N\log^2N).
\quad}
\tag{16}
\]

Thus the extra logarithm is sharp for the present decomposition-and-bound method on this explicit generic-direction family.

Taking the elementary finite-energy bound on some patches does not change that conclusion. By (2) and the same monotonicity used in (15),

\[
\mathcal W_i\le
4A_i[1+\log(5/4)]=w_\square A_i,
\quad
w_\square:=4[1+\log(5/4)].
\tag{17}
\]

Hence replacing \(\mathcal W_i\) by \(\min\{A_i,\mathcal W_i\}\) loses at most the fixed factor \(w_\square\). The lower order in (16) survives. The constants in the actual elementary and fold estimates merely change this fixed comparison.

## Changing the periodic word does not avoid the obstruction

The geometric infima are subadditive under addition of boundaries, by concatenating patch lists. A single unit plaquette has perimeter \(4\) and weight \(w_\square\). Therefore, whenever

\[
\gamma'=\gamma\oplus\partial B
\]

for a finite unit-plaquette chain \(B\),

\[
|\mathfrak P(\gamma')-\mathfrak P(\gamma)|
\le4|B|,
\qquad
|\mathfrak C(\gamma')-\mathfrak C(\gamma)|
\le w_\square|B|.
\tag{18}
\]

No attainment of the infimum is required; use approximate minimizers and then let their error tend to zero.

Choose any other fixed periodic words with the same displacements as \(W\) and \(Z\). Their commutator loop \(\gamma_N'\) differs from (1) by the boundary of \(O(N)\) translated copies of two fixed finite fillings. Equivalently, the [ordered digitization transport theorem](digitization-transport.md) constructs such a filling with area \(O(N)\). Equation (18) gives

\[
\mathfrak C(\gamma_N')
\ge\frac N{18}\log^2(N/4)-O_{\rm word}(N).
\tag{19}
\]

The analogous perimeter lower bound loses only \(O_{\rm word}(N)\). Both orders in (16) persist. More generally, any ordered bounded-distance change with \(O(N)\) moving steps has the same property. Thus choosing a convenient periodic staircase word or adding a linear number of local plaquette corrections cannot bypass this geometric obstruction.

Randomly choosing a valid finite decomposition, its translates, or its patch arrangement also retains (5) in expectation, since the lower bound holds for every realization separately.

## Exact scope and review

The conclusion concerns the sum of the currently established infrared patch bounds after disorder subadditivity. It does not imply \(F(\gamma_N)\gtrsim N\log^2N\), contradict a possible one-logarithm Ising theorem, or exclude cancellations in a joint response, a stronger normalized correlation estimate, an improved planar bound, or a method using additional orientations. In particular, retaining the exact bulk propagators rather than replacing them by the current infrared bound is outside this price comparison.

The even-FK investigator developed the slicing argument first for coordinate patches. The present note extends its count uniformly to the entire available diagonal-fold library and records the resulting explicit constants and transport stability. The Ginibre-product and cycle reviewers independently checked the slice endpoints, slab count, parity argument, physical-to-index area factor, integrations, and the final weight comparison.

An independent projection-and-winding proof, for a closely related generic rational parallelogram, is recorded in [planar-patch-obstruction.md](../msg/planar-patch-obstruction.md). It proves the same two orders by a different geometric representation and also treats arbitrary subpatches of a canonical staircase surface.
