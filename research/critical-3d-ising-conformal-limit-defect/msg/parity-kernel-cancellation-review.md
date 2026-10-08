# Independent review of the mean kernel cancellation

Review date: 2026-10-08. This review reconstructs all ten equations of the complete saved [kernel-cancellation source](parity-kernel-cancellation.md). Its new moment input has passed the separate [nonparticipating actual-file review](replica-remainder-moment-review.md). The other necessary interfaces inspected here are the exact positive quartic remainder and its original source normalization in [parity-spatial-response.md](../work/parity-spatial-response.md#exact-positive-remainder), and the actual infinite-state thermal identity in [charged-cut-parity-response.md](../work/charged-cut-parity-response.md#thermal-energy-interface). A second targeted independent calculation confirmed the normalization, finite-test duality, positive-part estimate, and cooling signs. No development discussion with the authors preceded reading the written proof, and no old proof or numerical check was rerun.

**Verdict: equations (1)–(10) pass.** No mathematical correction is required. The compensation, its global square-summable budget, the positive-part consequence, and the original cooling signs are correct. The proof does not assert separate square summability of the two compensated terms or substitute an unprojected source insertion for the actual positive parity lift.

## Source and mean kernel

The density in (1) is the accepted actual lift \(P_R/\bar c_R\), where \(\bar c_R=D_R/(2A_R)\). Its parity measurability preserves the matching vacuum conditional law given the entire parity field. Since \(0\le P_R\le1\), the source density ceiling is \(e^{\eta_R}\). The new remainder theorem therefore gives (2) with the displayed permitted constant \(288e\sqrt{\mathcal B}\), for arbitrary finite signed edge fields. No entropy-only transport argument is used.

For a one-edge physical perturbation, differentiating \(\bar c_R=\mathbb E_{\pi_J}P_R\) gives a parity-density score contribution and a derivative of \(P_R\) itself. The source expectation of the former is precisely

\[
v_e=\mathbb E_{\widehat\mu_R}\sum_{j=1}^4(Y_e^{(j)}-m_e).
\]

The source expectation of the latter is \(\mathbb E_{\mu_R}\partial_{J_e}\log P_R\) on its positive support. Since \(A_R\) is fixed, the total logarithmic derivative is \(\ell_e=\partial_{J_e}\log D_R\), so (3) identifies the mean kernel term correctly. The accepted bounded local-tilt construction supplies this derivative in the actual infinite state; no pointwise limit of finite-volume conditional kernels is needed.

## Exact normalization and compensation

With the original independently smeared observables, the quartic interface is exactly

\[
\Delta_e=m_e^3\ell_e+\frac{m_e^2B_e}{D_R},
\qquad
B_e=\sum_{\{ij\}\mid\{kl\}}
\operatorname{Cov}(M_iM_j,Y_e)
\operatorname{Cov}(M_kM_l,Y_e).
\]

The sum has three unordered pairings. The normalization identity \(B_e=A_R\widetilde B_e\) and \(2A_R\bar c_R=D_R\) from the accepted derivation leave no missing factor of two. GKS and the prescribed nonnegative source weights make every pair-energy covariance nonnegative, hence \(B_e\ge0\).

Under the actual vacuum-conditional lift, the replica identity gives independently

\[
\Delta_e=m_e^3v_e+\mathbb E_{\widehat\mu_R}H_e.
\]

Subtracting yields (4) with its plus sign. Dividing by \(m_e^3\) gives

\[
k_e+\frac{B_e}{m_eD_R}
=\frac{\mathbb E_{\widehat\mu_R}H_e}{m_e^3}.
\]

Thus the coefficients of the finite-test remainder are exactly \(d_e/m_e^3\), and (2) proves (5). The global lower bond mean \(m_e\ge m_-\) is justified by the stated physical interval \([\beta_c/2,\beta_c]\) and GKS comparison with an isolated bond. For \(d\ge0\), the product term is nonnegative, so (6) follows as an upper bound. It does not imply that the mean kernel term itself is nonpositive.

## Global finite-test argument

Set \(q_e=\mathbb E_{\widehat\mu_R}H_e\). Each \(q_e\) is finite because the local observable is bounded. For a finite set \(F\), the field \(a_e=q_e\mathbf1_F(e)\) is a permitted deterministic signed test at the fixed background and source. Hence

\[
\sum_{e\in F}q_e^2
=\mathbb E_{\widehat\mu_R}H_{q\mathbf1_F}
\le\mathbb E_{\widehat\mu_R}|H_{q\mathbf1_F}|
\le\Gamma_R\left(\sum_{e\in F}q_e^2\right)^{1/2}.
\]

This gives the uniform squared-sum bound, including the zero-sum case. Monotone exhaustion proves \(q\in\ell^2(E)\) before any infinite compensated expression is used. Substitution of the pointwise identity (4), followed by multiplication by the bounded field \(m^{-3}\), proves both norms in (7). There is no observation-volume factor and no assumption that either \(k\) or \(B/(mD_R)\) is separately square summable.

Since \(B_e/(m_eD_R)\ge0\), whenever \(k_e>0\) the compensated value is at least \(k_e\). Therefore \(k_+\) is bounded pointwise by the absolute compensated field. Its \(\ell^2\) bound and the counting estimate in (8) follow immediately. These are statements about the deterministic source-law means \(k_e\); they do not bound the positive part of a random conditional derivative before averaging.

## Cooling identity and scale

The original cooling coordinate obeys \(t_e(u)=\tanh J_e(u)\) and \(-\partial_ut_e=t_e\). Consequently

\[
-\partial_uJ_e=\frac{t_e}{1-t_e^2}=a_e(u)>0
\]

on the window. Thus both \(-\partial_u\log D_R\) and the mean of \(-\partial_u\log P_R\) use the same positive coefficients \(d_e=a_e(u)\mathbf1_{W_R}(e)\). The source mean of \(T_d\) is \(\sum_ed_ev_e\), and (5) gives exactly

\[
\delta_R=\mathbb E_{\widehat\mu_R}T_d-\mathcal B_d+\varepsilon_R,
\qquad
\mathcal K_R=-\mathcal B_d+\varepsilon_R,
\qquad
\varepsilon_R=\mathbb E_{\widehat\mu_R}H_{d/m^3}.
\]

This verifies every sign and coefficient in (9). The remainder bound follows from its absolute first moment; it does not require its mean to have a sign.

At the critical endpoint, the accepted density ceiling gives \(\eta_R(0)\le6\log R+C\). The original coefficients are uniformly bounded on \(O(R^3)\) edges, and the bond means have a uniform positive lower bound, so \(\|d/m^3\|_2=O(R^{3/2})\). Substitution gives both assertions in (10), including the critical coefficient \(a_c\) in the product term and the little-\(o(R^2\log R)\) remainder. The global positive-part estimate has no additional window factor because it comes from (7).

The cooled identity \(\eta_R(u)=\eta_R(0)+L_R(u)\) is exact with the unchanged \(A_R\). The proof correctly retains this quantity rather than extending the critical logarithmic allowance over the whole staircase. The conditional statement about \(\mathcal K_R/\mathcal B_d\to-1\) requires domination of the absolute error and eventual positivity of the denominator; it is not presented as an established estimate.

## Scope

The new upper allowance applies to the mean conditional-kernel term and the two-sided estimate applies to its explicitly compensated form. The separate one-replica score mean still has its prior allowance. No adequate new lower bound on either leading contribution, no cancellation control between those leading contributions beyond the displayed identity, and no improved full-response order follow merely from (1)–(10). The note preserves the original physical source, parity observation, window, and cooling path, and makes no continuum fourth-amplitude claim.
