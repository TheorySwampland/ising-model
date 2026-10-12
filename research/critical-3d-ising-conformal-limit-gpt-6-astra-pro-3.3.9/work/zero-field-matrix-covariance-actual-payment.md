# Paying the zero-field matrix-covariance term in the original pure variable remainder

Ising 3.3.9, 2026-10-12 UTC. Sole mathematical author: /root/repeated_sector_bounds. Candidate **ZMC-author-v1**. There are **0 completed independent reviews** at author freeze. Root requested a bounded analytic continuation of VMA12/19 and supplied no formula, proof step or repair. No future reviewer was selected or consulted.

This finite result pays one complete signed term of the original pure variable remainder under the **same actual output**. It uses a relative Hilbert–Schmidt bound for the zero-field matrix covariance \(K_k^0=\operatorname{Cov}_{Q_k}(B_C,M_C)\), extracted from the already established GM7/HM5 budget. The resulting coefficient multiplying the original \(\mathcal L(t)\) is dimension independent and locally integrable for all finite times. The curl and the change \(K_k(z)-K_k^0\) remain unestimated. This is a genuine subterm payment, not the missing complete VMA18 hypothesis. The original non-Gaussian conformal full scaling-limit problem remains **OPEN**.

## 1. Unchanged finite experiment and original weight

Use precisely the finite free zero-field pair ferromagnet of VMA1–6: a finite loopless graph \(\Lambda\), finite couplings \(J_e\ge0\), full source \(X=\sum_xw_x\sigma_x\) with \(w_x\ge0\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\), and fixed rates \(q_i\ge0\) satisfying \(q_iF_i\le w_i\). On the full observed set \(I=\{i:q_i>0\}\), set \(s_i=\sqrt{q_i}\sigma_i\), \(A=\operatorname{Cov}_0(s)\), and assume the same explicit full-space bound \(0<\rho=\|A\|_{\rm op}\le1\). Write \(f_k=\sqrt{q_k}F_k\), and sum roots only over \(f_k>0\). If there is no active root, the raw tensor is zero and no normalized assertion below is formed. In particular an active \(\rho=0\) endpoint does not occur.

For normalized finite partitions \(Z_U(0)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e)\), retain the original complete source-plus-vacuum current probability
\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
         \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2 .
 \tag{ZMC1}
\]
Here \(W_{xk}(C)\) is the sum of the two factorial current weights on the induced \(C\), with sources \((\{x\}\triangle\{k\},\varnothing)\), complete union connected on \(C\), and both marked endpoints retained. A current has weight \(\prod_eJ_e^{n_e}/n_e!\). The repeated endpoint retains its physical root; \(W_{kk}(\{k\})=1\). This is not a single-current odd component or a changed endpoint mixture.

For \(z\in\mathbb R^I\), the physical field is \(h_i=\sqrt{q_i}z_i\). Let \(\zeta_U(z)=E_{\mu_U}\exp(\sum_{i\in U\cap I}z_is_i)\) and \(R_C=\zeta_{\Lambda\setminus C}/\zeta_\Lambda\). Extend complement means and covariances by zero on \(C\), and use
\[
 B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),\quad
 M_C=\operatorname{tr}B_C=\sum_{i\in C\cap I}q_i,\quad
 d_C=E_hs-\widetilde E_{\Lambda\setminus C,h}s,\quad
 \omega_C=M_C-\|d_C\|^2 .
 \tag{ZMC2}
\]
The fixed \(B_C\) are symmetric and entrywise nonnegative. They are not assumed PSD. All ordered observation indices, including repetitions, are retained.

