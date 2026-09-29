# Spectral density regularity

Written 2026-09-29. The proposition below derives an analytic spectral density from a power bound on a covariance and the finite set of inherited lattice mirror positivities. It does not assume that the spectral measure already has a density. Independent derivation and full written reviews, including the research lead's review, passed. Radiality follows only after applying the separate mirror theorem.

## Proposition

Let \(C\) be a real positive-definite tempered distribution on \(\mathbb R^3\), represented by a locally integrable function satisfying

\[
|C(x)|\le A|x|^{-p},\qquad 1<p<2,
\tag{1}
\]

almost everywhere. Assume invariance and reflection positivity for the mirrors with normals

\[
\mathcal N=\left\{e_i:1\le i\le3\right\}
\cup\left\{\frac{e_i\pm e_j}{\sqrt2}:1\le i<j\le3\right\}.
\tag{2}
\]

Reflection positivity means that

\[
\iint\overline{f(x)}C(x-\theta_ny)f(y)\,dx\,dy\ge0
\tag{3}
\]

for smooth tests supported strictly in \(n\cdot x>0\). Compact transverse support can be extended to Schwartz decay using (1). The covariance is not required to be homogeneous for the main conclusion.

Use the Bochner measure convention

\[
C(x)=\int_{\mathbb R^3}e^{ik\cdot x}\,d\gamma(k).
\]

Thus an ordinary Fourier-transform density differs from the density of \(\gamma\) by a fixed factor \((2\pi)^3\). Then

\[
\boxed{
d\gamma(k)=F(k)\,dk,
\qquad
F\text{ is real analytic on }\mathbb R^3\setminus\{0\},
\qquad
0\le F(k)\le C_pA|k|^{p-3}.
}
\tag{4}
\]

If \(C\ne0\), then \(F(k)>0\) at every \(k\ne0\). There are a universal \(c>0\) and a constant \(C_p\) such that, for every multi-index \(\alpha\),

\[
|\partial^\alpha F(k)|
\le C_pA\,\alpha!\,(c|k|)^{-|\alpha|}|k|^{p-3},
\qquad k\ne0.
\tag{5}
\]

If additionally \(C(tx)=t^{-p}C(x)\) for \(t>0\), then \(F(tk)=t^{p-3}F(k)\). For a nonzero covariance this gives a constant \(a_C>0\) with

\[
a_C|k|^{p-3}\le F(k)\le C_pA|k|^{p-3}.
\tag{6}
\]

In particular, under these assumptions the remaining angular density is strictly positive and analytic. This does not identify it as constant.

## Spectral mass bound

The Bochner–Schwartz theorem gives the positive tempered measure \(\gamma\). Gaussian testing and (1) imply

\[
\begin{aligned}
\int e^{-|k|^2/(2R^2)}\,d\gamma(k)
&=\frac{R^3}{(2\pi)^{3/2}}
\int e^{-R^2|x|^2/2}C(x)\,dx\\
&\le C_p A R^p.
\end{aligned}
\]

Consequently

\[
\gamma(B(0,R))\le C_p A R^p.
\tag{7}
\]

In particular, \(\gamma(\{0\})=0\). No homogeneity assumption is needed for this estimate or for the exclusion of an atom at zero.

## Finite transverse smoothing

Fix one allowed normal \(n\), write position as \((t,u)\in\mathbb R\times n^\perp\), and momentum as \(qn+k\). Choose a real positive normalized Gaussian \(g\) on \(n^\perp\cong\mathbb R^2\), with \(\widehat g(k)=\int e^{-ik\cdot u}g(u)\,du>0\) everywhere. Put \(K_g=g*\widetilde g\) and define, initially as a distribution or an almost-everywhere function,

\[
H_g(t,u)=\iint g(v)g(w)C(t,u+v-w)\,dv\,dw.
\tag{8}
\]

The restriction \(p<2\) gives

\[
|H_g(t,0)|
\le A\int_{\mathbb R^2}K_g(r)|r|^{-p}\,dr
=:B_g<\infty
\tag{9}
\]

for almost every \(t\). For \(t\ne0\), the sharper bound is

\[
|H_g(t,0)|\le A\|g\|_1^2|t|^{-p}.
\tag{10}
\]

One must not infer time continuity from transverse smoothing alone. Instead, set

\[
d\gamma_g(q,k)=|\widehat g(k)|^2\,d\gamma(q,k).
\]

Pairing \(H_g(t,0)\) with a normalized temporal Gaussian of variance \(\varepsilon^2\) gives

