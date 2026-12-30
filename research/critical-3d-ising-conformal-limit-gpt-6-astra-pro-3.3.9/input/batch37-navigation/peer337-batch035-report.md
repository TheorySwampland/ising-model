# Batch 035 — Finite rung compensation in the original q-source law

Unit **Ising 3.3.7**. Scientific report, **2026-10-12 UTC**. Mathematical contributors: **/root and /root/peer032**. The sole new complete noncontributor reviewer is **/root/audit033**. The complete frozen FRC035 manuscript received **PASS, with no mathematical revision request**, and both contributors have actually received and accepted the complete review. This report records that completed mathematical object; it does not assert publication of batch 035. The original non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. Result and its relation to the original gap

The new object is [finite-rung-compensation.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/finite-rung-compensation.md), all nine sections and FRC1–35. It bounds the **actual finite-rung compensation** left by conditioning a complete active q component in the original folded physical law. It then combines that upper bound with the existing GR42 geometric deletion certificate, under the unchanged original q-source component prior.

For every fixed nonnegative nonzero summable upper source \(w\) and plane source \(\ell\), the result is
\[
0\le c_{T_\ell^2}(C)\le\mathcal U_C(\ell)\le\|\ell\|_1^2,\qquad
0\le\mathcal P_C^{\rm del}(\ell)\le d_{T_\ell^2}(C),
\]
and
\[
\boxed{\quad
\frac{B_{T_\ell^2}}{2z_wz_\ell}
=\frac{\mathbb E_{\pi_w}[d_{T_\ell^2}-c_{T_\ell^2}]}{z_\ell}
\ge
\max\!\left\{0,\,
\frac{\mathbb E_{\pi_w}[\mathcal P_C^{\rm del}(\ell)-\mathcal U_C(\ell)]}
     {z_\ell}\right\}.
\quad}
\]
Every quantity is defined below. In particular, the maximum is taken **after the entire actual component average**. The manuscript does not show that the signed certificate on the right is positive.

The comparison uses original physical nearest-neighbor coefficients \(\beta_c\), individually weighted finite reflection edges, actual free FK laws and the complete original marked-component prior. Its method is credited to CWC37 for maximum-density conditioning and same-component connection preservation, and to GR42 for the geometric deletion lower certificate. The new application is their fully normalized combination for the physical FCS exterior. No H2, Gaussian premise or quantitative critical decay rate is required for this fixed-source statement.

## 2. Actual fold, source prior and physical exterior

Let \(\mu\) be the original zero-field critical free Ising state on \(\mathbb Z^3\). Set
\[
H=\{x_1>0\},\quad P=\{x_1=0\},\quad
\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\quad
q_x=\frac{\sigma_x-\sigma_{\theta x}}2 .
\]
The symbol \(q_x\) denotes a folded physical spin; the FK cluster weight throughout is 2. Write
\[
Q_w=\sum_{x\in H}w_xq_x,\quad z_w=\mu Q_w^2,\qquad
T_\ell=\sum_{i\in P}\ell_i\sigma_i,\quad z_\ell=\mu T_\ell^2,\quad
W_C=\sum_{x\in C}w_x,\quad L=\|\ell\|_1.
\]
Both normalizers are strictly positive. The plane diagonal and GKS give \(z_\ell\ge\sum_i\ell_i^2\); finite-energy q activity and the nonnegative q two-point kernel give \(z_w>0\).

Under the actual FSC folded membership/sector-FK law \(\mathbb B\), let \(E_C\) mean that \(C\subset H\) is a **complete active q FK component**. FSC provides complete finite q components almost surely. The exact source law is
\[
d\widehat{\mathbb B}_w(\omega,x,y)
=\frac{w_xw_y}{z_w}
 \mathbf1_{\{x,y\ {\rm q\ active},\ x\leftrightarrow y\ {\rm in\ q}\}}\,
 \mathbb B(d\omega),\qquad
\pi_w(C)=\frac{W_C^2\mathbb B(E_C)}{z_w}.
\]
Fair q signs, after they have been integrated out at fixed geometry, give
\[
z_w=\mathbb E_{\mathbb B}\sum_C W_C^2,\qquad \sum_C\pi_w(C)=1.
\]
All ordered pairs remain, including repeated marks; a repeated mark still requires activity. This does not say that the q-sign conditional law stays fair under the full \(Q_w^2\)-tilted spin measure.

