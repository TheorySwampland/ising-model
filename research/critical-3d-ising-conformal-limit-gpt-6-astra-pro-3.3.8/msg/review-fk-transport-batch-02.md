# Independent review of the continuous FK trajectory argument

Reviewer: curvature branch, Ising 3.3.8. Date: 2026-10-08 UTC.

Reviewed manuscript: `work/fk-transport-batch-02.md`, read in full, SHA-256 `5edd350feb5a8d0755bf5c05455a5d51cf79e0c3529ddb69d5d6a01f92bc223c`.

**Verdict: passed within the manuscript's stated scope.** No mathematical defect was found in the interval approximation, its fixed-jet extension, overlap comparison, or response formulas. The results do not provide decay in the anchor scale. In particular the retained random covariance is essential and the proof does not replace it by its expectation.

## 1. Normalization and Hilbert budget

The proof of the uniform signed-source moment bound was reconstructed. Tiling by the cube with side `floor(L)` bounds the positive source envelope by a summable sequence of multiples of translated block sums. Minkowski in `L^2`, translation invariance, positivity of the reference, and the same-state variance lower bound yield FT4. The floor is used in a bound only and is never differentiated. The Ising pairing estimate then gives FT5.

For every fixed derivative order, differentiating the original smooth lattice sum is legitimate by absolute summability of the sampled Schwartz derivatives. FT6 bounds `V^(j)/V`; induction for `Gamma^(-1)` proves the bounded coefficients in FT8. Expanding the square exponential with the pairing estimate proves FT9 for a sufficiently small constant. The constant may depend on the fixed source and derivative order, which is all the later argument needs.

Jensen on the finite index/time measure in the Sobolev norm gives the exponential moment of `||Z_R||_H^2`. Conditional Jensen with `Q_R=E(||Z_R||_H^2|omega)` then proves FT14. This is stronger than merely a pointwise bound in time and is what pays for every fixed polynomial observable later.

The FK sum converges absolutely in the chosen Hilbert space at each fixed anchor. One can bound each one-site trajectory norm by a supremum of its finitely many sampled derivatives on the compact time interval, and then sum that bound over sites. Grouping sites by finite FK clusters cannot increase this sum. This justifies all fixed-order termwise differentiations used before replacement.

## 2. A single ordering and the fourth-order replacement

Ranking by the norm on the whole fixed interval makes the retained set independent of the time variable being differentiated. The Hilbert square budget gives `sum_tail ||a_k||^4 <= Q_R^2/(J+1)`. The bound remains true with ties resolved by a fixed measurable enumeration.

At a replacement `epsilon a -> gamma a`, moments through degree three match. Taylor's integral remainder along the Hilbert line uses only the diagonal fourth derivative; the two fourth absolute moments add to `1+3=4`, giving the coefficient `4/4!=1/6` in FT18. Truncation followed by the fourth-moment bound passes to the infinite series. A multiplier depending only on bonds and retained colors is not changed by a tail replacement.

The polynomial-growth extension was reconstructed independently. Given the geometry, a mixed sign/Gaussian Hilbert sum has the bound

\[
E\|W\|^{2p}\le(2p-1)!!\left(\sum_i\|a_i\|^2\right)^p.
\]

In finite dimension, integrate the scalar pairing bound against an auxiliary standard Gaussian vector. The factor `(2p-1)!!` from its scalar projection cancels on the two sides. The remaining moment of `g^T A g` is at most `(2p-1)!!(tr A)^p`, by diagonalization and the `L^p` triangle inequality for Gaussian squares. Finite-rank convergence proves the Hilbert version. In a Taylor remainder, the factors `|xi|^4` and `||W+theta xi a||^q` have the required bounded moments; independence of the base sum and the replaced variable makes this step direct. Summing gives FT21, and FT14 provides all its required moments.

## 3. Evaluation jet and patch compatibility

The one-dimensional embedding `H^(K+1)(I) -> C^K(I)` is in the correct range, including endpoints. Every jet evaluation through order `K` is therefore a bounded linear functional with a norm uniform on the fixed interval. The `q`th time derivative of a characteristic exponential is that exponential times a polynomial of degree at most `q` in those evaluations. Its fourth Fréchet derivative has polynomial growth of the same fixed degree, so FT21 applies with constants uniform in time and compact source-parameter sets. The exponential Sobolev budget also justifies passing these time derivatives through expectation.

A product of finitely many jet evaluations is a polynomial on the same Hilbert space. This proves the joint-time moment estimate, including repeated or coincident evaluations. The number of probes and requested derivatives remains fixed, as required.

On an overlap, both retained approximations are compared to the identical original physical path. Translation followed by restriction has norm at most one between the indicated Sobolev spaces, so pulling back a bounded fourth-derivative functional cannot increase its fourth-derivative bound. This proves FT25b by the triangle inequality. It is a comparison of laws; it does not assert that independently Gaussianized paths are close on the same sample.

The summability statement uses a fixed logarithmic interval length and `sum_j 1/J_j<infinity`. It concerns the approximation error in the integrated first characteristic response, not the remaining response itself.

## 4. Response coefficient and the fourth defect

The product derivative was reconstructed without dividing by any cosine. Since

\[
\sin z=z\cos z+h(z),\qquad h'(z)=z\sin z,
\]

one obtains

\[
\partial_t C=-u^2 B C-u\sum_C b_C h(ua_C)\prod_{D\ne C}\cos(ua_D).
\]

Self-normalization gives `E B=0`, so taking expectation gives FT29 with exactly the stated covariance term. The bound `|h(z)|<=|z|^3/3` follows by integrating `|z sin z|<=z^2`. It and Sobolev evaluation control the omitted nonlinear tail by the fourth trajectory budget.

For the hybrid path, differentiating its Gaussian factor contributes `-u^2 B_tail C_J`. The retained cosine derivatives contribute `-u^2 B_head C_J` and the displayed nonlinear head response. Thus the coefficient in FT31 is the **complete** covariance velocity `B`, while only the nonlinear sum is restricted to the retained head. This distinction is correct and necessary.

The conditional fourth-moment identity gives `kappa_4=3 Var(q)-2 E sum a_C^4`. Since `q'=2B`, its derivative is

\[
\partial_t\kappa_4=12\operatorname{Cov}(q,B)-8E\sum_C a_C^3b_C,
\]

confirming both coefficients in FT34 and FT35. In the hybrid, all covariance terms are unchanged and only the retained signs contribute to the conditional fourth cumulant. The `O(1/J)` derivative difference follows directly.

The independent two-spin calibration also has the stated derivative: for `X=(sigma_0+p sigma_1)/sqrt(1+p^2)`, differentiation of `-2(1+p^4)/(1+p^2)^2` gives `8p(1-p^2)/(1+p^2)^3`. Hence deterministic unit conditional variance does not make the higher response stationary. This is correctly identified as a finite-model obstruction to an intermediate inference, not as a counterexample to the critical target.

## 5. Verification boundary

This review reconstructed the proof and the diagnostic formulas. It did not rerun the author's 935 finite assertions, because no concrete discrepancy required repeated enumeration. The exact critical FK-state input is the one explicitly pinned and already audited in batch 01. The review does not import an IIC scaling limit, a mixing rate in the anchor, a deterministic covariance replacement, or a pure-power normalization.

The most useful remaining target is the sum of the covariance-response term and the nonlinear retained-color term, with its signed cancellation intact. Neither positivity of the trace budget nor summability of the replacement error supplies that missing physical-scale estimate.
