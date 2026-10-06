# Independent audit of uniform real-tilt cumulant control

Research date: 2026-10-06. Reviewer: the amplitude-flow branch of batch 11. No other unit or author's draft was modified by this reviewer.

## 1. Artifact and verdict

The complete reviewed artifact is `/workspace/scratch/721cd34a7607/batch11-law-uniform-real-tilt-cumulants.md`, finally frozen at SHA256 `3a2aee108e36b741b4ba1add9114e2c2e893dd099c32fc7ae46c06583b84c9ae`. The initial full reading used SHA256 `540fcb1278414ecaed30b72354dcd10d13ed1c53efdbeab84c7f68e390443435`; all subsequent substantive additions and the volume-order clarification were then independently reviewed against the final artifact.

**Final mathematical verdict: passed.** Equations UC1–UC35, UD1–UD7, and UW1–UW3 have been independently checked, including the constants, signed slots, finite/infinite order, analytic continuation, and density quantifiers. No mathematical correction is requested. A wording clarification suggested after UC20 was incorporated: the translation-invariant envelope estimate is used in the infinite state after the volume/source limit, rather than asserted with the same relative Binder constant in every finite free box. The final density refinement through the common Gaussian translation volume is checked in Sections 6 and 9 below. This review is frozen for the stated final source fingerprint.

The audit below retains the checks behind this verdict. The mathematical scope is the actual critical lattice state and all real observation scales. None of the estimates supplies a positive limiting Binder defect or the centered scale integral needed for fixed pure-power normalization.

## 2. The two covariance orders are used in the correct places

Let L_f=G−C_(zf) and L_u=G−C_(zu), with 0≤f≤u and |r|≤u. For nonnegative real z, positive-field Loewner comparison gives 0≼L_f≼L_u. Separately, the retained scalar Ding–Song–Sun comparison makes every entry of L_u nonnegative. Therefore

\[
r^{\mathsf T}L_f r
\le r^{\mathsf T}L_u r
\le |r|^{\mathsf T}L_u|r|
\le u^{\mathsf T}L_u u.
\]

The first inequality is a quadratic-form order; the latter inequalities use entrywise positivity. This does not promote an entrywise matrix inequality to Loewner order. Each covariance subtracts its actual field-dependent mean. Global spin flip extends the chain to negative z.

For the positive source U=u·σ, the retained canonical representation has

\[
\log M_U(z)=g_u z^2/2+\sum_j\log(1+a_jz^2),
\qquad \mathfrak q(u)^4=12\sum_j a_j^2.
\]

Its Gaussian coefficient cancels when subtracting the second derivative at z from the second derivative at zero. Direct differentiation gives

\[
\operatorname{Var}_0U-\operatorname{Var}_{zu}U
=2z^2\sum_j a_j^2\frac{3+a_jz^2}{(1+a_jz^2)^2}
\le\tfrac12 z^2\mathfrak q(u)^4.
\]

The factor 1/2 is correct because (3+x)/(1+x)²≤3. The product's summability justifies differentiation on compact real intervals. No independent Gaussian summand or multivariate product representation is claimed or needed.

For u_N=b_N w_(√2N), the pointwise Gaussian ratio is bounded by max_(s≥0) s exp(−s²/4)=√(2/e)<1. Thus this same u_N dominates f_N and every |r_(i,N)| without an extra constant. The companion exact convolution theorem gives q(u_N)≤D B_N^(1/4). Summing three coordinate variances proves δ_N(z)≤(3/2)D⁴ z²B_N. Letting z→0 at fixed N gives d_N≤3D⁴B_N. Both constants in UC15 are correct.

## 3. Infinite-state passage and the role of D

The finite covariance inequality can be passed with fixed infinite-state normalization b_N: first fix N and z, use symmetric finite free boxes and finite source truncations, and then take the volume and ℓ¹ limits. All participating spin sums are deterministically bounded at this fixed N. Their exponentials and moments therefore pass by bounded convergence and local free-state convergence. Reflection persists and makes each tilted gradient mean zero, including for complex z in the numerator identity.

