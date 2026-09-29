# Polynomial reflection positivity and the mixed spectral cone

Written 2026-09-29. Complete independent written reviews passed. Full polynomial reflection positivity imposes a compatibility constraint that is stronger than separate matrix Laplace bounds: every mixed correlation of one field with a polynomial cluster belongs to the Hilbert space fixed by the radial covariance. It therefore has a joint complex space-time cone domain and satisfies simultaneous positive-kernel interpolation inequalities. A second consequence is a quantitative estimate for a shrinking pair that changes sign under an inherited mirror. Neither consequence proves rotations of four separated points.

## Hypothesis and scope

Use the stationary moment hierarchy and full polynomial reflection positivity of an existing Ising field tangent. Its covariance has the already proved form

\[
C=c\delta_0+C_0(x)\,dx,\qquad
C_0(x)=\int_{[0,\infty)}G_m(x)\,d\mu(m),
\qquad G_m(x)=\frac{e^{-m|x|}}{4\pi|x|},
\tag{1}
\]

where \(c\ge0\), \(\mu\ge0\), and \(\int(1+m^2)^{-1}\,d\mu(m)<\infty\). This is [the positive mass representation](radial-mass-representation.md), with its measure rescaled to the conventional Yukawa coefficient. In particular \(C_0(r)<\infty\) for every \(r>0\). The separated moments are the analytic representatives from [the finite-mirror theorem](higher-point-analyticity.md).

Fix one inherited normal \(n\), write \(x=(t,r)\in\mathbb R\times n^\perp\), and let \(\Theta\) be its antilinear geometric reflection. For positive-half-space polynomial observables define

\[
\langle A,B\rangle_{\rm OS}=\mathbb E[(\Theta A)B].
\tag{2}
\]

Reflection positivity, quotient by its null space, and completion give a Hilbert space \(\mathcal H_n\). This construction requires no rotations beyond the specified mirror. The closed span of linear field observables is denoted \(\mathcal H_{n,1}\).

## The common linear kernel

Put \(\omega_m(p)=\sqrt{|p|^2+m^2}\). Define a positive measure \(\rho\) on \(\{(E,p):E\ge|p|\}\) by

\[
\int h(E,p)\,d\rho(E,p)
=\int d\mu(m)\int_{\mathbb R^2}
\frac{h(\omega_m(p),p)}{2\omega_m(p)}\,
\frac{d^2p}{(2\pi)^2}.
\tag{3}
\]

The possible value \(m=p=0\) is interpreted by the locally integrable massless measure. The elementary spatial Fourier identity for \(G_m\) gives

\[
C_0(t,r)=\int e^{-tE+ip\cdot r}\,d\rho(E,p),
\qquad t>0.
\tag{4}
\]

Thus the linear OS space embeds isometrically into \(L^2(\rho)\), with the positive-time point vector represented by

\[
k_{t,r}(E,p)=e^{-tE-ip\cdot r},
\qquad \|k_{t,r}\|_2^2=C_0(2t).
\tag{5}
\]

Point vectors in (5) are OS limits of ordinary mollified fields. Their pairwise inner products converge because reflected and unreflected centers remain separated; the covariance contact term contributes zero. The isometry on linear test observables follows by integrating (4), and the image of the completed linear space is a closed subspace of \(L^2(\rho)\). Surjectivity is unnecessary.

For \(a>|b|\), positivity and the same Yukawa integral imply

\[
\int e^{-2aE+2p\cdot b}\,d\rho(E,p)
=C_0\!\left(2\sqrt{a^2-|b|^2}\right).
\tag{6}
\]

One way to check (6) is first to fix \(m\). The measure \(d^2p/(2\omega_m(p))\) is the invariant positive-energy mass-shell measure, and a real Lorentz change of variables sends \((a,b)\) to \((\sqrt{a^2-|b|^2},0)\). This is a change of variables in an explicit integral, not an assumed Lorentz symmetry of the field. Integrating the resulting nonnegative identity against \(\mu\) proves (6). It can equally be checked by a Gaussian integral for the Yukawa kernel.

## A polynomial cluster shares this kernel

For any \(A\in\mathcal H_n\), project orthogonally onto \(\mathcal H_{n,1}\). Its image under the preceding isometry is \(g_A\in L^2(\rho)\), with

\[
\|g_A\|_2\le\|A\|_{\rm OS},
\qquad
F_A(t,r):=\mathbb E[\Phi(-t,r)A]
=\int e^{-tE+ip\cdot r}g_A(E,p)\,d\rho(E,p).
\tag{7}
\]

For a polynomial observable the first expression is understood by the OS point-vector limit. Formula (7) is one common Hilbert-space representation for all such clusters, rather than an independently chosen scalar Laplace representation for each cut.

It extends holomorphically to

