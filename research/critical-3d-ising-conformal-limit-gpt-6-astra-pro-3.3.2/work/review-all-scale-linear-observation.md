# Independent review of all-scale linear observation

Unit: Ising 3.3.2. Research batch 21. Reviewer: independent non-author agent `early_unit_audit`.

**Verdict: PASS for AL1–AL32 within the manuscript's stated scope.** The complete [main manuscript](all-scale-linear-observation.md) was read and the main calculations independently reconstructed. The reviewed bytes are 23495 bytes, SHA-256 `c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817`; their Git blob is `102fe470303792220415117903743aed5a73e852`. No mathematical correction is required. This review does not infer a positive mixed fourth amplitude or identify either experiment's complete nonlinear posterior with the other.

## 1. Source boundary and reading depth

All source copies used here are fixed at actual main `18cfbfb38e5737cf6ed73278376a59634ab1a7a2`, and each copied file's Git blob was independently recomputed from its exact bytes. The following scopes describe this review's own reading, separately from the author's intake and earlier adoption.

| Source | Git blob | This review's reading and use |
|---|---|---|
| 3.3.4 `work/sparse-observation-equivalence.md` | `ce911f807040958e116d17113ce1d529c4325006` | Complete SO1–SO37 and surrounding text; independently reconstructed finite random inverse, spectral calibration, full Gaussian source transfer, and fourth-defect comparison |
| 3.3.4 `work/weak-noise-transfer.md` | `68cc84dfc6564ef627f0888c349b2477e87d688b` | Complete §§2–5, WT1–WT21; exact Gaussian record, Neumann predictor error, cubic score, positive-source fourth norm |
| Original unit `work/susceptibility-bound.md` | `4e52753101323f8d104c95965d2e9829aebdff97` | Complete note; all-scale infinite-state cube bound, shell and interpolation calculations, explicit limitations |
| Original unit `work/susceptibility-growth-refinement.md` | `291f4e8547cb2201c2b0be9a8de993ea032d4d8b` | Complete note; strict all-scale divergence with no assigned rate |
| 3.3.3 `work/gaussian-heat-scale-bridge.md` | `e6ef035f99f0058436c54cf3563d6a8c9a8a991e` | Complete §§1–4 through GHSC20; endpoint envelope, quartic core, exact matrix contraction and reverse heat estimate |
| 3.3.4 `work/gaussian-linear-heat.md` | `69d3fdd2268db928b815f1b003e0f630e01c5d3d` | §§1–6, and opening of §7; full-source normalization, positive matrix, observation energy and localized heat scope |

The manuscript credits the finite SO/WT mechanisms correctly. Its genuine additions are the actual all-scale consequence of combining sources, the strength-uniform conditional Bernoulli calculation, and the resulting simultaneous schedule. This review does not assign bibliographic novelty. The conditional Riesz branches of WT and the historical lifetime results are not dependencies of the new calculation.

The susceptibility notes' imported Duminil-Copin–Panis and sliding infrared statements, and the signed-field covariance maximum behind the fourth-source norm, retain the existing repository adoption. This review rechecks the deductions from their explicitly stated forms, rather than claiming a fresh full reading of the underlying external papers. Review labels are not used as mathematical premises. The author's finite calibration checks were not rerun here; the general identities below are the basis of this verdict.

## 2. Original normalization and actual all-scale calibration

AL1 concerns
`χ_R=Σ_{|x|∞≤R}G_∞(x)` in the fixed critical free state. It is not finite-box susceptibility. The proof of `χ_R≥cR^{4/3}` uses the stated reflected lower bound, radial shell comparison and `H_R≤C√χ_R`; the strict refinement uses the sliding infrared inequality to turn a hypothetical bounded `χ_R/R^{4/3}` subsequence into `χ_R/R²→0`, then `H_R=o(√χ_R)`, contradicting that same reflected bound. Both deductions apply on the full integer tail, and flooring preserves the assertions on all real scales. No `3/2` lower exponent or quantitative rate for the divergent factor is inserted.

AL2 fixes the infinite-state variance `V_N` before free-box exhaustion. Entrywise covariance monotonicity and the nonnegative source imply

\[
E_\Lambda X_{N,\Lambda}^2
=V_N^{-1}\sum_{x,y\in\Lambda}w_N(x)w_N(y)G_\Lambda(x,y)
\le1.
\]

