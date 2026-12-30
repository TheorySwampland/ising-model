# Native prediction energy and a retained two-hub remainder

Unit **Ising 3.3.2**, research continuation 28, 2026-10-07 UTC. Canonical integration of the completed contribution by `/root/frontier_intake`, with a separately assigned full non-author review by `/root/branch_energy_audit`. The owner read the complete contribution and reconstructed its finite identities and limiting arguments. The [independent review](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-prediction-hit-kernel.md) records its own complete reading and exact final binding. This review is separate from the review of the other investigator's weighted-branch proof.

The frozen contribution has 32,439 bytes, SHA-256 `7163646f5554706f2b8e542afe5a121822d107a90e7a3bbe4c39efa23ef66424`, Git blob `48dfd1751d9e3b1973c3335f2a9fe5b6bf150cad`. Canonical edits add this role record, correct the source-index link, replace the mistaken phrase “standardized fourth cumulant” before NP15 by “standardized fourth deficit”, and update the review record. Every displayed formula NP1–NP30 is unchanged. The detailed source-reading paragraph below reports the contributor's scope; the [source index](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch28-source-index.json) distinguishes the owner's and reviewers' readings.

## 1. Outcome, scope, and exact inputs

The finite result proved below is

\[
 \frac{\mathbb E_{Q_w}\mathcal L_v(S)}{V_v}
 \le
 \frac{\mathbb E_{Q_w}\operatorname{Var}_{\mu}
       (\mathbb E_\mu[M_v\mid\sigma_S])}{V_v}
 \le \theta^{\rm na}_{w,v}
 \le 2\delta_{w,v}-\delta_{w,v}^{\,2}.
 \tag{NP1}
\]

The middle expression has a specific meaning: for every deterministic finite set \(T\), compute the conditional expectation under the original spin law \(\mu\); only then evaluate that deterministic function of \(T\) at a separately sampled native set \(S\) and average under \(Q_w\). The current record is not additional conditioning information in the spin experiment. The signed linear energy \(\mathcal L_v(T)\) is defined in (NP7). The source weights \(w,v\) remain nonnegative throughout the probability statement.

A second consequence is an explicit upper kernel for the original one-pair double-current two-hub mass:

\[
 \mathcal K_{ab}(z,x)=\mathscr B_{ab}(z,x)-S_{ab}(\{z,x\}),
 \qquad S_{ab}(\{z,x\})\ge0.
 \tag{NP2}
\]

The kernel \(\mathscr B\), given in (NP19), is no larger entrywise than the source-path kernel retained in the new defect-unit gluing note. Its use gives a valid stronger finite four-source occupation bound, with the complete bond response and the actual disconnected partition \(D_{zw}\) retained.

These are combinations and consequences of credited earlier results. The hitting/prediction identity and positive semidefiniteness of the hitting matrix are predecessor results; the native/augmented comparison is a unit-2 result; the terminal-partition gluing is a defect-unit result. The new work here consists of the Schur/native prediction interface, the explicit two-observation specialization and remainder decomposition, their combination with the gluing bound, and a finite-to-full-source formulation. No positive lower bound for the random native prediction energy is proved. No non-Gaussian scaling limit, uniqueness, or conformal invariance is concluded.

The mathematical source checkpoint is
140d7bffe8643d9d196b846f1ed2aa037e2b5c74, whose complete recursive tree is
c84f89799992cd056aa092f4d48ae5235f96fe65. Exact source metadata and materializations are recorded in [batch-28 source index](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch28-source-index.json).

| ID | Source at the pinned checkpoint | Exact bytes; Git blob; SHA-256 |
|---|---|---|
| HP | [predecessor/work/current-hit-prediction.md](https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) | 23256; 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da; d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc |
| NA | [unit-2/msg/native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) | 17077; 2054dd3117b45bc616415c53e01df5fb7f92c416; f85d153fc9622c73d73d17e35b404aa174f3ecf817cd85b04b685847df0818f6 |
| GL | [defect/work/two-hub-cluster-gluing.md](https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit-defect/work/two-hub-cluster-gluing.md) | 12295; 77f60338e5e28e35a74628681d620c0b589a8603; 82d4b9161d4917671f4b7a00c09ad16db195d563ae13a65b4b3a471a3d94096e |
| TH | [defect/msg/two-hub-switching.md](https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit-defect/msg/two-hub-switching.md) | 11938; f6c6461992c7fa0b0bf0948ddb46eef246accdb2; 667545cdb025ab4e63fd19f976fb4ef0d256daaca5221d82fc9929fa128c195b |
| SV | [own/work/selected-vacuum-swap.md, Section 9](https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/selected-vacuum-swap.md) | 32563; a7b873611d51d627c1dc21c48bd053c1ac6be80e; 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |

