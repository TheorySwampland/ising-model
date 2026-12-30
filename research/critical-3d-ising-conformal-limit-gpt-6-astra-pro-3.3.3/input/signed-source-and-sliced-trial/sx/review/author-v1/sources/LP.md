# The complete microscopic linear plane predictor has the Riesz regression limit

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. Repository sources below are pinned to [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c) unless a same-session hash is specified. This manuscript retains the complete mathematics of the independently reviewed scratch candidate; no existing manuscript or peer unit was modified.

Under a fixed-power two-point upper bound and a specified subsequence with locally uniform Riesz two-point asymptotics, the optimal linear prediction using every microscopic spin in the separating plane has exactly the continuum Riesz linear-regression limit. The coefficients and support of that microscopic predictor may depend on the lattice spacing and the outer box. Fixed smooth plane probes nevertheless approximate this entire linear predictor in the prescribed order of limits.

The main extra step beyond the existing continuum regression calculation is the convergence of these finite-volume optimal predictors: finite energy controls the inverse plane covariance, and a graph-core argument justifies the outer-volume limit before Fourier analysis. One-coordinate MMS summation also gives a direct, integrable bound for the rescaled plane spectral density.

The result leaves a strictly positive nonlinear prediction energy in the actual finite Ising boxes, along the stated subsequence. Through the exact Gaussian observation identity, it also rules out a comparison based only on the zero-field signed response for these actual linear residuals. It does not establish the additional two-point premises, a field scaling limit, a strong approximation by nonlinear trace polynomials, non-Gaussianity, or conformal invariance.

## 1. Model, additional premises, and precise conclusions

Write a lattice point as \(x=(m,z)\in\mathbb Z\times\mathbb Z^2\). The model is the homogeneous nearest-neighbor Ising model on \(\mathbb Z^3\), with coupling \(\beta_c\), zero external field, and its infinite-volume free state. Write

\[
G(x)=\mathbb E_\infty[\sigma_0\sigma_x].
\]

Finite-volume expectations \(\mathbb E_N\) refer to the zero-field free measure in the reflection-symmetric box
\(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\). Its plane is identified with
\(B_N=[-N,N]^2\cap\mathbb Z^2\). The plane spin at \(z\) means \(\sigma_{(0,z)}\).

Fix \(p=2\Delta\in(1,2)\), a normalization \(c>0\), and one sequence
\(\mathcal A=\{a_j\}_{j\ge1}\), \(a_j\downarrow0\). Assume both

\[
\begin{split}
&G(x)\le C_G(1+|x|_\infty)^{-p}
&&\text{for every }x\in\mathbb Z^3, \qquad\text{(P)}\\
&\sup_{\substack{x\in\mathbb Z^3\\ ax\in K}}
\left|c^2a^{-p}G(x)-|ax|_2^{-p}\right|
\longrightarrow0
&&\text{for every compact }K\subset\mathbb R^3\setminus\{0\}.
\qquad\text{(R)}
\end{split}
\tag{LP1}
\]

Every limit \(a\downarrow0\) in this manuscript is restricted to \(\mathcal A\). These are explicit additional assumptions. No Gaussian law, convergence of higher moments, construction of a continuum trace, or uniqueness of a field limit is assumed.

Fix a real \(f\in C_c^\infty((0,\infty)\times\mathbb R^2)\). Thus its normal support lies in some interval \([d,D]\) with \(0<d<D<\infty\). For a real \(h\in C_c^\infty(\mathbb R^2)\), set

\[
X_a=c\,a^{3-\Delta}\sum_{m,z}f(am,az)\sigma_{(m,z)},
\qquad
T_a(h)=c\,a^{2-\Delta}\sum_z h(az)\sigma_{(0,z)}.
\tag{LP2}
\]

At every fixed \(a\), these sums have finite support. Expressions in a finite box are used only after \(N\) contains the entire support of the fixed observables in that expression. In particular, taking \(N\to\infty\) is always the first limit.

Let

\[
\begin{split}
\mathcal L_N&=\operatorname{span}\{\sigma_{(0,z)}:z\in B_N\}
\subset L^2(\mathbb E_N),\\
L_{a,N}&=\operatorname{Proj}_{\mathcal L_N}X_a,\qquad
Q_{a,N}=\mathbb E_N L_{a,N}^2,\\
M_{a,N}&=\mathbb E_N[X_a\mid\sigma_{(0,z)}:z\in B_N].
\end{split}
\tag{LP3}
\]

All these observables have mean zero. The linear projection uses every plane spin in the box and makes no restriction on the signs of its coefficients.

Use the tangential Fourier convention
\(\widehat h(q)=\int_{\mathbb R^2}e^{-iq\cdot z}h(z)\,dz\), with inverse factor \((2\pi)^{-2}\). For \(q\ne0\), define the Fourier transform of the Riesz kernel by

\[
\begin{split}
Q(q,t)
&=\frac{\pi}{\Gamma(p/2)}
\int_0^\infty u^{p/2-2}
\exp\!\left(-ut^2-\frac{|q|^2}{4u}\right)\,du,\\
Q(q,0)&=
\frac{2^{2-p}\pi\Gamma(1-p/2)}{\Gamma(p/2)}|q|^{p-2},\\
H_f(q)&=\int_0^\infty
\widehat f_t(q)\frac{Q(q,t)}{Q(q,0)}\,dt.
\end{split}
\tag{LP4}
\]

