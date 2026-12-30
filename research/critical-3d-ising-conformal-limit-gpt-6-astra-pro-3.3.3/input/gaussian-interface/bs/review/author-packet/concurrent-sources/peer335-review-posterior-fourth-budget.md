# Complete nonauthor review of the posterior fourth-cumulant budget

2026-10-09 UTC. Ising 3.3.5, batch 23. Reviewer: cubic_review23 (/root/cubic_review23). Author of the reviewed PF manuscript: root.

**Verdict: PASS for PF1–PF17 and PF20 in their stated scopes. PF18 remains an unproved sufficient hypothesis. PF19 is accepted only as a conditional consequence of PF18, not as an unconditional response theorem. No correction is required.**

The accepted analytic reduction controls the entire actual posterior residual by an averaged squared posterior fourth-cumulant tensor. Its finite form is
\[
 P_G(t)-P_{\rm lin}(t)
 \le \frac{t^3}{(1-t\rho)^3}
 E\sum_{i,j,k}|\kappa_4(X,s_i,s_j,s_k\mid Y(t))|^2,
 \qquad 0<t\rho<1.
\]
The complete original Gaussian observation is controlled by the lower limit of finite-window budgets in PF17. The review does not replace that lower limit by a smaller full-record quantity. A scale-uniform bound of the budget by the initial \(J_3(R)\) has not been proved.

## 1. Exact accepted body and independence

The complete accepted [posterior-fourth-budget.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-fourth-budget.md) has:

| Identity | Value |
|---|---|
| UTF-8 bytes | 16351 |
| Literal LF | 251 |
| Git blob | 04bbe331f2c69f5800ebf0832f70e7a6af47d298 |
| SHA-256 | faeb3f00d8b2aead4a1ed4ec728edf70f35e81b3c51af4d7d565d121230f954c |

I verified the frozen scratch identity and read all LF 1–251, in ranges 1–160 and 161–251, including the finite proof, limit passage, conditional target, source descriptions, and all limitations. I checked the subsequently copied repository body against that same identity. No author-body amendment was requested.

This is an independent nonauthor, nonblind analytic review. The assignment identified the proposed three-Poincare route and the sensitive limit direction. I did not derive the route for the author, write or revise this manuscript, supply its proposed budget hypothesis, or participate in its drafting. Reconstructing the displayed argument is review work. My preceding independent review of CV is a review of a direct premise, not authorship of PF or a second independent PF vote.

The earlier frozen CV main and its review were not modified. Only this new PF review and scratch files beginning batch23-pf-review- were written for the present review.

## 2. Primary theorem and actual local reading scope

