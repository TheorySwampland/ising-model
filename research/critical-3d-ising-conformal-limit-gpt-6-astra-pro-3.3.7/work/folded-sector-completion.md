# Completion of the two conditional folded sign kernels

Unit **Ising 3.3.7**; batch **017**; 2026-10-12 UTC.
Mathematical contributors: **root / Lacia** and **audit_geometry**. Author: `audit_geometry`.
**Author v1; complete noncontributor review pending. The original problem remains OPEN.**

This is a close extension of [FE](folded-boundary-exhaustion.md), not a new boundary-comparison method. FE already proves disagreement-sector uniqueness and conditional sector independence. Here the same comparison, with symmetric positive shell fields and the opposite domain order, identifies its remaining actual agreement kernel as the unique free Gibbs kernel. No macroscopic positive response is obtained.

## 1. The precise agreement graph

Use exactly FE1–4's original critical free state \(\mu\), reflection \(\theta\), cubes \(\Omega_R\), upper half \(H\), plane \(P\), disagreement set \(D\), and its actual law \(\rho\). Put
\[
 K=H\cup P,\quad K_R=K\cap\Omega_R,\quad
 S(D)=(H\setminus D)\cup P,\quad S_R(D)=S(D)\cap K_R,
 \qquad
 r_z=\begin{cases}t_z,&z\in H,\\ \tau_z,&z\in P.\end{cases}
 \tag{FSC1}
\]
Thus \(r\) is zero on \(D\), has signs on \(S(D)\), and includes every plane spin. The fixed ambient agreement graph on \(K\) has only nearest-neighbor edges, with exponent couplings
\[
 J^t_{ij}=\begin{cases}
 \beta_c,&i,j\in P,\ i\sim j,\\
 2\beta_c,&i,j\in K,\ i\sim j,\ \{i,j\}\not\subset P,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{FSC2}
\]
Both upper-to-upper and upper-to-plane edges are doubled; plane-to-plane edges are counted once. This is precisely CC6, not a second unconditionally sampled Ising configuration or a squared plane marginal.

All radii below are integers \(R\ge2\). Define the deterministic worst exterior field on this ambient graph by
\[
 g_R(i)=\sum_{j\in K\setminus K_R}J^t_{ij}\quad(i\in K_R),
 \qquad g_R=0\quad\text{outside }K_R.
 \tag{FSC3}
\]
The geometry gives the explicit two cases
\[
 g_R(x)=2\beta_c\#\{y\in H\setminus H_R:y\sim x\}=2h_R(x)
 \quad(x\in H_R),\qquad
 g_R(p)=\beta_c\#\{p'\in P\setminus P_R:p'\sim p\}
 \quad(p\in P_R).
 \tag{FSC4}
\]
For an upper vertex adjacent to the plane, its plane neighbor is inside \(K_R\); it is an actual internal agreement edge and contributes no exterior field. For a plane vertex, its upper neighbor is also inside \(K_R\). In particular all nonzero fields in FSC3 lie in \(K_R\setminus K_{R-1}\). The flat side of the folded graph is not charged as an artificial exterior boundary.

For \(z\in K_R\), let
\[
 f^t_{R,z}(D)=
 \begin{cases}
 \langle s_z\rangle^{\mathrm f}_{S_R(D),J^t,g_R},&z\in S_R(D),\\
 0,&z\notin S_R(D).
 \end{cases}
 \tag{FSC5}
\]
This is a finite free-exterior Ising expectation with the explicitly specified nonnegative site fields. It depends only on \(D\cap H_R\). Introducing new vertices with their nonnegative fields and then adding nonnegative edges, exactly as in FE, proves that it increases with the agreement domain and hence **decreases** with \(D\). The absent-root value zero is included in this assertion.

## 2. The symmetric physical shell pays the agreement boundary

