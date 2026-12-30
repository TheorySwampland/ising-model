# Independent review of natural-plane cubic response and W3

> 第85批采用（2026-10-08 UTC）：这是冻结 NPC 的一次完整独立非作者审稿；root 为主稿唯一新作者，其采用核对不另计独审。下文 PH11、VPR15、DE18 是相应来源中的公式号，精确链接和 LF 映射见[来源审计](../input/natural-plane-cubic-source-audit.md)。冻结审稿逐字保留，后冻结平均场比较未追写入旧审稿。

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: review_native_initial_cost. Author of the reviewed NPC v1: root.

## 1. Verdict, exact object, and independence

**PASS for all NPC1–NPC23 and the unnumbered arguments, within the original SQ, stated fixed profiles, original ordered pair-plus-vacuum law, and fixed deterministic modifier ceiling. No mandatory mathematical correction was found.** In particular the positive cubic identity really supplies the missing third-moment convergence; the proof does not infer cube uniform integrability from a bounded third moment. This is one complete nonauthor review of the new NPC manuscript, not another vote on its ancestors.

The author froze the following four objects at 2026-10-08 17:31:19 UTC and reported complete readback by 17:31:23 UTC. I fetched and actually read every line of all four, and independently computed UTF-8 byte length, literal LF count, SHA-256, and Git blob SHA-1. All fields matched:

| Object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| natural-plane-cubic-response-and-w3.md | 26363 / 292 | 6662cd9c96964523b8ba6e0520b4d2f853840fcf706f635829ff9fdb597725e3 | 33c843b8fdbc18eb4b4155626f5b2f5f20f3a673 |
| source-identities.json | 22066 / 518 | a84981a1cb2fa8cd087050faed0ee955b46a6eeb544637c533acd97f18fa3602 | 03b576e295e2efd6cbb5f6446a34372c5a40acc2 |
| identity-protocol.json | 5711 / 51 | 9a64da925fd59c13a3c33815185c125741f448028205a3288009287e9c0fb104 | 868d127cb7b6bf92d715ae7df7513fabfc820565 |
| frozen-v1.json | 4266 / 119 | c4539efd40ec1b3860b55cc950870cb9142b07cb6a5dc9c512f7871b8c8c4048 | 14ce8eccbe49b258667a81d1edb3b6e34ef6dc0c |

Before this freeze I received only the published DE/DER, OP/OPR and PH/PHR preparation assignments. I read those exact published objects and reported their actual statements and limits, without receiving, deriving, or repairing the NPC proof. Root is the new author and cannot provide its independent review. My earlier author work, including TV, NG, DO and LT, and my earlier independent VPR review retain their original roles; none becomes an extra independent review of an ancestor here. ID is an earlier work of current_six_degree_continuation, not a work authored by this reviewer.

I read the author's identity helper and procedure as data only. I did not execute them, run a mathematical checker or enumeration, retry the offline filesystem, or change any author, peer, path, tree, commit, ref, or Forum object. My own previously calibrated identity helper was used only for metadata. This review and its metadata are new orphan blobs.

The accepted conclusions are a natural-plane response bound \(J_3(r)\le C_\zeta L^3\delta^{2/65}\), the uniform small-strength comparison in NPC5, and, on any hypothesized same-SQ branch with \(\delta_R\to0\), uniform deterministic-array scalar W3 and vanishing \(E[M_r\Gamma_r]\) and \(E\tau_r\). The original non-Gaussian conformal full-limit problem remains open.

## 2. Exact model, operators, and the three different current laws

The normalization is the one in [NP2–NP5] and [VPR1–VPR2]. In particular \(V\asymp R^3\lambda\), \(W_\zeta\asymp R^2\), \(\lambda_\zeta\asymp\lambda/R\), and \(\alpha=\lambda_\zeta/W_\zeta\asymp\lambda/R^3\). Here \(\alpha\) is not the channel time. The lower and upper bounds on \(\lambda\) belong to the same prescribed SQ, not every real scale. A nonzero compact profile has positive sampled mass on the tail under consideration. The specified Gaussian profile has the stated full-plane summability.

For every fixed \(R\), both \(w\) and \(q=\zeta_R/\lambda_\zeta\) are summable. For \(0\le r\le L\), \(Q_*=\sum q_ir_i<\infty\). All finite graph formulas keep these prescribed rates, restricted to the graph or observer. Each exact finite current identity still uses its own actual source variance V_H; only after the fixed-R passage does V_H tend to the original V. The rates and original comparison benchmarks are never recalibrated in a finite box or deleted domain.

There are three distinct laws in the proof:

1. The final original \(\mathcal Q_w\): ordered roots with density \(w_xw_yG_{xy}/V\), an original \(x\triangle y\) current and an independent vacuum current, and the complete component of the physical marks.
2. The auxiliary source law \(\mathcal Q_{a,H}\), with \(a=w+BR\zeta_R\), used only to bound a signed remainder in each genuine descendant.
3. The two-vacuum root-deletion kernel in a genuine current remainder, generating the positive deletion semigroup.

