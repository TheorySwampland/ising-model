# Independent review of the auxiliary chain response

Date: 2026-10-09. Reviewer: /root/retained_ward, not the author.
Reviewed manuscript: [auxiliary-chain-response.md](auxiliary-chain-response.md), complete AC1–AC32 and all scope/source sections.
Verdict: **approved in the stated range**. The finite nonlinear flow, its exact original-state invariance, the uniform macroscopic upper bound, the original-spin endpoint coupling, and the strict initial-speed covariance coefficient follow from the displayed hypotheses. The flow is not identified with geometric transport. No target non-Gaussianity, moment limit or stress response is used as a premise.

No author manuscript or shared index was changed by this review. No numerical trajectory or old finite enumeration was repeated: neither would establish the uniform analytic statement under review.

## 1. Source and exact law checked independently

The reviewer fetched and read in full at ref 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde:
- unit 3.3.5 auxiliary-field.md, blob e6262a97d57b0160c67e64d2c2db599939728941;
- unit 3.3.5 auxiliary-ward.md, blob 5c8a4255d7e5fb152973034cb8aaacf39489742a.

The first proof constructs the joint law from the actual prescribed original Ising marginal and independent Gaussian noise. Its finite-volume square completion, infinite free-state passage, conditional Bernoulli law, absolutely summable inverse kernel, infinite cylinder integration by parts and Hermite sampling estimate were checked. The second is used for the previously known linear potential defect and its scope; no conditional continuum Ward conclusion is adopted.

The owned Gaussian bridge, its source convention, and the full actual tensor source definitions had also been read for the reviewer's retained-field branch. The distinction between the peer's original smearing φ/(λ+6β) and the present exact deconvolved field ψ=Cφ is retained: the present endpoint difference is exactly Gaussian, without a spin Laplacian remainder.

With B=λI+βN, λ>6β, write ρ=λ−6β and α=λ+6β. Then
ρI≤B≤αI and α^{-1}I≤C≤ρ^{-1}I.
The source proof gives
φ=Bσ+ζ, ψ=Cφ=σ+η, η∼N(0,C) independent of σ.
Conditional on the entire φ, distinct spins are independent of means tanh φ_x. Repeated spins still square to one. These are properties of the same joint law, not of a newly selected Gibbs state.

## 2. Score estimate and the repeated-site covariance contact

Set m_x=tanh φ_x and r_x=ψ_x−m_x. The decomposition
r=η+(σ−m) holds in the exact joint law, but its terms are not independent.

For a finite real source u, η(u) is Gaussian with variance u^TCu. Conditional on φ, the centered independent Bernoulli errors ε_x=σ_x−m_x have range length two, so
E(exp(tε(u))|φ)≤exp(t²||u||²/2).
Ordinary Cauchy–Schwarz between exp(tη(u)) and exp(tε(u)) gives precisely AC12:
$$
E e^{t r(u)}
\le \exp\{t²[u^TCu+\|u\|²]\}.
$$
The score is centered because Eη=0 and E(ε|φ)=0. Thus its sub-Gaussian Lp estimate AC11 is valid for every fixed finite p. Applying it to source differences gives the asserted ℓ² completion. No Gaussianity or mutual independence of the full score is inferred.

The covariance was independently recomputed from the four terms:
$$
E\psi_x\psi_y=G_{xy}+C_{xy},\qquad
E\psi_xm_y=Em_x\psi_y=G_{xy},
$$
$$
Em_xm_y=G_{xy}-d\,\delta_{xy},
\qquad d=E\,\operatorname{sech}²\phi_0.
$$
The last diagonal contact follows from m_x²=1−sech² φ_x; the off-diagonal identity uses distinct-site conditional independence. Therefore
E(r_xr_y)=C_{xy}−dδ_xy exactly. Likewise
E(r_xσ_y)=dδ_xy, with the positive sign in AC14.

For any integrable spin observable F, Eη_xF=0 by the original independent Gaussian construction. Conditional Bernoulli integration of ε_x then proves AC15. The pointwise spin-flip half-difference is
σ_x(F−F^x)/2=(F_+−F_-)/2.
For the characteristic source its leading absolute difference is at most 2|b f(ax)|. This gives the AC16 bound b²Σ|gf|. An arbitrary spin-record multiplier could change under this flip, which is why its absence from that estimate is required and correctly stated.

## 3. Strict positive contact gap: the non-Gaussian premise is microscopic

The positive definite inequality in AC18 is stronger than merely observing that C−dI is a covariance. Its proof survives independent reconstruction.

