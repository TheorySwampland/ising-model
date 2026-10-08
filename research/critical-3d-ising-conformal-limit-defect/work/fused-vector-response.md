# Fused vector response and its second contact subtraction

Research date: 2026-10-08. The elementary two-component vector has a pointwise constant length. Its component-traced fourth cumulant with two coincident pairs is therefore exactly a negative covariance square. Two independent copies of the actual twist state realize that square as the covariance of a bounded scalar observable. This fused replica channel has an inverse-fourth-power covariance bound and finite inverse-gap moments below order four, including the second moment that remains open for the native vector.

At displacement normalization its quadratic response requires two explicit local subtractions. After these subtractions the remaining quadratic form is nonnegative and has a common subsequential limit determined by the square of the already constructed noncontact kernel. This is a statement about an actual replica observable and its renormalized covariance, not a convergence theorem for its unmodified random field or a native shape Ward operator.

## Exact constant length

Retain the original straight-twist state \(\mu_\eta\), fixed normalization \(b=\sinh(2\beta_c)/(2q_0)\), and vector
\[
V_x(k)=b(E_R(k)+E_L(k)),\qquad
V_y(k)=b(E_B(k)-E_T(k)).
\]
Set \(v=2b\). The four plaquette energies obey \(E_RE_L=E_BE_T\), so pointwise
\[
\boxed{V_x(k)^2+V_y(k)^2=v^2.}
\tag{1}
\]
In fact the vector takes values in \(\{(v,0),(-v,0),(0,v),(0,-v)\}\). Its compensated square symmetry makes these four single-site probabilities equal.

The [joint vector theorem](vector-joint-contact.md) gives
\[
\mu_\eta V_\alpha(k)=0,\qquad
\operatorname{Cov}(V_\alpha(i),V_\beta(j))
=\delta_{\alpha\beta}C(|i-j|),
\quad C(0)=v^2/2,
\quad 0\le C(n)\le A n^{-2}\quad(n\ge1).
\tag{2}
\]
The positive longitudinal spectral representation is
\(C(n)=\int_{[0,1]}\lambda^n\,d\rho(\lambda)\).
The fixed constant \(A\) is the existing infrared covariance constant.

For centered variables, the fourth cumulant with repeated pairs is their square covariance minus twice the square of their covariance. Summing its two component indices and using (1)–(2) gives the exact fused response
\[
\boxed{
-\sum_{\alpha,\beta\in\{x,y\}}
\operatorname{cum}\bigl(V_\alpha(i),V_\alpha(i),
V_\beta(j),V_\beta(j)\bigr)
=4C(|i-j|)^2.
}
\tag{3}
\]
This includes \(i=j\). No Gaussian approximation is used. The constant-length terms cancel before a bound is taken.

## An actual two-replica channel

Take two independent configurations with law \(\mu_\eta\), and define
\[
W(k)=V^{(1)}(k)\cdot V^{(2)}(k).
\]
This is a bounded original-spin observable on the disjoint union of the two Ising systems. Independence and (2) give
\[
\boxed{
\mathbb E W(k)=0,\qquad
\Gamma(n):=\mathbb E[W(0)W(n)]=2C(n)^2,\qquad
\Gamma(0)=v^4/2,\qquad
0\le\Gamma(n)\le2A^2n^{-4}.
}
\tag{4}
\]
Thus (3) is twice this actual replica covariance. The longitudinal spectral measure is explicitly
\[
\rho_W=2\,(\lambda,\mu\mapsto\lambda\mu)_*(\rho\otimes\rho),
\qquad
\Gamma(n)=\int_{[0,1]}\lambda^n\,d\rho_W(\lambda).
\tag{5}
\]

For every \(0<\alpha<4\),
\[
\boxed{\int_{[0,1]}(1-\lambda)^{-\alpha}\,d\rho_W(\lambda)<\infty.}
\tag{6}
\]
Indeed, for \(0<\varepsilon\le1/2\), taking \(n=\lfloor\varepsilon^{-1}\rfloor\) in (4) bounds \(\rho_W([1-\varepsilon,1])\) by a constant times \(\varepsilon^4\). Layer cake proves (6). Equivalently, the positive power-series coefficients of \((1-\lambda)^{-\alpha}\) grow as \(n^{\alpha-1}\), and (4) makes their integral summable. In particular the actual channel has finite second and third inverse-gap moments. This does not compare \(\rho_W\) from below with the native measure \(\rho\) near one.

Define the finite constants
\[
\chi_W=\Gamma(0)+2\sum_{n\ge1}\Gamma(n)>0,\qquad
M_2=\sum_{n\ge1}n^2\Gamma(n)<\infty.
\tag{7}
\]
The spectral expression for \(M_2\) is
\(\int\lambda(1+\lambda)(1-\lambda)^{-3}\,d\rho_W(\lambda)\).

## Exact discrete local subtraction

