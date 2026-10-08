# Independent review: conditional hierarchy kernels and local noise

Unit: **Ising 3.3.8**. Date: 2026-10-08 UTC. Reviewer: curvature/contact-mass branch. Author: root. This reviewer did not write the reviewed manuscript. The annealed batch-02 antecedent is the reviewer's earlier work; the new conditional theorem and its application were independently reconstructed here. Review feedback requested an explicit mixed-background moment argument, which the author inserted before freezing.

Reviewed complete object: [hierarchical-local-noise-batch-03.md](../work/hierarchical-local-noise-batch-03.md), SHA256

`85b6ccdf097204cee6bf4af5db11d98c70755625cd36dd72e9fdfd0c2c426ecd`.

**Decision: pass at the stated scope.** No required mathematical correction remains. The conditional kernels, simultaneous whitening estimate, coarsening consistency, physical-jet extension and the actual-cubic obstruction are justified. The manuscript does not prove a new critical susceptibility gain or physical-scale uniqueness.

## 1. Conditional kernels and positivity

For `r|t`, the fine predictor `P_r sigma_x` depends on the bordering fine-grid spins and is increasing in them. Inside a `t`-cell those spins have an associated Gibbs marginal after the coarse boundary is fixed, including when that boundary produces signed fields. Thus
`Cov(P_r sigma_x,P_r sigma_y|F_t)>=0` for each realized coarse boundary. Different `t`-cells are conditionally independent; coarse-grid sites are already fixed. These facts establish both the entrywise sign and the exact stated support, before averaging over the coarsest sigma-field.

The reviewer separately reconstructed the tower identity HL8. `F_s` is contained in every intermediate sigma-field, so conditioning the nonnegative covariance in HL8 on `F_s` is legitimate. Positive semidefiniteness follows from a conditional second moment and survives this further conditioning. For `i<j`, the `j`th increment is `F_{r_{i+1}}`-measurable, while the conditional expectation of the `i`th increment on that sigma-field is zero. This proves **conditional** orthogonality HL9, not only annealed orthogonality.

Summing the increments and expanding consequently gives `sum_i K_i^(s)=Q_s` exactly. The signed-field covariance upper bound is applied to `Q_s`, not to an uncontrolled signed source cumulant. Since all `K_i` entries are nonnegative, their individual rows fit in the single row budget `chi_s`. These arguments use countably many site pairs and finitely many levels, so a common almost-sure version is available.

## 2. Whitening charge and removal of a level-count loss

The graph-Laplacian identity HL13 is exact: symmetry and the definition of the row sum turn `diag(lambda_i)-K_i` into the half-sum of squared differences. The sign needed here is entrywise positivity of `K_i`, which Section 2 actually proves. Thus the added Gaussian covariance is positive semidefinite on every finite block.

Using Hilbert weights gives

\[
\sum_i\operatorname{tr}\operatorname{Cov}(H_i\mid F_s)
=\frac12\sum_{i,x,y}K_i^{(s)}(x,y)\|v_x-v_y\|_H^2.
\]

There is no missing factor of two. The reversed partial sums of independent centered Gaussian increments form a Hilbert martingale. Conditional Doob gives the factor four in HL15. Taylor's second-order remainder has factor one-half, and the first derivative cancels because the added entire Gaussian path is independent of the colored hierarchy conditional on `F_s`. Their product gives the constant two in HL16.

The critical absence of `J` is valid: the charge sums the kernels **before** applying `sum_i K_i=Q_s`. Replacing that identity by `J` separate row bounds would be weaker, but is not what the proof does. Multiplication by a bounded `F_s`-measurable insertion is legitimate; the stated limitation concerning a finer-grid insertion is necessary.

## 3. Whole-cell path replacement and higher moments

Conditional on `F_s`, each coarse-cell residual endpoint is centered subgaussian in every Hilbert direction with trace proxy `a_C`. The corresponding sequence of finer predictions is its martingale under successively revealed fine grids. The maximal Hilbert moment estimate therefore has a constant depending on the fixed moment order, independent of the number of reveal times. This applies both to original cell paths and the matching Gaussian paths.

Distinct coarse-cell paths are independent conditional on `F_s`. Replacing one whole path at a time cancels the constant, linear and quadratic Taylor terms, and pays the cubic maximum-norm moment `C a_C^(3/2)`. The Banach space with the maximum norm over levels need not be Hilbert: only Taylor expansion takes place there; Doob was already applied to the Hilbert-valued martingale. This proves the claimed no-level-count cubic error.

