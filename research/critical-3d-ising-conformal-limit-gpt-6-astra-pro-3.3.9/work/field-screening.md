# Field screening and the small even-ghost action

Date: 2026-10-09 (Asia/Shanghai). Unit: Ising 3.3.9. Author branch: `magnetic_source`.
Repository baseline: `74cbd4b46942c393345d1d760e64bcfbc5b38af8`.

## Result

The finite real-field screening argument of Ott has a direct nonnegative, inhomogeneous-field form. Its local suppression cost is

\[
 a(g,S)=\sum_{z\in S}\log\cosh g_z.
\]

For the original smooth positive probe in a fixed normalized magnetic field, the **total** available cost obeys

\[
 a(g_N,\mathbb Z^3)
 \leq \frac{t^2\sum_z w_{N,z}^2}{2V_N}
 =O_f(\chi_N^{-1})\longrightarrow0.
 \tag{F1}
\]

Consequently, replacing a whole marked current component by a path is not the only loss in this particular argument: even the full component cannot yield a fixed suppression factor if only these independent even ghost-edge insertions are retained. A further source-current ghost-connection probability remains available in the exact representation; this note does not bound it away from zero.

The note also records the local magnetization factor retained by the Ding–Song–Sun proof for arbitrary signed conditional fields. After averaging over the exterior, it produces a lower bound on the exterior prediction variance, rather than the upper bound needed to discard that variance. These are a usable finite comparison and a precise failure record, not a positive continuum fourth amplitude.

## Finite setting

Let \(G=(V,E)\) be a finite graph with finite nonnegative Ising couplings \(J_e\). All magnetic coordinates are dimensionless coefficients in the Gibbs exponential. For \(g\in[0,\infty)^V\), let

\[
 G_g(x,y)=\langle\sigma_x\sigma_y\rangle_g,
 \qquad C_g(x,y)=\operatorname{Cov}_g(\sigma_x,\sigma_y).
\]

Add a ghost vertex \(\mathfrak g\), with coupling \(g_z\) on \(z\mathfrak g\). Zero couplings are omitted. Write \(\mathbb P_g^A\) for the ordinary integer-current law on this augmented graph, with source set \(A\). The ghost is included when applying the even-source constraint. The statements below use distinct physical marks \(x,y\), and ratios only when \(G_g(x,y)>0\). A zero denominator has zero weighted contribution and can be handled before division.

The external source is Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2), Theorem 1.2, Lemma 3.2 and Appendix A.1. The cited definitions, switching formula, Lemma 3.2 proof and insertion lemma were read. Ott's untruncated prefactor is at the **same positive field**. No replacement of \(G_g\) by \(G_0\) inside its multiplicative estimate is adopted here. The displayed extension and normalization calculation below are supplied explicitly.

## Even insertion

For every physical vertex set \(S\subseteq V\) and every feasible current source set \(A\),

\[
 \mathbb P_g^A(n_{z\mathfrak g}=0\ \forall z\in S)
 \leq \prod_{z\in S}\operatorname{sech}g_z
 =e^{-a(g,S)}.
 \tag{F2}
\]

To check this directly, fix all current coordinates outside the selected ghost edges. If all selected coordinates are zero and the source condition is satisfied, adding any even nonnegative integer \(2k_z\) on each selected edge preserves every source parity, including at the ghost. The resulting families associated with distinct original configurations are disjoint. Their total weight is the original weight multiplied by

\[
 \prod_{z\in S}\sum_{k_z\geq0}\frac{g_z^{2k_z}}{(2k_z)!}
 =\prod_{z\in S}\cosh g_z.
\]

These families form a subset of all currents with sources \(A\). Summing proves (F2). When \(g_z=0\), that factor is one and the edge is deterministically absent.

Take independent currents \(n\sim\mathbb P_g^{\{x,y\}}\) and \(m\sim\mathbb P_g^\varnothing\). The ordinary switching identity gives

\[
 \frac{C_g(x,y)}{G_g(x,y)}
 =\mathbb P_g^{\{x,y\},\varnothing}
     (x\not\leftrightarrow\mathfrak g\text{ in }n+m).
 \tag{F3}
\]

Let \(T_x(n)\) be the complete component of \(x\) in the first current. When \(\mathfrak g\notin T_x(n)\), source parity forces \(y\in T_x(n)\), and \(T_x(n)\) is a connected physical vertex set. On the event in (F3), the vacuum current has no positive ghost edge from any vertex of \(T_x(n)\). Conditioning only on the first current and applying (F2) to the independent vacuum therefore gives

\[
 \boxed{
 \frac{C_g(x,y)}{G_g(x,y)}
 \leq
 \mathbb E_g^{\{x,y\}}
 \left[\mathbf1_{\{\mathfrak g\notin T_x(n)\}}
 e^{-a(g,T_x(n))}\right].
 }
 \tag{F4}
\]

