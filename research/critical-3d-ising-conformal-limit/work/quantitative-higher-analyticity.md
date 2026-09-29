# Quantitative higher-point analyticity and a joint-cut obstruction

Written 2026-09-29. Full written independent reviews passed. The [finite-mirror analyticity theorem](higher-point-analyticity.md) has a quantitative strengthening: every separated configuration has a holomorphic neighborhood whose radius is a fixed multiple of its smallest pair distance. The constants depend on the number of insertions, not their diameter or projection gaps. This controls collision derivatives and angular Fourier decay. An explicit example then shows why the separate matrix Laplace estimates do not supply the global joint continuation needed to eliminate spin four.

## Quantitative statement

Use exactly the hypotheses of the earlier theorem: stationary tempered moments, spin-flip symmetry, the Ising pairing bound, full polynomial reflection positivity for the coordinate and diagonal mirrors, and covariance

\[
C=c\delta_0+C_0(x)\,dx,\qquad
M(r)=\sup_{|x|\ge r}C_0(x)<\infty,
\tag{1}
\]

where \(c\ge0\) and \(C_0\ge0\) is continuous away from zero. For every even \(m\ge2\), there are constants \(c_m>0\), \(B_m<\infty\), depending only on \(m\), such that the following holds. At a real configuration \(p=(x_1,\ldots,x_m)\) put

\[
d=d(p)=\min_{a\ne b}|x_a-x_b|>0.
\tag{2}
\]

The analytic representative of \(S_m\) has a holomorphic extension to the Euclidean complex ball in \(\mathbb C^{3m}\)

\[
B_{\mathbb C^{3m}}(p,c_md),
\qquad
|S_m(z)|\le B_m M(c_md)^{m/2}.
\tag{3}
\]

After reducing \(c_m\) and increasing \(B_m\), the same assertion holds for the truncated moment \(S_m^{\mathrm T}\). Cauchy's formula gives

\[
|\partial^\alpha S_m(p)|
\le B_m M(c_md)^{m/2}\alpha!
\left(\frac{\sqrt{3m}}{c_md}\right)^{|\alpha|}.
\tag{4}
\]

For example, under \(C_0(x)\le A|x|^{-2\Delta}\),

\[
|\partial^\alpha S_m(p)|
\le B_{m,A,\Delta}d^{-m\Delta}\alpha!
\left(\frac{B_m}{d}\right)^{|\alpha|}.
\tag{5}
\]

These are bounds on limiting correlation functions. They do not assume full rotations or pointwise convergence of lattice correlations. A covariance contact term remains allowed.

## Uniform partial continuation

Here is the quantitative version of the partial-germ step in the earlier proof. Let \(D=3m\). The possible strict-cut vectors belong to the finite list

\[
\{\mathbf1_R\otimes n:
\varnothing\ne R\subsetneq\{1,\ldots,m\},\ n\in\mathcal N\},
\tag{6}
\]

where \(\mathcal N\) is the coordinate and diagonal normal set. Include the three common coordinate translations. There is a finite \(L_m\ge1\) bounding both the operator norm and the inverse on the range of every linearly independent column matrix chosen from this list. This follows from finiteness, not from a condition on the point locations.

Suppose some such cuts have gap at least \(t>0\), all pair distances are at least \(t\), and their span together with common translations is \(V\). Choose a basis of actual selected vectors, represented by a matrix \(B\), and an orthonormal complement \(W\). Write real configurations as \(p+Bu+y\), with \(y\in W\).

