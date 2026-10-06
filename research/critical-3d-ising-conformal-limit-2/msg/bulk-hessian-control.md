# Bulk Hessian control and slab source prediction

Date: 2026-10-06. Author: Lacia, source-frontier route. This note extends the geometric part of [the matched-Hessian proof](wick-hessian-control.md) from a plane to a three-dimensional observation region. It uses that proof's established native score identities, entropy argument, Hermite extraction, and Gaussian moment implication, and the [auxiliary-record source transfer](source-filtering-anchor.md). The new range is the full strict interval \(1/2<\Delta<1\), including \(\Delta=3/4\). All conclusions concerning Gaussian likelihood or source prediction remain conditional on the Gaussian bulk moment hypothesis. No saturation estimate is asserted.

## Statement

Let \(V_a\) be a union of full lattice cubes of side \(a\), contained in a fixed bounded region \(V\subset\mathbb R^3\). Extend all kernels by zero to \(V\). Consider the native diagonal record of a zero-field pair ferromagnet, with hidden spins retained,

\[
X_{a,i}=\sqrt\alpha\,c\,a^{3/2-\Delta}\sigma_i,\qquad
Y_a=X_a+Z_a,\qquad K_a=\operatorname{Cov}(X_a),
\qquad R_a=I+K_a,
\tag{1}
\]

where \(Z_a\) has independent standard Gaussian coordinates and \(0<\alpha<\infty\) is held fixed. The same argument permits a fixed bounded nonnegative amplitude multiplier depending on the observed region.

Use the orthonormal cell basis \(a^{-3/2}\mathbf1_{Q_{a,i}}\). Assume the physical covariance kernel satisfies

\[
0\le k_a(x,y)\le C(|x-y|+a)^{-p},
\qquad p=2\Delta\in(1,2).
\tag{2}
\]

Then every fixed unmarked covariance-Wick tensor has uniformly negligible spatial \(L^2\) mass on a pair diagonal. If, in addition, the normalized bulk field has Gaussian moments on a smooth nonnegative envelope dominating \(V\), at every fixed order, then every fixed nonconstant covariance-Wick tensor tends strongly to zero in spatial \(L^2\). Consequently the actual record's likelihood relative to its complete covariance-matched Gaussian satisfies

\[
\left\|\frac{d\mathcal L(Y_a)}{dN(0,R_a)}-1\right\|_{L^r(N(0,R_a))}
\longrightarrow0
\quad\hbox{for some }r>1.
\tag{3}
\]

The exponent and constants may depend on the fixed region and strength. No estimate uniform as \(\alpha\to\infty\) is claimed.

For the hypothetical full Gaussian pure-power bulk branch, the required covariance envelope and Gaussian envelope moments are available through the already stated native covariance argument. Thus (3) applies to every fixed bounded three-dimensional slab patch throughout \(1/2<\Delta<1\). It does not require a plane trace construction.

## Exact geometric change

A matrix \(A\) now has step-kernel value \(a^{-3}A_{ij}\), a vector \(v\) has step value \(a^{-3/2}v_i\), and an \(N\)-tensor has step value \(a^{-3N/2}T_{i_1\ldots i_N}\). These are isometric identifications. Matrix products are kernel compositions against three-dimensional volume, including every repeated-site cell.

Schur's test gives \(\sup_a\|K_a\|<\infty\). For a fixed radius containing \(V-V\), set
\[
g(x)=C|x|^{-p}\mathbf1_{\{|x|\le R\}}.
\]
The cubic diagonal obeys
\[
\sup_{a,x}k_a^{(3)}(x,x)
\le\int_{\mathbb R^3\times\mathbb R^3}
g(u)g(v-u)g(v)\,du\,dv
\le\|g\|_{3/2}^3<\infty,
\tag{4}
\]
because \(p<2\). In particular \((K_a^3)_{ii}\le Ca^3\) and \(\sup_a\operatorname{tr}K_a^3<\infty\). These are exactly the operator and cubic budgets used by the dimension-independent [matched likelihood and output log-Sobolev theorem](matched-sobolev-audit.md).

Splitting the convolution into endpoint balls and their dyadic complement gives

\[
k_a^{(2)}(x,y)\le C\psi_p(|x-y|+a),
\qquad
\psi_p(r)=
\begin{cases}
1,&1<p<3/2,\\
1+\log^+(R/r),&p=3/2,\\
1+r^{3-2p},&3/2<p<2.
\end{cases}
\tag{5}
\]

At \(p=3/2\), each intermediate dyadic annulus contributes a bounded constant, producing the logarithm. Thus this endpoint is included rather than discarded.

Let \(F=K-\operatorname{Cov}(X\mid Y)\) and \(H=K^2R^{-1}\), in the notation of the companion proof. Its native estimate \(\mathbb E F_{ij}^2\le K_{ij}(K^2)_{ij}\) retains exactly the same physical-kernel form. For \(0<\varepsilon<1/2\), the squared pair-local Hilbert bounds are:

