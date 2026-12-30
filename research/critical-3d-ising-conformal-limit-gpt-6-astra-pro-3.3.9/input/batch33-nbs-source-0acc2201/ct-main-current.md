# Macroscopic containment of the original component and reflected Hilbert tails

Adopted in Ising 3.3.3, batch 71, with the [complete independent nonauthor review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md). The frozen 241-LF mathematical manuscript is unchanged. CT6 and CT11–CT12 hold at all sufficiently large real scales; CT15 keeps its original SQ and bulk-rate restriction. Earlier FE/ID/OL law constructions, WSO/FE reflection, and NCL all-scale native containment are credited in the text. Spatial localization does not give scale-first record recovery or solve the original goal. [Sources and exact reading scopes](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/component-spatial-tail-source-audit.md).

Ising 3.3.3. New continuation, 2026-10-08 UTC. Authors: current_six_degree_continuation and root. Root proposed the actual-law interface and contributed the unnormalized source-tail formulation and its quantitative checks; the author reconstructed the all-real-scale extension and the proofs below. This is a new application manuscript. It does not replace any frozen FE, ID, IHR, or peer manuscript.

The main result is an unnormalized \(O(M^{-1})\) escape bound for the complete original source-plus-vacuum component, and an \(O(M^{-1/2})\) mean squared tail for the whole-plane Hilbert coordinates. Both hold at every sufficiently large real Gaussian width. The former even holds uniformly over the specified finite free outer graphs. Neither requires Binder vanishing or a selected SQ sequence. An additional short application identifies the previously written NW covariance-deletion limsup with its actual infinite-current expectation. Its \(O(\sqrt\delta)\) estimate retains the original SQ restriction.

## 1. Existing law, explicit attribution, and conventions

Use the prescribed critical, zero-field, nearest-neighbor free Ising state \(\mu\) on \(\mathbb Z^3\), with every present lattice edge of coupling \(\beta_c>0\). Write \(G(x,y)=G(y-x)=E_\mu\sigma_x\sigma_y\). For nonnegative summable \(b\), let \(X_b=\sum_xb_x\sigma_x\) and \(V(b)=E_\mu X_b^2\). A nonzero \(b\) has \(V(b)>0\). The zero source is interpreted in all unnormalized statements as zero mass.

For every finite connected vertex set \(C\), let \(W_{xy}(C)\) be the two-current weight on its induced graph, with ordered source sets \((\{x\}\triangle\{y\},\varnothing)\), requiring the positive union to connect all of \(C\). The two integer-current weights are \(\prod_e\beta_c^{n_e}/n_e!\). The physical ordered marks survive parity cancellation: \(W_{xx}(\{x\})=1\). Set
\[
 W_b(C)=\sum_{x,y\in C}b_xb_yW_{xy}(C),\qquad
 L_C=\exp\!\left[-\beta_c\sum_{e:e\cap C\ne\varnothing}\sigma_e\right],
 \qquad a_C=E_\mu L_C .
\]
Every incident edge is counted once, with \(\sigma_e=\sigma_{e^-}\sigma_{e^+}\). At finite \(H\), \(Z_H(0)=2^{-|H|}\sum_{\sigma_H}\exp(\beta_c\sum_{e\in E(H)}\sigma_e)\) equals the vacuum-current partition, and \(Z_\varnothing=1\). No infinite partition quotient is defined.

**Recalled law, not a new construction.** [FE4][FE] gives complete marked-component integer-record total variation for two fixed finite even source sets. [ID10 and ID13][ID] already extend this to nonnegative summable endpoint coefficients, including finite holes; [OL13–OL15][OL] independently state the full Gaussian source passage and complete-record interpretation. Their two-mark instance is exactly
\[
 {\cal Q}_b(x,y,C)=\frac{b_xb_yW_{xy}(C)a_C^2}{V(b)},\qquad
 \sum_C W_b(C)a_C^2=V(b).
\]
Equivalently choose \((x,y)\) with density \(b_xb_yG(x,y)/V(b)\), then the original independent pair-source current and vacuum, and retain the complete positive-union component of \(x\). The pair belongs to that component, including \(x=y\). This is neither the first-current native odd component nor a four-source collision-conditioned law.

The finite outer laws with \(b\) restricted unchanged converge in TV on the countable space of ordered endpoints, finite complete component sets, and their two internal integer-count records. This is ID10's existing theorem, not only a local convergence assertion. It does not say that the two entire infinite currents converge in TV. For a fixed finite \(C\), finite-hole spin reweighting also gives \(a_{C,H}\to a_C\) and \(G_{H\setminus C}\to G_{\mathbb Z^3\setminus C}\); the latter is the actual zero-field free induced-domain covariance, extended by zero on \(C\).

