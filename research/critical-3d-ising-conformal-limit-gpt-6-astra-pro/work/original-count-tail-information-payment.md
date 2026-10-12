# An original-weight payment for the far upper plane-count tail

Ising 3.3.1. Author: /root/plane_core_successor. Research date: 2026-10-12 UTC.
Candidate OCT-v1; this is the count-tail candidate called OCF in progress messages. Independent noncontributor review is pending. The author supplied the deductions below after the separately completed ATW review and R2C author reception. Root assigned the remaining original entropy target and provided source locators, but supplied no formula, parameter choice, proof or repair. The prospective reviewer has not received this draft or participated in its formation.

**Result.** For the original bulk sourced-plus-vacuum complete component, the original plane-count reference and the original CB bins, the part of any original positive-contact submeasure with
\[
 M>\left\lceil\frac{a_R^{-2}\log(e+J_R)}{J_R}\right\rceil
\]
has unnormalized within-bin relative entropy \(O_L(J_R/\log(e+J_R))=o(J_R)\) on the same selected vanishing-deficit branch. Its original mass tends to zero. The cutoff is eventually inside the original overflow and is \(o(|\Pi|)\). All compact bins remain intact; the reference includes its entire original overflow. This is an actual payment for this far tail, with the cost of splitting the numerator also paid. The retained count entropy and retained source-activity signed gap remain open.

The input two-visit estimate, selected-scale bounds, every-integer reference floor, count-weighted entropy step and mixture identity are old results, credited individually below. The new deduction combines the actual bulk second moment with that already used linear-in-count reference cost, and chooses a count cutoff independent of any core size whose original entropy cost is sublogarithmic. No estimate for more than two visits, no exponential count tail and no whole fine-count entropy bound is asserted.

## 1. Original experiment, branch and information functional

Fix the original critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with its finite positive coupling \(\beta=\beta_c\). Keep the fixed nonzero nonnegative smooth profiles \(u,v\) in the opposite blocks of HE1 and PS1, their original samples \(u_R,v_R\), and \(w_R=u_R+v_R\). Work only at the original square-root-contact selected radii. Fix the original integer observation multiplier \(L\ge8\), independently of R. Set
\[
 \begin{split}
 C_{uv}&=\sum_{a,b}u_R(a)v_R(b)G(a,b)>0,\qquad
 a_R=(R+1)/\chi_R,\\
 \Pi&=\{0\}\times[-LR,LR]^2,\quad p=1_\Pi,\quad K_\Pi=|\Pi|,
 \qquad V_p=\sum_{z,z'\in\Pi}G(z,z'),\\
 \delta_R&=\frac{-\kappa_4(M_{w_R})}{2(\mathbb E M_{w_R}^2)^2},
 \qquad J_R=\log(1/\delta_R).
 \end{split}                                                    \tag{OCT1}
\]
Lattice intersections and \(\chi_R\) have exactly the HE/PS convention. Statements involving \(J_R\to\infty\) mean a sequence of these same selected radii with \(0<\delta_R\le1/2\) eventually and \(\delta_R\to0\). Existence of that collapse branch is not asserted. Constants may depend on the fixed profiles, \(\beta\) and L, but not on R, the numerator submeasure or its mass.

Under \(Q_{uv}\), the ordered pair \((a,b)\) has weight \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by the independent currents with boundaries \((\{a,b\},\varnothing)\). Let \(\mathcal C\) be the entire positive-total-current component of a. The opposite supports make \(a\ne b\); both sources belong to \(\mathcal C\). Every attached vacuum path and the full zero-current edge boundary are retained. Put \(M=|\mathcal C\cap\Pi|\), allowing \(M=0\) in this bulk experiment.

Under \(Q_p\), use the original ordered \(p,p\) marks, the original normalizer \(V_p\), and the complete component. All repeated marks and the marked-root sourceless sector remain present. Define
\[
 q_k=Q_p(M=k)>0\quad(1\le k\le K_\Pi),\qquad
 \mu_k=Q_{uv}(M=k,\mathsf D),                                  \tag{OCT2}
\]
where \(\mathsf D\) is the unchanged induced-graph density condition from PS2. The reference q is the full unconditioned probability on these positive counts. The numerator \(\mu\) is a subprobability and is not normalized.

