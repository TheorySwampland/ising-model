# Actual obstacle loss bounded by conditional FK wiring and a vanishing cavity fee

Unit **Ising 3.3.10**, batch **37**, 2026-10-12 UTC. **Adopted after one complete noncontributor independent review: scoped PASS; zero mathematical R1. Publication pending.** Formation contributors: **/root** and **/root/native_response_continuation**; the latter wrote this manuscript. Both contributors have actually received and accepted the complete review and handoff. Neither contributor supplies an independent vote. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The original model and the exact comparison obtained

Let \(E\) be all nearest-neighbor bonds of \(\mathbb Z^3\), at the original zero-field Ising critical inverse temperature \(\beta_c\), with unit couplings. Put \(t=\tanh\beta_c\in(0,1)\). For an induced retained vertex set \(D\), \(G_D(x,y)\) is its actual infinite-volume free Ising two-point function, extended by zero when an endpoint is absent. For a spanning retained edge graph \(H\), the same letter \(G_H\) denotes its free two-point function with every vertex retained. These conventions agree on sources vanishing at the deleted vertices.

For every deterministic nonnegative nonzero \(w\in\ell^1(\mathbb Z^3)\), write
\[
 W=\sum_xw_x,\qquad
 G_H(v,z)=\sum_{x,y}v_xz_yG_H(x,y),\qquad
 V_w(D)=G_D(w,w),\qquad V_w=G_E(w,w).
 \tag{CWC1}
\]
Here and below a quadratic sum uses ordered pairs and retains the diagonal. In particular \(0<V_w\le W^2\). The full original Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) is allowed at every fixed real \(R\); its source and its normalizer \(V_{w_R}\) are not changed.

The probe is the actual **ordinary** obstacle marginal. With \(g=(-\Delta)^{-1}\) for jump rate one on every directed nearest-neighbor bond, \(\gamma=g(0)\), and capacity defined by reciprocal least \(g\)-energy of a nonnegative probability charge,
\[
 P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)}
 \quad(F\text{ finite}),\qquad
 A_w(u)=\frac{\mathbb E V_w(\mathbb Z^3\setminus\mathcal O^u)}{V_w}.
 \tag{CWC2}
\]
The expectation here is over the unchanged obstacle law. No common trajectory process over intensities is needed. Let
\[
 \theta(u)=P(0\text{ belongs to some infinite component of }
                    \mathbb Z^3\setminus\mathcal O^u),\qquad
 \epsilon(u)=2[1-\theta(u)]+2[1-e^{-u/\gamma}].
 \tag{CWC3}
\]
Section 6 verifies from a classical primary theorem, the exact normalization and an elementary union coupling that \(\epsilon(u)\to0\) as \(u\downarrow0\).

For each finite truncation \(O_N=\mathcal O^u\cap Q_N\), Sections 2–5 define two genuine conditional FK increments \(C^P_N(w,u)\) and \(C^J_N(w,u)\) in that truncation's actual retained graph, with the same retained source \(z_N=w\mathbf1_{O_N^c}\). The first conditions a finite local repair set to be open; the second conditions the full-vacuum restriction density to attain its maximum. Both conditional denominators are positive for each finite \(N\). Put
\[
 \mathfrak W_w(u)=
   \liminf_{N\to\infty}
   \frac{\mathbb E\min\{C^P_N(w,u),C^J_N(w,u)\}}{V_w}.
 \tag{CWC4}
\]
This is a scalar liminf **after** the obstacle expectation, at each fixed \(w,u\). It does not define a conditional law for an infinite all-open event.

The main comparison proved below is
\[
 \boxed{\quad
 0\le 1-A_w(u)\le\mathfrak W_w(u)+\epsilon(u).
 \quad}
 \tag{CWC5}
\]
Also, for the actual cumulative retained-endpoint response measure of [ORM27][ORM],
\[
 0\le\frac{\mathcal I_w(u)}{V_w}
       \le1-A_w(u)\le\mathfrak W_w(u)+\epsilon(u).
 \tag{CWC6}
\]
No Gaussian amplitude or susceptibility exponent enters these bounds. Their direction is an **upper comparison**: a macroscopic true loss requires a nonvanishing conditional budget, but positivity of that budget alone does not prove a positive true loss. Neither the needed scale estimate on \(\mathfrak W_w\) nor the original scaling limit is proved here.

## 2. Finite deletion, the actual vacuum weights and a common repair set

First take a finite free zero-field graph with homogeneous inverse temperature \(\beta>0\); set \(t=\tanh\beta\) in this finite discussion. Fix \(K\) in its edge set, retain all vertices, and put \(H=E\setminus K\). Its actual free \(q=2\) FK measure is \(\phi_H\), with bond parameter \(p=1-e^{-2\beta}\). For a finite even vertex set \(A\), let \(I_A(\omega)\) be the indicator that every \(H\)-open cluster contains an even number of \(A\) points. For a nonnegative summable source,
\[
 \mathsf S_H(\omega;z)=
       \sum_{x,y}z_xz_y\mathbf1_{\{x\leftrightarrow_H y\}},
 \qquad 0\le\mathsf S_H\le\|z\|_1^2,\qquad
 \phi_H\mathsf S_H=G_H(z,z).
 \tag{CWC7}
\]

For \(B\subset K\), \(\partial B\) denotes its odd-degree vertex set. Call \(B\) **feasible** if a finite edge set \(F\subset H\) satisfies \(\partial F=\partial B\). Equivalently, \(\partial B\) has even cardinality in every deterministic component of \(H\). Indeed necessity is the component handshaking identity; sufficiency follows by pairing the finitely many marks in each component and taking the symmetric difference of finite connecting paths. The FK all-even probability
\(g_A=\phi_H(I_A)\) is positive exactly for such feasible boundary sets. A finite repair can be required open with positive probability; conversely an all-even open-cluster partition gives finite pairing paths.

