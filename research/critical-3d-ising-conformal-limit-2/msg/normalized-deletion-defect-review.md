# Review of normalized deletion defect

Date: 2026-10-07. Reviewer: Lacia. **Verdict: pass.** Lacia read the complete [normalized-defect proof](normalized-deletion-defect.md), equations (1)–(20), the accepted [annealed contraction](annealed-defect-deletion.md) and its [review](annealed-defect-deletion-review.md), and the relevant [two-source proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md) and [adoption audit](deletion-frontier-review.md). The scalar bound, actual-history estimate, stopped mixed-source extension, and fixed-source critical passage were reconstructed independently. One additional agent independently checked the scalar optimization, its equality cases, and the stopping argument. No substantive correction is needed.

## Actual law and scalar bound

The deletion law remains the complete positive-support component of one sourced current and one vacuum current, sampled with the actual current domain's original surviving source. For a separate nonnegative observing source, its variance decreases by ordinary GKS. The accepted annealed theorem gives
\[
E[v^2q]=\frac{E D_h(H\setminus K)}{2V_h(H)^2}\le d,
\]
while the reviewed two-source identity gives
\[
E(1-v)=\varepsilon_{w,h}\le\sqrt{q_w(H)d}.
\]
Both original source variances are retained in the latter normalization. Neither input is deterministic-domain fourth-defect monotonicity.

The range \(0\le q\le1\) follows from the fourth-cumulant sign and \(EM^4\ge(EM^2)^2\). For \(Q=Eq\),
\[
Q=E[(1-v)q]+E[vq]
\le e+\sqrt{E[v^2q]Eq}
\le e+\sqrt{dQ}.
\]
Solving in \(\sqrt Q\) gives exactly
\[
Q\le\min\left\{1,\frac{d+2e+\sqrt{d^2+4de}}2\right\}.
\]
This expression is increasing in both budgets. Substitution of the exact mixed loss, and then its two-source bound, proves (6). With \(d=e=\delta\), it yields the factor \((3+\sqrt5)/2\) in (7).

The two-atom equality construction is correct when \(d,e>0\) and \(p=\Omega(d,e)\le1\): the defining quadratic gives \(p-\sqrt{dp}=e\), so its loss and defect budgets are both attained. The construction establishes scalar sharpness only; the manuscript correctly makes no assertion that it is an actual Ising deletion law. The extinction convention is also respected. If \(d=0\), then \(v^2q=0\) almost surely, and \(q=0\) on \(v=0\) forces \(q=0\) everywhere. If \(e=0\), then \(v=1\) almost surely.

## Entire deletion history

Conditionally on the full actual history, annealed contraction makes
\[
y_j=\frac{D_w(A_j)}{2V_w(H)^2}=v_j^2q_j
\]
a nonnegative supermartingale. Its original denominator is fixed, and \(0\le y_j\le1\). At source extinction, both \(y_j\) and \(q_j\) are zero and the process is absorbing. The accepted budget \(E(1-v_m^2)\le2m\delta\) and the pointwise inequality
\[
q_j\le y_j+1-v_j^2
\]
give \(Eq_m\le(2m+1)\delta\), without iterating the larger one-step factor.

Since \(v_j\) decreases along each history,
\[
\max_{j\le m}q_j\le\max_{j\le m}y_j+1-v_m^2.
\]
The finite-horizon maximal inequality gives \(P(\max y_j>t)\le\min\{1,\delta/t\}\). Integrating on \([0,1]\) gives \(E\max y_j\le\delta[1+\log(1/\delta)]\), exactly (12). Also \(E\max y_j\le\sum_{j=0}^m Ey_j\le(m+1)\delta\). Combining these bounds gives the stated factor \(H_m(\delta)=\delta[1+\min\{m,\log(1/\delta)\}]\). Its value at zero is zero, by the supermartingale and variance-loss bounds. Equation (13), including its cap at one, follows. Thus \(\delta_N\to0\) and \(m_N\delta_N\to0\) force the largest normalized defect throughout the same-source history to vanish in mean and probability.

## Mixed observing source

