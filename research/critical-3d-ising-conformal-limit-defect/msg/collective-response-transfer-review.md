# Collective response transfer review

Review date: 2026-10-08. Independent targeted audit of [collective-response-transfer.md](../work/collective-response-transfer.md), equations (4)–(18), including its stated consequence (2)–(3).

**Verdict: passed. No correction required.**

The checked scope is:

* The FK star calculation uses the actual exterior marginal. Its density is proportional to \(\prod_C\cosh(\beta m_C)\), its conditional connection probability is \(\tanh(\beta m_{C_y})\), and both that probability and the logarithmic score are increasing under exterior cluster mergers. Positive association justifies the nonnegative covariance term. The constant \(2d/\sinh(2d\beta)\) is correct, including the zero-neighbor case treated without division.
* The source-window contraction applies the star estimate separately to each source pair and then sums nonnegative covariances. It loses no degree or edge-multiplicity factor. The endpoint minimum in (11) has the correct factor of two.
* The finite-box passage keeps each mesh and source window fixed. The cited critical spatial bounds are applied only after that passage. Their source sums give \(A_{\mathcal E_{a,3}}\ge cb_a^4a^{-6}\) and \(B_{\mathcal E_{a,3}}\le Cb_a^4a^{-12}\).
* Partition into \(O(a^{-1})\) coordinate-plane windows yields a selected plane with \(A_{\mathcal P_a}\ge cb_a^4a^{-5}\). The planar shell sum gives \(B_{\mathcal P_a}\le Cb_a^4a^{-10}\log(2/a)\). The plane can depend on the mesh and meet the third source; the result does not claim a prescribed separating plane.
* The dilution consequences \(\mathfrak D_a\ge cb_a^4\) and \(\mathfrak D_a\ge cb_a^4/\log(2/a)\), and the stronger credited source-star consequence \(\mathfrak D_a\ge cb_a^4a^{-6}\), have the stated normalization powers. At \(b_a=c_0a^{3-\Delta}\), the displayed lower right sides tend to zero. This supplies no upper bound on the actual optimized witness or fourth cumulant.

The audit inspected the actual written proof after checking its outline independently. It did not repeat the neighboring-manuscript audit or the already completed primary-source check of the all-direction critical lower bound. No numerical test was needed or rerun. The main proof was not edited by this reviewer; no commit was made.
