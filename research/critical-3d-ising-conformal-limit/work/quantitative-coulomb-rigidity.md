# Quantitative Coulomb endpoint rigidity

Written 2026-10-02. The qualitative Coulomb endpoint theorem has an explicit modulus for separated correlations. There is a universal \(\gamma>0\) such that, for every compact set \(K\) of separated four-point configurations, every susceptibility-normalized Ising tangent satisfies

\[
\sup_{x\in K}|u_4(x)|
\le C_{K,\lambda}
\left[\log\frac e{D_\lambda}\right]^{-\gamma},
\qquad
D_\lambda=1-\frac{M(\lambda)}{\lambda^2},\quad\lambda>1.
\tag{1}
\]

The right side is defined as zero when \(D_\lambda=0\). The same exponent controls every fixed-order separated hierarchy's distance from the Coulomb Wick hierarchy, with order- and configuration-dependent constants. The proof quantifies the OS-null, analytic-continuation, and removable-singularity argument without assuming rotations or absence of covariance contact. It gives no positive lower bound on \(D_\lambda\) for the exact lattice model.

## Retained input

Use the normalization and compact tangent family \(\mathcal K\) of [the endpoint theorem](gaussian-endpoint-scale-flow.md):

\[
Y_N(f)=(N^3\chi_N)^{-1/2}\sum_x\sigma_xf(x/N),
\qquad Q=[-1,1]^3,
\qquad M(R)=C(RQ),\quad M(1)=1.
\tag{2}
\]

Each covariance is \(C=c\delta_0+C_0\,dx\), with \(C_0\) radial nonnegative and nonincreasing. Its mass satisfies
\(M(R)\le\max(1,R^2)\). Write

\[
C_{\mathrm G}(x)=\frac1{I_Q|x|},
\qquad I_Q=\int_Q|z|^{-1}\,dz.
\tag{3}
\]

