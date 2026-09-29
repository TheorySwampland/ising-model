# Radial mass representation and scale comparison

Written 2026-09-29. The [arbitrary-tangent theorem](arbitrary-tangent-covariance.md) makes every susceptibility-normalized covariance tangent radial. Its positive resolvent representation also determines a positive mass-mixture representation. This yields complete monotonicity of a continuum susceptibility profile and an asymptotically sharp constant in a lattice scale comparison. It does not identify a unique profile or a critical exponent.

## Positive mass representation

Use the covariance decomposition and Bochner convention of that theorem:

\[
C=c\delta_0+C_0(x)\,dx,\qquad
C_0(x)=\int e^{ik\cdot x}F(k)\,dk,\qquad c\ge0.
\tag{1}
\]

The function \(C_0\) is nonnegative, locally integrable, continuous away from zero, and bounded by \(A/|x|\) at infinity. Its spectral density is radial and analytic away from zero, with

\[
0\le F(k)\le B(1+|k|^{-2}),\qquad
F(k)\longrightarrow0\quad(|k|\to\infty).
\tag{2}
\]

There is a positive measure \(\nu\) on \([0,\infty)\), with

\[
\int_{[0,\infty)}\frac{d\nu(m)}{1+m^2}<\infty,
\tag{3}
\]

such that the entire contact-free covariance and density satisfy

\[
\boxed{
F(k)=\int_{[0,\infty)}\frac{d\nu(m)}{|k|^2+m^2}\quad(k\ne0),
\qquad
C_0(x)=\frac{2\pi^2}{|x|}
\int_{[0,\infty)}e^{-m|x|}\,d\nu(m).
}
\tag{4}
\]

The second formula holds pointwise away from zero and as the full locally integrable covariance distribution. The atom at \(m=0\) is allowed. The coefficient \(2\pi^2\) corresponds to the Bochner convention in (1); with an inverse Fourier factor \((2\pi)^{-3}\), the usual Yukawa coefficient is \(1/(4\pi)\).

### Closing the Stieltjes family

