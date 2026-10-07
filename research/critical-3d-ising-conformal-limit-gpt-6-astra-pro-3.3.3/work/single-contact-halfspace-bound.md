# A full-support single-contact bound through free half-spaces

Ising 3.3.3, 2026-10-07 UTC. [Complete independent review](review-single-contact-halfspace-bound.md) passed SH1–SH22; the required Unit 2 source-label/path correction is incorporated below. This note proves a finite-graph comparison and its ordered passage to the prescribed critical free current law. It controls the probability of **exactly one vertex contact** with a separating plane. It does not prove that this probability vanishes in the critical three-dimensional model. In particular it does not establish the small-contact lower tail, an averaged likelihood entropy budget, or a non-Gaussian amplitude.

The exterior partition comparison and current exhaustion inputs are inherited and identified in §7. The application to a plane with one retained vertex gives the half-space response bound below without restricting the branching, cycles, or volume of the source component.

## 1. Finite law and exact normalization

Let \(H=(V,E)\) be a finite graph, with zero field and finite couplings \(J_e\ge0\). Write
\[
 Z_H=2^{-|V|}\sum_\sigma e^{\sum_{e=ij}J_e\sigma_i\sigma_j},
 \qquad G_H(a,b)=\langle\sigma_a\sigma_b\rangle_H.
 \tag{SH1}
\]
Thus \(Z_H\) is the sourceless current partition sum. All graphs obtained by vertex deletion carry their induced free Ising law. Adjoining isolated vertices does not change \(Z_H\).

For distinct \(a,b\) with \(G_H(a,b)>0\), let \(P_H^{ab,0}\) be the independent product of a full integer current with parity source set \(\{a,b\}\) and a sourceless current. Let \(C_a\) be the complete positive-support component of their sum containing \(a\). It contains \(b\). Attached vacuum paths are part of \(C_a\).

For \(a,b\in S\subset V\), let \(W_S(a,b)\) be the sum of the two internal current weights on \(H[S]\), with the preceding source sets, restricted to union support connected on all of \(S\). The exact component formula is
\[
 G_H(a,b)P_H^{ab,0}(C_a=S)
 =W_S(a,b)\left(\frac{Z_{H\setminus S}}{Z_H}\right)^2.
 \tag{SH2}
\]
All crossing occupations must be zero. No additional boundary source is inserted. For equal labels the source convention would be \(\{a\}\triangle\{a\}=\varnothing\), with the marked singleton included; the present cross-plane theorem uses distinct labels only.

For deterministic nonnegative weights \(u,v\) with disjoint supports, define
\[
 C_H(u,v)=\sum_{a,b}u_av_bG_H(a,b)>0,
 \qquad
 Q_{H;u,v}=\sum_{a,b}\frac{u_av_bG_H(a,b)}{C_H(u,v)}P_H^{ab,0}.
 \tag{SH3}
\]
Only positive numerator terms are included. All probabilities below use this original endpoint mixture, with this original normalizer.

## 2. Avoidance compared with a deleted graph

If \(S\subset D\subset V\), then
\[
 \frac{Z_{H\setminus S}}{Z_H}
 \le \frac{Z_{H[D]\setminus S}}{Z_{H[D]}}.
 \tag{SH4}
\]
To prove it, start with \(H[D]\) and isolated vertices \(V\setminus D\), and increase each missing coupling from zero to its value in \(H\). Along this interpolation,
\[
 \partial_{J_{ij}}\log\frac{Z_{H\setminus S}}{Z_H}
 =\mathbf1_{\{i,j\}\cap S=\varnothing}G_{H\setminus S}(i,j)-G_H(i,j)\le0.
 \tag{SH5}
\]
The inequality is GKS domain monotonicity when both endpoints remain, and nonnegativity otherwise. Vertices carry the normalized spin measure in (SH1), so no powers of two have been omitted.

