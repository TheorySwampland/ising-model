# Separated vector source response

Research date: 2026-10-08. Two nonoverlapping Schwartz sources for the actual elementary vector have a mixed logarithmic partition cost of order \(\varepsilon_a^2\), uniformly on every fixed real source rectangle, whenever the microscopic source amplitude satisfies \(\varepsilon_a\log(e/a)\to0\). At contact normalization \(\varepsilon_a=\sqrt a\), this is \(O(a)\), sharper than subtracting the separate \(O(\sqrt a)\) Gaussian-source remainders. The sources may be stronger than contact strength: the estimate does not require bounded square mass of their lattice coefficients.

The argument concerns the actual signed Ising model and its unique fixed-mesh source Gibbs states. It uses the established finite-bundle positive reference and covariance comparison, not an extrapolation from the Gaussian limiting law. After division by \(\varepsilon_a^2\), the mixed costs are locally precompact as real functions of the source amplitudes. A unique, quadratic, or nonzero limit is not proved.

## Fixed source law

Use the canonical straight-defect state \(\mu_\eta\), vector \(V=(V_x,V_y)\), and fixed constants from [the joint contact theorem](../work/vector-joint-contact.md):

\[
b=\frac{\sinh(2\beta_c)}{2q_0},\qquad
B=2K_{\rm IR},\qquad K_{\rm IR}\ge1,
\]
\[
V_x=b(E_R+E_L),\qquad V_y=b(E_B-E_T).
\tag{1}
\]

The four physical bond orbits are distinct and have zero longitudinal offset; endpoint copies may coincide. The baseline normalization \(q_0\) is held fixed. Both vector components have baseline mean zero.

Let \(f,g\in\mathcal S(\mathbb R;\mathbb R^2)\) be fixed real profiles. Write

\[
F=|f_x|+|f_y|,\qquad G=|g_x|+|g_y|,
\qquad F(x)G(x)=0\quad(x\in\mathbb R).
\tag{2}
\]

This pointwise nonoverlap permits the closed supports to touch at their boundaries. The absolute-value profiles belong to \(W^{1,1}\cap H^1\); derivatives below are their almost-everywhere derivatives.

For \(0<a\le1/2\), take \(\varepsilon_a>0\) with

\[
\varepsilon_a\log(e/a)\longrightarrow0,
\tag{3}
\]

and put

\[
X_a(f)=\varepsilon_a\sum_k f(ak)\cdot V(k),\qquad
\Psi_a(f)=\log\mu_\eta e^{X_a(f)}.
\tag{4}
\]

These definitions use amplitude \(\varepsilon_a\), not necessarily the contact amplitude. Their four-bond coefficients are

\[
d_a^f(k,\cdot)
=b\varepsilon_a(f_x(ak),f_x(ak),f_y(ak),-f_y(ak)).
\tag{5}
\]

At each fixed mesh they lie in \(\ell^1\). The corresponding raw Hamiltonian equals \(X_a(f)\), is bounded and continuous, and has uniformly convergent local partial sums. For real \(s,t\), define the actual source law

\[
\frac{d\mu_{a;s,t}}{d\mu_\eta}
=\exp[sX_a(f)+tX_a(g)-\Psi_a(sf+tg)].
\tag{6}
\]

The bounded-Hamiltonian DLR and inverse-tilt argument in the joint contact theorem makes this the unique Gibbs state with row-bundle coupling increments \(s d_a^f+t d_a^g\), including outward increments. Its finite free-box laws converge to (6). This is a fixed-mesh \(\ell^1\) construction; no homogeneous enhanced-line state is used.

## A uniform real source rectangle

For any finite-bundle coefficient array \(d\), write

\[
\mathfrak a(d)=\sup_i\sum_{k,\nu}|d(k,\nu)|h(i-k),
\qquad h(n)=(1+|n|)^{-1}.
\]

Let \(L=\lfloor1/a\rfloor\). The coefficient aggregation in (5) and a near/far split give

