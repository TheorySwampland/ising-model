# Critical allocation of the connected edge response

Date: 2026-10-12. Continuation baseline: \(\texttt{aec4f3aa}\). The [entry](../ENTRY.md) was reread in full. This note follows the collective-response question left by [the nonlinear boundary estimate](nonlinear-boundary.md), using an actual zero-field edge-restoration path instead of a conditioned signed-field model.

The finite one-edge identity used below is inherited from the defect unit's [clock response comparison, equations (12)–(18)](../../critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md#deletion-response). The new result is an order-uniform asymptotic statement for the specified diffuse critical source: the connected linear edge-response terms account for \(1-o(1)\) of its entire raw fourth deficit. The quadratic variance-gain terms are uniformly bounded by the old pinned-GHS scale, even if the edges are organized into logarithmic spatial scales.

This identifies the part of the native positive response that must be strengthened. It supplies no positive limiting defect.

## Original source and local restoration

Work in the prescribed infinite-volume critical free state \(\mu\). Let

\[
 M_N=\sum_xw_{N,x}\sigma_x,\qquad
 \operatorname{supp}w_N\subseteq\Lambda_N,\qquad
 0\le w_{N,x}\le a_0,\qquad
 W_N=\sum_xw_{N,x}\ge\kappa N^3.
 \tag{1}
\]

Keep the final critical normalization throughout:

\[
 V_N=\mu(M_N^2),\qquad
 K_N=3V_N^2-\mu(M_N^4)=2\delta_NV_N^2.
 \tag{2}
\]

Let \(E_N\) be every nearest-neighbor edge with at least one endpoint in \(\Lambda_N\), including the crossing edges. Start by deleting all edges in \(E_N\), and then restore them one at a time to their original value \(\beta_c\). Their order may be any deterministic function of \(N\), the source and the deterministic model data.

Each intermediate law is the original critical state reweighted by the bounded local factor

\[
 \exp\left\{-\beta_c
    \sum_{\text{not yet restored }e=uv}\sigma_u\sigma_v\right\},
 \tag{3}
\]

with its own exact partition normalizer. Equivalently it is the corresponding fixed-source free-box limit. Every pair coupling remains nonnegative. No exterior modification is omitted and no random current record determines the order.

At the fully deleted start, the source spins are independent uniform signs and independent of the exterior. Hence

\[
 V_N^{(0)}=\sum_xw_{N,x}^2,\qquad
 K_N^{(0)}=2\sum_xw_{N,x}^4.
 \tag{4}
\]

At the end the law is exactly \(\mu\). Only finitely many couplings are changed at each fixed \(N\).

## Inherited one-edge identity

For one restoration \(e=uv\), take every expectation in its immediately preceding law and write

\[
 \begin{aligned}
 V&=\mathbb EM_N^2,\qquad g_e=\mathbb E(\sigma_u\sigma_v),\\
 A_e&=\operatorname{Cov}(M_N^2,\sigma_u\sigma_v),\\
 C_e&=6VA_e-\operatorname{Cov}(M_N^4,\sigma_u\sigma_v)
      =\partial_{J_e}\bigl[-\kappa_4(M_N)\bigr],\\
 \varepsilon_e&=\frac{\tanh\beta_c}
                         {1+g_e\tanh\beta_c}.
 \end{aligned}
 \tag{5}
\]