Use independent vertex and edge Gaussian variables:
ζ_x=√ρ g_x+√βΣ_{e∋x}g_e.
After conditioning on σ and all edge Gaussians,
φ_x=A_x+√ρ g_x,
where all vertex g_x remain independent standard Gaussians. For finite u,
$$
r(u)=\text{background constant}
+\sqrt\rho\sum_z(Cu)_z g_z
-\sum_xu_x\tanh(A_x+\sqrt\rho g_x).
$$
The first-chaos sum can have infinite support, but Cu∈ℓ², so it is a well-defined member of the closed first Gaussian chaos.

For each x in the finite support of u, subtract the constant and linear Hermite projections from tanh(A_x+√ρ g_x). The resulting R_{A_x}(g_x) is centered, orthogonal to every linear Gaussian coordinate, and mutually orthogonal across distinct x. Its conditional covariance with r(u) is −u_x v_ρ(A_x). Projection onto this orthogonal family yields
$$
\operatorname{Var}(r(u)\mid \sigma,(g_e))
\ge \sum_xu_x²v_\rho(A_x).
$$
No independence between η and ε is used at this step either.

For every finite real A, v_ρ(A)>0. If it were zero, the bounded nonconstant analytic function tanh(A+√ρ g) would equal an affine function almost everywhere for the full-support Gaussian measure and hence everywhere. A bounded affine function is constant, a contradiction. This uses the fixed positive auxiliary variance ρ, not a non-Gaussian scaling limit of the critical spin field. The function v_ρ is bounded and measurable; since A_0 is finite almost surely,
κ=E v_ρ(A_0)>0.
Translation invariance then proves AC18 uniformly over finite sources.

The convolution multiplier of C−dI is continuous. Since
B̂(k)=λ+2βΣ_i cos k_i≤α,
its minimum is attained at k=0 and equals α^{-1}−d. The source inequality consequently gives
δ=α^{-1}−d≥κ>0.
Equivalently one can test the inequality on large approximate constant source blocks. This gap belongs to r; it is not a mass gap for the critical spin, a spatial transfer gap for shear stress, or an assumption about the target CFT spectrum.

## 4. Infinite tails and the correct finite conditional density

At each fixed mesh the actual matrix M has finitely many nonzero rows and columns. Choose finite I containing all of them. Outside coordinates are constant under the proposed flow. For x∈I,
c_x^out=Σ_{y∉I}C_xy φ_y
is absolutely convergent almost surely: its expected sum of absolute values is finite by the exponential ℓ¹ kernel bound and uniform one-site first moments. Higher finite Lp convergence follows by Minkowski. Thus the outside linear coefficient in AC20 is legitimate.

The conditional density derivation can be made directly from the infinite-state IBP, as the author does:
1. Multiply a smooth compact test of z=φ_I by a smooth bounded outside cylinder function. Differentiation in x∈I does not differentiate the outside factor.
2. Integrability of r_x times the compact inside test permits extension from outside cylinders to arbitrary bounded outside-measurable multipliers.
3. After disintegration, choose a countable dense family of compact smooth tests to obtain the identity on one almost-sure outside set, and then extend to every such test.
4. On this set the conditional finite measure satisfies
   ∂_xν_out=−(C_II z+c^out−tanh z)_xν_out
   as a distribution.
5. Multiplication by the smooth function e^{S_I} gives a locally finite distribution with every first derivative zero. Such a distribution on connected R^I is a constant multiple of Lebesgue measure. The conclusion also follows by local mollification.
6. C_II≥α^{-1}I and the at-most-linear log cosh terms make e^{-S_I} integrable, so the constant is its inverse partition function.

This specifically yields the restriction C_II of the infinite inverse kernel, together with c^out. Using (B_II)^{-1}, dropping c^out, or taking a formal infinite product density would not prove invariance of the prescribed auxiliary state. None of those replacements occurs.

The conditional action has the correct sign:
S_I=(1/2)z^TC_II z+(c^out)^Tz−Σ log(2cosh z_x),
so its gradient is precisely r_I with the outside held fixed.

## 5. Global flow, measurability and exact stationarity

At fixed a and outside data, the ODE is
dot z=M_I∇S_I(z).
Its Jacobian has norm at most ||M_I||(||C_II||+1), a finite number for each mesh. Therefore it has a unique global flow for positive and negative times. The standard finite-dimensional parameter dependence also makes it jointly measurable in the outside coefficient c^out, initial z and time, so the conditional maps assemble into a legitimate map of the infinite probability space.

Because M_I is skew and the Hessian of S_I is symmetric,
$$
\frac d{ds}S_I(z_s)=0,\qquad
\operatorname{div}(M_I\nabla S_I)=0.
$$
The time-s map is a C¹ diffeomorphism with determinant one, and its action weight is unchanged. Hence it preserves the normalized finite conditional measure. Its fixed outside coordinate then gives preservation of the complete original auxiliary law for every real time.