The finite component factorization of [DS1–DS14], the actual countable construction of [ID1–ID13], and [NW1–NW7] connect these laws by exact identities. They do not identify the geometries. Coincident roots cancel parity but keep a physical marked root, including the isolated-root weight one. If an auxiliary source variance is zero, its undivided positive measure is zero; no zero-denominator probability law is assigned. New spin samples and observation noises are independent of the auxiliary current geometry in the original reference experiment.

The two actual covariances \(G\) and \(G^{\mathbb Z^3\setminus C}\), zero extended on \(C\), are positive. Their difference \(\Delta_C\) is only entrywise nonnegative. Consequently \(B_{C,r}\) is symmetric but need not be positive. Its square is positive, and
\[
 \Gamma_r=\|B_{C,r}\|_{\rm HS}^2,\qquad
 \tau_r=\|B_{C,r}K_r^{1/2}\|_{\rm HS}^2,\qquad
 0\le\tau_r\le L\Gamma_r.
 \tag{RNPC1}
\]
The last inequality uses \(0\preceq K_r\preceq LI\), not an order assertion about \(\Delta_C\). The trace also expands into nonnegative products \(q_ir_iq_jr_jq_kr_k\Delta_{ij}\Delta_{jk}G_{ki}\), including every repetition.

Bare critical \(G\) need not be a bounded operator on unweighted \(\ell^2\). The operators used here are weighted covariance operators. At fixed \(R\) they are positive trace class, with finite diagonal trace. The everywhere-positive bulk coordinate choice avoids division by a zero plane rate:
\[
 q_b=w/\lambda,\quad
 u_i=\frac{w_i}{\sqrt{Vq_{b,i}}},\quad
 v=K_b^{1/2}u,\quad
 \|u\|^2=\lambda\sum_iw_i/V,\quad \|v\|^2=1.
\]
For \(T_r=\sqrt{D_r}K_b^{1/2}\), \(T_r^*T_r=A_r\) and \(T_rT_r^*=K_r\). The fixed-\(R\) multiplier \(D_r\) is bounded by \(C_\zeta LR\) because \(\zeta(z)e^{|z|^2/2}\) is bounded for both admitted profiles. This is not a uniform bound in \(R\). Nonetheless
\[
 0\preceq A_r\preceq LA_1,\quad \|A_1\|=\|K_1\|=1,\quad
 \nu_r([0,L])=1.
 \tag{RNPC2}
\]
No matrices were commuted. A zero spectral atom is permitted, including \(\nu_0=\delta_0\).

## 3. The three plane slots and the exponent 1/13

The needed inputs in [NP17–NP19] were reread directly, and their same-state spatial proof [QT1–QT24] was checked again. Its normal increment includes the lattice atom and retains the Schwartz overlap at large tangential distances. It applies to both compact smooth tests and the full Gaussian profile. In particular
\[
 \|T_m-T_0\|_2\le C(|m|/R)^{1/4},\qquad
 \sup_m\|T_m\|_6+\|Z\|_6\le C .
\]
For the sixth norms one uses the positive-source Wick bound and the uniform variance estimate. One does not apply a sixth-moment bound with the small signed variance of \(T_m-T_0\).

The exactly normalized average \(T^{(h)}=(2h+1)^{-1}\sum_{|m|\le h}T_m\) has the same sixth envelope and error at most \(C(h/R)^{1/4}\). Its positive spin coefficient is bounded by \(C R/(h+1)\) times the coefficient of \(Z=X/\sqrt V\). The inverse normal Gaussian factor is bounded on \(|m|\le h\le R\), and the tangential coefficient ratio is bounded for either admitted profile.

In \(-\kappa_4(Z,T^{(h)},T^{(h)},T^{(h)})\), only three source slots are enlarged. The all-label nonnegative fourth-deficit kernel therefore gives
\[
 0\le-\kappa_4(Z,T^{(h)},T^{(h)},T^{(h)})
 \le C\delta [R/(h+1)]^3.
 \tag{RNPC3}
\]
All variables are in the same original state and use the same \(V\). There is no source-law change.

Replace the three averaged slots one at a time. The fourfold expectation of a difference is bounded using Hölder \(2,6,6,6\); each covariance product is controlled by Cauchy–Schwarz on the differing factor and the other uniform second moments. Thus
\[
 0\le\eta_3\le C\{\delta[R/(h+1)]^3+(h/R)^{1/4}\}.
 \tag{RNPC4}
\]
The averaging error is exactly zero at \(h=0\).

For \(h=\lfloor R\delta^{4/13}\rfloor\), \(h+1\ge R\delta^{4/13}\) and \(h/R\le\delta^{4/13}\). Both terms are \(O(\delta^{1/13})\). If the floor is zero, \(R\delta^{4/13}<1\), so \(\delta R^3\le\delta^{1/13}\), and the error still vanishes exactly. For \(\delta=0\), use \(h=0\) directly. This proves NPC8–NPC9 without an additional \(R^{-1/4}\) term, continuous mollifier normalization error, rate hypothesis, or new subsequence.

