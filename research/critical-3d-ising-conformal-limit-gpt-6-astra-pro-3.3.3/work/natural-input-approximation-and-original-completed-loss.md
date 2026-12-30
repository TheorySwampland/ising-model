> Publication status — Ising 3.3.3 batch 131: NWA adopted unchanged after one complete independent nonauthor review, zero mandatory or unresolved findings, and the sole author's full review acceptance. The immutable author's pending-review text below is preserved verbatim; previous source and reviewer roles remain disclosed.

# Natural-input approximation under original completed-loss weights

NWA-v1. Ising 3.3.3. Sole author: /root/tgt_independent_review. This is a new analytical interface note, pending a complete nonauthor review. It applies the published GN sampler, SUI initial integrability and LC late-clock payment to the original completed loss measure. It does not claim a new general statistical comparison theorem or a physical FK-to-current reconstruction. The original non-Gaussian conformal-limit problem remains OPEN.

The paid conclusion is convergence of the simulated original **finite completed measure**, with every fixed power below two of the actual pre-answer Gaussian clock, on SUI's existing positive-density real-scale family. The comparison has no factor equal to the CR likelihood cap. The original cap, observation policy and completion are retained. A separate formula states exactly what a fixed or varying already chosen cap pays at arbitrary real scales.

## 1. Original laws, complete outputs and adopted contracts

Use the prescribed infinite critical free zero-field nearest-neighbor Ising state on Z³. For every real R>=1 retain
\[
 w_R(v)=e^{-|v|^2/(2R^2)},\quad X_R=\sum_vw_R(v)\sigma_v,\quad
 V_R=EX_R^2,\quad \lambda_R=E(X_R\sigma_0),\quad
 c_R=EX_R^4/V_R^2\in[1,3].
 \tag{NWA1}
\]
For the ordered physical tuple U=(a,b,x,y), put A=a triangle b, X=x triangle y, C=A triangle X, and s=g(A)=G_ab, u=g(X)=G_xy, z=g(C). Only source sets use parity cancellation. All physical marks, including every collision, remain. Path positivity and GKS give s,u,z>0 and z>=su. Write W_4=w_aw_bw_xw_y and
\[
 p_R(U)=\frac{W_4su}{V_R^2},\qquad
 q_R(U)=\frac{W_4z}{c_RV_R^2},\qquad
 \xi_R(U)=\frac z{su},\qquad E_{p_R}\xi_R=c_R.
 \tag{NWA2}
\]
These are exactly the original two-pair prior, proper four-source prior and initial density. In particular xi is not a mean-one density; q_R=(xi_R/c_R)p_R.

Let P^U and Q^U now denote the probabilities of the **complete two integer currents**, with sources (A,empty) and (C,empty), respectively. Their joint marked laws with priors p_R,q_R are denoted by P_R,Q_R. The full count space is the countable product of two copies of the nonnegative integers over physical edges. Retain the marks and append the same original nominal NS record, initialized at nominal sources (A,empty), computed from these currents. The proper stop T retains ordinary nominal completion and excludes the next target-separating answer, as in CQT. Any original R-dependent observation nu_R<=T is appended without changing its tests or their priority. Retaining full counts in the mathematical output does not reveal them to the NS policy.

These complete current probabilities and their finite-source passage are the already paid FE/CQT inputs. On the common stopped record c_R Q_R has the established density R_T relative to P_R. This density is **not** asserted on complete currents. When x differs from y the complete laws at fixed U are mutually singular: the parity of the six first-current counts incident to x is A(x) under P^U and C(x)=1-A(x) under Q^U. This remains true when a,b collide with x or y. When x=y, C=A and the complete conditional laws agree. If a=b but x differs from y, the complete laws still differ although the nominal proper record is already constant. We do not inherit GN's identical-record exception as an identical-current assertion.

