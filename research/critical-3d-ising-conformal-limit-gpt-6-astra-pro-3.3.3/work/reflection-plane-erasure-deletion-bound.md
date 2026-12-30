# Reflection-plane prediction and the original vertex-deletion screen

第61批经[完整非作者审稿](review-reflection-plane-erasure-deletion-bound.md)采用；原数学正文与导航保持。下文待审声明属于原冻结阶段，root 保持作者侧身份。PD19? 仍开放。[来源与限序](../input/reflection-plane-source-audit.md)。

2026-10-08 UTC. Ising 3.3.3. Authors: retained_profile_continuation, with root's development checks and scope contributions disclosed below. **Candidate for complete nonauthor review.** All previously frozen manuscripts are unchanged.

This note proves an exact hard-plane prediction identity in the prescribed critical lattice state and an upper bound for its difference from the actual independent erasure record. The bound uses the zero-field free state after deleting precisely the observed plane vertices. It also applies to the complete plane Gaussian experiment through the already proved finite-energy channel sandwich. No averaging law, conditional spin field, or normalizer is replaced by a current law. The required scale-uniform random-deletion screen remains unproved.

## 1. Finite reflected graph and the actual prediction difference

Let a finite zero-field pair-ferromagnetic Ising graph have a coupling-preserving involution and decomposition
\[
V=D\sqcup P\sqcup\theta D,
\qquad \theta p=p\ (p\in P),
\qquad E(D,\theta D)=\varnothing.
\tag{PD1}
\]
All couplings are finite and nonnegative. A real target F depends only on spins in D; θF is its reflected function, with the same deterministic coefficients. Targets depending on a shared external random variable are not included without first conditioning on that variable. Use the uncentered convention
\[
P_{\mathcal A}(F)=E[E(F\mid\mathcal A)^2],\qquad
h_F=E[F\mid\sigma_P],\qquad
\Delta_B(F)=P_{\sigma_P}(F)-P_{\sigma_B}(F),\quad B\subset P.
\tag{PD2}
\]
Constants cancel in Δ. A centered energy equals P minus (EF)².

The two finite halves are conditionally independent given σ_P and have the same conditional law after reflection. Specifying any pattern on B preserves this symmetry because θ fixes B pointwise. Consequently
\[
\boxed{
P_{\sigma_P}(F)=E[F\,\theta F],\qquad
\Delta_B(F)=E\operatorname{Cov}(F,\theta F\mid\sigma_B)
=E\operatorname{Var}(h_F\mid\sigma_B)\ge0.
}
\tag{PD3}
\]
Indeed the conditional cross moment given σ_P is h_F², and the two conditional means given σ_B both equal E[h_F|σ_B]. For a noncentered F the first expression is E[F θF], whereas Var(h_F)=Cov(F,θF). These conventions are not interchanged.

Let Z=Σ_{x∈D}c_xσ_x, c_x≥0, satisfy that Z+F and Z−F are increasing. For example, if F=Φ(A_1,…,A_m), A_a=Σ_x a_{a,x}σ_x, and Φ is L-Lipschitz in Euclidean norm, take c_x=L(Σ_a a_{a,x}²)^{1/2}. A spin flip then changes F by at most 2c_x.

In each actual conditional law given σ_B, FKG applies to the original nonnegative pair couplings with their signed pin-induced fields. Both covariance terms on the left below are nonnegative:
\[
\begin{aligned}
0&\le\operatorname{Cov}(Z+F,\theta Z-\theta F\mid\sigma_B)
+\operatorname{Cov}(Z-F,\theta Z+\theta F\mid\sigma_B)\\
&=2\big[\operatorname{Cov}(Z,\theta Z\mid\sigma_B)
-\operatorname{Cov}(F,\theta F\mid\sigma_B)\big].
\end{aligned}
\tag{PD4}
\]
Together with PD3 this gives 0≤Δ_B(F)≤Δ_B(Z). This is a comparison between the actual two prediction differences; it does not identify a general nonlinear observable with a linear reflected covariance.

After fixing σ_B=η, the remaining graph is precisely the induced graph V\B with fields g_j^η=Σ_{b∈B}J_{jb}η_b. The target sites x,θy lie outside B. Ding–Song–Sun, Corollary 1.3, applied on this remaining graph gives
\[
0\le\operatorname{Cov}(\sigma_x,\sigma_{\theta y}\mid\sigma_B=\eta)
\le G^{\rm f}_{V\setminus B}(x,\theta y).
\]
Summation with c_xc_y≥0 and PD3–4 proves the finite theorem
\[
\boxed{
0\le\Delta_B(F)\le\Delta_B(Z)
\le\sum_{x,y\in D}c_xc_yG^{\rm f}_{V\setminus B}(x,\theta y)
=:G^{\rm f}_{V\setminus B}(Z,\theta Z).
}
\tag{PD5}
\]
The free graph on the right has no pin fields. It is a comparison state supplied by DSS, not the actual conditional spin law.

