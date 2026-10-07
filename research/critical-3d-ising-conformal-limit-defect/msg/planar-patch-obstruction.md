# A projection obstruction to the planar-patch route

Research date: 2026-10-08. This is a geometry result about decomposing a lattice defect cycle into the boundaries of the coordinate-planar and canonical 45° staircase patches for which a one-logarithm free-energy estimate is available. It is not a lower bound on the actual Ising defect free energy.

The result rules out the proposed mechanism of extending to all rational polygons through a decomposition whose total patch perimeter is linear in the polygon scale. It also rules out obtaining a one-logarithm estimate for the example below by summing the presently available patch prices, even if their area dependence is retained.

## Statement

Put

\[
v=(1,2,3),\qquad u=(2,-1,0),\qquad v\cdot u=0.
\]

Let \(\gamma_N\) be a fixed-word lattice digitization of the parallelogram with vertices

\[
0,\quad Nv,\quad Nv+Nu,\quad Nu.
\]

More precisely, fix nearest-neighbor words \(W_v,W_u\) with displacements \(v,u\), and traverse

\[
W_v^N\,W_u^N\,(W_v^{-1})^N\,(W_u^{-1})^N,
\]

interpreting its reduced edge chain over \(\mathbb F_2\). An explicit choice is

\[
W_v=(e_1,e_2,e_2,e_3,e_3,e_3),\qquad
W_u=(e_1,e_1,-e_2).
\]

This choice has traversal length \(18N\) and reduced support length comparable to \(N\). Translating the construction to the dual lattice changes nothing.

An **allowed patch** is a finite plaquette patch in a coordinate plane or in a canonical unit staircase surface parallel to a plane with normal \(e_i\pm e_j\), with arbitrary lattice translation and cubic symmetry. In the latter case a whole index square consists of the usual two perpendicular plaquettes. The argument also permits finite subpatches made of individual plaquettes of that surface. Write \(A(S)\) for plaquette area and \(P(S)\) for the entire boundary length of the reduced patch, including every component and hole.

There are constants \(c>0\) and \(N_0\), depending on the fixed words and the finite family of allowed surface orientations, such that every finite decomposition

\[
\gamma_N=\bigoplus_{j=1}^{M}\partial S_j,
\qquad N\ge N_0,
\tag{1}
\]

into nonempty allowed patches satisfies

\[
\boxed{\quad \sum_j P(S_j)\ge cN\log N.\quad}
\tag{2}
\]

It also satisfies the stronger price obstruction

\[
\boxed{\quad
\sum_j P(S_j)
\left[1+\log\left(1+\frac{A(S_j)}{P(S_j)}\right)\right]
\ge cN(\log N)^2.
\quad}
\tag{3}
\]

Neither the number of patches nor their translations, sizes, overlap, connectedness, or topology are restricted. Constants do not depend on the chosen decomposition.

## Weighted perimeter estimate

Let \(\Omega\subset\mathbb R^2\) be a bounded polygonal domain, possibly disconnected and with holes, with area \(a\) and full perimeter \(p>0\). Define

\[
h_1(r)=\frac1{1+r},\qquad
h_2(r)=\frac{1+\log(1+r)}{1+r}.
\]

Then

\[
\int_\Omega h_1(|z|)\,dz\le p,
\qquad
\int_\Omega h_2(|z|)\,dz
\le 2p\left[1+\log\left(1+\frac ap\right)\right].
\tag{4}
\]

For the first inequality use the globally bounded Lipschitz vector field

\[
V(z)=\frac{z}{1+|z|},\qquad |V|\le1,
\]

whose almost-everywhere divergence is

\[
\operatorname{div}V(z)
=\frac{2+|z|}{(1+|z|)^2}
\ge h_1(|z|).
\]

The divergence theorem gives the first inequality in (4), including the correctly oriented boundary of every hole.

For the second inequality put \(R=a/p\). On \(|z|\le R\),

\[
h_2(|z|)\le[1+\log(1+R)]h_1(|z|).
\]

On \(|z|>R\), use that \(h_2\) is decreasing and

