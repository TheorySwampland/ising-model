# Spectral density from a homogeneous Lipschitz covariance

Written 2026-09-29. A homogeneous covariance of degree \(-p\), with \(1<p<2\), has a continuous spectral density away from zero if its angular function is Lipschitz. The proof is an explicit Abel-regularized Fourier integral. The already established lattice gradient bound supplies this regularity under a nonzero full pure-power covariance limit of the specified critical Ising model, without assuming rotational symmetry or a Riesz form for that limit.

## Fourier statement

Let \(1<p<2\), put \(q=3-p\in(1,2)\), and let \(h:S^2\to\mathbb R\) be even and Lipschitz. Define the locally integrable tempered function

\[
C(x)=|x|^{-p}h(x/|x|),\qquad x\ne0.
\]

Use the Fourier convention \(\widehat C(k)=\int e^{-ik\cdot x}C(x)\,dx\), interpreted distributionally. For a unit vector \(\xi\), choose an orthonormal frame \(e_1,e_2\) of \(\xi^\perp\), and define

\[
A_\xi(t)=\int_0^{2\pi}
h\left(t\xi+\sqrt{1-t^2}(e_1\cos\varphi+e_2\sin\varphi)\right)\,d\varphi,
\qquad -1\leq t\leq1.
\tag{1}
\]

This quantity is independent of the frame. Then \(\widehat C\) is the locally integrable density

\[
\boxed{
\begin{aligned}
F(k)&=\Gamma(q)\cos(\pi q/2)|k|^{-q}\,
\mathcal A(k/|k|),\qquad k\ne0,\\
\mathcal A(\xi)&=
\int_{-1}^1 |t|^{-q}[A_\xi(t)-A_\xi(0)]\,dt
+\frac{2A_\xi(0)}{1-q}.
\end{aligned}}
\tag{2}
\]

The integral in (2) is absolutely convergent. The function \(F\) is continuous off zero, homogeneous of degree \(-q=p-3\), and satisfies

\[
|F(k)|\leq C_p\bigl(\|h\|_\infty+\operatorname{Lip}(h)\bigr)|k|^{p-3}.
\tag{3}
\]

If \(C\) is a positive-definite covariance distribution, then \(F(k)\geq0\) for every \(k\ne0\). The conclusion is about an actual density, with no additional spectral measure supported at the origin.

## Abel integral

For \(\varepsilon>0\), the function \(C_\varepsilon(x)=e^{-\varepsilon|x|}C(x)\) belongs to \(L^1(\mathbb R^3)\). Its radial integral is explicit:

\[
\begin{aligned}
\widehat C_\varepsilon(k)
&=\int_{S^2}h(\omega)
\int_0^\infty r^{q-1}e^{-(\varepsilon+ik\cdot\omega)r}\,dr\,d\omega\\
&=\Gamma(q)|k|^{-q}
\int_{-1}^1 A_\xi(t)\operatorname{Re}(\eta+it)^{-q}\,dt,
\quad \xi=k/|k|,\quad\eta=\varepsilon/|k|.
\end{aligned}
\tag{4}
\]

Evenness of \(h\) makes the imaginary part vanish. The spherical area element in these coordinates is \(dt\,d\varphi\).

For \(|t|\leq1/2\), Lipschitz continuity on the sphere gives, uniformly in \(\xi\),

\[
|A_\xi(t)-A_\xi(0)|
\leq C\operatorname{Lip}(h)|t|.
\tag{5}
\]

Indeed, moving from the equator to latitude \(t\) changes the displayed unit vector by at most \(|t|+|\sqrt{1-t^2}-1|\leq2|t|\). Away from this interval, \(4\pi\|h\|_\infty\) bounds the difference. Since

\[
|\operatorname{Re}(\eta+it)^{-q}|\leq|t|^{-q},
\]

the part of (4) with \(A_\xi(t)-A_\xi(0)\) is dominated near zero by \(C|t|^{1-q}\). This is integrable precisely because \(q<2\), equivalently \(p>1\). Dominated convergence gives

\[
\int_{-1}^1[A_\xi(t)-A_\xi(0)]
\operatorname{Re}(\eta+it)^{-q}\,dt
\longrightarrow
\cos(\pi q/2)\int_{-1}^1|t|^{-q}[A_\xi(t)-A_\xi(0)]\,dt.
\tag{6}
\]

