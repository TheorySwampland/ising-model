# Disorder composition review

Date: 2026-10-08. The complete derivation and infinite-volume scope are in [disorder-composition.md](../work/disorder-composition.md). The finite theorem and the written exposition were independently checked by the covariance skeptic. No numerical enumeration was needed or rerun.

## Established result

For every finite free zero-field Ising graph, arbitrary signs, and finite magnitudes \(J_e\ge0\),

\[
R_{\eta\theta}\ge R_\eta R_\theta,\qquad
F_{\eta\theta}\le F_\eta+F_\theta,\qquad
|F_\eta-F_\theta|\le F_{\eta\theta}.
\]

Thus a finite sign change in any signed background has normalized ratio between \(e^{-F_\theta}\) and \(e^{F_\theta}\). The controlling cost is measured in the positive model with the same magnitudes, without an inverse background disorder ratio. It is nondecreasing in every magnitude.

At the actual critical point the infinite-volume consequence is uniform over every deterministic zero-field field \(|\kappa_e|\le\beta_c\):

\[
\left|\log\mu_\kappa
\exp\left(-2\sum_{e\in D}\kappa_e\sigma_e\right)\right|
\le F_{\beta_c}^{\mathrm f}(D)
=F_{\rm hom}(\mathcal L(D)).
\]

Here \(D\) is finite and \(\mathcal L(D)\) is its changed dual flux boundary. The right side depends only on that finite geometry. A pure gauge change has right side zero but can still change the raw spin law; no fidelity statement follows.

The previously proved planar and nonplanar positive-background bounds transfer immediately to this arbitrary critical background. The four-ratio logarithm additionally obeys

\[
|M_\kappa(A,B)|
\le2\min\{F_{\beta_c}^{\mathrm f}(A),F_{\beta_c}^{\mathrm f}(B)\},
\]

with no separation improvement or positivity assertion. Overlapping masks use symmetric-difference composition and the changed coupling field for the second flip.

## Normalization and inequality check

Every even high-temperature subgraph has a unique coordinate vector in a chosen cycle basis. Replacing each coordinate bit by an Ising spin gives

\[
Z_\eta=
\left(2^{|V|}\prod_e\cosh J_e\sqrt{\tanh J_e}\right)
\sum_\tau
\exp\left(\sum_e-\frac12\log(\tanh J_e)\,\tau_{\Gamma_e}\right)
\tau_{D_\eta}.
\]

The coefficient is exact; there is no cycle-rank normalization factor. Bridge contributions cancel because their interaction support is empty. Dividing by the positive-reference expression gives the dual monomial correlation. Sign composition is multiplication of those characters.

The dual interactions can have odd cardinality and can include one-spin fields. The complete duplicate-spin proof in the work note verifies the needed general GKS I and II without a parity restriction. It uses only nonnegative polynomial coefficients and nonnegative monomial integrals under the four-point single-site measure of the sum/difference variables. It does not assert FKG association for arbitrary increasing observables of a general multispin model.

The classical attribution is Kelly–Sherman, [Journal of Mathematical Physics 9 (1968), 466–484](https://doi.org/10.1063/1.1664600). Its bibliographic abstract records the arbitrary-subset formulation; the publisher's full article was not accessible in this session. The theorem's exact scope is therefore justified here by the complete self-contained proof, rather than by an unread proof or an unverified extension from pair interactions. No historical novelty claim is made.

The derivative

\[
\frac{d}{dJ_e}\left[-\frac12\log\tanh J_e\right]
=-\frac1{\sinh(2J_e)}
\]

has the required negative sign. Dual GKS II therefore proves the magnitude monotonicity. Zero magnitudes are treated by continuity of the original finite spin partition functions, avoiding an unjustified substitution of infinite dual couplings.

## Infinite-volume check

The finite-flip exponential is a bounded local observable bounded away from zero. Thus free-box local convergence passes its normalized ratio directly, even if the background sign field is infinite and its total bare partition ratio tends to zero.

For the positive reference, increasing the volume can be viewed as adding zero-coupling edges followed by increasing their magnitudes. Consequently the finite-flip cost increases with volume and remains at most \(2\sum_{e\in D}J_e\), giving a finite exhaustion-independent limit. Magnitude comparison then bounds it by the homogeneous reference.

At arbitrary bounded magnitudes, the comparison is established for every signed free-box local weak limit. The finite tilt identifies the corresponding sign-flipped limit along the same subsequence. Extending this to every Gibbs state is licensed only in the already proved uniqueness regime, including \(|\kappa|\le\beta_c\). No all-state claim above that regime and no quotient of infinite partition functions is used.

For a finite collection of geometric insertions, composition is first proved in a common free box, then all local ratios are passed to the infinite state. Individual planar estimates may then be applied in that state. The common finite box need not have all the reflection symmetries used in the separate planar proof.

## Signed-background warning

The composition inequality is based at the unfrustrated partition function. It does not become supermultiplicativity of relative ratios in an arbitrary signed background.

On one cycle, let \(\eta,\theta,\psi\) flip three different edges. With \(r\in(0,1)\) the common odd-holonomy ratio,

\[
\frac{Z_{\eta\theta\psi}Z_\eta}
{Z_{\eta\theta}Z_{\eta\psi}}=r^2<1.
\]

The additional flips are disjoint, so this is an actual negative covariance of their positive exponential insertions in the signed background. In cycle coordinates the background inserts a character of both signs into the dual weight; the positive-measure GKS proof no longer applies after that insertion.

This distinction also prevents promotion of the result to signed-energy GKS. For overlapping masks, the original exponential densities do not multiply according to symmetric difference unless the second density uses the already flipped background.

## Review outcome

The independent reviewer approved the finite normalization, all-support multispin proof, monotonicity, zero-edge passage, infinite-volume selection, arbitrary critical background bound, pure-gauge qualification, and overlapping-mask four-ratio estimate. The sole written-file correction was to require a nonempty planar representative in the formula involving \(A/P\); the empty case was already handled as pure gauge. That correction is included.

The theorem and the geometry-transfer corollaries are ready for the natural research batch. No files outside this unit were changed and no commit was made by this task.
