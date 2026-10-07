# A near-linear bound for an arbitrary closed lattice twist

Research date: 2026-10-08. Let \(\mathcal L\) be any finite closed \(1\)-chain of the dual cubic lattice with coefficients in \(\mathbb Z_2\), and let \(\ell=|\mathcal L|\) count its supported edges. The chain may be disconnected, self-intersecting, or nonplanar. Let \(F(\mathcal L)\) be the bare twist free energy in the prescribed critical free state, defined by any finite dual plaquette chain with boundary \(\mathcal L\). The finite gauge theorem in [lattice-response.md](lattice-response.md) makes this definition independent of the chosen finite sheet.

Write \(\beta=\beta_c\), and use the established bulk bound \(G_c(x)\le K_{\rm IR}/(1\vee\|x\|_\infty)\). For \(\ell>0\), set \(m=\lceil\log_2\ell\rceil\). Then

\[
\boxed{\quad
F(\mathcal L)
\le4\beta K_{\rm IR}\ell
\left[3m+\frac{\log2}{2}m(m+1)\right].
\quad}
\tag{1}
\]

Consequently

\[
F(\mathcal L)=O\!\left(\ell\log^2(2+\ell)\right)
\tag{2}
\]

uniformly over the geometry, including the distances between different components. The empty chain has \(F(\varnothing)=0\). This extends the planar perimeter-logarithm theorem to all finite closed cubic lattice twists. It is a bare lattice bound; no renormalized loop or bulk continuum limit is asserted.

The later [structured-loop theorem](structured-loop-bound.md) improves the order to \(O_K(\ell\log\ell)\) for loops on dilates of a fixed finite coordinate cubical surface complex, without restricting the number of microscopic turns. The extra logarithm in (2) remains for unrestricted geometries.

## Composition and planar input

The disorder composition theorem in [disorder-composition.md](disorder-composition.md) gives, on every finite free graph,

\[
R_{\eta\theta}\ge R_\eta R_\theta,
\qquad
F_{\eta\theta}\le F_\eta+F_\theta,
\tag{3}
\]

where \(R_\eta=Z_\eta/Z_+\). For finite sign-flip supports the inequality passes to the prescribed infinite free state through bounded positive local insertions. Sign multiplication corresponds to addition of the dual sheet chains modulo two. Their boundaries add in the same way, so (3) implies

\[
F(\mathcal L_1\oplus\cdots\oplus\mathcal L_q)
\le\sum_{j=1}^qF(\mathcal L_j)
\tag{4}
\]

for every fixed finite collection of finite closed dual chains.

The planar prism theorem in [planar-prism-bound.md](planar-prism-bound.md), together with coordinate symmetry, gives for every nondegenerate coordinate-plane rectangle \(Q\)

\[
F(\partial Q)\le
\beta K_{\rm IR}P_Q
\left[3+\log\left(1+\frac{2A_Q}{P_Q}\right)\right],
\tag{5}
\]

where \(A_Q\) is its number of plaquettes and \(P_Q\) its edge perimeter.

Thus it suffices to construct a rectangular filling whose weighted sum in (5) is controlled by \(\ell\). The construction below is deterministic and uses at most \(6\ell\) rectangles before any cancellation.

## A three-rectangle identity

For dual lattice vertices \(a,b\), let \(C(a,b)\) be the nearest-neighbor path which changes the \(x\) coordinate first, then \(y\), then \(z\), viewed as a \(1\)-chain modulo two. Each coordinate segment has its natural integer length; a segment of length zero is omitted.

For any three vertices \(a,b,c\), define the coordinate-plane plaquette rectangles

\[
\begin{aligned}
Q_{xz}&=[b_x,c_x]\times\{b_y\}\times[a_z,b_z],\\
Q_{xy}&=[b_x,c_x]\times[a_y,b_y]\times\{a_z\},\\
Q_{yz}&=\{c_x\}\times[b_y,c_y]\times[a_z,b_z].
\end{aligned}
\tag{6}
\]

