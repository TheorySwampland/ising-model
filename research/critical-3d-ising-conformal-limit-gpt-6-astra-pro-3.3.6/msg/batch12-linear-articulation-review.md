# B12 complete nonparticipant review: articulation counterterm obstruction

Reviewer: root / Lacia. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Verdict: PASS.** The entire [linear articulation manuscript](../work/batch12-linear-articulation-obstruction.md), Sections 1–5 and AO1–AO16, was read and independently reconstructed.

Reviewed immutable SHA256: `7bdc4aa81ff59431ab80a430fb168da7325311b5997d66d708e1d8e7b12745f0`. A direct hash check matches the announced freeze. No manuscript changes were requested.

## 1. Independence and exact scope

The linear contributor found the two gluing identities and the anchored obstruction after freezing the unicyclic theorem, then announced them to root. Root requested a standalone proof and supplied no formation steps. This review is independent of that development. The argument requires only the stated finite zero-field one-vertex separation, elementary conditional factorization, Schur complements and explicit two-spin moments. It does not adopt the general clock inequality, the thermal articulation theorem or a new outside theorem as a premise.

## 2. Source splitting and fourth deficit

Each block has the correct free marginal after the other is integrated at the shared spin: global block spin flip equates its two boundary partition functions. The original weight at the shared vertex is split exactly once. Its allocation between the two local sources changes their conditional means by opposite amounts and leaves both effective sources unchanged. Thus the apparent split parameter creates no ambiguity.

With eta the shared fair sign, the variables Y_L = eta X_L and Y_R = eta X_R have conditional laws independent of eta. They are independent conditional on eta and hence independent unconditionally, jointly independent of eta. Their expectations are the displayed source responses at v. This proves AO4 even when the local sources can take either sign. Conditional expectation across the separator then gives AO5 for every observed vertex, including the shared one.

For a centered Z, expansion of the symmetric variable eta(mu + Z) cancels all mu² Var(Z) contributions from 3(EW²)² − EW⁴. The remainder is exactly mu⁴ − 2 mu E Z³ − kappa_4(Z)/2. Applying it to the independent centered parts Z_L and Z_R proves AO7 with one, and only one, subtraction of F_v⁴. The argument uses no local variance normalization, so zero effective sources cause no division issue.

## 3. Precision energy and its limit as an induction identity

Across the separator, G_ij = G_iv G_vj, so the overlap covariance has cross block u r^T and diagonal pivot one. Its Schur complement at v is the block diagonal matrix with blocks A − u u^T and B − r r^T. Finite overlap full support makes c strictly positive definite and both nonempty Schur blocks strictly positive definite. Completing the square gives AO9 for every real vector z; an empty observed side has the stated zero Schur contribution. Applying AO5 to z_i = F_i² proves AO10.

This identity concerns raw inverse energies with a shared value at v. Separately minimizing two obstacles is not justified by this identity, because the minimizing articulation values must coincide. The manuscript explicitly preserves that issue rather than assigning the physical value to a general minimizer.

## 4. Independent two-spin calculation

For X = sigma_v + epsilon sigma_u and E sigma_v sigma_u = t, expansion gives E X² = 1 + 2t epsilon + epsilon² and E X⁴ = 1 + 4t epsilon + 6 epsilon² + 4t epsilon³ + epsilon⁴. Substituting into K = (3C² − E X⁴)/2 gives the AO12 polynomial with its 6t² epsilon² coefficient. Both physical responses and the overlap inverse matrix then follow directly.

Multiplying the inverse by p gives the two strictly positive coordinates stated after AO12. For every nonnegative increment h, the energy difference is 2 h^T c^(-1)p + h^T c^(-1)h ≥ 0. Thus the physical response obstacle is inactive and its minimum equals the raw energy in this particular example. No general sign condition on an inverse matrix is used.

Expansion of F_v⁴ cancels the first three powers through epsilon² in K − F_v⁴, leaving

\[
4t(1-t^2)\varepsilon^3+(1-t^4)\varepsilon^4>0.
\]

The inverse-energy calculation leaves

\[
\mathcal E-K=\frac{4t^2(1-t^2)}{1+t^2}\varepsilon^2.
\]

Their quotient gives exactly AO14, with leading divergence t/[(1+t²) epsilon]. This is a rigorous counterexample at any fixed t in (0,1); no joint coupling limit, numerical fit or truncated series is needed. Multiplication of every numerator and denominator by the same C^(-2) gives AO15. Finally K tends to one and E − K tends to zero, so the ordinary unanchored ratio tends to one, as asserted in AO16.

## 5. Verdict and consequences

Accepted: the exact fourth-deficit and raw precision gluing identities for arbitrary finite blocks joined at one vertex, together with failure of a universal anchored inequality after subtracting the shared response contribution. The counterexample uses an actual physical rank-one nonnegative source on a single finite Ising edge and the original variance throughout.

The obstruction refutes both the raw-energy and obstacle versions of the particular anchored induction hypothesis. It does not refute a uniform unanchored obstacle/deficit inequality, the retained forest budget, the new unicyclic theorem or the target critical conformal-limit statement. Allowing a variable articulation obstacle, or adding a separate cross-block term, remains logically possible and is not resolved here.

This is a complete nonparticipant proof review. No old checker, graph scan or numerical test was repeated, and no older mathematical manuscript was edited.
