# Mirror positivity and radial covariance

Written 2026-09-29. The main analytic theorem below proves rotational invariance of a continuous spectral density from coordinate and diagonal mirror positivity and a sufficiently decaying power bound. Unlike the earlier planar argument, it treats planes at nonzero transverse momentum. The [homogeneous Fourier calculation](homogeneous-spectral-density.md) verifies its density hypothesis for a full pure-power Ising covariance limit. The resulting Ising conclusion is conditional on existence of a nonzero such limit; it does not establish that limit or rotational invariance of its higher moments.

## Analytic theorem

Let \(F:\mathbb R^3\setminus\{0\}\to[0,\infty)\) be continuous and invariant under signed coordinate permutations. Suppose

\[
F(k)\le A|k|^{-2s},\qquad \frac12<s<1,
\tag{1}
\]

and that the covariance with spectral density \(F\) is reflection positive across all mirrors with normals

\[
e_i,\qquad (e_i\pm e_j)/\sqrt2.
\tag{2}
\]

Then \(F\) is rotationally invariant. If in addition it is homogeneous of degree \(-2s\), then

\[
F(k)=a|k|^{-2s},\qquad a\ge0.
\tag{3}
\]

Homogeneity is not needed for the rotational-invariance step; the global bound (1) is sufficient. No action, stress tensor, or continuum rotation symmetry enters the assumptions.

## Fiber representation

For any normal \(n\) in (2) and nonzero real \(k\perp n\), the one-dimensional fiber is integrable because \(2s>1\):

\[
q\longmapsto F(qn+k)\in L^1(\mathbb R).
\]

