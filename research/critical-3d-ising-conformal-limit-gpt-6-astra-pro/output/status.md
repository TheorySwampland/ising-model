# Research status

Updated 2026-10-03. The [fixed critical-lattice proposition](../input/problem.md) remains unresolved. This unit has not established its pure-power normalization, unique full law, non-Gaussianity, or special conformal covariance. Auxiliary comparisons and method obstructions are not a solution of that conjunction.

## Latest: an actual-graph observation theorem and its limitation

The [Gaussian-readout note](../work/gaussian-readout-admissibility.md) proves, on every finite zero-field ferromagnetic graph with nonnegative source weights, that an observation `Y=L rho+Z`, `Z~N(0,Sigma)`, preserves

\[
2\left[\operatorname{Var}\mathbb E(MM'\mid Y)-\operatorname{Var}\mathbb E(M^2\mid Y)\right]\le-\kappa_4(M)
\]

whenever `Q_ij<=beta_ij` for distinct sites, where `Q=L^T Sigma^{-1}L` and `beta_ij=atanh(tanh(K_ij)^2)`, zero on nonedges. This includes correlated difference-type Gaussian readouts and has no volume factor. The proof derives the induced-color partition lattice condition and its explicit edge slack, then applies GKS and posterior FKG. It does not assert that the information difference is nonnegative for every correlated readout.

A PSD precision with nonpositive off-diagonal entries has at most twice its rank in active sites and is bounded in Loewner order by twice its diagonal. On a fixed finite nearest-neighbor cubic graph, the sharper condition `Q_ij<=beta_ij` is necessary and sufficient for posterior FKG: explicit color configurations attain the minimum lattice slack at every pair. Applying the rank lemma on the two parity classes proves the sharp bound `N_active<=4 rank(Q)<=4 dim(Y)`. A rank-one signed plaquette readout attains equality. This rules out fixed-rank dense Gaussian coarse-graining within this proof method even for the fixed interacting model; it does not rule out weaker covariance arguments or nonlinear readouts.

An explicit homogeneous square at `tanh K=1/3`, with the sum of its four spins as source, violates the fourth-defect bound after observing the sum of the four overlap colors. The violation is exactly `12288/18491`. The genuinely Gaussian readout `Y=5 sum rho+Z` also violates it, with a strictly positive rational lower bound certified by a Gaussian tail estimate. The example is a finite auxiliary observation counterexample, not a negation of the critical-lattice target.

The first-order Gaussian response is explicit for each finite graph: the odd response is `r^T Q r`, with `r_i=F_i^2`, and the even response vanishes. No graph-uniform second-order remainder is proved. Such control on the inverse-bubble scale remains the missing step.

## Optimal information-preserving Gaussian completion

The [completion theorem](../work/optimal-gaussian-completion.md) retains a prescribed positive output `Y_0=v^T rho+Z_0` and asks for additional Gaussian observations whose complete posterior satisfies FKG. Any such precision must dominate `vv^T`. A positive kernel argument then forces each parity-class principal matrix to have full rank, giving `rank Q>=max(n_0,n_1)` and `tr Q>=(sum_{V_0}v)^2+(sum_{V_1}v)^2`.

For a balanced cubic graph with a perfect matching, the weak uniform channel `Y_0=sqrt(tau/N) sum rho+Z_0`, `0<tau<=2 min_matching beta_e`, has an exact optimal completion. Independent local pair-sum observations attain both `rank Q=N/2` and `tr Q=tau N/2`. The original output is one orthogonal combination of them; exactly `N/2-1` additional independent-noise outputs suffice. These minima apply within the Gaussian/posterior-FKG class. This gives a constructive admissible experiment, but it does not control the nonlinear information in its growing number of pair contrasts.

## Earlier finite-model results retained

* [Star and weighted attachment bounds](../work/weighted-star-tree-attachments.md): `J_D(q)<=32 Lambda_D(q) R_D(q)`, with heterogeneous independent observations and no smallness assumption, for the stated star-source class and arbitrary source-free attached observation trees.
* [Five-response recursion](../work/tree-source-message-recursion.md): exact source-bearing tree closure and a positive sector moment cone, not a depth-uniform information estimate.
* [Squared-noise comparison](../work/cycle-syndrome-information-comparison.md): for arbitrary input priors and square-integrable targets, `J_G<=K_G` on every tree, and `J_G<=(2^r/Z_HT)K_G` on every finite connected graph. The right side is parity information in independent squared-bond components, not the final covariance/profile bound.
* [Sharpness and obstructions](../work/noise-percolation-sharpness.md): squared opening is depth-uniformly optimal; coefficient one fails on a square; the present cycle cost is exponential in cubic-box volume; separate parity groups cannot be charged independently before their bond probabilities are averaged.

## Verification

The [new checker](../checks/check_gaussian_readout.py) was executed locally and rerun, with byte-identical reports. It passed 70 complete color probability-and-target identities on six graphs, 72 posterior covariance checks, 1,521 elementary log-supermodularity checks, 108 precision/rank/PSD checks, 12 cube-edge and 16 cube-nonedge minimum-slack checks, and a sharp rank-one/four-site readout check. The square and finite-Gaussian violations are exact, with no Gaussian quadrature or floating-point acceptance. See [the report](gaussian-readout-checks.json) and [self-review](../work/review-gaussian-readout.md).

The [completion checker](../checks/check_gaussian_completion.py) passed 21 exact PSD/rank/trace certificates on seven cubic-box shapes, seven pair-contrast projection checks, five weighted/zero-support cases, and a guard showing that the signed rank-one readout cannot complete a positive average. Its [report](gaussian-completion-checks.json) was reproduced byte for byte and hashes both the checker and its exact linear-algebra helper.

Earlier reports retain their stated evidence; they were not rerun in this batch. New proofs have self-review and separate computational implementations, not independent-agent or proof-assistant certification. No literature-wide novelty claim is made.

## Continuation

The [readout audit](../work/batch-7-readout-audit.md) and latest [completion ledger](../work/batch-8-gaussian-completion.md) separate proved statements from exploratory candidates. The complete microscopic information experiment cannot be replaced by finitely many broad noisy probes merely because those probes converge in law. The next useful estimate must address that gap rather than treat another finite-tree identity as completion of the continuum target.

The predecessor and all files outside this unit remain unchanged.