The parity-set restriction of the actual full vacuum current and the actual \(H\)-edge marginal \(\psi_K\) of the full FK measure satisfy
\[
 \begin{split}
 D_K(\omega)&=\sum_{B\subset K}t^{|B|}I_{\partial B}(\omega),
       &Z_K&=\phi_HD_K\ge1,\\
 q_K(B)&=\frac{t^{|B|}g_{\partial B}}{Z_K},
       &d\psi_K&=\frac{D_K}{Z_K}\,d\phi_H.
 \end{split}
 \tag{CWC8}
\]
These are the fixed-\(K\) identities in [GR42][GR]. Here is their finite verification. The zero-source even-edge law weights an even set by \(t\) to its cardinality. Restricting that set to \(K\) leaves an \(H\)-edge set with boundary \(\partial B\), whose partition sum divided by the zero-source \(H\)-sum is the Ising expectation \(\langle\sigma_{\partial B}\rangle_H=g_{\partial B}\). This gives \(q_K\), including its actual \(g_{\partial B}\) weight and the full normalizer.

For the FK identity, start from the Edwards–Sokal joint law on \(H\) and expand the missing-edge spin factor
\(\prod_{e\in K}e^{\beta\sigma_{e^-}\sigma_{e^+}}
 =(\cosh\beta)^{|K|}\sum_{B\subset K}t^{|B|}\sigma_{\partial B}\).
Given the \(H\)-open clusters, independent symmetric cluster colors have expectation \(I_{\partial B}\). Integrating their colors gives \(D_K\); the common \(\cosh\) factor cancels. This produces the actual restriction of the full FK law, not an arbitrarily tilted associated measure.

Write
\[
 \mathcal B_K=\{B\subset K:B\text{ feasible}\},\qquad
 d_K=\sum_{B\in\mathcal B_K}t^{|B|}.
 \tag{CWC9}
\]
Infeasible indicators vanish identically. Thus \(1\le D_K\le d_K\), and every coefficient for a feasible label is strictly positive.

### 2.1 The explicit local repair in the full cubic ambient graph

Return to the full cubic \(E\) at \(\beta_c\) and finite \(K\). Use exactly the [LP43][LP] set
\[
 P(K)=\bigcup_{\substack{Q\text{ elementary coordinate plaquette}\\
                         \partial_2Q\cap K\ne\varnothing}}
                 (\partial_2Q\setminus K).
 \tag{CWC10}
\]
Here \(\partial_2Q\) is the four-edge boundary. This deterministic set is contained in \(H\), has at most \(12|K|\) edges, and its vertices lie within graph distance one of \(V(K)\): every edge belongs to four elementary plaquettes, each contributing at most three other edges.

For completeness, it repairs **every** feasible label. A finite cycle in the cubic lattice is the mod-two boundary of a finite plaquette collection. To see the finite filling directly, decompose a finite even edge set into closed walks. In a walk word, commute steps in different coordinate directions, each interchange adding the boundary of one elementary plaquette. Grouping directions leaves opposite steps that cancel in pairs; the closed walk has zero net displacement in each coordinate. All manipulations are finite, so their plaquette boundaries give the original cycle over \(\mathbb F_2\).

For feasible \(B\), choose a finite \(H\)-repair \(F_0\). Then \(B\mathbin{\triangle}F_0\) is a finite cycle, with some finite plaquette filling. Keep only the plaquettes of that filling whose boundary meets \(K\), and call their mod-two boundary \(C\). The discarded plaquettes have no \(K\)-edges, so \(C\cap K=B\). Since \(\partial C=\varnothing\), the set \(F=C\setminus K\subset P(K)\) satisfies \(\partial F=\partial B\). This proves the complete-label repair property without optimizing after observing a fresh FK configuration.

In any sufficiently large free box containing \(K\) and \(P(K)\), global feasibility and box feasibility agree: a box-feasible label is globally feasible, and every global label has the \(P(K)\)-repair inside that box. The support \(\mathcal B_K\) and \(d_K\) are therefore already fixed. The local size estimate belongs to the full cubic ambient graph. For a different ambient graph a common finite repair set may still be used, but CWC10's radius and cardinality bound require a separate proof there.

### 2.2 Fixed-\(K\) passage to the actual infinite free laws

The identities CWC8 remain valid for the canonical infinite free laws with fixed finite \(K\). One may use GR42's explicit finite-partition passage, or argue as follows. Couple increasing free-box FK laws monotonically after padding exterior edges closed. For each finite mark set \(A\), the event \(I_A\) means that its points can be paired by finitely many finite open paths; it is an increasing union of finite-path cylinder events. Hence the corresponding \(I_A\)'s, and the finite sum \(D_K\), converge under the monotone coupling. Their values are bounded by \(d_K\).

Finite cylinder observables converge under this coupling, so the finite density identity passes by bounded convergence. Such cylinders determine the infinite \(H\)-edge marginal of the actual full FK measure. The same finite label sum gives the fixed-\(K\) vacuum restriction probabilities. This passage neither takes a growing obstacle limit nor changes the original \(q_K\) law.

## 3. Two legitimate conditional upper increments

Let
\[
 \mathsf Q_K=\{\text{all edges of }P(K)\text{ are open}\},\qquad
 \mathsf J_K=\{D_K=d_K\}.
 \tag{CWC11}
\]
If \(K\) or \(P(K)\) is empty, use the all-open event of the empty set as the whole space. The free FK conditional open probability of a bond is between \(t=p/(2-p)\) and \(p\). Successively requiring the finitely many \(P(K)\) edges to be open therefore gives
\[
 \phi_H(\mathsf Q_K)\ge t^{|P(K)|}>0,\qquad
 \mathsf Q_K\subseteq\mathsf J_K.
 \tag{CWC12}
\]
No edge independence is assumed. The same bound holds after the fixed free-volume limit because \(\mathsf Q_K\) is a fixed cylinder.

