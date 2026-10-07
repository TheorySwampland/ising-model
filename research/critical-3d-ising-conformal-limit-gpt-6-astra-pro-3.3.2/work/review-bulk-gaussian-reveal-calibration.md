# Independent review: full Gaussian bulk reveal calibration

Unit: Ising 3.3.2. Batch 22. Reviewer: independent non-author agent `early_unit_audit`.

**PASS for BG1–BG31, including the full infinite record construction and the stated absolute calibration error.** The complete [main proof](bulk-gaussian-reveal-calibration.md) was read at its first frozen version, 24154 bytes, SHA-256 `5dd066f22cfdc5f4d52f52efaab24aaa0acfe3a6ea00a51e47bcc18cb1c7b066`. The reviewer requested one scope clarification in its introductory paragraph: the error compared with `B_N²` is absolute, not an error divided by `B_N²`. The author made exactly that clarification. The final paragraph was reread; the final complete file has **24237 bytes**, SHA-256 **`4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`**, Git blob **`eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb`**. No mathematical repair was needed.

## 1. Inputs and actual review scope

The finite Gaussian cubic and complete linear mechanisms remain credited to 3.3.4 `weak-noise-transfer.md`, blob `68cc84dfc6564ef627f0888c349b2477e87d688b`, and `sparse-observation-equivalence.md`, blob `ce911f807040958e116d17113ce1d529c4325006`, at source checkpoint `18cfbfb38e5737cf6ed73278376a59634ab1a7a2`. In the immediately preceding independent AL review, this reviewer read SO completely and WT §§2–5 completely, independently reconstructing the random inverse and cubic algebra. The same review read both susceptibility notes completely, blobs `4e52753101323f8d104c95965d2e9829aebdff97` and `291f4e8547cb2201c2b0be9a8de993ea032d4d8b`, and GHSC through GHSC20, blob `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`. Those exact bytes were Git-blob checked. They provide the source normalization and the final credited heat comparison here.

The new calculation uses the already independently reviewed [AL manuscript](all-scale-linear-observation.md), SHA-256 `c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817`, especially AL16–AL21. Its conditional cumulant and sixth-moment algebra was reconstructed again below with three-dimensional volume normalization and the retained factor `B_Λ`.

This reviewer did not repeat the author's four-file antecedent search or read those files merely to assign priority. Their list is a bounded scope check by the author, not a new mathematical dependency. No old all-order spectator inequality is used. Neither the author's source review labels nor any finite numerical experiment is a premise of this verdict.

## 2. Full source and row normalization

BG1 fixes the original Gaussian source and its infinite-state variance at each real N. The operator normalizer is `λ_N=F_N(0)`, not a newly standardized magnetic variance. The positive-definite Fourier argument gives `F_N(x)≤λ_N`; evenness and the completed Gaussian square give `F_N(x)≥w_xλ_N`. Summing against w yields

\[
\lambda_NW_{2,N}\le V_N\le\lambda_NW_N.
\]

Thus `n_N`, `ν_N`, and `r_N=ν_N/n_N` remain bounded above and away from zero on all real N≥1. The Gaussian row/susceptibility comparison gives `λ_N≈χ_floorN`; the all-scale susceptibility lower bound, strict refinement, and infrared upper bound give exactly BG2 and BG12. No selected sequence or two-point asymptotic enters.

In every admissible finite free box, the source is cut off but `V_N`, `λ_N`, and `ν_N` stay fixed. Entrywise GKS and positivity imply `EX_Λ²≤1`, while the algebraic relation `T_Λ(1)=√ν_N X_Λ` remains exact. A radius-floorN cube ensures `n_Λ` has a uniform positive lower bound. Thus no finite-volume variance lower bound is silently assumed.

The covariance kernel is self-adjoint in `ℓ²(N^{-3}w)`. Its nonnegative row sums are at most one because the finite potential is dominated by the original full potential. Weighted Schur gives `||C_Λ||≤1` and covariance positivity gives `C_Λ≽0`; the same row sums give the separate supremum-norm contraction. The bound `||v_Λ||_H≤1` follows directly by covariance Cauchy–Schwarz or by the displayed weighted potential square sum. These arguments do not promote an entrywise comparison to a Loewner comparison without justification.

The moment envelope is valid: even moments are expanded before taking absolute coefficient bounds; the resulting nonnegative-source moments are controlled by positive pairing and their variance. Hölder gives the mixed moments used later. The manuscript does not claim a pointwise inequality between a signed spin sum and its positive envelope.

## 3. Actual complete linear benchmarks and the bulk error

For `π_x=t_x/(1+t_x)`, the reveal conditional covariance matches independent Gaussian precision exactly. The finite Gaussian normal equation gives the exact complete projection `αZ^G((I+αC_Λ)^{-1}v_Λ)` and `Q^G≤α`.

For every observed mask, the original spin covariance has the nearest-neighbor checkerboard coercivity `G_{Λ,B}≽ηI`, with the same `η=(1/2)sech²(6β_c)` as SO. The conditional mask residual and completion of the square are applied separately for each mask. Consequently BG10 retains the actual random inverse and the complete mask-dependent coefficient class. No deterministic-coefficient trial is substituted for the full reveal optimum.