HP was read completely through its verification section. Its adopted equations (6), (12), (14), and (15b–c) are reconstructed in Section 2 below. The materialized HP bytes came from the own-unit batch-16 archive, whose recorded original canonical pin is 52f0157c128abeb6454e63df2eb7f0e2f3dd578a. This is explicitly recorded in own input/batch16-reflected-screen-audit.json. The actual archived bytes were rehashed now; both the canonical HP entry and the own archived HP entry in the complete fresh 140d tree have precisely the blob shown above. Thus equality with the fresh source was verified, not assumed. NA and GL were fetched through the GitHub plugin at 140d and read completely; their finite proof ingredients used here were reconstructed. TH was read completely at 124453281b0ab0f722675717893e5a2ae3d5ed6f, then freshly fetched at 140d; its only difference is a final two-line paragraph pointing to GL and the obstruction. SV Section 9 was reread for the limiting input; its earlier sections are adopted own-unit results, not newly audited in this contribution.

## 2. Finite hitting and prediction identities

Let \(H=(V,E)\) be a finite graph with finite nonnegative pair couplings and zero field. Set
\(G_{ab}=\mathbb E_\mu\sigma_a\sigma_b\).
Write \(Z_U\) for the normalized current vacuum partition function on the induced graph \(H[U]\), so that an isolated vertex contributes one. All marked occurrences are retained in connectivity conditions, even when their parity sources cancel.

For a deterministic observed set \(T\subseteq V\), define the unnormalized rooted hitting matrix

\[
 H_{ab}(T)=G_{ab}\mathbb P^{ab,\varnothing}
   (\text{the component rooted at }a,b\text{ meets }T).
 \tag{NP3}
\]

When \(a=b\), the first current has empty parity source and its marked component is rooted at that physical vertex. Zero-correlation entries use the raw current sum; no conditional current probability with a zero normalizer is needed. Put \(A(T)=G-H(T)\) and

\[
 P_{ab}(T)=
 \mathbb E_\mu[
   \mathbb E_\mu(\sigma_a\mid\sigma_T)
   \mathbb E_\mu(\sigma_b\mid\sigma_T)].
\]

Here \(H(T)\) is a matrix, while the plain letter \(H\) above denotes the finite graph.

### 2.1 The entrywise remainder, reconstructed from HP

Let \(I=V\setminus T\), initially with \(a,b\in I\). For a connected vertex set \(C\subseteq I\) containing both marks, let \(W_{ab}(C)\) be the raw internal weight of a sourced current and a vacuum current whose union is connected and spans \(C\). The signed-field covariance identity of HP is

\[
 Z_I(h)^2\operatorname{Cov}_h(\sigma_a,\sigma_b)
  =\sum_{\substack{C\subseteq I\\a,b\in C}}
    W_{ab}(C)Z_{I\setminus C}(h)^2.
 \tag{NP4}
\]

Its proof adds a ghost vertex carrying the possibly signed fields. The two current expansions converge absolutely after replacing field couplings by their absolute values. Switching preserves the total edge occupations, hence their signs, and subtracting the ghost-connected contribution leaves exactly the component of \(a,b\) that avoids the ghost. Grouping by that finite component gives (NP4), with coefficient one, including \(a=b\). Every internal coefficient is nonnegative and the remaining signed-field partition function is squared. No probability law on signed ghost currents is asserted.

For \(\eta\in\{-1,1\}^T\), the conditional interior field is
\(h_i^\eta=\sum_{t\in T}J_{it}\eta_t\).
The boundary marginal is
\(\mu_T(\eta)=q_\eta Z_I(h^\eta)/Z_V\), where
\(q_\eta=2^{-|T|}\exp(\sum_{e\subset T}J_e\eta_e)\).
With \(r_C(\eta)=Z_{I\setminus C}(h^\eta)/Z_I(h^\eta)\), direct summation gives
\(\mathbb E_{\mu_T}r_C=Z_{V\setminus C}/Z_V\).
The avoiding current mass is
\(\sum_C W_{ab}(C)(Z_{V\setminus C}/Z_V)^2\).
Averaging (NP4), and then applying the total covariance identity, therefore gives

\[
 \begin{split}
 S_{ab}(T)
   &=\sum_{\substack{C\subseteq I\\a,b\in C}}
      W_{ab}(C)\operatorname{Var}_{\mu_T}(r_C)\ge0,\\
 P_{ab}(T)&=H_{ab}(T)-S_{ab}(T).
 \end{split}
 \tag{NP5}
\]

