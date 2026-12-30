# Physical FK normalization of an actual attachment fee, and its recovery cost

Ising 3.3.4. **AFN-v1 author candidate; not yet independently reviewed.** New author: /root/explore_occupation. The parent supplied the question and FM source navigation, and received status descriptions, but supplied no new proof step or repair. No DGT or PRT/synthesis body was accessed. Original problem **OPEN**.

The question is whether the ordinary physical FK/current mass comparison in peer 3.3.2 pays the actual attachment cost left by RADM. There is a restricted positive answer: a conditional FK mass factor defines an admissible original completed score, and its attachment fee tends to zero with an explicit magnetic-modulus power on the existing record family. It also pays bounded inverse-factor sectors of the original weighted fee. The result does not pay the inverse factor needed to recover the whole fee, the original squared-allocation cost kappa, or unweighted query-origin escape. A separate calculation below shows why the direct FM-probability/RADM-norm bound becomes vacuous.

## 1. Same source experiment; two different normalizations

Use precisely RADM's original critical free nearest-neighbor state and, for each real R>=1,
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 V_R=\sum_{u,v}w_R(u)w_R(v)G_{uv},\quad
 \lambda_{B,R}=(G*w_R)(0),\quad \lambda_{M,R}=V_R/W_R .
 \tag{AFN1}
\]
Subscript B denotes the RADM normalization; M denotes the magnetic normalization in FM. Set \(\mathfrak m_R=m_c(1/\lambda_{M,R})\). This magnetic value is unrelated to the query factor \(m_k\). FM20 supplies the fixed constant
\[
 \vartheta_0=\inf_{R\ge1}W_{R/\sqrt2}/W_R>0,\qquad
 \vartheta_0\lambda_{B,R}\le\lambda_{M,R}\le\lambda_{B,R}.
 \tag{AFN2}
\]
FM's critical passage gives both lambdas tending to infinity and \(\mathfrak m_R\to0\) through all real R. No pure power or Binder collapse is used.

The original probability remains
\[
 P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},
 \qquad \pi_R(u,v)=w_R(u)w_R(v)G_{uv}/V_R .
 \tag{AFN3}
\]
The independent target pair x,y has total mass one and does not source either current. All ordered repeated physical labels remain; boundaries alone use XOR. Let K be the complete positive-support root union \(K_a\cup K_b\) of \(n_1+n_2\), counting a shared component once, and let
\[
 A_R=\sum_{z\in K}w_R(z).
\]
In particular \(0<A_R\le W_R\), including singleton roots and positive even counts. We do not require \(K_a=K_b\).

As an auxiliary proof kernel only, append independent Bernoulli variables \(\zeta_e\) of parameter \(1-e^{-\beta_c}\) to the *first* current and put
\[
 \widehat P_R=P_R\otimes{\rm Ber},\qquad
 \Omega^{\rm phys}=\operatorname{supp}(n_1)\cup\zeta,\qquad
 S_R=\sum_{z\in C_a(\Omega^{\rm phys})}w_R(z).
 \tag{AFN4}
\]
FM16 identifies the conditional FK law, given a,b, with the ordinary FK law conditioned on \(a\leftrightarrow b\). Thus its marked marginal is FM3, with C there equal to V here. S_R is also the mass of the FK component of b almost surely. This assertion concerns the FK component; it does not assert containment of the entire double-current K. The independent vacuum current remains in A_R and in the original experiment.

## 2. A root-union version of FM's ratio bound

FM14–15 and ordered source symmetry give
\[
 E_{P_R}A_R\le2\lambda_{B,R}
       \le K_0\lambda_{M,R},\qquad K_0=2/\vartheta_0 .
 \tag{AFN5}
\]
Indeed the union mass is at most the sum of the two individual root masses; each has the FM15 mean at most \(\sup_z(G*w_R)(z)=\lambda_{B,R}\). The target pair integrates out. This factor-two argument avoids any extra critical root-equality assumption.

