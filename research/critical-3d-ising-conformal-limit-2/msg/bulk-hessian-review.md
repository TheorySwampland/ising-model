# Independent bulk Hessian review

Date: 2026-10-06. Reviewer: Lacia, native-geometry route. This review reads the complete [bulk Hessian and slab source proof](bulk-hessian-control.md), checks its three-dimensional calculation independently, and checks each use of the previously reviewed [plane Hessian argument](wick-hessian-control.md) and [auxiliary-source transfer](source-filtering-anchor.md). The review passes. It includes the logarithmic case \(p=3/2\), the full strict interval \(1<p<2\), and the averaged conditional-covariance conclusion.

## Geometric audit

With cell volume \(\mu=a^3\), the coordinate-to-function map sends \(e_i\) to \(\mu^{-1/2}\mathbf1_{Q_i}\). A matrix therefore has kernel \(A_{ij}/\mu\), an \(N\)-tensor has kernel \(T_{i_1\cdots i_N}/\mu^{N/2}\), and all these maps preserve their Hilbert norms. Integrating the product of two matrix kernels over one cell multiplies by \(\mu\), exactly reproducing matrix multiplication. Repeated physical sites require no separate removal.

The envelope is dominated by a compactly supported convolution kernel \(g(x)=C|x|^{-p}\). Its row integral is finite for \(p<3\), giving the operator bound. Young followed by Hölder gives

\[
\sup_x k_a^{(3)}(x,x)
\le (g*g*g)(0)
\le \|g\|_{3/2}^3<\infty
\qquad(p<2).
\]

Consequently \((K_a^3)_{ii}\le C\mu\), and integrating the physical diagonal over the fixed bounded region bounds \(\operatorname{tr}K_a^3\). This argument uses a cubic budget and does not require \(\operatorname{tr}K_a^2\) to be bounded.

For the square kernel, the endpoint balls contribute the usual local scale, while the complementary radial integral is bounded by

\[
\int_{r+a}^{C_V} t^{2-2p}\,dt.
\]

This is bounded for \(p<3/2\), logarithmic at \(p=3/2\), and of order \((r+a)^{3-2p}\) for \(p>3/2\), with a harmless added constant. These are precisely the three cases in equation (5) of the reviewed note.

The native estimate for \(F=K-D\) has the exact physical normalization

\[
\mathbb E|F^{\mathrm{ker}}(x,y)|^2
\le k_a(x,y)k_a^{(2)}(x,y).
\]

Indeed both sides divide the underlying coordinate inequality by \(\mu^2\). For \(p>3/2\), its worst radial integral is

\[
\int_0^\varepsilon r^{2}\,r^{-p}\,r^{3-2p}\,dr
=\frac{\varepsilon^{6-3p}}{6-3p}.
\]

For \(p<3/2\) the rate is \(\varepsilon^{3-p}\), and at equality it is bounded by \(C\varepsilon^{3/2}(1+\log(1/\varepsilon))\). All vanish for \(p<2\).

For \(H=K^2R^{-1}\), the decomposition \(H=K^2-L\), \(0\preceq L=K^3R^{-1}\preceq K^3\), is legitimate functional calculus for the same positive operator \(K\). Positive-matrix Cauchy–Schwarz gives \(|L_{ij}|\le C\mu\), hence a bounded physical kernel. Squaring the square-kernel envelope and integrating gives the stated rates

\[
\varepsilon^3,\qquad
\varepsilon^3(1+\log(1/\varepsilon))^2,\qquad
\varepsilon^{9-4p}
\]

in the three cases. No entrywise inequality \(H\le K^2\) is used. Since the regularized envelopes are bounded above by the corresponding unregularized radial envelopes almost everywhere, these integral estimates hold uniformly even when \(\varepsilon<a\). Thus exact diagonal cells are included in the uniform collision bound.

## Analytic transfer

The score field is \(s_i/\sqrt\mu=a^{-3/2}s_i\). The inherited variance and gradient-energy identities each have the factor \((K^3)_{ii}\), so the preceding cube bound cancels the division by \(\mu\). The output log-Sobolev estimate consequently gives the same uniform spatial amplitude-tail bound as in the plane proof.

If both score amplitudes are at most \(A\), the squared pair-local outer-product norm is at most \(CA^4\varepsilon^3\). Taking a square root gives \(CA^2\varepsilon^{3/2}\), as stated. The tail term uses the total score square norm and its amplitude-tail square norm. The global score norm has bounded moments of every fixed order by the inherited Lipschitz and log-Sobolev argument. Therefore the same interpolation upgrades the local norm from \(L^1(P)\) smallness to \(L^2(P)\) smallness.

Together with the preceding bounds for \(F\) and \(H\), this gives the physical Hessian bracket \(H-F+s\otimes s\) the required pair-local \(L^2(P)\) smallness. The change from true output to matched Gaussian uses

\[
\mathbb E_Q\|hA\|^r
\le
\bigl(\mathbb E_P\|A\|^2\bigr)^{r/2}
\left(\mathbb E_Qh^{r/(2-r)}\right)^{(2-r)/2},
\qquad
1<r<\frac{2q}{q+1}.
\]