Intervals are unoriented: their endpoints may appear in either order. A rectangle with one zero side is the zero \(2\)-chain and is omitted. Then

\[
\boxed{\quad
C(a,b)\oplus C(b,c)\oplus C(a,c)
=\partial Q_{xz}\oplus\partial Q_{xy}\oplus\partial Q_{yz}.
\quad}
\tag{7}
\]

**Proof.** Write \(u=b-a\), \(v=c-b\). The concatenation of the first two canonical paths consists of the coordinate blocks

\[
u_x\,u_y\,u_z\,v_x\,v_y\,v_z.
\]

Commute \(u_z\) past \(v_x\), then \(u_y\) past \(v_x\), then \(u_z\) past \(v_y\). Swapping two perpendicular coordinate blocks changes the path chain by the boundary of the rectangle they span. The three rectangles are exactly those in (6), and the resulting word is

\[
u_x\,v_x\,u_y\,v_y\,u_z\,v_z.
\]

Consecutive blocks on the same coordinate line reduce modulo two to the straight interval between their initial and final points. This remains true for opposite signs: every backtracked edge occurs twice and cancels. The remaining chain is \(C(a,c)\), proving (7). \(\square\)

Put

\[
D=|a-b|_1+|b-c|_1.
\]

The rectangles in (6) satisfy

\[
\sum_QP_Q
\le2\left(2|u_z|+|u_y|+2|v_x|+|v_y|\right)
\le4D.
\tag{8}
\]

Each nondegenerate rectangle has side lengths \(s,t>0\) with \(s+t\le D\). Therefore

\[
\frac{A_Q}{P_Q}
=\frac{st}{2(s+t)}
\le\frac{s+t}{8}
\le\frac D8.
\tag{9}
\]

Every corner of every rectangle uses coordinate values of \(a,b,c\), so the whole construction stays in their coordinate bounding box.

## Dyadic filling of one closed walk

Let \(v_0,v_1,\ldots,v_n=v_0\) be a closed nearest-neighbor walk of length \(n>0\). Put \(m_n=\lceil\log_2 n\rceil\), \(N=2^{m_n}\), and pad the sequence by \(v_j=v_n\) for \(n<j\le N\). These additional steps have length zero.

Use the usual binary subdivision of the index interval \([0,N]\). For every internal interval \([i,i+2^k]\), \(1\le k\le m_n\), apply (7) to

\[
a=v_i,\qquad b=v_{i+2^{k-1}},\qquad c=v_{i+2^k}.
\tag{10}
\]

Sum all these \(2\)-chains modulo two. Every canonical path for a non-root internal interval occurs once as a parent path and once as a child path, and therefore cancels in the sum of boundaries. The root path is \(C(v_0,v_N)=0\). The remaining leaf paths are the original unit steps, followed by zero paths from the padding. Hence the constructed rectangles satisfy

\[
\bigoplus_Q\partial Q
=\bigoplus_{j=0}^{n-1}[v_j,v_{j+1}].
\tag{11}
\]

At a fixed level \(k\), the intervals in (10) partition all the step indices. If \(s_i\) denotes the number of nonzero original steps in one such interval, then

\[
D_i\le s_i\le2^k,\qquad
\sum_i s_i=n.
\tag{12}
\]

The first inequality follows from the triangle inequality separately on its two halves. Applying (8) and (9) gives, at that level,

\[
\sum_QP_Q\le4n,
\qquad
\frac{2A_Q}{P_Q}\le2^{k-2}.
\tag{13}
\]

Thus the total planar upper bound associated with this level is at most

\[
4\beta K_{\rm IR}n
\left[3+\log(1+2^{k-2})\right].
\tag{14}
\]

For every integer \(k\ge1\), \(1+2^{k-2}\le2^k\). Summing (14) over the levels gives