The actual experiment remains \(O_t=ts+B_t^{\rm raw}\), with the original spin sample and independent raw Brownian motion. Its density and expectation generator are
\[
 p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda,\qquad
 \mathscr L=\tfrac12\Delta+m\cdot\nabla,\qquad m=E_hs,\quad
 q_\Sigma=\sum_{i\in I}q_i .
 \tag{ZMC3}
\]
Here \(\varphi_t\) is the centered Gaussian density with covariance \(tI\) for \(t>0\); the initial actual law is the point mass at zero. There is no bound on \(q_\Sigma\). For active roots write
\[
 \begin{gathered}
 \bar B_k^0=E_{Q_k}B_C,\quad
 U_k=E_{Q_k}R_C^2B_C,\quad
 a_k=E_{Q_k}R_C^2,\quad V_k=a_k\bar B_k^0,\quad E_k=U_k-V_k,\\
 T_0=4\sum_kf_k^2\|\bar B_k^0\|_{\rm HS}^2,\qquad
 \mathcal L(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}\|U_k\|_{\rm HS}^2,\quad
 \mathcal L_0(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}\|V_k\|_{\rm HS}^2 .
 \end{gathered}
 \tag{ZMC4}
\]
The original Gram factor is \(g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\ge q_k^2>0\). Thus \(T_0>0\), and the original probability \(\Pi_0\) has weight \(4f_k^2g_k(C,D)/T_0\) relative to \(Q_k\otimes Q_k\), summed over roots. It has **one** \(g\). No expectation is moved through the square defining \(T_0\).

We inherit the already established RNI/VMA facts
\[
 0<a_k\le1,\qquad \mathcal L_0(t)\le1,\qquad
 \mathcal L(t)\ge e^{-2ct},\qquad c=1+\rho .
 \tag{ZMC5}
\]
The last bound is the GL/GM lower mass estimate, as recorded in RNI18. These inputs hold for all finite \(t\ge0\); the inverse-moment theorem RNI11 is not needed here. Source-free observed blocks remain part of the actual experiment. Their deletion differences vanish and their density factors integrate to one; the full-space norm assumption is retained.

## 2. The old two-sided budget gives a relative centered covariance bound

Define fixed quantities
\[
 m_k^0=E_{Q_k}M_C,\qquad
 Y_k^0=E_{Q_k}[M_CB_C],\qquad
 K_k^0=Y_k^0-m_k^0\bar B_k^0,\qquad
 \Theta_0=\frac4{T_0}\sum_kf_k^2\|K_k^0\|_{\rm HS}^2 .
 \tag{ZMC6}
\]
The superscript \(0\) means zero field. The matrix \(K_k^0\) may have signed entries. No current association or sign for this covariance is assumed.

Here is the precise old budget used, with the weighted notation already in ZMC2. Set \(\mathfrak a_k=2f_k\bar B_k^0\), \(\mathfrak y_k=2f_kY_k^0\), and \(\mathfrak z_k=2f_kE_{Q_k}B_C^2\). GM7 and its source comparison give
\[
 \mathfrak y+\mathfrak z=A^{(1)}\mathfrak a+\mathfrak b,\qquad
 0\le\mathfrak b\le\mathfrak a,\quad
 \mathfrak y,\mathfrak z\ge0,\quad
 \|\mathfrak a\|^2=T_0,\quad 0\le m_k^0=\frac{(Af)_k}{f_k}\le1 .
 \tag{ZMC7}
\]
All inequalities in arrays are entrywise. \(A^{(1)}\) acts on the root leg only. The last equality is scalar RP8 at zero; \(Af\le f\) follows from \(qF\le w\). The source-free zero fibers do not introduce a division by zero.

For clarity, GM7 itself follows by differentiating the original scalar RP8 twice at zero, where \(\partial_{ij}R_C^2=-2B_C(i,j)\), \(\partial_{ij}\|d_C\|^2=2(B_C^2)_{ij}\), and odd field derivatives vanish. The right side gives one root-leg action of \(A\) and the negative fourth tensor for \(X_{qF}=\sum_xq_xF_x\sigma_x\). Source linearity through the nonnegative zero-field negative fourth-cumulant kernel gives \(0\le\mathfrak b\le\mathfrak a\). This is the old GM proof, including all repeated pins; it is not scalar RP8 multiplied by a variable \(B_C\). HM5 already extracts the corresponding full two-sided initial Gram budget.