The bound q(u_N)≤D q(f_N) uses translation invariance of the final infinite state. It follows from the exact integer convolution, positive-cone monotonicity, and fourth-root Minkowski; the countable convolution is justified in ℓ¹. This bound should not be read as a same-relative-constant statement for arbitrary finite free boxes. No step in the proof requires that stronger assertion.

The scalar positive-source factorization passes through the retained Lee–Yang coordinate argument. Alternatively each scalar cumulant inequality can first be passed at its fixed order and then polarized in the infinite state. A uniform finite-box critical mixing theorem is unnecessary.

## 4. All-order polarization and the factorial budget

For n=2m≥4, the diagonal cumulant calculation gives

\[
|\kappa_n(v)|=\frac{n!}{m}\sum_j a_j^m
\le\frac{n!}{m}12^{-n/4}\mathfrak q(v)^n.
\]

Here the last step is the monotonicity of ℓᵖ norms, with m≥2. For n nonnegative sources v_j≤u_N, inclusion-exclusion over their subset sums cancels every multilinear term omitting an index. The remaining n! terms use every index exactly once. This proves the displayed polarization identity with its factor 1/n!.

There are at most 2ⁿ subset sums, each having fourth-root defect at most n q(u_N). Consequently the factor preceding q(u_N)ⁿ is at most (2ⁿ/m)12^(−n/4)nⁿ. The inequality nⁿ≤eⁿn! gives UC18 with its stated factorial. Expanding two signed gradient slots costs at most 4, and summing the three gradients costs 3. The resulting multiplier is absorbed because

\[
\frac{12^{1-n/4}}{m}\le1\qquad(n=2m\ge4).
\]

Thus |γ_(m,N)|≤(2m)! A^(2m)B_N^(m/2), with A=2eD, uniformly in every integer m≥2 and every real N≥1. This is an actual all-order bound; summing it later does not silently use constants depending on m. Odd total cumulants vanish by zero-field spin flip. No sign assertion for higher signed-slot cumulants enters.

## 5. Zero-free disk and the global real remainder

For the variance-one Y_N, max_j a_(j,N)≤√(B_N/12). Every canonical zero therefore has modulus at least ρ_N=(12/B_N)^(1/4). The numerator E[K_N exp(zY_N)] is entire at fixed N, since K_N and Y_N are bounded. Hence Q_N is analytic on the open scalar zero-free disk.

Near the origin, differentiating the local joint log generating function twice in a gradient direction gives the cumulant series. This only needs a nonzero joint generating function in a neighborhood of its origin; it does not need a multivariate Lee–Yang theorem. Reflection removes the gradient means, and E[Z_iY]=0 implies γ_(2,N)=Cov(K_N,Y_N²)=−d_N. The sign and leading coefficient δ_N(z)=d_Nz²/2+… in UC22 are correct.

The coefficient bound converges absolutely for A²|z|²√B_N<1. Since A>1, this series disk is contained in |z|<ρ_N, so the identity theorem applies. Writing q=A²|z|²√B_N, the tail for q≤1/2 is bounded by

\[
A^6 B_N^{3/2}|z|^4
\sum_{m\ge3}(2m)(2m-1)q^{m-3}.
\]

At q=1/2 the sum is exactly 128: put j=m−3 and sum (4j²+22j+30)2^(−j), using sums 6, 2, and 2 for j², j, and 1 respectively. Thus UC23 has the correct numerical constant.

For real z outside this disk, the already established positive-field inequality and d_N≤2C_EB_N give an error at most 2C_EB_Nz². The condition q>1/2 bounds this by 4C_EA²B_N^(3/2)z⁴, and 4C_EA²≤128A⁶. This proves UC4 with C_T=128A⁶ on the entire real axis. The draft correctly keeps the smaller disk condition for complex z; it does not make a global complex assertion.