Its inverse Fourier transform is continuous and positive definite. Transverse Fourier localization of reflection positivity makes it reflection positive for almost every transverse \(k\). The bound (1), together with continuity and dominated convergence, extends this to every \(k\ne0\). The continuous one-dimensional representation in [Neeb–Ólafsson, Proposition 3.1](https://arxiv.org/html/1206.2039v2#S3.SS1) then gives a positive mixture of \(e^{-\lambda|t|}\). Its zero-energy atom vanishes by the Riemann–Lebesgue lemma. Fourier transformation yields

\[
F(qn+k)=S_k(q^2),\qquad
S_k(z)=\int_{[0,\infty)}\frac{d\rho_k(t)}{z+t},\qquad \rho_k\ge0.
\tag{4}
\]

The integral is holomorphic on \(\mathbb C\setminus(-\infty,0]\). A directly useful bound is

\[
|S_k(re^{i\theta})|
\le\sec(\theta/2)S_k(r),\qquad r>0,\quad |\theta|<\pi.
\tag{5}
\]

Indeed \(|re^{i\theta}+t|\ge\cos(\theta/2)(r+t)\). This bound uses no finite spectral moment or expansion at a threshold.

The exact primary version is preserved as [HTML](../input/arxiv/1206.2039v2/paper.html), with its [version page](../input/arxiv/1206.2039v2/abs.html) and [retrieval record](../input/arxiv/1206.2039v2/metadata.json). Proposition 3.1 was checked directly in that version. The source-package endpoints were unavailable; the record does not represent their TeX as downloaded.

## Joint continuation at a fixed offset

Fix a real third momentum \(u\), and write

\[
f(x,y;u)=F(\sqrt x,\sqrt y,u),\qquad x,y>0.
\]

Independent coordinate sign symmetry makes this notation unambiguous. Each variable separately has the Stieltjes continuation (4) while the other is positive real. We construct a joint continuation with a bound that remains uniform when \(x,y\) become large and nearly opposite complex numbers.

For any \(L>0\), define on real \(a,b\)

\[
G_L(a,b)=e^{-a^2-b^2}L^s f(Le^a,Le^b;u).
\tag{6}
\]

For real \(a,b\) and \(|t|<\pi\), continuing only its first variable gives, by (1) and (5),

\[
\begin{aligned}
|G_L(a+it,b)|
&\le A e^{\pi^2}\sec(t/2)e^{-a^2-b^2}
(e^a+e^b+u^2/L)^{-s}\\
&\le A e^{\pi^2}\sec(t/2)
e^{-a^2-b^2+s(|a|+|b|)}.
\end{aligned}
\tag{7}
\]

The same bound holds for \(G_L(a,b+it)\). Thus, with a constant depending only on \(s\),

\[
\|G_L(\cdot+it,\cdot)\|_2,
\quad\|G_L(\cdot,\cdot+it)\|_2
\le\frac{C_sA}{\pi-|t|}.
\tag{8}
\]

The constants are independent of \(L\) and \(u\). The Gaussian decay in the real variables also holds uniformly on every closed smaller strip, so elementary contour shifting in the first variable, then ordinary Fourier transformation in the second, gives

\[
\widehat{G_L(\cdot+it,\cdot)}(\xi,\eta)
=e^{-t\xi}\widehat G_L(\xi,\eta).
\]

No joint holomorphic extension is assumed at this stage. Contour shifting uses only the separate continuation and the pointwise majorant (7); the vertical-end integrals vanish by Gaussian decay. Repeating in the other variable and using Plancherel, for \(0<\alpha<\pi\), gives four bounds with weights \(e^{\pm2\alpha\xi}\) and \(e^{\pm2\alpha\eta}\). Since the largest of these four weights is \(e^{2\alpha\max(|\xi|,|\eta|)}\),

\[
\int_{\mathbb R^2}
e^{2\alpha\max(|\xi|,|\eta|)}
|\widehat G_L(\xi,\eta)|^2\,d\xi\,d\eta
\le\frac{C_sA^2}{(\pi-\alpha)^2}.
\tag{9}
\]

Now let \(z_1,z_2\in\mathbb C\), and put \(b_0=|\operatorname{Im}z_1|+|\operatorname{Im}z_2|<\pi\). Fourier inversion defines a joint holomorphic extension to this domain. To bound it, choose \(b_0<\alpha<\pi\) and use Cauchy–Schwarz with (9):

\[
|G_L(z_1,z_2)|
\le\frac{C_sA}{\pi-\alpha}
\left(\int_{\mathbb R^2}
e^{-2(\alpha-b_0)\max(|\xi|,|\eta|)}\,d\xi\,d\eta\right)^{1/2}.
\]

The integral equals \(2/(\alpha-b_0)^2\). Taking \(\alpha=(\pi+b_0)/2\) proves the decisive estimate

\[
\boxed{
|G_L(z_1,z_2)|\le C_sA\delta^{-2},\qquad
\delta=\pi-|\operatorname{Im}z_1|-|\operatorname{Im}z_2|>0.
}
\tag{10}
\]

The Fourier integral and all its derivatives converge locally uniformly in this domain, proving holomorphy. Its restriction to the real plane equals (6): the inversion agrees almost everywhere by Plancherel and everywhere by continuity. There is no additional derivative or dimension factor in the zero-derivative bound (10).

Using principal logarithms and undoing (6), we obtain a joint continuation of \(f\) to

\[
\mathcal D=
\{(x,y):x,y\notin(-\infty,0],\quad
|\arg x|+|\arg y|<\pi\}.
\tag{11}
\]

The continuations produced with different \(L\) agree: this is a connected domain, and they coincide on its positive real quadrant, an open totally real uniqueness set. For each \(L\), (10) gives

\[
|f(x,y;u)|
\le C_sA L^{-s}\delta^{-2}
\left|\exp\left((\log(x/L))^2+(\log(y/L))^2\right)\right|,
\tag{12}
\]

where \(\delta=\pi-|\arg x|-|\arg y|\). In particular, the exponential factor is bounded whenever \(|x|/L\) and \(|y|/L\) stay between two fixed positive constants. Their arguments remain in \((-\pi,\pi)\), so the imaginary parts of the logarithms do not enlarge that modulus.

## Complex rotation and cubic cancellation

Fix \(R>0\), representing the squared radius in the first two momentum coordinates. On the complex rotation curve use

\[
w=\frac{k_1+ik_2}{k_1-ik_2},\qquad
x(w)=\frac{R(w+1)^2}{4w},\qquad
y(w)=-\frac{R(w-1)^2}{4w}.
\tag{13}
\]

Thus \(x+y=R\). For \(w\in\mathbb C\setminus\mathbb R\), both squared momenta belong to the domain (11). If they are nonreal their imaginary parts are opposite; because their sum is positive real, their absolute arguments sum to less than \(\pi\). When \(|w|=1\) and \(w\ne\pm1\), they are both positive. Therefore

\[
H_0(w)=f(x(w),y(w);u)
\]

is holomorphic off the real \(w\)-axis.

Repeat the construction in the orthonormal frame rotated by \(\pi/4\) in the first two coordinates. Both reflections of that frame are among (2), and signed permutation symmetry makes the density independently even in its two coordinates. Its angular chart gives a holomorphic function \(H_{\pi/4}\) off the imaginary \(w\)-axis. On each physical unit-circle arc the charts equal the same original value \(F(k_1,k_2,u)\). The projective ambiguity changes \((k_1,k_2)\) to \((-k_1,-k_2)\), which leaves \(F\) unchanged. Each component of the overlap contains such an arc, so the identity theorem glues the charts into

\[
H:\mathbb C^\times\longrightarrow\mathbb C
\quad\text{holomorphic}.
\tag{14}
\]

The points \(w=\pm1\), omitted by the first chart, are covered by the rotated chart; likewise for its omitted points.

For the growth estimate let \(M=\max(|w|,|w|^{-1})\) be large. Choose either the original or rotated chart so that the imaginary part of its angular coordinate has magnitude at least \(|w|/\sqrt2\). In that chart,

\[
|x|\asymp RM,\qquad |y|\asymp RM,\qquad
\delta=\pi-|\arg x|-|\arg y|\ge c/M.
\tag{15}
\]

For example, if \(x\) is nonreal, the exact identity

\[
\sin\delta=\frac{R|\operatorname{Im}x|}{|x||y|}
\]

and (13) prove the lower bound after the chart choice; the estimates at zero follow by replacing \(w\) with \(w^{-1}\). Set \(L=RM\) in (12). The two real logarithms then remain uniformly bounded, and (15) yields

\[
|H(w)|\le C_{s,A,R}M^{2-s}.
\tag{16}
\]

Since \(2-s<2\), the Laurent coefficient estimates at zero and infinity show that only the powers \(w^{-1},1,w\) can occur. But the inherited quarter-turn symmetry gives

\[
H(-w)=H(w).
\]

It holds first on the physical unit circle and therefore everywhere by analytic continuation. It eliminates both odd Laurent powers, so \(H\) is constant. This proves rotation invariance of \(F\) in the first two momentum coordinates for every fixed real \(u\). Permuting the coordinates gives invariance under the rotations generating \(SO(3)\). The analytic theorem follows.

## Ising implication

The density hypothesis is not silently assumed for a scaling-limit covariance. The [homogeneous Fourier calculation](homogeneous-spectral-density.md) proves that an even homogeneous covariance of degree \(-p\), locally Lipschitz off zero, has a continuous spectral density satisfying \(F(k)\le A|k|^{p-3}\) whenever

\[
1<p<2.
\tag{17}
\]

The calculation identifies the entire Fourier distribution with this density, excluding an additional spectral term at zero. Positive definiteness gives \(F\ge0\). Taking \(s=(3-p)/2\) makes (1) applicable. If the covariance also inherits the finite mirror symmetries and reflection positivities, the analytic theorem therefore makes it radial:

\[
C(x)=B_0|x|^{-p},\qquad B_0>0.
\tag{18}
\]

The positivity of the Riesz Fourier-transform constant follows, for example, by writing \(|k|^{-2s}\) as the positive integral \(\Gamma(s)^{-1}\int_0^\infty t^{s-1}e^{-t|k|^2}\,dt\) and Fourier transforming the Gaussian.

For the fixed nearest-neighbor Ising model, suppose a nonzero full pure-power field limit exists at an exponent \(\Delta\in(1/2,1)\). The following established and elementary steps verify the Fourier calculation's hypotheses without assuming isotropy.

* Tightness of one nonnegative smear gives a bounded variance by the Ising pairing inequality and Paley–Zygmund, as proved in [the compactness note](compactness-route.md#one-test-compactness-criterion). The [one-variance MMS argument](exponent-obstruction.md#upper-bound-from-one-smeared-variance) consequently gives \(G(z)\le C(1+|z|)^{-2\Delta}\). That argument uses no identified limit kernel.
* Put \(p=2\Delta\). The unconditional nearest-neighbor gradient estimate in [the two-point note](two-point-regularity.md#additive-gradient-estimate), combined with this power bound, makes \(c^2a^{-p}G(z)\) locally equibounded and equi-Lipschitz at physical displacements \(az\ne0\). Moment convergence, which follows from the same Ising tightness argument, identifies every subsequential off-origin profile with the covariance distribution of the assumed field limit. This proves a unique locally Lipschitz representative off zero, bounded by \(B|x|^{-p}\).
* No additional covariance contact measure survives. On every bounded set the displacement contribution from \(|az|\le\varepsilon\) is bounded by
    \[
    a^3\sum_{|az|\le\varepsilon}c^2a^{-p}G(z)
    \le C(\varepsilon^{3-p}+a^{3-p}).
    \]
    Thus the off-origin representative describes the entire covariance distribution. Positivity and stationarity pass from the lattice, as do the finite mirror conditions.
* The full pure-power limit gives the covariance homogeneity by the exact dilation identity in [the symmetry reduction](symmetry-reduction.md). Nonzero field law and finite second moments make the covariance nonzero.

Combining these facts with the homogeneous Fourier calculation and the analytic theorem proves (18) conditionally on existence of that nonzero full pure-power field limit. In fact the proof only needs a nonzero full covariance limit with finite second moments, as stated in the Fourier note. A change of the single field normalization constant makes \(B_0=1\).

This conclusion concerns only the two-point function. A non-Gaussian law is not determined by that function. No rotation Ward identity for a connected fourth moment, no higher-point smoothness, and no special-conformal covariance of the field law is inferred here. Those remain separate tasks.

## Review

The continuous-density theorem was independently checked in full by three reviewers, including separate checks of the primary one-dimensional representation, the uniform strip bound, the Fourier weight and exact \(\delta^{-2}\) loss, the nonzero-offset chart matching, and the Laurent-growth cancellation. The research lead independently reconstructed the same analytic argument and reviewed the full written proof. The homogeneous Fourier calculation is documented and reviewed separately. No numerical experiment is used as evidence.
