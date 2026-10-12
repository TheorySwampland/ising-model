# Soft cut fields and the original actual Gram fee

Unit **Ising 3.3.9**. Date **2026-10-12 UTC**. Sole mathematical author **/root/repeated_sector_bounds**. Candidate **SCF-author-v1**, with zero independent mathematical reviews at author freeze. This is a new manuscript. CBG, CIG, BIP, their historical checkpoints and all earlier source objects remain unchanged.

**Finite result.** Keep the original finite zero-field ferromagnet, every source and observation coordinate, the original sourced-plus-vacuum component law and its one-power Gram probability. For a deterministic deletion set \(C\), remove only its crossing couplings in an explicitly auxiliary prior. At each endpoint of a removed edge, add half the sum of its original removed couplings as a positive field. Four times the squared norm of that prior's weighted mean is a sufficient fee for the same original actual likelihood:
\[
 \mathscr E_C
   =4\sum_i q_i\big(E_{\mathrm{cut},\,b_C/2}\sigma_i\big)^2,
 \qquad
 E_{P_t}R_C^p\le e^{p(p-1)t\mathscr E_C/2}
 \quad(p\ge1).
\]
Consequently, with the same output for both deletion factors,
\[
 \mathcal L(t)\le E_{\Pi_0}
       e^{3t(\mathscr E_C+\mathscr E_D)}.
\]
The new sufficient fee is no larger than the earlier CIG linear cut-interaction fee. It also has a finite entropy bound. A canonical full-positive star family shows a strict distinction under the **full original Gram average**: the CIG linear fee and BIP hard-boundary profile fee both diverge at every fixed positive time, whereas this finite-field fee tends to one after exponentiation and averaging. The original actual mass on that forest family was already paid by GL; no new forest theorem or actual-mass counterexample is claimed.

This manuscript does not bound its remaining exponential fee for general finite graphs or the original three-dimensional critical model. It does not control the moving fourth tensor. The original all-real-Schwartz non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The original finite law and all normalization factors

Let \((V,E,J)\) be a finite loopless graph with finite pair couplings \(J_e\ge0\), and let \(P_0\) be its original free zero-field Ising prior. Keep \(w_i\ge0\), \(q_i\ge0\), and define
\[
 X=\sum_iw_i\sigma_i,\qquad s_i=\sqrt{q_i}\sigma_i,\qquad
 Q=\operatorname{diag}(q_i),\qquad G_0(i,j)=E_0\sigma_i\sigma_j,
\]
\[
 F_k=\sum_xw_xG_0(x,k),\qquad f_k=\sqrt{q_k}F_k,\qquad
 A=\sqrt QG_0\sqrt Q,\qquad \rho=\|A\|_{\mathrm{op}}.
 \tag{SCF1}
\]
The adapted class retains \(q_iF_i\le w_i\), and a claimed full-space cap \(\rho\le1\) is imposed explicitly. The deterministic deletion estimate below uses the actual finite \(\rho\), without requiring adaptation. Its comparison does not adjust rates, renormalize the source or discard zero-rate spins. An active root means \(f_k>0\). A raw zero channel is not normalized.

Here are the existing RP/CBG current definitions in the notation used throughout. For an induced free graph \(U\), write
\[
 Z_U(0)=2^{-|U|}\sum_{\sigma_U}
       \exp\!\left(\sum_{e\subset U}J_e\sigma_e\right).
\]
Let \(W_{xk}(C)\) be the sum of two original current weights on the induced graph \(C\), with odd sources \((\{x\}\triangle\{k\},\varnothing)\), whose positive union is connected on all vertices of \(C\) and contains its marked endpoints. Each current weight is \(\prod_e J_e^{n_e}/n_e!\). With the singleton connected-component convention,
\[
 \widehat Q_{xk}(C)=W_{xk}(C)
       \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2,
 \quad
 \sum_C\widehat Q_{xk}(C)=G_0(x,k),\qquad
 Q_k(C)=\frac{\sum_xw_x\widehat Q_{xk}(C)}{F_k}
 \quad(F_k>0).
 \tag{SCF2}
\]
Thus the original endpoint prior is \(w_xG_0(x,k)/F_k\), followed by a sourced-plus-vacuum current pair and its complete root component. If \(x=k\), parity cancels but the physical root remains marked. Every supported \(C\) is connected and contains \(k\). No independent connected-set prior or single-current law is substituted.

