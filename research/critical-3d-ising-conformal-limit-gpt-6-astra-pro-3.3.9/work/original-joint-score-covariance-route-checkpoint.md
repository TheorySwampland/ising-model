# Original joint score–matrix covariance: bounded route checkpoint

2026-10-13 UTC. Independent analysis by **/root/source_split_review** after CFO's final author freeze and actual review reception. This is a **0-ticket checkpoint with no new uniform positive-time payment**, not a candidate claiming to solve the remaining input. No future reviewer was designated or given these formulas. Root supplied the actual-mean/signed target only. All earlier frozen objects are unchanged.

## 1. Result of this stage

Directly retaining the score–matrix covariance avoids the independent matrix-variance quantity ruled out by JVO. Its exact derivative, however, contains a field-dependent mixed covariance and a third centered moment under the original finite component normalization. The static part of that derivative is **already paid by GCL11**. The remaining terms below have not been uniformly bounded. This route has not proved an actual M1 bound, a common time interval, or a physical counterexample.

The calculation records the precise point at which a proposed Poincare argument stops. It is not counted as progress merely because an unpaid quantity can be renamed or placed on the right side of an inequality.

## 2. Unchanged law and notation

Keep the full finite ferromagnetic zero-field experiment of RSM1–5 and GCL1–6: nonnegative source w, F=Gw, unchanged rates q with q_i F_i<=w_i, and the explicit cap rho=||sqrt(Q) G sqrt(Q)||<=1 on the entire observed space, including source-free blocks. Active roots have f_k=sqrt(q_k)F_k>0. With no active root no normalized assertion is made.

The original complete sourced-plus-vacuum Q_k retains physical repeated endpoints, positive even current counts and the whole union component. Put
\[
 B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s),\quad
 d_C=m-\widetilde m_{C^c},\quad
 \Delta_C=\nabla d_C,\quad M_C=\sum_{i\in C}q_i.
\]
All matrix/tensor coordinates below are complete and ordered, with every collision. An individual B_C need not be PSD. Keep
\[
 \beta_k=4f_k^2/T_0,\quad
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\quad
 d\Pi_0=\beta_k\langle B_C,B_D\rangle\,dQ_k(C)dQ_k(D).
\]
There is one Gram inner product and the full original denominator. The actual law remains O_t=ts+B_t^{raw}, so at positive time
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tq_\Sigma/2}\zeta_{C^c}^2\zeta_{D^c}^2\zeta_\Lambda^{-3}.
\]
At t=0 use the original point mass. No trace or total-rate bound is assumed.

At each fixed output z define the old finite normalization
\[
 a=E_QR_C^2,\quad \pi(C)=Q(C)R_C^2/a,\quad
 b=E_\pi B_C,\quad \mu=E_\pi d_C,
 \quad K_{ij,r}=\operatorname{Cov}_\pi((B_C)_{ij},(d_C)_r).
\]
Root labels are temporarily suppressed. This is algebra inside the original sums; pi is not substituted for the outer law. The inherited facts are 0<a<=1, grad(log a)=-2mu and the actual Poincare constant kappa_t=t/(1-rho t) for 0<t rho<1. The latter is from RSM's actual-density curvature/entropy argument, not from a new independent output sample.

## 3. Exact differentiated joint contraction

For any scalar component-dependent function F_C(z), differentiating the finite normalization gives
\[
 \partial_\ell E_\pi F_C
 =E_\pi\partial_\ell F_C
   -2\operatorname{Cov}_\pi(F_C,(d_C)_\ell).
 \tag{J1}
\]
Indeed partial_ell pi(C)=-2pi(C)((d_C)_ell-mu_ell). Apply J1 to E_pi(B_ij d_r)-b_ij mu_r and retain all derivatives of both means. If
\[
 T_{ij,r\ell}=E_\pi[((B_C)_{ij}-b_{ij})
                  ((d_C)_r-\mu_r)((d_C)_\ell-\mu_\ell)],
\]
the cancellations give the exact finite identity
\[
 \partial_\ell K_{ij,r}
 =\operatorname{Cov}_\pi((B_C)_{ij},(\Delta_C)_{r\ell})-2T_{ij,r\ell}.
 \tag{J2}
\]
There is no assumption on the sign of either term. In particular the derivative of the component score is the **moving** deletion covariance Delta_C, not B_C.