\[
\mathcal T_n=\{(z_0,z_\perp)\in\mathbb C\times\mathbb C^2:
\Re z_0>|\Im z_\perp|\}.
\tag{8}
\]

Indeed, compact subsets of (8) retain a positive exponential margin in \(E\), which absorbs all polynomial factors needed for differentiation. Cauchy–Schwarz and (6) give the exact bound

\[
|F_A(z_0,z_\perp)|
\le\|A\|_{\rm OS}
\sqrt{C_0\!\left(2\sqrt{(\Re z_0)^2-|\Im z_\perp|^2}\right)}.
\tag{9}
\]

For \(C_0(x)=a|x|^{-2\Delta}\), this becomes

\[
|F_A(z)|\le
\sqrt a\,2^{-\Delta}\|A\|_{\rm OS}
\bigl((\Re z_0)^2-|\Im z_\perp|^2\bigr)^{-\Delta/2}.
\tag{10}
\]

There is also a simultaneous interpolation constraint. Define the analytic covariance kernel

\[
K(z,w)=\int
e^{-(z_0+\overline w_0)E+ip\cdot(z_\perp-\overline w_\perp)}\,d\rho.
\tag{11}
\]

For any finite list \(z_1,\ldots,z_\ell\in\mathcal T_n\),

\[
\begin{pmatrix}
[K(z_i,z_j)]_{i,j=1}^{\ell}&[F_A(z_i)]_{i=1}^{\ell}\\
[\overline{F_A(z_j)}]_{j=1}^{\ell}&\|A\|_{\rm OS}^2
\end{pmatrix}\succeq0.
\tag{12}
\]

To check (12) without presuming surjectivity of the linear isometry, work in \(L^2(\rho)\oplus\mathcal H_{n,1}^{\perp}\). Embed \(A\) as \((g_A,A-\Pi_1A)\), where \(\Pi_1\) is its linear-space projection, and use the evaluation vector \((e^{-\overline z_0E-ip\cdot\overline z_\perp},0)\). Their Gram matrix is exactly (12). When the upper-left matrix is invertible, its Schur complement says \(F^*K^{-1}F\le\|A\|_{\rm OS}^2\). For the Riesz covariance, the kernel is

\[
K(z,w)=a\bigl[(z_0+\overline w_0)^2+
(z_\perp-\overline w_\perp)\cdot
(z_\perp-\overline w_\perp)\bigr]^{-\Delta},
\tag{13}
\]

with the branch uniquely fixed by (11). No independent choice of branches or matrix completions is permitted in (12).

For any finite polynomial family \(A_\alpha\), the matrix

\[
\left[\langle A_\alpha,A_\beta\rangle_{\rm OS}
-\int\overline{g_{A_\alpha}}g_{A_\beta}\,d\rho\right]_{\alpha,\beta}
\succeq0
\tag{13a}
\]

is the Gram matrix of the components orthogonal to the linear subspace. Thus the one-versus-three fourth moments have a common spectral constraint involving the sixth-moment polynomial Gram matrix.

## A separated correlation with one complex insertion

Let the distinct real points \(y_2,\ldots,y_m\) lie strictly above the plane \(n\cdot x=c\). Their product defines an OS vector: mollifying each insertion makes its norm and every cross norm converge, since all reflected and unreflected points in those norms remain separated. Its squared norm is

\[
\|A\|_{\rm OS}^2
=S_{2m-2}(\theta_{n,c}y_2,\ldots,\theta_{n,c}y_m,
y_2,\ldots,y_m),
\tag{14}
\]

and is bounded by the known Wick pairing sum at these points. Formula (7) agrees with the analytic representative of \(S_m(x,y_2,\ldots,y_m)\) when \(x\) is real and below the plane. Consequently it continues that representative to

\[
\Re(n\cdot z)+|\Im(\pi_nz)|<c,
\tag{15}
\]

where \(\pi_n\) is orthogonal projection onto \(n^\perp\). Varying \(c<\min_{j\ge2}n\cdot y_j\) gives the union domain with the right side replaced by \(\min_{j\ge2}n\cdot y_j\). Both signs of every inherited normal are available. On overlaps the continuations agree by uniqueness from their real separated configurations.

The other \(m-1\) insertions remain real in this statement. Equations (9) and (12) do not bound the OS norm of a polynomial cluster whose own insertions have already been moved to an arbitrary complex configuration. That missing step prevents iteration into a global simultaneous complex rotation.

## What the linear null space does not supply

For a compactly supported positive-half-space test \(f\), its linear reflected norm is

\[
\int d\mu(m)\int\frac{d^2p}{(2\pi)^2\,2\omega_m(p)}
\left|\int_0^\infty e^{-\omega_m(p)t}\widehat f(t,p)\,dt\right|^2.
\tag{16}
\]

