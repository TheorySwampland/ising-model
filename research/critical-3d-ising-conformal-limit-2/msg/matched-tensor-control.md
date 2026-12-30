# Spatial control of the original source posterior

Date: 2026-10-06. Baseline inspected: `aa4b5d81f1a492f187cbe9f315c20b46a1846d06`. The root entry and input were already read in full. Old units remain read only. This follow-up seeks one general mechanism, rather than another isolated Hermite degree. No all-degree Ising estimate is proved.

## Outcome

There is a direct original-source criterion that avoids the complete Hermite hierarchy. At sufficiently small fixed natural plane strength, conditional strong log-concavity turns spatial compactness of the **random posterior covariance profile** into full posterior linear sufficiency. Under a hypothetical Gaussian pure-power bulk limit with \(1/2<\Delta<1\), every fixed finite collection of smooth plane observations has the required Gaussian posterior limit. The remaining hypothesis is one uniform spatial translation modulus for that random profile. This direct criterion uses no Schatten-three bound, so it extends beyond the covariance-matched route's range \(\Delta<2/3\).

The actual Ising estimates give its bounded deterministic envelope but do not give its translation modulus. Small microscopic fields and small single-spin posterior means do not repair this gap after the surface normalization. The obstruction in the earlier spectral approach is exact: the cubic Fisher bound is an entrywise comparison tested against a nonnegative matrix; projecting onto high spatial modes inserts a signed matrix and invalidates that comparison.

This is a general sufficient mechanism and a precisely identified missing estimate. It is not a proof that the missing estimate fails for the specified model. The separate microscopic boundary-saturation requirement remains untouched.

The subsequent [covariance-kernel example](posterior-kernel-compactness.md) strengthens the warning about operator shortcuts: compact covariance, the available positivity/MMSE bounds, and Gaussian finite-field moments still admit a noncompact source-covariance profile in a different observation experiment. The actual independent-Gaussian-channel structure is therefore essential to any proof along those lines. This example does not refute the criterion or its Ising hypothesis.

The newer [matched-Hessian theorem](wick-hessian-control.md) and [auxiliary bulk-record theorem](source-filtering-anchor.md) now prove the original-source prediction conclusion under the Gaussian branch for \(1/2<\Delta<2/3\), at every fixed strength, without assuming (SC). The modulus in this note is still unproved. Its sufficient small-strength criterion remains available in the wider range \(\Delta<1\), while uniform microscopic boundary saturation remains separate in every range.

## Finite conditional Poincaré estimate

Use the actual finite marginal of the infinite critical free state, with any hidden spins retained. Let

\[
X=A\sigma_I,\quad Y=X+Z,\quad K=\mathbb E XX^{\mathsf T},
\quad \kappa=\|K\|<1,
\qquad m(Y)=\mathbb E[U\mid Y],
\]

where \(A\) is diagonal and nonnegative and \(U\) is the unchanged centered bulk source. The observation posterior only adds signed site fields. DSS and association therefore give

\[
0\preceq D(Y):=\operatorname{Cov}(X\mid Y)\preceq\kappa I,
\qquad \nabla m(Y)=\operatorname{Cov}(U,X\mid Y).
\tag{1}
\]