Here \(f_t(z)=f(t,z)\). The first expression is the tempered Fourier transform in \(z\) of \((t^2+|z|^2)^{-p/2}\), represented by its continuous function for \(q\ne0\). The Gamma-integral identity and the two-dimensional Gaussian Fourier transform prove LP4. They also give \(0<Q(q,t)\le Q(q,0)\). Values at \(q=0\) do not matter below.

Write

\[
\begin{split}
\|H\|_{\mathcal H_p}^2
&=\int_{\mathbb R^2}|H(q)|^2Q(q,0)\frac{dq}{(2\pi)^2},\\
\mathcal Q_f&=\|H_f\|_{\mathcal H_p}^2,\\
V_f&=\int_{t,s>0}\int_{\mathbb R^2\times\mathbb R^2}
\frac{f(t,z)f(s,w)}
{((t+s)^2+|z-w|^2)^{p/2}}\,dz\,dw\,dt\,ds,\\
d_f&=V_f-\mathcal Q_f.
\end{split}
\tag{LP5}
\]

All these quantities are finite. For \(\mathcal Q_f\), the rapid tangential Fourier decay of the fixed smooth family \(f_t\), together with \(Q(q,t)/Q(q,0)\le1\), gives an integrable majorant. The reflected supports defining \(V_f\) are separated by \(2d>0\).

**Theorem.** Under LP1:

\[
\lim_{a\downarrow0}\lim_{N\to\infty}Q_{a,N}=\mathcal Q_f,
\qquad
\lim_{a\downarrow0}\lim_{N\to\infty}
\mathbb E_N|L_{a,N}-T_a(h)|^2
=\|H_f-\widehat h\|_{\mathcal H_p}^2
\tag{LP6}
\]

for every fixed real compactly supported smooth \(h\). The outer-volume limits in these expressions exist at every fixed \(a\).

One may fix a countable family of real compactly supported smooth plane tests \(\{h_j\}_{j\ge1}\), independently of \(a,N\), and choose
\(h^{(J)}\in\operatorname{span}(h_1,\ldots,h_J)\), with coefficients also independent of \(a,N\), so that

\[
\lim_{J\to\infty}\lim_{a\downarrow0}\lim_{N\to\infty}
\mathbb E_N|L_{a,N}-T_a(h^{(J)})|^2=0.
\tag{LP7}
\]

The exact remaining nonlinear energy satisfies

\[
\lim_{a\downarrow0}\lim_{N\to\infty}
\mathbb E_N|M_{a,N}-L_{a,N}|^2=d_f\ge0.
\tag{LP8}
\]

If \(f(t,z)=\rho(t)\psi(z)\), with nonzero real
\(\rho\in C_c^\infty((0,\infty))\), \(\rho\ge0\), and nonzero real
\(\psi\in C_c^\infty(\mathbb R^2)\), then \(d_f>0\). One may in particular take \(\psi\ge0\).

LP7 concerns only the complete microscopic linear predictor. LP8 is not an error that this linear approximation can eliminate. A successful approximation of \(M_{a,N}\) by macroscopic trace observables must also capture that nonlinear part.

## 2. The actual reflection and finite-energy inputs

### 2.1 One-coordinate MMS monotonicity

For fixed values of all the other coordinates, the actual two-point function is even and nonincreasing as the absolute value of one coordinate increases. For example,

\[
G(m,n,z_2)\ge G(m,n+1,z_2)\qquad(n\ge0).
\tag{LP9}
\]

The precise input is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §5.1, equation (5.2), not merely the axial comparisons subsequently listed in Proposition 5.1. The reflection comparison (5.2) allows coordinate mirrors through vertices and through mid-edges. Keep the source at \(0\), move \((m,n,z_2)\), and use the mirror \(z_1=n+1/2\). Both original sources are in the same half-space, and the moved source is reflected to \((m,n+1,z_2)\). The assertion at a coinciding source is also immediate from \(G(0)=1\). Evenness follows from the actual lattice reflection symmetry.

Only this one-step version is used here. There is no substitution of a step-two reflection inequality or of an axial radial bound for LP9.

### 2.2 Uniform positivity of every plane covariance matrix

Let \(v\) be any finite collection of real plane coefficients, in a finite free box or in the infinite free state. Condition on all spins except the even checkerboard sites in its support. The unconditioned sites form an independent set in the nearest-neighbor graph. Their conditional spins are independent, and each conditional field has absolute value at most \(6\beta_c\). Consequently

\[
\operatorname{Var}\!\left(\sum_zv_z\sigma_{(0,z)}\right)
\ge \operatorname{sech}^2(6\beta_c)
\sum_{\text{even }z}v_z^2.
\]

Conditioning instead outside the odd sites gives the analogous estimate for the odd sum. Adding the two inequalities proves

\[
\operatorname{Var}\!\left(\sum_zv_z\sigma_{(0,z)}\right)
\ge c_\beta\sum_z|v_z|^2,\qquad
c_\beta=\frac12\operatorname{sech}^2(6\beta_c)>0.
\tag{LP10}
\]

