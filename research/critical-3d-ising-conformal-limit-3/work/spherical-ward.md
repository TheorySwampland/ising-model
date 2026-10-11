# A compact spherical source criterion for the missing conformal symmetry

Written 2026-10-12. This is a conditional reduction for the exact lattice field, with an explicit uniform cutoff error. It neither establishes a power-law covariance nor proves that the conformal response vanishes. Its purpose is to place the remaining response on a compact smooth test space, retaining the entire source and all lattice normalizers.

The predecessor already constructs the punctured Kelvin law and proves an equality-or-singularity dichotomy in [the Kelvin note](../../critical-3d-ising-conformal-limit/work/kelvin-law-dichotomy.md). Its [radial reversal construction](../../critical-3d-ising-conformal-limit/work/kelvin-reversal-route.md) treats sphere traces and annular tests. The present construction instead uses the compactification of all of Euclidean space by one point, gives convergence of the actual spherical lattice distributions, and identifies a countable family of smooth source Ward responses. It does not improve the predecessor's missing entropy estimate.

## Hypothesis and actual source

Let \(G(z)=\mathbb E[\sigma_0\sigma_z]\) in the specified infinite-volume critical free state. Fix \(0<\Delta<3/2\), \(c>0\), and assume the explicit global envelope

\[
G(z)\le C(1+|z|)^{-2\Delta}.
\tag{1}
\]

This hypothesis is not proved here for any exponent in the required interval with its required amplitude. Suppose, along a specified mesh sequence, that the original fields

\[
\Phi_a(f)=c a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\tag{2}
\]

converge on compact smooth tests in law and in every mixed moment to a field \(\Phi\), whose entire covariance is

\[
Q(f,g)=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy.
\tag{3}
\]

The construction below applies to each such sequence. When full convergence is assumed, its conclusion is full convergence as well; a chosen tangent is never silently made unique.

Use the unit sphere \(S^3\subset\mathbb R^4\), with north pole \(N=(0,0,0,1)\), and put

\[
P(x)=\left(\frac{2x}{1+|x|^2},\frac{|x|^2-1}{1+|x|^2}\right),
\qquad \omega(x)=\frac2{1+|x|^2}.
\tag{4}
\]

Thus \(P^*ds_{S^3}^2=\omega^2 dx^2\), \(dV(Px)=\omega(x)^3dx\), and

\[
|P(x)-P(y)|^2=\omega(x)\omega(y)|x-y|^2.
\tag{5}
\]

For \(h\in C^\infty(S^3)\), define

\[
f_h(x)=\omega(x)^{3-\Delta}h(Px),
\qquad
\Psi_a(h)=c a^{3-\Delta}\sum_x\sigma_x f_h(ax).
\tag{6}
\]

These are the original spins at the original coupling, with deterministic weights. No spherical Gibbs measure or new interaction is introduced. Although \(f_h\) need not be Schwartz, it is absolutely summable on every lattice: it is bounded by \(C\|h\|_\infty\langle x\rangle^{-6+2\Delta}\), and \(6-2\Delta>3\). Hence \(\Psi_a\) is an actual finite signed measure on \(S^3\), with countably many atoms accumulating at \(N\) and no atom at \(N\).

## Uniform tail and compactification

Let \(\chi_R\) be a smooth cutoff equal to one on \(|x|\le R\), zero on \(|x|\ge2R\), and between zero and one. Define \(\Psi_a^R(h)=\Phi_a(\chi_R f_h)\). For \(R\ge2\), \(0<a\le1\), and every integer \(m\ge1\),

\[
\begin{aligned}
\mathbb E|\Psi_a(h)-\Psi_a^R(h)|^2
&\le C\|h\|_\infty^2R^{-6+2\Delta},\\
\mathbb E|\Psi_a(h)-\Psi_a^R(h)|^{2m}
&\le(2m-1)!!\bigl(C\|h\|_\infty^2R^{-6+2\Delta}\bigr)^m.
\end{aligned}
\tag{7}
\]

To prove the first line, put \(p=2\Delta\). The covariance sum is at most a constant times

\[
a^6\sum_{x,y}(a+|ax-ay|)^{-p}
\langle ax\rangle^{-6+p}\langle ay\rangle^{-6+p}
\mathbf1_{\{|ax|>R,\ |ay|>R\}}\|h\|_\infty^2.
\tag{8}
\]

On the cubes of side \(a\) centered at \(ax,ay\), the weight brackets are comparable to those at the cube centers and
\((a+|ax-ay|)^{-p}\le C|u-v|^{-p}\). The cubes relevant to (8) lie outside \(|u|,|v|>R/2\). Thus (8) is bounded by the corresponding integral. Scaling \(u=Ru',v=Rv'\) gives \(R^{-6+p}\) times a finite constant. Finiteness follows by separating comparable radii from disparate radii: the kernel singularity is integrable for \(p<3\); at disparate radii its distance is comparable to the larger radius; at comparable large radius the dyadic shell contribution is \(O(2^{(-6+p)j})\). This also proves a uniform bound for \(\mathbb E\Psi_a(1)^2\).