\[
\begin{aligned}
\mathfrak a(d_a^f)
&\le2b\varepsilon_a\left\{
\|F\|_\infty[1+2\log(L+1)]
+\|F\|_1+a\|F'\|_1\right\}\\
&=O_f(\varepsilon_a\log(e/a)).
\end{aligned}
\tag{7}
\]

Indeed, the near kernel sum is at most \(1+2\log(L+1)\). For \(|k-i|>L\), one has \(h(i-k)\le a\), and the cellwise \(W^{1,1}\) sampling estimate gives \(a\sum_kF(ak)\le\|F\|_1+a\|F'\|_1\). The same estimate holds for \(g\).

Fix \(S,T<\infty\), nonnegative, and form the positive coefficient envelope

\[
c_a=S|d_a^f|+T|d_a^g|.
\]

For all sufficiently small meshes, (3) and (7) give

\[
4B\mathfrak a(c_a)\le\frac12.
\tag{8}
\]

In every finite free graph, the positive reference with couplings \(\beta_c+c_a\) dominates all actual signed source fields with \(|s|\le S\), \(|t|\le T\). The weighted scalar comparison, [finite-bundle response, equation (21)](../work/finite-bundle-response.md#expanding-real-interval-and-gaussian-limit), gives its endpoint propagator bound \(2Bh(i-k)\). The signed energy comparison consequently yields

\[
\left|\operatorname{Cov}_{\mu_{a;s,t}}
(E_\nu(i),E_\gamma(k))\right|
\le8B^2h(i-k)^2,
\qquad |s|\le S,\ |t|\le T.
\tag{9}
\]

First obtain (9) in finite graphs. At fixed mesh, uniform convergence of the perturbation sums and baseline local convergence identify their tilted limits with (6), so the bound passes to these actual Gibbs states. The positive outward references themselves need not be constructed in infinite volume. Shared endpoints and repeated energy labels are already included in the finite comparison.

Summing the absolute coefficients in each slice, \(\sum_\nu|d_a^f(i,\nu)|=2b\varepsilon_aF(ai)\), therefore gives

\[
\left|\operatorname{Cov}_{\mu_{a;s,t}}(X_a(f),X_a(g))\right|
\le32b^2B^2\varepsilon_a^2
\sum_{i,k}F(ai)G(ak)h(i-k)^2.
\tag{10}
\]

All sums converge absolutely at fixed mesh. Neither (7)–(10) nor their canonical passage requires a uniformly bounded \(\ell^2\) norm for \(d_a^f\) or \(d_a^g\).

## Nonoverlap removes the contact contribution

For \(H\in H^1(\mathbb R)\), use its continuous representative and define

\[
\mathcal Q_a(H)
=\sum_{n\ge1}\frac1{n^2}
\sum_i[H(a(i+n))-H(ai)]^2,
\qquad
M(H)=16\|H\|_2^2+5\|H'\|_2^2.
\tag{11}
\]

The sampling and difference estimates used in [the contact calculation](../work/vector-contact-response.md#macroscopic-source-estimate) give

\[
\mathcal Q_a(H)\le M(H),\qquad 0<a\le1/2.
\tag{12}
\]

For clarity, the first \(L=\lfloor1/a\rfloor\) differences satisfy \(\sum_i[H(a(i+n))-H(ai)]^2\le an^2\|H'\|_2^2\), contributing at most \(\|H'\|_2^2\). The remaining differences are bounded by four sampled square norms, and \(\sum_{n>L}n^{-2}\le1/L\le2a\). The bound \(\sum_iH(ai)^2\le2a^{-1}\|H\|_2^2+2a\|H'\|_2^2\) gives the remaining \(16\|H\|_2^2+4\|H'\|_2^2\). These arguments use only the fundamental theorem of calculus and therefore apply to the absolute-value profiles in (2).

Set \(F_i=F(ai)\), \(G_i=G(ai)\). Since \(F_iG_i=0\), the exact cross-difference identity is

\[
\sum_{i\ne k}\frac{F_iG_k}{(i-k)^2}
=-\sum_{n\ge1}\frac1{n^2}
\sum_i(F_{i+n}-F_i)(G_{i+n}-G_i).
\tag{13}
\]

There is no extra factor two: the two cross terms on the right are precisely the two displacement orientations on the left. Finite partial sums and Cauchy–Schwarz against (11) justify the identity and its limiting sums. Nonnegativity of \(F,G\), then (12), gives

\[
\boxed{
\sum_{i,k}F(ai)G(ak)h(i-k)^2
\le\sqrt{\mathcal Q_a(F)\mathcal Q_a(G)}
\le\sqrt{M(F)M(G)}.
}
\tag{14}
\]

Thus the contact term is removed by the nonoverlap of the actual source profiles, without a random-field subtraction or an assumed Gaussian covariance.

If their nonzero supports have a positive separation \(\delta\), there is also the geometric alternative

\[
\sum_{i,k}F(ai)G(ak)h(i-k)^2
\le\delta^{-2}
\left[a\sum_iF(ai)\right]
\left[a\sum_kG(ak)\right].
\tag{15}
\]

This follows from \(|a(i-k)|\ge\delta\) whenever the product is nonzero. It displays the separation dependence explicitly; (14) requires no positive gap.

## Actual mixed partition bound

Define

\[
\mathcal I_a(s,t)
=\Psi_a(sf+tg)-\Psi_a(sf)-\Psi_a(tg),
\qquad C_{f,g}=32b^2B^2\sqrt{M(F)M(G)}.
\tag{16}
\]

Because the sources are bounded at fixed mesh, normalized differentiation is exact for every real amplitude:

\[
\partial_s\partial_t\mathcal I_a(s,t)
=\operatorname{Cov}_{\mu_{a;s,t}}(X_a(f),X_a(g)),
\qquad \mathcal I_a(s,0)=\mathcal I_a(0,t)=0.
\tag{17}
\]

For every fixed rectangle and all meshes small enough for (8), equations (10) and (14) therefore prove

\[
\boxed{
|\mathcal I_a(s,t)|\le C_{f,g}\varepsilon_a^2|st|,
\qquad
|\partial_s\mathcal I_a(s,t)|\le C_{f,g}\varepsilon_a^2|t|,
\qquad
|\partial_t\mathcal I_a(s,t)|\le C_{f,g}\varepsilon_a^2|s|.
}
\tag{18}
\]

Integrals over \([0,s]\times[0,t]\) are oriented, so all signs of \(s,t\) are covered. Equation (15) gives the corresponding bounds with its mesh-dependent geometric constant in place of \(\sqrt{M(F)M(G)}\), uniformly bounded by its \(W^{1,1}\) sampling estimate.

Equivalently, the actual connected source ratio lies between \(\exp[-C_{f,g}\varepsilon_a^2|st|]\) and \(\exp[C_{f,g}\varepsilon_a^2|st|]\). The first-derivative estimate also bounds the change of the expected \(f\)-score when the \(g\)-source is added to a background already carrying the \(f\)-source. The sign of that change, and of the mixed logarithm, is not asserted.

At contact amplitude \(\varepsilon_a=\sqrt a\), (18) is \(O(a)\), uniformly on compact real amplitude sets. It does not identify the coefficient of that order-\(a\) term.

## Stronger source and scaled compactness

The allowed regime includes \(\varepsilon_a\gg\sqrt a\). For one fixed profile, let \(\mathsf Z_a(f)=\sqrt a\sum_k f(ak)\cdot V(k)\) denote the contact-normalized evaluation. The accepted covariance estimate gives

\[
\operatorname{Var}X_a(f)
=\frac{\varepsilon_a^2}{a}
\left[\chi\|f\|_2^2+O_f(a)\right].
\]

The quantitative bundle logarithmic estimate applies whenever (7) makes its weighted-potential interval large enough. Its coefficient bounds are \(\|d_a^f\|_\infty=O_f(\varepsilon_a)\) and \(\|d_a^f\|_2^2=O_f(\varepsilon_a^2/a)\). Hence for every fixed \(S\),

\[
\boxed{
\sup_{|s|\le S}
\left|\frac{a}{\varepsilon_a^2}\Psi_a(sf)
-\frac{\chi s^2}{2}\|f\|_2^2\right|
=O_{f,S}(a+\varepsilon_a).
}
\tag{19}
\]

For example, \(\varepsilon_a=a^{1/4}\), a nonzero \(f\), and fixed \(s\ne0\) make the one-source log partition function grow on scale \(a^{-1/2}\), while its mixed logarithm with a nonoverlapping profile is only \(O(a^{1/2})\). The cancellation in (18) is therefore stronger than applying (19) separately and subtracting its three remainders.

Set \(J_a=\mathcal I_a/\varepsilon_a^2\). On each compact real rectangle, (17)–(18) give

\[
|J_a(s,t)|\le C_{f,g}|st|,\qquad
|\partial_sJ_a(s,t)|\le C_{f,g}|t|,\qquad
|\partial_tJ_a(s,t)|\le C_{f,g}|s|.
\tag{20}
\]

Thus the scaled interactions are uniformly bounded and equicontinuous there. Arzelà–Ascoli and a diagonal choice of rectangles give a locally uniformly convergent subsequence along every mesh sequence tending to zero. Every limit vanishes on both axes and has the displayed coordinate Lipschitz bounds. Its mixed distributional derivative is represented locally by an \(L^\infty\) function bounded in absolute value by \(C_{f,g}\), by weak-star compactness of the mixed derivatives in (17). The compensated half-turn also gives \(J_a(-s,-t)=J_a(s,t)\), which every limit retains.

These are real-parameter compactness conclusions only. They do not prove a unique limit, a bilinear form \(cst\), a nonzero coefficient, a sign, or compactness of the scaled functions on complex parameter sets.

## Scope and review

The new estimate retains the actual signed source law throughout the interpolation and the original fixed vector normalization. It applies to nonoverlapping profiles, including touching zero boundaries, under (3). It does not apply at fixed nonvanishing microscopic source strength or at the proposed displacement-source scaling \(\varepsilon_a\asymp a^{-1}\). The latter is outside the controlled positive-reference interval.

The one-source Gaussian leading term does not identify the scaled non-contact interaction. Establishing that interaction's limit or relating it to a separated displacement Schwinger functional requires further spatial response information. No fourth pressure derivative or new third-response interpolation is used here.

The subsequent [Hessian identification](nonoverlap-hessian-response.md) supplies that spatial control in the smaller window \(\varepsilon_a\log(e/a)=o(\sqrt a)\): the divided mixed interaction agrees with its baseline Hessian in \(C^2_{\rm loc}\), including for touching nonoverlapping profiles. Along each spectral subsequence its limit is the corresponding bilinear kernel pairing. The full wider window (3), contact strength, and uniqueness or nonzero value of the actual spectral kernel remain outside that identification.

The separated-source covariance route, its gap-free cross-difference form, and the weighted-potential estimate were independently derived during development. The separate [complete actual-file review](separated-vector-source-response-review.md) reconstructed and passed equations (1)–(20), including the stronger-source regime, both Gibbs passages, exact difference-form constants, and real-parameter compactness. Its final written verdict was read back. No numerical test, navigation edit, or commit was made.