Complex coefficients follow by adding the inequalities for the real and imaginary parts. The same proof applies in every finite box, including sites with fewer than six neighbors. In the infinite state it is a finite-set DLR conditioning calculation. Thus the constant is independent of the box, the number of coefficients, and their signs.

## 3. Spectral densities, their representatives, and a direct Fourier bound

For every integer \(m\), put \(g_m(z)=G(m,z)\). Assumption (P) and \(p>1\) imply
\(g_m\in\ell^2(\mathbb Z^2)\), with a bound uniform in \(m\). Its Fourier series therefore defines an \(L^2\) density \(\gamma_m\) on
\(\mathbb T^2=[-\pi,\pi)^2\).

The stationary covariance of spins on the two layers \(0,m\) is a positive matrix-valued spectral density. Both diagonal entries are \(\gamma_0\), and the off-diagonal entries are \(\gamma_m\) and its conjugate. This can be checked without an extra spectral regularity assumption: integration of the matrix density against any pair of trigonometric polynomials is the covariance quadratic form of the corresponding two finite spin sums. These forms are nonnegative. Approximation by continuous nonnegative frequency tests then gives pointwise matrix positivity almost everywhere. LP10 similarly implies

\[
\gamma_0(k)\ge c_\beta,\qquad
|\gamma_m(k)|\le\gamma_0(k)
\quad\text{for almost every }k.
\tag{LP11}
\]

### 3.1 Specify the conditionally convergent Fourier series

Fix \(k_1\ne0\) modulo \(2\pi\). By LP9 and the elementary Dirichlet partial-sum bound, the one-dimensional series at every fixed \(z_2\) converges and satisfies

\[
\begin{split}
\left|\sum_{z_1>R}g_m(z_1,z_2)e^{-ik_1z_1}\right|
&\le\frac{C\,g_m(R,z_2)}{|\sin(k_1/2)|},\\
\left|\sum_{|z_1|\le R}g_m(z_1,z_2)e^{-ik_1z_1}\right|
&\le\frac{C\,g_m(0,z_2)}{|\sin(k_1/2)|}
\qquad(R\ge1).
\end{split}
\tag{LP12}
\]

The negative tail has the same bound. First perform this oscillatory sum in \(z_1\). Its full absolute value is bounded by
\(C g_m(0,z_2)/|\sin(k_1/2)|\), which is summable in \(z_2\) because \(p>1\). This defines a particular representative

\[
\gamma_m^*(k)=
\sum_{z_2\in\mathbb Z}e^{-ik_2z_2}
\left(\sum_{z_1\in\mathbb Z}g_m(z_1,z_2)e^{-ik_1z_1}\right).
\]

The outer sum is absolutely convergent. No arbitrary rearrangement of the original double series is used.

Subtract the finite square sum. Its difference from \(\gamma_m^*\) consists of the \(z_1\)-tails for all \(z_2\), plus the interval \(|z_1|\le R\) over \(|z_2|>R\). LP12 and (P) give

\[
\left|\gamma_m^*(k)-
\sum_{|z_1|,|z_2|\le R}g_m(z)e^{-ik\cdot z}\right|
\le\frac{C(R+1)^{1-p}}{|\sin(k_1/2)|}.
\tag{LP13}
\]

Indeed,
\(\sum_{z_2}(1+\max(R,|z_2|))^{-p}\le C(R+1)^{1-p}\) controls the first part, and
\(\sum_{|z_2|>R}(1+|z_2|)^{-p}\le C(R+1)^{1-p}\) controls the second. The bound is uniform in \(m\).

Rectangular Fourier sums already converge in \(L^2\), so this representative agrees almost everywhere with \(\gamma_m\). It is continuous wherever \(k_1\ne0\), by the uniform tail estimate on compact sets. Reversing the coordinate roles gives a continuous representative wherever \(k_2\ne0\). The representatives agree on the intersection, first almost everywhere and then by continuity. Hence \(\gamma_m\) has a well-defined continuous representative on \(\mathbb T^2\setminus\{0\}\).

There are only countably many \(m\). Using these representatives, LP11 extends by continuity to every nonzero frequency. In particular the ratios used below are unambiguous at every fixed nonzero scaled frequency.

### 3.2 A direct upper bound

For \(k\ne0\), choose a coordinate with \(|k_j|\ge |k|/\sqrt2\). On the torus,
\(|\sin(k_j/2)|\ge |k_j|/\pi\). If \(r=|k|\le1\), take \(R=\lceil1/r\rceil\). The absolute value of the central square sum is at most

\[
C\sum_{|z|_\infty\le R}(1+|z|_\infty)^{-p}
\le C(R+1)^{2-p}\le Cr^{p-2}.
\]

The LP13 tail is at most \(CR^{1-p}/r\le Cr^{p-2}\). For \(r>1\), take \(R=1\), and use the fixed finite diameter of the torus to absorb the constant into \(Cr^{p-2}\). We obtain the uniform bound

\[
\boxed{\quad
|\gamma_m(k)|\le C|k|^{p-2}
\quad(m\in\mathbb Z,\ k\in\mathbb T^2\setminus\{0\}).
\quad}
\tag{LP14}
\]

This deduction uses only (P) and the actual one-coordinate MMS input. In particular it does not require a lower bound on the scaled plane density.