No mesh-uniform ODE Lipschitz constant is asserted or needed. The later uniform estimate uses exact stationarity, not a Gronwall estimate with an a-dependent exponential. Coercivity also makes each fixed-outside trajectory remain in a bounded action level set. Degeneracy of the skew matrix does not obstruct the proof: the construction uses a constant Poisson matrix and does not require a symplectic inverse.

Since M1=0 and M^T=−M, Σ_I dot φ_x=0. This is only the stated auxiliary-coordinate conservation; it does not define a continuous ±1 spin flow.

## 6. Correct source order and uniform time integration

For Y_a(f)=b_a f_a^TCφ, differentiating along dotφ=Mr gives
$$
\dot Y_a=b_a f_a^TCMr
=-b_a r(MCf_a).
$$
The order MC is forced by this calculation. It cannot be replaced by CM or by M. The source MCf_a is supported inside I, so score completion is not even necessary for this particular pairing.

Write the smooth shift extension C_af(z)=Σ_u C_u f(z+au). Its derivative norm is at most ρ^{-1}||∇f||∞. Every M row has sum zero, finitely many edge coefficients O(a^{-1}), and its source difference is O(a). There are O(a^{-3}) active rows. Thus
||MCf_a||_2≤Ca^{-3/2}||∇f||∞
with a constant depending only on the fixed loop source and auxiliary parameter. No microscopic field has been Taylor-expanded.

AC11 and exact stationarity provide the same Lp velocity bound at every real time. Pointwise,
sup_{|s|≤T}|Y_s−Y_0|≤∫_{-T}^T|\dot Y_t|dt;
Minkowski yields AC2, absorbing the factor two. The resulting constant is independent of T, hence the growing-time statement AC4 is valid as written. It concerns finite T_a at each mesh, with (1+T_a)|b_a|a^{-3/2}→0; there is no exchange with an infinite-time limit.

For AC25, put w=v_h·∇f. The existing uniform smooth-source expansions give
MCf_a=(α^{-1}w)_a+O_S(a²).
Using the exact covariance C−dI, another smooth expansion of C, and Riemann sums yields
$$
a³b_a^{-2}\operatorname{Var}(\dot Y_a|_0)
\longrightarrow
\frac{\delta}{\alpha²}\int w².
$$
The formula presupposes b_a≠0 where it is divided out, which holds for the target pure power with c>0. The coefficient is strictly positive when w is not identically zero. This concerns initial speed only; temporal cancellation forbids inferring a fixed-time displacement lower bound.

## 7. Hermite topology and spin endpoint law

For the specified three-dimensional Hermite basis,
||∇h_n||∞²≤C||h_n||_{H³}²≤Cλ_n³.
Therefore the velocity estimate summed with λ_n^{-12} gives Σ_nλ_n^{-9}<∞. Its degeneracy at degree |n| is quadratic, so convergence is ample.

The finite-dimensional flow changes finitely many φ coordinates, and C maps each such coordinate change to an exponentially decaying lattice profile. Thus the path of Y differences is continuous in the stated H_-6 space. The Bochner integral of its velocity is legitimate; applying Minkowski in L²(H_-6) to its total variation proves AC26, including the supremum over the time interval.

The endpoint Gaussian difference Y−Φ has covariance C. The sampled H² inequality gives
E||Y−Φ||_-6²≤Cb²a^{-3}Σ_nλ_n^{-10},
proving AC27 in the same topology. This step uses neither a spin-field limit nor tightness.

The common-uniform construction is also exact. Sample φ from the original auxiliary law and independent U_x; threshold the same U_x using tanh φ_s at every time. Since φ_s has the same auxiliary law and U remains independent of φ_s, each pair (σ_s,φ_s) has the original HS joint law. Consequently every σ_s has the specified original critical free NN Ising distribution. Its Gaussian difference Cφ_s−σ_s has the correct covariance and independence from σ_s as a property of that endpoint law; no cross-time independence follows or is used.

The endpoint triangle inequality proves AC3, with two Gaussian terms and the continuous auxiliary displacement. It is correctly an O((1+T)|b|a^{-3/2}) estimate, even though σ_s=σ_0 at s=0 exactly. The spin threshold process need not have a uniform-in-time norm estimate, and the manuscript claims none.

Finite lists of possibly mesh-dependent times satisfy AC29 by the elementary Lipschitz bound for a real characteristic phase. Polynomial mixed-time comparison uses M and Hölder; the endpoint marginals supply all required original moments without any independence assumption. AC30 is the separately justified unconditional two-field estimate:
L² displacement O((1+|s|)|b|a^{-3/2}) times original field L² O(|b|a^{-5/2}).
Its fixed-time target power is a^{2−2Δ}→0. The broader growing-time polynomial claim is not inferred from this product unless its own rate vanishes.

