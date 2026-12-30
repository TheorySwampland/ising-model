# Conditional-law preservation under covariance-row pruning

2026-10-07. Ising 3.3.3. Root author theorem, accepted after complete independent non-author review. This note extends the already proved CR deletion estimate from spin-linear targets to Lipschitz functions of such targets and then to their conditional probability laws in explicitly stated weak metrics. It does not identify the retained spin record with finitely many continuum observations.

The dependency is [CR1–CR30 at 039ece10](https://github.com/TheorySwampland/ising-model/blob/039ece100963c83ee62a17f93c3b258c1e325609/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/covariance-row-pruning.md), with its complete independent review at the same commit. Its finite normalized pin inequality is original Ding–Song–Sun, as reconstructed in published TR. The coupling step below is proved directly for finite ferromagnets. No new external analytic theorem is assumed.

## 1. A normalized pin bound for nonlinear target functions

Let μ be a finite zero-field ferromagnetic pair Ising measure with finite couplings on a vertex set V. Let

\[
X_k=\sum_{x\in V}w_{k,x}\sigma_x,\qquad
X_k^{\rm abs}=\sum_x|w_{k,x}|\sigma_x,
\qquad F^{\rm abs}_{k,i}=E_\mu[X_k^{\rm abs}\sigma_i].
\tag{BL1}
\]

The coefficients may be signed. Suppose a real function Φ on R^m obeys

\[
|\Phi(u)-\Phi(v)|\le\sum_{k=1}^m l_k|u_k-v_k|,
\qquad l_k\ge0.
\tag{BL2}
\]

Fix any common pattern P on sites other than i. The conditional laws with σ_i=+1 and σ_i=−1 have an ordered coupling (σ^+,σ^−), with σ^+_x≥σ^−_x for all x. To construct it, update the same unpinned site in both configurations using the same uniform random number. The heat-bath probability of a plus spin is increasing in every neighboring spin because each coupling is nonnegative. Common pins, even when they have mixed signs, preserve that order; the different pin at i has the required order. Start with ordered configurations. Finite irreducibility and a stationary subsequential limit of the joint finite chain give an ordered coupling of the two required stationary laws. No coupling of different infinite-volume states is used.

In this coupling,

\[
E|X_k(\sigma^+)-X_k(\sigma^-)|
\le\sum_x|w_{k,x}|\big(E\sigma_x^+-E\sigma_x^-\big)
\le2F^{\rm abs}_{k,i}.
\tag{BL3}
\]

The last inequality is exactly the original DSS normalized pin bound with the original zero-field covariance, valid after P. Consequently the half jump for Ψ=Φ(X_1,…,X_m) satisfies

\[
\left|\frac{E[\Psi\mid P,\sigma_i=+1]
                 -E[\Psi\mid P,\sigma_i=-1]}2\right|
\le F_i^Z,
\qquad
Z=\sum_{k=1}^m l_kX_k^{\rm abs},\quad F_i^Z=E[Z\sigma_i].
\tag{BL4}
\]

No monotonicity of Φ or of the signed X_k is required. The ordered coupling is used for the underlying spins before taking coefficient absolute values. Ψ need not have zero mean.

## 2. Exact finite posterior budgets

Use CR's independent original indicators ξ_i of probabilities π_i, original mask B, symmetric nonnegative majorant K, row variables Y_i=Σ_{j≠i}ξ_jK_{ij}, and retained set T={i∈B:Y_i≤q}. Assume m=max_i EY_i<q, put δ=q−m>0 and v=max_i Var(Y_i). Here δ is a row margin, not a fourth-cumulant defect. Set Π=diag(π_i) and let G_I be the original observed covariance matrix. Write

\[
M_B^\Psi=E[\Psi\mid B,\sigma_B],\qquad
M_T^\Psi=E[\Psi\mid T,\sigma_T].
\]

The complete original mask is spin independent, so E[Ψ|B,σ_T]=E[Ψ|T,σ_T]. Reveal the deleted spins after all retained spins. The exact binary regression formula and martingale orthogonality, using BL4 for every previous pin pattern, give

\[
E|M_B^\Psi-M_T^\Psi|^2
\le\sum_i P(i\in B\setminus T)(F_i^Z)^2
\le\frac v{\delta^2}\sum_i\pi_i(F_i^Z)^2
\le\frac v{\delta^2}\operatorname{Var}_\mu(Z)
             \|\Pi^{1/2}G_I\Pi^{1/2}\|.
\tag{BL5}
\]

The last step is CR's genuine rank-one covariance Cauchy–Schwarz inequality, applied to the positive coefficient source Z. The retained indicators are not treated as independent. Revealing from the empty set and summing single-site conditional variances also give

\[
E|M_B^\Psi-E\Psi|^2,\quad
E_B\mathcal E_T(M_T^\Psi,M_T^\Psi)
\le\operatorname{Var}_\mu(Z)\|\Pi^{1/2}G_I\Pi^{1/2}\|.
\tag{BL6}
\]

This is a nonlinear-target extension of the finite CR estimate, not an assertion that Ψ is spin linear. Adding a constant to Φ changes neither side of BL5 nor the two quantities in BL6.

## 3. Actual critical application on all real scales

Keep CR's fixed nonzero nonnegative smooth compact plane profile ρ, its actual infinite-state covariance norm λ_N, and ε_N=log(2+N)/λ_N. Its independently audited actual inputs give λ_N/N^{1/3}→∞ and ε_N→0 for all real N→∞. For an independent mask with π_i≤αρ_i/λ_N, take q=1/2 and a fixed 0<α≤α_0(ρ) so that m≤1/4. The same mask rule is used in every finite free outer box H.

Let X_{k,N,H} be finitely supported spin-linear sources in H and form Z_{N,H}=Σ_k l_kX_{k,N,H}^{abs}. CR gives v≤C_ραε_N and the weighted covariance norm≤α. Therefore

\[
\boxed{
E|M_B^\Psi-M_T^\Psi|^2
\le C_\rho\alpha^2\varepsilon_N
       \operatorname{Var}_H(Z_{N,H}),
\qquad
E|M_B^\Psi-E\Psi|^2,\ E\mathcal E_T(M_T^\Psi,M_T^\Psi)
\le\alpha\operatorname{Var}_H(Z_{N,H}).}
\tag{BL7}
\]

These constants do not depend on Φ, m, N or H once its Lipschitz weights and source variance are kept on the right side. There is no bulk/plane separation hypothesis, power upper hypothesis (P), Riesz hypothesis (R), or presumed field limit. Signed sources require the displayed absolute-coefficient envelope.

If Var_H(X_{k,N,H}^{abs})≤s_k², the ordinary L² triangle inequality gives

\[
\operatorname{Var}_H(Z_{N,H})^{1/2}
\le\sum_{k=1}^m l_ks_k.
\tag{BL8}
\]

Each finite positive source may in particular be divided by its actual infinite-state standard deviation, giving s_k=1 uniformly in H. This is a variance normalization, not the fixed pure power requested in the original problem. More general common normalizations are permitted whenever their stated envelope bounds are proved.

## 4. Entire conditional laws of a countable declared observable

Consider a countable family X_{k,N,H} for which the deterministic finite constants s_k above hold uniformly in N,H. Choose a_k>0 with

\[
\sum_{k\ge1}a_k\le1,\qquad S:=\sum_{k\ge1}a_ks_k<\infty.
\tag{BL9}
\]

For example a_k=2^{-k}/(1+s_k) works. Define the declared observable and its fixed compact state space by

\[
Y_{N,H}=(\tanh X_{k,N,H})_{k\ge1}\in\mathcal K=[-1,1]^{\mathbb N},
\qquad d(y,y')=\sum_{k\ge1}a_k|y_k-y_k'|.
\tag{BL10}
\]

This metric induces the product topology and makes K compact. A direct proof truncates to finitely many coordinates so that the remaining metric diameter is small, then uses a finite grid for those coordinates. Completeness follows coordinatewise from the positive a_k and the summable tail.

Let L be all real functions f on K with f(0)=0 and Lipschitz constant at most one for d. In particular |f|≤1. Let P_B and P_T be the conditional probability laws of Y given (B,σ_B) and (T,σ_T), on the same finite-model probability space. For f∈L, truncate its arguments after m coordinates to get f_m. Its uniform error is at most Σ_{k>m}a_k. Since tanh is one-Lipschitz, f_m(tanh X_1,…,tanh X_m,0,…) satisfies BL2 with l_k=a_k. BL7–8 and conditional-expectation contraction therefore give, on taking m→∞,

\[
E\left|\int f\,d(P_B-P_T)\right|^2
\le C_\rho\alpha^2\varepsilon_NS^2
\quad\hbox{for every }f\in L.
\tag{BL11}
\]

The bound is uniform over the whole class. To pass to a supremum chosen after the record, more is needed than this pointwise statement. The class L has, for each η>0, a finite uniform η-net f_1,…,f_{M_η}. Indeed, its uniformly bounded values on a finite sufficiently fine metric grid admit finitely many quantizations; equal quantizations differ by at most η everywhere by the Lipschitz bound. Choose one representative from each nonempty quantization class. No dependence on N,H or the observed record enters this finite net.

Define the bounded Lipschitz discrepancy

\[
\mathcal D(P,Q)=\sup_{f\in L}\left|\int f\,d(P-Q)\right|.
\tag{BL12}
\]

It is a metric for weak probability convergence on the compact declared state space. For example, uniformly approximating each continuous function by Lipschitz functions on a finite grid proves that convergence of this discrepancy is equivalent to weak convergence; a finite net for L gives the reverse uniform step. The finite nets also make its supremum measurable.

The elementary bound D≤2η+max_j|∫f_j d(P_B−P_T)| gives

\[
\boxed{
E\mathcal D(P_B,P_T)^2
\le8\eta^2+2M_\eta C_\rho\alpha^2\varepsilon_NS^2.}
\tag{BL13}
\]

First let N→∞ through all real scales, uniformly in H, with η fixed; then η→0. This proves

\[
\boxed{\sup_H E\mathcal D(P_{B,N,H},P_{T,N,H})^2\longrightarrow0.}
\tag{BL14}
\]

It is preservation of the entire conditional law of the declared Y in this fixed weak metric. It is stronger than checking only one posterior mean or a preassigned finite test list. It supplies neither total variation of microscopic conditional laws nor information-theoretic equivalence of the full experiments. No rate for M_η or uniform bound for arbitrary growing-complexity losses is asserted.

## 5. Bayes decisions and ordinary finite-dimensional target laws

For any finite or countable action set A, let a deterministic bounded loss l(a,y) be one-Lipschitz in y for every a. Its conditional Bayes value is the infimum of ∫l(a,y) dP over a, a measurable infimum for countable A. Constants l(a,0) cancel when comparing P_B to P_T, so its difference is at most D(P_B,P_T). Since the retained experiment is a measurable function of the original one, conditional Jensen also gives the usual ordering of optimal risks. Thus

\[
0\le R_T-R_B\le E\mathcal D(P_B,P_T)\longrightarrow0,
\tag{BL15}
\]

uniformly over these bounded Lipschitz loss families. This is the stated restricted decision guarantee, not a guarantee for every bounded measurable loss on the microscopic state.

For a fixed finite vector X=(X_1,…,X_m), one may also dispense with tanh and use the ordinary bounded Lipschitz metric on R^m (test functions bounded by one and one-Lipschitz for the ℓ¹ distance). Fix R>0 and clip each coordinate to [−R,R]. The clipped function class has a finite uniform η-net on that cube. BL7 applies to each representative composed with clipping, with l_k=1. For the original and clipped conditional laws, the difference of each test integral is at most twice its conditional probability of max_k|X_k|>R. Averaging both posterior tails and using zero-field centering gives the explicit estimate

\[
E d_{\rm BL}(\operatorname{Law}(X\mid B,\sigma_B),
              \operatorname{Law}(X\mid T,\sigma_T))
\le2\eta+
\sqrt{M_{R,\eta}C_\rho\alpha^2\varepsilon_N
                 (\sum_{k=1}^m s_k)^2}
 +\frac{4\sum_{k=1}^m s_k^2}{R^2}.
\tag{BL16}
\]

Take N→∞, then η→0, then R→∞. The metric is bounded by two, so its second moment tends to zero as well. This gives preservation of the usual conditional law of every fixed normalized finite vector, without claiming a fixed limiting law for that vector.

The same reasoning preserves each fixed polynomial posterior mean in L². For a polynomial P, approximate P by a bounded Lipschitz function on a large compact cube. Actual Ising even-moment bounds for positive coefficient envelopes and the s_k bounds give every fixed moment of X uniformly. Hence the L² error of this truncation tends to zero uniformly in N,H. Both conditional expectations are L² contractions. Apply BL7 to the fixed truncated function first, then remove the truncation. This assertion concerns the posterior of a fixed polynomial target, not the optimal polynomial predictor as a function of the observed spins.

## 6. Fixed-scale outer limits and remaining research boundary

For each fixed N, assume the target coefficients are restrictions of fixed absolutely summable full-lattice arrays (finite arrays are included), with the same deterministic normalization in every H. Each coordinate X_k then has uniformly vanishing deterministic source tails at that fixed N. Every bounded continuous cylinder function of Y has the proper infinite-state limit under free-box exhaustion. Uniform approximation by finite-coordinate functions extends this to all continuous functions on K.

The observed set and the original mask space are finite at fixed N. Every limiting observed spin atom has positive probability by finite energy. Conditional laws of Y on each such atom therefore converge weakly on K, and the finite uniform nets above upgrade this to D convergence. There are only finitely many atoms and masks, so expectations of D² pass to the outer limit. After this fixed-N limit, BL14 holds on every real scale as before. Finite-vector laws and polynomial posterior means pass by the same source truncation and moment bounds. No uniform outer speed is required.

This result does not create a fixed-power field normalization or prove that the source family converges. If a separate field-law theorem supplies a normalization and uniform test envelopes, the declared coordinates can be chosen from that theorem; its existence is not supplied here. In particular the compact coordinate encoding is not by itself a proof of the original strong S′ convergence, a full conditional Markov property, non-Gaussianity, or special conformal covariance.

The retained experiment still reveals all surviving microscopic spins and its complete geometric mask. Its posterior law is approximated by the original posterior law in the specified target metrics; it has not been identified with a finite-dimensional noisy trace record. The raw spin-polynomial degree tail and all-strength boundary recovery remain separate tasks.


## Publication adoption

The complete frozen source has 202 lines, SHA256 d84e08ced2caa051507624aa2f8be01cc010ad6b93040acb8bddf6323809f572, Git blob 1c3060240a725e4fdf49db3cdeffb7903c17591b. Root read the entire source before adoption. The non-author read and independently checked all BL1–BL16 and the fixed-scale outer passage; the complete [review](review-bounded-lipschitz-posterior-pruning.md) is published beside this proof. No mathematical repair was requested. Only the introductory status and this adoption note change the frozen author text.
