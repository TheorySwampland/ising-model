# Independent finite response exploration: KS scope, source separation, and a bridge obstruction

Unit: Ising 3.3.10. Author of this exploration: /root/batch45_review_recovery.
Date: 2026-10-13 UTC. This is new mathematical formation after the completed B47/B48 reviews, not an additional review vote for either frozen batch. No frozen file has been changed.

## 1. Outcome and scope

The main new formation in this checkpoint is a finite FK cluster-mass identity with its covariance remainder, and a positive lower bound in terms of source masses in two distinct FK clusters, given in Sections 5–7. The argument is elementary finite Ising tilting and finite FK cluster coloring. It requires neither translation invariance nor a bubble bound. It recovers a bridge sanity check and identifies a quantitative event which a subsequent BFS argument would have to pay.

The inspected KS and Björnberg statements do not by themselves supply an adopted arbitrary graph weighted version of KS (4.8). The explicitly symmetric candidate contraction in Section 3 remains conditional on an unproved pointwise extension, including its orientation and coefficient conventions. The finite FK argument is independent of that extension.

No uniform lower bound for the requisite cluster source masses or separation probabilities under the actual BFS histories is proved here. No critical three dimensional response budget, linear capacity theorem, non-Gaussian scaling limit, uniqueness, or conformal invariance is established. The original research goal remains OPEN.

## 2. Primary source scope

Kamijima–Sakai, arXiv:2501.06592v2, https://arxiv.org/pdf/2501.06592, was successfully returned with a v2 header. The version-specific PDF URL failed and the HTML result was too large; these failures are not readings. The PDF working reference is turn319view0. Relevant later references are turn322view0, turn325view3 (4.8), turn325view1/2 and turn326view3 (4.15–4.19), and turn322view3 (Assumption 1.1). I personally read the stated assumptions, Proposition 2.3/Lemma 2.4, the bubble definition (2.2), the translation reductions around (4.4)/(4.10)/(4.11), and the local cluster/pivotal discussion (4.15)–(4.19). I do not claim a whole-paper reading. The displayed source explicitly assumes the torus and translation-invariant interactions; it explicitly uses translation invariance in the scalar susceptibility reductions. Its critical bubble is a limiting quantity, not an automatic finite bound on an arbitrary updated graph.

Björnberg, arXiv:1205.3385v2, https://arxiv.org/pdf/1205.3385, reference turn328view0, also fixes a torus globally. I personally read its displayed lines 0–523 and the local proof ranges 2909–3323, together with the displayed fragments on random parity and (75)/(76). References turn330view0/1 contain (64)–(67); turn329view0 and turn330view3 contain (68); turn329view1 contains (75)/(76). The local first-hit backbone construction is relevant, but this reading does not substitute for reconstructing its finite nonuniform generalization or resolving the edge-incidence convention.

Grimmett, arXiv:0901.1625v2, https://arxiv.org/pdf/0901.1625, reference turn337view0, was personally read in the full displayed range 0–505 at 03:48:32 UTC. Section 2 treats a finite graph with nonuniform nonnegative couplings, defines its random cluster measure and independent cluster coloring, and invokes the FK FKG property. The Ising convention here corresponds to Potts coupling 2κ. Only those finite representation/FKG interfaces are used; none of that paper's main new correlation theorems is needed.

The KS relevant reads occurred from 03:38:23 through 03:43:30 UTC and Björnberg relevant reads from 03:44:22 through 03:44:36 UTC. Exact displayed partial ranges and tool results are retained in this agent's stores. Screenshot requests yielded text placeholders rather than actual images, so no visual PDF reading is claimed.

## 3. Conditional KS contraction: the outside term is a matrix of responses