For a fixed finite \(C\), remove \(C\cup\theta C\) from the **physical** lattice and let \(H_C\) be its induced nearest-neighbor graph. Its retained edges all have exponent coefficient \(\beta_c\); its canonical free spin law is \(\nu_C^0\). The actual finite reflected edges are
\[
K_C^{\rm r}=\{e_y=(y,\theta y):y\in H\setminus C,\ h_y>0\},\qquad
h_y=\beta_c\,\#\{x\in C:x\sim y\}.
\]
The conditioned physical exterior identified by FCS is
\[
\nu_C^h(d\sigma)=
\frac{\exp(\sum_yh_y\sigma_y\sigma_{\theta y})}
{\nu_C^0\exp(\sum_yh_y\sigma_y\sigma_{\theta y})}\,\nu_C^0(d\sigma)
=\operatorname{Law}_{\mathbb B}(\sigma|_{H_C}\mid E_C).
\]
The hidden folded sectors contain doubled coefficients \(2\beta_c\), but this displayed exterior comparison has retained physical coefficient \(\beta_c\). Its added reflection edges may be long and nonuniform. No homogeneous model at \(2\beta_c\) is used. The plane survives and is connected, so every source vertex belongs to one deterministic \(H_C\) component; other components and finite cavities remain possible.

The two physical effects are
\[
d_{T_\ell^2}(C)=\mu(T_\ell^2)-\nu_C^0(T_\ell^2),\qquad
c_{T_\ell^2}(C)=\nu_C^h(T_\ell^2)-\nu_C^0(T_\ell^2).
\]
They are separately nonnegative by ferromagnetic comparison. Their difference is the complete source response conditioned on \(C\); neither term may be omitted.

## 3. Finite partition factors and the actual FK insertion density

The event probability and the global source normalizer are separate. In a symmetric finite free box \(\Lambda\), put \(\Lambda_C=\Lambda\setminus(C\cup\theta C)\), \(H_C^{\rm bd}=\sum_yh_y\), and
\[
a_C=2e^{2\beta_c|E_H(C)|}
\,\mathbf P_{1-e^{-4\beta_c}}^{E_H(C)}(C\ {\rm internally\ connected}).
\]
Here \(E_H(C)\) is the set of internal upper nearest-neighbor edges of \(C\); for a singleton the displayed Bernoulli probability is 1. FCS gives
\[
\mathbb B_\Lambda(E_C)=a_Ce^{-H_C^{\rm bd}}\frac{Z_{\Lambda_C}^{h}}{Z_\Lambda}.
\]
A crossing q-active neighbor contributes \(e^{-2\beta_c}\), including the required bond closure, whereas an agreement neighbor contributes 1. Multiplying these factors gives \(e^{-H_C^{\rm bd}}e^{\sum_yh_y\sigma_y\sigma_{\theta y}}\). Contributions from a plane neighbor cancel; there is no extra plane field or plane rung.

The relevant finite FK identity works on any finite baseline graph with positive edge coefficients \(J_e\), plus a finite labeled list \(K\) of positive added coefficients \(h_e\). Define
\[
t_e=\tanh h_e,\quad t_B=\prod_{e\in B}t_e,\quad
I_A(\omega)=\mathbf1_{\{\text{each baseline open cluster has even }A\text{-parity}\}},
\]
\[
\mathcal D_K=\sum_{B\subseteq K}t_B I_{\partial B},\qquad
\mathcal Z_K=\phi_0\mathcal D_K .
\]
Here \(\phi_0\) is the true free baseline FK law. Repeated endpoint labels are reduced modulo two, and parallel edge labels are allowed.

Expanding each interaction and averaging the actual Edwards–Sokal cluster signs proves
\[
\frac{d\psi_h}{d\phi_0}=\frac{\mathcal D_K}{\mathcal Z_K},\qquad
\nu_0 e^{\sum_{e\in K}h_e\sigma_{e^-}\sigma_{e^+}}
=\Big(\prod_{e\in K}\cosh h_e\Big)\mathcal Z_K.
\]
The measure \(\psi_h\) is the baseline-edge marginal of the **actual full FK law** on the graph with the added edges. Appending the eligible added-edge coins verifies this identification; association is not inferred from an arbitrary increasing density.