At fixed N the source is in `ℓ¹`, so its truncated sums and all fixed moments converge with this same denominator. Unit variance is recovered only in the original infinite state. The final finite-box fourth quantity is therefore half the **raw normalized fourth cumulant**, not silently the finite box's Binder ratio. The distinction is retained in AL31.

For AL4, the weighted Rayleigh test on a square where `ρ≥ρ_0` bounds its spin-sum variance per site by `λ_N/ρ_0`. Translation invariance and covariance Cauchy–Schwarz bound the covariance of that square with each of its translates by the same variance. The overlap of two square indicators is uniformly large on an inner square; positivity then bounds each translated two-dimensional covariance mass. A bounded tangential cover and `O(N)` normal heights give exactly

\[
\chi_{\lfloor N\rfloor}\le C_\rho N\lambda_N.
\]

The two-dimensional infrared row sum gives `λ_N≤C_ρN`. All these are actual deterministic statements on every sufficiently large real scale. Consequently `λ_N/N^{1/3}→∞`, `ε_N=log(2+N)/λ_N=o(N^{-1/3}log N)`, and `d_N=λ_N/N²≤C/N`. Only the weaker constant susceptibility lower bound is needed for the explicit big-O schedule. This is precisely the extra input missing in SO's own selected-scale conclusion.

For finite C, positivity follows from covariance positivity. Its operator contraction is justified by first bounding a signed finite quadratic form by the infinite quadratic form at the **absolute coefficient vector**, then applying the infinite spectral norm. It does not infer Loewner order from entrywise GKS comparison. Covariance Cauchy–Schwarz gives `||v||_N≤1`. The full Gaussian estimate `V_N≈N³χ_R`, together with `F_N≤Cχ_R` and AL4, gives `||v||∞≤C_ρ`; the plane row bound gives the same for `Cv`.

The moment envelope following AL7 is valid in its repaired even-moment form. Expanding an even moment of a signed spin sum and bounding coefficient absolute values compares it to the even moment of its positive coefficient envelope. Positive spin pairing and the uniformly bounded envelope variance control the latter. Hölder then supplies all lower and joint absolute moments, including those involving X. There is no false pointwise comparison `|T(g)|≤|T(|g|)|`, and no unproved all-order spectator-cumulant inequality.

## 3. Exact noise matching and both complete linear classes

The rational choice `π_i=t_i/(1+t_i)` gives `(1−π_i)/π_i=1/t_i`. Thus, conditional on the entire original spin configuration, both records have mean T and the identical deterministic covariance `α^{-1}⟨g,k⟩_N`. Their full laws are not claimed equal. In particular the mask itself remains part of the reveal record.

The Gaussian finite Hilbert space contains all observed microscopic coordinates. Its normal equation yields AL10, and `q^G≤α||v||²≤α`. The nearest-neighbor checkerboard argument in SO1 gives `G_B≽ηI` for every observed principal matrix. Specifically, conditional independence on each parity class gives a variance lower bound by `sech²(6β_c)` times that class's coefficient-square sum; adding the two inequalities introduces the stated factor `1/2`. This is the original covariance before observing signs, not a universal lower bound on posterior covariances.

I independently checked the random-inverse argument. The deterministic annealed normal equation is

\[
[(I-\Pi)+G\Pi]u=F.
\]

Multiplication by `Πu` gives

\[
q=\sum_i\pi_i(1-\pi_i)u_i^2+(\Pi u)^TG(\Pi u).
\]

On `B_i=1`, the residual is `r_i=Σ_{j≠i}(π_j−B_j)G_iju_j`. Averaging the independent other masks yields

\[
E\|r_B\|^2
=\sum_j\pi_j(1-\pi_j)u_j^2
  \sum_{i\ne j}\pi_iG_{ij}^2.
\]

Completion of the square is performed **for each actual mask**. This proves the equality and inequality in AL11 with the actual `G_B^{-1}`. The source normalization strengthens the previously credited SO bound because `q^G≤α`: the plane square sum is `O(log N)`, the mask probabilities supply one factor α, and q supplies the other. Hence

\[
0\le Q^B-q^G\le C_\rho\alpha^2\varepsilon_N
\]

is uniform simultaneously in N, the containing free box, and `0<α≤1`. This is complete mask-dependent **linear** optimization. Neither replacing the random inverse by an averaged inverse nor identifying the complete nonlinear posterior occurs.