On \(\mathsf Q_K\), every feasible boundary has its prescribed repair already open, so all its indicators equal one. Conversely, since the feasible coefficients in CWC9 are positive, \(\mathsf J_K\) is exactly the event that every feasible boundary has even parity in every \(H\)-open cluster. Both events are increasing and have positive probability. Each \(I_A\), and hence their finite intersection \(\mathsf J_K\), is an increasing union of cylinder events obtained by requiring the pairing paths to lie in a growing box. This specifies its measurability and the limit used below.

The density is constant on either event. Thus, for \(\mathsf T=\mathsf Q_K\) or \(\mathsf J_K\),
\[
 \psi_K(\,\cdot\mid\mathsf T)=\phi_H(\,\cdot\mid\mathsf T).
 \tag{CWC13}
\]
All conditional denominators are positive; the constant is \(d_K/Z_K\).

For an increasing bounded cylinder observable \(F\), association of \(\phi_H\) and increasing \(D_K\) give \(\phi_HF\le\psi_KF\). Association of \(\psi_K\) also holds, for the concrete reason that it is the coordinate marginal of the full FK law. Applying full-FK association to its lifted observable and either increasing event gives
\[
 \phi_HF\le\psi_KF\le
 \phi_H(F\mid\mathsf Q_K),\qquad
 \phi_HF\le\psi_KF\le
 \phi_H(F\mid\mathsf J_K).
 \tag{CWC14}
\]
For \(\mathsf J_K\), first take the finite-path event approximations and then their increasing limit. For the source observable \(\mathsf S_H\), also increase finite source sums and finite connection witnesses; all sums are bounded by \(\|z\|_1^2\). This proves the comparisons for every source observable used here. The proof does not assert that an arbitrary increasing density tilt preserves association.

Define the actual outside response and the conditional increments by
\[
 \begin{split}
 R_K(z)&=\psi_K\mathsf S_H(z)-\phi_H\mathsf S_H(z),\\
 C^P_K(z)&=\phi_H(\mathsf S_H(z)\mid\mathsf Q_K)-\phi_H\mathsf S_H(z),\\
 C^J_K(z)&=\phi_H(\mathsf S_H(z)\mid\mathsf J_K)-\phi_H\mathsf S_H(z),\\
 C^*_K(z)&=\min\{C^P_K(z),C^J_K(z)\}.
 \end{split}
 \tag{CWC15}
\]
Consequently
\[
 0\le R_K(z)\le C^*_K(z),\qquad
 0\le C^P_K(z),C^J_K(z)\le\|z\|_1^2.
 \tag{CWC16}
\]
Each conditional kernel
\(\phi_H(x\leftrightarrow y\mid\mathsf T)-\phi_H(x\leftrightarrow y)\)
is entrywise nonnegative by association. Thus each \(C\), and their minimum, increases when a nonnegative source is enlarged pointwise. The set inclusion \(\mathsf Q_K\subseteq\mathsf J_K\) alone gives no order between the two conditional laws or between \(C^P_K\) and \(C^J_K\); none is asserted.

### 3.1 Exact relation of saturation to the corrected fresh-FK rank

For the full cubic ambient graph, CWC11's saturation event agrees with the zero-rank event in [QF45][QF]. Here is the finite linear algebra, retaining its deterministic correction. Form the finite multigraph whose vertices are the \(H\)-open clusters meeting \(V(K)\), and whose edges are \(K\), allowing loops and multiple edges. Let \(n_K,k_K\) be its vertex and connected-component counts, and let \(c_H\) be the number of deterministic components of \(H\). The latter is finite.

Over \(\mathbb F_2\), write \(A_\omega\) for the quotient incidence map on \(K\), and \(A_H\) for the coarsening to deterministic \(H\)-components. Then \(A_H=CA_\omega\), \(\mathcal B_K=\ker A_H\), and \(\ker A_\omega\subseteq\ker A_H\). The quotient by deterministic \(H\)-components is connected because the full ambient \(E\) is connected. Therefore
\[
 r_K:=\operatorname{rank}(A_\omega|_{\ker A_H})
 =\operatorname{rank}A_\omega-\operatorname{rank}A_H
 =n_K-k_K-(c_H-1),\qquad
 \mathsf J_K=\{r_K=0\}.
 \tag{CWC17}
\]
For \(K=\varnothing\), set \(n_K=k_K=r_K=0\) and \(c_H=1\). All feasible labels have zero open-cluster parity precisely when the restricted map has rank zero. This statement uses no positive minimum source weight and asserts no repair-cost amplitude. The law \(q_K\) remains CWC8, and its normalization is not replaced by a uniform measure on labels.

## 4. On saturation, restored edges cannot newly connect one deterministic component

Fix two distinct vertices \(x,y\) in the same deterministic \(H\)-component. In a full FK configuration, suppose a finite simple open path \(\Gamma\) in \(E\) joins them. Choose any finite deterministic \(H\)-path \(F_0\) between them and put \(B=\Gamma\cap K\). The finite \(H\)-edge set
\((\Gamma\cap H)\mathbin{\triangle}F_0\) has boundary \(\partial B\). Hence \(B\) is feasible.

On \(\mathsf J_K\), \(\partial B\) has even parity in each \(H\)-open cluster. All edges of \(\Gamma\cap H\) are already open, so their boundary has even parity in each such cluster as well, by handshaking inside that cluster. Since \(\partial\Gamma=\{x,y\}\), the set \(\{x,y\}\) has even parity in every \(H\)-open cluster. Thus \(x,y\) already belong to one \(H\)-open cluster. For \(x=y\), equality of the connection indicators is automatic. This finite-path argument works even when the deterministic component or its open clusters are infinite.