Consequently the exact finite physical component probability is
\[
\mathbb B_\Lambda(E_C)=
\frac{a_Ce^{-H_C^{\rm bd}}Z_{\Lambda_C}^{0}
(\prod_{e\in K_C^{\rm r}}\cosh h_e)\mathcal Z_{\Lambda,C}^{\rm r}}
{Z_\Lambda}.
\]
The product of cosh factors, the true FK insertion normalizer, the original partition sum \(Z_\Lambda\), and the outer source normalizer \(z_w\) have their own roles. Infinite statements use limits of finite partition ratios, not infinite partition functions.

## 4. Feasible saturation and the full compensation upper bound

A label \(B\subseteq K\) is feasible exactly when \(\partial B\) has even cardinality in each **deterministic baseline component**. Handshaking proves necessity. Pairing the finitely many marks within their respective components and taking the symmetric difference of finite connecting paths proves sufficiency.

Let \(\mathcal F_K\) be the feasible-label collection and set
\[
d_K^\star=\sum_{B\in\mathcal F_K}t_B,\qquad
\mathsf J_K=\{\mathcal D_K=d_K^\star\}
=\bigcap_{B\in\mathcal F_K}\{I_{\partial B}=1\}.
\]
Infeasible indicators vanish. All included coefficients are positive and the empty label contributes 1, so \(1\le\mathcal D_K,\mathcal Z_K\le d_K^\star\).

Choose one finite baseline repair \(F_B\) of each feasible label and form the finite union \(F_*\). Opening all its edges forces \(\mathsf J_K\). The FK single-edge lower probability gives
\[
\phi_0(\mathsf J_K)\ge\prod_{e\in F_*}\tanh J_e>0.
\]
This uses sequential conditional probabilities, not edge independence. No uniform repair length or radius is claimed. For the physical graph it gives \((\tanh\beta_c)^{|F_*|}>0\) only at fixed \(C\).

Parity events and their finite intersection are increasing. On \(\mathsf J_K\), the actual density is constant, hence
\[
\psi_h(\,\cdot\mid\mathsf J_K)=\phi_0(\,\cdot\mid\mathsf J_K),\qquad
\phi_h(\mathsf J_K)=\frac{d_K^\star}{\mathcal Z_K}\phi_0(\mathsf J_K)>0.
\]

For source vertices in one deterministic baseline component, saturation also preserves their full connectivity. Given a full open path \(\Gamma\) from \(i\) to \(j\), close it with a deterministic baseline path between them. Its added-edge subset \(B=\Gamma\cap K\) is feasible. Saturation makes \(\partial B\) even in each baseline open cluster; the boundary of the open baseline part of \(\Gamma\) is also even there. Their symmetric difference is \(\{i,j\}\), which forces the endpoints into one baseline open cluster.

Thus the full and retained connection squares \(S_h,S_0\) agree on \(\mathsf J_K\). Actual **full** FK association then gives
\[
\nu_h(T_\ell^2)=\phi_hS_h
\le\phi_h(S_h\mid\mathsf J_K)=\phi_0(S_0\mid\mathsf J_K).
\]
With
\[
\mathcal U_C(\ell)=\phi_C^0(S_C\mid\mathsf J_C)-\phi_C^0S_C,
\qquad S_C=\sum_{i,j\in P}\ell_i\ell_j\mathbf1_{\{i\leftrightarrow j\ {\rm in}\ H_C\}},
\]
this proves \(0\le c_{T_\ell^2}(C)\le\mathcal U_C(\ell)\le L^2\).

The source hypothesis cannot be removed: two isolated baseline vertices joined by one added edge have trivial feasible saturation, yet their two-site source square increases. The intact physical plane supplies the required component condition here. It is unnecessary, and can be impossible, to require all rung endpoints to lie in a single open cluster. Composite feasible labels and all cavity parity constraints are retained.