For a spin-independent random B⊂P, the complete erasure record is (B,σ_B), including every absence flag. Conditional on B its spin law is the same original prior. Thus its difference Δ_E(F) is exactly E_BΔ_B(F), and PD5 averages under the original mask law. No independence between the posterior spins and the revealed values is assumed.

For comparison only, the finite HP clearing identity and its entrywise nonnegative remainder also give, for the positive target Z,
\[
E^{0,0}_V G^{\rm f}_{D_{00}(B)}(Z,\theta Z)
\le\Delta_B(Z)\le G^{\rm f}_{V\setminus B}(Z,\theta Z).
\tag{PD6}
\]
Here D_{00}(B) is obtained by clearing all components of two independent full sourceless currents that meet B; coefficients at removed sites are zero. These two free domains are different. The left inequality uses G_V(Z,θZ)−P_{σ_B}(Z)=G_V(Z,θZ)−H_{Z,θZ}(B)+S_{Z,θZ}(B) and S≥0. PD6 is stated only in finite volume; no infinite-current event or separate current-term limit is asserted in this note.

## 2. Fixed-scale infinite half-spaces: an explicit uniform outer-boundary passage

From now on μ is the prescribed nearest-neighbor zero-field critical free state on Z³, P={x_1=0}, D={x_1>0}, and θ(x_1,x_2,x_3)=(−x_1,x_2,x_3). We use the established critical-continuity theorem only in the form
\[
m^+_{Q_N,\beta_c}(x)\longrightarrow0
\quad\text{for each fixed }x,
\qquad Q_N=[-N,N]^3\cap\mathbb Z^3.
\tag{PD7}
\]
No rate is assumed. The following proof is needed before asserting a whole infinite-plane conditional identity; finite reflection alone would not justify it.

Put D_N=D∩Q_N. Fix any entire plane pattern τ∈{−1,1}^P. Its finite half-box field is
\[
g_i(\tau)=\beta_c\sum_{p\in P:p\sim i}\tau_p,
\qquad
h_{N,i}=\beta_c\#\{j\in D\setminus Q_N:j\sim i\},
\quad i\in D_N.
\tag{PD8}
\]
The sums add at outer corners; an edge from D_N to P contributes to g, while an edge to D\Q_N contributes to h. These sets are disjoint. Let ν_N^{τ,b} be the Ising law on the induced D_N with field g(τ)+b, where −h_N≤b≤h_N. Every outside spin configuration induces such a b. The kernel ν_N^{τ,0} has free outer edges while retaining all specified plane interactions.

At each fixed finite N, ferromagnetic heat-bath updates with common sites and uniforms couple the four fields g−h_N, g+b, g, g+h_N so that the two intermediate configurations are between the extreme configurations coordinatewise. A stationary joint law exists in the finite state space, for example by Cesàro averaging, and each marginal has its unique finite-volume Gibbs distribution. This argument uses no uniform mixing time. Therefore, for finite K⊂D_N, the union bound for a disagreement on K and DSS Theorem 1.1 give
\[
\begin{aligned}
\|\nu_N^{\tau,b}|_K-\nu_N^{\tau,0}|_K\|_{\rm TV}
&\le\frac12\sum_{x\in K}
\big(\langle\sigma_x\rangle_{g+h_N}
-\langle\sigma_x\rangle_{g-h_N}\big)\\
&\le\sum_{x\in K}m^{\mathrm{outer}+}_{D_N,g=0}(x)
\le\sum_{x\in K}m^+_{Q_N}(x)=:d_N(K)\longrightarrow0.
\end{aligned}
\tag{PD9}
\]
For the last comparison, set the plane fields to zero as already done by DSS, embed D_N in Q_N, restore the missing vertices and nonnegative couplings, and add the remaining nonnegative full-box plus-boundary fields. The old h_N equals the restriction of the full-box outside-plus field to D_N. GKS with nonnegative fields makes magnetization increase under these restorations. Thus the comparison includes the plane/outer corners correctly. The TV bound is uniform in every plane pattern τ and every admissible outside pattern b.

