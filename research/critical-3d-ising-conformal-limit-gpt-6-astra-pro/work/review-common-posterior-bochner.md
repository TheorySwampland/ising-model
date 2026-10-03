# Self-review: common-posterior Bochner identity

Research date: 2026-10-03. This is a lead self-review with an independently organized finite implementation, not independent-agent review or formal certification.

* The complete finite target remains unchanged. The only new critical assertion is a sufficient criterion, not its verification on growing critical boxes.
* The output law is strictly positive for q_i<1 even if the input has zero atoms. The generator is the actual arithmetic-conductance generator, not a uniform flip generator.
* The two-bit posterior covariance is multiplied by (1-q_i)(1-q_j)/(16 pi^2). One factor of pi is introduced when the fiber sum becomes an expectation. Missing that factor would invalidate the common-matrix statement.
* The diagonal term is essential. Its exact conditional average combines with the one-coordinate generator term to give 1/(1-q_i), retaining the full covariance diagonal in the negative quadratic form. Independent fair inputs reduce to the uniform-cube equality at every strength.
* The matrix at each output is one full posterior covariance. It is never assembled from different punctured outputs. No entrywise absolute-value envelope is required in Theorems 1--2; the non-FKG checks include negative covariance entries.
* A pointwise covariance operator bound is sufficient, not necessary. The weaker averaged-gradient criterion still needs proof for all functions. Total covariance only controls a deterministic quadratic test. The four-site exact guard rejects the unrestricted substitution of E Sigma into the random-gradient form.
* The full-gap step precedes parity doubling. Signed derivatives of an even function are odd and mean zero under the same law; the operator preserves parity. There is no inference from a low-degree subspace to the full space.
* Forest and bag applications use already proved entrywise bounds only to supply a common operator bound. The physical bubble matrix is not replaced by the larger bag envelope in the reverse direction. The improved constants do not remove the N^3 bulk-plane envelope.
* The eight-site cubic result checks all 256 output patterns, with integer transforms validated against original replica enumeration. It does not extrapolate from the cell to large boxes or use tanh K=1/3 as a critical-temperature estimate.
* The averaged-covariance guard has q=81/100, not a small inverse-bubble strength. Its restricted scope is retained.
* The checker was run twice after the final changes and the reports were byte-identical. Its PSD routine and exact bilinear checks cover all Walsh basis combinations on the stated small models. The cubic theorem uses a proved operator-norm row-sum certificate and the general theorem instead of a 127-dimensional approximate eigensolve.

The next open step is a simultaneous matrix-mode or averaged-gradient bound at the actual critical inverse-bubble scale. The external Ding--Song--Sun input is used only in the optional single-Ising-input corollary; the main identity and the forest application via the earlier singleton-bag quotient do not depend on it.
