# Algebraic obstruction to higher rotation

This note isolates a limitation of the conditional result in [point-operator-rotation.md](point-operator-rotation.md). It gives a bounded analytic random scalar field with low-order rotations, positive moments, the pairing and fourth-defect bounds below, and the same order-dependent angular growth bound, but with higher anisotropy. **It fails stationarity, reflection positivity, and covariance decay.** It is not a counterexample under the full round-cone and spatial hypotheses, or to the critical Ising problem. No general GKS or FKG inequality is asserted.

## Construction

Fix \(1/2<\Delta<1\), and put \(k_0=\lceil2/\Delta\rceil\), \(n_0=2k_0\). Here \(\Delta\) parametrizes the angular bound; it is not a scaling dimension of this field. Thus \(n_0=6\) or \(8\), \(n_0\Delta\ge4\), and every even \(n<n_0\) satisfies \(n\Delta<4\). Let \(\nu\) be uniform probability measure on \([1,11/10]\), and form the orthogonal residual in \(L^2(\nu)\):

\[
V=\operatorname{span}\{r^4,r^6,\ldots,r^{2k_0-2}\},\qquad
q_0=r^{2k_0}-P_Vr^{2k_0},\qquad q=q_0/\|q_0\|_\infty.
\]

Distinct monomials are independent on an interval, so \(q_0\ne0\), \(|q|\le1\), and

\[
\int q(r)r^{2k}\,d\nu=0\quad(2\le k<k_0),\qquad
c:=\int q(r)r^{2k_0}\,d\nu
=\|q_0\|_2^2/\|q_0\|_\infty>0.
\tag{1}
\]

For uniform spherical measure \(\omega\), set

\[
h(u)=\frac52\left(u_1^4+u_2^4+u_3^4-\frac35\right),\qquad u\in S^2.
\]

Its homogeneous extension is harmonic, since \(\nabla^2(\sum x_i^4-\frac35|x|^4)=0\). Hence \(h\) is orthogonal to every spherical polynomial of degree below four. It has mean zero, range \([-2/3,1]\), and signed-permutation symmetry. Give \((R,U)\) density \(1+\frac12q(r)h(u)\) relative to \(\nu\otimes\omega\). This is a probability density between \(1/2\) and \(3/2\). With \(X=RU\), an independent symmetric sign \(Z\), and \(b=1/11\), define

\[
v(x)=\frac{x}{\sqrt{1+|x|^2}},\qquad
\Phi(x)=Z[1+bX\cdot v(x)].
\tag{2}
\]

