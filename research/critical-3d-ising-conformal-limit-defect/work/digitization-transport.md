# Free-energy transport between ordered lattice digitizations

Research date: 2026-10-08. This note proves a quantitative change-of-digitization estimate for arbitrary oblique lattice paths. It does not require their loops to lie in coordinate planes or in a fixed surface complex.

Let \(x_0,\ldots,x_M=x_0\) and \(y_0,\ldots,y_M=y_0\) be two closed dual-lattice walks, where a step may be a nearest-neighbor step or a stay. Let \(\gamma_x,\gamma_y\) be their edge chains reduced modulo two, and define

\[
u_i=|x_{i+1}-x_i|_1\in\{0,1\},\qquad
v_i=|y_{i+1}-y_i|_1\in\{0,1\},\qquad
d_i=|x_i-y_i|_1.
\]

Put \(N_x=\sum_i u_i\) and \(N_y=\sum_i v_i\). These are moving-step counts with multiplicity, not necessarily the supported edge lengths after reduction. In the homogeneous critical model,

\[
\boxed{\quad
|F(\gamma_x)-F(\gamma_y)|
\le2\beta_c\sum_{i=0}^{M-1}
\left(d_{i+1}u_i+d_i v_i\right).
\quad}
\tag{1}
\]

In particular, if \(d_i\le D\) for all \(i\), then

\[
\boxed{\quad
|F(\gamma_x)-F(\gamma_y)|
\le2\beta_c D(N_x+N_y).
\quad}
\tag{2}
\]

The number of added stays does not enter this bound. Thus ordered digitizations which stay a bounded lattice distance apart and have \(O(\ell)\) moving steps differ by \(O(\ell)\) in actual bare free energy.

## A finite plaquette transport

Let \(C(a,b)\) be the coordinate-order \(xyz\) path from \(a\) to \(b\), viewed as a chain modulo two. The three-rectangle identity from [nonplanar-loop-bound.md](nonplanar-loop-bound.md) fills

\[
T(a,b,c)=C(a,b)\oplus C(b,c)\oplus C(a,c).
\]

Writing \(A=b-a\) and \(B=c-b\), the sum of the three rectangle areas is

\[
|A_zB_x|+|A_yB_x|+|A_zB_y|.
\tag{3}
\]

If \(A\) is a unit coordinate step or zero, (3) is at most \(|A|_1|B|_1\). The same bound holds if \(B\) is a unit coordinate step or zero. No restriction on the other displacement's direction is needed.

For each synchronized time step, the cell loop

\[
[x_i,x_{i+1}]
\oplus C(x_{i+1},y_{i+1})
\oplus[y_i,y_{i+1}]
\oplus C(x_i,y_i)
\tag{4}
\]

is the sum of

\[
T(x_i,x_{i+1},y_{i+1})
\quad\hbox{and}\quad
T(x_i,y_i,y_{i+1}).
\tag{5}
\]

The common path \(C(x_i,y_{i+1})\) cancels. In the first triangle the first displacement is the \(x\)-walk's step and the second has length \(d_{i+1}\). In the second triangle the first displacement has length \(d_i\) and the second is the \(y\)-walk's step. Their total plaquette area is therefore at most

\[
d_{i+1}u_i+d_i v_i.
\tag{6}
\]

Sum these finite plaquette chains over \(i\), reducing modulo two. Intermediate connector paths cancel in pairs. The final connector equals the initial connector because both walks close, so it cancels as well. Consequently there is a finite dual plaquette chain \(B\) with

\[
\partial B=\gamma_x\oplus\gamma_y,\qquad
|B|\le\sum_i(d_{i+1}u_i+d_i v_i).
\tag{7}
\]

Cancellation of overlapping plaquettes only improves the area bound.

## Passage to the disorder cost

A single dual plaquette flips one primal bond. Its finite-volume insertion is bounded below by \(e^{-2\beta_c}\), so its free energy is at most \(2\beta_c\). Apply [disorder composition](disorder-composition.md) to the plaquettes in \(B\), and then its reverse triangle inequality:

\[
|F(\gamma_x)-F(\gamma_y)|
\le F(\gamma_x\oplus\gamma_y)
=F(\partial B)
\le2\beta_c|B|.
\tag{8}
\]

All chains here are finite. The finite-box composition and gauge statements pass to the critical free state by the established local-insertion limit. Combining (7) and (8) proves (1) and (2).

The same right-hand side bounds the absolute logarithm of a finite sign-change ratio in any canonical background with \(|\kappa_e|\le\beta_c\), when its changed flux is \(\gamma_x\oplus\gamma_y\). This is the already proved background comparison applied to \(F(\partial B)\); no correlation positivity in the signed background is required.

## Periodic rational directions

Suppose two fixed finite step words \(w,w'\) have the same displacement. A closed chain formed by one translated copy of \(w\) and the reversed translated copy of \(w'\) has a finite plaquette filling of some area \(A(w,w')\). Fix one such filling once.

Replacing \(N\) consecutive periods \(w^N\) by \((w')^N\), with the same initial and final point, changes the surrounding closed loop by the boundary of at most \(N\) translated copies of that filling. Thus in any surrounding loop geometry,

\[
|\Delta F|\le2\beta_cN A(w,w').
\tag{9}
\]

This applies whether or not the two paths are coordinate-planar. It also follows from (2) by synchronizing one period at a time, adding stays, and using a distance bound depending only on the two fixed words.

For example, if \(u,u'\) have the same displacement and \(v,v'\) have the same displacement, the corresponding commutator loops built from \(u^N,v^N\) and \((u')^N,(v')^N\) satisfy

\[
|F(\gamma_N)-F(\gamma_N')|
\le4\beta_cN\,[A(u,u')+A(v,v')].
\tag{10}
\]

Each word occurs on two sides. Translated or reversed fillings have the same area.

These results transfer a proved absolute upper bound from one periodic digitization convention to another at an additive linear cost. They do not themselves improve the unrestricted \(O(\ell\log^2\ell)\) absolute bound. The ordered coupling in (1) is an explicit hypothesis: Hausdorff proximity of two supports alone does not provide it.

## Review

An independent geometric reviewer checked the two-triangle decomposition and sharpened the result to the moving-step form (2). A separate reviewer checked the cell orientations, connector cancellation, area estimate, and distinction between walk multiplicity and supported length. The review is recorded in [the oblique-loop message](../msg/oblique-loop-bound.md).