| Range | Expected squared pair norm of \(F^{\rm ker}\) | Squared pair norm of \(H^{\rm ker}\) |
| --- | --- | --- |
| \(1<p<3/2\) | \(C\varepsilon^{3-p}\) | \(C\varepsilon^3\) |
| \(p=3/2\) | \(C\varepsilon^{3/2}(1+\log(1/\varepsilon))\) | \(C\varepsilon^3(1+\log(1/\varepsilon))^2\) |
| \(3/2<p<2\) | \(C\varepsilon^{6-3p}\) | \(C\varepsilon^{9-4p}\) |

For the first column, integrate \(C r^{-p}\psi_p(r)\) against the radial volume \(r^2\,dr\). For the second, use the exact decomposition
\[
H=K^2-L,\qquad 0\preceq L=K^3R^{-1}\preceq K^3.
\]
Positive-matrix Cauchy–Schwarz and (4) give \(|L_{ij}|\le Ca^3\), so its physical kernel is bounded. Integrating \(C(\psi_p(r)^2+1)\) gives the displayed bounds. This does not assert \(H\le K^2\) entrywise. All powers are strictly positive for \(p<2\), and all bounds are uniform in the mesh, even when \(\varepsilon<a\).

## Score and coefficient transfer

Only the following normalizations and volume factors change in the already proved analytic argument.

* The physical score is \(\mathsf s(x,Y)=a^{-3/2}s_i(Y)\). The companion identities give \(\mathbb E s_i^2\le(K^3)_{ii}\) and \(\mathbb E|\nabla s_i|^2\le2(1+\|K\|)(K^3)_{ii}\). Equation (4) therefore bounds the physical score's variance and gradient energy uniformly. The same output log-Sobolev argument yields uniform spatial \(L^2\log L\) integrability.
* The bounded-amplitude part of the score outer product now has pair-local Hilbert norm at most \(C A^2\varepsilon^{3/2}\), because a three-dimensional ball has volume \(O(\varepsilon^3)\). The amplitude-tail estimate and the global score-norm moment bounds are unchanged. Hence the pair-local score outer product tends to zero in \(L^2\) under the true output law.
* The physical Hessian is still \(h[H-F+s\otimes s]\). Hölder transfers its pair-local \(L^2(P)\) smallness to \(L^r(Q)\) for \(1<r<2q/(q+1)\), where \(q>1\) is the matched likelihood exponent. Hilbert-valued Gaussian hypercontractivity then extracts each fixed Hermite coefficient.
* The coefficient of degree \(N-2\) of the physical Hessian still has \(R^{-1}\) on its first two indices and \(R^{-1/2}\) on the remaining indices. Undoing the latter factors costs a bounded operator norm. Recovering the first two factors uses \(R=I+K\), exactly as in (P20)–(P22) of the companion proof.

The last recovery step remains valid on volume: Young's inequality gives
\[
K:L^2(V)\longrightarrow L^4(V)
\quad\hbox{uniformly},
\]
because \(g\in L^{4/3}(\mathbb R^3)\) for \(p<9/4\). Hölder on the ball in the first coordinate consequently gives

\[
\|\mathbf1_{|x_1-x_2|\le\varepsilon}K_1A\|_2^2
\le C\varepsilon^{3/2}\|A\|_2^2.
\tag{6}
\]

Thus the correction norm is \(O(\varepsilon^{3/4})\); the same holds for \(K_2\), and the operator bound handles \(K_1K_2\). This proves the claimed pair-diagonal control for every fixed unwhitened tensor.

The normalized spin moment kernel and its Gaussian Wick pairing sum satisfy the same pointwise nonnegative-deficit inequality as on a plane. Gaussian positive-envelope moments make the deficit tend to zero in \(L^1(V^{2m})\). In the covariance-Wick expansion, matching factors use variables disjoint from each remaining moment deficit. Fubini and the integrability of the covariance envelope therefore give \(L^1\) convergence of each fixed tensor. Away from pair diagonals the raw Wick bound is uniform; near the diagonals use the just-proved estimate. This proves strong \(L^2\) convergence. The dimension-independent fixed-degree/OU bridge in [matched-reference.md](matched-reference.md) then proves (3). No analytic step of that bridge is replaced by a finite-degree truncation.

In particular, no Hilbert–Schmidt bound on \(K\) is used. At and above \(p=3/2\), its squared kernel need not be integrable, but its cubic trace, the physical Hessian estimates, and (6) still have the required bounds.

## Unchanged source and slab record

Let \(V\) be a fixed bounded slab patch, and let \(f\) be a real smooth compactly supported bulk test separated from \(V\). Retain
\[
U_a=c a^{3-\Delta}\sum_x f(ax)\sigma_x.
\]
Choose a fixed bounded bulk region \(B\) containing its support and disjoint from \(V\). Append the auxiliary diagonal record
\[
Y^B_{a,x}=c a^{3/2-\Delta}\sigma_x+Z^B_x,
\]
with independent noise. The combined record on \(V\cup B\) is still native diagonal and obeys the same three-dimensional bounds, with a fixed amplitude multiplier \(\sqrt\alpha\) on \(V\) and one on \(B\). Under the Gaussian branch, (3) applies to this combined experiment.

