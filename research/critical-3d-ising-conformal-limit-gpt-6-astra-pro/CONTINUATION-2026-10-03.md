# Continuation: terminal compression, partition dilation, and loop obstructions

Research date: 2026-10-03. Remote starting commit: `1f3623bf2f4f1a35261f6f425238d31994354384`. The exact target in [input/problem.md](input/problem.md) is unchanged. This continuation does not prove or negate the specified critical three-dimensional non-Gaussian conformal limit.

The work was organized into four coherent local batches. At creation, GitHub reads were available but no write action was exposed, and ordinary Git transport failed DNS resolution. The delivery includes ordinary Git patch files; no remote application is asserted by this document. See [provenance](input/continuation-provenance-2026-10-03.json).

## Results

**Terminal compression.** Every zero-field ferromagnetic marginal on at most three active noise terminals is exactly a latent tree or forest. Applying the independent-noise interpolation gives a coefficient-one arbitrary-prior information comparison with pair connectivity equal to the original `G(u,v)^2`. It composes over a tree of blocks with at most three active terminals each, without source projection. A homogeneous square already obstructs an exact single latent-tree representation of four terminals. See [proof](work/terminal-compression-comparison.md), [review](work/review-terminal-compression.md), [checker](checks/check_terminal_compression.py), and [report](output/terminal-compression-checks.json).

**Partition dilation.** A positive random partition satisfying `E[k_A k_B]=tau_A tau_B tau_(A triangle B)` yields the same coefficient-one information comparison for every prior and target, by an explicit isometric-dilation argument. Under full squared-moment calibration this third-moment identity is also necessary. It is equivalent to a positive common-partition coloring representation of three noise replicas. Balanced four-cycle blocks satisfy the identity with explicit nonnegative weights, and the construction composes over single-articulation block trees. Thus arbitrarily many homogeneous square-cactus loops can be handled without a cycle-sector prefactor. See [proof](work/partition-dilation-balanced-squares.md), [review](work/review-partition-dilation.md), [checker](checks/check_partition_dilation.py), and [report](output/partition-dilation-checks.json).

**Overlapping-cycle obstructions.** Two homogeneous squares sharing an edge do not admit that positive three-replica representation for `0<tanh K<=1/3`. An integer separating certificate is checked against every partition of their six vertices; it rules out all positive representations, not just a particular signed expansion. Separately, the coefficient-one double-current comparator fails for a nonnegative probe on a homogeneous nine-vertex induced cubic-lattice subgraph. The exact latent-star comparator still passes that example. See [proof](work/overlapping-cycle-obstructions.md), [review](work/review-overlapping-cycle-obstructions.md), [certificate](input/certificates/overlapping-square-separator.json), [checker](checks/check_overlapping_cycle_obstructions.py), and [report](output/overlapping-cycle-obstruction-checks.json).

**Microscopic even-information criterion.** A new analytic route bounds the full vector Gaussian observation without a partition reduction. Uniform tilted-overlap covariance `C_h <= L I` implies `I_e(s) <= 8 s^2 L^2 Var(M^2)` at `sL<=1`. Combined with the finite fourth-defect identity, it gives `-kappa_4(M)/(E M^2)^2 >= (1/128)[sum_i F_i^4/(L (E M^2)^2)]^2`. A localized version only needs covariance control in a small field cube and includes an explicit Gaussian-tail error. Under stated Coulomb-scale moment hypotheses, a Gaussian branch therefore forces unbounded covariance amplification even within vanishing local overlap fields. The needed critical-cubic covariance bound remains unproved. See [proof](work/even-channel-curvature-criterion.md), [review](work/review-even-channel-curvature.md), [checker](checks/check_even_channel_curvature.py), and [report](output/even-channel-curvature-checks.json).

## Where this leaves the main question

The new comparisons eliminate the exponential cycle-conditioning cost on specified block families. They do not bound their remaining partition-information functional by the required original covariance/source-profile norm. The obstruction for squares sharing an edge shows that exact full-moment calibration plus arbitrary-prior domination is too restrictive to extend blindly to cubic blocks. The double-current example also prevents dropping the source restriction audit when changing the partition law.

Neither obstruction rules out a comparison with a controlled larger prefactor, a construction preserving only pair correlations, an estimate averaged over sparse masks, or an argument specialized to the actual critical model. Those distinctions must remain explicit. Further work must address a volume-uniform even-source information estimate at inverse-bubble density, or develop a genuinely different route to the continuum construction. The pure-power normalization, full-law uniqueness, non-Gaussianity, and special conformal covariance remain unproved here.

## Concurrent remote work and integration

During this run, remote `main` advanced to `cfbd0fe7bc5a65c684234fdcc33484374fa5e48e` with two Gaussian-readout/completion batches. Their [status](output/status.md), [readout theorem](work/gaussian-readout-admissibility.md), and [completion theorem](work/optimal-gaussian-completion.md) were read for orientation. They are not results authored in this continuation, and their full verification is not claimed here. The local commits are rebased on that latest checked remote commit. Every existing file, including the concurrent work's canonical README and status, is preserved; only the additions listed here are made.

The remote completion result retains a prescribed positive macroscopic Gaussian readout by adding a growing family of microscopic contrast channels. Its explicit remaining obligation is to control their nonlinear even prediction variance. The present partition obstructions are consistent with that limitation: neither a low-dimensional marginal law nor correct pair connectivities determines the full observation information. Neither route has yet supplied the required uniform microscopic estimate.

## Reproduction

From this unit, run each of the following without Python's optimization flags:

```sh
uv run --offline python checks/check_terminal_compression.py
uv run --offline python checks/check_partition_dilation.py
uv run --offline python checks/check_overlapping_cycle_obstructions.py
uv run --offline python checks/check_even_channel_curvature.py
```

Each script accepts `--write-results output/<report>.json`. The scripts use the standard library, have no network calls, and do not write to the predecessor. The other scripts import the first as their direct finite-enumeration helper. The third also reads the supplied integer certificate. Its final validation requires no linear-programming solver. The displayed integer and rational certificates, rather than the exploratory optimizer, are the evidence for the obstruction.

The four proofs have labeled self-reviews. No independent-agent review, proof-assistant verification, or literature-wide novelty is claimed. All changes are confined to this continuation unit; the predecessor and repository-level files remain unchanged.
