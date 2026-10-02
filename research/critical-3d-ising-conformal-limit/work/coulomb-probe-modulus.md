# A Coulomb modulus for overlapping field probes

Written 2026-10-02. The [separated Coulomb estimate](quantitative-coulomb-rigidity.md) has a quantitative extension to arbitrary fixed Schwartz probes, including overlapping supports. Tracking the dependence of its analytic continuation on the minimum separation, then integrating the Ising minimum-pairing bound near collisions, gives a double-logarithmic modulus for every mixed moment and every fixed finite-dimensional characteristic function. Adding fixed positive Gaussian observation noise also gives a total-variation modulus. These are bounds for already constructed Ising tangents and asymptotic lattice consequences; no finite-mesh rate or exclusion of the Coulomb endpoint is proved.

## Statement

Let \(X\) be any susceptibility-normalized Ising tangent, with covariance measure

\[
C=c\delta_0+C_0(x)\,dx,\qquad C([-1,1]^3)=1.
\]

Fix \(\lambda>1\), and put

\[
D=1-\frac{C([-\lambda,\lambda]^3)}{\lambda^2},
\qquad
J(D)=\log\log(e^e/D),\qquad 0<D<1.
\tag{1}
\]

Let \(\mathsf G\) be the normalized Coulomb Gaussian field with covariance

\[
C_{\mathsf G}(x)=\frac1{I_Q|x|},
\qquad I_Q=\int_{[-1,1]^3}|z|^{-1}\,dz.
\]

For a nonnegative Schwartz function \(H\), define its fourth defect by

\[
\eta_X(H)=-\kappa_4(X(H))\ge0.
\]

There are constants depending only on the fixed probes and \(\lambda\), not on the tangent, such that

\[
\boxed{
\eta_X(H)\le A_{H,\lambda}J(D)^{-2}.
}
\tag{2}
\]

If \(H\) has compact support, the stronger bound \(A_{H,\lambda}J(D)^{-3}\) holds. Define either right side to be zero at \(D=0\), where the earlier endpoint theorem already identifies \(X=\mathsf G\) in law.

For each fixed finite list of real Schwartz functions \(f_1,\ldots,f_n\),

\[
\boxed{
\left|
\mathbb E\prod_{i=1}^nX(f_i)
-\mathbb E\prod_{i=1}^n\mathsf G(f_i)
\right|
\le A_{f_1,\ldots,f_n,\lambda}J(D)^{-2}.
}
\tag{3}
\]

The exponent is again three when all probes are compactly supported. Odd moments vanish identically. The covariance itself has the stronger \(O(D)\) bound.

For a fixed vector of \(k\) real Schwartz probes, write \(X_f=(X(f_1),\ldots,X(f_k))\) and \(\mathsf G_f=(\mathsf G(f_1),\ldots,\mathsf G(f_k))\). For every fixed \(\sigma>0\), with an independent standard Gaussian vector \(Z\in\mathbb R^k\), there are \(A,\theta>0\) such that

\[
\boxed{
\left\|\mathcal L(X_f+\sigma Z)
-\mathcal L(\mathsf G_f+\sigma Z)\right\|_{\mathrm{TV}}
\le A\,J(D)^{-2\theta}.
}
\tag{4}
\]

The exponent becomes \(3\theta\) for compact probes. No uniformity as \(k\to\infty\) or \(\sigma\downarrow0\) is asserted.

There is also an explicit bound for the unsmoothed vector law. If \(d_{\mathrm{BL}}\) denotes the metric obtained by testing real functions bounded by one with Lipschitz constant at most one, then

\[
d_{\mathrm{BL}}(\mathcal L(X_f),\mathcal L(\mathsf G_f))
\le A[\log(eJ(D))]^{-1/4}.
\tag{4a}
\]

Its right side is zero at \(D=0\). This weaker modulus uses a noise level chosen as part of its proof; it is not obtained by taking \(\sigma\downarrow0\) in (4).

## Uniform covariance and collision bound