The source law and the ghost-avoidance indicator in (F4) both depend on the actual field \(g\). Neither is replaced by its zero-field law.

For connected \(x,y\) in the physical graph, define

\[
 \tau_g(x,y)=\min_{\gamma:x\to y\text{ in }G}
                   \sum_{z\in\gamma}\log\cosh g_z,
 \tag{F5}
\]

where the minimum can be restricted to simple vertex paths. Every set appearing on the right side of (F4) contains such a path, so

\[
 \boxed{C_g(x,y)\leq G_g(x,y)e^{-\tau_g(x,y)}.}
 \tag{F6}
\]

If the physical marks lie in different components, their spins are independent under the deterministic field and \(C_g(x,y)=0\); use \(\tau_g=\infty\) in that case. If all \(g_z\geq h>0\), then (F6) in particular yields

\[
 C_g(x,y)\leq G_g(x,y)\cosh(h)^{-d_G(x,y)}
 \leq\cosh(h)^{-d_G(x,y)}.
 \tag{F7}
\]

Discarding a possible extra endpoint only weakens this estimate. There is no geometric or high-dimensional hypothesis in (F2)–(F7).

## Localized critical field

Return to the exact critical nearest-neighbor free infinite state. Fix a nonzero \(f\geq0\) in \(C_c^\infty(\mathbb R^3)\), put \(w_{N,z}=f(z/N)\), and define

\[
 M_N=\sum_z w_{N,z}\sigma_z,
 \qquad V_N=\mathbb E M_N^2,
 \qquad g_{N,z}=t w_{N,z}/\sqrt{V_N}
 \quad(t>0\text{ fixed}).
\]

The actual variance comparison \(V_N\asymp_f N^3\chi_N\) and \(\chi_N\to\infty\), used in [magnetic-scale.md](magnetic-scale.md), imply

\[
 \epsilon_N:=\frac{\sum_z w_{N,z}^2}{V_N}
 \leq\frac{C_f}{\chi_N}\longrightarrow0.
 \tag{F8}
\]

Only a Riemann-sum upper bound \(\sum_z w_{N,z}^2\leq C_fN^3\) is needed in addition. No critical exponent, pure-power normalization or existence of a limiting field is assumed.

The elementary inequality \(\log\cosh s\leq s^2/2\) follows by integrating \(\tanh s\leq s\) for \(s\geq0\). Thus, uniformly over **every** physical set \(S\), including a complete random component in an arbitrarily large enclosing graph,

\[
 0\leq a(g_N,S)\leq \frac{t^2}{2}\epsilon_N,
 \qquad
 e^{-t^2\epsilon_N/2}\leq e^{-a(g_N,S)}\leq1.
 \tag{F9}
\]

This proves (F1). In particular, the best suppression obtainable solely from the factor in (F2), after discarding the indicator in (F4), tends to one. Retaining a larger component, or using a better path within it, does not change this conclusion: all nonzero field coordinates have already been paid for in (F9).

There is no upper bound on the actual response deficit in this conclusion. The first-current probability

\[
 \mathbb P_{g_N}^{\{x,y\}}
       (\mathfrak g\in T_x(n))
 \tag{F10}
\]

can still create suppression in (F4), and further alternating connections between the two currents can make (F3) smaller than (F4). Estimating those effects with the original source-pair weighting is a distinct, unpaid problem. The failure established here is restricted to the independent even-insertion factor, whose total action is too small.

All finite inequalities can first be applied in genuine outer free boxes with \(N,t\) fixed. Spin moments under the finite-support tilt converge to those under \(e^{tM_N/\sqrt{V_N}}\mu/\mathbb E e^{tM_N/\sqrt{V_N}}\). Bound (F9) is uniform in that outer volume. No infinite current construction is needed for this normalization obstruction.

## Uniform-field boundary estimate

A usable but weaker-scale consequence is available for the ordinary plus box \(\Lambda_R\). Let

\[
 k_z=\beta_c\#\{y\notin\Lambda_R:y\sim z\},
 \qquad
 u_R^\pm(h)=\langle\sigma_0\rangle^{\pm}_{\Lambda_R,\beta_c,h},
 \quad
 u_R^{\mathrm f}(h)=\langle\sigma_0\rangle^{\mathrm f}_{\Lambda_R,\beta_c,h}.
\]

The plus condition is the finite field vector \(k\). Differentiating the interpolation \(h+sk\) and using (F7), for \(R\geq1\), gives

\[
 \begin{aligned}
 u_R^+(h)-u_R^{\mathrm f}(h)
 &=\int_0^1\sum_z k_z C_{h+sk}(0,z)\,ds\\
 &\leq\beta_c|\partial_e\Lambda_R|\cosh(h)^{-R}.
 \end{aligned}
 \tag{F11}
\]

Monotonicity in the uniform positive field and in the finite free graph then gives the original-boundary comparison