Write \(D_0=(1+\coth1)\sqrt{K_0}\). For every \(0<\varepsilon\le1\), FM9 and Markov, in this same joint probability, imply
\[
 \widehat P_R(A_R\ge\varepsilon S_R)
 \le \min\{1,D_0\sqrt{\mathfrak m_R/\varepsilon}\}.
 \tag{AFN6}
\]
For completeness, splitting at \(S_R=L\lambda_{M,R}\) gives
\(L\mathfrak m_R/\tanh L+K_0/(\varepsilon L)\).
Take \(L=\sqrt{K_0/(\varepsilon\mathfrak m_R)}\ge1\). Neither the split nor the choice uses independence of A_R and S_R.

Let \(T_R=A_R/(A_R+S_R)\in(0,1)\). If \(0<t<1\), then \(T_R>t\) implies \(A_R/S_R>t\). Layer-cake and AFN6 therefore give, for every fixed \(p>1/2\),
\[
 E_{\widehat P_R}T_R^p
 \le \min\left\{1,\frac{pD_0}{p-1/2}\sqrt{\mathfrak m_R}\right\}.
 \tag{AFN7}
\]
The integral used is \(p\int_0^1 t^{p-1}\widehat P(T_R>t)\,dt\); replacing the probability by \(D_0\sqrt{\mathfrak m_R/t}\) gives the displayed constant. This extends the already proved FM ratio statement to the root union needed by RADM. It is not a new magnetic or coupling theorem.

## 3. Conditional averaging makes an admissible original score

A score depending on the subsequently sampled zeta would violate the pre-color/noise domain written in RADM6. We therefore do not insert such a random score into that contract. On the original completed-current sample define instead
\[
 \mathsf D_R
   =E_\zeta\!\left[(A_R+S_R)^{-1}\mid a,b,x,y,n_1,n_2\right].
 \tag{AFN8}
\]
This is an ordinary measurable function of the *original* completed sample. The FK coins have already been integrated out. Countable finite-path connectivity makes the kernel measurable. Since \(0<A_R,S_R\le W_R\),
\[
 \frac1{2W_R}\le\mathsf D_R\le\frac1{A_R}<\infty .
 \tag{AFN9}
\]
No new randomization is supplied to the stopping policy, and no existing physical coloring/noise law is conditioned or replaced.

Retain RADM's exact admitted finite-cap construction, original \(k<\nu\), supported \(h_k^+\), actual heavy and second-answer/magnitude mixture, allocation \(a_k=m_k\omega_k/\varpi_k\), and physical hit fraction \(\mathfrak t_k\). Put
\[
 F_k^{\rm rel}=w_R(z_k)\mathsf D_R,\qquad
 j_w=\sum_{k<\nu}h_k^+a_k\mathfrak t_k w_R(z_k).
 \tag{AFN10}
\]
RADM10 puts every permitted query origin in the same K. Thus \(w_R(z_k)\le A_R\) and \(0\le F_k^{\rm rel}\le1\). Set unused-node scores to zero. F_rel is original completed-current measurable and uses no subsequently sampled physical coloring/noise variable, so it is a permitted RADM6 score. This is a measurability assertion, not an unconditional independence claim. The original remaining denominator varpi and hit fraction have not changed. The extra D is a score factor, not a redefinition of the attachment density.

For a finite index horizon, RADM7 and RADM10 give
\[
 j_{w,N}\le\sum_{k<\nu\wedge N}h_k^+a_kw_R(z_k)
       \le\Delta\,\xi A_R,\qquad \Delta=6.
 \tag{AFN11}
\]
Here one allocation factor is cancelled against one actual loss factor. We use \(L_k\le\xi\), not \(L_k\le Z_0\) or \(L_k\le\Lambda\). Keeping the true hit fraction in the definition, and using its upper bound only in AFN11, does not identify this density with raw CCL occupation.

Nonnegative monotone convergence removes N. Since D is the same original completed factor at every index, Tonelli and AFN8 give the exact restoration and bound
\[
 \mathcal C(F^{\rm rel})=E_{P_R}[\mathsf D_Rj_w]
   =E_{\widehat P_R}\frac{j_w}{A_R+S_R}
   \le\Delta E_{\widehat P_R}[\xi T_R].
 \tag{AFN12}
\]
No unread-first conditional projection is used in this proof; in particular D, K and S have not been held fixed through RADM9.

