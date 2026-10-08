# Full response control from parity score entropy

Research date: 2026-10-08. The two-sided parity-bond comparison controls the complete logarithmic fourth-deficit response, including the contribution represented by the conditional-kernel term in the earlier physical-energy identity. Combining that comparison with spatial score concentration gives

\[
0\le\delta_R(0;W_R)\le CR^2\log R,
\qquad
\left|\mathbb E_{\mu_{R,0}}
[-\partial_u\log P_R(\epsilon,u)|_{u=0}]\right|
\le CR^2\log R.
\tag{1}
\]

These are actual critical-state upper bounds, improving the previous window-volume allowances. They give no sign for the conditional-kernel mean and no positive macroscopic response constant. A differential version also proves stability of the original mixed deficit under sufficiently small cooling, without replacing the prescribed staircase.

The inputs are the [fully reviewed parity moment comparison](parity-moment-response.md), the [original-profile support bound](parity-fan-support.md), and the core centered-score estimate (2) in [spatial score concentration](spatial-score-concentration.md). The replica-product step needed here is proved explicitly below. The [comparison audit](parity-fan-response-review.md) and [score audit](spatial-score-concentration-review.md) record the established input scopes.

## Original thermal path

Retain the four fixed source profiles, their original weights, and \(W_R\). Write

\[
J_e(s)=\beta_c-s\mathbf1_{W_R}(e),\qquad
0\le s\le\beta_c/2,\qquad
u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},
\qquad
a_e(u)=\frac{\tanh J_e(u)}{1-\tanh^2J_e(u)}.
\tag{2}
\]

Let \(\mathbb V_u\) be four independent copies of the actual Ising law at this finite-window tilt, \(\pi_u\) its site-parity law, and \(\widehat\mu_{R,u}\) the positive source lift. Its parity marginal is \(\mu_{R,u}\). With the same source mass \(A_R\) and physical mixed deficit \(D_R\), put

\[
\bar c_R(u)=\frac{D_R(u)}{2A_R},\qquad
\eta_R(u)=\log\frac1{\bar c_R(u)},\qquad
h_R(u)=D_{\rm KL}(\mu_{R,u}\Vert\pi_u)
=D_{\rm KL}(\widehat\mu_{R,u}\Vert\mathbb V_u).
\tag{3}
\]

The established source law and fan floor give

\[
0\le h_R(u)\le\eta_R(u)
=\eta_R(0)+L_R(u)
\le M_R:=\log(1/p_R),\qquad
L_R(u)=\log\frac{D_R(0)}{D_R(u)},
\tag{4}
\]

where \(p_R=cR^{-12}e^{-CR}\), \(M_R\le CR+12\log R+C\), and \(\eta_R(0)\le6\log R+C\). The fan insertion depends only on the uniform coupling bounds \(\beta_c/2\le J_e\le\beta_c\), so the same proof and the same floor apply throughout (2). The critical logarithmic bound is not assumed at cooled parameters. The fan instead supplies the stated linear-in-\(R\) cap.

## Product-score concentration

For a finite real edge field \(d\), define the critical endpoint matrix and its two norms by

\[
P(d)_{e\alpha,f\gamma}
=\sqrt{|d_ed_f|}\,G_c(x_e^\alpha,x_f^\gamma),\qquad
H(d)^2=\operatorname{Tr}P(d)^2,\qquad
r(d)=\|P(d)\|_{\rm op}.
\tag{5}
\]

Endpoint labels are retained when different edges share a physical vertex. The core score theorem applies at every actual critically dominated baseline and to every real coefficient field: for the centered single-replica bond score \(X_d\),

\[
\log\mathbb E e^{\lambda X_d}
\le\frac{H(d)^2\lambda^2}{4(1-r(d)|\lambda|)},
\qquad |\lambda|r(d)<1.
\tag{6}
\]

To obtain the needed parity score, let \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\), \(m_e=\mathbb E Y_e^{(j)}\), and

