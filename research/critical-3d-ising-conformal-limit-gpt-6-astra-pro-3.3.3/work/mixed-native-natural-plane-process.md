# Mixed-source native processes at natural plane strengths

> 第84批采用（2026-10-08 UTC）：MNP1–MNP26 已通过 retained_profile_continuation 的[完整独立非作者审稿](review-mixed-native-natural-plane-process.md)。原冻结数学正文逐字保留；原单色 odd native 律、辅助源的原方差预算、同 SQ／固定有限强度及全记录先行的边界见[来源审计](../input/native-plane-and-extinction-source-audit.md)。

2026-10-08 UTC. Unit Ising 3.3.3. New author manuscript MNP, version 1. Authors: current_six_degree_continuation and root. This manuscript is separate from the immutable VPR author v1. An independent nonauthor review of MNP is pending; the ongoing VPR review is not a review of this successor.

The new conclusion is an actual native process estimate on every fixed finite interval of natural plane strengths, along the original same-SQ branch on which the original fourth deficit tends to zero. The native geometry still uses the original full Gaussian source \(w_R\). An auxiliary positive target \(a_R=w_R+B R\zeta_R\) pays the process drift without changing that geometry. The complete Gaussian observation includes every positive-rate coordinate, including coordinates already in the native hard record.

The arbitrary mixed-source native/augmented comparison is already [NA]'s theorem, not a new theorem here. The finite process inequalities are already [FNC]'s general-rate formulas, also used by [NPG]. The new input is their natural-plane auxiliary-target budget and their combination in the unchanged original experiment. No positive native lower bound, hard-plane recovery, or solution of the non-Gaussian conformal-limit problem is proved.

## 1. Original scale, plane, and experiments

Use the nearest-neighbor critical zero-field free Ising state on \(\mathbb Z^3\), and exactly the existing SQ integer radii admitted in the natural-plane source [PNP] and frozen VPR. Set
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_w=\sum_xw_R(x)\sigma_x,\quad
 V=E X_w^2,\quad \lambda=\sum_xw_R(x)G(0,x),\quad
 \delta=-\kappa_4(X_w)/(2V^2)\in[0,1].
 \tag{MNP1}
\]
The inherited bounds on that SQ are
\(V\asymp R^3\lambda\), \(cR^{3/2}\le\lambda\le CR^2\), and \(G*w_R\le\lambda\).
They are not replaced by assumptions on every real critical radius.

Let \(P=\{0\}\times\mathbb Z^2\). Fix either a nonzero nonnegative smooth compact profile \(\zeta\), or \(\zeta(z)=e^{-|z|^2/2}\), and extend \(\zeta_R(i)=\zeta(i_\parallel/R)\) by zero off \(P\). Retain the original natural calibration
\[
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\quad
 q_i=\zeta_R(i)/\lambda_\zeta,\quad
 \lambda_\zeta\asymp\lambda/R,\quad \sum_{i\in P}\zeta_R(i)\asymp R^2 .
 \tag{MNP2}
\]
Thus \(q=0\) off the plane, \(\|\sqrt qG\sqrt q\|=1\), and at each fixed \(R\), both \(\sum q_i\) and \(\sum\sqrt{q_i}\) are finite. A compact profile observes its positive patch; the Gaussian profile observes the full plane. The rates are never recalibrated after deletion or observation.

Fix a constant \(B\ge1\), independent of \(R\), and define
\[
 a=a_R=w_R+B R\zeta_R,\qquad X_a=\sum_i a_i\sigma_i,\qquad
 V_a=E X_a^2,\quad m_R=V_a/V .
 \tag{MNP3}
\]
This target is positive and summable. The normalization throughout the new estimates is the original \(V\), including in every auxiliary-source integral. No lower bound for a descendant variance \(V_{a,H}\) will be used.

There are three distinct geometries in the proof.

* The original native law \(Q_w^{\rm nat}\) chooses ordered marks \(x,y\) with mass \(w_R(x)w_R(y)G(x,y)/V\), samples one sourced current, and retains its complete marked odd-edge component \(S\), with its original record \(U\). Repeated marks cancel only in parity; an isolated marked root is retained. Positive even edges do not enlarge this odd component.
* The independent augmented law \(\mathcal Q_a\) chooses ordered marks with mass \(a_xa_yG(x,y)/V_a\), samples a sourced current and an independent vacuum on the same full domain, and retains their complete marked positive-union component \(C\), including internal integer counts. Its source is \(a\), not \(w_R\). Put \(M(C)=\sum_{i\in C}q_i\).
* The auxiliary deletion semigroup uses two fresh vacuum currents in the current genuine free remainder at each rooted deletion. It is connected to \(\mathcal Q_a\) by the marked Laplace identity, not by equality of these random sets.