\[
0\le\int e^{-\varepsilon^2q^2/2}\,d\gamma_g(q,k)\le B_g.
\tag{11}
\]

Monotone convergence as \(\varepsilon\downarrow0\) proves that \(\gamma_g\) is finite. Its Fourier transform now supplies a jointly continuous representative of \(H_g\). This representative agrees with (8) almost everywhere. Transverse convolution is continuous in \(u\) for almost every \(t\), so the agreement holds at \(u=0\) for almost every \(t\). The continuous representative therefore obeys (10) for every \(t>0\).

Reflection invariance and reflection positivity are preserved by this transverse convolution: it applies the original covariance form to transversely convolved tests and leaves their normal support unchanged.

## Measurable one-dimensional representation

Let \(\nu_g\) be the transverse marginal of the finite measure \(\gamma_g\). Disintegrate

\[
\gamma_g(dq,dk)=\eta_k(dq)\,\nu_g(dk),
\qquad
h_k(t)=\int e^{iqt}\,d\eta_k(q),
\tag{12}
\]

where \(\eta_k\) is a probability measure for \(\nu_g\)-almost every \(k\). Each \(h_k\) is a continuous positive-definite function with \(h_k(0)=1\); normal reflection invariance makes it even and real.

Reflection positivity, applied to finitely many normal-time test bumps and a common transverse Schwartz profile \(f\), implies

\[
\int |\widehat f(k)|^2
\sum_{i,j}\overline{c_i}c_jh_k(t_i+t_j)\,d\nu_g(k)\ge0,
\qquad t_i>0.
\tag{13}
\]

The time bumps can be shrunk because \(H_g\) is continuous. Transverse Fourier localization then makes the matrix \([h_k(t_i+t_j)]_{i,j}\) positive semidefinite for almost every \(k\). To obtain one common exceptional null set, first use positive rational times and rational complex coefficients. Schwartz functions are dense in \(L^2(\nu_g)\), so they detect any negative set. Countability, followed by continuity of each \(h_k\), supplies every finite Hankel matrix outside that one null set.