The earlier endpoint and contact results give

\[
\begin{gathered}
C([-r,r]^3)\le\max(1,r^2),\qquad
C_0(r)\le A\max(r^{-3},r^{-1}),\\
\int(1+|z|)^{-4}\,d|C-C_{\mathsf G}|(z)\le A_\lambda D,\\
0\le-u_4(x_1,x_2,x_3,x_4)
\le2\min_{\{ij,kl\}}C_0(x_i-x_j)C_0(x_k-x_l).
\end{gathered}
\tag{5}
\]

Here \(u_4\) is the density of the entire fourth-cumulant measure, including at the level of integration across collisions. The [contact theorem](contact-moment-decomposition.md) proves that this cumulant has no singular contact part. The borderline pointwise bound \(r^{-3}\) will not be integrated at zero.

Instead use the actual local covariance mass. For every nonnegative Schwartz \(H\),

\[
\|C_0*H\|_\infty
\le A\bigl(\|H\|_\infty+\|H\|_1\bigr)=:A_H.
\tag{6}
\]

Indeed the covariance mass in the unit ball is at most one. Outside that ball the \(1/r\) envelope is bounded, so its convolution is controlled by \(\|H\|_1\). The same argument includes the contact measure if needed.

On the tube \(|x_1-x_2|<d\), choose the alternate pairing \(13,24\) in (5), then integrate \(x_3,x_4\). For \(0<d\le1\),

\[
\begin{aligned}
&\int_{\{|x_1-x_2|<d\}}
|u_4(x)|\prod_{i=1}^4H(x_i)\,dx\\
&\qquad\le
2A_H^2\iint_{|x_1-x_2|<d}H(x_1)H(x_2)\,dx_1dx_2\\
&\qquad\le
2A_H^2\|H\|_1\|H\|_\infty\,|B(0,1)|\,d^3.
\end{aligned}
\tag{7}
\]

Summing over the six pairs gives the same \(O_H(d^3)\) bound on the union of all collision tubes, uniformly over the tangent family. This does not require a covariance power law near zero, a contact-free covariance, or a small value of \(D\).

There is also a uniform tail bound. On \(|x_1|>B\), use pairing \(12,34\) in (5) and (6). Summing over which point leaves the ball gives

\[
\int_{\{\max_i|x_i|>B\}}
|u_4(x)|\prod_iH(x_i)\,dx
\le A_H'\int_{|x|>B}H(x)\,dx
\le A_H'' B^{-6},\qquad B\ge1.
\tag{8}
\]

The last constant uses the finite sixth weighted \(L^1\) norm of \(H\). This tail estimate will permit a growing spatial box for Schwartz probes.

## Analytic continuation with explicit geometry

We record the dependence on the outer radius \(B\) and the minimum external separation \(d\) in the previous Coulomb proof. Assume \(B\ge1\), \(0<d\le1/8\), and fix \(p=(x_2,x_3,x_4)\) with \(|x_j|\le B\) and \(|x_j-x_l|\ge d\). Set

\[
F(x;p)=\Delta_xu_4(x,x_2,x_3,x_4).
\]

There are constants \(a,b,A,C>0\), with \(a,b,C\) universal and \(A\) allowed to depend on \(\lambda\), such that for \(0<\varepsilon\le d/8\),

\[
|F(x;p)|
\le A_\lambda\varepsilon^{-8}
D^{\,a e^{-C(B+1)/d}(\varepsilon/d)^b}
\tag{9}
\]

throughout a fixed cube of size \(O(B+1)\), outside the three \(\varepsilon\)-balls. Outside a slightly smaller such cube one has directly

\[
|F(x;p)|\le A_\lambda d^{-3}\sqrt D.
\tag{10}
\]

The slightly overlapping cubes cover every position needed below. The constants in these assertions do not conceal any further dependence on \(B\) or \(d\).

Here are the required quantitative details.