The closest spatial antecedents have different scopes. The plain [WSO (10)–(11)][WSO], equivalently FE11, already gives the finite-free-graph reflected escape inequality used below. WSO's later diameter collapse assumes a white covariance tangent. OL26 controls the far tail of Gaussian-weighted occupation intensity, not the probability that any part of the complete component escapes. The [Pro unit's NCL][NCL], §§2–4, already combines the same reflected source-plus-vacuum screen with the sliding infrared bound and a positive-source variance comparison, obtaining scale-uniform containment and exact free-box TV for its compactly supported **native parity record**. Its full accompanying document is expressly a proof self-review. That all-scale combination is credited here. Our present application keeps the complete two-current law and the full Gaussian envelope, then transfers its spatial tail to the actual squared plane coordinates. The bounded source intake records exactly what was read; no exhaustive novelty claim is made.

## 2. All-real Gaussian inputs, separated from SQ

For real \(R\ge1\), put
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad V_R=V(w_R).
 \tag{CT1}
\]
For the whole note \(Q_s=\{x\in\mathbb Z^3:|x|_\infty\le s\}\); real subscripts mean the corresponding rounded lattice cube.

The all-scale inputs are MMS averaging and the sliding infrared theorem:
\[
 G(z)\le C\frac{\chi_r}{r^3}\quad(r=|z|_\infty\ge r_0),\qquad
 \frac{\chi_n}{n^2}\le C\frac{\chi_m}{m^2}\quad(n\ge m\ge1),
 \quad \chi_n=\sum_{x\in Q_n}G(x).
 \tag{CT2}
\]
The second is [ADC v4 Theorem 5.6, (5.24)][ADC], at the fixed \(\beta_c\); its \(1/\beta_c\) is part of the model constant. It applies to \(d>2\), \(\beta\le\beta_c\), and all integer radii in this use. The first follows from the dimension-independent MMS comparison and is explicitly reconstructed in [peer 3.3.4's TP (1.6)][TP]. [QT4][QT] and the far branch of QT10 use precisely these inputs. We use CT2 itself to prove the following all-real assertion, not an extrapolation of QT's selected-scale theorem:
\[
 \boxed{\quad
 G(z)\le \frac{C\lambda_R}{R^2(1+|z|_\infty)}
 \quad\text{if }R\ge R_0,\ |z|_\infty\ge R .
 \quad}
 \tag{CT3}
\]
Indeed \(m=\lfloor R\rfloor\ge R/2\), \(\chi_m\le e^{3/2}\lambda_R\), and CT2 with \(n=|z|_\infty\) gives the claim, after taking \(R_0\ge\max(2,r_0)\). No lower power for \(\lambda_R\) enters.

We also need the existing all-real Gaussian comparisons from OL16–OL18:
\[
 W_R\asymp R^3,\qquad 0\le (G*w_R)(x)\le\lambda_R,\qquad
 cW_R\lambda_R\le V_R\le W_R\lambda_R .
 \tag{CT4}
\]
For completeness, their needed part has a short direct proof. A covariance sequence \(G\) has a positive spectral measure on the torus. The lattice Gaussian Fourier series is nonnegative, by its Gaussian periodization formula. Thus \(G*w_R\) is positive definite; its maximum in absolute value is its value \(\lambda_R\) at zero. Entrywise positivity gives the displayed lower sign and the upper bound for \(V_R\). For the reverse comparison,
\[
 \sum_yw_R(y)w_R(y-z)
 =e^{-|z|_2^2/(4R^2)}
   \sum_y e^{-|y-z/2|_2^2/R^2}
 \ge cR^3 w_R(z).
\]
The shifted Gaussian sum is at least \(cR^3\) uniformly in the shift for \(R\ge1\), by counting lattice points in a cube of radius proportional to \(R\). Summing against \(G(z)\ge0\), and using \(W_R\asymp R^3\), proves CT4. These arguments make no SQ choice and do not use \(\lambda_R\ge cR^{3/2}\).

Fix an envelope constant \(B\ge0\), and allow any deterministic source
\[
 0\le b_R(x)\le B\,w_R(x)/\sqrt{V_R}.
 \tag{CT5}
\]
In particular \(V(b_R)\le B^2\). It may tend to zero; no variance lower bound is assumed.

## 3. Complete-component escape, uniformly in a containing free graph

**Theorem CT.** There are model constants \(C,c>0\) such that for every real \(R\ge R_0\), every real \(M\ge4\), and every source CT5,
\[
 \boxed{\quad
 \sum_{C\not\subset Q_{MR}}W_{b_R}(C)a_C^2
 \le CB^2\bigl(M^{-1}+e^{-cM^2}\bigr)
 \le C B^2/M .
 \quad}
 \tag{CT6}
\]
The sums are over finite connected components. More strongly, CT6 holds with \(a_C\) replaced by \(a_{C,H}=Z_{H\setminus C}(0)/Z_H(0)\), with the source restricted to \(H\), and with \(C\subset H\), for every finite induced free subgraph \(H\) of the nearest-neighbor lattice that contains \(Q_{\lfloor MR\rfloor}\) and its external vertex boundary. All present edges have coupling \(\beta_c\). No holes inside that cube are allowed in this stronger statement.

**Proof.** Set \(n=\lfloor MR\rfloor\), \(m=\lfloor MR/2\rfloor\), and \(d=b_R\mathbf1_{Q_m}\). Since the current coefficients are entrywise nonnegative, \(W_{b_R}-W_d\ge0\). In the infinite law their total difference is exactly \(V(b_R)-V(d)\). In the finite law it is \(V_H(b_R\mathbf1_H)-V_H(d)\). Both are bounded by
\[
 \begin{split}
 2G(b_R-d,b_R)
 &\le \frac{2B^2\lambda_R}{V_R}
        \sum_{x\notin Q_m}w_R(x)\\
 &\le CB^2e^{-cM^2}.
 \end{split}
 \tag{CT7}
\]
The finite version follows first with \(G_H\), then from \(0\le G_H\le G\). The variance identity gives \(V(b)-V(d)=G(b-d,b+d)\le2G(b-d,b)\); no normalization by \(V(d)\) is introduced. Since \(MR\ge4\), \(m\ge MR/4\). Splitting a Gaussian exponential in half bounds the sum in CT7 by \(e^{-M^2/64}\sum_xe^{-|x|_2^2/(4R^2)}\le C W_R e^{-M^2/64}\), uniformly in real \(R\ge1\).

For the inner source \(d\), use the existing WSO11/FE11 reflected inequality:
\[
 \sum_{\substack{C\subset H\\C\not\subset Q_n}}W_d(C)a_{C,H}^2
 \le 2\sum_{\theta\in{\cal F}_n}G(d,\theta d),
 \qquad
 G(d,\theta d)=\sum_{x,y}d_xd_yG(x-\theta y).
 \tag{CT8}
\]
Here \({\cal F}_n\) consists of reflection in the six planes \(x_j=\pm(n+1)\). It is one finite-graph inequality for the same component law, not a union of unrelated reflection-centered current experiments. Its established proof uses the exterior partition-ratio monotonicity and a common torus before the critical-state passage. Coincident physical marks are included.

For every \(x,y\in Q_m\) and every one of these reflections,
\[
 |x-\theta y|_\infty\ge2(n+1)-2m\ge MR .
\]
Apply CT3 and \(\sum_xd_x\le B W_R/\sqrt{V_R}\). Each term in CT8 is at most
\[
 \frac{C\lambda_R}{M R^3}\frac{B^2W_R^2}{V_R}
 \le CB^2/M
\]
by CT4. Adding CT7 proves the uniform finite-graph assertion. At each fixed \(R,M,b_R\), the complete-record TV supplied by ID10 passes the same unnormalized escape mass to the infinite law. Alternatively its countable component atoms converge and their total masses converge. This proves CT6. The uniform inequality is already proved before taking that fixed-\(R\) limit; no exchange of a source scale and an outer threshold is needed.

For the canonical source, multiplication of every coefficient by a constant does not change \({\cal Q}_b\), and \(V(w_R/\sqrt{V_R})=1\). Hence
\[
 {\cal Q}_{w_R}(C\not\subset Q_{MR})\le C/M .
 \tag{CT9}
\]
For a general nonzero CT5 source the probability bound is instead \(CB^2/[M V(b_R)]\). A uniform probability conclusion requires a uniform positive lower bound for \(V(b_R)\). CT6 is the unnormalized theorem even for arbitrarily small envelope targets.

## 4. The actual whole-plane squared coordinates

Fix \(P=\{x_1=0\}\), \(D=\{x_1>0\}\), and \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\). Now impose \(b_R=0\) off \(D\), in addition to CT5. The canonical example is \(b_R=w_R\mathbf1_D/\sqrt{V_R}\); more generally any deterministic positive source in the halfspace satisfying this envelope is allowed. Define only for \(C\subset D\)
\[
 r_C^P=E_\mu[L_C\mid\sigma_P],\qquad
 s_C^D=\lim_{H_D\uparrow D}\frac{Z_{H_D\setminus C}(0)}{Z_{H_D}(0)}.
\]
The second is a finite local interaction-removal expectation in the free halfspace spin state. It is not an assumed infinite partition quotient or a new halfspace current law.