**Proposition.** For every \(z\in K_{R-1}\),
\[
 \boxed{\quad E_\rho f^t_{R,z}(D)\le m^+_{\Omega_{R-1}}(z).\quad}
 \tag{FSC6}
\]
The right side is the original physical \(\beta_c\) plus magnetization from FE4, including when \(z\in P\).

**Proof.** Start with the original free law \(\mu_L\) on \(\Omega_L\), where \(L>R\). Give each upper vertex \(x\) and its reflection the same physical field \(g_R(x)/2\), and give each plane vertex \(p\) the field \(g_R(p)\). The tilt exponent is exactly
\[
 \sum_{x\in H_R}\frac{g_R(x)}2(\sigma_x+\sigma_{\theta x})
   +\sum_{p\in P_R}g_R(p)\sigma_p
 =\sum_{z\in K_R}g_R(z)r_z.
 \tag{FSC7}
\]
All physical fields are nonnegative, reflection symmetric, and supported outside \(\Omega_{R-1}\). Denote the resulting normalized physical law by \(\mu^t_{L,R}\).

For a complete finite disagreement set \(A\subset H_L\), CC's exact fold gives base weight \(Z_q^0(A)Z_t^0(S_L(A))\), whereas FSC7 gives weight \(Z_q^0(A)Z_t^{g_R}(S_L(A))\). Thus the actual tilted set density relative to the base \(\rho_{0,L}\) is proportional to
\[
 T_R(A)=\frac{Z_t^{g_R}(S_L(A))}{Z_t^0(S_L(A))},\qquad
 \log T_R(A)=\int_0^1\sum_{i\in S_L(A)}g_R(i)
      \langle s_i\rangle^{\mathrm f}_{S_L(A),J^t,\lambda g_R}\,d\lambda.
 \tag{FSC8}
\]
Every old term in this integral increases when the agreement domain increases, by positive-field GKS; each added term is nonnegative. The ratio is one at zero field for each domain separately, so no isolated-vertex partition factor is omitted. Consequently \(T_R\), like \(f^t_{R,z}\), is decreasing in \(A\).

CC9's base FKG applies to two decreasing functions too: apply its increasing-function statement to their negatives. Hence, writing \(\rho^t_{L,R}\) for the actual tilted set law,
\[
 E_{\rho_{0,L}}f^t_{R,z}
 \le \frac{E_{\rho_{0,L}}(f^t_{R,z}T_R)}{E_{\rho_{0,L}}T_R}
 =E_{\rho^t_{L,R}}f^t_{R,z}
 \le E_{\mu^t_{L,R}}r_z.
 \tag{FSC9}
\]
The last step enlarges the agreement graph from \(S_R(A)\) to \(S_L(A)\) while retaining the same nonnegative fields, then uses the exact finite conditional sign law. It is valid at plane roots and is zero at absent upper roots. No FKG theorem for the tilted set law is assumed.

Reflection symmetry of FSC7 gives \(E r_z=E\sigma_z\) for an upper root; this equality is literal for a plane root. Conditional on the physical spins outside \(\Omega_{R-1}\), the inner-box law has zero field and the original coupling \(\beta_c\). Its boundary is at most all plus. Therefore
\[
 E_{\rho_{0,L}}f^t_{R,z}
 \le E_{\mu^t_{L,R}}r_z
 =E_{\mu^t_{L,R}}\sigma_z
 \le m^+_{\Omega_{R-1}}(z).
 \tag{FSC10}
\]
For fixed \(R,z\), the left side is the expectation of a bounded finite-membership cylinder function. First let \(L\to\infty\) in the original free law. This proves FSC6 for its actual \(\rho\); no infinite tilted state has to be identified. Only after this passage is the vanishing in FE4 used. \(\square\)

## 3. Almost-sure uniqueness on the agreement graph

For a fixed \(D\), let \(\nu^{t,+}_D,\nu^{t,-}_D\) be the maximal and minimal zero-field Gibbs states of the locally finite graph \(S(D)\) with couplings FSC2. Missing upper sites are embedded as zero. Their plus magnetization \(m_D^{t,+}(z)\) is nonnegative, and the minus state is its sign reversal. The standard finite plus/minus construction and comparison are exactly those used in FE Section 5; no translation invariance of the random graph is assumed.