This actual random field has bounded real-analytic sample functions, defines a law on \(\mathcal S'\), has every tempered moment, and satisfies ordinary polynomial moment positivity, spin-flip symmetry, and cubic symmetry. Its smeared moments obey \(|S_n(f_1,\ldots,f_n)|\le(11/10)^n\prod_i\|f_i\|_1\); moment indeterminacy is absent.

## Rotation and angular bound

Write \(S_n(x)=\mathbb E\prod_i\Phi(x_i)\). Odd moments vanish. For even \(n<n_0\), expand (2). In the density perturbation, a term with \(j\) factors of \(X\) vanishes by parity if \(j\) is odd, by spherical orthogonality if \(j<4\), and by (1) for every remaining \(j\le n\). These moments therefore equal those of the unperturbed rotationally invariant law. In particular, \(S_2,S_4\) rotate.

For distinct positive \(a_j\), set \(\lambda_j=a_j/\sqrt{1+a_j^2}\). At the first possible order, the anisotropic contribution to \(S_{n_0}(a_1e,\ldots,a_{n_0}e)\) is

\[
\frac12b^{n_0}c\left(\prod_j\lambda_j\right)F_{k_0}(e),
\qquad
F_k(e)=\int h(u)(u\cdot e)^{2k}\,d\omega(u).
\tag{3}
\]

The spherical average of \(F_k(e)\) is zero. However, conditioning on \(u_1=t\) gives \(\mathbb E[h(U)\mid U_1=t]=(35t^4-30t^2+3)/8\), and therefore

\[
F_k(e_1)=\frac18\left(\frac{35}{2k+5}-\frac{30}{2k+3}+\frac3{2k+1}\right)
=\frac{4k(k-1)}{(2k+1)(2k+3)(2k+5)}>0.
\]

Thus (3) is nonconstant in direction, even at pairwise distinct points.

For a coordinate-plane rotation \(R_\theta\), every angular function \(S_n(R_\theta x_1,\ldots,R_\theta x_n)\) extends to an entire trigonometric polynomial. For real \(\theta\), moving the rotation from the arguments to \(U\) places all angular dependence in \(h(R_\theta U)\); its degree is at most four and its period is \(\pi/2\). Consequently only frequencies \(0,\pm4\) occur. The identity extends to complex \(\theta\); the complex orbit uses \(v(R_\theta x)=R_\theta v(x)\), with fixed denominator. Below \(n_0\) the function is constant, and for every even \(n\ge n_0\),

\[
|S_n(R_{\alpha+i\beta}x_1,\ldots,R_{\alpha+i\beta}x_n)|
\le C_{n,x}e^{4|\beta|}
\le C_{n,x}e^{n\Delta|\beta|}.
\tag{4}
\]

The same angular growth threshold and its low-order mode elimination therefore coexist with higher anisotropy and a positive probability law.

## Pairing and defect

Put \(\ell=9/10\), \(u=11/10\). The positive amplitude \(Y(x)=1+bX\cdot v(x)\) lies in \([\ell,u]\). Thus \(C(x,y)=S_2(x,y)\ge\ell^2\) and \(0\le S_{2m}\le u^{2m}\). For the covariance pairing sum \(W_{2m}\), with \(W_0=1\),

\[
W_{2m}\ge(2m-1)!!\,\ell^{2m}\ge u^{2m}\quad(m\ge2).
\]

The last inequality follows from \((u/\ell)^4<3\) and induction using \((u/\ell)^2<2m+1\). Hence \(D_{2m}:=W_{2m}-S_{2m}\ge0\), and all nonnegative-test pairing inequalities hold.

In fact \(D_4\ge\delta W_4\), where

\[
\delta=1-\frac{u^4}{3\ell^4}=\frac{5042}{19683}>\frac29.
\]

Selecting two pairs inside each complete pairing gives

\[
\sum_{|Q|=4}W_4(x_Q)W_{2m-4}(x_{Q^c})
=\binom m2 W_{2m}(x).
\]

For \(m\ge3\), \((3/2)\delta\binom m2\ge1\), so

\[
0\le D_{2m}(x)\le
\frac32\sum_{|Q|=4}D_4(x_Q)W_{2m-4}(x_{Q^c}).
\tag{5}
\]

For \(m=2\) this is immediate. These pointwise inequalities integrate to arbitrary tuples of nonnegative Schwartz tests, since the quartet and its complement use disjoint variables. Thus the quantitative fourth-defect upper bound also does not propagate rotational symmetry by itself.

## Excluded hypothesis and implication

With \(\sigma^2=\mathbb ER^2/3>0\), spherical orthogonality gives

\[
C(x,y)=1+b^2\sigma^2v(x)\cdot v(y).
\]

Its diagonal depends on \(|x|\), so the law is not stationary, and its covariance does not decay. For reflection \(\vartheta\) in \(x_1=0\), choose real smooth compact \(f\) supported in \(x_1>0\), even in both transverse coordinates, with \(\int f=0\) and \(a=\int f v_1\ne0\). A difference of equal-mass transversely symmetric bumps at two different positive times has these properties. Then

\[
\mathbb E[\Phi(\vartheta f)\Phi(f)]=-b^2\sigma^2a^2<0.
\]

There is no reflection-positive reconstruction, spectral cone, or claimed ordered-tube estimate here. The example rules out an implication using only ordinary scalar moment positivity, the displayed Ising pairing and defect inequalities, and the angular bounds. The subsequent [endpoint-cluster bootstrap](higher-rotation-bootstrap.md) does prove propagation under the full stated spatial hypotheses and global covariance bound. Its exact OS cluster-norm identity uses the reflection-positive structure absent from this example.

There is one stronger sufficient condition: if the fourth defect vanishes, (5), or the corresponding Ising defect inequality, forces every higher even moment to be its Wick sum. A rotational covariance then gives all-order rotations. Rotation invariance of a nonzero fourth defect is substantially weaker than that condition. Likewise, invariance through order four makes rotations isometric on the polynomial subspace of degree at most two; that subspace need not be dense, even for a Gaussian field.

## Review

On 2026-09-29, an independent reviewer completed a written review of the full final note and passed every construction, cancellation, angular bound, pairing and defect inequality, and stated limitation, with no mathematical correction required. The root agent subsequently read the complete note and also returned PASS. These reviews certify the algebraic obstruction stated here; they do not certify a conclusion under the excluded spatial and spectral hypotheses.
