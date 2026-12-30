# A posterior fourth-cumulant budget for the complete nonlinear response

2026-10-09 UTC. Ising 3.3.5, batch 23. Author: root. This is a separate author manuscript prepared for a nonauthor review. The source-adapted cubic comparison in [CV](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cubic-variance-cancellation.md) controls an explicit observable and supplies a response lower bound. The present argument pays the analytic step from a posterior fourth-cumulant square budget to an upper bound on the whole posterior residual. It does not prove that budget relative to the initial fourth-cumulant energy.

The finite statement is
\[
 \boxed{\quad
 P_G(t)-P_{\rm lin}(t)
 \le \frac{t^3}{(1-t\rho)^3}
 E\!\sum_{i,j,k\in I}
 \bigl|\kappa_4(X,s_i,s_j,s_k\mid Y(t))\bigr|^2,
 \qquad 0<t\rho<1.
 \quad}
 \tag{PF1}
\]
When \(\rho=0\), the response and the right side are zero for all \(t\ge0\); otherwise the stated positive-strength range applies. The conditional cumulants are computed in the actual posterior law at the observed record, not in the initial zero-field state and not under an independent field distribution. There is no trace or observation-count factor in PF1. The unproved cost is the right side itself.

## 1. Actual finite experiment and its covariance bound

Let \(\mu_0\) be the zero-field free Ising law on a finite graph with finite nonnegative pair couplings. Let \(X=\sum_xw_x\sigma_x\), with deterministic real coefficients and \(V=EX^2>0\). Source positivity is not needed for PF1; it is restored when applying the source-adapted lower bound and the original Gaussian normalization below.

On a finite observation set \(I\), choose deterministic \(q_i\ge0\) and write
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A_{ij}=Es_is_j,\qquad \rho=\|A\|_{\rm op},\qquad
 Y_i(t)=\sqrt t\,s_i+Z_i.
 \tag{PF2}
\]
The \(Z_i\) are independent standard Gaussians, independent of the spins. Different occurrences in cumulants may refer to the same physical index; no diagonal is removed. The observation set itself has one coordinate per physical vertex.

Let \(\nu_t\) be the output law on \(\mathbb R^I\). Since \(|s|^2=\sum_{i\in I}q_i\) is constant, its density is
\[
 p_t(y)=(2\pi)^{-|I|/2}
 e^{-|y|^2/2-t\sum_iq_i/2}\,
 E_{\mu_0}e^{\sqrt t\,y\cdot s}.
 \tag{PF3}
\]
Conditional on \(Y=y\), the spin law is the original finite Ising model with the external field
\[
 h_i(y)=\sqrt{tq_i}\,y_i\quad(i\in I),\qquad h_x(y)=0\quad(x\notin I).
\]
These fields generally have mixed signs. Write \(C_h=(\operatorname{Cov}_h(s_i,s_j))_{i,j\in I}\).

The only published correlation comparison newly displayed here is the already used Ding--Song--Sun Corollary 1.3:
\[
 0\le \operatorname{Cov}_h(\sigma_i,\sigma_j)\le G_0(i,j).
 \tag{PF4}
\]
The left inequality is FKG for the finite ferromagnetic law with arbitrary real external fields. The right inequality is DSS. Both include coincident indices. Multiplication by the nonnegative square roots of the rates gives entrywise \(0\le C_h\le A\), while \(C_h\) and \(A\) are covariance matrices and hence positive semidefinite.

These facts imply an operator bound without making an invalid Loewner comparison between the two covariance matrices. For every real vector \(v\),
\[
 v^{\mathsf T}C_hv
 \le |v|^{\mathsf T}C_h|v|
 \le |v|^{\mathsf T}A|v|
 \le \rho\,|v|^2.
 \tag{PF5}
\]
Thus \(0\preceq C_h\preceq \rho I\), although \(C_h\preceq A\) is not asserted. Differentiating PF3 gives
\[
 -\nabla^2\log p_t(y)=I-tC_{h(y)}
 \succeq (1-t\rho)I.
 \tag{PF6}
\]
The output law is even, has Gaussian tails, and is uniformly log-concave when \(t\rho<1\). This curvature mechanism is already present in the own-unit PT/PE likelihood arguments. The new application below is to the posterior source, with its linear component removed before three successive variance estimates.