Dropping \(\mathfrak z\ge0\) in ZMC7 and taking norms gives the two inherited consequences
\[
 \frac{\|\mathfrak y\|^2}{T_0}\le c^2,\qquad
 H_0:=\frac4{T_0}\sum_k f_k^2
          \langle\bar B_k^0,Y_k^0\rangle
       =\frac{\langle\mathfrak a,\mathfrak y\rangle}{T_0}\le c .
 \tag{ZMC8}
\]
The first is also \(E_{\Pi_0}M_CM_D\le c^2\), a term already present in HM5. The second is \(E_{\Pi_0}M_C\le c\), already present in GM8. Neither is a new moment theorem here.

Since \(\mathfrak y\) and \(m^0\mathfrak a\) are entrywise nonnegative, their inner product is nonnegative. Therefore the centered quantity obeys
\[
 \boxed{\quad
 \Theta_0=\frac{\|\mathfrak y-m^0\mathfrak a\|^2}{T_0}
 \le\frac{\|\mathfrak y\|^2+\|m^0\mathfrak a\|^2}{T_0}
 \le c^2+1\le5 .
 \quad}
 \tag{ZMC9}
\]
This is an all-root relative bound with the original squared-mean denominator. It is not inferred from a rootwise unweighted fourth moment or from a comparison of \(\|EB_C\|^2\) and \(E\|B_C\|^2\). No same-component second moment, CJN deletion monotonicity, QFM higher moment, or source-ratio fee is required.

## 3. Paying the entire fixed covariance term under the actual output

Use the exact finite normalization and matrix covariance of VMA19,
\[
 \pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z),\quad
 \widetilde B_k=E_{\pi_{k,z}}B_C-\bar B_k^0,\quad
 K_k(z)=\operatorname{Cov}_{\pi_{k,z}}(B_C,\omega_C),\quad
 \gamma_k=E_{\pi_{k,z}}\omega_C\in[0,1] .
\]
Thus \(E_k=a_k\widetilde B_k\) and \(K_k(0)=K_k^0\). These symbols are algebraic normalizations; the outer law remains \(P_t\). Define the **complete signed subterm**
\[
 \mathcal F_0(t)=-\frac8{T_0}\sum_k f_k^2
       E_{P_t}[a_k^2\langle\widetilde B_k,K_k^0\rangle_{\rm HS}] .
 \tag{ZMC10}
\]
Its original Gram representation is exactly
\[
 \mathcal F_0(t)=-2E_{\Pi_0}E_{P_t}\left[
 R_C^2R_D^2
 \frac{\langle B_C-\bar B_k^0,K_k^0\rangle_{\rm HS}}{g_k(C,D)}
 \right],\qquad
 p_tR_C^2R_D^2=
 \varphi_t e^{-tq_\Sigma/2}
 \zeta_{\Lambda\setminus C}^{\,2}\zeta_{\Lambda\setminus D}^{\,2}
 \zeta_\Lambda^{-3}.
 \tag{ZMC11}
\]
Indeed the \(D\) sum supplies \(a_k\), and the \(C\) sum supplies \(E_k\); the single Gram factor cancels its displayed denominator. No individual \(g^{-1}\) estimate is used. The two component factors share exactly one actual output, with the power \(-3\) unchanged.

