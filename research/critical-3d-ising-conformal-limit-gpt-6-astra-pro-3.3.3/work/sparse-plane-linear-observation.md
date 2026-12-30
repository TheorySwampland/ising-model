# Sparse plane reveals: linear approximation and the same-law noise limit

Date: 2026-10-07. This continues the actual prediction result of unit 2 at the fixed commit [8f1c8991fef2bbb57c8de0a54c35ba5771723568](https://github.com/TheorySwampland/ising-model/commit/8f1c8991fef2bbb57c8de0a54c35ba5771723568). Its [plane-erasure-prediction.md](https://github.com/TheorySwampland/ising-model/blob/8f1c8991fef2bbb57c8de0a54c35ba5771723568/research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction.md), blob d1e40c252d13799ff195ee4cc7b4b3605e201708, and its complete independent review, blob bfc3983b36f57c13284ab5d98d9182a5d635d7e5, were read in full. The finite projection lower bound and the actual critical clearing-to-prediction result belong to that source. The new deductions below concern an explicit approximation to the true posterior, the joint limit of linear reveal statistics, and a continuum posterior bound which does not require convergence of complete microscopic likelihoods.

All observations here are exact independent spin reveals. Their strength α is neither the spatial heat time of the peer heat certificate nor the Brownian observation time of [GF](markov-gaussian-observation.md). No fixed-power law F, Gaussian spin law, complete boundary recovery, or strict non-Gaussian amplitude is proved.

## 1. Exact finite approximation

Let μ be a zero-field finite ferromagnetic Ising measure at finite couplings, let U=Σ_x w_xσ_x with w_x≥0, and let Π be a finite observation set. Independently reveal each z∈Π with probability π_z∈[0,1]. The complete record is (B,σ_B), including the mask. Write

\[
F_z=E[U\sigma_z],\quad
M=E[U\mid B,\sigma_B],\quad
T=\sum_{z\in\Pi}{\bf1}_{z\in B}F_z\sigma_z,
\tag{SL1}
\]
\[
A=\sum_z\pi_zF_z^2,\qquad
D=\sum_{z\ne v}\pi_z\pi_vF_zF_vG(z,v),\qquad P=E M^2.
\tag{SL2}
\]

Thus D≥0 is an off-diagonal second-moment sum, not a fourth cumulant or a deletion loss. All expectations include the independent mask when appropriate. Then

\[
E[UT]=E[MT]=A,\qquad E T^2=A+D,\qquad
\frac{A^2}{A+D}\le P\le A.
\tag{SL3}
\]

Fractions are set to zero when A=0, in which case all the quantities vanish. In particular,

\[
\boxed{0\le E|M-T|^2=P-A+D\le D,}
\tag{SL4}
\]
\[
\boxed{E|M-bT|^2=P-\frac{A^2}{A+D}
\le\frac{AD}{A+D},\qquad b=\frac A{A+D}.}
\tag{SL5}
\]

These are errors for the true nonlinear posterior, with its original marginal denominator. If L_B is the best linear predictor from the actually revealed spins for each fixed mask, then

\[
0\le E|M-L_B|^2\le\frac{AD}{A+D}.
\tag{SL6}
\]

The coefficients of L_B may depend on the mask. They need not be the fixed coefficients used in T.

**Proof.** The two exact moments in SL3 follow by expanding the independent Bernoulli variables. Measurability gives E[MT]=E[UT], and Cauchy–Schwarz gives the lower bound. For the upper bound, reveal a fixed mask in a deterministic order. The DSS two-pin bound [GF10–GF11](markov-gaussian-observation.md#3-dss-supplies-a-single-site-variance-factor), including limits of arbitrary background fields which pin previously revealed spins, bounds the half-jump of the conditional mean of U at site z by F_z. Each binary martingale variance increment is v_zd_z²≤F_z². Summing and averaging the independent mask gives P≤Σπ_zF_z². This is the inherited erasure-dose estimate, and agrees with the uniform-mask current union proof in peer (3). It does not require a new assumption about conditional mixed-field monotonicity. Expansion of the squares proves SL4–SL5. Conditional linear projection contains bT as an admissible predictor for every mask, proving SL6.

For

\[
\kappa_\pi=\max_z\sum_{v\ne z}\pi_vG(z,v),
\]

symmetry and 2F_zF_v≤F_z²+F_v² give D≤κ_πA. Thus P≥A/(1+κ_π). This is the inhomogeneous-mask version of the peer's finite bound. Positivity of the source coefficients is material: the same DSS argument for a signed source gives Σ_x|w_x|G(x,z), which cannot in general be replaced by F_z.

### Selected-scale consequence without a power-law premise

For the selected actual scales, fixed positive block or smooth source shapes, and reveal probabilities of peer (7)–(10), normalize U to variance one. The peer's source and plane-row estimates give A≤C_fλ and κ_π≤Cλ for 0<λ≤1. Therefore

\[
E|M-T|^2\le C_f\lambda^2,\qquad
E|M-L_B|^2\le C_f\lambda^2.
\tag{SL7}
\]

For the specified nonzero sources the peer supplies P≥c_fλ at small λ. Hence the squared error relative to this explained variance is O_f(λ). This refers to linearity in the **revealed** spins, averaged over the mask. It is not an estimate for the full-plane nonlinear residual in LP, a statement about every mask, or an assertion of saturation as λ increases. The critical source/row inputs in this corollary are credited to the peer and to the already published [SQ13–SQ15](square-root-plane-contacts.md).

## 2. Two-point hypotheses and observation scaling

For the rest of the note assume the actual critical free-state hypotheses used in [LP](linear-plane-projection.md):

\[
G(x)\le C(1+|x|)^{-p},\qquad 1<p=2\Delta<2,
\tag{SL8-P}
\]
and, along one specified real sequence a↓0,
\[
c^2a^{-p}G(x)\longrightarrow |ax|^{-p}
\quad\text{locally uniformly away from }ax=0,
\qquad c>0\text{ fixed}.
\tag{SL8-R}
\]

Let

\[
\Phi_a(f)=ca^{3-\Delta}\sum_x\sigma_xf(ax),\qquad
\tau_a(h)=ca^{2-\Delta}\sum_{z\in\mathbb Z^2}\sigma_{(0,z)}h(az).
\tag{SL9}
\]

Fix any already chosen joint law limit (Φ,τ) of these two actual arrays along the same sequence or a subsequence of it. No uniqueness of this law is asserted. The plane field is kept as the actual joint plane array; the argument does not need to identify its full sigma-field with all microscopic plane information.

The uniform two-point bound implies joint tightness in the strong Schwartz duals. Indeed the covariance sums are bounded by fixed Schwartz seminorms in dimensions three and two; p<2 makes the plane kernel locally integrable. Nuclear Hilbert embeddings give tightness, as in the existing scalar and plane constructions. The ordinary Wick bound applied to absolute test coefficients gives uniform bounds of every fixed even moment, so the fixed-test moments used here are uniformly integrable. Riesz convergence of the two-point sums follows by cutting out a small diagonal neighborhood and then using SL8-R; its plane diagonal contribution is O(a^{2-p}), and the remaining neighborhood contributes O(ε^{2-p}). In particular,

\[
E[\tau(h)\tau(k)]=\iint h(z)k(y)|z-y|^{-p}\,dz\,dy,
\quad E[\Phi(f)\tau(h)]=\int v_f(z)h(z)\,dz,
\tag{SL10}
\]

where f is compactly supported at a positive distance from the plane and

\[
v_f(z)=\int_{\mathbb R^3}f(t,y)(t^2+|y-z|^2)^{-p/2}\,dt\,dy.
\tag{SL11}
\]

The function v_f is smooth on the whole plane. For nonzero f≥0 it is strictly positive. The second identity in SL10 only uses this separated geometry.

Fix a nonzero nonnegative ρ∈C_c^∞(R²) and a strength α>0. Reveal plane sites independently with

\[
\pi_{a,z}=1-\exp\{-\alpha c^2a^{2-p}\rho(az)\}.
\tag{SL12}
\]

There are finitely many possible reveals at each a. Define the linear record distribution

\[
Z_a(h)=\frac{a^\Delta}{\alpha c}
\sum_z{\bf1}_{z\in B_a}\sigma_{(0,z)}h(az).
\tag{SL13}
\]

The exact probability in SL12 remains in every finite posterior. It is only in limits that its first-order expansion is used.

## 3. Stable Gaussian noise for the linear record

Let W_ρ be the centered Gaussian distribution on R² with covariance
E[W_ρ(h)W_ρ(k)]=∫ρhk. It is independent of the **whole** joint law (Φ,τ). Then, for every already fixed joint limit in §2,

\[
\boxed{(\Phi_a,\tau_a,Z_a)\ \Rightarrow\
(\Phi,\tau,Z_\alpha),\qquad
Z_\alpha(h)=\tau(\rho h)+\alpha^{-1/2}W_\rho(h).}
\tag{SL14}
\]

The convergence uses the same sequence defining the joint law; it does not select another spin law. It holds in the product of the strong Schwartz duals.

**Proof.** Conditional on all spins, center the independent Bernoulli variables. For a fixed test h, the centered noise has deterministic conditional variance

\[
\frac{a^p}{\alpha^2c^2}
\sum_z\pi_{a,z}(1-\pi_{a,z})h(az)^2
\longrightarrow\alpha^{-1}\int\rho h^2.
\tag{SL15}
\]

The sum of third absolute conditional moments is at most
C_{α,c,ρ,h}a^{3Δ}a^{2-p}a^{-2}=C_{α,c,ρ,h}a^Δ→0. The characteristic-function remainder is therefore uniform in every spin configuration. Applying the same calculation to finite linear combinations proves factorization against every bounded spin-measurable random variable; hence the limiting Gaussian field is independent of the whole joint spin/plane field.

The noise is supported in one fixed compact set. For s>1 its expected H^{-s}(R²) norm squared is uniformly bounded, since the centered Bernoulli covariances are diagonal and the H^{-s} norm of a point mass is translation invariant and finite. Compact support and the compact embedding into a slightly weaker negative Sobolev space imply tightness in S'(R²). This proves a single field limit, not just separate scalar Gaussian factors.

The conditional mean in SL13 is τ_a(ρh)+τ_a(e_ah), where all fixed smooth seminorms of e_a on the observation support are O(a^{2-p}). SL8-P bounds its variance by O(a^{4-2p}), uniformly with a fixed test seminorm. The same nuclear compactness argument makes this error vanish in the strong dual. Slutsky and the uniform conditional characteristic functions prove SL14. This proof controls linear statistics of the record. It does **not** assert convergence of the complete record likelihood or the complete microscopic posterior.

## 4. The original target and the explicit approximation have a joint limit

Take a fixed nonzero nonnegative f∈C_c^∞ at positive distance from the plane, and set X_a=Φ_a(f). Write F_{a,z}=E[X_aσ_(0,z)], and use M_a,T_a^F,A_a,D_a as in SL1–SL2 with the probabilities SL12. All finite-source statements first pass from free outer boxes to the prescribed infinite state at fixed a: finite spin atoms have positive limiting probabilities by finite energy, so the exact posterior sums converge before a varies.

SL8-P/R and separated Riemann sums give, uniformly on the observation support,

\[
c a^{-\Delta}F_{a,z}\longrightarrow v_f(az).
\tag{SL16}
\]

Let

\[
I_f=\int\rho(z)v_f(z)^2\,dz>0,\qquad
J_f=\iint\rho(z)v_f(z)\rho(y)v_f(y)|z-y|^{-p}\,dz\,dy>0.
\tag{SL17}
\]

Both are finite because the observation support is compact and p<2. The exact finite moments then imply

\[
A_a\to\alpha I_f,\qquad D_a\to\alpha^2J_f,
\tag{SL18}
\]
\[
\boxed{(\Phi_a,\tau_a,T_a^F)\Rightarrow
(\Phi,\tau,\alpha\tau(\rho v_f)+\sqrt\alpha W_\rho(v_f)).}
\tag{SL19}
\]

In SL19 any compact smooth extension equal to v_f on the observation support defines W_ρ(v_f). To verify replacement of F_{a,z}, write its error as a^{Δ}o(1) uniformly on that support. Its centered mask variance is o(1) by the diagonal calculation SL15; the spin-dependent mean variance is o(1) by the plane covariance bound. For D_a, use the same uniform replacement, remove a small plane diagonal neighborhood using p<2, and apply SL8-R elsewhere. The omitted diagonal Σπ_{a,z}²F_{a,z}² is O(a^{2-p}) and vanishes.

Consequently, for each fixed α>0,

\[
\frac{\alpha I_f^2}{I_f+\alpha J_f}
\le\liminf_a E M_a^2\le\limsup_a E M_a^2
\le\alpha I_f,
\tag{SL20}
\]
\[
\limsup_a E|M_a-T_a^F|^2\le\alpha^2J_f,
\quad
\limsup_a E|M_a-L_{B_a}|^2
\le\frac{\alpha^2I_fJ_f}{I_f+\alpha J_f}.
\tag{SL21}
\]

These estimates do not assert that M_a itself has a unique limit. They do show its exact leading weak-strength variance: after the ordered mesh liminf or limsup, division by α tends to I_f as α↓0. Strength is fixed while taking the mesh limit.

## 5. The true continuum noisy-plane posterior: a bound without likelihood convergence

Let X=Φ(f) and let ℱ_α be generated by the entire linear record field Z_α of SL14. Define m_α=E[X|ℱ_α]. Then

\[
E m_\alpha^2\le\alpha I_f.
\tag{SL22}
\]

For every bounded continuous cylinder function q of Z_α, joint convergence and uniform integrability give
E[Xq(Z_α)]=lim E[X_aq(Z_a)]=lim E[M_aq(Z_a)]. Thus
|E[Xq]|²≤αI_f E q², by the finite upper bound in SL3 and SL18. Bounded continuous cylinders are dense in L² of the law of this Schwartz distribution: take a countable separating test family, then finite-dimensional bounded continuous approximations and conditional expectations. Taking the variational supremum proves SL22. No complete microscopic likelihood, posterior convergence, or conditional-sigma-field convergence has been assumed.

For the full linear projection, work in H=L²(ρ(z)dz) and define the positive bounded operator

\[
(C_\rho h)(z)=\int |z-y|^{-p}h(y)\rho(y)\,dy.
\tag{SL23}
\]

Schur's bound is finite because ρ has compact support and p<2. Fixed smooth tests are dense in H, and SL10 extends Z_α continuously in L² to H, with covariance C_ρ+α^{-1}I and cross vector v_f. Its complete linear predictor is therefore

\[
\ell_\alpha=Z_\alpha\bigl(\alpha(I+\alpha C_\rho)^{-1}v_f\bigr),
\quad Q_\alpha=E\ell_\alpha^2
=\alpha\langle v_f,(I+\alpha C_\rho)^{-1}v_f\rangle_H.
\tag{SL24}
\]

This is a Hilbert-space projection identity, with no Gaussian premise about X or τ. Positivity of the noise covariance makes the inverse bounded. Combining it with SL22 gives the complete nonlinear improvement bound

\[
\boxed{0\le E|m_\alpha-\ell_\alpha|^2
\le\alpha^2\langle v_f,C_\rho(I+\alpha C_\rho)^{-1}v_f\rangle_H
\le\alpha^2J_f.}
\tag{SL25}
\]

The scalar lower bound in SL20 also holds for E m_α² by testing the single statistic αZ_α(v_f). Hence both the actual microscopic posterior and the actual continuum noisy-plane posterior have the same first-order weak-strength explained variance, even though equality of the two full posterior limits is not established.

## 6. Consequences and remaining input

SL14 and SL22–SL25 hold throughout 1<p<2 under the stated actual two-point hypotheses and for every already fixed joint law. They do not rely on a finite-strength complete plane-likelihood convergence theorem in a narrower exponent range. The upper dose and projection argument remain attributed to their finite Ising sources; the additional step is stable convergence of the linear record followed by a variational posterior bound.

The peer's positive erasure prediction is a valid actual-model result. At weak strength it can be approximated, to the explicit squared error above, by linear statistics of the revealed spins. In the Riesz branch those statistics become a plane field plus independent Gaussian noise. Positive explained variance of a bulk source is compatible with a Gaussian spin/plane law; SL24 then already gives the entire continuum posterior. For a non-Gaussian law, a strict improvement over SL24 remains possible, and SL25 bounds it rather than proving that it vanishes.

Nothing here bounds the full-plane residual M−L from LP by zero, identifies all microscopic plane information with a continuum trace, or proves a nonzero cubic witness. The independent mask remains in the finite record, and the full nonlinear conditional expectation retains its exact denominator. The small-strength comparison cannot be extrapolated to complete recovery by exchanging strength and mesh limits.

The complete [non-author review](review-sparse-plane-linear-observation.md) approves SL1–SL25, all moment passages and the stated limit order. Its frozen hash binds the candidate before this final status sentence was replaced; every mathematical statement and proof is unchanged.