Extend complement kernels by zero on all deleted coordinates. The original initial Gram identities are
\[
 B_C=\sqrt Q(G_0-G_0^{V\setminus C})\sqrt Q,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}},
\]
\[
 T_0=\sum_{i,j,k}\kappa_{4,0}(X,s_i,s_j,s_k)^2
     =4\sum_k f_k^2\|E_{Q_k}B_C\|_{\mathrm{HS}}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{SCF3}
\]
GKS domain comparison gives entrywise \(0\le B_C\le A\), hence \(g_k\ge0\). At an active root, \(B_C(k,k)=B_D(k,k)=q_k>0\), so \(g_k(C,D)\ge q_k^2\) and \(T_0>0\). The displayed \(\Pi_0\) is a probability with **one power of \(g_k\)** and the complete original \(T_0\). This is not a positive-semidefinite ordering of deletion matrices.

For an induced free domain \(U\), let
\[
 \zeta_U(z)=E_{U,0}
        \exp\!\left(\sum_{i\in U}\sqrt{q_i}z_i\sigma_i\right),
 \quad \zeta_\varnothing=1,\qquad
 R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)}.
\]
The sole original actual output and the quantity to be bounded are
\[
 z(t)=ts+W(t),\qquad
 h_i(t)=\sqrt{q_i}z_i(t)
       =tq_i\sigma_i+\sqrt{tq_i}Z_i,
\]
\[
 N_{CD}(t)=E_{P_t}R_C(z(t))^2R_D(z(t))^2,\qquad
 \mathcal L(t)=E_{\Pi_0}N_{CD}(t).
 \tag{SCF4}
\]
One original \(P_0\) spin sample supplies every signal coordinate. \(W\) is an independent standard Brownian vector; the expression with \(Z\) is its fixed-time form. The actual folded amplitude/sign experiment is the pushforward of this same output. Neither signs nor amplitudes are independently resampled here.

Let \(p_t\) be the actual full output density. Let \(p^0_{C,t}\) be the density whose signal has the original induced-complement prior, with pure noise on \(C\). Constant signal norms give, for \(t>0\),
\[
 \frac{p^0_{C,t}}{p_t}=e^{tM_C/2}R_C,\qquad
 M_C=\sum_{i\in C}q_i,\qquad
 N_{CD}(t)=e^{-t(M_C+M_D)}
      \int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \tag{SCF5}
\]
The original third inverse power remains present. At \(t=0\), all ratios and \(N_{CD}\) equal one. The two factors in SCF5 use the same observation, not two independent outputs.

## 2. The auxiliary finite cut field

Fix an arbitrary deterministic \(C\subseteq V\); it need not be a supported component. Use
\[
 \delta C=\{ij\in E:i\in C,\ j\notin C\},\qquad
 b_C(i)=\sum_{\substack{e\in\delta C\\e\ni i}}J_e,\qquad
 \mathcal B_C=\{i:b_C(i)>0\}.
 \tag{SCF6}
\]
The set \(\mathcal B_C\) contains incident vertices on **both** sides of the cut; it is distinct from the complement boundary \(B(C)\) used in CBG/BIP, from the matrix \(B_C\), and from any weighted component mass.

Denote by \(\mu_{\mathrm{cut},h}\) the Ising law on the **same full vertex set**, with only the crossing couplings set to zero and with real external fields \(h\). This auxiliary prior leaves all source and observation coordinates in place. Its zero-field law is the product of the original induced free priors on \(C\) and \(V\setminus C\). Define
\[
 v_C(i)=2\sqrt{q_i}\,E_{\mathrm{cut},\,b_C/2}\sigma_i,\qquad
 \mathscr E_C=\|v_C\|^2
       =4\sum_iq_i\big(E_{\mathrm{cut},\,b_C/2}\sigma_i\big)^2.
 \tag{SCF7}
\]
The mean is nonnegative by field monotonicity and spin flip. Its finite field records the actual crossing strengths. No boundary coordinate is hard-pinned in SCF7.