Put \(\mathcal L_E=(4/T_0)\sum_kf_k^2E_{P_t}\|E_k\|^2\). Because \(U_k,V_k\) are entrywise nonnegative,
\(\mathcal L_E=\mathcal L+\mathcal L_0-(8/T_0)\sum_kf_k^2E\langle U_k,V_k\rangle\le\mathcal L+\mathcal L_0\).
Cauchy–Schwarz on the original root/output space and \(a_k^2\le1\) therefore prove the absolute bound
\[
 \boxed{\quad
 |\mathcal F_0(t)|\le2\sqrt{\Theta_0\mathcal L_E(t)}
 \le2\sqrt{c^2+1}\sqrt{\mathcal L(t)+\mathcal L_0(t)},
 \qquad t\ge0 .
 \quad}
 \tag{ZMC12}
\]
In this calculation \(a_k^2\widetilde B_k=a_kE_k\); the other Cauchy–Schwarz factor is
\((4/T_0)\sum_kf_k^2E a_k^2\|K_k^0\|^2\le\Theta_0\).
Thus no inverse \(a_k\), auxiliary output, or dropped normalization is hidden in ZMC12.

There is a slightly smaller one-sided bound. Before taking expectations, expand the negative inner product in ZMC10 as
\[
 -a_k\langle U_k,Y_k^0\rangle
 +a_km_k^0\langle U_k,\bar B_k^0\rangle
 +a_k^2\langle\bar B_k^0,Y_k^0\rangle
 -a_k^2m_k^0\|\bar B_k^0\|^2 .
\]
The first and last terms are nonpositive by established entrywise signs. Bound \(m_k^0\le1\), \(a_k^2\le1\), then use ZMC8 and Cauchy–Schwarz on \(\langle U_k,V_k\rangle\). This gives
\[
 \boxed{\quad
 \mathcal F_0(t)\le2\sqrt{\mathcal L(t)\mathcal L_0(t)}+2H_0
             \le2\sqrt{\mathcal L(t)}+2c .
 \quad}
 \tag{ZMC13}
\]
The signed term has not been declared nonnegative. Only the explicitly identified nonpositive pieces were dropped in this upper estimate; ZMC12 separately controls its absolute value.

Using ZMC5 converts these into coefficients of the original \(\mathcal L\):
\[
 \begin{split}
 \mathcal F_0(t)&\le b_\rho(t)\mathcal L(t),&
 b_\rho(t)&=2e^{ct}+2ce^{2ct},\\
 |\mathcal F_0(t)|&\le\widehat b_\rho(t)\mathcal L(t),&
 \widehat b_\rho(t)&=2\sqrt{c^2+1}\,e^{ct}\sqrt{1+e^{2ct}} .
 \end{split}
 \tag{ZMC14}
\]
Both coefficients are dimension independent and integrable on every bounded finite interval. Uniformly for \(\rho\le1\), one may use \(b_1(t)=2e^{2t}+4e^{4t}\) and \(\widehat b_1(t)=2\sqrt5\,e^{2t}\sqrt{1+e^{4t}}\). Consequently the same pointwise bounds can be integrated for **every** terminal \(T\), without selecting a model-dependent time window.

## 4. The exact unestimated term and the conditional VMA interface

Keep all of VMA19's curl entries
\[
 (\mathcal A_k^E)_{ij\ell}
 =(\widetilde B_k)_{ij}(\widehat d_k)_\ell
  -(\widetilde B_k)_{i\ell}(\widehat d_k)_j
  +(K_{k,\ell})_{ij}-(K_{k,j})_{i\ell},
 \quad
 K_{k,\ell}=\operatorname{Cov}_{\pi_{k,z}}(B_C,(d_C)_\ell).
\]
Here \(\widehat d_k=E_{\pi_{k,z}}d_C\). Define only the remaining part
\[
 \mathcal R_{\Delta K}(t)=\frac8{T_0}\sum_kf_k^2E_{P_t}a_k^2
 \left[\|\mathcal A_k^E\|^2-\gamma_k\|\widetilde B_k\|^2
       -\langle\widetilde B_k,K_k(z)-K_k^0\rangle\right] .
 \tag{ZMC15}
\]
It contains the full row curl and all field-dependent covariance pieces, with the original \(a_k^2\), root weights and signed contraction. There is no asserted sign for \(K_k(z)-K_k^0\), no FKG premise for \(\pi\), and no PSD premise for a deletion matrix. The exact decomposition and paid reduction are
\[
 \mathcal R_E=\mathcal F_0+\mathcal R_{\Delta K},\qquad
 \int_0^T\mathcal R_E(t)\,dt
 \le\int_0^T b_\rho(t)\mathcal L(t)\,dt
       +\int_0^T\mathcal R_{\Delta K}(t)\,dt .
 \tag{ZMC16}
\]
This removes an actually estimated term from VMA's required control; ZMC15 is not presented as an estimated quantity.

