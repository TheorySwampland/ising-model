# A conformal defect at a shifted cut

Written 2026-09-29. Complete independent written reviews passed. The rotation bootstrap relies on exact norm preservation for endpoint clusters at two different cuts. Imaginary special conformal flow does not preserve that identity. Already one endpoint has an explicit residual norm factor at a shifted cut. For two endpoints there are admissible complex configurations whose reflected norm tuple is not the common complex-Möbius image of any real Euclidean four-point configuration.

These statements obstruct a proposed identification of endpoint norms. They do not disprove conformal covariance or rule out estimates obtained from a larger analytic domain.

## Convention and primary weight

Use the coordinate-time OS space, cluster vector \(V(z)\), and polarized Gram identity from [the higher rotation bootstrap](higher-rotation-bootstrap.md). Let \(\nu=(1,0,0)\), let \(\vartheta\) reflect that coordinate, and assume the known Riesz covariance

\[
C(x)=A|x|^{-p},\qquad p=2\Delta,\qquad 1<p<2.
\tag{1}
\]

The imaginary special conformal map is

\[
g_\tau(x)=k_{i\tau\nu}(x)
=\frac{x-i\tau\nu|x|^2}{D_x(\tau)},
\qquad
D_x(\tau)=1-\tau^2|x|^2-2i\tau x^0.
\tag{2}
\]

Its complex bilinear distance identity is

\[
(g_\tau(x)-g_\tau(y))^2
=\frac{(x-y)^2}{D_x(\tau)D_y(\tau)}.
\tag{3}
\]

The primary weight for the transformed insertion is \(D_x(\tau)^{-\Delta}\), in the convention of the problem. For small real \(\tau\), define this power by the analytic logarithm starting with \(\log D_x(0)=0\). Every denominator for a positive-time real point is nonzero on the real \(\tau\)-axis. Norm calculations use \(|D_x^{-\Delta}|^2=|D_x|^{-p}\), so they have no phase ambiguity.

For the origin cut, the identity \(\vartheta\overline{g_\tau(x)}=g_\tau(\vartheta x)\) supplies the expected reflected tuple. The issue below is the cut at \(a\nu\), \(a>0\). Its image is \(c_\tau=g_\tau(a\nu)\), and the endpoint coordinates relative to that image are

\[
z_j=g_\tau(x_j)-c_\tau.
\tag{4}
\]

The OS norm uses \((\vartheta\overline z_k,\ldots,\vartheta\overline z_1,z_1,\ldots,z_k)\). It does not replace the affine reflection in this formula by reflection in the image of the original cut.

## One endpoint

Take \(x=t\nu\) with \(t>a>0\). On the axis,

\[
g_\tau(t\nu)=\frac{t}{1-i\tau t}\nu,
\qquad
\Re z^0
=\frac{(t-a)(1-\tau^2at)}
{(1+\tau^2t^2)(1+\tau^2a^2)}.
\tag{5}
\]

Thus \(z\) lies in the positive round tube when \(\tau^2at<1\). The cluster Gram identity and (1) give \(\|V(z)\|^2=A(2\Re z^0)^{-p}\). Since \(D_{t\nu}=(1-i\tau t)^2\), inclusion of the primary weight yields the exact identity

\[
\boxed{\quad
\left\|D_{t\nu}(\tau)^{-\Delta}
V\bigl(g_\tau(t\nu)-g_\tau(a\nu)\bigr)\right\|^2
=
A[2(t-a)]^{-p}
\left(\frac{1+\tau^2a^2}{1-\tau^2at}\right)^p .
\quad}
\tag{6}
\]

For \(a=0\), the factor in parentheses is one. For \(a>0\), it depends on the endpoint \(t\), and therefore cannot be removed for all endpoints by a scalar normalization depending only on the cut and \(\tau\). It diverges as \(\tau^2at\uparrow1\).

This failure uses only the already conformal two-point function. It is not caused by unknown higher correlations. Translating to the image of a cut does not commute with the nonlinear flow in the way used by the rotation proof.

## Two endpoints with no real representative

There is a stronger obstruction to identifying the reflected norm tuple through an arbitrary common complex Möbius map. Work in the first two coordinates of \(\mathbb R^3\), and choose

\[
a=1,\qquad
x_1=(2,0,0),\qquad x_2=(3,1,0),
\qquad q=\tau.
\tag{7}
\]

Set \(z_j=g_q(x_j)-g_q(\nu)\), and \(r_j=\vartheta\overline z_j\). The coordinates, obtained directly from (2), are

\[
\begin{aligned}
z_1^0&=\frac1{(1-2iq)(1-iq)},&
z_1^\perp&=0,\\
z_2^0&=\frac{2-7iq}
{(1-iq)(1-10q^2-6iq)},&
z_2^1&=\frac1{1-10q^2-6iq},\qquad z_2^2=0.
\end{aligned}
\tag{8}
\]