GN3–4 supply the unchanged natural colored-FK base probability B on (q,Omega). For a finite even source S, F_S means that each complete Omega component contains an even number of S vertices; B(F_S)=g(S). The natural positive inputs are B_A=1_(F_A)B/s and B_C=1_(F_C)B/z. Put E=F_A, F=F_C and h_U=B(E intersect F). Then
\[
 E\cap F=F_A\cap F_X,\qquad
 0\le h_U\le\min(s,z,u).
 \tag{NWA3}
\]
The two joint natural inputs use literally p_R(U)B_A and q_R(U)B_C. The component events are complete-input events. No finite-inspection, spin-only or causal kernel class is asserted.

## 2. The GN sampler on complete currents and its exact error parts

Use GN13's explicit sampler with the complete count probabilities just defined: on F sample Q^U; on E outside F sample P^U; outside E union F assign any probability on the count space. Keep U. This is one common probability kernel K. It uses target probabilities and auxiliary randomness; it does not identify the currents conditional on a physical FK configuration. The extension of the output space is justified by this explicit construction, not by extending a stopped-record RN derivative.

The proper output is exactly Q_R. The original output, denoted by P_hat_R, has conditional law (1-h_U/s)P^U+(h_U/s)Q^U. Set
\[
 f_R(U)=\mathbf1_{\{x\ne y\}}\frac{h_U}{s}\in[0,1],\qquad
 \nu_P(dU,dn)=p_R(U)f_R(U)P^U(dn),\qquad
 \nu_Q(dU,dn)=p_R(U)f_R(U)Q^U(dn).
 \tag{NWA4}
\]
The subscript R on f only records its use in the R experiment; the fixed-tuple input events themselves do not change with the Gaussian width. Thus
\[
 P_{\rm hat,R}-P_R=\nu_Q-\nu_P,\quad
 |P_{\rm hat,R}-P_R|=\nu_Q+\nu_P,\quad
 \nu_P\le P_R,\quad
 \frac{d\nu_Q}{dQ_R}=\mathbf1_{\{x\ne y\}}\frac{c_Ru h_U}{z}\le c_R.
 \tag{NWA5}
\]
The middle equality uses the actual first-current parity distinction above, with marks retained. Both error parts have the same mass
\[
 \epsilon_R=E_{p_R}f_R
 =\frac1{V_R^2}\sum_{x\ne y}W_4u h_U,
 \qquad {\rm TV}(P_{\rm hat,R},P_R)=\epsilon_R.
 \tag{NWA6}
\]
Here TV is the supremum over events for probabilities; the full variation in NWA5 has mass 2 epsilon_R. Appending a common record or ancillary kernel while retaining the currents preserves the displayed decomposition.

The deterministic source calculation in GN14–19 gives
\[
 0\le\epsilon_R\le
 \min\left\{1,\frac{\mathcal B_R}{V_R}
                      +\frac{2\lambda_R^2}{V_R}\right\}
 \le C\left(\lambda_R^{-1/2}+\frac{\lambda_R}{R^3}\right)
 \le C R^{-2/3},
 \quad
 \mathcal B_R=\sum_{x,y}w_xw_yG(x-y)^2.
 \tag{NWA7}
\]
For clarity, the first bound follows from h_U<=z, then the full repeated-label Lebowitz sum
sum_(a,b) w_aw_b g(a,b,x,y)<=V_R G_xy+2F_xF_y. The remaining bounds are GN's paid Gaussian square completion, infrared bubble split, V_R comparable to R³lambda_R, and lambda_R between cR^(4/3) and CR². Omitting the x=y summands only decreases these positive upper sums. GN's **record** error can vanish on additional tuples; NWA7 instead bounds this explicitly displayed full-current error. No new susceptibility theorem or rate-sharpness claim is made.

