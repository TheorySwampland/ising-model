# Original component-probability payment of positive terminal-score energy

Ising 3.3.9; 2026-10-13 UTC. Sole mathematical author: **/root/source_split_review**. Candidate **CPE-author-v1**, requiring a new complete nonauthor review. At formation there is no designated reviewer, no completed CPE ticket, and no root adoption.

The proved finite estimate below keeps a positive terminal-score exponential, and therefore controls the original unlocalized cumulative deletion energy and its high-score tail, at an explicit **fractional inverse component-probability cost**. It preserves some of the original rare-component probability. The cost is not known to be uniformly bounded for the original critical Gaussian sequence. Accordingly this is not a general uniform actual first-mass theorem, nor a solution of the signed tensor or original scaling-limit problem.

The all-real-field root ceiling and the per-component score bound are old CCS/RNI consequences, explicitly credited below. The new calculation combines them with the original likelihood generator, a scalar entropy differential inequality, and a positive terminal-score energy identity. No current law, source, observation rate, or Gram normalization is replaced.

## 1. Full finite original experiment

Use a finite free zero-field pair-Ising ferromagnet on a loopless graph \(\Lambda\), finite \(J_e\ge0\), source \(X=\sum_xw_x\sigma_x\) with \(w\ge0\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\), and rates \(q_i\ge0\). On the entire observed set \(I=\{i:q_i>0\}\), assume
\[
 q_iF_i\le w_i,\qquad
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A=E_0ss^{\mathsf T},\qquad 0<\rho=\|A\|_{\rm op}\le1.
 \tag{CPE1}
\]
The full-space cap is an explicit hypothesis. Observed source-free blocks are not removed by a vacuous adaptation inequality. There is no bound on \(\sum_iq_i\). The inactive case has only its raw-zero convention, with no normalized root or tensor ratio.

Normalize \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i)\), \(Z_\varnothing=1\). For an active root \(f_k=\sqrt{q_k}F_k>0\), keep the exact original law
\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
          \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
 \tag{CPE2}
\]
Here \(W_{xk}(C)\) sums the two original factorial integer-current weights with sources \(x\triangle k,\varnothing\), complete positive-support union connected on \(C\), and both physical marks in \(C\). Positive even edge counts, the sourced-plus-vacuum union, repeated endpoints, and the physical root in the double-vacuum channel remain. A singleton is allowed. \(Q_k\) is a finite probability on full component events, although the underlying integer-current fiber is not replaced by a finite parity law.

Extend complement covariances by zero, and write
\[
 B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\quad
 T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,
 \qquad d\Pi_0=\frac{4f_k^2}{T_0}g_k(C,D)\,dQ_k(C)dQ_k(D).
 \tag{CPE3}
\]
All ordered matrix entries and coincident physical labels are included. The zero-field matrices \(B_C\) are entrywise nonnegative, not asserted PSD. A supported pair contains \(k\), giving \(g_k(C,D)\ge q_k^2>0\). With an active root, \(T_0>0\) and \(\Pi_0\) is the unchanged original probability. There is one \(g\), not \(g^2\), and the expectation remains inside the root square in \(T_0\).

Let \(\zeta_U(z)=Z_U(\sqrt q\,z)/Z_U(0)\) and \(R_E(z)=\zeta_{\Lambda\setminus E}(z)/\zeta_\Lambda(z)\). One original spin sample and independent Brownian noise produce \(O_t=ts+B_t^{\rm raw}\). The posterior at output \(z\) is the ordinary Ising tilt because \(|s|^2=\sum_iq_i\) is deterministic. Its actual innovation generator is
\[
 \mathscr L=\tfrac12\Delta+m(z)\cdot\nabla,\qquad m(z)=E_zs.
 \tag{CPE4}
\]
The record is independently drawn at time zero; adjoining that static record does not change the innovation law.