* Choose a seed point \(x_*=(-B-6,0,0)\). A coordinate plane separates a fixed real ball about it from the external triple, with a fixed margin. The OS norm of the Laplacian insertion is at most \(A_\lambda\sqrt D\), uniformly as its mollifier shrinks, by moving both test Laplacians onto the off-origin Yukawa covariance.
* The squared OS norm of the triple product is a six-point moment. Every pairing has at least one cross-plane pair, of distance bounded below by a fixed constant, and at most two within-side pairs, each of distance at least \(d\). Equation (5) bounds this squared norm by \(A d^{-6}\), so the norm is at most \(A d^{-3}\). Subtracting differentiated Wick terms costs at most \(A_\lambda Dd^{-3}\). This proves the real seed bound \(A_\lambda d^{-3}\sqrt D\); moving the plane gives (10).
* Quantitative separated analyticity gives \(F\) a complex germ of radius proportional to the minimum separation and amplitude at most \(A\varepsilon^{-8}\). On the seed ball one can take radius proportional to \(d\). The real-to-complex smallness argument on fixed radius ratios supplies an exponent \(a_0>0\) independent of \(B,d\). Its polynomial amplitude is absorbed by \(A_\lambda\varepsilon^{-8}\).
* Put \(h_0=d/8\). The three balls of radius \(h_0\) are disjoint. A straight path from the seed to a target outside these balls can be detoured along their spheres, with total length at most \(A(B+1)\). Complex balls of radius \(\kappa h_0\), for a sufficiently small universal \(\kappa>0\), require at most \(A(B+1)/d\) steps. Each three-circle step halves the smallness exponent.
* Inside one puncture ball, shrink radially by \(t_{l+1}=q t_l\), \(q=1-\kappa/2\). The displacement plus the next radius is at most twice the current radius. Reaching distance \(\varepsilon\) requires at most \(1+\log(h_0/\varepsilon)/(-\log q)\) additional steps. This contributes the power \((\varepsilon/d)^b\), where \(b=\log2/(-\log q)>0\).

Every complex ball stays inside the corresponding analytic germ. All germs agree on their overlapping real neighborhoods, so they describe the same function. Using the common upper amplitude \(A_\lambda\varepsilon^{-8}\) in the three-circle estimates proves (9). In particular, the only exponentially bad dependence is the displayed \(e^{-C(B+1)/d}\), coming from the number of fixed-size path steps.

## Puncture barrier

Let \(v(x)=-u_4(x,p)\). On the domain

\[
\Omega=B(0,R)\setminus\bigcup_{j=2}^4\overline{B(x_j,\varepsilon)},
\qquad R\ge2(B+4),
\]

the outer boundary satisfies \(v\le A d^{-3}/R\). On each small hole, an alternate pairing in (5) gives \(v\le A d^{-6}\). For example, near \(x_2\), both factors in \(C_{0,13}C_{0,24}\) have separation at least a fixed multiple of \(d\).

Combining (9) and (10), let

\[
E=A_\lambda\left[
\varepsilon^{-8}D^{\,a e^{-C(B+1)/d}(\varepsilon/d)^b}
+d^{-3}\sqrt D
\right].
\]

The supersolution

\[
\frac{A d^{-3}}R
+A d^{-6}\sum_{j=2}^4\frac{\varepsilon}{|x-x_j|}
+\frac E6(R^2-|x|^2)
\]

dominates \(v\) on every boundary component and has Laplacian \(-E\). The maximum principle applies without extending \(F\) through any puncture. At target points with \(|x|\le B\) and \(|x-x_j|\ge d\), it gives

\[
\boxed{
|u_4(x,p)|\le A_\lambda\left[
\frac{d^{-3}}R+\varepsilon d^{-7}
+R^2\varepsilon^{-8}
D^{\,a e^{-C(B+1)/d}(\varepsilon/d)^b}
+R^2d^{-3}\sqrt D
\right].
}
\tag{11}
\]

Choose

\[
\varepsilon=d^{10},\qquad R=d^{-6}.
\tag{12}
\]

