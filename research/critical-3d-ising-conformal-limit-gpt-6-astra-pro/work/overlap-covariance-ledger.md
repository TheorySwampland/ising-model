# Overlap covariance evidence note

The terminal-compression, partition-dilation, overlapping-cycle-obstruction and even-channel-curvature checkers were executed locally, reproducing their stored reports byte for byte.

## Actual-graph covariance domain

The [determinant theorem](overlap-determinant-stability.md) has a standalone checker and report. The source-current upper Wick recursion was checked with its repeated-label extension before exponential moments were compared. The exact Gaussian block inverse yields a positive majorant, including the nonzero tilted-mean term. Functional calculus and the Schur product theorem then give the explicit domain `|h|^T C |h|<1` and the bounded-covariance subdomain `<=1/4`. A complex zero-free corollary follows separately by `|Z-1|<1`.

The proof is unconditional for finite ferromagnetic graphs, but its field domain is not large enough for the existing full-observation criterion. Under the previously stated Coulomb assumptions, the sufficient cube is of order `N^(-2)` rather than `(log N)N^(-1/2)`. The mismatch is recorded explicitly instead of treating a positive small-domain result as completion of the non-Gaussianity step.

## Sharp norm amplification

The [operator-amplification note](overlap-operator-amplification.md) separates the weaker norm question from the already failed entrywise question. A symmetric complete-graph candidate was found numerically and then replaced by exact integer occupancy sums. It strictly violates constant-one norm domination. An explicit induced cubic graph, two finite positive coupling values, and a quantified good-event reduction transfer the violation without leaving an infinite-coupling limit in the statement.

The complete-graph certificate, cubic neighbor structure, strong forest, and contracted weak graph were checked by separate routines. The large cubic graph's spin law was not enumerated; the analytic bad-event bound controls its distance to the exactly enumerated terminal law. No conclusion about a larger norm constant, the homogeneous critical model, or its shrinking field cube follows from this example.

## Evidence and limitation

Both new standard-library checkers were executed and rerun; the reports are byte-identical. The combined [self-review](review-overlap-covariance.md) records sign, normalization, raw-moment, operator-order, boundary, and scope checks. No independent-agent or proof-assistant certificate is claimed. External input is the finite upper Wick/switching inequality, not the cited source's four-dimensional main theorem. The older Gaussian-readout/completion proofs retain their baseline evidence and were not fully reverified in this batch.

The unresolved estimate concerns the actual critical overlap law under many weak microscopic fields. Absolute-coefficient majorization controls coherent-field budgets but loses random-sign cancellation. A larger-domain estimate, a quantitative average-field replacement of the worst-case curvature requirement, or another non-Gaussianity mechanism must still be established. Pure-power normalization, full-limit uniqueness, and special-conformal covariance remain additional obligations.
