# Finite nonlinear auxiliary flow and its macroscopic action

Date: 2026-10-09 (Asia/Shanghai). Author: /root/auxiliary_transport. Fifth batch. Complete AC1–AC32 and AC28a–c passed [independent review](review-auxiliary-chain-response.md) by /root/retained_ward. The author read the complete initial review and the supplemental finite-kernel review; no mathematical correction was required. The manuscript is frozen.

## 0. Result and reason for examining this direction

The actual plaquette matrix M from the previous batch suggests two ways of repairing the nonlinear auxiliary chain rule. One can keep a secant defect on the edges, or replace the linear field velocity Mφ by a nonlinear velocity preserving the complete auxiliary action. The latter is a genuine finite change of variable and can be integrated without assuming smooth microscopic fields.

This note proves that the specific full-action Hamiltonian flow

\[
\dot\phi=M(C\phi-\tanh\phi)
\tag{AC1}
\]

preserves the exact auxiliary Gibbs law of the prescribed original Ising state, and has a quantitatively **trivial** action on its macroscopic spin field. For every fixed smooth loop source h, real Schwartz f, finite p and T≥0,

\[
\left\|\sup_{|s|\le T}
|Y_a(f;\phi_s)-Y_a(f;\phi_0)|\right\|_p
\le C_{p,h,f}T\,|b_a|a^{-3/2}.
\tag{AC2}
\]

The same estimate holds in a fixed negative Hermite norm in L². Coupling the endpoints back to the exact original Ising marginal gives, for each |s|≤T,

\[
\|\Phi_a(f;\sigma_s)-\Phi_a(f;\sigma_0)\|_p
\le C_{p,h,f}(1+T)|b_a|a^{-3/2}.
\tag{AC3}
\]

The constant term in AC3 pays the two endpoint conditional Gaussian differences; it is not asserted to be proportional to |s|. A common-uniform construction makes σ_s=σ_0 at s=0 exactly. These bounds need neither the target moment hypothesis (M), a critical exponent theorem, nor an estimate for the unclosed stress response.

Thus for the target b_a=c a^(3−Δ), 1/2<Δ<1, the flow acts as the identity even over any growing time window T_a satisfying

\[
(1+T_a)a^{3/2-\Delta}\longrightarrow0.
\tag{AC4}
\]

This is a finite-amplitude mechanism boundary, rather than a formal Ward restatement. The complete auxiliary action can be preserved exactly in this way, but the resulting symmetry supplies no nontrivial geometric action on the scaling field. The quadratic and potential variations cancel against one another; separate invariance of the log-cosh potential is not asserted. This construction does not determine the common nonzero physical Ward amplitude.

A second increment identifies the equation-of-motion score covariance exactly and proves that its contact-scale variance is strictly positive. This gives a matching initial-speed variance for the same actual M. No score central limit theorem or critical stress limit is claimed.

## 1. Exact original-state representation and conventions

Let β=βc, fix λ>6β, and use

\[
B=\lambda I+\beta N,\qquad C=B^{-1},\qquad
\alpha=\lambda+6\beta,\qquad \rho=\lambda-6\beta>0.
\tag{AC5}
\]

The joint original-state representation is

\[
\phi=B\sigma+\zeta,\quad \zeta\sim N(0,B)
\text{ independent of }\sigma,\qquad
\psi=C\phi=\sigma+\eta,\quad \eta\sim N(0,C).
\tag{AC6}
\]

Given φ, all spins are conditionally independent with means m_x=tanh φ_x. The auxiliary field is constructed from the specified infinite-volume free state, not from a separately selected infinite formal action.

These facts, the inverse-kernel exponential bound and the cylinder integration-by-parts identity are adopted from the fully read unit 3.3.5 source pinned in §10. The [previous actual-loop bridge](gaussian-loop-bridge.md), also read together with its full [independent review](review-gaussian-loop-bridge.md), fixes

\[
M=M_a(h)=A_h/(2a^2),\qquad M^{\mathsf T}=-M,\qquad M\mathbf1=0.
\tag{AC7}
\]

At each fixed a, M is supported in a finite set I_a of vertices. Its edge coefficients are O(a^(-1)), but on a smooth source it is uniformly a first-order operator:

\[
M_af_a=(v_h\cdot\nabla f)_a+O_{\mathcal S}(a^2),\qquad
v_h=(\partial_jh)e_i-(\partial_ih)e_j.
\tag{AC8}
\]

