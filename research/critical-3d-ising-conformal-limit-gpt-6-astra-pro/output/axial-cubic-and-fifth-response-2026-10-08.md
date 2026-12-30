# Axial-scale bulk cubic control and the complete fifth-response gap

Research date: 2026-10-08 (Asia/Shanghai). Unit **Ising 3.3.1**.

Two independently reviewed deductions are now available. The first changes the selected spatial scales in the original bulk observation experiment and gives a two-thirds power of the original target's fourth deficit. The second computes the true fifth-degree response after both complete linear and complete cubic regression, and bounds its direct sixth-cumulant term. The full cubic correction remains present.

The [original problem](../input/problem.md) is unchanged. **All O1–O5 remain open:** fixed pure-power normalization, the prescribed full field/moment limit, non-Gaussianity of that limit, the complete OS requirements and full conformal covariance. Neither new upper bound proves a positive amplitude.

## 1. The original bulk experiment on axial regular scales

The [BR proof](../work/bulk-cubic-budget-on-plane-records.md), its [complete independent review](../work/review-bulk-cubic-budget-on-plane-records.md) and [current source record](../input/sources/bulk-cubic-budget-on-plane-records.json) retain the original critical free zero-field state. Set q(k)=G(ke1), H_n=sum_(k<=n)(k+2)q(k), and chi_N=sum_(|x|_infty<=N)G(x). Peer PL gives H_n>=c sqrt(n), while the RC endpoint alternative supplies one unbounded covariance-defined set H with

\[
H_m/H_N\le C_H\sqrt{m/N},\qquad1\le m\le N,\quad N\in\mathcal H.
\]

If H_n/sqrt(n) is unbounded, its strict records suffice. If it is bounded, PL gives the stated condition on every sufficiently large integer with another fixed constant. The proof does not decide which alternative the actual model occupies.

On these scales, the new bulk comparison is

\[
\chi_N\asymp NH_N,\qquad
\lambda_N:=\sum_xe^{-|x|^2/(2N^2)}G(x)\asymp\chi_N\ge cN^{3/2}.
\]

Indeed the selected condition leaves at least half of H_N in one fixed outer annulus. Its extra radial shell factor contributes N to chi_N. Gaussian tails are summed with the elementary susceptibility upper dilation bound. No finite free outer box is assigned this lower estimate.

Keep g_N(x)=exp(-|x|^2/(2N^2)), W_N=sum g_N, and exactly the original independent probabilities

\[
\pi_x=\frac{\alpha g_N(x)/\lambda_N}{1+\alpha g_N(x)/\lambda_N}.
\]

All absence flags and all mask-dependent coefficients remain allowed. The target X_f=sum f(x/N)sigma_x is Gaussian, or any fixed nonzero nonnegative compact smooth profile, with no symmetry or centering condition. Its original variance is V_f and its original deficit is delta_f=-kappa4(X_f)/(2V_f^2). The complete cubic improvement over the complete linear predictor satisfies

\[
\boxed{\quad
0\le\frac{\Delta^f_{N,\alpha}}{\alpha^3 V_{f,N}}
\le C_f\bigl(\delta_{f,N}^{2/3}+N^{-1}\bigr),
\quad N\in\mathcal H,\ N\ge N_f,\ 0<\alpha\le\alpha_0.
\quad}
\]

The small-strength upper threshold depends only on the model; the scale threshold and comparison constant may depend on the fixed target. The mask remains g-weighted even when the target is compact. This does not transfer a plane Gaussian optimizer or replace a random source law.

## 2. Why the exponent and the error improve

The axial scale condition gives the full-space normalized covariance envelope

\[
\frac{W_N}{\lambda_N}G(x-y)
\le C\max\{1,[N/(1+|x-y|_\infty)]^{3/2}\}.
\]

This exponent is an upper envelope on the selected scales, not an asserted physical two-point exponent. Under the deterministic coefficient-summing law mu=g/W, the same-source fourth tensor d=W U_g/lambda^2 has first moment at most2 delta_g. Its value tail is at most C T^-4 because a large value forces three labels into one small bulk cube. The square tail is C T^-2. Splitting at T proportional to delta_g^-1/3 gives the two-thirds power with all coincident labels retained.

The four-label square sum is bounded by C lambda^4 using the labeled minimum spanning tree. At the exponent3/2 one dyadic factor has power zero, but summing the two short edges first leaves a summable third power for the longest edge. There is no endpoint logarithmic loss in this particular integral.

