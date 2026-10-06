# Review of the spatial posterior criterion

Date: 2026-10-06. This is an independent review of [matched-tensor-control.md](matched-tensor-control.md). The unit entry and both input documents were read in full earlier in this task. The inherited unit remains read only. No commit was made by this review.

## Verdict

The finite conditional Poincaré estimate, the surface normalization, and the implication from same-realization spatial compactness to full source posterior linear sufficiency are valid with the stated small-operator-norm condition. The direct argument uses no Schatten-three budget and applies throughout \(1/2<\Delta<1\).

Two exposition requirements were sent to the author and coordinator and were incorporated in the reviewed revision:

* The lattice trace passage uses the local uniform directional two-point asymptotic stated separately in equation (18) of [boundary-information.md](boundary-information.md). The revised main note derives it from the hypothetical full Riesz bulk moment limit using MMS and the inherited additive gradient bound, as detailed below. The covariance upper envelope alone would not supply this convergence on the plane.
* The finite-dimensional projections are now chosen nested, with dense union in \(L^2(D)\), by appending a countable dense smooth system to the projections obtained from spatial compactness. This only improves their approximation error and identifies the limiting Gaussian explained variance with the full-patch value.

The claimed conditional conclusion passes this review. Spatial compactness itself and microscopic boundary saturation remain unproved. The inherited regularity theorem is used within its stated scope rather than certified anew here.

## Finite fiber estimate

For \(Y=X+Z\), where \(X=A\sigma_I\) with diagonal nonnegative \(A\), the posterior density is the original ferromagnet in signed site fields. The fixed squared spin amplitudes make the observation's quadratic spin penalty constant. Thus

\[
\nabla^2\log p_Y(y)=-I+D(y),\qquad
0\preceq D(y)\preceq\kappa I.
\]

When \(\kappa<1\), the restriction of \(-\log p_Y\) to every affine fiber \(Py=v\) has Hessian at least \((1-\kappa)I\) on the fiber's tangent space. Its conditional density therefore has Poincaré constant at most \((1-\kappa)^{-1}\). This is the ordinary finite-dimensional strong-convexity Poincaré estimate: integration by parts gives

\[
\int(L\varphi)^2\,d\nu
=\int\|\nabla^2\varphi\|_F^2\,d\nu
+\int\nabla\varphi^{\mathsf T}(\nabla^2V)\nabla\varphi\,d\nu
\ge(1-\kappa)\int|\nabla\varphi|^2\,d\nu
\]

for the fiber generator \(L=\Delta-\nabla V\cdot\nabla\), which yields the spectral-gap inequality by the usual smooth approximation. The finite Gaussian mixture has the needed confining tails.

Applying the inequality to \(m(y)=E[U\mid Y=y]\), whose derivative is \(\operatorname{Cov}(U,X\mid Y=y)\), and then averaging the fibers proves

\[
E|E[U\mid Y]-E[U\mid PY]|^2
\le\frac{1}{1-\kappa}
E\|(I-P)\operatorname{Cov}(U,X\mid Y)\|^2.
\]

The tower property identifies the conditional fiber average with \(E[U\mid PY]\). This proof does not apply DSS after conditioning on a dense readout. It first obtains convexity of the actual full coordinatewise output density and then restricts that continuous density. Signed projections cause no difficulty.

## Surface embedding

The orthonormal plane cell vector is \(e_{a,i}=a^{-1}\mathbf1_{Q_{a,i}}\). At precision \(s_a=\alpha c^2a^{2-2\Delta}\), the \(i\)-th Euclidean gradient coordinate is \(\sqrt{s_a}\operatorname{Cov}(U_a,\sigma_i\mid Y)\). Its step-function representative is exactly

\[
V_a(z,Y)=\sqrt\alpha\,c\,a^{-\Delta}
\operatorname{Cov}(U_a,\sigma_i\mid Y),
\qquad z\in Q_{a,i}.
\]

The Euclidean squared gradient norm equals its spatial \(L^2\) norm; no cell-area factor is missing. A compact separated bulk source and the power upper envelope give \(|\operatorname{Cov}(U_a,\sigma_i\mid Y)|\le C a^\Delta\), so \(V_a\) is bounded uniformly in the output. The same estimate holds for a signed source through its absolute coefficient envelope.

Let \(E_a\) denote projection onto the observation step space. Given continuum smooth directions \(\phi_1,\ldots,\phi_m\), the exact finite projection in the fiber inequality is onto \(\operatorname{span}\{E_a\phi_j\}\). Its Gram matrix converges to that of the continuum directions, so orthonormalization is stable for a linearly independent family. One must not treat the full infinite isonormal observation as an \(L^2(D)\)-valued random vector. All fiber inequalities are finite-dimensional; the continuum space only embeds their deterministic coordinates.

The projected signal has the exact normalization of \(\sqrt\alpha\) times a plane trace smear, up to the vanishing cell-approximation error. Its independent projected Gaussian noise has the corresponding Gram covariance and becomes standard after orthonormalization.

## Spatial compactness

The averaged translation condition in the main note is sufficient despite the probability space depending on \(a\). For a square partition of side \(\delta\), Jensen gives