Fix \(s>1\), write \(p=s/(s-1)\), and suppose \(C_s(R)=E_{P_R}\xi^s<\infty\). Holder in the same joint law and AFN7 yield
\[
 \boxed{\quad
 \mathcal C(F^{\rm rel})
 \le\Delta C_s(R)^{1/s}
       \left(\frac{pD_0}{p-1/2}\right)^{1/p}
       \mathfrak m_R^{\,1/(2p)} .
 \quad}
 \tag{AFN13}
\]
The independent mass-one FK proof kernel preserves the xi moment. No product of the means of xi and T, nor a conditional-history xi moment, is used.

On precisely RADM19's strict record family E_(5/4), RADM23 gives
\(C_\xi=\sup_{R\in E_{5/4}}E_{P_R}\xi^{5/3}<\infty\).
Consequently \(p=5/2\) gives
\[
 \boxed{\quad
 \mathcal C(F^{\rm rel})
 \le C_{\rm rel}\,\mathfrak m_R^{1/5}\longrightarrow0,
 \qquad
 C_{\rm rel}=\Delta C_\xi^{3/5}(5D_0/4)^{2/5},
 \quad R\in E_{5/4}.
 \quad}
 \tag{AFN14}
\]
This holds uniformly over each already admitted finite cap and original permitted stopping/mask/target construction. It does not define an infinite-cap process. Only the old initial \(5/3\) moment is needed for AFN14; the new sixth root moment in OPRM is not being claimed as its essential input. FM holds at all real scales, so restricting it to this already fixed family uses no intersection theorem. For other scale families the explicit C_s(R) remains.

The all-real bound \(E\xi\le3\), by itself, does not make \(E[\xi T_R]\) tend to zero from \(T_R\to0\) in probability. That uniform-integrability shortcut is not used.

## 4. The original sectors paid, and the inverse factor left

For any deterministic B>0, let \(E_{B,R}=\{\mathsf D_R^{-1}\le B\}\). On this event \(w_R(z_k)\le B F_k^{\rm rel}\). Positivity of the exact attachment functional gives
\[
 \begin{split}
 \mathcal C\!\left(w_R(z_k)1_{E_{B,R}}\right)
       &\le B\,\mathcal C(F^{\rm rel}),\\
 \mathcal C\!\left(1_{\{|z_k|\le uR\}}1_{E_{B,R}}\right)
       &\le e^{u^2/2}B\,\mathcal C(F^{\rm rel}) \qquad(u\ge0).
 \end{split}
 \tag{AFN15}
\]
Both scores are bounded original completed scores. The second inequality uses the same centered Gaussian inside the stated ball. Any further original completed restriction may be inserted. On E_(5/4), the corresponding sectors vanish if respectively \(B_R\mathfrak m_R^{1/5}\to0\) or \(e^{u_R^2/2}B_R\mathfrak m_R^{1/5}\to0\). If the existing excess/connected comparison is applied, use it once on the final bounded score and retain its ordinary correction. No unbounded-score ordinary comparison is made here.

These are genuine restricted fees, but no positive proportion of the original fee has been proved to satisfy the gate. In fact FM4 with the nonnegative function g(S)=1/S gives the exact marked inverse first moment. Therefore
\[
 E_{P_R}\mathsf D_R
   \le E_{\widehat P_R}(1/S_R)=1/\lambda_{M,R},\qquad
 P_R(E_{B,R})\le\min\{1,B/\lambda_{M,R}\}.
 \tag{AFN16}
\]
The equality follows from size bias: \(E_{P_w}[(S/\lambda_M)(1/S)]=1/\lambda_M\). Gaussian roots have strictly positive source mass. This uses neither a new magnetic estimate nor a fresh source schedule. A bounded gate is small under the original probability; this fact is not a statement about its actual attachment-selected mass.