For the second line of (7), expand the even power and use the zero-field Ising Wick upper bound after replacing source coefficients by their absolute values. The finite current proof, including repeated sites, is recalled in [the parity note](conformal-route.md). Finite source truncation then passes by absolute summability. The same argument gives uniform exponential moments of every fixed real source.

For each fixed \(R\), the tests \(\chi_R f_h\) are compact and smooth, so their field laws and mixed moments converge by hypothesis. Equation (7) is uniform in the mesh. Taking \(R\to\infty\) constructs unique random variables \(\Psi(h)\), linear in \(h\), and proves convergence of every finite source vector and all its mixed moments. The limiting cutoff error satisfies the same bound. In particular, the added point carries no unaccounted random term in this covariance-continuous extension.

This also gives convergence as random distributions on the compact sphere, not just separate test convergence. Let \(Y_{\ell j}\), \(1\le j\le(\ell+1)^2\), be a real orthonormal basis of degree-\(\ell\) spherical harmonics. Their addition kernel satisfies

\[
\left|\sum_jY_{\ell j}(u)Y_{\ell j}(v)\right|
\le\frac{(\ell+1)^2}{\operatorname{Vol}(S^3)}.
\tag{9}
\]

Indeed its diagonal is constant by rotational symmetry, its integral is its rank, and Cauchy–Schwarz bounds its off-diagonal value. Positivity of \(G\) and of the deterministic weights in (6) therefore give

\[
\sum_j\mathbb E|\Psi_a(Y_{\ell j})|^2
\le C(\ell+1)^2.
\tag{10}
\]

Consequently \(\sup_a\mathbb E\|\Psi_a\|_{H^{-s}(S^3)}^2<\infty\) for every \(s>3/2\). For every \(s'>3/2\), choose \(3/2<s<s'\); compactness of \(H^{-s}\hookrightarrow H^{-s'}\) gives tightness, and the identified test limits give weak convergence in \(H^{-s'}\). Atomic lattice fields require this choice of topology. No claim that they already belong to \(H^{-s}\) for \(s\le3/2\) is made.

Using (3) and (5) gives the exact limiting covariance

\[
\boxed{\quad
\mathbb E[\Psi(h)\Psi(k)]
=\iint_{S^3\times S^3}h(u)k(v)|u-v|^{-2\Delta}\,dV(u)dV(v).
\quad}
\tag{11}
\]

The chordal distance is used here. Its diagonal singularity is locally integrable. This covariance is rotationally invariant on \(S^3\), even when the full law is not. Equality of this second-order object does not establish conformal symmetry.

## One smooth rotation and its actual Ward response

Let \(R_t\) be the rotation with infinitesimal action
\(\dot u_1=u_4\), \(\dot u_4=-u_1\), and \(\dot u_2=\dot u_3=0\). Let

\[
Jh(u)=\left.\frac d{dt}h(R_tu)\right|_{t=0}.
\tag{12}
\]

Define the genuine lattice source response

\[
\mathcal W_a(h)=\mathbb E\left[\Psi_a(Jh)e^{i\Psi_a(h)}\right].
\tag{13}
\]

Its cutoff version uses \(\Psi_a^R\) in both places. Cauchy–Schwarz and
\(|e^{iu}-e^{iv}|\le|u-v|\) yield the explicit estimate

\[
|\mathcal W_a(h)-\mathcal W_a^R(h)|
\le C\|Jh\|_\infty(1+\|h\|_\infty)R^{-3+\Delta},
\tag{14}
\]

uniformly in \(a\le1\). Thus finite physical sources approximate this response uniformly before the mesh limit. The expectation still belongs to the prescribed infinite critical free state; a finite source is not a replacement finite-volume state.

In Euclidean coordinates the vector field corresponding to (12) is

\[
v(x)=\frac{|x|^2-1}{2}e_1-x_1x,
\qquad \nabla\cdot v=-3x_1.
\tag{15}
\]

A direct differentiation of (4) gives \(v\cdot\nabla\log\omega=x_1\), hence

\[
\boxed{\quad
f_{Jh}=v\cdot\nabla f_h-(3-\Delta)x_1f_h.
\quad}
\tag{16}
\]

This is the sum of a translation and a special-conformal test generator, with its scalar weight retained. The cancellation in (16) is useful: the complete expression still decays as \(\langle x\rangle^{-6+2\Delta}\). Estimating its two terms separately loses that cancellation. Formula (13) therefore avoids both a stress-tensor identification and a singular coordinate cutoff; it does not supply a bound tending to zero for the complete response.