If either marked endpoint belongs to \(T\), the conditional covariance vanishes, the sum defining \(S_{ab}\) is empty, and \(P_{ab}=H_{ab}=G_{ab}\). Thus (NP5) holds for all endpoints. It is an entrywise assertion. It alone gives no positive semidefinite ordering between \(P(T)\) and \(H(T)\) for an arbitrary observed set.

### 2.2 The hitting matrix, reconstructed from HP

Sample two independent vacuum currents and remove the union \(C(T)\) of their complete components meeting \(T\). Given those internal records, the currents on the remaining induced graph are fresh vacuum currents. Replacing one remaining vacuum source by \(ab\) proves
\[
 A(T)=\mathbb E^{0,0}G_{V\setminus C(T)},\qquad
 H(T)=G-\mathbb E^{0,0}G_{V\setminus C(T)},
\]
with missing endpoints extended by zero.

Enumerate \(T\) and reveal its components successively. In a remaining graph \(D\), removal of the component of a not-yet-removed \(t\in T\) has conditional covariance loss \(u u^{\mathsf T}\), with
\(u(a)=\mathbf1_{\{a\in D\}}G_D(a,t)\).
This is the singleton switching identity
\(H_{ab}(\{t\})=G_{at}G_{bt}\).
If \(t\) was already removed the loss is zero. Taking expectations and telescoping gives

\[
 H(T)=\mathbb E\sum_j u_j u_j^{\mathsf T},\qquad
 0\preceq H(T)\preceq G,\qquad
 H_{ta}(T)=G_{ta}\quad(t\in T).
 \tag{NP6}
\]

The upper matrix bound follows because every remaining free covariance is positive semidefinite. No association assumption for current components is used.

## 3. Schur energy and its spin interpretation

Let \(v\) be a real deterministic vector, \(M_v=\sum_a v_a\sigma_a\), \(F=Gv\), and \(V_v=v^{\mathsf T}Gv\). For a nonempty observed set \(T\), put

\[
 \begin{split}
 \mathcal L_v(T)
   &=F_T^{\mathsf T}G_T^{-1}F_T\\
   &=\sup_{b\in\mathbb R^T}
       \{2b^{\mathsf T}F_T-b^{\mathsf T}G_Tb\}\\
   &=\sup_{b\ne0}
       \frac{(b^{\mathsf T}F_T)^2}{b^{\mathsf T}G_Tb}.
 \end{split}
 \tag{NP7}
\]

Set \(\mathcal L_v(\varnothing)=0\). All inverses in this draft are of finite matrices. The full spin support of a finite finite-coupling Ising law implies \(G_T\) is strictly positive definite: a nonzero linear form in \(\sigma_T\) cannot vanish on every vertex of its spin cube, and every spin configuration has positive probability. This includes disconnected graphs and zero couplings.

The boundary rows in (NP6), together with its positive semidefiniteness, give the Schur bound

\[
 \boxed{H(T)\succeq G_{\cdot,T}G_T^{-1}G_{T,\cdot}.}
 \tag{NP8}
\]

For a direct proof, apply the nonnegative quadratic form \(H(T)\) to
\(v-\iota_TG_T^{-1}F_T\), where \(\iota_T\) embeds a vector on \(T\). Its value is \(v^{\mathsf T}H(T)v-\mathcal L_v(T)\). This also proves (NP8) for arbitrary real test vectors \(v\).

The orthogonal projection of \(M_v\) onto the linear span of the observed spins is
\((G_T^{-1}F_T)^{\mathsf T}\sigma_T\).
Projection onto all functions of \(\sigma_T\) contains this linear span, so

\[
 0\le\mathcal L_v(T)\le
 \mathcal P_v(T):=
 \operatorname{Var}_\mu(\mathbb E_\mu[M_v\mid\sigma_T])
 \le V_v.
 \tag{NP9}
\]

If \(v\ge0\), (NP5) gives the further comparison

\[
 \boxed{
 0\le\mathcal L_v(T)\le\mathcal P_v(T)
 \le\mathcal H_v(T):=v^{\mathsf T}H(T)v\le V_v.}
 \tag{NP10}
\]

Nonnegativity of \(v\) is used in the entrywise summation
\(\sum_{a,b}v_av_bS_{ab}(T)\ge0\).
The coefficients \(b\) in (NP7) may have either sign; they are deterministic auxiliary test coefficients, not endpoint weights and not a signed endpoint probability law. The new energy includes every nonnegative linear capacity test with the same \(F\) and \(G_T\). Equations (NP8)–(NP10) do not assert that \(H(T)-P(T)\) is positive semidefinite for a general \(T\).

## 4. The unchanged native law