Multiplying the error parts by the original initial density yields the useful exact cancellation
\[
 \int\xi_R\,d\nu_P=\int\xi_R\,d\nu_Q
 =:\epsilon_{\xi,R}=E_{p_R}(f_R\xi_R)\le c_R,\qquad
 \xi_R\,\nu_Q=c_R f_R\,Q_R\le c_RQ_R.
 \tag{NWA8}
\]
In particular the factors s,u,z and c_R have not disappeared through a change of current law. The equality on the right is between measures already having conditional current law Q^U. It does not state Q_R<<P_R on complete currents.

## 3. The unchanged actual completed measure

Fix an established original FD/CR experiment with its prescribed initial mark event mathscr A_R, original common observation nu_R<=T and original answer kernels. The alive density starts at L_0=1_(mathscr A_R)xi_R and is updated by L_(j+1)=L_j min(1,q_j(eta_j)/p_j(eta_j)) on live supported answers, with both colors retained. Pad it constantly after nu_R. The source-normalized bound uses the stopped index R_(j wedge nu_R), exactly as in LC-v2. Define
\[
 d_j=\mathbf1_{\{j<\nu_R\}}(L_j-L_{j+1})\ge0,\qquad
 \sum_jd_j\le\mathbf1_{\mathscr A_R}\xi_R.
 \tag{NWA9}
\]
These are actual answered decreases. No predictable compensator is placed inside a future score. Their pathwise assertions hold on the proper-record support of both P_R and Q_R, by the existing proper density contract. On unsupported records define them as zero.

Let omega denote the marked complete currents with their appended original record, and retain a query index j. Define finite measures
\[
 \mathfrak L_R(d\omega,\{j\})=P_R(d\omega)d_j(\omega),\qquad
 \widehat{\mathfrak L}_R(d\omega,\{j\})
       =P_{\rm hat,R}(d\omega)d_j(\omega),\qquad
 e_P=\nu_P d_j,\quad e_Q=\nu_Q d_j.
 \tag{NWA10}
\]
This means multiplication by the same measurable finite kernel omega -> sum_j d_j(omega)delta_j. The original current continuation, all already observed integer magnitudes and every original future test remain available. The simulated measure is formed by sampling K's currents and applying that same functional.

The full-current parity supports remain disjoint, so
\[
 \widehat{\mathfrak L}_R-\mathfrak L_R=e_Q-e_P,\qquad
 |\widehat{\mathfrak L}_R-\mathfrak L_R|=e_Q+e_P,\qquad
 e_P(\mathbf1),e_Q(\mathbf1)\le\epsilon_{\xi,R}.
 \tag{NWA11}
\]
Their masses need not agree. We use full variation for these finite measures and do not insert the probability-only factor one half.

If the already chosen CR cap Lambda_R has the CD pathwise consequence sum_j d_j<=Lambda_R, the two masses are also at most Lambda_R epsilon_R. Put
\[
 m_R=\epsilon_{\xi,R}
 \quad\hbox{in general},\qquad
 m_R=\min\{\epsilon_{\xi,R},\Lambda_R\epsilon_R\}
 \quad\hbox{when that original cap bound is used}.
 \tag{NWA12}
\]
No policy is changed in taking this minimum. A constant cap gives m_R<=C Lambda_R R^(-2/3) at every real scale. A varying cap gives this same inequality, without a claim that its right side vanishes for every allowed original cap. In all cases both completed measures are finite: the original mass is at most c_R and their variation difference is at most 2m_R.

## 4. Weighted error for the actual pre-answer Gaussian clock

For the same actual query origins z_i, let
\[
 a_j=\frac1{\lambda_R}\sum_{i<j,\ i<T}w_R(z_i).
 \tag{NWA13}
\]
This is the normalized **pre-answer** clock of LC8. It is not the final clock after the loss or an unweighted query count. For every real R>=1 the already published LC14 theorem says
\[
 \mathfrak L_R\{a_j>L\}\le\min\{c_R,2160/L^2\},\qquad L>0.
 \tag{NWA14}
\]
This entire late-loss payment is old. LC obtains it by first bounding the subsequent actual decreases by alive mass at an observed first clock hit, then transferring only that prefix. We use its exact conclusion; we do not transfer a future P-completion to Q.

