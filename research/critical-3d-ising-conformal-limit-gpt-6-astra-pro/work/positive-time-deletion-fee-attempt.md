# Attempt to transport the paid initial Gram deletion fee to one actual positive-time output

Ising 3.3.1. Author of this bounded attempt: /root/peer_audit_b. Date: 2026-10-12 UTC. Status: **no new payment theorem**. The conclusion is a source-checked failure to pay the specific common-output fee in §3. The elementary reductions below explain the remaining quantity; they are not counted as a new research theorem or an independent review of any predecessor.

The FQE candidate and its source/freeze remain untouched. This attempt began during its separately assigned review; the later actual FQE author reception was completed separately before this attempt was frozen. This attempt has no FQE review premise. Root assigned only the original positive-time/original-fee scope and preservation requirements; root supplied no new formulas. The author did not read another agent's unhanded mathematical draft or review. All work here is in a new scratch directory.

## 1. Original law retained

Use the finite zero-field free ferromagnetic pair model of [HM](../input/received/p71/weighted-fee-intake-intake-HM-main-e49e6d01.txt), [DC](../input/received/p72/QOL-author-DC-main-bc23af8a.txt), and [OGM](../input/received/p71/weighted-fee-intake-intake-OGM-main-83b12715.txt). Its unchanged full nonnegative source is \(X=\sum_xw_x\sigma_x\), \(F=Gw\), and rates satisfy \(q_iF_i\le w_i\). On the full observation space used in OGM, separately retain \(A=\sqrt QG\sqrt Q\), \(0<\rho=\|A\|_{\rm op}\le1\). Zero-source components may be removed from the matrix notation only by the HM factorization argument; the full physical law is not changed. If no active root exists, no normalized Gram law is formed.

For each active root \(k\), retain the exact \(Q_k\) law of the complete positive-support union of a sourced current and one vacuum current. The other endpoint has its original weight \(w_xG_{xk}/F_k\). Both currents retain all integer occupancies. A repeated endpoint cancels the odd source set and retains the physical marked root. The exact component weight includes the square of the induced-complement partition function, as in OGM2.

Let all deleted variables be zero-extended, and put
\[
 B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),
 \quad M_C=\operatorname{tr}B_C=\sum_{i\in C}q_i,\quad
 \tau_C=\|B_C\|_{\rm HS}^2,\quad s_i=\sqrt{q_i}\sigma_i .
\]
The matrix \(B_C\) is symmetric and entrywise nonnegative. It need not be positive semidefinite. All ordered entries, including collisions, are retained. With \(f_k=\sqrt{q_k}F_k\),
\[
 a_k=2f_kE_{Q_k}B_C,\quad T_0=\sum_k\|a_k\|_{\rm HS}^2,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{PTF1}
\]
Original root containment gives \(g_k(C,D)\ge q_k^2>0\). Independence applies before this Gram tilt only. The square of the component mean and the full root sum are unchanged.

The actual observation is one output \(z=ts+B_t^{\rm raw}\), or equivalently one sample \(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\). Define
\[
 R_C=\frac{\zeta_{\Lambda\setminus C}}{\zeta_\Lambda},\quad
 d_C=E_hs-\widetilde E_{\Lambda\setminus C,h}s,\quad
 \Delta_C(h)=\operatorname{Cov}_h(s)
             -\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s).
\]
For the exact pair density retain
\[
 N_{CD}(t)=E_{P_t}[R_C^2R_D^2],\qquad
 \nu_{CD,t}(dz)=N_{CD}(t)^{-1}p_t(z)R_C(z)^2R_D(z)^2\,dz ,
\]
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \tag{PTF2}
\]
The deleted output keeps noise on deleted coordinates. Its signal prior is the induced complement, not an exterior marginal of the full spin law. Overlap mass is counted twice. Normalizing \(\nu\) never discards \(N\).

These are the original finite Gram/observation objects. They are not the NS ordinary-record distribution with its two generating/target priors and actual attachment selector. This attempt proves no map between those experiments, and therefore makes no change to the NS laws, hit, future, integer record, stopping rule, selector mass or external weights.

## 2. The proposed zero-time extraction was already published

