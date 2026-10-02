# Batch 8 — optimal completion instead of uncontrolled coarsening

Date: 2026-10-03. Baseline: `94810a435298de71ed4c71f293f21c185743a644`. This batch continues the exact fixed-cubic Gaussian admissibility result, without changing the critical-lattice target or any predecessor file.

The rank obstruction alone leaves a constructive question: how expensive is the best admissible experiment that retains a prescribed positive macroscopic channel? The [completion note](optimal-gaussian-completion.md) resolves this for weak homogeneous averages in cubic graphs with a perfect matching.

A Gaussian completion has input precision `Q>=vv^T`. On an independent set, the exact posterior-FKG criterion makes its principal matrix a symmetric PSD M-matrix. Its domination of a strictly positive rank-one matrix eliminates any nonnegative kernel vector, so that principal matrix must be nonsingular. Applying this to the two parity classes gives a stronger rank bound than the unrestricted readout theorem. The all-ones quadratic form gives the corresponding trace bound.

Local matched-pair sums attain both lower bounds in the weak-signal window. An orthogonal decomposition retains the original global output and identifies exactly N/2-1 further pair-contrast observations. Thus this is a complete optimality theorem for the stated finite Gaussian problem, not merely another necessary condition. It does not assert that the added contrasts are irrelevant for the source target.

The new exact checker passed 21 completion certificates on seven box shapes, seven projection identities, five weighted or zero-support cases, and the signed-readout noncompletion guard. It was rerun with byte-identical JSON output. Only the exact rank and PSD helper from the previous checker is imported; its hash is recorded separately. The previous readout report had already been rerun before its own commit; earlier tree and cycle reports were not rerun here.

The next missing bound is still an observation-averaged estimate for the nonlinear source prediction, uniformly as the number of retained microscopic contrasts grows. The completion theorem makes their minimal rank and precision cost explicit; it does not supply that estimate, non-Gaussianity, pure-power scaling, uniqueness, or special conformal covariance. The all-tree parity estimate and a source-sensitive loop comparison remain separate options.

All computation was local. The batch has a written proof and self-review with exact finite checks, not independent-agent or proof-assistant certification. Writes and the natural single-parent commit are confined to this unit. No temporary branch or CI computation is used.
