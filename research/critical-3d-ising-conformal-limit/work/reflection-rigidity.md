# Reflection rigidity

Written 2026-09-29. This note proves a planar rigidity theorem and radiality in two explicitly restricted classes of homogeneous spectral densities, using reflection positivity across the mirrors inherited from the nearest-neighbor cubic lattice. It does not prove radiality of an arbitrary three-dimensional scaling-limit covariance, and it constructs no nonradial comparison covariance in the target dimension range satisfying every inherited mirror condition.

The subsequent [joint-continuation argument](mirror-radiality.md) proves the broader continuous-density theorem. Together with the [homogeneous Fourier calculation](homogeneous-spectral-density.md), it forces a Riesz covariance for any nonzero full pure-power Ising covariance limit. The more general [spectral regularity lemma](spectral-density-regularity.md) also removes the density assumption when the full covariance satisfies the stated spatial power bound. The restricted proofs below are retained as intermediate results.

## Question and mirror

Let \(C\) be a translation-invariant real covariance on \(\mathbb R^3\), homogeneous of position degree \(-p\), where \(1<p<2\). Write

\[
s=\frac{3-p}{2}\in(1/2,1).
\]

When its Fourier transform is a density \(F\), that density is homogeneous of degree \(-2s\). Cubic symmetry means invariance under signed coordinate permutations. The additional reflection positivity under consideration is

\[
\iint\overline{f(x)}C(x-\theta_ny)f(y)\,dx\,dy\ge0,
\qquad \operatorname{supp}f\subset\{x:n\cdot x>0\},
\tag{1}
\]

for normals

\[
n=e_i,\qquad n=(e_i\pm e_j)/\sqrt2.
\tag{2}
\]

These are all genuine inherited conditions. For a diagonal mirror, the lattice sites fixed by the reflection separate the two sides of the nearest-neighbor graph. Conditioning on those spins makes the two sides independent and reflected copies, expressing (1) as an expectation of a square. A reflection-invariant finite free box establishes the identity before the prescribed infinite-volume limit. Field convergence then passes it to smooth tests strictly inside the corresponding continuum half-space. Coordinate mirrors have the usual reflection-positivity construction. Translations give their affine versions once continuum translation invariance is known.

