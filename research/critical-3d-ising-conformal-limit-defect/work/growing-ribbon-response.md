# A growing-width response bound for rational ribbons

Research date: 2026-10-08. This note uses the normalized signed energy comparison on two actual opposite-edge deformations of a rational ribbon. It does not decompose the target loop into separately bounded planar patches.

For any fixed pair of nearest-neighbor words with linearly independent displacements, let \(F_{N,M}\) be the critical free energy of their \(N\)-by-\(M\) commutator loop. Then

\[
\boxed{\quad
|F_{N,M+2}-2F_{N,M+1}+F_{N,M}|
\le C\min\left\{
\frac{N}{M+1},\frac{N^2}{(M+1)^2}
\right\}.
\quad}
\tag{1}
\]

The constant depends on the two fixed words and the critical comparison constants, but not on \(N,M\). The family includes the genuinely generic direction \((1,2,3)\).

Combining this signed second-difference control with the established nonnegative global free-energy bound gives two further results:

* For any fixed bounded aspect-ratio range \(0<\rho_-\le M/N\le\rho_+<\infty\),
  \[
  \boxed{\quad
  |F_{N,M+1}-F_{N,M}|
  \le C_{\rho_-,\rho_+}\sqrt N\,\log(N+2).
  \quad}
  \tag{2}
  \]
* The strip tension \(\tau_M=\lim_{N\to\infty}F_{N,M}/N\) satisfies
  \[
  \boxed{\quad
  |\tau_{M+1}-\tau_M|
  \le C'\frac{\log(M+2)}{\sqrt{M+1}}
  \longrightarrow0.
  \quad}
  \tag{3}
  \]

Thus (2) improves the full-strength change by one width period from its elementary \(O(N)\) cost to a sublinear bound for growing generic loops. Equation (3) gives a quantitative vanishing of the width force: the change in free energy per longitudinal period under one additional \(w\)-step. No concavity, sign of the force, or continuously rotated lattice reflection is assumed.

## Actual loop family

Identify the dual lattice with \(\mathbb Z^3\) by translation. Fix finite nearest-neighbor words \(P,Q\) with nonzero, linearly independent displacements \(v,w\in\mathbb Z^3\). Let \(B\) be any finite dual plaquette chain whose boundary is the cell commutator

\[
\partial B=P\oplus(Q+v)\oplus(P+w)\oplus Q.
\tag{4}
\]

Such a finite filling exists in the full cubic complex; it can be constructed by the coordinate-path triangle identity. Define

\[
\Sigma_{N,M}
=\bigoplus_{i=0}^{N-1}\bigoplus_{j=0}^{M-1}
(B+iv+jw),
\qquad
\gamma_{N,M}=\partial\Sigma_{N,M},
\tag{5}
\]

and set \(F_{N,M}=F(\gamma_{N,M})\) in the prescribed homogeneous critical free state. Telescoping the cell boundaries gives the actual commutator loop

\[
\gamma_{N,M}=[P^N,Q^M].
\tag{6}
\]

Repeated faces and edges are reduced modulo two. The two paths may have microscopic turns or crossings. No assumption that the tiled sheet is embedded is required. For \(N=0\) or \(M=0\), the chain and its cost vanish.

The cost is independent of the chosen finite cell filling \(B\): replacing it by another filling changes (5) by a finite closed sheet, hence by a gauge transformation. The constants below may depend on the filling used to obtain an explicit bound.

Disorder composition and translation invariance give subadditivity in each side length. In particular

\[
\tau_M=\lim_{N\to\infty}\frac{F_{N,M}}N
=\inf_{N\ge1}\frac{F_{N,M}}N
\ge0
\tag{7}
\]

exists, with \(\tau_0=0\). The earlier periodic-packet theorem gives an \(O_M(\log N)\) remainder at fixed \(M\), but no such width-dependent remainder is used to prove (1).

The [general nonplanar bound](nonplanar-loop-bound.md) and the traversal length

\[
|\gamma_{N,M}|
\le2N|P|+2M|Q|
\]

provide a constant \(C_F<\infty\) such that

\[
0\le F_{N,M}
\le C_F(N+M)\log^2(2+N+M).
\tag{8}
\]

Taking \(N=M\) in (7) therefore gives

\[
0\le\tau_M\le C_\tau\log^2(M+2)
\tag{9}
\]

for a fixed \(C_\tau\); for example \(C_\tau=8C_F\) suffices.

## Two opposite row changes

Put

\[
R_N=\bigoplus_{i=0}^{N-1}(B+iv).
\]

Starting from \(\Sigma_{N,M}\), add the bottom row \(R_N-w\), the top row \(R_N+Mw\), or both. The four resulting sheets have costs

\[
F_{N,M},\qquad
F_{N,M+1},\qquad
F_{N,M+1},\qquad
F_{N,M+2}.
\tag{10}
\]

