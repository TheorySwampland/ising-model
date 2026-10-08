# Adaptive bubble quantiles, residual component counts and local total parity

第57批经[完整非作者审稿](review-adaptive-bubble-quantiles-and-local-total-parity.md)采用，数学正文保持。下文 LQ 待审/待采用措辞属于原冻结阶段；其精确版本已在第56批发布，并经本次独审另行绑定。root 的前置证明与局部观察者方向属于作者贡献。[来源与当前范围](../input/adaptive-bubble-quantile-source-audit.md)。

Research date: 2026-10-08 UTC. Unit Ising 3.3.3. Authors: current_six_degree_continuation and root. This is a new continuation of the exact CK/AB/VC construction, separate from the frozen LQ manuscript. It proves a predictable-stopping transfer, a global critical root-bubble bound, and their consequences for the actual collision-conditioned law. Root additionally proposed the compact-observer localization used in Section 6. At this author freeze LQ's final complete non-author review artifact and adoption remain pending, as does this manuscript's own complete non-author review. Their proofs and review statuses are distinct. No previous frozen manuscript or other unit has been edited.

The quantitative conclusion is that, for every fixed nonzero nonnegative Schwartz self-source, the actual cumulative adaptive cost reaches order \(\chi_R\) with fixed positive probability. Each active step has predictable cost at most \(C_f\sqrt{\chi_R}\), so the same exploration has at least \(c_f\sqrt{\chi_R}\) distinct residual vacuum components with fixed positive probability. A further same-law conclusion places at least \(c_f\chi_R\) total-odd vertices inside a fixed positive-core region, simultaneously with bounded susceptibility-scale mass and adaptive cost. These statements use LQ's new mass quantile; they supply neither its still-open second-moment budget nor a native first-current identification.

## 1. The original law and its exact ancillary extension

On a finite loopless free zero-field ferromagnetic graph \(\mathcal G\), with finite nonnegative couplings, let \(f\ge0\) be nonzero and set
\[
 X_f=\sum_xf_x\sigma_x,\quad V_f=\langle X_f^2\rangle,\quad
 D_f=3V_f^2-\langle X_f^4\rangle.
 \tag{AQ1}
\]
The original experiment samples an ordered physical tuple \((a,b,c,d)\) with weight \(f_af_bf_cf_dG(a,b)G(c,d)/V_f^2\), then independent currents with respective parity sources \(\{a\}\triangle\{b\}\) and \(\{c\}\triangle\{d\}\). Every physical occurrence is retained when parity sources cancel. Let \(E_4\) mean that all four occurrences belong to one positive total-current component \(K\). Arbitrary-label switching gives
\[
 \delta_f=Q_f(E_4)=\frac{D_f}{2V_f^2},\qquad
 \widehat Q_f=Q_f(\,\cdot\mid E_4),\qquad
 D_f\ge2\sum_xf_x^4>0.
 \tag{AQ2}
\]
The all-equal tuple is a marked vacuum-root event, not an absent-root event.

Use CK's full charge-cancellation record \(\alpha\): the physical tuple, every queried edge and its mod-four residue, including queried zeros. The deterministic algorithm stops only when the entire residual charge vector is zero. Given a positive-probability \(\alpha\), let \(F_\alpha\) be its queried edge set, \(C_\alpha\) its mandatory core and \(H=\mathcal G\setminus F_\alpha\) the edge-deleted graph retaining all vertices. Independent optional Bernoulli seeds, with exactly CK's conditional probabilities, give a finite geometric seed set \(T\supseteq C_\alpha\). Given \(\alpha,T\), the remaining total current is the total of two fresh original vacuum currents on \(H\), independent of the optional seeds before they are drawn. The marked component is exactly the union of their complete components meeting \(T\). For four coincident marks, \(F_\alpha=\varnothing\) and \(T=C_\alpha=\{a\}\).

This is CK6--CK14's coefficientwise extension of the original physical-mark/total-integer-array law. It does not preserve either original sourced color individually. Denote the ancillary extension by \(\widetilde Q_f\); its \((a,b,c,d,n_1+n_2)\) marginal is \(\widehat Q_f\). The claimed fresh law is conditional on \(\alpha,T\), before additionally conditioning on \(K\) or its complete total record. The latter extra conditioning would generally destroy that independence. AB and VC independently use this same conditional kernel; their compensators coincide when the seed order is the same.

## 2. The actual compensator and a first-moment stopping inequality

