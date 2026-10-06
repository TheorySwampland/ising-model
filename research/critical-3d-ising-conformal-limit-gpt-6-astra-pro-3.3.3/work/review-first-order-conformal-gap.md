# Independent review of the weak conformal-response gap

Reviewed 2026-10-06. Inspected [first-order-conformal-gap.md](first-order-conformal-gap.md), final readback SHA-256 ae1dc88a0c4731d90f0a77a29b46754067810a18f49e63e4325565516832835b, with particular attention to (7)–(13). The final readback includes the explicit ferromagnetic range in the compensated-dipole paragraph; it does not change the checked identities. The weak summation-by-parts passage and the similarity-invariant shape example are correct. They materially sharpen the scope statement: a pointwise first-order rate is one sufficient route, not a necessary prerequisite for every distributional Ward proof.

For (7), the coefficient being differenced after reindexing is the entire product \(Fv_j\). Thus the right side has \(-D_{j,a}(Fv_j)\), not merely \(-v_jD_{j,a}F\). This correctly produces the distribution \(v_j\partial_jP\), whose test pairing is

\[
\langle v_j\partial_jP,F\rangle
=-\int P\,\partial_j(Fv_j).
\]

Compact support inside the open configuration domain leaves a positive margin for all shifted tests. Extending the tests by zero gives the exact finite lattice reindexing with no collision or boundary term. Taylor's \(O(a^2)\) error has bounded normalized lattice volume and is controlled by the local bound on \(P_a\). The difference between the sum against a smooth test and the corresponding integral of the piecewise-constant interpolation tends to zero as well. The assumed \(L^1_{\mathrm{loc}}\) convergence therefore suffices; no estimate on \(D_{j,a}P_a\) is used.

The occupation difference in (9) has the correct factor \(1/2\):

\[
C_{i\mu,a}
=\frac{P_a(z+ae_{i\mu})-P_a(z-ae_{i\mu})}{2}
=aD_{i\mu,a}P_a.
\]

Since four points in three dimensions give twelve configuration coordinates, \(a^{11}C_{i\mu,a}=a^{12}D_{i\mu,a}P_a\) term by term. This verifies the power of the mesh in (10). The source-pair anchors must be changed with the moved endpoint, as the note explicitly states. A connection event defined by a disappearing source cannot simply be retained without that convention.

The displayed weak limit is a derivative identification, not its vanishing. Local source continuity is neither needed for this deterministic implication once its convergence assumptions hold, nor sufficient to produce those convergence assumptions. The note keeps both distinctions.

For the shape example, with the six squared distances treated as independent variables locally at a nondegenerate tetrahedron,

\[
\partial_{s_{ij}}(Q/T^2)=\frac{2s_{ij}}{T^2}-\frac{2Q}{T^3}.
\]

Summing incident variables gives exactly (12). At \((0,e_1,e_2,e_3)\), the three squared distances from zero are one and the remaining three are two. Hence

\[
T=9,\quad Q=15,\quad
(T_1,Q_1)=(3,3),\quad
(T_i,Q_i)=(5,9)\quad(i=2,3,4).
\]

These yield the stated Euler values \((-12,4,4,4)/243\). For
\(v_b(x)=2(b\cdot x)x-|x|^2b\), direct differentiation of a squared distance gives
\(\delta s_{ij}=2b\cdot(x_i+x_j)s_{ij}\). Contracting with the Euler values gives \(8b\cdot(1,1,1)/243\), in particular \(8/243\ne0\) at \(b=e_1\).

All bounds and symmetries claimed for \(H=Q/T^2\) follow from positive squared distances and homogeneity. Restriction to the physical lattice gives \(O(a)\) source differences on separated compact sets and a nonzero weak conformal derivative. Positivity of that derivative persists in a sufficiently small neighborhood, so a nonnegative compactly supported test detects it.

This example has no claimed current representation, reflection positivity, channel compatibility, or Ising moment inequalities. It proves precisely the stated logical insufficiency of smoothness, zeroth-order source continuity, and Euclidean/similarity symmetry. It is distinct from the oscillatory scalar-array example in [the annealed review](review-annealed-local-response.md), which tests derivative compactness rather than vanishing of an existing smooth derivative.

The compensated-density check in (4)–(6) is also algebraically consistent. Since \(D_{x,\mu}\in\{-2,0,2\}\) and \(|s|<1/2\), both densities are positive; reflection makes their mass one. Their equal mixture cancels \(D\), while their signed difference retains the inserted expectation. The hard-spin product with \(F=\sigma_x\sigma_r\) gives the two-point difference with the displayed sign. The final note explicitly retains \(|\delta|\le\beta_c\), so both changed bonds remain nonnegative, including at the endpoints of this range. The normalized density identity itself remains valid for every finite parameter.

No mandatory mathematical correction was identified. The earlier papers and peer notes enumerated in section 1 have their own hypotheses; this review independently verifies the new weak lemma, current normalization, and shape countercheck, rather than treating their previous review labels as proof.