For the bottom addition and the double addition, translate the entire resulting sheet by \(w\) to identify these costs. These are equalities of finite physical fluxes and their partition ratios.

If \(B\) is empty, all statements are trivial. Otherwise let \(E_B\) be the primal bonds crossing its plaquettes, let \(b=|B|\), and let \(D\) be the \(\ell^\infty\) diameter of their endpoint set. Define

\[
c=\min_{\substack{s,t\in\mathbb R\\ |s|+|t|=1}}
\|sv+tw\|_\infty>0.
\tag{11}
\]

The positivity follows from linear independence and compactness. Thus

\[
\|rv+aw\|_\infty\ge c(|r|+a),
\qquad r\in\mathbb Z,\ a>0.
\tag{12}
\]

Put \(a=M+1\), and choose the fixed integer

\[
a_0=\max\left\{1,
\left\lceil\frac{2(D+1)}c\right\rceil\right\}.
\tag{13}
\]

If \(a\ge a_0\), the two row masks in (10) have disjoint primal supports. Indeed endpoints of bonds indexed by cells \(i,j\) in the opposite rows are at distance at least

\[
\|(j-i)v+aw\|_\infty-D
\ge\frac c2(|j-i|+a)\ge1.
\tag{14}
\]

The same estimate controls every pair in the unreduced row lists; cancellations within a row only remove terms.

## Admissible interpolation and curvature

Use the critical signed coupling field corresponding to \(\Sigma_{N,M}\) as the background. Flip the two disjoint row masks independently with parameters \(s,t\in[0,1]\). On a changed bond the coupling is \(\kappa_e(1-2s)\) or \(\kappa_e(1-2t)\), so every interpolating magnitude is at most \(\beta_c\). In particular this interpolation never implements two additive flips on the same bond.

The exact mixed logarithm of its four corners is

\[
-F_{N,M+2}-F_{N,M}+2F_{N,M+1}.
\tag{15}
\]

Integrate its mixed derivative and apply the [general signed energy product theorem](signed-energy-product.md). Each source coefficient has magnitude \(2\beta_c\). By (14) and the infrared bound, each crossing product is at most

\[
\frac{4K_{\rm IR}^2}
{c^2(|j-i|+a)^2}.
\]

There are two crossing products and at most \(b^2\) bond pairs per pair of cells. Therefore, with

\[
K_B=\frac{32\beta_c^2K_{\rm IR}^2b^2}{c^2},
\]

\[
\boxed{\quad
|F_{N,M+2}-2F_{N,M+1}+F_{N,M}|
\le K_B
\sum_{r=-N+1}^{N-1}
\frac{N-|r|}{(a+|r|)^2},
\qquad a\ge a_0.
\quad}
\tag{16}
\]

All interpolation statements are proved first in a common finite free box containing the fixed sheets. The critical covariance comparison is uniform in that box and in the signed background. Taking the finite-insertion free-state limit proves (16); no reflection of the oblique ribbon is used.

The elementary summation bounds are

\[
\sum_{r=-N+1}^{N-1}
\frac{N-|r|}{(a+|r|)^2}
\le
\min\left\{\frac{N^2}{a^2},\frac{3N}{a}\right\}.
\tag{17}
\]

For the first, bound every denominator below by \(a^2\) and use the \(N^2\) pairs. For the second, use

\[
\sum_{r\in\mathbb Z}(a+|r|)^{-2}
\le a^{-2}+2/a\le3/a.
\]

The finitely many smaller widths can be included without an invalid overlapping-source interpolation. Finite energy gives

\[
0\le F_{N,M}\le2\beta_c bNM,
\]

and hence the absolute second difference is at most \(8\beta_cbNa\). For \(a<a_0\), this is bounded by

\[
8\beta_cb a_0^3
\min\{N/a,N^2/a^2\}.
\]

Combining this with (16)–(17) proves (1), for example with

\[
C=3K_B+8\beta_cb a_0^3.
\tag{18}
\]

The constants are not optimized. Their independence of the growing side lengths is the relevant point.

## Strip force

Divide (1) by \(N\) and let \(N\to\infty\), with \(M\) fixed. The limits in (7) exist at all three widths. This gives the genuine width-response bound

\[
\boxed{\quad
|\tau_{M+2}-2\tau_{M+1}+\tau_M|
\le\frac C{M+1}.
\quad}
\tag{19}
\]

No covariance sign or width concavity has been used.

Here is the elementary discrete estimate needed to extract a first difference. Let \(f(m)\ge0\), suppose

\[
f(m)\le A\log^2(m+2),\qquad
|\Delta^2f(m)|\le C/(m+1).
\]

For every integer \(h\ge1\),

\[
\left|
f(m+h)-f(m)-h\Delta f(m)
\right|
\le\frac{C h(h-1)}{2(m+1)}.
\tag{20}
\]

This follows by summing the differences of consecutive slopes. Since \(f\ge0\),