This is not the four-slot comparison already present in [PH11] and [VPR15], whose coefficient power is four and exponent is \(1/17\). Those prior contributions are correctly credited rather than relabeled as NPC's new result.

## 4. The minimum of three kernels and the exponent 2/65

The finite [DE18] inequality comes from the genuine fixed-root deletion identity:
\[
 U(i,j,k)=2F_kE_{\mathcal Q_{X,k}}\Delta_C(i,j)
 \le2F_kG_{ij},
\]
with its undivided zero interpretation. Permuting the three query slots gives \(U\le2\min(F_iG_{jk},F_jG_{ik},F_kG_{ij})\). It is an all-physical-label statement, not a distinct-query lemma.

Expanding the one bulk and three plane slots gives
\[
 \eta_3=\frac{R^3}{V^2}
       \sum_{i,j,k}\zeta_i\zeta_j\zeta_k\,U(i,j,k).
\]
With \(b=U/(\lambda\alpha)\) and \(\mu_i=\zeta_i/W_\zeta\), this implies exactly
\[
 \beta=\int b\,d\mu^3
       =\frac{V^2}{R^3\lambda\lambda_\zeta W_\zeta^2}\eta_3
       \le C_\zeta\delta^{1/13}.
 \tag{RNPC5}
\]
The prefactor is of order one. No \(R/\sqrt V\) factor is lost.

Write \(K_{ij}=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}\) and \(F_3=\min(K_{ij},K_{ik},K_{jk})\). Since \(F_i\le\lambda\) and \(G_{ij}\le C\alpha K_{ij}\), \(0\le b\le C F_3\).

For \(s\ge1\), the event \(F_3>s\) forces both \(j\) and \(k\) into the strict ball about \(i\) with \(1+|i-j|_\infty<Rs^{-2/3}\). If this radius cannot contain a lattice atom the event is empty. Otherwise the ball has at most \(C(Rs^{-2/3})^2\) sites. Because \(\sup_i\mu_i\le C R^{-2}\), each conditional ball mass is at most \(Cs^{-4/3}\). Under the product reference \(\mu^3\), \(j,k\) are independent conditional on \(i\), and hence
\[
 \mu^3(F_3>s)\le Cs^{-8/3},\qquad
 \int F_3^2\mathbf1_{\{F_3>s\}}d\mu^3
 =s^2\mu^3(F_3>s)+\int_s^\infty2t\mu^3(F_3>t)\,dt
 \le Cs^{-2/3}.
 \tag{RNPC6}
\]
This conditional independence is only a fact about the deterministic integration measure, not about current visits. The center and all repeated-query atoms are retained. No compactness of the Gaussian plane support is needed.

On \(F_3\le s\), \(b^2\le Csb\); on the complement \(b^2\le C F_3^2\). Therefore
\[
 \int b^2d\mu^3\le C(s\beta+s^{-2/3})
 \le C\delta^{2/65},\qquad s=\delta^{-3/65}.
 \tag{RNPC7}
\]
Indeed \(1/13-3/65=2/65\). At \(\delta=0\), nonnegativity and \(\beta=0\) give \(b=0\) almost everywhere for this discrete reference. Finally \(q=\mu/\alpha\) yields
\[
 J_3(1)=\frac{\lambda^2}{6V\alpha}\int b^2d\mu^3,\qquad
 J_3(r)\le L^3J_3(1),
 \tag{RNPC8}
\]
with \(\lambda^2/(V\alpha)\asymp1\). This verifies NPC10–NPC13 and NPC4, including the power and the factor \(1/6\).

For an explicit repetition check, \(U(i,i,k)=2F_iG_{ik}\) and \(U(i,i,i)=2F_i\). The minimum statement and all weighted sums cover these values. Coincidence of a query with a source label is also included by the original linear source expansion.

## 5. Independent reconstruction of the finite cubic identity

I reread the complete finite proof in [DE1–DE18] and its independent filtering reconstruction [DER §§1–6], after the earlier complete DE/DER preparation. The actual output denominator and pure-noise deleted coordinates are essential.

In this finite-graph calculation q denotes the prescribed modified rate q(r). Put \(A=\sqrt qG\sqrt q\), \(B=\sqrt q\Delta_C\sqrt q\). Relative to standard Gaussian output measure,
\[
 p_t=1+\tfrac t2H_2(A)+\tfrac{t^2}{24}H_4(M_4)+O(t^3),\qquad
 p_{C,t}-p_t=-\tfrac t2H_2(B)+\tfrac{t^2}{24}H_4(\Delta M_4)+O(t^3).
\]
Thus, for the actual ratio \(D_C=p_{C,t}/p_t\),
\[
 E_{P_t}D_C^2
 =1+\int(p_{C,t}-p_t)^2/p_t\,d\gamma
 =1+\tfrac12t^2\Gamma_C-t^3\tau_C+O_{\rm model}(t^4).
 \tag{RNPC9}
\]
The contractions are \(\int H_2(B)^2=2\operatorname{Tr}B^2\) and \(\int H_2(B)^2H_2(A)=8\operatorname{Tr}(B^2A)\). The \(H_2H_4\) cross term vanishes. The negative cubic sign is correct even though the full chi-square is nonnegative.

