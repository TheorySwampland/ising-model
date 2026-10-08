# Independent review of conditional cell Gaussianization

Reviewer: Ising 3.3.8 FK-transport investigator. Date: 2026-10-08 UTC.

Reviewed manuscript: [`work/cell-gaussianization.md`](../work/cell-gaussianization.md), Sections 1--11, equations (CG1)--(CG36). Frozen SHA-256: `ea4ff2955ecf3fe1c8fa5f430e41b278a06317deb9f49eed6b2a80f8b89d2c9b`.

**Result: passed mathematical review.** The conditional Gaussian construction, every sublinear-cell rate, whole-field comparison, stable fixed mixed moments, strong-tempered-distribution transfer, and the random local covariance comparison follow from the stated original-state inputs. No averaging of the conditional covariance, Gaussian limiting law, scale exponent, or physical-scale uniqueness is inferred.

The reviewer read the entire draft and reconstructed each argument below. No root-authored file was changed and no finite diagnostic was rerun without a new discrepancy to resolve.

## Exact state and covariance

Given the fixed grid, the complementary finite cells have independent original-temperature Gibbs laws, with arbitrary signed fields induced by the observed spins. Conditional FKG and the stated Ding--Song--Sun inequality apply to these fields and to further arbitrary signed linear source tilts. The row sum bound is at most `chi_r`, since all displacements between sites in one cell have infinity norm at most `r-2`.

Each conditional covariance matrix is finite and positive semidefinite. Its measurable matrix square root defines one Gaussian vector per cell. Reusing those vectors for every probe and every observation size at the same grid spacing yields an actual field, and not just compatible scalar covariances. The diagonal bound by one guarantees the almost-sure sampled Schwartz convergence, and the later Hilbert construction makes the infinite cell sum quantitative.

Conditional mean and covariance in (CG9) match exactly. Total covariance then gives (CG10), including the reference variance one. No extra fitted or modified normalization is needed.

## Dimension-free conditional Hilbert moment

For `b_x=<h,v_x>`, the finite-field covariance bound must be converted into a quadratic-form estimate by the row-sum Schur inequality. The manuscript does this explicitly in (CG13); it does not infer a Loewner comparison just from entrywise bounds. Integrating the tilted variance twice proves the centered directional MGF estimate with deterministic operator proxy `K_C`.

The Hilbert moment proof is dimension-free. Scalar subgaussian tails give a finite constant for each even moment. Integrating the scalar estimate against an auxiliary Gaussian vector reduces the norm moment to a moment of `<Z,K_C Z>`. Convexity with normalized eigenvalue weights bounds this by a constant times `(Tr K_C)^k`. The factors in (CG15)--(CG16) have the correct direction. Interpolation covers the remaining positive moments. No comparison of individual Taylor coefficients of ordered MGFs is used.

The same operator dominates the Gaussian replacement covariance, so the Gaussian term obeys the same moment budget. This applies to any finite-dimensional span of the site coefficients, with constants independent of its dimension.

## Cell replacement and whole-field rate

Conditioning on the grid makes the common replacement background independent of the cell being changed. The first two Taylor terms agree because the residual and replacement have equal conditional means and covariance. The third absolute remainder does not vanish in general; its bound is proportional to `a_C^(3/2)`. Summing gives `A sqrt(a_*)` exactly as in (CG17). This is valid with a bounded grid-measurable multiplier because the conditional upper bound is deterministic.

For the weighted distribution coefficients `v_x=Gamma_L^(-1) rho(x/L) delta_(x/L)`, the delta norm in `H^(-s)` is finite when `s>3/2`. The total sampled squared weight is `O(L^3)` and the count inside a cell is at most `r^3`. Dividing by the original variance comparison yields

`A <= C q_(L,r)` and `a_* <= C q_(L,r) (r/L)^3`.

Hence the whole-field error is `C q_(L,r)^(3/2) (r/L)^(3/2)`, uniformly in the grid phase. This remains small for every sublinear spacing even if the total residual variance is not small. Countable-cell limits are justified by conditional square-summability and bounded continuity of the functional.