For \(T\rho<1/4\), substituting ZMC16 into the already proved VMA17 replaces its one unpaid integral by \(\int\mathcal R_{\Delta K}\), and adds \(b_\rho\) to its existing coefficient \(b_{0,\rho}+d_\rho+4t\eta_t\). If an additional nonnegative, dimension-independent locally integrable \(b_\Delta\) satisfied
\(\int_0^T\mathcal R_{\Delta K}\le\int_0^T b_\Delta\mathcal L\)
for **every** terminal \(T\) in a common interval, VMA18 would give
\[
 \mathcal L(T)\le2\exp\!\left(
 2\int_0^T[b_\Delta+b_\rho+b_{0,\rho}+d_\rho+4t\eta_t]\,dt
 \right).
 \tag{ZMC17}
\]
This conditional Gronwall consequence is inherited from VMA. No such bound for ZMC15 is established here. In particular the new all-time subterm payment does not extend the \(T\rho<1/4\) interval of VMA's separate swapped-score input.

## 5. A finite initial derivative and its precise limitation

For each fixed finite model define the centered matrix covariance tensor
\[
 \Gamma_{k,ij;uv}=\operatorname{Cov}_{Q_k}((B_C)_{ij},(B_C)_{uv}),\qquad
 \Xi_{k,ij\ell m}=\Gamma_{k,ij;\ell m}-\Gamma_{k,i\ell;jm}.
\]
All labels are ordered and may coincide. Differentiating the finite normalized weights at zero gives
\[
 \widetilde B_k(0)=0,\quad \nabla\widetilde B_k(0)=0,\quad
 \partial_{uv}\widetilde B_k(0)=-2\Gamma_{k,\cdot\,;uv},\quad
 \tfrac12\Delta\widetilde B_k(0)=-K_k^0 .
 \tag{ZMC18}
\]
Indeed \(\partial_{uv}R_C^2(0)=-2(B_C)_{uv}\), and differentiating its normalizer subtracts the \(Q_k\) mean. The last equality uses the exact trace \(M_C=\sum_u(B_C)_{uu}\), rather than an independent mass observable.

At zero, \(a_k=1\), \(\nabla a_k=0\), \(m=0\), and \(\widetilde B_k=0\). Applying the actual expectation generator to \(a_k^2\langle\widetilde B_k,K_k^0\rangle\) therefore gives \(-\|K_k^0\|^2\) at zero. Consequently
\[
 \mathcal F_0(0)=0,\qquad
 \mathcal F_0'(0+)=2\Theta_0\le2(c^2+1)\le10 .
 \tag{ZMC19}
\]
This exact right derivative is supplementary to the positive-time estimate ZMC14, not its proof.

The corresponding remaining initial coefficient is also explicit:
\[
 \mathcal R_{\Delta K}(0)=0,\qquad
 \mathcal R_{\Delta K}'(0+)=\frac8{T_0}
                 \sum_kf_k^2\|\Xi_k\|_{\rm HS}^2 .
 \tag{ZMC20}
\]
To check it, ZMC18 gives
\(E_{k,ij}(z)=-\sum_{uv}\Gamma_{k,ij;uv}z_uz_v+O(|z|^4)\).
Thus \((\operatorname{curl}E_k)_{ij\ell}=-2\sum_m\Xi_{k,ij\ell m}z_m+O(|z|^3)\), and \(\operatorname{curl}E_k=-2a_k\mathcal A_k^E\). The actual output has \(E[O_tO_t^{\mathsf T}]=tI+t^2A\). The other two terms in ZMC15 are \(O(t^2)\) for this fixed finite model: \(\widetilde B_k=O(|z|^2)\), \(K_k(z)-K_k^0=O(|z|^2)\), and all these functions are even. These facts prove the coefficient with its displayed ordered-label factor.