It follows on \(\mathsf J_K\), and therefore also on \(\mathsf Q_K\), that
\[
 \mathsf S_E(\omega;z)=\mathsf S_H(\omega|_H;z)
 \quad\text{if }z\ge0\text{ is supported in one deterministic }H\text{-component}.
 \tag{CWC18}
\]
It does not say that different deterministic \(H\)-components can be connected in \(H\).

Let \(L_K(z)=G_E(z,z)-G_H(z,z)\ge0\) be the **full same-source loss**. Full-FK association, CWC18 and the actual conditional marginal CWC13 give, for either event \(\mathsf T\),
\[
 G_E(z,z)\le\phi_E(\mathsf S_E(z)\mid\mathsf T)
           =\phi_H(\mathsf S_H(z)\mid\mathsf T).
\]
Finite source/path and saturation-event approximations justify association before increasing limits. Subtracting the same \(\phi_H\mathsf S_H\) yields
\[
 \boxed{\quad 0\le L_K(z)\le C^*_K(z)
       \quad\text{for a source in one deterministic }H\text{-component}.\quad}
 \tag{CWC19}
\]
This is stronger than merely bounding the outside response. In general
\[
 L_K(z)=R_K(z)+
 \phi_E[\mathsf S_E(\omega;z)-\mathsf S_H(\omega|_H;z)],
 \tag{CWC20}
\]
and the second, nonnegative fragmentation term need not vanish.

## 5. Finite vertex obstacles and the covariance-weighted cavity fee

For any finite vertex set \(O\), let \(K(O)\) contain all original edges incident to \(O\), \(H=E\setminus K(O)\), and \(z=w\mathbf1_{O^c}\). The spanning graph \(H\) has one infinite deterministic component \(C_\infty(O)\). Indeed the exterior of a sufficiently large cube containing \(O\) is connected and has no removed edge, and every infinite component must reach that exterior. The other components are finite. Deleted vertices are isolated but have zero \(z\).

Split \(z=z_\infty+z_{\mathrm{fin}}\) according to this unique infinite deterministic component and the retained finite components. Nonnegative Ising kernels give
\[
 L_{K(O)}(z)\le
 L_{K(O)}(z_\infty)+2G_E(z_{\mathrm{fin}},w).
 \tag{CWC21}
\]
For clarity, the removed full-kernel cross and square terms are bounded by
\(2G_E(z_{\mathrm{fin}},z_\infty)+G_E(z_{\mathrm{fin}},z_{\mathrm{fin}})
 \le2G_E(z_{\mathrm{fin}},z)\le2G_E(z_{\mathrm{fin}},w)\);
discarding the corresponding nonnegative \(H\)-kernel terms gives CWC21. CWC19 and the source monotonicity of both conditional increments imply
\[
 \boxed{\quad
 0\le L_{K(O)}(z)\le C^*_{K(O)}(z)+2G_E(z_{\mathrm{fin}},w).
 \quad}
 \tag{CWC22}
\]
The minimum is taken at the actual fixed obstacle, before any obstacle average.

Now allow any random **finite** \(O'\subseteq\mathcal O^u\), chosen from the actual full obstacle before its subsequent quenched FK experiment. It may depend on the whole obstacle. If a site lies in an infinite component of the full vacant set, that entire path remains in \(O'^c\); the site cannot belong to a retained finite cavity of \(O'\). By translation invariance,
\[
 P(x\text{ is in a retained finite cavity of }O')\le1-\theta(u).
 \tag{CWC23}
\]
Tonelli and the original full covariance then give the source-uniform normalized fee
\[
 \mathbb E[2G_E(z_{\mathrm{fin}},w)]
 \le2[1-\theta(u)]\sum_xw_x(G_Ew)(x)
 =2[1-\theta(u)]V_w.
 \tag{CWC24}
\]
No Gaussian envelope estimate, pointwise correlation asymptotic or amplitude assumption is used. The source \(w\) is deterministic; the truncation or subset rule need not be independent of the obstacle.

These quenched expectations are measurable. Finite subsets of the countable lattice form a countable set, and every such \(O'\) determines its own actual free \(\phi_{H(O')}\), source \(z\), finite \(P(K)\) and measurable positive-probability saturation event. Their increments lie between zero and \(W^2\), so they define a countable family of bounded probability kernels. For \(O_N\subset Q_N\) the family is even finite. No graph or source is chosen from the same later fresh FK sample, and no original history posterior is changed.

## 6. Ordinary vacant percolation and the zero-intensity limit

The needed classical input is only that the ordinary vacant set percolates almost surely at **one positive level**. Sidoravicius–Sznitman [SS08], Theorem 3.4/(3.23), proves almost-sure planar vacant percolation for sufficiently small positive standard interlacement intensity in every \(d\ge3\). Its formal statement and concluding proof were directly read. This manuscript does not claim a new proof of its earlier renormalization inputs.

The normalization is exact. For standard discrete-time simple random walk,
\(g_{\mathrm{disc}}=6g\), because each continuous-time visit has mean holding time \(1/6\). Standard equilibrium is nonnegative and represents capacity by reciprocal least \(g_{\mathrm{disc}}\)-energy. Therefore
\[
 \operatorname{cap}_g(F)=6\operatorname{cap}_{\mathrm{std}}(F),
 \qquad
 e^{-u\operatorname{cap}_g(F)}
 =e^{-(6u)\operatorname{cap}_{\mathrm{std}}(F)}.
 \tag{CWC25}
\]
The ordinary native marginal is the standard subset law at level \(6u\): finite avoidance probabilities determine every binary cylinder by inclusion–exclusion, hence the whole subset law. This same uniqueness interface is stated in Sznitman [S07], Remark 2.2(2), equations (2.16)–(2.17). In particular the classical percolation theorem applies at some native \(u_0>0\). Infinite vacant-component uniqueness is not required.