Fix a deterministic ambient order, and list the distinct vertices of \(T\) as \(t_1,\ldots,t_N\). At step \(i\), if \(t_i\) belongs to an earlier revealed component, set \(X_i=b_i=0\) and make no query. Otherwise let \(\mathcal D_i\) be the induced vertex complement of the previously revealed components in the already edge-deleted \(H\), and reveal the complete vacuum component \(C_i\) of \(t_i\). For an arbitrary nonnegative observer \(g\), define
\[
 X_i=\sum_{z\in C_i}g_z,\qquad
 b_i=\sum_{z\in\mathcal D_i}g_zG_{\mathcal D_i}(t_i,z)^2,
 \qquad E[X_i\mid\mathcal F_{i-1}]=b_i.
 \tag{AQ3}
\]
Here \(\mathcal F_0\) contains \(\alpha,T\); later information includes the complete previously revealed component records. Complete means the component vertices, internal current data and zero crossing currents. Factoring the two original vacuum weights makes the complement fresh. Singleton switching supplies the last equality. The equivalence with revealing a previously sampled pair holds because of this full-history factorization, not from a one-time partition marginal.

Set
\[
 M_g=\sum_iX_i=M_g(K),\qquad
 \mathcal A_g=\sum_i b_i,\qquad
 N_{\rm act}=\sum_{i=1}^N
       {\bf1}_{\{t_i\text{ has not been covered before step }i\}}.
 \tag{AQ4}
\]
Every active component is counted once. The sets \(C_i\) are distinct disjoint complete components of the vacuum remainder on \(H\), revealed through successive induced complements. An active component may have zero observer mass. Coverage skips contribute zero to both cost and count. In particular, \(N_{\rm act}\) is not the number of seeds with multiplicity, the original marked-component count, or a number of macroscopic crossings.

For any \(a,m>0\), the following inequality uses only the conditional first moment in (AQ3):
\[
 \boxed{\quad
 \widetilde Q_f(M_g\ge m,\ \mathcal A_g\le a)\le\frac a m,
 \qquad
 \widetilde Q_f(\mathcal A_g>a)
       \ge\widehat Q_f(M_g\ge m)-\frac a m.
 \quad}
 \tag{AQ5}
\]
To prove it, write \(A_i=\sum_{j\le i}b_j\). The variable \(A_i=A_{i-1}+b_i\) is known before \(X_i\) is revealed. Accept step \(i\) only while \(A_i\le a\), and stop before the first step for which this fails. In the full exploration put \(I_i={\bf1}_{\{A_i\le a\}}\). The nondecreasing \(A_i\) makes the accepted indices an initial segment, and \(I_i\) is predictable. Thus
\[
 M^{\rm stop}=\sum_iI_iX_i\ge0,\quad
 A^{\rm stop}=\sum_iI_ib_i\le a,\quad
 E M^{\rm stop}=E A^{\rm stop}\le a.
 \tag{AQ6}
\]
On \(\{\mathcal A_g\le a\}\) no step is rejected, so \(M^{\rm stop}=M_g\). Markov's inequality proves (AQ5). Conditional on \(\alpha,T\) the sum is finite. Averaging is valid by nonnegativity; no estimate of \(E|T|\), no second moment of \(M_g\), and no bound on an accepted step's realized mass are used. It is essential to stop before revealing the step whose predictable cost would cross \(a\).

## 3. Fixed-scale critical passage on the complete record

Now take the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Write
\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\qquad
 \chi_R=\sum_{\|x\|_\infty\le R}G(x),\qquad
 f_R(x)=f(x/R),\quad g_R(x)=g(x/R).
 \tag{AQ7}
\]
Fix a nonzero nonnegative Schwartz \(f\), and initially fix any nonnegative summable observer \(g_R\). In all statements below fix real \(R\) before exhausting free outer boxes. Take \(R\) sufficiently large that \(f_R\) has a positive lattice core. The graph restrictions, source restrictions and original pair assignment are those in (AQ1)--(AQ2).

MQ Section 5 and SX Sections 2 and 7 give the actual countable complete marked-category record law. At each fixed tuple the retained finite-source current screen makes the relevant total components finite almost surely. Local integer-current convergence gives each complete-record atom's limit; the limiting masses sum to one and hence converge in total variation. The countable tuple mixture also passes: its weights are bounded by a fixed multiple of \(f_R(a)f_R(b)f_R(c)f_R(d)\), with a summable tuple tail and positive limiting normalizers. Conditioning on \(E_4\) is legitimate since \(D_R\ge2\sum_xf_R(x)^4>0\).

