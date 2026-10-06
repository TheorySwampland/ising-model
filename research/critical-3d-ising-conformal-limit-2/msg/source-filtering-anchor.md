# Full source prediction from a bulk auxiliary record

Date: 2026-10-06. Baseline: `58016a8`. The root entry and input were read in full earlier in this exploration; old units remain read only. This note supplies the original-source consequence of the companion [matched likelihood theorem](wick-hessian-control.md), rather than assuming spatial compactness of a marked posterior covariance. No commit is made.

## Result and dependency

Assume hypothetically that the original critical free Ising field, with normalization \(c a^{3-\Delta}\), has the full Gaussian pure-power joint moment limit, and put

\[
p=2\Delta\in(1,4/3).
\]

Let \(D\) be a fixed bounded plane patch, let \(f\) be a real smooth compactly supported bulk test at positive distance from the plane, and retain the original source

\[
U_a=c a^{3-\Delta}\sum_x f(ax)\sigma_x.
\tag{1}
\]

At every fixed finite plane strength \(\alpha>0\), observe the complete natural diagonal Gaussian record on \(D\):

\[
Y^P_{a,i}=\sqrt\alpha\,c a^{1-\Delta}\sigma_{(0,i)}+Z^P_i.
\tag{2}
\]

Then the companion theorem, applied to the mixed observation space verified below, gives

\[
\boxed{
\mathbb E\left|\mathbb E[U_a\mid Y^P_a]-\ell_a(Y^P_a)\right|^2
\longrightarrow0,}
\tag{3}
\]

where \(\ell_a\) is the optimal full linear predictor for the unchanged source and all plane coordinates. This conclusion does not require the criterion SC or a marked Hessian estimate. It holds at each fixed strength directly; no uniformity as \(\alpha\to\infty\) is asserted.

The substantive external dependency within this batch is the companion proof that the unmarked matched likelihood tends to one. Its hypotheses include Gaussian finite smooth-field moments and the stated covariance envelope, together with the native diagonal Ising observation structure. This note checks its mixed geometric hypotheses and proves the source transfer. It does not independently certify that companion theorem.

## Actual auxiliary experiment

Choose a fixed bounded three-dimensional region \(B\) containing \(\operatorname{supp}f\), still separated from the plane by a positive distance. Add a complete diagonal Gaussian observation on its bulk sites,

\[
Y^B_{a,x}=X^B_{a,x}+Z^B_x,
\qquad X^B_{a,x}=c a^{3/2-\Delta}\sigma_x.
\tag{4}
\]

Every noise coordinate in (2) and (4) is independent of the spin field and of all the other noise coordinates. The two observed site sets are disjoint for sufficiently small mesh. All hidden spins and all their original ferromagnetic couplings remain in the prior.

Thus the combined signal \(X_a=(X^P_a,X^B_a)\) is still \(A_a\sigma\) with \(A_a\) diagonal and nonnegative. Conditioning on the record adds only signed site fields. DSS, the output log-Sobolev estimate, and the matched cubic budget therefore apply exactly as in [the matched audit](matched-sobolev-audit.md). This construction does not observe \(U_a\) directly through a scalar Gaussian channel: that different likelihood would introduce the non-diagonal term \(-U_a^2/2\), for which the same ferromagnetic posterior argument would not be available.

Use the orthonormal cell bases \(a^{-1}\mathbf1_Q\) on the plane and \(a^{-3/2}\mathbf1_Q\) in the bulk. The observation space is

\[
\mathcal H=L^2(D,dz)\oplus L^2(B,dx).
\tag{5}
\]

Boundary cells may be embedded by zero extension into fixed slightly larger regions that retain the positive separation. The finite observation vector is a subspace of (5). Write

\[
K_a=\operatorname{Cov}(X_a),\quad R_a=I+K_a,
\quad P_a=\mathcal L(Y^P_a,Y^B_a),\quad Q_a=N(0,R_a).
\]

The matched likelihood conclusion used below is

\[
\delta_a:=\int\left|\frac{dP_a}{dQ_a}-1\right|dQ_a\longrightarrow0.
\tag{ML}
\]

The companion theorem gives stronger \(L^r\) convergence for some \(r>1\); only (ML) is needed for this transfer.

## Mixed geometric estimate