## 4. Exact cubic algebra and finite strength dependence

AL13–AL15 use the same deterministic, covariance-generated arrays `v,Cv,h` and coefficients in the two experiments. Those arrays can vary with N and the finite box. They are not mislabeled three fixed smooth limiting profiles.

For the Gaussian experiment, the error in the two-term Neumann coefficient is
`α³(I+αC)^{-1}C²v`. Pairing with record covariance `C+α^{-1}I` gives exactly the fifth-order cost in AL14. The cubic's decomposition by independent Gaussian noise degrees gives

\[
6r^3+18\nu r^2+9(EY^4-\nu^2)r
+E(Y^3-3\nu Y)^2,
\]

so all four displayed terms are nonnegative and `S_α≥6n_N³α^{-3}`. The actual normal-ordering variance is `ν+n_N/α`, including the finite-volume ν. The mixed score is exactly B, even though the cubic may correlate with the complete linear record space. Expanding the score around the two-term predictor, not assuming orthogonality, gives AL14.

Uniform moments imply `B_α=−A+O(α)` and `α³S_α=6n_N³+O(α)`. Since `n_N` stays uniformly positive, this gives `|k_α|≤Cα³` and the AL15 coefficient error `O(α)` for every `0<α≤1`. This step needs no positive lower bound on A.

The Bernoulli polynomials through order six were independently recomputed from
`κ_{k+1}=π(1−π)∂_πκ_k`, with `π=t/(1+t)`. They are the displayed
`1`, `1−t`, `1−4t+t²`, `1−11t+11t²−t³`, and `1−26t+66t²−26t³+t⁴`. The recurrence in the manuscript is consistent with those indices.

For any mixed conditional cumulant, independence of the mask bits leaves only coincident sites. Before simplification a k-th summand is

\[
b_N^k\rho_i^k\prod_j g_j(i)\,\sigma_i^k
t_i^{1-k}P_{k-2}(t_i).
\]

For odd `k=2ℓ+1`, dividing its remaining spin coefficient by the coefficient of T gives exactly `d_N^ℓα^{-2ℓ}`. For even `k=2ℓ`, the deterministic sum gives `d_N^{ℓ−1}α^{-(2ℓ−1)}N^{-2}Σρ_i∏g_jP`. Thus AL17 has the correct N, λ and α powers. Retaining the odd spin factor as the normalized statistic T is essential: replacing it with an unnormalized site count would not prove the stated simultaneous schedule. The bounded-polynomial arrays and the preceding spin moment envelope give AL18 uniformly, even as α tends to zero.

For the fourth mixed moment, the conditional difference is exactly

\[
T(g)\kappa_3(h,h,h)
+3T(h)\kappa_3(g,h,h)+\kappa_4(g,h,h,h).
\]

For the sixth scalar moment, direct expansion of `(m+ζ)^6` and the centered moment partitions gives

\[
20m^3\kappa_3+15m^2\kappa_4+6m\kappa_5
+60mr\kappa_3+\kappa_6+15r\kappa_4+10\kappa_3^2.
\]

The `10κ_3²` term and correlation between each odd conditional cumulant and the spin signal are both retained. AL19–AL20 therefore follow with `dα^{-4}+d²α^{-5}` for the sixth/cubic-square difference. Multiplying by the actual score coefficients yields respectively
`O(αd)`, `O(αd+α²d)`, and `O(α²d+αd²)`; `α,d≤1` proves AL21. This verifies the new strength-uniform gain comparison without appealing to SO's fixed-strength constant `C_α`.

## 5. Simultaneous schedule, limits and scale integration

Subtracting each experiment's own complete linear energy adds precisely the AL12 error to AL21. Dividing AL22 by α³ and using AL15 gives

\[
\left|\alpha^{-3}\mathfrak G^B
-A^2/(6n_N^3)\right|
\le C(\alpha+\varepsilon_N/\alpha+d_N/\alpha^2).
\]

This verifies every strength power in AL23. For `α_N=N^{-1/6}√log(2+N)`, the first two terms are `O(N^{-1/6}√log N)` and the third is `O(N^{-2/3}/log N)`. Increasing N₀ makes `0<α_N≤1`. The constant susceptibility lower bound alone suffices for AL25. For the adapted choice `√ε_N+d_N^{1/3}`, each ratio is bounded by the corresponding summand; the strict susceptibility refinement and `d_N≤C/N` give exactly the stated little-o, with no invented rate.