\[
E\|V_a-\operatorname{Av}_{\delta}V_a\|_2^2
\le C\sup_{|v|\le\sqrt2\delta}
E\|V_a(\cdot+v)-V_a\|_2^2.
\]

The fixed support reduces the partition to finitely many cells. Smooth approximation of their indicator functions gives finite-dimensional smooth subspaces with the same limiting error, using the uniform \(L^2\) bound. Enlarging these spaces preserves the bound, so they may be made nested and dense.

For every fixed continuum subspace, projection onto its step approximants converges in operator norm on that finite-dimensional span. Uniform boundedness of \(E\|V_a\|_2^2\) transfers the spatial approximation to the actual finite projections. The zero-extension boundary strip has vanishing area and uniformly bounded profile, so it contributes no residual energy.

Choosing fixed \(\alpha>0\) so that \(\sup_a\|K_a\|\le\kappa_0<1\), the finite fiber estimate then gives uniformly vanishing expected source-posterior error outside these macroscopic projections. This is a direct estimate on the whole posterior mean, with no truncation of its polynomial degree.

## Finite-probe Bayes convergence

Suppose the lattice source and a fixed finite vector of plane signal smears converge jointly in law and moments to \((U,S)\), where the limit is Gaussian. Add independent standard Gaussian noise \(Z\) to the observation vector. Write

\[
p_a(y)=E\varphi(y-S_a),\qquad
n_a(y)=E[U_a\varphi(y-S_a)].
\]

Weak convergence, truncation of \(U_a\), and its uniform moments give local uniform convergence of \(p_a,n_a\) to \(p,n\); bounded Gaussian-kernel derivatives give the required equicontinuity. The limit \(p\) is strictly positive. Hence \(n_a^2/p_a\) converges integrably on each compact output set.

The missing tail step is also available:

\[
\int_{|y|>R}\frac{n_a(y)^2}{p_a(y)}\,dy
\le E\big[U_a^2\mathbf1_{\{|S_a+Z|>R\}}\big]
\le(EU_a^4)^{1/2}
\Pr(|S_a+Z|>R)^{1/2}.
\]

The output vector has uniformly bounded second moment because its dimension is fixed and \(\|K_a\|\) is bounded. Thus the right side vanishes uniformly as \(R\to\infty\). This proves convergence of the explained variance, not merely weak convergence of the input.

The joint trace limit used here follows from the bulk Gaussian moment limit, the stated directional covariance asymptotic, and the power upper envelope. At \(\Delta<1\), plane/plane and plane/slab covariance singularities are integrable. Slab mollification approximates the trace in \(L^2\), in the order \(a\downarrow0\) and then slab width down to zero. Positive-envelope Wick bounds provide uniform higher moments; interpolation upgrades the approximation to every fixed moment required for the joint Gaussian limit. The trace passage should not be attributed to generic weak bulk convergence alone.

There is also a direct way to isolate the native regularity needed for this particular Gaussian branch, without invoking arbitrary-tangent radiality. Bounded variance of a positive bulk test and MMS give \(q(n)\le Cn^{-p}\), with \(p=2\Delta\), as recorded in the boundary note. The pinned additive gradient estimate

\[
|G(x+e_i)-G(x)|
\le\frac{16q(\lfloor|x|_\infty/4\rfloor)}{|x|_\infty}
\]

then makes the interpolated normalized kernel \(H_a(ax)=c^2a^{-p}G(x)\) equibounded and equi-Lipschitz on each compact set separated from zero. The full Riesz second-moment hypothesis identifies every locally uniform subsequential limit as \(|z|^{-p}\): its double integrals against separated smooth tests are prescribed, and approximation of a delta function in one test identifies the continuous kernel off zero. Compactness and uniqueness give local uniform directional convergence. This short implication still depends on the native additive gradient estimate; it is not a statement about abstract weak bulk convergence.

## Full source conclusion

Let \(q_{a,m}\) and \(q_a\) be the projected and complete nonlinear explained variances. Orthogonal projection gives

\[
q_a-q_{a,m}
=E|E[U_a\mid Y_a]-E[U_a\mid P_{a,m}Y_a]|^2.
\]

The spatial compactness and fiber estimate make this difference vanish in the order \(a\downarrow0\), then \(m\to\infty\). For each fixed \(m\), the preceding convolution argument gives the Gaussian projected value. Density of the continuum projection spaces makes those values increase to the full-patch Gaussian value

\[
q_\alpha=\alpha\langle u,(I+\alpha K_D)^{-1}u\rangle.
\]

The exact full linear predictor has this same limiting explained variance, by the covariance-operator and cross-kernel convergence established under the boundary note's explicit asymptotic hypothesis. The nonlinear predictor's excess over the linear predictor is exactly the difference of their explained variances. Consequently the claimed mean-square excess tends to zero.

The criterion needs no covariance-matched likelihood convergence. It is confined to the fixed small strength for which conditional strong log-concavity was proved. It supplies neither a larger-strength conditional inequality nor the separate uniform microscopic boundary-saturation estimate.