Write \(\delta_a\) for its \(L^1\) distance from the complete covariance-matched Gaussian. As in the [auxiliary-source proof](source-filtering-anchor.md#application-to-the-unchanged-source), the scalar
\[
T_a=\sum_x a^{3/2}f(ax)Y^B_{a,x}
=U_a+Z_{f,a}
\tag{7}
\]
has independent centered auxiliary noise. Its conditional mean given the original slab record is exactly \(\mathbb E[U_a\mid Y^V_a]\). The matched Gaussian regression is the actual full optimal linear predictor
\[
\ell_a(Y^V_a)=c_a^{\mathsf T}(I+K_a^V)^{-1}Y^V_a,
\qquad c_a=\operatorname{Cov}(U_a,X_a^V).
\]
The uniform fourth moments required by the dimension-independent regression stability lemma follow from the positive source envelope, bounded auxiliary noise variance, and the same output log-Sobolev bound. Therefore

\[
\boxed{\quad
\mathbb E|\mathbb E[U_a\mid Y^V_a]-\ell_a(Y^V_a)|^2
\le C_{f,V,B,\alpha}\delta_a^{1/2}\longrightarrow0
\quad(1/2<\Delta<1).
\quad}
\tag{8}
\]

The slab record is complete: (8) conditions on every microscopic Gaussian coordinate in its patch. Its precision is \(\alpha c^2 a^{3-2\Delta}\), and smooth statistics converge to the continuum record \(\sqrt\alpha\,\Phi|_V+W_V\). No restriction to a fixed finite set of statistics is made in (8).

Apply (8) to two unchanged reflected sources \(U_a^+,U_a^-\), using auxiliary regions outside the slab. Let
\[
C_{+-}=\operatorname{Cov}(\Phi(f_+),\Phi(f_-)),\qquad
u_\pm(z)=\int f_\pm(x)|x-z|^{-p}\,dx,
\]
and let \(K_V\) be the Riesz covariance operator on the slab patch, without the strength factor. The covariance asymptotic from the full Gaussian pure-power premise gives the exact linear-prediction limit. Operator-norm convergence is sufficient here: Schur bounds the diagonal strip by \(C\varepsilon^{3-p}\), and away from it the native off-diagonal covariance asymptotic applies. No Hilbert–Schmidt convergence is needed at \(p\ge3/2\). Cauchy–Schwarz and the two \(L^2\) conclusions in (8) consequently give

\[
\boxed{\quad
\mathbb E\operatorname{Cov}(U_a^+,U_a^-\mid Y^V_a)
\longrightarrow
C_{+-}-\alpha\langle u_+,(I+\alpha K_V)^{-1}u_-\rangle .
\quad}
\tag{9}
\]

This is convergence of the **averaged** conditional covariance, from the exact identity
\(\mathbb E\operatorname{Cov}(U_a^+,U_a^-\mid Y^V_a)
=\mathbb E[U_a^+U_a^-]-\mathbb E[m_a^+m_a^-]\).
No convergence norm for the random conditional covariance is asserted.

## Limit order and review

The subsequent [actual-observation occupation theorem](current-observation-occupation.md), with [independent review](current-observation-review.md), combines this likelihood result with random-current deletion estimates at \(p=3/2\). It also checks the auxiliary-record argument when source and observation overlap by combining repeated site observations through an orthogonal noise rotation. The resulting occupation resolvent and positive zero-slab-mass atom remain conditional on the Gaussian branch and supply no uniform microscopic screening estimate.

The mesh limit in (3), (8), and (9) is taken at each fixed bounded slab patch and fixed finite strength. The result supplies the actual Gaussian-record premise for a subsequent continuum slab calculation throughout \(1/2<\Delta<1\), including \(\Delta=3/4\). It neither interchanges that limit with increasing strength nor proves that microscopic signed pinning or a full microscopic slab is exhausted by such records.

For the exact critical model, the inherited [pure-power exponent obstruction](scale-conformal.md#provenance) already forces \(p\le3/2\); the same restriction is explicitly rechecked in that note's [lower-bound calculation](scale-conformal.md#what-the-native-estimate-actually-gives). Thus the new application covers the surviving endpoint \(p=3/2\) as well as the strict lower range. The general observation theorem's interval \(p<2\) does not assert that larger exponents can occur in the specified model.

The covariance-matched analytic proof and auxiliary-source stability lemma are inherited reviewed dependencies. The [independent bulk Hessian audit](bulk-hessian-review.md) passed the complete extension, including all three convolution regimes, the logarithmic endpoint, physical cell normalization, pair-local coefficient recovery, all-degree moment closure, unchanged-source transfer, and averaged cross covariance. The research lead also completed a full read. These checks establish the stated conditional fixed-patch, fixed-strength result; they do not establish the Gaussian hypothesis or a microscopic saturation estimate.