## Stable moment comparison

The polynomial identity (CG24) is exact conditionally. The centered part of every mixed replacement background has a total conditional subgaussian proxy bounded by `A`; its noncentered part is the unchanged predictor `P_r X_L(f)`. Thus the moment estimate retains the factor `1+|P|^(n-3)` rather than claiming a uniform conditional bound on the predictor.

Conditional Jensen and the original signed-probe pairing envelope control that factor after averaging. The higher replacement terms `a_C^(j/2)` are bounded by a fixed constant times `a_C^(3/2)`, since `a_*` is uniformly bounded. Polarization after rescaling each probe gives the product of probe seminorms in (CG26), including repeated probes and arbitrary signs. Bounded grid insertions are still permitted. The distinction between zero odd annealed moments and possibly nonzero inserted or conditional odd moments is correct.

## Compactness and transfer of the full law

The original weighted second moment follows from its positive covariance envelope and the finite Fourier integral when `s>3/2`. Exact covariance transfers that moment to the Gaussianized field. Applying the covariance identity to smooth compact cutoffs and then removing them also justifies the Fourier probes with the polynomially decaying weight used here.

The compact embedding needs the extra decay and regularity shift included in Section 7. In unweighted coordinates it is multiplication by `(1+|x|^2)^(-1)` from `H^(-s)` to `H^(-s-1)`. A compactly supported smooth multiplier gives compactness by local Rellich (or its adjoint). All finitely many derivatives needed in a Sobolev multiplier bound tend uniformly to zero in the cutoff tail, so these compact maps converge in operator norm to the desired multiplier. This establishes compactness; a bounded second moment in the original Hilbert norm alone would not have done so.

The target weighted Hilbert space maps continuously into the strong dual of Schwartz space: every bounded Schwartz set has a bounded corresponding weighted positive-Sobolev norm. Tightness in this separable Hilbert space and equality of limiting Schwartz characteristic functionals identify the subsequential laws. Schwartz evaluations generate the relevant Borel laws through a countable separating dense family. This proves the claimed equivalence for all real observation scales, with no implicit choice of a preferred subsequence.

The scalar amplitude remains precisely the original `Gamma_L`; convergence of `Gamma_L/L^kappa` is correctly left independent of the approximation theorem.

## Local random covariance

The row-mass matrix `diag(lambda)-Q_C` is a positive semidefinite graph Laplacian because the conditional covariance entries are nonnegative. Its exact quadratic form is the one in (CG33), with factor `1/2`. The added Gaussian can be chosen conditionally independent of the predictor-plus-colored-Gaussian field. Its sum with the original Gaussian vector has diagonal conditional covariance, giving the law in (CG34).

For a smooth probe, the difference of its coefficients inside a cell is bounded by `(r/L)` times a local gradient envelope. Summing the row bound against that envelope gives the conditional covariance-trace error `C q_(L,r)(r/L)^2`. The bound is uniform in the retained boundary configuration. The vector version follows by summing the finite coordinate variances.

Conditional centering removes the first Taylor term in this additional Gaussian perturbation, giving the `C_b^2` bound. Fixed polynomial moments begin at degree two and use the same deterministic small covariance proxy and previously controlled predictor moments; the same rate is valid with bounded grid insertions. Therefore (CG36) follows by the triangle inequality. The manuscript correctly retains both errors instead of claiming that the second is always dominated when `q_(L,r)` is small.

This local approximation is stated only for fixed smooth probes. It does not apply a spatial Lipschitz bound to delta distributions in the weaker whole-field norm. The colored replacement already supplies the whole-field theorem.

## Limitation retained after review

The original grid predictor and the random conditional covariance remain correlated, and their physical-scale law is not identified by these estimates. The local intensity `lambda_x` also remains random. No same-sample Cauchy property across physical scales, deterministic-white replacement, Binder lower bound, or conformal Ward identity is certified here. The reviewed result is a controlled replacement of microscopic cell laws while keeping that unresolved macroscopic information.