### 3.3 Locally uniform convergence of the rescaled density

Let \(K\subset\mathbb R^2\setminus\{0\}\) be compact and \(T<\infty\). Then

\[
\sup_{\substack{q\in K\\ m\ge0,\ 0\le am\le T}}
\left|c^2a^{2-p}\gamma_m(aq)-Q(q,am)\right|
\longrightarrow0.
\tag{LP15}
\]

Here are the three estimates that justify this assertion. On a fixed transverse square of side \(2L\), away from a transverse ball of radius \(\rho>0\), (R) gives uniform Riemann-sum convergence, simultaneously in \(q\in K\) and \(0\le am\le T\). The corresponding kernels are uniformly continuous on that compact set away from the origin.

The omitted transverse ball, including \(m=0,z=0\), has absolute contribution bounded by

\[
c^2a^{2-p}
\sum_{|az|_\infty\le\rho}G(m,z)
\le C(a+\rho)^{2-p}.
\tag{LP16}
\]

This follows from (P) by replacing \(G(m,z)\) by \(C(1+|z|_\infty)^{-p}\). The analogous continuum bound is \(C\rho^{2-p}\), uniformly in the height. This is where \(p<2\) is used.

Finally, take \(R=\lfloor L/a\rfloor\) in LP13. On \(K\) choose a coordinate of \(q\) bounded away from zero. Since \(|\sin(aq_j/2)|\ge c a|q_j|\) for small \(a\), the scaled tail is bounded by

\[
C|q_j|^{-1}L^{1-p}.
\tag{LP17}
\]

The same tail bound holds for the continuum kernel, by one integration by parts in that coordinate followed by absolute integration in the other coordinate. It identifies its conditionally convergent square-transform representative with the tempered transform in LP4. Equivalently, the square cutoffs converge as tempered distributions, and the uniform off-origin tail identifies the continuous limit there. Take \(a\to0\), then \(\rho\to0\), then \(L\to\infty\). This proves LP15; \(p>1\) makes the last tail vanish.

## 4. The finite outer-box inverse has the correct infinite-volume limit

This step is needed because the coefficients of \(L_{a,N}\) use the entire plane in the finite box. Pointwise convergence of a fixed covariance matrix would not by itself address this optimization.

Fix \(a\). Define the plane covariance vector

\[
b_N(z)=\mathbb E_N[X_a\sigma_{(0,z)}]\quad(z\in B_N),
\]

and set it equal to zero outside \(B_N\). Its limit is
\(b(z)=\mathbb E_\infty[X_a\sigma_{(0,z)}]\).
Every term in \(X_a\) is supported at one of finitely many sites. Free-boundary GKS monotonicity gives, also for signed coefficients,

\[
|b_N(z)|\le
\sum_{m,y}|c a^{3-\Delta}f(am,ay)|\,G(m,y-z).
\]

The right side is a fixed finite sum of translates of \(\ell^2\) functions, by (P) and \(p>1\). Pointwise convergence of finite free correlations and dominated convergence therefore imply
\(b_N\to b\) in \(\ell^2(\mathbb Z^2)\).

Let \(C_N\) be the finite plane covariance matrix, extended to
\(\ell^2(\mathbb Z^2)\) by \(c_\beta I\) outside \(B_N\) and zero between the two blocks. Let \(C_\infty\) be the self-adjoint multiplication operator by \(\gamma_0\) in the Fourier transform of this unweighted \(\ell^2\) space:

\[
\operatorname{Dom}(C_\infty)
=\{v:\gamma_0\widehat v\in L^2(\mathbb T^2)\}.
\]

LP10–LP11 give

\[
C_N\ge c_\beta I,\qquad C_\infty\ge c_\beta I.
\tag{LP18}
\]

For every finitely supported vector \(v\),

\[
C_Nv\longrightarrow C_\infty v
\quad\text{in }\ell^2(\mathbb Z^2).
\tag{LP19}
\]

To prove this, first take \(N\) containing the support of \(v\). At every fixed site, finite-volume moment convergence gives the required entrywise limit. GKS bounds the absolute value by
\(\sum_y|v_y|G(0,z-y)\), an \(\ell^2\) function. Outside \(B_N\), \(C_Nv\) is zero once its support is inside the box. These observations give LP19 by dominated convergence.

Finite vectors form a graph core for \(C_\infty\). Indeed \(\gamma_0\in L^2\), so the measure

\[
(1+\gamma_0(k)^2)\frac{dk}{(2\pi)^2}
\]

on the torus is finite. Trigonometric polynomials are dense in its \(L^2\) space: continuous functions are dense for a finite regular Borel measure, and trigonometric polynomials approximate them uniformly. This weighted norm is precisely the graph norm of multiplication by \(\gamma_0\).

Set \(g=C_\infty^{-1}b\in\operatorname{Dom}(C_\infty)\). Choose finite vectors \(g_j\) such that
\(g_j\to g\) and \(C_\infty g_j\to b\) in \(\ell^2\).
The uniform inverse bound and LP19 yield

\[
\begin{split}
\|C_N^{-1}b_N-g\|_{\ell^2}
&\le c_\beta^{-1}\|b_N-C_Ng_j\|_{\ell^2}
+\|g_j-g\|_{\ell^2},\\
\lim_{N\to\infty}C_N^{-1}b_N&=C_\infty^{-1}b
\quad\text{strongly in }\ell^2.
\end{split}
\tag{LP20}
\]