In a DLR kernel on \(S_R(D)\), any actual exterior signs produce the field
\[
 b_i=\sum_{j\in S(D)\setminus K_R}J^t_{ij}r_j,
 \qquad |b_i|\le g_R(i).
 \tag{FSC11}
\]
Boundary monotonicity applied within \(\nu_D^{t,+}\) gives
\[
 0\le m_D^{t,+}(z)\le f^t_{R,z}(D),\qquad
 0\le E_\rho m_D^{t,+}(z)
 \le m^+_{\Omega_{R-1}}(z)\longrightarrow0
 \quad\text{for each fixed }z.
 \tag{FSC12}
\]
Measurability follows from finite plus-volume approximants, which depend only on finitely many membership bits, followed by their monotone limits. Take the countable intersection over \(z\in K\). For almost every actual \(D\), all these plus means are zero. In the plus/minus monotone coupling, their difference probability at every active site is \(m_D^{t,+}(z)=0\). The two configurations therefore agree almost surely on the entire countable graph. Since every Gibbs state lies between these extremal states, the agreement specification has a unique state, denoted \(\nu_D^t\).

On this full-probability set the free induced-graph kernels on \(S_R(D)\) converge locally to \(\nu_D^t\). Indeed compactness gives subsequential limits, finite range makes every such limit satisfy the same DLR specification, and uniqueness identifies all of them. Their cylinder limits give a measurable kernel; it may be set to the deterministic all-plus-on-\(S(D)\), zero-on-\(D\) kernel on the exceptional measurable null set. That arbitrary extension asserts no uniqueness or free-limit identity for exceptional \(D\).

## 4. Identification of the actual agreement law and the joint product

Let \(\mathcal Q=\sigma(q_x:x\in H)\), so \(\mathcal D\subset\mathcal Q\). Given \(\mathcal Q\) and the agreement signs outside \(K_R\), varying the finitely many active agreement pairs inside \(H_R\) and the plane spins inside \(P_R\) is an admissible finite physical DLR operation. Inactive upper pairs are fixed by \(q\). The exponent CC6 contains no cross-sector terms; the remaining relative weights are exactly the finite kernel on \(S_R(D)\), with couplings FSC2 and boundary field FSC11. This proves the agreement conditional specification directly, rather than assuming conditional free boundary.

Disintegration on the countable cylinder algebra and the uniqueness just proved yield
\[
 \operatorname{Law}_\mu(r\mid\mathcal Q)=\nu_D^t,
 \qquad
 \lambda_D:=\operatorname{Law}_\mu(r\mid\mathcal D)=\nu_D^t
 \quad\rho\text{-almost surely}.
 \tag{FSC13}
\]
The second equality is the tower property. Conditional identities first hold for finite cylinders; a monotone-class argument supplies their whole-field versions. In particular the actual \(\lambda_D\) appearing in FE27 has now been identified, rather than replaced by a chosen auxiliary state.

Intersect this agreement full-probability set with FE's disagreement uniqueness set. Write \(\nu_D^q\) for FE's unique zero-field state on \(D\) with coupling \(2\beta_c\). FE27 and FSC13 then give the exact original conditional law
\[
 \boxed{\quad
 \operatorname{Law}_\mu(q,r\mid D)=\nu_D^q\otimes\nu_D^t,
 \quad \rho\text{-almost surely},\qquad
 \mu=\int \rho(dD)\,\Psi_*(\nu_D^q\otimes\nu_D^t).
 \quad}
 \tag{FSC14}
\]
Here \(\Psi\) reconstructs the single physical configuration by
\(\sigma_x=r_x+q_x\), \(\sigma_{\theta x}=r_x-q_x\) for \(x\in H\), and \(\sigma_p=r_p\) on \(P\). Exactly one upper sector is active, so these are always signs. Both Gibbs kernels in FSC14 are their finite-free-induced-graph limits; \(\rho\) remains the actual physical disagreement law. No infinite partition-function formula for \(\rho\), independent-replica prior, current coloring, or new plane measure is asserted.