The [positive defect estimate](gaussian-endpoint-scale-flow.md#a-quantitative-covariance-bound) supplies

\[
c\le C_\lambda D_\lambda,\qquad
\|C-C_{\mathrm G}\|_{-4}
:=\int(1+|x|)^{-4}\,d|C-C_{\mathrm G}|(x)
\le C_\lambda D_\lambda.
\tag{4}
\]

In particular \(D_\lambda\ge0\), and \(D_\lambda=0\) identifies the full Coulomb Gaussian law. Below abbreviate \(D=D_\lambda\), and first suppose \(0<D<1\).

Local integrability and radial monotonicity give a useful envelope uniform over \(\mathcal K\):

\[
C_0(r)\le\frac{3M(r)}{4\pi r^3}
\le\frac3{4\pi}\max(r^{-3},r^{-1}).
\tag{5}
\]

The borderline small-distance power in (5) is a pointwise envelope, not an integrable covariance majorant.

The [contact theorem](contact-moment-decomposition.md) identifies the entire fourth cumulant as an ordinary density \(u_4\), real analytic off collisions, and gives

\[
0\le-u_4(x)\le
2\min\{C_{0,12}C_{0,34},C_{0,13}C_{0,24},C_{0,14}C_{0,23}\}.
\tag{6}
\]

The [quantitative analyticity theorem](quantitative-higher-analyticity.md) applies with a covariance contact term. Restricting its complex neighborhood to the first point and using Cauchy's estimate and (5) proves: if the minimum pair distance is at least \(\epsilon\), \(0<\epsilon\le1\), then
\(F=\Delta_{x_1}u_4\) has a holomorphic germ of radius \(a_4\epsilon\) in \(x_1\), bounded by

\[
|F|\le A\epsilon^{-8}.
\tag{7}
\]

Here \(a_4,A>0\) are universal, after decreasing the radius. The bounds do not depend on the configuration's diameter.

We will also use the uniform off-origin estimate

\[
\sup_{|x|\ge d}\bigl(|\Delta C_0(x)|+|\Delta^2 C_0(x)|\bigr)
\le A_{d,\lambda}D,\qquad d>0.
\tag{8}
\]

For completeness, in the normalized Yukawa representation
\(C_0(x)=\int e^{-m|x|}/(|x|K(m))\,dw(m)\), one has
\(\int\min(m,1)\,dw(m)\le A_\lambda D\),
\(K(m)\ge K(1)>0\) for \(m\le1\), and \(K(m)^{-1}\le A m^2\) for \(m\ge1\).
Away from zero,

\[
\Delta^k\frac{e^{-m|x|}}{|x|K(m)}
=\frac{m^{2k}e^{-m|x|}}{|x|K(m)},\qquad k=1,2.
\]

On \(|x|\ge d\) each expression is bounded by \(A_d\min(m,1)\): for small \(m\), use \(m^{2k}\le m\); for large \(m\), exponential decay controls \(m^{2k+2}\). These bounds also justify differentiation under the mass integral on every off-origin neighborhood. Integrating proves (8). The mass-zero term is harmonic. The same elementary estimates show
\(\sup_{|x|\ge d}|C_0(x)-C_{\mathrm G}(x)|\le A_{d,\lambda}D\).

## A small Laplacian on a strictly isolated insertion

Fix a compact configuration family \(K\), and choose \(B,d_0>0\) so that every coordinate point has norm at most \(B\) and every pair distance is at least \(d_0\). In this section fix \(p=(x_2,x_3,x_4)\) in that bounded separated family and vary \(x=x_1\).

First choose a fixed point \(x_*\) sufficiently far to the left of the cube containing \(p\). A coordinate plane separates a fixed ball about \(x_*\) from the three other insertions, with a margin bounded below independently of \(p\). Let \(\eta_h\) be a nonnegative normalized radial smooth mollifier of radius \(h\), and use a mollifier at each of the four insertions.

Let \(\theta\) be the separating coordinate reflection and let \(g_h\) be the mollifier centered at the reflected first point, so that its support and the three other mollifiers lie strictly on the same side of the plane. The reflected supports in the OS norm stay a fixed positive distance apart. Integrating both test-function Laplacians by parts therefore gives

\[
\begin{aligned}
\|Y(\Delta g_h)\|_{\mathrm{OS}}^2
&=\iint \Delta g_h(v)\Delta g_h(w)C_0(\theta v-w)\,dv\,dw\\
&=\iint g_h(v)g_h(w)\Delta^2 C_0(\theta v-w)\,dv\,dw
\le A_{K,\lambda}D.
\end{aligned}
\tag{9}
\]

The contact and all its derivatives vanish on these separated reflected supports. The Laplacian is preserved by the affine reflection, so no extra matrix or sign appears when derivatives move onto the covariance. Estimate (8) and the nonnegative unit integral of each mollifier prove the last inequality, uniformly as \(h\downarrow0\).

The OS norm of the triple product \(A_h\) at \(p\) is also uniformly bounded as \(h\downarrow0\). Indeed its squared norm is a six-point moment with all six reflected and unreflected centers separated by a fixed positive distance. Pairing domination and (5) bound it uniformly; contact terms do not meet these disjoint supports. OS Cauchy–Schwarz gives

\[
\left|\mathbb E\bigl[(\Theta Y(\Delta g_h))A_h\bigr]\right|
\le \|Y(\Delta g_h)\|_{\mathrm{OS}}\|A_h\|_{\mathrm{OS}}
\le A_{K,\lambda}\sqrt D.
\tag{10}
\]

The left side is the absolute value of the mollified \(\Delta_{x_1}s_4\). Separated smoothness permits letting \(h\downarrow0\), and subtracting the three differentiated Wick products costs at most \(A_{K,\lambda}D\) by (8). Since \(D<1\), it follows that

\[
|F(x;p)|\le A_{K,\lambda}\sqrt D
\quad\text{on a fixed real ball about }x_*.
\tag{11}
\]

Every estimate is uniform over the allowed external triples \(p\).

There is a second version uniform over all sufficiently distant \(x\). If \(x\) is outside the cube \([-B-4,B+4]^3\), select a coordinate with \(|x_i|>B+4\), and put a separating plane midway between that coordinate and the fixed level of the same sign at \(B+2\). The first point and the external triple have distances at least one from the plane. Every reflected separation entering (9) is therefore bounded below uniformly, and the six centers in the triple's OS norm have a uniform minimum pair distance. Estimate (8) applies at all distances above that fixed lower bound. Repeating (9)–(10) and the point-mollifier limit proves

\[
|F(x;p)|\le A_{K,\lambda}\sqrt D
\quad\text{outside that fixed cube}.
\tag{12}
\]

Only coordinate reflections and the covariance deficit are used here. Neither a moving plane trace nor an assumption of full rotations enters this estimate.

## Quantitative continuation around three punctures

We next propagate (11) through a fixed cube containing the exterior-estimate cube, the seed ball, and the three punctures \(x_2,x_3,x_4\), excluding balls of radius \(\epsilon\). Enlarge this cube once so that the small obstacle spheres used below lie strictly inside it. The required elementary analytic estimates are recorded explicitly.

**From a real ball to a complex ball.** Suppose a function is holomorphic and bounded by \(A\) on a fixed complex polydisk and is bounded by \(\delta\le A\) on its central real cube. In one variable, the subharmonic maximum principle on the disk slit along a smaller real interval bounds it on a smaller complex disk by
\(A^{1-\theta}\delta^\theta\), with \(\theta>0\) depending only on the fixed radius ratios. The harmonic measure of that interval is bounded below on the smaller disk away from its endpoints; the bound on the interval itself is already available. Apply this in the first coordinate with the others real, then in the second, then in the third. One obtains the same type of bound with exponent \(\theta^3>0\) on a smaller complex polydisk. Applied to (11), this starts a complex ball with a bound \(A_{K,\lambda}D^{a_K}\), \(a_K>0\).

**One ball-chain step.** Suppose \(F\) is bounded by \(A\) on the complex ball \(B(z,4r)\) and by \(\delta\le A\) on \(B(z,r)\). Applying the three-circle inequality to every complex line through \(z\) gives

\[
\sup_{B(z,2r)}|F|\le A^{1/2}\delta^{1/2}.
\tag{13}
\]

If \(B(z',r')\subset B(z,2r)\), this is a bound on the next small ball. Every step halves the exponent of \(D\).

**Only logarithmically many shrinking steps are needed.** Choose a fixed \(h_0<\min(d_0/8,1/8)\), reducing it if needed to start the working balls inside the complex seed ball, and take \(0<\epsilon\le h_0\). Outside the three disjoint balls \(B(x_j,h_0)\), paths in the fixed cube connect the seed ball to any target or to a radial entrance point on one such sphere. Straight paths detoured along the finitely many obstacle spheres have uniformly bounded length. Fixed-radius balls give at most \(N_0(K)\) steps there.

Inside \(B(x_j,h_0)\), the minimum configuration distance is \(t=|x-x_j|\). Choose a universal \(\kappa>0\) so small that the outer ball of radius \(4\kappa t\) is within the germ in (7). Proceed radially inward with

\[
t_{l+1}=q t_l,\qquad q=1-\kappa/2,\qquad r_l=\kappa t_l.
\tag{14}
\]

The displacement of consecutive centers is \(\kappa t_l/2\), and
\(\kappa t_l/2+r_{l+1}\le2r_l\). Thus (13) applies at each step. Stop at the requested radius, using a last shorter step if needed. Reaching any \(t\ge\epsilon\) requires at most

\[
N_0(K)+1+\frac{\log(h_0/\epsilon)}{-\log q}
\tag{15}
\]

steps. All germs are branches of the same separated real-analytic \(F\), so uniqueness on overlapping real neighborhoods supplies the gluing. The common amplitude in (7) can be taken as \(A_K\epsilon^{-8}\) throughout.

Define the universal constant

\[
b=\frac{\log2}{-\log q}>0.
\tag{16}
\]

Combining the fixed seed exponent, (13), and (15), and enlarging the amplitude so it dominates the seed constant, gives

\[
\boxed{\quad
|F(x;p)|\le
A_{K,\lambda}\epsilon^{-8}D^{a_{K,\lambda}\epsilon^b}
\quad}
\tag{17}
\]

throughout the fixed cube outside the three \(\epsilon\)-balls. The constant \(a_{K,\lambda}>0\) may be small. The exponent \(b\) depends only on the universal analytic germ radius, not on \(K\), \(\lambda\), or the tangent law. This distinction will give a universal positive exponent in (1).

## A barrier for the connected four-point function

Put \(v(x)=-u_4(x,x_2,x_3,x_4)\ge0\), and consider

\[
\Omega_{R,\epsilon}
=B(0,R)\setminus\bigcup_{j=2}^4\overline{B(x_j,\epsilon)},
\tag{18}
\]

where \(R\ge R_0(K)\) and \(0<\epsilon\le\epsilon_0(K)\). The holes are disjoint and inside the outer ball.

On the outer sphere, (5)–(6) give \(v\le A_K/R\), because one covariance factor joins \(x\) to a fixed external point while the other pair stays separated. On the boundary of each hole, \(v\le A_K\) uniformly in \(\epsilon\). For example, near \(x_2\), use \(C_{0,13}C_{0,24}\) in (6); neither factor becomes singular. Use the corresponding alternate pairing near \(x_3\) and \(x_4\).

Equations (12) and (17) supply, throughout \(\Omega_{R,\epsilon}\),

\[
|\Delta v|\le \mathcal E_{R,\epsilon}(D)
:=
A_{K,\lambda}\left[
\epsilon^{-8}D^{a_{K,\lambda}\epsilon^b}
+\sqrt D\right].
\tag{19}
\]

The explicit supersolution

\[
B_{R,\epsilon}(x)
=\frac{A_K}{R}
+A_K\sum_{j=2}^4\frac{\epsilon}{|x-x_j|}
+\frac{\mathcal E_{R,\epsilon}(D)}6(R^2-|x|^2)
\tag{20}
\]

dominates \(v\) on every boundary component and has Laplacian
\(-\mathcal E_{R,\epsilon}(D)\). Hence
\(\Delta(v-B_{R,\epsilon})\ge0\), and the maximum principle gives \(v\le B_{R,\epsilon}\) in \(\Omega_{R,\epsilon}\).
At the original first points \(x_1\) in \(K\), all distances to the holes are at least \(d_0\). Consequently

\[
\sup_K|u_4|
\le A_K(R^{-1}+\epsilon)
+A_{K,\lambda}R^2
\left[\epsilon^{-8}D^{a_{K,\lambda}\epsilon^b}
+\sqrt D\right].
\tag{21}
\]

This finite-parameter estimate is the quantitative version of the harmonic-removability argument. No claim that \(\Delta u_4\) extends regularly through a collision was used.

## Optimize the parameters

Let

\[
L=\log(e/D),\qquad
\gamma=\frac1{2b}>0,\qquad
\epsilon=L^{-\gamma},\qquad R=L^\gamma.
\tag{22}
\]

For sufficiently small \(D\), these parameters meet the restrictions in (18). Since \(\epsilon^b=L^{-1/2}\), the two error terms on the second line of (21) are bounded by constants times

\[
L^{10\gamma}\exp(-a_{K,\lambda}\sqrt L/2),
\qquad
L^{2\gamma}\exp(-(L-1)/2).
\tag{23}
\]

Both are \(o(L^{-\gamma})\). The first line of (21) is \(O(L^{-\gamma})\), proving (1) for small \(D\). For the remaining \(D\) in a fixed compact subinterval of \((0,1)\), the uniform separated bound (6) permits enlarging \(C_{K,\lambda}\). At \(D=0\), the existing Coulomb Gaussian identification gives the asserted zero value. Thus (1) holds for every tangent.

The exponent is explicit in terms of the universal analytic-neighborhood constant through (14), (16), and (22). No numerically useful value or optimality is claimed. Its importance is that this is a proved modulus, not only compactness-based existence of some modulus.

## Higher order and lattice consequence

For every fixed even \(n\ge2\) and compact \(K_n\subset\operatorname{Conf}_n(\mathbb R^3)\), the [all-order Ising Wick-defect inequality](non-gaussian-route.md#weighted-connection-criterion) gives

\[
\sup_{x\in K_n}|s_n(x)-W_n[C_{\mathrm G}](x)|
\le C_{K_n,\lambda}[\log(e/D)]^{-\gamma}.
\tag{24}
\]

For \(n=2\), this is the covariance estimate. For \(n\ge4\), the difference from \(W_n[C_0]\) is bounded by a finite sum of four-point defects times remaining covariance pairings. Every relevant four-point subconfiguration stays in a fixed separated compact set, so (1) applies with the same \(\gamma\), and (5) bounds the other factors. The difference between \(W_n[C_0]\) and \(W_n[C_{\mathrm G}]\) is \(O(D)\) by the off-origin consequence of (8). Odd moments vanish. These are separated-correlation estimates; (24) does not claim an explicit rate for arbitrary overlapping Schwartz smears or the whole law.

There is an asymptotic lattice formulation. Define

\[
D_{\lambda,N}
=1-\frac{\chi_{\lfloor\lambda N\rfloor}}{\lambda^2\chi_N},
\qquad
\omega_\gamma(s)=
\begin{cases}[\log(e/s)]^{-\gamma},&0<s\le1,\\0,&s=0,\end{cases}
\]

and, for \(y_i=z_i/N\),

\[
u_{4,N}(y)
=\left(\frac{N^3}{\chi_N}\right)^2
U_4(z_1,z_2,z_3,z_4).
\tag{25}
\]

For every compact separated \(K\),

\[
\limsup_{N\to\infty}
\left[
\sup_{y\in K\cap(N^{-1}\mathbb Z^3)^4}|u_{4,N}(y)|
-C_{K,\lambda}\omega_\gamma(\max(D_{\lambda,N},0))
\right]\le0.
\tag{26}
\]

Take the supremum as zero when the discrete set is empty. If (26) failed, tightness would supply a field-convergent subsubsequence, with moment convergence, convergence of the susceptibility ratio, and locally uniform separated lattice correlations. A convergent subsequence of maximizing tuples in \(K\) would then contradict (1). The limiting deficit is nonnegative; clipping a possibly negative finite-lattice deficit at zero is therefore compatible with every such limit.

For example, an eventual lower bound \(\sup_K|u_{4,N}|\ge\eta>0\) would force a positive lower bound on \(\liminf_ND_{\lambda,N}\), quantitatively of size at least
\(\exp[-C_{K,\lambda}\eta^{-1/\gamma}]\) after adjusting constants. This recovers the upper-doubling gap from a separated non-Gaussian witness with a specified modulus. Neither that witness nor a finite-mesh error bound in (26) is established here. No fixed power normalization, unique full law, non-Gaussianity, or conformal covariance follows from this estimate alone.

## Review

The complete amended note passed independent written review. The checks covered the off-origin spectral derivatives, affine-reflection integration by parts, uniform point-mollifier limit, adaptive analytic chain, puncture barrier, optimization, higher-order comparison, and asymptotic lattice consequence. Separate derivation checks passed the same main analytic and probabilistic steps. The estimate remains restricted to separated correlations and does not exclude the Coulomb tangent for the exact model.