Write \(\phi(z)=F(\sqrt z\,e_1)\) for \(z>0\). The weighted disintegration in [the arbitrary-tangent proof](arbitrary-tangent-covariance.md#stieltjes-continuation-without-integrable-fibers) gives, for almost every transverse momentum \(k\perp e_1\),

\[
F(qe_1+k)=
\int_{(0,\infty)}
\frac{1+t}{q^2+t}\,d\sigma_k(t),
\tag{5}
\]

where \(\sigma_k\) is finite and positive. The equality holds for every \(q>0\) after taking the continuous representative along a good fiber. In particular,

\[
\sigma_k((0,\infty))=F(e_1+k).
\]

Choose good transverse momenta \(k_j\to0\). The total masses are bounded and converge to \(F(e_1)\). Regard the measures as finite measures on the compactification \([0,\infty]\), and pass to a weakly convergent subsequence. For each fixed real \(z>0\), the kernel \((1+t)/(z+t)\) extends continuously to this compactification: its endpoint values are \(1/z\) at zero and \(1\) at infinity. Radiality and continuity therefore give

\[
\phi(z)=a+\frac b z+
\int_{(0,\infty)}\frac{d\rho(t)}{z+t},
\qquad a,b\ge0,\qquad
\int\frac{d\rho(t)}{1+t}<\infty.
\tag{6}
\]

Here \(a\) and \(b\) are the limiting endpoint masses, and \(d\rho=(1+t)\,d\sigma\) on the open interval. No finite unweighted total mass for \(\rho\) is assumed.

For \(z\ge1\), the compactified kernel is bounded by one. Taking \(z\to\infty\) in the finite-\(\sigma\) representation shows that \(\phi(z)\to a\). Equation (2) implies \(a=0\). Pushing \(b\delta_0+\rho\) forward under \(t\mapsto\sqrt t\) defines \(\nu\) and proves the first formula in (4), together with (3).

### Identification of the whole covariance

For every \(m\ge0\), the Yukawa Fourier identity in the convention (1) is

\[
\int_{\mathbb R^3}\frac{e^{ik\cdot x}}{|k|^2+m^2}\,dk
=\frac{2\pi^2}{|x|}e^{-m|x|}.
\tag{7}
\]

It includes \(m=0\) as a tempered-distribution identity. For example it follows by integrating the Gaussian Fourier identity against
\((|k|^2+m^2)^{-1}=\int_0^\infty e^{-t(|k|^2+m^2)}\,dt\).

The mass integral in (4) can be performed distributionally without leaving a contact remainder. Indeed,

\[
\int_{|x|\le1}\frac{e^{-m|x|}}{|x|}\,dx
=4\pi\int_0^1 r e^{-mr}\,dr
\asymp\frac1{1+m^2},
\tag{8}
\]

with uniform constants for \(m\ge0\). Thus (3) makes the positive mixture locally integrable. For \(|x|\ge1\), the bound
\((1+m^2)e^{-m|x|}\le C\)
makes it at most a constant times \(1/|x|\).

More generally, for every Schwartz test \(\psi\), both sides of (7), paired in absolute value with the relevant Schwartz test, are bounded by \(C_\psi/(1+m^2)\). On the spectral side, use the integrable bound \(|k|^{-2}|\psi(k)|\) when \(m\le1\), and \(m^{-2}\|\psi\|_1\) when \(m\ge1\). On the physical side, split at radius one and use the Gaussian or polynomial decay of the test together with (8). Fubini therefore integrates (7) against \(\nu\) as an identity in \(\mathcal S'\). Its spectral side is exactly \(F\), proving that its physical side is the entire \(C_0\).

For each positive \(r\), all derivatives of \(\int e^{-mr}\,d\nu(m)\) converge absolutely and locally uniformly, since \(m^j e^{-mr}(1+m^2)\) is bounded for \(r\) in a compact subset of \((0,\infty)\). Hence

\[
(-1)^j\frac{d^j}{dr^j}\bigl[rC_0(r)\bigr]
=2\pi^2\int m^j e^{-mr}\,d\nu(m)\ge0.
\tag{9}
\]

In particular \(rC_0(r)\) is completely monotone. If \(C_0\ne0\), it is strictly positive for every \(r>0\). This conclusion is compatible with both massless and massive spectral measures.

## Complete monotonicity of the susceptibility profile

Let \(Q=[-1,1]^3\), and define the full covariance mass

\[
M(R)=C(RQ)=c+\int_{RQ}C_0(x)\,dx,\qquad R>0.
\tag{10}
\]

Changing variables \(x=Ru\) in (4) gives

\[
\frac{M(R)}{R^2}
=\frac c{R^2}
+2\pi^2\int_{[0,\infty)}\int_Q
\frac{e^{-mR|u|}}{|u|}\,du\,d\nu(m).
\tag{11}
\]

This is the Laplace transform of a positive measure in \(R\). The contact term has the representation
\(c/R^2=\int_0^\infty ct\,e^{-Rt}\,dt\);
the remaining measure is the pushforward under \((m,u)\mapsto m|u|\) of
\(2\pi^2\,d\nu(m)\,|u|^{-1}du\).
Although this product measure need not be finite, (11) is finite at every \(R>0\). The pushforward is consequently locally finite, and exponential damping justifies all derivatives on positive compact \(R\)-intervals.

It follows that \(R\mapsto M(R)/R^2\) is completely monotone and log convex. In particular, for \(\lambda\ge1\),

\[
\boxed{M(\lambda R)\le\lambda^2M(R).}
\tag{12}
\]

The same reasoning works for any bounded measurable shape containing zero for which the displayed integrals are finite. No spherical shape is needed. The complete-monotonicity assertion concerns the full mass, including its possible contact term.

## Asymptotic lattice comparison

For the specified critical Ising model put

\[
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
\nu_N=\chi_N^{-1}\sum_xG(x)\delta_{x/N}.
\]

The arbitrary-tangent theorem proves that every sequence of integer \(N\to\infty\) has a subsequence with a covariance measure limit of the form (1), satisfying \(C(Q)=1\). Local uniform control off zero implies convergence of the masses of every fixed cube \(RQ\): its boundary carries no limiting mass. Therefore

\[
\frac{\chi_{\lfloor RN\rfloor}}{\chi_N}
\longrightarrow M(R)
\tag{13}
\]

along that subsequence. The limit in (13) is locally uniform for \(R>0\). One can either use the uniform bounds on the mass of thin cube-boundary layers, or use monotonicity of the prelimit mass functions and continuity of the limit mass function.

Applying (12) with \(R=1\) and using \(M(1)=1\), then arguing by subsequence contradiction, proves

\[
\boxed{
\limsup_{N\to\infty}
\frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}\le\lambda^2
\quad(\lambda\ge1),
\qquad
\liminf_{N\to\infty}
\frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}\ge\lambda^2
\quad(0<\lambda\le1).
}
\tag{14}
\]

The one-sided errors are uniform as \(\lambda\) ranges in a compact subset of the indicated interval. This sharpens the fixed multiplicative constant in the sliding-scale infrared bound to an asymptotic constant one at every fixed scale ratio. It is not an exact finite-\(N\) monotonicity assertion.

There are corresponding finite-difference inequalities. Define

\[
h_N(R)=\frac{\chi_{\lfloor RN\rfloor}}{R^2\chi_N}.
\]

For every integer \(j\ge0\) and fixed \(R,a>0\), complete monotonicity of every tangent gives

\[
\liminf_{N\to\infty}
\sum_{\ell=0}^{j}(-1)^\ell
\binom j\ell h_N(R+\ell a)\ge0.
\tag{15}
\]

The same subsequence argument gives

\[
\limsup_{N\to\infty}
\left[h_N\!\left(\frac{R+S}{2}\right)^2-h_N(R)h_N(S)\right]
\le0,\qquad R,S>0.
\tag{16}
\]

These are consequences of the limiting mass representation, not of an assumed sign for a finite-lattice geometric derivative.

## Limitation and review

Positive mixtures can have multiple mass scales, and the covariance may retain \(c\delta_0\). Neither (4) nor complete monotonicity identifies one tangent, proves regular variation, excludes a pure contact tangent, or removes a slowly varying normalization factor. The theorem also contains no information about a connected fourth moment or higher-point rotations. Additional Ising-specific input is required for these parts of the target.

The mass representation, its Fourier coefficient, the compactified Stieltjes limit, the full-distribution passage, and the scale comparison were independently checked at the derivation stage by the compactness-route owner and its spectral reviewer. The research lead wrote the proof above. Both reviewers then read and passed the complete written proof, including the locally uniform scale comparison, finite-difference signs, and log-convex inequality. The density formula is stated away from the irrelevant value at zero momentum, which may be infinite.