At \(q=0\), the first margin and the consecutive margin of \((z_1,z_2)\) are both one. By continuity, the cluster vector and its reflected four-point norm tuple remain in their strict ordered round tubes for all sufficiently small real \(|q|\). The obstruction below therefore occurs before loss of the available analytic domain.

Write \(d(v,w)=(v-w)^2\), using the complex bilinear square, and form the conformal invariants

\[
U=\frac{d(z_1,z_2)d(r_1,r_2)}
{d(z_1,r_1)d(z_2,r_2)},
\qquad
W=\frac{d(z_1,r_2)d(z_2,r_1)}
{d(z_1,r_1)d(z_2,r_2)}.
\tag{9}
\]

Here \(r_1,r_2,z_1,z_2\) are distinct. For sufficiently small \(q\), all the denominators in (8)–(9) are nonzero. Set

\[
F(q)=4(2q^2-1)^2
(7q^2-2q-2)(7q^2+2q-2).
\tag{10}
\]

Substitution of (8) into (9) gives the exact rational expressions

\[
\begin{aligned}
U(q)&=\frac{(1+q^2)^4}{F(q)},\\
W(q)&=
\frac{(29q^4-20q^2+5)^2-(8q^3-4q)^2}{F(q)}.
\end{aligned}
\tag{11}
\]

In particular \(U(0)=1/16\) and \(W(0)=25/16\). Their Euclidean discriminant is

\[
\begin{aligned}
\mathcal E(q)
&=(1-U(q)-W(q))^2-4U(q)W(q)\\
&=
\frac{4q^2(1+q^2)^4}
{(2q^2-1)^2(7q^2-2q-2)^2(7q^2+2q-2)^2}
>0
\end{aligned}
\tag{12}
\]

for every sufficiently small nonzero real \(q\).

For comparison, every real Euclidean four-point configuration has \(\mathcal E\le0\). To see this without a classification theorem, use a real inversion, translation, dilation, and rotation to put the third point at infinity, the second at zero, and the fourth at a unit vector \(e\). If the first point becomes \(v\), the two invariants in the convention (9) are \(U=|v|^2\), \(W=|v-e|^2\), and

\[
(1-U-W)^2-4UW
=(1+U-W)^2-4U
=-4|v-(v\cdot e)e|^2\le0.
\tag{13}
\]

The conclusion includes configurations with one point already at infinity by the same limiting invariants.

A common nonsingular complex Möbius transformation preserves \(U,W\): its multiplicative distance factors cancel in each quotient. Equations (12)–(13) therefore prove that the reflected norm tuple \((z_1,z_2,r_1,r_2)\) cannot be mapped to any real Euclidean four-point configuration by such a transformation. This rules out a real representative even when it is allowed to differ from the originally reflected points.

As a fully rational interior witness, take \(q=1/10\). Then

\[
\begin{aligned}
z_1&=\left(\frac{1225+375i}{1313},0,0\right),\\
z_2&=\left(
\frac{7210}{3939}+\frac{880i}{1313},
\frac{10}{13}+\frac{20i}{39},0\right).
\end{aligned}
\tag{14}
\]

The margins are \(\mathfrak m(z_1)=1225/1313>0\) and \(\mathfrak m(z_2-z_1)=5/13>0\). The invariants and discriminant are

\[
U=\frac{104060401}{1415591184},
\qquad
W=\frac{763806147}{471863728},
\qquad
\mathcal E=\frac{10406040100}{3260194971201}>0.
\tag{15}
\]

All these identities follow from bilinear squared distances of the explicit coordinates (14); no numerical approximation is used.

## Meaning for the conformal route

The primary weights multiply the norm by a scalar, but do not alter its point configuration or the invariants (9). Changing a branch of those weights cannot make the positive discriminant into that of a real configuration. The obstruction therefore persists even if lower-order real conformal covariance is available.

For this proposed transport, the remaining object is the lower correlation at the complex reflected tuple itself. Real conformal covariance may constrain its analytic continuation, but does not identify that value with a real reflected-cluster norm through a common Möbius transformation. Estimates or continuation that control this complex configuration would be additional input.

This is distinct from [the global imaginary-SCT tube obstruction](higher-rotation-bootstrap.md#conformal-flow-limitation). Here the tuple is strictly inside the existing tube; the failure is its proposed identification with a real conformal configuration. Neither result is a counterexample to conformal invariance of the Ising limit. No spherical reflection positivity, stress tensor, or scale-to-conformal theorem has been assumed.

## Review

An independent geometry reviewer and the research lead read and passed the complete note. They checked the primary-weight convention and branch, the residual norm factor, the cross-ratio labels and real Euclidean discriminant, all rational formulas, the strict-tube witness, and the distinction between failure of this transport and failure of conformal covariance. Independent exact rational evaluation and a symbolic calculation from the raw coordinates agree with (11)–(15). No spherical reflection positivity or further conformal conclusion is asserted.