If the support of \(\mu\) has a finite accumulation point, vanishing of (16) forces \(f=0\). For almost every \(p\), the inner Laplace transform is entire in its energy argument and vanishes \(\mu\)-almost everywhere; continuity makes it vanish on the mass support. The accumulating energy values force the entire transform to vanish identically. Uniqueness of the Laplace and transverse Fourier transforms then gives \(f=0\).

For the target Riesz covariance, \(d\mu(m)\) is a positive constant times \(m^{2\Delta-2}\,dm\), so this injectivity applies. Thus the covariance supplies no exact compactly supported linear null ideal from which to deduce a local differential equation for the higher moments. A covariance contact term changes neither (16) nor this conclusion.

The cone statement concerns the linear projection of \(A\). It does not put the spectrum of the entire polynomial OS space inside that cone. In particular, spin-flip symmetry makes every even polynomial state orthogonal to the linear subspace; its \(g_A\) is zero. The theorem therefore gives no pair-versus-pair spectral bound. Cubic symmetry identifies the full OS spaces within the coordinate-normal orbit, and separately within the diagonal-normal orbit, but it does not map a coordinate normal to a diagonal normal. Radial covariance identifies the corresponding linear spaces; an extension to their polynomial spaces has not been proved.

A later [coordinate cone theorem](polynomial-coordinate-cone.md), followed by its [round-cone refinement](polynomial-round-cone.md), supplies the full nonlinear spectral bound \(H_i\ge\sqrt{P_j^2+P_k^2}\) and a joint round translation tube for coordinate time. Those proofs do not give rotations of the full hierarchy or arbitrary complex internal configurations.

Pointwise Wick inequalities do not provide the missing Gaussian norm comparison for signed polynomial kernels. For example, two ferromagnetic spins with \(g=\mathbb E\sigma_1\sigma_2\in(0,1)\) have

\[
\operatorname{Var}((\sigma_1-\sigma_2)^2)=4(1-g^2).
\tag{17}
\]

The same-covariance Gaussian pair has variance \(8(1-g)^2\) for that quadratic observable. Their ratio diverges as \(g\uparrow1\), although the Ising positive-test pairing inequalities hold. This finite-dimensional calculation only rejects that proposed norm inference. It is not a counterexample to the target continuum hierarchy or its possible rotation invariance.

## A quantitative shrinking-pair consequence

Here impose the additional contact-free bound

\[
0\le C(x)\le a|x|^{-p},\qquad 1<p<\frac32,
\tag{18}
\]

and the inherited Ising four-point covariance inequalities. In the target notation \(p=2\Delta\), so this section excludes the endpoint \(\Delta=3/4\). Fix a unit vector \(u\), an inherited mirror \(\theta\), and \(0<r\le1\). For real Schwartz \(f\), the centered point-split observable

\[
P_{r,u}(f)=\int f(x)
\bigl[\Phi(x-ru/2)\Phi(x+ru/2)-C(ru)\bigr]\,dx
\tag{19}
\]

exists as an \(L^2\) limit of point mollification. It satisfies

\[
\boxed{\quad
\mathbb E|P_{r,u}(f)-P_{r,\theta u}(f)|^2
\le C_f r^{3-2p}.
\quad}
\tag{20}
\]

The constant may depend on the covariance bound, \(u\), the mirror, and a fixed Schwartz seminorm of \(f\), but not on \(r\).

### Constructing the pair

For two pair directions \(u,v\), Lebowitz and GKS give

\[
0\le\operatorname{Cov}(\Phi(-ru/2)\Phi(ru/2),
\Phi(x-rv/2)\Phi(x+rv/2))
\le\sum_{\pm}
C\!\left(x+\frac r2(u\pm v)\right)
C\!\left(x-\frac r2(u\pm v)\right)
\tag{21}
\]

away from the indicated coincidences, with the corresponding mollified inequality everywhere. The arithmetic-geometric mean bound makes its right side at most a fixed sum of translated \(|x|^{-2p}\). Since \(2p<3\), this envelope is locally integrable. On the complement of arbitrarily small neighborhoods of its finitely many singular points, the mollified covariance converges by separated continuity. The integrals over those neighborhoods are uniformly small by the same locally integrable power bound, including when the two mollifier radii differ. Thus mixed second moments converge to a common limit, proving the \(L^2\) Cauchy assertion in (19). Schwartz tails are controlled by (18). No value of \(\Phi(x)^2\) is asserted.

### A shifted negative reflected form

Write \(D_r=P_{r,u}-P_{r,\theta u}\), viewed as a stationary real field in its center variable. It transforms with a minus sign under \(\theta\). Its covariance \(H_r\) is positive definite, even in the normal coordinate, and obeys an absolute bound by a fixed number of translated kernels \(|x-b|^{-P}\), with \(P=2p\in(2,3)\) and \(|b|\le2\).

