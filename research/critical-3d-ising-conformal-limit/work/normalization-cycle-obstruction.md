# Normalization recurrence with the full lattice covariance constraint

Written 2026-10-02. This note strengthens the two comparisons in [the normalization countercheck](normalization-countercheck.md): both its periodic scaling orbit and its logarithmic amplitude obstruction can occur in fixed binary lattice fields satisfying GKS, every even-order zero-field Ising pairing upper bound, coordinate and diagonal site-plane reflection positivity, MMS comparison, the axial positive-spectrum representation starting at zero separation, and the original unsimplified reflected lower inequality. The periodic example has neither a white-noise tangent nor a Coulomb tangent. Thus the strengthened covariance information, binary spins, these correlation inequalities, and exclusion of both Gaussian endpoints still do not force regular variation, a homogeneous tangent, or convergence of the normalization drift.

The construction starts with Gaussian Green-function mixtures and then takes their signs. Neither the Gaussian nor the binary field is asserted to have the specified nearest-neighbor Ising Gibbs law. GHS and the finite-lattice Lee–Yang property are not established for the binary fields. The listed inequalities are verified directly, without applying a critical-Ising theorem to another measure. This gives no negation of [the fixed-model research problem](../input/problem.md). The new contribution relative to the earlier countercheck is the simultaneous validity of the stronger lattice conditions and the binary realization, rather than a new continuum mass-mixture formula. No novelty claim is made.

## Fixed Green-function mixture

Use the massive nearest-neighbor lattice Green kernel

\[
g_m(x)=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
\frac{e^{ik\cdot x}}{m^2+\omega(k)}\,dk,
\qquad
\omega(k)=2\sum_{i=1}^3(1-\cos k_i),
\quad 0<m\le1.
\tag{1}
\]

