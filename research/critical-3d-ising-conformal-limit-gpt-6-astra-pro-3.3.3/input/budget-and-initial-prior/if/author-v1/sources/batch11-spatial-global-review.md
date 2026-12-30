# Complete nonparticipant review of the global observer theorem

Unit: Ising 3.3.6. Batch 11. Reviewer: thermal contributor. **Verdict: PASS for GO1–GO25 and the complete stated scope. No mathematical revision is requested.**

Reviewed manuscript: [batch11-spatial-global-observers.md](../../../../quotient-and-source-payment/peer336-batch11-intake/sources/work/batch11-spatial-global-observers.md).

Reviewed mathematical freeze SHA256: `ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081`.

The spatial contributor and coordinator developed this manuscript. The reviewer participated in neither development and received the complete frozen text before starting this review. The review reconstructs all mathematical steps, including the additional spectral application, the full-space tail, the block constraints, and the matching construction for every trace budget. It is separate from the reviewer's development of the two thermal manuscripts. No graph scan, numerical test or new proof of a previously accepted thermal input is involved.

## 1. Objects and inherited interfaces checked

The theorem uses the prescribed zero-field, homogeneous, unit-coupling nearest-neighbor critical Ising free state on the full cubic lattice. Its source is the complete Gaussian at every fixed real R, with its original variance C. The optimizing observer set is finite, but its location and cardinality are arbitrary. Thus the supremum does not require an infinite observation channel or a limit of posterior laws.

The following dependency versions were read for the exact interfaces used:

| Input | SHA256 | Adopted part |
|---|---|---|
| [Original Gaussian source](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-gaussian-source.md) | `0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939` | WS4–WS6: global convolution ceiling, positive source-ball lower bound, and original variance normalization |
| [Batch 10 spatial proof](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md) | `2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3` | SP4–SP8 and SP9a: positive-definite mass comparison, translated ball row bounds, and the Gram implication |
| [New source provenance record](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-spatial-source-audit.md) | `8a1d4834f3aa15319f2faea3f98d5fd15ce6db2bd072dcdc013e5f90d11a51fc` | Locator for the fixed primary PDF and the extent of the author's check; not an independent review |

In particular the source lower bound is \(F_R(i)\ge w_R(i)\lambda_R\), and the variance lower bound is \(C_R\ge\lambda_RW_{R/\sqrt2}\). These retain the full source and imply GO6 with numerical constants on all real R at least one. The mass lemma uses only nonnegative positive-definite G and its square, while the row lower bound also uses the full cubic symmetries. These hypotheses hold for the stated critical covariance.

## 2. Primary spectral input and the reconstructed scale change

The reviewer independently retrieved Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), and read the relevant material in Sections 5.1–5.3: the complete MMS statement and surrounding reflection comparison, the subcritical state/Fourier statements of Proposition 5.2, the spectral representation in Proposition 5.3, the complete proof of Proposition 5.4 and Corollary 5.5, and the complete proof of Theorem 5.6. Printed pages 26, 27 and 29 were also viewed as images to check the formulas. Their stated dimension ranges include three dimensions.

This review treats the underlying transfer-matrix representation as the explicitly credited external input. It does not claim a new complete reconstruction of the paper's Appendix transfer-matrix theorem. The normalization repair in GO9–GO15 is checked directly, rather than inferred from the problematic printed final conversion (5.35). The adopted proof requires no critical Fourier density.

At subcritical beta, summability and covariance positivity give a nonnegative Fourier density h. The first two spectral monotonicities apply along a fixed axis: reducing other momentum coordinates increases h, while \(k^2h(ke_1)\) increases in k. The small-momentum axis comparison retains the additive \(C/\beta\). These are precisely the directions used in GO11; no reverse inequality has been introduced.

The exact sampled-Gaussian Fourier transform has factor \((2\pi)^{3/2}L^3\). For each one-dimensional image m and \(|p|\le\pi\),