Since e_P<=mathfrak L_R and e_P(1)<=m_R, its tail is at most min(m_R,2160/L²). For 0<r<2, integrate this tail, splitting at L_*=(2160/m_R)^(1/2):
\[
 \int a_j^r\,de_P
 \le r\int_0^\infty L^{r-1}\min(m_R,2160/L^2)\,dL
 =\frac{2}{2-r}\,2160^{r/2}m_R^{1-r/2}.
 \tag{NWA15}
\]
When m_R=0 both error measures vanish, so no split or division is made. At r=0 use the mass bound, with the convention a_j^0=1 also at the initial zero clock.

For the Q error part use NWA8, NWA9, OQ's original containment and RM12, all in the same actual proper Q_R:
\[
 \begin{aligned}
 \int a_j^2\,de_Q
 &\le\int
       \left(\frac{6(M_a(w_R)+M_b(w_R))}{\lambda_R}\right)^2
       \xi_R\,d\nu_Q\\
 &\le 36c_R E_{Q_R}
       \frac{(M_a(w_R)+M_b(w_R))^2}{\lambda_R^2}
 \le2160 .
 \end{aligned}
 \tag{NWA16}
\]
Each M is the complete positive-integer-support root mass; a common component is counted twice. The bound a_j<=6(M_a+M_b)/lambda_R holds for every live original nominal query, including allowed overshoots and origins before zero answers. All sources and c_RV_R² are exactly those of RM. We used sum d_j<=xi_R before applying this Q-side bound. We did not infer it by replacing the original future conditional law.

Holder against the finite measure e_Q now gives integral a_j^r de_Q<=2160^(r/2)m_R^(1-r/2) for 0<=r<2. Consequently the explicit weighted comparison is
\[
 \boxed{
 \int a_j^r\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le C_r m_R^{1-r/2},\qquad
 C_r=\left(1+\frac2{2-r}\right)2160^{r/2},
 \quad 0\le r<2 .
 }
 \tag{NWA17}
\]
At r=0 this is 2m_R. For any measurable score F_R(omega,j) bounded in absolute value by 1+a_j^r, its two completed expectations differ by at most 2m_R+C_r m_R^(1-r/2). F_R may include bounded original future events, actual retained masks or the actual current-event score chi_j. If an original future functional is initially specified only on the P-supported complete currents, an everywhere measurable extension satisfying the same displayed bound on the other count support must be fixed when defining the simulated expectation. No equality of those future laws is assumed.

The order r=2 is not included. The P-side tail integral at that order is not finite from LC14 alone; its absence is a limitation of this argument, not a claim that the actual second clock moment diverges. Stronger fixed-H RUI/LC tails are already published and are not recertified or used here.

## 5. A true original scale family pays the completion error without a cap factor

Fix 0<eta<1 and take exactly SUI's existing SD family E_eta. With
Xi(R)=sum_z exp(-|z|²/(4R²))G(z), it is the union of [2^k,2^(k+1)) over the strict records of log_2 Xi(2^k)-eta k, k>=0. Its lower logarithmic density is at least (1-eta)/(3-eta). SUI5 proves for the original full four-mark prior, including all collisions,
\[
 \sup_{R\in E_\eta}E_{p_R}\xi_R^p=C_{\eta,p}<\infty
 \quad\hbox{for each fixed }1<p<\frac3{3-\eta}.
 \tag{NWA18}
\]
Here p is a moment exponent, not a change to any FD/CR policy parameter. The same fixed eta and p are used at every radius.

