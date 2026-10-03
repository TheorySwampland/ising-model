# Self-review: terminal compression

Date: 2026-10-03. This is a self-review, not an independent-agent or formal certification.

* Three observed binary spins have no nonzero odd Fourier coefficients at zero field. Their three pair correlations therefore determine the entire marginal. This argument stops at four terminals, where an additional even coefficient exists; the square's pair correlations already give a stronger tree-metric obstruction.
* The inequalities `ab<=c`, `ac<=b`, `bc<=a` are proved by the two-replica support decomposition. They ensure physical auxiliary reliabilities in `[0,1]`. A zero correlation permits at most one positive pair, and is handled by a forest rather than division by zero. A reliability one is a contracted auxiliary edge, not a changed original coupling.
* Only the independent noise is replaced. The input prior and target remain the original variables, including sources outside the active noise core. This avoids the invalid source projection identified in earlier work.
* Effective percolation uses the squares of latent reliabilities, not physical edge probabilities on the original graph. Pair connectivity is preserved exactly. Arbitrary random masks are covered only realization by realization when their active-block hypotheses hold.
* Block factors are normalized correctly when glued at a fair articulation: one shared spin gives a factor two. The verified two-square example includes four observed vertices, not just a disjoint collection of three-pin experiments.
* The information interpolation is convex in the squared reliability and retains the independent endpoint flags as observations. Global root signs are never supplied for free.
* The exact double-current counterexample has signed source weights and must not be reported as a counterexample to the nonnegative-probe problem. Its current-support law is computed by exact subset inversion and independently checked through all CDFs and pair connections. The positive terminal-compression comparison also passes on that same input/target.

Executed command: `uv run --offline python checks/check_terminal_compression.py --write-results output/terminal-compression-checks.json`. All arithmetic is exact. The stored report hashes the script. Finite checks are regression evidence; the universal claims rest on the written argument and remain separate from the unresolved critical-lattice target.