\[
(p+2\pi m)^2-p^2\ge4\pi^2|m|(|m|-1).
\]

The m=0 term gives the lower bound, and this inequality makes the full image-ratio sum uniformly finite for L at least one. Hence GO9 is uniform even on the torus boundary. Positivity of h then permits its use inside the Fourier integral in GO10. The reviewer explicitly checked that the factor \(L^3\) is never discarded.

For \(a=L/r\), the low-momentum restriction gives \(q=ap\) with \(\|q\|_1\le\pi/4\). With \(t=\|p\|_\infty>0\) and \(v=\|q\|_1\), one has \(t\le v\le3at\). Consequently

\[
h(p)\le h(te_1)\le(v/t)^2h(ve_1)
\le9a^2[h(ap)+C/\beta].
\]

All axis arguments remain within the stated interval. Under q=ap, the Jacobian cancels \(a^3\) from \(L^3\), leaving \(r^3\); the remaining comparison cost is exactly \(a^2\). The Gaussian integrates the additive term to \(O(a^2/\beta)\), not \(O(a^2r^3/\beta)\). This verifies GO12.

In the complementary region, z=Lp gives the prefactor \(L^2/\beta\), and its domain lies outside \(|z|>\pi r/12\). In dimension three,

\[
\int_{|z|>\pi r/12}e^{-|z|^2/2}|z|^{-2}\,dz
=4\pi\int_{\pi r/12}^{\infty}e^{-v^2/2}\,dv
\le C/r^2\quad(r\ge1).
\]

This proves GO13 including the small-r end. Restricting beta to \([\beta_c/2,\beta_c)\) makes \(1/\beta\) bounded; \(\lambda_r(\beta)\ge1\) absorbs it. Thus the constant in GO14 is uniform in L, r and beta in that interval.

The critical passage is valid independently of a critical Fourier convergence claim. For each fixed x,

\[
\sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}(x)
=\sup_\Lambda\sup_{\beta<\beta_c}G_{\Lambda,\beta}(x)
=\sup_\Lambda G_{\Lambda,\beta_c}(x).
\]

Finite-box continuity and free-boundary monotonicity justify both equalities. The right side is the prescribed critical free two-point function. Since \(0\le G\le1\), every fixed Gaussian sum passes by domination. This establishes GO15 at its actual state and with the required scale-uniform constant. The cube statement GO8 is correctly credited to the primary theorem; the manuscript's Gaussian application does not silently adopt its flawed intermediate normalization.

## 3. Source-relative tail and full-space power sums

The reviewer checked the inward MMS comparison used in GO16. For \(m=\|x\|_\infty\), all lattice sites with \(|y|\le|x|/3\) have \(\|y\|_1\le m\). The two MMS inequalities and axial monotonicity then give \(G(y)\ge G(me_1)\ge G(x)\). The inner ball has at least \(c|x|^3\) points uniformly for \(|x|\ge1\), after choosing a smaller constant for bounded radii. Summation supplies the claimed upper bound with \(\chi_E(|x|)\).

Applying GO15 for \(|x|\ge R\) gives the correct amplitude \(\lambda_R/R^2\) in GO17. In the convolution split with \(r=|i|\ge2R\), the far-z region costs \(C\lambda_RR/r\). The near-z region costs \(C\lambda_R(r/R)^2e^{-r^2/(8R^2)}\), which is at most the same order because \(q^3e^{-q^2/8}\) is bounded for q at least two. The inner region uses the original covariance convolution ceiling. Squaring and dividing by \(C_R\asymp R^3\lambda_R\) proves the s tail in GO18 without an exponent assumption.

For GO19, the dyadic shell count produces \(2^{(3-2p)k}\). This is summable exactly in the stated range p greater than 3/2. The source ball supplies the matching lower bound by WS6. In particular the fourth-power sum is \(\asymp\lambda_R^4/R^9\); no volume factor is missing in the later Cauchy–Schwarz step.