Use the fixed-\(C\) whole-plane limit established in the [explicit new IHR reconstruction][IHR], together with the finite [RS coefficient comparison][RS]:
\[
 E_\mu(r_C^P)^2=a_{C\cup\theta C},\qquad
 E_\mu(r_C^P)^2\le s_C^D a_C .
 \tag{CT10}
\]
For clarity, the first equality uses the actual conditional product of the two halfspaces and the original plane spin marginal. The second passes the finite reflection inequality \(E(r_{C,H}^{P_H})^2\le s_{C,H}^D a_{C,H}\). That passage is exactly the fixed-\(C\) plane-law step proved in IHR; it does not replace the plane law by free, independent, or Gaussian boundary spins.

For every fixed \(R\), finite halfbox current expansion, pointwise convergence of the local ratios, and Fatou give
\[
 \sum_{C\subset D}W_{b_R}(C)(s_C^D)^2
 \le V_D^{\,f}(b_R)\le V(b_R)\le B^2 .
\]
Equality in the first relation is unnecessary. In particular the argument does not assume nonpercolation for an independently introduced infinite halfspace current model. For a summable source, restrict it unchanged to the finite halfboxes; at each fixed \(C\) its coefficient is eventually exact, and the spin variances converge by absolute source summability.

Cauchy–Schwarz applied to CT10 on the indicated tail, then CT6, proves
\[
 \boxed{\quad
 \sum_{\substack{C\subset D\\C\not\subset Q_{MR}}}
   W_{b_R}(C)E_\mu(r_C^P)^2
 =\sum_{\substack{C\subset D\\C\not\subset Q_{MR}}}
   W_{b_R}(C)a_{C\cup\theta C}
 \le C B^2 M^{-1/2}.
 \quad}
 \tag{CT11}
\]
Indeed the two factors are the square roots of the ordinary component escape mass and of \(\sum_CW_{b_R}(C)(s_C^D)^2\). Every coefficient is nonnegative; no positive-semidefinite assertion about \(W(C)\) is used.