\[
Z_d=\sum_ed_e\left[\prod_{j=1}^4Y_e^{(j)}-m_e^4\right]
=\sum_{j=1}^4\sum_e
d_e\left(\prod_{i<j}Y_e^{(i)}\right)m_e^{4-j}
(Y_e^{(j)}-m_e).
\tag{7}
\]

Given the preceding replicas, the \(j\)-th inner sum is centered and has a deterministic conditional coefficient field of magnitude at most \(|d_e|\). Its endpoint matrix is entrywise bounded by \(P(d)\), and therefore so are its Hilbert--Schmidt norm and, by the nonnegative-matrix Rayleigh quotient, its operator norm. Apply (6) conditionally, integrate the last replica first, and repeat. For real \(\lambda\) with \(|\lambda|r(d)<1\), this proves

\[
\log\mathbb E e^{\lambda Z_d}
\le\frac{H(d)^2\lambda^2}{1-r(d)|\lambda|}.
\tag{8}
\]

The four replicas need be independent only under the vacuum reference. For an arbitrary law \(\nu\) on them with relative entropy \(h\), the entropy variational inequality and either sign of \(\lambda\) give

\[
\boxed{|\mathbb E_\nu Z_d|\le2H(d)\sqrt h+r(d)h.}
\tag{9}
\]

For \(h>0\), substitute \(\lambda=\sqrt h/[H+r\sqrt h]\) in \(h/\lambda+H^2\lambda/(1-r\lambda)\). Zero entropy follows by continuity, and the zero coefficient field is trivial. Summing four independent centered single-replica scores gives exactly the same bound for their physical-energy sum. All these assertions concern finite edge supports in the actual infinite-volume baseline; the single-replica input has already made its fixed-support critical passage.

## Complete thermal response