For sufficiently small \(d\), with \(R\ge2(B+4)\), the first two terms in (11) equal \(O(d^3)\). The other terms are

\[
A_\lambda d^{-92}
\exp\!\left[-a\log(1/D)e^{-C(B+1)/d}d^{9b}\right],
\qquad
A_\lambda d^{-15}\sqrt D.
\tag{13}
\]

This is the needed bound with its full spatial dependence.

## Integrating the modulus

First suppose \(H\) is compactly supported in a fixed ball of radius \(B\). Write \(J=J(D)\), and choose

\[
d=\frac{A_0(B+1)}J,
\tag{14}
\]

where \(A_0>2C\) is fixed. For sufficiently small \(D\), all geometric restrictions hold. Since \(\log(1/D)\) is comparable to \(e^J\),

\[
\log(1/D)e^{-C(B+1)/d}d^{9b}
\ge a_B e^{J/2}J^{-9b}.
\tag{15}
\]

This dominates every multiple of \(\log(1/d)\). Thus both terms in (13) are \(o(d^3)\), and (11) bounds the separated integrand by \(A_{\lambda,B}d^3\). Integration against \(H^{\otimes4}\), followed by (7) on the omitted tubes, proves

\[
\eta_X(H)\le A_{H,\lambda}J^{-3}.
\tag{16}
\]

For a general nonnegative Schwartz \(H\), instead take

\[
B=1+J^{1/3},\qquad
d=\frac{A_0(B+1)}J.
\tag{17}
\]

Now \(d^3=O(J^{-2})\), \(R=d^{-6}\gg B\), and the same exponential estimate as (15), with only a polynomial change in \(J\), makes (13) negligible. Integrating over the box and collision tubes gives \(O_H(J^{-2})\). The outside-box contribution is \(O_H(B^{-6})=O_H(J^{-2})\) by (8). This proves (2).

All choices above are needed only for sufficiently small \(D\). For the remaining values, the uniform covariance and pairing bounds give a uniform fourth-defect bound, and \(J(D)\) is bounded on each remaining closed interval. Increasing the constant proves the stated inequalities for every tangent with \(D>0\). The case \(D=0\) was already settled by the qualitative Gaussian theorem.

## Every mixed moment and characteristic function

