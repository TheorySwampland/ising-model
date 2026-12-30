# Fixed 240 audit: plane-clearing variation, erasure baselines, and whole-plane contacts

Date: 2026-10-07. Reviewer: Ising 3.3.3 independent source-audit branch. This is a scratch memorandum for the research lead. It changes no repository file, peer manuscript, frozen ES/GP object, index, or forum record.

**Verdict.** No blocking mathematical issue was found in the new Unit 2 results at [240b360649f468716071ad53cf954038372e038c](https://github.com/TheorySwampland/ising-model/tree/240b360649f468716071ad53cf954038372e038c). The new variation theorem, equations (1)–(14), the erasure-baseline supplement, equations (17)–(25), and the whole-plane localization supplement, equations (31)–(36), pass the independent derivations below. Their constants, original source normalizations, finite-current laws, and ordered critical limits are consistent.

These are three actual advances: a small quadratic-variation budget within the original marked double-vacuum process; continuing true spin-prediction gain after a nonzero baseline on a fixed small strength interval; and a strength-uniform reduction of the entire separating plane to a large finite patch. They do not give a positive macroscopic loss under the distinct original fixed-source law \(Q_w\), full nonlinear boundary sufficiency, a fixed-power full-mesh field limit, or special conformal covariance.

The old erasure theorem already supplies a positive fraction of the clearing loss to the actual spin predictor at every strength. It would be inaccurate to summarize the current state as having no control whatsoever of the posterior correction. What remains absent is the stronger residual or saturation estimate needed at large strength, together with any required reduction of the microscopic observation to the continuum trace.

## 1. Immutable source objects and precise reading boundary

All eight current objects were fetched through the GitHub plugin at the single full commit above, saved byte-for-byte in this scratch directory, and checked by recomputing their Git blob hashes from the complete bytes. The source-manifest.json beside this memo also records every SHA-256, byte count, line count, path, and reported blob. “Unit 2” below means research/critical-3d-ising-conformal-limit-2, which is distinct from the pro-3.3.2 unit.

| Unit 2 path | Git blob at the fixed 240 commit | Scope read in this audit |
|---|---|---|
| msg/plane-clearing-variation.md | 35959933d88594eedba15bcfaa181e128930151d | All 205 lines; every equation (1)–(14) independently reconstructed. |
| msg/plane-clearing-variation-review.md | 030ddaf9242d73731d0512066947c3c374cdc5ec | Complete review; its final author hash matches the actual main object. |
| msg/plane-erasure-prediction.md | c3d27434ab2d4ad7bb91d3eaa2633e26bb521464 | All 349 lines; old (1)–(16) revisited, new (17)–(25) reconstructed. |
| msg/plane-erasure-prediction-review.md | 0b25145441bcbbe575312bd64f75b94a73a4066c | Complete historical review and new baseline review. |
| msg/plane-vacuum-clearing.md | e39f83ea54d14ea2c8072afc47f96e87500d5aed | All 499 lines; old laws and exhaustion retained, new (31)–(36) reconstructed with the exact screen dependencies. |
| msg/plane-vacuum-clearing-review.md | fd4ba969ad4997a03efcac111257d45c693eabc5 | Complete 141-line review, including all historical supplements and the new localization review. |
| output/status.md | eec90a9228bb7a372ff590bfa506036ddb8ff430 | Complete exact difference from 8f1c8991; no claim to have freshly read its whole 103,630-byte historical body. |
| msg/research-direction.md | e1e8e108abb70eae56642376e69bba90ac9c70b0 | Complete exact difference from 8f1c8991, including batch 30 and the revised frontier; no claim to have freshly read the whole 196,674-byte history. |

The complete main/review differences are saved beside this memo. Relative to 8f1c8991fef2bbb57c8de0a54c35ba5771723568:

* The prediction main keeps its old 222-line prefix exactly and appends the 127-line baseline supplement. The historical prefix has blob d1e40c252d13799ff195ee4cc7b4b3605e201708 and SHA-256 28ffb277cc4e27ffdd4cc167912f25da2d1704f9b82cc5fd8a502d0146ae6f1d.
* The clearing main inserts its 80-line whole-plane section into the previous 419-line text. The old main has blob 73624e6caee7c389581f01465b7cc80b629e201b and SHA-256 3fef4c8df4a4a680ad813e8a185cd0cbdddd0a743483ff7a945da24f10835d39. Its earlier mathematical body is retained.
* The new variation paper has no previous counterpart in that eight-file delta.
* Both status additions and the revised direction paragraph respect the proved scope. Their language does not assert full saturation, a transfer of sampling law, every-radius estimates, or completion of the original target.

The prior complete scratch audit, audit-old/8f-clearing-cover/source-audit-memo.md, was read in full. Its statement that its own audited clearing and retained-cover results do not close the posterior correction has that narrower source scope. It must not override the separately present erasure theorem.

### Dependencies directly checked

The following table distinguishes fresh mathematical reconstruction from inherited background. The exact fetched dependency metadata are in dependencies/source-manifest.json. Paths are repository-relative.

| Dependency | Exact pin and blob | Directly checked use |
|---|---|---|
| Unit 2 msg/annealed-defect-deletion.md | 240b360649f468716071ad53cf954038372e038c; be85bd3cfddb178eba4159f32a548f4b1445fdb7 | Complete main read. Positive two-current activities, exterior factorization, annealed exchange (7)–(8), and the coefficientwise mixed version (8a) reconstructed. Later sixth-order or coupling corollaries are not new dependencies. |
| Plain pro unit work/replica-deletion-iteration.md | Same 240 pin; 1f86ff555e55b3428ede262d2fde9a10c2028ce3 | Complete main read. Agreement/disagreement replica decomposition and the full real observing-field identity reconstructed, including its source normalizer. |
| Original unit work/current-hit-prediction.md | 9ccd912169dcdf14bf5fb48f6a79394d5b63acee; 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Current and repeated-label conventions, signed-field component identity (1)–(12), nonnegative-source/union bounds, exact clearing and rank-one identities (15b)–(15c), and singleton (18) directly checked. Later general converse claims are not imported. |
| Unit 2 msg/product-record-stability.md | Same 9ccd912169dcdf14bf5fb48f6a79394d5b63acee pin; d3a5a322ddc9643785e978e8b65a79f1179cc671 | Baseline definition, native signed-field comparison, Gaussian upper dose, and erasure increments (6a)–(6b) read and checked. Its later all-plane Wasserstein theorem is not adopted into this refresh. |
| Original unit work/reflected-current-screen.md | 798800a892c483a45ca525bf6913567e4c29ba20; 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706 | Complete note read. The finite ratio-square inequality, reflection comparison, and common-even-torus passage were reconstructed. White-tangent applications are not additional inputs here. |
| Original unit work/white-source-occupation.md | Same 798800a892c483a45ca525bf6913567e4c29ba20 pin; 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | The initial setup and, decisively, the complete free-graph-screen section (7)–(10) read. That section's exterior-edge comparison was reconstructed without its separate white-tangent premise. No claim of a fresh complete audit of all later occupation arguments. |
| Plain pro unit work/native-component-finite-volume-localization.md | Same 798800a892c483a45ca525bf6913567e4c29ba20 pin; 7884d5518d30a644b4882b25fff05251cf61dc5a | Its finite-cylinder context and (18)–(23) read. The susceptibility/MMS calculation is checked; its distinct same-source native parity-record TV theorem is a comparison of scope, not an imported replacement for the current law in the new result. |
| Own work/square-root-plane-contacts.md | At the cited 798800a892c483a45ca525bf6913567e4c29ba20 pin; 77a199ed444beac95363118679e9e1748b455c94 | Complete retained main reread. SQ9–SQ19, both bounded/unbounded axial-amplitude cases, the row sum including the onsite term, endpoint geometry, and selected-radius restrictions checked directly. The previously reviewed H2/ADC chain is retained, not newly certified in full. |
| Original unit input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex | Same 798800a892c483a45ca525bf6913567e4c29ba20 pin; 4a7775548d758d56ab0d6e93a64aa1cf1ab923bf | The primary MMS Proposition 5.1 and Theorem 5.6, including its dimension and critical-temperature scope, checked against the archived TeX; the nearby proof passage was read. This is not a fresh full-paper or full Fourier-proof certification. |
| Unit 2 msg/visited-deletion-loss.md | 8f1c8991fef2bbb57c8de0a54c35ba5771723568; 5643076271f091a8193151ca2ae1a05f827703af | Retained full audit consulted; compact spatial response (16) freshly reread and reconstructed for the new variation use. |
| Plain pro unit work/defect-norm-spatial-converse.md | Same 8f1c8991fef2bbb57c8de0a54c35ba5771723568 pin; 89bc6c8a1a0dd6f2861d02f077dff9ab9f1bd7bf | §§1–2 freshly read; fixed-pair DSS Hessian, positive four-linear Hölder/Minkowski, and finite translation cover reconstructed. No later posterior or spatial-regime theorem is imported. |

The finite DSS all-real-field covariance comparison remains the same primary input already checked in this unit's earlier GF/PO investigations. Here its precise finite posterior and Hessian consequences are checked; no new primary-paper audit is claimed. Review verdict labels are never substituted for any of the algebra below.

## 2. Laws that must remain distinct

For a fixed nonnegative finite source \(w\), let
\[
V=E_HM_w^2,\quad D=-\kappa_{4,H}(M_w),\quad
\delta=D/(2V^2),\quad
F_H(z)=E_HM_w\sigma_z,\quad
U_H(z)=-\kappa_{4,H}(M_w,M_w,M_w,\sigma_z).
\]
The loss of a removed vertex set is always
\[
\ell_H(S)=1-\frac{V_w(H\setminus S)}{V}.
\]
The source coefficients are restricted, never retuned, and the denominator is the original variance of that finite experiment.

| Experiment | Exact law and observable |
|---|---|
| Original fixed-source deletion \(Q_{w,H}\) | Draw ordered endpoints with probability \(w_xw_yG_H(x,y)/V\), then a sourced current and an independent vacuum current; remove the complete source component. Repeated labels remain marked. Its mean original loss is \(\delta\). |
| Rooted query \(P_{z,A}=Q_{e_z,A}\) | Draw two sourceless full currents on the current induced remainder and remove the complete component of the retained repeated root \((z,z)\). The deletion-source variance is one. This is the effective kernel in the new clearing clock. |
| Marked double-vacuum clearing | Draw one pair of original sourceless currents and independent plane clocks. At each arrival clear that same pair's entire root component if it remains. Conditional factorization supplies the rooted kernels, but does not convert them into \(Q_w\). |
| Actual erasure prediction | Observe the independent mask and its exact spin values under the original spin law. Every old pin, induced signed field, and actual posterior denominator is retained. This is a separate probability experiment from current clearing. |
| Cross-endpoint component \(Q_\times\) | Average the actual sourced-plus-vacuum laws over opposite-block endpoints with their original \(w_x^+w_y^-G(x,y)\) weights. The whole-plane localization concerns this law or its fixed endpoints. |

The exact relation between the last law and \(Q_w\), for \(w=w^++w^-\), is the old clearing (25):
\[
Q_w=\alpha Q_\times+(1-\alpha)Q_{\rm same},
\qquad
\alpha=\frac{2\operatorname{Cov}(U^+,U^-)}{\operatorname{Var}(U^++U^-)}.
\]
It does not identify \(Q_\times\) with marked double-vacuum clearing.

## 3. Independent reconstruction of the variation theorem

### 3.1 The mixed rooted coefficient and the positive activity input

For the rooted query at \(z\), the inherited real-field replica identity is
\[
E_{P_{z,A}} f_{A\setminus K}(t)^2=f_A(t)^2-b_z(t)^2,
\quad
f_A(t)=E_Ae^{tM_w},\quad b_z(t)=E_A\sigma_z e^{tM_w}.
\]
The deletion source is \(e_z\), while the observing field is \(tw\); these are allowed to differ. The normalizer is \(V_{e_z}=1\). One can read this directly from the general replica identity \(E_Q f_{\rm rem}(h)^2=f_A(h)^2\operatorname{Var}_{A,h}(M_{\rm deletion})/V_{\rm deletion}\), since \(\operatorname{Var}_{A,h}\sigma_z=1-m_z(h)^2\).

Write \(V'=V_w(A\setminus K)\), \(\Delta V=V-V'\), and \(\mu_4=E_AM_w^4\). The coefficients of \(t^4\) in \(f_A^2\) and \(b_z^2\) are respectively
\[
\frac{\mu_4}{12}+\frac{V^2}{4}
=\frac{V^2}{2}-\frac D{12},
\qquad
\frac{F(3VF-U)}3.
\]
The quadratic coefficient gives \(E\Delta V=F^2\). Multiplying the fourth-coefficient identity by 12 and using
\(EV'^2=V^2-2VF^2+E(\Delta V)^2\) yields exactly
\[
ED_w(A\setminus K)
=D_w(A)+6E(\Delta V)^2-4FU.
\tag{A1}
\]

The needed contraction is coefficientwise. For four nonnegative observing sources \(\mathbf h\), the negative fourth cumulant has an intrinsic positive two-current component activity \(B_{4,\mathbf h}(S)\) and exterior factor \(W_{A\setminus S}=Z_{A\setminus S}^2\). Substituting the exact deletion weight and exchanging the two disjoint components gives
\[
E_{Q_{u,A}}\mathcal D_{A\setminus K}(\mathbf h)
=\frac{2}{V_u(A)W_A}
\sum_S B_{4,\mathbf h}(S)V_u(A\setminus S)W_{A\setminus S}
\le \mathcal D_A(\mathbf h).
\tag{A2}
\]
Only ordinary two-point variance monotonicity is used in the last step. All currents have complete integer occupations, all four formal marks lie in the displayed component, and the exterior contains exactly two unrestricted vacuum currents. This justifies the separate-source mixed contraction; extracting coefficients from a mere diagonal polynomial inequality would not justify it.

Apply A2 with deletion source \(e_z\) and observing sources \(w,w,w,w\). A1 then gives
\[
E_{P_{z,A}}(\Delta V)^2\le\frac23 F_A(z)U_A(z).
\tag{A3}
\]
No changing observing variance is divided out. If the observing source is extinct, every observing quantity is zero but the rooted kernel still exists.

### 3.2 The clock uses one static pair of currents

Give every \(z\in\Pi\) an independent first-arrival \(\operatorname{Exp}(a)\) clock, independent of the original double-vacuum currents. Reveal clock arrivals only as they occur and reveal complete internal records of components already cleared. All crossing current counts of a revealed component are zero. The remaining currents therefore factor into two fresh independent sourceless currents on the induced remainder.

Every surviving plane site has an unexpired clock: an earlier arrival there would have removed it. Conditional residual times have rate \(a\), independently of the remaining current record. An arrival at an already deleted site does not expose any further current information. These facts justify the conditional rooted kernel and its rate throughout this one original experiment.

With the original \(V\), put
\[
\ell_t=1-\frac{V_w(A_t)}V,\qquad
\Lambda_t=\frac aV\int_0^t\sum_{z\in A_{s-}\cap\Pi}F_{A_{s-}}(z)^2\,ds,
\qquad \mathcal M_t=\ell_t-\Lambda_t.
\]
The replica identity's quadratic coefficient makes \(\Lambda\) the exact predictable compensator. Applying A2 with \(w,w,w,e_y\) makes \(U_{A_t}(y)\) a nonnegative supermartingale, including when \(y\) disappears. This is an annealed statement after every legal query, not deterministic-domain monotonicity of the quartic response.

Ordinary GKS separately gives \(0\le F_A(z)\le F_H(z)\). Hence the rate formula, A3, and the mixed supermartingale give
\[
\begin{aligned}
E\mathcal Q_\lambda
&:=E\sum_{t\le\lambda}(\Delta\ell_t)^2\\
&\le\frac{2a}{3V^2}\int_0^\lambda
\sum_zF_H(z)E\,U_{A_{t-}}(z)\,dt\\
&\le\frac{2a\lambda}{3V^2}\sum_{z\in\Pi}F_H(z)U_H(z)=B_\lambda.
\end{aligned}
\tag{A4}
\]
The compensator is continuous and the finite graph has finitely many arrivals. Thus \(E\mathcal M_\lambda^2=E[\mathcal M]_\lambda=E\mathcal Q_\lambda\). Pathwise \(\mathcal Q_\lambda\le\ell_\lambda^2\le1\), giving the additional cap. The constant-one maximal probability bound applies to \(\mathcal M^2\); the largest-jump bound follows separately from \(\mathcal Q\). The stated factor-four mean-square maximal bound is also correct. There is no unclaimed constant-one union bound.

Pathwise Cauchy–Schwarz permits even postselected real coefficients:
\[
\sum_i c_i^2\le m
\quad\Longrightarrow\quad
E\left|\sum_i c_i\Delta\ell_{t_i}\right|
\le \sqrt{m\,E\mathcal Q_\lambda}.
\tag{A5}
\]
Predictability of the \(c_i\) is unnecessary. The left side sums actual increments evaluated with all earlier holes; it is not the variance loss of the selected union deleted afresh.

### 3.3 The actual spatial response and critical order

For a fixed smooth positive source shape and a fixed observation box, the retained spatial proof gives \(U_R(z)\le CD_R/R^3\). This can be checked without any shape-dependent changing defect: translate the source from \(z\) to \(y\) in a fixed cube and dominate all such translates by one fixed smooth positive envelope \(g_R\). Summing the positive mixed response over that cube gives
\(U_R(z)\le CD(g_R)/R^3\).

The DSS fixed-pair Hessian makes the bilinear slice \(Q(\cdot,\cdot,u,v)\) positive semidefinite when \(u,v\ge0\). Repeated Cauchy–Schwarz gives four-source Hölder and positive-source Minkowski. A finite translation cover in the one original stationary state therefore gives \(D(g_R)\le CD(w_R)\). For block indicators place a smooth positive bump below one block and a smooth envelope above both; tensor positivity and the same cover yield the identical bound. This does not translate a finite free box while holding its boundary fixed.

Consequently, using \(F_R(z)\le C\chi_R\), \(|\Pi_R|=O(R^2)\), and \(\delta_R=D_R/(2V_R^2)\),
\[
\frac1{V_R^2}\sum_{\Pi_R}F_RU_R
\le C\delta_R\frac{\chi_R}{R+1}.
\]
The exact \(a_R=(R+1)/\chi_R\) cancels this susceptibility factor, proving \(B_{\lambda,R}\le C\lambda\delta_R\). There is no cross-scale susceptibility ratio hidden here.

First fix \(R,\lambda\). Each finite free outer box uses its own original \(V_{R,H},D_{R,H},F_{R,H},U_{R,H}\), while \(a_R\) is fixed by the prescribed infinite state. All these are finite-source moments, and their positive limiting normalizers exist at fixed \(R\). Thus the finite bounds pass as outer-box limit-superior statements, before \(R\) varies on the selected sequence. No joint limit law for an infinite adaptive history or uniform outer-box threshold is needed.

### 3.4 The positive loss is in surviving pairs

The decomposition in variation (12) is exact:
\[
\ell(S)=j(S)+c(S),
\]
where \(j\) counts original-covariance terms with at least one removed endpoint, counting removed–surviving pairs twice, and \(c\) sums \(G_H-G_{H\setminus S}\) over pairs whose two endpoints survive. Both are nonnegative. Moreover
\[
j(S)\le\frac2V\sum_{x\in S}w_xF_H(x).
\]
Double-vacuum connectivity equals \(G_H(x,z)^2\), so independent marking gives
\[
P(x\in S(B_\lambda))
\le\lambda a_R\sum_{z\in\Pi_R}G_H(x,z)^2
\le C\lambda h_R
\]
uniformly over the bulk source support. Here SQ15 and \(a_R\asymp(R^2h_R)^{-1}\) are the precise inputs. Summing uses \(\sum_xw_xF_H(x)=V\), hence \(Ej\le C\lambda h_R\).

Subtract from the old positive mean clearing loss. In the stated ordered sense,
\[
\liminf_H Ec(S(B_\lambda))
\ge \kappa_f c_*(1-e^{-b\lambda})-C\lambda h_R.
\tag{A6}
\]
Since \(h_R\asymp\chi_R/R^3\le C/R\), its lower limit is positive at every fixed \(\lambda>0\). This actual conclusion holds without a vanishing-defect hypothesis. On a branch with \(\delta_R\to0\), A4–A6 coexist: many small increments can produce a positive cumulative mean, and the compensator remains random. No contradiction follows from small optional quadratic variation.

## 4. Independent reconstruction of erasure prediction

### 4.1 The previously existing correction control remains valid

For the exact record \(Y=(B,\sigma_B)\), the original signed-field current identity gives \(P=H-S\), with \(S_{xy}\ge0\) entrywise. Its proof keeps the actual boundary marginal \(\mu_B\) and the ratio
\(r_C=Z_{I\setminus C}(h^\eta)/Z_I(h^\eta)\):
\[
S_{xy}(B)=\sum_C W_{xy}(C)\operatorname{Var}_{\mu_B}(r_C).
\]
The ghost-current algebra is valid at real signed fields because switching preserves the total edge occupation and hence every sign, after absolutely convergent expansion. Grouping by a complete component restores the positive \(W_{xy}(C)\) and squared exterior partition. It does not create a signed-current probability measure.

For the admissible record statistic \(T=\sum_{z\in B}F_z\sigma_z\),
\[
EUT=pA_U,\qquad ET^2\le pA_U(1+p\kappa_\Pi).
\]
Projection and the singleton/union identities therefore give the old bound
\[
\frac{pA_U}{1+p\kappa_\Pi}\le\overline P_U
\le\overline H_U\le pA_U,\qquad
\overline S_U\le\frac{p^2\kappa_\Pi A_U}{1+p\kappa_\Pi}.
\tag{A7}
\]
These are averages over the true independent mask; the posterior is not replaced by \(T\). For two positive sources, entrywise remainder positivity gives \(S_{+-}\le S_{U^++U^-}/2\) without asserting that the remainder matrix is positive semidefinite.

On the selected scales \(p_R(\lambda)\kappa_{\Pi_R}\le C\lambda\). Thus old prediction (11) gives \(\overline S_{+-}\le C_f\lambda^2V_R\), while clearing gives \(\overline H_{+-}\ge d_f\lambda V_R\) at small strength. The actual conditional binary reveal gain \(v_zd_z^+d_z^-\ge0\), valid also after signed pinning, makes cross prediction monotone in the observed set. This extends one fixed small-strength positive gain to the old uniform fraction
\[
\overline P_{+-}(\lambda)\ge\eta_f\overline H_{+-}(\lambda)
\quad\text{for every }\lambda\ge0.
\tag{A8}
\]
A8 is genuine posterior control already present at 8f, but its fixed fraction does not force the remaining conditional covariance to vanish.

### 4.2 The new influence retention is after an actual baseline

Let \(G_\Pi=(G_H(z,v))\), \(K=1+\kappa_\Pi\), and
\[
c_z(Y)=\operatorname{Cov}(U,\sigma_z\mid Y),\qquad
v_z(Y)=\operatorname{Var}(\sigma_z\mid Y).
\]
FKG and the all-real-field comparison on the unpinned graph, followed by ordinary domain comparison with \(H\), give \(0\le c_z\le F_z\). At pinned sites both \(c_z\) and \(v_z\) are zero.

Take \(L=\sum_\Pi F_z\sigma_z\). Total covariance gives
\[
E(F\cdot c)=A_U-P_{U,L}.
\]
The exact erasure upper dose gives \(P_U\le pA_U\) and \(P_L\le p\|G_\Pi F\|_2^2\). The symmetric nonnegative matrix \(G_\Pi\) has operator norm at most its maximum row sum \(K\). Hence \(P_{U,L}\le pKA_U\), and a second Cauchy–Schwarz gives
\[
E\sum_zc_z^2\ge(1-pK)_+^2A_U.
\tag{A9}
\]
This is the substantive new lower bound; it does not pretend that conditioning leaves the original correlations unchanged.

After a fresh independent \(q\)-mask, center the statistic at the actual old conditional means:
\[
T_Y=\sum_z {\bf1}_{\{z\ {\rm freshly\ marked}\}}c_z(Y)
\bigl(\sigma_z-E(\sigma_z\mid Y)\bigr).
\]
Its conditional covariance with \(U\) is \(qA_Y\), \(A_Y=\sum c_z^2\); its conditional variance is at most \(q(1+q\kappa_\Pi)A_Y\). The diagonal uses \(v_z\le1\), and the off-diagonal bound retains the original signed-field covariance comparison. Projection onto the enlarged record and A9 prove
\[
\mathcal P_U(p+q-pq)-\mathcal P_U(p)
\ge\frac{q(1-pK)_+^2A_U}{1+q\kappa_\Pi}.
\tag{A10}
\]
Both old and new mask flags may be retained. Given their union and the observed spins those flags are ancillary, so the terminal posterior is exactly the ordinary union-mask posterior. Overlap, \(p=1\), \(q=0\), and zero influence cause no invalid division.

### 4.3 The cross-source generator and its scale

For the positive sources set
\[
J=\sum_zF_z^+F_z^-,\qquad
Q=(F^+)^{\mathsf T}G_\Pi F^-.
\]
The pointwise nonnegative product
\((F_z^+-c_z^+)(F_z^--c_z^-)\) implies
\[
c_z^+c_z^-\ge F_z^+c_z^-+F_z^-c_z^+-F_z^+F_z^-.
\]
After expectation, the two subtracted baseline mixed predictions are each at most \(pQ\), by the entrywise singleton and union bounds with positive coefficients. Thus
\[
E\sum_zc_z^+c_z^-\ge[J-2pQ]_+
\ge[J-2pK\sqrt{A_+A_-}]_+.
\tag{A11}
\]

At \(p_\lambda=1-e^{-a\lambda}\), the exact reveal generator is
\[
\frac d{d\lambda}\mathcal P_{+-}(p_\lambda)
=aE\sum_{z:v_z>0}\frac{c_z^+c_z^-}{v_z}
\ge a[J-2p_\lambda Q]_+.
\tag{A12}
\]
There is no extra survival factor outside this expectation; pinned sites already contribute zero. Every unpinned site has hazard \(a\), and its exact conditional binary gain is \(c_z^+c_z^-/v_z\). The finite mask average is polynomial in \(p\), so differentiation or its integrated version is legitimate.

SQ13 includes the onsite term and gives \(a_RK\le C\). SQ15 and the fixed positive source masses give
\[
J\asymp_f\sqrt{A_+A_-}\asymp_f R^8h_R^2,\qquad
V_R\asymp_f R^6h_R,\qquad a_RJ\ge c_fV_R.
\]
Choose one fixed \(\lambda_f^*>0\) such that \(2p_\lambda Q\le J/2\) whenever \(\lambda\le\lambda_f^*\). Integrating A12 proves precisely
\[
\mathcal P_{+-}(p_{\lambda_2})-\mathcal P_{+-}(p_{\lambda_1})
\ge c_f'(\lambda_2-\lambda_1)V_R,
\qquad 0\le\lambda_1\le\lambda_2\le\lambda_f^*.
\tag{A13}
\]
The baseline can be nonzero and the two source shapes need not be reflections. This is an actual new residual-prediction increment.

For fixed \(R\), all source and patch sites are finite. The true posterior expression divides by each actual finite spin-atom probability, whose limiting value is positive by finite energy. Finite sums converge, including mask averages and integrated increments. Only afterward does \(R\) vary; the outer-box threshold can depend on \(R\). No global plane-observation or strength-limit interchange enters A13.

The lower bounds A9/A11 can become zero at large original overlap \(pK\). A13 therefore cannot be restarted after an arbitrary large baseline by replacing \(G_\Pi,F\) with random conditional quantities. In particular, it is not a proof of all-strength residual coercivity or of saturation.

## 5. Independent reconstruction of whole-plane localization

### 5.1 The screen retains the exterior partition squares

In the finite reflected setup, write \(H=D\sqcup B\sqcup\theta D\), with no edge from \(D\) to \(\theta D\). Given a boundary value \(\eta\), its true marginal is proportional to \(q_\eta Z_D(h^\eta)^2\). For a component \(C\subset D\), put
\[
r_C(\eta)=\frac{Z_{D\setminus C}(h^\eta)}{Z_D(h^\eta)},
\qquad r_C^0=\frac{Z_{D\setminus C}(0)}{Z_D(0)}.
\]
The Walsh expansion in \(\eta\) has nonnegative coefficients after zero-field GKS. More precisely, with \(p_U=Z_U(h^\eta)/Z_U(0)\), both \(p_U\) and \(p_D-p_U\) have nonnegative coefficients: retaining more edges contributes cosh factors at least one, and zero-field spin moments grow under domain enlargement. Their product integrates nonnegatively against the ferromagnetic boundary weight. This proves the needed inequality
\[
E_{\mu_B}r_C^2\le r_C^0\,E_{\mu_B}r_C.
\]

Writing \(g=G_H(x,y)\), \(Q=E[m_x(B)m_y(B)]\), and \(K\) for the source-current avoidance mass, the exact component decompositions and Cauchy–Schwarz give
\[
g-Q\le\sqrt{g_0K},\qquad g_0=G_D(x,y)\le g.
\]
Therefore the hitting mass satisfies \(g-K\le2Q-Q^2/g\le2Q\) when \(g>0\); the zero cases are handled by the unnormalized identities. Conditional independence of the two reflected halves identifies \(Q=G_H(x,\theta y)\).

For a cube, place all six offset reflections on one sufficiently large even torus and retain their companion reflection planes. This avoids comparing incompatible finite-volume laws. For any free outer graph containing the cube, adding exterior edges leaves the internal component activities unchanged and decreases every avoidance ratio \(Z_{H\setminus S}/Z_H\): its logarithmic derivative is \(G_{H\setminus S}(e)-G_H(e)\le0\). At the same time \(G_H(x,y)\) increases. Thus the unnormalized hitting mass increases under exterior-edge addition. The common-torus comparison and the retained critical spin limit prove exactly the free-graph screen (32). No white-tangent assumption occurs in this derivation.

### 5.2 Full integer-current passage comes before finiteness

For the fixed finite set \(F\) of internal cube edges and boundary-crossing edges, a current with source set \(A\) has the exact count probability
\[
P_H^A(n|_F=k)=
\left(\prod_{e\in F}\frac{J_e^{k_e}}{k_e!}\right)
\frac{E_H[\sigma_{A\triangle\partial k}
e^{-\sum_{e\in F}J_e\sigma_u\sigma_v}]}{E_H\sigma_A}.
\tag{A14}
\]
Deleting \(F\) in the remaining parity partition proves this formula. The exponential removes the original edge interactions and does not replace the denominator by a punctured partition.

Fixed-spin convergence gives every point probability. Also
\[
E_H^A n_e
=J_e\frac{E_H\sigma_{A\triangle\{u,v\}}}{E_H\sigma_A}
\le \frac{J_e}{E_H\sigma_A}.
\]
For \(A=\{x,y\}\) or \(\varnothing\), denominators tend to \(G(x-y)>0\) or one, respectively. Thus the finite count vectors are tight on their countable state space; point convergence gives total-variation convergence, and independence gives the same for the pair. A first path from \(x\) to the external vertex boundary is witnessed entirely by \(F\). Escape is therefore a cylinder event, and the finite screen passes before claiming that the component is finite.

### 5.3 The exact all-scale susceptibility input supplies \(C/L\)

The archived primary theorem explicitly applies to the nearest-neighbor ferromagnet in \(d>2\) at every \(\beta\le\beta_c\). Its application at \(\beta=\beta_c\) gives
\[
\frac{\chi_s}{s^2}\le\frac{C(d)}{\beta_c}\frac{\chi_R}{R^2},
\qquad s\ge R\ge1.
\]
This is a three-dimensional critical input; no four-dimensional Gaussian scaling theorem is being used. MMS also gives
\(G(se_1)\le C\chi_s/s^3\), by retaining a cube of radius \(\lfloor s/3\rfloor\) in the susceptibility. Hence
\[
q(s)\le C\frac{\chi_R}{sR^2}\le C h_R\frac R s.
\tag{A15}
\]
The last step uses the selected-radius SQ14 upper comparison.

For \(x,y\) in the two radius-\(R\) blocks, both endpoints lie in \(\Lambda_{4R}\). A face reflected across coordinate \(\pm(LR+1)\) has displacement with infinity norm at least \(2(LR+1)-8R\ge LR\) for integer \(L\ge8\). MMS and A15 bound each reflected covariance by \(Ch_R/L\), while SQ15 gives the source denominator at least \(h_R\). Thus
\[
P^{xy,0}(C_x\not\subset\Lambda_{LR})\le\rho_L,
\qquad \rho_L=\min\{1,C/L\},
\tag{A16}
\]
with one constant for every selected radius and allowed endpoint pair.

At fixed \(R,x,y\), first let \(L\to\infty\). A16 proves almost-sure finiteness. Finite-component parity then forces the sourced component to contain both endpoints, so a nearest-neighbor path meets the entire separating plane. On the original common current sample,
\[
M_{R,L}=|C_x\cap\Pi_{LR}|,\qquad
M_{R,\infty}=|C_x\cap\Pi_\infty|
\]
agree off the escape event. The normalization stays \(a_R=(R+1)/\chi_R\), independent of \(L\). Consequently their normalized laws differ in TV by at most \(\rho_L\), and their Laplace transforms and same-threshold CDFs have that error simultaneously for every \(\lambda\ge0\) and every threshold \(\varepsilon\ge0\). Monotonicity of the two counts gives the signs displayed in (36). The zero-contact bound uses \(M_{R,\infty}\ge1\).

The assertion compares two observables of the same full current law. It does not replace the sourced-current law by a fresh free-box experiment, and is not the different native parity-record TV theorem. Uniformity before a strength/threshold limit allows \(L\to\infty\) after the selected-radius limit without adding a strength-dependent error.

## 6. What changes, and what still does not follow

### 6.1 Original fixed-source loss

The new variation theorem constrains a different, explicitly identified clearing process. It proves that a bounded or sufficiently small-budget collection of additive jumps cannot carry its positive mean loss when \(\delta_R\to0\). The old 8f results already prove:

* A genuine \(Q_w\) chain, conditional on an independently retained mark seed, cannot cover a fixed fraction of those marks within \(m_R\delta_R\to0\).
* Contact-size bias and conditioning a cross-source component to hit the marks still give mean original bulk loss \(O(\delta_R)\), uniformly over all positive mark strengths.

The new theorem neither reverses those estimates nor supplies a new Radon–Nikodym comparison. A selected subunion deleted afresh need not have the sum of its actual historical jump losses. Its sampling law and that fresh loss remain to be controlled. In particular, a positive mean under marked double-vacuum clearing is not a new lower bound on \(E_{Q_w}\ell=\delta_R\).

### 6.2 Actual nonlinear prediction

The independent-mask posterior is a fully nonlinear conditional expectation, and A13 is an actual lower bound for its increment. It should be counted as such. Nevertheless, a fixed fraction of explained covariance and continuing growth over \(0\le\lambda\le\lambda_f^*\) are compatible with a positive residual at large strength.

The exact unresolved quantity can be written without an invented conditional model. For the actual baseline \(Y_\lambda\), let
\[
\mathcal R_{+-}(\lambda)
=E\operatorname{Cov}(U^+,U^-\mid Y_\lambda)
=C_R-\mathcal P_{+-}(p_\lambda).
\]
The proved identity is
\[
-\mathcal R_{+-}'(\lambda)
=a_RE\sum_{z:v_z>0}\frac{c_z^+c_z^-}{v_z}.
\]
The new lower bound compares this response to retained original influences only while their overlap loss is small. There is no uniform all-strength bound controlling a still-positive \(\mathcal R_{+-}\) by this response, no homogeneous estimate on the random punctured graph, and no consequent saturation theorem.

Even a full microscopic plane record must be distinguished from the finite smooth trace observables in SG4b. No estimate in this batch proves the required polynomial approximation, exchanges its limits, or identifies these records along a fixed-power continuum field sequence. The erasure result introduces no Gaussian or power-law hypothesis and cannot manufacture those missing hypotheses.

### 6.3 Small normalized occupation remains a separate geometric question

The new \(C/L\) estimate removes the spatial patch tail uniformly in strength. It does not prove
\[
\lim_{\varepsilon\downarrow0}\limsup_j
P^{xy,0}(a_{R_j}M_{R_j,\infty}\le\varepsilon)=0,
\]
with the needed endpoint/mixture uniformity. Finiteness and \(M_{R,\infty}\ge1\) at each fixed radius do not imply this because \(a_R\to0\).

For clarity, the logical distinction already occurs for abstract scalar counts: take \(a_n\downarrow0\) and let \(M_n=1\) with fixed probability \(1-c\), and \(M_n=\lceil1/a_n\rceil\) with probability \(c\in(0,1)\). Every count is positive; normalized first/second moments are bounded and a fixed positive normalized quantile holds. Declare all finite-patch counts equal to the whole count, so even zero patch error is compatible with these facts. Yet
\[
\lim_{\lambda\to\infty}\lim_{n\to\infty}Ee^{-\lambda a_nM_n}=1-c>0.
\]
This is only a check of logical sufficiency of the listed estimates, not an Ising counterexample. It explains why the new localization and old positive contact quantile cannot by themselves justify the missing exchange of radius and strength limits.

### 6.4 Source cardinality, field normalization, and the even spectral route

The whole-plane result concerns vertices of one complete sourced-plus-vacuum component. Those vertices are not automatically the residual parity-source set of a conditionally explored single current. No new conditional current theorem with a large or infinite source set appears here. In particular, a finite patch, its expected mark count, and its full contact count must not be substituted for the finite source-cardinality input of the separately proved current-mixing theorem.

The batch gives no Cauchy estimate for one fixed-power normalization across all real meshes, no new nonzero or non-Gaussian field-law identification, and no special conformal Ward or geometric covariance estimate. The SQ-selected radii remain selected radii. The new observation and clearing bounds do not improve the actual even-spin-product mixed \(Q\)-bond decay, the \(\varepsilon^5\) source mass, the desired \(\varepsilon^2\) primitive mass, or the finite-bond coefficient budget in the frozen ES/GP exploration.

## 7. Adoption recommendation and verification

The three new mathematical additions are safe to cite with their exact laws and limits. No author correction is required by this audit. The updated Unit 2 status and direction statements describe them accurately. When this unit records the refresh, it should preserve both facts: the erasure correction now has genuine positive fractional and local-baseline control, while full saturation and fixed-source transport remain unproved.

No historical checker, simulation, or numerical extrapolation was run. Verification consisted of complete immutable source retrieval, byte/blob checks, exact historical differences, independent coefficient and conditional-law derivations, direct reconstruction of the mixed activity and screen mechanisms, explicit susceptibility/geometry estimates, and ordered finite-volume passage. The inherited primary lemmas and the narrower reading boundaries are stated in §1. No rolling remote refresh or new research branch was started for this audit.