I independently opened the primary [Ding–Song–Sun arXiv:2107.09243v3 HTML](https://arxiv.org/html/2107.09243v3). The version banner is dated 2022-03-28. I read the finite setup, Theorem 1.1, Corollary 1.3, and Remarks 1.2 and 1.4 at rendered lines 48–81. The separate regenerated HTML date is not treated as a new mathematical version.

That finite setup permits arbitrary real external fields on a finite pair-ferromagnetic graph. Corollary 1.3 bounds the field covariance of any two spins by the zero-field two-point function, including coincident vertices. The remarks do not support monotonicity under scaling a general mixed-sign field. PF uses only the comparison stated in that corollary. This is theorem-level adoption; I did not review the full induction proof, continuous-spin extensions, mixing corollaries, or their ancestors.

The following local identities and reading boundaries were checked:

| Local source | Bytes / LF | Git blob | Actual reading relevant to this review |
|---|---:|---|---|
| FD main | 16779 / 273 | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f | Complete earlier in this batch for my CV review; LF 216–241 freshly reread for PF |
| FD review | 17647 / 197 | 834f036b6f95953ffa7b67fc8861ce03a9e1498e | Complete earlier in this batch for my CV review; unchanged identity checked |
| [CV main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cubic-variance-cancellation.md) | 34170 / 494 | 261f1dcec6eb14f25b8306609990bd82698aecc1 | Complete immediately preceding independent review, including its final two-sentence endpoint revision; unchanged identity checked |
| [CV review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-cubic-variance-cancellation.md) | 23590 / 262 | e7381f72304b6e5d50e168ce2591691eb861e26b | My own complete review and readback earlier in this batch; frozen unchanged |
| [PT main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-tail-response.md) | 29685 / 520 | 2e1183c3e71c8c1f4d233978b6fcc0dfc5bf0f16 | Fresh LF 163–205 and bounded keyword hits only |
| [PE main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md) | 18837 / 283 | 1839577089baefe3086f2005038ed7e530201b0d | Fresh LF 145–283; LF 145–180 additionally read separately |

Their SHA-256 values in this order are:

- FD main: edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a.
- FD review: e5058b11bf9957be2eb6d7e1e3c24340cd0c03069f5af27572a79083be4ea0f8.
- CV main: eeab68ca48dc7fc9df328d7a7fd1eeb31ff5f7384ebae96510a2219083831feb.
- CV review: 56834d7b68632055c919fc22915f0c09f70af86b139f3cc3039aa3672c2d463a.
- PT main: f60c87ba1c6db5c170974dc5e39e9c0ed3fced58cc039e4125347f29cabc2fd8.
- PE main: 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55.

PT's selected passage already uses DSS, entrywise-to-operator covariance control, a curvature bound, and a parity-based pair of Poincare estimates for likelihood moments. PE's selected passage explicitly retains that mechanism. PF properly credits these antecedents; its displayed application concerns the posterior source after subtracting a suitable linear comparison. I make no exhaustive novelty claim for higher-order Poincare arguments.

I did not freshly read the complete PT/PE mains or their reviews, their legacy checkers, GLM's complete ancestor chain, or the new peer 3.3.4 manuscript/review mentioned by the author. Those unread sources are not silently treated as separately checked PF premises. I read the root AGENTS.md earlier in this task and did not read AGENTS2.md.

## 3. Actual posterior field and covariance-to-curvature passage

The finite experiment has one observation coordinate per physical vertex. Since
\[
 |s|^2=\sum_iq_i\sigma_i^2=\sum_iq_i
\]
is constant, expanding the Gaussian conditional density gives PF3 exactly. The posterior spin law retains the original pair couplings and has external field \(\sqrt{tq_i}\,y_i\) on observed sites, zero elsewhere. No quadratic spin interaction is introduced by the likelihood's constant norm term.

The source \(X\) may have signed deterministic real coefficients in PF1. It is bounded on the finite graph and changes sign under global spin flip. Its positivity is unnecessary for the output curvature or parity argument; it is used only in the later original-source/CV application.

FKG gives nonnegative pair covariances for finite ferromagnetic couplings at arbitrary real fields. DSS supplies the upper comparison in PF4. Multiplication by the observation weights gives entrywise \(0\le C_h\le A\). Both matrices are independently positive semidefinite because they are covariance matrices.

For every real \(v\), entrywise nonnegativity gives
\[
 v^{\mathsf T}C_hv\le |v|^{\mathsf T}C_h|v|
 \le |v|^{\mathsf T}A|v|\le\rho\|v\|^2.
\]
Thus \(C_h\preceq\rho I\). This argument never uses the generally stronger and unasserted Loewner comparison \(C_h\preceq A\).

Differentiating the finite log partition gives
\[
 \nabla^2\log p_t=-I+tC_h.
\]
Consequently the potential has Hessian bounded below by \(\gamma_tI=(1-t\rho)I\). In the required range, the potential is smooth and uniformly strongly convex; its Hessian is globally bounded, and its density has Gaussian tails with a bounded-signal exponential-linear correction. The same conclusions hold with zero observation rates.

If \(\rho=0\), the diagonal \(A_{ii}=q_i\) forces every observation rate to vanish. The posterior then sees only independent noise, \(N_t=0\), and the cumulant tensor with three \(s\) entries is zero. This explains the separate zero case for every \(t\ge0\). For \(\rho>0\), the finite bound allows every \(t>0\) with \(t\rho<1\); it is not restricted to \(t<1\) until the original uniform normalization is used.

## 4. The Poincare constant and three successive estimates

The diffusion argument in PF7 has the correct generator normalization. For \(\mathcal L=\Delta-\nabla U\cdot\nabla\) with \(\nabla^2U\succeq\gamma_tI\), the derivative flow contracts by \(e^{-\gamma_tu}\). Jensen and invariance give
\[
 E|\nabla P_uF|^2\le e^{-2\gamma_tu}E|\nabla F|^2.
\]
The invariant variance identity has factor two, so integrating yields
\[
 \operatorname{Var}F
 \le 2\int_0^\infty e^{-2\gamma_tu}\,du\ E|\nabla F|^2
 =\gamma_t^{-1}E|\nabla F|^2.
\]
The finite smooth uniformly convex setting supplies the diffusion and its convergence. Cutoffs justify the extension to the bounded posterior and its bounded derivatives, and to a bounded function minus a linear function. There is no observation-dimension factor.

Global spin/noise flip makes the output law even and \(M_t\) odd. Hence \(EX=EM_t=EY=0\). Projection of \(X\) onto functions of \(Y\), followed by its linear projection, gives the variational identity PF8 in the actual law. The covariance \(I+tA\) is strictly positive definite, so this finite linear comparison is well defined.

The vector \(\bar v=E\nabla M_t\) need not be the optimal regression coefficient. It is only a permitted comparison in that variational formula. The odd function \(M_t-\bar v\cdot y\) has mean zero, and its gradient is \(\nabla M_t-\bar v\). Therefore the first Poincare estimate gives
\[
 N_t\le\gamma_t^{-1}\sum_i\operatorname{Var}(\partial_iM_t).
\]
This step removes the mean of each first derivative before paying derivative energy. It does not assume the even first derivatives themselves have mean zero.

The second application gives
\[
 \sum_i\operatorname{Var}(\partial_iM_t)
 \le\gamma_t^{-1}\sum_{i,j}E|\partial_{ij}M_t|^2.
\]
Every second derivative of the odd function \(M_t\) is odd. Its expectation under the even output measure is zero. The third application is thus
\[
 \sum_{i,j}E|\partial_{ij}M_t|^2
 \le\gamma_t^{-1}\sum_{i,j,k}E|\partial_{ijk}M_t|^2.
\]
Together these prove PF10 with exactly \(\gamma_t^{-3}\). Ordered repeated indices remain in all three sums. No Gaussian-output orthogonality or identification of an optimal linear coefficient with an average gradient is used.

For this finite spin experiment, every fixed derivative order of \(M_t\) is a finite posterior cumulant of bounded variables. These derivatives are bounded as functions of \(y\), with finite-model dependent constants. The linear comparison grows at most linearly. All integrability conditions used above therefore hold.

## 5. Conditional fourth cumulants and the precise budget

Insert a scalar source \(zX\) into the same finite partition function. One \(z\) derivative of its logarithm gives \(M_t\); each \(y_i\) derivative inserts \(\sqrt t\,s_i\). Mixed differentiation yields PF11 for every ordered index list, including repeated occurrences. At order three,
\[
 \partial_{ijk}M_t(y)
 =t^{3/2}\kappa_4(X,s_i,s_j,s_k\mid Y=y).
\]
Squaring and inserting this identity into PF10 proves PF1 with factor \(t^3\). There is no factorial at this step; the factor six in PF14 comes solely from the definition \(\mathcal Q_4=(6V)^{-1}E\sum|\kappa_4|^2\).

At \(t=0\), the record is independent noise, so the posterior equals the prior. The definition of \(\mathcal Q_4\) itself is nonsingular and gives \(J_{3,I}\), as PF13 states. At positive \(t\), PF14 has the same actual output averaging measure as the derivative calculation. It cannot be established by replacing the random observed field with an independently sampled field having a more convenient law.

No sign is needed for the posterior fourth cumulant, and PF applies none. The tensor occurs only through its squared norm. The elementary fixed-finite continuity as \(t\downarrow0\) follows from finite Gaussian-mixture convergence and bounded conditional moments. It provides no uniform scale estimate or relative bound by the initial norm.

The covariance comparison controls values of posterior second moments. Differentiating that comparison is not a justified way to control the squared derivatives appearing here. The manuscript explicitly leaves this stronger posterior tensor budget unpaid.

## 6. The finite spin limit at a fixed observation window

For the original Gaussian source, FD's all-real convolution maximum and Schur estimate supply \(\rho\le1\) in every genuine finite free spin box and observation restriction. PF preserves the original infinite-state \(\lambda_R\) and the original \(w_R\). Thus for every fixed \(R\ge1\) and \(0<t<1\), the finite factor satisfies
\[
 (1-t\rho)^{-3}\le(1-t)^{-3}.
\]
No SQ assumption or scale-dependent normalizer enters.

First fix \(R,t,I\) and exhaust the spin graph. The source bound \(W_R=\sum_xw_R(x)<\infty\) is deterministic. Truncating the source and using convergence of finite spin marginals passes all mixed moments with the finite set of observed spins.

For each fixed \(y\), the source-weighted and ordinary finite mixture numerators converge, while the limiting output density is positive. Conditional moments containing \(X\) therefore converge. Every conditional fourth cumulant is a finite polynomial of conditional moments and has a uniform bound at this fixed window: source factors are bounded by \(W_R\) and observed spin factors by their fixed rate weights. This handles nonzero conditional means as well as connected cumulants.

The output densities have a common integrable Gaussian/exponential-linear envelope because the possible finite signal vectors are fixed and bounded. The squared conditional cumulant integrals consequently pass by dominated convergence, not by a reversal of Fatou. The variance \(V_H\) converges to \(V_R>0\), so the normalized \(\mathcal Q_4\) passes too.

The posterior prediction energy passes by the same bounded-source mixture argument, and the linear projection passes by covariance continuity. These facts establish PF16 in the prescribed infinite spin state with a finite observed window. No infinite random-field partition function or posterior Gibbs-state selection is invoked.

## 7. The complete-record lower-limit direction

In a single product-noise realization, the finite-window conditional expectations converge in \(L^2\) to the full posterior. The projections onto increasing linear spans separately converge in \(L^2\) to the full linear predictor. Thus
\[
 N_{R,I_n}(t)\longrightarrow N_R(t).
\]
Monotonicity of the difference of their energies is neither true by definition nor needed.

For each \(n\), PF16 has the same positive constant \(6/(1-t)^3\). If \(a_n\le Cb_n\) and \(a_n\to a\), then \(a\le C\liminf b_n\). Applying exactly this elementary direction gives PF17. A divergent budget lower limit produces a vacuous upper bound, which remains valid. PF17 alone does not assert budget convergence or independence of the chosen exhaustion.

For each fixed triple, bounded conditional moments do converge along the increasing observation sigma-fields, and hence its conditional cumulant converges. Applying Fatou to the countable sum of squared triple entries would give
\[
 \frac1{6V_R}E\sum_{i,j,k}
 |\kappa_4(X_R,s_i,s_j,s_k\mid Y_{\rm full})|^2
 \le \liminf_n\mathcal Q_{4,R}(t;I_n).
\]
This is a lower bound on the lower-limit budget by the full-record squared tensor, not an upper bound on that budget. It cannot replace the right side of PF17 by the displayed smaller quantity. The manuscript states this direction correctly and retains the finite-window budgets. This review does not add an unproved norm-convergence identification.

All limit arguments fix \(R,t\) first. Constants in mixture domination may depend on these fixed parameters, while the final response coefficient is the already uniform \(6/(1-t)^3\).

## 8. The conditional upper criterion and the proved budget lower bound

PF18 asks for a single finite \(C_\tau\), independent of \(R\), \(t\le\tau\), and the finite window, bounding the actual averaged posterior budget by the original complete \(J_3(R)\). It is a stronger sufficient target than a corresponding bound on one exhaustion's lower limits. The manuscript claims neither that this criterion is necessary nor that it has been verified.

Assuming PF18, PF17 and \(1-t\ge1-\tau\) give exactly
\[
 N_R(t)\le\frac{6C_\tau}{(1-\tau)^3}\,t^3V_RJ_3(R).
\]
This checks the constant and quantifiers in PF19. Its status remains conditional, including when it is combined with CV to describe a possible two-sided comparison.

For PF20, the original finite-window source and rates meet CV's source-adaptation hypotheses. CV supplies
\[
 \frac{N_{R,I}(t)}{t^3V_R}\ge c(t)J_{3,I}(R)
 \qquad(0<t<1).
\]
Combining this lower bound with PF16's upper bound in terms of \(\mathcal Q_4\) gives
\[
 \mathcal Q_{4,R}(t;I)\ge
 \frac{(1-t)^3c(t)}6J_{3,I}(R).
\]
The factor six, the direction, and the finite-window initial tensor are correct. This is a proved budget lower bound; it cannot be reversed into the unproved budget upper bound PF18.

The reduction pays an analytic implication from a posterior tensor budget to the entire posterior residual. It does not pay the relative budget, prove a positive \(J_3\), or finish the original non-Gaussian conformal-limit conjunction. It does not turn an estimate for a chosen cubic observable into an upper estimate for all posterior directions without the explicit new right side.

## 9. Complete disposition and execution record

| PF portion | Verdict and precise scope |
|---|---|
| PF1–PF3 | PASS: actual finite experiment, exact Gaussian-mixture density, and stated zero/range cases |
| PF4–PF6 | PASS: adopted finite DSS comparison, FKG, entrywise-to-operator argument, and curvature |
| PF7 | PASS: dimension-independent Poincare constant with its finite smooth justification |
| PF8–PF10 | PASS: variational linear comparison, mean-gradient centering, parity, and three estimates |
| PF11–PF14 | PASS: actual posterior cumulant derivatives, ordered indices, factor six, and zero-time budget |
| PF15–PF16 | PASS: unchanged original normalization and fixed-window finite-spin passage |
| PF17 | PASS: complete response bounded by the finite-window budget lower limit, in the correct direction |
| PF18 | OPEN sufficient hypothesis, not a proved estimate |
| PF19 | PASS only as the displayed conditional consequence of PF18 |
| PF20 | PASS: actual posterior budget lower bound from the independently reviewed CV premise |
| Provenance and overlap discussion | Bounded sources credited; no exhaustive novelty or fresh review of unread ancestors |

**Required corrections: none.** The review accepts the original exact 16351-byte body.

**Mathematical programs executed: zero. Legacy checkers replayed: zero.** No finite enumeration, simulation, quadrature, test grid, numerical Ising input, or fitted exponent was used. Python through uv was used only for source identities, metadata, and exact-copy checks. Web retrieval was confined to reading the DSS primary theorem; it was not numerical evidence and involved no repository mutation.

The source ledger records exact local identities, the independently read primary URL/version/ranges, and the actual partial overlap readings. The reviewer wrote only this review and allowed scratch metadata. No frozen CV body or review, author PF body, peer file, navigation file, or remote branch was modified by this reviewer.