The Ising all-order Wick-defect inequality, recorded with its source in [the non-Gaussian criterion](non-gaussian-route.md#weighted-connection-criterion), gives for \(n\ge2\)

\[
0\le W_{2n}[C]-S_{2n}
\le\frac32\sum_{i<j<k<l}
(-U_4^{ijkl})\otimes W_{2n-4}[C].
\tag{18}
\]

This is an inequality of labelled measures and remains valid with contact covariance. For real tests dominated in absolute value by a common nonnegative Schwartz \(H\), its integrated absolute error is at most

\[
\frac32\binom{2n}{4}(2n-5)!!
\eta_X(H)\,V_X(H)^{n-2},
\qquad V_X(H)=\mathbb E X(H)^2.
\tag{19}
\]

The variances \(V_X(H)\) are uniformly bounded by (6). Products involving signed tests are controlled by the same nonnegative measure difference; no pointwise ordering of random field evaluations is asserted.

For fixed Schwartz \(f,g\), the weighted total-variation estimate in (5) gives

\[
|C(f,g)-C_{\mathsf G}(f,g)|\le A_{f,g,\lambda}D.
\tag{20}
\]

Indeed the convolution of their absolute values, multiplied by \((1+|z|)^4\), is bounded. Expanding the finitely many Wick products, (19), (20), and (2) prove (3). Smooth nonnegative Schwartz envelopes exist for each finite Schwartz family; a compact envelope can be chosen for compact probes.

There is also a useful explicit characteristic estimate. If \(|f|\le H\), then for real \(t\)

\[
\boxed{
\left|\mathbb E e^{itX(f)}
-e^{-t^2V_X(f)/2}\right|
\le\frac{\eta_X(H)t^4}{16}
e^{t^2V_X(H)/2}.
}
\tag{21}
\]

To derive it, expand both entire characteristic functions and apply (19) to each even moment. The coefficient sum is

\[
\frac32\sum_{n\ge2}
\frac{t^{2n}}{(2n)!}
\binom{2n}{4}(2n-5)!!V_X(H)^{n-2}
=\frac{t^4}{16}e^{t^2V_X(H)/2}.
\]

The Ising moment bounds justify absolute convergence. Adding at most \(A_{f,\lambda}t^2D\) using (20) compares (21) with the Coulomb characteristic function.

For a vector \(f_1,\ldots,f_k\), choose \(H\ge\sum_i|f_i|\). Apply (21) to the linear combination with coefficients divided by \(\|t\|_\infty\), and use scalar parameter \(\|t\|_\infty\). This proves, with fixed constants,

\[
|\varphi_{X_f}(t)-\varphi_{\mathsf G_f}(t)|
\le A\delta(D)e^{B|t|^2},
\qquad
\delta(D)=J(D)^{-2},
\tag{22}
\]

after absorbing the polynomial factor into the exponential. Compact probes permit \(\delta(D)=J(D)^{-3}\). In particular the modulus is uniform on every fixed bounded set of Fourier variables.

## Gaussian-smoothed total variation

Multiplication of (22) by \(e^{-\sigma^2|t|^2/2}\) gives an integrable bound after combining it with the trivial characteristic-function bound two. Both noisy laws have continuous densities. Let \(0<\delta<1\), enlarge \(B\) to be positive, and choose a Fourier cutoff

\[
R^2=\frac{\log(1/\delta)}{2B}.
\]

On \(|t|\le R\), (22) is at most \(A\delta^{1/2}\), before the additional Gaussian factor. Its integral is at most \(A\delta^{1/2}R^k\). Outside that ball, Gaussian integration bounds the integral by

\[
A e^{-\sigma^2R^2/4}
=A\delta^{\sigma^2/(8B)}.
\]

Fourier inversion therefore gives a density difference bounded uniformly by

\[
A\delta^a,\qquad
a=\min\{1/4,\sigma^2/(8B)\}>0,
\tag{23}
\]

for sufficiently small \(\delta\).

Each coordinate has a uniform sub-Gaussian tail. This follows directly from the even-moment pairing bounds with a nonnegative Schwartz envelope, and is preserved by adding the fixed Gaussian observation noise. A union bound gives a uniform vector tail \(A e^{-bL^2}\). Integrate the density difference over a physical ball of radius \(L\), and use this tail outside. Taking \(L^2=(a/b)\log(1/\delta)\), then absorbing its volume factor, gives

\[
\|\mathcal L(X_f+\sigma Z)
-\mathcal L(\mathsf G_f+\sigma Z)\|_{\mathrm{TV}}
\le A\delta^{a/2}.
\tag{24}
\]

This proves (4), for example with \(\theta=a/2\). Linear dependence among the probes causes no difficulty because the added noise is nondegenerate. The argument does not claim total-variation convergence of the unsmoothed finite-mesh spin vector, which is discrete.

## Unsmoothed law

The constants depending on a vanishing noise level can be tracked directly in (22). Let \(\delta=J^{-q}\), where \(q=2\) for Schwartz probes or \(q=3\) for compact probes, and put

\[
S=\log(e/\delta),\qquad
\sigma=S^{-1/4},\qquad R^2=\frac{S}{2B}.
\]

On the Fourier ball, the density-difference integral is at most \(A S^{k/2}e^{-S/2}\). Outside, the trivial characteristic bound and Gaussian integration give

\[
A\sigma^{-k}e^{-\sigma^2R^2/4}
=A S^{k/4}e^{-\sqrt S/(8B)}.
\]

Thus the noisy density difference is bounded uniformly by \(A e^{-c\sqrt S}\). The sub-Gaussian physical tails are uniform for \(0<\sigma\le1\). Integrating over the physical ball of radius \(S^{1/4}\) and using those tails outside shows that the noisy total-variation distance is at most \(A e^{-c'\sqrt S}\).

Adding or removing independent noise \(\sigma Z\) changes an expectation of a one-Lipschitz function by at most \(\sigma\mathbb E|Z|\). Apply this to both vector laws. Consequently,

\[
d_{\mathrm{BL}}(\mathcal L(X_f),\mathcal L(\mathsf G_f))
\le 2S^{-1/4}\mathbb E|Z|+A e^{-c'\sqrt S}
\le A[\log(eJ(D))]^{-1/4},
\tag{24a}
\]

proving (4a). Every dependence on the chosen noise level in this argument was explicit.

## Asymptotic lattice consequence

Let \(X_N(f)=(N^3\chi_N)^{-1/2}\sum_x\sigma_xf(x/N)\), and define

\[
D_{\lambda,N}
=1-\frac{\chi_{\lfloor\lambda N\rfloor}}{\lambda^2\chi_N},
\qquad D_{\lambda,N}^+=\max(D_{\lambda,N},0).
\]

Use the continuous conventions \(J(0)^{-q}=0\) and \([\log(eJ(0))]^{-1/4}=0\). The moment, characteristic-function, Gaussian-smoothed total-variation, and bounded-Lipschitz bounds have corresponding asymptotic lattice forms. For example, for a fixed nonnegative Schwartz \(H\),

\[
\limsup_{N\to\infty}
\left[-\kappa_4(X_N(H))
-A_{H,\lambda}J(D_{\lambda,N}^+)^{-2}\right]\le0.
\tag{25}
\]

The exponent is three for compact \(H\). Every fixed mixed-moment error and every fixed finite-vector characteristic error has the analogous inequality, with its respective constant. For Gaussian-smoothed total variation,

\[
\limsup_{N\to\infty}
\left[
\|\mathcal L(X_{N,f}+\sigma Z)
-\mathcal L(\mathsf G_f+\sigma Z)\|_{\mathrm{TV}}
-A J(D_{\lambda,N}^+)^{-2\theta}
\right]\le0.
\tag{26}
\]

To prove these assertions, any violating sequence has a field-convergent subsubsequence by the existing compactness theorem, with all Schwartz moments and convergence of the susceptibility ratio. Its limiting deficit is nonnegative. Apply the tangent bound and the continuity of the displayed modulus at zero.

For (26), weak convergence of the probe vectors implies pointwise convergence of their Gaussian-convolved densities, since the Gaussian kernel is bounded and continuous. These probability densities then converge in \(L^1\) by the elementary Scheffé argument. Thus total-variation distance to the fixed Coulomb noisy law also converges on the extracted subsubsequence. This supplies the additional continuity required beyond ordinary weak convergence.

The analogous bounded-Lipschitz assertion follows directly because that metric metrizes weak convergence on the finite-dimensional probe space. No total-variation assertion for the unsmoothed lattice vector is made.

Equations (25)–(26) contain an unspecified vanishing finite-mesh error; they are not explicit inequalities at each finite \(N\). They quantify attraction to the Coulomb endpoint if its scale deficit is small. The actual model's deficit, its non-Gaussian lower bound, its pure-power amplitude, and its conformal symmetry remain unresolved.

## Review

The explicit \(B,d\)-dependent continuation, collision integration, compact and Schwartz parameter choices, characteristic-series coefficient, and noisy and unsmoothed law arguments were independently derived and checked before writing. A complete written review passed the seed normalization, spatial constants, tail bounds, all-order summation, Fourier density estimate, and lattice Scheffé passage. Review narrowed the lattice statement to the actual moment and law bounds: internal continuum covariance total variation and analytic derivative estimates are not asserted for the atomic lattice covariance. The final unsmoothed-law section and its lattice consequence also passed a complete written reread. The proof quantifies the Coulomb alternative without establishing a non-Gaussian lower bound for the exact model.