Global spin flip makes R_C, a, pi and b even, while d_C, mu and K are odd. Thus the actual even output law has E[aK]=0. The product rule gives
\[
 \nabla(aK)=a\{\operatorname{Cov}_\pi(B_C,\Delta_C)
                     -2T-2K\otimes\mu\},
 \qquad (K\otimes\mu)_{ij,r\ell}=K_{ij,r}\mu_\ell.
 \tag{J3}
\]
The actual Poincare inequality therefore gives, for each fixed finite model,
\[
 \sum_k\beta_k E_{P_t}a_k^2\|K_k\|^2
 \le\kappa_t\sum_k\beta_k E_{P_t}a_k^2
       \|\operatorname{Cov}_{\pi_k}(B_C,\Delta_C)-2T_k-2K_k\otimes\mu_k\|^2.
 \tag{J4}
\]
Every norm includes all four derivative labels on the right. The root weights are merely nonnegative; they need not sum to one. Finite spin sums make K and its derivatives bounded for each fixed model, so the finite-energy domain is legitimate. This does not give uniform bounds on those finite constants.

## 4. The static part is old; the remainder is unpaid

At z=0, a=1, pi=Q, d=mu=K=T=0 and Delta_C=B_C. Hence J2 reduces to the covariance operator
\[
 \Gamma^0_{k,ij;r\ell}=\operatorname{Cov}_{Q_k}((B_C)_{ij},(B_C)_{r\ell}).
\]
Its full squared norm already obeys GCL11:
\[
 \sum_k\beta_k\|\Gamma_k^0\|^2\le E_{\Pi_0}g\le G_*=34/\sqrt{15}.
 \tag{J5, old GCL}
\]
The PSD object used there is a covariance operator on flattened matrices. It is not a PSD deletion matrix, and its Hilbert–Schmidt norm is not the divergent trace variance in JVO.

If one writes
\[
 Z_k(z)=\operatorname{Cov}_{\pi_k}(B_C,\Delta_C)-\Gamma_k^0
          -2T_k-2K_k\otimes\mu_k,
\]
then J4 and a<=1 yield only
\[
 \sum_k\beta_k E a_k^2\|K_k\|^2
 \le 2\kappa_t G_*+2\kappa_t\sum_k\beta_k E a_k^2\|Z_k\|^2.
 \tag{J6}
\]
Although Z_k(0)=0 in every finite model, no uniform modulus of the last expectation is proved. J6 is therefore an **unpaid interface**, not a positive-time theorem. It neither pays the complete centered curl nor the remaining signed matrix covariance in GCL20/CCS11. Those original negative and mixed terms have not been deleted from the target.

The all-real covariance cap bounds the individual spin covariance operators. It does not by itself bound the complete four-label mixed covariance in J2 after flattening and summing under the original beta weights. Replacing Delta_C by its zero-field value, dropping T, or asserting uniform continuity from Z(0)=0 would each remove an actual missing argument. Initial PT/DHT moments and GCL11 are zero-field inputs; using them for this output-dependent expectation would require a further transport estimate.

## 5. Deduplication, actual reading and scope

The proposed static covariance-operator argument was checked against GCL before being called new. It is precisely old GCL9–17, including the already paid linear curl; it is not claimed again here. CCS already retains the genuine score–matrix covariance and explains the failed independent variance shortcut. RSM already supplies the actual Poincare/entropy mechanism. J1–4 are elementary finite differentiation and a use of that old mechanism; this checkpoint claims no priority and no new completed review.

Fresh direct reads in this continuation were: GCL main1–260 (b59f53) and260–end (436a4e), covering the complete main; RSM1–160 in a58757; AC v2 main1–210 in7e5279; and MC120–280 in2214f8. CCS main167 was already completely reread before this checkpoint in7a6414. The later aggregate return containing CCS/RSM and the earlier own checkpoint reported truncation; no missing text is treated as newly read. The own earlier Gaussian checkpoint was subsequently completely returned alone in522229, repairing its truncated reread. Original-actual-mass-after-component-fee-checkpoint.md was completely reread indd05a3. Existing complete source reviews/receptions keep their historical roles; this is not a new full-source audit.

CFO's final review and delivery were personally read, accepted in a separate84-LF file, fully self-read and finally guarded before this route was recorded. CFO only obstructs a fixed-positive-exponent sufficient atom-probability fee. No CFO bound is a mathematical premise of J1–6. The earlier conditional mass-damped fee observation remains an unsubmitted deduction in a separate forming file; it is not an actual-output counterexample or a new result in this checkpoint.

No new uniform M1, D1, full L, moving tensor, signed cumulative budget, infinite current/Gram law, positive amplitude or original conformal scaling limit is proved. The original problem remains **OPEN**. No mathematical program, numerical/CAS calculation, simulation or enumeration ran. Tools were used only for text and identity administration. Only this new scratch checkpoint and its new freeze record are written; old frozen objects, other units, canonical/staging, remote and AGENTS2 are untouched.
