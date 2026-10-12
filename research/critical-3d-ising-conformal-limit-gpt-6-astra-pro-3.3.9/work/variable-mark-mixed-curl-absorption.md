# Absorbing all mixed terms of the original variable-mark mass–curl remainder

Ising 3.3.9, 2026-10-12 UTC. Sole mathematical author: /root/repeated_sector_bounds. Candidate **VMA-author-v1**. At author freeze this manuscript has **0 completed independent reviews**. Root requested a bounded analytic continuation of RNI20–22 preserving the original law and all cross terms. Root supplied no formula, proof step or repair. No future reviewer was consulted or preselected.

The finite result pays **the complete mixed block** between the constant-in-component matrix mark and its centered variable remainder, after integration in the original observation time. The payment consists of an absorbable terminal term \(\frac12\mathcal L(T)\) and a dimension-independent integral against the **original** \(\mathcal L(t)\). It leaves a precisely specified pure variable-mark quadratic remainder. This is not a pointwise bound on that remainder or a general upper bound for \(\mathcal L\). The original non-Gaussian conformal full scaling-limit problem remains **OPEN**.

## 1. Original finite experiment and inherited inputs

Use the finite free zero-field pair Ising model of RNI1–4 and MC1. The graph is finite and loopless, \(J_e\ge0\) are finite, the full source is \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\), and the unchanged fixed rates satisfy \(q_i\ge0\), \(q_iF_i\le w_i\). On the full observed space \(I=\{i:q_i>0\}\), put \(s_i=\sqrt{q_i}\sigma_i\), \(A=\operatorname{Cov}_0(s)\), and assume explicitly \(0<\rho=\|A\|_{\mathrm{op}}\le1\) in the active case. Source-free observed blocks are retained. Active roots have \(f_k=\sqrt{q_k}F_k>0\). If no active root exists, the raw tensor is zero and none of the normalized quantities below is formed.

For completeness, with \(Z_U(0)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e)\), the fixed original complete current law is
\[
 Q_k(C)=\frac{\sum_x w_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
 \tag{VMA1}
\]
Here \(W_{xk}(C)\) sums the two original factorial current weights on the induced \(C\), of sources \((\{x\}\triangle\{k\},\varnothing)\), whose complete union is connected on \(C\) and contains both marked endpoints. Each current has weight \(\prod_eJ_e^{n_e}/n_e!\). Singleton components and the repeated physical root are retained. This is the inherited probability, with no alteration to its source-endpoint mixture.

For \(z\in\mathbb R^I\), let \(h_i=\sqrt{q_i}z_i\) on \(I\), with \(h_i=0\) outside \(I\), \(\zeta_U(z)=E_{\mu_U}e^{\sum_{i\in U\cap I}z_is_i}\), and \(R_C=\zeta_{\Lambda\setminus C}/\zeta_\Lambda\). Extend deleted means and covariances by zero on \(C\). Write
\[
 m=E_hs,\quad d_C=m-\widetilde E_{\Lambda\setminus C,h}s,\quad
 B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),\quad
 M_C=\sum_{i\in C\cap I}q_i,\quad \omega_C=M_C-\|d_C\|^2.
\]
The \(B_C\) are fixed, symmetric and entrywise nonnegative, without an individual PSD assumption.

The one actual experiment is \(O_t=ts+B_t^{\rm raw}\), with the original spin sample and independent raw Brownian motion. Its density for \(t>0\), innovation and expectation generator are
\[
 p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda,\qquad
 dO_t=m(O_t)\,dt+dW_t,\qquad
 \mathscr L=\tfrac12\Delta+m\cdot\nabla,\qquad q_\Sigma=\sum_{i\in I}q_i.
 \tag{VMA2}
\]
Here \(\varphi_t\) is the centered Gaussian density with covariance \(tI\) on the full observed space. There is no uniform assumption on \(q_\Sigma\).

Keep every original component sum and the complete ordered-label normalization:
\[
 \begin{split}
 U_k&=E_{Q_k}R_C^2B_C,&
 \mathsf G_k&=E_{Q_k}R_C^2B_C\omega_C,&
 \bar B_k^0&=E_{Q_k}B_C,\\
 T_0&=4\sum_kf_k^2\|\bar B_k^0\|_{\rm HS}^2,&
 \mathcal L(t)&=\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k\|_{\rm HS}^2,&
 g_k(C,D)&=\langle B_C,B_D\rangle_{\rm HS}.
 \end{split}
 \tag{VMA3}
\]
Thus \(T_0>0\), \(g_k(C,D)\ge q_k^2>0\), and the original \(\Pi_0\) has weight \(4f_k^2g_k(C,D)/T_0\) relative to \(Q_k\otimes Q_k\), summed over roots. It has **one** Gram factor. The exact pair density used below is
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tq_\Sigma/2}
   \zeta_{\Lambda\setminus C}^{\,2}\zeta_{\Lambda\setminus D}^{\,2}\zeta_\Lambda^{-3}.
 \tag{VMA4}