If M>N, conditioning ν_M^{τ,0} on its spins outside D_N gives a mixture of the same ν_N^{τ,b}. Thus PD9 makes the K marginals of ν_N^{τ,0} Cauchy uniformly in τ. Their consistent cylinder limits define a measurable half-space kernel ν^τ. Measurability follows because each finite-N kernel uses only finitely many τ coordinates. The same bound shows uniqueness for these fixed plane fields, but no quantitative half-space mixing rate is inferred.

Apply the finite DLR specification of μ inside Q_N after conditioning on σ_P and σ_{Q_N^c}. The two open half-box kernels are a product: their only interaction is through the already fixed plane. They are ν_N^{τ,b_+} and the reflection of ν_N^{τ,b_-}, with potentially correlated outside configurations b_+,b_−. PD9 replaces each marginal on any fixed finite target set by ν_N^{τ,0}, with a deterministic error tending to zero uniformly in τ,b_+,b_−. Product TV is bounded by the sum of the two errors. Conditioning only on σ_P and then passing N→∞ proves
\[
\boxed{
\mu(d\sigma_D,d\sigma_{\theta D}\mid\sigma_P=\tau)
=\nu^\tau(d\sigma_D)\otimes\theta\nu^\tau(d\sigma_{\theta D})
\quad\text{for }\mu_P\text{-a.e. }\tau.
}
\tag{PD10}
\]
One first proves this for cylinder events and then uses a countable determining algebra. Correlation of the two outside configurations has not been discarded before paying the uniform PD9 error.

Consequently PD3 holds exactly in μ for every square-integrable D-measurable F and every finite B⊂P:
\[
P_{\sigma_P}^{\mu}(F)=E_\mu[F\,\theta F],\qquad
\Delta_B^{\mu}(F)=E_\mu\operatorname{Cov}_\mu(F,\theta F\mid\sigma_B).
\tag{PD11}
\]
Cylinder approximation extends the identity to L² targets. Also E[F|σ_{P∪θD}]=E[F|σ_P]. This is a statement about the full microscopic lattice plane, proved using DSS and critical continuity. It says nothing yet about conditioning on a limiting macroscopic trace.

## 3. Actual complete records and their limits

For fixed finite B, the local spin law of finite symmetric free boxes conditioned on σ_B=η converges to the corresponding actual conditional law of μ. Finite energy makes each finite atom positive. In each box, DSS uses the free induced graph with precisely B removed. These reference covariances increase by zero-field GKS to G^{f}_{Z³\B}. Thus PD4–5 pass for every finite target, now with the exact PD11 on the left:
\[
0\le\Delta_B^{\mu}(F)\le\Delta_B^{\mu}(Z)
\le G^{\rm f}_{\mathbb Z^3\setminus B}(Z,\theta Z).
\tag{PD12}
\]
For a half-space linear smear with absolutely summable deterministic coefficients and its BL function, truncate the source at fixed scale. The positive envelope and the Lipschitz inequality give L² convergence; conditional expectation is an L² contraction, so the prediction differences converge. Nonnegative covariance summation on the right is dominated by the original covariance sum (or by (Σc_x)² at a fixed scale). This removes the target cutoff without a new field law.

Let deterministic q_i≥0 on the entire plane obey Σ_iq_i<∞. At each fixed finite α take independent flags
\[
\pi_i(\alpha)=\frac{\alpha q_i}{1+\alpha q_i},\qquad
\mathsf E_\alpha=(\varepsilon_i,\varepsilon_i\sigma_i)_{i\in P},
\qquad B_\alpha=\{i:\varepsilon_i=1\}.
\tag{PD13}
\]
All flags are retained and are independent of μ. Since Σ_iπ_i≤αΣ_iq_i<∞, B_α is finite almost surely. The exact complete-record conditional expectation is the finite-set spin predictor corresponding to this realized B_α. The set of finite subsets of P is countable, so this disintegration is unambiguous. Equivalently, increase finite observation windows on the same flag family and use L² martingale convergence. Therefore
\[
\boxed{
0\le P_{\sigma_P}^{\mu}(F)-P_{\mathsf E_\alpha}^{\mu}(F)
\le\mathcal D_q(\alpha;Z):=
E_{B_\alpha}G^{\rm f}_{\mathbb Z^3\setminus B_\alpha}(Z,\theta Z).
}
\tag{PD14}
\]
The complete Gaussian plane record \(\mathsf G_\alpha=(\sqrt{\alpha q_i}\sigma_i+N_i)_{i\in P}\) has independent standard Gaussian noises. The published CS lower channel comparison, with ν=sech²(6β_c), gives P_{E_{να}}(F)≤P_{G_α}(F). It follows that
\[
\boxed{
0\le P_{\sigma_P}^{\mu}(F)-P_{\mathsf G_\alpha}^{\mu}(F)
\le\mathcal D_q(\nu\alpha;Z).
}
\tag{PD15}
\]
For its left sign, the genuine nesting is G_α⊂(G_α,σ_P) and E[F|G_α,σ_P]=E[F|σ_P]; the hard and noisy sigma-fields themselves are not asserted to be nested. CS9–CS11 are finite local-channel formulas; here they pass through the same countable and L² limits using the displayed finite sum of q at each fixed scale. No uniform-in-R profile bound from CS14, and no small-site-precision condition, is required for this lower comparison. Equations PD14–15 refer to the full microscopic records, with no extra Gaussian smoothing of a finite smooth statistic. Such a smoothed statistic is a further coarsening and is not covered by the same upper bound.