The primary input is Ding–Song–Sun, Theorem 1.1 and Corollary 1.3 [DSS]. In particular, on the fixed cut graph, at every real field,
\[
 0\le\operatorname{Cov}_{\mathrm{cut},h}(\sigma_i,\sigma_j)
       \le G_{\mathrm{cut}}(i,j)\le G_0(i,j),\qquad
 \log E_{\mathrm{cut},0}e^{a\cdot s}
       \le \frac{\rho}{2}\|a\|^2 .
 \tag{SCF8}
\]
The first lower bound is FKG, and the last correlation comparison is zero-field GKS with the removed nonnegative couplings restored. For the sub-Gaussian assertion, at every real tilt the covariance quadratic form in a vector \(a\) is bounded by \(|a|^{\mathsf T}A|a|\le\rho\|a\|^2\). Integrate the logarithmic moment generating function twice from the centered zero-field law. This uses an operator norm bound, not covariance Loewner ordering or monotonicity along a mixed-sign field ray.

## 3. A score comparison by finite heat-bath order

For every real field vector \(h\), the original full and cut laws obey
\[
 \mu_{\mathrm{cut},\,h-b_C}\preceq
 \mu_{\mathrm{full},h}\preceq
 \mu_{\mathrm{cut},\,h+b_C}.
 \tag{SCF9}
\]
Here the order is the usual coordinatewise stochastic order on spins. A direct finite proof avoids any unsupported monotonicity in mixed-field couplings. Suppose first that a full configuration dominates a lower cut configuration. The full noncrossing local-field sum at an updated site is at least the cut sum, and the additional crossing sum is at least \(-b_C(i)\). Its conditional plus probability is therefore at least that of the lower cut law. Similarly, if an upper cut configuration dominates a full configuration, its noncrossing sum is at least the full noncrossing sum, and its deterministic extra field \(b_C(i)\) dominates the full crossing sum. Use the same uniformly selected update location and uniform random number in each pair of heat-bath chains. The orders persist. Since every coupling and field is finite, each marginal chain has a unique stationary finite-state law. A subsequential limit of Cesàro averages of the coupled laws is a stationary coupling with these marginals and the required order. This proves SCF9. It is not an order on current supports.

Write \(m_{\mathrm{cut}}(h)=E_{\mathrm{cut},h}\sigma\) in unweighted coordinates. On the fixed cut graph, apply DSS Theorem 1.1 with nonnegative perturbation \(b_C/2\), first at background \(h+b_C/2\), then at \(h-b_C/2\). Spin flip and ordinary field monotonicity give entrywise
\[
 0\le m_{\mathrm{cut}}(h+b_C)-m_{\mathrm{cut}}(h)
       \le2m_{\mathrm{cut}}(b_C/2),
\]
\[
 0\le m_{\mathrm{cut}}(h)-m_{\mathrm{cut}}(h-b_C)
       \le2m_{\mathrm{cut}}(b_C/2).
 \tag{SCF10}
\]
All fields in these two applications are finite; there is no limiting boundary convention to check. SCF9 places the full mean between the same two cut means. It follows that
\[
 |E_{\mathrm{full},h}s_i-E_{\mathrm{cut},h}s_i|\le v_C(i),
 \qquad
 \|E_{\mathrm{full},h}s-E_{\mathrm{cut},h}s\|^2
       \le\mathscr E_C
 \quad\text{for every real }h.
 \tag{SCF11}
\]
This is a comparison of posterior score vectors for a specific cut comparator. It does not replace the original prior by a cut prior in the quantity being estimated.

## 4. The same original actual likelihood and common-output average

Let \(p^{\mathrm{cut},C}_t\) be the output density of the auxiliary cut prior with **all** original signal coordinates retained. Both it and \(p_t\) have squared signal norm \(\sum_iq_i\). Their common Gaussian factor and norm correction cancel:
\[
 \ell_C(t,z)=\frac{p^{\mathrm{cut},C}_t(z)}{p_t(z)}
      =\frac{\zeta_C(z_C)\zeta_{V\setminus C}(z_{V\setminus C})}
                   {\zeta_V(z)}
      =\zeta_C(z_C)R_C(z)\ge R_C(z)>0.
 \tag{SCF12}
\]
The last inequality is Jensen and the zero mean of the free zero-field prior on \(C\), so it holds at every real observation vector, with arbitrary signs. The density \(p^{\mathrm{cut},C}_t\) here is different from the deleted-noise density \(p^0_{C,t}\) in SCF5. This exact cut-output construction is the earlier CIG mechanism; it is restated and proved here rather than being inferred from an unreceived review.

