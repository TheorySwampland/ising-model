# Exact obstruction to uniform free-layer domination

Research date: 2026-10-08. This record concerns a proposed bound comparing the spin two-point function of the spatially folded signed model with the free Ising model on one isolated folded layer, at the same coupling. The exact signed rung pattern already defeats the constant-one comparison on a finite cube. Extending that cube longitudinally defeats every fixed comparison constant uniformly over finite tube boxes, including at the three-dimensional critical coupling.

This is an obstruction to a **uniform finite-domain comparison**. It does not disprove a separately proved comparison in the infinite three-dimensional half-space, where transverse width tends to infinity and additional geometry may matter. It also does not invalidate comparison to the full three-dimensional ferromagnet used in [replica-localization.md](../work/replica-localization.md).

The exact algebra is reproducible with [finite-halfspace-obstruction-check.py](../work/finite-halfspace-obstruction-check.py):

```sh
uv run --with sympy python research/critical-3d-ising-conformal-limit-defect/work/finite-halfspace-obstruction-check.py
```

## Finite cube

Let the folded layer be the four-cycle with sites \((y,z)\in\{0,1\}^2\), with two spin layers \(\sigma,\tau\). Give every intralayer edge coupling \(\beta>0\), and give the interlayer rung at \((y,z)\) coupling \(\beta\) when \(y=0\) and \(-\beta\) when \(y=1\). These are exactly the signed rungs obtained by folding the straight twist, restricted to \(r=0\). Set

\[
a=(0,0),\qquad b=(0,1),\qquad
L=\langle\sigma_a\sigma_b\rangle,\qquad t=\tanh\beta.
\]

After removal of the common factor \(2^8\cosh^{12}\beta\), the high-temperature partition and insertion polynomials are

\[
\begin{aligned}
P(t)&=1+2t^4-8t^6+5t^8
=(1-t^2)^2(1+2t^2+5t^4),\\
N(t)&=t+2t^3-4t^5-2t^7+3t^9
=t(1-t^2)^2(1+t^2)(1+3t^2).
\end{aligned}
\]

For a transparent finite enumeration certificate, the signed counts of edge subgraphs with empty boundary are \(1,2,-8,5\) in degrees \(0,4,6,8\). The positive/negative counts in those degrees are respectively \((1,0),(4,2),(4,12),(7,2)\), totaling the expected \(2^{12-8+1}=32\) even subgraphs. Subgraphs with boundary \(\{a,b\}\) have positive/negative counts \((1,0),(2,0),(4,8),(6,8),(3,0)\) in degrees \(1,3,5,7,9\), again totaling 32.

The isolated free four-cycle has adjacent spin correlation \(G=(t+t^3)/(1+t^4)\). Therefore

\[
\boxed{
L-G
=\frac{t^3(1-t^2)(1+t^2)(1-3t^2)}
{(1+t^4)(1+2t^2+5t^4)}>0,
\quad 0<t<1/\sqrt3.
}
\]

The interval includes \(\beta_c(\mathbb Z^3)\), since domain monotonicity gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)=\operatorname{atanh}(\sqrt2-1)\). No decimal estimate of the three-dimensional critical point is needed. As a numerical cross-check only, direct summation over the 256 spin configurations at \(\beta=0.22165\) gives \(L=0.2359487365854456\) and \(G=0.2279475573594032\).

## Tube spectrum

Extend the preceding geometry in \(z\), keeping \(r=0\) and \(y\in\{0,1\}\). Each longitudinal slice has four spins. After a fixed gauge change and permutation, its transverse energy is

\[
E(s)=s_0s_1+s_1s_2+s_2s_3-s_3s_0\in\{-2,2\}.
\]

Use the symmetric transfer matrix

\[
T(s,t)=\exp\!\left\{\beta\left[
\frac{E(s)+E(t)}2+\sum_{j=0}^3s_jt_j\right]\right\}.
\]

For this section only, put

\[
q=e^{2\beta}>1,\qquad t=\frac{q-1}{q+1},\qquad
D=q(q^2-1)^2,\qquad a=(q^2-1)(q^2+1)^2,
\]

\[
k=\frac aD=\frac{(q^2+1)^2}{q(q^2-1)}
=2\left(\sinh2\beta+\frac1{\sinh2\beta}\right),
\qquad F(u)=\frac{u+\sqrt{u^2-4}}2.
\]

The magnetic rotation \(R(s_0,s_1,s_2,s_3)=(-s_3,s_0,s_1,s_2)\) has two orbits, namely the eight states with \(E=2\) and the eight with \(E=-2\). The positive Perron vector is constant on each orbit. Its two-dimensional quotient, for the scaled matrix \(q^3T\), has trace and determinant

\[
A=(q+1)^2(q^2+1)^2=(D/t)k,
\qquad B=q^2(q-1)^2(q+1)^6=(D/t)^2.
\]

Consequently its Perron eigenvalue is \(\Lambda=(D/t)F(k)\). The odd-under-global-spin-flip characteristic polynomial of \(q^3T\) is

\[
\begin{aligned}
&\left[(\ell^2-a\ell+D^2)^2-2D^2\ell^2\right]^2\\
&\quad=
\left[\ell^2-(a+\sqrt2D)\ell+D^2\right]^2
\left[\ell^2-(a-\sqrt2D)\ell+D^2\right]^2.
\end{aligned}
\]

The checker derives these expressions directly from the spin transfer matrix. The leading odd eigenvalue is \(\lambda=D F(k+\sqrt2)\), so the leading odd rate is

\[
\rho_T=\frac\lambda\Lambda
=t\frac{F(k+\sqrt2)}{F(k)}.
\]