\[
\sum_Q
\beta K_{\rm IR}P_Q
\left[3+\log\left(1+\frac{2A_Q}{P_Q}\right)\right]
\le
4\beta K_{\rm IR}n
\left[3m_n+\frac{\log2}{2}m_n(m_n+1)\right].
\tag{15}
\]

There are \(N-1<2n\) internal nodes, so fewer than \(6n\) rectangles are produced. By the bounding-box observation after (9), all of them lie inside the coordinate bounding box of the original walk. Self-intersections do not affect any of these chain identities.

## General cycle and the infinite-volume interface

The support graph of a finite closed \(\mathbb Z_2\) \(1\)-chain has even degree at each vertex. Every connected component containing an edge consequently has an Euler circuit using each of its supported edges exactly once. Apply the preceding construction to these circuits separately. If their lengths are \(n_1,\ldots,n_q\), then

\[
\sum_{j=1}^q n_j=\ell,\qquad
\lceil\log_2n_j\rceil\le m.
\tag{16}
\]

The sum of all rectangle boundaries equals \(\mathcal L\). Overlaps between rectangles and repeated edges are simply reduced modulo two. No extra paths are introduced to connect different components, so large distances between components incur no cost.

For completeness, the finite-volume and gauge steps are performed in the following order. For this fixed cycle the list of rectangles is finite. Choose one common contractible free box containing every rectangle and its primal sign-flip support with a collar in the interior. Multiply their sign assignments. This gives the sign assignment of their summed dual sheet, whose complete boundary is \(\mathcal L\). Any other finite sheet with that boundary is gauge equivalent after choosing a box large enough to contain both sheets with such a collar. Indeed their signs have the same product around every elementary primal plaquette, including the boundary region where both assignments are trivial. The elementary plaquette boundaries span the graph cycle space of the contractible box, so the quotient signs are a vertex gauge, as proved in [lattice-response.md](lattice-response.md).

Apply finite-graph composition in this common box and then exhaust the lattice. Every ratio involved is the expectation of a fixed bounded positive local insertion in the free ferromagnetic model, and its logarithm has a strictly positive volume-uniform denominator bound. This gives (4) for the present finite list. Only after this limit do we apply the infinite-volume planar estimate (5) to each rectangle. A single finite box need not be reflection symmetric about all of the different rectangle planes; the planar theorem has already established their common bulk limits using its own symmetric exhaustions.

Combining (4), (5), (15), and (16) proves (1).

## Consequence and scope

Together with the [existing cycle-toggle lower bound](graphical-estimate.md), the result places the bare free energy of every finite closed cubic twist between a positive constant times its supported edge length and a constant times that length multiplied by \(\log^2(2+\ell)\). The upper bound is uniform over nonplanarity and intersections.

The extra logarithm compared with a planar loop comes from summing the rectangle cost over the dyadic levels. The proof does not establish that this logarithm is necessary. It also does not identify a linear counterterm, prove convergence after a subtraction, or give a non-Gaussian or conformal bulk scaling limit.

The later [fixed-surface theorem](structured-loop-bound.md) and [diagonal reflection theorem](diagonal-loop-bound.md) remove one logarithm for their stated geometric classes. The latter also yields [reflection-compatible rational polygons](reflection-polygon-bound.md), while [ordered digitization transport](digitization-transport.md) controls changes of microscopic path convention at an additive linear cost. The unrestricted bound above remains the general result.

## Review

Two independent geometry reviewers verified the three-rectangle identity, signed coordinate displacements, cancellation of backtracking, the weighted perimeter estimates, padding, telescoping across levels, and Euler decomposition. The research lead independently reproduced the same construction and constant. A separate interface audit checked the application of disorder composition, complete-flux gauge equivalence, and the order of the free-state limit. The composition theorem has its own proof and audit record. Details are summarized in [the accompanying message](../msg/nonplanar-loop-bound.md).