Use the original output filtration. If
\[
 \Delta_C(t)=E_{\mathrm{cut},h(t)}s-E_{\mathrm{full},h(t)}s,
 \qquad
 d\mathcal W(t)=dz(t)-E_{\mathrm{full},h(t)}s\,dt,
\]
then the actual innovation \(\mathcal W\) is Brownian under the original observation law, and
\[
 d\log\ell_C=\Delta_C\cdot d\mathcal W
                      -\tfrac12\|\Delta_C\|^2dt,\qquad
 \|\Delta_C(t)\|^2\le\mathscr E_C.
 \tag{SCF13}
\]
For a direct verification, each finite-mixture density relative to Wiener measure is \(E\exp(s\cdot z-\tfrac12t\|s\|^2)\). Its logarithmic differential is its posterior mean times \(dz\), minus half the squared posterior mean times \(dt\). Subtract the two logarithms and then substitute the original innovation. Finite bounded signals justify the filtering identity, including zero-rate coordinates.

For \(p\ge1\), the quadratic variation of the stochastic integral \(p\int_0^t\Delta_C\cdot d\mathcal W\) is at most \(p^2t\mathscr E_C\). Its stochastic exponential is a mean-one martingale by bounded Novikov. Therefore
\[
 \begin{aligned}
 E_{P_t}\ell_C^p
 &=E_{P_t}\!\left[
  \exp\!\left(p\int_0^t\Delta_C\cdot d\mathcal W
                  -\frac{p^2}{2}\int_0^t\|\Delta_C\|^2du\right)
  \exp\!\left(\frac{p(p-1)}2\int_0^t\|\Delta_C\|^2du\right)
             \right]\\
 &\le \exp\!\left(\frac{p(p-1)}2t\mathscr E_C\right).
 \end{aligned}
 \tag{SCF14}
\]
The exponential inequality uses \(p(p-1)\ge0\). There is no stopping-time remainder or change to the actual expectation. Combining with SCF12 proves
\[
 \boxed{\quad E_{P_t}R_C^p
          \le e^{p(p-1)t\mathscr E_C/2},
          \qquad p\ge1,\quad t\ge0.\quad}
 \tag{SCF15}
\]
For fixed \(C,D\), Cauchy–Schwarz at \(p=4\) is under the same \(P_t\). Only afterward do we take the unchanged original Gram average:
\[
 N_{CD}(t)\le
       (E_{P_t}R_C^4)^{1/2}(E_{P_t}R_D^4)^{1/2}
       \le e^{3t(\mathscr E_C+\mathscr E_D)},\qquad
 \boxed{\quad \mathcal L(t)\le E_{\Pi_0}
                  e^{3t(\mathscr E_C+\mathscr E_D)}.\quad}
 \tag{SCF16}
\]
Thus every factor of SCF5 and SCF3 has been retained. The cut law serves only as a named likelihood comparator.

## 5. Linear comparison and finite entropy saturation

Integrate the covariance bound SCF8 from zero to \(b_C/2\), componentwise:
\[
 0\le2m_{\mathrm{cut}}(b_C/2)
       \le G_{\mathrm{cut}}b_C\le G_0b_C.
 \tag{SCF17}
\]
All entries and weights in this inequality are nonnegative. Squaring coordinatewise and summing gives
\[
 \mathscr E_C\le
       b_C^{\mathsf T}G_{\mathrm{cut}}QG_{\mathrm{cut}}b_C
       \le K_C,\qquad
 K_C:=b_C^{\mathsf T}G_0QG_0b_C.
 \tag{SCF18}
\]
The \(K_C\) on the right is exactly the earlier CIG fee. SCF16 improves that sufficient fee without increasing its time constant. This is an inequality between finite fees; it does not turn a previously unbounded average into a bounded one for all graphs.