The hypothetical bulk covariance limit supplies the isotropic power envelope and the joint Gaussian plane trace moment limit by the native covariance and slab argument in [the source criterion](matched-tensor-control.md#consequence-under-the-gaussian-branch). Those implications retain their stated MMS and covariance-regularity inputs. In the cell bases above, the signal covariance step kernel is bounded by

\[
|k_a(z,w)|\le C(|z-w|+a)^{-p}
\tag{6}
\]

on each same-dimensional component. The plane factor is \(\alpha\), the bulk factor is one, and a cross kernel has factor \(\sqrt\alpha\). All cross kernels are uniformly bounded because \(\operatorname{dist}(B,D)>0\). Constants may depend on the fixed \(\alpha,D,B\).

The row integrals are uniformly bounded, hence so is \(\|K_a\|\). Composition with respect to the sum of plane and bulk measure gives

\[
|(k_a^{(2)})(z,w)|\le
\begin{cases}
C\bigl(1+(|z-w|+a)^{2-2p}\bigr),&z,w\in D,\\
C,&z,w\in B,\\
C,&z\in D,\ w\in B\text{ or conversely}.
\end{cases}
\tag{7}
\]

The first bound is the plane Riesz convolution estimate for \(p>1\). The bulk self-convolution is bounded because \(2p<3\), and any cross term is bounded by separation and the row integral estimate.

The physical diagonal of the third composition is uniformly bounded:

\[
\sup_{a,z}(k_a^{(3)})(z,z)<\infty.
\tag{8}
\]

For three plane factors, dominate by the triple convolution of \(g_2(x)=C|x|^{-p}\mathbf1_{|x|\le R}\). Young's inequality gives \(\|g_2*g_2*g_2\|_\infty\le\|g_2\|_{3/2}^3<\infty\) because \(p<4/3\). For three bulk factors the same argument uses \(g_3\in L^{3/2}(\mathbb R^3)\), which only requires \(p<2\). Every mixed triangle has two separated cross factors, and its remaining singular factor is integrable. In particular, \(\sup_a\operatorname{tr}K_a^3<\infty\).

For clarity about the unequal cell dimensions, let \(\mu_i=a^2\) on a plane cell and \(\mu_i=a^3\) on a bulk cell. A matrix \(A\) has physical kernel \(A_{ij}/\sqrt{\mu_i\mu_j}\), the physical score field is \(s_i/\sqrt{\mu_i}\), and (8) says \((K_a^3)_{ii}\le C\mu_i\). The companion's score variance, gradient-energy, and entropy estimates therefore have the same uniform normalization on both components. Matrix composition is still exactly kernel integration against the mixed measure.

These estimates also check the pair-local input in the companion Hessian proof. If \(F_a=K_a-\operatorname{Cov}(X_a\mid Y_a)\), its exact native bound in physical kernel coordinates is

\[
\mathbb E|F_a(z,w)|^2
\le k_a(z,w)k_a^{(2)}(z,w).
\tag{9}
\]

For a collision cutoff \(|z-w|<\varepsilon\), the plane-plane integral is \(O(\varepsilon^{4-3p})\), uniformly as \(a\downarrow0\); the bulk-bulk integral is \(O(\varepsilon^{3-p})\). Cross pairs have no collision for sufficiently small \(\varepsilon\). All powers are positive in the stated range.

Finally, writing \(\nu\) for the sum of plane and bulk measure on the disjoint union \(D\sqcup B\), the operator \(K_a:L^2(\nu)\to L^4(\nu)\) is uniformly bounded. Young's inequality uses \(g_2\in L^{4/3}\), valid for \(p<3/2\), and \(g_3\in L^{4/3}\), valid for \(p<9/4\); the bounded cross kernels cause no difficulty. Balls in the mixed measure have measure at most \(C\varepsilon^2\) for \(\varepsilon<1\). These are exactly the smoothing and local-volume bounds needed to restore the two \(R_a\) derivative factors in the Hessian coefficient argument. The mixed observation introduces no worse ultraviolet exponent than the plane.

Every fixed family of combined smooth signal smears has the Gaussian joint moment limit: bulk smears use the hypothesis, and plane smears use the joint trace construction already cited. Positive-envelope Wick bounds extend this to the bounded region cutoffs used in the companion proof. Consequently that theorem applies to the combined **diagonal** experiment and supplies (ML).

## A regression stability bound

Here is the dimension-free transfer needed after (ML). Let \(P,Q\) be any two joint laws of \((T,Y)\), and suppose \(\ell(Y)=\mathbb E_Q[T\mid Y]\). Put \(Z=T-\ell(Y)\), assume

\[
\mathbb E_P Z^4+\mathbb E_Q Z^4\le C_4,
\qquad \delta=\|P-Q\|_{L^1}\le1,
\]

and set \(g(Y)=\mathbb E_P[Z\mid Y]\). Then

\[
\boxed{\mathbb E_Pg(Y)^2\le C(C_4)\,\delta^{1/2}.}
\tag{10}
\]

To prove this, let \(g_L\) be \(g\) clipped to \([-L,L]\). Since \(\mathbb E_Q[Zg_L(Y)]=0\), Hölder with the measure \(|P-Q|\le P+Q\) gives

\[
\left|\mathbb E_P[Zg_L(Y)]\right|
\le L\int|Z|\,d|P-Q|
\le C_4^{1/4}L\delta^{3/4}.
\]

Posterior Jensen gives \(\mathbb E_Pg^4\le C_4\), so

\[
\mathbb E_Pg^2
\le\mathbb E_P[gg_L]+\frac{\mathbb E_Pg^4}{L^2}
\le C_4^{1/4}L\delta^{3/4}+C_4L^{-2}.
\]

Choosing \(L=\delta^{-1/4}\) proves (10). The case \(\delta=0\) follows directly. No density lower bound and no posterior moment assumption under the other law are needed.

## Application to the unchanged source

From the auxiliary bulk output form the scalar

\[
T_a=\sum_x a^{3/2}f(ax)Y^B_{a,x}
=U_a+Z_{f,a},
\qquad
\operatorname{Var}(Z_{f,a})=a^3\sum_x f(ax)^2.
\tag{11}
\]

The noise \(Z_{f,a}\) is independent of the original spin field and of the entire plane record. Hence the exact tower identity is

\[
\mathbb E_{P_a}[T_a\mid Y^P_a]
=\mathbb E[U_a\mid Y^P_a].
\tag{12}
\]

Let \(K^P_a=\operatorname{Cov}(X^P_a)\) and \(c^P_a=\operatorname{Cov}(U_a,X^P_a)\). Under the full matched Gaussian reference, \((T_a,Y^P_a)\) is centered jointly Gaussian and has the same covariance as under the actual law. Therefore

\[
\mathbb E_{Q_a}[T_a\mid Y^P_a]
=(c^P_a)^\mathsf T(I+K^P_a)^{-1}Y^P_a
=\ell_a(Y^P_a).
\tag{13}
\]

This is also the actual optimal full linear predictor for \(U_a\); the independent auxiliary noise changes no cross covariance with the plane. Marginalization cannot increase the \(L^1\) distance in (ML), so (10) applies to \((T_a,Y^P_a)\).

The fourth-moment hypotheses are uniform. The positive-envelope Ising Wick bound gives bounded \(\mathbb E U_a^4\), and the Gaussian noise in (11) has bounded variance. For \(v_a=(I+K^P_a)^{-1}c^P_a\),

\[
\|v_a\|^2\le(c^P_a)^\mathsf T(I+K^P_a)^{-1}c^P_a
\le\operatorname{Var}(U_a).
\]

The native output log-Sobolev constant is uniformly bounded by \(e^{\sup_a\|K_a\|}\). Its concentration bound for the centered linear function \(v_a^\mathsf T Y^P_a\) gives a uniform fourth moment. Under \(Q_a\), the residual \(T_a-\ell_a\) is Gaussian with uniformly bounded variance. Thus (10) yields the quantitative estimate

\[
\mathbb E\left|\mathbb E[U_a\mid Y^P_a]-\ell_a(Y^P_a)\right|^2
\le C_{f,D,B,\alpha}\,\delta_a^{1/2}\longrightarrow0.
\tag{14}
\]

Finite free-box approximations justify all identities with hidden spins before passage to the critical infinite-volume marginal, as in the matched audit; the limit is taken at each fixed finite observation set. The Gaussian auxiliary record never replaces that original marginal.

The exact linear explained variance has the already established limit

\[
\alpha\langle u,(I+\alpha K_D)^{-1}u\rangle,
\qquad u(z)=\int f(x)|x-(0,z)|^{-p}\,dx,
\tag{15}
\]

where \(K_D\) is the plane Riesz covariance operator. Orthogonality and (14) give the same limit for the full nonlinear explained variance. This finishes the fixed-patch, fixed-strength source posterior step under the hypothetical Gaussian branch in the range \(p<4/3\).

## Conditional trace residual

The theorem now discharges the fixed-strength posterior premise left open in [the boundary-information saturation calculation](boundary-information.md#the-additional-saturation-gap), within \(1<p<4/3\). Retain that note's reflected sources and its diagonal sequence of symmetric finite free boxes. Let \(M_a\) be the conditional mean of the positive-side source given the entire microscopic separating plane, and let \(Y_{a,R,\alpha}\) observe its patch \(D_R\). The exact locality identity there is

\[
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})
=C_a-\mathbb E\bigl(\mathbb E[U_a\mid Y_{a,R,\alpha}]\bigr)^2,
\]

