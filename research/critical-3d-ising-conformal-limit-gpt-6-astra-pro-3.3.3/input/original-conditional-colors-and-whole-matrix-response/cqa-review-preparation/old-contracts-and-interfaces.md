# Old contracts and initial conditional-color interfaces

Ising 3.3.3. Prepared by /root/blc_adoption_recovery before receiving any next candidate. This is a reading and contract note, not a proposed candidate proof, a candidate review or a preassigned verdict. Exact source labels, paths and reading depths are in [source-specification.json](source-specification.json), with direct identities in [direct-source-verification.json](direct-source-verification.json). The original problem remains OPEN.

## 1. Original variables and the distinct probability laws

Start with the finite free zero-field ferromagnet, finite positive original couplings and nonzero nonnegative source \(w\). Write \(M_w=\sum_z w_z\sigma_z\), \(V=E M_w^2>0\), and \(\delta=(3V^2-E M_w^4)/(2V^2)\). Each ordered pair prior is \(w_aw_bG(a,b)/V\). The generating and target priors are independent before currents are sampled; repeated physical labels remain even when symmetric-difference sources cancel. All scales and densities retain original \(V\), and a deleted-graph variance does not silently replace that normalizer. [GCV3; LTS1; QPE1–5; CFK]

Let \(N=n_1+n_2\) be the actual integer-current union, with first source \(a\triangle b\), second vacuum and their original factorial weights. Let \(q\) be constant on each complete positive-support component of \(N\). Let \(\Omega\) be the augmented graph and let \(\epsilon_C\) be the first-spin sign on an augmented component. Then \(\sigma^1=\epsilon_C\) and \(\sigma^2=q_C\epsilon_C\) there. Raw and augmented components are different partitions; every isolated or zero-source-weight component still exists in the kernel. [CFK; RPF; GCV §2; QPE §2]

| Law and conditioning | Exact old conditional statement | Boundary |
| --- | --- | --- |
| Actual original current experiment, full pre-color integers and marks fixed | Raw \(N\)-component colors are independent fair signs; original equal-color augmentation uses \(1-e^{-2J_e}\); augmented first signs are independent fair signs. | It is not a statement that augmented-component colors are independent after \(\Omega\) is known. |
| Unweighted base \(\mathcal B\), both physical replicas fixed | Eligible edges are those on which both replicas agree; their open states are independent with probability \(1-e^{-4J_e}\). | This is a disintegration under the unweighted base, not under a source- or selection-biased law. |
| Unweighted base on a finite graph, full overlap \(q\) fixed | First spins have interaction \(2J_e\) on the \(q\)-agreement graph; the associated free FK law has cluster weight two and parameter \(1-e^{-4J_e}\). | Conditioning only on \(q\) does not make these FK edges independent. This finite identity does not select an infinite random-domain Gibbs state. |
| Unweighted base, complete \((q,\Omega)\) fixed | First-spin signs on distinct augmented components are independent and fair; second signs use the same first signs multiplied by fixed \(q_C\). | The two replicas are not conditionally independent here, although their unweighted physical marginals are independent. |

The table follows the explicit CFK kernel and GCV4–7/LTS2–5 with their complete paired reviews. In the homogeneous original completion, genuine queried double-even padding has the additional parameter \(p_{\rm D}=\tanh^2J\); it is neither of the two augmentation/FK parameters. RPF's specific parity measurability cannot be replaced by generic predictability or a richer integer conditioning field.

## 2. The three fields and their actual density projections

Put \(\mathscr Q=\sigma(q)\), \(\mathscr G=\sigma(q,\Omega)\), and \(\mathscr S=\sigma(\sigma^1,\sigma^2)\) in the unweighted base. Both larger fields contain \(\mathscr Q\); they are not assumed nested with one another. With \(W_C=\sum_{z\in C}w_z\), set
\[
 H=\frac{(M_w^1)^2+(M_w^2)^2}{2V},\qquad
 \rho=\frac{\sum_CW_C^2}{V},\qquad
 m=E_{\mathcal B}[\rho\mid\mathscr Q],\qquad
 h=E_{\mathcal B}[\rho\mid\mathscr S].
\]
The full-field first-sign calculation gives \(\rho=E_{\mathcal B}[H\mid\mathscr G]\), and hence \(m=E_{\mathcal B}[H\mid\mathscr Q]\). It does not give \(h=H\). [BFV4–6; GCV5–7; LTS3–5 and paired reviews]

After hiding original generating marks and currents, the unselected colored output is \(\rho\mathcal B\), its overlap projection is \(m\mu_q\), and its physical-spin projection is \(h\eta\), where \(\eta\) is the product of the two original Ising laws. These are output densities, not Radon–Nikodym formulas on the complete integer-current space. The independent target prior sums to one only in the appropriate unselected marginals. A current-dependent completed \(j\) cannot be removed by invoking those marginals. [CFK F7–11; GCV5; LTS §1; QPE §§1,3]