## Exact conditional conformal criterion

In addition to (1)–(3), assume that the selected limiting **law**, not only its covariance, is Euclidean invariant and scale covariant with dimension \(\Delta\). These are explicit assumptions in this section. A full pure-power limit has the scale property by mesh reparametrization; a single arbitrary tangent need not have it.

Under these assumptions, the following statements are equivalent:

1. The compactified law of \(\Psi\) is invariant under all \(O(4)\) rotations of \(S^3\).
2. For every real spherical polynomial \(h\), \(\mathcal W_a(h)\to0\) along the same specified mesh sequence.
3. The law of \(\Phi\), with its covariance-continuous extension, is covariant under the full Euclidean Möbius group with scalar dimension \(\Delta\).

It is enough in item 2 to take restrictions of polynomials in four coordinates with rational coefficients. This is a fixed countable family; no mesh-dependent source selection is involved.

Here is the proof, including the law-level steps. Uniform moments and (7) imply

\[
\mathcal W_a(h)\longrightarrow
\mathcal W(h):=\mathbb E[\Psi(Jh)e^{i\Psi(h)}].
\tag{17}
\]

The covariance bound makes \(\mathcal W\) continuous in the \(C^1\) topology: the difference at \(h,k\) is bounded by
\(\|\Psi(J(h-k))\|_2+\|\Psi(Jk)\|_2\|\Psi(h-k)\|_2\).
Spherical polynomials with rational coefficients are dense in that topology. Thus item 2 implies \(\mathcal W(h)=0\) for every smooth \(h\). For \(h_t=h\circ R_t\), differentiation under expectation is legitimate in \(L^2\), and

\[
\frac d{dt}\mathbb E e^{i\Psi(h_t)}
=i\mathcal W(h_t)=0.
\tag{18}
\]

Characteristic functionals determine the distribution law, so it is invariant under \(R_t\). The assumed Euclidean rotations give invariance under the spatial \(O(3)\) fixing the fourth coordinate. Conjugating the generator \(J_{14}\) by this subgroup gives \(J_{24}\) and \(J_{34}\); together with the spatial rotations these generate \(SO(4)\). Spatial reflections then give all \(O(4)\). Conversely, item 1 immediately differentiates to item 2.

The sphere reflection \((u_1,u_2,u_3,u_4)\mapsto(u_1,u_2,u_3,-u_4)\) corresponds to Euclidean inversion \(x\mapsto x/|x|^2\). For a compact test supported away from zero, substitution in (6) gives exactly the Kelvin test

\[
K_\Delta f(x)=|x|^{2\Delta-6}f(x/|x|^2).
\tag{19}
\]

Thus item 1 gives Kelvin covariance. Similarities and inversion generate the full Möbius group on its permitted finite domain, proving item 3. Conversely, Möbius covariance transports through the smooth local charts (4); every sphere rotation is a Euclidean Möbius transformation in these charts. The cap cutoff estimate (7), or its equivalent small-cap form \(O(\varepsilon^{6-2\Delta})\), extends the resulting equalities to global sphere tests, giving item 1. This step does not drop the pole. If smooth separated Schwinger representatives are available, equality of the corresponding moment distributions implies precisely the pointwise transformation law in the problem on every allowed distinct-point tuple.

The same reasoning works when item 3 is initially stated for all moment distributions: the Ising Wick bound supplies entire characteristic functionals, so their mixed moments determine their laws. A statement only about the two-point function is insufficient.

## First nonautomatic order

Entire-source integrability permits expansion of (17). Global spin-flip symmetry leaves the conditions

\[
\mathbb E[\Psi(Jh)\Psi(h)^{2k-1}]=0,
\qquad k\ge1,
\tag{20}
\]

for every real spherical polynomial \(h\). Conversely this whole hierarchy gives \(\mathcal W(h)=0\). One may extract the coefficients by replacing \(h\) by \(th\); the required identity holds for every real \(t\), and the resulting entire function has a unique Taylor series.

The \(k=1\) identity follows already from rotational invariance of the covariance (11). At \(k=2\), Gaussian pairings also have zero derivative. Therefore the first additional condition is the original connected response

\[
\lim_a\kappa_4\bigl(\Psi_a(Jh),\Psi_a(h),\Psi_a(h),\Psi_a(h)\bigr)=0.
\tag{21}
\]

A vanishing fourth response alone does not prove the hierarchy at \(k\ge3\). A Gaussian field with covariance (11) satisfies the entire hierarchy automatically, so this route also cannot by itself prove non-Gaussianity. Its precise remaining task is an all-order bound on (13), or an identity implying its vanishing, for the unchanged critical lattice source. The covariance, compactification, and tail control have removed no part of that mathematical obligation.