The complete fourth derivative in HM §5 retains \(4\tau_CB_C\) as well as \(4M_C^2B_C\). Trying to keep that extra term led directly to the already published [DC4–7](../input/received/p72/QOL-author-DC-main-bc23af8a.txt), whose [complete review](../input/received/p72/QOL-author-DC-review-d83caca8.txt) was then read. In particular, for
\[
 K_2(C,D)=\frac{\langle B_C^2,B_D\rangle}{g_k(C,D)},\qquad
 K_3(C,D)=\frac{\langle B_C^3,B_D\rangle}{g_k(C,D)},
\]
DC already proves
\[
 E_{\Pi_0}[M_C^2+\tau_C+3M_CK_2(C,D)+4K_3(C,D)]
 \le2+4\rho+8\rho^2\le14,
 \tag{PTF3}
\]
\[
 E_{\Pi_0}(\tau_C+\tau_D)\le28,\qquad
 E_{\Pi_0}[(M_C+M_D)^2+\tau_C+\tau_D]\le36.
 \tag{PTF4}
\]
These are existing original Gram-weighted estimates, including their exact \(T_0\) normalization. Their source-active operator norm is at most the full observation norm used here; the unchanged zero-source factorization makes the same estimates applicable. The mass-square bound alone belongs to HM; the additional deletion-covariance fee belongs to DC. None is a new result of this attempt.

Only the explicit finite fourth-Ursell deletion comparison adopted by HM/DC is used in those sources. An additional bounded primary lookup confirmed the statement of CJN Theorem 1, but no higher-order monotonicity consequence, new all-order moment or positive-time Taylor summation is adopted here.

## 3. One exact unpaid positive-time quantity

The source-checked target for this attempt is
\[
 \mathfrak D(t)=
 E_{\Pi_0}E_{P_t}\!
 \left[R_C^2R_D^2
       \bigl(\|\Delta_C(h)\|_{\rm HS}^2+
             \|\Delta_D(h)\|_{\rm HS}^2\bigr)\right].
 \tag{PTF5}
\]
It retains the original Gram factor, \(T_0^{-1}\), both component sums and the same actual output. Equivalently it is \(E_{\Pi_0}[N_{CD}E_{\nu_{CD,t}}(\|\Delta_C\|^2+\|\Delta_D\|^2)]\). At zero it equals \(E_{\Pi_0}(\tau_C+\tau_D)\le28\) by DC.

The following is only a direct reduction using OGM's already proved Poincare and drift identities. Global sign reversal makes \(E_\nu d_C=E_\nu d_D=0\). Since \(\nabla d_C=\Delta_C\), the scalar Poincare inequality in OGM7 applied to each component gives, for \(4t\rho<1\),
\[
 \mathcal E_{\rm self}(t)
 :=E_{\Pi_0}[N_{CD}E_\nu(\|d_C\|^2+\|d_D\|^2)]
 \le\frac{t}{1-4t\rho}\mathfrak D(t).
 \tag{PTF6}
\]
The weights \(B_C\) in OGM's \(U_k=E_{Q_k}(R_C^2B_C)\) stay fixed. Its original balances and the existing inequalities
\(\mathcal E_\nabla\le2\mathcal E_{\rm self}\),
\(\mathcal E_{\rm curl}\le3\mathcal E_{\rm self}\)
therefore give
\[
 \mathcal L' \le-\mathcal M+
                   \frac{3t}{1-4t\rho}\mathfrak D(t),\qquad
 \mathcal R_{\rm curl}\le-\mathcal M+
                   \frac{4t}{1-4t\rho}\mathfrak D(t),
 \tag{PTF7}
\]
where \(\mathcal L=E_{\Pi_0}N_{CD}\) and
\(\mathcal M=E_{\Pi_0}[N_{CD}(M_C+M_D)]\).
Every factor \(N\) is restored before these inequalities. The negative mass is kept in both lines. No sign is assumed for an individual pair score product.

Thus, for example, an actually proved class-uniform \(\mathfrak D(s)\le K\) on \(0\le s\le t_0<1/(4\rho)\) would give
\[
 \mathcal L(t)\le
 1+3K\int_0^t\frac{s}{1-4\rho s}\,ds
 \le1+\frac{3Kt^2}{2(1-4\rho t)}.
 \tag{PTF8}
\]
This is a conditional consequence of the old identities, not a payment of its hypothesis. For a family with the common cap \(\rho\le1\), a common \(t_0<1/4\) would keep the displayed denominator uniformly positive; model-dependent continuity intervals do not do so. The bound would not by itself prove the curl sign, since PTF7 retains \(\mathcal M\). A bound at zero supplies no uniform neighborhood in a changing family. Fixed finite-model continuity is insufficient for the scale-uniform use under discussion.

No bound on PTF5 uniform in the original critical Gaussian scales and the necessary approximants has been obtained in this attempt. Nor has divergence or failure of such a bound been proved. The missing input is the actual \(R_C^2R_D^2\)-weighted transport of the *whole moving deletion covariance norm*, not an unweighted root mass moment.

## 4. Why the tested direct substitutions do not pay PTF5

The two shortcuts tested here have already been excluded or scoped by the published leaf calculations.