Consequently, any conditional expectation after source bias must retain the corresponding conditional density normalization. The source and base conditional laws of \(\Omega\) given \(q\) cannot simply be identified. The old GCV comparison makes that distinction explicit; no fresh conditional law or observer is supplied by it.

## 3. Original colored variance and what small Binder deficit does not imply

Write \(v=\operatorname{Var}_{\mathcal B}\rho\), \(a=\operatorname{Var}_{\mathcal B}m\), \(v_{\rm spin}=\operatorname{Var}_\eta h\), \(d=V^{-1}\sum_Cq_CW_C^2\), and \(T_4=V^{-2}\sum_CW_C^4\). The actual complete-field identities are
\[
 E\rho=Em=EH=1,\quad EH^2=2-\delta,\quad
 0\le a\le v_{\rm spin}\le v\le1-\delta,\quad E\rho^k\le k!,
\]
\[
 E d^2=v+\delta,\qquad ET_4=\tfrac32v+\delta,\qquad
 E(H-\rho)^2=1-\delta-v.
\]
The factorial ceiling is proved on the full field by conditional Jensen from the two physical replicas and the ordinary nonnegative-source Wick bound. It is not obtained by lifting a smaller-field estimate. In the four-sign expansion, the all-equal component term is counted three times by pairings and two copies must be subtracted; this retains all diagonal and singleton terms. [BFV5–6,14–15; GCV6–7; QPE6,18 and full reviews]

GCV's declared finite complete-graph family has \(\delta_n\to0\), \(a_n\to0\), but \(v_n\to1\). Its couplings shrink with growing degree, its limit uses integer graph size, and its Gaussian-source variant is a finite restriction. Thus the old result excludes a universal finite-ferromagnet implication from Binder or overlap-density collapse to complete colored-variance collapse. It does not disprove a geometry-specific critical nearest-neighbor statement. Its external random-graph theorem remains an explicitly credited old source input, not a primary proof newly read in this preparation. [GCV1–2,8–22 and complete review]

The root-route, bounded-pool and full-field quantities also remain different. BFV's upper root certificate does not reverse a sufficient lower comparison with the full pool. P64's energy bound depends on \(s=v+\delta\), not on \(\delta\) alone. A positive unselected density distance or even-energy response does not establish the original odd-in-each-replica \(U=M_1M_2/V\) response under the actual selector. [BFV §§6–8; LTS §8; QPE7–8]

## 4. The conditional local score already available in LTS

For deterministic real coefficients \(c_e\) on finitely many original edges, let \(E_c=\sum_e c_e\sigma_u\sigma_v\), \(L_c=E_c(\sigma^1)+E_c(\sigma^2)\), \(\tau_c=\operatorname{Var}_\mu E_c\), and \(D_c=\operatorname{Cov}_\mu(M_w^2,E_c)/V\). With \(p_e=1-e^{-4J_e}\), the old local statistic is
\[
 T_c=\sum_ec_e\{4\omega_e/p_e-2\,1_{\{q_u=q_v\}}\}.
\]
The four edge-sign cases give \(E[T_c\mid\mathscr S]=L_c\). Its centered noise \(N_c=T_c-L_c\) has zero conditional mean, while
\[
 E N_c^2=4Q_c,\quad \operatorname{Var}T_c=2\tau_c+4Q_c,\quad
 Q_c=\sum_ec_e^2\frac{1-p_e}{p_e}(1+g_e)^2.
\]
No unconditional independence of \(N_c\) from the spins is asserted. [LTS6–8,13–15; review §§2–3]

LTS uses a bounded finite-edge tilt at fixed source, not a whole-lattice temperature shift. Its full likelihood is \(\mathscr G\)-measurable. Dividing it by its actual \(\mathscr Q\)-conditional mean before differentiating gives the conditional score \(T_c-u_c\), \(u_c=E[T_c\mid\mathscr Q]\). Bounded local derivatives and a conditional denominator bounded away from zero justify a common almost-sure version. This statement applies directly on the established critical joint and does not require a new random-domain free-state identification. [LTS9–12 and review §3]

The centered covariance retains its correction:
\[
 \operatorname{Cov}(\rho-m,T_c-u_c)=D_c-\operatorname{Cov}(m,u_c).
\]
Likewise the physical-source transfer retains the projection loss
\[
 D_c-\Delta_c^{\rm spin}=\operatorname{Cov}(\rho-h,N_c),\qquad
 |D_c-\Delta_c^{\rm spin}|\le2\sqrt{Q_c(v-v_{\rm spin})}.
\]
These terms cannot be erased by color symmetry. Fixed-degree spatial counting pays \(Q_{c_R}=O(R^3)\) for the specified deterministic windows; it pays neither a normalized thermal lower bound nor super-volume energy variance. Every positive floor in LTS27–29 still requires its explicit same-family hypothesis. [LTS17–29 and complete review]