For the second line, take \(N\to\infty\) at fixed \(j\), then \(j\to\infty\). This is convergence of coefficient vectors in a fixed deterministic Hilbert space; it does not identify random variables belonging to different Gibbs probability spaces.

Because \(b_N\) is zero off \(B_N\), the nonzero part of \(C_N^{-1}b_N\) is exactly the regression coefficient vector of \(L_{a,N}\). Thus

\[
\lim_{N\to\infty}Q_{a,N}
=\lim_{N\to\infty}\langle b_N,C_N^{-1}b_N\rangle_{\ell^2}
=\langle b,C_\infty^{-1}b\rangle_{\ell^2}.
\tag{LP21}
\]

No uniform relation between \(N\) and \(a\) has been asserted. LP21 holds at each fixed \(a\), which is the required order.

## 5. Identify the limiting plane predictor and its scaling limit

### 5.1 The infinite-plane spectral projection

Under the infinite free state, a finite plane spin sum has the isometry

\[
\left\|\sum_zv_z\sigma_{(0,z)}\right\|_2^2
=\int_{\mathbb T^2}|\widehat v(k)|^2
\gamma_0(k)\frac{dk}{(2\pi)^2}.
\tag{LP22}
\]

Trigonometric polynomials are dense in this weighted \(L^2\) space because the measure is finite. Its completion is the closed linear span of all infinite-plane spins.

Write
\(w_{a,m}(z)=c a^{3-\Delta}f(am,az)\).
The covariance vector in §4 has Fourier transform
\(\widehat b(k)=\sum_m\widehat w_{a,m}(k)\gamma_m(k)\).
Consequently the infinite-plane linear predictor has spectral coefficient

\[
\lambda_a(k)=\frac{\widehat b(k)}{\gamma_0(k)}
=\sum_m\widehat w_{a,m}(k)
\frac{\gamma_m(k)}{\gamma_0(k)}.
\tag{LP23}
\]

This formula is a genuine closed-space projection. Its weighted squared norm is finite, since
\(\int|\widehat b|^2/\gamma_0\le c_\beta^{-1}\|\widehat b\|_2^2\).
For every finite plane coefficient vector, the inner product with LP23 is the covariance of \(X_a\) with that plane sum. This characterizes the projection by density. Its norm is exactly the last expression in LP21.

### 5.2 Sampling estimates, including aliases

Poisson summation gives

\[
\widehat w_{a,m}(k)
=c a^{1-\Delta}
\sum_{\ell\in\mathbb Z^2}
\widehat f_{am}\!\left(\frac{k+2\pi\ell}{a}\right).
\tag{LP24}
\]

For every integer \(J\ge0\), tangential Schwartz bounds on the fixed family \(f_t\) imply

\[
\sum_m|\widehat w_{a,m}(k)|
\le C_{f,J}a^{-\Delta}(1+|k|/a)^{-J},
\qquad k\in[-\pi,\pi]^2,\quad0<a\le1.
\tag{LP25}
\]

For completeness, there are at most \(C_f/a\) nonzero normal layers. The \(\ell=0\) term in LP24 has the stated decay. For \(\ell\ne0\) and \(k\) in the Brillouin square,
\(|k+2\pi\ell|\ge c|\ell|\). A Schwartz bound of order \(B>J+2\) therefore bounds the sum of those terms by \(C_Ba^B\). Since \(|k|\) is bounded and \(a\le1\), this is at most a constant times \((1+|k|/a)^{-J}\). Summing the normal layers proves LP25. At \(k=aq\), with \(q\) in a fixed compact set, the nonzero aliases tend to zero at arbitrarily high polynomial order in \(a\), uniformly in the normal layer.

Let \(K_a=[-\pi/a,\pi/a)^2\), and set

\[
H_a(q)=\frac{a^\Delta}{c}\lambda_a(aq)\quad(q\in K_a),
\qquad
D_a(q)=c^2a^{2-p}\gamma_0(aq)\mathbf 1_{K_a}(q).
\tag{LP26}
\]

Set \(H_a=0\) outside \(K_a\), and ignore the single point \(q=0\).
LP11, LP14 and LP25 imply

\[
|H_a(q)|\le C_{f,J}(1+|q|)^{-J},
\qquad
0\le D_a(q)\le C|q|^{p-2}.
\tag{LP27}
\]

On every compact set away from zero, LP15 and \(Q(q,0)>0\) give uniform convergence of the ratios in LP23. LP24 then yields

\[
H_a(q)=
a\sum_m\sum_{\ell\in\mathbb Z^2}
\widehat f_{am}(q+2\pi\ell/a)
\frac{\gamma_m(aq)}{\gamma_0(aq)}
\longrightarrow H_f(q)
\tag{LP28}
\]

locally uniformly there. The aliases vanish as just proved, and the remaining sum is the usual normal Riemann sum. Also \(D_a(q)\to Q(q,0)\) locally uniformly off zero by LP15.

The exact limiting regression norm from LP21 is

\[
Q_a^\infty
=\int_{\mathbb R^2}|H_a(q)|^2D_a(q)\frac{dq}{(2\pi)^2}.
\tag{LP29}
\]