For compact f, the proof recomputes the actual signed residual. The four contributions remain the target term, the squared outside regression mean, a repeated outside regression index, and an index already inside the triple. Their normalized good-mask costs are

\[
C_f[(1+\alpha^2)\delta_f^{2/3}
       +\alpha\lambda/W+(N/\lambda)^2].
\]

Pointwise source domination is used only inside these explicit coefficient sums. MS and PC supply the scalar variance and fourth-deficit comparisons, with their variance ratio retained. No monotonicity of orthogonal projection increments is assumed.

The already published FB raw probability formula, with L=ceil(N^(1/12)), is

\[
P(\mathrm{bad})\le C\alpha^3
[WL^6/\lambda^3+(WL^2/\lambda)e^{-cL}].
\]

Using the new selected-scale lambda lower bound makes its bracket O(N^-1). The other two sampling terms are also O(N^-1). Each mask's gain is bounded by its actual V_f, so all0<alpha<=alpha0 are covered without a lower cutoff. The older all-real FB evaluation at N^-1/2 remains correct in its broader setting.

These H scales differ from the susceptibility records used by the [published UB theorem](../work/all-strength-original-target-cubic-budget.md). No intersection, density or all-real Binder bound follows. A separately positive complete cubic gain on these same scales would force delta_f>=(b/(2C_f))^(3/2); that lower gain is unproved.

## 3. The true fifth response contains a cubic cross term

The [FS proof](../work/fifth-residual-six-point-budget.md), [complete independent review](../work/review-fifth-residual-six-point-budget.md) and [source record](../input/sources/fifth-residual-six-point-budget.json) work first in a finite original zero-field pair ferromagnet. Full cumulant Appell ordering gives

\[
W_3=\sigma_3-\sum G\sigma,
\qquad
W_5=\sigma_5-\sum_{10}G\sigma_3
       +\sum_{15}GG\sigma-\sum_5\kappa_4\sigma.
\]

The ten, fifteen and five contractions are all necessary. These polynomials preserve the raw degree filtration, but in a dependent Ising law they are not automatically orthogonal to every lower degree.

Let Y be the target after complete linear regression, S3 the complete cubic quotient Gram, r3 its response, and H35 the cross Gram between the complete linearly residualized cubic and fifth features. Then

\[
\boxed{\quad r_5=t_5-H_{35}^{\mathsf T}S_3^{-1}r_3,
\qquad t_5(S)=\kappa_6(Y,\sigma_S).\quad}
\]

The raw cubic/fifth cross Gram contains all crossing even cumulant partitions, with counts1,15,30,60 for block types8;2+6;4+4;2+2+4. Formal labels are retained even when the two features share a physical site. The formula identifies genuine additional information beyond a sixth-cumulant vector.

## 4. What is proved for the direct sixth-cumulant term

The finite peer NK pair-avoiding estimate and six-cycle matching argument are reconstructed in the new signed-source contraction. For a good mask with off-diagonal covariance row bound q<1, the complete linear residual satisfies

\[
\sum_{|S|=5}|t_5(S)|^2
\le\frac{1152}{(1-q)^2}F_B^{\mathsf T}C_B^4F_B,
\qquad C_B=G_B-I.
\]

Averaging this four-step walk over the original independent mask requires fifteen equality patterns. Repeated vertices carry one selection probability. This yields, for any deterministic nonnegative summable spin-linear target X with its actual variance V_X,

\[
E[1_{\rm good}\|t_5\|^2]
\le C V_X\left[
\alpha^5+\alpha^4\frac N\lambda
+\alpha^3\frac{N^2}{\lambda^2}
+\alpha^3\frac{\log(2+N)}\lambda
+\frac{\alpha^2}\lambda\right].
\]

The full five-term bound retains all small positive strengths. A sufficient interval for this direct term to be O(alpha^5 V_X) is C0 N^-1/3<=alpha<=alpha0, using the established all-real lambda lower rate. No claim of optimality is made. No sign of the sixth cumulant or disputed current-coupling monotonicity is used.

The actual fifth layer still includes

\[
\mathcal C_5=E[1_{\rm good}
\|H_{35}^{\mathsf T}S_3^{-1}r_3\|^2].
\]