All point-pair endpoints lie in the positive half-space when their center has normal height greater than \(r\). Full polynomial reflection positivity, first for the mollified observables and then by their \(L^2\) limits, therefore implies that

\[
-H_r(t+s+2r,y-y')
\tag{22}
\]

is a positive reflected kernel for \(t,s>0\). The conservative margin \(r\) is sufficient for every unit \(u\).

Let \(\gamma_r\) be the positive spectral measure of \(H_r\). Choose a real transverse Bessel test with \(\widehat g(k)=(1+|k|^2)^{-2}\), weight \(\gamma_r\) by \(|\widehat g(k)|^2\), and project onto the normal momentum to obtain \(\nu_r\). Its transverse convolution kernel is bounded, integrable, and exponentially decaying. Gaussian testing in the normal coordinate and the translated power envelope yield

\[
\nu_r([-R,R])\le C R^{P-2},\qquad R\ge1,
\tag{23}
\]

uniformly for \(0<r\le1\). To see the uniformity in the shifts, first integrate the power kernel over the two transverse coordinates, obtaining at most \(C|t-b_0|^{2-P}\). Convolution with a normalized normal Gaussian of width \(R^{-1}\) is bounded by \(CR^{P-2}\), uniformly in \(b_0\). The bounded and decaying transverse convolution justifies the first estimate; at large \(|t-b_0|\), the simpler bound \(C|t-b_0|^{-P}\) suffices.

Set

\[
J_r(\lambda)=\int\frac{\lambda}{\lambda^2+q^2}\,d\nu_r(q),
\qquad\lambda\ge1.
\tag{24}
\]

Dyadic summation in (23) gives

\[
J_r(\lambda)\le C\lambda^{P-3},\qquad
\int\frac{|q|}{\lambda^2+q^2}\,d\nu_r(q)
\le C\lambda^{P-3}.
\tag{25}
\]

Testing (22) on the normal exponential \(e^{-\lambda t}\mathbf1_{t>0}\) gives

\[
-\int\Re\frac{e^{-2iqr}}{(\lambda+iq)^2}\,d\nu_r(q)\ge0.
\tag{26}
\]

Smooth positive-half-line cutoffs pass to this test: their Fourier transforms have a common bound \(C\min(\lambda^{-1},|q|^{-1})\), whose square is integrable by (23). For the transverse test, use the Schwartz approximants \(\widehat g_\varepsilon(k)=e^{-\varepsilon|k|^2}(1+|k|^2)^{-2}\). Their convolution kernels are Gaussian smoothings of the bounded Bessel kernel, so (23) holds uniformly in \(\varepsilon\). Monotone convergence of \(|\widehat g_\varepsilon|^2\) and the normal Fourier bound then pass the reflected integral to \(g\). Since \(|e^{-2iqr}-1|\le2r|q|\), (25)–(26) imply

\[
J_r'(\lambda)
=-\int\Re(\lambda+iq)^{-2}\,d\nu_r(q)
\ge-Cr\lambda^{P-3}.
\tag{27}
\]

Integrating from \(1\) to \(1/r\) and using (25) at the upper endpoint yields

\[
J_r(1)\le C r^{3-P}.
\tag{28}
\]

Finally every fixed Schwartz \(f\) obeys

\[
|\widehat f(q,k)|^2\le
C_f(1+q^2)^{-1}(1+|k|^2)^{-4}.
\tag{29}
\]

Integrating (29) against \(\gamma_r\) identifies its upper bound as \(C_fJ_r(1)\), which proves (20) for arbitrary Schwartz tests.

This estimate controls a shrinking pair and an inherited mirror. It neither compares arbitrary orientations of a fixed pair nor removes a cubic-invariant spin-four dependence. The endpoint \(P=3\) is excluded both by the construction of the pair and by the decay required in (28).

## Remaining symmetry question

The mixed cone and the Gram inequality use a common piece of the full reflection-positive hierarchy that the earlier separate cut argument did not exploit. To continue several external insertions simultaneously, one still needs compatible bounds on the nonlinear polynomial sector or another way to control its complexified cluster vectors. The shrinking-pair result quantifies one local consequence of positivity, but it does not supply that missing global estimate. Higher-point rotations and special conformal covariance remain unproved.

## Review

Two collaborating reviewers and the research lead read and passed the complete proof. Checks covered the common linear OS representation, the mass-shell change of variables, contact terms, the complex Gram signs and cross-order remainder, point-cluster limits, the exact one-leg domain, the accumulating-mass null argument, pair construction, uniform translated spectral estimates, smooth Bessel approximation, the shifted reflected phase, and the exponent \(r^{3-2p}\). The requested explicit Gram embedding and Bessel approximation are included above. The review does not supply a spectral cone for the nonlinear sector or higher-point rotations.