## 6. Density, common real tilts, and simultaneous pin localization

Put θ(t)=d_(eᵗ)/B_(eᵗ). The retained lower time mean is at least 1/6, while the common-center calculation checked in Section 9 gives 0≤θ≤3/4+ε, with ε≥0 logarithmically integrable. The all-scale upper bound C_D remains available independently. For E_η={θ≥η}, every finite-time average satisfies

\[
\frac1{T-t_0}\int_{t_0}^T\theta(t)\,dt
\le\eta+(3/4-\eta)
\frac{|E_\eta\cap[t_0,T]|}{T-t_0}
+\frac1{T-t_0}\int_{t_0}^T\epsilon(e^t)\,dt.
\]

The last term tends to zero. Rearranging before taking lower limits proves the final bound (1/6−η)/(3/4−η) in UC5. The denominator is positive for 0<η<1/6. The argument establishes positive lower logarithmic density, rather than merely an unbounded set of scales.

The inequality B_N≤2 follows from variance one and E[Y_N⁴]≥1. On E_η, selecting z_η²≤η/(4C_T√2) absorbs the global remainder for every |z|≤z_η simultaneously and gives δ_N(z)≥ηB_Nz²/4. Monotonicity in |z| extends this to all real z with c_η=ηz_η²/4, taking z_η≤1. These choices work on one set E_η and require neither B_N→0 nor a small-z/time-average interchange. The mixed exponential covariance in UC31 is exactly −M_N(z)δ_N(z).

For the spatial window, every omitted two-pin summand is nonnegative. The companion separation theorem makes the normalized near-pin contribution logarithmically integrable for α<3/4. Its tail bound at R_N^cut=√(4(1+λ)loglog(3+N)) is at most C/[log(3+N)]^(1+λ), also integrable. Adding the integrable two-mark projection proves UW2. Thus the window residual has the same lower time mean and the same upper bound 3/4+ε. The same density calculation gives the final constant in UW3, and its set is contained in E_η. The full real-tilt lower bound and the restricted pin budget therefore hold on the same set, with no assumption about convergence of conditioned pin laws.

## 7. Normalized response expansions

For h(u)=u−log(1+u), direct integration gives

\[
0\le u^2/2-h(u)=\int_0^u\frac{t^2}{1+t}\,dt\le u^3/3,
\]

\[
0\le4h(u)-\frac{2u^2}{1+u}
=2\int_0^u\frac{t^2}{(1+t)^2}\,dt\le2u^3/3.
\]

Applying these to the scalar canonical masses and using Σa_j³≤(Σa_j²)^(3/2) yields UC33 and UC34 with exactly their stated constants. The relative error of H_N against B_Nz⁴/24 is at most |z|²√B_N/(3√3). Thus H_N remains bounded below by a fixed multiple of B_Nz⁴ in 0<|z|²√B_N≤1.

Dividing UC34 by this denominator gives Xi_N=4+O(|z|²√B_N). Multiplying UC4 by z², dividing by the same denominator, and using θ≤C_D gives Theta_N=12θ+O(|z|²√B_N). This proves UC35 with constants independent of N and z in the stated region. Its fixed-z near-Gaussian consequence is legitimate, but it asserts no interchange with an infinite-time average.

## 8. Source boundary and remaining gap

The reviewer checked the complete retained own-unit matrix/absolute-field and Lee–Yang coordinate proofs earlier in this batch, rechecked their relevant displayed hypotheses here, and independently proved the companion Gaussian envelope and pin-window inputs. The source record correctly separates Ding–Song–Sun's scalar covariance theorem from its derived matrix consequence, and scalar Lee–Yang facts from the new signed-slot magnitude estimate. This audit does not claim a fresh complete rereading of every primary article credited in the own-unit dependency chain.