Here is a direct way to obtain \(\theta(u)\to1\) using only these marginals. Take independent obstacle subsets \(X_k\) at native levels \(u_0/2^{k+1}\), \(k\ge0\), and define \(Y_n=\bigcup_{k\ge n}X_k\). For every finite \(F\),
\[
 P(Y_n\cap F=\varnothing)
 =\prod_{k\ge n}e^{-(u_0/2^{k+1})\operatorname{cap}_g(F)}
 =e^{-(u_0/2^n)\operatorname{cap}_g(F)}.
 \tag{CWC26}
\]
Thus \(Y_n\) has exactly the actual obstacle law at \(u_0/2^n\), and the \(Y_n\) decrease. At each site,
\(P(x\in Y_n)=1-e^{-u_0/(2^n\gamma)}\to0\).
Continuity from above and countability of \(\mathbb Z^3\) give \(\bigcap_nY_n=\varnothing\) almost surely.

Almost surely \(Y_0^c\) has an infinite component. In any such realization choose a vertex in such a component and a finite lattice path from the origin to it. Every vertex on the finite path eventually leaves \(Y_n\), while the original infinite vacant component remains in every \(Y_n^c\). The origin therefore belongs to an infinite component of \(Y_n^c\) for all sufficiently large \(n\). This is a pointwise existence argument; no measurable choice of an infinite component is needed to conclude dominated convergence of the origin-percolation indicators. Hence \(\theta(u_0/2^n)\to1\).

Independent unions also couple any two levels in their intensity order: the union of levels \(u\) and \(v\) has level \(u+v\) by the same avoidance calculation. Thus \(\theta\) is nonincreasing in intensity, and
\[
 \theta(u)\longrightarrow1,\qquad
 \epsilon(u)\longrightarrow0
 \quad(u\downarrow0\text{ through all positive real values}).
 \tag{CWC27}
\]
No rate is claimed. This is an elementary consequence of the established ordinary percolation input, not a new percolation theorem. It is not asserted for fractional probes.

## 7. Source removal and passage to the actual infinite obstacle

