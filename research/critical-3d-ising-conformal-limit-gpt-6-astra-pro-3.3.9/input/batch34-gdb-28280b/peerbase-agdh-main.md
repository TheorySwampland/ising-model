# A same-output Gram estimate for the time-integrated deletion Hessian

Ising **3.3.1**. Candidate **GDB-v1**, 2026-10-12 UTC. Sole new mathematical author: `/root/peer_audit_b`. Root assigned the PTF5/PTF10 interface and preservation requirements, without supplying a new formula, proof, parameter or repair. This is an author manuscript awaiting its own complete noncontributor review; the old source reviews are not reviews of GDB.

The new finite estimate controls the **time integral of PTF5's actual nonnegative deletion-covariance cost** by the original likelihood-weighted first and second component masses. A fourth-degree score term can be absorbed only after the complete positive Gram decomposition. On every finite forest the required masses are already paid by GL, giving, for every finite \(T\ge0\),
\[
 \int_0^T(T-t)\mathfrak D(t)\,dt\le4T+29T^2.
 \tag{GDB1}
\]
This is a bound for the moving covariance **before** a possible signed cancellation in the complete posterior tensor, with the original \(T_0\), roots, two components and same actual output retained. On general cyclic graphs the positive-time likelihood-weighted mass budget remains an additional unproved input. No pointwise-in-time bound for PTF5, no inverse-Gram moving contraction in PTF10, and no original critical conformal-limit theorem is asserted.

## 1. Exact original finite objects

Let \(\Lambda\) be a finite loopless zero-field pair-Ising graph with finite \(J_e\ge0\), full source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), and fixed rates \(q_i\ge0\) satisfying \(q_iF_i\le w_i\), where \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\). The original proportional prescription \(q_i=w_i/\lambda\), when present, is not changed. Write \(I=\{q_i>0\}\), \(I_* =\{q_i>0,F_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), \(f_i=\sqrt{q_i}F_i\), and \(A=\operatorname{Cov}_0(s_{I_*})\). The old source-active factorization and Schur argument give
\[
 Af\le f,\qquad \rho=\|A\|_{\mathrm{op}}\le1.
 \tag{GDB2}
\]
Only matrix notation is restricted to \(I_*\). Every source endpoint remains in \(X\); unrelated source-free blocks and their outputs remain in the experiment. Such blocks factor from every supported component ratio and have zero deletion difference. They are not assigned an operator bound from a vacuous source inequality. An active root is \(k\in I_*\). If no active root exists, the relevant source tensor vanishes and none of the normalized quantities below is formed.

Use normalized spin summation \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\}\), with \(Z_\varnothing=1\). The original complete source-plus-vacuum component law is
\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
 \tag{GDB3}
\]
Here \(W_{xk}(C)\) sums the weights \(\prod_eJ_e^{n_e}/n_e!\) of both original integer currents on the induced graph \(C\), with first boundary \(\{x\}\triangle\{k\}\), second boundary empty, connected complete positive-support union, and both marked endpoints retained. In particular the physical root remains when parity cancels at \(x=k\). This is the normalized old RP/GL law, not an odd path or a reselected current law.

For the full observed coordinate \(z\), put \(h_i=\sqrt{q_i}z_i\), \(\zeta_U(z)=Z_U(h)/Z_U(0)\), and \(R_C=\zeta_{\Lambda\setminus C}/\zeta_\Lambda\). All deleted means and covariances are extended by zero on \(C\). On the active block define
\[
 \begin{gathered}
 m=E_hs,\quad m_C=\widetilde E_{\Lambda\setminus C,h}s,\quad
 \mathsf C=\operatorname{Cov}_h(s),\quad
 \mathsf C_C=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s),\\
 d_C=m-m_C,\qquad \Delta_C=\mathsf C-\mathsf C_C=\nabla d_C,\\
 B_C=\Delta_C(0),\qquad M_C=q(C),\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}}.
 \end{gathered}
 \tag{GDB4}
\]
The initial \(B_C\) is symmetric and entrywise nonnegative, with diagonal \(q_i\mathbf1_{\{i\in C\}}\); it need not be PSD. Retain all ordered, repeated physical labels in
\[
 a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)=2f_kE_{Q_k}(B_C)_{ij},\quad
 T_0=\sum_{kij}a_{kij}^2,\quad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{GDB5}