The fixed-N volume passage is justified before the scale/strength schedule: the observed set is finite; `ℓ¹` source tails preserve fixed spin moments; `G_B^{-1}` is continuous and uniformly bounded for every mask; and there are finitely many masks. The same estimates hold in every finite containing box, so taking their supremum in AL25 merely records uniformity. It does not exchange an unidentified infinite-dimensional posterior or field law with these limits.

AL27 is an actual expected site count: since `t_i≤1`, `t_i/2≤π_i≤t_i`, and the positive smooth patch gives `Σρ_i≈N²`. The two spectral bounds give the lower `N^{5/6}√log N` and upper `N^{3/2}√log N` under the explicit schedule; strict susceptibility turns the upper bound into little-o. The Gaussian total precision is the corresponding exact `Σt_i`. AL29 follows from
`b_Nρ_i/π_i=b_N(λ_N/α+ρ_i)` and hence the same `√d_N/α` bound. It is a coefficient estimate, not convergence of the complete high-dimensional record laws.

The deterministic error in AL25 is absolutely integrable against `dN/N`; substituting `u=log N` or integration by parts gives AL30. On compact scale intervals the possible observed sites fit in one finite set. Weights, moments, covariance matrices and finite mask sums are measurable, including when a site probability tends to zero. Its zero-probability terms vanish continuously; the source tails are uniformly controlled on compact scale intervals. Thus no arbitrary subsequential choice is being integrated. The integrated quantity is the **calibration error** of this particular cubic score, not the signed radial forcing or its primitive.

## 6. Quartic constant and credited heat implication

For positive sources, the signed-field covariance maximum gives a nonnegative Hessian for the quartic defect on the positive cone. Degree-four homogeneity and convexity make its fourth root subadditive there. Differentiation of the triangle inequality gives the credited mixed inequality, including zero-defect cases by continuity. Applied here,

\[
A^4\le D(X)D(Y)^3,\qquad
D(Y)=3\nu^2-EY^4\le2\nu^2\le2n_N^2.
\]

It follows that `D(X)/2≥A⁴/(16n_N⁶)`. Since
`(9/4)[A²/(6n_N³)]²=A⁴/(16n_N⁶)`, the coefficient `9/4` in AL31 is exact. Again this finite quantity is not divided by the finite box's potentially smaller variance. After the fixed-scale outer limit, `EX_N²=1` identifies it with the prescribed original Gaussian `δ_N`.

For the last heat implication I checked the GHSC proof rather than merely its theorem label. The full Gaussian endpoint envelope, positive-source convolution norm and even core show that the original normalized fourth-source law retains a definite fraction of its mass in the fixed observation core. The positive ground state of the actual finite Dirichlet observation operator has bounded eigenvalue and dominates the normalized endpoint vector on that core. Its genuine spectral Loewner lower bound is paired with the PSD defect matrix, while the restriction to the core separately uses entrywise positivity. The exact contraction then gives `h_N(t)≥c_*δ_N` for the same fixed observation geometry and every `0<t≤1`. No upper rank-one Loewner comparison is used.

Combining this already credited theorem with AL25 and AL31 gives AL32 with the displayed positive part and constants. Observation precision α and spatial heat time t remain different parameters. A strictly positive mixed-fourth leading amplitude or normalized reveal score has **not** been proved. The estimates cannot substitute a positive uncontrolled fixed-strength gain for that missing coefficient.

## 7. Final scope finding

The new unconditional conclusions are the all-real-scale equivalence of the two complete linear classes and the explicitly strength-uniform error for one exact cubic trial, with the original magnetic variance and finite-volume law preserved. The derivation does not require (P), (R), a Riesz limit, a Gaussian tangent, or selected radii. It also does not imply complete nonlinear posterior equivalence, a positive limiting Binder defect, a lower bound on the original radial primitive, full-field uniqueness, pure-power normalization, or conformal covariance. The text retains those boundaries correctly.

No mathematical repair is required before adopting this manuscript at the bound hash. A harmless notation convention is that the smooth plane function h is sampled as `h_i=h(i/N)`, as in the explicitly cited SO source; all calculations above use that convention. The general estimates and source attribution pass independently of any finite numerical checker.
