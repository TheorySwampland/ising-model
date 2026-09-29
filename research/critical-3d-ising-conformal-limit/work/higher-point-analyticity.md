# Higher-point analyticity from finitely many mirrors

Written 2026-09-29. Full written independent reviews passed. This note proves real analyticity of every fixed higher correlation function away from collisions for the field tangents already constructed in this unit. It uses translation invariance, finitely many reflection positivities, and the Ising moment bound. It does not prove rotational invariance of the higher correlation function.

The proof first obtains analytic germs at configurations whose projections strictly order the points. A propagation argument then crosses every projection-tie configuration. In particular, a deficient span of strict-cut directions at an individual configuration is not an obstruction to this regularity conclusion.

## Statement

Let \(\Phi\) be a real stationary random tempered distribution on \(\mathbb R^3\), with continuous tempered moment distributions \(S_m\) of every order. Suppose its odd moments vanish and its covariance is

\[
C=c\delta_0+C_0(x)\,dx,\qquad c\ge0,
\tag{1}
\]

where \(C_0\ge0\) is continuous away from zero and

\[
M(r):=\sup_{|x|\ge r}C_0(x)<\infty
\qquad(r>0).
\tag{2}
\]

Assume reflection positivity of the full polynomial field algebra for every normal in

\[
\mathcal N=\{e_i:1\le i\le3\}
\cup\{(e_i\pm e_j)/\sqrt2:1\le i<j\le3\}.
\tag{3}
\]

The reflections themselves preserve the law. Reflection positivity uses polynomial observables whose test functions are supported strictly inside the positive half-space. Finally, assume the Ising pairing bound: for nonnegative real test functions \(f_1,\ldots,f_{2m}\),

\[
0\le \mathbb E\prod_{j=1}^{2m}\Phi(f_j)
\le \sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}\mathbb E[\Phi(f_i)\Phi(f_j)].
\tag{4}
\]

Then, for every \(m\), the restriction of \(S_m\) to

\[
\operatorname{Conf}_m(\mathbb R^3)
=\{(x_1,\ldots,x_m):x_i\ne x_j\text{ for }i\ne j\}
\tag{5}
\]

has a real-analytic representative. The same holds for the truncated moment distributions there. Neither radial covariance nor homogeneous scaling is an assumption of this statement.

The existing field tangents satisfy these hypotheses. Their covariance has the form (1), with \(C_0\) locally Lipschitz away from zero and \(C_0(x)\le A/|x|\) for \(|x|\ge1\); their moment convergence supplies (4) and the polynomial reflection positivity. See [the tangent construction](radial-tangent-field.md), [the arbitrary tangent covariance result](arbitrary-tangent-covariance.md), and [the moment and tightness argument](compactness-route.md). Thus the statement applies also to a tangent with a contact contribution, including a pure-contact covariance.

## One strict cut

Fix a nonnegative radial \(\eta\in C_c^\infty(\mathbb R^3)\), supported in the unit ball and of integral one. Put

\[
\eta_\varepsilon(x)=\varepsilon^{-3}\eta(x/\varepsilon),
\qquad X_\varepsilon(x)=\Phi(\eta_\varepsilon(\cdot-x)),
\qquad S_{m,\varepsilon}(x)=\mathbb E\prod_iX_\varepsilon(x_i).
\tag{6}
\]

These are ordinary smooth functions. As distributions, \(S_{m,\varepsilon}\to S_m\) by tensor mollification. Radiality of the mollifier ensures that reflecting an observable reflects its center without changing its shape; this uses no rotational invariance of the field.

Fix a separated real configuration \(x\), an allowed normal \(n\), and a partition \(L\sqcup R=\{1,\ldots,m\}\) with nonempty parts and a strict gap

\[
\gamma=\min_{j\in R}n\cdot x_j-
\max_{i\in L}n\cdot x_i>0.
\tag{7}
\]

Translate the midpoint of the gap to zero, so the left centers have heights at most \(-\gamma/2\) and the right centers have heights at least \(\gamma/2\). Write \(\theta_n\) for geometric reflection and \(\Theta_n\) for its antilinear action on observables. Let

\[
A_1=\Theta_n\prod_{i\in L}X_\varepsilon(x_i),
\qquad
A_2=\tau_{-r n}\prod_{j\in R}X_\varepsilon(x_j),
\qquad r=\gamma/4,
\tag{8}
\]