Take nonzero finite nonnegative sources \(w,v\). The native source pair has the original ordered distribution
\[
 q_w(a,b)=w_aw_bG_{ab}/V_w,
\]
including diagonal pairs. Sample its original sourced current and retain the complete marked odd-component record; denote its vertex set by \(S\) and its law by \(Q_w\). This is the original native set. An added independent vacuum will only be used for localization later and does not change \(Q_w\).

Independently sample the full-domain augmented \(v\)-experiment: an ordered source pair with distribution \(q_v\), its sourced current, and a fresh vacuum current on the same full graph. Let \(K\) be their full positive-support component rooted at the source marks. Then for every deterministic \(T\),

\[
 h_v(T):=\mathbb P(K\cap T\ne\varnothing)
   =\mathcal H_v(T)/V_v,\qquad
 \theta^{\rm na}_{w,v}=\mathbb E_{Q_w}h_v(S).
 \tag{NP11}
\]

The physical fourth defect is

\[
 \delta_{w,v}=
 \frac{V_wV_v+2(\mathbb E M_wM_v)^2
       -\mathbb E(M_w^2M_v^2)}
      {2V_wV_v}.
 \tag{NP12}
\]

The finite current switching identity identifies it with the original two-sourced-current physical meeting probability, hence \(0\le\delta_{w,v}\le1\). This physical event is not replaced by intersection of two odd-edge components.

For clarity, the exact law-dependent step from NA can be reconstructed at each native record. Set \(D=H\setminus S\), \(V_D=\operatorname{Var}_D(M_{v|D})\), and \(\ell=1-V_D/V_v\). Under the augmented law on \(D\), an inside component \(K\subset D\) has the ratios
\[
 a_S(K)=\frac{Z_{H\setminus K}/Z_H}{Z_{D\setminus K}/Z_D},
 \qquad
 b_S(K)=\prod_{e:K\leftrightarrow S}\operatorname{sech}J_e.
\]
The even-subgraph partition ratio, retaining all hyperbolic factors, gives
\(0<a_S\le b_S\le1\). Its direction follows by inserting vertices in the even partition expansion: every term is a nonnegative product of edge factors and an even spin correlation, which increases with the old domain by GKS.

The complete inside-record density of the full augmented law relative to the deleted augmented law is \((1-\ell)a_S^2\). Source transfer on physical nonmeeting, retaining the first current's even crossing counts, gives \((1-\ell)a_Sb_S\). Thus if \(\rho(S)\) is the conditional original physical meeting probability,
\[
 1-h_v(S)=(1-\ell)\mathbb E_{A_D}a_S^2,
 \qquad
 1-\rho(S)=(1-\ell)\mathbb E_{A_D}(a_Sb_S).
\]
Cauchy–Schwarz and \(b_S\le1\) imply
\[
 \rho(S)\le h_v(S)
 \le1-\frac{(1-\rho(S))^2}{1-\ell(S)}
 \le2\rho(S)-\rho(S)^2.
 \tag{NP13}
\]
On the cemetery branch \(V_D=0\), all positive \(v\)-source sites are in \(S\), and \(\ell=\rho=h_v=1\). The fraction is assigned its natural zero numerator contribution on this branch. Since \(\mathbb E_{Q_w}\rho=\delta_{w,v}\), averaging gives precisely NA's theorem
\[
 \delta_{w,v}\le\theta^{\rm na}_{w,v}
 \le2\delta_{w,v}-\delta_{w,v}^{\,2}.
\]

Combine this with (NP10)–(NP11). Define
\[
 \mathfrak L_{w,v}=\frac{\mathbb E_{Q_w}\mathcal L_v(S)}{V_v},
 \qquad
 \mathfrak P_{w,v}=\frac{\mathbb E_{Q_w}\mathcal P_v(S)}{V_v}.
\]
We obtain (NP1) and the explicit consequences

\[
 \boxed{
 \delta_{w,v}\ge1-\sqrt{1-\mathfrak P_{w,v}}
 \ge\tfrac12\mathfrak P_{w,v}
 \ge\tfrac12\mathfrak L_{w,v}.}
 \tag{NP14}
\]

For the original same-source standardized fourth deficit \(B_w=2\delta_{w,w}\),
\[
 B_w\ge2(1-\sqrt{1-\mathfrak P_{w,w}})
 \ge\mathfrak P_{w,w}\ge\mathfrak L_{w,w}.
 \tag{NP15}
\]
All these quantities are bounded and nonnegative. There is also a retained mean-loss version, directly from NA equation (10). With \(\bar\ell=\mathbb E_{Q_w}\ell\),
\[
 \delta_{w,v}\ge
 1-\sqrt{(1-\bar\ell)(1-\mathfrak P_{w,v})}.
 \tag{NP16}
\]
For \(\bar\ell=1\), \(\delta_{w,v}=1\); no division is used. This additional version uses the actual free covariance on the actual deleted graph.