All actual plaquette centers, edge orientations and source normalizations in the preceding bridge are retained. In particular, H=[M,B] still produces the same T_a^0(e^a[h]). AC1 is a different nonlinear field velocity; it does not replace the physical definition of H or that tensor.

Set

\[
r_x=(C\phi)_x-\tanh\phi_x=\psi_x-m_x,\qquad
Y_a(f;\phi)=b_a\sum_x\psi_x f(ax).
\tag{AC9}
\]

The score r is φ-measurable. Its useful joint decomposition is

\[
r=\eta+\varepsilon,\qquad \varepsilon_x=\sigma_x-m_x.
\tag{AC10}
\]

The two summands are generally dependent. All estimates below allow that dependence.

## 2. The score has an exact contact-scale budget

For every finitely supported real u and every p≥1,

\[
\|r(u)\|_p\le C_{p,\lambda,\beta}\|u\|_{\ell^2}.
\tag{AC11}
\]

The same assertion holds for real ℓ² sources by completion.

Indeed, η(u) is a centered Gaussian of variance uᵀCu≤ρ^(-1)||u||². Given φ, the variables ε_x are independent, centered, and each lies in an interval of length two. Conditional Hoeffding gives

\[
E[e^{t\varepsilon(u)}\mid\phi]
\le e^{t^2\|u\|_2^2/2}.
\]

Cauchy–Schwarz, without an independence assumption between η and ε, yields

\[
Ee^{t r(u)}
\le \big(Ee^{2t\eta(u)}Ee^{2t\varepsilon(u)}\big)^{1/2}
\le \exp\{t^2[u^{\mathsf T}Cu+\|u\|_2^2]\}.
\tag{AC12}
\]

The centered sub-Gaussian tail bound implies AC11. Infinite ℓ² sums converge in every finite Lp by the same bound for differences. When a source is also ℓ¹, this agrees with the absolutely convergent fixed-mesh sum from the uniform one-site moments.

There is also an exact covariance formula. Translation invariance gives the constant

\[
d=E\,\operatorname{sech}^2\phi_0.
\]

Then

\[
Er_x=0,\qquad E[r_xr_y]=C_{xy}-d\,\delta_{xy}.
\tag{AC13}
\]

A proof keeping the repeated-site contact is particularly short. Let G_xy=Eσ_xσ_y. Independence of η and σ gives Eψ_xψ_y=G_xy+C_xy. Since ψ is φ-measurable and E[σ_y|φ]=m_y,

\[
E\psi_xm_y=E\psi_x\sigma_y=G_{xy}.
\]

For x≠y, conditional independence gives Em_xm_y=G_xy, whereas Em_x²=1−d. Substitution in r=ψ−m proves AC13. Replacing the repeated-spin contact by tanh² without the d term would give an incorrect result.

In fact the score has only an on-site two-point contact with the physical spin:

\[
E[r_x\sigma_y]=d\,\delta_{xy}.
\tag{AC14}
\]

The same conditional calculation proves this identity.

### An exact finite-spin contact formula

For a spin-measurable integrable function F, first use η independent of σ, and then integrate the single conditional Bernoulli variable at x. Writing F^x for F after flipping σ_x,

\[
E[r_xF]
=\frac12E\!\left[
\operatorname{sech}^2\phi_x\,
\sigma_x(F-F^x)
\right].
\tag{AC15}
\]

The first equality E[r_xF]=E[(σ_x−m_x)F] is an expectation identity, not a claim that η vanishes conditionally on φ.

For fixed Schwartz f,g, AC15 immediately gives the unconditional characteristic-contact estimate

\[
\left|E\!\left[
b_a r(g_a)e^{i\Phi_a(f)}
\right]\right|
\le b_a^2\sum_x|g(ax)f(ax)|
\le C_{f,g}b_a^2a^{-3}.
\tag{AC16}
\]

No arbitrary spin-record multiplier is allowed in this bound without paying its own flip variation. Polynomial versions retain the unchanged exterior-field moment factors. AC16 is not an estimate for the physical stress or for its nonlinear potential remainder.

## 3. The contact covariance has a strictly positive gap

The positivity of AC13 alone gives d≤α^(-1). For this actual auxiliary representation the inequality is strict:

\[
\delta:=\alpha^{-1}-d>0.
\tag{AC17}
\]

More precisely, there is κ_(λ,β)>0 such that for every finite real u,

\[
E[r(u)^2]\ge\kappa_{\lambda,\beta}\|u\|_2^2.
\tag{AC18}
\]

This does not use a spin correlation decay estimate.

Use the explicit independent-noise construction from the adopted auxiliary source:

\[
\zeta_x=\sqrt{\rho}\,g_x+
\sqrt{\beta}\sum_{e\ni x}g_e,
\]

with independent standard vertex and edge Gaussians. Condition on the background consisting of σ and all edge Gaussians. Then

\[
\phi_x=A_x+\sqrt{\rho}\,g_x,\qquad
A_x=(B\sigma)_x+\sqrt{\beta}\sum_{e\ni x}g_e,
\]

and the vertex Gaussians remain independent. For real A define the residual of tanh after its projection on the first two Gaussian Hermite spaces:

\[
\begin{aligned}
R_A(g)={}&\tanh(A+\sqrt{\rho}\,g)
-E_g\tanh(A+\sqrt{\rho}\,g)\\
&-g\,E_g[g\tanh(A+\sqrt{\rho}\,g)],\\
v_\rho(A)={}&E_g[R_A(g)^2].
\end{aligned}
\tag{AC19}
\]

For every finite A, v_ρ(A)>0: otherwise the bounded nonconstant analytic function tanh(A+√ρ g) would agree almost everywhere with an affine function, hence everywhere, which is impossible. Also 0≤v_ρ(A)≤1.

Conditional on the background, r(u) consists of a constant, a linear combination of all vertex Gaussians, and −Σ_xu_x tanh(A_x+√ρ g_x). Projecting onto the pairwise orthogonal higher-Hermite residuals R_(A_x)(g_x) gives

\[
\operatorname{Var}(r(u)\mid\text{background})
\ge\sum_xu_x^2v_\rho(A_x).
\]

The linear Gaussian term can have infinite support through Cu; it is still in the closed first Gaussian chaos because Cu∈ℓ², and is orthogonal to all these residuals. After expectation, translation invariance yields AC18 with

\[
\kappa_{\lambda,\beta}=E\,v_\rho(A_0)>0.
\]

Combining AC18 with AC13, the convolution operator C−dI is at least κI. Its continuous Fourier multiplier is Ĉ(k)−d, whose minimum occurs at k=0 because B̂(k)=λ+2βΣ_i cos k_i has maximum α there. Therefore α^(-1)−d≥κ>0, proving AC17.

The gap belongs to the microscopic equation-of-motion score sector. It is not a mass gap for the critical spin field, and does not imply a positive gap for the actual stress transfer spectrum.

## 4. A conditional finite action makes the nonlinear flow legitimate

The exponential locality of C is essential here: M has finite support, whereas r contains an infinite convolution. Fix a and choose a finite I containing every nonzero row and column of M. Outside φ_(I^c) remains fixed under AC1.

For almost every outside configuration, let

\[
c_x^{\rm out}=\sum_{y\notin I}C_{xy}\phi_y,\qquad x\in I.
\]

The sums exist in every finite Lp and almost surely, by the exponential kernel bound and the uniform one-site moments. The conditional density in the variables z=φ_I is

\[
\nu(dz\mid\phi_{I^c})
=Z_I(\phi_{I^c})^{-1}e^{-S_I(z)}\,dz,
\]

where

\[
S_I(z)=\frac12z^{\mathsf T}C_{II}z
+(c^{\rm out})^{\mathsf T}z
-\sum_{x\in I}\log(2\cosh z_x).
\tag{AC20}
\]

Here C_II is the restriction of the **infinite** inverse kernel, not the inverse of B restricted to I. This distinction retains the full outside influence.

For completeness, AC20 follows from the adopted infinite-state integration-by-parts identity rather than from a formal infinite product density. Multiply that identity by a bounded outside cylinder function and use a compact smooth test of z. Approximation extends the outside multiplier to the full outside sigma-field. After disintegration, the conditional measure ν_out obeys, distributionally in every x∈I,

\[
\partial_x\nu_{\rm out}
=-(C_{II}z+c^{\rm out}-\tanh z)_x\,\nu_{\rm out}.
\]