CK's category-local residue kernel is supported on the finite marked component, with zero crossing residues. Its stopping rule uses only that record and its one-step neighborhood. Once an outer box contains this finite neighborhood the same kernel applies. This gives total-variation convergence of the extended record law, including \(\alpha,T\). The complete record determines every reached residual component after deleting \(F_\alpha\), its exploration order and all coverage skips: a reached component cannot leave \(K\), since all original crossing counts are zero. This does not postulate an independently chosen infinite exterior orientation field.

On a fixed extended record \(r\), the number of steps is finite. Each \(\mathcal D_i\) has only finitely many deleted edges and vertices relative to the full lattice. Free covariances on this fixed domain converge along outer boxes, equivalently by bounded local spin interaction-deletion tilts. For any finite observer set \(J\), the finite part of each bubble therefore converges, while its discarded part is bounded uniformly in the outer box and domain by \(\sum_{z\notin J}g_R(z)\). Consequently
\[
 \mathcal A_{g,R,n}(r)\longrightarrow\mathcal A_{g,R}(r),\qquad
 M_{g,R,n}(r)=M_{g,R}(r),\quad
 N_{{\rm act},R,n}(r)=N_{{\rm act},R}(r)
 \ \text{eventually for the latter two quantities}.
 \tag{AQ8}
\]
Mass equality holds once the fixed finite \(K\) is present, even for a noncompact observer. The bubble is a free covariance on the actual remaining graph; an edge whose realized count is zero is not automatically deleted from that free graph.

Here is an explicit passage of (AQ5), which avoids an integrability claim about moving events. For \(0<\varepsilon<m\), every limiting record with \(M_g\ge m\) and \(\mathcal A_g\le a\) eventually has \(M_{g,n}\ge m-\varepsilon\) and \(\mathcal A_{g,n}\le a+\varepsilon\). Write the countable record probabilities as \(p_n(r)\to p(r)\). Fatou for their nonnegative atomic sums, followed by the finite (AQ5), gives
\[
 \widetilde Q_R(M_g\ge m,\mathcal A_g\le a)
 \le\liminf_n\widetilde Q_{R,n}
       (M_{g,n}\ge m-\varepsilon,\mathcal A_{g,n}\le a+\varepsilon)
 \le\frac{a+\varepsilon}{m-\varepsilon}.
 \tag{AQ9}
\]
Letting \(\varepsilon\downarrow0\) proves (AQ5) for the actual fixed-\(R\) law. This construction retains the entire true CK/AB history; finite cylinders alone without the mass-one/total-variation record argument would not identify that law. AB7 gives an equivalent conditional-kernel construction by conditioning both vacuums to vanish on a fixed finite queried set, an event of probability at least \(e^{-2\beta_c|F_\alpha|}\); FE applied with marks \(T\cup V(F_\alpha)\) passes that full two-color record through conditioning. No uniform lower bound over random \(\alpha\) is needed.

We also retain the already proved first-moment identities and critical bound from AB/VC and SX:
\[
 E_{\widetilde Q_R}\mathcal A_{f,R}
   =E_{\widehat Q_R}M_{f,R}\le C_f\chi_R.
 \tag{AQ10}
\]
Their noncompact passage is SX Section 7's finite-record convergence and fixed-\(R\) first-moment uniform integrability. The latter is not square uniform integrability. Our proof of (AQ9) does not require even that stronger first-moment passage.

## 4. Every actual root bubble is at most \(C_g\sqrt{\chi_R}\)

For a centered box let \(\mathcal B_s=\sum_{\|x\|_\infty\le s}G(x)^2\). The retained actual pointwise infrared bound is \(G(x)\le C/(1+\|x\|_\infty)\), including \(G(0)=1\). OC13--OC14 give the following elementary split, reproduced for its scale: for every fixed \(c>0\) and \(u\ge1\),
\[
 \mathcal B_{cR}
 \le C(1+u)+\frac C u\chi_{cR}
 \le C_c\left(u+\frac{\chi_R}{u}\right),\qquad
 \mathcal B_{cR}\le C_c\sqrt{\chi_R}.
 \tag{AQ11}
\]
The inner sum is bounded by summing the infrared square over three-dimensional shells. Outside the inner box, \(G^2\le(C/u)G\). The second inequality uses the fixed-dilation comparison SX10, and the last takes \(u\) comparable to \(\sqrt{\chi_R}\). If this cutoff exceeds \(cR\), the exterior is empty and the same estimate remains valid. Since \(\chi_R\ge1\), rounding affects only constants.