All finite differentiations and expectations above are legitimate. There are finitely many component sets; their ratios and required derivatives have finite-model exponential-linear envelopes because the positive finite zero-field partition \(\zeta_\Lambda\ge1\). The actual output is a finite Gaussian mixture. Local cutoffs followed by dominated convergence justify the generator and the fixed-model derivatives; the same envelopes give a negligible contribution outside a fixed neighborhood as \(t\downarrow0\). They are not volume-uniform envelopes.

Neither a uniform bound for the relative \(\Xi\) sum in ZMC20 nor a uniform positive-time Taylor remainder is proved. ZMC9 only bounds the traced matrix covariance \(K_k^0\); it does not bound the full four-label tensor \(\Gamma_k\). The old unweighted \(Q_k\) bound on \(\|B_C\|_{\rm HS}^4\) does not automatically survive the original squared-mean normalization. No divergence of ZMC20, counterexample to actual \(\mathcal L\), or zero-radius conclusion is asserted.

## 6. Source reading, attribution and boundary

Exact identities and detailed read depths are bound in the separate author-freeze JSON. In this stage the author personally read all 293 LF of [VMA](variable-mark-mixed-curl-absorption.md), all 245 LF of [GM](peer_joint_upstream/initial-gram-component-mass.md), its complete 154 LF [review](peer_joint_upstream/review-initial-gram-component-mass.md), and all 386 LF of [HM](peer_joint_upstream/gram-component-second-moment.md). RNI's relevant 160–310 LF were freshly reread; its prior complete author reading, final-review reception and existing source chain are retained as those actual earlier activities.

GM7/8 and HM5 already contain the initial uncentered matrix/cross-moment budgets used here. They remain credited to their actual 3.3.5 authors, including that source session's root; those names do not identify the present thread's root. This draft claims only the centered consequence ZMC9, its application to the actual signed term ZMC10–16, and the bounded finite derivative bookkeeping ZMC18–20. It does not claim a new RP8, GM7, HM5, VMA mixed absorption, inverse-\(a\) theorem, or general original Gram bound. HM6's additional deletion-monotonicity premise and the subsequent conditional same-component estimates are not adopted.

The frozen [GMR](original-gram-mass-transfer-and-source-ratio.md) was read as a bounded source/normalization check; the [QFM](weighted-current-fourth-moment.md) reading was restricted to LF 290–412. Their higher moments and source-ratio fee do not enter the proof. /root/source_split_review supplied only locators and read-depth statements for these already frozen sources, after being explicitly asked for old-source navigation. It supplied no new formula, proof step or repair for this candidate and was not designated as its future reviewer. No other forming candidate or review was opened.

The author used analytic derivations only. No mathematical program, simulation, symbolic checker or numerical search was run. Tools were used for source/text reading, writing and exact metadata. All existing frozen objects, repository and peer paths, remote refs and shared files remain unchanged; AGENTS2 was not read. This candidate and its new freeze are the only authored output files of the stage.

The original pure variable remainder is only partly paid. General MC9, a uniform positive-time actual \(\mathcal L\) bound, the moving deletion-Hessian tensor, original infinite-volume current/Gram passages, the three-dimensional positive non-Gaussian amplitude, and the original full-real-Schwartz conformal scaling-limit problem remain OPEN. No static sufficient-fee counterexample is added. At freeze this is a sole-author finite candidate with zero completed independent reviews, awaiting a formally designated complete review and subsequent actual author reception.