The exact recovery split exhibits the unresolved term:
\[
 \mathcal C(w_R(z_k))
 \le B\,\mathcal C(F^{\rm rel})
   +\mathcal C\!\left(w_R(z_k)1_{\{\mathsf D_R^{-1}>B\}}\right).
 \tag{AFN17}
\]
No bound making the second term small has been proved. The crude deterministic inverse bound in AFN9 gives only \(\mathcal C(w)\le2W_R\mathcal C(F^{\rm rel})\), with its full growing cost. It is not legitimate to drop that cost.

## 5. Direct density transport of FM's ratio estimate is vacuous

This paragraph checks one concrete proposed shortcut, not every possible use of FM. Suppose the same-family RADM bound is
\(\|j_F\|_q\le D_q\lambda_{B,R}^{\alpha}\), with fixed \(1<q\le2\), \(\alpha=1-1/q>0\), fixed positive D_q and the required Gaussian score envelope. Extend j_F by the mass-one FK proof kernel. For fixed \(0<\varepsilon\le1\), Holder and AFN6 yield only
\[
 E_{\widehat P_R}[j_F1_{\{A_R\ge\varepsilon S_R\}}]
 \le\min\left\{3,\,
 D_q\lambda_{B,R}^{\alpha}
 [\min\{1,D_0\sqrt{\mathfrak m_R/\varepsilon}\}]^\alpha
 \right\}.
 \tag{AFN18}
\]
The displayed certificate does not approach zero. Indeed ferromagnetic field/coupling monotonicity, already used in FM7, compared with the isolated single spin gives \(m_c(h)\ge\tanh h\). For \(\lambda_{M,R}\ge1\), concavity on [0,1] gives
\[
 \mathfrak m_R\ge(\tanh1)/\lambda_{M,R},\qquad
 \lambda_{B,R}^{\alpha}\mathfrak m_R^{\alpha/2}
 \ge(\tanh1)^{\alpha/2}\lambda_{B,R}^{\alpha/2}\longrightarrow\infty .
 \tag{AFN19}
\]
Eventually the inner minimum in AFN18 uses the FM expression, and its second outer entry diverges; the stated bound then reduces to three. Thus the hoped-for rate \(\lambda_B^2\mathfrak m_R\to0\) for this shortcut is incompatible even with the single-spin comparison. This is a failure of this supplied upper-bound calculation. It is not a lower bound on the actual exceptional probability or selected mass, and not a counterexample to another possible physical estimate.

For the crude \(2W_R\) recovery of AFN14 the same comparison and \(\lambda_{M,R}\le W_R\) give \(W_R\mathfrak m_R^{1/5}\ge(\tanh1)^{1/5}W_R^{4/5}\to\infty\). Hence that particular recovery certificate is also vacuous. These observations explain why a small relative mass or relative fee must not be reported as the original payment.

## 6. Kappa, the true conditional denominator, and spatial escape remain

RADM30 retains the original squared-allocation quantity
\[
 \kappa_w=\mathcal C(a_kw_R(z_k))
 =E_{P_R}\sum_{k<\nu}L_k1_{\mathscr I_+}
   p_{\eta_k}q_{{\rm op},k}m_k^2\rho_k\omega_k\theta_k\,w_R(z_k),
 \quad
 \theta_k=\frac{E_P[\mathfrak t_k\mid\mathcal F_k^T,\mathrm{heavy}]}
                 {\varpi_k}\in[0,1].
 \tag{AFN20}
\]
There are two m_k factors because kappa has a second allocation. The original second-answer/count mixture, actual post-heavy first source and remaining normalizer remain as in RADM; \(\theta_k\) is not the global hit probability.