More generally, every assertion below about \(\alpha\) is uniform over
\[
 0\le\alpha_k\le Q_{uv}(M=k),\qquad
 m=\sum_{k=1}^{K_\Pi}\alpha_k\le1.                              \tag{OCT3}
\]
In particular it applies to \(\mu\), and to its previously defined spatial, integer-cap or other original numerator restrictions. Applying the result to an additional gate only pays that gated numerator's far count tail; it does not pay for imposing the extra gate.

Let \(\mathcal B_R\) be precisely CB's compact bins in \(X=a_RM\), which partition \([0,1)\), together with the single whole overflow \(X\ge1\), pulled back to the integer count alphabet. Keep
\[
 \begin{split}
 q_B&=\sum_{k\in B}q_k,\qquad \alpha_B=\sum_{k\in B}\alpha_k,\\
 \mathcal R(\alpha)
 &=\sum_{\substack{B\in\mathcal B_R\\\alpha_B>0}}
   \sum_{\substack{k\in B\\\alpha_k>0}}
   \alpha_k\log\frac{\alpha_k/\alpha_B}{q_k/q_B}.
 \end{split}                                                    \tag{OCT4}
\]
Every zero-mass term is zero. This is the original weighted conditional KL of CB17–21 and PS3. No dense conditioning, reference truncation, new bins, deletion of a reference overflow tail, or reassignment of cemetery mass is made. A numerator restriction below simply drops its indicated mass. The original bulk zero-contact mass and any original larger-record cemetery convention are not changed by this calculation.

## 2. The complete original bulk count has a paid second-moment bound