\[
|\Delta f(m)|
\le\frac{\max\{f(m),f(m+h)\}}h
+\frac{C(h-1)}{2(m+1)}.
\tag{21}
\]

Choose \(h=\lceil\sqrt{m+1}\log(m+2)\rceil\). One has \(h\le m+2\), so \(\log(m+h+2)\le2\log(m+2)\). Thus

\[
|\Delta f(m)|
\le(4A+C/2)
\frac{\log(m+2)}{\sqrt{m+1}}.
\tag{22}
\]

Applying this to (9) and (19) proves (3). In particular the width force tends to zero, although this upper bound is not summable and does not prove convergence or boundedness of \(\tau_M\).

As a consequence, width changes \(h_M=o(\sqrt M/\log M)\) satisfy \(\tau_{M+h_M}-\tau_M\to0\), when the indices remain nonnegative. This is an estimate on the actual strip pressure, rather than a consequence of a proposed continuum operator.

## A full-strength width change of a growing loop

Fix \(0<\rho_-\le M/N\le\rho_+<\infty\). Use (20)–(21) for \(f(m)=F_{N,m}\) at \(m=M\). In the forward window,

\[
|\Delta^2f(m)|\le C\,N/(m+1)\le C/\rho_-.
\]

Take \(h=\lceil\sqrt N\log(N+2)\rceil\), which is at most \(2N\). Equation (8) bounds both \(F_{N,M}\) and \(F_{N,M+h}\) by

\[
C_{\rho_+}N\log^2(N+2).
\]

The discrete Taylor estimate consequently gives

\[
|F_{N,M+1}-F_{N,M}|
\le
\left(C_{\rho_+}+\frac{C}{2\rho_-}\right)
\sqrt N\log(N+2).
\]

This is (2). Adding one whole width row changes \(O(N)\) bonds at their full critical magnitude; the improved bound comes from the normalized interaction of opposite rows and the known overall free-energy scale.

## Interpretation and scope

For \(P=XY^2Z^3\) and \(Q=Z\), (1)–(3) apply directly to the previously studied generic family \([(XY^2Z^3)^N,Z^M]\). More generally they apply to every fixed pair of rational directions with nonzero cross product and any fixed word realization. Microscopic overlap of the chosen cell filling is harmless; only the two distant row masks must be disjoint for the covariance interpolation, and this was proved rather than assumed.

The first-width difference is an actual finite deformation ratio. The second-width difference cancels any contribution affine in the two side lengths. It remains a lattice estimate, not a displacement Ward identity: the bounds do not establish the continuum normalization, a limiting shape derivative, or an \(O(\log M)\) upper bound on \(\tau_M\).

In particular, the general absolute \(O(\ell\log^2\ell)\) loop bound is unchanged. The new conclusions are the uniform growing-width curvature bound, the sublinear full-row deformation cost at bounded aspect ratio, and the vanishing strip force. They use joint signed response information that is discarded by the patch-composition method whose cost obstruction was proved earlier.

## Review

The subsequent [rational-line pressure theorem](../msg/ribbon-mixed-response.md) identifies an isolated-line pressure behind the width force. It proves logarithmic finite-segment translation cost for every rational periodic line and convergence of microscopic word changes to a transverse-direction-independent line counterterm. Its exact adjacent-row/column response retains overlapping-mask contact and the missing corner cell. These are additional physical pressure and gauge inputs; the companion scalar example shows why the present Hessian bounds alone cannot improve the absolute tension to \(O(\log M)\).

The later [uniform transverse comparison](../msg/ribbon-width-comparison.md) treats every integer displacement and both growing boundary offsets. Its actual mixed response is at most \(C_P|u|_1|z|_1/(1+\delta_v(d))\), with an explicit separation condition. The resulting pressure changes by at most \(C_P|a|_1\log(2+\delta_v(d))/\sqrt{1+\delta_v(d)}\) for \(|a|_1\le\delta_v(d)/2\). A balanced-connector comparison also preserves the critical boundary modulus uniformly in direction. These statements concern the longitudinal pressure after its limit; they do not assert a uniform finite-length remainder for growing widths or improve the absolute logarithm-squared bound.

The full proof and constants passed an [independent written review](../msg/growing-ribbon-response-review.md), including the physical four-corner identity, every-width constant, pressure limit, discrete Taylor estimate, and bounded-aspect-ratio consequence. The [handoff](../msg/growing-ribbon-response.md) records the result and its scope. The analytic input is the separately audited signed energy product theorem; no new rotation, positivity, or regularity assumption is introduced here.

The later [neutral ribbon array theorem](../msg/ribbon-neutral-array.md) uses the same joint comparison to construct a finite binding pressure for infinitely many sufficiently separated line pairs after subtracting their individual tensions. Its summable pair kernel gives exhaustion independence, commuting renormalized length and array limits, and finite-cluster insertion costs in the canonical infinite signed background. It supplies a many-defect interaction estimate while leaving the absolute single-ribbon tension unchanged.