The native and augmented records are independent of one another and of a fresh original spin/noise experiment. In this last experiment use the common Brownian channel
\[
 dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\qquad
 \mathcal G_t=\sigma(Y_i(s):q_i>0,\ 0\le s\le t),\qquad
 \mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S).
 \tag{MNP4}
\]
All positive-rate coordinates remain in both filtrations. The metadata \(U\) is independent of the new spins and noises; its role in spin conditioning is to specify \(S\). Conditional on \(U\), one still observes the actual spins on \(S\). There is no newly defined spin-current conditional prior.

Let
\[
 J_a(t)=E\left|E[X_a\mid\mathcal K_t]-E[X_a\mid\mathcal G_t]\right|^2 .
 \tag{MNP5}
\]

## 2. The conclusions and their exact scope

For the \(a\)-target, let \(\psi_a(t)\) be its unnormalized best linear residual variance from the original Gaussian channel, and put
\[
 \begin{split}
 h_a(t)&=\psi_a(t)/V,\qquad
 l_a(t)=m_R E_{\mathcal Q_a}e^{-tM},\qquad g_a(t)=h_a(t)-l_a(t),\\
 \mathcal A_a(t)&=E\operatorname{Var}(X_a\mid\mathcal G_t)/V,\\
 e_a(t)&=m_R E_{\mathcal Q_a}
   [e^{-tM}\chi^2(P_{C,t}\Vert P_{0,t})] .
 \end{split}\tag{MNP6}
\]
Here \(P_{0,t}\) is the actual original complete plane output; \(P_{C,t}\) uses the genuine free model on \(\mathbb Z^3\setminus C\), the same surviving channel, and pure noise on \(C\cap P\). These output laws depend on \(C,q,t\), not on the choice of target used to average \(C\).

**Auxiliary-target assertion.** There exist \(t_0>0,C<\infty\), depending only on \(B,\zeta\) and the existing SQ constants, such that
\[
 \begin{split}
 0\le g_a(t)
 &=\{h_a(t)-\mathcal A_a(t)\}+e_a(t)
 \le C t^2\delta^{1/68}\qquad(0\le t\le t_0).
 \end{split}\tag{MNP7}
\]
The exact nonnegative split holds at every fixed \(R,t<\infty\). On any branch in this same SQ with \(\delta_R\to0\),
\[
 \eta_R(T):=\sup_{0\le t\le T}g_a(t)\longrightarrow0
 \qquad\text{for every fixed }T<\infty .
 \tag{MNP8}
\]
No rate beyond the fixed small interval is asserted.

**Original-native assertion.** Define the already existing mixed physical defect
\[
 \delta_{w,a}
 =\frac{V V_a+2(E X_wX_a)^2-E(X_w^2X_a^2)}{2V V_a}.
 \tag{MNP9}
\]
It is the original two-sourced-current physical meeting probability, with all physical labels retained. Then for every fixed \(R,t<\infty\),
\[
 \frac{J_a(t)}V
 \le m_R(2\delta_{w,a}-\delta_{w,a}^2)+g_a(t).
 \tag{MNP10}
\]
On the same SQ tail,
\[
 0\le m_R(2\delta_{w,a}-\delta_{w,a}^2)
 \le C\delta^{1/17}.
 \tag{MNP11}
\]
In particular
\[
 k_R(T):=m_R(2\delta_{w,a}-\delta_{w,a}^2)+\eta_R(T)\to0,\qquad
 \sup_{t\le T}J_a(t)/V\le k_R(T).
 \tag{MNP12}
\]
For \(T\le t_0\), one can take
\(k_R(T)\le C\{\delta^{1/17}+T^2\delta^{1/68}\}\).

There is a constant \(\rho<\infty\), independent of the SQ radius, with \(q_i(Ga)_i\le\rho a_i\). Let
\[
 Z_j=V^{-1/2}\sum_i b_{j,i}\sigma_i,\qquad
 |\varphi(z)-\varphi(z')|\le\sum_{j=1}^k\ell_j|z_j-z'_j|,\qquad
 \sum_{j=1}^k\ell_j|b_{j,i}|\le L a_i .
 \tag{MNP13}
\]
Each \(b_j\) is absolutely summable at fixed \(R\); coordinates with \(\ell_j=0\) may be omitted. The fixed finite list may have signed coefficients; \(L\) is deterministic and uniform in \(R\). Write \(F=\varphi(Z_1,\ldots,Z_k)\) and
\(Z_F(t)=E[F\mid\mathcal K_t]-E[F\mid\mathcal G_t]\). The target \(X_a/\sqrt V\), all signed sources \(|b_i|\le Lw_R(i)\), and finite Lipschitz functions of Gaussian-envelope probes are included. Each such \(F\), up to an irrelevant additive constant, is bounded at every fixed \(R\).

**Process and response conclusion.** The actual continuous posterior versions satisfy
\[
 \boxed{
 E\sup_{0\le t\le T}|Z_F(t)|^2
 \le L^2(15+24\rho T+3\rho^2T^2)\,k_R(T)\longrightarrow0 ,
 }\tag{MNP14}
\]
and
\[
 \boxed{
 \int_0^T E\sum_iq_i
 \left\{\operatorname{Cov}(F,\sigma_i\mid\mathcal K_t)
       -\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t)\right\}^2dt
 \le L^2(1+2\rho T)k_R(T)\longrightarrow0 .
 }\tag{MNP15}
\]
These are, respectively, a time supremum inside the expectation and an unweighted time integral. Each \(T\) is fixed before the SQ limit. They do not assert pointwise convergence of a time derivative, a supremum over an uncountable target class, or an infinite-time estimate. The next sections prove the new budget and explicitly reuse the credited finite process mechanism.