\[
 \boxed{
 b_R\leq m_c(h)
       +\beta_c|\partial_e\Lambda_R|\cosh(h)^{-R},\qquad h>0.
 }
 \tag{F12}
\]

Here \(m_c(h)\) is the thermodynamic magnetization in a **homogeneous** field \(h\); it is taken at fixed \(h\) before any subsequent choice \(h=h_R\). This result is valid in dimension three. For example, \(h_R=(\log R)/\sqrt R\) makes the error decay faster than any power, because \(\log\cosh h_R\asymp h_R^2\). The same boundary-field interpolation appears in [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), §3.2.1; no novelty of this interpolation is claimed.

For the scale needed by the original positive probe, \(h_N=t\|f\|_\infty/\sqrt{V_N}\) and \(R\asymp N\), the exponent in (F11) is instead

\[
 R\log\cosh h_N=O_f(N/V_N)
               =O_f((N^2\chi_N)^{-1})\longrightarrow0.
 \tag{F13}
\]

Thus (F12) does not supply the required same-scale comparison \(b_{\lambda N}^2\lesssim\chi_N/N^3\). A power-law upper equation of state in dimension three would give some boundary decay through (F12), but neither the upper equation of state nor the matching amplitude is proved here.

## Signed conditional field

Let now \(r\in\mathbb R^V\) have arbitrary signs, and put \(m_z(r)=\langle\sigma_z\rangle_r\). The Ding–Song–Sun theorem, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Theorem 1.1, applies to this background. Its §3 alternative proof of Corollary 1.3 retains

\[
 \boxed{
 0\leq C_r(x,y)
 \leq\bigl(1-m_y(r)^2\bigr)G_0(x,y),
 }
 \tag{F14}
\]

and the same bound with \(x,y\) exchanged. Indeed, with
\(\Delta_{x|y}(r)=\langle\sigma_x\mid\sigma_y=1\rangle_r-
\langle\sigma_x\mid\sigma_y=-1\rangle_r\), binary conditioning gives

\[
 C_r(x,y)=\frac{1-m_y(r)^2}{2}\Delta_{x|y}(r).
\]

DSS with only the increment at \(y\) sent to infinity yields
\(0\leq\Delta_{x|y}(r)\leq2G_0(x,y)\). The diagonal case of (F14) is equality. The theorem's induction proof, the corollary proof, and Appendix A's failure of monotonicity along general signed-field rays were read. No monotonicity along such rays is assumed.

For finite \(w\geq0\), write \(F_y=(G_0w)_y\) and \(V_0=w^TG_0w\). Multiplication by nonnegative weights gives

\[
 \operatorname{Var}_r(M)
 \leq V_0-\sum_y w_yF_y m_y(r)^2.
 \tag{F15}
\]

This is a positive-source contraction, not a positive-semidefinite matrix comparison for arbitrary signed weights. Its nonnegative-field specialization overlaps the known pinned-GHS mechanism; see the fully read [unit 3.3.1 note](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md), Git blob `1f87808f431124106d803016a70bf63693fd09af`. No general-new-inequality claim is made.

Suppose an original outer Ising measure \(\mu\) is conditioned on the exterior of a finite region \(A\) containing the support of \(w\). Let \(\mathcal F_{A^c}\) be that exterior sigma algebra, \(T=\mathbb E_\mu[M\mid\mathcal F_{A^c}]\), and \(m_y(\eta)\) the conditional local means. Conditional fields on \(A\) may have mixed signs, so (F15) applies with the **free zero-field covariance on \(A\)**, denoted \(G_A^0\). The law of total variance gives

\[
 \boxed{
 \operatorname{Var}_\mu(T)
 \geq\operatorname{Var}_\mu(M)-w^TG_A^0w
      +\sum_yw_y(G_A^0w)_y\,\mathbb E_\mu m_y(\eta)^2.
 }
 \tag{F16}
\]

The inequality points in the lower direction for the exterior prediction. Averaging conditional covariance domination and dropping \(\operatorname{Var}_\mu(T)\) would therefore be invalid. Controlling this nonnegative mixture term remains necessary for a boundary-averaged route. Formula (F16) is valid before any outer-volume limit; for finite-range interactions the conditional means depend only on the finite attachment boundary, so the displayed quantities also pass through free exhaustion with \(A,w\) fixed.

## Continuation

The two concrete tasks left by this screening audit are to control (F10), or the additional alternating ghost connections in (F3), under the original field and marked-pair normalization; and to bound the exterior prediction term in (F16) from above at the required scale. Repeating the even-insertion estimate, or averaging only its conditional covariance part, cannot supply either input. No new numerical test is required for (F9) or the variance decomposition; the formulas are exact finite identities and elementary inequalities. The root's complete independent review, including the primary switching source and the restricted scope of (F9), is recorded in [review-batch-02.md](../msg/review-batch-02.md).
