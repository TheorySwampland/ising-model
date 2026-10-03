# Self-review of partition dilation and balanced-square comparison

Date: 2026-10-03. This is a self-review with separate finite implementations, not independent-agent review, external refereeing, or formal certification.

## Analytic audit

* Global sign is removed before inverting the noise operator. On the quotient every even Fourier coefficient of a connected positive-coupling Ising model is positive by the source expansion. No inverse is silently used on the zero odd modes. Zero-coupling square cases follow by continuity or forest factorization.
* The comparison is for arbitrary input priors, not just uniform input. The two experiments agree at uniform input because the *entire* squared moment hierarchy is calibrated. The third-moment identity is what proves the multiplier identity for nonuniform priors. Pair connectivity alone cannot substitute for it.
* The direct-sum map includes the probability weights of the random partition. Its components lie in the corresponding projection ranges; multiplication by `P p` preserves these spaces. Hence the isometry and inverse-compression calculation have the specified domains.
* The conditional second moments are raw quadratic-over-linear expressions. The same squared target mean is subtracted from both; centering is not lost during a change of prior. The necessity argument keeps target mass fixed by allowing the target itself to be `f/p` under the perturbed prior.
* The inverse-compression inequality is proved by weighted Cauchy-Schwarz. The argument does not claim Blackwell domination, nor does it invoke data processing in the reverse direction.
* The positive partition criterion is a joint law for **three** independent noise replicas, expressed through two relative color coordinates. A one-color overlap representation such as double-current coloring is strictly weaker.
* The three-replica edge identity was checked in both color cases and both orientation signs. The conversion from a delta-constraint expansion to a partition probability retains `4^{|A|+k(A)-|V|}`. Spanning-path terms can be negative, and are summed with the full square only because they induce exactly the same partition. Such grouping is not assumed to solve arbitrary graphs.
* The balance condition is attached to each square's four reliabilities. Homogeneity implies it, but general inhomogeneity does not. The zero couplings in the numerical tests are not used to infer a division-by-zero extension.
* Single-articulation block gluing uses conditional independence at the root color and independent partition laws. Squares sharing an edge do not meet this hypothesis. Original first-spin priors and sources are never replaced by a tree law or projected out of an observed source-bearing branch.
* Uniqueness of the signed four-color partition expansion uses all fifteen equality patterns on four vertices. The no-go consequence is restricted to comparators that match every squared Fourier moment and work for every target/prior. It says nothing by itself about the narrower nonnegative-source research estimate.

## Computation

The checker was executed locally with `uv run --offline python checks/check_partition_dilation.py --write-results output/partition-dilation-checks.json`. It uses exact `Fraction` arithmetic and direct finite spin enumeration. All-target PSD checks use exact Schur complements, not rounded eigenvalues. Color atoms use an independently implemented three-spin-replica sum, while partition atoms use component colorings. Tested moment identities compare both sides independently.

The test suite covers seven balanced parameter sets, including nonhomogeneous and boundary cases; a strictly negative unbalanced partition weight; partial observation masks; arbitrary positive priors; and a fully observed two-square block tree. The report gives exact counts and hashes both scripts. These finite tests are not the universal proof. The full inequalities depend on the written algebraic derivation.

The remaining weighted information bound, overlapping-cycle extension, and critical continuum theorem have not been certified or proved by these checks.