For clarity about locality, the same finite grand coupling as FE-B gives a useful fixed-target estimate. Let \(G(r_T)\) be bounded and real on a finite \(T\subset K_{R-1}\), with each upper coordinate in \(\{-1,0,1\}\) and each plane coordinate in \(\{-1,1\}\). Define \(\alpha_z(G)\) as its maximum change under a sign flip at \(z\), holding the other admissible coordinates and membership fixed, as in FE17. Let \(\nu^{t,\mathrm f}_{D,R}\) be the zero-field free kernel on \(S_R(D)\), with absent coordinates zero. Every field in FSC11 and the zero field lie between \(\pm g_R\), whose disagreement probability at \(z\) is \(f^t_{R,z}(D)\). For \(\rho\)-almost every \(D\), mixing the exterior kernel proves the first inequality below; averaging and FSC6 then give the second:
\[
 \left|\nu_D^t(G)-\nu^{t,\mathrm f}_{D,R}(G)\right|
 \le\sum_{z\in T}\alpha_z(G)f^t_{R,z}(D),\qquad
 E_\rho\left|\lambda_D(G)-\nu^{t,\mathrm f}_{D,R}(G)\right|
 \le\sum_{z\in T}\alpha_z(G)m^+_{\Omega_{R-1}}(z).
 \tag{FSC15}
\]
This reuses FE's arbitrary-function coupling, including its interval argument for nonmonotone functions. Empty support and constant functions give zero without division. Fixed-target convergence does not provide a rate uniform in growing \(T\), nor allow its oscillation sum to be suppressed.

## 5. A finite-FK-cluster version of the same conditional kernels

There is a further direct consequence, with its infinite-volume passage supplied here. Fix \(D\) in the common full-\(\rho\)-probability set from Section 4, and take either of its two active graphs \(G=(V,E)\). Its zero-field Ising state is unique and all its plus magnetizations are zero. Write \(J_e^*\) for its actual exponent couplings and
\[
 p_e=1-e^{-2J_e^*}.
 \tag{FSC16}
\]
Thus disagreement edges and agreement HH/HP edges use \(1-e^{-4\beta_c}\), while agreement PP edges use \(1-e^{-2\beta_c}\). These are edge parameters on the actual induced active graph, not an additional physical current or an independent two-replica prior.

Let \(V_n=V\cap K_n\). For finite plus boundary, retain every graph edge meeting \(V_n\) and identify all its exterior endpoints as one plus ghost; parallel edges retain their individual labels and parameters. Finite Edwards–Sokal expansion gives the wired FK weight proportional to
\(\prod_e p_e^{\eta_e}(1-p_e)^{1-\eta_e}2^{k_0(\eta)}\), where \(k_0\) counts open components not containing the ghost, including isolated interior vertices. Indeed
\(e^{Jss'}=e^J[(1-p)+p\mathbf1_{\{s=s'\}}]\); summing each non-ghost component's common sign gives its factor two, while the ghost sign is fixed plus. Consequently
\[
 \langle s_x\rangle^+_{G,V_n}
 =\phi_n^{\rm w}(x\leftrightarrow V\setminus V_n),\qquad x\in V_n.
 \tag{FSC17}
\]
The event on the right stops at the first actual crossing edge. The ghost identification does not insert any edge inside \(V_n\).

The finite FK boundary comparisons used next can be checked directly. Conditional on all other edge states and a boundary partition, an edge opens with probability \(p_e\) if its endpoints are already connected and with probability \(p_e/[p_e+2(1-p_e)]\) otherwise. Both the edge configuration and additional boundary identifications increase this probability. Common-uniform edge updates therefore give finite ferromagnetic FK monotonicity. Conditioning outside a smaller domain induces a partition between the free and fully wired partitions, which gives domain monotonicity as well.