The final insertion after HL22 correctly fills out the polynomial-moment extension. At every Lindeberg stage, take the product of the independent cell reveal filtrations. The sum of original and Gaussian cell paths is a Hilbert martingale. Its endpoint directional proxies add to trace at most `A`, which gives uniform maximal moments for every fixed order. The common predictor need not have a uniformly bounded **conditional** moment; annealed Jensen applied to the original normalized field gives the required annealed bound. For whitening, maximal Gaussian moments scale as powers of the charge. Taylor cancellation then preserves the stated cubic and quadratic error orders for every fixed-degree product. Constants may depend on the degree and probes, as the manuscript states.

The countable-cell passage uses square-summable trace proxies and the maximal tail estimate, and is valid for the stated applications. In those applications the fixed-scale coefficients are also absolutely summable, so the original spin source itself is unambiguous.

## 4. Spatial regularity and physical scale jets

For Schwartz probes, the gradient envelope is uniform when its argument is moved a bounded distance `O(s/L)<=O(1)`. Therefore the sum over sites costs `O(L^3)`, and the difference of coefficients gains exactly `(s/L)^2` in the quadratic charge. The row budget is the total `Q_s` row budget. This proves HL21 with the unchanged original variance normalization.

For the weighted distribution version, `rho(u)=(1+|u|^2)^(-2)` and its gradient supply integrable square envelopes. The Lipschitz bound for point masses in `H^(-h)(R^3)` needs

\[
\int |k|^2(1+|k|^2)^{-h}\,dk<\infty,
\]

which is exactly `h>5/2`. The manuscript correctly distinguishes this from the weaker `h>3/2` threshold for the colored covariance construction without spatial whitening. The derivative of `rho` accounts for the weight difference as well as the translated point mass difference.

For the physical interval weights in `H^(K+1)(I;R^m)`, the previously reviewed fixed-grid path proof supplies the normalization and gradient jets. The same coefficient estimates apply after taking the required finite list of `t` derivatives. Sobolev embedding controls derivative evaluation through order `K`. Every grid and every Gaussian coordinate remains fixed throughout the interval; no derivative of an integer grid selection is taken. The Gaussian site construction also serves all fixed probes without redefining their law separately.

## 5. Coarsening and annealed contact mass

Merging consecutive original increments preserves conditional orthogonality and therefore adds their conditional covariance kernels. Row sums add too. Sums of the independent Gaussian increments then have exactly the law constructed directly on the shortened chain. This proves consistency at a fixed terminal sigma-field. It does not identify two constructions made with different terminal conditioning fields; the manuscript avoids that claim.

For HL24, averaging the conditional kernel recovers the earlier annealed nested-grid innovation. An `s`-cell contains exactly `(s/t)^3` full `t`-interiors for `t|s`; the innovation kernel vanishes on the intervening `t`-grid. Thus the total expected row mass divided by `s^3` is `m_t-m_r`. Summing over levels gives `m_s` since `m_1=0`. Conditional translation invariance is not needed or assumed.

## 6. Native obstruction HL26

The reviewer counted the prescribed event directly. The external nearest-neighbor boundary of `{1,2,3}^3` has `6*9=54` distinct sites. The three listed fine-grid sites are interior and distinct from them, giving 57 prescribed spins.

At `x=(1,1,1)`, the `r=2` cell is a singleton. Its six neighbors have three prescribed plus and three prescribed minus values, so its induced field is exactly zero and `Q_2(x,x)=1`. Under `F_4`, the induced boundary is all plus and the conditional cell law ignores interior fine-grid values not contained in `F_4`; the conditional mean at this corner is strictly positive. Hence the diagonal realized difference is negative exactly as HL26 states.

For every original Gibbs configuration, a one-site conditional probability is at least `(1+exp(12 beta_c))^(-1)`. Successive conditioning and averaging therefore give the event probability lower bound to the 57th power. This is an obstruction in the prescribed lattice, state and critical temperature, not only on a finite toy graph. It refutes positivity of the raw difference of realized conditional kernels. It does not contradict the tower-averaged identity HL25.

## 7. Verification scope and remaining claims

The review read the exact nine-spin result file reporting 5,079 rational assertions and the negative path diagonal `-225/1681`. It did not rerun that computation or old batch-02 checks: the new analytic reconstruction above is the independent evidence relevant to the theorem. The finite enumeration is correctly described as bookkeeping validation, and no three-dimensional exponent is inferred from it.

The summable example `s_j asymp 2^j/(1+j)` has the stated errors `(1+j)^(-3/2)` and `(1+j)^(-2)` even with order `j` hierarchy levels. This remains an approximation of one sample's nested information and conditional noise. The surviving coarse predictor and random intensities need not approach a unique physical-scale law. Their retained randomness, the missing critical mass gain, and the unresolved fixed-power/conformal target are all stated accurately.