## 5. Exact two-observation specialization

Let \(z\ne x\), \(g=G_{zx}\). Finite energy implies \(0\le g<1\). Set
\[
 A_z=G_{az},\quad A_x=G_{ax},\quad
 B_z=G_{bz},\quad B_x=G_{bx}.
\]
Global spin flip makes \(\mathbb E(\sigma_a\mid\sigma_z,\sigma_x)\) an odd function on two spin bits. Every such function is linear. Solving its two covariance equations therefore gives
\[
 \mathbb E(\sigma_a\mid\sigma_z,\sigma_x)
 =\frac{A_z-gA_x}{1-g^2}\sigma_z+
   \frac{A_x-gA_z}{1-g^2}\sigma_x
\]
and
\[
 P_{ab}(\{z,x\})
 =\frac{A_zB_z+A_xB_x-g(A_zB_x+A_xB_z)}
        {1-g^2}.
 \tag{NP17}
\]

Define the same-law double-current two-hub mass
\[
 \mathcal K_{ab}(z,x)
 =G_{ab}\mathbb P^{ab,\varnothing}
    (a,b,z,x\text{ belong to one physical component}).
\]
The singleton hitting identity and inclusion–exclusion imply
\[
 H_{ab}(\{z,x\})=A_zB_z+A_xB_x-\mathcal K_{ab}(z,x).
 \tag{NP18}
\]
Substitution of (NP17) in (NP5) proves (NP2), with
\[
 \boxed{
 \mathscr B_{ab}(z,x)
 =\frac{g(A_zB_x+A_xB_z)-g^2(A_zB_z+A_xB_x)}
        {1-g^2},\qquad
 0\le\mathcal K_{ab}(z,x)\le\mathscr B_{ab}(z,x).}
 \tag{NP19}
\]

The entrywise upper bound uses the entrywise remainder (NP5). Separately, because the two-spin posterior is exactly linear, (NP8) shows
\[
 S(\{z,x\})=H(\{z,x\})-P(\{z,x\})\succeq0.
 \tag{NP20}
\]
This last matrix assertion is restricted to the two-observation set (and to the empty or singleton cases). It is not generalized to arbitrary observed sets.

Let
\[
 L^z_{ab}=g(A_zB_x+A_xB_z)-g^2A_zB_z.
\]
An exact subtraction gives
\[
 L^z_{ab}-\mathscr B_{ab}
 =\frac{g^2}{1-g^2}
    (A_x-gA_z)(B_x-gB_z)\ge0.
 \tag{NP21}
\]
GKS supplies \(A_x\ge gA_z\) and \(B_x\ge gB_z\), including coincident endpoints. Exchanging \(z,x\) gives the other one-sided comparison. Hence
\[
 \mathscr B_{ab}(z,x)\le
 g(A_zB_x+A_xB_z)-g^2
    \max\{A_zB_z,A_xB_x\}=L_{ab}(z,x),
 \tag{NP22}
\]
where \(L\) is exactly GL equation (18).

GL's retained source-loss remainder \(\Gamma_{ab}(z,x)\) in its equation (19a) now has the identity
\[
 \boxed{
 \Gamma_{ab}(z,x)=
 \frac{g^2}{1-g^2}
    (A_x-gA_z)(B_x-gB_z)
 +S_{ab}(\{z,x\}).}
 \tag{NP23}
\]
Thus an explicit nonnegative rank-one part of that actual source-loss product is retained. The second term remains the exact posterior remainder from HP; it is entrywise nonnegative and is positive semidefinite in this particular two-observation case. No signed-current association or unsigned replacement of a field is used.

For \(v\ge0\), smearing only the two source endpoints gives
\[
 \sum_{a,b}v_av_b\mathscr B_{ab}(z,x)
 =\frac{2gF_zF_x-g^2(F_z^2+F_x^2)}{1-g^2}.
 \tag{NP24}
\]
If \(F_zF_x>0\), its ratio to \(F_zF_x\) is at most \(2g/(1+g)\), by \(F_z^2+F_x^2\ge2F_zF_x\). This is an entrywise scalar bound; no positive semidefiniteness of the kernel \(2G/(1+G)\) is asserted.

### 5.1 Degenerate marks

For \(z=x\), use the singleton definition
\(\mathscr B_{ab}(z,z)=\mathcal K_{ab}(z,z)=G_{az}G_{bz}\), with zero posterior remainder. Do not substitute \(g=1\) into a quotient. For distinct hubs with \(g=0\), (NP19) gives \(\mathscr B=\mathcal K=0\); their positive-coupling components are disjoint. Every source endpoint may coincide with another endpoint or a hub. The spin identities remain valid, and all current events use rooted marked occurrences, so no diagonal terms are deleted. If \(G_{ab}=0\), all statements use unnormalized current masses.