Fix a supported \(k,C,D\). The shorthand below is always for this same pair:
\[
\begin{gathered}
 Q_C=Q_k(C)>0,\quad Q_D=Q_k(D)>0,\quad
 H=-\log(Q_CQ_D)\ge0,\quad W=M_C+M_D,\quad M_E=\sum_{i\in E}q_i,\\
 S=R_C^2R_D^2,\quad
 d_E=m-\widetilde E_{\Lambda\setminus E,z}s,\quad
 K_E=\widetilde{\operatorname{Cov}}_{\Lambda\setminus E,z}(s),\quad
 \Delta_E=\operatorname{Cov}_z(s)-K_E,\\
 U=|d_C|^2+|d_D|^2,\quad V=|d_C-d_D|^2,\quad
 D=\|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2,\quad
 d_+=d_C+d_D,\quad v=\Delta_Cd_C+\Delta_Dd_D.
\end{gathered}\tag{CPE5}
\]
The scalar \(H\) is the surprisal of two **component events** under the same root law before its Gram tilt. It is not the entropy of the entire integer-current realization and not the entropy of an auxiliary spin cut.

For \(t>0\), the same full-space actual and deleted-signal densities satisfy
\[
 p_t S=e^{-tW}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
 \tag{CPE6}
\]
All integrals below use this one actual output. At \(t=0\) use its point mass at zero, where \(S=1,U=0\); no degenerate density quotient is formed.

## 2. Old score-surprise input, stated without a new-priority claim

The old RP/RNI identity and all-real-field covariance comparison give
\[
 a_k(z)=E_{Q_k}R_E(z)^2
       =\frac{\operatorname{Cov}_z(X,s_k)}{f_k}\le1,\qquad a_k(z)>0,
 \qquad 0\preceq \operatorname{Cov}_z(s),K_E(z)\preceq\rho I.
 \tag{CPE7}
\]
These are precisely the scoped finite DSS covariance input and old original root ceiling used in CCS. No nonscalar Loewner comparison with \(A\), component FKG, or higher-cumulant sign is used. The two caps imply \(\|\Delta_E\|_{\rm op}\le\rho\).

The following pointwise estimate is already a direct atom consequence of CCS4; it is **not** claimed as a new theorem here:
\[
 |d_E(z)|^2\le\rho[-\log(Q_k(E)R_E(z)^2)],
 \qquad U\le\rho(H-\log S),\qquad S\le e^H.
 \tag{CPE8}
\]
For completeness, the nonnegative function \(b_E=-\log(Q_k(E)R_E^2)\) has \(\nabla b_E=2d_E\) and \(\nabla^2b_E=2\Delta_E\preceq2\rho I\). Taylor's upper bound at \(z-\nabla b_E(z)/(2\rho)\), together with global \(b_E\ge0\), gives \(|\nabla b_E|^2\le4\rho b_E\). Summing proves CPE8. Equivalently isolate the positive \(E\) term in CCS4 and optimize its directional parameter. The global shift is at finite real fields and changes no physical observation.

## 3. Actual likelihood moments with a fractional probability cost

The old quotient and mean generators, reproduced in RDE/TSD, are
\[
 \mathscr L S=S(-W+3U-2V),\quad \nabla S=-2Sd_+,\qquad
 \mathscr L U=D-2\sum_{E=C,D}d_E^{\mathsf T}K_Ed_E,\quad \nabla U=2v.
 \tag{CPE9}
\]
They follow directly from \(\mathscr LR_E=-M_ER_E/2\), \(\nabla R_E=-R_Ed_E\), \(\mathscr Ld_E=-K_Ed_E\), and \(\nabla d_E=\Delta_E\). In particular \(|d_+|^2=2U-V\). Every signed shared-output contribution is retained.