Because 0<=f_R<=1, Holder under this exact initial prior gives
\[
 \epsilon_{\xi,R}=E_{p_R}(f_R\xi_R)
 \le C_{\eta,p}^{1/p}\epsilon_R^{\,1-1/p}
 \le C'_{\eta,p}R^{-\frac23(1-1/p)}
 \quad(R\in E_\eta).
 \tag{NWA19}
\]
This is the only extra initial-integrability use. It is not a moment under q_R or under an adaptively changed source law. Combining NWA17 with m_R<=epsilon_(xi,R) proves, for every fixed 0<=r<2 on that **same** E_eta,
\[
 \boxed{
 \int a_j^r\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le C_{\eta,p,r}
 R^{-\frac23(1-1/p)(1-r/2)}
 \longrightarrow0
 \quad(R\to\infty,\ R\in E_\eta).
 }
 \tag{NWA20}
\]
All constants are independent of the numerical original cap, initial sector and allowed common stop in the adopted contracts. Their actual choices and definitions remain unchanged. For example eta=1/2 and p=7/6 give a family of lower logarithmic density at least 1/5; the variation error is O(R^(-2/21)) and the first-clock-weighted error is O(R^(-1/21)). These are upper rates for this sampler, not sharpness assertions.

There is no H/IP-H premise, deficit-collapse existence premise, new selector or intersection with SQ in NWA20. It supplies no all-real uniform initial xi moment. No radius-dependent p or endpoint p=3/(3-eta) is used. The result therefore also does not claim an intersection of E_eta with an arbitrary already specified collapse sequence.

## 6. The exact remaining physical estimate

Let the unchanged original objective be I_R=mathfrak L_R(b), where b_j is its actual retained mask times the actual normalized auxiliary disconnection score chi_j, optionally times the original far-ball score. It takes values in [0,1]. Define I_hat_R=widehat mathfrak L_R(b), with the same functional. Then
\[
 |I_R-\widehat I_R|\le m_R,\qquad
 \widehat I_R
 =E_{P_R}\!\left[(1-f_R)\sum_jd_jb_j\right]
  +\int \frac{c_Ru h_U}{z}\mathbf1_{\{x\ne y\}}
                   \sum_jd_jb_j\,dQ_R .
 \tag{NWA21}
\]
The first inequality uses the two nonnegative error parts separately. The second is exactly this explicit sampler, including the x=y sector through 1-f_R. Its first term still contains the original P-completed cost. Accordingly NWA20 is **not** an upper bound tending to zero for I_R. To infer that conclusion through this comparison still requires an actual bound I_hat_R=o(1) for this same functional and kernel; the displayed formula does not provide one.

In particular no s_2/s' or residual cavity factor in the exact source-hit resummation was canceled, no QVL query/union inequality was reversed, and no QOM-to-DCI upper was inverted to control a larger signed residual. P49's paid source-free through part and its original attachment subfee remain paid; their source-bearing remainder, inverse-varpi excess and complementary carrier are not bounded here. CCE/TSB and the peer hard-box FK laws are not replacements for P_R or Q_R.

The natural input contains physical colored-FK data, rather than the desired current itself as an input variable. Nevertheless K is GN's unrestricted statistical sampler and explicitly calls the target current probabilities. This note claims the weighted approximation of its output, not a noncircular construction from a selected spin channel or a new estimate of the simulation's physical response. The original two-spin target, native odd capture, free-deletion surplus and positive Binder floor are still unpaid. NFK's exact obstruction for its specified fixed input pair remains compatible with these approximate bounds.

## 7. Passage, attribution and review boundary

At each fixed real R first use the established critical fixed-source current probabilities and full Gaussian spin sums. Their original source normalizers are strictly positive and finite. Form p_R,q_R and the already defined complete natural input events, then the explicit count-space kernel. The complete current laws satisfy local source parity; countability of physical tuples makes K measurable. No infinite partition quotient or received allocation program is used.

The original record, stops and strict tests are then evaluated on those actual currents. All new sums over losses and query indices are nonnegative and dominated in total by xi_R; for the simulated law NWA8–11 give the finite extra mass. Bounded source restoration at fixed R uses the original ell¹ Gaussian tails and the exact marked probabilities. The pre-clock moment integrals are justified by Tonelli and the explicitly paid tails, rather than a uniform growing-query finite-volume limit. Only afterwards does R vary in the stated all-real or fixed selected family. The weighted estimates allow unbounded scores with the displayed domination; they do not assert convergence of every unbounded current observable.

