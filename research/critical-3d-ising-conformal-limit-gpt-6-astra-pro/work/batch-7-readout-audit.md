# Batch 7 — observation admissibility and direct-target audit

Date: 2026-10-03. Resumed remote main: `1f3623bf2f4f1a35261f6f425238d31994354384`; base tree: `2d1b41c8ada187c075f26baad866fba26fe557ef`. The predecessor subtree remains pinned to `bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04`. The unchanged target is in [input/problem.md](../input/problem.md). Earlier batches are recorded in [the prior ledger](research-ledger.md).

## Reassessment

The all-tree comparison still leaves its random-partition information functional unbounded. Several attempts to charge its components independently or reveal internal branch variables introduce extra information and lose the required source attenuation. A finite floating-point scan did not establish the missing estimate and is not cited as proof.

A separate attempt replaced the cycle-conditioned independent-bond model by two random-cluster partitions. Small floating-point matrix tests suggested a possible comparison for genuine Ising noise, but arbitrary mixtures of subgroup-noise channels supplied counterexamples to the abstract version. A proposed comparison using the support of two sourceless currents also failed for general signed targets, including a matched prior. Nonnegative squared-magnetization targets were not disproved by those tests. None of these observations is a theorem about the desired general-graph bound, and no exact certificate for those exploratory counterexamples is included in this batch. They are retained only as unproved directions, not dependencies of the result below.

The resulting decision was to test the observation step itself: whether finitely many Gaussian-smoothed continuum probes can replace the microscopic overlap experiment while preserving the fourth-cumulant inequality. That replacement is false in general.

## Proved and checked

The [readout theorem](gaussian-readout-admissibility.md) starts from the exact total-covariance identity. It proves the fourth-defect upper bound for every finite ferromagnetic graph when each off-diagonal Gaussian input precision entry is at most beta_ij=atanh(tanh(K_ij)^2), with beta zero on nonedges. Removing and restoring the corresponding edge supplies the original overlap lattice slack. A separate M-matrix rank and diagonal-domination theorem controls principal matrices with nonpositive off-diagonal entries.

For the fixed cubic model, explicit forest-producing color configurations attain the edge-slack lower bound and zero nonedge slack, including face diagonals after flipping one common neighbor. The matrix condition is consequently necessary as well as sufficient for posterior FKG at the fixed interacting couplings. Applying the PSD rank bound to the two parity classes gives `N_active<=4 dim(Y)`, and a rank-one signed plaquette readout proves sharpness. The intermediate distance-three/seven-color bound was sharpened before publication and is not a separate result.

A four-site plaquette supplies a strict violation under a color-sum readout. An explicit finite-noise Gaussian version is certified by nearest-value decoding, Chernoff's inequality, and a rational lower bound on an exponential. The proof contains no approximation of the critical inverse temperature and no claim that the finite counterexample negates the CFT target.

The [checker](../checks/check_gaussian_readout.py) and [report](../output/gaussian-readout-checks.json) were executed twice locally using `uv run --offline`; their two JSON outputs match byte for byte. All acceptance checks use exact rational arithmetic. The Gaussian statement uses an analytic tail bound rather than quadrature. The [self-review](review-gaussian-readout.md) lists the main sign, rank, and scope checks.

## Evidence boundary and next step

The positive theorem applies directly to finite cubic boxes; it does not establish a uniform small-signal remainder, a non-Gaussian critical tangent, or special conformal invariance. The rank obstruction concerns posterior-FKG Gaussian methods, not every conceivable covariance estimate or nonlinear observation. A plausible next target is a quantitative bound on the posterior covariance error for a deliberately non-FKG coarse readout, or a uniform even-information estimate for a growing-rank admissible experiment. The unresolved tree and source-sensitive loop estimates remain alternative routes.

Ordinary git transport was attempted and failed DNS resolution in the execution environment. Authenticated Git-data writes are used only for a single-parent commit and fast-forward main. No temporary branch, Actions computation, or write to the predecessor is used. The external primary-source checks were methodological, not evidence that a current literature search had settled the full target.