For the isolated single layer, the transverse slice has two spins and one positive bond. Its ordinary infinite-ladder spin correlation has leading rate \(\rho_L\), the smaller root of

\[
(q-1)\rho_L^2-(q^2+1)\rho_L+q(q-1)=0.
\]

Equivalently, \(\rho_L=e^\beta/F(2\cosh\beta\coth2\beta)\).

## Spin overlap

The following calculation was obtained by `halfspace_gain` and independently checked by `finite_obstruction`, including the Fourier conjugation convention.

Take representatives \(s_+=(1,1,1,1)\) and \(s_-=(1,-1,1,-1)\), and write \(z=e^{i\pi/4}\). In the magnetic Fourier sector with basis values \(z^j\) on \(R^j s_\pm\), the unscaled transfer block is

\[
M=\begin{pmatrix}
q^3+\sqrt2q^2-\sqrt2-q^{-1}&i\sqrt2(q-q^{-1})\\
-i\sqrt2(q-q^{-1})&q-\sqrt2+\sqrt2q^{-2}-q^{-3}
\end{pmatrix}.
\]

The phase change \(U=\operatorname{diag}(1,-i)\) makes both off-diagonal entries strictly positive. Therefore the top eigenvector of \(U^*MU\) has two strictly positive coordinates. Its eigenvalue is \(\lambda/q^3\), where \(\lambda\) is the leading odd eigenvalue of \(q^3T\) stated above.

Write the positive Perron vector of the full transfer matrix as \(\alpha>0\) on the \(E=2\) orbit and \(\delta>0\) on the \(E=-2\) orbit. The Fourier coefficients of the coordinate-spin observable multiplied by that Perron vector are proportional to

\[
(\alpha b_0,\delta b_1),\qquad
b_0=2+2i(1+\sqrt2),\quad
b_1=2+2i(1-\sqrt2).
\]

The coefficients use \(z^{-j}\), the conjugate of the basis value. Since \(i b_1/b_0=\sqrt2-1>0\), after the same phase change their vector is proportional to

\[
(\alpha,(\sqrt2-1)\delta).
\]

Its inner product with the positive leading eigenvector is nonzero. Thus the ordinary coordinate-spin two-point function has a strictly positive spectral mass at \(\rho_T\). This completes the observable identification; it is not merely an eigenvalue comparison for an unrelated channel.

## Exact rate comparison

For every \(1<q<5/2\),

\[
\boxed{\rho_T>\rho_L.}
\]

Here is a finite algebraic certificate. If the rates were equal to \(r\), set \(w=r/t\). Eliminating \(F(k)\) from the defining equations for \(F(k)\) and \(F(k+\sqrt2)\) gives

\[
w^4+1-k(k+\sqrt2)w(w-1)^2=0.
\]

Take the resultant of its numerator with \((q-1)r^2-(q^2+1)r+q(q-1)\), and then its algebraic norm under \(\sqrt2\mapsto-\sqrt2\). After removing the nonzero factor \(4q^6(q-1)^{18}(q+1)^4(q^2+1)^4\), any equality requires \(P(q)=0\), where

\[
\begin{aligned}
P(q)={}&q^{22}-4q^{21}-18q^{20}-2q^{19}+174q^{18}+348q^{17}
+49q^{16}-1456q^{15}\\
&-2850q^{14}-3248q^{13}-468q^{12}+676q^{11}+2220q^{10}
+64q^9+1006q^8\\
&-304q^7-63q^6-172q^5-58q^4-2q^3+6q^2+4q+1.
\end{aligned}
\]

Every coefficient of the degree-22 polynomial

\[
(2u+2)^{22}P\!\left(\frac{5u+2}{2u+2}\right)
\]

is a strictly negative integer. The checker produces all 23 coefficients using exact arithmetic and asserts their strict negativity. Since \(u>0\) maps bijectively to \(1<q<5/2\), no crossing is possible in that interval. Finally,

\[
\rho_T=t+\sqrt2t^2+O(t^3),\qquad
\rho_L=t+t^2+O(t^3)
\quad(t\downarrow0),
\]

fix the sign by continuity. The critical interval is covered because \(e^{2\beta_c(\mathbb Z^3)}\le1+\sqrt2<5/2\).

## Consequence and scope

The symmetric transfer matrix is positive definite: it is a positive diagonal matrix on each side of the tensor product of four matrices with entries \(e^{\beta st}\), whose two eigenvalues are \(2\cosh\beta>0\) and \(2\sinh\beta>0\). The spin correlation therefore has a nonnegative spectral expansion. The overlap calculation gives some \(c_T(\beta)>0\) such that

\[
L_T(n)\ge c_T(\beta)\rho_T^n.
\]

For the isolated ladder, its leading odd eigenvalue has rate \(\rho_L\), and the total spin spectral weight is one, so \(G_L(n)\le\rho_L^n\). Hence

\[
\frac{L_T(n)}{G_L(n)}
\ge c_T(\beta)\left(\frac{\rho_T}{\rho_L}\right)^n\longrightarrow\infty.
\]

If a constant \(C(\beta)<\infty\) dominated folded correlations by isolated free-layer correlations uniformly in all finite boxes, first sending the longitudinal free boundary to infinity at fixed separation would give \(L_T(n)\le C(\beta)G_L(n)\) on the tube. The displayed divergence contradicts that claim. In particular, neither constant one nor a larger universal prefactor repairs the proposed finite-domain comparison at \(\beta_c(\mathbb Z^3)\).

The result is a geometric obstruction, not a conclusion about the full half-space surface exponent. A route to extra decay must exploit the actual growing transverse geometry or another cancellation mechanism rather than a comparison valid uniformly down to these thin folded domains.