Choose \(J\) with \(2J>p\). The integrand is dominated by
\[
C|q|^{p-2}(1+|q|)^{-2J},
\]
which is integrable in two dimensions: the radial exponent near zero is \(p-1>-1\), and at infinity it is \(p-1-2J<-1\). Dominated convergence in LP29 proves the first assertion of LP6. This argument controls the whole frequency range; it does not require a lower bound on \(D_a\).

## 6. Fixed smooth predictors approximate the whole microscopic linear part

At fixed \(a\), the Fourier multiplier of the sampled test \(T_a(h)\) is

\[
\widehat v_{a,h}(k)
=c a^{-\Delta}\sum_{\ell\in\mathbb Z^2}
\widehat h((k+2\pi\ell)/a).
\]

Its rescaled multiplier
\[
H_{a,h}(q)=\frac{a^\Delta}{c}\widehat v_{a,h}(aq)
=\sum_{\ell\in\mathbb Z^2}\widehat h(q+2\pi\ell/a)
\]
on \(K_a\) converges to \(\widehat h(q)\) at each fixed \(q\), and satisfies the same rapid bound as LP27. Both claims follow from exactly the alias estimate in §5.2.

For every sufficiently large finite box, projection orthogonality gives

\[
\mathbb E_N|L_{a,N}-T_a(h)|^2
=Q_{a,N}-2\mathbb E_N[X_aT_a(h)]+\mathbb E_N T_a(h)^2.
\tag{LP30}
\]

At fixed \(a,h\), the last two terms involve fixed finite spin sets, so their outer-volume limits are direct. With LP21, their combination is the infinite-state squared distance between its complete linear predictor and \(T_a(h)\). By LP22–LP23 this distance is
\[
\int_{\mathbb R^2}|H_a(q)-H_{a,h}(q)|^2D_a(q)
\frac{dq}{(2\pi)^2}.
\]
LP27 provides the same integrable majorant used in LP29. Dominated convergence proves the second assertion of LP6, with all signs retained.

It remains to justify the fixed smooth family in LP7. Fourier transforms of real \(C_c^\infty(\mathbb R^2)\) functions are dense in the real, conjugate-symmetric part of \(\mathcal H_p\). To see this, first cut off an arbitrary element of \(\mathcal H_p\) away from zero and infinity. On the resulting annulus, the weight \(Q(q,0)\) is bounded above and below, so smooth compactly supported frequency functions are dense. Their inverse Fourier transforms are Schwartz functions. Multiplication of such a Schwartz function by smooth spatial cutoffs converging to \(1\) converges in the Schwartz topology. Fourier transformation preserves that topology, and it continuously controls the \(\mathcal H_p\) norm because \(Q(q,0)\) is locally integrable and has polynomial growth or decay. The resulting approximants have compact smooth spatial support. Conjugate symmetrization preserves each approximation and ensures real spatial tests.

Choose a fixed countable, linearly independent family with dense span in this weighted real space. Its finite Gram matrices are strictly positive definite, since \(Q(q,0)>0\) almost everywhere. For each \(J\), project \(H_f\) onto the span of
\(\widehat h_1,\ldots,\widehat h_J\), and call the corresponding fixed spatial test \(h^{(J)}\). Equivalently its real coefficients solve the deterministic finite Gram system

\[
\sum_{j\le J}
\langle\widehat h_j,\widehat h_i\rangle_{\mathcal H_p}\alpha_j
=\langle H_f,\widehat h_i\rangle_{\mathcal H_p},
\qquad i\le J.
\tag{LP31}
\]

These coefficients depend on \(f,p,J\) and the chosen tests, and do not depend on \(a,N\). Density gives
\(\|H_f-\widehat h^{(J)}\|_{\mathcal H_p}\to0\).
Applying LP6 for each fixed \(J\), then taking \(J\to\infty\), proves LP7. No coefficient bound uniform in \(J\), and no interchange of these limits, is needed or asserted.

## 7. The exact nonlinear energy in the actual boxes

Let \(\theta(m,z)=(-m,z)\), and set \(X_a^-=X_a\circ\theta\). Removing the plane from the nearest-neighbor graph separates the two halves. Conditional on all its spins, the two half-box laws are independent; reflection gives identical conditional means for \(X_a\) and \(X_a^-\). Therefore

\[
\mathbb E_N M_{a,N}^2=\mathbb E_N[X_aX_a^-].
\]

Moreover \(X_a-M_{a,N}\) is orthogonal to every plane observable, so the projection of \(M_{a,N}\) onto \(\mathcal L_N\) is \(L_{a,N}\). Hence the exact finite-volume identity is

\[
\boxed{\quad
\mathbb E_N|M_{a,N}-L_{a,N}|^2
=\mathbb E_N[X_aX_a^-]-Q_{a,N}.
\quad}
\tag{LP32}
\]

At each fixed \(a\), the reflected cross moment has a direct outer-volume limit, while LP21 handles \(Q_{a,N}\). Its scaling limit is \(V_f\): the two supports are separated by a fixed positive normal distance, so (R) directly gives a Riemann sum, without a near-diagonal singularity. The first part of LP6 now proves LP8. This proof requires no infinite-plane conditional mean or passage of conditional independence to a continuum law.

