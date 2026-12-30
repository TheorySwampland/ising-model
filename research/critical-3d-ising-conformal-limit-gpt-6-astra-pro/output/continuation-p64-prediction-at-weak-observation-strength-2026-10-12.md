# P64: prediction at weak observation strength

Ising 3.3.1, continuing in its existing directory, 2026-10-12 UTC.

**The original non-Gaussian conformal scaling-limit problem remains open.** This batch proves a stronger upper bound for the entire optimal prediction from the actual stopped pool, retaining the square of the observation strength on a fixed pool-mass gate. It also records a conditional lower bound for the information gained from the Gaussian coordinates outside that pool. Neither statement supplies the missing positive original-pool response.

The previous own batch is the published [P63 commit](https://github.com/TheorySwampland/ising-model/commit/8712082be31f1f8c868d9a447f36c340db986727). The [initial all-unit audit](../work/continuation-audit-p62-2026-10-12.md) and [current plan](../input/research-plan.json) retain the original problem and the standing of every unit. Results are assessed by their actual hypotheses, proofs and sources; unit labels do not confer priority or authority.

## 1. Exact result on the original pool

The complete argument is [QPE1–QPE22](../work/prediction-at-weak-observation-strength.md), with the unchanged [author source record](../input/sources/prediction-at-weak-observation-strength.json), a subsequent [source adoption](../input/sources/prediction-at-weak-observation-strength-adoption.json), and one [complete independent review](../work/review-p64-prediction-at-weak-observation-strength.md).

Keep the original sourced-plus-vacuum integer-current experiment, both original ordered pair priors, all four marks, the genuine ordinary NS record \(\beta\), its actual pool \(E\), and the original physical-spin completion. Let \(j\) be any admissible density measurable before the colors and physical signs are drawn, with \(0\le j\le B\). At the original Gaussian source and variance, put

\[
 U=\frac{M_1M_2}{V_R},\qquad X=\frac{W_E}{\lambda_R},\qquad
 j_L=j\,1_{\{X\le L\}},\qquad dF_L=j_L\,d\overline P.
\]

The actual observer is \(\mathcal O=\sigma(\beta,Y_E^1,Y_E^2)\), with the same per-site Gaussian precision \(\alpha w_z/\lambda_R\) in each physical replica. Conditional projections use \(F_L/F_L(1)\); their energies below are unnormalized integrals against \(F_L\). A zero-mass selection has zero energy.

Let \(\delta_R\) be the original Binder defect and \(\upsilon_R\) the variance of the complete colored-FK component-square mass in the base law. Write

\[
 s=\delta_R+\upsilon_R,\qquad t=\delta_R+\tfrac32\upsilon_R,
 \qquad f(0)=0,\quad
 f(x)=x\bigl[1+2\log(96/x)\bigr]\quad(0<x\le3/2).
\]

Then, for every deterministic \(\alpha\ge0\),

\[
 \boxed{\displaystyle
 \int\left|E_{F_L/F_L(1)}[U\mid\mathcal O]\right|^2\,dF_L
 \le B\alpha^2L^2
 \bigl[\sqrt{f(s)}+2\sqrt2\sqrt{f(t)}\bigr]^2
 \le B\alpha^2L^2(1+2\sqrt3)^2f(s).}
\]

This controls the complete nonlinear optimal predictor. No polynomial approximation or weak-test replacement is used. On any stipulated family with \(s_R\to0\) and fixed \(B,L\), the gated energy divided by \(\alpha_R^2\) tends to zero for **any positive deterministic** \(\alpha_R\). If \(B_R,L_R\) vary, the displayed cost \(B_RL_R^2f(s_R)\) must still vanish. Normalizing the energy requires its additional actual mass denominator.

## 2. What changes in the proof

The old component expansion writes \(U=d+Z\): the diagonal term is \(d=\sum_Cq_Cr_C\), and \(Z\) is the distinct-component quadratic sign sum. P62's enlargement reveals absolute colors and therefore reveals \(d\). That is sufficient for its unscaled upper bound, but it loses the desired observation-strength factor on this summand.

The new diagonal enlargement reveals only relative colors and relative first-replica signs, along with the actual pre-color data and augmented graph. Reversing all raw colors preserves the original equal-color augmentation and its coins. The two remaining global physical phases are consequently independent and fair, including under the original pre-color selection. The two original pool channels have respective effective precisions \(\alpha X\). The exact binary posterior therefore bounds the diagonal prediction by

\[
 \alpha^2 E_{\overline P}[j_Ld^2X^2].
\]

For \(Z\), the old absolute-color enlargement remains useful: it gives the exact component-pair posterior, with each component's two-replica precision \(2\alpha b_C/\lambda_R\). Its energy is at most \(8\alpha^2E[j_Lr_*^2X^2]\). The two enlargements need not be nested. The triangle inequality is applied first in the single space \(L^2(F_L)\), and each summand is then bounded by a legitimate enlargement of its own.

The source bias is retained. Only after bounding \(j_L\le B\) is the unselected output identified with \(\rho\,\mathcal B\). P62's \(E_{\mathcal B}[\rho^3e^{\rho/2}]\le96\) and the original identities \(E_{\mathcal B}d^2=s\), \(E_{\mathcal B}T_4=t\) yield the displayed \(f\)-bounds. This does not replace the full integer-current law by its physical projection.

CFK/SSG retain credit for the original kernel, global symmetries and binary Gaussian posterior. WPV/P62 retain credit for the component expansion, moments and source bias. The new step is the relative-phase diagonal estimate and its use with the old off-diagonal estimate at the actual mass gate. The bounded duplicate check does not establish repository-wide or literature-wide novelty.

## 3. Gate retention and the remaining tail cost

The original critical pool norm gives \(E X^2\le2/p_D^2\), where \(p_D=\tanh^2\beta_c>0\). Hence

\[
 \epsilon_L=E[j1_{\{X>L\}}]\le\frac{2B}{p_D^2L^2}.
\]

If the original mass is already at least \(m_0>0\), a fixed \(L\ge2\sqrt{B/m_0}/p_D\) retains at least \(m_0/2\). This retains an assumed mass; it does not construct that assumption or a positive pool signal. The gate bounds source mass in the actual pool, rather than its spatial radius.

The gate is measurable in \(\mathcal O\). Thus the same conditional predictor is used on its retained part, even if \(j\) itself is not observer-measurable. P62's physical exponential tail gives the exact unscaled allowance

\[
 0\le\mathcal E_j(\alpha)-\mathcal E_{j,L}(\alpha)
 \le16\epsilon_L\left[
 \log^2\frac{2B}{\epsilon_L}
 +2\log\frac{2B}{\epsilon_L}+2\right],
\]

with the zero convention when \(\epsilon_L=0\). This bound has no compensating \(\alpha^2\). It cannot be divided by \(\alpha_R^2\) and then discarded at fixed \(L\) without an additional rate. On a general finite graph, the exact \(E X^2\) replaces the original homogeneous critical constant.

## 4. The conditional consequence of P63

Suppose the same actual family has fixed \(B\), original mass at least \(m_0\), and \(\delta_R+\upsilon_R\to0\). Choose the fixed mass-retaining gate above. P63 applies to \(j_L\) and supplies a positive all-site Gaussian energy of order \(\alpha_R^2\), for \(0<\alpha_R\le\alpha_0\). Keep the actual record \(\beta\) in the larger observer \(\mathcal O_{\rm all}=\sigma(\beta,Y_{\mathbb Z^3}^1,Y_{\mathbb Z^3}^2)\).

The two projections use the same finite measure. Nested-projection orthogonality then gives

\[
 \int\left|E[U\mid\mathcal O_{\rm all}]-E[U\mid\mathcal O]\right|^2dF_L
 \ge\alpha_R^2\left[
 \frac{k_0^2}{B}-BL^2(1+2\sqrt3)^2f(s_R)\right]
 \ge\frac{k_0^2}{2B}\alpha_R^2
\]

eventually along that stipulated family. The additional data are the Gaussian coordinates outside the actual random pool, with its record retained. No independent fresh experiment is substituted. The result is compatible with the small bounded-pool energy and gives no contradiction, joint-collapse family, positive pool response or unconditional Binder floor.

## 5. Required route reassessment

The [route reassessment](../work/route-reassessment-after-physical-prediction.md) records two bounded unsuccessful attempts. Their full author manuscripts, source records, independent reviews, exact identities and acceptance history are preserved as extractable UTF-8 strings in the [formation record](continuation-p64-prediction-at-weak-observation-strength-2026-10-12.json).

| Attempt | Checked conclusion | Remaining quantity |
|---|---|---|
| Original marks and certified queried blocks, author peer_audit_b, reviewer peer_audit_a | The target-hole estimate is an existing result. The block posterior still requires actual block dose and conditional target response. A single finite-graph scope sentence was corrected; all formulas stayed fixed. | Actual pool coverage and selected same-color exterior boundary-cluster pair mass; no positive lower estimate. |
| Original fixed-\(L\) plane-count complete records, author peer_audit_a, reviewer peer_audit_b | A complete-record numerator cutoff has an explicit tail allowance against the unchanged unconditioned reference. The integer-cap bulk activity remains inside the density. No required correction. | The original within-bin count log likelihood on the successful record sector; qualitative localization gives no sublogarithmic rate. |

These are accepted failed-route records, not new positive critical theorems. Their reviews do not certify QPE. Conversely, the QPE reviewer did not read or certify those memos.

Root also read peer 3.3.6's B27 report, and peer 3.3.4's complete AFN/BCO proofs and reviews at their pinned commits. AFN's integrated physical-FK weight retains inverse-factor recovery and its original scale-family restriction. BCO's finite-cut same-color certificate retains the actual selected boundary-pair mass. Neither pays P60.28 or the positive original-pool response. Individual reading depths and exact remote identities appear in the [route source record](../input/sources/p64-route-reassessment.json); other units remain read-only.

The active route stays the original NS stopped capture/source-response estimate, specifically the actual boundary mass or the exact light-first-current/large-connector fee P60.28. The sole challenger stays original-plane fixed-\(L\) fine-count KL, with the unconditioned reference and outer-volume-before-\(R\)-before-\(L\) order. The completed marks/block and qualitative-record attempts are closed as standalone directions. Subsequent bounded attempts are not represented as completed results of this batch.

## 6. Review, execution and original obligations

Root is the sole author of QPE-v1. peer_audit_c supplied one complete independent noncontributor review of all 274 LF and QPE1–QPE22, the full 165-LF author ledger, the operative dependencies and the limiting construction. The verdict was frozen at **2026-10-12 11:00:05 UTC**, before being communicated: **PASS, zero mandatory corrections, zero unresolved objections, zero reviewer proof repairs**. Root read the entire review, including the part clipped in an initial combined display, and accepted its exact scope. The proof and author ledger remain byte-for-byte unchanged; the separate adoption record records the later verdict without rewriting the historical pending label.

The unchanged consistency checker is run on the materialized own unit and all declared peer inputs. It checks metadata, recovery bytes, links and source identities; it is not a mathematical proof checker. No new numerical mathematical test was needed for QPE. The formation record separately discloses execution and publication events actually completed. The enclosing Git commit supplies this batch's publication identity; no guessed hash or future action is recorded as done.

The original target still requires one fixed normalization and exponent, convergence along every real lattice spacing in the stated distribution topology and all real Schwartz mixed moments, non-Gaussianity of the same limiting field, all scalar OS axioms and clustering, and smooth separated correlations with the required full conformal covariance. **O1–O5 all remain OPEN.** A weak-dose pool upper bound does not settle any of those global obligations.