## 4. Arbitrary observer geometry and the block Gram bound

For each cube in the tiling, the principal matrix on observed sites in that cube is still a contraction. Padding by zero strengths on the larger translated ball leaves its nonzero block unchanged. Translation invariance supplies exactly the same covariance kernel. For \(T=c^{1/2}D_u\),

\[
T^*T\preceq I\Longrightarrow TT^*\preceq I
\Longrightarrow cD_{u^2}c\preceq c.
\]

This does not require invertibility of c. Testing the all-ones vector and applying the previously proved uniform ball-row comparison yields a strength mass bounded by \(C\rho^3/\mathcal B(2\rho)\). The chosen radius is comparable to R and at least R, so GO20 follows with the asserted denominator. Sparse sets and points on a cube or ball boundary are included.

For cube index z, the distance estimate \(|i|\ge\ell|z|-\sqrt3\ell\) gives the fourth-power decay of the block supremum of s squared, with finitely many small z absorbed into the constant. Multiplication by GO20 and summation over \(\sum_z(1+|z|)^{-4}<\infty\) proves the full-lattice upper GO21. The unchanged original-ball choice \(u_i^2=1/\mathcal B(2R)\) is admissible by its row sums and reaches the same order. This proves GO5 with the full finite-set quantifier.

## 5. Trace budget and every-budget matching

The diagonal contribution to \(r_2\) is \(\sum_i u_i^4\). Therefore Cauchy–Schwarz gives

\[
A\le\left(\sum_i u_i^4\right)^{1/2}
\left(\sum_i s_i^4\right)^{1/2}
\le C\sqrt{r_2}\,\lambda_R^2/R^{9/2}.
\]

This step does not require admissibility, as the manuscript states. The coarse infrared consequence \(\lambda_R\le CR^2\) gives GO23 on all finite observer sets, regardless of their cardinality or location.

For the original-ball uniform construction, the trace is exactly \(\mathcal B(2R)^{-2}\sum_{i,j\in I_R}G(i-j)^4\). Its diagonal supplies the lower bound; the whole-lattice fourth-power sum supplies the upper. The latter is finite in dimension three under \(G(x)\le C/(1+|x|)\). Thus \(r_{2,0}\asymp R^3/\mathcal B(2R)^2\), with the same actual source coefficient \(A_0\asymp\lambda_R^2/[R^3\mathcal B(2R)]\).

Scaling strengths squared by t scales M and A by t, and its squared trace by \(t^2\). The choice \(t=\min\{1,\sqrt{\tau/r_{2,0}}\}\) therefore attains

\[
\min\{A_0,\sqrt\tau A_0/\sqrt{r_{2,0}}\}
\asymp
\min\{\lambda_R^2/[R^3\mathcal B(2R)],
\sqrt\tau\lambda_R^2/R^{9/2}\}.
\]

The independent upper bounds GO21 and GO22 give the matching upper for every admissible finite set. At tau zero, the trace diagonal forces all strengths to vanish, so the equality-zero endpoint is valid. At bounded real R all Gaussian sums, ball counts and fixed-ratio comparisons remain uniform. This checks GO4 in its full stated domain, including arbitrary positive and arbitrarily small trace budgets.

## 6. Verdict and limitations

All GO1–GO25, their normalization, source factors, state passage, finite-set quantifiers and trace exponents pass. The actual result closes optimization within this diagonal observation class; it does not prove the optimized coefficient stays positive as R grows. The tradeoff excludes evasion of the bounded-trace loss by using larger or displaced finite sets. It does not bound arbitrary nonlocal or nonlinear observations, supply a positive-time source-Hessian estimate, or prove any part of the original continuum conclusion beyond the explicit spatial estimates.

The reviewer requests no mathematical change. Subsequent edits limited to status metadata may be bound to this reviewed freeze explicitly; a different mathematical statement would require a separate identified review object.
