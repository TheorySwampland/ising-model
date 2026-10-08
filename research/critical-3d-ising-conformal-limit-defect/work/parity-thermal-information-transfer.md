# Thermal information retained by the full parity observation

Research date: 2026-10-08. The higher-replica moment theorem controls the information discarded by observing the site parity of four independent Ising copies under a finite spatial coupling change. This extends the matching-law Fisher bound to both directed relative entropies and gives a single baseline reconstruction kernel. For sufficiently weak changes of order \(R^{-2}\) on \(O(R^3)\) edges, the reconstruction error tends to zero uniformly along the whole interpolation.

The observation here is the complete site-parity field. It is not the Gaussian scaling limit of that field, and it is not a source-conditioned law. The original prescribed thermal staircase need not satisfy the small endpoint-kernel condition below.

## Actual finite perturbation

Let \(d\) be a finitely supported real edge field, and consider the actual canonical ferromagnetic cubic laws with couplings

\[
J_u=J_0+ud,\qquad 0\le u\le1,\qquad
0\le J_{u,e}\le\beta_c.
\tag{1}
\]

Assume \(J_{u,e}\ge J_->0\) on the support of \(d\), uniformly in \(u\), and put \(m_-=\tanh J_-\). Denote the single-copy law by \(\mu_u\), the four-copy law by \(\mathbb V_u=\mu_u^{\otimes4}\), and its complete site-parity marginal by \(\pi_u\). The parity map is \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), and \(p_e=p_{e_-}p_{e_+}\). Define

\[
B=\sum_ed_e\sum_{j=1}^4Y_e^{(j)},\qquad
T_u=B-\mathbb V_u B,\qquad
U_u(p)=\operatorname{Var}_{\mathbb V_u}(B\mid p),
\quad Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}.
\tag{2}
\]

Every score here is a finite bounded sum. The established canonical finite-tilt identity gives

\[
\frac{d\mathbb V_t}{d\mathbb V_u}
=\frac{e^{(t-u)T_u}}{\mathbb V_u e^{(t-u)T_u}}.
\tag{3}
\]

It follows either by multiplying the four single-copy identities or by their bounded local tilts and uniqueness. Thus all these full and observed laws are mutually absolutely continuous; no infinite perturbation density has been presumed.