For a real scalar Schwartz function \(f\), write \(f_a(k)=f(ak)\),
\[
Y_a(f)=\sum_k f_a(k)W(k),\qquad
\Delta_n f_a(k)=f_a(k+n)-f_a(k).
\]
All these sums are well defined, and \(Y_a(f)\) is bounded at each fixed mesh. Covariance summability gives
\[
\operatorname{Var}Y_a(f)
=\chi_W\sum_k f_a(k)^2-\sum_{n\ge1}\Gamma(n)\|\Delta_n f_a\|_{\ell^2}^2.
\tag{8}
\]
Use the exact sampled contact and discrete-gradient counterterms to define
\[
\boxed{
\mathcal R_a(f)=a^{-2}\left[
\operatorname{Var}Y_a(f)-\chi_W\sum_k f_a(k)^2
+M_2\|\Delta_1 f_a\|_{\ell^2}^2
\right]
=a^{-2}\sum_{n\ge1}\Gamma(n)
\left[n^2\|\Delta_1 f_a\|_{\ell^2}^2-\|\Delta_n f_a\|_{\ell^2}^2\right]
\ge0.
}
\tag{9}
\]
The factor \(a^{-2}\) is the variance factor for the displacement-normalized raw field \(a^{-1}Y_a\). Positivity follows from the telescoping sum for \(\Delta_n f_a\) and Cauchy–Schwarz. It does not rely on the sign of a Taylor remainder.