For the posterior mean numerator, set \(f=\sqrt qF\), \(K_{ijk}=\kappa_4(X,\sqrt{q_i}\sigma_i,\sqrt{q_j}\sigma_j,\sqrt{q_k}\sigma_k)\), and \(T=K+\operatorname{sym}(fA)\). The cubic coefficient of its squared numerator divided by \(p_t\) is
\[
 \tfrac16\|T\|^2-\sum_{ijk}f_iA_{jk}T_{ijk}
 +\tfrac12\|f\|^2\operatorname{Tr}A^2+2f^{\mathsf T}A^2f.
\]
Using \(\|\operatorname{sym}(fA)\|^2=3\|f\|^2\operatorname{Tr}A^2+6f^{\mathsf T}A^2f\), the mixed \(K\) terms cancel exactly. The coefficient is \(\Phi_3+\mathcal U_3/6\). The independent innovations calculation in DER gives the same derivative \(P_G'''(0)=6\Phi_3+\mathcal U_3\); its three product drifts each contribute one \(-\Phi_3\) before the outer factor \(-2\).

The exact finite NW identity is
\[
 V-P_G(t)=V E_{\mathcal Q_w}[e^{-tM_r}E_{P_t}D_C^2].
\]
Its cubic coefficient is \(-V E[M_r^3/6+M_r\Gamma_r/2+\tau_r]\). Comparing coefficients proves the last line of NPC14, with \(6J_3=\mathcal U_3/V\). The first two identities are the exact NW first/two-visit formulas. These expansions are legitimate at every fixed finite model by writing \(u=\sqrt t\), using spin-flip symmetry and Gaussian-integrable derivatives of the finite mixtures. They give no scale-uniform Taylor remainder and are not being applied after a critical limit.

All polynomial sums are ordered. At \(i=j=k\), the pointwise cubic identity reads \(10\mathcal Q_w(i\in C)=(6+4)F_i^2/V\), since the deleted diagonal is its visit indicator and \(U(i,i,i)=2F_i\). This is also the single-coordinate check of the coefficients \(3\) and \(6\). There is no deletion of a continuum diagonal.

The minimum inequality gives \(\mathcal U_3\le4\Phi_3\): for \(a_1=F_iG_{jk}\), \(a_2=F_jG_{ik}\), \(a_3=F_kG_{ij}\), \(4(\min a)^2\le(4/3)(a_1a_2+a_1a_3+a_2a_3)\), and each ordered contraction is \(\Phi_3\). Thus \(E M_r^3\le10\Phi_3/V\le10L^3\). The last bound uses NPC3's spectral operator, not a pointwise superharmonic assertion for the natural plane.

## 6. Fixed-R passage to the actual infinite plane law

The extra passage in NPC §4 is necessary: DE's finite arbitrary-rate identity is general, but its stated critical specialization uses the prescribed bulk Gaussian rate. NPC does not silently cite that specialization as a natural-plane theorem.

Fix \(R\), one deterministic \(r\), and a finite observer \(I\). Increase free outer boxes with the original summable source restricted unchanged. The source variances tend to \(V>0\); all source moment tails are bounded by deterministic tails of \(w\). ID10 and ID13 give TV convergence of the entire ordered, marked, sourced-plus-vacuum component record, not just one scalar mass or spin cylinders. For each fixed finite component \(C\), ID4–ID5 give convergence of the genuine complement spin marginals. Thus finite-observer covariance losses and the finite DE identities pass to the actual original law.

Next increase \(I\). At this fixed radius,
\[
 M_r\le Q_*,\quad \Gamma_r\le Q_*^2,\quad
 0\le\tau_r\le Q_*^3,\quad
 |U(i,j,k)|\le4\|w\|_1 .
 \tag{RNPC10}
\]
For example a missing index in a triple sum is paid by at most a constant times \(Q_*^2\sum_{i\notin I}q_ir_i\). The same bound with \(\|w\|_1^2\) handles the squared fourth cumulant and source chain sums. It applies uniformly in the component and in the approximating domains at the fixed radius. Finite-rank covariance expressions converge to the stated weighted operators and their scalar chains. This proves all three infinite equalities in NPC14, with the original \(V,q,\lambda_\zeta,\mathcal Q_w\).

The order is fixed observer, outer/source passage, then complete observer, and only thereafter change \(R\) on SQ. For the Gaussian plane the deterministic tail, not a compact-support assumption, performs the last passage. The \(Q_*\) bounds are construction bounds and can grow with \(R\).

The same actual ID process makes the Duhamel language precise. At fixed \(R\), rates \(q(r)\) define a bounded generator on bounded functions of finite hole sets. A finite-time history has finitely many proposals and finite component deletions. Truncating proposals to \(I\) loses probability at most \(1-e^{-t\sum_{i\notin I}q_ir_i}\). ID8–ID9 pass full histories and bounded domain-dependent observables. The remainder below has the fixed-model majorant \(Q_*^2\|a\|_1^2\), and converges for each fixed finite deleted set by genuine covariance convergence, summable source/rate tails, and bounded resolvent convergence. Hence its finite Duhamel equality can also be passed; alternatively the uniform nonnegative inequality alone suffices for NPC5. No uniform outer threshold over every random hole is assumed.

## 7. Uniform bounded natural modifiers: the signed finite argument

I checked the needed genuine-descendant input by reading the full published VPR proof and the finite [CLK] proof again. The clock proof keeps the mixed positive partition normalizer and proves, for all repeated labels, \(|U_\kappa|\le-U_J\) when \(J\ge|\kappa|\). To compare a genuine descendant, embed it in a larger finite graph, set removed interactions and source coefficients to zero, and then pass positive summable sources. This is only a zero-field fourth-order comparison.

Here is the exact original-normalized VPR budget used by NPC18. For fixed \(B\ge1\), \(a=w+BR\zeta_R\), the four-slot discrete-layer argument gives
\[
 -\kappa_4(X_a)\le CV^2\delta^{1/17},\qquad
 0\le-\kappa_{4,H}(X_a)\le-\kappa_4(X_a).
\]
Let \(c_H=V_{a,H}/V\le C\) without a lower bound, and \(b_C^H=\Delta_CG_H/\alpha\). The exact original component response gives \(c_HEb_C^H(i,j)\le C\) and, because \(a\ge R\zeta_R\),
\[
 c_H\int E b_C^H\,d\mu^2
 =\frac{-\kappa_{4,H}(X_a,X_a,X_{\zeta,P},X_{\zeta,P})}
 {2V\lambda_\zeta W_\zeta}
 \le C\delta^{1/17}.
\]
The weak \(L^{4/3}\) pair kernel cutoff gives
\[
 c_HE\Gamma_{\mathrm{pl},H}\le C(s\delta^{1/17}+s^{-1/3})
 \le C\delta^{1/68}.
 \tag{RNPC11}
\]
The local variance cancels before this estimate. It holds for every genuine finite descendant and every observer restriction, not merely with high probability over holes. This is exactly the prerequisite NPC needs.

For the modified rates \(Q_r=\operatorname{diag}(qr)\), the usable row bound is
\(\|G_{H,P}Q_r\|_{\infty\to\infty}\le C_\zeta L\).
To make the order explicit, the source correction in NPC16 is
\[
 tQ_r\sum_{n\ge0}(-tG_{H,P}Q_r)^nF_{H,P}.
\]
It is bounded coordinatewise by \(2t\lambda q_ir_i\) for \(tC_\zeta L\le1/2\). Thus
\[
 |f_{H,t,r}|\le w+BR\zeta_R
\]
with one fixed \(B\ge1\) for all \(H,r,t\) in the specified interval. This is the precise weighted reading of the Neumann explanation at NPC LF192; no unweighted row bound on \(Q_rG_H\) is required. Zero-rate coordinates cause zero correction.

For \(\psi_t(G)\), minimizing the actual quadratic prediction error gives the old optimizer. Under \(G'=G-\Delta\), its half-gradient becomes \(\sqrt t\sqrt{Q_r}\Delta f\) and the new Hessian is \(2(I+tK'_r)\). Completing the square gives exactly NPC17:
\[
 \psi_t(G')-\psi_t(G)
 =-f^{\mathsf T}\Delta f
 -t(\sqrt{Q_r}\Delta f)^{\mathsf T}
          (I+tK'_r)^{-1}(\sqrt{Q_r}\Delta f).
 \tag{RNPC12}
\]
Both covariances are positive; no positivity of \(\Delta\) as a quadratic form is needed.

For one vacuum-root deletion, DS/NW imply the exact square identity
\[
 E_z^{00}(\Delta_zF_{a,H,i})^2
   =V_{a,H}E_{\mathcal Q_{a,H}}\Delta_CG_H(i,z)^2 .
 \tag{RNPC13}
\]
Indeed expand \(Q_z(F_i^2)=2F_iF_zG_{iz}-E_z^{00}(\Delta_zF_i)^2\), use \(Q_zQ_iV_a=V_a\mathcal Q_{a,H}(z,i\in C)\), and subtract the identical visit term in NW21. At \(i=z\) both sides are \(F_i^2\); no factor two remains.

The inverse in RNPC12 has norm at most one. Entrywise \(\Delta_z\ge0\), the common envelope, RNPC13 and \(r_ir_z\le L^2\) give
\[
 0\le\mathcal R_{H,t,r}
 \le L^2V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{\mathrm{pl},H}
 \le C_{\zeta,L}V\delta^{1/68}.
 \tag{RNPC14}
\]
This verifies NPC18 even when the surviving auxiliary source is zero.

The generator identity is \(\mathcal L_{qr}\psi_t=\partial_t\psi_t-t\mathcal R_t\). Differentiating \(P_s^r\psi_{t-s}\) gives \(-(t-s)P_s^r\mathcal R_{t-s}\). Integrating proves the sign and factor in NPC19 and NPC5. Only the positive Markov semigroup propagates the inequality. The nonpositive \(I-T_z\) is never applied to an arbitrary pointwise inequality. The final marked Laplace transform is under the original \(\mathcal Q_w\), not \(\mathcal Q_{a,H}\).

This is a genuine proof uniform over all deterministic arrays \(0\le r\le L\). It does not use Gaussian degradation of a base-plane damped likelihood estimate, and it does not apply OP's bounded-bulk multiplier theorem to the growing natural-plane multiplier.

## 8. Complete actual-output identity and its exact limitation

For a finite observer, NW's normalized partition factorization gives
\[
 V\mathcal Q_w(C)=W_X(C)a_C^2,\quad
 \operatorname{Var}_hX=\sum_CW_X(C)r_C(h)^2,\quad
 D_{C,I}=e^{tM_{r,I}/2}r_C(h)/a_C .
\]
The factor \(e^{tM/2}\) is exactly the replacement by pure noise on deleted observed sites. The denominator is the actual original Ising output, not a covariance-matched Gaussian.

At fixed \(I,R,t\), Jensen gives \(p_{0,I}\ge e^{-t\sum_Iqr/2}\varphi_I\), while every deleted mixture is bounded above by \(\varphi_I e^{\sum_I\sqrt{tqr}|y_i|}\). Their ratio square has a common Gaussian-integrable bound, independent of the domain and component at those fixed parameters. Together with complete-record TV and each fixed complement limit, this passes the finite NW identity to the actual infinite original law.

On the joint reference \(\mathcal Q_w(dC)P_{0,r,t}(dY)\), the finite-observer ratios form a mean-one martingale for the sigma-fields containing the entire \(C\) record and the growing output cylinder. The passed identity gives
\[
 E_{\mathcal Q_w}E_{P_0}D_{C,I}^2
 \le e^{tQ_*}E_{\mathcal Q_w}[e^{-tM_{r,I}}E_{P_0}D_{C,I}^2]
 \le e^{tQ_*}.
 \tag{RNPC15}
\]
Thus the martingale converges in joint \(L^2\). Cylinder identities identify the actual complete alternative \(\mathcal Q_w(dC)P_{C,r,t}(dY)\); the component marginal is unchanged. Squared densities converge in \(L^1\), the survival factors converge uniformly in \(C\), and conditional and linear predictions converge separately in \(L^2\). This proves NPC20 with the actual full sigma-field:
\[
 H_r-L_r=(H_r-\mathsf A_r)+E_{\mathcal Q_w}
 [e^{-tM_r}\chi^2(P_{C,r,t}\Vert P_{0,r,t})].
 \tag{RNPC16}
\]
Both terms are nonnegative. The exponential anchor in RNPC15 is only for fixed \(R,r,t\); it is not a critical error estimate. Neither NPC5 nor RNPC16 removes the survival factor.

## 9. Positive cubic sandwich, uniform integrability, W3, and weighted terms

Fix any hypothesized branch in the original SQ with \(\delta_R\to0\), and any deterministic sequence \(r_R\in[0,L]^P\). NPC14 gives \(E M_r\le L\) and \(E M_r^2\le2L^2\); occupation laws are tight. Spectral probabilities have compact support in \([0,L]\). Extract a common weakly convergent subsequence of both laws.

The exact linear formula follows from
\[
 I-tT_r^*(I+tT_rT_r^*)^{-1}T_r=(I+tT_r^*T_r)^{-1}.
\]
Hence \(H_r(t)=\int(1+t\ell)^{-1}\nu_r(d\ell)\). NPC5 identifies the Laplace transform of the weak occupation limit with that of \(\Lambda E_0\) on a nonempty open positive interval. Both transforms are analytic on the positive half-plane, so equality extends to all positive arguments. Ordinary Laplace uniqueness then identifies the law. This remains true with a zero atom, a moving \(\nu_R\), and noncommuting operators for different profiles.

Let the common subsequential law be that of \(M=\Lambda E_0\). Compact spectral support gives
\[
 E Z_{r_R}^3=6\int\ell^3\nu_{r_R}(d\ell)\longrightarrow E M^3<\infty .
\]
Portmanteau and the exact positive cubic identity now give the two-sided chain
\[
 E M^3\le\liminf E M_{r_R}^3
 \le\limsup E M_{r_R}^3
 \le\lim[6\int\ell^3d\nu_{r_R}+6J_3(r_R)]
 =E M^3.
 \tag{RNPC17}
\]
The inequality dropping \(3M\Gamma+6\tau\) has the correct direction. NPC4 makes its right-hand error vanish. No moment of \(\Gamma^2\), or endpoint \(p=3/2\) estimate for \(\Gamma\), has been inserted.

Here is the endpoint justification explicitly. Weak convergence gives convergence of \(E\min(M_{r_R}^3,K)\). Combining this with RNPC17 yields convergence of the excess above \(K\). For \(Y\ge0\),
\(Y\mathbf1_{\{Y>2K\}}\le2(Y-K)_+\).
First let the subsequence index increase, then \(K\to\infty\); finite initial indices have integrable cubes. Thus the actual cubes are uniformly integrable. The comparison cubes are uniformly integrable because \(0\le\Lambda_r\le L\) and the exponential factor has every finite moment.

Coupling each law by its quantile on a common uniform variable, weak convergence gives almost-everywhere quantile convergence. The cube uniform integrability just proved, and \(|x-y|^3\le4(x^3+y^3)\), give convergence in \(L^3\). Both the actual and comparison laws therefore converge to the same law in W3 along this subsequence. If the supremum over deterministic arrays did not tend to zero, a bad sequence of arrays and this same subsequence argument would contradict it. This proves the first line of NPC6, with no assumption of a common spectral coupling across profiles.

Third-moment matching is uniform by the same bad-array argument. The identity
\[
 3E[M_r\Gamma_r]+6E\tau_r
 =6J_3(r)+E Z_r^3-E M_r^3
 \tag{RNPC18}
\]
has a nonnegative left side. Its two positive terms separately vanish once the right side tends to zero uniformly. The bare difference \(E Z_r^3-E M_r^3\) is not assigned a sign. This verifies NPC22–NPC23 and both remaining limits in NPC6.

For \(r=1\), the argument proves the base cube uniform integrability on the whole chosen branch, by the same subsequence contradiction if necessary. Only after that result may \(M_r\le L M_1\) transfer it to the bounded family. It is not a premise of RNPC17. No quantitative W3 rate is supplied by the qualitative Laplace uniqueness step.

## 10. Formula coverage and source scope

| NPC item | Independent check and disposition |
|---|---|
| NPC1 | Same-SQ original bulk and plane normalization; no recalibration. |
| NPC2 | Ordered full-repeat traces and fourth square; deleted coordinates zero extended. |
| NPC3 | Fixed-R growing diagonal, noncommuting operator identity, unit source norm and allowed zero atom. |
| NPC4 | Three-slot estimate and triple-minimum cutoff prove the stated response rate. |
| NPC5 | Genuine descendant signed-resolvent and positive-semigroup argument is uniform over fixed-ceiling natural modifiers. |
| NPC6 | Positive cubic endpoint gives uniform W3 and both nonnegative weighted deletion limits. |
| NPC7 | One original bulk source and three actual same-state plane sources. |
| NPC8–NPC9 | Exact discrete average, Hölder error, floor and zero-defect cases; exponent \(1/13\). |
| NPC10 | All four source normalization factors retained in the mean response. |
| NPC11 | Two conditional small-ball factors, full atom count, weak \(L^{8/3}\), and layer-cake threshold term. |
| NPC12–NPC13 | Cutoff and exact \(q=\mu/\alpha\) conversion; exponent \(2/65\) and all repetitions. |
| NPC14 | Actual finite DE identity rederived and independently passed to the full natural-plane law. |
| NPC15 | Fixed-model summable dominations, not scale-uniform bounds. |
| NPC16 | Correct \(G_HQ_r\) row norm and one positive envelope, including zero rates. |
| NPC17 | Exact finite quadratic reoptimization with non-PSD covariance difference. |
| NPC18 | Original-normalized descendant budget and exact square-loss identity; no lower local variance assumption. |
| NPC19 | Correct Duhamel sign and integration factor; actual fixed-R history/rate limit. |
| NPC20 | Complete original-output joint \(L^2\) likelihood and two nonnegative residuals. |
| NPC21 | Exact spectral linear residual and Laplace uniqueness on an open interval. |
| NPC22 | Portmanteau plus positive cubic upper bound proves moment convergence and UI. |
| NPC23 | Exact signed moment difference and separate vanishing of its two nonnegative deletion terms. |

All ten author-listed sources were freshly fetched at their stated immutable paths and independently matched in all four identity fields. Eight were byte-identical to my previously fully read exact sources. VPR and VPRR were matched to the previously frozen raw main and my own raw review with only their exact two-LF adoption insertions. The VPR banner openly corrects its old FP reference: the exact linear formula is FP18, and visits are FP21–FP22. NPC's proof does not rely on the old mistaken label. I did not alter any raw or canonical source.

Five additional proof sources, DS, ID, CLK, NW and QT, were independently bound to their exact immutable paths. The companion ledger distinguishes what was freshly reread during this review from actual earlier full reads; downloading an entire string is not described as reading its entire proof.

| Source | Actual reading used in this review |
|---|---|
| NP / NPR | Earlier full 366 / 396 LF retained from my VPR review; NPC reread NP LF1–120 and167–285. NPR identity refreshed, no fresh full reread claimed. |
| DE / DER | Source preparation actually read all371 /284 LF before NPC; after freeze reread DE1–225 and DER1–175, including complete finite cubic and minimum proofs. |
| VPR / VPRR | VPR canonical544 LF freshly read in full; previous raw542 review history retained. VPRR exact banner mapped to my own complete frozen476-LF review, not a second review of myself. |
| OP / OPR | Actual pre-NPC complete313 /186 LF retained, including the full review's binding appendix; identity refreshed. No new raw/map or whole-ancestry audit. |
| PH / PHR | Actual pre-NPC complete301 /270 LF retained, including the complete review appendix; identity refreshed. Their raw/map actions are not newly attributed to me. |
| DS | Earlier complete224 LF retained; fresh LF1–160 includes the full finite clearing/marked-law proof used here. |
| ID | Earlier complete260 LF retained; fresh LF1–205 includes the entire actual-law, finite-hole, full-history and summable-marked proof ID1–ID13. |
| CLK | All303 LF freshly reread; only its self-contained finite all-label zero-field fourth comparison is used. Its later signed/infinite applications are not new premises. |
| NW | Earlier complete388 LF retained; fresh LF1–279 includes all finite component, actual-output and first/two-visit proofs used here. |
| QT | Earlier complete374 LF retained; fresh LF1–225 checks QT1–QT24, and296–365 was additionally read as profile/context scope. No new hard-record input is imported. |

No external primary paper was newly opened or claimed completely reread in this NPC review. The concrete repository proofs above were read at the stated scopes. FE's fixed-source current construction, the underlying critical gradient/SQ results, and earlier primary-paper audits remain explicitly retained inputs with their earlier limits. Reading the cited authors' or reviewers' source reports does not inherit their paper-reading scope. This review also does not newly obtain OP/PH raw-to-canonical maps or execute any source program.

## 11. Accepted limits and unresolved interfaces

NPC's source credit is accurate at the level actually checked: NP/QT supply the plane kernel and lattice-layer mechanism; DE supplies the general finite cubic identity and the all-label minimum; VPR supplies the original-normalized descendant budget and actual-output mechanism; OP is prior bounded-bulk-profile W3 with a different endpoint input; PH already contains the four-slot \(1/17\) estimate and a stronger original-output Hermite obstruction. This is not a repository-wide or historical priority judgment.

A modifier ceiling fixed relative to \(q_{\mathrm{plane}}\) is different from a fixed bulk-relative ceiling; the latter would not cover this proof's \(O(R)\) multiplier. Conversely the theorem does not allow a modifier chosen after observing \(C\) or the Gaussian output. It gives separate scalar laws, not simultaneous diagonalization or a shared exponential representation of all profiles.

PH's actual-to-own-matched-Gaussian obstruction is compatible with NPC. NPC compares the true deleted output with the true original output through a damped moment; it does not Gaussianize the full microscopic plane output. It supplies no undamped large-strength likelihood convergence, hard-plane recovery, zero-atom exclusion, inverse spectral moment, or quantitative W3 rate.

There is no conclusion about a one-current native odd component, a collision-conditioned four-source law, a positive native/capacity/thermal-response floor, the original epsilon-T budget, higher current moments, or existence or contradiction of the hypothesized Binder-zero branch. The original fixed-pure-power, all-real-mesh, non-Gaussian Schwartz mixed-moment OS/Möbius conformal scaling-limit goal remains OPEN. MNP, XC, P23 and Forum replies are not premises of this review.

## Exact source links

[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-natural-plane-deletion-moments-batch17.md
[DE]: https://github.com/TheorySwampland/ising-model/blob/f93465ecf39d2ed5e3d463e269f907ab161a1e03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md
[DER]: https://github.com/TheorySwampland/ising-model/blob/f93465ecf39d2ed5e3d463e269f907ab161a1e03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-review.md
[VPR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md
[VPRR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-natural-plane-deletion-resolvent-and-actual-output.md
[OP]: https://github.com/TheorySwampland/ising-model/blob/300c4364e98e4692ca8b12dc3c5463bdd2980fa1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/bounded-precision-occupation-spectral-mixtures.md
[OPR]: https://github.com/TheorySwampland/ising-model/blob/300c4364e98e4692ca8b12dc3c5463bdd2980fa1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-bounded-precision-occupation-spectral-mixtures.md
[PH]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/plane-heavy-source-and-hermite-obstruction.md
[PHR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-plane-heavy-source-and-hermite-obstruction.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