- [LME12–16](../input/received/p72/PTF-author-LME-main-314addf5.txt), with its [complete review](../input/received/p72/PTF-author-LME-review-322ef952.txt), gives a three-site path in the unchanged finite proportional-rate class and a positive original Gram atom \(C=D=\{0\}\). Its initial entry \(B_C(1,2)=0\), yet
  \(E_{P_t}[R_C^4|\Delta_C(h)_{12}|^2]>0\) for every \(t>0\). The explicit small-time coefficient in its rational example is \(23/1024\). Thus even actual averaging does not justify an entry-by-entry multiplicative replacement by the same initial entry. This is a published obstruction, not a new example here.
- [LSN11](../input/received/p72/PTF-author-LSN-main-2a0ccc83.txt), with the [completed v2 review](../input/received/p72/PTF-author-LSN-review-c45ea047.txt), excludes a graph-uniform deterministic replacement of the whole moving norm by \(\tau_C\), including the original \(R_C^4\), on its finite star family. Its actual estimate LSN3 does pay one deleted leaf after using its original marginal rate. It covers that single component in that star family; it does not cover all original \(C,D,k\) in PTF5. The unsuccessful fetch of an unversioned review was not used; the final v2 was located from the published batch report and read completely.

Neither example is an actual original-Gram-average counterexample. LME's initial whole norm is positive. LSN's successful actual averaging shows why its deterministic bad fields cannot be substituted for a negative conclusion about the expectation. Their finite paths/stars do not become the fixed critical cubic graph.

The other available direct bound is [OGM9–14](../input/received/p71/weighted-fee-intake-intake-OGM-main-83b12715.txt). Its coordinate absorption pays the outside diagonal but retains
\[
 \mathcal S_R=\lambda_R^{-2}
   \sum_{x\ne y}w_R(x)w_R(y)G(x-y)^2.
 \tag{PTF9}
\]
The [complete SFA audit](../input/received/p69/CPE-SFA-main.txt) and [review](../input/received/p71/weighted-fee-intake-intake-SFA-review-4729c3c9.txt) identify
\(\mathcal S_R\asymp R^3B_R/\lambda_R^2\), \(B_R=\sum_xw_R(x)G(x)^2\), for the original \(q_R=w_R/\lambda_R\), \(\lambda_R=F_R(0)\). Its all-real growing envelope and its separately conditioned common H/SQ logarithm do not supply a uniform fee. This attempt has not improved that estimate or changed \(\lambda_R\).

## 5. Remaining limits, application boundary and disposition

Even a future PTF5 payment would first control the fixed-mark \(\mathcal L\) through PTF7–8. The old [HM15 actual fourth-tensor identity](../input/received/p71/weighted-fee-intake-intake-HM-main-e49e6d01.txt) still contains
\[
 E_{\Pi_0}\left[
 \frac{N_{CD}}{g_k(C,D)}
 E_{\nu_{CD,t}}
 \langle \Delta_C-2d_Cd_C^{\mathsf T},
         \Delta_D-2d_Dd_D^{\mathsf T}\rangle_{\rm HS}
 \right].
 \tag{PTF10}
\]
Its inverse Gram factor and signed moving contraction are different from PTF5. They have not been discarded or bounded. A raw \(Q_k\) moment cannot be transferred by removing \(g\) and then ignoring the remaining \(4\sum_k f_k^2/T_0\).

The comparisons above are finite statements at their displayed hypotheses. No new complete-current or full-observation exhaustion is proved. Applying a future uniform estimate to the original Gaussian source must use the original rate, complete source, full positive union component and actual output; it must justify the fixed-\(R\) outer/current and observation limits before the all-real \(R\to\infty\) claim. Neither a separately selected scale family nor a finite-volume continuity radius may be substituted for that order.

No NS attachment-density cost, no positive selection mass, no \(P60.28\) weighted light-first/large-connector remainder and no macroscopic original-pool response is paid here. The full pure-power, all-Schwartz, non-Gaussian conformal-limit conjunction remains OPEN.

**Disposition:** preserve this as a bounded failed transport attempt with an explicit existing-result duplication check. Do not count PTF1–10 as ten new lemmas; PTF6–8 are explanatory consequences of published Poincare/drift identities, and the sought uniform PTF5 hypothesis remains unpaid. No independent review or author acceptance of this new record is predeclared.

## 6. Actual source and execution record

The companion personal-source-ledger records each exact body, fixed ref, current full reading or older personal reuse, and the few partial navigation reads. This author's complete new mathematical intake is HM, OGM, SFA, DC, LME and LSN main/review bodies, plus the existing OGM/SFA acceptances. The peer source-only intake was navigation and did not replace these readings. No new proof or old review vote is supplied by the file identities.

All differentiation and inequalities here were checked by hand. Tools only read published sources, searched bounded text, copied exact text into this new directory, parsed metadata, and checked bytes/LF/CR/SHA256/Git blob. No mathematical program, enumeration, simulation, CAS, received script or Git command was run. No canonical, peer, shared, old frozen, remote or Forum object was modified. AGENTS2 was not read.