The exact difference identity, for \(g=\Delta_1 f_a\), is
\[
n^2\|g\|_2^2-\left\|\sum_{j=0}^{n-1}T^jg\right\|_2^2
=\frac12\sum_{j,l=0}^{n-1}\|T^jg-T^lg\|_2^2.
\tag{10}
\]
The shift \(T\) is unitary on \(\ell^2(\mathbb Z)\). A second telescoping estimate and
\(\sum_{j,l=0}^{n-1}(j-l)^2=n^2(n^2-1)/6\) imply
\[
0\le n^2\|\Delta_1 f_a\|_2^2-\|\Delta_n f_a\|_2^2
\le\frac{n^2(n^2-1)}{12}\|\Delta_1^2f_a\|_2^2.
\]
The fundamental theorem of calculus gives
\[
\|\Delta_1 f_a\|_2^2\le a\|f'\|_2^2,\qquad
\|\Delta_1^2 f_a\|_2^2\le a^3\|f''\|_2^2.
\tag{11}
\]
For the second inequality, write each difference as the integral of \(f'(x+a)-f'(x)\) over one sampling cell, sum those cells, and use the \(L^2\) translation bound for \(f'\).

Equations (4), (10)–(11) give uniform small- and large-separation controls. For \(0<a\le1/2\), \(0<\delta\le1\), and \(M\ge1\),
\[
\boxed{
\begin{aligned}
a^{-2}\sum_{1\le n\le\delta/a}\Gamma(n)
[n^2\|\Delta_1 f_a\|_2^2-\|\Delta_n f_a\|_2^2]
&\le \frac{A^2}{6}\delta\|f''\|_2^2,\\
a^{-2}\sum_{n>M/a}\Gamma(n)
[n^2\|\Delta_1 f_a\|_2^2-\|\Delta_n f_a\|_2^2]
&\le\frac{4A^2}{M}\|f'\|_2^2.
\end{aligned}}
\tag{12}
\]
In particular \(\mathcal R_a(f)\le C A^2(\|f'\|_2^2+\|f''\|_2^2)\). The counterterms in (9) are retained exactly at finite mesh; no uncontrolled replacement by a continuum derivative is made inside an \(a^{-2}\) subtraction.

## Common subsequential finite part

Use the actual positive Laplace interpolation and spectral subsequences of [the native noncontact theorem](../msg/vector-noncontact-response.md). Along any of its common subsequences,
\[
k_a(r)=a^{-2}c(r/a)\longrightarrow k(r)
\quad\text{in }C^\infty_{\rm loc}((0,\infty)),
\qquad 0\le k(r)\le A/r^2.
\]
At integer samples, \(c(n)=C(n)\). Hence the rescaled replica kernel satisfies
\[
a^{-4}\Gamma(n)=2k_a(an)^2.
\tag{13}
\]

For \(r=an\), put
\[
R_a(r)=a[n^2\|\Delta_1f_a\|_2^2-\|\Delta_n f_a\|_2^2].
\]
Uniformly on compact positive \(r\)-intervals,
\[
R_a(r)\longrightarrow r^2\|f'\|_2^2-\|f(\cdot+r)-f\|_2^2.
\tag{14}
\]
For the first term, \(a^{-1}\|\Delta_1f_a\|_2^2\) is the squared norm of the cell-average approximation to \(f'\); its error from \(\|f'\|_2^2\) is at most \(a^2\|f''\|_2^2\). For the second, the sampling error for the squared translated difference is at most \(8a\|f\|_2\|f'\|_2\), uniformly in \(r\). These facts prove (14).

On a fixed compact positive interval, (9) is the Riemann sum
\(a\sum_n2k_a(an)^2R_a(an)\).
Equation (12) controls the omitted small and large intervals uniformly. Therefore
\[
\boxed{
\mathcal R_a(f)\longrightarrow
\mathcal R_k(f):=
2\int_0^\infty k(r)^2
\left[r^2\|f'\|_2^2-\|f(\cdot+r)-f\|_2^2\right]\,dr
\ge0.
}
\tag{15}
\]
The limit holds for every real Schwartz \(f\) along the same native spectral subsequence. Polarization gives all mixed quadratic forms. The bracket is nonnegative by the translation inequality. It is at most \(r^4\|f''\|_2^2/12\) near zero and at most \(r^2\|f'\|_2^2\) everywhere, which also proves direct integrability of (15).

For two compactly supported tests separated by a positive gap, the sampled contact and discrete-gradient cross terms vanish for all sufficiently small \(a\). Their mixed finite part is consequently the actual separated covariance limit
\[
\boxed{
\lim_a a^{-2}\operatorname{Cov}(Y_a(f),Y_a(g))
=\int_{\mathbb R^2} f(x)g(y)\,2k(|x-y|)^2\,dx\,dy.
}
\tag{16}
\]
This statement retains the specified separated-support hypothesis; a touching-support finite-part extension is not needed here.

The quadratic form (15) is continuous, nonnegative and translation invariant. Let \(f\) have compact support in the positive half-line a positive distance from zero, and put \(\vartheta f(x)=f(-x)\). Writing \(k(r)=\int e^{-Er}\,d\nu_*(E)\), its polarized form obeys
\[
\mathcal R_k(\vartheta f,f)
=2\int\left|\int_0^\infty f(x)e^{-Ex}\,dx\right|^2
\,d(\nu_* * \nu_*)(E)\ge0.
\]
Indeed \(2k(x+y)^2\) is the Laplace kernel of twice this convolution measure. This proves reflection positivity of the separated two-point finite part, including finite reflected quadratic sums. It does not assert a nonnegative pairing between arbitrary distinct tests or specify higher renormalized Schwinger functions.

## Full-limit criterion and homogeneous kernel

Full-mesh convergence of \(\mathcal R_a(f)\) for every real Schwartz \(f\) is equivalent to existence of \(\kappa=\lim_n n^2C(n)\). One direction follows from the native theorem and (15). Conversely, polarization and disjoint compact tests in (16) identify every positive-distance value of every kernel cluster point \(2k^2\). Such tests therefore make that kernel unique. Since \(k\ge0\), the native kernel is unique too; the exact native mesh-rescaling identity then forces \(k(r)=\kappa/r^2\).

Likewise, for any fixed nonzero real Schwartz \(f\),
\[
\boxed{
\mathcal R_a(f)\longrightarrow0
\quad\Longleftrightarrow\quad n^2C(n)\longrightarrow0.
}
\tag{17}
\]
For the implication from a vanishing form to a vanishing native tail, every nonzero positive native Laplace kernel is strictly positive at all positive separations. The bracket in (15) is strictly positive for every \(r>0\) when \(f\ne0\): Fourier transformation reduces this to \(r^2\xi^2>2(1-\cos(r\xi))\) for \(\xi\ne0\). Thus a zero limit of one such form forces every spectral cluster kernel to vanish. Compactness then gives \(k_a(1)\to0\), and its samples \(a=1/n\) prove the stated native tail condition.

When the full limit exists, the Fourier convention
\(\widehat f(\xi)=\int e^{-i\xi x}f(x)\,dx\) gives
\[
\boxed{
\mathcal R_\kappa(f)
=\frac{\pi\kappa^2}{3}
\int_{\mathbb R}|\xi|^3|\widehat f(\xi)|^2\,\frac{d\xi}{2\pi}.
}
\tag{18}
\]
Indeed
\(\int_0^\infty[u^2-2+2\cos u]u^{-4}\,du=\pi/6\),
by two integrations by parts and the elementary integral
\(\int_0^\infty(1-\cos u)u^{-2}\,du=\pi/2\).
The separated kernel is \(2\kappa^2/|x-y|^4\). If \(\kappa>0\), then \(n^4\Gamma(n)\to2\kappa^2\), and the fourth inverse-gap moment of \(\rho_W\) diverges. No existence or positivity of the actual \(\kappa\) is established.

## Scope and review

The exact fused trace was identified during the independent contact-strength investigation and then reconstructed directly from the plaquette energies. The new replica observable, spectral comparison, exact second local subtraction, uniform tail estimates and finite-part limit are proved here. The actual scalar \(W\) is a fixed bounded local observable on two independent copies; the nonnegative renormalized covariance is not itself a subtraction operation on random variables, and no law limit for \(a^{-1}Y_a\) is claimed.

The native vector's second inverse-gap endpoint and noncontact tail remain open. Fusing the replica channel changes the observable and does not resolve either question by comparison. Nor does a connected cumulant with repeated microscopic legs supply the original four separately smeared bulk legs. The [source derivation](../msg/fused-vector-response.md) and this canonical version passed the [independent actual-file review](../msg/fused-vector-response-review.md), which reconstructed all eighteen equations, the reflected self-pairing, and the exact full-limit and one-test-zero quantifiers. Two wording clarifications are incorporated; no formula required correction.