## 5. Canonical infinite laws and exact source-limit order

Fix \(C\), its finite rung list and a finite source first. Large enough free boxes contain all selected global repairs and deterministic source paths. Their feasible-label collections then agree exactly with the infinite graph.

Monotone free-FK exhaustion, padded closed outside each box, passes every needed connection or finite-mark parity event through finite open-path witnesses. The finitely many density terms are bounded; the fixed common repair supplies a positive conditional denominator. The actual marginal identities first pass on cylinders, then identify measures on the countable configuration space. Full-FK association passes through finite-path approximants. Infinite auxiliary FK clusters need not be absent.

The fixed spin insertion is a bounded cylinder. Removing finitely many physical bonds and adding finitely many rungs gives reversible finite-density maps between the corresponding DLR state sets. Original critical uniqueness therefore identifies the two free limits as the actual \(\nu_C^0,\nu_C^h\). This is the physical law, including the treatment of isolated removed spins.

For \(\ell^A=\ell\mathbf1_A\), \(L_A=\sum_A\ell_i\), the deterministic estimate
\[
0\le S(\ell)-S(\ell^A)\le L^2-L_A^2\longrightarrow0
\]
holds under the original and conditioned FK laws, and the same absolute bound holds for spin squares. This restores each fixed summable plane source after the free-volume passage.

The upper source law has its own exact tail. For \(w^A=w\mathbf1_A\), starting from a nonzero finite truncation,
\[
0\le z_w-z_{w^A}\le\|w\|_1^2-\|w^A\|_1^2,\qquad
\|\widehat{\mathbb B}_{w^A}-\widehat{\mathbb B}_w\|_{\rm TV}
=1-\frac{z_{w^A}}{z_w}\longrightarrow0 .
\]
Total variation is the supremum over events. The truncated ordered-mark law is the full law conditioned on both marks being in \(A\); projection to \(C\) cannot increase the distance. At finite source, fixed complete-component cylinder convergence plus total mass one yields the whole-component total-variation passage. No cluster-diameter tail is assumed.

These are fixed-source, fixed-finite-modification arguments. No growing-\(C\) conditioning limit, uniform lower bound on saturation probabilities, joint mesh cutoff or critical rate follows.

## 6. The existing GR geometric deletion certificate

To compare deletion with the original full model, retain the spanning graph
\[
\overline H_C=(\mathbb Z^3,E\setminus K_C^{\rm d}),\qquad
K_C^{\rm d}=\{e\in E:e\text{ touches }C\cup\theta C\}.
\]
Deleted vertices remain isolated, with independent fair spins. They carry no plane-source mass but still impose parity constraints. Let \(S_C^{\rm d}(\omega;\ell)=\sum_{i,j\in P}\ell_i\ell_j\mathbf1_{\{i\leftrightarrow j\text{ in }\overline H_C\}}\); its mean agrees with \(\nu_C^0T_\ell^2\). Put \(t=\tanh\beta_c\) and let \(\phi_C^{\rm d}\) be this spanning free FK law. Its true vacuum restriction weights are
\[
\lambda_C^{\rm d}(B)=
\frac{t^{|B|}\phi_C^{\rm d}I_{\partial B}}
{\mathcal Z_C^{\rm d}},\qquad
\mathcal D_C^{\rm d}=\sum_{B\subseteq K_C^{\rm d}}t^{|B|}I_{\partial B},\quad \mathcal Z_C^{\rm d}=\phi_C^{\rm d}\mathcal D_C^{\rm d}.
\]
Finite high-temperature expansion identifies this actual law; it is not the outer component prior \(\pi_w\).

For a feasible finite even set \(A\), let
\[
g_A(\omega;\ell)=
\inf_{\substack{F\subseteq E\setminus K_C^{\rm d}\ {\rm finite}\\\partial F=A}}
\big[S_C^{\rm d}(\omega\cup F;\ell)-S_C^{\rm d}(\omega;\ell)\big],
\]
and set it to zero for infeasible \(A\). It is a bounded measurable countable infimum; no minimizing infinite repair is asserted.