These are the native inputs already used in the [matched audit at the baseline](https://github.com/TheorySwampland/ising-model/blob/aa4b5d81f1a492f187cbe9f315c20b46a1846d06/research/critical-3d-ising-conformal-limit-2/msg/matched-sobolev-audit.md). In particular, (1) does not assert the generally false matrix inequality \(D(Y)\preceq K\).

Let \(P\) be any orthogonal projection onto finitely many observation directions. The output density satisfies

\[
\nabla^2\log p_Y(y)=-I+D(y)\preceq-(1-\kappa)I.
\]

Restriction to any affine fiber \(Py=v\) preserves this bound. The elementary strongly log-concave Poincaré inequality on that fiber, applied to \(m\), gives

\[
\boxed{
\mathbb E|\mathbb E[U\mid Y]-\mathbb E[U\mid PY]|^2
\le\frac{1}{1-\kappa}
\mathbb E\|(I-P)\operatorname{Cov}(U,X\mid Y)\|^2.}
\tag{2}
\]

The conditional mean on the fiber is \(\mathbb E[U\mid PY]\) by the tower property. No Gibbs property after conditioning on \(PY\) is required: the strong log-concavity follows directly from the full output density before taking the restriction. Gaussian tails and bounded finite-spin targets justify the approximation of \(m\) by smooth truncated functions.

Thus (2) is valid for signed projections, even though a projected DSS entrywise argument would fail. The condition \(\kappa<1\) is substantive. Global output log-Sobolev control alone does not supply the corresponding conditional inequality at arbitrary strength.

## A single spatial hypothesis

Fix a plane square \(D\), a compact bulk test separated from it, and natural precision

\[
s_a=\alpha c^2a^{2-2\Delta},\qquad
U_a=c a^{3-\Delta}\sum_x f(ax)\sigma_x.
\]

Use plane cells \(Q_{a,i}\) of area \(a^2\). Identifying observation vectors with step functions through the orthonormal basis \(a^{-1}\mathbf1_{Q_{a,i}}\), the gradient in (2) becomes

\[
V_a(z,Y)=\sqrt\alpha c a^{-\Delta}
\operatorname{Cov}(U_a,\sigma_i\mid Y),
\qquad z\in Q_{a,i}.
\tag{3}
\]

Extend it by zero outside the observed patch. The deterministic covariance upper bound and source separation imply

\[
|V_a(z,Y)|\le C_{f,D,\alpha}
\tag{4}
\]

uniformly in the true output. For nonnegative \(f\), the profile is also nonnegative. This is an envelope, not an equicontinuity statement.

The additional hypothesis needed by this route is

\[
\boxed{
\lim_{h\downarrow0}\limsup_{a\downarrow0}
\sup_{|v|\le h}\mathbb E\int_{\mathbb R^2}
|V_a(z+v,Y)-V_a(z,Y)|^2\,dz=0.}
\tag{SC}
\]

It is an averaged spatial translation modulus of the actual random-field posterior covariance. Together with (4) and fixed compact support, the elementary Fréchet–Kolmogorov argument gives deterministic finite-dimensional spatial projections \(P_m\) with

\[
\lim_{m\to\infty}\limsup_{a\downarrow0}
\mathbb E\|(I-P_m)V_a\|_2^2=0.
\tag{5}
\]

One explicit proof replaces \(V_a\) by its averages on a fixed macroscopic square partition. Jensen bounds the mean squared averaging error by a constant times the supremum in (SC), with shifts bounded by the square diameter. Smooth approximations to that partition preserve the bound by (4). Take cumulative spans and append a countable dense family of smooth functions in \(L^2(D)\), so the projections \(P_m\) are nested with dense union. Projection onto the enlarged span only decreases the error. Their lattice cell approximations give the corresponding finite observation projections in (2); their Gram matrices converge to the continuum Gram matrix. The zero-extension boundary strip costs only its area by (4).

Under the power envelope, \(\|K_a\|\le C_D\alpha\). Choose a fixed \(\alpha>0\) with \(\sup_a\|K_a\|\le\kappa_0<1\). Equations (2) and (5) then show that the complete posterior mean is uniformly approximable by finitely many smooth macroscopic output statistics. This controls all polynomial degrees and all microscopic output coordinates at once.

## Consequence under the Gaussian branch

Assume hypothetically the full pure-power bulk field converges with all moments to the Gaussian Riesz field of covariance \(|x-y|^{-2\Delta}\). Its second moments imply the uniform isotropic two-point asymptotic using MMS and the inherited additive gradient bound recorded in [the covariance note](scale-conformal.md#axial-regular-variation-determines-the-covariance). Indeed, a fixed nonnegative bulk bump whose support has sufficiently small diameter gives \(q(n)\le Cn^{-2\Delta}\): MMS bounds each covariance within the scaled support below by a constant-scale axial value, and the normalized bump variance is bounded. The gradient bound then makes the piecewise linear interpolations of \(c^2a^{-2\Delta}G(\lfloor x/a\rfloor)\) locally equibounded and equi-Lipschitz off the origin; their difference from the step kernels vanishes locally uniformly. The assumed bilinear covariance limits for disjoint bulk tests identify every locally uniform subsequential limit as \(|x|^{-2\Delta}\). Thus the full directional asymptotic follows without importing a radiality statement for arbitrary tangent fields. These native regularity inputs are essential here; abstract bulk weak convergence alone would not justify restriction to a plane.

Its smooth plane trace and its joint law with the separated bulk source are then obtained by approximation in \(L^2\) when \(\Delta<1\). On the lattice, the plane/plane and plane/slab covariances converge by that isotropic two-point asymptotic and the integrable surface singularity \(|z-w|^{-2\Delta}\). A normal slab mollification of fixed width therefore approximates the plane trace in the order \(a\downarrow0\), then slab width down to zero. The positive-envelope Ising Wick bounds supply uniform higher moments, so this yields the joint Gaussian law and moment limit for every finite family of smooth trace smears.

For each fixed \(P_m\), adding its independent Gaussian observation noise gives

\[
\mathbb E\big(\mathbb E[U_a\mid P_mY_a]\big)^2
\longrightarrow q_m,
\tag{6}
\]

where \(q_m\) is the Gaussian linear explained variance for those same smooth observations. For completeness, write the finite signal as \(S_a\) and its Gaussian-noise density as \(\varphi\). Then \(p_a(y)=\mathbb E\varphi(y-S_a)\) and \(n_a(y)=\mathbb E[U_a\varphi(y-S_a)]\) converge locally uniformly, and the limit density is positive. Posterior Jensen gives the uniform tail bound

\[
\int_{|y|>R}\frac{n_a(y)^2}{p_a(y)}\,dy
\le (\mathbb E U_a^4)^{1/2}
\mathbb P(|S_a+Z|>R)^{1/2}\longrightarrow0
\]

as \(R\to\infty\), using bounded source fourth moments and bounded finite-signal second moments. This proves convergence of the squared posterior mean, rather than inferring it solely from weak convergence of the input.

Taking \(m\to\infty\) gives the Gaussian full-patch value

\[
q_\alpha=\alpha\langle u,(I+\alpha K_D)^{-1}u\rangle,
\qquad
u(z)=\int f(x)|x-(0,z)|^{-2\Delta}\,dx.
\tag{7}
\]

Equation (2) makes the difference between the left side of (6) and full explained variance vanish uniformly in the subsequent \(m\)-limit. Hence (SC) proves convergence of the full nonlinear explained variance to (7). The exact full optimal linear predictor already has explained variance tending to (7), by the covariance-operator convergence in [the boundary note](boundary-information.md). Orthogonality of conditional expectation and linear projection therefore yields

\[
\mathbb E|\mathbb E[U_a\mid Y_a]-\ell_a(Y_a)|^2\longrightarrow0.
\tag{8}
\]

This theorem needs no matched likelihood convergence and no individual Hermite-tensor estimate. The conditional Poincaré argument itself is restricted to the small fixed strength chosen above. The subsequent [source-strength continuation theorem](source-strength-continuation.md) now supplies a different continuation: under the matched Sobolev budgets, source convergence on an open small-strength interval propagates to every fixed finite strength without a likelihood anchor. Its present plane application requires \(\Delta<2/3\), whereas the small-strength result here covers \(\Delta<1\). It still requires the spatial modulus on an interval and supplies no uniform microscopic saturation.

## Why small microscopic fields do not prove the hypothesis

The actual posterior fields are \(h_i=\sqrt{s_a}Y_i=s_a\sigma_i+\sqrt{s_a}Z_i\). A Gaussian union bound over \(O(a^{-2})\) sites gives \(\max_i|h_i|\to0\) in probability. Nevertheless their quadratic total is of order \(|I_a|s_a\asymp a^{-2\Delta}\), which diverges. Replacing the inhomogeneous posterior by the zero-field state using only the maximum field size would require an additional uniform response estimate; the tilt remains macroscopic.

There is a stronger native single-spin estimate. Brownian filtering and DSS give

\[
\mathbb E\big(\mathbb E[\sigma_i\mid Y]\big)^2
\le s_a\sum_{j\in I_a}G(i,j)^2\le C s_a\to0,
\tag{9}
\]

because the plane square sum is finite for \(2\Delta>1\). This still does not control (3). For nonnegative \(f\), put \(d_i=\operatorname{Cov}(U_a,\sigma_i)\), \(C_i(Y)=\operatorname{Cov}(U_a,\sigma_i\mid Y)\), and \(m_i=\mathbb E[\sigma_i\mid Y]\). Then

\[
0\le C_i\le d_i,\quad
\mathbb E(d_i-C_i)=\operatorname{Cov}(\mathbb E[U_a\mid Y],m_i),
\]
\[
\operatorname{Var}(C_i)
\le\mathbb E(C_i-d_i)^2
\le d_i\operatorname{Cov}(\mathbb E[U_a\mid Y],m_i).
\tag{10}
\]

The mixed filtering identity bounds the final covariance by \(s_a\sum_j F_jG(i,j)\), where \(F_j=\operatorname{Cov}(U_a,\sigma_j)=O(a^\Delta)\) on the patch. Plane row summation gives an order \(\alpha a^\Delta\) bound, so (10) is only order \(\alpha a^{2\Delta}\). After the \(a^{-2\Delta}\) normalization in (3), it does not vanish as \(a\downarrow0\). Neither (9) nor (10) compares two nearby profile values under the **same** output realization, which is the content of (SC).

Translating the entire observation field instead compares different output realizations. Translation invariance can identify their marginal distributions, but does not bound the same-realization increment in (SC). The deterministic zero-field MMS gradient theorem also does not apply directly to these arbitrary signed-field posterior covariances.

## Failure of projected cubic control

The matched proof gives \(M_t\le tK^2\) entrywise and tests it against the entrywise nonnegative \(I+tK\), obtaining the cubic trace. A proposed bound on a high-mode Fisher tail would instead test against \((I-P_m)(I+tK)\), whose entries have no sign even when \(P_m\) is a spectral projection of \(K\). Entrywise domination does not permit that step. Positivity of the Fisher covariance as a matrix does not restore the discarded entrywise order.

The available uniform scalar Fisher and Sobolev budgets therefore do not prove spatial compactness of the source profile or of every fixed Hermite tensor. This follow-up identifies (SC) as the extra native estimate needed for the direct source mechanism (2), and records why the most immediate exact-model bounds do not supply it. It does not establish that (SC) is logically necessary for all possible proofs, nor construct a counterexample in the exact critical model.

## Review status

The [independent review](matched-compactness-review.md) passed the finite fiber inequality, surface normalization, spatial compactness implication, finite-probe posterior convergence, and full original-source conclusion. Its two requested clarifications are incorporated: the projections have nested dense union, and the plane trace uses an explicit native covariance-regularity argument. The review also confirmed the full conditional range \(1/2<\Delta<1\). Neither the missing spatial modulus nor microscopic boundary saturation is claimed. No commit is made by this route.