\]
It is never replaced by an auxiliary output law or by a uniformly bounded individual-pair mass.

The old AC15/MC6 score estimate is the operative analytic input. Put
\[
 \mathfrak Z_{CD}(t)=E_{P_t}R_C^2R_D^2,\quad
 \nu_{CD,t}=p_tR_C^2R_D^2/\mathfrak Z_{CD}(t),\quad
 H_t=A^2(I-4tA)^{-1},\quad \eta_t=\frac{\rho^2}{1-4t\rho}.
\]
For \(0<t\rho<1/4\),
\[
 \left|E_{\nu_{CD,t}}[(d_D)_i(d_C)_j]\right|\le t(H_t)_{ij}.
 \tag{VMA5}
\]
Both \(H_t\) and \((I-4tA)^{-1}\) are entrywise nonnegative and PSD, and \(\|H_t\|_{\rm op}=\eta_t\). This is the old exact normalized-pair estimate: the all-real covariance cap gives \(|\nabla d_C|\le A\) and \(|\nabla^2[-\log(p_tR_C^2R_D^2)]-t^{-1}I|\le4A\); the even pair density centers the odd scores. The AC Langevin covariance argument gives VMA5. The normalized \(\nu\) is used only to evaluate this inherited estimate; each \(\mathfrak Z_{CD}\) is restored before any component sum.

Also retain the following already paid RNI facts:
\[
 \begin{gathered}
 a_k=E_{Q_k}R_C^2,\quad
 \widehat d_k=a_k^{-1}E_{Q_k}R_C^2d_C,\quad
 \gamma_k=a_k^{-1}E_{Q_k}R_C^2\omega_C,\quad 0<a_k\le1,\\
 \mathscr La_k=-a_k\gamma_k,\quad 0\le\gamma_k\le1,\\
 V_k=a_k\bar B_k^0,\quad
 \mathsf G_k^0=a_k\gamma_k\bar B_k^0,\quad
 \mathcal L_0(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}\|V_k\|_{\rm HS}^2\le1,\\
 \mathcal L(t)\ge e^{-2(1+\rho)t},\qquad
 \mathcal R_0(t)\le b_{0,\rho}(t)\mathcal L(t),\quad
 b_{0,\rho}(t)=2e^{2(1+\rho)t}(e^{2\rho t}-1).
 \end{gathered}
 \tag{VMA6}
\]
Here \(\mathcal R_0\) is RNI's constant-mark combined mass/curl term. The lower bound for \(\mathcal L\) is the explicitly inherited GL/GM fact. Its use and that of RNI's logarithmic payment do not require the inverse-moment theorem RNI11.

## 2. A bilinear form of the inherited swapped contraction

For each root let \(P_C,N_C\) be any two fixed finite symmetric, entrywise nonnegative matrix marks on its original component sets. They need not be PSD. Set
\[
 U_k^P=E_{Q_k}R_C^2P_C,\qquad U_k^N=E_{Q_k}R_C^2N_C,\qquad
 \mathcal L_P=\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k^P\|_{\rm HS}^2
\]
and similarly for \(\mathcal L_N\). These use the same original \(T_0\), not new normalizing constants. Define
\[
 J_k(P,N)=\sum_{C,D}Q_k(C)Q_k(D)R_C^2R_D^2
                d_D^TP_CN_Dd_C,\qquad
 \mathcal J(P,N)=\frac4{T_0}\sum_kf_k^2E_{P_t}J_k(P,N).
 \tag{VMA7}
\]
The forms are bilinear in the marks and symmetric after the two component labels are exchanged. The exact derivative identity is
\[
 \sum_{ij\ell}\partial_\ell(U_k^P)_{ij}\,
                       \partial_j(U_k^N)_{i\ell}=4J_k(P,N).
 \tag{VMA8}
\]
Indeed \(\partial_\ell U_k^P=-2E_{Q_k}R_C^2P_C(d_C)_\ell\); summing \(i\) produces \(P_CN_D\), with precisely the displayed order of the two scores. This is the polarization of MC5's swapped contraction, not the full gradient square.