The Schur operator bound for this expression multiplies a cross-Gram norm by the cubic energy **on the same mask**. Their expectations cannot be multiplied separately. A five-leaf finite Ising star has a strictly nonzero correction, so deleting the term is not an identity. That finite example does not refute a possible norm bound or a critical scale-uniform tail theorem.

The crude fixed-scale estimate C5<=1296 V_X m^5/120, m=sum pi_x, is sufficient for ordered observation-window limits. It is not uniform as N grows. The bad-mask contribution also has its actual alpha^3 epsilon_N cost, not automatically an alpha^5 cost. Thus this batch has not proved a complete fifth-degree or all-degree posterior estimate.

## 5. Sources, scope precision and the preceding publication

BR credits PL/RC for the endpoint scale selection, BCU for same-source spatial and regression accounting, and own UB/FB/MS/PC for the compact-target and strength-uniform composition. The already published peer FA Gaussian all-strength theorem at73ca709 is acknowledged in the [preceding concurrent intake](../input/peer-audits/73ca709-strength-uniform-cubic-intake.md). FS credits the finite NK cycle estimate, original FC normalization, DS and the full-mask AB interface. The new current source records distinguish complete newly reviewed deductions from their retained historical primary audits.

The BR author manifest's single mistaken DS unit path was corrected by its author before final review; its text did not change. All eight author/review/manifests in this batch retain their final frozen bytes. Historical scratch names or pending-review labels in copied manifests remain provenance, with current immutable locators supplied separately. The original995 BCU bytes remain in the existing exact own TXT archive. The subsequent96a3713 peer refresh also changes the older replica-localization source used for OF. Its original047b bytes are now preserved in an [exact own TXT archive](../input/peer-audits/replica-localization-047b-source.txt); the current source record retains the historical peer commit/path under origin, and the newer peer file is preserved. No frozen OF or BR/FS mathematical bytes change.

For precision, the current DS source statement now explicitly says that its original finite graph has zero external field, while allowing arbitrary fixed pins. A separately bounded external field h_* would replace DJ by DJ+h_* in its constant. The frozen DS/AB texts and their actual critical zero-field applications are unchanged; unrestricted added fields are not an established extension.

The preceding own publication is [4f87192f4d93489edb977907ac7eff842be77134](https://github.com/TheorySwampland/ising-model/commit/4f87192f4d93489edb977907ac7eff842be77134), parent8d3a8337624aac39e876634ecfea377698860c4a and tree016808d37ec682f8f39d2e09d47be3ba9e4f4c1e. All15 changed files were read back exactly at that immutable commit, and all1987 outside-unit blob/mode entries matched its immediate parent. Local synchronization was clean. Main advanced to96a3713 during readback; its exact merge parent is4f87192 and the comparison is ahead6/behind0, preserving that publication.

The [bounded tenth review](../input/peer-audits/review-tenth-uniform-cubic-publication.md) and [its15 bindings](../input/peer-audits/review-tenth-uniform-cubic-publication.json) describe the reviewed7a89 snapshot. The subsequent8d3 refresh changed only peer paths; the entire15-file publication payload was compared byte-for-byte and remained identical. This historical review is not falsely relabelled as having reviewed a later parent.

The preceding unchanged artifact gate passed838 files,132 claims,38 sources,47 records,221 dependency paths,216 pins and1885 local links in360 Markdown files, with13 negative controls and46 available members of10 recovery groups. These are artifact and declaration checks, not mathematical proof certification. The [machine-readable handoff](axial-cubic-and-fifth-response-2026-10-08.json) carries that preceding receipt; the introducing commit identifies the present research batch.

## 6. Concrete remaining work

The active original-variance common-record/common-order ordinary-fold Gamma lower amplitude remains unproved. The new complete cubic upper interface has no established positive gain or conversion to that allocation/FK law. The separate dense count-entropy challenger retains its original reference and its additional physical or reflected gap.

Within the degree route, the next precise object is the full same-mask cubic cross correction, followed by a summable all-degree response or a genuinely applicable approximation theorem. Neither a positive top-Schur lower bound nor fixed-scale factorial integrability supplies it. New peer native/augmented and operator results are being evaluated with their actual laws and hypotheses; merely sharing source notation is insufficient to combine them.

The [recovery guide](recovery-publication-2026-10-07.md) retains the user-named publications and qualified missing history. Cleanup proceeds only when needed for current source use. Other units remain read-only and equal in evidentiary standing. The original non-Gaussian conformal scaling-limit problem remains unresolved.