\[
a h_2(R)
=\frac a{1+a/p}\,[1+\log(1+a/p)]
\le p[1+\log(1+a/p)].
\]

Adding the two regions proves (4).

## Projection map

Let \(\widehat v=v/|v|\), and decompose

\[
x=t(x)\widehat v+z(x),\qquad z(x)\in v^\perp,
\qquad r(x)=|z(x)|.
\]

For \(q=1,2\), define the globally Lipschitz maps

\[
\Phi_q(x)=\bigl(t(x),[\log(1+r(x))]^q\bigr)
\in\mathbb R^2.
\tag{5}
\]

For \(q=2\), the radial derivative is \(2\log(1+r)/(1+r)\le2/e\). The possible lack of differentiability of \(r\) on the axis causes no problem: all subsequent Jacobians and the area formula are for Lipschitz maps and hold almost everywhere.

Every allowed supporting plane is transverse to the \(v\)-axis. Its unit normal belongs, up to sign, to

\[
\{e_i\}\cup\{(e_i\pm e_j)/\sqrt2:i<j\},
\]

and has nonzero scalar product with \(v\). For this particular \(v\), the absolute scalar product with \(\widehat v\) is at least \(1/\sqrt{28}\). Consequently orthogonal projection of the supporting plane onto \(v^\perp\) is uniformly invertible across the finite family of orientations.

A flat patch can therefore be parametrized on a domain \(\Omega\subset v^\perp\) as

\[
X(z)=z+(b+\ell\cdot z)\widehat v.
\]

Its parameter area and perimeter satisfy

\[
|\Omega|\asymp A(S),\qquad
P(\Omega)\asymp P(S),
\tag{6}
\]

uniformly in the translation and patch.

For an actual staircase, first flatten its canonical staircase parametrization onto its supporting flat plane, and only then project that flat plane onto \(v^\perp\). In these parameter coordinates the actual surface has the form

\[
X(z)=z+(b+\ell\cdot z)\widehat v+\delta(z),
\qquad
\|\delta\|_\infty+\operatorname{Lip}(\delta)\le C.
\tag{7}
\]

The flattening is globally piecewise affine and bi-Lipschitz, so (6) remains true. For example, the staircase in the \(xy\)-plane replaces \((s,s)\) by the two consecutive coordinate segments joining \((k,k)\) to \((k+1,k+1)\) for \(s\in[k,k+1]\), while its third coordinate is unchanged. Its difference from the affine map is bounded and periodic, and its derivatives are uniformly bounded. Cubic symmetry preserves these facts.

**The actual orthogonal projection of a staircase need not be injective.** Equation (7) uses the projected supporting plane as the parameter domain, so no such injectivity is assumed or required.

The functions \(h_q\) change by at most a fixed multiplicative factor when their argument changes by a bounded amount. The bounded displacement and derivative in (7) therefore give

\[
J_2(\Phi_q\circ X)(z)\le C h_q(|z|)
\quad\text{for almost every }z\in\Omega.
\tag{8}
\]

This follows directly by bounding the derivative of the first coordinate in (5), and then the derivative of its radial second coordinate. In the flat case one may take \(\delta=0\).

Applying (4), (6), and (8) shows that every allowed patch satisfies

\[
\int_\Omega J_2(\Phi_1\circ X)
\le CP(S),
\tag{9}
\]

and

\[
\int_\Omega J_2(\Phi_2\circ X)
\le CP(S)
\left[1+\log\left(1+\frac{A(S)}{P(S)}\right)\right].
\tag{10}
\]

The left sides count projected area with absolute multiplicity. They are valid upper bounds even when the actual surface projection folds or overlaps itself. Fixed multiplicative changes inside the logarithm resulting from (6) are absorbed in the constant because of the leading \(1\).

## Mod-two filling and winding

The following elementary consequence of degree and the area formula avoids assigning compatible integer orientations to the patches.