Let \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\) and
\(\Delta_e(u)=\mathbb E_{\mu_{R,u}}p_{e_-}p_{e_+}-G_{J(u)}(e)^4\ge0\).
The [deleted-edge comparison](parity-moment-response.md#reverse-comparison-by-edge-deletion) is uniform on (2). In its constants, set

\[
t_-=\tanh(\beta_c/2),\qquad
\gamma_*=\tanh(5\beta_c),\qquad
m_*=\frac{2t_-(1-\gamma_*^2)}{1-t_-^2\gamma_*^2},\qquad
C_{\rm cmp}=\frac{2}{m_*t_-^2}.
\tag{10}
\]

Since \(G_{J(u)}(e)\ge t_-\) for every window edge, that comparison gives
\(0\le\partial_{J_e}\log D_R\le C_{\rm cmp}\Delta_e\).
Choose \(d_e=a_e(u)\mathbf1_{W_R}(e)\) in (5) and denote the resulting norms by \(H_u,r_u\). The full tangent response is therefore

\[
\begin{aligned}
0\le\delta_R(u;W_R)
&=\sum_{e\in W_R}a_e(u)\partial_{J_e}\log D_R\\
&\le C_{\rm cmp}\sum_{e\in W_R}a_e(u)\Delta_e(u)
=C_{\rm cmp}\mathbb E_{\widehat\mu_{R,u}}Z_d.
\end{aligned}
\tag{11}
\]

The last equality uses the actual source lift and its parity marginal. Applying (9), with the exact source entropy from (3), proves

\[
\boxed{
0\le\delta_R(u;W_R)\le C_{\rm cmp}B_R(u),\qquad
B_R(u):=2H_u\sqrt{h_R(u)}+r_uh_R(u).}
\tag{12}
\]

This controls the complete derivative. It does not arise by dropping a term in the physical-energy identity. The source and response kernels need not be compared by a quotient to prove (11); the single-edge comparison already includes both parity sectors.

The score theorem gives \(H(d),r(d)\le C\|d\|_{\ell^{3/2}(E)}\). Here \(a_e(u)\le a_c\) and \(|W_R|\le CR^3\), so \(H_u,r_u\le CR^2\). Consequently

\[
\delta_R(u;W_R)
\le CR^2\left[\sqrt{\eta_R(u)}+\eta_R(u)\right],
\qquad
\eta_R(u)\le
\min\{6\log R+C+L_R(u),\,M_R\}.
\tag{13}
\]

At \(u=0\), this proves the first bound in (1). The physical response \(\mathcal R_R(s)/Q_R(s)\) has the same upper order, since its factor relating it to \(\delta_R(u(s);W_R)\) is \(a(s)=\tfrac12\sinh(2(\beta_c-s))\), uniformly bounded above and away from zero on (2). At later parameters (13) retains the actual cooling loss and the separate fan cap. It does not supply a logarithmic cooled entropy bound.

## Conditional-kernel mean

The exact physical-energy identity remains
\(\delta_R=T_R+\mathcal K_R\). With \(\mathcal E_{W_R}^{(4)}=\sum_{e\in W_R}a_e(u)\sum_{j=1}^4Y_e^{(j)}\), its two terms are

\[
T_R(u)=\mathbb E_{\widehat\mu_{R,u}}\mathcal E_{W_R}^{(4)}
-\mathbb E_{\mathbb V_u}\mathcal E_{W_R}^{(4)},\qquad
\mathcal K_R(u)=\mathbb E_{\mu_{R,u}}
[-\partial_u\log P_R(\epsilon,u)].
\tag{14}
\]

The four-replica physical-energy score with the same coefficients satisfies \(|T_R|\le B_R\), by the summed version of (9). Combining this with the full response bound (12) gives

\[
\boxed{-B_R(u)\le\mathcal K_R(u)
\le(1+C_{\rm cmp})B_R(u).}
\tag{15}
\]

This proves the second assertion of (1). It bounds the mean conditional-kernel response under the actual source law, not its pointwise logarithmic rate, and assigns it no sign. The source-support theorem separately shows that no singular response mass is missing from a source-law quotient.

## Relative cooling stability

At fixed \(R\), the source fan makes \(\bar c_R(u)>0\) throughout the compact interval (2), and the finite-window local tilt makes it smooth. Thus
\(\eta_R'(u)=\delta_R(u;W_R)\ge0\).
Using \(\sqrt\eta+\eta\le2(\eta+1)\) in (13), Gronwall gives

\[
\boxed{
0\le L_R(u)\le
[\eta_R(0)+1]\bigl(e^{CR^2u}-1\bigr),\qquad
\exp\!\left(-[\eta_R(0)+1](e^{CR^2u}-1)\right)
\le\frac{D_R(u)}{D_R(0)}\le1.}
\tag{16}
\]

The four source weights and their normalization remain fixed throughout this comparison. In particular, for any sequence in this cooling interval with \(u_RR^2\log R\to0\),

\[
\frac{D_R(u_R)}{D_R(0)}\longrightarrow1.
\tag{17}
\]

This is stronger than the elementary volume-based stability allowance. It is a statement about sufficiently small initial cooling, not a new choice of the prescribed staircase. That staircase has \(n_R\le\lfloor R\rfloor\), hence \(s_R\ge c/R\) and \(\tau_R=u(s_R)\ge c'/R\); it lies outside the regime asserted in (17).

## Scope and review

The parity comparison and the spatial score estimate together control the full critical response and the mean conditional-kernel term on the \(R^2\log R\) scale. The independently proved response-tree floor remains exponentially small. These upper and lower bounds do not establish a nonzero macroscopic response constant, a continuum fourth amplitude, a critical thermal exponent, or control of the accumulated loss along the prescribed staircase beyond the stated fan cap.

The replica-product argument was proposed in the bulk-bridge lane and independently reconstructed by the research lead in the score manuscript. The present note spells out its use for the actual full response, retains the conditional-kernel identity, and derives the initial-cooling stability estimate. It passed the [complete independent actual-file audit](parity-fan-response-review.md#full-response-and-stability-audit), and the research lead separately read and reconstructed the complete proof. No source profile, window, staircase, navigation file, or canonical note was changed, and no numerical scan or commit was used.