Every ordered pair \(\omega^-\le\omega^+\) with \(I_A(\omega^+)=1\) contains a finite upper-open repair, so its connection-square increase is at least \(g_A(\omega^-;\ell)\). Association stochastically orders the baseline and actual parity-conditioned laws. Finite weighted Hall coupling, followed by compactness with the two exact cylinder-limit marginals, gives the needed infinite ordered coupling. Its identified upper law, rather than a weak-limit assertion about a noncylinder event, supplies \(I_A=1\) almost surely. Hence
\[
\operatorname{Cov}_{\phi_C^{\rm d}}(S_C^{\rm d},I_A)
\ge(\phi_C^{\rm d}I_A)\phi_C^{\rm d}g_A .
\]
The probability-zero and probability-one cases give zero on the appropriate right side.

The complete GR certificate is
\[
\mathcal P_C^{\rm del}(\ell)
=\sum_{B\subseteq K_C^{\rm d}}\lambda_C^{\rm d}(B)\,
\phi_C^{\rm d}g_{\partial B}(\,\cdot;\ell).
\]
The label and fresh FK draw are independent under this fixed-\(C\) auxiliary experiment. Summing the covariance bound with the complete true coefficients and normalizer, then restoring the removed bonds, proves
\[
0\le\mathcal P_C^{\rm del}
\le\frac{\operatorname{Cov}_{\phi_C^{\rm d}}(S_C^{\rm d},\mathcal D_C^{\rm d})}
{\mathcal Z_C^{\rm d}}
\le\mu T_\ell^2-\nu_C^0T_\ell^2=d_{T_\ell^2}(C)\le z_\ell .
\]
This reproduces the needed GR42 argument while keeping all isolated-vertex and vacuum-label constraints.

## 7. The signed original response and the unpaid scale cost

Let \(\mathcal B_P\) be the full microscopic physical-plane sigma field and
\[
U_w=\sum_{x\in H}w_x\sigma_x,\qquad
v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B_P).
\]
The actual conditional-iid physical fold gives \(E_\mu(Q_w^2\mid\mathcal B_P)=v_w/2\). FCS therefore gives the exact identity
\[
B_{T_\ell^2}:=-\operatorname{Cov}_{\mu|_{\mathcal B_P}}(v_w,T_\ell^2)
=2z_w\!\left[z_\ell-\sum_C\pi_w(C)\nu_C^h(T_\ell^2)\right]
=2z_w\mathbb E_{\pi_w}[d_{T_\ell^2}-c_{T_\ell^2}].
\]
The factor 2 is required. CC supplies the existing **averaged** nonnegative sign for these nonnegative plane pair coefficients, with the diagonal giving zero covariance.

At each fixed \(C\), the two certificates give \(d-c\ge\mathcal P_C^{\rm del}-\mathcal U_C\). Countably many finite \(C\), the true probability \(\pi_w\), and deterministic bounds by \(L^2\) justify the entire signed average. Combining its inequality with the existing averaged sign gives the boxed result in Section 1. Small conditioning probabilities do not obstruct integrability, since \(\mathcal U_C\le L^2\).

For a specified physical mesh family \(w_a,\ell_a\), all these statements hold separately at every mesh with the original amplitudes and normalizers. A positive uniform normalized response would still require a positive lower bound on
\[
\frac{\mathbb E_{\pi_{w_a}}
[\mathcal P_C^{\rm del}(\ell_a)-\mathcal U_C(\ell_a)]}{z_{\ell_a}}.
\]
Neither its positivity at a single scale nor a positive macroscopic liminf is proved. The coarse compensation cost \(L_a^2/z_{\ell_a}\) may grow. It is invalid to replace the average by the average of positive parts, discard unfavorable components or use a selected geometric prior. The theorem covers the stated plane-source squares; it does not automatically cover arbitrary bounded plane tests.

## 8. Sources, complete review and actual acceptance

The [formation and acceptance handoff](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/finite-rung-compensation.md) records exact source identities and actor-specific ranges. The direct mathematical inputs are [FCS019](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-cluster-source-law.md), [FSC](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-sector-completion.md), [CWC37][cwc], and [GR42][gr]. Existing CC and IF identities supply the specified plane sign and conditional product. The manuscript reproduces the complete new finite-rung proof and the necessary geometric lower-certificate proof.