Suppose a finite collection of compact Lipschitz surface patches has total boundary \(C\) over \(\mathbb F_2\), and let \(\Phi\) be a Lipschitz map into \(\mathbb R^2\). At almost every target point, count the preimages in each parameter patch modulo two. The sum of these parity functions has boundary \(\Phi_\#C\). It vanishes in the unbounded component and hence agrees with the mod-two winding function of \(\Phi_\#C\).

Equivalently, Lipschitz pushforward commutes with boundary, and a compactly supported top-dimensional chain over \(\mathbb F_2\) in \(\mathbb R^2\) is determined by its boundary: the difference of two fillings has boundary zero, hence constant multiplicity, which compact support forces to be zero.

Thus, if \(\Phi_\#C\) has odd winding on a measurable set \(B\), the total absolute preimage count is at least one almost everywhere on \(B\). The area formula gives

\[
|B|\le
\sum_j\int_{\Omega_j}J_2(\Phi\circ X_j).
\tag{11}
\]

This argument permits overlap, self-intersection, arbitrary numbers of patches, and cancellations over \(\mathbb F_2\). An oriented real-valued line integral alone would not justify this step; the parity argument is essential.

## The generic parallelogram

The exact parallelogram maps under \(\Phi_q\) to the boundary of the rectangle

\[
\mathcal R_{N,q}
=[0,N\sqrt{14}]
\times[0,\log^q(1+N\sqrt5)].
\tag{12}
\]

Indeed its first long side is on the \(v\)-axis, its opposite side has constant distance \(N|u|\) from that axis, and its two \(u\)-sides have constant \(t\), because \(u\perp v\).

Fixed-word digitization admits a pointwise homotopy to the exact sides with a displacement bounded independently of \(N\): compare each repeated finite word with the straight segment having the same endpoints. Since \(\Phi_q\) is globally Lipschitz, the projected homotopy stays in a fixed-width neighborhood of \(\partial\mathcal R_{N,q}\). It follows by homotopy invariance of winding that \(\Phi_{q\#}\gamma_N\) has odd mod-two winding on an inner rectangle obtained by removing a constant-width boundary strip from (12).

For sufficiently large \(N\), that inner rectangle has area at least

\[
cN(\log N)^q.
\tag{13}
\]

Repeated edges, local backtracking, or self-crossings in the fixed words do not affect this statement. The homotopy stays outside the inner rectangle, and all winding statements are modulo two.

Apply (11) to (1), first with \(\Phi_1\) and (9), and then with \(\Phi_2\) and (10). Equation (13) yields (2) and (3).

## Consequence and scope

The current coordinate-planar price and oblique staircase price are, up to constants independent of the patch, of the form

\[
P\,[1+\log(1+A/P)].
\]

In the staircase estimate, index area and perimeter differ from physical area and perimeter only by fixed factors. Therefore (3) says that summing these prices after disorder subadditivity cannot produce an \(O(N\log N)\) certificate for this fixed generic polygon. Equation (2) already excludes the more specific proposal of obtaining total patch perimeter \(O(N)\).

The simple finite-energy alternative does not bypass the same price obstruction. The maps \(\Phi_q\) are globally Lipschitz, so each left side of (9) or (10) is also at most \(CA(S)\). In particular, (3) remains valid with the summand replaced, up to constants, by

\[
\min\left\{A(S),\;P(S)[1+\log(1+A(S)/P(S))]\right\}.
\]

This is an obstruction to this decomposition-and-pricing mechanism. It does not show that the actual defect free energy is of order \(N(\log N)^2\), refute an \(O(N\log N)\) Ising bound, or rule out a new nonplanar estimate, cancellation between responses, a stronger planar estimate, or an argument that retains joint information instead of summing positive patch prices. It supplies an explicit bounded-scope reason to change the mechanism for directions such as \((1,2,3)\).

## Review

The agent `graphical_estimate/cycle_review/projection_obstruction` independently audited transversality, the weighted perimeter estimate, the staircase flattening, Lipschitz pushforward over \(\mathbb F_2\), uniqueness of the compact planar filling, and fixed-word winding stability. The audit found no mathematical flaw under the stated assumptions and specifically confirmed that actual staircase projection injectivity must not be assumed. The parent agent additionally reported that its `ginibre_product` reviewer independently approved the radial estimates, actual staircase flattening, parity-degree and area-formula argument, and fixed-word homotopy. No historical novelty claim is made.