\]
This is the old full-root probability measure: \(g_k(C,D)\ge q_k^2>0\) and \(T_0>0\) in every active channel. The two components are independent only before the Gram weighting, under \(Q_k\otimes Q_k\). No component mean has been moved outside its original square in the definition of \(T_0\).

Use one original spin sample and the actual observation \(O_t=t s+B_t^{\rm raw}\), with independent Brownian noise. On the full \(I\), \(q_\Sigma=\sum_Iq_i\) and
\[
 \begin{split}
 p_t(z)&=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\\
 p^0_{C,t}(z)&=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}(z),\\
 p_tR_C^2R_D^2&=e^{-t(M_C+M_D)}
                 \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \end{split}
 \tag{GDB6}
\]
Deleted coordinates retain pure noise. Overlap contributes twice to \(M_C+M_D\). The two exterior partitions and inverse third power are not removed. At \(t=0\) the actual law is the point mass at zero; no zero-time Lebesgue density is used.

For any integrable function of the original root, pair and output, introduce the positive, generally unnormalized functional
\[
 \mathfrak A_t[F]=E_{\Pi_0}E_{P_t}[R_C^2R_D^2F],\qquad
 \begin{array}{lll}
 M=M_C+M_D,& S=\|d_C\|^2+\|d_D\|^2,& K=S+4d_C\cdot d_D,\\
 \mathcal L=\mathfrak A_t[1],&\mathcal M_r=\mathfrak A_t[M^r],&
 \mathcal E=\mathfrak A_t[S],\\
 \mathfrak D=\mathfrak A_t[\|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2].&&
 \end{array}
 \tag{GDB7}
\]
The time argument is suppressed on \(\mathcal L,\mathcal M_r,\mathcal E,\mathfrak D\). In particular \(\mathfrak D\) is exactly PTF5, including every actual pair likelihood mass. It is not an expectation under a replacement normalized pair measure. We have \(\mathcal L(0)=1\), \(\mathcal E(0)=0\), and the old DC/HM fees give \(\mathfrak D(0)\le28\), \(\mathcal M_2(0)\le36\). Those initial payments are not new GDB conclusions.

## 2. A fourth-degree inequality after the positive Gram sum