## 3. Auxiliary fourth and genuine-domain budgets

The following exact-scope inputs are proved in immutable VPR v1, Sections 2–3, using PNP and the finite fourth comparison [CLK]16. For every fixed \(D\ge1\), let \(a^{(D)}=w_R+D R\zeta_R\). For every finite genuine induced descendant \(H\), with original \(V,\lambda,\delta,q\) retained,
\[
 \begin{gathered}
 0\le V_{a^{(D)},H}/V\le C_D,\qquad
 \sup_{i\in P}(G_Ha^{(D)})_i\le C_D\lambda,\qquad
 \|G_{H,P}q\|_{\infty\to\infty}\le C_\zeta,\\
 0\le-\kappa_{4,H}(X_{a^{(D)}})
       \le C_DV^2\delta^{1/17},\\
 V_{a^{(D)},H}E_{\mathcal Q_{a^{(D)},H}}\Gamma_{q,H}
       \le C_DV\delta^{1/68},\qquad
 \Gamma_{q,H}(C)=\sum_{i,j}q_iq_j
          [G_H(i,j)-G_{H\setminus C}(i,j)]^2 .
 \end{gathered}\tag{MNP16}
\]
All such products are undivided positive-source measures; a zero source variance means the zero measure. The observer can be restricted, and all repeated source/query coordinates remain in the sums.

For clarity, the two exponents do not come from assuming that an \(R\)-times plane source has a bounded bulk multiplier. The plane layer variable
\(T_R^m=R\sum_z\zeta(z/R)\sigma_{(m,z)}/\sqrt V\)
has a bounded sixth norm and
\(\|T_R^m-T_R^0\|_2\le C(|m|/R)^{1/4}\).
Averaging exactly \(2h+1\) layers bounds the positive coefficient envelope by \(C_D R/(h+1)\) times \(w_R/\sqrt V\). Fourth-kernel positivity and the \(L^2\)-sixth-moment expansion give
\[
 -\kappa_4(X_{a^{(D)}}/\sqrt V)
 \le C_D\{\delta[R/(h+1)]^4+(h/R)^{1/4}\}.
\]
Taking \(h=\lfloor R\delta^{4/17}\rfloor\) gives \(C_D\delta^{1/17}\). At \(h=0\) the layer error is exactly zero; at \(\delta=0\) this same choice gives zero. All four source slots, including terms with three and four plane factors, are covered. CLK16 then compares the zero-field fourth kernel in each genuine descendant to the original kernel. No higher-cumulant or signed-posterior monotonicity is used.

The unnormalized cutoff uses \(a_{\rm pl}=\lambda_\zeta/\sum\zeta_R\) and \(\mu=\zeta_R/\sum\zeta_R\). PNP gives \(G/a_{\rm pl}\le CK_R\), where \(K_R(i,j)=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}\), and \(\mu^{\otimes2}(K_R>L)\le CL^{-4/3}\). The exact NW first-response identity and \(a^{(D)}\ge R\zeta_R\) give, before division by \(V_{a^{(D)},H}\), an integrated first-loss bound \(C_D\delta^{1/17}\) and a pointwise mean bound \(C_D\). The square is at most \(C_D\{L\delta^{1/17}+L^{-1/3}\}\). Choosing \(L=\delta^{-3/68}\) gives MNP16. The local source variance cancels in this argument; no uniform lower bound for it is hidden in the cutoff.

For the drift condition, MNP16 with \(D=B\) and \(\lambda/\lambda_\zeta\le CR\) give on \(P\)
\[
 q_i(Ga)_i\le C_B R\zeta_R(i)\le\rho a_i .
\]
Off \(P\) the left side is zero. The same \(\rho\) works after genuine restriction and any finite observer restriction by covariance monotonicity. Also \(m_R\le C_B\).

