# Zero-field covariance inversion: a small-marginal boundary

**Independent analytic note, v1, 2026-10-09.** Author: foundation_audit. This note does not establish inverse-M for arbitrary zero-field ferromagnetic Ising graphs or for arbitrary finite marginals of the infinite critical cubic law. It also supplies no counterexample to either statement. It records a restricted exact fact and the precise obstruction to extending its proof. These elementary implications are not claimed to be new relative to the literature.

## 1. Laws and the question

For a finite graph \(G=(V,E)\), finite couplings \(J_e>0\) on its present edges, and no external fields, let
\[
\mu(\sigma)=Z^{-1}\exp\!\left(\sum_{\{i,j\}\in E}J_{ij}\sigma_i\sigma_j\right),
\qquad \sigma\in\{-1,1\}^V.                                      \tag{IM1}
\]
Absent edges have coupling zero. The boundary is free. The full law is strictly positive and invariant under simultaneous spin flip. Its finite marginals retain both properties and are MTP2. For a distinct-site finite marginal \(A\), write
\[
C_A=(\mathbb E\sigma_i\sigma_j)_{i,j\in A}.
\]
It is positive definite. The inverse-M question is whether
\[
(C_A^{-1})_{ij}\leq0\quad(i\ne j).                                \tag{IM2}
\]
This is an entrywise sign assertion about linear partial covariance. It is not the assertion that the original Ising conditional interaction parameters are nonnegative, and it is not a statement about the signs of the entries of \(C_A^{-1}c\) for an arbitrary nonnegative vector \(c\).

The same question can be posed for a fixed finite marginal of the spin-flip invariant free infinite nearest-neighbor cubic Ising state, including \(\beta_c\). Such a marginal is not automatically a finite pairwise Ising law on its retained sites. The argument below uses its actual marginal, rather than replacing it by an induced free subgraph.

## 2. The exact Schur identity

Let a centered finite random vector be written \((X,Y,Z)\), with positive definite covariance. Let \(P_Z\) be orthogonal projection onto the linear span of the coordinates of \(Z\), and put
\[
f(Z)=\mathbb E[X\mid Z],\quad g(Z)=\mathbb E[Y\mid Z],\quad
f_\perp=f-P_ZX,\quad g_\perp=g-P_ZY.
\]
Here \(P_ZX=P_Zf\), and similarly for \(Y\). Orthogonality of the conditional noise to all functions of \(Z\) gives
\[
\mathbb E[(X-P_ZX)(Y-P_ZY)]
=\mathbb E\operatorname{Cov}(X,Y\mid Z)
 +\mathbb E[f_\perp g_\perp].                                    \tag{IM3}
\]
This follows by inserting \(X=f+(X-f)\) and \(Y=g+(Y-g)\); the two cross terms vanish by conditioning on \(Z\). The left side is the off-diagonal entry \(s_{12}\) of the \(2\times2\) Schur complement \(S\) of \(\operatorname{Cov}(Z)\). The corresponding entry of the precision matrix is
\[
(\operatorname{Cov}(X,Y,Z)^{-1})_{XY}
 =-\frac{s_{12}}{\det S}.                                       \tag{IM4}
\]
The determinant is positive. MTP2 gives nonnegative conditional covariance in the first term of (IM3). It does not, merely by stating FKG, give a sign for the second term: the functions \(f_\perp,g_\perp\) need not be increasing after linear subtraction.

## 3. At most four spins

**Proposition.** Every strictly positive spin-flip invariant MTP2 law on at most four binary spins has an inverse-M covariance matrix.

Fix any pair \(X,Y\), and let \(Z\) consist of the other spins. There are at most two of them. Spin-flip invariance implies \(f(-z)=-f(z)\) and \(g(-z)=-g(z)\). With no conditioning spins these conditional means are zero. With one spin, an odd function is a scalar multiple of that spin. With two spins, every odd function on \(\{-1,1\}^2\) is of the form
\[
f(z_1,z_2)=a z_1+b z_2.                                         \tag{IM5}
\]
For example, its values at \((1,1)\) and \((1,-1)\) determine \(a,b\), and oddness determines the other two values. Thus both conditional means belong to the linear conditioning span. Consequently \(f_\perp=g_\perp=0\), and (IM3) reduces to the average conditional covariance, which is nonnegative. Equation (IM4) proves the claim for every pair. No pairwise-factorization assumption about the marginal was needed.

The proposition applies to every marginal with at most four distinct sites of (IM1). It also applies to every such marginal of the free infinite cubic state at any finite inverse temperature for which that state is defined. Indeed finite-volume ferromagnetic laws are MTP2; marginalization preserves MTP2, and each binary lattice inequality passes to a finite-dimensional limit. Free spin-flip symmetry passes to the same limit. Strict positivity follows from finite energy: in the cubic model,
\[
\mathbb P(\sigma_i=+1\mid \sigma_{j},\,j\ne i)
\in[\eta_\beta,1-\eta_\beta],\qquad
\eta_\beta=(1+\exp(12\beta))^{-1}>0.                              \tag{IM6}
\]
Iterated conditioning gives strictly positive probability to each prescribed finite configuration. Full support implies positive definiteness: a nonzero linear spin combination cannot vanish on every sign configuration. This argument needs no two-point scaling exponent or deficit-collapse assumption.

There is no assertion here that four is the largest dimension for which a true theorem holds. Four is the maximal marginal dimension covered by the automatic two-conditioning-spin argument just given.

## 4. A restricted actual linear-prediction consequence