For \(z\in\Pi\), put \(F_u(z)=\sum_a u_R(a)G(a,z)\), \(F_v(z)=\sum_b v_R(b)G(b,z)\), and let \(G_\Pi=(G(z,z'))_{z,z'\in\Pi}\). Define the original deterministic majorant
\[
 \Theta_{R,L}:=\frac{2F_u^{\mathsf T}G_\Pi F_v}{C_{uv}}.
                                                                  \tag{OCT5}
\]
Then, on the original selected scales,
\[
 \boxed{\quad
 \mathbb E_{Q_{uv}}M^2\le\Theta_{R,L}\le C_{2,L}a_R^{-2}.
 \quad}                                                          \tag{OCT6}
\]

Here is the full deduction, including the source average. Proposition A.3, equation (A.11), of Aizenman–Duminil-Copin [ADC], in its undivided and translated form, gives
\[
 \begin{split}
 G(a,b)\,P^{ab,\varnothing}(z,z'\in\mathcal C)
 \le{}&G(a,z)G(z,z')G(z',b)\\
     &+G(a,z')G(z',z)G(z,b).
 \end{split}                                                      \tag{OCT7}
\]
The connection is in the union of the two full positive-current supports. It includes their vacuum attachments. This is the same two-visit input explicitly written in OSMP, Section 5; we use it for the present original bulk profiles. It is not a statement about a backbone, one current alone, a fresh deleted graph, or a Gaussian-averaged replacement source law.

For completeness concerning volume order, OCT7 first holds in each finite free outer volume with its own correlations and its own sourced-current normalization. At fixed R,L there are only finitely many source pairs and visited sites. For each fixed auxiliary path box, connection to \(z,z'\) using paths in that box is a finite-current-coordinate event and is bounded by the full finite-volume event in OCT7. Pass the prescribed outer free volumes first, with \(G_H\to G\), \(C_{uv,H}\to C_{uv}>0\), and the original sourced-current cylinder limits. Then exhaust the auxiliary path boxes. Existence of a connection means existence of finite witnessing paths, so monotone convergence of these events gives OCT7 in the original complete-component law. This uses the original current-state construction already fixed in PS and its credited PVC input; no monotonicity of sourced-current laws is assumed.

Multiply OCT7 by \(u_R(a)v_R(b)/C_{uv}\) and sum the actual ordered sources:
\[
 Q_{uv}(z,z'\in\mathcal C)
 \le\frac{G(z,z')}{C_{uv}}
       \bigl[F_u(z)F_v(z')+F_u(z')F_v(z)\bigr].                  \tag{OCT8}
\]
Now \(M^2=\sum_{z,z'\in\Pi}1_{\{z,z'\in\mathcal C\}}\). Summing OCT8, including \(z=z'\), gives OCT5 and the first inequality in OCT6. The factor two comes from exchanging the two visited sites in the second sum and using symmetry of G. No diagonal count term is discarded.

To check the scale of this genuine original-source moment, let \(g_R=G(n_Re_1)\) denote the HE10 selected comparison value, with \(16R\le n_R<16(R+1)\). The already proved HE10 and HE13 give
\[
 \begin{gathered}
 \chi_R\asymp (R+1)^3g_R,\qquad g_R\ge c(R+1)^{-3/2},
 \qquad C_{uv}\ge cR^6g_R,\\
 \sup_\Pi F_u,\ \sup_\Pi F_v\le\sup_\Pi F_w\le C_LR^3g_R,
 \qquad
 \sup_{z\in\Pi}\sum_{z'\in\Pi}G(z,z')\le C_LR^2g_R,\qquad
 |\Pi|\le C_LR^2 .
 \end{gathered}                                                    \tag{OCT9}
\]
All comparisons here are at fixed L and for the original sources. Nonnegativity yields
\(F_u^{\mathsf T}G_\Pi F_v\le C_LR^{10}g_R^3\).
Division by \(C_{uv}\ge cR^6g_R\) gives \(C_LR^4g_R^2\asymp C_La_R^{-2}\), proving the second inequality in OCT6. This uses only a nonnegative row-sum estimate, not an entrywise-to-operator-order assertion.

The primary explicitly says its proof does not supply \(k\)-visit bounds for \(k>2\). None is used or inferred here. OCT6 is a second-moment estimate, not an exponential-tail assertion.

## 3. Original unnormalized tail entropy, with the split cost

For any integer \(K\ge1\), define
\[
 \alpha^{\le K}_k=\alpha_k1_{\{k\le K\}},\qquad
 \nu^{>K}_k=\alpha_k1_{\{k>K\}},\qquad
 \varepsilon_K=\sum_k\nu^{>K}_k.                                \tag{OCT10}
\]
The actual original mass and the tail first moment satisfy
\[
 \varepsilon_K\le\frac{\Theta_{R,L}}{K^2},\qquad
 \sum_k k\nu^{>K}_k\le\frac{\Theta_{R,L}}K.                        \tag{OCT11}
\]
Indeed, OCT3 permits domination by the original bulk distribution, and on \(M>K\) one has \(1\le M^2/K^2\) and \(M\le M^2/K\). These are absolute subprobability bounds. In particular they do not assert \(\varepsilon_K\le m\Theta_{R,L}/K^2\). If \(K\ge K_\Pi\), the tail is empty and the statements still hold.

The existing every-integer original-reference floor is PS12, credited there to RL3–6 and IC13:
\[
 q_k\ge V_p^{-1}e^{-c_{\rm ref}k},\qquad
 c_{\rm ref}=12\beta+\log_+(2/\beta^2),\qquad
 K_\Pi\le V_p\le K_\Pi^2.                                      \tag{OCT12}
\]
This is the old diagonal marked-plane-tree contribution with its complete zero edge boundary, actual exterior factor and original \(V_p\). It is legitimate because q is not dense-conditioned. We adopt this proved floor; we do not prove a new local limit theorem for the count.

Retaining k in OCT12 rather than replacing it by \(K_\Pi\), and using \(q_B\le1\), gives
\[
 0\le\log(q_B/q_k)\le c_{\rm ref}k+\log V_p .
                                                                  \tag{OCT13}
\]
For each positive tail bin, \(\log(\nu^{>K}_k/\nu^{>K}_B)\le0\). Thus OCT11–13 pay
\[
 \boxed{\quad
 0\le\mathcal R(\nu^{>K})
 \le c_{\rm ref}\sum_k k\nu^{>K}_k+(\log V_p)\varepsilon_K
 \le \Theta_{R,L}\left(\frac{c_{\rm ref}}K+
                            \frac{\log V_p}{K^2}\right).
 \quad}                                                          \tag{OCT14}
\]
All q values and bin masses in this inequality are the full original ones. The mass of the tail is multiplied into its information cost. The first two inequalities in OCT14 are the already explicit count-weighted entropy step of PLCT16; the last bound here uses the original unconditional second moment and the present count gate. No normalized tail law or normalized tail reference is substituted.

To compare the retained numerator to the original numerator, keep the exact PS13–14 mixture identity:
\[
 \begin{split}
 \mathcal R(\alpha)
 &=\mathcal R(\alpha^{\le K})+\mathcal R(\nu^{>K})-\mathcal I_K,\\
 0\le\mathcal I_K
 &\le mH_2(\varepsilon_K/m)\le H_2(\varepsilon_K),
 \qquad
 H_2(t)=-t\log t-(1-t)\log(1-t).
 \end{split}                                                      \tag{OCT15}
\]
The continuous endpoint convention is used. Expanding the two numerator logarithms proves the identity: \(\mathcal I_K\) is the sum, over bins, of both restricted masses times their conditional count KL to the mixed bin law. Equivalently it is m times the conditional mutual information of the actual restriction flag and count given the original bin, under the normalized mass-m interpretation. This interpretation proves the first entropy upper bound without altering any submeasure used in OCT15.

For \(0<\varepsilon<m\le1\), the derivative with respect to m of \(mH_2(\varepsilon/m)\) is \(\log(m/(m-\varepsilon))\ge0\), giving the last inequality. When \(\varepsilon=0\), or \(\varepsilon=m>0\), the continuous bound remains valid. If \(m=0\), every submeasure and entropy is zero. These are the inherited mixture facts, repeated to make the original-weight payment explicit.

Consequently, for any deterministic \(e_K\) with
\(\varepsilon_K\le e_K\le1/2\),
\[
 \mathcal R(\alpha^{\le K})-H_2(e_K)
 \le\mathcal R(\alpha)
 \le\mathcal R(\alpha^{\le K})+
       \Theta_{R,L}\left(\frac{c_{\rm ref}}K+
                             \frac{\log V_p}{K^2}\right).
                                                                  \tag{OCT16}
\]
No general monotonicity of \(\mathcal R\) under numerator restriction is asserted.

## 4. The scale bounds needed for an explicit sublogarithmic fee

The following are consequences of old stated inputs, not added hypotheses:
\[
 a_R^2\le C/R,\qquad a_R^{-2}\le CR^2,\qquad
 J_R\le C+\tfrac32\log(R+1),\qquad
 \log V_p=O_L(\log(R+1)).
                                                                  \tag{OCT17}
\]
For the first bound, combine the first two statements of OCT9 with \(a_R=(R+1)/\chi_R\). For the second, [ADC] Theorem 5.6, equation (5.24), at \(\ell=1\), gives the d>2 susceptibility upper bound \(\chi_R\le C(R+1)^2\) for the nearest-neighbor Ising state. We use only this susceptibility consequence of that theorem, not its paper's four-dimensional scaling-limit result.

The critical-free-state upper bound also follows without importing a whole primary continuity theorem. At any fixed free outer volume and fixed R, compare its correlations at \(\beta<\beta_c\) with the infinite subcritical correlations by Griffiths monotonicity. The subcritical susceptibility bound is uniform for \(\beta\in[\beta_c/2,\beta_c)\), since \(\chi_1\) is bounded by the finite number of spins in \(\Lambda_1\). Pass \(\beta\uparrow\beta_c\) in that fixed finite volume, where correlations are analytic, and then exhaust the free volumes. The susceptibility sum has finitely many terms for this fixed R. This proves the needed upper bound in precisely the original critical free state; no entropy limit is passed in this argument.

For the third statement of OCT17, HE14 already gives \(\delta_R\ge c g_R\) for the original w. Combining it with \(g_R\ge c(R+1)^{-3/2}\) in HE10 proves the displayed upper bound on \(J_R\). This scale-dependent old defect lower bound is not a positive macroscopic fourth-defect floor. Finally OCT12 and \(K_\Pi=O_L(R^2)\) give the logarithmic bound on \(V_p\). These arguments do not extend the selected geometry to arbitrary radii or allow L to grow with R.

## 5. A family of paid upper-overflow cutoffs

Choose a deterministic positive sequence \(s_R\) on the same selected collapse branch such that, eventually,
\[
 1\le s_R\le J_R,\qquad s_R\longrightarrow\infty,\qquad
 s_R=o(J_R),
 \qquad
 K_R^\sharp=\left\lceil a_R^{-2}/s_R\right\rceil .
                                                                  \tag{OCT18}
\]
For every \(\alpha\) satisfying OCT3, write \(\nu_R=\nu^{>K_R^\sharp}\).
By OCT6, OCT11, and the lower bound \(K_R^\sharp\ge a_R^{-2}/s_R\),
\[
 \varepsilon_R:=\sum_k\nu_R(k)
 \le e_R:=C_{2,L}a_R^2s_R^2
 \le C_Ls_R^2/R=o(1).                                           \tag{OCT19}
\]
Indeed \(s_R\le J_R\le C+\frac32\log(R+1)\). In particular \(e_R\le1/2\) for all sufficiently large selected R. This is absolute removed original mass and supplies no relative error when m itself is small.

The two terms of the entropy payment are
\[
 \begin{split}
 0\le\mathcal R(\nu_R)
 &\le C_{2,L}\bigl[c_{\rm ref}s_R+
                    a_R^2s_R^2\log V_p\bigr]\\
 &=C_{2,L}c_{\rm ref}s_R+o(1)=o(J_R),\\
 H_2(e_R)&=o(1),\\
 \left|\mathcal R(\alpha)-
        \mathcal R(\alpha^{\le K_R^\sharp})\right|
 &\le C_{2,L}\bigl[c_{\rm ref}s_R+
                    a_R^2s_R^2\log V_p\bigr]+H_2(e_R)
  =C_{2,L}c_{\rm ref}s_R+o(1)=o(J_R).
 \end{split}                                                      \tag{OCT20}
\]
Here \(a_R^2s_R^2\log V_p=O_L((\log(R+1))^3/R)=o(1)\) by OCT17; continuity of \(H_2\) at zero pays the mixing term. Uniformity over \(\alpha\) follows because the same original moment bound and e apply to every submeasure in OCT3.

The cutoff has both useful geometric properties
\[
 \frac{K_R^\sharp}{K_\Pi}
 \le \frac{C_L}{s_R}+\frac{C_L}{R^2}\longrightarrow0,\qquad
 a_RK_R^\sharp\ge\frac{a_R^{-1}}{s_R}
 \ge\frac{c\sqrt R}{J_R}\longrightarrow\infty .
                                                                  \tag{OCT21}
\]
The first uses \(a_R^{-2}\le CR^2\) and \(K_\Pi\asymp_L R^2\); the second uses \(a_R^2\le C/R\) and the old logarithmic upper bound on J. Thus eventually a nonempty upper portion of the available count alphabet lies above the cutoff, while every compact CB bin is fully retained. Only part of the single overflow bin can lose numerator mass. Even in that bin, \(q_B\) still contains all original reference counts, both below and above \(K_R^\sharp\). Neither the reference nor the original bin partition has been cut.

One explicit choice is
\[
 \boxed{\quad
 s_R=\frac{J_R}{\log(e+J_R)},\qquad
 K_R^\sharp=
 \left\lceil\frac{a_R^{-2}\log(e+J_R)}{J_R}\right\rceil,\qquad
 \varepsilon_R\le
   C_L\frac{J_R^2}{R\,\log(e+J_R)^2},\qquad
 \mathcal R(\nu_R)\le
   C_L\frac{J_R}{\log(e+J_R)}+o(1).
 \quad}                                                          \tag{OCT22}
\]
This satisfies OCT18 eventually and gives the result stated at the start. The upper-overflow information payment is unnormalized and the split correction tends to zero. A previously proved positive lower bound on m, if one were available, would therefore be preserved up to \(o(1)\) by this count restriction. No such positive lower bound is supplied here.

## 6. Composition with PS, retaining the actual source activities

Keep PS7's already fixed spatial scale
\(T_R=\lceil\max\{8,R^3\}\rceil\) and \(N_R=\lceil RT_R\rceil\).
Use PS4's original submeasures \(\mu_{N_R}^{\rm sp}\) and
\(\mu_{N_R}^{[N_R]}\), with their complete-component spatial event and their actual two-current integer cap. For either
\(\zeta_R=\mu_{N_R}^{\rm sp}\) or
\(\zeta_R=\mu_{N_R}^{[N_R]}\), put
\(\widehat\zeta_R(k)=\zeta_R(k)1_{\{k\le K_R^\sharp\}}\).
They satisfy OCT3. PS8 and OCT20 give
\[
 \boxed{\quad
 \left|\mathcal R(\mu)-\mathcal R(\widehat\zeta_R)\right|
 \le O_L(R^{-1})+
       C_{2,L}\bigl[c_{\rm ref}s_R+
                    a_R^2s_R^2\log V_p\bigr]+H_2(e_R)
 =o(J_R).
 \quad}                                                          \tag{OCT23}
\]
The old integer-cap term absorbed in \(O_L(R^{-1})\) is exactly PS8's already paid term; no new cap proof is claimed. The observation patch remains fixed at \(\Pi_{LR}\). Only the old record box and this new count gate appear in the numerator.

For clarity, in the spatial case PS16's original density remains
\[
 \begin{split}
 \ell_{N_R}^{\rm sp}(k)
 &=\mathbb E_{Q_p}\!\left[
     1_{\mathsf D(S)}1_{\{S\subset\Lambda_{N_R}\}}
     \frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)}
       \,\middle|\,M=k\right],\\
 \widehat\ell_R(k)&=1_{\{k\le K_R^\sharp\}}\ell_{N_R}^{\rm sp}(k),
 \qquad
 \widehat\ell_R(B)=\widehat\zeta_R(B)/q_B,\\
 \mathcal R(\widehat\zeta_R)
 &=\sum_{\substack{B,k\in B\\\widehat\zeta_R(k)>0}}
       \widehat\zeta_R(k)
       \log\frac{\widehat\ell_R(k)}{\widehat\ell_R(B)} .
 \end{split}                                                      \tag{OCT24}
\]
These are the actual ordered source activities on complete supports and their original exterior factors, as in PS15–16. The count indicator is the only extra factor. No current is restarted in the polynomial box; \(A_{uv}/A_p\), the original normalizers, and the complete q remain the same. The capped version similarly keeps its already defined genuine capped numerator activity.

OCT23 implies equivalence of the original \(o(J_R)\) target with its retained-count version, but the new content is the actual paid tail in OCT14 and OCT19–22, not the equivalence alone. OCT24 is still unpaid. It contains the compact-bin integer fluctuations and the retained part of overflow \(1\le a_RM\le a_RK_R^\sharp\). Neither its retained source-activity variation nor a retained-response signed information gap has been bounded here.

## 7. Source, deduplication and obligation boundaries

The exact personally read byte identities, finite reading ranges, fresh remote returns and prior same-person readings are recorded in the accompanying personal-source ledger and remote verification. The following table specifies the mathematical use rather than transferring anyone else's reading or review vote.

| Input | Exact use here | Boundary |
|---|---|---|
| PS, full main and full independent report; actual PS author acceptance | Original laws and bins, PS8, PS12–16 | Its spatial and integer-cap fees are adopted; its unresolved PS16 is not assumed paid. |
| HE, full main and full historical report; complete P27 report and CB adoption | HE10, HE13 and HE14 in OCT9 and OCT17 | The old HE report has disclosed prior contribution; it is not relabeled an independent vote. No fresh vote on HE is supplied. |
| CB, full main and complete P27 report, review record and adoption | Original compact bins, full overflow, weighted conditional KL | CB's coarse-bin fee is old. The whole overflow fine entropy was not previously paid. |
| [ADC] Proposition A.3 (A.11), with its printed two-visit proof and the operative Lemma A.1 text; Theorem 5.6 (5.24), statement and printed proof | Two-visit input and the d>2 susceptibility upper bound | Only the recorded bounded primary passages were read for this candidate; no whole-paper audit, higher-visit theorem or 4D limit theorem is imported. |
| OSMP Section 5; this author's earlier actual whole main/report reading and fresh bounded main reread | Exact undivided two-visit interface and original-law volume caution | Its different Gaussian source average is not used to replace \(Q_{uv}\). |
| C10–13, freshly read bounded passage only | Comparison with the old unrestricted count-entropy obstacle | It is not a theorem premise or a new whole independent C review. |
| PLCT, full main freshly reread; prior same-person complete source reading kept distinct | Credit for PLCT16's count-weighted reference step and comparison of tail gates | Its old event is \(M>A_\beta d+u\), not the core-independent \(M>K_R^\sharp\). No old PLCT result receives a new vote. |

[ADC] is M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, version 4, <https://arxiv.org/html/1912.07973v4>. The displayed statement (A.11) is the operative two-visit input. The printed proof has previously recorded dummy-label inconsistencies, and the printed susceptibility proof has previously recorded typography issues; this text does not rewrite that source or claim a new whole-paper repair. The exact statement, the bounded proof passages and the already explicit OSMP interface were read, while the critical-free susceptibility passage actually needed here is written out in Section 4.

PS bounded its spatial tail information using a uniform \(K_\Pi\) reference cost. PLCT16 already retained the linear k cost for its leaf-excess event \(M>A_\beta d+u\), paying that event through a conditional decoration estimate followed by the original core-mass average. OCT uses the same elementary entropy step with an original unconditional bulk second moment and a global count cutoff independent of d. It does not establish a new linear-reference-cost principle or reprove the old leaf-tail payment. CB paid only coarse bins. The C counterexample cautions that moment control alone does not pay unrestricted fine entropy. The present statement also requires the actual old q floor and leaves a retained range unpaid. CEW's already paid rare conditional fibers are not used as a typical-core obstruction.

For source comparison only, the author separately retrieved and fully read unit 3.3.8's batch-45 QF report, main, complete report and formation/acceptance document at the immutable supplied revision, after independently verifying their full file bodies. QF's true-vacuum parity-edge reference and fresh-FK rank concern a different exact experiment from the original \(q_k\) and the bulk complete two-current component here. None of its formulas is a premise of OCT1–24. Its ancestors were not freshly audited by this author in that comparison, and no new independent QF vote is claimed. Unit numbers or author identities do not determine the mathematical conclusion.

All statements concern the original prescribed outer-free-volume limit first, then selected \(R\to\infty\) at fixed L, then only the previously allowed later consideration of L. No all-real-radius theorem, growing-L estimate, existence of the collapse branch, original positive selected mass, positive macroscopic response, or uniform lower non-Gaussian amplitude is proved. The entire retained entropy in OCT24 remains open, as do the original non-Gaussian conformal scaling-limit problem and O1–O5.

This candidate is new hand mathematics. The old a direction acknowledged in the earlier SAC continuation is historical attribution; no unsaved old-a derivation is inherited. All earlier author texts, reviews, acceptances, other units and canonical/shared objects remain frozen and unmodified. Text, JSON and byte/hash administration supplies no mathematical evidence.