Use the critical labelled-endpoint matrix for \(|d|\), as in [spatial score concentration](spatial-score-concentration.md#endpoint-kernel):

\[
P(d)_{e\alpha,f\gamma}
=\sqrt{|d_ed_f|}\,G_c(x_e^\alpha,x_f^\gamma),\qquad
H^2=\operatorname{Tr}P(d)^2,\qquad r=\|P(d)\|_{\rm op}.
\tag{4}
\]

Shared physical endpoints retain their separate labels. The established spatial estimate is \(H,r\le C_{\rm sc}\|d\|_{3/2}\), uniformly in support and in the background (1).

## Conditional-variance moment

Write \(m_e(u)=\mu_uY_e\). The explicit parity statistic and higher-replica remainder satisfy

\[
Z_u=\sum_e\frac{d_e}{m_e(u)^3}\bigl(p_e-m_e(u)^4\bigr),
\qquad Z_u=T_u+H_{d/m(u)^3}.
\tag{5}
\]

This is the exact identity of [the local-score theorem](parity-local-score.md#local-parity-score-and-information-loss). Since \(Z_u\) is parity-measurable,

\[
U_u=\operatorname{Var}_{\mathbb V_u}(H_{d/m(u)^3}\mid p)
\le\mathbb E_{\mathbb V_u}\bigl[H_{d/m(u)^3}^2\mid p\bigr].
\tag{6}
\]

Let \(C_0=1152\sqrt{\mathcal B}\), with \(\mathcal B\) defined in [the higher-replica moment theorem](../msg/replica-remainder-moment.md#actual-field-and-theorem). That theorem states \(\|H_a\|_q\le C_0q^2\|a\|_2\) for every real \(q\ge2\). Conditional Jensen, (6), and \(m_e(u)\ge m_-\) consequently give, for every real \(p\ge1\),

\[
\boxed{
\|U_u\|_{L^p(\pi_u)}
\le \|H_{d/m(u)^3}\|_{L^{2p}(\mathbb V_u)}^2
\le C_U p^4\|d\|_2^2,
\qquad C_U=16C_0^2m_-^{-6}.}
\tag{7}
\]

The law in (7) matches the conditional variance's parameter. A pointwise upper bound of this order is not asserted.

## Transport between observed laws

The summed four-copy version of the spatial score bound gives

\[
\psi_u(\lambda):=\log\mathbb V_u e^{\lambda T_u}
\le\frac{H^2\lambda^2}{1-|\lambda|r},
\qquad |\lambda|r<1.
\tag{8}
\]

Jensen also gives \(\psi_u(\lambda)\ge0\). The observed density is the conditional expectation under \(\mathbb V_u\) of (3). For \(\alpha>1\) and \(\alpha|t-u|r<1\), conditional Jensen therefore proves

\[
\begin{aligned}
\left\|\frac{d\pi_t}{d\pi_u}\right\|_{L^\alpha(\pi_u)}
&\le \left\|\frac{d\mathbb V_t}{d\mathbb V_u}\right\|_{L^\alpha(\mathbb V_u)}\\
&=\exp\left[\frac{\psi_u(\alpha(t-u))}{\alpha}-\psi_u(t-u)\right]\\
&\le\exp\left[\frac{\alpha(t-u)^2H^2}{1-\alpha|t-u|r}\right].
\end{aligned}
\tag{9}
\]

For \(0\le s<t\le1\), set \(\ell=t-s\), assume \(\alpha\ell r<1\), and write

\[
p=\frac{\alpha}{\alpha-1},\qquad
\mathcal L_\alpha(\ell)
=\exp\left[\frac{\alpha\ell^2H^2}{1-\alpha\ell r}\right].
\tag{10}
\]

For every \(u\in[s,t]\), Hölder applied to (7) and (9) gives both

\[
\boxed{
\mathbb E_{\pi_t}U_u, \mathbb E_{\pi_s}U_u
\le C_Up^4\mathcal L_\alpha(\ell)\|d\|_2^2.}
\tag{11}
\]

The bound is symmetric in the two endpoint parameters, even though their directed entropies need not agree. It uses a higher moment and an actual density estimate, rather than identifying two different matching laws.

## Exact entropy gap

Choose a regular conditional kernel \(K_s(d\sigma\mid p)\) of \(\mathbb V_s\) given the complete parity field. The spin and parity configuration spaces are countable products of finite spaces, so such kernels exist. Their mutual absolute continuity permits the common versions

\[
K_u(d\sigma\mid p)
=e^{(u-s)B-A_p(u)}K_s(d\sigma\mid p),\qquad
A_p(u)=\log\mathbb E_{K_s(\cdot\mid p)}e^{(u-s)B}.
\tag{12}
\]

The formula defines a common kernel for every parameter outside one \(\pi_s\)-null set. Boundedness of \(B\) gives parameter differentiability and \(A_p''(u)=U_u(p)\). Ordinary one-dimensional integration then yields

\[
\begin{aligned}
D(K_t(\cdot\mid p)\Vert K_s(\cdot\mid p))
&=\int_s^t(u-s)U_u(p)\,du,\\
D(K_s(\cdot\mid p)\Vert K_t(\cdot\mid p))
&=\int_s^t(t-u)U_u(p)\,du.
\end{aligned}
\tag{13}
\]

Define the two data-processing gaps

\[
\begin{aligned}
\mathcal G(t,s)&=D(\mathbb V_t\Vert\mathbb V_s)-D(\pi_t\Vert\pi_s),\\
\mathcal G(s,t)&=D(\mathbb V_s\Vert\mathbb V_t)-D(\pi_s\Vert\pi_t).
\end{aligned}
\tag{14}
\]

The relative-entropy chain rule and (13) give the exact identities

\[
\boxed{
\begin{aligned}
\mathcal G(t,s)&=\int_s^t(u-s)\,\mathbb E_{\pi_t}U_u\,du,\\
\mathcal G(s,t)&=\int_s^t(t-u)\,\mathbb E_{\pi_s}U_u\,du.
\end{aligned}}
\tag{15}
\]

In particular, (11) proves

\[
\boxed{
0\le\mathcal G(t,s),\mathcal G(s,t)
\le\frac{C_U}{2}\,p^4\ell^2\mathcal L_\alpha(\ell)\|d\|_2^2.}
\tag{16}
\]

The complete entropies in (14) equal four times the corresponding single-copy entropy. Equation (16) controls their difference from the observed entropies in absolute terms. It does not require or prove a positive lower bound on either entropy.

## One reconstruction kernel

Keep \(K_0\) fixed and reconstruct the four-spin field from any observed \(p\sim\pi_t\) by this baseline kernel. The resulting law is

\[
\widetilde{\mathbb V}_t(d\sigma)
=\int\pi_t(dp)K_0(d\sigma\mid p).
\]

Since \(K_0\) is supported on configurations with the specified parity, both \(\mathbb V_t\) and \(\widetilde{\mathbb V}_t\) have marginal \(\pi_t\). The chain rule gives the exact reconstruction identity

\[
D(\mathbb V_t\Vert\widetilde{\mathbb V}_t)=\mathcal G(t,0).
\tag{17}
\]

Assume \(\alpha r<1\) and define total variation as one half the \(L^1\) distance. Equations (16)–(17) and Pinsker give uniformly for \(0\le t\le1\)

\[
\boxed{
\begin{aligned}
D(\mathbb V_t\Vert\widetilde{\mathbb V}_t)
&\le\frac{C_U}{2}p^4\mathcal L_\alpha(1)\|d\|_2^2,\\
\|\mathbb V_t-\widetilde{\mathbb V}_t\|_{\rm TV}
&\le\frac{\sqrt{C_U}}2p^2\mathcal L_\alpha(1)^{1/2}\|d\|_2.
\end{aligned}}
\tag{18}
\]

The kernel depends on the known baseline model but not on the unknown interpolation parameter. The reverse observation map from the spin field to its parity is exact. Thus (18) also gives an explicit comparison of the entire parameterized experiments. This is an existence statement for reconstruction through a conditional Gibbs kernel, not an algorithm for sampling that kernel.

## Weak diffuse spatial change

Suppose a family satisfying (1) has

\[
|\operatorname{supp}d^{(R)}|\le C_WR^3,\qquad
\|d^{(R)}\|_\infty\le\varepsilon R^{-2},
\tag{19}
\]

with a common positive coupling floor. Then

\[
\|d^{(R)}\|_{3/2}\le C_W^{2/3}\varepsilon,
\qquad \|d^{(R)}\|_2^2\le C_W\varepsilon^2R^{-1}.
\tag{20}
\]

Choose a fixed sufficiently small \(\varepsilon>0\) so that \(2C_{\rm sc}C_W^{2/3}\varepsilon<1\). Taking \(\alpha=p=2\) in (16) and (18) proves, uniformly for all parameters in \([0,1]\),

\[
\boxed{
\mathcal G(t,s),\mathcal G(s,t)
=O(\varepsilon^2R^{-1}),\qquad
\|\mathbb V_t-\pi_tK_0\|_{\rm TV}
=O(\varepsilon R^{-1/2}).}
\tag{21}
\]

The constants may depend on the chosen upper bound for \(\varepsilon\), the window count, the infrared constant, and the coupling floor, but not on \(R,s,t\) or the signs of the admissible perturbation. For example, a negative change of this size from the homogeneous critical model is admissible for large \(R\). No nondegenerate limiting thermal experiment is claimed: if its full information vanishes, the absolute reconstruction conclusion still holds.

## Scope and review

The new result concerns finite perturbations of the actual full cubic ferromagnet and complete parity observations. The all-moment remainder theorem supplies the missing transport of conditional variance between different parameters. The exact entropy gap is not obtained by replacing a transported variance with a matching-law Fisher information.

This theorem does not reconstruct the original spin field from the continuum parity white noise, imply a continuum non-Gaussian fourth moment, control source-conditioned kernels, or place the prescribed thermal staircase in the regime (19). Its small endpoint-kernel condition is a sufficient condition, not a necessary condition for reconstruction.

The separate [actual-source information theorem](parity-source-information-transfer.md) retains the original positive four-source lift and complete parity observation. On an initial physical-cooling interval of length \(\varepsilon R^{-2}\) in the unchanged window, for sufficiently small fixed \(\varepsilon>0\), one critical vacuum conditional kernel reconstructs that lift with both directed reconstruction KL divergences \(O(\varepsilon^2R^{-1}(1+\log R)^4)\) and total-variation error \(O(\varepsilon R^{-1/2}(1+\log R)^2)\). The source entropy gaps use their respective endpoint source laws, while both reconstruction directions use the same endpoint source parity law. The prescribed staircase is not covered.

The [complete source proof](../msg/parity-thermal-information-transfer.md) and this consolidation retain all twenty-one equations. The [nonparticipating complete actual-file review](../msg/parity-thermal-information-transfer-review.md) passes the source theorem, both conditional entropy identities, and the single-kernel reconstruction. The only inputs beyond bounded conditional probability and entropy identities are the reviewed higher-replica moment theorem, the exact local parity-score identity, and the established spatial determinant bound. The separate [canonical transfer audit](../msg/parity-thermal-information-transfer-review.md#canonical-transfer-audit) confirms the complete mathematical correspondence and adjusted links. No numerical scan or old verifier was used.