Let H=(V,E) be finite, with zero external field and dimensionless couplings κ_e≥0:
\[
 \mu_H(\sigma)=Z_H^{-1}\exp\{\sum_{\{u,v\}\in E}\kappa_{uv}\sigma_u\sigma_v\}.
\]
Let z_x≥0, U=\sum_xz_x\sigma_x, G(x,y)=\langle\sigma_x\sigma_y\rangle_H, F_x=\sum_yG(x,y)z_y, and
\[
 D_{uv}=\operatorname{Cov}_H(U^2,\sigma_u\sigma_v)
       =\partial_{\kappa_{uv}}\langle U^2\rangle_H .
\]
All sources are weights in an observable, not external magnetic fields. They are held fixed when differentiating an edge coupling; no derivative of an adapted source profile is silently included.

For nonnegative edge weights θ, define
\[
 T_\theta=\sum_{\{a,b\}}\theta_{ab}D_{ab},\quad
 Q_\theta=\sum_{\{a,b\}}\theta_{ab}F_aF_b,\quad
 M_\theta(x)=\sum_{\{a,b\}}\theta_{ab}G(x,a)G(x,b).
\]
The exact four-cumulant identity starts with 2Q_\theta. The two source-endpoint terms of the proposed pointwise lower inequality contract to
\[
 E_{\rm src}=2\sum_xz_xF_xM_\theta(x).
\]

IF one establishes the finite pointwise inequality with a full directed-incidence feedback sum, equivalently an undirected sum with both endpoint factors, its exact contraction is
\[
 T_\theta+\sum_{\{u,v\}\in E}\kappa_{uv}
 [M_\theta(u)+M_\theta(v)]D_{uv}
 \ge 2Q_\theta-E_{\rm src}. \tag{C1}
\]
C1 is conditional here; it is not being adopted as a proved finite graph consequence of the inspected papers.

Writing A={e:θ_e>0}, the precise outside-frontier feedback in C1 is
\[
 E_{\rm out}=\sum_{\{u,v\}\notin A}\kappa_{uv}
 [M_\theta(u)+M_\theta(v)]D_{uv}. \tag{C2}
\]
If A is nonempty, set
\[
 b_A=\max_{\{u,v\}\in A}
 \frac{\kappa_{uv}[M_\theta(u)+M_\theta(v)]}{\theta_{uv}}.
\]
Only the inside term can be bounded by b_AT_\theta, yielding conditionally
\[
 (1+b_A)T_\theta\ge 2Q_\theta-E_{\rm src}-E_{\rm out}.
\]
The nonnegative outside term cannot be discarded to strengthen this lower bound. Zero-weight edges stay outside; there is no division by zero. The same contraction for another proven incidence kernel must retain exactly that kernel and its constants.

A finite row bubble estimate, if desired, is purely
\[
 M_\theta(x)\le\frac12\sum_{\{a,b\}}\theta_{ab}[G(x,a)^2+G(x,b)^2]
 \le\frac{d_{\theta,\max}}2\sum_yG(x,y)^2,
\]
where d_{\theta,\max}=\max_y\sum_{e\ni y}\theta_e. This does not make 2Q_\theta a translation-invariant susceptibility square, and does not bound a critical three dimensional bubble uniformly.

## 4. Independently computed induced-star diagnostic and the endpoint convention

Take the induced three-leaf star with center o and leaves a,b,v, all couplings κ>0. Put t=tanhκ, U=σ_a+σ_b, and θ_{ov}=1, all other θ=0. The tree bond variables σ_oσ_a, σ_oσ_b, σ_oσ_v are independent, with mean t. Therefore
\[
 D_{ov}=0,\qquad D_{oa}=D_{ob}=2t(1-t^2).
\]
The source potentials and kernel are
\[
 F_o=2t,\ F_v=2t^2,\ F_a=F_b=1+t^2,\quad
 M(o)=M(v)=t,\ M(a)=M(b)=t^3.
\]
Consequently
\[
 2Q_\theta=8t^3,\quad E_{\rm src}=4t^3(1+t^2),\quad
 2Q_\theta-E_{\rm src}=4t^3(1-t^2)>0. \tag{S}
\]
The symmetric outside term in C2 is
\[
 E_{\rm out}=4\kappa t^2(1+t^2)(1-t^2).
\]
It is large enough to offset S since \(\operatorname{arctanh}t\ge t\ge t/(1+t^2)\).