The restricted coordinate-mirror comparison in [the rotation-response note](rotation-response-route.md#reflection-comparison-and-its-boundary) does not satisfy all of (2). Consequently it cannot settle the question in this note.

## One-dimensional consequence

The following elementary reduction is sufficient for the two classes below. Assume that \(F(qn+k)\), \(k\perp n\), is continuous away from zero, nonnegative, even in \(q\), and bounded by

\[
F(qn+k)\le A(q^2+|k|^2)^{-s}.
\tag{3}
\]

For fixed nonzero transverse momentum \(k\), define its partial Fourier transform

\[
h_k(t)=\int_{\mathbb R}e^{iqt}F(qn+k)\,\frac{dq}{2\pi}.
\]

The condition \(2s>1\) makes this a continuous bounded function tending to zero at infinity. Fourier transformation in the transverse variables of (1) gives positivity of \(h_k(t+u)\) for almost every \(k\). The bound (3) gives continuity in \(k\ne0\), uniformly in \(t\), so the same positivity holds for every such \(k\). This continuity step permits the coordinate-plane restrictions used below, despite their being null sets in the transverse momentum plane.

The one-dimensional reflection-positive representation then gives

\[
h_k(t)=\int_{[0,\infty)}e^{-\lambda|t|}\,d\mu_k(\lambda),
\qquad \mu_k\ge0.
\]

Here the measure is finite because \(h_k\) is continuous at zero, and its mass at zero vanishes because \(h_k(t)\to0\). A primary reference is [Neeb–Ólafsson, Proposition 3.1, arXiv:1206.2039v2](https://arxiv.org/html/1206.2039v2#S3.SS1). Fourier transformation of each exponential therefore yields a Stieltjes representation

\[
F(qn+k)=S_k(q^2),\qquad
S_k(z)=\int_{[0,\infty)}\frac{d\rho_k(t)}{z+t},
\quad \rho_k\ge0.
\tag{4}
\]

This implies holomorphy off \(( -\infty,0]\). It also implies the finite-threshold bound

\[
|S_k(-b+i\varepsilon)|\le C_{b,k}(1+|\varepsilon|^{-1}),
\qquad b>0,\quad 0<|\varepsilon|\le1.
\tag{5}
\]

Indeed, the measure has finite mass on every compact interval, and its tail is integrable against \((1+t)^{-1}\). Split the integral at a fixed point larger than \(2b+1\); bound the compact part by its mass divided by \(|\varepsilon|\), and the tail by a constant times its weighted mass.

## Planar theorem

**Proposition.** Let \(F:\mathbb R^2\setminus\{0\}\to(0,\infty)\) be continuous, even, and homogeneous of degree \(-2s\), where \(0<s<1\). Suppose its normal fibers are Stieltjes functions of squared normal momentum for two normals making an angle \(\theta\) with \(\sin(2\theta)\ne0\). Then \(F(k)=b|k|^{-2s}\).

This statement assumes the fiber representations directly; when \(s>1/2\), the preceding reflection-positive reduction supplies them. Here is a proof without a polynomial assumption. Write

\[
n_\phi=(\cos\phi,\sin\phi),\qquad
\tau_\phi=(-\sin\phi,\cos\phi),\qquad
f_\phi(t^2)=F(tn_\phi+\tau_\phi),
\]

for \(\phi=0,\theta\). The complex angular coordinate and its inverse are

\[
w=\frac{k_1+ik_2}{k_1-ik_2},\qquad
t_\phi(w)=i\frac{e^{-2i\phi}w+1}{e^{-2i\phi}w-1}.
\]

On \(D_\phi=\mathbb C\setminus e^{2i\phi}\mathbb R\), define

\[
H_\phi(w)=\bigl(t_\phi(w)^2+1\bigr)^s
f_\phi\bigl(t_\phi(w)^2\bigr).
\tag{5a}
\]

Both factors are holomorphic there, using the power branch positive on positive real numbers: \(t_\phi\) has nonzero real part, so its square avoids the nonpositive real cut, and its square plus one avoids the corresponding power cut. On the physical unit circle, \(H_\phi\) is the value of \(F\) on the associated unit direction. Homogeneity gives the normalization; evenness removes the ambiguity between opposite directions. The two chart functions consequently agree on a unit-circle arc in every component of \(D_0\cap D_\theta\). The identity theorem glues them to a holomorphic function \(H\) on \(\mathbb C^\times\), since their two cut lines meet only at zero.

The Stieltjes representation, with its finite value at \(1\), implies \(|f_\phi(z)|\le C/|z+1|\) when \(z\) approaches \(-1\) nontangentially to the real axis. This follows by bounding \((1+\lambda)/|z+\lambda|\) by \(C/|z+1|\) in its positive-measure integral. Now

\[
t_\phi(w)^2+1
=-\frac{4e^{-2i\phi}w}{(e^{-2i\phi}w-1)^2}.
\]

The two distinct cut lines imply

\[
\max\{|\operatorname{Im}w|,
|\operatorname{Im}(e^{-2i\theta}w)|\}\ge c_\theta|w|.
\]

For every sufficiently small \(w\), choose the corresponding chart. Its Stieltjes argument then approaches \(-1\) nontangentially with uniform constants. Equation (5a) gives \(|H(w)|\le C|w|^{s-1}\). Since \(1-s<1\), Laurent coefficient estimates show that the singularity at zero is removable. The same argument at infinity gives \(|H(w)|\le C|w|^{1-s}\). An entire function with this sublinear growth is constant by the Cauchy derivative estimate. This proves the proposition.

If a three-dimensional density is continuous and positive away from zero, homogeneous of the target degree, and satisfies all the mirror conditions, the proposition applies to every plane spanned by two nonorthogonal allowed normals. The normals in (2) give exactly seven distinct planes: the three coordinate planes and the four planes perpendicular to body diagonals. The restrictions of \(F\) to all seven planes are radial, with a common amplitude because any two such planes meet in a nonzero line.

This conclusion alone does not determine the density elsewhere. For example, the smooth cubic-invariant angular function

\[
A(k)=\frac{(k_1k_2k_3)^2
\displaystyle\prod_{\varepsilon_2,\varepsilon_3=\pm1}
(k_1+\varepsilon_2k_2+\varepsilon_3k_3)^2}
{(k_1^2+k_2^2+k_3^2)^7}
\]

vanishes on all seven planes and is nonzero elsewhere. Hence \(|k|^{-2s}(1+\varepsilon A(k))\), \(\varepsilon>0\), has the required radial restrictions but is globally nonradial. It is **not** claimed reflection positive; indeed the finite angular theorem below rules that out. Its role is only to show why seven planar restrictions alone do not prove global radiality.

## Polynomial denominator theorem

**Proposition.** Let \(m\ge1\), and let \(P\) be a real homogeneous polynomial of degree \(2m\), strictly positive away from the origin and invariant under signed coordinate permutations. Suppose the covariance with spectral density

\[
F(k)=P(k)^{-s/m},\qquad 1/2<s<1,
\tag{6}
\]

is reflection positive for every mirror in (2). Then there is \(a>0\) such that

\[
P(k)=a(k_1^2+k_2^2+k_3^2)^m.
\tag{7}
\]

In particular, (6) is radial. This includes arbitrarily high polynomial degree, not only a quartic anisotropy.

**Proof.** Positivity on the unit sphere gives upper and lower bounds for \(P(k)/|k|^{2m}\). Thus (3) holds, and the Stieltjes reduction applies to all nonzero transverse momenta.

For any normal in (2), every zero of the polynomial \(q\mapsto P(qn+k)\) must be on the imaginary \(q\)-axis. Otherwise (6) has a pole or a branch singularity away from that axis, contradicting (4). A positive reciprocal power cannot cancel a polynomial zero, including when the resulting exponent is integral.

First restrict to the momentum plane \(k_3=0\). Let \(\alpha\) be any root of \(P(q,1,0)\). The coordinate-mirror condition gives \(\alpha\in i\mathbb R\). Positivity excludes a zero at \(\alpha=0\), and the leading coefficient \(P(1,0,0)>0\) excludes a projective root at infinity. Under the diagonal change of coordinates

\[
q'=(q-1)/\sqrt2,\qquad r'=(q+1)/\sqrt2,
\]

homogeneity shows that \((\alpha-1)/(\alpha+1)\) is a root ratio for the diagonal-normal fiber. It too must be imaginary. But

\[
\operatorname{Re}\frac{\alpha-1}{\alpha+1}
=\frac{|\alpha|^2-1}{|\alpha+1|^2}.
\]

Hence \(|\alpha|=1\), so the only roots are \(\alpha=\pm i\). Real coefficients give equal multiplicities. With \(a=P(1,0,0)\),

\[
P(q,r,0)=a(q^2+r^2)^m.
\tag{8}
\]

Cubic symmetry gives the corresponding identity on every coordinate plane.

Now write \(P(k)=aQ(k_1^2,k_2^2,k_3^2)\), where \(Q\) is a symmetric homogeneous polynomial of degree \(m\), normalized to have leading coefficient one as a polynomial in its first argument. For \(y,z>0\), the coordinate-mirror condition factors that polynomial as

\[
Q(x,y,z)=\prod_{j=1}^m(x+\lambda_j(y,z)),\qquad \lambda_j>0.
\]

The coefficient of \(x^{m-1}\) is linear in \(y,z\); its restrictions at \(y=0\) and \(z=0\) are fixed by (8). The constant coefficient in \(x\) is likewise fixed by the remaining plane restriction. Therefore

\[
\sum_{j=1}^m\lambda_j=m(y+z),\qquad
\prod_{j=1}^m\lambda_j=(y+z)^m.
\tag{9}
\]

Equality in the arithmetic–geometric mean inequality forces every \(\lambda_j=y+z\). Thus \(Q(x,y,z)=(x+y+z)^m\) for positive \(y,z\), and the polynomial identity holds everywhere. This proves (7). Repeated roots and \(m=1\) cause no exception.

## Finite angular expansion

There is a second rigidity statement requiring only one coordinate mirror. Let \(P_{2m}\) be a nonnegative homogeneous polynomial of degree \(2m\), even in \(k_1\), and suppose

\[
F(k)=\frac{P_{2m}(k)}{(|k|^2)^{m+s}},\qquad 1/2<s<1,
\tag{10}
\]

is reflection positive across the first-coordinate mirror. Then \(P_{2m}(k)=b|k|^{2m}\) for some \(b\ge0\). In particular, a finite cubic-harmonic perturbation of the radial power cannot provide a nonradial counterexample.

To prove this, fix nonzero transverse \(k\), put \(z=q^2\) and \(b_k=|k|^2\), and write

\[
S_k(z)=\frac{R_k(z)}{(z+b_k)^{m+s}},\qquad \deg R_k\le m.
\]

If \(R_k\) has a zero of order \(r\) at \(-b_k\), then along \(z=-b_k+i\varepsilon\) its magnitude has order \(|\varepsilon|^{r-m-s}\). The Stieltjes bound (5) forces \(r\ge m+s-1\), hence \(r\ge m\) because \(r\) is integral and \(0<s<1\). Therefore \(R_k(z)=b(z+b_k)^m\). Its leading coefficient \(b\), the coefficient of \(k_1^{2m}\) in \(P_{2m}\), is independent of the transverse momentum. Polynomial identity then gives the assertion. The zero polynomial is allowed; any nonzero covariance has \(b>0\).

An arbitrary angular function cannot be replaced by its finite harmonic truncations in this argument: reflection positivity of the original covariance does not imply reflection positivity of those truncations.

## Why the dimension restriction matters

All the finite mirror conditions alone do not force radiality at arbitrary homogeneity degree. Start from a radial reflection-positive Gaussian field \(\Phi_0\) with spectral density \(|k|^{-2s_0}\), \(1/2<s_0<1\), and define

\[
\Psi=(\partial_1^4+\partial_2^4+\partial_3^4)\Phi_0.
\]

Its spectral density is

\[
F_\Psi(k)=(k_1^4+k_2^4+k_3^4)^2|k|^{-2s_0},
\tag{11}
\]

which is positive, homogeneous, cubic invariant, and nonradial. The differential operator commutes with every mirror in (2) and preserves half-space test support. Applying (1) for \(\Phi_0\) to the differentiated test proves every required mirror positivity for \(\Psi\), including affine mirrors. It defines a Gaussian tempered distribution.

However, \(\Delta_\Psi=\Delta_0+4\), so its position homogeneity is between \(-10\) and \(-9\), far outside the target degree interval \(-p\in(-2,-1)\). Pointwise nonnegativity of its separated covariance is also not asserted. This is a check against dropping the low-dimension and Ising-positivity requirements, not a counterexample to the question posed above. The ultraviolet growth in (11) also means that its normal fibers do not satisfy the integrability hypothesis behind (4) without contact-term subtraction.

## Remaining classification and review

Neither polynomial form (6) nor finite angular form (10) follows from the Ising scaling hypotheses. Even the existence of a smooth angular Fourier density should not be silently substituted for the weaker statement that the Fourier transform is a positive homogeneous tempered measure. The arguments here rule out two broad families of trial counterexamples; they do not classify that general measure.

The planar theorem alone does not remove this gap: a generic complex momentum in three dimensions has an additional transverse component, and complex homogeneity does not automatically move it between the real-transverse fibers. The subsequent [mirror theorem](mirror-radiality.md) resolves that continuation step through a joint logarithmic strip bound, under the displayed spectral power bound. No low-dimension nonradial covariance satisfying its hypotheses was constructed. An arbitrary positive homogeneous tempered measure without the additional regularity or covariance bound remains outside the statements of this preliminary note.

Independent review checked the planar chart gluing and its growth estimates, as well as the full polynomial-denominator argument, including continuity from almost every fiber to coordinate-plane fibers, the diagonal projective-root transformation, and the arithmetic–geometric mean equality. Full written review also checked the finite angular argument and differentiated-field scope. These statements are retained separately so that none is mistaken for the missing general classification. No continuum action, rotation covariance, or finite polynomial form is asserted for the Ising limit.