### 5.2 A strict finite improvement, with no critical-rate inference

Consider a star with center \(o\) and leaves \(a,b,z,x\), whose edge hyperbolic tangents are \(\alpha,\beta,s,t\in(0,1)\). The sourced \(ab\) path forces its two leaf edges. Each other leaf edge belongs to the double-current union with probability equal to the square of its tangent, independently on this tree. Hence
\[
 \mathcal K_{ab}(z,x)=\alpha\beta s^2t^2,\qquad
 \mathscr B_{ab}(z,x)=
 \alpha\beta s^2t^2\frac{2-s^2-t^2}{1-s^2t^2}.
\]
If \(s\ge t\), (NP21) gives
\[
 L_{ab}-\mathscr B_{ab}
 =\frac{\alpha\beta s^2t^4(1-s^2)^2}{1-s^2t^2}>0.
\]
This is an exact symbolic example of a strict kernel improvement. A subsequent cap can erase that improvement in a particular gluing estimate. It does not show a better asymptotic exponent or a positive critical amplitude.

## 6. Application to the exact four-source remainder

Retain the notation and physical terminal partitions of TH. For four source occurrences \(C=(a,b,c,d)\), let \(Q_C=-U_4(C)\), \(g=G_{zw}\),
\[
 F_{ij}=G_{ijzw}-G_{ij}g,\qquad
 X_{ij}=G_{iz}G_{jw}+G_{iw}G_{jz}.
\]
Write \(T_{zw}\) for the all-six-connected mass under
\(\mu_C=G_C\mathbb P^{C,\varnothing}\), \(D_{zw}\) for the partition \(abcd\mid zw\), and \(H_{zw}\) for the six partitions assigning one source pair to each separate hub component. TH gives the exact identity
\[
 2T_{zw}=g^2Q_C+g\,\partial_{J_{zw}}Q_C
   +\sum_{ij\mid k\ell}F_{ij}F_{k\ell}
   -2H_{zw}-2D_{zw}.
 \tag{NP25}
\]
The sum has the three unordered pairings. The derivative is the complete response to an added coupling multiplying \(\sigma_z\sigma_w\); it is zero when \(z=w\). No sign for the derivative is assumed.

Here is the precise gluing input. With the unnormalized one-pair component law \(\nu_{ab,z}(S)\) of GL equations (1)–(2),
\[
 H_{abz\mid cdw}
 =\sum_{S\supseteq\{a,b,z\},\,S\cap\{c,d,w\}=\varnothing}
   \nu_{ab,z}(S)G^{V\setminus S}_{cw}G^{V\setminus S}_{dw}.
\]
Correlation monotonicity gives
\(H_{abz\mid cdw}\le p_{abz\mid cdw}:=G_{az}G_{bz}G_{cw}G_{dw}\).
Exploring both components gives a second exact factorization:
\[
 H_{abz\mid cdw}
 =\sum_{S\cap T=\varnothing}\nu_{ab,z}(S)\nu_{cd,w}(T)
 \left[\frac{Z_VZ_{V\setminus(S\cup T)}}{
 Z_{V\setminus S}Z_{V\setminus T}}\right]^2 .
\]
The square bracket is at least one by GKS II integrated over separate groups of couplings touching \(S\) and \(T\), followed by restoring direct \(S\)-to-\(T\) edges. This ratio is different from the source-restriction ratio used for the upper bound. A union bound in the independent product component law therefore gives
\[
 0\le p_{abz\mid cdw}-H_{abz\mid cdw}
 \le\min\!\left\{p_{abz\mid cdw},
        \sum_x\mathcal K_{ab}(z,x)\mathcal K_{cd}(w,x)\right\}.
 \tag{NP26}
\]

Let \(\mathcal O\) be the six oriented choices \(ij\mid k\ell\) assigning the first pair to \(z\). Define
\[
 \mathcal C^{\rm pred}_{zw}
 =\sum_{(ij\mid k\ell)\in\mathcal O}
   \min\!\left\{p_{ijz\mid k\ell w},
       \sum_x\mathscr B_{ij}(z,x)\mathscr B_{k\ell}(w,x)\right\}.
 \tag{NP27}
\]
Every summand is nonnegative, and (NP22) gives
\(\mathcal C^{\rm pred}_{zw}\le\mathcal C^{\rm GL}_{zw}\), the capped old \(L\)-kernel bound. The combinatorial identity
\(\sum_{\mathcal O}p=\tfrac12\sum_{ij\mid k\ell}X_{ij}X_{k\ell}\)
then gives the stronger finite upper bound
\[
 \boxed{
 \begin{split}
 2T_{zw}\le{}&
 g^2Q_C+g\,\partial_{J_{zw}}Q_C
 -\left(\sum XX-\sum FF\right)\\
 &+2\mathcal C^{\rm pred}_{zw}-2D_{zw}.
 \end{split}}
 \tag{NP28}
\]
This retains the actual \(D\)-mass and the full response, together with the already nonnegative correction \(\sum XX-\sum FF\). It improves the corresponding GL expression term by term. It does not imply \(2H_{zw}\ge\sum FF\); the fresh tree obstruction disproves that universal assertion.