where \(\tau_v\) translates every center by \(v\). For sufficiently small \(\varepsilon\), both observables have strict positive-half-space support. Define

\[
H_{ab}(t)=\mathbb E[(\Theta_n A_a)\tau_{tn}A_b],
\qquad t\ge0,\quad a,b\in\{1,2\}.
\tag{9}
\]

For arbitrary \(t_i\ge0\) and \(u_i\in\mathbb C^2\), reflection positivity and stationarity give

\[
\sum_{i,j}u_i^*H(t_i+t_j)u_j\ge0.
\tag{10}
\]

Indeed, this is the reflection-positive norm of \(\sum_{i,a}(u_i)_a\tau_{t_i n}A_a\). Thus \(H\) is a continuous positive-definite function on the additive semigroup with involution \(t^*=t\).

There is a bound uniform both in \(t\ge0\) and in small \(\varepsilon\). Put \(d=\min_{i\ne j}|x_i-x_j|\) and \(\rho=\min(d,\gamma)\). Within either half of a diagonal entry \(H_{aa}(t)\), center separations are at least \(d\). Across its reflected halves, normal separations are at least \(\gamma/2\), and increasing \(t\) increases that separation. For \(\varepsilon<\rho/32\), all supports occurring in each such moment are therefore pairwise separated by at least a fixed multiple of \(\rho\). The contact term in (1) contributes zero to every pairing, and (2)–(4) imply

\[
\sup_{t\ge0}H_{11}(t)\le (2|L|-1)!!\,M(\rho/4)^{|L|},
\qquad
\sup_{t\ge0}H_{22}(t)\le (2|R|-1)!!\,M(\rho/4)^{|R|}.
\tag{11}
\]