For clarity, the resulting Poincare bound is
\[
 \operatorname{Var}_{\nu_t}F
 \le \frac1{\gamma_t}E_{\nu_t}|\nabla F|^2,
 \qquad \gamma_t=1-t\rho>0.
 \tag{PF7}
\]
One way to obtain precisely this constant is to use the diffusion with generator
\(\mathcal L=\Delta+\nabla\log p_t\cdot\nabla\).
The derivative flow contracts by \(e^{-\gamma_t u}\), and Jensen gives
\(|\nabla P_uF|^2\le e^{-2\gamma_t u}P_u|\nabla F|^2\).
The invariant variance identity
\(\operatorname{Var}F=2\int_0^\infty E|\nabla P_uF|^2\,du\)
then yields PF7. The smooth potential here has globally bounded Hessian, finite-dimensional Gaussian tails, and a positive curvature lower bound, so the diffusion and the identity have their ordinary finite-dimensional justification. Smooth cutoffs extend the inequality from compactly supported functions to the square-integrable functions with square-integrable gradients used below.

## 2. Removing the whole linear component before using parity

Define
\[
 M_t(y)=E[X\mid Y(t)=y],\qquad
 P_G(t)=E_{\nu_t}M_t^2.
\]
Global spin flip and PF3 show that \(M_t\) is odd and \(\nu_t\) is even. The covariance of \(Y\) is \(I+tA\), which is strictly positive definite. Let \(L_t\) be the orthogonal projection of \(X\), or equivalently of \(M_t\), onto the finite linear span of the observed coordinates. Then
\[
 N_t=P_G(t)-P_{\rm lin}(t)
 =\|M_t-L_t\|_{L^2(\nu_t)}^2
 =\inf_{v\in\mathbb R^I}E_{\nu_t}|M_t-v\cdot Y|^2.
 \tag{PF8}
\]
Both variables are centered, so no intercept is required. This variational identity is under the actual output law.

Put
\[
 \bar v=E_{\nu_t}\nabla M_t.
\]
There is no assertion that \(\bar v\cdot Y\) equals the exact linear projection. It is an admissible comparison predictor, which is enough for an upper bound. Because \(M_t-\bar v\cdot Y\) is odd, its mean is zero. Apply PF7 and then the definition of \(\bar v\):
\[
 N_t
 \le E|M_t-\bar v\cdot Y|^2
 \le \gamma_t^{-1}\sum_i
       \operatorname{Var}_{\nu_t}(\partial_iM_t).
 \tag{PF9}
\]
Apply PF7 to each derivative:
\[
 \sum_i\operatorname{Var}(\partial_iM_t)
 \le\gamma_t^{-1}\sum_{i,j}E|\partial_{ij}M_t|^2.
\]
Every \(\partial_{ij}M_t\) is odd, since \(M_t\) is odd and two derivatives preserve odd parity. Its mean under the even output law is therefore zero. A third use of PF7 gives
\[
 \boxed{\quad
 N_t\le\gamma_t^{-3}
       \sum_{i,j,k}E|\partial_{ijk}M_t|^2 .
 \quad}
 \tag{PF10}
\]
The first derivatives are even but need not have zero mean; that is exactly why \(\bar v\) was chosen before the first estimate. The argument never identifies non-Gaussian output polynomials with orthogonal Gaussian chaos.

The finite source is bounded, the signal set is finite, and all derivatives of \(M_t\) of any fixed order are bounded functions of \(y\), with constants allowed to depend on this finite model. The linear comparison function has at most linear growth. The integrability and approximation conditions in PF7 are consequently satisfied.

## 3. The precise posterior quantity that remains

Finite exponential-family differentiation gives
\[
 \partial_{i_1}\cdots\partial_{i_r}M_t(y)
 =t^{r/2}\,
 \kappa_{r+1}(X,s_{i_1},\ldots,s_{i_r}\mid Y(t)=y).
 \tag{PF11}
\]
It follows by adding a scalar source \(zX\) inside the same finite partition function, differentiating its logarithm once in \(z\) and \(r\) times in \(y\), and setting \(z=0\). The formula retains all repeated occurrences. At \(r=3\), PF10 is exactly PF1.