Peer032's actual CWC intake covered all 455 LF, its complete 193-LF review, and the actual review/acceptance/status records; the exact status reversal recovered the reviewed initial object. The fresh FRC CWC check covered 1–112 /113–225. GR42 was actually read at 1–100 /101–190 /236–364, precisely the used proof range; its remaining main and separate review/acceptance were not newly read. FCS had already been wholly read at 422 LF, with fresh operative checks, and FSC was freshly wholly read at 1–160 /161–232. These are source readings, not new votes on those objects.

The bounded peer 3.3.3 overlap check read its whole report and complete CQA/WMJ proofs at fixed pin ebead28e961db0b0a69dd194ebc6b8de0d886b60. It found no same physical FCS rung application in those read texts. Their review/acceptance and full ancestor chains were not adopted; no global priority or literature-absence claim follows. CWC's ordinary-obstacle model, plaquette-size bound and cavity-frequency cost are not transferred to physical reflection rungs.

The [sole complete new FRC review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-finite-rung-compensation.md) covers all nine main sections, FRC1–35, every unnumbered proof and all 154 pre-review handoff lines. Audit033 actually read main 1–198 /199–396 and pre 1–80 /81–154, reconstructed the proof, checked additional operative sources at its own disclosed ranges, then read back its complete 129-LF review and checked identities before the independent **23:32:43 UTC** clock. Verdict: **PASS, no mathematical revision request**. Its primary text/pixel limitations are explicitly preserved.

Peer032 actually read the whole new review at **1–65 /66–129**, checked all three identities, then obtained the separate **23:33:37 UTC** clock and accepted every conclusion and qualification without reservation. Only handoff Section 8 was appended. Its actual readback **155–172**, exact-prefix check and main/review/final-handoff metadata preceded the separate **23:34:36 UTC** clock.

Root reported its own whole main/pre/CWC reception and identity checks before **23:28:42 UTC**, followed by complete review **1–80 /81–129**, three identities and **23:33:14 UTC**, then coauthor acceptance. These are root's completed reported actions, not peer032 remote reads. Root subsequently reported actual reception of the full acceptance appendix 155–172, all three final identities and the exact original prefix before its separate **23:35:03 UTC** clock. Contributor acceptance supplies no extra independent vote.

| Complete accepted artifact | Bytes / LF | Git blob |
|---|---:|---|
| Main | 32,707 /396 | 70c63617a5fac6b1a2dfa1668bb048a7a940129c |
| Sole review | 25,164 /129 | 6a466b9dd3bc92dd26189f8c5e917f0974d0218c |
| Final handoff | 22,515 /172 | 2ae4f93618ba5f1433434dd21500896de952e553 |

Their SHA256 values are, respectively, **7940e493e17215b7c05cbd0cf272adc0ab91c96ccf4e60b2a409e3de733468c7**, **bd2986c8b663ce850a81fa3ca835437df2ae5105ea2151cc204cfe2288ed794e**, and **0d2fc34663a6da0ef74e8074fea97b58e7c426232dae731b54990453e0171a08**. All have zero CR and terminal LF. The original 154-LF/18,692-B handoff prefix remains exactly blob **2a4d6a77442d70fc9211ddc23758a33aa9979ba6**, SHA256 **c2f84d619e662473b37351ff97f233c397257e2b9c8b0669ac8b8c3621b2ff95**. Main and review were not modified.

## 9. Original problem status and work boundary

FRC035 pays an actual finite-rung upper comparison and a legitimate signed deletion-minus-compensation interface under the original q-source law. It does not pay the positive macroscopic signed budget. It proves no non-Gaussian field limit, fixed pure-power normalization, full all-real-mesh convergence, full Schwartz mixed moments, OS/clustering, separated-point regularity or Möbius/SCT covariance. The original goal remains **OPEN**.

All mathematics was checked by hand. Python was used only through uv run for text and byte/line/hash bookkeeping. This report adds no independent vote and asserts no future report reception, publication or Forum action. Later partial-saturation source intake is a separate possible continuation and has changed no FRC035 premise or frozen proof.

[cwc]: https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[gr]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md