## 8. Secant identity and the mechanism boundary

For one oriented edge with s=φ_x,t=φ_y,
$$
D_U(s,t)-[t m(s)-s m(t)]
=[t m(t)-2U(t)]-[s m(s)-2U(s)].
$$
The weighted edge sum of this exact site gradient vanishes by the row sum M1=0. This checks the factor two and the orientation in AC31.

Integration by parts gives
D_U(s,t)=∫_s^t(2r−s−t)m'(r)dr.
Subtracting m' at the midpoint and using ||m''||∞≤2 gives |D_U|≤|t−s|³/3. The alternative |D_U|≤4|t−s| follows from |m|≤1 and |U(t)−U(s)|≤|t−s|. The neighboring Gaussian increment has strictly positive fixed variance, so this cubic estimate supplies no power of mesh. The O(a^{-4}) direct triangle count is therefore only a failure budget, not a claimed critical estimate.

The distinction relevant to the main task is maintained throughout:
- The actual linear auxiliary transport Mφ has its unclosed complete potential term.
- The nonlinear full-action velocity M(Cφ−tanhφ) is exactly measure-preserving, but AC2 makes its target-scale field displacement vanish.
- Its nonzero contact-scale initial speed does not produce nonzero limiting geometric transport.
- No common nonzero physical Ward amplitude, scalar trace/Weyl estimate, SCT connecting-region estimate or full conformal field limit has been obtained.

All these limitations are needed for the stated theorem and are present in the author manuscript. The review approves AC1–AC32 with precisely these boundaries.

## 9. Supplemental review of the finite original-spin kernel, AC28a–c

This supplement was read after the initial AC1–AC32 review. Only the newly added subsection in §7 was rechecked; none of the previous checks or tests was repeated. **AC28a–c are approved.**

The covariance of the finite Gaussian pair is exactly
$$
\operatorname{Cov}\binom{\zeta_I}{\eta_I}
=
\begin{pmatrix}B_{II}&I_I\\ I_I&C_{II}\end{pmatrix},
\qquad \eta=C\zeta.
$$
The two diagonal blocks are restrictions of the actual infinite covariance kernels. The off-diagonal block is (BC)_{II}=I_I, not a truncated product B_II C_II. Thus the block matrix is automatically positive semidefinite as a true finite Gaussian marginal. Sampling it does not truncate the inverse kernel.

Conditioning on the full original spin configuration makes this pair independent of σ. The formulas
φ_I=(Bσ)_I+ζ_I and
c^out=σ_I+η_I−C_IIφ_I
then reproduce exactly the initial finite coordinates and outside coefficient of the full auxiliary construction. The second equality is simply the I restriction of Cφ=σ+η with its inside contribution subtracted. Since B has range one, the spin input is confined to I and its NN collar. Contributions of distant spins cancel; the remaining long Gaussian correlations are encoded in the fixed finite covariance C_II.

The common-uniform reconstruction is legitimate even though the finite algorithm starts from σ rather than from φ. In the original lifted coupling, conditional on (σ,φ), U_x is uniform on [0,p_x] for σ_x=+1 and on [p_x,1] for σ_x=−1, independently across x, where p_x=(1+tanhφ_x)/2. This depends only on σ_x and φ_x. Adding independent V_x and using the two interval maps in the manuscript therefore produces the exact conditional law after the Gaussian pair has been sampled. It remains exact after the unneeded outside auxiliary coordinates are integrated out.

The finite algorithm can thus be completed to the original global lifted coupling without changing any of its used variables. It updates only σ_I and reads only the finite NN collar. Its initial and final full spin marginals are the original μ. Since exterior spins are fixed, stationarity disintegrates to invariance of μ's conditional law inside I. No artificial spin equilibrium measure is introduced.

Finally the lifted transformation is (φ,U)↦(Θ_sφ,U), an invertible measure-preserving map with inverse s↦−s. Changing variables in
E[F(σ_0)G(σ_s)]
gives
E[F(σ_{-s})G(σ_0)],
which is exactly
$$
\langle F,K_sG\rangle_\mu
=
\langle K_{-s}F,G\rangle_\mu.
$$
Hence K_s^*=K_{-s}, and (K_s+K_{-s})/2 is reversible. A Markov semigroup law for the projected spin kernels is not used or supplied: composition resamples the conditional lift, and obtaining a group or semigroup after projection would need an additional closure property of the spin observable subspace. The result is the stated finite family of original-Ising kernels and its common lifted coupling, with the already reviewed field-displacement bounds.


