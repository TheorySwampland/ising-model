# Cancellation in the mean parity kernel response

Research date: 2026-10-08. The mean conditional-kernel term in the original thermal identity is an explicit nonpositive pair-covariance contribution plus a spatially square-summable error. The new higher-replica moment theorem transports that error under the actual positive source law. On the original critical window its allowance is \(O(R^{3/2}\log^2R)\), smaller than the previous \(O(R^2\log R)\) allowance for the whole mean kernel term.

The improvement is one-sided for that term and two-sided for its stated compensated form. It does not give a sign without a further lower estimate, bound the two summands separately in \(\ell^2\), or improve the full thermal response by itself. The original four source weights, their independent sums, the physical background, the window, and the staircase remain fixed.

## Actual source and moment input

At one background on the original critical or cooling path, let \(\mathbb V_J=\mu_J^{\otimes4}\), let \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), and let \(\pi_J\) be its parity marginal. All physical couplings lie in \([\beta_c/2,\beta_c]\). Retain the original deficit \(D_R>0\), source normalization \(A_R\), and Gram kernel \(P_R\) from [the positive parity construction](../work/charged-cut-parity-response.md#positive-source-law-and-entropy). Its actual source law and vacuum-conditional lift have density

\[
\frac{d\mu_R}{d\pi_J}(p)
=\frac{d\widehat\mu_R}{d\mathbb V_J}
=\frac{P_R(p)}{\bar c_R},\qquad
0\le P_R\le1,\qquad
\bar c_R=\frac{D_R}{2A_R},\qquad
\eta_R=\log\frac1{\bar c_R}.
\tag{1}
\]

Thus the lift preserves the vacuum conditional law given the entire parity field. Here \(\eta_R\) is the logarithm of the available density ceiling, not a replacement for the actual relative entropy. The two quantities need not be equal.

Write \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\), \(m_e=\mu_JY_e\), and

\[
H_e=\prod_{j=1}^4Y_e^{(j)}-m_e^4
-m_e^3\sum_{j=1}^4(Y_e^{(j)}-m_e),\qquad
H_a=\sum_ea_eH_e.
\]