The three-dimensional weighted square sum BG11 is uniform in the center y: inside distance N, summing the infrared square over volume shells gives `O(N)`; outside, the square is at most `CN^{-2}`, and the entire Gaussian weight has mass `O(N³)`. This argument works for all y, including arbitrarily far from the source center. Multiplying by `π_x≤αw_x/λ_N` and then by `Q^G≤α` yields

\[
0\le Q^R-Q^G\le C\alpha^2N/\lambda_N.
\]

This establishes BG13 with the full weighted bulk bubble and no planar logarithm. It is an estimate on complete linear classes; it does not equate complete nonlinear posterior sigma-fields.

## 4. Exact resolvent removes the independent mixed amplitude

The new coefficient bound BG14 is valid both in finite volume and, after the construction in §6, in the full space. The alternating Neumann series converges in supremum norm since `||C||∞→∞≤1` and `α<1`. Its uniformly bounded sum belongs to H because the weight has finite total mass. Hence it coincides with the Hilbert resolvent by uniqueness. No positivity of the inverse coefficients is assumed.

Since the coefficient of X is `w_x/√V_N`, the bound on g gives exactly

\[
|\operatorname{coeff}_x T(g_\alpha)|
\le(1-\alpha)^{-1}\operatorname{coeff}_x X.
\]

The nonnegative four-point defect tensor then controls the absolute mixed cumulant by `A_Λ/(1−α)`, including every repeated label. Meanwhile `Y=√ν_NX` makes `A_Λ=ν_N^{3/2}B_Λ` exactly. Strict `B_Λ>0` follows from diagonal terms in the nonnegative tensor, and `B_Λ≤2` follows from `EX_Λ²≤1` and the fourth-moment lower bound. This is coefficientwise control of cumulant sums, not of spin random variables.

It follows that `b_α=−A_Λ+O(αA_Λ)` and, on `0<α≤1/3`, `A_Λ/2≤|b_α|≤3A_Λ/2`. The exact complete Gaussian linear predictor has no Neumann truncation remainder. The score expansion therefore gives precisely `b_α²/S_α`, with no negative `α⁵` term. The cubic is not assumed orthogonal to the record's linear span: its mixed score is computed with `X−L^G` and retains the fourth cumulant involving the resolvent statistic.

The variance S in BG20 is the sum of the four Gaussian noise-degree variances. Its last term is `E(Y³−3uY)²`; its other terms are nonnegative as well. Uniform finite moments and the lower bound on `n_Λ` yield

\[
S_\alpha=6n_\Lambda^3\alpha^{-3}(1+O(\alpha)),
\qquad k_\alpha=O(\alpha^3B_\Lambda).
\]

Consequently BG21 has an error `O(αB_Λ²)`, not an absolute `O(α)` cost that could dominate its signal. The two-sided positive Gaussian gain `≈α³B_Λ²` is valid. It remains a finite-scale fact when `B_N` decreases with N.

## 5. Strength-uniform reveal comparison with its B factors retained

The conditional Bernoulli cumulant calculation is the AL calculation with `N³` in the scalar product. A k-th coincident-site coefficient is

\[
b_N^k w_x^k\prod_jg_j(x)\,\sigma_x^k
t_x^{1-k}P_{k-2}(t_x).
\]

For odd k, the remaining spin factor is kept as T, yielding `d_N^ℓα^{-2ℓ}` at order `2ℓ+1`. For even order `2ℓ`, it gives the deterministic weighted sum with `d_N^{ℓ−1}α^{-(2ℓ−1)}`. The uniformly bounded resolvent array, its products, and the constant test all obey the same positive-envelope moment estimates. The polynomials through order six have the coefficients displayed in BG22.

For the sixth moment, the exact extra terms are

\[
20m^3\kappa_3+15m^2\kappa_4+6m\kappa_5
+60ms\kappa_3+\kappa_6+15s\kappa_4+10\kappa_3^2.
\]

The squared-third-cumulant contribution and the correlation of every odd conditional cumulant with the signal are present. Together with the normal-ordering fourth-moment correction, this proves BG23. The first two conditional moments agree exactly, so the pure linear score terms cancel.

Retaining `k=O(α³B)` gives the score-difference contributions `O(αBd)`, `O(αBd)`, and `O(α²B²d+αB²d²)`. Using only `B≤2`, `d≤1`, and `α≤1/3`, the latter are absorbed by `CαBd`. After subtracting each complete linear benchmark and dividing by α³, the complete error is exactly

\[
C\left(\alpha B_\Lambda^2+
\varepsilon_N/\alpha+B_\Lambda d_N/\alpha^2\right).
\]

Thus BG24 keeps every required B and α power. It is not a score comparison with the additional random-inverse cost omitted.

## 6. Countably many observations: existence, UI and the order of limits

This is an essential part of the proof. All passages in §6 first fix N and α. No uniform limit in those two parameters is needed to construct a record.

