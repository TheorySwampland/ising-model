# Independent review of the conditional first-zero transfer

**Unit:** Ising 3.3.9. **Batch:** 05. **Reviewer:** thermal-scale contributor, not an author of the reviewed conditional proof. **Result:** PASS for ZO3–ZO6, the fixed-source free-exhaustion argument, and the identification of the weighted source in CJN Theorem 2. The raw-order hypothesis (RO) is not proved or adopted by this review.

The entire [zero-order-transfer.md](../work/zero-order-transfer.md) manuscript was read. Its reviewed freeze is SHA256 `c9407f9ef33cfedf502b860960f3cae3b56e719041fa42dcfda86b11ba5b946f`, Git blob `1582a52827b76ebb77e7dd820f0bb16058c9334e`, 9,986 bytes. No mathematical revision was requested.

## Scope and role separation

The reviewer developed the separate actual-temperature variance window in [thermal-scale.md](../work/thermal-scale.md). That work does not use (RO), and it was not used to prove the normalization or exhaustion argument reviewed here. The coordinator's source-search findings and the existing auxiliary combinatorial counterexample were available as stated context. The present review directly reread the primary CJN model, Theorem 1, Theorem 2, Corollary 1, and complete proof of Theorem 2, equations (13)–(18), at [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2). It did not independently reconstruct the full CJN induction, repeat the BCS counterexample computation, or audit all HJN motion proofs. The PASS status is therefore attached to the conditional transfer and the specifically checked source dependency, not to a newly certified raw-order theorem.

## Normalization and finite comparison

For a fixed nonzero \(w\ge0\), GKS gives \(v\ge\sum_xw_x^2>0\), and coupling/volume order gives \(V\ge v\). Extra vertices can be placed on the same finite vertex set with all incident couplings zero. Because their source weights vanish, their independent partition factors cancel from the source mgf. Thus the proposed comparison is exactly an instance of the stated (RO), with no change of source.

Under (RO), \(\rho_{1,+}\le\rho_{1,-}\). With \(q=v/V\), direct multiplication gives
\[
 y_{1,+}=\sqrt V\rho_{1,+}
 \le\sqrt V\rho_{1,-}
 =q^{-1/2}y_{1,-}.
\]
The normalized factor is \(q^{-1/2}\), not \(q^{1/2}\). The existing Lee–Yang sum identity then gives
\[
 K_+\ge12y_{1,+}^{-4}
       \ge12q^2y_{1,-}^{-4}
       \ge12q^2/T^4.
\]
All zero multiplicities remain in the sum. Neither simplicity nor a sign-changing depth of the characteristic function is used. The same argument permits increasing existing subcritical bonds before enlarging the graph, provided (RO) is assumed for each such comparison.

## Fixed-source exhaustion

At every fixed source scale the random variable \(M\) is bounded by the same \(W=\sum_xw_x\), independent of outer volume. The source depends on finitely many spins. Hence cylinder-law convergence gives uniform convergence of its mgf on each compact complex set directly: the mgf is a finite sum of coefficients converging in the cylinder law, multiplied by the fixed functions \(e^{zm}\). Variances converge and stay above \(\sum_xw_x^2\).

There is a uniform disk about zero containing no zero. For example,
\[
 |L_H(z)-1|\le e^{W|z|}-1<1
 \quad\text{when }|z|<\log(2)/W.
\]
The assumed (RO) bounds each outer first radius by the initial finite one. In a nested exhaustion it also makes those radii nonincreasing. Thus a subsequential accumulation point exists at positive finite distance, and local uniform convergence makes it a zero of the limiting mgf.

Conversely, if \(\rho_*\) is the limiting law's first positive imaginary zero, every smaller closed disk is zero-free. Uniform convergence excludes zeros of the approximants in those disks. A small circle around \(i\rho_*\), containing no other distinct limiting zero, has nonzero limiting mgf on its boundary. Rouché supplies nearby zeros with the appropriate total multiplicity. The Lee–Yang property puts these approximating zeros on the imaginary axis. This proves convergence of the first radii to \(\rho_*\), including a multiple limiting zero. The normalized radii and the fourth moments therefore pass as claimed.

This proof keeps the source fixed before outer exhaustion. Nothing in it licenses uniform convergence for a simultaneously changing source radius. The later all-real-scale application uses the separately uniform finite variance comparison.

## Depth constants

Using \(q\ge1-C_fN/R>0\) in the finite/exhausted formulas gives exactly ZO6. The two displayed thresholds were recomputed:

- \(C_fN/R\le1/2\) implies \(q\ge1/2\), so \(y_{1,+}\le\sqrt2T\) and \(K_+\ge3/T^4\).
- \(C_fN/R\le1-1/\sqrt2\) implies \(q^2\ge1/2\), so \(K_+\ge6/T^4\).

These are conditional improvements. They are not presently substitutes for the unconditional polynomial boundary budget, because their monotonicity premise remains unverified.

## Direct source check

CJN's Theorem 2 explicitly takes a collection of arbitrary nonnegative real weights \(\lambda_u\), not only uniform field weights. Its proof defines the reweighted magnetization in equation (13), expands every cumulant with the same products of nonnegative weights in equation (18), and invokes Theorem 1 to order the resulting absolute cumulants. The logarithmic Taylor radius is then identified with the first zero in equations (14)–(17).

Thus a rational-weight approximation or a strong-coupling clone construction would not address the actual unresolved dependency. The existing source already makes the needed weighted assertion. Its displayed proof still depends on Theorem 1. The manuscript correctly retains that dependency instead of substituting GKS moment monotonicity or ordinary Ursell signs for coupling monotonicity of all even cumulants.

No numerical test, graph scan, or repeated counterexample validation was needed for this review.
