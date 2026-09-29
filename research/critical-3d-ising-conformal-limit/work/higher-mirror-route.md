# Mirror positivity for a local observable

Written 2026-09-29. This note extends the spectral-density version of mirror radiality to every exponent \(0<s<1\), proves a vanishing theorem for reflection-odd local observables, and applies the latter to directional nearest-neighbor bond fields under a conditional spin-correlation power bound. The bond conclusion is an actual \(L^2\) limit, with no assumed nonzero energy-field limit. None of these results proves rotation invariance of the four-point function at four separated points.

## A decaying fiber has no contact term

Let \(f\in C_0(\mathbb R)\) be even and nonnegative. Write \(h=\mathcal F^{-1}f\), with Fourier convention

\[
h(t)=\int e^{iqt}f(q)\,\frac{dq}{2\pi}
\]

understood distributionally. Assume that \(h(t+u)\) defines a positive quadratic form on \(C_c^\infty(0,\infty)\). Then there is a positive measure \(\rho\) on \((0,\infty)\) such that

\[
f(q)=\int_{(0,\infty)}\frac{d\rho(r)}{q^2+r},
\qquad
\int\frac{d\rho(r)}r=f(0).
\tag{1}
\]

In particular, no polynomial subtraction or distribution supported at \(t=0\) remains. A specified power rate is unnecessary for this one-dimensional statement.

Here is a proof that avoids assuming an integrable spectral fiber. The reflected form is

\[
Q(\varphi,\psi)
=\int f(q)\overline{\widehat\varphi(q)}\widehat\psi(-q)\,\frac{dq}{2\pi}.
\]

Its absolute value is bounded by \(\|f\|_\infty\|\varphi\|_2\|\psi\|_2\), so positivity extends to \(L^2(0,\infty)\). Test it on \(e_a(t)=e^{-at}\mathbf1_{t>0}\), and put

\[
T(a)=\int\frac{a f(q)}{a^2+q^2}\,\frac{dq}{2\pi},\qquad a>0.
\tag{2}
\]

Partial fractions, using evenness, give

\[
Q(e_a,e_b)=\frac{T(a)-T(b)}{b-a},
\qquad Q(e_a,e_a)=-T'(a).
\tag{3}
\]