The draft's stated limitations are necessary and accurately retained: UC4 is measured against B_N^(3/2), not against d_N at arbitrary scales; UC6 holds on a positive-density set, not every large scale; neither supplies a positive Binder limit. The surviving full curvature or two-pin residual must still be centered across scales. Fixed pure-power amplitude, the complete non-Gaussian full-sequence field law, and the conformal conclusion remain open.

## 9. Audit of the final common-center density refinement

The reviewer read the complete own-unit `work/signed-cumulant-current-response.md`, Sections 1–6, and the complete `work/review-signed-cumulant-current-response.md`, Sections 1–7, in this continuation. The independently checked inputs include the finite-current counting proof with repeated labels, positivity and boundedness of K₄=−κ₄, the prescribed free-state passage, the relative-coordinate Gaussian sums, and the differentiated theta-series errors. This was a complete reading of those retained proofs, not a title or abstract check.

Here is the argument needed for the refinement. Put F_N=B_NV_N²=−κ₄(w_N·σ). Translation invariance and K₄≥0 give, in the notation of the source note,

\[
F_N=(\pi/2)^{3/2}N^3 Z_4(N)(1+e_4(N)),
\qquad
Z_4(N)=\sum_{d_2,d_3,d_4}K_4(0,d_2,d_3,d_4)e^{-R_4/(2N^2)}.
\]

The relative quadratic form is R₄=Σ_i|d_i−d̄|²=(1/4)Σ_(i<j)|d_i−d_j|², with d₁=0. It is positive definite in the nine free coordinates. The diagonal contribution gives Z₄≥2, and 0≤K₄≤2 controls the differentiated lattice sums. All sums therefore converge absolutely at fixed N.

The periodized center factor has the exact Poisson expansion

\[
\Theta_{4,N}(b)=(\pi/2)^{3/2}N^3
\sum_{k\in\mathbb Z^3}e^{-\pi^2N^2|k|^2/2}e^{2\pi i k\cdot b}.
\]

Its relative nonconstant term δ₄ and logarithmic derivative are bounded uniformly in b by an exponential and by N² times that exponential. The relative total error is e₄=E_(4,N)δ₄. Differentiating this defined error gives

\[
\dot e_4=\mathbb E_{4,N}\dot\delta_4+
\operatorname{Cov}_{4,N}(\delta_4,R_4/N^2).
\]

Since E_(4,N)(R₄/N²)≤CN⁹ from the Gaussian sum bound and Z₄≥2, the covariance is still exponentially small. Thus |e₄|+|dot e₄|≤C exp(−cN²), after adjusting constants. This verifies a differentiated relative error, rather than differentiating an unspecified big-O assertion.

Consequently

\[
\dot{\log F_N}=3+\mathbb E_{4,N}(R_4/N^2)+\rho_N,
\qquad |\rho_N|\le Ce^{-cN^2}.
\]

The exact native heat identity and k_N+c_N=3 give, independently,

\[
\dot{\log F_N}=12-12d_N/B_N+e_N/B_N.
\]

Equating these identities proves

\[
\frac{d_N}{B_N}
=\frac34-\frac1{12}\mathbb E_{4,N}(R_4/N^2)
+\frac{e_N}{12B_N}-\frac{\rho_N}{12}
\le\frac34+\epsilon_N,
\qquad
\epsilon_N=\frac{|e_N|}{12B_N}+\frac{|\rho_N|}{12}.
\]

The mean of R₄ is nonnegative. The native Binder lower bound makes the first error integrable in dN/N, and the second is exponentially integrable. This proves the precise upper bound used in the final density calculation. Raw monotonicity alone yields the weaker upper bound 1 plus an integrable error; the additional 1/4 improvement comes from the single common translation volume N³.

The current source retained in the own-unit proof is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Sections 3.1–3.2. Only its dimension-independent finite switching identity is involved, and the own-unit note gives the complete counting proof used above. This review does not reimport that paper's four-dimensional triviality theorem or identify nonlocal current events by local weak convergence. The source and infinite-volume boundaries therefore remain valid for this three-dimensional deduction.