The exponent is unchanged by the spatial dimension. The physical derivative coefficient likewise remains

\[
(R^{-1})^{\otimes2}
\otimes(R^{-1/2})^{\otimes(N-2)}\mathcal T_N,
\]

with degree \(N-2\) and the same Hermite factorial as in the companion proof. Spatial localization acts only on the two free derivative indices and commutes with Gaussian smoothing and coefficient extraction.

After undoing the other indices, recovering the two physical indices needs one further geometric estimate. Since \(g\in L^{4/3}(\mathbb R^3)\) for \(p<9/4\), Young gives \(K:L^2\to L^4\). For a fixed second coordinate and all remaining indices, Hölder on its \(\varepsilon\)-ball gives

\[
\int_{|x_1-x_2|\le\varepsilon}|K_1A|^2\,dx_1
\le C\varepsilon^{3/2}\|K_1A\|_{L^4(dx_1)}^2.
\]

Integration over the remaining variables proves equation (6), including its squared-norm power \(\varepsilon^{3/2}\) and norm power \(\varepsilon^{3/4}\). The operator norm handles the term containing \(K\) in both recovered indices. The threshold \(p<9/4\) is weaker than the cubic restriction \(p<2\); it introduces no additional exclusion.

The Gaussian-moment implication also transfers. The native raw moment bound makes the even Wick deficit nonnegative, so convergence of a dominating positive-envelope moment gives its \(L^1\) convergence. Each covariance factor in the partial-matching expansion uses variables disjoint from the remaining moment deficit. Fubini therefore costs only a bounded \(L^1\) covariance integral, valid for \(p<3\). On the complement of all pair diagonals, the raw Wick bound is uniformly bounded; on their union, the audited Hessian argument supplies uniformly vanishing squared mass. This proves strong \(L^2\) convergence at every fixed unmarked degree. The existing dimension-independent Sobolev/OU bridge then gives the matched-likelihood conclusion. A finite-degree estimate or a Hilbert–Schmidt estimate for \(K\) has not been substituted for this argument.

## Source transfer

Appending the natural bulk record on a disjoint region retains a diagonal nonnegative observation amplitude. It changes only bounded spatial amplitude factors in the same three-dimensional envelopes. The posterior remains the original ferromagnet in its actual signed site fields, with hidden spins retained.

The auxiliary statistic satisfies the exact identity

\[
\sum_x a^{3/2}f(ax)Y^B_{a,x}
=c a^{3-\Delta}\sum_x f(ax)\sigma_x+Z_{f,a}
=U_a+Z_{f,a}.
\]

The noise is independent of both the original spins and the slab record. Conditioning this statistic on the slab record therefore returns the posterior mean of the unchanged source. Under the complete matched Gaussian, its regression is the full optimal linear predictor for that same source, because the auxiliary noise has zero cross covariance with the slab record.

The already proved dimension-free regression stability estimate applies: source fourth moments follow from a positive smooth envelope, auxiliary noise has bounded variance, and the output log-Sobolev bound controls the linear predictor's fourth moment. Thus the claimed error \(C\delta_a^{1/2}\) in equation (8) follows from the combined-record \(L^1\) distance \(\delta_a\to0\).

For the two-source conclusion, let \(m_a^\pm=\mathbb E[U_a^\pm\mid Y_a]\) and let \(\ell_a^\pm\) be their full linear predictors. Then

\[
\left|\mathbb E[m_a^+m_a^-]-\mathbb E[\ell_a^+\ell_a^-]\right|
\le
\|m_a^+-\ell_a^+\|_2\|m_a^-\|_2
+\|\ell_a^+\|_2\|m_a^--\ell_a^-\|_2
\longrightarrow0.
\]

The other factors are bounded by the source second moments. The exact total-covariance identity gives equation (9), which concerns only the averaged conditional cross covariance. It does not require convergence of the random conditional covariance.

Finally, the operator-resolvent limit remains valid when \(p\ge3/2\). Schur bounds the covariance kernel on the diagonal strip by \(C\varepsilon^{3-p}\); away from that strip, the inherited off-diagonal covariance asymptotic gives operator convergence. The separated source covariance profiles converge in \(L^2\), and \((I+\alpha K)^{-1}\) is uniformly bounded. These facts justify the displayed continuum linear-prediction expression without square-integrability of the covariance kernel.

## Scope

The audit passes throughout \(1<p<2\), equivalently \(1/2<\Delta<1\), including \(p=3/2\). It relies on the reviewed finite-dimensional matched bounds and on the stated hypothetical Gaussian envelope moments; it does not establish that hypothesis. The full microscopic Gaussian record is retained, but the mesh limit is taken at each fixed finite strength and bounded slab patch. Uniform microscopic saturation, signed-pinning screening, and Gaussian exclusion remain separate open obligations.

The only requested draft correction was a Markdown table-header change to prevent raw vertical bars from splitting table cells; it has been incorporated. No mathematical correction was needed. No commit was made by this route.