Let \(v_R=(\sqrt{W_{b_R}(C)}\,r_C^P)_{C\subset D}\), with coordinates indexed by finite connected sets, and let \(v_R^{\rm out}(M)\) keep only \(C\not\subset Q_{MR}\). The IHR construction identifies these as the component coordinates of its actual whole-plane Hilbert vector. Their squared-norm and norm tails have different exponents:
\[
 E_\mu\|v_R^{\rm out}(M)\|_{\ell^2}^2\le C B^2M^{-1/2},
 \qquad
 \|v_R^{\rm out}(M)\|_{L^2(\mu;\ell^2)}\le C B M^{-1/4}.
 \tag{CT12}
\]
This is a uniform spatial localization of those coordinates, not samplewise localization or compactness of their entire microscopically indexed Hilbert laws.

## 5. Direct use of the existing law for NW's deletion covariance

This section records an application of ID's bounded-descendant passage; it introduces no new current construction. Fix \(b\ge0\), \(b\in\ell^1\), \(V=V(b)>0\), and \(q\ge0\), \(q\in\ell^1\), independently of the outer graph. Under the already defined \({\cal Q}_b\), put
\[
 B_C(i,j)=G(i,j)-G_{\mathbb Z^3\setminus C}(i,j),\quad
 \Gamma_C(q)=\sum_{i,j}q_iq_jB_C(i,j)^2,\quad
 F_i=G(b,\delta_i),\quad
 \delta_b=-\kappa_4(X_b)/(2V^2).
\]
Complement covariances are zero on deleted coordinates. GKS gives \(0\le B_C(i,j)\le G(i,j)\le1\), but no matrix positive-semidefinite order is claimed. In particular \(0\le\Gamma_C(q)\le\|q\|_1^2\).