Define the normalized posterior fourth budget for this finite observation by
\[
 \mathcal Q_4(t;I)
 =\frac1{6V}E_{\nu_t}
     \sum_{i,j,k\in I}
       |\kappa_4(X,s_i,s_j,s_k\mid Y(t))|^2.
 \tag{PF12}
\]
At \(t=0\), the observation is independent pure noise, hence
\[
 \mathcal Q_4(0;I)
 =\frac1{6V}\sum_{i,j,k\in I}
    |\kappa_4(X,s_i,s_j,s_k)|^2=J_{3,I}.
 \tag{PF13}
\]
For positive \(t\), PF1 becomes
\[
 \boxed{\quad
 \frac{N_t}{t^3V}
 \le \frac6{(1-t\rho)^3}\mathcal Q_4(t;I).
 \quad}
 \tag{PF14}
\]
Every cumulant and the averaging measure on the right belongs to the same observed Ising experiment. In particular it is not enough to establish a bound for independent Gaussian external fields: the actual field \(h(Y)\) contains the original signal and is averaged under \(\nu_t\).

No sign of a posterior fourth cumulant is used. Applying a zero-field fourth-cumulant sign pointwise to these mixed fields would be unjustified. Neither DSS's covariance comparison nor a bound on the operator norm of the posterior covariance controls the Hilbert--Schmidt square in PF12 relative to its initial value. Differentiating an inequality between covariance values does not supply such a derivative inequality.

At each fixed finite graph and observation set, finite Gaussian-mixture continuity gives
\(\mathcal Q_4(t;I)\to J_{3,I}\) as \(t\downarrow0\).
There is no scale-uniform rate in this elementary continuity statement, so it does not prove the positive-strength criterion below.

## 4. Original Gaussian normalization and the correct limit order

Use the unchanged critical free state on \(\mathbb Z^3\), and, for every real \(R\ge1\), retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad V_R=EX_R^2,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R.
 \tag{PF15}
\]
The original \(X_R\) is bounded by the finite deterministic \(\sum_xw_R(x)\) at each fixed \(R\). The original \(\lambda_R\) is used even in a finite free spin box and a finite observation window.

The reviewed FD Gaussian convolution and Schur bounds give \(\rho\le1\) on each such finite graph and observation restriction. First fix \(R,t,I\), and exhaust the spin graph by genuine free boxes. Free spin-marginal convergence, the summable source tail, and the same finite-dimensional Gaussian-mixture domination as in CV pass \(M_t\), its squared prediction energy and all conditional source cumulants appearing in PF12. More explicitly, for fixed \(I\), the observation has finitely many possible bounded signal vectors; the conditional source moments are bounded by the source bound and converge in the mixture numerators. The finite mixture densities have a common Gaussian/exponential-linear integrable envelope. These observations pass the squared conditional cumulant integral by dominated convergence. Covariance convergence passes the linear projection.

Thus define \(\mathcal Q_{4,R}(t;I)\) by PF12 in the original infinite spin state with only \(Y_I\) observed. For every finite \(I\) and \(0<t<1\),
\[
 \frac{N_{R,I}(t)}{t^3V_R}
 \le\frac6{(1-t)^3}\mathcal Q_{4,R}(t;I).
 \tag{PF16}
\]
This does not introduce an infinite external-field partition function.

Next let \(I_n\uparrow\mathbb Z^3\) be any fixed deterministic exhaustion in a single product-noise realization. Conditional expectations onto the increasing observation sigma-fields and projections onto the increasing linear spans converge separately in \(L^2\). Therefore \(N_{R,I_n}(t)\to N_R(t)\), even though the sequence of advantages itself need not be monotone. Taking the lower limit of the right side gives the valid extended inequality
\[
 \boxed{\quad
 \frac{N_R(t)}{t^3V_R}
 \le\frac6{(1-t)^3}
       \liminf_{n\to\infty}\mathcal Q_{4,R}(t;I_n),
 \qquad 0<t<1.
 \quad}
 \tag{PF17}
\]
A potentially infinite lower limit makes PF17 vacuous, not false. No convergence or exhaustion independence of that fourth budget is claimed.

For each fixed triple, conditional moment convergence would identify the limit of its posterior cumulant. Fatou alone only bounds the squared sum for conditioning on the full record from above by the lower limit in PF17. That direction does not permit replacing the latter by the full-record cumulant square in an upper bound. A separate norm-convergence argument would be needed for such a replacement. We retain finite-window budgets precisely to avoid that unpaid exchange.

## 5. A concrete sufficient upper-budget target