If q vanishes outside a compact plane patch, PD14–15 still compare to the entire hard plane and still retain the unobserved remainder. They do not claim that taking α→∞ then reconstructs spins outside that patch. Any desired exhaustion of such patches is a separate geometric limit.

## 4. Natural plane calibration and the actual remaining rate

Here is a specific full-plane Gaussian profile, with its exact normalizer. It is the full Gaussian-weight version of the compact-profile QT29 operator, not an identification of a compact observed patch with the entire plane. On the already fixed SQ list use the original bulk w_R(x)=exp(−|x|²/(2R²)), λ_R=Σ_xw_R(x)G(x), and V_R=Var(Σ_xw_R(x)σ_x). Define
\[
\lambda_R^{\rm pl,G}
=\left\|\left(\sqrt{w_R(i)}G(i,j)\sqrt{w_R(j)}\right)_{i,j\in P}\right\|_{\ell^2(P)\to\ell^2(P)},
\qquad q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}.
\tag{PD16}
\]
This positive operator is well defined; its trace Σ_{i∈P}w_R(i) is finite. The exact same-SQ comparison is
\[
\lambda_R^{\rm pl,G}\asymp\lambda_R/R,
\qquad q_R^*\le CR^{-1/2},\qquad
\sum_{i\in P}q_{R,i}\asymp R^3/\lambda_R<\infty.
\tag{PD17}
\]
For completeness, QT10 supplies G(u)≤Cλ_RR^{-3/2}(1+|u|)^{-3/2} at |u|≤R and G(u)≤Cλ_RR^{-2}(1+|u|)^{-1} beyond R. Every weighted Schur row in PD16 has its near part bounded by Cλ_R/R. For the far part,
\(\sum_j\sqrt{w_R(j)}/(1+|i-j|)\le CR\): distances ≤R contribute CR by two-dimensional shells, and larger distances contribute at most R^{-1}Σ_j√w_R(j)≤CR. This gives the same upper bound. For the lower bound, test a fixed positive square patch with vector 1_patch/√w_R, exactly as in QT30–31; overlap, the plane-susceptibility lower comparison, and λ_R≍χ_R give cλ_R/R. Finally λ_R≥cR^{3/2} and the plane Gaussian sum is comparable to R². No new selected plane subsequence is chosen.

Rewriting this exact plane precision in bulk profile units requires
\[
r_R(i)=\frac{\lambda_R}{\lambda_R^{\rm pl,G}}\mathbf1_{\{i\in P\}},
\quad \|r_R\|_\infty\asymp R,\quad
\frac{\sum_iw_R(i)r_R(i)}{W_R}\asymp1.
\tag{PD18}
\]
It lies outside RP's fixed bounded-profile hypotheses. Conversely the single plane at unchanged bulk precision αw_R/λ_R has weighted mass of order 1/R. QT35 gives complete Gaussian and erasure centered energy at most C_Fα/R for the stated normalized bulk BL targets. These two precisions must not be conflated. Nor does a theorem for this plane automatically treat the original Gaussian strip.

Let F_R be BL functions of a fixed finite vector of normalized smears, supported strictly in one half-space, with positive envelopes Z_R satisfying sup_R EZ_R²<∞. Retain the exact q_R of PD16, the same target coefficients, and the original mask. Set \(\mathcal D_R(\alpha)=\mathcal D_{q_R}(\alpha;Z_R)\). Shared uniforms make B_α increase with α; zero-field GKS makes D_R(α) nonincreasing. PD14–15 therefore reduce scale-first hard recovery to the sufficient estimate
\[
\boxed{\quad
\lim_{M\to\infty}\limsup_{\substack{R\to\infty\\R\in\mathcal R}}
\mathcal D_R(M)=0 .\quad}
\tag{PD19?}
\]
Here \(\mathcal R\) is the declared SQ list or a previously declared sublist, including a hypothetical same-list branch δ_R→0. **PD19? is not proved.** If it held, the supremum of each actual hard-minus-full-record energy over α≥M would vanish in that order, by D_R(M) for erasure and D_R(νM) for Gaussian. At each fixed α the per-site precision goes to zero; pointwise recovery obtained by first sending α→∞ at a fixed R cannot be substituted.