The extension needed here is
\[
 \boxed{\quad |\mathcal J(P,N)(t)|
       \le t\eta_t\sqrt{\mathcal L_P(t)\mathcal L_N(t)},
       \qquad 0<t\rho<1/4 .\quad}
 \tag{VMA9}
\]
To prove it, use entrywise nonnegativity **before** any spectral comparison. VMA5 implies
\[
 \begin{split}
 |E_{P_t}J_k(P,N)|
 &\le t\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{CD}
             \operatorname{tr}(P_CN_DH_t)\\
 &=tE_{P_t}\operatorname{tr}(U_k^PU_k^NH_t)
 \le t\eta_tE_{P_t}\big[\|U_k^P\|_{\rm HS}\|U_k^N\|_{\rm HS}\big].
 \end{split}
 \tag{VMA10}
\]
The middle equality restores the exact masses and both original component sums under the one actual output. The last inequality follows from
\[
 \operatorname{tr}(U_k^PU_k^NH_t)
 =\langle U_k^PH_t^{1/2},U_k^NH_t^{1/2}\rangle_{\rm HS}
 \le \eta_t\|U_k^P\|_{\rm HS}\|U_k^N\|_{\rm HS}.
\]
It does not require either averaged matrix to be PSD. Weighted Cauchy–Schwarz over the actual expectation and roots proves VMA9. For equal marks this is MC6; the present use is the explicit two-mark consequence of that proof, not a new pair covariance theorem.

## 3. All mixed terms cancel to a terminal correlation and a paid scalar

Now set, exactly as in RNI20,
\[
 E_k=U_k-V_k,\qquad D_k=\mathsf G_k-\mathsf G_k^0,\qquad
 W_k^0=\operatorname{curl}V_k,\qquad W_k^E=\operatorname{curl}E_k.
\]
The curl is \((\operatorname{curl}V)_{ij\ell}=\partial_\ell V_{ij}-\partial_jV_{i\ell}\). All three labels range over the full observed space, with all repetitions included. Define the original normalized mixed correlation and **entire mixed block** by
\[
 \begin{split}
 \mathcal H(t)&=\frac4{T_0}\sum_kf_k^2E_{P_t}\langle V_k,E_k\rangle_{\rm HS},\\
 \mathcal C(t)&=\frac4{T_0}\sum_kf_k^2E_{P_t}
 \big[\langle W_k^0,W_k^E\rangle
       -2\langle V_k,D_k\rangle-2\langle E_k,\mathsf G_k^0\rangle\big].
 \end{split}
 \tag{VMA11}
\]
The pure variable part is
\[
 \mathcal R_E(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}
      [\tfrac12\|W_k^E\|^2-2\langle E_k,D_k\rangle].
 \tag{VMA12}
\]
Consequently the exact original quantities satisfy
\(\mathcal R_{\rm rem}=\mathcal C+\mathcal R_E\) and
\(\mathcal R_{\rm curl}=\mathcal R_0+\mathcal C+\mathcal R_E\).
No cross term from RNI20 is omitted.

Write \(P_C^0=\bar B_k^0\) and \(P_C^B=B_C\), with \(k\) understood, and use the bilinear extension for the signed mark \(P^E=P^B-P^0\) **only as a difference**:
\[
 \mathcal J_{0E}=\mathcal J(P^0,P^B)-\mathcal J(P^0,P^0).
\]
The nonnegative-mark estimate is applied separately to these two terms. VMA9 gives
\[
 |\mathcal J_{0E}(t)|
 \le t\eta_t\,[\sqrt{\mathcal L_0(t)\mathcal L(t)}+\mathcal L_0(t)].
 \tag{VMA13}
\]
It is not applied directly to the signed centered mark.

