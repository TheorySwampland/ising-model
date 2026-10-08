# Exact uniform two-hub clearing certificate

These files reproduce the finite \(K_{2,m}\) leaf-source calculation in the [KH manuscript](../../work/uniform-two-hub-clearing-positivity.md) and its [complete independent review](../../work/review-uniform-two-hub-clearing-positivity.md).

From this directory, run:

~~~bash
uv run python theta_symbolic_certificate.py
uv run python check_theta_clearing.py
uv run python check-reviewer-transcription-and-endpoints.py
~~~

All three programs use only the Python standard library and exact fractions or integers. The first regenerates all eleven rational coefficient identities and nonnegative shifted-polynomial certificates. The second uses the original finite spin/connected-activity definition for 44 coefficient comparisons, plus 50 direct large-support activity comparisons. The third checks every printed table row and six endpoint/inactive-source cases.

The author programs and their full canonical JSON outputs are byte-identical to the reviewed originals. The supplemental reviewer driver changes only four local path destinations; its [exact original code and adoption map](../../input/two-hub-clearing/reviewer-driver-adoption.json) are preserved. Its output comparison uses the distinct [frozen reference output](../../input/two-hub-clearing/reference-check-output.json). The program reads the adopted paper, so table transcription is checked in the actual repository layout.

The nonauthor reviewer executed the full second program and the original supplemental driver. Root rechecked the relocated supplemental driver; this is not described as a second independent full execution of the entire original graph calculation. Hashes identify the checked objects, while the finite algebraic derivation and exhaustive coefficient identities prove the stated family result.

The theorem requires uniform finite \(J\ge0\) and zero hub source/query coefficients. It proves no general-graph or critical-lattice sign or susceptibility-scale bound. Other research units are not modified by these commands.