For an explicit conditional occupation interpretation, when \(Q_C>0\), condition \(\mu_C\) on all four original source marks being connected. This event has mass \(Q_C/2\). If \(u_z\ge0\) has finite support and \(Y=\sum_z u_z\mathbf1_{\{z\text{ lies in the common component}\}}\), then
\[
 \mathbb E[Y^2\mid\text{four-source collision}]
 =\frac{1}{Q_C}\sum_{z,w}u_zu_w\,2T_{zw}.
 \tag{NP29}
\]
Insert (NP28) without changing this conditional law. When \(Q_C=0\), use the unnormalized statement and do not condition. Repeated source and hub occurrences, including \(z=w\), are retained throughout. In particular the definition in Section 5.1 supplies the diagonal terms of (NP27).

No summable critical gain is extracted from (NP28) here. It remains bounded by the old source-path diagram
\(\mathscr B_{ab}(z,x)\le G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})\).
The new subtraction can be useful only if its size or the remaining posterior/source-loss term is controlled in the actual critical geometry. The existing scalar infrared budget does not establish that control.

## 7. Finite-to-full-source passage

This section states the order needed for the prescribed critical state on \(\mathbb Z^3\). It uses the already adopted local current convergence and double-vacuum component finiteness, together with SV Section 9. It requires no component-arm rate uniform in source diameter.

### 7.1 Fixed finite sources and a fixed observation set

First fix finite \(w,v,T\) and exhaust by free outer boxes. Finite-spin marginals converge to the prescribed state. Every finite spin marginal of that state has full support by finite energy. Therefore its finite matrix \(G_T\) is strictly positive definite, and \(G_T^{-1}\) is the ordinary continuous limit of the finite-volume inverses. The vectors \(F_T\), \(V_v\), and the linear energy converge.

The full posterior energy is a finite sum over boundary configurations. Its conditional expectations use ratios of joint finite-spin marginals with strictly positive limiting denominators. Consequently \(\mathcal P_v(T)\) also converges. This step involves only finite matrices and finite spin distributions.

### 7.2 The random native set needs parity as well as support

For a fixed source pair, append an independent vacuum only to localize the native set: \(S\subseteq K\), where \(K\) is the complete positive-support component of the sourced current plus that vacuum. SV equation (SV34) constructs a fixed finite-source current from a vacuum by a bounded finite-local parity tilt, followed by parity toggle and count resampling on finitely many edges. The bound is \(t^{-|F|}/g_A\) for \(\partial F=A\), with \(t=\tanh\beta_c\). The original double vacuum has only finite components; the bounded tilt preserves that event, and modifying finitely many edges joins only finitely many finite components. Thus \(K\) is finite almost surely. This is an adopted previous argument, not a new source-uniform estimate.

To determine \(S\) in a fixed cube, retain the first current's finite alphabet
\[
 0,\qquad\text{positive even},\qquad\text{odd},
\]
and the second current's positive support, together with the marked endpoints and crossing-edge data. A binary record of the union support alone does not determine the first current's odd component. On the event that \(K\) is inside the cube, the stated finite record does determine \(S\).

For each fixed cube, local finite-alphabet convergence is convergence of a finite distribution. The escape event from that cube is determined by a finite connection to its boundary. Its limiting probability tends to zero as the cube grows, by the just-established finiteness. Hence a finite-family truncation gives convergence in total variation of the finite native set law for each fixed source pair, and therefore for finite endpoint mixtures. The auxiliary vacuum is integrated out; the law of the first sourced current and its native set remains \(Q_w\).

If a proof uses two independent fixed finite-source currents, apply the same bounded local transformation to each current in an independent double vacuum. This direct twofold application of the earlier SV argument proves their union has only finite components. No growing-source uniform bound follows.

### 7.3 Averaging over the random set