For the reveal experiment, `Σπ_x<∞` implies a finite mask almost surely, but this alone would not justify sixth moments. The displayed product estimate gives all exponential moments of its count J. The same estimate, or factorial moments, gives vanishing every fixed integer moment for the count outside an expanding deterministic window. At fixed N and α, every bounded-test reveal coefficient is uniformly bounded because

\[
b_Nw_x/\pi_x=b_N(\lambda_N/\alpha+w_x).
\]

Therefore full reveal statistics and their tails have the needed moment bounds. In particular the uniform bound `C_{N,α}(1+J^6)` for polynomial scores is an actual integrable envelope. It controls the sixth moments, the mixed X/cubic score, and varying resolvent arrays; almost-sure finiteness is not confused with uniform integrability.

The finite covariance operators are embedded by zero extension into one fixed H. Under the unitary map to counting `ℓ²`, their kernels are `λ_N^{-1}√w_xG_Λ(x,y)√w_y`. Entrywise convergence and the summable bound `λ_N^{-2}w_xw_y` on squared differences prove Hilbert–Schmidt, hence operator-norm convergence. Cross vectors converge in H by dominated convergence. Resolvent continuity yields H convergence of g, hence convergence at each individual lattice coordinate. The uniform supremum bound and `Σw_x<∞` upgrade this to weighted `ℓ¹` convergence. This last step allows spin-moment passage by common finite truncation and free-volume local convergence, despite the spin laws changing with Λ.

For the complete reveal-linear energy, couple all masks as restrictions of the one infinite mask. Every realized finite support is eventually contained in Λ. Conditional on that support, both covariance and cross vector converge and the inverse is bounded by `η^{-1}`. More directly its optimized energy is at most `EX_Λ²≤1`. Dominated convergence therefore identifies the limiting energy with the optimum separately for **each actual full finite mask**, allowing coefficients to depend on the whole mask. Independent absence information at the other sites carries no spin information. The spin law itself need not be coupled across boxes.

For Gaussian observations, the weighted noise series for every `g∈H` converges in `L²` with variance `α^{-1}||g||²`. Its spin series is absolutely summable by weighted Cauchy–Schwarz because W is finite. The map `g↦Z^G(g)` has squared norm `⟨g,(C+α^{-1}I)g⟩`, equivalent to the H norm. Its range is consequently closed, and the coordinate tests are dense. This identifies the entire closed linear span of the countable primitive observations with that range. The Hilbert resolvent is therefore the actual complete linear optimum, not a finite-test lower bound.

Operator/vector convergence passes its energy. Gaussian `L²` convergence gives all fixed Gaussian moments; the source-moment argument supplies the spin factors, hence the joint polynomial scores. All BG13, BG21 and BG24 pass at fixed N,α with their original constants. No complete nonlinear posterior convergence or replacement of the original infinite spin state has been assumed.

## 7. Schedule, cost and the distinction between absolute and relative calibration

Multiplying by `6r_N^{-3}` exactly cancels the leading factor `ν_N³/(6n_N³)`. With `α_N=N^{-1/6}`, the three BG25 errors have orders at most `N^{-1/6}`, `N^{-1/6}`, and `N^{-2/3}`, using `B_N≤2`. This proves BG26 on the full real tail. The error is measurable and integrates to `O(N_0^{-1/6})` against `dN/N`. The cutoff constructions are pointwise limits of measurable finite models; no subsequence selection is integrated.

The resulting error is **absolute**. Dividing BG25 by `B_N²` instead leaves

\[
C\left(\alpha+
\frac{\varepsilon_N}{\alpha B_N^2}
+\frac{d_N}{\alpha^2B_N}\right).
\]

The manuscript does not show this tends to zero when B may vanish. For example, a sufficient adapted small-strength construction would require additional control of `ε_N/B_N²` and `d_N/B_N`; the known weak Binder lower bound alone does not supply the former. This is why the clarified introduction matters. BG27 is a valid comparison with vanishing absolute error, and a positive uniform tail lower bound for its score is equivalent to the original positive Binder amplitude; neither is established here.

The full observation count has expectation comparable to `αW_N/λ_N=α/d_N`, yielding precisely the stated `N^{5/6}` and `N^{3/2}` bounds and the strict little-o upper refinement. The largest bounded-test reveal coefficient is `O(√d_N/α_N)=O(N^{-1/3})`. These concern actual finite expected physical cost despite the infinite Gaussian support. They are not convergence of complete record laws to Gaussian noise.

BG30's positive Gaussian gain at every fixed scale follows directly from the exact self-source argument. It does not transfer to reveal as α tends to zero with N fixed: the available baseline mismatch is `O(α²ε_N)` and can dominate an `α³` signal. The manuscript explicitly preserves this distinction. Finally `δ_N=B_N/2` and the already credited heat comparison give BG31 with its factor `c_*/2` and square root. No heat gap or signed scale-flow forcing is supplied by this calibration.

All asserted unconditional conclusions pass at the final hash. The original non-Gaussian amplitude, full-sequence field law, pure-power normalization and conformal covariance remain separate unresolved estimates.