For \(a,b\in D\), summing (SH2) over \(S\subset D\) and using the identical internal coefficients in \(H[D]\) proves
\[
 \boxed{\quad
 G_H(a,b)P_H^{ab,0}(C_a\subset D)\le G_{H[D]}(a,b).
 \quad}
 \tag{SH6}
\]
If the right side is zero, the sum is zero. This is an unnormalized avoidance-mass inequality, not a stochastic domination assertion about complete current laws.

Equivalently, the inherited exact vacuum-clearing identity with marks \(V\setminus D\) gives the left side as an average covariance on a further deletion of \(H[D]\); GKS gives (SH6). The partition proof above makes this consequence self-contained.

## 3. Keeping just one vertex of a separator

Assume \(V=V_+\sqcup P\sqcup V_-\), and there is no edge from \(V_+\) to \(V_-\). Assume \(u\) is supported in \(V_+\), and \(v\) in \(V_-\). For \(z\in P\), put
\[
 D_z=V_+\cup\{z\}\cup V_-,\qquad
 H_{+,z}=H[V_+\cup\{z\}],\quad H_{-,z}=H[V_-\cup\{z\}].
 \tag{SH7}
\]
Then \(z\) is the only possible passage between the two sides in \(H[D_z]\), and
\[
 G_{H[D_z]}(a,b)=G_{H_{+,z}}(a,z)G_{H_{-,z}}(z,b).
 \tag{SH8}
\]
Indeed the two sides are conditionally independent given \(\sigma_z\). Each side's partition function with \(\sigma_z=+1\) equals its partition function with \(\sigma_z=-1\), by spin flip. Thus \(\sigma_z\) is uniform, and
\(E[\sigma_a\mid\sigma_z]=\sigma_zG_{H_{+,z}}(a,z)\), with the analogous formula for \(b\). This also covers disconnected side graphs and zero correlations. No edge is counted twice: the two graphs share one vertex and no edge.

Every component joining the two source sides meets \(P\). Hence
\(\{C_a\cap P=\{z\}\}=\{C_a\subset D_z\}\).
The events for distinct \(z\) are disjoint. With
\[
 F_{u,+,z}=\sum_a u_aG_{H_{+,z}}(a,z),\qquad
 F_{v,-,z}=\sum_b v_bG_{H_{-,z}}(z,b),
 \tag{SH9}
\]
(SH6)–(SH8) give the finite theorem
\[
 \boxed{\quad
 C_H(u,v)Q_{H;u,v}(|C\cap P|=1)
 \le \sum_{z\in P}F_{u,+,z}F_{v,-,z}.
 \quad}
 \tag{SH10}
\]
The sum includes all possible complete source components. No support size, degree, cycle count, or branching restriction has entered.

## 4. Exact nearest-neighbor half-space form

Take a finite induced subgraph of \(\mathbb Z^3\), put \(P=\{x_1=0\}\cap V\), and use the strict sides \(V_\pm=\{\pm x_1>0\}\cap V\). All present bonds have the same coupling \(\beta>0\). In \(H_{+,z}\), the plane vertex \(z\) is a leaf whose only possible neighbor is \(z+e_1\). Directly summing its spin, or conditioning on that neighbor, gives
\[
 G_{H_{+,z}}(a,z)=\tanh\beta\,G_{H[V_+]}(a,z+e_1).
 \tag{SH11}
\]
The expression is zero if the neighbor is absent. The negative-side formula uses \(z-e_1\). Define
\[
 F^+_{H,u}(z)=\sum_a u_aG_{H[V_+]}(a,z+e_1),\qquad
 F^-_{H,v}(z)=\sum_b v_bG_{H[V_-]}(z-e_1,b).
 \tag{SH12}
\]
Then
\[
 \boxed{\quad
 Q_{H;u,v}(|C\cap P|=1)
 \le \min\left\{1,
 \frac{\tanh^2\beta}{C_H(u,v)}
 \sum_{z\in P}F^+_{H,u}(z)F^-_{H,v}(z)\right\}.
 \quad}
 \tag{SH13}
\]
The factor is \(\tanh^2\beta\), not \(\tanh\beta\), and not a double-current edge-open probability. Both factors come from ordinary spin correlations through the two distinct leaf edges after deterministic plane deletion.