The key exact identity is
\[
 \boxed{\qquad \mathcal C(t)=2\mathcal H'(t)-8\mathcal J_{0E}(t).\qquad}
 \tag{VMA14}
\]
For its complete coefficient check, \(\mathscr LV_k=-\mathsf G_k^0\) and \(\mathscr LE_k=-D_k\). The product rule gives
\[
 \mathscr L\langle V_k,E_k\rangle
 =-\langle\mathsf G_k^0,E_k\rangle-\langle V_k,D_k\rangle
       +\langle\nabla V_k,\nabla E_k\rangle.
\]
Polarizing the row-curl identity gives
\(\langle W_k^0,W_k^E\rangle
=2\langle\nabla V_k,\nabla E_k\rangle-8J_k(P^0,P^E)\)
by VMA8. Substitution proves VMA14 after taking the original actual expectation. This cancellation treats the two mass cross terms together with the curl cross term.

All finite-model Itô expectations and integrations used here are legitimate on every bounded finite time interval. There are finitely many component sets and fixed matrix entries; the ratios and their required derivatives have exponential-linear envelopes, since the finite zero-field \(\zeta_\Lambda\ge1\). The actual output is a finite Gaussian mixture. Cutoffs and dominated convergence justify the products and time differentiation. No such finite envelope is used as a uniform-in-volume bound.

## 4. A dimension-independent integrated absorption bound

At zero time \(a_k=1\), \(U_k=\bar B_k^0\), so \(E_k=0\) and \(\mathcal H(0)=0\). Cauchy–Schwarz in the original weighted root/output space gives
\[
 \mathcal H(T)\le
 \sqrt{\mathcal L_0(T)\mathcal L(T)}-\mathcal L_0(T).
\]
Integrating VMA14 and using VMA13 yields the sharper finite estimate
\[
 \begin{split}
 \int_0^T\mathcal C(t)\,dt
 \le&\ 2\sqrt{\mathcal L_0(T)\mathcal L(T)}-2\mathcal L_0(T)\\
 &+8\int_0^T t\eta_t
       [\sqrt{\mathcal L_0(t)\mathcal L(t)}+\mathcal L_0(t)]\,dt ,
 \qquad T\rho<1/4 .
 \end{split}
 \tag{VMA15}
\]
The sharper terminal expression vanishes at \(T=0\). There is no assumed sign of \(\mathcal H\) or of \(\mathcal C\).

For \(x,y\ge0\), \(2\sqrt{xy}-2x\le y/2\). Also VMA6 gives
\(\sqrt{\mathcal L_0\mathcal L}\le e^{(1+\rho)t}\mathcal L\) and
\(\mathcal L_0\le e^{2(1+\rho)t}\mathcal L\). Therefore the complete mixed block obeys
\[
 \boxed{\quad
 \int_0^T\mathcal C(t)\,dt
 \le \frac12\mathcal L(T)+\int_0^T d_\rho(t)\mathcal L(t)\,dt,\qquad
 d_\rho(t)=\frac{8t\rho^2}{1-4t\rho}
              [e^{(1+\rho)t}+e^{2(1+\rho)t}],
 \quad T\rho<1/4 .
 \quad}
 \tag{VMA16}
\]
For \(\rho\le1\) and \(T<1/4\), one may use the common coefficient
\(d_1(t)=8t(e^{2t}+e^{4t})/(1-4t)\).
It is locally integrable on \([0,1/4)\) and vanishes linearly at zero. It contains no observation count, rate sum, current-size moment, inverse root weight or static cut fee. The active \(\rho=0\) endpoint is absent; no normalized law is introduced there. The singular endpoint \(T\rho=1/4\) is not paid.

VMA16 is an **integrated** upper bound with a terminal absorption term. It does not assert the pointwise inequality \(\mathcal C(t)\le d_\rho(t)\mathcal L(t)\), an absolute bound for \(\mathcal C\), or a uniform \(O(t)\) estimate for the original \(\mathcal R_{\rm rem}\).

## 5. Exact remaining condition for this route

The old MC8 identity is \(\mathcal L'=\mathcal R_{\rm curl}+4\mathcal J(P^B,P^B)\), with
\(|\mathcal J(P^B,P^B)|\le t\eta_t\mathcal L\).
Using VMA6 and VMA16, the original \(\mathcal L(0)=1\) therefore gives the **unconditional reduction**
\[
 \boxed{\quad
 \frac12\mathcal L(T)
 \le 1+\int_0^T\mathcal R_E(t)\,dt
       +\int_0^T[b_{0,\rho}(t)+d_\rho(t)+4t\eta_t]\mathcal L(t)\,dt,
 \qquad T\rho<1/4 .
 \quad}
 \tag{VMA17}
\]
All three mixed terms have been paid at the price displayed; the sole unestimated term in this reduction is VMA12, the signed pure variable-mark mass/curl contribution.

For example, an **additional unproved** dimension-independent, locally integrable \(b_E\ge0\) satisfying
\(\int_0^T\mathcal R_E(t)\,dt\le\int_0^T b_E(t)\mathcal L(t)\,dt\)
for all \(T\) in a fixed interval would give
\[
 \mathcal L(T)\le
 2\exp\!\left(2\int_0^T
       [b_E(t)+b_{0,\rho}(t)+d_\rho(t)+4t\eta_t]\,dt\right).
 \tag{VMA18}
\]
This is a conditional Gronwall consequence, not a proved original-likelihood upper bound. The constant two is the cost of the deliberately absorbable terminal estimate; no limit \(\mathcal L(T)\to2\) is asserted.

For an exact link to RNI21–22, put
\(\widetilde B_k=\bar B_k-\bar B_k^0\),
\(\bar B_k=E_{\pi_{k,z}}B_C\),
\(K_k=\operatorname{Cov}_{\pi_{k,z}}(B_C,\omega_C)\),
\(K_{k,\ell}=\operatorname{Cov}_{\pi_{k,z}}(B_C,(d_C)_\ell)\),
and \(\pi_{k,z}=Q_kR_C^2/a_k\), always retaining the factor \(a_k\).
Then \(E_k=a_k\widetilde B_k\), \(D_k=a_k(\gamma_k\widetilde B_k+K_k)\), and
\[
 \begin{split}
 \mathcal A^E_{kij\ell}
 &= (\widetilde B_k)_{ij}(\widehat d_k)_\ell
     -(\widetilde B_k)_{i\ell}(\widehat d_k)_j
       +(K_{k,\ell})_{ij}-(K_{k,j})_{i\ell},\\
 \mathcal R_E(t)
 &=\frac8{T_0}\sum_kf_k^2E_{P_t}a_k^2
       [\|\mathcal A_k^E\|^2-\gamma_k\|\widetilde B_k\|_{\rm HS}^2
                               -\langle\widetilde B_k,K_k\rangle_{\rm HS}].
 \end{split}
 \tag{VMA19}
\]
This is only an algebraic expression of the **original** average, not a change of law. The \(-\gamma_k\|\widetilde B_k\|^2\) term is nonpositive; the other two terms have not been paid. At zero field \(\widetilde B_k=0\), \(\widehat d_k=0\), \(K_{k,\ell}=0\), so \(\mathcal R_E(0)=0\). This finite-model equality gives no uniform positive-time modulus. In particular \(D_k(0)=\operatorname{Cov}_{Q_k}(B_C,M_C)\) can be nonzero, exactly as RNI warned; it has not been discarded.

## 6. Source, formation and scope ledger

The operative predecessors are [RNI](root-covariance-inverse-moment-curl-reduction.md), its [author freeze](root-covariance-inverse-moment-curl-reduction-author-freeze.json), [one complete designated review](root-covariance-inverse-moment-curl-reduction-full-review.md) and [actual author reception](root-covariance-inverse-moment-curl-reduction-acceptance.md); [MC](peer_alb_upstream/mass-curl-likelihood-interface.md); and [AC v2](peer_alb_upstream/actual-pair-score-contraction-v2.md). Their actual identities and reading ranges are recorded in the new author freeze. This candidate has no mathematical input from another agent's forming candidate or review.

VMA9 is explicitly a two-mark application of the **existing AC15/MC6 proof**, using Hilbert–Schmidt Cauchy–Schwarz after restoring the actual masses. The contribution asserted here is its application to the signed difference by two legitimate nonnegative-mark terms, the combined product-rule cancellation VMA14, and the integrated mixed absorption/reduction VMA15–19. The original MC curl decomposition, RNI constant-mark result, GL/GM lower mass bound, FCM full-trace payment, OGM off-diagonal payment, and the older specified nonisolated-root score payment remain attributed to their original authors. No global priority claim is made.

The bounded duplication check covered the precise cached AC/MC/GL/FCM/OGM neighborhoods and the nonisolated-root main; its actual fresh reading depths are recorded separately from previous reading. No matching explicit mixed-block terminal-absorption statement was located in those checked ranges. This is not a claim about every peer file or later remote main. Source-session root names are not automatically this thread's parent.

The mathematical author formed and checked all VMA steps analytically. No mathematical program, simulation, numerical search or symbolic checker was run. Tools were used only for source reading, text and metadata. No other agent supplied VMA formulas, proof steps or repairs. All earlier frozen objects, repository/peer paths and remote refs are unchanged.

The variable-mark quadratic fee VMA12/19, general MC9, a general dimension-independent positive-time actual \(\mathcal L\), the moving deletion-Hessian tensor comparison, original infinite-volume laws and limits, original three-dimensional positive amplitude, and the all-real-Schwartz conformal scaling-limit problem remain unproved here. The finite result neither changes their definitions nor replaces those targets with a criterion's right-hand side.