AFN11 cancels only the single allocation in j_w. It cannot be applied to the second allocation in kappa. Moreover D is not measurable in RADM's coarse field \(\mathcal G_k^{2,q1}\): it depends on the unread first current. For a proposed D-weighted kappa, the conditional factor that must actually be controlled is
\[
 \mathscr U_k(\mathsf D_R)
   =\frac{\omega_k}{\varpi_k}
        E_{\alpha_k}[\mathfrak t_k\mathsf D_R],
 \qquad \alpha_k=P_{D_k}^{A_k}
 \text{ with its actual first source and complete second current fixed}.
 \tag{AFN21}
\]
For a coarse score phi, the restored integrand is \(h_k^+m_k\phi_k\mathscr U_k(\mathsf D_R)\), where \(\phi_k=a_kw_R(z_k)\) for this proposed cost. This is a direct disintegration, with nonnegative truncation if needed. The old inequality pays only \(\mathscr U_k(1)\le1\). FM's original source-pair average supplies no uniform estimate of AFN21 on arbitrary rare histories, nor the inverse-factor tail required to undo D. We prove neither a new \(o(\lambda_B)\) kappa estimate nor a physical high-allocation entropy bound.

Likewise the original unweighted clock is bounded by \(\Delta|K|\), while the clock used here is bounded by \(\Delta A_R\). AFN2 compares two source normalizations, not \(|K|\) with A_R. Inside a ball one may pay \(e^{u^2/2}\), as AFN15 does; outside it Gaussian weights can be arbitrarily small. FM provides no spatial-radius estimate converting the vanishing mass ratio to query-origin escape.

FM24–29 concern the distinct subcritical row \(y\sim G_\beta(0,y)/\chi_\beta\), with a fixed origin and beta-dependent currents. They were read for scope, but are not substituted for the critical double Gaussian-pair law AFN3 or its stopped-history posteriors. No different source schedule or selected-scale family is silently intersected.

## 7. Sources, actual formation, and status

The four direct full bodies are [FM main](../../../physical-fk-fees-boundary-colors-and-gate-range/afn/sources/FM-main.md), [its complete review](../../../physical-fk-fees-boundary-colors-and-gate-range/afn/sources/FM-review.md), [RADM main](RADM-main.md), and [its complete review](RADM-review.md). FM's two canonical blobs are a567f491a43e178a5c53923f9dcf73ee7111d78e and d20bf748c255ca7b277a5248cda6b1550077860f at fixed cut e2b23524f92a8807ac1993f75d6ca8f174e81fa8. Their full embedded source/scope accounts were read. This author's own full source reading and exact receipt-byte binding are separate from the frontier surveyor's reading. RADM is bound to its exact local author and final-review objects, not assigned that FM cut.

FM owns its magnetic lower tail, first-current ordinary FK coupling, Gaussian comparison, one-visit mean and current/FK separation. Its critical complete-current/localization and magnetic-continuity ancestry remains at its stated scope; this manuscript does not claim a new complete audit of those ancestors. RADM owns the original density, actual stopped allocation cancellation, rooted query clock and stated initial-moment/family contract. Its source contributions and older author corrections remain intact. The elementary moment integration, Holder and positivity are general tools, not separately claimed discoveries.

The new bounded composition is AFN8–AFN15: average the auxiliary FK coins before defining an actual completed score, use the single-allocation rooted clock in the same P, and obtain a magnetic-modulus payment with its explicit recovery gate. AFN16–AFN21 identify what has not been paid. The preliminary idea of putting a raw future zeta-dependent score directly into RADM was rejected before drafting; conditional averaging is essential. The alternative direct-density transport and crude inverse recovery were explicitly tested above and do not close.

All source/current laws are taken at each fixed R with full summable Gaussian source restored, as in the completed FM and RADM contracts, before R varies. The new proof operates on those actual laws; it does not pass an unbounded new observable using bare local TV. All sums and kernel exchanges in AFN10–AFN13 are nonnegative; the finite index approximation preserves k<nu and every admitted finite cap. Root singletons, positive even counts, repeated labels and zero-fee branches are retained.

This is an author candidate with zero new independent review votes and zero ancestor votes. All work was analytic; tools only read/copy text, inspect exact paths and JSON, and compute byte identities. No mathematical program, CAS, enumeration, simulation, received-helper code-body read/execution, Git CLI, remote write or peer/old-frozen edit occurred. The original non-Gaussian conformal-limit goal, unrestricted original fee, actual kappa improvement, unweighted escape, positive native response and the full all-real fixed-power field remain **OPEN**.