An extension using an arbitrary single chosen terminal endpoint per undirected edge fails on this graph. If the terminal endpoints of oa and ob are the leaves, its outside term would be \(4\kappa t^4(1-t^2)\), and the claimed inequality with D_{ov}=0 would require \(1\le\kappa t\), false at small κ. This refutes that particular arbitrary-graph interpretation. It is not a claim that the torus theorem in the paper has been disproved: its local notation, hidden incidence convention, and hypothesis scope must be resolved separately.

This is an independently computed diagnostic, not a novelty claim for star response or the existing star-elimination theorems. The example has finite size and a finite bubble. It does not rely on critical bubble divergence. Its zero response comes from both source weights lying on the same side of the frontier bridge.

## 5. Rigorous finite FK identity for every pair

This section is proved independently of C1.

Let φ_H be the free q=2 random cluster measure on H with p_e=1-exp(-2κ_e), including isolated vertices as clusters. Conditional on the bond configuration, assign independent uniform signs η_C to its clusters. This gives the zero-field Ising law. Define
\[
 Z_C=\sum_{x\in C}z_x,\qquad
 S=\sum_C Z_C^2,\qquad I_{uv}=\mathbf1_{\{u\leftrightarrow v\}}.
\]
For distinct vertices u,v,
\[
 \boxed{\ D_H(u,v)
 =2\phi_H[Z_{C_u}Z_{C_v}(1-I_{uv})]
  +\operatorname{Cov}_{\phi_H}(S,I_{uv}).\ } \tag{F1}
\]
The pair need not be an actual edge for F1. This arbitrary-pair version is directly suitable for a pre-existing neighbor-pair budget, before introducing any artificial edge.

Proof. Conditional on the clusters, \(U=\sum_CZ_C\eta_C\), so \(\mathbb E[U^2\mid\omega]=S\), and \(\mathbb E[\sigma_u\sigma_v\mid\omega]=I_{uv}\). If u,v are connected, their spin product equals 1 and the conditional expectation of U² times their product is S. If they are disconnected, all terms in the sign expansion vanish except the two ordered cross terms involving their respective clusters, giving \(2Z_{C_u}Z_{C_v}\). Taking expectations and subtracting \(\phi_H(S)\phi_H(I_{uv})\) proves F1.

Both S and I are increasing in the edge configuration: merging two clusters of masses A,B changes S by 2AB≥0. The finite FK measure has the FKG property for q=2, including nonuniform edge parameters. Thus
\[
 D_H(u,v)\ge2\phi_H[Z_{C_u}Z_{C_v}\mathbf1_{\{u\not\leftrightarrow v\}}]\ge0. \tag{F2}
\]
Zero parameters follow by continuity or removal. The finite FK lattice condition follows from supermodularity of the component count and the product edge weights, so no spatial symmetry is involved. For signed source weights the exact F1 still holds, but this monotonicity argument and the positive lower bound are not asserted.

## 6. Exact edge deletion and the bridge formula