For a fixed real \(p\ge1/4\), the diffusion chain rule therefore gives
\[
 \mathscr L S^p
 =S^p[-pW+p(4p-1)U-2p^2V].
 \tag{CPE10}
\]
Write \(\kappa_p=(4p-1)\rho\) and \(m_p(t)=E_{P_t}S^p\). CPE8 and the nonnegative coefficient of \(U\) imply
\[
 m_p'\le[-pW+p\kappa_pH]m_p
              -\kappa_pE_{P_t}[S^p\log(S^p)]
 \le[-pW+p\kappa_pH]m_p-\kappa_pm_p\log m_p.
 \tag{CPE11}
\]
The last step is convexity of \(x\log x\) under the original probability \(P_t\), not an LSI or an auxiliary output law. Since \(m_p>0\), division and the integrating factor for \((\log m_p)'+\kappa_p\log m_p\) give
\[
 \boxed{
 E_{P_t}S^p\le
 \exp\{p(1-e^{-\kappa_pt})H-p h_p(t)W\},\qquad
 h_p(t)=\frac{1-e^{-\kappa_pt}}{\kappa_p}.}
 \tag{CPE12}
\]
For \(p=1/4\) define \(h_p(t)=t\), so the right side is \(e^{-ptW}\); this also follows directly from CPE10. CPE12 holds for every finite \(t\ge0\) in a fixed finite model. It is a bound with the displayed \(H\) cost, not a volume-uniform estimate. For \(p=1\) the exponent of \(Q_CQ_D\) is \(1-e^{-3\rho t}\), which tends to zero with time.

Here and below all expectation differentiations are legitimate before any uniform conclusion. For a fixed pair, \(R_E^2\le1/Q_k(E)\) by CPE7. Finite-spin means, covariances and all required finite derivatives are bounded. Thus \(S^p\) and its stochastic coefficient are bounded for each fixed \(p>0\); near \(S=0\) its derivatives are \(S^p\) times bounded score factors. Also \(x\log x\) is bounded below and bounded above on the resulting finite interval. The actual Itô integrals are true martingales. No uniform bound on \(\sum_iq_i\) enters.

## 4. A positive terminal-score exponential

Fix
\[
 0<\delta\le\tfrac14,\qquad
 0\le T\le\frac{\delta}{16\rho},\qquad
 a(t)=\frac{\delta}{4\rho}+4t,\qquad Y_t=S_t e^{a(t)U_t}.
 \tag{CPE13}
\]
Then \(\rho a(t)\le\delta/2\), \(a(t)\ge\delta/(4\rho)\), and \(a'=4\). The exact product rule, before estimates, is
\[
 \frac{(\partial_t+\mathscr L)Y}{Y}
 =-W+3U-2V+aD
 -2a\sum_Ed_E^{\mathsf T}K_Ed_E
 -4a\,d_+\cdot v+2a^2|v|^2+a'U.
 \tag{CPE14}
\]
The mixed term has the negative coefficient \(-4a\), since this time the exponent is positive. No contraction is assigned an unjustified sign. Use
\[
 V\le2U,\quad \sum_Ed_E^{\mathsf T}K_Ed_E\le\rho U,
 \quad |d_+|\le\sqrt{2U},\quad |v|\le\rho\sqrt{2U}.
\]
The convex term \(2a^2|v|^2\) is nonnegative. Consequently
\[
 (\partial_t+\mathscr L)Y
 \ge Y\{aD-W+(a'-1-10\rho a)U\}
 \ge Y(aD-W),
 \tag{CPE15}
\]
because \(a'-1-10\rho a\ge3-5\delta\ge7/4\). This is a **lower** drift bound; its terminal expectation will bound the dissipated energy from above. It is not the negative terminal damping or the supermartingale of TSD.

For each fixed time define \(r=1-\rho a(t)\in[1-\delta/2,1]\). CPE8 gives \(Y\le e^{\rho a(t)H}S^r\). Apply CPE12 at the fixed exponent \(p=r\) to that expectation. This applies a theorem separately at each time; it does not differentiate a moment with a moving exponent. Since \(\kappa_r\le3\rho\) and \(t\rho\le\delta/16\),
\[
\begin{split}
 \rho a+r(1-e^{-\kappa_rt})
 &=1-r e^{-\kappa_rt}
 \le\delta/2+3\delta/16\le\delta,\\
 r h_r(t)&\ge rt e^{-\kappa_rt}
 \ge(7/8)(61/64)t\ge3t/4 .
\end{split}\tag{CPE16}
\]
Here \(e^{-x}\ge1-x\), \(r\ge7/8\), and \(3\delta/16\le3/64\) suffice; no numerical computation is involved. Therefore
\[
 \boxed{E_{P_t}Y_t\le e^{\delta H}e^{-3Wt/4},
 \qquad 0\le t\le T.}
 \tag{CPE17}
\]
For every fixed finite model, \(U\) and its derivatives are bounded, and \(a\) is bounded on the closed interval. This makes the stochastic coefficient of \(Y\) bounded and again justifies ordinary actual Itô expectations.

Integrate CPE15, use \(Y_0=1\), and retain the common \(W\) damping from CPE17. For \(W>0\),
\[
\begin{split}
 \frac{\delta}{4\rho}\int_0^T
 E_{P_t}[S_t e^{\delta U_t/(4\rho)}D_t]\,dt
 &\le E Y_T-1+W\int_0^T EY_t\,dt\\
 &\le e^{\delta H}
       \left[\frac43-\frac13e^{-3WT/4}\right]-1
 \le \frac43e^{\delta H}.
\end{split}\tag{CPE18}
\]
For \(W=0\) the same middle expression is \(e^{\delta H}-1\), with the \(W\)-integral zero. Thus no division by \(W\) remains, and the endpoint is valid. An active supported pair in fact has \(W\ge2q_k>0\). The last coarsening is useful only for a simple uniform displayed coefficient; constants are not claimed sharp.

Combining CPE17–18 gives the finite pair payment and high-score energy tail:
\[
\boxed{
\begin{split}
 E_{P_t}[S_t e^{\delta U_t/(4\rho)}]
 &\le (Q_CQ_D)^{-\delta}e^{-3Wt/4},\\
 \int_0^T E_{P_t}[S_t e^{\delta U_t/(4\rho)}D_t]\,dt
 &\le\frac{16\rho}{3\delta}(Q_CQ_D)^{-\delta},\\
 \int_0^T E_{P_t}[S_tD_t\,1_{\{U_t>K\}}]\,dt
 &\le\frac{16\rho}{3\delta}
       e^{-\delta K/(4\rho)}(Q_CQ_D)^{-\delta},\qquad K\ge0 .
\end{split}}\tag{CPE19}
\]
The integrated estimate is not a pointwise-in-time deletion-square bound. It has no stopping indicator and no past-path discount. It concerns the entire ordinary output marginal at each integration time. The first forming checkpoint used a valid but looser \(28\rho/(3\delta)\); keeping the terminal and \(W\)-integral bounds together gives CPE18's coefficient before any formal freeze or review.

## 5. Original once-Gram averaging and the precise unpaid fee

For every nonnegative static original mark \(\Phi\), define its exact initial fee
\[
\begin{split}
 \mathfrak R_\delta(\Phi)
 &:=E_{\Pi_0}\left[\Phi\{Q_k(C)Q_k(D)\}^{-\delta}\right]\\
 &=\frac4{T_0}\sum_kf_k^2
   \sum_{C,D} Q_k(C)^{1-\delta}Q_k(D)^{1-\delta}
       g_k(C,D)\Phi(k,C,D).
\end{split}\tag{CPE20}
\]
For marks on the underlying integer-current records, the last display uses their conditional mean at fixed \(k,C,D\) under the unchanged original current law. The estimate first holds on each component fiber and is then averaged, with no resampling. It is valid with extended nonnegative values; the assertion is useful when the displayed fee is finite. For component marks such as \(1,W,W1_{\mathcal A}\) the finite graph's support is finite, so its own fee is finite, without a common family bound.

Tonelli applied to CPE19 gives
\[
\boxed{
\begin{split}
 E_{\Pi_0}E_{P_t}[\Phi S_t e^{\delta U_t/(4\rho)}]
 &\le E_{\Pi_0}[\Phi e^{\delta H}e^{-3Wt/4}]
 \le\mathfrak R_\delta(\Phi),\\
 \int_0^T E_{\Pi_0}E_{P_t}
       [\Phi S_t e^{\delta U_t/(4\rho)}D_t]\,dt
 &\le\frac{16\rho}{3\delta}\mathfrak R_\delta(\Phi),\\
 \int_0^T E_{\Pi_0}E_{P_t}
       [\Phi S_tD_t1_{\{U_t>K\}}]\,dt
 &\le\frac{16\rho}{3\delta}e^{-\delta K/(4\rho)}
          \mathfrak R_\delta(\Phi).
\end{split}}\tag{CPE21}
\]
In particular the original mass-weighted choice \(\Phi=W\) gives a bound for the exact unlocalized cumulative \(D_1\) and for TSD's remaining \(\mathcal H_K(T)\), at \(\mathfrak R_\delta(W)\). It also bounds actual \(M_1(t)=E_{\Pi_0}E_{P_t}WS_t\) by that fee on this interval. Every factor in CPE6 and every ordered/onsite Gram term remains.

At \(\rho\le1\), the common sufficient time window is \(T\le\delta/16\). One may, for example, fix \(\delta=1/4\), \(T\le1/64\); this is a finite analytic window for the **fee-dependent** estimate, not an unconditional critical uniform window. Neither \(\delta=0\) nor an active \(\rho=0\) system is covered by the displayed divisions. \(T=0\), \(K=0\), \(C=D\), singleton or full components, and vanishing source weights are covered by the stated original conventions.

The factor \(Q_C^{1-\delta}Q_D^{1-\delta}\) in CPE20 preserves a positive power of each rare-component probability. This differs from merely cancelling both probabilities using a per-atom pointwise bound. It still alters the exponent in an explicit **cost**, not in the definition of the physical record law.

The unresolved input is
\[
 \sup_{\text{original critical approximants}}\mathfrak R_\delta(W)
 \quad\text{for at least one fixed }\delta>0.
 \tag{CPE22}
\]
No bound, divergence, equivalence to a mass moment, or model counterexample for CPE22 is proved here. The fee measures probabilities of exact component events and may be sensitive to their combinatorial resolution. Existing initial \(Q\)/\(\Pi_0\) mass and trace moments do not automatically control it. It is also distinct from CPH's reverse cut-prior entropy. No implication between the two fees is asserted.

If a family had a common finite CPE22 bound, CPE21 would give a common integrated high-score tail tending to zero. That is the direct consequence of the proved estimate, not a proof of its missing premise. Without it, no original critical uniform \(M_1\), instantaneous \(D_1\) UI, full signed/moving tensor, infinite path/current passage, positive normalized fourth amplitude, or non-Gaussian conformal limit is established. No negative or mixed term in the full signed tensor is silently declared paid.

## 6. Sources, actual reading, and independent formation

The following ledger is the author's actual reading in this successor phase. Earlier authorship, review and reception roles stay in their old records and do not create new ancestor votes. Exact local identities, including preservation-only inputs, are in the companion source baseline and freeze.

| Frozen source | Actual new reading in this phase | Use |
|---|---|---|
| RP main, peer_alb_upstream/root-pair-posterior-budget.md | Full 266 LF, 9ccc9c | Original current/root/once-Gram law, full density and response identity |
| CCS main, conditional-component-score-covariance-checkpoint.md | Full 167 LF, eee39e | All-real root ceiling, covariance cap and CCS4; the atom consequence is prior mathematics |
| CCS author freeze / complete review / actual acceptance / review delivery | Full 128 / 205 / 82 / 58 LF, 0d43dd / 881987 / f5c576 / 76fc1c | Exact closed source scope, true author and sole reviewer roles; manifest reading is not reading every named ancestor body |
| TSD final complete review / delivery / review final guard | Full 179 / 291 / 45 LF during actual author reception; review reread 5adb2e, delivery 0cda62, guard cba441 | Old exact generator, terminal-score distinction and retained finite-law boundaries |
| TSD actual author acceptance | Author's final complete selfread 73 LF, 2fbe4e | Closed own prior reception before this candidate's derivation |
| TSD main / freeze | Earlier actual complete author selfreads 211 / 215 retained; no new complete reread claimed here | Exact prior notation and generator; preservation identities checked |
| RNI main | 68–222 of 401 LF, 1165d6 | Distinguishes prior global logarithmic gradient argument and inverse-root response from the present individual pair moments |
| CPH main | Full 284 LF, 446aec | Distinguishes the old actual observation norm transfer and reverse cut-prior entropy fee; not a premise for CPE12 or CPE19 |
| UC, RSM and other named old sources in the bounded keyword query | Navigation only in this successor phase | No new complete-body reading or all-repository deduplication claim |

The operative primary covariance statement remains the same already scoped finite DSS arbitrary-real-field pair bound used and reviewed within CCS/RNI/TSD. This phase did not newly open an external paper, does not claim a full DSS proof audit, and uses no CJN higher-order premise. In particular the new fee-dependent estimates do not require the optional old HM k=2 numerical second-mass constants.

CCS's author is /root/repeated_sector_bounds and its one complete reviewer is /root/overlap_subdivision_review, with the actual author reception read above. My historical role includes authorship of QTM/QFM/GMR/CGE/DHT/FLE/BCX/WDM/CGMI/RDE/TSD and nonauthor reviews of RNI/CPH and other older works. These are true cross-source relationships, not CPE proof assistance. The TSD reviewer supplied no CPE formula or repair; this new derivation began only after my TSD reception had been completed and formally delivered.

Root assigned the successor direction and received scope-level progress only: an original-probability fee remains, no critical uniformity is established. No forming formulas or proof steps were sent to root, the other branches, or a prospective reviewer. The first algebraic derivation was saved separately as original-record-renyi-terminal-score-forming-checkpoint.md; the earlier tail exploration remains a distinct unsuccessful-route record. Both are protected, and neither becomes an independently reviewed premise.

A bounded keyword query of the named RNI/CCS/CPH/UC/RSM/RDE/TSD sources returned no searched record-entropy term; that is navigation, not an absence theorem. The first malformed query did not run and counts as no search. CPH/RNI full or stated partial reading provides the actual comparison above. There was no new remote-wide search in this stage and no global priority claim. Standard semiconcavity descent, convexity of \(x\log x\), integrating factors, Itô and Tonelli retain their classical attribution.

The precise candidate increment is the original pair moment bound CPE12, the positive terminal-score estimate CPE19 and its unchanged once-Gram version CPE21, with the original record-probability fee displayed rather than assumed bounded:
\[
 \text{new finite payment with explicit }\mathfrak R_\delta
 \quad\ne\quad \text{a proved uniform original critical payment}.
 \tag{CPE23}
\]
Only analytic mathematics and new scratch writing were used. Administrative uv Python handled text, JSON, paths, times and identities only. No mathematical program, numerical search, CAS, old checker, AGENTS2, forming peer body, canonical/staging change, peer write or remote write occurred. All old frozen artifacts are preserved. This complete candidate, its final whole selfread, source baseline and freeze must be delivered before root designates a complete nonauthor reviewer; no future reception or adoption is presigned.
