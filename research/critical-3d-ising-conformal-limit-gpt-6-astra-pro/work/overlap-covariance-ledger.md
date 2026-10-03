# Covariance continuation and publication ledger

Date: 2026-10-03. The initial live remote commit was `cfbd0fe7bc5a65c684234fdcc33484374fa5e48e`. The exact target and write boundary in ENTRY.md were reread. The prior package was inspected directly; previous summaries and review counts were not substituted for its arguments.

## Restoring the four unpushed batches

The GitHub write actions are available again. Ordinary git transport was attempted but failed to resolve github.com. The four original batches were restored through Git-data objects as single-parent commits, preserving their natural boundaries. Every resulting root tree equals the original package's root tree exactly, including all concurrent baseline work. The [mapping](../input/restored-batches-2026-10-03.json) records all old/new commit IDs. Main was fast-forwarded without force and no temporary branch was created. All four delivered checkers were executed locally, reproducing their stored reports byte for byte.

The earlier continuation's local-only statements describe publication at creation, not current publication status. Its mathematical content was restored unchanged. The present record and canonical status supersede its publication wording. Neither the earlier nor the current main proposition is marked solved.

## New batch: actual-graph covariance domain

Commit `40de478225a7cc9b39e79db76e17040275319105` contains the [determinant theorem](overlap-determinant-stability.md), its standalone checker, and its report. The source-current upper Wick recursion was checked with its repeated-label extension before exponential moments were compared. The exact Gaussian block inverse yields a positive majorant, including the nonzero tilted-mean term. Functional calculus and the Schur product theorem then give the explicit domain `|h|^T C |h|<1` and the bounded-covariance subdomain `<=1/4`. A complex zero-free corollary follows separately by `|Z-1|<1`.

The proof is unconditional for finite ferromagnetic graphs, but its field domain is not large enough for the existing full-observation criterion. Under the previously stated Coulomb assumptions, the sufficient cube is of order `N^(-2)` rather than `(log N)N^(-1/2)`. The mismatch is recorded explicitly instead of treating a positive small-domain result as completion of the non-Gaussianity step.

## New batch: sharp norm amplification

The [operator-amplification note](overlap-operator-amplification.md) separates the weaker norm question from the already failed entrywise question. A symmetric complete-graph candidate was found numerically and then replaced by exact integer occupancy sums. It strictly violates constant-one norm domination. An explicit induced cubic graph, two finite positive coupling values, and a quantified good-event reduction transfer the violation without leaving an infinite-coupling limit in the statement.

The complete-graph certificate, cubic neighbor structure, strong forest, and contracted weak graph were checked by separate routines. The large cubic graph's spin law was not enumerated; the analytic bad-event bound controls its distance to the exactly enumerated terminal law. No conclusion about a larger norm constant, the homogeneous critical model, or its shrinking field cube follows from this example.

## Evidence and direction

Both new standard-library checkers were executed and rerun; the reports are byte-identical. The combined [self-review](review-overlap-covariance.md) records sign, normalization, raw-moment, operator-order, boundary, and scope checks. No independent-agent or proof-assistant certificate is claimed. External input is the finite upper Wick/switching inequality, not the cited source's four-dimensional main theorem. The older Gaussian-readout/completion proofs retain their baseline evidence and were not fully reverified in this batch.

The useful remaining question concerns the actual critical overlap law under many weak microscopic fields. Absolute-coefficient majorization controls coherent-field budgets but loses random-sign cancellation. A larger-domain estimate, a quantitative average-field replacement of the worst-case curvature requirement, or another non-Gaussianity mechanism must still be established. Pure-power normalization, full-limit uniqueness, and special-conformal covariance remain additional obligations. All changes are confined to this unit.