Let \(G_H\) and \(G_{H\setminus C}\) be extended by zero outside their finite domains. At every fixed finite \(C\), each entry converges, and summability of \(q\) implies \(\Gamma_{C,H}(q)\to\Gamma_C(q)\). One explicit tail bound after restricting both observer indices to a finite \(J\) is \(2\|q\|_1\sum_{i\notin J}q_i\), uniform in \(C,H\). Complete-record TV and this common bounded majorant then give
\[
 \lim_{H\uparrow\mathbb Z^3}E_{{\cal Q}_{b|H,H}}\Gamma_{C,H}(q)
 =E_{{\cal Q}_b}\Gamma_C(q).
 \tag{CT13}
\]
As in ID9, the proof first restricts the limiting countable component distribution to a finite family, then uses pointwise descendant convergence; it assumes no common outer threshold over all random \(C\).

The finite identities [NW18–NW21][NW] therefore hold in this same actual infinite law, with all physical repeated labels:
\[
 \begin{split}
 E_{\cal Q}B_C(i,j)
   &=-\kappa_4(X_b,X_b,\sigma_i,\sigma_j)/(2V),\\
 E_{\cal Q}[V-V_{\mathbb Z^3\setminus C}(b)]&=\delta_bV,\\
 {\cal Q}_b(i,j\in C)+E_{\cal Q}B_C(i,j)^2
   &=2F_iG(i,j)F_j/V,\\
 E_{\cal Q}\!\left[q(C)^2+\Gamma_C(q)\right]
   &=2V^{-1}\sum_{i,j}q_iq_jF_iG(i,j)F_j .
 \end{split}
 \tag{CT14}
\]
For fixed \(i,j\), TV passes the indicators, bounded-descendant convergence passes \(B_C\) and its square, and summable-spin moment convergence passes the cumulants. The source- and observer-contracted statements follow by their fixed-\(\ell^1\) bounds. At \(i=j\), \(B_C(i,i)=\mathbf1_{\{i\in C\}}\); thus the factor two gives \({\cal Q}_b(i\in C)=F_i^2/V\), with no lost diagonal.

For \(b=w_R\), \(q=w_R/\lambda_R\), the source law is unchanged by source normalization. At the original SQ radii only, NW28 and CT13 identify its actual value as
\[
 E_{{\cal Q}_{w_R}}\Gamma_C(w_R/\lambda_R)
 \le C\min\!\left\{\sqrt{\delta_R},
                 \frac{R^2}{\lambda_R}\delta_R^{2/3}\right\}.
 \tag{CT15}
\]
This retains NW's finite proof and its SQ input; the new use is the literal infinite-law interpretation. The rate here is the original bulk \(w_R/\lambda_R\), not a plane calibration.

## 6. Scope, review roles, and the remaining problem

CT6 and CT11–CT12 use CT2 and CT4 at all real \(R\ge R_0\), \(M\ge4\). They require neither a lower susceptibility power nor \(\delta_R\to0\). CT15 has its separately stated SQ restriction. At each width, original sources, observer rates and free induced complements remain unchanged; the outer-volume limit is taken at that fixed width.

The mean squared plane tail in CT11 involves only \(C\subset D\), hence components avoiding \(P\). Components hitting the plane are not coordinates of \(v_R\). For a finite or random pin record \(B_0\), this theorem does not replace \(E[(E[L_C\mid\sigma_{B_0}])^2]\) by \(a_C^2\), or assert a matching tail for arbitrary pinned likelihoods. Such factors can carry additional conditional cost.

Spatial containment leaves potentially many microscopic configurations and Hilbert coordinates inside a fixed macroscopic cube. Nothing here gives their uniform approximation by a sparse pin/Gaussian record, bounds the corresponding likelihood growth, or makes the fixed-\(R\) IHR terminal convergence uniform as \(R\to\infty\). No native-first-current conclusion, Binder lower amplitude, Gaussian Schur/Markov theorem, fixed-power full scaling law, or conformal covariance follows.

The proof is analytic; no numerical search or checker is needed. The author and root have contributed to this continuation, so neither is its independent reviewer. A later review of this new application must remain distinct from IHR's own completed nonauthor review and from any reviewer's earlier authorship of the old IH precursor. Exact sources, actual reading scopes, and publication status are bound in the accompanying intake and ledger.

[FE]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[OL]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/occupied-branch-local-mass.md
[WSO]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit/work/white-source-occupation.md
[NCL]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md
[TP]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[RS]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md
[ADC]: https://arxiv.org/html/1912.07973v4#S5.SS3
[IHR]: https://github.com/TheorySwampland/ising-model/blob/40103922a67f8efc16cd962fcb676396711ec181/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md