We need a global root bound, even when the root is far from the observer. The nonnegative kernel \(G^2\) is positive definite: it is the covariance of \(\tau_x=\sigma_x\sigma'_x\) for two independent zero-field spin replicas. For the integer box \(B_k=[-k,k]^3\cap\mathbb Z^3\), put \(\phi_k=({\bf1}_{B_k}*{\bf1}_{-B_k})/|B_k|\). Then \(0\le\phi_k\le1\), its support is \(B_{2k}\), and \(\phi_k\ge1/8\) on \(B_k\). Cauchy--Schwarz for two translated sums of the \(\tau\)'s gives exactly the squared-kernel counterpart of SX9:
\[
 \sum_x\phi_k(x)G(y-x)^2
 \le\sum_x\phi_k(x)G(x)^2\le\mathcal B_{2k},\qquad
 \sup_y\sum_{x\in B_k}G(y-x)^2\le8\mathcal B_{2k}.
 \tag{AQ12}
\]
The same estimate holds for every integer translate of the box. No pointwise monotonicity in spatial displacement is asserted.

Suppose \(g\ge0\) has a fixed envelope \(g(u)\le C(1+\|u\|_\infty)^{-N}\) with \(N>3\); in particular every nonnegative Schwartz observer qualifies. For \(R\ge2\), let \(k=\lfloor R\rfloor\), \(\ell=2k+1\) and tile the lattice by \(C_j=\ell j+B_k\). With \(a_{j,R}=\sup_{z\in C_j}g(z/R)\), the same exact integer-cover argument as SX11 gives \(a_{j,R}\le C_g(1+\|j\|_\infty)^{-N}\) and \(\sum_j a_{j,R}\le C_g\). Equations (AQ11)--(AQ12) and Tonelli now prove
\[
 B^*_{g,R}:=\sup_t\sum_zg_R(z)G(t-z)^2
 \le8\mathcal B_{2k}\sum_j a_{j,R}
 \le C_g\sqrt{\chi_R}.
 \tag{AQ13}
\]
For every actual finite or infinite edge-/vertex-deleted descendant, ordinary ferromagnetic two-point monotonicity gives \(G_{\mathcal D_i}(t,z)\le G(t-z)\) for retained vertices. Thus, uniformly over all actual records and seed roots,
\[
 0\le b_i\le C_g\sqrt{\chi_R}\quad\text{on each active step},
 \qquad
 \mathcal A_{g,R}\le C_g\sqrt{\chi_R}\,N_{{\rm act},R}.
 \tag{AQ14}
\]
This is a scalar bubble bound, sharper than the retained weighted covariance-norm bound \(\Lambda_g\le C_g\chi_R\). It does not improve that operator norm by replacing it with a bubble.

## 5. Quantiles of the true adaptive cost and residual count

The separate frozen LQ theorem, applied to the unchanged nonnegative Schwartz self-source, gives constants \(u_f,p_f>0\) such that
\[
 \widehat Q_R(M_{f,R}\ge u_f\chi_R)\ge p_f
 \quad\text{for every sufficiently large real }R.
 \tag{AQ15}
\]
This is LQ24's mass quantile obtained from its original-law Laplace identity and generator inequalities. It is not inferred here from the older mass mean alone. The complete author proof is a specified input; its final complete non-author review artifact and adoption are still pending at this freeze.

Use (AQ5) after the fixed-\(R\) passage, with \(m=u_f\chi_R\) and \(a=p_fu_f\chi_R/2\). Together with (AQ14), this gives
\[
 \boxed{\quad
 \widetilde Q_R\left(
 M_{f,R}\ge u_f\chi_R,\quad
 \mathcal A_{f,R}>\frac{p_fu_f}{2}\chi_R,\quad
 N_{{\rm act},R}>\frac{p_fu_f}{2C_f}\sqrt{\chi_R}
 \right)\ge\frac{p_f}{2}.
 \quad}
 \tag{AQ16}
\]
The result holds for any deterministic ambient seed order chosen in advance; its constants do not depend on that order. The count concerns distinct components in the actual edge-deleted vacuum remainder. The infrared estimate also gives \(\sqrt{\chi_R}\le CR\). Nothing in (AQ16) asserts that these components have macroscopic diameter or are all located in a prescribed strip. It supplies no upper bound on \(E\mathcal A_{f,R}^2/\chi_R^2\).

## 6. A positive-core total-odd quantile in the same original law

Fix a bounded cube \(P\) on which \(f\ge m_0>0\). Choose a fixed nonzero \(h\in C_c^\infty(P)\) with \(0\le h\le1\) and a positive inner cube. Then \(f\ge m_0h\) everywhere. The comparison below concerns spin functionals in the same original state; it does not replace \(\widehat Q_{f_R}\) by \(\widehat Q_{h_R}\).

For any nonnegative source \(a\), write \(F_a(z)=\langle X_a\sigma_z\rangle\), \(q_a(z)=-\kappa_4(X_a,X_a,X_a,\sigma_z)\), and \(\Phi_b(a)=\sum_zb_zF_a(z)q_a(z)\). The nonnegative arbitrary-label fourth kernel gives
\[
 \Phi_{h_R}(f_R)\ge m_0^4\Phi_{h_R}(h_R),\qquad
 D(h_R)\asymp_{f,h}D(f_R),\qquad
 \Phi_{h_R}(h_R)\ge c_h\chi_RD(h_R).
 \tag{AQ17}
\]
For the middle comparison apply SX12 in both directions, using exact integer translates and the positive inner cube of each profile. For the last inequality retain an inner lattice cube \(C_R\) on which \(h_R\ge\varepsilon>0\), and put \(\psi_R={\bf1}_{C_R}\). Nonnegative coefficients give \(h_RF_{h_R}q_{h_R}\ge\varepsilon^5\psi_RF_{\psi_R}q_{\psi_R}\). For \(z\in C_R\), a reflected octant inside \(C_R-z\) and fixed-dilation susceptibility comparison give \(F_{\psi_R}(z)\ge c_h\chi_R\). Since \(\sum_{z\in C_R}q_{\psi_R}(z)=D(\psi_R)\asymp_hD(h_R)\), the assertion follows. This is the direct positive-core potential proof, not an invalid reverse inference from a mean lower bound.

Consequently \(r_h:=\Phi_{h_R}(f_R)/D(f_R)\ge c_{f,h}\chi_R\), while SX13 gives \(F_{f_R}^*\le C_f\chi_R\). Apply LQ19 with observer \(h_R\le m_0^{-1}f_R\). Its explicit inequality
\[
 \widehat Q_R(M_{h,R}>r_h/2)
 \ge\frac{(1-\log2)r_h}{10m_0^{-1}F_{f_R}^*}
\]
gives constants \(u,p>0\) with \(\widehat Q_R(M_{h,R}\ge u\chi_R)\ge p\) for all sufficiently large real \(R\).

Now let \(\mathcal B_K\) be the vertices incident to an odd edge of the **total** current inside \(K\), and put \(O_{h,R}=\sum_{z\in\mathcal B_K}h_R(z)\). MQ explicitly permits four source profiles all equal to \(f\), with a separate observer \(h\), and retains the same pair assignment and every physical coincidence. MQ20--MQ25, after its complete fixed-\(R\) passage, give
\[
 \|(M_{h,R}-121O_{h,R})_+\|_1\le C_{f,h}R=o(\chi_R).
 \tag{AQ18}
\]
The last equality uses only the retained all-real-scale bound \(\chi_R\ge cR^{4/3}\). In particular the discrepancy exceeds \(u\chi_R/2\) with probability tending to zero. On the complementary part of \(\{M_{h,R}\ge u\chi_R\}\), one has \(O_{h,R}\ge u\chi_R/242\). Writing \(P_R=\{z:z/R\in P\}\), the inequalities \(0\le h\le1\), \(\operatorname{supp}h\subset P\) give
\[
 \boxed{\quad
 \widehat Q_R\bigl(|\mathcal B_K\cap P_R|\ge c_{f,h}\chi_R\bigr)
       \ge p_{f,h}>0
 \quad\text{for all sufficiently large real }R.
 \quad}
 \tag{AQ19}
\]
This localizes total-odd occupation to the chosen positive-core region. It supplies no first-color native set.

The mass, cost and count conclusions can be kept on the same event. Put \(\lambda=m_0u\), choose \(a=\lambda p/8\), and take \(B=16C_f/p\) using (AQ10). The event \(E_h=\{M_{h,R}\ge u\chi_R\}\) has probability at least \(p\). For large \(R\), its bad discrepancy part has probability at most \(p/8\). On \(E_h\), \(M_{f,R}\ge\lambda\chi_R\), so (AQ5) bounds its intersection with \(\{\mathcal A_{f,R}\le a\chi_R\}\) by \(p/8\). Finally (AQ10) and Markov bound \(\{M_{f,R}+\mathcal A_{f,R}>B\chi_R\}\) by \(p/8\). Removing these three events and using (AQ14) proves, after decreasing constants if needed,
\[
 \boxed{\quad
 \widetilde Q_R\left(
 \begin{gathered}
 |\mathcal B_K\cap P_R|\ge c_1\chi_R,\qquad
 c_2\chi_R\le M_{f,R}\le B\chi_R,\\
 c_3\chi_R<\mathcal A_{f,R}\le B\chi_R,\qquad
 N_{{\rm act},R}\ge c_4\sqrt{\chi_R}
 \end{gathered}
 \right)\ge p/2.
 \quad}
 \tag{AQ20}
\]
The residual components counted here need not be contained in \(P_R\); only the displayed total-odd vertices are localized there. Forgetting the ancillary variables gives the corresponding original-law mass/local-odd event. Returning to the unconditioned original experiment multiplies its probability by the unchanged \(\delta_R=D_R/(2V_R^2)\). No lower bound independent of \(R\) on that factor has been proved.

## 7. Source identities, roles and remaining obligations

The accompanying ledger gives exact local bytes, LF counts, SHA-256 and Git-blob identities, immutable repository paths and actual reading ranges. The main inputs are CK, canonical blob e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6 at research commit 5281cc01a33f6b227efb4aa4b03ed82f7fa21659; SX, 037aa29e1b389c023648ee979052c218202579df at 4bfe526073b4ebd0e62311300de114f03e05a41a; and MQ, 8e5fd69b9242b64db58ab03184c484844b20202c at 5bcc919e1ec963df695324c98217a31b0fcb93d6. Their complete canonical manuscripts and complete canonical reviews were actually read, with the full CK/AB and MQ scope freshly reconstructed here. Exact raw/canonical maps described inside peer reviews were read as review statements; their separate underlying objects were not newly obtained or claimed independently re-executed here.

AB's frozen author blob 1b61196e3ce207f444103a46ed2bd1963af90eaa and complete non-author review 6ee0d50a50225927454d703a08298b81c55a2512 were freshly read in full. The published AB batch is 8f224bdb474b61cb67d1ef64da091dfe60484c4c; its mathematical author body is unchanged. VC's independently derived identical compensator is credited at canonical blob efe7657d54822b4c6b62abf35a541e13fc6df355, research commit 8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb. Its author and review had been completely read during the prior frozen intake; no priority is inferred from independent derivation. OC13--OC14's centered infrared bubble bound and SX9--SX11's covariance/cover method are credited existing inputs. The new square-kernel global-root application and their composition with the stopping quantile are written out above.

LQ is the exact separate frozen author v1: collision-mass-laplace-quantile.md, 19,436 UTF-8 bytes /265 LF, SHA-256 417185f613857948ac1eca79f996b46e1dcb7389cf2d1cedced8a27a1311b07d, expected Git blob f93514bfb68d7d2dcdd05fa5422447de93945098. Its local freeze is the input identity; no unseen publication or completed independent review is claimed. The present authors also wrote LQ, with root's evolving-potential Gronwall improvement explicitly credited there. That authorship is not independent certification. The finite stopping lemma and bubble bound do not depend on LQ; the critical positive quantiles do.

current_six_degree_continuation supplied the stopping-transfer proposal, complete-record limit, squared-kernel global bubble application, count consequence, source audit and manuscript. Root checked the predictable stopping mechanism and proposed the compact-observer potential comparison and local total-odd consequence; those are author contributions. Full original-paper audits are not newly claimed for the retained infrared estimate, GKS, critical current screen, even-edge exploration input, susceptibility growth or positive-cone fourth-root comparison. Their actual scope and historical primary provenance remain in the identified inputs. This manuscript uses no unproved high-order current visitation estimate, no arbitrary-event current monotonicity, and no sampled finite-graph sign evidence.

The new lower quantiles coexist with the still-open uniform budgets \(E M_{f,R}^2\le C\chi_R^2\), \(E\mathcal A_{f,R}^2\le C\chi_R^2\), and the corresponding clearing negative-part bound. The finite cost can still be much larger than \(\chi_R\) on rare records, as AB's actual critical path construction shows. A positive count of residual vacuum components or positive local total-odd occupation gives no native first-color capacity, prediction event, macroscopic component geometry or positive Binder amplitude by itself. The fixed pure-power normalization, complete all-real-mesh Schwartz-field limit, non-Gaussianity, OS/clustering, smooth separated correlators and full conformal covariance required by the original problem remain unresolved.