Multiplying this locally finite measure by e^(S_I) gives a distribution with all first partial derivatives zero. It is therefore a constant multiple of Lebesgue measure. A common almost-sure outside set is obtained from a countable dense family of compact test functions and then by continuity. Finally C_II≥α^(-1)I and log(2 cosh z_x) grows at most linearly, so e^(−S_I) is integrable and normalizes the density. No thermodynamic/mesh-limit interchange is needed.

On this fixed outside configuration, AC1 becomes the finite-dimensional ODE

\[
\dot z=M_I\nabla S_I(z).
\tag{AC21}
\]

Its vector field is globally Lipschitz at fixed a and I: C_II is bounded and the derivative of tanh is at most one. Thus it has a unique global flow Θ_(a,s). Constants for pointwise ODE stability may grow with a^(-1); they are not used for the macroscopic estimate.

The action and volume are preserved exactly:

\[
\frac{d}{ds}S_I(z_s)
=(\nabla S_I)^{\mathsf T}M_I\nabla S_I=0,
\]

\[
\operatorname{div}(M_I\nabla S_I)
=\operatorname{tr}\!\left(M_I[
C_{II}-\operatorname{diag}(\operatorname{sech}^2z)]
\right)=0.
\tag{AC22}
\]

Both vanish because M_I is skew and the Hessian is symmetric. The flow determinant is one; the preserved quadratic-confined action also keeps each trajectory on a bounded level set. Hence Θ_(a,s) preserves AC20 for every s∈R. Since it fixes the outside variables, it preserves the complete infinite auxiliary law ν exactly.

The exact row sum M1=0 further gives conservation of Σ_(x∈I)φ_x. This is auxiliary magnetization conservation on the active region. It is not an infinitesimal operation on a ±1 spin.

The word Hamiltonian refers here only to a constant skew Poisson matrix in a finite-dimensional conditional system. Nondegeneracy or an even-dimensional active space is not required.

## 5. Integrating the slow-source velocity

The auxiliary field observable uses ψ=Cφ. Its exact derivative along the flow is therefore

\[
\frac{d}{ds}Y_a(f;\phi_s)
=b_a f_a^{\mathsf T}C M r(\phi_s)
=-b_a r(\phi_s)(M C f_a).
\tag{AC23}
\]

The order is MCf_a. Replacing it by CMf_a or by Mf_a would change the velocity.

The smooth extension C_a of C, defined by the absolutely convergent shift expansion, obeys

\[
\|\nabla C_af\|_\infty\le\rho^{-1}\|\nabla f\|_\infty.
\]

The exact row sum of M writes M C f_a as a sum of edge coefficients O(a^(-1)) times neighboring differences O(a). Its support has O_h(a^(-3)) vertices. Consequently

\[
\|M C f_a\|_{\ell^2}
\le C_h a^{-3/2}\|\nabla f\|_\infty,
\tag{AC24}
\]

and the stronger uniform Schwartz-family statement follows from the same proof used for AC8. No Taylor expansion is applied to φ, m or r.

AC11 and stationarity of φ_s imply

\[
\left\|\frac{d}{ds}Y_a(f;\phi_s)\right\|_p
\le C_{p,h,f}|b_a|a^{-3/2},
\]

uniformly in s∈R. Integrating the absolute velocity on [−T,T] and applying Minkowski proves AC2. This is the step unavailable for an arbitrary changed-law metric path: the full finite-time law here is exactly stationary, so no unproved bound under a deformed measure is inserted.

### Sharp scale of the initial velocity

The upper bound has a matching variance order whenever v_h·∇f is nonzero. The smooth expansion of C_a and AC8 give

\[
M C f_a=
\left(\alpha^{-1}v_h\cdot\nabla f\right)_a
+O_{\mathcal S}(a^2).
\]

Using AC13, the smooth-source expansion C_a=α^(-1)I+O_(S)(a²), and Riemann sums,

\[
\lim_{a\downarrow0}
a^3b_a^{-2}
\operatorname{Var}\left(
\left.\frac{d}{ds}Y_a(f;\phi_s)\right|_{s=0}
\right)
=
\frac{\delta}{\alpha^2}
\int_{\mathbb R^3}(v_h\cdot\nabla f)^2\,dx.
\tag{AC25}
\]

Here δ>0 is AC17. This statement concerns the initial velocity; it is not a lower bound on a fixed-time displacement, where temporal cancellation is possible. It rules out the interpretation that the flow is microscopically frozen. Its contact-scale fluctuations are nonzero while its action on the target-scale field disappears.