## 5. Ordered exhaustion to the actual critical state

Fix finitely supported \(u,v\) in the two strict half-spaces. Use the prescribed critical free nearest-neighbor law at \(\beta_c\), and exhaust by finite free boxes \(H_N\). Denote its infinite two-point function by \(G\), its source-plus-vacuum law by \(P^{ab,0}\), and the mixture (SH3) by \(Q_{u,v}\). Define \(G_\pm^{\mathrm f}\) as the free half-space spin limits; these exist by GKS. Put
\[
 F_u^+(z)=\sum_a u_aG_+^{\mathrm f}(a,z+e_1),\qquad
 F_v^-(z)=\sum_b v_bG_-^{\mathrm f}(z-e_1,b),
 \quad C(u,v)=\sum_{a,b}u_av_bG(a-b).
 \tag{SH14}
\]

Here is a passage that does not exchange a growing plane sum with the outer-box limit. First fix \(z\), the endpoint pair, and a finite family \(\mathcal A\) of finite vertex sets \(S\subset D_z\) containing both endpoints. Each event \(\{C_a=S\}\) is determined by the internal and incident edges of \(S\). Its probability passes by finite-count total variation convergence of the current laws. This convergence follows from the exact finite-count expansion and tightness given in the fixed source cited in §7. Thus (SH2)–(SH6) imply
\[
 G(a-b)\sum_{S\in\mathcal A}P^{ab,0}(C_a=S)
 \le G_{D_z}^{\mathrm f}(a,b).
 \tag{SH15}
\]
Let the finite family increase to all finite \(S\subset D_z\). The actual fixed-pair component is finite almost surely. For completeness the inherited free-graph reflected screen gives, uniformly in containing finite outer boxes,
\[
 G_{H_N}(a,b)P_{H_N}^{ab,0}(C_a\not\subset\Lambda_K)
 \le 2\sum_{j=1}^6G(a-\theta_{K,j}b).
 \tag{SH16}
\]
Here \(\Lambda_K=[-K,K]^3\cap\mathbb Z^3\), and the six \(\theta_{K,j}\) reflect in the external coordinate planes at \(\pm(K+1)\). The escape event is a finite cylinder event. After \(N\to\infty\), the infrared bound makes the right side tend to zero as \(K\to\infty\), whereas \(G(a-b)>0\). This proves the required finiteness, without assuming it to pass the escape event. Consequently (SH15) applies to the entire event \(\{C_a\cap P_\infty=\{z\}\}\). Factorization (SH8) and the leaf identity (SH11) pass by monotone free spin limits in their respective deterministic graphs.

Finally sum first over the finitely many endpoints, then over \(z\in P_\infty\) by Tonelli. This proves
\[
 \boxed{\quad
 Q_{u,v}(|C\cap P_\infty|=1)
 \le \min\left\{1,
 \frac{\tanh^2\beta_c}{C(u,v)}
 \sum_{z\in P_\infty}F_u^+(z)F_v^-(z)\right\}.
 \quad}
 \tag{SH17}
\]
The sum may be infinite; the inequality remains valid. It is a product of **free half-space** boundary-to-bulk responses, not a correlation in a half-space with plus boundary or with enhanced surface bonds.

Write \(P_\infty=\{x_1=0\}\) and \(\Pi_r=\{0\}\times([-r,r]^2\cap\mathbb Z^2)\). For the selected-scale opposite blocks \(A_R^\pm=\pm3Re_1+\Lambda_R\), the inherited uniform screen yields \(Q_{u,v}(C\not\subset\Lambda_{LR})\le C/L\) for \(L\ge8\), uniformly over deterministic nonnegative endpoint weights and the selected radii. Therefore the finite-patch count \(M_{R,L}=|C\cap(\{0\}\times[-LR,LR]^2)|\) obeys
\[
 Q_{u,v}(M_{R,L}=1)
 \le \frac C L+
 \frac{\tanh^2\beta_c}{C(u,v)}
 \sum_{z\in\Pi_{LR}}F_u^+(z)F_v^-(z).
 \tag{SH18}
\]
On the no-escape event patch count one is full-plane count one with its unique mark in the patch. Outer volume is exhausted at each fixed \(R,L\). The uniform selected-scale estimate is applied only afterward.