[Neeb–Ólafsson, Proposition 3.1](https://arxiv.org/html/1206.2039v2#S3.SS1) therefore gives a unique probability measure \(\mu_k\) on \([0,\infty)\) with

\[
h_k(t)=\int_{[0,\infty)}e^{-E|t|}\,d\mu_k(E).
\tag{14}
\]

The kernel \(k\mapsto\mu_k\) is measurable. For example, its Laplace transforms at positive rational times are measurable by (12); those transforms determine the probability measure uniquely. The map from probability measures to this countable sequence of transforms is an injective Borel map between standard Borel spaces, so its inverse on its image is Borel. Define the finite measure \(\mu_g(dE,dk)=\mu_k(dE)\nu_g(dk)\).

With the stated Fourier convention, \(e^{-E|t|}\) for \(E>0\) has the probability density

\[
\frac{E}{\pi(q^2+E^2)}\,dq
\]

as its spectral measure. The \(E=0\) term instead produces a normal-momentum atom at \(q=0\). It is absent here: by (10) and (14),

\[
\mu_g(\{0\}\times n^\perp)
=\lim_{t\to\infty}H_g(t,0)=0.
\tag{15}
\]

Divide \(\mu_g\) by the strictly positive transverse factor \(|\widehat g(k)|^2\). This produces a positive measure \(\mu_n\), finite on \((0,\infty)\times K\) for every compact transverse set \(K\), such that

\[
\boxed{
\gamma(A)=
\int_{(0,\infty)\times n^\perp}
\int_{\mathbb R}
\mathbf1_A(qn+k)
\frac{E}{\pi(q^2+E^2)}\,dq\,d\mu_n(E,k).
}
\tag{16}
\]

This construction applies to every \(n\in\mathcal N\). It has not assumed that either \(\gamma\) or a transverse marginal is absolutely continuous.

## Directional comparison

For \(E>0\), the ratio of the resolvent densities at \(q\) and \(q+h\) is

\[
\frac{q^2+E^2}{(q+h)^2+E^2}.
\]

If both \(|q|\) and \(|q+h|\) lie between \(bR\) and \(BR\), with \(b>0\), this ratio is bounded above and below by positive constants depending only on \(b,B\). Equation (16) therefore gives the same comparison between \(\gamma(A)\) and \(\gamma(A+hn)\) whenever every source and translated point has its normal momentum in that range.

Fix \(k_0\ne0\), put \(R=|k_0|\), and choose a coordinate \(i\) with \(|(k_0)_i|\ge R/\sqrt3\). For the other coordinates \(j,l\), choose signs \(\epsilon_j,\epsilon_l\) so that the corresponding components add in absolute value. Use the three oriented allowed normals

\[
n_1=e_i,\qquad
n_2=\frac{e_i+\epsilon_je_j}{\sqrt2},\qquad
n_3=\frac{e_i+\epsilon_le_l}{\sqrt2}.
\tag{17}
\]

Changing a normal's sign does not change the mirror or the available representation. These normals satisfy

\[
|n_a\cdot k_0|\ge R/\sqrt6,\qquad
|\det(n_1,n_2,n_3)|=1/2.
\]

Their inverse basis matrix is uniformly bounded. In particular, if \(h=\sum_a t_an_a\), then \(\|t\|_\infty\le3\|h\|_\infty\). Choose a sufficiently small universal \(c_0>0\). For sets \(A\subset U_0=B(k_0,c_0R)\) and translations \(|h|<c_0R\), all three successive basis translations remain in \(B(k_0,10c_0R)\). Every relevant normal component stays between fixed positive multiples of \(R\). Applying the directional comparison three times gives a universal \(M<\infty\) with

\[
M^{-1}\gamma(A)\le\gamma(A+h)\le M\gamma(A).
\tag{18}
\]

The coordinate and diagonal mirrors are both useful here: the basis (17) works even when one or two Cartesian components of \(k_0\) vanish.

## Density and positivity

Let \(\eta_R\) be a nonnegative smooth averaging function of integral one, supported in \(B(0,c_0R)\), positive on a smaller ball, and bounded by \(CR^{-3}\). Averaging (18) and using Fubini gives

\[
M^{-1}\gamma(A)
\le\int_A J_R(k)\,dk
\le M\gamma(A),
\qquad
J_R(k)=\int\eta_R(y-k)\,d\gamma(y),
\tag{19}
\]

for \(A\subset U_0\). The first inequality proves absolute continuity on \(U_0\). If \(F\) denotes the resulting almost-everywhere density, then

\[
M^{-1}J_R\le F\le MJ_R
\quad\text{almost everywhere on }U_0.
\]

Moreover, (7) gives

\[
J_R(k)\le CR^{-3}\gamma(B(0,2R))
\le C_p A R^{p-3},\qquad k\in U_0.
\tag{20}
\]

The patches cover the punctured momentum space, so \(\gamma\) is absolutely continuous there, with the asserted bound almost everywhere. Equation (7) excludes an additional atom at zero, proving absolute continuity of the full measure.

If \(C\ne0\), its spectral support is the whole punctured space. Indeed, (18) makes that support relatively open there: a sufficiently small translation of any support point is again a support point. It is also relatively closed. The punctured space is connected, and a nonzero measure cannot be supported only at zero by (7). Thus every nonempty open ball away from zero has positive \(\gamma\)-mass. Since the averaging function is positive on a ball, \(J_R\) is strictly positive and continuous on \(U_0\), and is bounded below by a positive constant on every smaller compact patch. Equation (19) gives the same local lower bound for \(F\), almost everywhere.

## Analytic reconstruction

Absolute continuity now converts (16) to Stieltjes formulas for almost every transverse momentum. Indeed,

\[
\mu_n((0,\infty)\times K)=\gamma(\mathbb Rn+K)
\]

because the normal resolvent density integrates to one. This transverse marginal is locally finite, and is absolutely continuous with respect to two-dimensional Lebesgue measure because \(\gamma=F\,dk\). Disintegrating \(\mu_n\) over transverse Lebesgue measure gives finite measures \(\rho_{n,k}\) for almost every \(k\in n^\perp\), with

\[
F(qn+k)
=S_{n,k}(q^2),\qquad
S_{n,k}(z)=\int_{(0,\infty)}\frac{E}{\pi(z+E^2)}\,d\rho_{n,k}(E)
\tag{21}
\]

for almost every real \((q,k)\). Each \(S_{n,k}\) is holomorphic off the nonpositive real axis.

For real \(q_{\rm ref}\ne0\) and complex \(z\) with \(|z|\le|q_{\rm ref}|/4\),

\[
\Re(q_{\rm ref}+z)^2\ge\tfrac12q_{\rm ref}^2,
\qquad
|S_{n,k}((q_{\rm ref}+z)^2)|
\le2S_{n,k}(q_{\rm ref}^2).
\tag{22}
\]

This supplies a uniform holomorphic bound from the real density bound. A minor measure-theoretic detail is useful: for almost every transverse \(k\), the Stieltjes expression is continuous in real \(q\ne0\) and agrees with \(F\) almost everywhere on that line. If the density is essentially bounded by \(M_0\) on a real interval, the continuous Stieltjes representative is bounded by \(M_0\) at every point of the interval.

Use the basis (17) and write \(k=k_0+\sum_a t_an_a\). Choose a real parameter cube \(|t_a|\le r=R/100\). All its points lie in a fixed annulus of radius comparable to \(R\), so (20), applied across that annulus, gives the essential bound \(M_0=C_p A R^{p-3}\). For fixed real values of the other two parameters, varying \(t_a\) moves along the normal \(n_a\). The reference normal momentum has magnitude at least \((1/\sqrt6-2/100)R\). Thus (22) gives a holomorphic extension in that one complex parameter to the Bernstein ellipse of parameter \(8\) around \([-r,r]\), bounded by \(2M_0\).

These extensions are only initially required for almost every choice of the other real parameters. That is sufficient. The map from the other two parameters to \(n_a^\perp\) is invertible, because the three basis vectors are independent; hence the exceptional transverse null sets remain null after the change of coordinates.

Here is a direct joint reconstruction, avoiding an assumption of holomorphic dependence on complex transverse momenta. Rescale the real cube to \([-1,1]^3\), and let \(a_\nu\), \(\nu\in\mathbb N_0^3\), be the tensor Chebyshev coefficients of the bounded measurable density. For each coordinate \(j\), the one-variable ellipse bound and Fubini give

\[
|a_\nu|\le C M_0\,8^{-\nu_j}.
\]

Consequently

\[
|a_\nu|\le C M_0\,8^{-|\nu|_1/3}.
\tag{23}
\]

On the product of the three Bernstein ellipses of parameter \(3/2<8^{1/3}\), the tensor Chebyshev series converges normally, with a bound \(CM_0\). On the real cube its coefficients agree with those of the original density. Completeness of tensor polynomials in the product Chebyshev-weighted \(L^2\) space therefore identifies the analytic series with that density almost everywhere.

This produces an analytic representative on each real patch. On overlaps the representatives agree almost everywhere, hence everywhere by continuity. They therefore define a global real-analytic \(F\) off zero. The local lower bounds from (19) make this representative strictly positive when \(C\ne0\). The upper bound in (4) also passes from almost everywhere to everywhere.

The basis inverse is uniformly bounded, and the smaller product ellipse contains a complex Cartesian polydisc of radius \(cR\) around \(k_0\), for a universal \(c>0\). Its holomorphic bound is \(C_p A R^{p-3}\). The Cauchy derivative estimates prove (5).

## Homogeneous consequence and scope

If \(C(tx)=t^{-p}C(x)\), uniqueness of its spectral measure gives \(\gamma(tB)=t^p\gamma(B)\). Hence \(F(tk)=t^{p-3}F(k)\) almost everywhere. The analytic representative makes this identity pointwise off zero. Its positive continuous restriction to the unit sphere has a positive minimum, giving (6). Mirror and cubic symmetries pass to the representative by the same uniqueness argument.

For the homogeneous Lipschitz covariance considered in the Ising application, the separate [Abel Fourier argument](homogeneous-spectral-density.md) already gives a continuous spectral density. The present theorem is an optional stronger bridge: it does not assume homogeneity or angular Lipschitz regularity, and it gives strict positivity and analytic regularity from the mirror conditions. Either density construction can supply the density input in the [mirror radiality theorem](mirror-radiality.md). That separate theorem, rather than the regularity argument here, handles the remaining angular identification. The earlier [seven-plane restriction](reflection-rigidity.md#planar-theorem) by itself does not identify the density elsewhere.

The proof requires the function bound (1) for the full covariance distribution. An unaccounted contact distribution cannot be added while retaining this hypothesis. No existence of the critical scaling limit, homogeneous normalization, non-Gaussianity, higher-point regularity, or full rotation invariance is proved by this note.

## Review

An independent derivation audit checked the Gaussian smoothing order, measurable one-dimensional disintegration, exclusion of zero energy, resolvent comparison, averaging argument, and almost-everywhere Chebyshev reconstruction. It corrected the initial temptation to assume time continuity before proving that the transversely weighted spectral measure is finite. An independent reviewer, the conformal-route owner, and the research lead subsequently read and passed the complete written proof, including the common exceptional null set, directional basis, local support argument, tensor reconstruction, and multi-index derivative bound. The primary one-dimensional representation was checked directly in [Neeb–Ólafsson, Proposition 3.1](https://arxiv.org/html/1206.2039v2#S3.SS1); its [fixed-version HTML](../input/arxiv/1206.2039v2/paper.html) is preserved locally.