For a second bound, let
\[
 \mu_C=\mu_{\mathrm{cut},0},\qquad
 \nu_C=\mu_{\mathrm{cut},b_C/2},\qquad
 D_C^+=D_{\mathrm{KL}}(\nu_C\Vert\mu_C).
 \tag{SCF19}
\]
All finite-state probabilities are positive. The entropy variational inequality and SCF8 imply, for every real \(a\),
\[
 D_C^+\ge a\cdot E_{\nu_C}s-\log E_{\mu_C}e^{a\cdot s}
       \ge a\cdot E_{\nu_C}s-\frac{\rho}{2}\|a\|^2 .
\]
Indeed, Jensen applied under \(\nu_C\) to the reciprocal density times \(e^{a\cdot s}\) proves the first inequality. Optimize in \(a\) when \(\rho>0\); since \(\mathscr E_C=4\|E_{\nu_C}s\|^2\), this yields
\[
 \mathscr E_C\le8\rho D_C^+.
 \tag{SCF20}
\]
If \(\rho=0\), then all \(q_i=0\) and the same assertion is immediate. This elementary entropy estimate is not a new general transport or concentration theorem.

To bound \(D_C^+\), put \(U_C(\sigma)=\tfrac12 b_C\cdot\sigma\) in this paragraph only and
\(\psi(u)=\log E_{\mu_C}e^{uU_C}\). This is an auxiliary scalar field observable. For the tilt \(\nu_u\) of \(\mu_C\),
\[
 D_{\mathrm{KL}}(\nu_u\Vert\mu_C)=u\psi'(u)-\psi(u),\qquad
 \frac{d}{du}D_{\mathrm{KL}}(\nu_u\Vert\mu_C)
             =u\,\operatorname{Var}_{\nu_u}(U_C)\ge0
 \quad(u\ge0).
 \tag{SCF21}
\]
If \(\mathcal B_C\ne\varnothing\), the maximum of \(U_C\) is attained precisely when all spins in \(\mathcal B_C\) are plus. Finite-state summation shows that \(\nu_u\) tends to \(\mu_C(\cdot\mid\sigma_{\mathcal B_C}=+)\), and that its entropy tends to \(-\log\mu_C(\sigma_{\mathcal B_C}=+)\). The gap from the maximal value is strictly positive off this event, so the residual term \(u(\psi'(u)-\max U_C)\) tends to zero. FKG and the fair zero-field marginal at each site give \(\mu_C(\sigma_{\mathcal B_C}=+)\ge2^{-|\mathcal B_C|}\). Monotonicity from \(u=1\) to infinity therefore proves
\[
 \mathscr E_C\le8\rho D_C^+
      \le8\rho\log\frac1{\mu_C(\sigma_{\mathcal B_C}=+)}
      \le8\rho|\mathcal B_C|\log2,\qquad
 \mathscr E_C\le\min\{K_C,8\rho|\mathcal B_C|\log2\}.
 \tag{SCF22}
\]
If \(\mathcal B_C=\varnothing\), all these quantities are zero. The infinite auxiliary field is used only to bound the entropy of the **finite** field in SCF19; neither an original coupling nor an actual observation is replaced by that limit.

## 6. A canonical full-positive calibration under the original Gram probability

Consider the star on center \(0\) and leaves \(1,\ldots,n\), \(n\ge2\), with
\[
 a_n=\tanh J_n=n^{-1/2},\qquad
 J_n=\operatorname{atanh}(n^{-1/2}),\qquad w_i=1.
\]
Conditioning independent leaves on the fair center gives \(G_0(0,i)=a_n\), \(G_0(i,j)=a_n^2\) for distinct leaves, and diagonal entries one. Thus
\[
 F_0=1+na_n=1+\sqrt n=:\lambda_n,\qquad
 F_i=1+a_n+(n-1)a_n^2,\qquad
 q_i=q_n:=1/\lambda_n.
 \tag{SCF23}
\]
These are the canonical original rates \(q_i=w_i/\max_jF_j\): indeed \(F_0-F_i=(n-1)a_n(1-a_n)\ge0\). Every source and rate is positive, \(q_iF_i\le w_i\), and \(A_n=q_nG_0\) is a symmetric nonnegative matrix with every row sum at most one. Consequently,
\[
 \rho_n\le1,\qquad
 \sum_iq_i=(n+1)q_n\ge\tfrac12\sqrt n\longrightarrow\infty.
 \tag{SCF24}
\]
The elementary tree correlation formulas and the row-sum norm bound are existing finite facts, not new Ising results.

Fix the original root \(k=0\) and \(C_*=\{0\}\). Its only possible endpoint is the repeated endpoint \(x=0\). The two currents inside the singleton are zero, \(Z_V(0)=(\cosh J_n)^n\), and \(Z_{V\setminus C_*}(0)=1\). The exact raw factorization SCF2 gives
\[
 Q_0(C_*)=q_n(\cosh J_n)^{-2n}
        =q_n(1-1/n)^n=:q_nu_n,\qquad
 f_0^2=1/q_n,\qquad g_0(C_*,C_*)\ge q_n^2.
 \tag{SCF25}
\]
This is a positive atom of the full original current law, with the repeated root retained. To lower-bound its original Gram probability, first retain the complete normalization:
\[
 \begin{aligned}
 T_0
 &\le4\Big(\sum_k f_k^2\Big)\operatorname{tr}(A_n^2)
 \le\frac{4(n+1)^2}{q_n},\\
 \Pi_0(0,C_*,C_*)
 &=\frac{4f_0^2Q_0(C_*)^2g_0(C_*,C_*)}{T_0}
 \ge\frac{q_n^4u_n^2}{(n+1)^2}
 \ge\frac{e^{-4}}{64n^4}.
 \end{aligned}
 \tag{SCF26}
\]
For the first line use entrywise \(0\le E_{Q_k}B_C\le A_n\), \(\sum_k f_k^2=\sum_kq_nF_k^2\le(n+1)/q_n\), and \(\operatorname{tr}(A_n^2)\le n+1\). No individual \(B_C\) is declared positive semidefinite. For the last inequality use \(q_n\ge1/(2\sqrt n)\), \((n+1)^2\le4n^2\), and \(u_n\ge e^{-2}\), the last following from \(\log(1-x)\ge-x/(1-x)\) at \(x=1/n\).

For this atom the crossing-strength vector is \(b_C(0)=nJ_n\) and \(b_C(i)=J_n\). Let \(\Gamma(C)\) denote the BIP hard-boundary profile, precisely
\(\sum_iq_i(E_0[\sigma_i\mid\sigma_{B(C)}=+])^2\), where \(B(C)\) is the physical complement boundary. All \(n\) leaves belong to \(B(C_*)\). Nonnegative correlations, \(J_n\ge a_n\), and the pinned leaf coordinates imply
\[
 K_{C_*}\ge q_n(nJ_n)^2\ge q_nn\ge\tfrac12\sqrt n,\qquad
 \Gamma(C_*)\ge nq_n\ge\tfrac12\sqrt n.
 \tag{SCF27}
\]
At every fixed \(t>0\), SCF26 therefore gives the **actual original averaged** divergences
\[
 E_{\Pi_0}e^{3t(K_C+K_D)}
       \ge\frac{e^{-4}}{64n^4}e^{3t\sqrt n}\longrightarrow\infty,
\]
\[
 E_{\Pi_0}e^{(26t+4\rho_nt^2)(\Gamma(C)+\Gamma(D))}
       \ge\frac{e^{-4}}{64n^4}e^{26t\sqrt n}\longrightarrow\infty.
 \tag{SCF28}
\]
The second line concerns the defined BIP profile itself, not just its cardinality bound. Thus neither of these particular fees has a graph-uniform small-positive-time payment over the full finite adapted class. Neither predecessor claimed that payment. These are divergent **upper-bound costs**, not divergent actual pair masses or a divergent \(\mathcal L\).

Now evaluate the new soft fee on every supported component. Every connected vertex set in a star either contains the center and \(m\) leaves, or is a singleton leaf. In the first case the cut graph is the retained \(m\)-star plus \(n-m\) isolated leaves. Its field is \((n-m)J_n/2\) at the center, zero on the retained leaves, and \(J_n/2\) on each outside leaf. In the singleton-leaf case, the detached leaf and the remaining center each receive field \(J_n/2\). Conditional summation on these actual cut graphs gives
\[
 \frac{\mathscr E_C}{4q_n}
 =\begin{cases}
 (1+ma_n^2)\tanh^2((n-m)J_n/2)
       +(n-m)\tanh^2(J_n/2),&0\in C,\ |C|=m+1,\\[2mm]
 \tanh^2(J_n/2)\{2+(n-1)a_n^2\},&C\text{ is a singleton leaf}.
 \end{cases}
 \quad\le3.
 \tag{SCF29}
\]
Indeed \(ma_n^2\le1\), \(n\tanh^2(J_n/2)\le na_n^2=1\), and the second brace is at most three. The full component has exactly zero cost. These cases include every complete sourced-plus-vacuum root component, for every possible root and endpoint; they are not a typical-component approximation.

It follows under the full original probability, with no normalization estimate now required, that
\[
 1\le E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}
       \le e^{72q_nt}\le e^{72t},\qquad
 E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}
       \longrightarrow1
 \quad\text{for each fixed }t\ge0.
 \tag{SCF30}
\]
The same squeeze is uniform on every compact time interval. The sum of observation rates diverges by SCF24, so this is not a hidden bounded-total-rate argument.