Thus every Löwner matrix of \(-T\) is positive. By [Hansen, Theorem 3.2](https://arxiv.org/html/1112.0098v3#S3), \(T\) is operator monotone decreasing. If \(f\ne0\), then \(T>0\), so \(x\mapsto T(1/x)\) is positive and operator monotone increasing. The positive representation in [Hansen, Theorem 4.9](https://arxiv.org/html/1112.0098v3#S4) gives

\[
T(a)=d+\int_{[0,\infty)}\frac{d\nu(E)}{a+E},
\qquad d\ge0,
\qquad \int\frac{d\nu(E)}{1+E}<\infty.
\tag{4}
\]

For completeness, that theorem represents \(T(1/x)\) as a positive mixture of \(x/[\lambda+(1-\lambda)x]\), \(0\le\lambda\le1\). Substituting \(x=1/a\), putting \(E=(1-\lambda)/\lambda\), and weighting by \(1/\lambda\) yields (4); the atom at \(\lambda=0\) is \(d\).

The exact arXiv version is preserved in the [primary HTML archive](../input/arxiv/1112.0098v3/paper.html), with version date and hashes in its [metadata](../input/arxiv/1112.0098v3/metadata.json). Both numbered statements were checked directly in the downloaded file.

Changing variables \(q=av\) in (2) and using bounded convergence shows

\[
T(\infty)=0,
\qquad T(0+)=\frac{f(0)}2.
\tag{5}
\]

Consequently \(d=0\), \(\nu(\{0\})=0\), and \(\int E^{-1}\,d\nu(E)=f(0)/2\). Both sides of (4) extend holomorphically to \(\Re z>0\). On the Fourier side use the paired, absolutely convergent integral

\[
T(z)=\int\frac{z f(q)}{z^2+q^2}\,\frac{dq}{2\pi}.
\]

Evenness gives the Poisson identity

\[
2\Re T(\varepsilon+iq)
=\frac1\pi\int\frac{\varepsilon f(v)}{(v-q)^2+\varepsilon^2}\,dv
\longrightarrow f(q).
\tag{6}
\]

On the Stieltjes side, dominated convergence, using \(\int d\nu/E<\infty\), gives

\[
f(q)=\int_{(0,\infty)}\frac{2E}{q^2+E^2}\,d\nu(E).
\tag{7}
\]

Pushing \(2E\,d\nu(E)\) forward under \(r=E^2\) proves (1). In fact \(h(t)=\int e^{-E|t|}\,d\nu(E)\) is an \(L^1\) function with norm \(f(0)\), making the absence of a contact term explicit. The case \(f=0\) is immediate.

## Scalar mirror extension

The [continuous-density mirror theorem](mirror-radiality.md#analytic-theorem) remains valid with its exponent range enlarged to

\[
0<s<1.
\tag{8}
\]

Indeed, for fixed nonzero transverse momentum, the bound \(F(k)\le A|k|^{-2s}\) makes the normal fiber a bounded continuous function vanishing at infinity. Reflection positivity localizes to these fibers distributionally. For each compact smooth normal-time test, its reflected Fourier pairing depends continuously on transverse momentum away from zero: the two Fourier test factors are rapidly decreasing, and the spectral power bound is uniform on a transverse neighborhood. Thus positivity extends from almost every transverse momentum to every nonzero one. The preceding lemma supplies the same Stieltjes representation as in the original proof.

All subsequent steps are unchanged: the Gaussian-weighted separate strip bounds give the joint \(\delta^{-2}\) estimate, and the angular chart has growth \(M^{2-s}=o(M^2)\). The quarter-turn symmetry eliminates the two remaining odd Laurent coefficients. Normal-fiber integrability was the only previous use of \(s>1/2\).

This extension requires an actual continuous spectral density and its stated bound. It does not assert that every composite covariance automatically has such a density.

## Reflection-odd vanishing

There is a shorter argument for the opposite sign. If \(-h(t+u)\) is positive while \(f\in C_0(\mathbb R)\) is even and nonnegative, (3) implies \(T'(a)\ge0\). But \(T\ge0\) and \(T(\infty)=0\), so \(T=0\). Equation (2) then gives \(f=0\). No operator-monotone theorem is needed for this conclusion.

Consider, therefore, a genuinely local finite-dimensional field multiplet with an orthogonal cubic representation \(U(g)\), positive matrix spectral density \(F(k)\), cubic covariance \(F(gk)=U(g)F(k)U(g)^*\), and reflection positivity in which reflection also acts on its labels by \(U(\theta_n)\). Here the full covariance is represented by the stated density; no extra spectral component is allowed. Suppose \(F\) is continuous off zero and

\[
0\le F(k)\le A|k|^{-2s}I,\qquad 0<s<1.
\tag{9}
\]

For a label \(v\) with \(U(\theta_n)v=-v\), the scalar fiber \(v^*F(qn+k)v\) is even, nonnegative, bounded, and vanishes at infinity. Its reflected form has the negative sign. It therefore vanishes. Positivity of the matrix then gives \(F(k)v=0\). Applying this to all coordinate and diagonal mirrors shows

\[
\operatorname{ran}F(k)\subset V^{\rm cub},
\qquad
V^{\rm cub}=\bigcap_n\ker(U(\theta_n)-I).
\tag{10}
\]

The mirrors generate the cubic group. On \(V^{\rm cub}\) the label action is trivial, so each scalar polarization satisfies the scalar mirror theorem. Polarization makes the surviving matrix covariance radial. This argument does not assume that a nontrivial label rotates trivially; it proves that all such label components vanish under (9).

## A measure version below the contact threshold

For vanishing of an odd component, even the density hypothesis can be removed. Let a scalar positive-definite covariance distribution be represented by a real function \(C\) with

\[
|C(x)|\le A|x|^{-P},\qquad 0<P<3.
\tag{11}
\]

Assume invariance under one mirror and that its reflected quadratic form has the negative sign. Then \(C=0\).

To prove this, fix the normal \(n\), write position as \((t,r)\in\mathbb R\times n^\perp\), and take a positive transverse Gaussian \(g\). Let \(K_g=g*\widetilde g\). The transversely smoothed covariance

\[
H_g(t)=\int K_g(r)C(t,r)\,dr
\]

is locally integrable and, for \(0<|t|\le1\), obeys

\[
|H_g(t)|\le C_g
\begin{cases}
1,&P<2,\\
\log(2/|t|),&P=2,\\
|t|^{2-P},&2<P<3.
\end{cases}
\tag{12}
\]

This follows by integrating \((t^2+|r|^2)^{-P/2}\) in two transverse dimensions. At large \(|t|\), the simpler bound \(A\|g\|_1^2|t|^{-P}\) suffices.

Let \(\gamma\) be the positive Bochner measure of \(C\), using \(C(x)=\int e^{ik\cdot x}\,d\gamma(k)\). Weight it by \(|\widehat g(k_\perp)|^2\) and project onto the normal momentum to obtain a positive measure \(\nu_g\). Its local finiteness follows directly from Gaussian testing. More quantitatively, pairing (12) with a normalized normal Gaussian of width \(R^{-1}\), \(R\ge1\), gives

\[
\nu_g([-R,R])\le C_g
\begin{cases}
1,&P<2,\\
\log(2+R),&P=2,\\
R^{P-2},&2<P<3.
\end{cases}
\tag{13}
\]

Define

\[
J(\lambda)=\int\frac{\lambda}{\lambda^2+q^2}\,d\nu_g(q).
\tag{14}
\]

The integral is finite. Splitting into \(|q|\le\lambda\) and dyadic outer shells gives, as \(\lambda\to\infty\),

\[
0\le J(\lambda)\le C_g
\begin{cases}
\lambda^{-1},&P<2,\\
\lambda^{-1}\log(2+\lambda),&P=2,\\
\lambda^{P-3},&2<P<3.
\end{cases}
\tag{15}
\]

The negative reflection form can still be tested on \(e^{-\lambda t}\mathbf1_{t>0}\). Approximate it by smooth functions of compact support strictly inside the positive half-line, obtained by shifting, truncating, and mollifying. The approximants have a uniform Fourier bound

\[
|\widehat\psi(q)|\le C\min(\lambda^{-1},|q|^{-1}).
\tag{16}
\]

Equation (13) makes the square of this bound integrable against \(\nu_g\), so dominated convergence passes reflection positivity to the exponential. Differentiating (14), justified by the same bound, yields

\[
J'(\lambda)
=-\int\Re(\lambda+iq)^{-2}\,d\nu_g(q)\ge0.
\tag{17}
\]

Together with (15), this forces \(J=0\), hence \(\nu_g=0\). The Gaussian Fourier transform is nowhere zero, so \(\gamma=0\), proving the claim. This proof permits an arbitrary initial spectral measure. It does not presume a trace of \(C\) at the reflecting plane.

The strict bound \(P<3\) excludes a position-space contact contribution. At the threshold, for example, derivatives of a massless Gaussian free field have nontrivial reflection-odd components and nondecaying normal spectral densities. Thus the ultraviolet restriction has mathematical content.

## Conditional isotropization of the microscopic bond

For the specified critical nearest-neighbor Ising model, suppose

\[
G(x)=\langle\sigma_0\sigma_x\rangle
\le B(1+|x|)^{-p},\qquad 1<p<\frac32.
\tag{18}
\]

Set

\[
B_i(x)=\sigma_x\sigma_{x+e_i}-G(e_i),
\qquad
\mathcal E_{a,i}(f)
=a^{3-p}\sum_x B_i(x)
f\bigl(a(x+e_i/2)\bigr).
\tag{19}
\]

Bond centers are used so that cubic transformations act by the exact permutation representation on the three unoriented bond labels. For every real Schwartz test \(f\) and every \(i,j\),

\[
\boxed{
\lim_{a\downarrow0}
\mathbb E\bigl[\mathcal E_{a,i}(f)-\mathcal E_{a,j}(f)\bigr]^2=0.
}
\tag{20}
\]

This is conditional only on (18), not on existence or nonzero normalization of an energy-field limit. Under the full spin-field limit considered in the problem, the established one-variance MMS argument supplies (18) with \(p=2\Delta\), provided \(\Delta<3/4\).

To prove (20), the Griffiths and Lebowitz inequalities give, for two bonds,

\[
\begin{aligned}
0\le Q_{ij}(z)
&:=\operatorname{Cov}(B_i(0),B_j(z))\\
&\le G(z)G(z+e_j-e_i)
+G(z+e_j)G(z-e_i)\\
&\le C(1+|z|)^{-2p}.
\end{aligned}
\tag{21}
\]

The inequalities are the same four-spin bounds used in [the compactness note](compactness-route.md); coinciding or neighboring bond endpoints are absorbed into the constant. Define the displacement covariance measures

\[
\Gamma_{a,ij}
=a^{3-2p}\sum_z Q_{ij}(z)
\delta_{a(z+(e_j-e_i)/2)}.
\tag{22}
\]

On every fixed compact set these measures have uniformly bounded mass. Near zero,

\[
\Gamma_{a,ij}(B(0,\varepsilon))
\le C\bigl(\varepsilon^{3-2p}+a^{3-2p}\bigr).
\tag{23}
\]

Every sequence \(a\downarrow0\) therefore has a subsequence on which all nine covariance measures converge weakly on compact sets. Away from zero, (21) and Riemann-sum domination make each limiting measure a function \(C_{ij}(z)\,dz\) with

\[
|C_{ij}(z)|\le C|z|^{-2p}.
\tag{24}
\]

Equation (23), using \(2p<3\), removes a possible extra measure at zero. The polynomial mass bound from (21) also controls Schwartz tails. Riemann sums in the base-point variable then give convergence of every covariance of the fields (19) to the translation-invariant matrix covariance \(C\). These facts require no pointwise convergence of the bond correlation.

Positive definiteness and cubic covariance pass from the lattice. So does the full local reflection form with its bond-label action. For a test supported a fixed positive distance inside a half-space, all endpoints of its contributing bonds lie inside that half-space once \(a\) is small. Lattice reflection positivity thus applies before the limit; shrinking physical bond size removes any support restriction beyond the limiting half-space itself. Centering causes no problem because reflection positivity applies to a polynomial minus its expectation.

For a diagonal mirror exchanging coordinates \(i,j\), the label \(e_i-e_j\) is odd. Its scalar covariance is bounded in absolute value by \(C|z|^{-2p}\). The measure theorem applies with \(P=2p<3\), so that scalar covariance is zero. Hence every extracted covariance subsequence has zero variance for \(\mathcal E_{a,i}(f)-\mathcal E_{a,j}(f)\). Uniform covariance compactness then proves the full limit (20).

This proof gives no rate and no nonzero scalar energy field. The boundary case \(p=3/2\), equivalently \(\Delta=3/4\), is excluded: the near-diagonal estimate no longer removes contact mass, and (15) no longer tends to zero at its power endpoint.

## Why a separated pair is different

For a pair centered at \(x\) with internal displacement \(r\), reflection sends its label to \(\theta_n r\). Formally, with centered pair \(P_r(x)\),

\[
\theta_nP_r(x)=P_{\theta_n r}(\theta_nx).
\tag{25}
\]

The positive reflected kernel couples labels \(r\) and \(\theta_n s\), rather than keeping arbitrary labels fixed. In addition, both pair endpoints must lie inside the positive half-space. For a fixed nonzero physical separation, this demands a positive margin depending on the normal projection of that separation. It does not give the full-halfspace hypothesis used above. Smearing the endpoints or averaging a cubic orbit does not remove this support condition.

The following exact Ising example isolates the issue even when reflection fixes the pair label. In the one-dimensional zero-field nearest-neighbor chain, let \(t=\tanh\beta\in(0,1)\). The bond variables are independent with mean \(t\). For an even integer \(L\), put

\[
O_L(x)=\sigma_{x-L/2}\sigma_{x+L/2}-t^L.
\]

Cancellation of overlapping bond products gives

\[
K_L(n)=\operatorname{Cov}(O_L(0),O_L(n))
=\begin{cases}
t^{2|n|}-t^{2L},&|n|\le L,\\
0,&|n|\ge L.
\end{cases}
\tag{26}
\]

Reflection about zero fixes the unordered internal pair. Nevertheless, for \(L=4\), center-based reflection positivity at positive centers \(1,2\) would require positivity of

\[
\begin{pmatrix}
t^4-t^8&t^6-t^8\\
t^6-t^8&0
\end{pmatrix},
\]

whose determinant is \(-(t^6-t^8)^2<0\). The original spin measure is reflection positive; these two pair observables simply do not have their full support strictly on the positive side. This is a counterexample to the proposed inheritance rule for fixed-size composites, not a counterexample to the three-dimensional critical target.

Consequently (20) controls microscopic directional bonds as their physical size tends to zero. It supplies neither arbitrary fixed-separation pair covariance nor the rotation of all four external points in \(S_4\). Recovering that information would require additional control of local composite limits or of an entire family of shrinking-pair expansions, with justified remainders. Those assumptions are not established here.

## Review

The scalar fiber proof was independently derived and checked through the primary operator-monotone representation. The reflection-odd Poisson proof and its arbitrary-measure extension were independently checked by two reviewers, including the approximation at the reflecting boundary and the strict contact threshold. The microscopic bond application and the one-dimensional support counterexample were separately checked. An independent reviewer and the research lead then read and passed the complete written argument, including the bond-center shifts, covariance extraction, and subsequence-to-full-limit step. The source version, theorem numbering, and archived hashes were verified. Existing notes were left unchanged.