The [new remainder moment theorem](replica-remainder-moment.md#actual-source-law-transport) proves, for every finite real edge field \(a\),

\[
\boxed{
\mathbb E_{\widehat\mu_R}|H_a|
\le\Gamma_R\|a\|_2,\qquad
\Gamma_R=C_*(\eta_R+2)^2.
}
\tag{2}
\]

One permitted constant is \(C_*=288e\sqrt{\mathcal B}\), with \(\mathcal B=(2K_{\rm IR})^4[12+312(\pi^2/6-1)]\), as in that theorem. Its proof uses two centered replica factors, allocation FKG, and a four-pairing moment bound, followed by the actual density ceiling in (1). Equation (2) is not inferred from covariance summability or from a relative-entropy bound alone. It applies here because the physical background is ferromagnetic.

## Exact kernel identity

Define the physical logarithmic response, the source mean centered four-replica bond energy, and their difference by

\[
\ell_e=\partial_{J_e}\log D_R,\qquad
v_e=\mathbb E_{\widehat\mu_R}
\sum_{j=1}^4(Y_e^{(j)}-m_e),\qquad
k_e=\ell_e-v_e.
\tag{3}
\]

The [thermal energy identity](../work/charged-cut-parity-response.md#thermal-energy-interface), applied to a one-edge physical change, identifies \(k_e=\mathbb E_{\mu_R}[\partial_{J_e}\log P_R]\). This is a mean under the source law, with the logarithmic derivative taken on its positive support. The accepted bounded local-tilt construction defines it in the actual infinite state; no pointwise convergence of finite-volume conditionals is used. In particular, \(k_e\) is not a pointwise conditional-kernel derivative bound.

Let

\[
B_e=\sum_{\{ij\}\mid\{kl\}}
\operatorname{Cov}_{\mu_J}(M_iM_j,Y_e)
\operatorname{Cov}_{\mu_J}(M_kM_l,Y_e)\ge0.
\]

The sum contains the three unordered pairings of the four original independently smeared source observables. The [exact quartic identity](../work/parity-spatial-response.md#exact-positive-remainder) says \(\Delta_e:=\mathbb E_{\mu_R}p_{e_-}p_{e_+}-m_e^4=m_e^3\ell_e+m_e^2B_e/D_R\). On the other hand, the defining replica decomposition of \(H_e\) gives \(\Delta_e=m_e^3v_e+\mathbb E_{\widehat\mu_R}H_e\). Subtracting these two exact identities proves

\[
\boxed{
\mathbb E_{\widehat\mu_R}H_e
=m_e^3k_e+\frac{m_e^2B_e}{D_R}.
}
\tag{4}
\]

This step retains the vacuum-conditional source lift. It does not replace its mean by an unprojected signed clock-source insertion.

For a finite real field \(d\), define

\[
\mathcal K_d=\sum_ed_ek_e,\qquad
\mathcal B_d=\sum_e\frac{d_eB_e}{m_eD_R}.
\]

GKS gives \(m_e\ge m_-:=\tanh(\beta_c/2)>0\). Dividing (4) by \(m_e^3\), summing, and using (2) yield

\[
\boxed{
\mathcal K_d+\mathcal B_d
=\mathbb E_{\widehat\mu_R}H_{d/m^3},\qquad
|\mathcal K_d+\mathcal B_d|
\le\Gamma_R\|d/m^3\|_2
\le\Gamma_Rm_-^{-3}\|d\|_2.
}
\tag{5}
\]

The coefficients in (5) may have either sign. The term \(\mathcal B_d\) is nonnegative when \(d\ge0\). Consequently such tests obey the sharper one-sided mean-kernel estimate

\[
\boxed{\mathcal K_d\le\Gamma_R\|d/m^3\|_2.}
\tag{6}
\]

No sign for \(\mathcal K_d\) follows from (6).

## Global square-summable cancellation

The finite-test bound gives a global statement without an observation-volume factor:

\[
\boxed{
\left\|m^3k+\frac{m^2B}{D_R}\right\|_{\ell^2(E)}
\le\Gamma_R,\qquad
\left\|k+\frac{B}{mD_R}\right\|_{\ell^2(E)}
\le m_-^{-3}\Gamma_R.
}
\tag{7}
\]

To justify exhaustion, put \(q_e=\mathbb E_{\widehat\mu_R}H_e\). For a finite edge set \(F\), choose the deterministic test \(a_e=q_e\mathbf1_F(e)\) in (2). Then \(\sum_Fq_e^2\le\Gamma_R(\sum_Fq_e^2)^{1/2}\), so \(\sum_Fq_e^2\le\Gamma_R^2\). Exhaust the edge set, and use (4). This proves summability before interpreting either infinite norm. The proof never subtracts two separately asserted \(\ell^2\) fields.

Since \(B_e\ge0\), the positive part \((k_e)_+=\max\{k_e,0\}\) is bounded pointwise by the absolute value of the compensated field in the second norm of (7). Hence

\[
\boxed{
\|k_+\|_2\le m_-^{-3}\Gamma_R,\qquad
\#\{e:k_e>\lambda\}
\le\frac{m_-^{-6}\Gamma_R^2}{\lambda^2},
\quad\lambda>0.
}
\tag{8}
\]

These are bounds for source-law means of conditional derivatives. They are not bounds for their pointwise positive parts before the source expectation.

## Original thermal window

For the unchanged tangent cooling, \(-\partial_uJ_e=a_e(u)\mathbf1_{W_R}(e)\), where \(a_e(u)=\tanh J_e(u)/(1-\tanh^2J_e(u))\). Let \(d_e=a_e(u)\mathbf1_{W_R}(e)\). The original response and the kernel term are

\[
\delta_R(u)=\sum_ed_e\ell_e,\qquad
\mathcal K_R(u)=\mathbb E_{\mu_{R,u}}[-\partial_u\log P_R]
=\mathcal K_d.
\]

The physical score \(T_d=\sum_ed_e\sum_j(Y_e^{(j)}-m_e)\) has source mean \(\sum_ed_ev_e\). Equation (5) therefore gives the exact organized thermal identity

\[
\boxed{
\delta_R(u)
=\mathbb E_{\widehat\mu_{R,u}}T_d-\mathcal B_d+\varepsilon_R(u),
\qquad
\mathcal K_R(u)=-\mathcal B_d+\varepsilon_R(u),
\qquad
|\varepsilon_R(u)|\le\Gamma_R(u)\|d/m^3\|_2.
}
\tag{9}
\]

There is no cooling-sign ambiguity: \(\delta_R=-\partial_u\log D_R=\sum_ea_e\partial_{J_e}\log D_R\), and the same positive coefficients multiply \(k_e\).

At criticality, \(\eta_R(0)\le6\log R+C\), and the bounded coefficients on the original \(O(R^3)\)-edge window satisfy \(\|d/m^3\|_2\le CR^{3/2}\). Thus

\[
\boxed{
\left|\mathcal K_R(0)+
\sum_{e\in W_R}\frac{a_cB_e}{m_eD_R}\right|
\le CR^{3/2}(1+\log R)^2
=o(R^2\log R),\qquad
\mathcal K_R(0)\le CR^{3/2}(1+\log R)^2.
}
\tag{10}
\]

Also \(\|k_+\|_2\le C(1+\log R)^2\) on the entire edge set, not just the window. If an additional estimate makes \(\mathcal B_d\) dominate the error in (9), then \(\mathcal K_R/\mathcal B_d\to-1\). Such domination is not established here.

At a cooled parameter, the same identities and estimates retain \(\eta_R(u)=\eta_R(0)+L_R(u)\), where \(L_R(u)=\log[D_R(0)/D_R(u)]\). The critical logarithmic allowance is not extended over the prescribed staircase by this argument.

## Scope and provenance

The new content is the exact compensation (4)–(5), its global \(\ell^2\) budget, the positive-part estimate, and the sharper upper allowance for the original mean conditional-kernel term. The full score mean in (9) still has its separate \(O(R^2\log R)\) allowance at criticality. Neither \(\mathcal B_d\) nor that full score mean has a new adequate lower bound here, so their difference gives no improved full-response order or positive continuum fourth amplitude.

The coordinating author suggested combining the quartic identity with the local score decomposition. The source author and the `source_remainder` branch independently reconstructed the exact compensation, cooling signs, finite-test duality, and positive-part consequence. The higher-replica moment theorem is the separately written input linked above; its proof is not duplicated here. The completed [nonparticipating actual-file review](parity-kernel-cancellation-review.md) passes all ten equations. The [canonical local-score consolidation](../work/parity-local-score.md#cancellation-in-the-mean-parity-kernel-response) preserves this complete proof with labels (K1)–(K10), as checked by the separate [correspondence audit](parity-remainder-integration-review.md). No old proof, test, or numerical scan was rerun for this addition.