where \(C_a\) is the reflected source covariance. One common outer-box sequence works for every fixed \(R,\alpha\): choose \(R(a)\to\infty\), and take a symmetric free box whose marginal on both source supports and the plane patch \(D_{R(a)}\) is within total variation \(\eta_a\) of the infinite-free marginal, with \(\eta_a(1+\|U_a\|_\infty^2)\to0\). Adding the Gaussian channel contracts total variation uniformly in its strength, while the variational formula for explained variance may restrict predictors to \(|g|\le\|U_a\|_\infty\); both explained variance and reflected covariance therefore differ by at most \(C\|U_a\|_\infty^2\eta_a\), uniformly for \(R\le R(a)\). The hypothetical joint moment limit and (14) consequently imply, at each fixed \(R,\alpha\),

\[
\boxed{
\lim_{a\downarrow0}\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})
=C_{\mathrm{ref}}-q_{R,\alpha}.}
\tag{16}
\]

For the product test \(f(t,z)=\eta(t)g(z)\), with nonzero \(\eta\ge0\) smooth and supported at positive distance from the plane and nonzero real smooth compactly supported \(g\), the Gaussian trace calculation in that note gives

\[
C_{\mathrm{ref}}-
\|\mathbb E[\Phi(f)\mid\mathcal T]\|_2^2=r_f>0,
\]