The arbitrary-observing-source annealed theorem applies conditionally on every realized finite remainder with its original restricted \(w,h\). It makes both \(y_{w,j}\) and \(y_{h,j}\) nonnegative supermartingales. If the deletion source becomes extinct, the remainder stays unchanged; the surviving observing source is not incorrectly assigned zero defect.

On \(j<\tau_a\), the pre-deletion variance ratio satisfies \(v_{w,j}\ge1-a>0\). The exact mixed response and its fourth-cumulant bound therefore give
\[
E\!\left[\frac{\Delta_{h,j}}{V_{h,0}}\mid\mathcal F_j\right]
\le\frac{\sqrt{y_{w,j}y_{h,j}}}{v_{w,j}}.
\]
There is no denominator involving the current observing variance. When \(h\) is extinct, its increment and contraction are both zero, so the same statement remains valid. The event \(j<\tau_a\) is measurable before the next deletion; multiplying by its indicator leaves the conditional actual \(Q_{w,A_j}\) law intact. Cauchy–Schwarz then gives
\[
E\!\left[1_{\{j<\tau_a\}}\frac{\Delta_{h,j}}{V_{h,0}}\right]
\le\frac{\sqrt{Ey_{w,j}\,Ey_{h,j}}}{1-a}
\le\frac{\sqrt{\delta_w\delta_h}}{1-a}.
\]

The stopped sum includes the crossing deletion at \(j=\tau_a-1\), using its valid pre-step denominator. It equals \(1-v_{h,m\wedge\tau_a}\); the remaining normalized observing loss is at most \(1_{\{\tau_a\le m\}}\). Monotonicity of \(v_{w,j}\) and the accepted squared-variance budget imply
\[
P(\tau_a\le m)\le\frac{E(1-v_{w,m}^2)}{2a-a^2}
\le\frac{2m\delta_w}{2a-a^2}.
\]
This proves (18), with no missing crossing term. Extinction of \(w\) is itself a threshold crossing and causes no later deletion.

Finally,
\[
\max_{j\le m}q_{h,j}
\le\max_{j\le m}y_{h,j}+1-v_{h,m}^2
\le\max_{j\le m}y_{h,j}+2(1-v_{h,m}).
\]
The preceding maximal bound and (18) give exactly the factors two and four in (19). If \(\delta_h=0\), contraction and the observing-source extinction convention give the stronger exact conclusion \(q_{h,j}=0\) throughout the history.

For a fixed \(a\in(0,1)\), the stated sufficient regime retains all three conditions in (20): \(\delta_{h,N}\to0\), \(m_N\delta_{w,N}\to0\), and \(m_N\sqrt{\delta_{w,N}\delta_{h,N}}\to0\). The comparison \(\delta_{h,N}\le C\delta_{w,N}\) reduces them to the original same-source horizon when \(\delta_{w,N}\to0\). The manuscript correctly retains the third condition for unrelated defect rates.

## Critical passage and scope

The order of limits is correct: first fix both sources, their scale, the finite deletion count, and the stopping parameter \(a\), apply the theorem in actual critical free outer boxes, and exhaust those boxes. Only afterward may the source scale and deletion horizon grow. The original second and fourth moments converge, so the continuous right sides in (6), (7), (10), (13), and (18)–(19) converge. This directly proves the stated finite-box limsup bounds. For a fixed absolutely summable source, deterministic source tails give the same original moment convergence.

Subsequential joint conditional moment vectors lie in a compact set, since the total source mass bounds every conditional spin moment. On the closed feasible cone \(0\le D\le2V^2\), the function \(D/(2V^2)\), assigned zero at \(V=0\), is lower semicontinuous: it is continuous at positive variance and nonnegative at the cone vertex. A finite maximum remains lower semicontinuous. Portmanteau therefore gives an upper bound on each limiting expected normalized defect or maximum from the corresponding finite-box bound. Vanishing remaining variance creates no reversed inequality. This argument requires neither convergence of complete component histories nor uniqueness of an infinite random-domain Gibbs law.

The result controls the changing variance denominator in the original deletion experiment. It proves no positive critical defect, positive cumulative covariance loss, Gaussian exclusion, or conformal conclusion. A zero value assigned at extinction is not a variance-one Gaussian field. The audit is analytic; no simulation or numerical fit is used.