Finally, negative fourth-kernel positivity and \(w_R\le a\) give
\[
 -\kappa_4(X_w,X_w,X_a,X_a)
 \le-\kappa_4(X_a)\le C_BV^2\delta^{1/17}.
\]
Since \(0\le\delta_{w,a}\le1\), multiplying \(2\delta_{w,a}\) by \(V_a/V\) proves MNP11. This multiplication cancels \(V_a\) exactly.

## 4. The \(a\)-target resolvent budget

Work first in a finite genuine induced critical lattice domain with finite observer and restricted source \(a\). Every zero-extended descendant uses this same restricted coefficient vector. For a covariance \(G_H\), let \(K_H=\sqrt qG_H\sqrt q\), \(F^a_H=G_Ha\), and
\[
 \begin{split}
 \psi^a_t(G_H)&=V_{a,H}
   -t(F^a_H)^{\mathsf T}\sqrt q(I+tK_H)^{-1}\sqrt qF^a_H,\\
 r^a_t(G_H)&=a-t\sqrt q(I+tK_H)^{-1}\sqrt qG_Ha .
 \end{split}\tag{MNP17}
\]
These are the exact finite quadratic minimization formulas; the spin prior need not be Gaussian. For a genuine deletion with \(G'=G_H-\Delta\), VPR21 is valid for this arbitrary target:
\[
 \psi^a_t(G')-\psi^a_t(G_H)
 =-(r^a_t)^{\mathsf T}\Delta r^a_t
 -t(\sqrt q\Delta r^a_t)^{\mathsf T}
     (I+t\sqrt qG'\sqrt q)^{-1}(\sqrt q\Delta r^a_t).
\]
It follows by reoptimizing at the old quadratic minimizer. The inverse lies between zero and the identity; \(\Delta\) is entrywise nonnegative but need not be positive semidefinite.

Choose \(t_0C_\zeta\le1/2\), using the row norm in MNP16. The plane Neumann series gives
\[
 \|(I+tG_{H,P}q)^{-1}F^a_{H,P}\|_\infty\le2C_B\lambda
 \quad(0\le t\le t_0).
\]
The coordinate formula for \(r^a_t\) has correction
\(-tq_i[(I+tG_{H,P}q)^{-1}F^a_{H,P}]_i\).
Choose a fixed \(B'>B\) so that this implies
\(|r^a_t|\le a^{(B')}\) in every descendant. No zero plane rate is divided out.

For a present root \(z\), let \(T_z\) delete its complete component in two fresh vacuum currents in the current domain; an absent root invokes the identity. Set \(\mathcal L_q=\sum_zq_z(T_z-I)\), \(P_t^q=e^{t\mathcal L_q}\), and \(\Delta_zF_i^d=(G_Hd-G_{H\setminus C_z}d)_i\). For this actual generator, VPR8 and the quadratic identity give
\[
 \mathcal L_q\psi^a_t=\partial_t\psi^a_t-t\mathcal R^a_t,\qquad
 0\le\mathcal R^a_t(H)
 \le\sum_{z,i}q_zq_iE_z^{00}[(\Delta_zF_i^{a^{(B')}})^2]
 =V_{a^{(B')},H}E_{\mathcal Q_{a^{(B')},H}}\Gamma_{q,H}.
 \tag{MNP18}
\]
The equality on the right is VPR11–12, derived from the exact NW two-visit identity with no extra factor two. The Markov transition resamples two vacua in the genuine remaining graph. Consequently MNP16 and the exact Duhamel identity give
\[
 0\le\psi^a_t(G_H)-P_t^qV_a(H)
 =\int_0^t(t-s)(P_s^q\mathcal R^a_{t-s})(H)\,ds
 \le C_B Vt^2\delta^{1/68}.
 \tag{MNP19}
\]
Only positivity of \(P_s^q\) propagates this bound; no nonpositive deletion difference is applied to a pointwise inequality. The exact marked duality is
\(P_t^qV_a(H)=V_{a,H}E_{\mathcal Q_{a,H}}e^{-tM}\).
The auxiliary \(B'\) law dominates the remainder only; the final transform still uses \(a\).

At fixed \(R\), first take free outer limits at fixed finite observer and source cutoffs, then remove source cutoffs, then complete the observer. [ID] gives the actual marked-record TV passage, including internal counts and all diagonal pairs. Covariances and the linear projections converge; the target tail is bounded by its deterministic \(\ell^1\) tail, and the missing mass by \(\sum_{i\notin I}q_i\). Thus MNP19 passes with the original denominator \(V\), proving the upper bound in MNP7.

The actual nonnegative split is the same finite signed-field identity as VPR27–30, for the target \(a\). Use the normalized finite partition
\(Z_H(h)=2^{-|H|}\sum_{\sigma_H}\exp(\sum_{e\subset H}J_e\sigma_e+\sum_{i\in H}h_i\sigma_i)\)
and \(a_C=Z_{H\setminus C}(0)/Z_H(0)\). Then
\[
 r_C(h)=Z_{H\setminus C}(h)/Z_H(h),\quad
 V_{a,H}\mathcal Q_{a,H}(C)=W_a(C)a_C^2,\quad
 \operatorname{Var}_h X_a=\sum_CW_a(C)r_C(h)^2,\quad
 D_{C,I}(t)=e^{tM_I(C)/2}r_C(h(t))/a_C .
 \tag{MNP20}
\]
The two-current weights \(W_a\) contain the ordered \(a\) coefficients, and
\(D_{C,I}=dP_{C,t,I}/dP_{0,t,I}\) uses the true original denominator. On finite observers, the Gaussian mixture majorant of VPR28 is uniform in the genuine domain at fixed \(R,t,I\), so it passes the current TV/outer limit. In the actual infinite \(\mathcal Q_a\) law, the increasing joint likelihood martingales obey
\[
 E_{\mathcal Q_a}E_{P_{0,t}}D_{C,I}(t)^2
 \le e^{t\sum q_i}<\infty .
\]
Indeed multiply the exact variance identity by \(e^{t\sum q_i}\), and use
\(E\operatorname{Var}(X_a\mid Y_I)\le V_a\).
This is a fixed-radius construction bound, not a uniform scale estimate. Joint \(L^2\) convergence, the uniform rate-tail bound, and conditional-expectation convergence prove
\(\mathcal A_a=l_a+e_a\) for the complete record. Projection onto all observations contains its closed linear span, so \(h_a-\mathcal A_a\ge0\). This proves the full MNP7 split without separately Gaussianizing either output law.

## 5. Every fixed finite natural strength

Here is the target modification in the exact spectral formula. At fixed \(R\) use positive bulk rates \(q_{b,i}=w_R(i)/\lambda\), and set
\[
 K_b=\sqrt{q_b}G\sqrt{q_b},\quad
 u_a=a/\sqrt{q_b},\quad v_a=K_b^{1/2}u_a,\quad
 D_R=\operatorname{diag}(q_i/q_{b,i}),\quad
 \mathsf B_R=K_b^{1/2}D_RK_b^{1/2}.
\]
The vector \(u_a\) is square summable: \(\sum a_i^2/w_R(i)<\infty\) at fixed \(R\), using compactness of \(\zeta\) or its specified Gaussian form. The multiplier \(D_R\) is bounded at that fixed radius although its supremum is of order \(R\). The \(A^*A/AA^*\) identity gives
\(\|\mathsf B_R\|=\|\sqrt qG_P\sqrt q\|=1\), without commutation.

The exact linear formula is [FP]18 (not FP16). Equivalently it follows directly from MNP17. Let \(\nu_R^a\) be the positive spectral measure at \(v_a\), divided by \(V\). Then
\[
 h_a(t)=\int_{[0,1]}(1+t\ell)^{-1}\nu_R^a(d\ell),\qquad
 \nu_R^a([0,1])=\|v_a\|^2/V=m_R\le C_B .
 \tag{MNP21}
\]
This is a finite measure, so no lower bound for its total mass is needed. A spectral atom at zero is allowed and retained. The NW singleton and two-visit identities (equivalently FP21–22), with the \(a\) endpoints unchanged, give
\[
 m_R E_{\mathcal Q_a}M
 =\frac{(F^a)^{\mathsf T}qF^a}{V}
 =\frac{\langle v_a,\mathsf B_Rv_a\rangle}{V}\le m_R,
 \qquad
 m_R E_{\mathcal Q_a}(M^2+\Gamma_q)
 =\frac{2\langle v_a,\mathsf B_R^2v_a\rangle}{V}\le2m_R .
 \tag{MNP22}
\]
All collisions of physical coordinates occur in these sums. Fixed-\(R\) passage uses \(M\le\sum q\) and \(\Gamma_q\le(\sum q)^2\), never as scale-uniform estimates.

The positive measures \(\omega_R^a=m_R\operatorname{Law}_{\mathcal Q_a}M\) are tight by MNP22 and have bounded total mass. From any same-SQ \(\delta_R\to0\) sequence select jointly weak limits of \(\omega_R^a\) and \(\nu_R^a\). They have the same limiting total mass. MNP7 identifies on \(0<t<t_0\) the Laplace transform of the first with that of the finite measure obtained by mapping \(\nu^a(d\ell)\operatorname{Exp}(1)(ds)\) through \((\ell,s)\mapsto\ell s\). Uniqueness of Laplace transforms identifies these finite measures for all positive \(t\), including the zero-total-mass case. The elementary proof uses analyticity for \(t>0\), followed by polynomial approximation after the change \(x\mapsto e^{-x}\), as in VPR Section 6 and FP.

Both \(h_a\) and \(l_a\) have Lipschitz constant at most \(C_B\) on \(t\ge0\), by MNP21–22. A bad sequence of \(t_R\in[0,T]\), followed by this joint weak extraction and a convergent time subsequence, would contradict that identification. This proves MNP8. The argument needs neither a growing-strength estimate from FP nor an exponential moment of \(\Gamma_q\).

## 6. The original mixed NA comparison and actual Gaussian gain

This section reuses [NA]1–9 and [NP]1/11–13; their mixed theorem already allows arbitrary nonnegative sources \(w,v\). In a finite graph, condition on the original native odd record with vertex set \(S\), and put \(D=H\setminus S\), \(s=V_{a,D}/V_a\). For an augmented complete inside record with component \(C\subset D\), write
\[
 A_S(C)=\frac{Z_{H\setminus C}/Z_H}{Z_{D\setminus C}/Z_D},\qquad
 B_S(C)=\prod_{e:C\leftrightarrow S}\operatorname{sech}J_e .
\]
Cancellation of the ordered source-current normalizers gives full/deleted inside-record density \(s A_S^2\). Switching the independent \(a\)-source pair on physical nonmeeting, with the first current's even crossing counts retained, gives \(s A_SB_S\). The even-subgraph insertion comparison gives \(0<A_S\le B_S\le1\). Thus, writing \(\mathfrak h_a(S)=\mathcal Q_a(C\cap S\ne\varnothing)\) and \(\rho_a(S)\) for the conditional physical meeting,
\[
 1-\mathfrak h_a(S)=sE A_S^2,\qquad
 1-\rho_a(S)=sE(A_SB_S),\qquad
 \mathfrak h_a(S)\le2\rho_a(S)-\rho_a(S)^2 .
 \tag{MNP23}
\]
The expectation here is under the genuine augmented \(a|D\) law. At \(V_{a,D}=0\), all positive \(a\) sites are in \(S\), and \(\mathfrak h_a=\rho_a=1\); there is no zero denominator. The factor \(s\) is never discarded before deriving the comparison. Averaging the original native law gives \(E\rho_a=\delta_{w,a}\), hence
\(E \mathfrak h_a(S)\le2\delta_{w,a}-\delta_{w,a}^2\).
Repeated endpoint marks and isolated roots are included. This is an existing theorem and proof, not a claim that two augmented components represent the physical defect.

The deterministic-pin signed-field proof of [NW]16 applies to \(X_a\) for any independent set \(S\), regardless of the source used to sample \(S\). In the actual \(\mu_h\), the conditional partition-ratio variance identity gives
\[
 \operatorname{Var}_h(E_h[X_a\mid\sigma_S])
 \le\sum_{C:C\cap S\ne\varnothing}W_a(C)r_C(h)^2 .
\]
When performing that identity in a field one cancels the fields inside \(C\) as well as its incident couplings; otherwise the ratio is not the genuine deleted one. Average the actual output and the independent original \(S_w\). Using MNP20 gives exactly
\[
 \frac{J_a(t)}V
 \le m_R E_{S_w,C\sim\mathcal Q_a}
   [1_{\{C\cap S_w\ne\varnothing\}}e^{-tM(C)}\Xi_C(t)],
 \qquad
 \Xi_C(t)=E_{P_{0,t}}D_C(t)^2\ge1 .
 \tag{MNP24}
\]
The two geometry marginals remain their original, independent laws. Split \(\Xi_C=1+(\Xi_C-1)\), drop the hit indicator only from the second nonnegative term, and use the exact damping. MNP23 pays the first term; MNP7 pays the second by \(e_a(t)\le g_a(t)\). This proves MNP10–12.

The full-source critical passage is the existing NA/NP Section 7 and ID passage: fixed endpoints first, free outer boxes, then summable endpoint mixtures. The endpoint cutoff error is \(1-V_{w|K}/V_w\), or \(1-V_{a|K}/V_a\), in its own unchanged pair mixture. A localization-only independent vacuum determines the native odd record only when the first-current parity is retained; union support alone is insufficient. Complete finite-component record TV and finite source tails pay the expectations. Adding geometry metadata independent of the new spin/noise sample does not change the spin posterior once \(S\) is fixed. For MNP24, the fixed-radius joint likelihood \(L^2\) construction in Section 4 also permits the independent bounded hit indicator; no likelihood lower bound uniform in \(R\) is required.

## 7. The credited general-rate finite process calculation

For completeness, retain the precise FNC mechanism with normalization \(V\), which can be any positive deterministic number in the following algebra. Let
\(m=E[X_a\mid\mathcal G_t]\), \(m^+=E[X_a\mid\mathcal K_t]\),
\(Z=m^+-m\), and \(d_i=E[\sigma_i\mid\mathcal K_t]-E[\sigma_i\mid\mathcal G_t]\).
Write \(c_i=\operatorname{Cov}(X_a,\sigma_i\mid\mathcal G_t)\) and
\(c_i^+=\operatorname{Cov}(X_a,\sigma_i\mid\mathcal K_t)\).

Conditional on \(U,\mathcal G_t\), the actual pin marginal is FKG, since the model retains nonnegative pair couplings and arbitrary real fields. Its pin-conditional means are increasing, so
\(R_{ij}=E[d_id_j\mid U,\mathcal G_t]\ge0\).
Moreover \(Z=\sum_i a_i d_i\). The inherited DSS normalized single-pin consequence [GN]9 gives \(0\le c_i,c_i^+\le (Ga)_i\); it is not a conclusion from FKG alone. One can obtain it by writing covariance as the binary-spin variance times its conditional plus/minus mean half-difference, applying DSS in the genuine graph with the other pins removed, and then using zero-field domain comparison. Pinned coordinates have zero covariance.

In the larger filtration's innovation Brownian motion, FNC13 is
\[
 dZ=\sum_i\sqrt{q_i}(c_i^+-c_i)d\widetilde B_i-\beta\,dt,
 \qquad \beta=\sum_iq_i c_i d_i .
\]
The smaller posterior is not a martingale in this larger filtration. Since \(q_ic_i\le\rho a_i\), the nonnegative entries of \(R\) give
\(0\le E(Z\beta)\le\rho J_a\) and \(E\beta^2\le\rho^2J_a\).
These are averaged statements, not \(|\beta|\le\rho|Z|\) pointwise.

For \(F\) in MNP13, the [NPR] ordered coupling at each actual pin history gives
\[
 E Z_F(t)^2\le L^2J_a(t)/V,\qquad
 |c_i^F|\le Lc_i/\sqrt V,\qquad
 |c_i^{F,+}|\le Lc_i^+/\sqrt V .
\]
It compares the same binary martingale jump for the positive target and the Lipschitz target; common mixed-sign pins are allowed. Taking absolute values of coefficients in the \(R_{ij}\) quadratic form gives
\(E\beta_F^2\le L^2\rho^2J_a/V\),
where \(\beta_F=\sum_iq_i c_i^F d_i\).
Itô and Cauchy–Schwarz therefore imply the unestimated FNC20 bound
\[
 \int_0^T E\sum_iq_i(c_i^{F,+}-c_i^F)^2dt
 \le\frac{L^2}{V}\left\{J_a(T)+2\rho\int_0^T J_a(t)dt\right\}.
 \tag{MNP25}
\]
The negative initial \(E Z_F(0)^2\) has only been discarded in this upper bound. Doob's factor four for the martingale part, the three-term square bound for initial/martingale/drift, and
\(\sup_{t\le T}|\int_0^t\beta_F ds|^2\le T\int_0^T\beta_F^2ds\)
give the other unestimated FNC formula
\[
 E\sup_{t\le T}|Z_F(t)|^2
 \le\frac{L^2}{V}\left\{3J_a(0)+12J_a(T)
       +(24\rho+3\rho^2T)\int_0^TJ_a(t)dt\right\}.
 \tag{MNP26}
\]
Inserting MNP12 only after the complete-record passage proves MNP14–15. This is an application of the already published general \(\rho\) mechanism, not a new filtering identity.

## 8. Fixed-radius process passage and the missing infinite-time estimate

The process inequalities first hold in finite genuine graphs, finite sources, and finite Gaussian/hard query sets. Choose source restrictions containing every finite query set; covariance monotonicity preserves \(q_iF_{a,H}(i)\le\rho a_i\) there. For signed target restrictions the same positive envelope is retained. Neither \(V\) nor \(q\) is recalibrated.

Crucially, MNP7–8 supply a complete-record damped error. They do not automatically bound every smaller Gaussian query by the same scale error: \(e^{-tM_I}\) increases when the query shrinks. No uniform finite-query analogue is assumed. Instead keep the genuine, unestimated \(J_{a,I}(0),J_{a,I}(T),\int J_{a,I}\) in MNP25–26. Complete all limits at fixed \(R,T\), and only then use MNP12.

Here are sufficient details of that passage. Fix finite rational times and finite target/source/observation restrictions. Finite pin patterns have positive probabilities by finite energy, and finite Gaussian mixture densities with the usual integrable Gaussian majorant pass the free outer limit. The respective original current record laws pass by the fixed-source/finite-component TV statements just described. At fixed \(R\), the deterministic \(\ell^1\) tails of \(a\) and of the envelope targets control all conditional-expectation errors; \(|X_a|\le\|a\|_1\) bounds the right-side gains without a scale-uniform constant.

In the original infinite experiment, increasing pin and output sigma-fields give \(L^2\) convergence of each posterior at each fixed time. The two gains need not be monotone in the Gaussian window. The bound \(J_{a,I}(t)\le\|a\|_1^2\) pays dominated convergence on \([0,T]\). For a finite time grid \(D\),
\[
 \left\|\max_{t\in D}|Z_{F,n}(t)|-\max_{t\in D}|Z_F(t)|\right\|_2
 \le\left(\sum_{t\in D}\|Z_{F,n}(t)-Z_F(t)\|_2^2\right)^{1/2}.
\]
This passes its expected square. Increase the rational grids, using monotone convergence/Fatou. Fixed-coordinate conditional covariances pass in \(L^2\); their fixed-radius bounded targets and \(\sum q_i<\infty\) pay the nonnegative covariance integral (or use Fatou after finite coordinate cutoffs).

The continuous versions needed here exist directly. At fixed \(R,T\),
\(\sum_i\sqrt{q_i}\sup_{t\le T}|B_i(t)|<\infty\) almost surely, because its mean is at most \(C\sqrt T\sum_i\sqrt{q_i}\).
The actual field \(h_i(t)=\sqrt{q_i}Y_i(t)\) is thus a continuous \(\ell^1\) path. Both posteriors are given by the corresponding original regular conditional spin law, without or with \((U,\sigma_S)\), reweighted by \(\exp(\sum_i h_i(t)\sigma_i)\). Its normalizer is at least \(e^{-\|h(t)\|_1}\). Bounded fixed-radius targets have continuous posterior paths, so the rational supremum equals the full time supremum. No uniform-in-time convergence of finite-window projections is asserted.

Only after these constructions does \(R\) tend on the same SQ branch with \(\delta_R\to0\), with \(T\) fixed. The full-bulk NPG argument for \(T\to\infty\) uses a bulk linear-MMSE tail. It cannot be transplanted to these plane rates: off-plane coordinates have zero precision, and MNP21 permits a zero spectral atom. Thus no all-half-axis process conclusion or comparison with completely revealed plane spins is obtained.

## 9. Provenance, boundary, and next target

The mixed-source theorem and its exact normalization belong to NA, with the NP native prediction/full-source interface. NW supplies the deterministic-pin signed-field hit bound and actual likelihood formula. NPR supplies the ordered positive-target pin contraction. GN9 supplies the stated DSS covariance consequence. FNC supplies the full general-rate finite process estimates, and NPG explicitly separates these finite formulas from its special full-bulk large-time argument. All these sources are credited as existing results.

VPR supplies the genuine natural-plane unnormalized fourth/cutoff budget and the target-independent finite deletion algebra. Its author v1 is cited by exact frozen identity in the ledger, and remains unchanged. This agent and root are its authors. Its independent review was ongoing during this successor's source work; a disclosed reference-only correction maps the VPR prose's FP16 linear citation to canonical FP18, with visits FP21–22. This successor uses the correct labels and its own displayed quadratic proof.

The new steps here are the \(a_R\)-target extension with a larger signed-resolvent envelope and original \(V_w\) normalization, the finite-measure spectral continuation for that target, and the resulting original \(S_w\) natural-plane process/covariance conclusion after the full-record limit. Root supplied the mixed-native/auxiliary-target direction and the suggested connection to the already general FNC process. Current_six_degree_continuation read and reconstructed the source interfaces, verified the existing mixed normalizers, completed the target and limit arguments, and wrote this manuscript. Both are authors; neither can supply its independent nonauthor review.

This agent's earlier authorship of ID, IHR, CT and VPR, and earlier independent reviews of DO, SHF, DX and FP, remain distinct historical roles. No ancestor review is counted again. The bounded source comparison does not claim a repository-wide or literature-wide priority search. No peer, earlier frozen object, tree, ref or Forum message is changed by this work; no numerical experiment is used.

A useful remaining sufficient target is a uniform positive lower bound, in this very original natural-plane/native experiment, for one quantity covered by MNP14 or MNP15 at a fixed \(T\). Such a lower bound would contradict the stipulated \(\delta_R\to0\) branch. It is not proved here. The same-SQ restriction, the original variance normalization versus the original question's fixed pure-power normalization, field-law uniqueness, and complete conformal covariance all remain separate obligations.

[NA]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[NAR]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision-review.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/nonlinear-prediction-response.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[GN]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-gain-response.md
[FNC]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/fixed-dose-native-collapse.md
[NPG]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-process-globalization.md
[PNP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[FP]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-output-and-occupation-resolvents.md