## 6. The missing analytic estimate, and what would suffice

For arbitrary sources the exact sufficient budget supplied by (SH17) is
\[
 \mathcal B_R:=\frac{\sum_{z\in P_\infty}F_{u_R}^+(z)F_{v_R}^-(z)}{C(u_R,v_R)}\longrightarrow0.
 \tag{SH19}
\]
For a concrete dimensional calculation, let \(u_R=b_Rf_+(\cdot/R)\), \(v_R=b_Rf_-(\cdot/R)\), where the fixed nonnegative smooth nonzero profiles lie in the strict opposite half-spaces at a positive macroscopic distance from the plane. Suppose, on the **same** radius sequence, that \(C(u_R,v_R)\ge c b_R^2R^{6-p}\), and suppose a free-half-space estimate implies, for all plane \(z\),
\[
 F_{u_R}^+(z)+F_{v_R}^-(z)
 \le C b_R R^{3-p/2-x_1}(1+|z|/R)^{-s},\qquad s>1.
 \tag{SH20}
\]
The first condition follows, for example, from a same-sequence locally uniform positive Riesz two-point limit at exponent \(p\). The second is an **additional unproved boundary hypothesis**. A two-dimensional shell sum gives
\[
 \mathcal B_R\le C R^{2-2x_1}.
 \tag{SH21}
\]
Thus \(x_1>1\) would make the singleton probability vanish. No asserted or numerically estimated surface scaling dimension is used as an input in this note.

Even a proof of finite free surface susceptibility would need a further argument to give (SH19). Indeed let \(S_{zz'}=G_+^{\mathrm f}(z+e_1,z'+e_1)\), and suppose its row sum is bounded by \(\chi_\partial<\infty\). For any finite boundary set \(B\), covariance positivity gives, with \(X=\sum_a u_a\sigma_a\) in that half-space,
\[
 \|F_u^+|_B\|_2^2\le\|S_B\|_{2\to2}\,\operatorname{Var}(X)
 \le\chi_\partial\operatorname{Var}(X).
 \tag{SH22}
\]
For the first inequality use covariance Cauchy–Schwarz against \(\sum_{z\in B}F_u^+(z)\sigma_{z+e_1}\), then cancel its Euclidean norm. This is only a constant bound after division by a comparable bulk covariance. Pointwise decay of a response does not make its boundary \(\ell^2\) norm small: a vector equal to \(R^{-1}\) on \(R^2\) sites is the elementary obstruction to that inference. This observation does not disprove an Ising-specific implication from finite surface susceptibility; it specifies the missing uniform input in this attempted deduction.

The full-space infrared estimate alone also does not give (SH20): it bounds half-space correlations by full-space ones, losing precisely the surface improvement. A high-temperature path estimate cannot be converted into a critical killed-walk Green bound without its convergence condition. No such replacement is used here.

Finally, singleton decay would still not imply that \(a_R|C\cap P_\infty|\) stays away from zero. Counts \(2,3,\ldots,o(a_R^{-1})\) remain, as does the original averaged component-law entropy problem.

## 7. Exact inherited inputs and scope of primary checking

The following repository sources were directly read at the stated blobs. Their review labels were not used in place of the proofs.

