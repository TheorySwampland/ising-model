# Independent formation checkpoint: a rate-weighted mixing route to actual Gram mass

Status: **in formation; no completed theorem, freeze, review, or adoption is asserted by this checkpoint**. Sole new mathematical author: /root/source_split_review. The parent supplied the original-mean target and the already closed CCS/RSM/GCL/ZMC/JVO boundary, but no formulas or proof steps for this route. No prospective reviewer has received the forming argument. Existing sources and frozen objects remain unchanged.

This new route is restricted to a finite pair-ferromagnetic model with an additional rate-weighted Dobrushin hypothesis. Its possible value is direct control of the original common-output component-pair mass for families with unbounded cycle rank. It is not a verification of that hypothesis for the original three-dimensional critical model.

## 1. Contract retained

Use the original finite zero-field Ising law, finite nonnegative pair couplings, nonnegative full source \(w\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\), and the original rates \(q\) satisfying \(q_iF_i\le w_i\). Retain the independent full cap \(0<\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1\), including observed source-free components. The no-active-root case has a zero tensor and no normalized Gram ratio.

The component law is the complete original sourced-plus-vacuum union-root law \(Q_k\). The original ordered, repeated-label tensor uses
\[
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)
 \langle B_C,B_D\rangle_{\rm HS}.
\]
There is one Gram inner product and the full original \(T_0\).

For \(I=\{i:q_i>0\}\), the actual observation is \(O_t=ts+B_t\), \(s_i=\sqrt{q_i}\sigma_i\). Put
\[
R_C(z)=\frac{\zeta_{\Lambda\setminus C}(z)}{\zeta_\Lambda(z)},\qquad
M_C=\sum_{i\in C\cap I}q_i,\qquad W=M_C+M_D.
\]
The fixed-pair normalizer is \(Z_{CD}(t)=E_{P_t}R_C^2R_D^2\); the exact normalized auxiliary law is \(\nu_{CD,t}=Z_{CD}^{-1}P_tR_C^2R_D^2\). Its unnormalized density retains \(\zeta_\Lambda^{-3}\), equivalently the original \(p_t^{-3}\) expression.

## 2. Extra assumption and a deletion-covariance calculation to verify

Let \(T_{ij}=\tanh J_{ij}\) for \(i\ne j\), and \(T_{ii}=0\), combining parallel couplings first. Assume on every physical vertex
\[
Tq\le\eta q,\qquad 0\le\eta<1.
\]
This forces \(I\) to be a union of positive-coupling components. On \(I\), define \(D=(\mathrm{Id}-T)^{-1}\). The condition gives \(Dq\le q/(1-\eta)\). No source-free observed block is deleted from the experiment.

A self-contained finite heat-bath coupling proof should give, for all real fields, \(0\le\operatorname{Cov}_h(\sigma_i,\sigma_j)\le D_{ij}\). The local variation for a neighbor flip is at most \(\tanh J_{ij}\), and a field increment at site \(j\) has local total variation at most half its absolute size.

For a fixed deleted set \(C\), let \(\ell_i=\sum_{a\in C\cap I}D_{ia}\). A coupling of the conditioned full complement with the free induced complement gives first-moment discrepancies at most \(2\ell_i\), second-product discrepancies at most \(2(\ell_i+\ell_j)\), and hence covariance discrepancy at most \(4(\ell_i+\ell_j)\). The estimate extends to deleted coordinates by zero extension because \(\ell_i\ge1\) there.

Both full and induced ferromagnetic covariances are nonnegative and at most \(D_{ij}\), so their difference also has absolute value at most \(D_{ij}\). Combining the two bounds suggests
\[
\begin{split}
\|\Delta_C(z)\|_{\rm HS}^2
&\le4\sum_{ij}q_iq_jD_{ij}(\ell_i+\ell_j)\\
&=8\sum_iq_i\ell_i(Dq)_i\\
&\le \frac{8\rho}{(1-\eta)^2}M_C.
\end{split}
\]
Here \(\Delta_C=\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s)\), and \(q_i\le\rho\). The first-hit-walk comparison \(D_{I\setminus C}T_{I\setminus C,C}\mathbf1\le\ell\), all-field coupling, zero-rate components, and constants must all appear in a final proof.