GL already proves \(\mathcal L(t)\le1\) on these forests at all finite times. Also the explicitly defined ordered off-diagonal fee of OGM is \(S_{\mathrm{off},n}=q_n^2(3-1/n)\to0\): the ordered center-leaf contributions total \(2na_n^2=2\), and the ordered distinct-leaf contributions total \(n(n-1)a_n^4=1-1/n\). No old forest or OGM mass payment is being reclassified as new. KH/APM's earlier star and weak-connection mechanisms concern bad actual individual-pair likelihoods and retain their priority. The present calibration instead separates sufficient fees under the original full Gram average.

## 7. Original-model scope and remaining work

The main theorem is finite. If a finite physical graph \(H\) is used with the route's prescribed positive Gaussian probe \(w_R\) and original normalization \(\lambda_R\), retaining \(q_x=w_R(x)/\lambda_R\), its exact soft fee is
\[
 \mathscr E_{H,R}(C)
   =\frac4{\lambda_R}\sum_{x\in H}
      w_R(x)\big(E_{\mathrm{cut}(H,C),\,b_C/2}\sigma_x\big)^2.
 \tag{SCF31}
\]
This is merely the definition with the **same** original \(\lambda_R\); it is not the finite star normalization \(\lambda_n\). No new existence or source-uniform estimate for that infinite normalization is proved here. Every finite application satisfying the original contract keeps that contract, and SCF16 still requires the full original finite \(\Pi_{0,H,R}\) expectation of \(\exp[3t(\mathscr E_{H,R}(C)+\mathscr E_{H,R}(D))]\).