The remaining constant part must be integrated before taking the limit. Its exact value is

\[
I_q(\eta):=\int_{-1}^1\operatorname{Re}(\eta+it)^{-q}\,dt
=\frac{2\operatorname{Im}(\eta+i)^{1-q}}{1-q}.
\tag{7}
\]

Equation (7) uses the principal complex-power branch, positive on the positive real axis. Thus

\[
I_q(\eta)\longrightarrow\frac{2\cos(\pi q/2)}{1-q},
\qquad
|I_q(\eta)|\leq\frac2{q-1}\quad(\eta>0).
\tag{8}
\]

Equations (4), (6), and (8) prove the pointwise formula (2) and, uniformly in \(\varepsilon>0\),

\[
|\widehat C_\varepsilon(k)|
\leq C_p\bigl(\|h\|_\infty+\operatorname{Lip}(h)\bigr)|k|^{-q}.
\tag{9}
\]

The bound is locally integrable at zero because \(q<3\), and integrable at infinity after multiplication by a Schwartz test. Therefore dominated convergence identifies the Fourier transforms in the whole space \(\mathcal S'\). Since \(C_\varepsilon\to C\) in \(\mathcal S'\), this proves \(\widehat C=F\) globally and excludes an unaccounted term supported at zero.

## Continuity and positivity

Around any fixed \(\xi_0\in S^2\), choose a smooth local family of rotations taking \(\xi_0\) to \(\xi\). Transporting the equatorial frame by these rotations shows that \(A_\xi(t)\) is continuous in \(\xi\) for every \(t\), including \(t=0\). Equation (5) supplies a common integrable bound for the subtracted integrand in (2). Dominated convergence makes \(\mathcal A\) continuous. There is no need to choose a continuous tangent frame on the entire sphere at once.

The same estimates give (3). Homogeneity is explicit in (2). If \(C\) is positive definite, its Fourier transform is a positive tempered measure by the Bochner–Schwartz theorem. Its representation by the continuous off-origin density \(F\) then forces \(F\geq0\) there. The Abel-regularized functions themselves need not be assumed reflection positive; their only role is Fourier computation.

In fact the angular spectral function is Hölder with exponent \(p-1=2-q\). In a smooth local rotation frame, the difference of the two subtracted latitude averages at \(\xi,\zeta\) is bounded by \(C\operatorname{Lip}(h)\min(|t|,|\xi-\zeta|)\). Splitting its integral in (2) at \(|t|=|\xi-\zeta|\) gives \(C|\xi-\zeta|^{2-q}\). The constant term in (2) is Lipschitz in direction. A finite covering of the sphere globalizes this estimate. Continuity alone suffices for the application below.

As a normalization check, when \(h\equiv b>0\), the integral difference in (2) vanishes and the coefficient becomes

\[
\frac{4\pi b\,\Gamma(3-p)\cos(\pi(3-p)/2)}{p-2}>0,
\]

which agrees with the radial Riesz Fourier constant in this convention. This check does not enter the proof for a nonconstant angular function.

## Application to a full Ising covariance limit

Consider the exact critical nearest-neighbor free state in [the problem](../input/problem.md), with \(G(x)=\mathbb E[\sigma_0\sigma_x]\). Assume there exist \(c>0\) and \(\Delta\in(1/2,1)\), put \(p=2\Delta\in(1,2)\), and suppose the fields

\[
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_x f(ax)
\]

have finite second moments converging for every pair of real Schwartz tests, along the full limit \(a\downarrow0\), to a nonzero covariance \(Q\). This assumption does not specify the separated-point kernel, rotational invariance, higher moments, or the law of the limiting field.