## 5. P64's global phases without augmented-color independence

P64 allows \(0\le j\le B\) measurable in the full pre-color data \(\mathscr D\), including marks, integers and ordinary record. Conditioning on that entire field keeps \(j\) fixed. It does not permit a density chosen from the subsequent colors, first signs or Gaussian noises. The actual gate \(W_E/\lambda\le L\) is record- and observer-measurable; it does not alter the original source law or pool. [QPE1–4 and review §3]

Let \(C_0\) contain the marked root. Simultaneous reversal of every raw color preserves all equal-color eligibility and the actual augmentation coins, so it preserves \(\Omega\) and every relative color \(q_Cq_{C_0}\). Given complete \(\mathscr D\), relative colors and \(\Omega\), the global raw-color phase remains fair. Given \(\mathscr D,q,\Omega\), the first signs are independent fair signs; revealing all ratios \(\epsilon_C\epsilon_{C_0}\) leaves the root first phase fair. The two resulting global physical phases are independent fair signs, with all four choices equally likely. This is the exact P64 symmetry, not independent augmented-component \(q_C\)'s conditional on \(\Omega\). [QPE11–13; review §5]

P64's diagonal and off-diagonal target estimates use two different upper enlargements in the same \(L^2\) space. Their union is not an allowed shortcut: the field revealing absolute \(q\) reveals the diagonal \(d\) and removes its two-channel weak-strength payment. The actual original observer remains the ordinary record and the original pool Gaussian channels. [QPE9–17; review §§5–6]

Its whole bounded-pool theorem is
\[
 {\cal E}_{j,L}(\alpha)\le B\alpha^2L^2(1+2\sqrt3)^2f(v+\delta),
 \quad f(x)=x[1+2\log(96/x)],\quad f(0)=0.
\]
This is an upper bound. Gate removal keeps an explicit unscaled tail cost which cannot be divided by \(\alpha_R^2\) for free. P64's additional full-versus-pool statement uses the separately published P63 lower premise and remains conditional; P63 and its primary sources were not newly read here. [QPE7–8,18–22 and complete review]

## 6. Complete critical construction and initial interfaces to audit later

The inherited CFK contract first fixes physical marks and a finite source, then takes outer free boxes using complete current components, both internal integer arrays and full zero boundaries, with the stated separate colored-FK nonpercolation/component input. Cylinder convergence alone does not pass complete connectivity. Fixed marked source sectors use their actual positive prior masses, without a bound uniform over arbitrarily rare marks. Needed base colored components and the physical-sign kernel are accounted for separately. [CFK main/review; BFV §9; LTS §7; QPE §6]

A fixed finite hole can be treated by positive finite-edge zero conditioning and the same colors/coins; this is not stochastic domain monotonicity for raw currents or a tail rate uniform in growing random holes. At each fixed real \(R\), the full original Gaussian source is summable. Complete cluster-mass polynomials and spin sums have bounds in terms of \(W_R,V_R\), and the two original priors have retained mass \((V_{w1_A}/V_w)^2\to1\) under a common finite source truncation. Actual selectors and thresholds are defined on the completed limiting law, not passed through an assumed continuity of adaptive thresholds. Only afterwards may the stipulated real-scale family vary. [CFK F15–23; RPF complete proof; BFV §9; LTS §7; QPE §6]

P64's global phase argument extends from finite collections of relative coordinates to their generated countable field; the full current configuration space is a countable product, not a countable set. These contracts neither construct nor prove uniqueness of an arbitrary infinite conditional allocation/random-domain Gibbs law. LTS deliberately avoids that extra identification.

The following are initial old-contract interfaces, not allegations about an unseen candidate:

- A conditional formula must name the probability, the complete conditioned sigma-field and its source/selection normalization.
- Raw-color independence, base independent physical-spin coins, and global phase fairness have different hypotheses; none is a substitute for the others.
- Conditioning on an entire infinite derived field needs the actual disintegration of the constructed joint; a finite conditional formula alone supplies neither its state selection nor uniqueness.
- A larger information field can reveal the target or change the conditional color law. Actual observer legality and upper-bound-only enlargements must be distinguished.
- Source bias, the correlated pre-color density and both original priors must survive until a justified conditional average or stated inequality removes them.
- Small Binder deficit or small coloring-only variance is insufficient, in general, for small complete colored variance. A prescribed-geometry claim needs its own paid input.
- Fixed-source completeness does not supply a growing-source tail, a thermal-response floor, a positive selected-pool coefficient or a common scale family.

No next-candidate formula, proof or verdict is contained in this preparation. All original normalization, field-limit, non-Gaussianity and conformal obligations remain OPEN.