Extend \(\phi_n^{\rm w}\) to all original edges by setting edges with both endpoints outside \(V_n\) open. The wired boundary still means the explicit exterior identification above, even if that exterior graph is disconnected. These extended laws decrease with \(n\): on the smaller domain every induced exterior partition is dominated by the fully wired one, and its remaining exterior edges were all set open. Applying the finite monotone coupling and then compactness on countably many edge coordinates gives a simultaneous coupling
\(\eta_{n+1}^{\rm w}\le\eta_n^{\rm w}\), with coordinatewise limit \(\eta^{\rm w}\) and canonical wired law \(\phi^{\rm w}\).

For a fixed active root \(x\), start at an \(n\) containing it and let
\(A_n=\{x\leftrightarrow V\setminus V_n\text{ in }\eta_n^{\rm w}\}\).
These events decrease. Their intersection is exactly the event that \(x\) has an infinite component in \(\eta^{\rm w}\). To verify the nontrivial implication, fix \(m\). On every \(A_n\), \(n\ge m\), there is also an open path to \(V\setminus V_m\). The latter event depends only on the finitely many edges meeting \(V_m\), by stopping at its first exit. Coordinatewise convergence therefore gives that exit in \(\eta^{\rm w}\). This holds for every \(m\), so the component is infinite. Conversely an infinite limit component supplies every \(A_n\), since the limit edge set is contained in all the earlier ones. Thus
\[
 \phi^{\rm w}(x\leftrightarrow\infty)
 =\lim_n\phi_n^{\rm w}(A_n)
 =\lim_n\langle s_x\rangle^+_{G,V_n}=0.
 \tag{FSC18}
\]
Here \(\phi_n^{\rm w}(A_n)\) denotes the marginal probability of the displayed finite exit event. The equality uses nested events in this explicit coupling, not an unproved interchange of a global connection event with local weak convergence.

The finite free FK laws on \(E(V_n)\), extended with closed exterior edges, increase with \(n\) by the same finite boundary comparison and are dominated by the extended wired laws. Their canonical limit \(\phi^{\rm f}\) is dominated by \(\phi^{\rm w}\), so it also has no infinite component. Taking a countable union over roots proves that every component is finite almost surely under either canonical law. Empty graphs and finite components give the same statement trivially.

In fact the two canonical edge laws coincide here. For any fixed finite set of edges, all their endpoints eventually lie in \(V_n\). In finite Edwards–Sokal, conditional on these endpoint spins their edge states are independent with probabilities \(p_e\mathbf1_{\{s_i=s_j\}}\). Both the free and plus spin laws converge to the same unique \(\nu_G\); hence their edge marginals converge to the same value on every finite edge cylinder. Therefore
\[
 \phi^{\rm f}=\phi^{\rm w}=:\phi_G,
 \qquad \phi_G(\text{every open component is finite})=1.
 \tag{FSC19}
\]
This comparison only uses the established spin uniqueness and the local finite ES kernel. It does not assume an infinite-volume ES identity before proving FSC18.

To recover the sign kernel, assign independent fair signs to all complete components of a \(\phi_G\) sample. This is measurable: enumerate vertices in a fixed order, label each component by its least vertex, and use a countable independent sign sequence. Connectivity is a countable union of finite-path events. For a finite list of roots, every specified tuple of finite complete components is a finite edge-cylinder event, because it fixes finite internal connections and closure of finitely many incident exterior edges. These atom probabilities converge from the finite free FK laws. Their limiting masses sum to one by FSC19; on the countable tuple space this proves total-variation convergence (retain finitely many atoms of total mass arbitrarily close to one). Conditional fair coloring of the complete root components thus passes from finite ES. Its spin marginal is the finite-free spin limit \(\nu_G\). This supplies the entire infinite coloring kernel, rather than inferring it from a bare connection limit.