## 6. A common distribution topology

Let h_n be the three-dimensional real Hermite basis, with oscillator eigenvalues λ_n=2|n|+4, and define the same norm as the earlier auxiliary transfer,

\[
\|X\|_{-6}^2
=\sum_{n\in\mathbb N^3}\lambda_n^{-12}|X(h_n)|^2.
\]

Sobolev embedding H²(R³)⊂L∞ and the Hermite ladder bounds give

\[
\|\nabla h_n\|_\infty^2\le C\lambda_n^3.
\]

Using AC24 and AC13 (or AC11), the velocity field has

\[
E\|\dot Y_a(\phi_s)\|_{-6}^2
\le C_h b_a^2a^{-3}
\sum_n\lambda_n^{-9}
\le C_h b_a^2a^{-3}.
\]

Therefore

\[
\left(E\sup_{|s|\le T}
\|Y_a(\phi_s)-Y_a(\phi_0)\|_{-6}^2\right)^{1/2}
\le C_h T|b_a|a^{-3/2}.
\tag{AC26}
\]

The summation converges because the number of three-dimensional Hermite indices at a fixed |n| grows quadratically. At each fixed a the flow changes finitely many φ coordinates; after applying C its change has exponential tails. The path is therefore continuous in this negative Hermite space. AC26 proves a pathwise-in-time distributional identity limit under AC4, without first assuming tightness of either original field.

The Gaussian endpoint difference Y_a−Φ_a has, in this same norm,

\[
E\|Y_a-\Phi_a\|_{-6}^2\le C b_a^2a^{-3},
\tag{AC27}
\]

by AC6, C≤ρ^(-1)I and the sampled H² bound from the prior source. Thus no comparison between incompatible distribution topologies is being made.

## 7. Coupling back to actual Ising endpoints

Sample φ from ν and an independent family of uniform variables U_x∈[0,1]. For every real s define

\[
\sigma_x^{(s)}
=
\begin{cases}
+1,&U_x\le [1+\tanh(\Theta_{a,s}\phi)_x]/2,\\
-1,&U_x>[1+\tanh(\Theta_{a,s}\phi)_x]/2.
\end{cases}
\tag{AC28}
\]

The same U_x is used at all times. This realizes the original joint law at s=0. Since Θ_(a,s) preserves ν and U is independent of φ_s, each pair (σ^(s),φ_s) has exactly the original HS joint law. Every spin endpoint is therefore distributed according to the prescribed critical free NN Ising measure; no effective Ising state, changed coupling or new state prescription appears.

In particular, at each time the random difference Cφ_s−σ^(s) is centered Gaussian with covariance C and independent of σ^(s), as a statement about that endpoint's joint law. Cross-time independence is not asserted or needed.

Apply the triangle inequality to

\[
\Phi_a(f;\sigma^{(s)})-\Phi_a(f;\sigma^{(0)})
=
[\Phi_a(f;\sigma^{(s)})-Y_a(f;\phi_s)]
+[Y_a(f;\phi_s)-Y_a(f;\phi_0)]
+[Y_a(f;\phi_0)-\Phi_a(f;\sigma^{(0)})].
\]

AC2 and the two exact Gaussian endpoint bounds prove AC3. AC26–AC27 give the analogous L² negative-Hermite bound for each fixed endpoint time.

For any finite list of times s_j∈[−T_a,T_a], Schwartz tests f_j and real t_j, this yields

\[
\left|
E\exp\left(i\sum_jt_j\Phi_a(f_j;\sigma^{(s_j)})\right)
-
E\exp\left(i\sum_jt_j\Phi_a(f_j;\sigma^{(0)})\right)
\right|
\le C(1+T_a)|b_a|a^{-3/2}.
\tag{AC29}
\]

This joint characteristic comparison needs no (M). Under (M), the corresponding arbitrary fixed mixed polynomial comparison follows by telescoping and Hölder, at the same rate. The endpoint marginals at one common time are exactly equal at each mesh; this exact equality alone does not establish the existence of their scaling limits.

There is one useful unconditional cross-time moment consequence from the previously audited original signed-source bound ||Φ_a(g)||₂≤C|b_a|a^(-5/2):