Neither its volume-uniform payment nor its passage to an original infinite Gram probability has been established here. The bounded-degree, fixed-coupling cubic critical model is not refuted by growing-degree stars with decreasing couplings. The simple count bound SCF22 remains a sufficient fee whose original distribution must be estimated; it is not a current-boundary tail theorem.

The deterministic fixed-set estimate also does not control the moving deletion covariance kernels or the tensor \(H_C\) in the positive-time tensor problem. It cannot establish a positive non-Gaussian amplitude, a full-sequence field limit, pure-power normalization, Osterwalder–Schrader or clustering requirements, or conformal covariance. The positive Gaussian probe is one route probe and does not narrow the original requirement of all real Schwartz tests. If no active root exists, the raw source-tensor channel is zero and no normalized \(\Pi_0\) or \(\mathcal L\) is formed.

Zero rates, zero crossing couplings, \(C=\varnothing\), \(C=V\), and disconnected original graphs cause no exception. If the cut is empty, the cut and original laws coincide, \(\mathscr E_C=0\), and \(\zeta_V=\zeta_C\zeta_{V\setminus C}\) gives \(R_C=1/\zeta_C\le1\). The proof uses no rate inverse. At \(\rho=0\), \(A_{ii}=q_i\) forces every rate to zero, so all deterministic ratios are one.