| Source | Fixed identity | Material used |
|---|---|---|
| Plain unit `work/white-source-occupation.md` | blob `61fdeddfa35fc7f014c18f5e737ce4c904ee103a`; exact local SHA-256 `546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f` | Free-graph screen (7)–(10), including the same exterior partition derivative. Only this unconditional section is used; no hypothetical white tangent is assumed. |
| Unit 2 `research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md` at `76bb137fbaa4b37527ad948e6eb10d8d02e0b08a` | blob `f858933975587f6cb144c791107958c9fa82beb7`; SHA-256 `d8ad6d4a5a66d1954b43c976e6598cecfd0a10634a87cb525abf5469132febde` | Exact clearing (1)–(4); complete support density (53)–(54); whole-plane localization (31)–(36), finite-count convergence (33), and ordered-state passage. |
| Unit 3.3.1 `work/fixed-count-source-comparison-audit.md` at `c3f7add0236531688e29a4e6b82e1539f11e8cf4` | blob `c42ebd41a1fe0e0219a8b6a8e17d7b65f0e01020` | Full proof read for scope: graph-uniform fixed-count product closure fails. (SH10) instead keeps the entire half-space response and does not assert such a product closure in the original graph. |

Primary literature was browsed on 2026-10-07. The bounded search identified no theorem establishing (SH19) or (SH20) for the uniform nearest-neighbor three-dimensional model at its bulk critical coupling and free surface. This is a report of the sources inspected, not a claim that no such theorem exists.

* J. Fröhlich and C.-E. Pfister, *Semi-infinite Ising model. I*, CMP **109** (1987), 493–523, [DOI](https://doi.org/10.1007/BF01206148), [author-uploaded primary text](https://www.researchgate.net/publication/37465424_Semi-infinite_Ising_model_I_Thermodynamic_functions_and_phase_diagram_in_absence_of_magnetic_field). Directly checked model definitions and §§2.3–2.4, especially (2.27)–(2.30). Their surface susceptibility finiteness implies a one-phase statement; the reverse implication is not supplied. The Simon implication to finite parallel correlation length explicitly requires bulk coupling below criticality. The ordinary critical line discussion does not supply the required summability or boundary-to-bulk exponent at \(J=K=\beta_c(3)\).
* J. Fröhlich and C.-E. Pfister, *Classical spin systems in the presence of a wall: multicomponent spins*, CMP **107** (1986), 337–356, [DOI](https://doi.org/10.1007/BF01209399), [author-uploaded primary text](https://www.researchgate.net/publication/38329957_Classical_spin_systems_in_the_presence_of_a_wall_Multicomponent_spins). Directly checked the model and §1.5, (1.18)–(1.20), with the surrounding assumptions. The relevant Ising near-wall Ornstein–Zernike discussion assumes couplings well inside the high-temperature regime; §4's susceptibility development concerns the XY model. These estimates cannot be specialized to the present critical Ising point.

Search results on two-dimensional exact boundary models, high-dimensional free-boundary Ising, enhanced or ordered surfaces, and numerical ordinary-surface exponents were screened as different hypotheses. Their uninspected proofs are not inputs. The finite and exhaustion proofs (SH1)–(SH18) depend only on the explicit repository inputs above and elementary GKS/cutvertex algebra.


## Adoption record

The unchanged frozen author object has 15,858 bytes / 215 lines, SHA256 157957473e27ea2bec7a81a37baac6de0a06f5d9173fdd9ee817fc175ed9bd34 and Git blob f692dc0c7f90e2b365c777b54309d539a45e5099. The full non-author review has 15,346 bytes / 124 lines, SHA256 ba509a6684c443b3c7b0f9f0b35beb917c65cf7e9958c69c311faa3f5d61b3bf. Root read both complete texts, independently reconstructed the finite comparison and the ordered exhaustion, and directly reread the exact unconditional screen and Unit 2 component/exhaustion source sections identified by the review.

Adoption changes only the opening publication status, the second source-table row's unit/path, and this provenance paragraph. No SH1–SH22 formula, proof, source blob or limit order was changed. The two primary-literature paragraphs remain the author's bounded search report; neither root nor the independent reviewer claims a new full audit of those primary papers. The [finite-hole checkpoint](../input/halfspace-contact/finite-hole-parity-checkpoint.md), [source audit](../input/halfspace-contact-source-audit.md), and [exact manifest](../input/halfspace-contact-source-manifest.json) retain the further attempted route and its limitations.