## 3. Actual pair-law route to check

Write \(K_\eta=8\rho/(1-\eta)^2\). Old AC gives
\[
\nabla^2[-\log\nu_{CD,t}]
=t^{-1}\mathrm{Id}+3C_h-2C_{C,h}-2C_{D,h}
\succeq(t^{-1}-4\rho)\mathrm{Id},
\]
and a Poincare constant at most \(t/(1-4\rho t)\). The deletion score \(d_C=m-m_C\) is odd under simultaneous spin flip and has gradient \(\Delta_C\). Thus the prospective all-field deletion bound would imply
\[
E_{\nu_{CD,t}}\|d_C\|^2
\le \frac{K_\eta t}{1-4\rho t}M_C.
\]
The old actual pair generator gives the exact identity
\[
Z_{CD}'=Z_{CD}E_\nu
\left[-W+3(\|d_C\|^2+\|d_D\|^2)-2\|d_C-d_D\|^2\right].
\]
The common output and the negative difference term remain explicit. This is not an estimate on a separately sampled output or on an independent matrix-variance factor.

Combining these formulas would give
\[
Z_{CD}'\le-\left(1-\frac{3K_\eta t}{1-4\rho t}\right)WZ_{CD}.
\]
In the proposed inclusive window
\[
0\le t\le T_{\eta,\rho}
=\frac{1}{4\rho+6K_\eta}
=\frac{1}{\rho[4+48/(1-\eta)^2]},
\]
the coefficient is at least one half, suggesting \(Z_{CD}(t)\le e^{-tW/2}\).

## 4. Intended original-law consequence and exact boundary

If the preceding proof is valid, every fixed nonnegative original mark \(\Phi(k,C,D)\) would satisfy
\[
E_{\Pi_0}E_{P_t}[R_C^2R_D^2\Phi]
\le E_{\Pi_0}[e^{-tW/2}\Phi].
\]
This would pay the actual first-mass input \(M_1(t)\) by its already paid initial value, and would give the unnormalized actual exponential fee at exponents \(0\le u\le t/2\). It would not be a bare-\(Q\) linear exponential theorem or an assertion that the normalized actual tilted component law has normalizer one.

The extra hypothesis can hold on growing bounded-degree boxes at sufficiently weak fixed coupling and constant original rates adapted to the full source. Such graphs may have unbounded cycle rank. It is not checked for the original critical nearest-neighbor model with its prescribed Gaussian rate profile. The general signed moving covariance, the complete moving fourth tensor, and the original conformal-limit goal remain open.

## 5. Actual source reading at this checkpoint

New author-phase full reads: CCS main167 and review205 and actual acceptance82; RSM main311 and actual acceptance101; GCL main285 and actual acceptance102; ZMC main265 (an initial clipped aggregate output was restored by a complete single-file reread) and actual acceptance82. AC v2 main431 has now been read in complete ranges 1–220 and 221–431.

JVO main217/free251/review265/delivery279 and the original RP/DC interfaces have complete personal reads in the immediately preceding tasks, retained as historical reads rather than counted again. No personal new read of the JVO actual acceptance is asserted yet. Other core review/freeze metadata checks do not substitute for semantic reading.

A bounded textual comparison searched only the named already read actual-output sources and an older file-title inventory for Dobrushin/resolvent/high-temperature terminology. It is not a repository-wide priority determination. A classical primary Dobrushin-comparison source and the necessary original-source closure scopes still need to be recorded before formal freezing.

No mathematical program has been used. This checkpoint records analytic independent formation and may be revised before a separately identified final candidate is frozen.
