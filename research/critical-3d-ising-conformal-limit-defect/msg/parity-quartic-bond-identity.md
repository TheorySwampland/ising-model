# Exact quartic identity for the parity bond excess

Research date: 2026-10-08. Baseline: `cb3110c`. The original four-source observable gives an exact refinement of the [bond comparison](../work/parity-response-control.md#parity-moment-and-bond-comparison). Its parity excess equals the complete physical response times \(G_e^3\), plus a nonnegative product of ordinary pair-energy covariances. This improves the comparison constant and identifies the extra positive term. The lower response bound extracted from that term is already contained in [Clock response and deletion comparison, equation (14)](../work/clock-response-comparison.md#deletion-response); it is credited here, not asserted as a new lower estimate.

## Original normalization

Retain the four prescribed nonnegative profiles and all independent source sums. Let \(A_{i,R}=\sum_x w_{i,R}(x)>0\), \(A_R=\prod_i A_{i,R}\), and \(S_i=M_{i,R}/A_{i,R}\). With independent Ising replicas \(\sigma,\tau\), the original normalized clock source is

\[
F_R(\sigma,\tau)
=-\frac14\left[\prod_{i=1}^4 S_i(\sigma)+\prod_{i=1}^4 S_i(\tau)\right]
+\frac14\sum_{\substack{I\subset\{1,2,3,4\}\\|I|=2}}
\prod_{i\in I}S_i(\sigma)\prod_{j\notin I}S_j(\tau).
\tag{1}
\]

Indeed, \(e^{i\theta_x}=e^{i\pi/4}(\sigma_x-i\tau_x)/\sqrt2\); expanding the real part of the product of the four independently smeared factors gives (1). Its mean is \(\bar c_R=D_R/(2A_R)>0\), with the original \(D_R=-\operatorname{cum}(M_{1,R},M_{2,R},M_{3,R},M_{4,R})\).

For an edge \(e=uv\), put \(E_e(\sigma)=\sigma_u\sigma_v\), \(G_e=\langle E_e\rangle\), and

\[
\begin{gathered}
A_{ij,e}=\operatorname{Cov}(S_iS_j,E_e)\ge0,
\qquad \widetilde B_e=\sum_{\{ij\}\mid\{kl\}}A_{ij,e}A_{kl,e},\\
g_e(\theta)=\frac{E_e(\sigma)+E_e(\tau)}2,
\qquad h_e(\theta)=E_e(\sigma)E_e(\tau),\\
C_e=\operatorname{Cov}_{\rm clk}(F_R,g_e),\qquad
Q_e=\operatorname{Cov}_{\rm clk}(F_R,h_e).
\end{gathered}
\tag{2}
\]

The pairing sum has three terms. GKS and the original nonnegative weights give the displayed positivity of \(A_{ij,e}\).

## Exact positive remainder

Independence of the two Ising replicas and their common mean \(G_e\) give

\[
Q_e-2G_eC_e
=\mathbb E\left[F_R(\sigma,\tau)
(E_e(\sigma)-G_e)(E_e(\tau)-G_e)\right]
=\frac12\widetilde B_e\ge0.
\tag{3}
\]

To obtain the last equality, the two single-replica terms of (1) vanish because the centered factor in the other replica has mean zero. Each mixed term factors into \(A_{ij,e}A_{kl,e}/4\). The six subsets in (1) count each unordered pairing twice.

Let \(\Delta_e=\mathbb E_{\mu_{R,J}}p_up_v-G_e^4\) be the excess under the original positive source parity law. The existing exact identities \(\Delta_e=G_e^2Q_e/\bar c_R\) and \(\partial_{J_e}\log D_R=2C_e/\bar c_R\) now give

\[
\boxed{
\Delta_e
=G_e^3\partial_{J_e}\log D_R
+\frac{G_e^2\widetilde B_e}{2\bar c_R}
=G_e^3\partial_{J_e}\log D_R
+\frac{G_e^2 B_e}{D_R},}
\tag{4}
\]

where \(B_e=\sum_{\{ij\}\mid\{kl\}}\operatorname{Cov}(M_iM_j,E_e)\operatorname{Cov}(M_kM_l,E_e)=A_R\widetilde B_e\) is exactly the product term in the earlier deletion comparison. There is no change of source normalization in the second equality.

Consequently, whenever \(J_e>0\),

\[
\boxed{
\tanh(2J_e)\frac{\Delta_e}{G_e^2}
\le\partial_{J_e}\log D_R
\le\frac{\Delta_e}{G_e^3}.}
\tag{5}
\]

The lower inequality is the already proved doubled-character Gram comparison. The new upper inequality follows directly from (4) and needs no deleted-edge finite-energy constant. Wherever \(D_R>0\), it holds in every finite ferromagnetic graph and in the fixed-scale critical exhaustion with the original nonnegative source weights. Along the prescribed physical weakening, \(G_e\ge\tanh(\beta_c/2)>0\) on \(W_R\), so it is uniform there as well.

## Relation to the existing product lower bound

Combining (3) with \(Q_e\le2\coth(2J_e)C_e\) gives

\[
\partial_{J_e}D_R
\ge\frac{B_e}{\coth(2J_e)-G_e}
=\frac{\tanh(2J_e)}{1-G_e\tanh(2J_e)}B_e.
\tag{6}
\]

This is precisely the previously proved bound \(D_eQ_J\ge R_eB_e\) in the cited deletion comparison, with its notation \(Q_J=D_R\). Equation (4) adds its exact interpretation inside the positive parity law. In particular, it must not be counted as a new polynomial response floor.

The [source-pair parity floor](parity-source-pair-floor.md) gives a new polynomial excess at distant original source sites. Equations (4)--(6) concern a physical nearest-neighbor edge. Transferring that far excess to the original source-excluding collar remains a separate problem. Neither the positive remainder in (4) nor its determinant lower certificate supplies that transfer without an additional estimate.

## Status

This note records exact finite algebra and its fixed-scale passage. The complete proof passed [independent review](parity-source-transport-review.md#quartic-bond-identity) and is retained in the [canonical quartic section](../work/parity-spatial-response.md#quartic-identity), with tags Q1–Q6. The source profiles, thermal window, and staircase remain unchanged; the older product lower bound retains its original attribution.