## 8. Sources, prior attribution and actual formation

The accompanying author-freeze JSON binds every directly cited local object, its exact byte identities and the actual depth of personal reading. The principal roles are as follows.

- **[DSS]** Jian Ding, Jian Song and Rongfeng Sun, [A New Correlation Inequality for Ising models with external fields](https://arxiv.org/html/2107.09243v3), Theorem 1.1 and Corollary 1.3. The finite model, theorem statements and mixed-field warnings were personally checked in the direct official rendering and its retained exact text. This manuscript does not claim a new full-paper proof audit or import subcritical spatial mixing at criticality.
- **RP and GL, unit 3.3.5.** The fully read original root-pair posterior budget and forest Gram-likelihood main/review pairs supply the unchanged current, Gram, common-output and old forest interfaces. Their fixed-ref identities are retained in the ledger; no new review vote is created for them.
- **CBG, this unit.** The complete published main/freeze/review/actual-acceptance chain retains the original actual-output normalization and earlier boundary method. Its all-cycle payment and finite likelihood calculus are prior results.
- **CIG, this unit.** The cut-output comparator and its earlier linear \(K_C\) fee were formed and formally frozen before this successor. At this author's freeze its designated final review has not been formally handed back to this author; no unfinished review is read, completed by this author or counted as a pass. SCF12–18 contain the finite argument actually required here. CIG's separate cubic calibration is not a premise.
- **BIP, this unit.** Its separately frozen hard-boundary profile and displayed fee are used as exact comparison definitions in SCF27–28. Its designated review is a separate process. No BIP theorem or unreceived review is needed to prove the profile-fee divergence, and this manuscript is not a repair of BIP.
- **WR and related earlier work of this unit.** The earlier wired-response manuscript already uses the finite DSS field-perturbation inequality in WR10 and WR14–15. Its full main was personally read; the fully read associated checker review retains only its actual checker/calibration scope. The conditional-response and joint-boundary-response bodies and the latter's review were read in the preceding BIP intake and reused only as scope comparison. Their original named authors and review roles are retained; this manuscript's author does not become their author through reading them. Their magnetic response/entropy results are not this original joint-observation fee.
- **KH/APM and OGM.** Previously read KH main/review and the author's closed APM and OGM works retain the earlier individual-pair star obstruction and the separate \(S_{\mathrm{off}}\) payment. None is a proof premise for the new soft score comparison. The current star family does not claim priority for tree correlations, weak-connection ideas or old actual forest payment.
- **Limited cut-pressure comparison.** A targeted read of patch-response, lines 420–469, included its record of unit 3.3.8's field-weighted-cut-batch-06 at fixed ref \(3b9e1c32f0f16780ef15d6362e03fcaba241851e\), blob \(78c54e22d6933fdb96debead6b51bf054227355e\). Only that earlier intake record was read for this comparison; the peer body was not newly opened here and supplies no SCF premise. Its recorded nonnegative-field pressure estimate is acknowledged without a global novelty claim.

The incremental finite mechanism is the specific full-versus-cut spin sandwich, followed by DSS at half the finite crossing field, used inside the **unchanged original** actual likelihood and Gram average. The entropy comparison and canonical fee separation complete this bounded candidate. Standard heat-bath stochastic comparison, the primary DSS theorem, finite-mixture innovation calculus and elementary entropy variational arguments are not claimed as new general results.

The sole author formed the first soft-field checkpoint after the formal BIP freeze, and subsequently formed the analytic star calibration before assembling this manuscript. Root supplied the continuing boundary-fee target and received only result/scope and frozen-checkpoint identities; it supplied no new formula, proof step or repair. Siblings exchanged only earlier source locators/read depths and route boundaries, not SCF formation steps. The BIP and CGE cross-review roles are separate and are not represented as unrelated-agent blindness.

No mathematical enumeration, simulation, numerical search, quadrature or symbolic checker was run. Text search, writing, JSON serialization and byte/hash checks are the only programs used. This freeze does not itself constitute independent review. All units remain equal in standing, and all conclusions depend on their actual hypotheses, proofs and sources. The original problem remains **OPEN**.