The same orthogonal decomposition gives, for every fixed smooth plane test \(h\),

\[
\lim_{a\downarrow0}\lim_{N\to\infty}
\mathbb E_N|M_{a,N}-T_a(h)|^2
=d_f+\|H_f-\widehat h\|_{\mathcal H_p}^2.
\tag{LP33}
\]

In particular, optimizing over the fixed dense smooth family in the stated order gives \(d_f\), rather than zero.

### 7.1 Strict positivity for a separated product packet

The strict Riesz deficit is already derived in the original unit and peer 3.3.5; the following calculation is included to make the premises and its use in LP8 explicit. Put
\(\alpha=(3-p)/2\in(1/2,1)\).
The three-dimensional Riesz Fourier constant is
\[
A_p=\frac{2^{3-p}\pi^{3/2}\Gamma((3-p)/2)}{\Gamma(p/2)}.
\]
The elementary Stieltjes identity for \(y^{-\alpha}\), followed by the normal one-dimensional inverse Fourier transform, gives

\[
Q(q,t)=A_p\frac{\sin(\pi\alpha)}{\pi}
\int_{|q|}^{\infty}
(\lambda^2-|q|^2)^{-\alpha}e^{-\lambda|t|}\,d\lambda.
\tag{LP34}
\]

For \(q\ne0\), the density is integrable at its lower endpoint because \(\alpha<1\), and at infinity because \(2\alpha>1\). Dividing it by its integral defines a nondegenerate probability law \(\pi_q\) on \((|q|,\infty)\), so
\[
Q(q,t)/Q(q,0)=\int e^{-\lambda|t|}\,\pi_q(d\lambda).
\]

Take \(f(t,z)=\rho(t)\psi(z)\) as in §1 and write
\(r_\rho(\lambda)=\int_0^\infty\rho(t)e^{-\lambda t}\,dt\).
Then

\[
\boxed{\quad
d_f=\int_{\mathbb R^2}
|\widehat\psi(q)|^2Q(q,0)
\operatorname{Var}_{\pi_q}\!\big(r_\rho(\lambda)\big)
\frac{dq}{(2\pi)^2}>0.
\quad}
\tag{LP35}
\]

Indeed the \(V_f\) integrand is
\(|\widehat\psi(q)|^2Q(q,0)\mathbb E_{\pi_q}r_\rho^2\),
whereas the \(\mathcal Q_f\) integrand is the same prefactor times
\((\mathbb E_{\pi_q}r_\rho)^2\).
Because \(\rho\ge0\), is nonzero, and is supported at positive times,
\(r_\rho\) is strictly decreasing on \((0,\infty)\). Its variance under every \(\pi_q\), \(q\ne0\), is strictly positive. The Fourier transform of a nonzero \(\psi\) is nonzero on a set of positive Lebesgue measure. The integral is finite by the same \(Q(q,0)\) weight and Schwartz bound as before. These facts prove strictness without assuming a Gaussian probability law.

## 8. An actual-lattice consequence for signed observation responses

This section uses the independently proved finite Gaussian observation identity GF5 in the own-unit manuscript recorded below. It is not an input to §§2–7.

For each finite \(a,N\), define the deterministic linear residual

\[
R_{a,N}=X_a-L_{a,N}.
\]

Its coefficients are obtained from the zero-field covariance matrix; they depend on \(a,N\), but not on a sampled spin configuration. By the defining regression equations,

\[
\mathbb E_N R_{a,N}=0,\qquad
\operatorname{Cov}_{N,0}(R_{a,N},\sigma_{(0,z)})=0
\quad\text{for every }z\in B_N.
\tag{LP36}
\]

Sample the actual finite zero-field Ising configuration, and independently sample Brownian motions \(W_z(s)\). Observe each plane spin through
\(Y_z(s)=s\sigma_{(0,z)}+W_z(s)\).
Write \(\operatorname{Cov}_{N,Y(s)}\) for covariance in the same finite Ising graph, with the same couplings and the field \(Y_z(s)\) added on the plane. The expectation \(\mathbf E_N\) includes the planted spin and the noise; the field law is this planted mixture.

The exact observation martingale identity is

\[
\int_0^\infty \mathbf E_N
\sum_{z\in B_N}
\operatorname{Cov}_{N,Y(s)}(R_{a,N},\sigma_{(0,z)})^2\,ds
=\mathbb E_N|M_{a,N}-L_{a,N}|^2.
\tag{LP37}
\]

For clarity, its finite proof observes that the posterior is proportional to
\(\mu_{N,0}(\sigma)e^{Y(s)\cdot\sigma_B}\): the likelihood term
\(-s|\sigma_B|^2/2\) is constant. Thus
\(\mathbb E[R_{a,N}\mid Y(u),u\le s]=\langle R_{a,N}\rangle_{Y(s)}\).
The innovation martingale has coordinate integrands
\(\operatorname{Cov}_{N,Y(s)}(R_{a,N},\sigma_{(0,z)})\).
Its terminal value is the conditional mean on the whole plane, because \(Y_z(s)/s\to\sigma_{(0,z)}\). The martingale is bounded at each fixed finite graph, and its initial mean is zero by LP36. Its \(L^2\) isometry gives LP37.