For e={u,v} in H, let H⁻ delete e while retaining all vertices and other couplings. Write t=tanhκ_e, \(g^-=\langle\sigma_u\sigma_v\rangle_{H^-}\), and
\[
 a_e=\frac{1-t^2}{(1+t g^-)^2}.
\]
For any observable X, the elementary edge tilt gives
\[
 \langle X\rangle_H=\frac{\langle X(1+tL)\rangle_{H^-}}{1+t g^-},
 \qquad L=\sigma_u\sigma_v,\quad L^2=1.
\]
Writing m=\langle X\rangle_{H^-}, n=\langle XL\rangle_{H^-}, direct subtraction yields
\[
 \operatorname{Cov}_H(X,L)=a_e(n-mg^-).
\]
Apply this with X=U² and then F1 on H⁻:
\[
 \boxed{\ D_H(e)=a_e\{2\phi_{H^-}[Z_{C_u}Z_{C_v}\mathbf1_{\{u\not\leftrightarrow v\}}]
 +\operatorname{Cov}_{\phi_{H^-}}(S,I_{uv})\}. \tag{F3}
\]
In particular its first term is a rigorous positive lower bound.

If e is a bridge, H⁻ has different components H_u,H_v containing the endpoints; other components do not affect the formula. Put
\[
 A_e=\sum_{x\in H_u}z_xG_{H_u}(x,u),\qquad
 B_e=\sum_{y\in H_v}z_yG_{H_v}(y,v).
\]
Now g⁻=0, I=0 identically, and the two FK components are independent. Moreover \(\phi_{H_u}Z_{C_u}=A_e\), by the two-point coloring identity, and similarly for B_e. Hence
\[
 \boxed{\ D_H(e)=2(1-t^2)A_eB_e.\ } \tag{F4}
\]
This works for any bridge, even when its two sides contain cycles. On a tree it applies to every edge. For the star frontier above B_e=0, proving the zero response again. Its source potentials satisfy \(F_u=A_e+tB_e,\ F_v=tA_e+B_e\): their product includes same-side source terms and cannot alone guarantee a positive edge response.



Degeneracies are explicit. For u=v, \(I=1\), \(L=1\), the first term and the covariance remainder vanish, and F1 returns D=0; edge deletion is only stated for genuine distinct endpoints. If all z vanish, all terms vanish. A single nonzero source makes U² and S constant and the separated cluster mass product identically zero. Disconnected H is allowed without modification; when u,v lie in different graph components, I=0 and independence gives \(D_H(u,v)=2F_uF_v\), which is the derivative upon adding a zero-strength edge between those components, not the existing two-point correlation. Parameters κ_e=0 give t=0, a_e=1 and H and H⁻ the same Ising law. As a one-edge check, H={u,v}, source weights a,b and coupling κ give \(U²=a²+b²+2ab\sigma_u\sigma_v\) and \(D=2ab(1-\tanh²κ)\), exactly F3/F4.

## 7. A quantitative finite event lower bound, and its unpaid BFS input

Since \(0\le g^-\le1\),
\[
 a_e\ge\frac{1-t}{1+t}=\exp(-2\kappa_e).
\]
For any m,n≥0, define under the fresh FK law on H⁻
\[
 {\cal E}_e(m,n)=\{u\not\leftrightarrow v,\ Z_{C_u}\ge m,\ Z_{C_v}\ge n\}.
\]
Then
\[
 D_H(e)\ge 2e^{-2\kappa_e}mn\,
 \phi_{H^-}({\cal E}_e(m,n)). \tag{F5}
\]
Thus for nonnegative θ and κ_e≤κ_*,
\[
 \sum_e\theta_eD_H(e)\ge
 2e^{-2\kappa_*}\sum_e\theta_e m_en_e\,
 \phi_{H\setminus e}({\cal E}_e(m_e,n_e)). \tag{F6}
\]
All objects in F5/F6 are finite, on the actual graph supplied to the formula. These bounds require no lower estimate for the nonnegative covariance remainder in F3.

For an adapted exploration, F6 may be applied pointwise to each finite zero-field graph and nonnegative source profile specified by a frozen history. This statement alone does NOT identify the spin/FK conditional law given that history with a fresh free law on that graph. That identification, if needed by an application, is a separate interface. Nonnegative expectations and sums can subsequently be taken once the application actually supplies the stated graph-response objects.

The missing macroscopic input is a lower bound on the weighted sum of the quantities \(m_en_e\phi_{H\setminus e}({\cal E}_e(m_e,n_e))\) at enough actual visited frontier edges. A mere count of visited edges, connectedness, positive finite energy, a row bubble estimate, or a capacity statement with no source-separation information does not supply it. The star gives exact failure for arbitrary profiles. The event includes a decreasing disconnection condition, so one cannot multiply marginal cluster-mass probabilities using FKG.

### Direct use in an already proved pair budget

For any distinct pair in the base graph, F2 immediately gives
\[
 D_H(u,v)\ge2mn\,\phi_H(u\not\leftrightarrow v,\ Z_{C_u}\ge m,\ Z_{C_v}\ge n).
\]
There is no edge deletion factor for this direct arbitrary-pair statement. Therefore, if an existing, separately proved application has \(B_i\ge c_i\sum_{u<v}\theta_{i,uv}D_{H_i}(u,v)\) with nonnegative coefficients, substituting F2 supplies a sufficient FK source-separation mass condition for that budget. The exact constants and hypotheses of the existing pair inequality must be retained. This is a sufficient condition, not an equivalence: the covariance remainder in F1 was discarded in the lower bound. Neither a lower bound for this probability nor a source-mass estimate has been proved for the actual histories here.

## 8. Existing random-current source-separation interface, restated

For comparison with the FK formula, recall the finite current interface. Parent explicitly reported that the complete double-current nonconnection formula and specified-cut bounds already occur in B45 CP12–19, blob 813bc2bc01f81d0f918aff7f2daa3c754baba903, with a thermal version in B46. This checkpoint does not claim these as new, and does not claim a fresh full reading of those batch artifacts. In notation using the usual current weights \(w(n)=\prod_e\kappa_e^{n_e}/n_e!\) and \(\mathcal Z_A=\sum_{\partial n=A}w(n)\), with source sets interpreted by symmetric difference. Let \(\mathbb P_H^{xu,yv}\) denote two independent currents with sources x△u and y△v. Then
\[
 D_H(u,v)=2\sum_{x,y}z_xz_yG_H(x,u)G_H(y,v)
 \mathbb P_H^{xu,yv}(u\not\leftrightarrow v). \tag{R1}
\]
Connectivity is in the union of the two current supports. A summand whose current source partition function vanishes is defined as zero via its unnormalized current sum.

Proof. Finite switching first gives
\[
 \operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_u\sigma_v)
 =\mathcal Z_\emptyset^{-2}
 \sum_{\partial n_1=x\triangle y\triangle u\triangle v,\ \partial n_2=\emptyset}
 w(n_1)w(n_2)\mathbf1_{\{u\not\leftrightarrow v\}}.
\]
On the displayed event, source parity forces the two disjoint channels: x pairs with u and y with v, or x pairs with v and y with u. Switching the respective connected pair gives
\[
 G(x,u)G(y,v)\mathbb P^{xu,yv}(u\not\leftrightarrow v)
 +G(x,v)G(y,u)\mathbb P^{xv,yu}(u\not\leftrightarrow v).
\]
After multiplying by z_xz_y and summing, interchange x,y in the second channel to obtain R1. Coincident labels use symmetric difference; forbidden channels then have zero weight, with no double counting. In particular x=y forces connection of u,v in the two-current union and contributes zero.

When F_uF_v>0, independently sample source labels with laws \(z_xG(x,u)/F_u\) and \(z_yG(y,v)/F_v\), then sample those two sourced currents. Calling the resulting disconnection probability p_z(u,v), R1 reads exactly
\[
 D_H(u,v)=2F_uF_v\,p_z(u,v). \tag{R2}
\]
When either F vanishes, use R1. R2 isolates the precise source-biased separation factor; it does not lower-bound it. It is not the same event or law as an unsourced FK disconnection event or a random-interlacement avoidance event.

The finite switching interface is the same standard finite current identity already used in the research stream. The displayed algebra here is reconstructed independently; no new full rereading of an earlier current-source paper is claimed by this section. A formal candidate relying on R1 should attach its own exact switching source scope if the existing approved scope is not sufficient.

## 9. Delivery boundary

This note is a formation checkpoint, not a frozen candidate or adopted research batch. Its FK assertions F1–F6 and their source-geometry application are offered for subsequent independent examination. The bridge/star and current sections are sanity checks or restatements, not new-batch novelty claims. C1–C2 are explicitly conditional diagnostics. No parent or author reception is prefilled. No B47/B48 mathematical status is changed. The unresolved macro source-separation estimate is retained explicitly.