where \(\mathcal T\) is the full continuum plane trace sigma-field. Strictness follows there from the nondegenerate positive Laplace spectral mixture in the normal direction. Monotone Gaussian projection as \(R,\alpha\to\infty\), in either iterated order, consequently yields the now conditional native identity

\[
\boxed{
\inf_{R,\alpha}\lim_{a\downarrow0}
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})=r_f>0.}
\tag{17}
\]

This is not a contradiction by itself. A separately proved uniform microscopic saturation estimate making the left side zero would still be needed to exclude the Gaussian branch. Recovery of every microscopic plane spin at fixed mesh, followed by increasing strength, does not supply that order of limits. No infinite-half-space conditional-independence assertion is added to the finite-box construction.

## Scope and review

The dimension-independent auxiliary-source argument here also applies to the [later bulk-Hessian theorem](bulk-hessian-control.md). Its separately reviewed geometric estimates yield unchanged-source prediction for fixed volume slab records throughout \(1/2<\Delta<1\). The [Gaussian slab calculation](gaussian-locality-transfer.md) identifies a positive limiting averaged cross covariance in that full interval. Neither extension enlarges the plane exponent range of the theorem above.

The Gaussian branch remains hypothetical. Neither the target critical limit nor its Gaussianity is being established here. The separate uniform microscopic boundary-saturation estimate, including the large-strength and growing-patch limits needed by that route, remains unresolved. This result supplies no same-realization source profile modulus SC; it avoids that sufficient criterion by using the complete unmarked joint experiment.

The companion likelihood theorem has passed its separate full proof reviews. This mixed-record/source transfer and the conditional trace residual passed [fresh independent review](source-filtering-review.md), including the common finite-box sequence, every cell normalization, and the unchanged source. No commit is made.