We first prove an elementary inequality for any finite positive measure on vectors; it is used only as algebra for the original weights. Let \(Z\) be a vector under a probability law with finite fourth moment, and write \(m=EZ\), \(b=\|m\|^2\), \(u=E\|Z\|^2\), \(v=E\|Z\|^4\), and \(c=E[Z\|Z\|^2]\). Then \(0\le b\le u\), \(v\ge u^2\), and covariance Cauchy--Schwarz gives
\[
 m\cdot c\ge bu-\sqrt{b(u-b)(v-u^2)}.
 \tag{GDB8}
\]
Indeed \(\operatorname{Var}(m\cdot Z)\le b(u-b)\). The elementary square inequality \(8\sqrt{xy}\le y+16x\), with \(x=b(u-b)\) and \(y=v-u^2\), implies
\[
 v+u^2+8m\cdot c
 \ge2u^2-8bu+16b^2
 =u^2+16(b-u/4)^2\ge0.
 \tag{GDB9}
\]
For independent copies \(Z,Z'\), let \(S_Z=\|Z\|^2+\|Z'\|^2\) and \(K_Z=S_Z+4Z\cdot Z'\). Expanding their moments and using GDB9 proves
\[
 E[K_ZS_Z]=2(v+u^2+4m\cdot c)
 \ge v+u^2=\tfrac12E[S_Z^2].
 \tag{GDB10}
\]
No symmetry of this auxiliary vector law is needed. The assertion is not pointwise in \((Z,Z')\).

Now fix one actual output \(z\), root \(k\), and ordered matrix entry \((i,j)\). Its positive component weights are
\(\eta_C=Q_k(C)R_C(z)^2(B_C)_{ij}\). If their sum is zero, all corresponding pair terms vanish. Otherwise normalize this finite sum solely to apply GDB10 with \(Z=d_C(z)\), and multiply back by the square of its original total mass. Sum over \((i,j)\) and the original \(4f_k^2/T_0\). Because \(g_k(C,D)=\sum_{ij}(B_C)_{ij}(B_D)_{ij}\), this gives at that same field, and then after the original actual output average,
\[
 \boxed{\quad \mathfrak A_t[KS]\ge\tfrac12\mathfrak A_t[S^2].\quad}
 \tag{GDB11}
\]
The temporary normalization is not a changed source prior, observer or current experiment. Both component weights are restored before any root sum. This step uses the initial entrywise positive Gram factor; it would not be justified for the signed moving contraction in PTF10.

## 3. The actual score derivative and absorption

The old GL7 and the paragraph preceding GL12 give, in the actual observation filtration with innovation Brownian motion \(\mathcal W_t\),
\[
 \begin{split}
 dd_C&=\Delta_C\,d\mathcal W_t-\mathsf C_Cd_C\,dt,\\
 d(R_C^2R_D^2)&=-2R_C^2R_D^2(d_C+d_D)\cdot d\mathcal W_t
                   +R_C^2R_D^2(K-M)\,dt.
 \end{split}
 \tag{GDB12}
\]
For clarity, the first drift follows because the full posterior mean is a martingale, while the induced-complement mean in this same actual filtration has drift \(\mathsf C_C(m-m_C)\). It is not a complement-innovation equation substituted for the actual one. The expectation generator is \(\mathscr L=\Delta_z/2+m\cdot\nabla_z\).

DSS Corollary 1.3, FKG covariance nonnegativity, and zero-field domain comparison give, on \(I_*\), \(0\preceq\mathsf C,\mathsf C_C,\mathsf C_D\preceq\rho I\). Consequently \(\|\Delta_C\|_{\rm op},\|\Delta_D\|_{\rm op}\le\rho\), without a Loewner comparison of a full and deleted covariance. These are the already scoped GL/OGM bounds, with the primary statement separately checked in the source ledger.

Set \(a=d_C\), \(b=d_D\). The product rule in GDB12 gives the exact derivative
\[
 \begin{split}
 \mathcal E'(t)=\mathfrak A_t\big[&
 \|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2
 -2a^T\mathsf C_Ca-2b^T\mathsf C_Db\\
 &-4(a+b)\cdot(\Delta_Ca+\Delta_Db)+(K-M)S\big].
 \end{split}
 \tag{GDB13}
\]
The two covariance terms are at least \(-2\rho S\). Since \(\|a+b\|\le\sqrt{2S}\) and \(\|a\|+\|b\|\le\sqrt{2S}\), the next term is at least \(-8\rho S\). Finally, use GDB11 together with \(MS\le(M^2+S^2)/2\). The result is the new absorbed estimate
\[
 \boxed{\quad
 \mathfrak D(t)\le\mathcal E'(t)+10\rho\mathcal E(t)+\tfrac12\mathcal M_2(t).
 \quad}
 \tag{GDB14}
\]
No fourth score moment is left as an additional fee. In a fixed finite model all terms are smooth and have finite Gaussian exponential envelopes on compact time intervals, so the Itô expectations, differentiation and integrations above are valid. No time-Taylor expansion is used. There is no weak-time restriction in GDB11--GDB14.

## 4. Eliminate the terminal score using the original likelihood balance

The old GL9/MC3 balance is
\[
 \mathcal L'=-\mathcal M_1+\mathcal E+\mathcal G,\qquad
 \mathcal G=4\mathfrak A_t[d_C\cdot d_D]
 =\frac{16}{T_0}\sum_{k,\ell}f_k^2E_{P_t}
   \left\|E_{Q_k}[R_C^2B_C(d_C)_\ell]\right\|_{\rm HS}^2\ge0.
 \tag{GDB15}
\]
In particular \(\mathcal E\le\mathcal L'+\mathcal M_1\). This nonnegativity is also after the original two-component Gram sum, not a sign imposed on an individual pair.

Multiply GDB14 by \(T-t\), integrate over \([0,T]\), and use \(\mathcal E(0)=0\). The resulting coefficient of \(\mathcal E\) is \(1+10\rho(T-t)\ge0\), so GDB15 applies. An integration by parts with \(\mathcal L(0)=1\) proves
\[
 \boxed{\begin{split}
 \int_0^T(T-t)\mathfrak D(t)\,dt\le{}&
 \mathcal L(T)-1+10\rho\int_0^T(\mathcal L(t)-1)\,dt\\
 &+\int_0^T[1+10\rho(T-t)]\mathcal M_1(t)\,dt
 +\tfrac12\int_0^T(T-t)\mathcal M_2(t)\,dt .
 \end{split}}
 \tag{GDB16}
\]
This finite estimate concerns PTF5's moving covariance itself. Its right side contains only the unchanged likelihood and likelihood-weighted deterministic component masses; no endpoint score or derivative is an extra hypothesis.

For example, on any finite model family suppose the single quantitative input
\[
 K_T:=\sup_{\text{models}}\sup_{0\le t\le T}
 E_{\Pi_0}E_{P_t}[R_C^2R_D^2(1+(M_C+M_D)^2)]<\infty
 \tag{GDB17}
\]
holds at the same fixed \(T>0\). Then \(\mathcal L,\mathcal M_2\le K_T\) and \(\mathcal M_1\le K_T/2\). Thus the left side of GDB16 is at most
\((1+10\rho T)(K_T-1)+K_T(T+5\rho T^2)/2+K_TT^2/4\), uniformly in the family; replace \(\rho\) by one if desired. GDB17 is a sufficient additional input, not a theorem on general cyclic graphs. The initial bound \(K_0\le37\) does not establish it at any common positive time. The triangular time weight is material: GDB16 does not imply a uniform bound on \(\mathfrak D(t)\) at each prescribed positive time.

## 5. A paid application to every finite forest

Assume the positive-coupling graph is a forest. GL18--GL21, with their original source and component mixture, already give pointwise real-field domination for each nonnegative separately increasing numerator \(g_k(C,D)\Phi(C,D)\). The marks needed here are \(1\), \(M\), and \(M^2\); their numerators have that property. Consequently, under the actual output for every finite \(t\ge0\),
\[
 \mathcal L(t)\le1,\qquad
 \mathcal M_1(t)\le2(\rho+1)\le4,\qquad
 \mathcal M_2(t)\le6+12\rho+18\rho^2\le36.
 \tag{GDB18}
\]
The first-mass fee is the old GM bound explicitly recalled in GL22; the second is the old DC/HM fee propagated by GL21. All three are prior results, not new GDB estimates. Drop the two nonpositive likelihood terms in GDB16 and integrate the remaining coefficients. This proves
\(\int_0^T(T-t)\mathfrak D(t)dt\le4T+(20\rho+9)T^2\le4T+29T^2\), namely GDB1. For \(T>0\) it also gives \(\int_0^{T/2}\mathfrak D(t)dt\le8+58T\). These are dimension-independent estimates for the original moving-deletion cost on growing forests, not just its value at time zero.

For a concrete growing family use the connected \(n\)-vertex path, \(w_i=1\), fixed edge parameter \(\theta=\tanh J\in(0,1)\), and the original proportional rate \(q_i=1/\max_jF_j\). No root, component or observation is selected away. GDB1 holds uniformly in \(n\). OGM24 already records that the off-diagonal trace fee \(\mathcal S_n=\sum_{i\ne j}q_iq_jG_{ij}^2\) diverges in this same family, so a uniform bound on that sufficient fee is not a premise of this application. This graph example is not the critical three-dimensional lattice.

GL already proved the likelihood and initial-mark propagation on forests, and the earlier TP5--TP6 already proved the complete actual fourth-tensor tree budget. Those theorems retain their original attribution. The new application here is GDB1 for the nonnegative **componentwise moving covariance norm averaged with the original Gram**, obtained from GDB11--GDB16. It is not a reannouncement of the tree tensor theorem or of GL21's initial \(\tau_C\) fee.

## 6. Original critical and moving-tensor boundaries

For the original critical Gaussian source, the prescribed values remain \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(\lambda_R=(G*w_R)(0)\), and \(q_R=w_R/\lambda_R\), for every real \(R\ge1\). The finite theorem can be applied in the genuine free-box/finite-observation approximations with those same original rates and the corresponding full source. It supplies no bound uniform in the real scale or in those approximations unless the same-family GDB17 is paid. No infinite-volume or complete-observation passage is newly asserted here; identification of that exact original pair/current/output limit must also be retained when transporting a finite estimate.

OGM12 gives an existing sufficient route on its strict range \(T\rho<1/8\): \(K_T\le37\exp\{\Phi_\rho(T)\mathcal S\}\) for one fixed model, where \(\Phi_\rho\) is its original nonnegative coefficient. This follows simply by dropping OGM12's favorable mass exponential and using the old initial second moment. It is an old-input consequence, not a new payment. SFA's original Gaussian audit does not supply a scale-uniform bound for the required \(\mathcal S_R\). A shrinking time horizon, a favorable subsequence, or a differently normalized source would not pay GDB17 at one fixed positive \(T\) over the original all-real-scale family.

The remaining exact PTF10 quantity is
\[
 E_{\Pi_0}E_{P_t}\left[
 \frac{R_C^2R_D^2}{g_k(C,D)}
 \langle\Delta_C-2d_Cd_C^T,\Delta_D-2d_Dd_D^T\rangle_{\rm HS}
 \right].
 \tag{GDB19}
\]
GDB16 is not a bound for GDB19. Its proof needs the positive fixed Gram numerator for the fourth-degree absorption; GDB19 cancels that numerator and can have signed individual-pair terms. Neither dropping \(g^{-1}\) nor using a componentwise covariance comparison is authorized. Even an original-model payment of GDB17 would leave this distinction, the prescribed-time PTF5 question, and the other scaling-limit requirements open. The uncut actual attachment fee in P60.28 and a positive original Gaussian-pool response are not conclusions of this manuscript.

## 7. Source and novelty scope

Every unit is treated by its assumptions, proof and exact source status. All direct peer references are read-only. The companion ledger binds full bodies, exact fixed refs, actual personal reading ranges, metadata-only checks and reuse of this same author's prior full reads. New full bodies and complete reviews were read for GL, MC and NH at `dd3ed35a005473b28f42ae94e23318e3863e9a19`. The old HM/DC, OGM/SFA and PTF records are reused at the exact identities in the ledger, with HM/OGM/PTF bodies additionally reread for this task.

| Existing input | Exact use and nonclaim |
| --- | --- |
| PTF main and its complete review | The actual PTF5/PTF10 target, retained initial fees, and inverse-Gram boundary. The old failed/conditional attempt is not a new theorem. |
| HM1--HM4, HM13--HM15; DC1--DC7 | Original source-active law, full-root Gram normalization and already paid initial moments. No new CJN theorem or zero-time fee is claimed. |
| GL1--GL13, GL18--GL22; complete GL review | Same-output density and innovation equations, initial Gram positivity, and the existing forest likelihood/mass propagation. These supply the concrete forest input, not GDB11's fourth-degree estimate. |
| MC1--MC3 and complete MC review; OGM15--OGM17 | The existing mass/self-score/gradient likelihood balance. The MC curl condition remains unproved in its original scope. |
| Complete NH main and review, especially NH24--NH30 | Overlap with the old actual Bochner mechanism and absolute/nonisolated Hessian integrals. Its full-source normalization is not \(T_0\), and its mean remains inside its square. No NH result is reclassified as a Gram-relative payment. |
| OGM12--OGM14, OGM24--OGM25; SFA and their complete reviews/receptions | Precise old sufficient off-diagonal fee, growing-path comparison and original critical source boundary. No all-real uniform fee is inferred. |
| Ding--Song--Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3) | The finite arbitrary-real-field two-spin covariance cap only; model and neighboring limitations personally checked. No field-ray monotonicity, higher-Ursell bound or PSD deletion order is adopted. |

The new hand proof is the positive Gram fourth-degree estimate GDB8--GDB11, its absorption in the actual derivative GDB13--GDB14, and the time-integrated reduction GDB16 with the forest consequence GDB1. The score stochastic equation, source factorization, component law, mass balance, Bochner product rule and forest domination are old inputs. The bounded overlap check found no equivalent moving-deletion integral in the completely read bodies named above. It is not a global priority claim or a claim to have read every later peer file. The FCM text was searched only in a bounded locator check and is not a newly adopted theorem here.

All new mathematics was derived by hand. Tools performed read-only source retrieval, text search, writing and exact file-identity checks; no mathematical program, numerical quadrature, enumeration, simulation or received script was executed. Only this independent scratch directory is written. All original author/review/source freezes, canonical/shared/peer files and Forum remain unchanged. A complete noncontributor review of these actual new bytes is still required. The original problem remains **OPEN**.