The off-diagonal entries are bounded too, either directly by (4), or from positive semidefiniteness of \(H(t)\). The bounded matrix Hankel representation in [Neeb–Ólafsson, Remark 3.2(b) and Proposition 3.1](https://arxiv.org/html/1206.2039v2#S3.SS1) now gives a finite positive-semidefinite matrix measure \(Q\) on \([0,\infty)\) with

\[
H(t)=\int e^{-tE}\,dQ(E),
\qquad Q([0,\infty))=H(0).
\tag{12}
\]

This can also be obtained by applying the scalar bounded Hankel representation to every \(u^*H(t)u\) and polarizing; uniqueness of scalar Laplace transforms supplies a consistent positive matrix measure. The source's exact primary version is preserved as [HTML](../input/arxiv/1206.2039v2/paper.html), with its [retrieval record](../input/arxiv/1206.2039v2/metadata.json).

Equation (12) is holomorphic for \(\operatorname{Re}z>0\), and matrix-measure Cauchy–Schwarz gives

\[
|H_{12}(z)|\le \sqrt{H_{11}(0)H_{22}(0)}
\le C_m M(\rho/4)^{m/2}.
\tag{13}
\]

If every right-cluster center is translated by \(tn\), the resulting moment is \(H_{12}(r+t)\). Consequently that one-variable function extends holomorphically to \(\operatorname{Re}t>-r\), with the bound (13). In particular its disk \(|t|<\gamma/8\) has an \(\varepsilon\)-independent bound. All these statements remain uniform when the original real configuration moves in a sufficiently small neighborhood of radius proportional to \(\rho\).

This argument only translates whole clusters separated by a genuine support gap. It never treats a pair of fields of fixed spatial extent as a pointlike observable.

## Generic configuration

Call a configuration generic if three linearly independent normals in \(\mathcal N\) each give pairwise distinct projections of its \(m\) points. This is an open dense set. In particular, it includes every configuration for which all projections onto each of the three coordinate axes are distinct.

For one strictly ordering normal, take the \(m-1\) nested upper clusters in that ordering. Their translation directions, together with common translation in the same normal direction, span all independent movements of the labeled points along that normal. For three independent normals, the resulting \(3(m-1)\) cut directions and three common translations form a basis of \(\mathbb R^{3m}\). To check linear independence, expand the normal basis at each label; successive differences in each normal's ordering isolate its successive cut coefficients, after which the common-translation coefficient vanishes.

The cut gaps stay uniformly positive in a small real cube of these coordinates. The previous section gives a fixed complex disk, hence a fixed Bernstein ellipse, in each cut coordinate with all other coordinates real. Common translations leave the moment constant. Because the possible normal triples and orderings form a finite set, the coordinate changes have uniformly bounded inverses for fixed \(m\).

For completeness, the separate-to-joint step uses no assumed complex configuration domain. On a sufficiently small real coordinate cube, let \(a_\nu\) be the tensor Chebyshev coefficients of \(S_{m,\varepsilon}\), in \(D\le3m\) coordinates. Suppose the separate ellipse has parameter \(R>1\) and bound \(B\), uniformly in \(\varepsilon\). Applying the one-variable contour estimate in the \(j\)-th coordinate, while the other coordinates remain real, gives

\[
|a_\nu|\le 2^D B R^{-\nu_j}
\quad\text{for every }j,
\qquad
|a_\nu|\le 2^D B R^{-|\nu|/D}.
\tag{14}
\]

Therefore the tensor series converges normally on every smaller product ellipse of parameter \(1<r<R^{1/D}\). On the real cube it equals \(S_{m,\varepsilon}\), by Chebyshev completeness and continuity. This constructs a joint holomorphic germ with a bound and neighborhood independent of sufficiently small \(\varepsilon\).

Under the optional power bound \(C_0(x)\le A|x|^{-2\Delta}\), the construction gives, at a generic configuration with smallest chosen projection gap \(g\),

\[
|\partial^\alpha S_{m,\varepsilon}(x)|
\le C_{m,A,\Delta}\rho^{-m\Delta}\alpha!
\left(\frac{C_m}{\rho}\right)^{|\alpha|},
\qquad \rho=\min(d,g).
\tag{15}
\]

This quantitative generic bound is not needed for the extension across ties.

## Reaching a generic point through stable cuts

Fix any separated configuration \(p=(x_1,\ldots,x_m)\), possibly with many tied projections. Let \(V\subset\mathbb R^{3m}\) be the span of all strict allowed-mirror cut directions at \(p\), together with common translations. Only finitely many cuts occur. Choose a basis from these directions. Every selected cut remains strict in a common real neighborhood of \(p\).

Choose a complementary real space \(W\), and write nearby configurations as \(p+s+y\), with \(s\in V\), \(y\in W\). The same Chebyshev construction using only the selected strict directions gives a partial continuation

\[
F_\varepsilon(s,y),
\qquad s\in D\subset V_\mathbb C,
\quad y\in Y_0\subset W,
\qquad |F_\varepsilon|\le B_0,
\tag{16}
\]

where \(D\) is a fixed complex neighborhood of zero, \(Y_0\) a fixed real cube, and \(B_0\) is independent of sufficiently small \(\varepsilon\). The function is holomorphic in \(s\), continuous in real \(y\), and agrees with the original smoothed moment for real arguments. Uniform convergence of the Chebyshev construction gives the asserted parameter continuity.

There is a generic configuration arbitrarily close to \(p\) in the affine space \(p+V\). It suffices to avoid every coordinate-projection tie hyperplane

\[
e_i\cdot(x_a-x_b)=0,\qquad a\ne b.
\tag{17}
\]

If (17) does not hold at \(p\), then \(p+V\) is already not contained in that hyperplane. If it holds, put \(d=x_a-x_b\ne0\). Choose \(j\ne i\) with \(d_j\ne0\), and set \(n=(e_i+e_j)/\sqrt2\). The two points have different projections along \(n\). A threshold between those projections and avoiding all other projected values defines a strict cut separating them. Its cluster-translation vector \(v\in V\) satisfies

\[
e_i\cdot(v_a-v_b)=\pm1/\sqrt2\ne0.
\tag{18}
\]

Thus \(p+V\) lies in none of the finitely many hyperplanes (17). Their intersections with \(p+V\) are proper affine hyperplanes, whose union has empty interior. A point outside their union strictly orders every coordinate projection and is generic.

The diagonal mirrors are essential to this step: a coordinate cut alone cannot change a tied coordinate projection of points separated only transversely.

## Propagating parameter analyticity back to the tie

Take a complex Euclidean ball \(B_V(0,R_0)\subset D\), and choose a generic \(q=p+s_0\) with

\[
\|s_0\|<R_0/8.
\tag{19}
\]

Its generic joint germ, after shrinking, is holomorphic and bounded by \(B_1\) on

\[
B_V(s_0,\delta)\times E_R(Y),
\tag{20}
\]

where \(Y\subset Y_0\) is a sufficiently small real cube centered at zero in \(W\), \(E_R(Y)\) is its product Bernstein ellipse with a fixed \(R>1\), and \(\delta>0\) is small enough that \(B_V(s_0,\delta)\subset B_V(0,R_0)\). All domains and bounds are uniform in small \(\varepsilon\). The generic germ and (16) agree for real arguments in their common neighborhood. Uniqueness for holomorphic functions on a complex neighborhood of a real open set then makes them agree for complex \(s\) and real \(y\) in the overlap.

Let \(a_{\nu,\varepsilon}(s)\) be the Chebyshev coefficients in the real \(y\)-cube \(Y\). They are bounded holomorphic functions on \(B_V(0,R_0)\). Equation (16) bounds them by a constant \(M_0\), while (20) gives

\[
|a_{\nu,\varepsilon}(s)|\le M_1R^{-|\nu|}
\qquad(s\in B_V(s_0,\delta)).
\tag{21}
\]

Here \(M_0,M_1\ge1\) absorb the fixed dimension factors. If \(W=\{0\}\), partial holomorphy already proves the result, so assume otherwise.

For any complex \(s\in B_V(0,R_0/16)\), define

\[
h(\zeta)=a_{\nu,\varepsilon}\big(s_0+\zeta(s-s_0)\big).
\tag{22}
\]

For \(|\zeta|\le4\), its argument has norm at most

\[
R_0/8+4(3R_0/16)=7R_0/8<R_0,
\]

so \(|h|\le M_0\). Set

\[
r=\min\{1/4,8\delta/(3R_0)\},
\qquad
\alpha=\frac{\log4}{\log(4/r)}>0.
\tag{23}
\]

For \(|\zeta|\le r\), the argument in (22) lies within distance \(\delta/2\) of \(s_0\), so (21) applies. The maximum principle on the annulus \(r<|\zeta|<4\), applied to \(\log|h|\) and the affine function of \(\log|\zeta|\) interpolating its boundary bounds, yields at \(\zeta=1\)

\[
|a_{\nu,\varepsilon}(s)|
\le M_0^{1-\alpha}M_1^\alpha R^{-\alpha|\nu|}.
\tag{24}
\]

The usual limiting interpretation handles zeros of \(h\). This is an elementary three-circle estimate; no unproved propagation or gluing principle is being invoked.

The Chebyshev series in \(y\) consequently converges normally on

\[
B_V(0,R_0/16)\times E_{r'}(Y),
\qquad 1<r'<R^\alpha,
\tag{25}
\]

with an \(\varepsilon\)-independent bound. It agrees with (16) for real \(y\), again by completeness and continuity. Hence it is a full joint holomorphic germ at the original configuration \(p\). This proves that every separated configuration, including any projection tie, has such a uniform germ.

## Removing the mollifier

On each of these fixed complex neighborhoods, the functions \(S_{m,\varepsilon}\) form a bounded holomorphic family. Montel compactness supplies locally uniformly convergent subsequences as \(\varepsilon\downarrow0\). On the real neighborhood, every limit represents the same distribution \(S_m\), because (6) is tensor mollification. Two holomorphic limits agreeing as real distributions agree as real continuous functions, and hence agree holomorphically. Thus the germ is unique and gives the claimed analytic representative of \(S_m\).

Overlapping germs likewise agree on their real overlap. The proof starts directly from the tempered moment distribution and never assumes pointwise higher correlations. Truncated moments are finite sums of products of lower moments; every subconfiguration of a separated configuration remains separated, so those products are analytic too.

For a fixed even order \(m\), the strict-cut argument uses moment bounds only through order \(2(m-1)\), together with the order-\(m\) distribution itself. Odd orders vanish by spin-flip symmetry. A contact term in the covariance causes no difficulty because every application of (4) in the uniform cut estimate has pairwise separated supports.

## What this leaves open about rotation

The proof establishes the off-diagonal regularity requested in the original problem for any existing tangent, without proving uniqueness of that tangent, a pure-power normalization, a non-Gaussian law, or higher-point rotation invariance. In particular, the earlier strict-cut rank defect at a planar square does not survive the analytic propagation argument. Permutation symmetry was not used to glue chambers across that defect.

The subsequent [quantitative refinement](quantitative-higher-analyticity.md) makes the complex radius a fixed multiple of minimum pair separation and gives uniform derivative bounds. The separate [lattice hierarchy argument](lattice-higher-point-convergence.md) identifies these analytic functions as locally uniform limits of actual lattice correlations along every field-convergent sequence. Neither refinement assumes higher-point rotations.

For a separated real configuration, compactness of its real rotation orbit and the proved local analyticity give a holomorphic extension of its rotation parameter to a strip \(|\operatorname{Im}\theta|<\epsilon_x\). For a coordinate-plane rotation of an Ising tangent, cubic symmetry makes \(h_x(\theta)=S_m(R_\theta x_1,\ldots,R_\theta x_m)\) periodic with period \(\pi/2\). Its Fourier expansion has modes \(e^{4ij\theta}\), and for every \(\epsilon'<\epsilon_x\) its coefficients satisfy \(|a_j(x)|\le B_{x,\epsilon'}e^{-4|j|\epsilon'}\). This is an actual angular regularity consequence. The proof supplies no continuation to arbitrarily large imaginary rotation angle, and no polynomial growth estimate there. Cubic symmetry still permits the spin-four coefficient \(a_{\pm1}\).

A direct entire smoothing construction illustrates the remaining growth problem. Let

\[
g_{\varepsilon,z}(x)
=(2\pi\varepsilon^2)^{-3/2}
\exp\left[-\frac{(x-z)\cdot(x-z)}{2\varepsilon^2}\right],
\qquad z\in\mathbb C^3,
\tag{26}
\]

where the dot product is bilinear. This is an entire Schwartz-valued function of \(z\). For a four-point configuration and a rotation \(R_\theta\) in a coordinate plane, put \(w=e^{i\theta}\) and

\[
H_\varepsilon(w)
=S_4(g_{\varepsilon,R_\theta x_1},\ldots,
g_{\varepsilon,R_\theta x_4}).
\tag{27}
\]

This is holomorphic on \(\mathbb C^*\); cubic symmetry gives \(H_\varepsilon(iw)=H_\varepsilon(w)\). For the Ising tangents, the absolute-value form of (4), inherited by applying the lattice pairing inequality to absolute test weights, and covariance Cauchy–Schwarz give

\[
|H_\varepsilon(w)|\le
3V_\varepsilon^2
\exp\left[
\frac{\sum_j|(x_j)_{\parallel}|^2}{8\varepsilon^2}
\big(|w|-|w|^{-1}\big)^2
\right],
\qquad
V_\varepsilon=\mathbb E\Phi(g_{\varepsilon,0})^2,
\tag{28}
\]

where \((x_j)_\parallel\) is the component in the rotation plane. Indeed,

\[
|g_{\varepsilon,z}|=
e^{|\operatorname{Im}z|^2/(2\varepsilon^2)}
g_{\varepsilon,\operatorname{Re}z},
\qquad
|\operatorname{Im}R_{a+ib}x|^2
=\sinh^2(b)|x_\parallel|^2.
\]

The exponential bound (28) allows every Laurent mode \(w^{4j}\). A bound \(o(|w|^4)\) at infinity and \(o(|w|^{-4})\) at zero would eliminate every nonconstant cubic-allowed Laurent coefficient, but it has not been derived. Changing \(\varepsilon\) with \(w\) changes the observable and does not establish this missing estimate.

Since the covariance of the Ising tangents is radial, the disconnected covariance products in (27) are constant on the real rotation circle and therefore on \(\mathbb C^*\) by the identity theorem. Thus the unresolved angular growth is precisely in the connected four-point function. The analytic result above improves regularity of that function; it does not control this growth or prove that its spin-four component vanishes.

## Review

The research lead and two collaborating reviewers independently read and passed the complete written note. Their checks covered the contact-bearing covariance scope, bounded cut-matrix representation, generic Chebyshev reconstruction, reachability through diagonal cuts, concentric three-circle propagation, mollifier removal, angular Fourier consequence, and Gaussian growth formula. A further reviewer independently checked the separate-to-joint and tie-propagation derivations. The Neeb–Ólafsson operator-valued representation was checked directly in the archived primary version. No rotation conclusion is claimed.