Both \(A_e\ge0\) and \(C_e\ge0\). The first is GKS. The second is the fourth-only clock comparison, including a derivative at a currently absent edge. Its finite proof and its separation from any broader higher-cumulant assertion are retained from the cited defect note and [the local magnetic note](local-magnetic-response.md#the-fourth-only-coupling-sign-and-its-source-boundary).

For any observable \(O\), the normalized binary tilt gives

\[
 \mathbb E_{\rm after}O-\mathbb E_{\rm before}O
 =\varepsilon_e\operatorname{Cov}_{\rm before}
                       (O,\sigma_u\sigma_v).
 \tag{6}
\]

Consequently the variance gain \(L_e\) and raw fourth-deficit gain satisfy

\[
 \boxed{\quad
 L_e=\Delta_e V=\varepsilon_e A_e,\qquad
 \Delta_e K=\varepsilon_e C_e+3L_e^2
             \ge3L_e^2.
 \quad}
 \tag{7}
\]

This is the same-source specialization of the inherited identity, not a new coupling theorem. In particular it concerns the raw \(K\), and does not assert monotonicity of \(K/V^2\).

Summing (7) over the actual restoration sequence gives the exact nonnegative allocation

\[
 \boxed{\displaystyle
 K_N=2\sum_xw_{N,x}^4+
          \sum_{e\in E_N}\varepsilon_e C_e+
          3\sum_{e\in E_N}L_e^2,\qquad
 \sum_{e\in E_N}L_e=V_N-V_N^{(0)}.}
 \tag{8}
\]

All quantities indexed by \(e\) retain their current depleted background. Replacing them by derivatives or potentials in the final graph is not part of (8).

## Critical ceiling for the quadratic allocation

The quadratic term in (8) obeys the following bound, with a constant independent of the deterministic restoration order:

\[
 \boxed{\displaystyle
 \sum_{e\in E_N}\left(\frac{L_e}{V_N}\right)^2
       \le C\frac{\chi_N}{N^3}.}
 \tag{9}
\]

Here \(\chi_N=\sum_{x\in\Lambda_N}G(x)\) is the original infinite critical susceptibility, with no new power-law assumption.

To prove it, let \(F^{(e)}_z=\mathbb E_{\rm before}(M_N\sigma_z)\). Expanding the fourth cumulant with two repeated source legs gives

\[
 A_e
 =2F_u^{(e)}F_v^{(e)}
   +\kappa_{4,{\rm before}}(M_N,M_N,\sigma_u,\sigma_v)
 \le2F_u^{(e)}F_v^{(e)}.
 \tag{10}
\]

The last sign is the ordinary Lebowitz fourth-cumulant inequality, contracted with nonnegative source weights. GKS coupling comparison bounds every intermediate two-point function by the original critical \(G\).

Both endpoints of every changed edge lie in \(\Lambda_{N+1}\). Therefore, for either endpoint,

\[
 F_z^{(e)}
 \le a_0\sum_{x\in\Lambda_N}G(z-x)
 \le a_0\chi_{2N+1}\le C\chi_N.
 \tag{11}
\]

The final comparison uses the already adopted sliding infrared estimate at a fixed dilation. Since \(0<\varepsilon_e\le\tanh\beta_c\), equations (7), (10) and (11) imply \(L_e\le C\chi_N^2\) uniformly over all intermediate graphs. The original source variance satisfies \(V_N\asymp N^3\chi_N\). Thus

\[
 \sum_eL_e^2
 \le\left(\max_eL_e\right)\sum_eL_e
 \le C\chi_N^2V_N,
 \tag{12}
\]

which proves (9).

The point of (9) is its direction. The inherited nonnegative quadratic gains give a lower certificate for \(K_N\), but the entire amount that this certificate can recover is itself at most \(C V_N^2\chi_N/N^3\). Changing the deterministic order, or organizing the same changes into spatial batches, cannot evade that ceiling.

## Exhaustion by the collective linear response

Define

\[
 \mathcal C_N=\sum_{e\in E_N}\varepsilon_eC_e,\qquad
 \rho_N=\chi_N/N^3.
 \tag{13}
\]

For every deterministic restoration order,

\[
 \boxed{\displaystyle
 0\le1-\frac{\mathcal C_N}{K_N}
 \le C\frac{\rho_N}{\delta_N}
 \longrightarrow0.}
 \tag{14}
\]

The constant is order-independent. In particular the convergence remains true for an arbitrary sequence of such orders as \(N\to\infty\).

Indeed, (8) gives the exact difference. The initial term is bounded by \(C N^3\), while \(V_N^2\asymp N^6\chi_N^2\). Together with (9),

\[
 0\le
 \frac{K_N-\mathcal C_N}{V_N^2}
 \le C\left[\frac1{N^3\chi_N^2}+\frac{\chi_N}{N^3}\right]
 \le C\rho_N.
 \tag{15}
\]

Divide by \(K_N/V_N^2=2\delta_N\). The [unconditional amplification theorem](current-route.md#unconditional-amplification) states \(\delta_NW_N^2/V_N\to\infty\). Since \(W_N\asymp N^3\) and \(V_N\asymp N^3\chi_N\), it gives \(\rho_N/\delta_N\to0\), completing the proof.

Equation (14) is the new critical conclusion. The raw enhanced fourth deficit is asymptotically carried by the connected four-leg edge derivatives in (5), not by the initial independent-spin deficit or the explicit squared variance gains. This conclusion uses the actual model and its original source normalization, and holds without any critical exponent or Gaussian-limit premise.

Every step may first be performed in finite outer free boxes containing \(\Lambda_N\) and one neighboring shell. The finite identities and their clock signs pass through fixed-\(N\) exhaustion. Since all changed interactions and the source are bounded at this fixed scale, the local reweighting formulas converge with their exact normalizers. Only after this passage is the critical limit \(N\to\infty\) taken.

## Spatial batching and the remaining estimate

Partition a chosen restoration order into deterministic batches \(I_{N,j}\), for example by reversed dyadic separator deletion. Then

\[
 K_N-K_N^{(0)}
 =\sum_j\left[
       \sum_{e\in I_{N,j}}\varepsilon_e C_e
       +3\sum_{e\in I_{N,j}}L_e^2\right],
 \tag{16}
\]

with every term nonnegative. Equations (9) and (14) still apply to the totals. The number or labeling of batches does not turn the quadratic part into a source-scale floor. No claim is made that a fixed fraction of \(\mathcal C_N\) lies in a specified spatial batch.

There is a concrete sufficient next estimate that retains the same native path. Suppose some set of restored edges \(\mathcal G_N\) satisfies fixed \(c,\eta>0\) and

\[
 \sum_{e\in\mathcal G_N}L_e\ge\eta V_N,
 \qquad
 C_e\ge cV_NA_e\quad(e\in\mathcal G_N).
 \tag{17}
\]

Then the exact identity immediately gives

\[
 K_N\ge\sum_{e\in\mathcal G_N}\varepsilon_eC_e
 \ge cV_N\sum_{e\in\mathcal G_N}L_e
 \ge c\eta V_N^2,
 \qquad \delta_N\ge c\eta/2.
 \tag{18}
\]

No estimate (17) has been proved. It requires a connected four-leg response of order \(V_N\) per restored unit of source variance on a nonnegligible portion of the path. Ordinary GKS variance gain, the endpoint magnetization refinement of DSS, and the quadratic deletion term do not supply it. Equation (14) shows why this connected response is the relevant remaining quantity rather than another reorganization of the squared two-leg gains.

The finite coupling identities and signs are inherited and explicitly credited. The new result is the quantitative, order-uniform exhaustion (14), derived from the critical ceiling (9) and the current unit's original-model amplification. The complete diffuse non-Gaussianity and conformal-limit obligations remain open.