For each fixed finite \(T\), Section 7.1 gives the limiting energy. For \(T\) lying in a fixed finite cube there are only finitely many possible sets. Thus the convergence is uniform over that finite family. The bounds
\[
 0\le\mathcal L_v(T)\le\mathcal P_v(T)\le V_v
\]
and the total-variation/tightness argument of Section 7.2 pass their expectations under \(Q_w\) to the limit. The same record argument passes the bounded hitting and collision probabilities. Alternatively one can combine the already selected NA infinite-law theorem with the just-passed deterministic hitting/prediction inequalities. Both orders preserve the same native law. Neither conditions spins on the sampled current record.

For (NP28) with fixed marked sources and a fixed finite hub window, the sums over the gluing pivot \(x\) also pass. The accepted three-dimensional infrared upper bound and
\(\mathscr B\le G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})\)
bound the product of the two kernels by a constant times \((1+|x|)^{-4}\) outside a fixed box. This is summable in dimension three. The finitely many remaining terms converge by finite-spin convergence and strict finite-marginal positivity. Complete component localization passes the terminal-partition masses. This argument retains the infinite pivot sum before introducing a growing source scale.

### 7.4 Nonnegative summable sources and then the scale limit

Now fix the source scale \(N\) and allow nonnegative \(\ell^1\) sources, including the original full Gaussian profile at that fixed real \(N\). Cut off source support using \(w^{(R)}=w\mathbf1_{\Lambda_R}\). Under the same full-domain current kernel, the ordered endpoint law for \(w^{(R)}\) is exactly the full \(w\)-endpoint law conditioned on both endpoints lying in \(\Lambda_R\). Its total-variation distance is
\[
 1-\frac{V_{w^{(R)}}}{V_w}\longrightarrow0.
\]
This preserves all ordered diagonal terms. Passing the current kernel cannot increase this distance. The same applies to augmented endpoint laws for \(v\).

For the target field, the deterministic bound
\[
 \|M_v-M_{v^{(R)}}\|_\infty
 \le\|v-v^{(R)}\|_1
\]
and the \(L^2\) contraction of either conditional expectation or orthogonal projection give convergence of \(\mathcal P_v(T)\) and \(\mathcal L_v(T)\) uniformly over all finite \(T\). For example the square-root energies differ by at most the displayed \(\ell^1\) tail. Their squares are bounded by \(V_v\le\|v\|_1^2\). The physical fourth moments also converge by the same deterministic tail bound. No infinite covariance inverse is introduced.

One may therefore first take the outer-volume limit at fixed finite support, then remove the source cutoffs under the same infinite current kernel, and only afterward let the source scale \(N\) vary. Equations (NP1), (NP14), and (NP15) hold for the original full summable source at every fixed real \(N\). Qualitative component finiteness follows for these source mixtures because each sampled ordered pair is finite. This is a countable mixture of fixed-pair results, not a uniform arm estimate.

## 8. What remains to make this useful for the original goal

The native prediction interface gives a precise sufficient lower-bound target:
\[
 \liminf_{N\to\infty}
 \frac{\mathbb E_{Q_{w_N}}
       F_{N,S}^{\mathsf T}G_S^{-1}F_{N,S}}{V_N}>0.
 \tag{NP30}
\]
The stronger full posterior version replaces the numerator by
\(\mathbb E_{Q_{w_N}}\mathcal P_{w_N}(S)\).
Either positive lower bound would yield a positive standardized fourth defect by (NP15). Since the normalized energies lie in \([0,1]\), an actual native positive-probability energy quantile would also suffice.

No such lower bound or quantile is proved here. The occupied-branch activity obtained in the previous batch does not by itself bound the geometry-dependent matrix \(G_S^{-1}\), the optimized energy, or the full posterior. A large number of branches can still have strongly redundant spin predictions. Likewise, the explicit improvement in (NP22) supplies no estimate forcing a macroscopic cancellation in (NP28).

The converse implication is proved: along any sequence with \(\delta_{w_N,w_N}\to0\), the mean normalized native linear and full posterior prediction energies both tend to zero, by (NP1). Establishing incompatibility between that conclusion and the actual critical native geometry remains an open research step. Even a positive fourth-defect result would still need to be combined with the separate uniqueness and conformal-covariance requirements of the original problem.

## 9. Verification record

This contribution used exact algebra and finite-law reconstruction. No new numerical tests were run. The defining current masses include zero-correlation, empty observed-set, repeated-mark, singleton, and distinct zero-correlation hub branches. All claims of positive semidefiniteness have an explicit finite-matrix proof and scope. Fresh peer source identities, both directions of the two different gluing ratios, the coefficient two in the terminal-partition sum, and the full derivative in (NP25) were retained.

The completed frozen contribution received the separately assigned non-author review linked above. The sole requested terminology correction is incorporated before NP15; the positive quantity is the negative standardized fourth cumulant. The review binds the full final canonical content as well as the frozen contribution. No original field-limit or conformal obligation is declared solved by this batch.
