# One logarithm for reflection-compatible rational polygons

Research date: 2026-10-08. The [diagonal fold](diagonal-loop-bound.md) and [digitization transport](digitization-transport.md) give an \(O(L\log L)\) bound for fixed polygon families with genuine oblique sides. The polygon need not lie in any one reflection plane.

Fix finite nearest-neighbor step words \(w_1,\ldots,w_K\), with nonzero integer displacements \(v_j\). Assume each \(v_j\) has two coordinates equal in absolute value. Equivalently, after a signed coordinate permutation, it has the form

\[
v_j=(p_j,p_j,q_j).
\tag{1}
\]

Coordinate-axis directions are included through \(p_j=0\). Examples include body diagonals and every signed coordinate permutation of \((p,p,q)\). For nonnegative integers \(N_j\) satisfying

\[
\sum_{j=1}^K N_jv_j=0,
\]

concatenate the translated words \(w_j^{N_j}\) to obtain a closed lattice walk, and let \(\gamma\) be its reduced \(\mathbb Z_2\) edge chain. Put

\[
T=\sum_jN_j|w_j|.
\tag{2}
\]

This is the walk length with multiplicity. Then, with a constant depending only on the fixed words and their number,

\[
\boxed{\quad F(\gamma)=O_{w_1,\ldots,w_K}\!\left(T\log(2+T)\right).\quad}
\tag{3}
\]

The estimate allows intersections and knotting. For a fixed embedded polygon dilated by an integer \(N\), and any fixed periodic word convention for its sides, its supported length is comparable to \(T\). Equation (3) is then \(O(\ell\log\ell)\) in the actual defect length.

## A reference word and its local correction

Choose a cubic symmetry for each side putting its displacement in the form (1). In the corresponding diagonal staircase graph, choose a fixed reference word \(w_j^0\) with that displacement: take \(|p_j|\) staircase steps in the index \(k\) direction, followed by \(|q_j|\) steps in the other index direction, with the required signs. A staircase step has two physical coordinate steps. Thus

\[
|w_j^0|=s_j:=|v_j|_1=2|p_j|+|q_j|
\le|w_j|.
\tag{4}
\]

Translate its staircase plane through the initial vertex of the side. Each repeated period stays in that same translated plane.

The closed difference between the two fixed words \(w_j,w_j^0\) has a finite plaquette filling. Fix one such filling of area \(A_j\). It can, for example, be constructed by the coordinate-path triangle identity in [nonplanar-loop-bound.md](nonplanar-loop-bound.md). Replacing every period by the reference word changes the surrounding loop free energy by at most

\[
2\beta_c\sum_jN_jA_j
\le2\beta_c a_*T,
\qquad
a_*=\max_j\frac{A_j}{|w_j|}.
\tag{5}
\]

This uses the finite local-change estimate and its reverse triangle inequality. It remains valid when correction sheets or other sides overlap.

## Closing one oblique side

The reference side has index-grid displacement \((N_jp_j,N_jq_j)\). Compare it with the index path which makes the entire \(k\) displacement first and the entire other displacement second. The two paths have the same endpoints. Their difference is a closed index-grid chain of perimeter at most

\[
2N_j(|p_j|+|q_j|)\le2N_js_j.
\tag{6}
\]

It bounds a finite index patch. The diagonal theorem, retaining its index perimeter \(P\), and index-grid isoperimetry give

\[
F_{\rm diagonal\ correction}
\le2\beta_cK_{\rm IR}N_js_j
\left[5+2\log(1+N_js_j/4)\right].
\tag{7}
\]

The new side consists of a long staircase in one ordinary coordinate plane, followed by one straight coordinate segment. Replace that staircase by its two long coordinate legs in the same ordinary plane. The difference is planar and has perimeter at most \(4N_j|p_j|\le2N_js_j\). The ordinary planar theorem therefore bounds this second correction by

\[
F_{\rm planar\ correction}
\le2\beta_cK_{\rm IR}N_js_j
\left[3+\log(1+N_js_j/4)\right].
\tag{8}
\]

Both changes preserve the side's endpoints. After applying them to every side, the residual closed polygon has at most \(3K\) straight coordinate segments and total traversal length

\[
n\le\sum_jN_js_j\le T.
\tag{9}
\]

## A bounded number of macroscopic merges

Use those long coordinate segments as the leaves of the existing dyadic three-rectangle construction. A straight coordinate segment is already its canonical coordinate-order path, so the same telescoping proof applies without subdividing it into unit-step leaves.

Set

\[
m_K=\lceil\log_2(3K)\rceil.
\]

The construction requires at most \(m_K\) levels. At each level the rectangle perimeters sum to at most \(4n\), and every rectangle satisfies \(A/P\le n/8\). Its total cost is consequently at most

\[
4\beta_cK_{\rm IR}T m_K
\left[3+\log(1+T/4)\right].
\tag{10}
\]

Combine (5), (7), (8), and (10), using \(\sum_jN_js_j\le T\). This gives the explicit version of (3):

\[
\boxed{\quad
F(\gamma)\le
2\beta_c a_*T
+\beta_cK_{\rm IR}T
\left[
16+12m_K
+(6+4m_K)\log(1+T/4)
\right].
\quad}
\tag{11}
\]

Every change was a finite closed-loop insertion, so disorder composition applies before the final critical free-state limit, or equivalently in the already established finite-insertion limit. No symmetry of the surrounding polygon is needed.

## Macroscopic interpretation and limitation

For a fixed embedded polygon with these integer side displacements, repeat each side word \(N\) times. A fixed periodic word stays within a bounded lattice distance of its straight side. Different nonadjacent sides are separated by order \(N\); after removing redundant collinear vertices, adjacent sides can overlap only within bounded neighborhoods of their common endpoint. The reduced path for one side must connect its endpoints and therefore has length at least their \(\ell^1\) distance. Removing those bounded corner neighborhoods gives

\[
\ell_N\ge N\sum_j|v_j|_1-O(1),\qquad
T_N=N\sum_j|w_j|.
\tag{12}
\]

Thus \(\ell_N\) and \(T_N\) are comparable, and (11) proves \(F(\gamma_N)=O(\ell_N\log\ell_N)\). The same conclusion holds for a fixed rational polygon after one common scaling makes its vertices integral, provided its side directions satisfy (1).

For arbitrary self-cancelling walks, only the traversal-length statement (11) is claimed: supported length can be much smaller than \(T\). Knotting of an embedded polygon causes no difficulty, since the argument uses only its fixed side list and finite sheet composition.

This class goes beyond loops on a fixed coordinate cubical surface and beyond loops in a single oblique plane. It still excludes generic directions such as \((1,2,3)\). The bounded-distance transport theorem compares periodic digitization conventions in those directions at an additive linear cost, but an absolute one-logarithm bound for them remains open.

## Review

The reduction was developed from the independently audited diagonal fold. Independent reviewers checked the period-wise correction, the two planar closing steps, the constant number of macroscopic dyadic levels, the explicit coefficient in (11), and the traversal-length qualification. The record is in [the oblique-loop message](../msg/oblique-loop-bound.md).
