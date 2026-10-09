# Review of Gaussian response source

Unit: Ising 3.3.9. Batch 09. Reviewer: root. Date: 2026-10-09.

Decision: **PASS for the stated finite fixed-law source comparison.** No positive original critical amplitude or general coupling-response theorem follows.

## Reviewed identity

The entire 433-line manuscript was read and reconstructed:
[gaussian-response-source.md](../work/gaussian-response-source.md).

Author's frozen identity, unchanged at review:
- 18,399 bytes; 433 LF.
- SHA-256: fb6a56e40bda923d46f7bdd4eafb1ebfd48df392f3d46f273dc6712aa2064dce.
- Git blob: 2cd0b4f79089aec7018c0809806f3afbba44d07f.

The primary Newman PDF was independently opened by root; the complete Section 3, including the two-replica graph proof and its multigraph reduction, was read. The displayed normalization distinction in the manuscript agrees with that primary text.

## Reconstruction

1. Nonnegative source coefficients and the zero-field two-point positivity imply \(d=2E(ZD)+E D^2\), \(b=E D^2\le d\), and \(\int_0^1E(X_sD)\,ds=d/2\). This uses a positive covariance kernel, not a false pointwise sign for the random variable D.

2. GHS bounds the variance of a nonnegative source along a nonnegative field ray by its zero-field variance. Spin reversal extends the bound to the negative half-axis. Integrating the second derivative along the entire increment from t to t+z proves the centered tilted exponential bound even when that interval crosses zero. The fourth-moment constant 16 comes from a two-sided Gaussian tail integral and is not inferred by comparing moment generating function coefficients.

3. Direct differentiation of the actual source-dependent exponential tilt gives all four equations in GSR15. In particular, the entropy derivative is exactly \(t^2\operatorname{Cov}_{tX_s}(X_s,D)\). No derivative is extracted from a pressure inequality.

4. FKG and GHS bound the common-normalization pressure and entropy gaps by \(dt^2/2\), and the magnetization gap by dt. The susceptibility derivative retains the negative mixed third cumulant. Cauchy–Schwarz with the actual tilted fourth moment and \(\operatorname{Var}_{tX_s}D\le b\) yields its magnitude at most \(4\sqrt b\), giving the two-sided GSR19.

5. The own-variance change \(Z=\sqrt qY\) was checked separately for each response. The pressure, magnetization, and entropy values for both U and Y lie in the same interval above the common Z value. Its width, rather than twice its width, is the final error. For susceptibility the positive and negative bounds were combined directly, preserving the factor \(q(1-\sqrt q)\).

6. At d=0 the nonnegative quadratic budget forces D=0 almost surely, so the global identities include that endpoint. For d>0 the joint error is at most \(d(1+T+T^2)+4T\sqrt d\), and tends to zero under \(T\sqrt d\to0\).

7. The independent two-spin example was verified analytically: at \(t=c/\sqrt d\), the smaller spin's normalized field is exactly c while the other field arguments differ by \(c\eta/(\sqrt{1+\eta^2}+1)\). The limiting pressure gap is \(\log\cosh c>0\); the limiting entropy gap is \(c\tanh c-\log\cosh c>0\). No numerical enumeration is required. This establishes the claimed universal endpoint obstruction for the finite theorem's class, not a claim about the original critical source.

## Source and limit scope

Newman's strong inequality is an inequality for products of unnormalized correlations. Root explicitly checked the first-derivative algebra
\[
 \partial_{J_e}(Z^kR)=Z^k(\partial_{J_e}R+kG_eR).
\]
The normalizer term has the sign and factor stated in GSR34. Its omission would be invalid. The k-part extension (3.11) is explicitly conjectural in the primary paper. The positive-field covariance bound still has raw pair factors, not the stronger connected factors needed by the open coefficient problem.

The manuscript attributes the source-erasure pressure estimate to the already published DG17, rather than presenting it as new. What is added is the direct response theorem, the common growing window in own normalization, and its analytic endpoint obstruction.

A fixed finite source is bounded, so exhaustion to the prescribed infinite free state passes actual derivatives of every finite-field partition function on compact field intervals. Varying the source after that passage preserves the pointwise finite theorem's constants; this is not a coupling-law comparison.

The distinction from the batch 08 ordered-coupling logarithmic window is explicit. A retained variance fraction bounded away from zero does not imply a vanishing d. Thus this theorem cannot be substituted for an original positive-amplitude input.

## Correction and verification cost

No mathematical revision was requested. Root performed a complete non-author proof review and an independent primary-source normalization check. The old finite checkers were not rerun, and no new numerical test was needed.