For a fixed \(0<\tau<1\), the following condition is sufficient:
\[
 \boxed{\quad
 \sup_{\substack{I\subset\mathbb Z^3\\I\ {\rm finite}}}
 \mathcal Q_{4,R}(t;I)
 \le C_\tau J_3(R)
 \quad\text{for every real }R\ge1,\quad0<t\le\tau .
 \quad}
 \tag{PF18}
\]
A common exhaustion with the same bound only on its lower limits in PF17 would be enough; PF18 is a cleaner stronger target, not a claimed equivalence. If PF18 were proved, the entire original nonlinear response would satisfy
\[
 N_R(t)\le
 \frac{6C_\tau}{(1-\tau)^3}\,
 t^3V_RJ_3(R)
 \qquad(R\ge1,\ 0<t\le\tau).
 \tag{PF19}
\]
This is the missing upper direction CV28. Together with CV's independently reviewed lower bound it would give a two-sided comparison for every fixed strength below one. PF18 remains open; PF19 is a conditional conclusion.

There is a proved lower comparison for the posterior budget itself. In the original finite observation window, the source hypotheses of CV hold. Its fixed-strength lower bound and PF16 give
\[
 \boxed{\quad
 \mathcal Q_{4,R}(t;I)
 \ge\frac{(1-t)^3c(t)}6\,J_{3,I}(R),\qquad
 c(t)=\frac{(1-t)^2}{(1+t)^3+2t^3},
 \quad0<t<1.
 \quad}
 \tag{PF20}
\]
This follows in the stated direction from a lower bound on \(N\) and an upper bound in terms of \(\mathcal Q_4\). It does not reverse into PF18. It shows that the actual averaged mixed-field tensor cannot lose all of its source-normalized square at a fixed strength while the initial finite-window tensor remains positive.

The present reduction replaces an estimate of all measurable posterior directions by one explicitly defined fourth-derivative energy. It does not replace the actual posterior by a cubic, change the source, select SQ, supply a positive \(J_3\) amplitude, or prove a critical scaling exponent. In particular, it does not close the original non-Gaussian conformal-limit problem.

## 6. Reading scope and provenance

Ding, Song and Sun, A New Correlation Inequality for Ising models with external fields, arXiv:2107.09243v3, version dated 2022-03-28, [fixed HTML](https://arxiv.org/html/2107.09243v3), Corollary 1.3, is the external theorem input to PF4. Root freshly read the finite setup, Theorem 1.1, Corollary 1.3, and Remarks 1.2 and 1.4 at rendered HTML lines 48--84. Earlier bounded checks in this turn used the same version. The unrelated regenerated HTML date is not interpreted as a new theorem version. No new full review of the induction proof of Theorem 1.1 is claimed. The extension to continuous spins, the high-temperature mixing corollaries and that theorem's proof ancestors are not premises here.

The same mixed-field covariance and output-curvature mechanism was already adopted in own [posterior-tail-response.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-tail-response.md), PT, and [posterior-cubic-energy.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md), PE. Root freshly read PE lines 145--270 and the relevant PT curvature passage at lines 177--200 in this turn, with the second-Poincare overlap located by a bounded text search. These older main/review pairs were already part of the frozen own-unit baseline; no new complete rereading of all their proofs or reviews is claimed here. The finite curvature-to-Poincare calculation is reconstructed above so that its exact constant and scope can be assessed directly.

The original all-real source/covariance interface is the reviewed FD at immutable batch 22 commit 076dc7125d129100a4a32d8e0ea3400a5c3e0c6c. CV's source adaptation, fixed-window lower bound and two-stage observation passage are used only where explicitly stated. Root fully read CV lines 1--494, then its two final endpoint-scope changes. CV's final body has 34,170 UTF-8 bytes and 494 literal LF characters, SHA-256 eeab68ca48dc7fc9df328d7a7fd1eeb31ff5f7384ebae96510a2219083831feb, Git blob 261f1dcec6eb14f25b8306609990bd82698aecc1. Root is a contributor to CV, so this reading is author-side and is not its independent review.

A fresh report-level read of peer 3.3.4 batch 24 at commit 1df43871dec744a8aa23e7777142eebf5263a7d8 identified its two-source pinned conditional-covariance comparison using the same DSS result. It concerns a different original NS history and no theorem from that report or its unread new main/review is used in PF1--20. The other fresh peer report scopes are recorded in the batch source intake. This is a bounded overlap check, not an exhaustive priority claim for higher-order Poincare inequalities.

No mathematical program, finite enumeration, simulation, test grid or legacy checker was executed for PF1--20. File and content-identity operations do not certify the proof. All statements above remain author-side until the separate nonauthor review binds this exact body.