The [one-test block bound](compactness-route.md#one-test-compactness-criterion) supplies a common continuous Schwartz seminorm controlling these covariances once a fixed nonnegative bump variance is bounded. Hence \(Q\) is continuous, and its nonzero restriction is detected already by compact smooth tests, which are dense in the Schwartz space.

The [one-variance MMS argument](exponent-obstruction.md#upper-bound-from-one-smeared-variance) needs only boundedness of one nonnegative smeared variance and gives

\[
G(x)\leq C(1+|x|)^{-p}.
\tag{10}
\]

The independent [additive gradient estimate](two-point-regularity.md#additive-gradient-estimate), together with (10), gives

\[
|G(x+e_i)-G(x)|\leq C(1+|x|)^{-p-1}.
\tag{11}
\]

Consequently the multilinear interpolants of

\[
C_a(ax)=c^2a^{-p}G(x)
\]

are equibounded and equi-Lipschitz on every compact set away from zero. Every scale sequence has a locally uniformly convergent subsequence there, with a nonnegative locally Lipschitz limit \(C\) satisfying \(|C(z)|\leq C_0|z|^{-p}\).

For compact smooth tests \(f,g\), the contribution to their lattice covariance from \(|a(y-x)|\leq\delta\) is bounded in absolute value by

\[
C_{f,g}\bigl(a^{3-p}+\delta^{3-p}\bigr).
\tag{12}
\]

To see this, the number of relevant \(x\)'s is \(O(a^{-3})\), while (10) gives \(\sum_{|z|\leq\delta/a}G(z)\leq C[1+(\delta/a)^{3-p}]\). Multiply by the covariance prefactor \(a^{6-p}\). The same locally integrable bound controls the limiting integral near the diagonal. Away from the diagonal, local uniform convergence and Riemann sums therefore identify

\[
Q(f,g)=\iint f(u)g(v)C(v-u)\,du\,dv.
\tag{13}
\]

Shrinking separated smooth bumps identifies every value \(C(z)\), \(z\ne0\), from \(Q\). Hence all subsequential profiles agree, and the full family of interpolants converges locally uniformly off zero. Equation (12) prevents an additional covariance contact term. The bound \(|C(z)|\leq C_0|z|^{-p}\) makes the right side of (13) a continuous bilinear form on Schwartz tests, so density extends (13) to every pair of such tests. Thus \(Q\ne0\) implies \(C\ne0\), and positivity of \(Q\) makes \(C\) positive definite. Cubic lattice symmetry passes to \(C\), including evenness.

The pure-power normalization and full covariance convergence also force homogeneity. For \(f_\lambda(x)=f(x/\lambda)\), the exact identity

\[
\Phi_a(f_\lambda)=\lambda^{3-\Delta}\Phi_{a/\lambda}(f)
\]

gives \(Q(f_\lambda,g_\lambda)=\lambda^{6-p}Q(f,g)\). Using (13) and shrinking separated bumps yields

\[
C(\lambda z)=\lambda^{-p}C(z),\qquad \lambda>0,\quad z\ne0.
\tag{14}
\]

Thus \(h=C|_{S^2}\) is even and Lipschitz, and the Fourier theorem applies. The limiting covariance has a continuous nonnegative density \(F\) off zero, homogeneous of degree \(p-3\), with

\[
0\leq F(k)\leq A|k|^{p-3}.
\tag{15}
\]

No rotational invariance was used in deriving (10)–(15). Separately, the critical bubble divergence and (10) force \(p\leq3/2\), as in the exponent note. This restricts the possible exponent of the hypothesized limit without proving that one exists.

The covariance also inherits reflection positivity across the coordinate and diagonal lattice mirrors described in [the reflection note](reflection-rigidity.md#question-and-mirror). Their finite-graph conditional-square arguments pass directly through the assumed second-moment convergence for tests supported strictly inside the half-space. Accordingly, (15) verifies the continuous-density and power-bound hypotheses of [the full mirror-rigidity theorem](mirror-radiality.md); it does not assume its radial conclusion.

## Scope and review

The full-limit assumption in the application is essential to the stated homogeneity deduction. A generic susceptibility-normalized subsequential profile is locally Lipschitz, but it need not be homogeneous; this note does not supply a density theorem for every such profile. The endpoint \(p=1\) is also excluded: a Lipschitz difference only gives the nonintegrable majorant \(|t|^{-1}\) in (6), so that endpoint requires a different argument or stronger angular regularity.

The Fourier theorem is a direct calculation rather than an imported regularity assertion. The research lead independently derived its Abel constant and uniform distributional bound before this note was written, then read and passed the complete note. Two additional independent reviewers read and passed the complete written proof, including the Fourier constant, the global dominated passage, the angular regularity, and the Ising covariance application without assumed isotropy.