Take coordinate halfwidth \(h=t/(128L_mD)\). For \(|u_j|,|y_j|\le h\), the physical displacement is less than \(t/64\). All selected gaps and pair distances therefore remain at least \(t/2\). The strict-cut matrix representation in [the earlier proof](higher-point-analyticity.md#one-strict-cut) gives a bounded separate continuation in a Bernstein ellipse of parameter two for every \(u\)-coordinate, uniformly in the other real coordinates and in sufficiently small point-mollifier radius. Its bound is

\[
P_mM(t/8)^{m/2},
\tag{7}
\]

for a constant \(P_m\). Common translations leave the function constant. The tensor Chebyshev coefficient estimate is

\[
|a_\nu|\le 2^D P_mM(t/8)^{m/2}2^{-|\nu|/D}.
\tag{8}
\]

Consequently the series is uniformly bounded on the product ellipse with parameter \(2^{1/(2D)}\). That ellipse contains a complex coordinate ball with radius proportional to \(h\). The bound on the inverse of \(B\) then gives constants \(a_m>0\), \(K_m<\infty\), such that the partial germ is holomorphic on

\[
B_{V_{\mathbb C}}(0,a_mt),
\quad y\in[-a_mt,a_mt]^{\dim W},
\qquad |F_\varepsilon|\le K_mM(t/8)^{m/2}.
\tag{9}
\]

Shrink \(a_m\) if necessary so that \(a_m\le1/32\). The statement also covers \(V=\mathbb R^{3m}\), when there is no complementary parameter. All constants depend only on \(m\).

## A uniformly transverse cut span

At \(p\), retain every strict mirror cut whose gap is at least

\[
\sigma_md,\qquad
\sigma_m=\frac1{\sqrt6(m-1)}.
\tag{10}
\]

Let \(V\) be the span of those cut vectors and common translations. For every pair \(a\ne b\) and coordinate \(i\), define the linear functional

\[
\ell_{ab,i}(z)=e_i\cdot(z_a-z_b).
\]

Its gradient restricted to \(V\) has the uniform lower bound

\[
\|P_V\nabla\ell_{ab,i}\|\ge\kappa_m,
\qquad \kappa_m=\frac1{\sqrt{2m}}.
\tag{11}
\]

To prove this, write \(u=x_a-x_b\), and choose \(j\) with \(|u_j|\ge|u|/\sqrt3\). If \(j=i\), use \(n=e_i\). Otherwise choose \(n=(e_i\pm e_j)/\sqrt2\), with the sign maximizing \(|u_i\pm u_j|\). In both cases,

\[
|n\cdot u|\ge |u|/\sqrt6\ge d/\sqrt6,
\qquad |e_i\cdot n|\ge1/\sqrt2.
\tag{12}
\]

There are at most \(m-1\) consecutive projection gaps between the two points. At least one has length at least \(\sigma_md\) and defines a retained cut separating them. Its vector \(v\) obeys

\[
|\ell_{ab,i}(v)|\ge1/\sqrt2,
\qquad \|v\|\le\sqrt m.
\]

Since \(v\in V\), this proves (11). The argument applies to every coordinate-pair functional, regardless of its value at \(p\).

## A nearby generic point with uniform gaps

Apply (9) with \(t=\sigma_md\), and set \(R_0=a_m\sigma_md\). Let \(r=\dim V\), let \(\omega_r\) be the volume of its unit Euclidean ball, and put

\[
J_m=\max_{1\le r\le D}\frac{2\omega_{r-1}}{\omega_r},
\qquad K=3\binom m2.
\]

In a \(V\)-ball of radius \(R_0/16\), the affine slab
\(\{|\ell_{ab,i}(p+s)|<g\}\) occupies at most the fraction

\[
\frac{J_mg}{\kappa_m(R_0/16)}.
\tag{13}
\]

Indeed, its thickness is at most \(2g/\kappa_m\), and every cross-section of the ball has volume at most \(\omega_{r-1}(R_0/16)^{r-1}\). This bound is independent of the affine offset \(\ell_{ab,i}(p)\).

Choose

\[
g=\frac{\kappa_mR_0}{32KJ_m}.
\tag{14}
\]

The union of the \(K\) slabs occupies at most half the ball. Thus there exists \(s_0\in V\), \(\|s_0\|<R_0/16\), such that \(q=p+s_0\) has every coordinate-pair projection gap at least \(g\). Its pair distances are at least \(d/2\), hence at least \(g\). The coordinate nested-cut basis at \(q\) spans the whole configuration space. Applying (9) with \(t=g\) gives a full holomorphic ball

\[
B(q,R_1),\qquad R_1=a_mg,
\qquad |S_{m,\varepsilon}|\le K_mM(g/8)^{m/2}.
\tag{15}
\]

All of \(R_0\), \(g\), and \(R_1\) are positive constants depending only on \(m\), times \(d\). In particular a large diameter does not reduce any radius: it only changes the harmless slab offsets in (13).

## Quantitative propagation

Choose the complementary real cube \(Y\) of halfwidth \(R_1/(8\sqrt D)\), and set \(\delta=R_1/4\). Then

\[
B_{V_{\mathbb C}}(s_0,\delta)\times E_2(Y)\subset B(q,R_1),
\tag{16}
\]

and \(Y\) lies inside the real parameter cube of (9). The partial and full germs agree on their overlap by uniqueness from a real open set. For the complementary Chebyshev coefficients \(a_{\nu,\varepsilon}(s)\), the bound on the outer ball is \(A\), and the bound on \(B(s_0,\delta)\) is \(A2^{-|\nu|}\), where

\[
A=2^DK_mM(g/8)^{m/2}.
\tag{17}
\]

For \(\|s\|<R_0/16\), restrict the coefficient to the complex line \(s_0+\zeta(s-s_0)\). Its outer disk \(|\zeta|\le4\) remains in \(B(0,R_0)\). Its inner disk of radius

\[
r_* =\min\{1/4,2R_1/(3R_0)\},
\qquad
\alpha_m=\frac{\log4}{\log(4/r_*)}>0
\tag{18}
\]

lies in \(B(s_0,\delta)\). The annulus maximum principle at \(\zeta=1\) gives

\[
|a_{\nu,\varepsilon}(s)|\le A2^{-\alpha_m|\nu|}.
\tag{19}
\]

Both \(r_*\) and \(\alpha_m\) depend only on \(m\). The resulting series converges with bound \(C_mM(g/8)^{m/2}\) on

\[
B_{V_{\mathbb C}}(0,R_0/16)\times E_{2^{\alpha_m/2}}(Y).
\tag{20}
\]

This contains a full complex ball at \(p\) whose radius is a positive \(m\)-dependent multiple of \(d\). Reducing that multiple also makes it at most \(g/(8d)\), so the bound is dominated by the right side of (3). The old mollifier and Montel argument identifies the limit with \(S_m\).

The common amplitude in (17) must be retained throughout interpolation. Replacing the two coefficient bounds by numbers at least one would lose the claimed decay when \(M(g/8)\) is small. If that quantity is zero, the uniform partial and generic moment bounds vanish and the conclusion is immediate; otherwise one may divide every function by the common amplitude before applying the maximum principle.

For a truncated moment, expand its defining finite partition sum into products of lower moments. Every subconfiguration has minimum pair distance at least \(d\). Reduce the radius to the minimum of the finitely many lower-order constants. Their bounds multiply to a constant times \(M(c_md)^{m/2}\), proving the asserted extension of (3).

## Quantitative angular consequence

For a rotation in a coordinate plane, center the points at their centroid \(\bar x\), and define

\[
R_\parallel=\left(\sum_j|(x_j-\bar x)_\parallel|^2\right)^{1/2}.
\tag{21}
\]

If \(R_\parallel=0\), the rotation orbit is constant. Otherwise set

\[
\tau_x=\log\left(1+\frac{c_md}{2R_\parallel}\right)>0.
\tag{22}
\]

For real \(\theta\), complex rotation satisfies

\[
\|R_{\theta+i\tau}(x-\bar x)-R_\theta(x-\bar x)\|
\le(e^{|\tau|}-1)R_\parallel.
\tag{23}
\]

For \(|\tau|\le\tau_x\), this lies inside half of the ball guaranteed by (3). The local germs glue by uniqueness, giving

\[
|S_m(R_{\theta+i\tau}x_1,\ldots,R_{\theta+i\tau}x_m)|
\le B_mM(c_md)^{m/2}
\qquad(|\tau|\le\tau_x),
\tag{24}
\]

where the expression denotes analytic continuation from real angles. Translation invariance justifies centering before this continuation.

Cubic symmetry makes the real angular function \(\pi/2\)-periodic. Contour shifting in (24) bounds its Fourier coefficients by

\[
|a_j(x)|\le B_mM(c_md)^{m/2}e^{-4|j|\tau_x},
\qquad
h_x(\theta)=\sum_{j\in\mathbb Z}a_j(x)e^{4ij\theta}.
\tag{25}
\]

Thus the angular strip has an explicit lower width comparable to \(d/R_\parallel\) when that ratio is small. On a fixed shape scaled to size \(R\), the power-bound version controls the spin-four coefficient by \(CR^{-m\Delta}\), the same scaling order as the whole moment. It does not supply a vanishing coefficient or an additional power of \(R\).

## Separate matrix Laplace bounds do not give a joint half-plane

One possible attempt at a global rotation proof is to apply one cut continuation, then a second, even after the first cut coordinate has become complex. The individual bounds used above do not justify that step. Here is an explicit analytic obstruction.

Fix \(0<c<2\), and let

\[
f(z_1,z_2)=\frac{z_1z_2}{z_1^2+cz_1z_2+z_2^2}.
\tag{26}
\]

For real \(y>0\), write \(w=z/y\). If \(\operatorname{Re}z>0\), then

\[
f(z,y)=\frac1{w+1/w+c},
\qquad
\operatorname{Re}(w+1/w)
=\operatorname{Re}w(1+|w|^{-2})>0.
\]

Thus \(|f(z,y)|\le1/c\), uniformly in both \(z\) and positive \(y\). The same holds with the variables exchanged. These separate continuations have precisely the matrix Laplace form relevant to the cut proof. Set \(\beta=(1-c^2/4)^{1/2}\) and

\[
k_y(E)=y e^{-cyE/2}
\left[\cos(\beta yE)-\frac{c}{2\beta}\sin(\beta yE)\right].
\tag{27}
\]

Direct integration gives

\[
f(z,y)=\int_0^\infty e^{-zE}k_y(E)\,dE,
\qquad
\int_0^\infty|k_y(E)|\,dE
\le\frac2c\left(1+\frac{c}{2\beta}\right).
\tag{28}
\]

The matrix density

\[
\begin{pmatrix}|k_y(E)|&k_y(E)\\k_y(E)&|k_y(E)|\end{pmatrix}
\tag{29}
\]

is positive semidefinite. Therefore each separate slice is an off-diagonal entry of a bounded continuous matrix Hankel-positive Laplace function, with uniformly bounded total matrix mass.

Nevertheless, take \(\phi=\arccos(-c/2)\in(\pi/2,\pi)\), \(z_1=e^{i\phi/2}\), and \(z_2=e^{-i\phi/2}\). Both real parts are positive, but

\[
z_1^2+cz_1z_2+z_2^2=2\cos\phi+c=0,
\qquad z_1z_2=1.
\tag{30}
\]

The pole is genuine. Hence the separate matrix Laplace completions, their uniform bounds, symmetry in the two variables, and joint real analyticity on the positive quadrant do not imply joint holomorphy on the product of right half-planes.

## The pole can lie on a complex rotation path

Embed in a coordinate plane the four real points

\[
p_1=(0,0),\quad p_2=(1,-K),\quad
p_3=(-K,1),\quad p_4=(2,2),\qquad K>1.
\tag{31}
\]

For small real rotation angle \(\theta\), the strict first-coordinate cut \(\{1,3\}\mid\{2,4\}\) has gap
\(g_1(\theta)=\cos\theta+K\sin\theta\). The strict second-coordinate cut \(\{1,2\}\mid\{3,4\}\) has gap
\(g_2(\theta)=\cos\theta-K\sin\theta\). Their cluster translations change \(g_1\) and \(g_2\) independently.

At \(\theta=ib\),

\[
g_1=\cosh b+iK\sinh b,\qquad
g_2=\cosh b-iK\sinh b,
\]

and the denominator of (26) becomes

\[
(2+c)\cosh^2 b-(2-c)K^2\sinh^2 b.
\tag{32}
\]

If \(K>\sqrt{(2+c)/(2-c)}\), it vanishes at the finite value

\[
b=\operatorname{artanh}\left(\frac1K
\sqrt{\frac{2+c}{2-c}}\right).
\tag{33}
\]

Both cut-gap real parts are still positive. Complex rotation is invertible and preserves every bilinear squared pair distance, so this pole does not come from a collision of the external points or a null pair separation. For example \(c=1\), \(K=2\) gives \(b=\operatorname{artanh}(\sqrt3/2)\).

This example is a test of the available analytic implications. It is not a full reflection-positive field hierarchy, an Ising comparison measure, or a counterexample to higher-point rotations. The missing ingredient could be compatibility among the actual cut kernels, which the separate matrix completions in (29) do not encode. A proof eliminating spin four still needs such a joint continuation theorem and a sufficiently strong global growth estimate, or another genuinely rotational identity.

## Review

The research lead and three collaborating reviewers read and passed the complete written note. Their checks covered finite-type basis conditioning, retained-cut transversality, diameter-independent slab geometry, common-amplitude three-circle interpolation including its zero case, complex ball and derivative bounds, truncated products, the centered angular strip, the rational matrix Laplace representation, and the noncollision complex-rotation pole. Separate derivation audits also passed. No older note was edited and no rotational invariance conclusion is claimed.