Combining LP8 and LP35 with LP37 gives, for the fixed product packet,

\[
\boxed{\quad
\lim_{a\downarrow0}\lim_{N\to\infty}
\int_0^\infty \mathbf E_N
\sum_{z\in B_N}
\operatorname{Cov}_{N,Y(s)}(R_{a,N},\sigma_{(0,z)})^2\,ds
=d_f>0.
\quad}
\tag{LP38}
\]

This is a limit of complete finite integrals. It does not exchange a limit with the time integral, construct an infinite-plane posterior, or locate this energy in a common bounded time interval. The support and coefficients of \(L_{a,N}\) grow with the outer box, so the separate fixed-smooth-coefficient logarithmic cutoff has not been applied to this family.

Consequently, subject to LP1, the actual critical boxes themselves refute a candidate comparison of the form

\[
\mathbf E_N\sum_{z\in B_N}
\operatorname{Cov}_{N,Y(s)}(R,\sigma_{(0,z)})^2
\le F_{a,N}(s)
\sum_{z\in B_N}
\operatorname{Cov}_{N,0}(R,\sigma_{(0,z)})^2
\tag{LP39}
\]

for all their signed linear residuals \(R\), with a finite coefficient \(F_{a,N}(s)\) for almost every \(s>0\). The right side is identically zero for LP36, while LP38 ensures a strictly positive integral for arbitrarily fine spacings and sufficiently large actual boxes. Even allowing the coefficient to depend on the particular residual does not repair a finite multiplication of zero. This conclusion does not exclude estimates using additional random-field information or nonlinear boundary responses.

## 9. Scope relative to the strong Markov problem

The new convergence in LP6–LP7 covers all microscopic linear boundary coefficients after optimizing in the actual finite box. It removes a possible linear high-frequency defect in the prescribed limit order. LP14 supplies an explicit original-model Fourier estimate, and LP18–LP21 justify the optimization without imposing translation invariance on a finite free covariance matrix.

The strict positive quantity in LP8 is the energy of the component orthogonal to every microscopic linear plane spin. Smooth linear tests cannot capture it. LP35 was already known as a continuum two-point regression deficit; the conclusion here identifies it as the actual limiting nonlinear energy after complete microscopic linear regression, under the explicit two-point premises.

What remains open is whether fixed macroscopic nonlinear plane polynomials can capture enough of this energy, or all of it as required by the strong approximation SG4b. The result proves neither their success nor their failure. In a hypothetical jointly Gaussian scaling limit, fixed nonlinear trace polynomials give no improvement over linear regression; this observation becomes a contradiction only if a suitable actual nonlinear approximation estimate is established as well.

The finite positive-source truncation obstruction, the cardinality of microscopic plane contacts, and the positivity of LP38 do not establish that missing signed polynomial estimate. No continuity of a conditional sigma algebra is inferred from two-point convergence.

## Source record and read scope

All external repository files were read only. This is the formal record of the scratch candidate linear-plane-projection-candidate.md, whose SHA256 is 30e06b21512dc0aa4c95423437c9462e8a626c99a948daae17a3ec3bbd70a3ea. Only the opening and this source record changed on archival; the proof is unchanged.

| Source | Pinned content | Use and read scope |
|---|---|---|
| Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models* | [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §5.1, equation (5.2) | The primary reflection comparison and its allowed coordinate vertex/mid-edge geometry were read directly. LP9 extracts fixed-other-coordinate one-step monotonicity. No Fourier convergence statement limited to subcritical temperatures is imported. |
| Original unit: research/critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md | Blob 695c16a17507d62f26aa7a051770ab11c870bdd8 at f245ef4 | Full note read. Prior finite reflection projection, strict Riesz regression deficit, order of limits, and the unresolved strong polynomial approximation. |
| Peer 3.3.5: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/boundary-prediction.md | Blob 83648130cb290d07c22ba90cded99f082abe0875 at f245ef4 | Full note read. Sections 2–5 give the finite Markov identity, continuum Riesz spectral law and positive deficit, and the limitation of fixed macroscopic linear predictors. LP34–LP35 reproduce that continuum calculation with \(p=2\Delta\). |
| Peer 3.3.5: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-trace.md | Blob 85c4847484ba2473271f08ded4e16c8fd7ce9fbd at f245ef4 | Full note read. Conditional trace construction and same-sequence moment scope. This candidate does not use trace existence as an input: it assumes (R) directly and proves only the stated second-moment conclusions. |
| Own unit: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-boundary-gluing.md | Same-session frozen SHA256 7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772 | SG1–SG4b: the full \(U-PV\) remainder, fixed finite spaces, and the strong boundary target. No source cutoff is used as a polynomial projection estimate. |
| Own unit: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-gaussian-observation.md | Same-session frozen SHA256 81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090 | GF1–GF7 give the exact finite observation identity; used only in §8. Its uniform tail for fixed smooth linear residuals is not applied to the growing optimal microscopic regression coefficients. |

The graph-core simplification and the direct LP14 Fourier bound were suggested during independent discussion by the old-unit auditor and were independently recalculated here. They do not add an assumption beyond those displayed. The scratch predecessor, linear-plane-spectral-notes.md, is retained as an earlier proof skeleton; it is not a separate published result.