For almost every \(D\), apply this separately to \(G_D^q\) and \(G_D^t\). Their free FK laws are measurable kernels of \(D\), since each finite-volume edge-cylinder probability is a measurable function of finitely many membership bits, and its limit has just been identified. Arbitrary closed-edge kernels may be assigned on the exceptional measurable null set. It follows that the following experiment gives **exactly the original physical law**:
\[
 D\sim\rho;\qquad
 \eta^q\sim\phi_{G_D^q},\quad\eta^t\sim\phi_{G_D^t}
 \text{ independently conditional on }D;\qquad
 q,r=\text{independent fair component colorings};\qquad
 \sigma=\Psi(q,r).
 \tag{FSC20}
\]
Missing sector vertices have value zero, as in FSC14. Conditional FK components are finite; the site-induced graphs \(D\) and \(S(D)\) themselves may have infinite components. This distinction is essential. FSC18–20 give no uniform growing-root cluster tail, reveal radius, source-weighted connection lower bound or fourth-deficit amplitude.

## 6. Scope, sources and the size of this extension

The mathematical inputs are [FE](folded-boundary-exhaustion.md), final author v2, blob `472d046e9bea742c81ca75decdf775766e6328f4`, with its complete noncontributor [review](review-folded-boundary-exhaustion.md), blob `0384c53cbac44f8f30c4db7947c8de780c244759`, and actual author acceptance; and [CC](conditional-cumulant.md), blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`, for the exact finite physical fold and base domain FKG. FE4's critical plus-magnetization input and its ADS attribution are inherited unchanged; no new external theorem or critical rate is imported. Section 5 gives its required finite ES expansion, finite FK comparisons and infinite passage explicitly. ES, attractive FK updates and the countable complete-cluster passage are classical or already used in the credited coupling sources, not new methods. This author contributed to FE and therefore does not supply its independent vote or an independent vote on this extension.

The author checked the following adjacent scopes before writing this note. The detailed actual reading record is in [the author handoff](../msg/folded-sector-completion.md).

* **IF** already proves uniqueness for arbitrary deterministic induced subgraphs with fixed complementary spins at the original \(\beta_c\), as well as the actual infinite-plane product. This strong old result and the PD/IHR ancestry retained in FE remain credited. It does not directly replace FSC2's doubled edges by original-coupling edges.
* **CCS/CFK in Ising 3.3.6** already give the finite conditional overlap graphs, original current-to-colored-FK outputs and their specified complete critical construction. Their reference contains two independent original replicas; their source-weighted outputs and colored components are not the physical reflection set law \(\rho\). Those substantial existing completion results are not being rediscovered or renamed here.
* **SSG/LTS in Ising 3.3.3** keep that actual current/replica joint and its physical source density distinct from fresh terminal spins. The portions read do not authorize substituting that prior for FSC14. The older Dobrushin folded-current note concerns a different pinned law and a random domain formed from current boundary components, not the site set in FE2.

These are assessments of the actual sections read, not a full audit of all earlier proofs or a repository-wide priority claim. Empty indexed searches add no evidence of absence. The core comparison FSC8–12 is the agreement-side continuation of the **same FE proof**. Its narrow added conclusion is the explicit identification of the remaining kernel in FE27, with the standard finite-FK-cluster representation now made precise for these physical folded kernels; the product independence itself was already paid by FE. Root proposed the FK consequence after the first unfrozen sector-only draft; `audit_geometry` wrote and checked the finite-volume coupling and component passage. This extension should not be represented as an independent method or as a second solution of the reveal-residual problem.

No assertion is made for every deterministic \(D\), for absence of infinite site-induced components of either sector, or for a growing-scale mixing rate. The original positive normalized macroscopic response, fixed pure-power full-real-mesh limit, non-Gaussianity, OS/clustering and complete Möbius/SCT covariance remain unproved. No mathematical program, simulation, enumeration, CAS or old checker was run. Only this new author manuscript and its handoff were written; no batch016 frozen file or other unit was edited.