\[
\left|
E[(\Phi_a(f;\sigma^{(s)})-\Phi_a(f;\sigma^{(0)}))
\Phi_a(g;\sigma^{(0)})]
\right|
\le C(1+|s|)b_a^2a^{-4}.
\tag{AC30}
\]

For fixed s and the target exponent this is O(a^(2−2Δ))→0. Arbitrary higher mixed moments are not claimed unconditionally.

### The induced update is an actual finite-support Ising kernel

The construction can be executed from the original spin configuration using only its values on I and one NN collar. Let K_s denote the induced endpoint transition kernel on spins. For an initial σ, sample the finite centered Gaussian pair

\[
\begin{pmatrix}\zeta_I\\ \eta_I\end{pmatrix}
\quad\text{with covariance}\quad
\begin{pmatrix}B_{II}&I_I\\ I_I&C_{II}\end{pmatrix}.
\tag{AC28a}
\]

This covariance is positive semidefinite because it is the actual joint marginal of ζ and Cζ; its cross block is BC=I. There is no truncation of the inverse kernel. Compute

\[
\phi_I=(B\sigma)_I+\zeta_I,\qquad
c^{\rm out}=\sigma_I+\eta_I-C_{II}\phi_I.
\tag{AC28b}
\]

Only (Bσ)_I reads the original spin collar. The second formula equals the true outside contribution in AC20, since Cφ=σ+η. Dependence on distant spins cancels exactly.

Given σ and φ_I, obtain the initial common uniforms by using independent V_x uniform on [0,1]: set U_x=p_xV_x if σ_x=+1 and U_x=p_x+(1−p_x)V_x if σ_x=−1, with p_x=(1+tanh φ_x)/2. This is precisely the conditional law of the common U in AC28. Evolve the finite ODE AC21 using AC28b, threshold with the same U_I at the endpoint, and keep all spins outside I fixed.

Thus K_s changes finitely many original spins and reads only a finite NN collar; the fixed covariance C_II is a model-dependent parameter of the update. The preceding invariance proof gives μK_s=μ, and since the outside spins are fixed, disintegration gives invariance of the original Ising conditional law in I. There is no appeal to a changed auxiliary or spin equilibrium measure.

The deterministic lifted flow is invertible and preserves the law of (φ,U). Changing variables φ↦Θ_(a,s)φ therefore gives, for bounded spin observables F,G,

\[
\langle F,K_sG\rangle_\mu
=\langle K_{-s}F,G\rangle_\mu.
\tag{AC28c}
\]

Consequently K_s^*=K_(−s), and (K_s+K_(−s))/2 is a reversible original-Ising update. The projected kernels K_s do not in general form a semigroup: composing kernels resamples the conditional auxiliary variables. No semigroup property is used for the coupled finite-time construction or the field bounds.


AC29 concerns any finite time list. No uniform-in-time estimate is asserted for the thresholded spin path; AC26 supplies such a path estimate for the continuous auxiliary field.

## 8. What the secant calculation does and does not buy

For completeness, the first candidate was to keep the linear velocity Mφ and rewrite its complete potential term without a false chain rule. Put U(t)=log(2 cosh t), m(t)=tanh t, and orient each undirected active edge once with weight w_xy=M_xy. Define

\[
D_U(s,t)
=(t-s)[m(s)+m(t)]-2[U(t)-U(s)].
\]

Skewness and the exact row sum give the identity

\[
\mathscr V_a=\sum_x(M\phi)_x\tanh\phi_x
=\sum_{\{x,y\}\ {\rm oriented}}w_{xy}D_U(\phi_x,\phi_y).
\tag{AC31}
\]

To check the sign and factor, D_U(s,t) differs from t m(s)−s m(t) by the site gradient of t m(t)−2U(t); its edge sum is zero because M1=0. The full Taylor-free integral form is

\[
D_U(s,t)=\int_s^t(2r-s-t)m'(r)\,dr,\qquad
|D_U(s,t)|\le\min(4|t-s|,\tfrac13|t-s|^3).
\tag{AC32}
\]

The cubic bound uses ||m''||∞≤2. This is an exact identity and a globally valid bound, but it gives no positive power of a: neighboring auxiliary increments retain a strictly positive Gaussian variance, as proved in the adopted source. The source's explicit four-site configuration already disproves exact vanishing of the cyclic nonlinear defect. That witness is not re-enumerated here and is not claimed as a new result.