The [fixed-mixture proof](lattice-mixture-plateau.md#massive-lattice-green-function) establishes the following uniform facts directly from the killed random walk:

\[
\sum_{|x|_\infty\le N}g_m(x)\asymp\min(N^2,m^{-2}),
\qquad
g_m(ne_1)\ge c/n\quad(1\le n\le m^{-1}).
\tag{2}
\]

It also proves MMS comparison, coordinate and diagonal site-plane reflection positivity including variables on the plane, coordinate bond-plane reflection positivity, and the positive axial representation at every integer \(n\ge0\). These properties hold for every positive mixture of the kernels in (1). For reflection positivity, integrate the positive reflected covariance forms, then use the Gaussian exponential-matrix proof to pass to the full Gaussian law. This argument includes the plane variables and avoids the support restriction of a continuum mollifier sampled on the lattice.

Fix \(1<p<3/2\). Consider the two positive weights on \((0,1)\),

\[
w_{\mathrm{per}}(m)=1+\epsilon\cos(\omega_0\log m),
\quad 0<\epsilon<1,\quad\omega_0>0,
\qquad
w_{\log}(m)=\log(e/m).
\tag{3}
\]

For either choice put

\[
Z_w=\int_0^1m^{p-2}w(m)g_m(0)\,dm,
\qquad
G_w(x)=Z_w^{-1}\int_0^1m^{p-2}w(m)g_m(x)\,dm.
\tag{4}
\]

These constants are finite and positive because \(g_1(0)\le g_m(0)\le g_0(0)<\infty\) in three dimensions and both mass weights are integrable at zero. Let \(\xi_x\) be the centered stationary Gaussian field with covariance \(G_w\); thus \(\mathbb E\xi_x^2=1\). The covariance is nonnegative, and the law has cubic symmetry, spin-flip symmetry, association, all the reflection positivities just listed, and Wick equality at every order. In particular all positive-test Ising pairing upper bounds hold with equality, and every fourth cumulant vanishes. Gaussian generating functions also obey the zero-free Lee–Yang property and the GHS inequality with equality for third derivatives of the log generating function under linear site fields. None of these facts asserts a binary single-site law.

The positive axial measure has total mass \(G_w(0)=1\). The Fourier infrared estimate follows without an asymptotic calculation:

\[
\widehat G_w(k)
\le \frac{Z_w^{-1}\int_0^1m^{p-2}w(m)\,dm}{\omega(k)}.
\tag{5}
\]

Let \(L_{\mathrm{per}}(N)=1\) and \(L_{\log}(N)=1+\log N\). Integrating (2), splitting at \(m=1/N\), gives

\[
\chi_N:=\sum_{|x|_\infty\le N}G_w(x)
\asymp N^{3-p}L_w(N).
\tag{6}
\]

The same lower bound in (2), integrated over \(0<m\le1/N\), gives \(G_w(Ne_1)\ge cN^{-p}L_w(N)\). MMS and its shell comparison give the matching upper bound \(G_w(Ne_1)\le C\chi_N/N^3\). Therefore

\[
G_w(x)\asymp (1+|x|)^{-p}L_w(1+|x|).
\tag{7}
\]

All constants are independent of direction. In particular the bubble diverges, the field clusters, and the strict all-scale susceptibility and annular lower bounds previously obtained for Ising are compatible with this construction. The sliding-scale infrared comparison also follows directly from (2), because \(\min(N^2,m^{-2})/N^2\) decreases with \(N\).

## Original reflected lower inequality

Write \(\mathcal R_n(x)=(2n-x_1,x_2,x_3)\). The expression in [Duminil-Copin–Panis, Theorem 1.2](https://arxiv.org/abs/2404.05700v2), apart from its fixed temperature factor, is

\[
D_n(G)=\sum_{\substack{x,y\in[-n,n]^3\cap\mathbb Z^3\\y\sim x}}
[G(x)-G(\mathcal R_nx)]G(y-\mathcal R_ny).
\tag{8}
\]

The exact summation geometry was checked in the [archived source](../input/arxiv/2404.05700v2/source/mainv3.tex), theorem label `prop: intermediate step lower bound`. Every summand in (8) is nonnegative for the present kernels: the one-dimensional heat-kernel comparison used in [the fixed-mixture proof](lattice-mixture-plateau.md#the-unsimplified-reflected-inequality) gives \(g_m(x)\ge g_m(\mathcal R_nx)\) for \(x\) in the box, and integration preserves it.

That proof also supplies the uniform gradient lower bound

\[
g_m((n-k,u))-g_m((n+k,u))\ge c k/n^2,
\quad 1\le k\le n/2,\quad |u_i|\le n,\quad mn\le1.
\tag{9}
\]

For completeness, it follows by integrating the product heat kernel over \(t\in[n^2,2n^2]\): the recurrence \(h_t(l)-h_t(l+2)=(l+1)h_t(l+1)/t\), together with \(h_t(l)\ge c/n\) for \(|l|\le2n\), gives a first-coordinate difference at least \(ck/n^2\) after integration with the two transverse factors. The killing factor is bounded below when \(mn\le1\).

Restrict (8) to

\[
x=(n-k,u_2,u_3),\quad y=x-e_1,
\qquad n/4\le k,u_2,u_3\le n/2,
\]

with integer rounding and sufficiently large \(n\). There are at least \(cn^3\) such pairs. Restrict each mass integral to \(0<m\le1/(2n)\). Equation (9) bounds the first Green-kernel factor below by \(c/n\); equation (2) bounds the second below by \(c/n\), because its axial distance is \(2(k+1)\le2n\). Since

\[
\int_0^{1/(2n)}m^{p-2}w(m)\,dm
\asymp n^{1-p}L_w(n),
\]

each of the two mixture factors is at least \(cn^{-p}L_w(n)\). Hence

\[
\boxed{D_n(G_w)\ge c n^{3-2p}L_w(n)^2\longrightarrow\infty.}
\tag{10}
\]

Thus the original lower inequality holds for all sufficiently large scales with any prescribed fixed positive right-hand constant after including a fixed positive temperature factor. The scalar reflected lower inequality holds as well: (7) gives \(H_N:=\sum_{k\le N}(k+2)G_w(ke_1)\asymp N^{2-p}L_w(N)\), so \(G_w(ne_1)[\chi_{4n}+nH_{4n}]\asymp n^{3-2p}L_w(n)^2\to\infty\).

## Scaling calculation without a Green asymptotic

Put \(\kappa=3-p/2\). First take the periodic weight and define

\[
Y_N(f)=N^{-\kappa}\sum_x\xi_x f(x/N),
\qquad \theta_N=-\omega_0\log N\pmod{2\pi}.
\]

The variable \(N\) may be any real number tending to infinity. The rescaled spectral density on \([-\pi N,\pi N]^3\) is exactly

\[
F_N(k)=N^{p-3}\widehat G_w(k/N)
=Z_w^{-1}\int_0^N
\frac{s^{p-2}[1+\epsilon\cos(\omega_0\log s+\theta_N)]}
{s^2+N^2\omega(k/N)}\,ds.
\tag{11}
\]

Since \(N^2\omega(k/N)\ge c|k|^2\) on this torus cell,

\[
0\le F_N(k)\le C|k|^{p-3}.
\tag{12}
\]

For a sequence with \(\theta_N\to\theta\), dominated convergence in the mass integral gives, for \(k\ne0\),

\[
F_N(k)\longrightarrow
F_\theta(k)=Z_w^{-1}\int_0^\infty
\frac{s^{p-2}[1+\epsilon\cos(\omega_0\log s+\theta)]}
{s^2+|k|^2}\,ds.
\tag{13}
\]

This also proves every Schwartz covariance limit. Indeed the exact Fourier formula pairs \(F_N\) with the product of the discrete transforms \(N^{-3}\sum_xf(x/N)e^{ik\cdot x/N}\). Poisson summation expresses each as a periodized Schwartz transform. On the torus cell these transforms have a common Schwartz envelope and converge on compact sets to the ordinary transform. Equation (12) is locally integrable in three dimensions, and the envelope controls infinity. Dominated convergence therefore applies on the expanding torus. The same estimate supplies a uniform Schwartz seminorm bound, so Gaussian characteristic functionals give strong-\(\mathcal S'\) convergence; Wick's rule gives every mixed-moment limit.

The inverse Fourier transform of (13) is

\[
C_\theta(r)=\frac{\Gamma(p-1)}{4\pi Z_w}r^{-p}
\left[1+\operatorname{Re}\!\left(B e^{i\theta}r^{-i\omega_0}\right)\right],
\qquad
B=\epsilon\frac{\Gamma(p-1+i\omega_0)}{\Gamma(p-1)}\ne0.
\tag{14}
\]

These are exactly the radial positive-mass covariances in the earlier continuum countercheck, now obtained from the stronger fixed lattice construction. Each is comparable to \(r^{-p}\), has no contact part, and defines a Euclidean-invariant reflection-positive Gaussian field with a smooth separated hierarchy, the Gaussian OS moment bound, and clustering. Every even moment equals its pairing sum. No random global-amplitude mixture is involved.

## Recurrent normalization away from both endpoints

Fix the radial positive normalization bump \(\psi\) from [the normalization-flow note](normalization-flow.md), and put \(W(\theta)=Q_\theta(\psi,\psi)>0\). The complete family of variance-normalized tangent covariances is

\[
\left\{C_\theta/W(\theta):\theta\in\mathbb R/(2\pi\mathbb Z)\right\}.
\tag{15}
\]

Every phase occurs. Distinct phases give distinct normalized kernels: multiply by \(r^p\) in (14) and compare the constant, cosine, and sine coefficients. The constant term first fixes the normalization factor, and the nonzero harmonic then fixes the phase. Dilation rotates this circle, with period \(2\pi/\omega_0\) in logarithmic scale. It is a minimal compact invariant family without a dilation-fixed law.

Both endpoint laws are absent. All kernels in (15) are locally integrable with nonzero positive off-diagonal covariance, so none is white noise. Their exponent \(p>1\) and nonzero oscillatory harmonic exclude Coulomb covariance. More quantitatively, let \(M_\theta(R)=\int_{[-R,R]^3}C_\theta(x)\,dx\). Positivity gives \(M_\theta(2)>M_\theta(1)\); the positive mass representation gives \(M_\theta(2)<4M_\theta(1)\), since there is positive mass at strictly positive masses. Compactness of the phase circle makes both inequalities uniform. The covariance-measure version of (11)–(13), together with (7) to control the origin and cube boundaries, consequently gives constants \(\delta,\eta>0\) with

\[
1+\delta\le\frac{\chi_{2N}}{\chi_N}\le4-\eta
\qquad\text{for all sufficiently large }N.
\tag{16}
\]

Thus the exact sufficient relative-growth condition in [the endpoint-free symmetry theorem](gaussian-endpoint-scale-flow.md#minimal-families-and-recurrence) is compatible with a recurrent nonsingleton normalization family, even after retaining the full reflected inequality.

The concrete drift also fails to converge. Choose \(\omega_0>0\) sufficiently small that

\[
\iint\psi(x)\psi(y)|x-y|^{-p-i\omega_0}\,dx\,dy\ne0;
\]

continuity at \(\omega_0=0\), where this integral is positive, permits this choice. Then \(W\) has a nonzero single harmonic. With \(A\psi=-x\cdot\nabla\psi\), the limiting drift profile is

\[
k_\theta=
\frac{Q_\theta(\psi,A\psi)}{W(\theta)}
=\kappa-\frac{\omega_0}{2}\frac{W'(\theta)}{W(\theta)}.
\tag{17}
\]

To verify the sign and coefficient, differentiate the exact continuum identity
\(Q_\theta(\psi(\cdot/e^h),\psi(\cdot/e^h))=e^{2\kappa h}W(\theta-\omega_0h)\) at \(h=0\). Covariance convergence applied to \(\psi,A\psi\) shows that the actual lattice drift has the nonconstant profile (17) along its phase subsequences. No derivative of an unspecified asymptotic error is taken. The drift criterion in [the scale-drift note](scale-drift.md) therefore detects failure of regular variation in this stronger comparison.

There is an immediate limitation on a proposed Lyapunov argument based only on this retained class. A functional nonincreasing under every positive normalized dilation must be constant on the periodic orbit (15): completing the period gives the reverse inequality. Thus such a functional cannot have strict decrease at every nonhomogeneous member of this class. An Ising-specific restriction beyond the conditions verified here is needed to rule out recurrence.

## Unique shape with a divergent amplitude correction

For the logarithmic weight, replace \(Y_N\) by

\[
Y_N^{\log}(f)=N^{-\kappa}(\log N)^{-1/2}
\sum_x\xi_xf(x/N),\qquad N>e.
\tag{18}
\]

The spectral formula (11) now has numerator \(s^{p-2}\log(eN/s)/\log N\). At each fixed \(s>0\) its extra factor tends to one. For \(s\le N\) it is bounded by \(2+|\log s|\); integrating this bound gives a common spectral envelope

\[
C|k|^{p-3}(1+|\log|k||),
\]

which is locally integrable and remains integrable against Schwartz envelopes at infinity. The preceding Fourier argument therefore proves full law and moment convergence in (18) to the Gaussian Riesz field

\[
C_\infty(r)=\frac{\Gamma(p-1)}{4\pi Z_w}r^{-p}.
\tag{19}
\]

In particular the variance-normalized law has a unique nonzero full limit, and the lattice logarithmic exponent exists. Nevertheless its normalization is

\[
b(1/N)\sim Q_\infty(\psi,\psi)^{-1/2}
N^{-\kappa}(\log N)^{-1/2}.
\tag{20}
\]

No constant-times-power normalization produces a finite nonzero limit: at a proposed dimension \(d_*\), the normalization-test variance is asymptotic to a positive constant times \(N^{2d_*-p}\log N\). It tends to zero when \(d_*<p/2\) and diverges when \(d_*\ge p/2\). Gaussian scalar laws with diverging variance are not tight. This example still has every lattice property listed above, including the stronger lower bound (10).

## Binary realization

The preceding fields have a stronger realization by bounded spins. Set

\[
\sigma_x=\operatorname{sgn}\xi_x\in\{-1,1\},
\qquad
S_w(x)=\mathbb E\sigma_0\sigma_x
=\frac2\pi\arcsin G_w(x).
\tag{21}
\]

The zero event has probability zero at every site, so the choice of sign there is immaterial. The arcsine identity follows by the angle of a standard two-dimensional Gaussian, or by differentiating the two-sign expectation in its correlation and integrating from zero. Several nontrivial properties of this sign law need verification; association alone would not supply the pairing bound.

### Finite marginal precision

Every finite marginal of \(\xi\) has inverse covariance with nonpositive off-diagonal entries. Here is a direct argument. For a finite positive mass mixture define

\[
f(s)=\sum_{j=1}^J\frac{a_j}{s+t_j},\qquad a_j,t_j>0.
\]

After combining equal poles, its zeros interlace its negative poles. Its derivative is strictly negative between poles. Partial fractions therefore give

\[
\frac1{f(s)}=bs+a-\sum_j\frac{c_j}{s+u_j},
\qquad b,c_j\ge0,\quad u_j>0.
\tag{22}
\]

Indeed each residue at a zero is \(1/f'(-u_j)<0\), and the linear coefficient is \(b=(\sum_ja_j)^{-1}>0\). For a finite Dirichlet graph Laplacian \(L\), the matrices \(L\) have nonpositive off-diagonal entries and \((L+u_j)^{-1}\) have nonnegative entries. Thus \(f(L)^{-1}\) has nonpositive off-diagonal entries. Marginalization preserves this property by the Schur-complement formula: the inverse of a positive-definite matrix with nonpositive off-diagonal entries is entrywise nonnegative, so the subtracted Schur term is entrywise nonnegative.

Approximate the mass integral by finite positive mixtures in finite Dirichlet boxes, then increase the boxes and refine the mass approximation. Each fixed finite covariance matrix converges to its matrix from (4), which is positive definite. Its inverse therefore converges as well, preserving the off-diagonal signs. Normalizing the variances does not change this property. Such a positive-definite precision is called an \(M\)-matrix below.

### Pairing bound for Gaussian signs

Let \(Z_1,\ldots,Z_{2m}\) be a centered Gaussian vector with unit variances and \(M\)-matrix precision. Then

\[
\boxed{
0\le\mathbb E\prod_{i=1}^{2m}\operatorname{sgn}Z_i
\le\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}
\mathbb E[\operatorname{sgn}Z_i\operatorname{sgn}Z_j].
}
\tag{23}
\]

To prove it, write the covariance as \(C=\begin{psmallmatrix}1&b^{\mathsf T}\\ b&B\end{psmallmatrix}\) and interpolate only its first row:

\[
C_t=\begin{pmatrix}1&tb^{\mathsf T}\\tb&B\end{pmatrix},
\qquad 0\le t\le1.
\]

Put \(u=B^{-1}b\ge0\), \(q=b^{\mathsf T}B^{-1}b<1\). The signs of \(u\) follow from the first row of \(C^{-1}\). The remaining precision block is

\[
(C_t^{-1})_{\mathrm{rest}}
=B^{-1}+\frac{t^2}{1-t^2q}uu^{\mathsf T}.
\]

Its off-diagonal entries are at most their nonpositive values at \(t=1\); the first precision row is also nonpositive. Thus every interpolated covariance has \(M\)-matrix precision.

Conditioning any coordinates of such a Gaussian vector to zero decreases the normalized correlation of any remaining pair. To check this, marginalize first to the pair and the coordinates being conditioned on. Partition its precision as

\[
P=\begin{pmatrix}H&B_0\\B_0^{\mathsf T}&D\end{pmatrix}.
\]

The matrix \(R=B_0D^{-1}B_0^{\mathsf T}\) is entrywise nonnegative. The conditional and unconditional pair correlations are respectively

\[
\frac{-H_{12}}{\sqrt{H_{11}H_{22}}}
\le
\frac{-H_{12}+R_{12}}
{\sqrt{(H_{11}-R_{11})(H_{22}-R_{22})}}.
\tag{24}
\]

Both are nonnegative. The diagonal entries in the second denominator are positive because the Schur complement is positive definite.

Gaussian covariance differentiation, obtained by differentiating the density and integrating twice by parts, now gives

\[
\frac d{dt}\mathbb E_t\prod_{i=1}^{2m}\operatorname{sgn}Z_i
=\sum_{j>1}\frac{2b_j}{\pi\sqrt{1-t^2b_j^2}}
\mathbb E_t\!\left[
\prod_{k\ne1,j}\operatorname{sgn}Z_k
\mid Z_1=Z_j=0\right].
\tag{25}
\]

For precision in this differentiation, smooth the sign using derivatives that are nonnegative approximate identities of integral two. The two derivative integrals are bounded by four times the supremum of the corresponding two-coordinate Gaussian density, uniformly in \(0\le t\le1\) for distinct coordinates. Approximate-identity convergence and continuity of the conditional Gaussian law give the displayed derivative integrand; this uniform bound permits passage through its integral in \(t\). Induct on \(m\). The conditional vector again has \(M\)-matrix precision. By (24), each sign-pair correlation in its inductive upper bound is at most the corresponding original one, because the covariance of all coordinates except the first stays fixed during interpolation. The lower bound is nonnegative by the same induction. The whole product expectation is zero at \(t=0\). Integrating (25), and using

\[
\int_0^1\frac{2b_j\,dt}{\pi\sqrt{1-t^2b_j^2}}
=\frac2\pi\arcsin b_j,
\]

proves (23). Repeated lattice sites cause no difficulty: remove one repeated pair using \(\sigma_x^2=1\); the full pairing sum contains the term pairing those two copies, times every pairing of the remaining positions. Odd moments vanish by spin-flip symmetry. Thus (23) gives the entire positive-test Ising pairing bound for the binary lattice law.

### GKS inheritance

This sign law also obeys both GKS inequalities, including after adding nonnegative fields to finitely many signs. In a finite marginal write its precision as diagonal part minus \(J\), where \(J_{ij}\ge0\) for \(i\ne j\), and write \(Z_i=r_i\sigma_i\), \(r_i>0\). Conditional on \(r\), the signs are ferromagnetic Ising spins with couplings \(J_{ij}r_ir_j\) and the prescribed nonnegative fields \(h_i\). The magnitude density is

\[
q_h(r)\propto
\exp\!\left[-\frac12\sum_iK_{ii}r_i^2\right]
Z_{\mathrm{Ising}}(r,h).
\]

For \(i\ne j\), its mixed logarithmic derivative is

\[
\partial_i\partial_j\log q_h
=J_{ij}\langle\sigma_i\sigma_j\rangle_{r,h}
+\operatorname{Cov}_{r,h}(F_i,F_j)\ge0,
\qquad
F_i=\sum_{k\ne i}J_{ik}r_k\sigma_i\sigma_k.
\tag{26}
\]

The last sign follows from the ordinary conditional GKS inequalities. Thus the magnitudes are associated. For precision about this continuous version, restrict the positive smooth density to a compact product box, sample it on a finite product grid, apply [Fortuin–Kasteleyn–Ginibre, Proposition 1](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), pass by Riemann sums, and exhaust the positive orthant. Equation (26) supplies the finite lattice condition at each approximation.

For any spin monomial \(\sigma_A\), the conditional expectation \(\langle\sigma_A\rangle_{r,h}\) is nonnegative and increasing in each \(r_i\), again by conditional GKS. Total covariance of two monomials is the sum of a nonnegative conditional covariance and the nonnegative covariance of these increasing conditional means. This proves GKS1 and GKS2 for the binary sign law itself. Every finite set of sites and every finitely supported nonnegative field is covered by the finite-marginal argument.

### Retained lattice property

Reflection positivity passes through the pointwise sign map for each of the stated mirrors, including plane variables. Association also passes through this coordinatewise increasing map. MMS comparisons follow from (21) because arcsine is increasing. The arcsine power series has nonnegative coefficients, so the axial Hausdorff moment representation is preserved: each integer power of the original moment sequence is the moment sequence of the product of independent variables in \([0,1]\), and the positive series has total mass \(S_w(0)=1\).

The Fourier infrared bound survives as well. Write \(\alpha=\sqrt{2/\pi}\). Since \(G_w(x)\to0\),

\[
H_w(x):=S_w(x)-\alpha^2G_w(x)=O(G_w(x)^3),
\qquad H_w\in\ell^1(\mathbb Z^3),
\tag{27}
\]

using \(p>1\), also for the logarithmic weight. The bounded Fourier transform of \(H_w\), combined with (5) and boundedness of \(\omega\) on the torus, gives an infrared upper bound with a finite constant. The tails, susceptibility exponents, divergent bubble, and sliding-scale susceptibility bound remain unchanged up to constants.

Finally, \((\arcsin)'(u)\ge1\) on \([0,1)\), so every nonnegative reflected difference obeys

\[
S_w(x)-S_w(\mathcal R_nx)
\ge\frac2\pi[G_w(x)-G_w(\mathcal R_nx)],
\qquad S_w(y-\mathcal R_ny)\ge\frac2\pi G_w(y-\mathcal R_ny).
\]

Consequently

\[
D_n(S_w)\ge(2/\pi)^2D_n(G_w),
\tag{28}
\]

which retains the original reflected lower inequality and its divergence rate (10).

### Complete scaling limit transfer

The Hermite expansion gives an exact orthogonal decomposition

\[
\sigma_x=\alpha\xi_x+R_x,
\qquad
\mathbb E[R_x\xi_y]=0,
\qquad
\mathbb E[R_0R_x]=H_w(x)\in\ell^1.
\tag{29}
\]

For every Schwartz \(f\), convolution and Cauchy–Schwarz give

\[
\operatorname{Var}\!\left[N^{-\kappa}\sum_xR_xf(x/N)\right]
\le N^{-2\kappa}\|H_w\|_{\ell^1}
\sum_x|f(x/N)|^2
\le C_fN^{p-3}\longrightarrow0.
\tag{30}
\]

The logarithmically corrected normalization only improves this estimate. Hence all the Gaussian phase limits and the unique logarithmic-model limit pass to the binary field, with the common factor \(\alpha\). Its variance normalization removes that factor and gives exactly the same circle (15), the same nonconstant drift, and the same logarithmic amplitude correction. The covariance remainder (27) also gives \(\chi_N(S_w)=\alpha^2\chi_N(G_w)+O(1)\), so the strict endpoint-free bounds (16) survive.

The covariance envelopes give strong-\(\mathcal S'\) tightness. Equation (23) gives uniform higher moments of every positive Schwartz envelope, hence uniform integrability for every mixed moment. Thus the transfer is in law and with all the moment quantifiers of the normalization comparison. It is not merely convergence of the binary two-point function.

No pure-power normalization yields a nonzero finite full limit in the binary logarithmic example either. Its positive-test variance has the same asymptotic stated after (20). When it diverges, (23) and Paley–Zygmund give a fixed positive probability of an excursion at least a fixed multiple of its diverging standard deviation, contradicting scalar tightness. When it tends to zero, the covariance envelope gives only the zero field.

### GHS boundary

The general inverse-\(M\) sign construction does not inherit GHS. An explicit finite example makes the missing condition concrete. Let \(Z,Z_1,Z_2,Z_3\) be independent standard Gaussians and set

\[
X_0=Z,\qquad X_i=(Z+\sqrt{99}\,Z_i)/10\quad(1\le i\le3).
\]

Its precision has \(K_{00}=34/33\), \(K_{ii}=100/99\), \(K_{0i}=-10/99\), and all other off-diagonal entries zero. Thus all preceding finite sign inequalities apply. Tilt its sign law by \(e^{h\sigma_0}\), where \(h=\tfrac12\log39\) and \(q=\tanh h=19/20\). Put

\[
A=2/\pi,\quad \varepsilon=1/10,\quad
a=A\arcsin\varepsilon,\quad b=A\arcsin\varepsilon^2,\quad
k=\varepsilon/\sqrt{1-\varepsilon^2},\quad
T=\mathbb E\!\left[(2\Phi(k|Z|)-1)^3\right].
\]

Here \(\Phi\) denotes the one-dimensional standard Gaussian distribution function only in this paragraph. Conditioning on \(Z\) makes the leaves independent. Consequently their third cumulant is exactly

\[
\kappa_h(\sigma_1,\sigma_2,\sigma_3)
=q[T-3ab+2q^2a^3].
\tag{31}
\]

For \(c=\sqrt{2/\pi}\) and \(u\ge0\), Gaussian integration gives \(0\le cu-[2\Phi(u)-1]\le cu^3/6\). Since \(0\le2\Phi(u)-1\le cu\), the difference of cubes is at most \(c^3u^5/2\). Using \(\mathbb E|Z|^3=2c\) and \(\mathbb E|Z|^5=8c\) therefore gives \(T\ge2A^2k^3(1-2k^2)\). Also \(a\ge A\varepsilon\) and \(ab\le A^2\varepsilon^3/(1-\varepsilon^2)\). Inserting these estimates in (31), then using \(\pi<22/7\), yields

\[
\begin{aligned}
\kappa_h(\sigma_1,\sigma_2,\sigma_3)
&\ge qA^2\varepsilon^3
\left[\frac{4q^2}{\pi}-1-\frac{7\varepsilon^2}{1-\varepsilon^2}\right]\\
&>qA^2\varepsilon^3\frac{16973}{217800}>0.
\end{aligned}
\tag{32}
\]

This contradicts the nonpositive third cumulant required by GHS in nonnegative fields. It prevents promoting the binary comparison class to ferromagnetic pair-Ising laws or their marginals merely from the proved properties. It does not assert that the particular stationary fields (21) have this finite-star marginal, nor does it settle GHS for those particular fields.

## Remaining exact-model input

The periodic construction combines binary spins, GKS, pairing, all the listed covariance properties, endpoint exclusion, and a nonconstant recurrent drift. The logarithmic construction combines them with unique normalized shape and failure of the constant-amplitude requirement. These sharpen the precise limitation of the presently retained information; they do not prove that either behavior occurs for the critical Ising measure.

In particular no claim is made about the specified scalar nearest-neighbor Ising DLR specification, random-current connection probabilities, conditional boundary prediction, GHS or Lee–Yang for the binary lattice laws, or a surviving negative fourth cumulant. Each contains information absent from the verified comparison. An exact-model convergence proof must use additional information of this kind, or a stronger consequence of it than the inequalities explicitly established here.

Independent reviewers checked the complete Gaussian construction, including the unsimplified reflected sum, expanding-torus convergence, logarithmic envelope, strict susceptibility ratios, and drift sign. Separate derivations and reviews checked the inverse-\(M\) sign pairing induction, its conditional-correlation comparison, and the finite GHS witness. The whole added binary argument also received a written check.
