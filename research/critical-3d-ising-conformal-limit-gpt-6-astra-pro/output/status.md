# Research status

Updated 2026-10-03. The [fixed mathematical target](../input/problem.md) is unresolved. Critical non-Gaussianity, pure-power normalization, a unique full field limit and special conformal covariance have not been established. Conditional transfer theorems do not settle that conjunction.

## Latest: source-cluster boundary information and actual susceptibility screening

The [boundary theorem](../work/boundary-prediction-and-screening.md) distinguishes three finite quantities. For a nonnegative source M of variance V and a deleted vertex set S, let L(S)=V-V^S be the actual free-induced-graph variance loss, P(S)=Var E[M|sigma_S] the full original-law boundary prediction, and Q(S)=F_S^T G_SS^{-1}F_S the best linear prediction. Define T(S)=V^S-E Var(M|sigma_S). Conditioning on sigma_S imposes mixed-sign magnetic fields on the surviving graph. The checked DSS covariance inequality gives T>=0; total variance and GKS give

\[
 L=P-T=Q+(P-Q)-T,\qquad0\le T\le P\le V,\quad0\le Q\le P.
\]

No Loewner order or Gaussian conditioning rule is used. S is sampled first, and the original spin experiment used for these predictions is fresh; it is not a current-generating replica conditioned on its geometry.

Let C be the marked sourced-plus-sourceless component under the actual nonnegative endpoint mixture Q_w. On observed D put C_D=(G_ij^2), B=||C_D||, r_i=F_i^2, A=sum_D F_i^4 and R=A/(B V^2). The current first/two-visit identities and a nonnegative Rayleigh trial give

\[
 {E_{Q_w}Q(C\cap D)\over V}\ge k_*\ge{A\over V^2(2B-1)}\ge R/2,
\]

where k_*=A^2/[V^2(2r^T C_Dr-J_r)] and J_r=sum_ij F_iF_j G_ij^3 max(F_i^2,F_j^2). All diagonal and hidden-source contributions are retained. The denominator is positive when A>0. A positive-cone weighted family is also proved. This controls a random linear energy quotient directly, without taking random-domain inverse limits.

The physical source-current deletion identity remains E L(C)=V delta with delta=D_4/(2V^2). Consequently E T/V>=k_*-delta. Moreover

\[
 Q_w\{Q(C\cap D)\ge tV,\ L(C)\le\varepsilon V\}
 \ge(k_*-t)/(1-t)-\delta/\varepsilon\quad(0<t<1).
\]

On the explicitly CONDITIONAL Coulomb branch with the previous smooth ball source R tending to R_*>1/2 and Gaussian fourth moments, mean screening has lower limit greater than V/4 after normalization. A probability lower limit greater than 1/7 retains linear information at least V/8 while the deletion loss tends to zero. These necessary properties are not contradictions.

With pbar=E P(C), the prediction-biased law dQhat=P(C)dQ_w/pbar satisfies E_Qhat[L/P]=V delta/pbar<=delta/k_*. A uniform positive lower bound on this averaged absorption fraction would imply D_4/V^2>=alpha_0 R. That source-current-specific bound is NOT proved.

Three exact guards remain material. For one edge at t=tanh K with source (epsilon,1), deleting its first endpoint gives P=Q=(epsilon+t)^2 but L=epsilon^2+2epsilon t and T=t^2. Thus a source-independent deterministic prediction-to-loss fraction fails even with positive source weights. A three-leaf star gives P-Q=1/56. Mixed endpoint conditions on a four-vertex path give a negative signed suppression quadratic form -5/49 despite entrywise positivity. None of these refutes a critical source-current-averaged screening gap.

## Earlier field and operator transport retained

The [FK source martingale](../work/source-martingale-deletion-coupling.md) couples the actual original and free-deleted spin laws. Its source mean-square cost equals L, and its nonnegative error covariance controls every dominated signed probe under one coupling. It is not a vector martingale or a Wasserstein-optimality claim.

The [field transport theorem](../work/random-deleted-field-transport.md) gives mean-square local H^{-s} error at most C ell^eta under its positive-plateau and spatial-envelope hypotheses, eta=(a+2s-3)/a and (3-a)/2<s<3/2. At s>3/2 a linear bound needs no spatial envelope. Source-current averaging replaces ell by delta through concavity. On a vanishing-defect sequence with an identified undeleted tangent, the freshly sampled deleted field has the same local limit, independent of jointly convergent geometry observables. It is not the original source-biased replica. Change-of-source and actual graph-separator estimates retain their precise scopes.

The [operator theorem](../work/random-deletion-operator-stability.md) controls the full spin and squared-covariance kernels by positive source loss, with explicit selected-scale exponents; Schatten-four needs a>15/8. The [capacity note](../work/source-cluster-capacity-and-deletion.md) supplies nontrivial, energy-controlled occupation charges. Its masking and singular-trace guards remain valid. Neither field transport nor positive capacity by itself identifies an absorbing/Dirichlet limit.

## Earlier geometry and channel routes retained

[Current collisions](../work/source-cluster-collision.md) have positive source-normalized second-moment lower bounds but use augmented currents, not the physical two-current defect event. Their one-edge coefficient-one pin-transfer obstruction remains unchanged. [Selected scales](../work/selected-bubble-source-scales.md) require the stated strict inner-growth and outer-comparison hypotheses; [operator tangents](../work/overlap-operator-tangent.md) additionally require separated covariance convergence. The smooth Coulomb source ratio is conditional. Infinite-state marginals are not replaced by same-size finite free boxes.

The [four-source positive kernels](../work/source-resolved-contrast.md), [cubic response](../work/cubic-defect-response.md), [direct channel comparison](../work/defect-preserving-channel-order.md) and [common-posterior Bochner identity](../work/common-posterior-bochner.md) keep their existing proofs. A volume-uniform finite-strength response or critical gradient estimate is missing. Forest/strip even-gap windows, source inverse reductions and their obstructions remain linked through [the earlier ledger](../work/research-ledger.md). The published selected-scale restoration mapping remains authoritative over historical unpushed wording.

## Verification and next task

The new [checker](../checks/check_boundary_screening.py) treats ten models and 432 deterministic boundary/deletion cases including guards. It independently rebuilds 7,906 conditional boundary patterns and checks 64,081 entrywise covariance comparisons. Nine separate current mixtures use 2,575 support/parity states and verify the deletion identity, 100 random-boundary capacity trials, 72 joint probability bounds and eight prediction-biased identities. The cubic cell is exhaustive for deterministic boundaries, not for its current law. See [report](boundary-screening-checks.json), [sources](../input/sources/boundary-screening.json), [self-review](../work/review-boundary-screening.md) and [ledger](../work/boundary-screening-ledger.md).

Every acceptance calculation is integer/Fraction. The final report was rerun and byte-compared. Primary finite DSS and random-current inputs were read directly; these finite regressions are not certifications of those all-size theorems or of a critical screening gap. No independent-agent, proof-assistant or literature-wide novelty claim is made. All writes stay within this continuation unit.

The next boundary task is to bound the averaged screening fraction away from saturation under the actual critical source-current law, or to identify a stronger geometric/trace mechanism. It remains unproved, together with the original conformal construction obligations.