GN owns the full colored-FK inputs, overlap h, explicit sampler and all-real unweighted source bound. FE/CQT own the actual current and proper stopped-record constructions. OQ/RM own origin containment and the proper-Q second root moment. LC owns the actual completed late-clock tail, including its v2 stopped-index correction. CD owns the optional original cap. SUI owns the no-H selected-family xi moment, with its SD/SIE/IM/PR ancestry intact. The new contribution here is their explicit count-space error decomposition and the completed finite-measure weighted application NWA8–20. Holder and tail interpolation are elementary tools, not claimed new general results.

All direct adopted main/review bodies were personally read, with retained prior readings distinguished from fresh ones in the companion. The parallel source-only child supplied old-source locations and scope reports; no NWA derivation was sent to it or received from it. Root assigned the research direction and source navigation, and supplied no NWA formula or proof. Root's authorship of SUI and the author's earlier SIE/SSW authorship and QOM review are disclosed source-history roles, not NWA reviews. The manuscript and companion must be fully frozen and remotely read back before any prospective nonauthor receives the new proof.

The source cutoff is actual commit 598710b13a1717644f44a2d00230bb814c1711ac, returned tree 54d756c4ef268f057bd7172c151d8c40c7923c37. The author completed its entire 14833-entry coverage at 2026-10-09 13:55:32 UTC using actual raw-Git-SHA-verified changed direct trees plus same-path/same-SHA descendants of the author's earlier complete tree. Later head navigation is not a silently adopted proof input. Exact identities, reading times and the bounded deduplication scope are in the companion metadata.

### Direct published sources

The links below are immutable at that actual cutoff. The companion records each full Git blob, UTF-8 size, LF count, SHA256 and personal reading boundary.

- [GN main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/general-mark-overlap-and-gaussian-record-approximation.md) and [complete GN review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-general-mark-overlap-and-gaussian-record-approximation.md), GN1–4 and GN13–19.
- [SUI main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/initial-gaussian-likelihood-moments-on-positive-density-scales.md) and [complete SUI review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-initial-gaussian-likelihood-moments-on-positive-density-scales.md), SUI2–5 and SUI19.
- [LC-v2 main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/common-loss-late-clock-payment-v2-batch43.md) and [complete continued LC review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-common-loss-late-clock-payment-batch43.md), LC1–14. Its fixed-H strengthening is not needed.
- [OQ main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-query-occupation-and-polynomial-core-cost.md) and [complete OQ review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-query-occupation-and-polynomial-core-cost.md), OQ4.
- [RM main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/proper-q-root-mass-second-moment.md) and [complete RM review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-proper-q-root-mass-second-moment.md), RM12–13.
- [CD main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/capped-original-completion-and-terminal-variance.md) and [complete CD review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-capped-original-completion-and-terminal-variance.md), actual pathwise cap only.
- [FE main](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md) and [complete FE review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-source-current-exhaustion.md); [CQT-v2 exact author body](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/peer-audits/complete-proper-q-critical-records-2026-10-09/author/v2/complete-proper-q-critical-records-and-terminal-transport.md) and [complete CQT review](https://github.com/TheorySwampland/ising-model/blob/598710b13a1717644f44a2d00230bb814c1711ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-complete-proper-q-critical-records-and-terminal-transport.md), actual fixed-source counts and proper-T contract only.

Execution is analytical: zero mathematical programs, simulations, enumeration, symbolic checking, received helpers, shell or filesystem calls. Only self-authored exact text/UTF-8/hash and Git administrative operations are used. This pending interface note adds no independent review vote to itself or to any ancestor. Fixed pure-power normalization, the unique all-real-grid distribution and Schwartz moments, a positive non-Gaussian amplitude and full Möbius/SCT covariance remain OPEN.