Using only AC32 and one-site moments would give a raw triangle bound of order a^(-4), because there are O(a^(-3)) active edges with weights O(a^(-1)). Further cancellation of the actual defect flux remains an unproved critical estimate. The Hamiltonian construction resolves a different question: a full-action-preserving nonlinear replacement exists, but AC2–AC4 show why its exact invariance does not supply the missing geometric response.

## 9. Consequence for the current Ward task and failure record

The current physical task remains the vanishing of the calibrated actual response

\[
\langle[\mathcal A_a(h)+Z_T\widehat T_a^0(e(v_h))]F_a\rangle
\longrightarrow0
\]

with one finite nonzero Z_T, or the equivalent complete auxiliary insertion \(\mathscr V_a-(1-Z_T)\mathcal Q_a\) with the previously paid source conversion. No estimate in this note proves it.

The successful new conclusion is narrower and exact: a nonlinear full-action symmetry at the actual loop normalization can be integrated for finite and even growing times, yet its limiting action on the physical field is the identity. The lower bound AC25 confirms that this is not just a zero microscopic vector field.

Consequently, identifying AC1 with the geometric transport Mφ would be incorrect. Its source velocity is a score smearing, whereas geometric transport acts on the spin scaling field through v_h·∇f. If a nonzero target field with the stated two-point function were already known, a generic nonzero v_h·∇f would have nonzero limiting variance; AC2 forces the integrated flow displacement here to vanish. This conditional comparison diagnoses the mistaken identification, and does not assume that the target field already exists.

The distinct exact cancellations must remain separate:

- Mφ is the actual linear auxiliary transport whose complete potential defect is still unknown at the physical stress scale.
- M(Cφ−tanhφ) preserves the full auxiliary law and acts trivially on the target-scale field by AC2.
- The exact conditional Hamiltonian action uses C_II and the complete outside linear term. Replacing it with a finite free-box inverse or dropping the outside term would change the invariant measure.
- The decomposition r=η+ε permits a sub-Gaussian estimate via Cauchy–Schwarz or Minkowski. It does not make η and ε independent.
- The initial-speed lower bound is not a finite-time lower bound. The endpoint spin comparison is not an unconditional all-order mixed-moment theorem.

The score covariance and finite-flow estimate require no assumption about scale invariance, a stress scaling dimension, a virial gap or critical non-Gaussianity. Their applicability is correspondingly broad; they should not be advertised as a new Ising critical exponent estimate.

## 10. Source, verification and handoff

The unit ENTRY, complete input/problem.md, input/README.md, [Gaussian loop bridge](gaussian-loop-bridge.md), its complete independent review, and [open-estimate.md](open-estimate.md) §10 were read before the present calculation. The previous actual M normalization and its smooth-source bound are used without re-running the already reviewed finite Gaussian enumeration.

Two peer manuscripts were fetched and read **in full** at commit 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde:

- [unit 3.3.5 auxiliary-field.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-field.md), blob e6262a97d57b0160c67e64d2c2db599939728941. Adopted: exact original-state joint law; distinct-site conditional independence and repeated-site warning; explicit independent vertex/edge Gaussian construction; exponential inverse kernel; infinite-state integration by parts and fixed negative-Hermite comparison. Its conditional continuum transfers are not adopted as a proved limit.
- [unit 3.3.5 auxiliary-ward.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-ward.md), blob 5c8a4255d7e5fb152973034cb8aaacf39489742a. Adopted for attribution and scope: exact linear auxiliary Ward decomposition, explicit nonlinear cycle defect and nonvanishing microscopic increment variance. Its conditional geometric Ward conclusion remains conditional.

The conditional density argument, exact score covariance with strict positive contact gap, full finite Hamiltonian flow and quantitative original-spin endpoint coupling are proved in this note. The standard skew-Hamiltonian invariance is not claimed as a new general dynamical principle; the increment is its exact original-state construction and uniform macroscopic budget at this unit's particular actual-loop normalization.

No new numerical ODE or finite-enumeration test is used: the issue is exact stationarity and a mesh-uniform analytic estimate, for which a finite numerical trajectory would not supply the required evidence. Independent review should focus on the conditional infinite-to-finite reduction, MC ordering, nonindependence in AC10, the higher-Hermite lower bound, and the growing-time versus endpoint-moment quantifiers. No other unit or shared file is modified.