One can state precisely why the immediately available DSS dose bound does not prove PD19?. On any finite free graph, the zero-field single-pin identity and DSS give
\[
0\le G_V(x,y)-G^{\rm f}_{V\setminus\{i\}}(x,y)
\le G_V(x,i)G_V(i,y),\qquad x,y\ne i.
\tag{PD20}
\]
Indeed the actual conditional covariance given σ_i is G_V(x,y)−G_V(x,i)G_V(i,y), and is at most G^f_{V\i}(x,y). Telescope vertex deletions and use GKS to bound each remaining-domain propagator by its original value. Fixed finite B, free-box passage, and then the actual mask average give
\[
0\le G(Z_R,\theta Z_R)-\mathcal D_R(\alpha)
\le\sum_{i\in P}\pi_i(\alpha)F_{Z_R}(i)^2,
\qquad F_{Z_R}(i)=E[Z_R\sigma_i].
\tag{PD21}
\]
Reflection identifies the two endpoint potentials on P. For c_{R,x}≤Cw_R(x)/√V_R, the usual original Gaussian convolution bound gives F_{Z_R}(i)≤Cλ_R/√V_R; PD17 and V_R≍R³λ_R make the last dose at most Cα. This controls deletion loss from above. PD19? instead needs enough loss to make the remaining cross covariance small. Neither PD20 nor PD21 supplies that direction or an α-tail. No random-walk killing kernel, critical surface exponent, or lower deletion-response estimate is assumed.

## 5. Source, novelty and review boundaries

HP's finite reflected identity and exact current-prediction decomposition, the reflected-current screen's nonlinear envelope, HG's actual signed-field recovery setup, and the published CS local-channel comparison retain their original attribution. PD4 is written explicitly to cover the present reflected BL target. The fixed-scale infinite-plane argument PD8–11 combines the primary DSS comparison with established critical continuity and finite DLR; it is an explicit additional derivation, not a claim that HP had already asserted its infinite-plane equality. No historical priority claim about a lattice Markov property is made.

At immutable main d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf, the complete canonical proofs and reviews of peer defect boundary-prediction-screen, pinned-susceptibility-contrast and junction-plane-response were read. Their actual laws and their polynomial, spatial and allocation restrictions are recorded in the adjacent intake. They do not supply PD19? and are not mathematical premises of PD1–15. QT and its complete review were also read; its same-SQ estimates and compact plane norm argument are the declared inputs to PD16–18. The trace theorem itself is not needed for the deletion comparison. The whole upstream QT gradient/spectral chain was not freshly audited here.

[DSS v3](https://arxiv.org/html/2107.09243v3), setup/Theorem 1.1/Corollary 1.3, and [Aizenman–Duminil-Copin–Sidoravicius v3](https://arxiv.org/html/1311.1937v3), the nearest-neighbor critical-continuity application, were reopened in their primary sources. The retained-profile author read the theorem/application interfaces. Separately, root read DSS's complete finite Theorem 1.1 proof including Lemma 2.1 and both Corollary 1.3 proofs, and the ADS theorem statement, full reflection-positive/transience application and Appendix B proposition/proof. The detailed reader-specific ranges and root's tool-returned excerpt capture are bound in the ledger; they are not hashes of complete original HTML/PDF files. Critical continuity remains an established theorem input, not a newly audited complete proof. The DSS renderer's template date is not treated as a change to the v3 version.

The immutable repository inputs are [HP](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md), [reflected-current screen](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md), [CS](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-channel-sandwich.md), and [QT](https://github.com/TheorySwampland/ising-model/blob/d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md). Exact bytes, reading ranges, peer reviews, HG's older author freeze, and this manuscript's freeze are recorded separately.

Root supplied the peer-source pointers, checked finite pin/reflection invariance, identified the needed BL comparison and whole-plane/patch and bulk/plane distinctions, and checked the DSS/critical-continuity infinite-half-space passage and centered-energy convention during development. These are author-side contributions. A separate complete nonauthor review of the final text is still required. No peer or repository file was modified and no numerical experiment is used as an infinite-volume proof.

The microscopic fixed-R conditional structure is now proved at the stated input scope. Scale-first erasure or Gaussian hard recovery, original retained CP17, positive non-Gaussian amplitude, fixed pure-power full-field normalization, and the original conformal-limit theorem remain open.