For the finite subset \(O'\subset\mathcal O^u\) above, put \(y=w-z=w\mathbf1_{O'}\). Entrywise positivity gives the exact source-removal bound
\[
 V_w-G_E(z,z)
 =2G_E(y,w)-G_E(y,y)\le2G_E(y,w).
\]
Since \(P(x\in O')\le P(x\in\mathcal O^u)=1-e^{-u/\gamma}\), its expected right side is at most \(2[1-e^{-u/\gamma}]V_w\). Combining with CWC22–24 yields
\[
 0\le1-\frac{\mathbb EV_w(O'^c)}{V_w}
 \le\frac{\mathbb E C^*_{K(O')}(w\mathbf1_{O'^c})}{V_w}
       +\epsilon(u).
 \tag{CWC28}
\]
The physical covariance and the original source normalization are unchanged.

### 7.1 The fixed-source uniform induced-domain estimate

The full obstacle is usually infinite, so a physical covariance limit is required. Use the following proved estimate from [ORM27][ORM]. With \(m_N(x)=\langle\sigma_x\rangle^+_{Q_N,\beta_c}\) in the **full original** box,
\[
 \begin{split}
 0&\le V_w(D)-V_w(D\cap Q_N)\le E_N(w)
          &&\text{for every deterministic induced }D,\\
 E_N(w)&=2W\sum_{x\notin Q_N}w_x+
          4W\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0.
 \end{split}
 \tag{CWC29}
\]
The classical theorem of Aizenman–Duminil-Copin–Sidoravicius [ADS], applied to the original three-dimensional nearest-neighbor model, gives \(m^*(\beta_c)=0\), hence \(m_N(x)\to0\) for each fixed site. Only that zero limit is imported; no rate is available or used.

Here is the operative uniformity argument, reproduced to make the passage explicit. First work in finite \(D\cap Q_M\), \(M\ge N\), and condition spins outside \(Q_N\). The conditioned interior and the free model on \(D\cap Q_N\) are both bracketed by the retained all-plus and all-minus exterior-field laws. A common finite heat-bath coupling with the same clocks and uniforms preserves these orders. A stationary coupling exists by finite-state compactness and has the required Gibbs marginals. The two middle systems can disagree at \(x\) only when the extreme systems do; this probability is the retained plus magnetization by spin flip.

Adding missing ferromagnetic bonds and plus boundary fields in the full original box increases that magnetization by GKS with nonnegative fields, so it is at most \(m_N(x)\). A spin product changes by at most twice the indicator of a mismatch at either endpoint. Averaging the exterior spins, then increasing \(M\), proves
\[
 0\le G_D(x,y)-G_{D\cap Q_N}(x,y)
                 \le2[m_N(x)+m_N(y)]
 \quad(x,y\in D\cap Q_N).
\]
Pairs with an endpoint outside the box have total source weight at most \(2W\sum_{x\notin Q_N}w_x\). Summing the retained-pair bound gives CWC29. Dominated convergence with the fixed summable source proves its zero limit. This is uniform over every deterministic induced \(D\); it is not a continuity assertion for source-conditioned or all-open-conditioned laws.

### 7.2 The legal cutoff and minimum order

Fix any possibly infinite obstacle \(O\), let \(O_N=O\cap Q_N\), \(D_N=O_N^c\) and \(D=O^c\). Since \(D_N\cap Q_N=D\cap Q_N\), domain monotonicity and CWC29 give
\[
 0\le V_w(D_N)-V_w(D)
 \le V_w(D_N\cap Q_N)+E_N(w)-V_w(D)\le E_N(w).
 \tag{CWC30}
\]
The \(D_N\) decrease, so the physical \(V_w(D_N)\) decrease to \(V_w(D)\). The bound is deterministic and uniform in \(O\). Averaging it under the actual obstacle at fixed \(u\) proves
\[
 \mathbb E V_w((\mathcal O^u\cap Q_N)^c)
       \downarrow \mathbb E V_w((\mathcal O^u)^c)
       =V_wA_w(u).
 \tag{CWC31}
\]

For each \(N\), use the own actual quenched \(H_N=E\setminus K(O_N)\), \(z_N=w\mathbf1_{O_N^c}\), and the two events CWC11 to define
\(C^P_N(w,u)=C^P_{K(O_N)}(z_N)\),
\(C^J_N(w,u)=C^J_{K(O_N)}(z_N)\).
They are bounded by \(W^2\), measurable and have positive conditional denominators at each finite cutoff. CWC28 gives the same inequality with their **pointwise minimum inside the obstacle expectation**. The left side converges by CWC31. Taking the scalar liminf of the right side proves CWC5 with exactly CWC4.

No \(N\)-monotonicity or limit of either conditional increment is assumed. In particular, \(\mathbb E\min(C^P_N,C^J_N)\) is not replaced by \(\min(\mathbb EC^P_N,\mathbb EC^J_N)\), and a liminf is not exchanged with expectation. There is no infinite-\(K\) all-open or saturation conditional law in the theorem. The estimate CWC29 is used only for the unconditioned physical covariance.

Finally ORM4 gives
\(0\le\mathcal I_w(u)/V_w\le1-A_w(u)\), proving CWC6. This preserves the integrated nonnegative retained-response measure; it asserts no pointwise response-density limit or absolute continuity.

## 8. Two calibrations that preserve the meaning of the budget

### 8.1 Conditioning and opening fixed edges are different operations

Let \(T_P\omega=\omega\cup P\) and define the raw deterministic-wiring gain
\[
 A_P(z)=\phi_H[\mathsf S_H(T_P\omega;z)-\mathsf S_H(\omega;z)].
 \tag{CWC32}
\]
For any increasing source observable \(F\), \(F\circ T_P\) is increasing and agrees with \(F\) on the all-open event. FK association gives
\(\phi_H(F\mid\mathsf Q)=\phi_H(F\circ T_P\mid\mathsf Q)\ge\phi_H(F\circ T_P)\).
Thus \(0\le A_{P(K)}(z)\le C^P_K(z)\). This and CWC16 give a common conditional upper bound; they give no order between \(R_K\) and \(A_{P(K)}\). The LP raw local-wiring upper bound for a repair certificate is not a proved upper bound for the true outside response.

The two operations differ already in an actual finite NN graph. Take only the perimeter edges of a \(1\)-by-\(r\) lattice rectangle, a cycle with vertices \(v_0,\ldots,v_L\), \(L=2r+1\ge3\), at homogeneous \(\beta>0\). Set \(P=\{v_Lv_0\}\), and \(z(v_0)=z(v_1)=1\), with zero weights elsewhere. Direct cycle expansion and the conditional FK contraction of the one required-open edge give
\[
 G_H(v_0,v_1)=\frac{t+t^L}{1+t^{L+1}},\qquad
 \phi_H(v_0\leftrightarrow v_1\mid\mathsf Q)
      =\frac{t+t^{L-1}}{1+t^L}.
\]
The raw gain occurs precisely when \(P\) and \(v_0v_1\) are closed while the other \(L-1\) edges are open. The cycle random-cluster partition sum is \((2-p)^{L+1}+p^{L+1}\), and that configuration has weight \(4p^{L-1}(1-p)^2\). Its source-square gain is two. Therefore
\[
 A_P(z)=\frac{2(1-t)^2t^{L-1}}{1+t^{L+1}},\qquad
 \frac{C_P(z)}{A_P(z)}=\frac{1+t}{1+t^L}>1.
 \tag{CWC33}
\]
This is a computation of two expectations of the same finite NN FK experiment. The contraction computes a conditional expectation; it is not a replacement physical model. The example is not a finite-deletion example in the full infinite cubic lattice, and it neither disproves nor proves a constant-factor \(R_K\)-versus-raw comparison for the specific LP selector there.

### 8.2 The cavity term is needed for arbitrary finite actual obstacles

Let \(x=-e_1,y=e_1\), \(O=N(x)\cup N(y)\), and \(w=\mathbf1_{\{x\}}+\mathbf1_{\{y\}}\). Neither source vertex is in \(O\), and both are isolated in the actual retained graph \(H=E\setminus K(O)\). Hence \(\mathsf S_H(w)=2\) on every configuration, so
\[
 R_{K(O)}(w)=C^P_{K(O)}(w)=C^J_{K(O)}(w)=0,\qquad
 L_{K(O)}(w)=2G_E(x,y)\ge2t^2>0.
 \tag{CWC34}
\]
The last inequality follows from the length-two path through zero and ferromagnetic edge monotonicity. This is a genuine finite vertex obstacle in the full original cubic NN model. The isolated-source mechanism is already present in own [LOR31, Section 7][LOR]; no novelty is claimed for that mechanism. It explains why the unconditional deterministic full-loss comparison requires the finite-component fee. It is not a macroscopic Gaussian example and does not contradict the vanishing **annealed** ordinary fee at \(u\downarrow0\).

## 9. The precise remaining macroscopic estimate

For every deterministic nonnegative summable family \(w_R\) and every positive \(u_R\to0\), CWC5–6 hold at each real \(R\), with the cutoff liminf already taken at that fixed \(R,w_R,u_R\). Consequently
\[
 \mathfrak W_{w_R}(u_R)\to0
 \ \Longrightarrow\
 1-A_{w_R}(u_R)\to0
 \ \Longrightarrow\
 \mathcal I_{w_R}(u_R)/V_{w_R}\to0.
 \tag{CWC35}
\]
Conversely, a positive uniform liminf of the actual loss requires at least that same positive liminf of \(\mathfrak W_{w_R}(u_R)\), since \(\epsilon(u_R)\to0\). A positive value of \(\mathfrak W\) is not sufficient in the reverse direction. No common cutoff rate \(N(R)\) is obtained from fixed-source dominated convergence.

The conditional budget still sees **full FK-cluster source masses**. Although \(P(K)\) lies near \(K\), conditioning it open changes the distribution of edges beyond \(P(K)\); no locality of its covariance increment follows. Its cylinder probability may be as small as the finite-energy estimate \(t^{12|K|}\) permits. Saturation is also a genuine conditioning event, not a uniformly likely event supplied by the rank formula. Neither raw minimum-matching collapse nor an integrability bound for a lower repair certificate bounds these conditional increments from above without a new comparison.

For the original full Gaussian and ordinary level \(u_R=\alpha/R\), the argument provides the exact upper interface CWC5 and a source-uniform vanishing geometry/source-removal fee. It does not pay the uniform positive retained response required by ORM/NCO, a nonzero Binder deficit, any native-capacity amplitude, or field convergence. The original fixed-pure-power, non-subsequence all-real-mesh field and Schwartz mixed-moment limit, non-Gaussianity, full scalar OS including clustering, smooth separated correlators and full finite-image Möbius/SCT covariance remain **OPEN**.

## 10. Exact sources, actual reading and formation boundary

All units are assessed by their actual hypotheses and proofs. The direct peer sources were fetched through the GitHub plugin at the fixed commits below and fully read; no status label substitutes for their mathematical content. No other-unit file was modified.

| Direct mathematical source | Complete identity and immutable source | This writing author's actual reading and adopted scope |
|---|---|---|
| [GR42][GR] | Pin **9a6b5c08e6a90e8144c29bc3f806f0af009c55d1**; **23,438 B / 593 LF**, blob **594467da3c0b98bba33d73ddf1b7764ea56a239a**, SHA256 **8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442**. | All **1–210, 211–420, 421–593**. Actual vacuum weights, restriction density, fixed-\(K\) infinite laws and outside-response scope. Those operative steps are reconstructed in Sections 2–3. Its entire SP/PM ancestor chain is not newly audited. |
| [LP43][LP] | Same **9a6b5c08…** pin; **23,554 B / 534 LF**, blob **e7786c692b8806e2cce86e69c9af38eea5cc8b20**, SHA256 **57d8402a0365b3931d3228e3d036da92f77ce8b47768f659b052e51cf0eafb90**. | All **1–180, 181–360, 361–534** in complete local displays after an initially clipped retrieval. Finite plaquette filling, the complete-label local repair set, exact support and raw-wiring scope. Section 2.1 reconstructs the needed full-cubic proof. |
| [QF45][QF] | Pin **059e033ed4edc88ef60543e76cf798532231ace4**; **21,762 B / 470 LF**, blob **5e062b61cb4f7f10c33f54b0368e99706c08880e**, SHA256 **dd0abe25288238dace8332bbc3302b7bf8152b044233fe77693886d439212dfa**. | All **1–235, 236–470**. Used only its corrected actual feasible-label rank identification, reconstructed in Section 3.1. Its fiber bounds and cost amplitude are not premises of CWC5. |
| [ORM27][ORM] | Pin **4903a290a54b0547c9d31fc6ddbceeede021ccf0**; **22,312 B / 255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**, SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137**. | Newly read all **1–135, 136–255** after completing B36 review, with exact identity checked. Adopted actual free induced-domain conventions, ORM14–15 and ORM4. The finite monotone-coupling proof is reconstructed in Section 7.1. No fresh complete ORM ancestral or 314-LF review audit is claimed. |

The complete peer reviews were also actually read: **GR42 review 476 LF**, in 1–240/241–476, blob **2e7d2a2e38226c62620bfa7634108cfe4a2a7d14**, SHA256 **fca90cfbf80cdeb58eff4b1d54da4881844d3d31fce8778eef9c37a62ccc923b**; **LP43 review 380 LF**, in 1–200/201–380, blob **1bc5fb5b66f66ee7846964c4240447dea2b0ad34**, SHA256 **d24d71f1bc8b6a9a5e49b461ce322531d7f3f22d8ccfa7932bc8d4375e58f2ad**; **QF45 review 370 LF**, in 1–190/191–370, blob **c5f036ae0b5849ebfdff41e3ac6cae88850a3a5a**, SHA256 **0e5dc84706dc5f28d574a602b4f7ba8e047e49459bbb662dd7b0cf17b301d435**. Their exact immutable paths, byte counts and attributed roles are in the source record. These remain earlier peer review evidence and add no independent B37 vote.

For overlap and provenance intake, the writing author also fully read GR42 formation 239 LF, LP43 formation 220 LF, LP43 report 295 LF, the later peer ENTRY 67 LF, VB44 report/main/review 306/475/414 LF and QF45 report 299 LF. The initial complete peer catalog records **5,138 actual LF** with exact immutable URLs and hashes. Those additional read bodies are not all direct mathematical premises of this theorem. A fetched README was only partially read for navigation; no complete README or exhaustive novelty audit is claimed.

Primary inputs have bounded, explicitly different reading depth. For [SS08], the resolved PDF identifies **arXiv:0808.3344v1, 25 August 2008**. The writing author read the initial model display, web lines 0–425, and the entire operative Theorem 3.4 plus concluding proof, lines 2464–2539, then directly revisited that statement/proof. The earlier renormalization Theorems 2.5 and 3.1 were not fully read or independently reproved. For [S07], **arXiv:0704.2560v3**, Theorem 2.1 and its full proof at web lines 1539–1753, avoidance uniqueness at 1757–1782, and Corollary 2.3's percolation-equivalence statement and short proof at 1863–1882 were actually read, and the operative ranges were revisited. The later occupied-cluster connectivity proof and the full trajectory construction were not audited. Only their stated subset-law/percolation interfaces are used.

For [ADS], **arXiv:1311.1937v3 HTML**, the writing author directly read displayed web lines 59–282, including the finite free/plus conventions, C1–C4, Theorem 1.2, Corollaries 1.4–1.5 and explicit nearest-neighbor applicability. Only \(m^*(\beta_c)=0\) for the original NN model is adopted; this is statement/applicability verification, not a fresh full proof audit. No external primary PDF/HTML raw-byte hash was obtained. Version identifiers and actual bounded reads are preserved instead of invented hashes.

The ordinary normalization and finite law were also checked in own [NCO22][NCO] LF1–85 and LF247–309 before B36 review, including its explicit standard level \(6u\). The fixed source is **37,756 B / 462 LF**, blob **bf5f42cc22f1237ab6aac4946ca192d583b8768f**, SHA256 **ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a**, pinned at **70b71b85b207307ffb5df0e468de5aba52c4839e**. The isolated-source attribution uses an actual bounded reread of [LOR31][LOR] LF282–308, **32,107 B / 351 LF**, blob **4b119c649a2a581c4566d3314da767842c053fee**, SHA256 **98aab7574a852fb7a37f18e0990fa6e0f220140c9a73096e0b3e1c756f740064**, pinned at its actual publication **0acc2201db77f7135287e407847aa3467cb3b3fb**. These are not full new NCO/LOR or ancestral reviews. The later complete ORM read is recorded separately from the earlier bounded ORM setup read.

The writing author's initial **conditional-wiring-response-scratch.md** contains the actual-marginal conditional sandwich, saturation interpretation, raw-versus-conditional cycle calibration, fragmentation distinction and countable pre-experiment interface. Root then supplied **batch37-root-cavity-formation.md** (**6,591 B / 68 LF**, blob **40333ce64f50f41058fb69efbfadce3f7de240e7**, SHA256 **4a35fb5c36b81320cb80614e9e6741ebda97540290dace9837e435d84128852b**), which the writing author fully read and independently reconstructed. It contributed the one-deterministic-component path argument, finite-cavity covariance fee, exact source-uniform annealed fee and the dyadic ordinary union route. The writing author supplied the explicit endpoint-source-removal bookkeeping and primary normalization verification. The corresponding **160-LF cavity checkpoint** was saved before pausing for the unrelated B36 sole review; its historical unformed infinite-obstacle passage is not retrospectively altered.

After B36 review was completely frozen and handed off, root supplied **batch37-root-exhaustion-extension.md** (**6,007 B / 95 LF**, blob **fbe9f392f79b5387fee7c7849d4a495e21605778**, SHA256 **d239185f5baa69a0e8b175e57edc39d3e08d6101caef2cc7845a0ccbb046f626**). The writing author fully read it and ORM27, reconstructed its fixed-source infinite-obstacle passage, and integrated Section 7. Root subsequently contributed the same-component extension from \(\mathsf Q_K\) to \(\mathsf J_K\) and the **pointwise minimum before averaging**, preserved in **batch37-root-saturation-extension.md** (**4,044 B / 48 LF**, blob **3e47f50a6d3f537174a09d8c8a8d740cd87c8063**, SHA256 **bd452becbc8aaf4382a7aa54f4f7bd25fd784e17a078aa2389a96f08de4f7b00**). The writing author actually read all 48 LF, reconstructed the full measurability/association justification, and incorporated that stronger budget in CWC4–6 and CWC22–31. These are joint formation contributions, not independent reviews.

Root's separately attributed actual source reception is preserved verbatim in the final source ledger from **batch37-root-source-reception.json** (**8,709 B / 258 LF**, blob **4788545262b0779904c17ad8dfcbb20d9cc891b0**, SHA256 **793fc4b7537604174df83c397e721162b99ea40b0a34c89d22b178d11d0e7910**), which the writing author actually read in full and hash-checked. Root's source reads remain attributed to root and are not counted as this author's reads. That record and the writing author's complete source catalog/supplement accompany the freeze record. The necessary operative mathematics from the scratch checkpoints is reproduced here; the scratch files provide provenance, not additional unquoted hypotheses. Source reviews, contributor cross-checks and author readbacks add zero B37 votes. The designated later noncontributor must receive the entire completed candidate and direct sources after this freeze.

The sole complete noncontributor B37 independent review is by **/root/batch24_integration**, with **scoped PASS and zero mathematical R1**, bound to the complete initial **42,811 B / 455 LF** candidate. Root actually received all review LF1–193 and handoff LF1–436 by **22:10:42 UTC**; the writing author **/root/native_response_continuation** received the same complete artifacts by **22:12:02 UTC**. Both accepted the entire stated scope and limitations; their receptions add zero votes. The initial source, formation and freeze records preserve their historical identities and each actor’s actual reading depth. Only the opening status and this paragraph changed after review, with an exact inverse to the initial mirror and zero mathematical edits. No other-unit or shared repository file is modified. All mathematical arguments are analytic; no numerical experiment, mathematical enumeration, CAS or proof-assistant verification is used as evidence. Publication/readback remains pending, and the original problem remains **OPEN**.

[GR]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md
[LP]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/local-plaquette-parity-repair-batch-43.md
[QF]: https://github.com/TheorySwampland/ising-model/blob/059e033ed4edc88ef60543e76cf798532231ace4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/true-vacuum-parity-rank-batch-45.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[LOR]: https://github.com/TheorySwampland/ising-model/blob/0acc2201db77f7135287e407847aa3467cb3b3fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/local-obstacle-response-floor.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[SS08]: https://arxiv.org/pdf/0808.3344v1
[S07]: https://arxiv.org/pdf/0704.2560v3
[ADS]: https://arxiv.org/html/1311.1937v3