A symmetric positive definite inverse-M covariance remains inverse-M after adding a nonnegative diagonal matrix. It suffices to add \(d e_k e_k^\top\), \(d\geq0\). If \(P=C^{-1}\), Sherman–Morrison gives
\[
(C+d e_ke_k^\top)^{-1}
=P-\frac{d}{1+dP_{kk}}P_{\cdot k}P_{k\cdot}.                    \tag{IM7}
\]
For an off-diagonal entry not incident to \(k\), the subtracted product is nonnegative. For an entry incident to \(k\), the result is \(P_{ik}/(1+dP_{kk})\leq0\). Iteration proves the claim; positive diagonal rescaling also preserves the sign property.

Let \(I\) contain at most three sites of one of the actual zero-field laws above, and observe
\[
Y_i=a_i\sigma_i+N_i,\quad i\in I,                                \tag{IM8}
\]
where \(a_i>0\), the \(N_i\) are independent centered Gaussians independent of the spins, and their variances are positive. Any isolated zero-rate observation can be omitted and has coefficient zero. For any spin \(\sigma_x\) with \(x\notin I\), the joint covariance of \((\sigma_x,(Y_i/a_i)_{i\in I})\) is \(C_{\{x\}\cup I}\) plus a nonnegative diagonal matrix. By the proposition and (IM7), its precision is inverse-M. The least-squares coefficients for predicting \(\sigma_x\) from the \(Y_i\) are therefore nonnegative, by the block inverse identity
\[
\beta_i=-P_{xi}/P_{xx}                                           \tag{IM9}
\]
in normalized observation coordinates, followed by positive rescaling.

If \(x\in I\), let \(D\) be the normalized noise diagonal and \(Q=(C_I+D)^{-1}\). The normalized coefficient vector is
\[
Q C_Ie_x=e_x-D_{xx}Qe_x.                                        \tag{IM10}
\]
Its off-\(x\) entries are nonnegative. Its \(x\) entry is nonnegative as well: first add every other noise diagonal to \(C_I\), then (IM7) shows \(D_{xx}Q_{xx}<1\) when \(D_{xx}>0\); at \(D_{xx}=0\) the entry is one.

Finally, for an absolutely summable nonnegative source \(w\), \(X_w=\sum_xw_x\sigma_x\), the coefficient vector for predicting \(X_w\) is the sum of the preceding coefficient vectors with weights \(w_x\), so it is nonnegative. The exchange with covariance is justified by absolute summability and bounded spins. Thus the original complete Gaussian source is allowed in this restricted observation class. This is a finite-observer assertion; it does not approach a near-complete growing spatial window.

This argument is about actual least-squares covariances. It does not replace the Ising posterior by a Gaussian posterior, change the target, exchange a physical spin with an experimental label, or prove positivity of arbitrary-window coefficients. No uniform signed moment-generating-function inequality or full-target all-strength UI conclusion is claimed.

## 5. What remains for general dimension

When three spins remain in the conditioning vector, an odd function may have a cubic part:
\[
f(Z)=a^\top Z+c\,Z_1Z_2Z_3.
\]
If both conditional means have this form, their residual contribution in (IM3) is
\[
c_f c_g\,\big\|Z_1Z_2Z_3-P_Z(Z_1Z_2Z_3)\big\|_2^2.              \tag{IM11}
\]
This is an identity, not a negative example. Without a sign theorem for the two coefficients, the two-spin conditioning proof has stopped. In higher dimension the residual contribution is a bilinear form in several odd nonlinear features and their actual Gram matrix. Neither substituting a Gaussian precision identity nor replacing these features by an independent-spin reference proves its sign.

For a nonadjacent pair in a finite pairwise Ising graph, the first term in (IM3) vanishes after conditioning on all the other spins. Thus the remaining sign is exactly the sign of the nonlinear conditional-mean residual inner product. This observation identifies a possible analytic route; it is not itself a counterexample. The informal small-graph exploration in this task found no verified negative example and produced no general theorem. No numerical enumeration or mathematical code was run.

The question still unpaid for the research unit is (IM2) on arbitrary finite marginals of the infinite critical cubic state, or the weaker positivity of the particular original-source Gaussian OLS coefficients that would be needed for the larger-window posterior arguments. Proving the former would be sufficient for the latter by the same noise and block-inverse argument, but the small-marginal proof does not pay it. A finite-graph counterexample, were one later produced, would not by itself settle the cubic critical statement.

## 6. Literature and contribution boundary

The frozen independent source-preparation predates the analytic work above. Its primary intake includes Fallat et al., *Total positivity in Markov structures* (2017), Proposition 3.4 and sections 4.1–4.2, and selected Wermuth–Marchetti hollow-tree passages. The former supplies the marginal/conditional closure and distinguishes the Gaussian inverse-M characterization. The latter is a close ancestor for linear conditional means under small separators. This note assigns those mechanisms to the existing literature and makes no priority claim for (IM3)–(IM5).

After preparation, the author located Lauritzen–Uhler–Zwiernik arXiv:1905.00516v1, section 5.2 / Proposition 5.3, and read its entire displayed cycle argument. It proves the zero-field cycle case using linear conditional means. Its introductory sentence about failure for general MTP2 Ising is not accompanied there by the zero-field ferromagnetic construction required here. The inspected v3 section 5.3 does not contain that cycle paragraph. Neither this version difference nor the search's failure to locate a general theorem is evidence that a zero-field counterexample exists or that an infinite-cubic theorem does not exist.

Root supplied the research question only. All analytic work recorded here was performed before reading any candidate, example or proof from the other independent source branch. Root received a formula-level report of the at-most-four marginal proposition and then asked to seal the current boundary. A subsequent root announcement of a forthcoming independent candidate is only scheduling information; that candidate has not been opened. This package is an author note, not an independent review of itself or of an ancestor. No original Ising scaling-limit claim is resolved.

