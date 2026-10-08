# Pairing-invariant windows retain native odd-component intersection

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New contribution by branch_energy_audit, with root's contributions to the original-weight, independent-lift, repeated-mark, coarse-law and limiting-scope checks. The fixed-fiber two-thirds injection belongs to Ising unit 2 and is reconstructed below, not claimed as new. The new result retains any pairing-invariant weight, identifies the two conditional coarse laws up to bounded density, and places native intersection in the actual JW joint window. At author freeze complete non-author review was pending and remote preservation had not yet been authorized; see the subsequently completed [non-author review](review-pairing-invariant-native-intersection-window.md) and its separate raw/canonical binding.

## 1. Finite original experiment and the claimed strengthening

Let \(\mathcal G=(V,E)\) be a finite loopless graph with finite ferromagnetic couplings \(J_e\ge0\), free boundary conditions and zero field. Fix a nonzero nonnegative source \(f\). Write
\[
 w(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\quad
 Z_0=\sum_{\partial n=\varnothing}w(n),\quad
 X_f=\sum_xf_x\sigma_x,\quad
 V_f=E X_f^2,\quad D_f=3V_f^2-E X_f^4 .
 \tag{PB1}
\]
The convention \(0^0=1\) is used, and zero-coupling edges can be deleted. The original law \(Q_f\) chooses two independent ordered endpoint pairs with probabilities \(f_af_bG(a,b)/V_f\) and \(f_cf_dG(c,d)/V_f\), then independent integer currents with boundaries \(a\triangle b\) and \(c\triangle d\). All four physical occurrences remain marked when equal labels cancel from a parity boundary.

Let \(E_4\) mean that all four physical occurrences belong to one complete component of the positive total support. On \(E_4\) call this component \(K\). The usual current fourth-Ursell identity, including repetitions, gives
\[
 \delta_f=Q_f(E_4)=\frac{D_f}{2V_f^2}>0,\qquad
 \widehat Q_f=Q_f(\,\cdot\mid E_4).
 \tag{PB2}
\]
Here \(V_f>0\), and finite Lebowitz nonnegativity plus the four-equal summands gives \(D_f\ge2\sum_xf_x^4>0\). Thus conditioning is defined even for a disconnected graph.

Keep the two original colors and define their marked native ODD components and their intersection event by
\[
 S_1=C_a(\operatorname{odd}n_1),\qquad
 S_2=C_c(\operatorname{odd}n_2),\qquad
 I=\{S_1\cap S_2\ne\varnothing\},\qquad
 \theta_f=Q_f(I).
 \tag{PB3}
\]
A repeated pair retains its marked component, including an isolated singleton. In a finite odd graph every component contains an even number of odd-degree vertices. Therefore, if a color has two distinct endpoints, both lie in its marked component. This proves \(I\subset E_4\), including every repeated-label case: intersection connects both pairs' physical marks in the total support. When all four occurrences equal \(x\), both marked components contain \(x\), so \(I\) holds regardless of incident edges.

Unit 2 already proves \(2\delta_f/3\le\theta_f\le\delta_f\). We prove a weighted version on the unchanged experiment, together with CK's separately sampled residue extension:
\[
 \boxed{\quad
 \frac23 E_{\widehat Q_f}\psi
 \le E_{\widehat Q_f}[\psi\,{\bf1}_I]
 \le E_{\widehat Q_f}\psi
 \quad}
 \tag{PB4}
\]
for every nonnegative pairing-invariant coarse-record function \(\psi\) specified in Sections 2--4. The function may depend on the full uncolored collision component, total counts, the compatible residue lift and the actual JW costs and conditional means. It may not distinguish the original color allocation or the three formal source pairings. No fixed-channel two-thirds assertion is made.

## 2. Exact raw weights, original colors and an independent residue lift

Cancelling the source-current normalizers against the endpoint probabilities gives the exact raw law
\[
 Q_f(a,b,c,d,n_1,n_2)
 =\frac{f_af_bf_cf_d}{V_f^2 Z_0^2}
   w(n_1)w(n_2)
   {\bf1}_{\{\partial n_1=a\triangle b,\ \partial n_2=c\triangle d\}} .
 \tag{PB5}
\]
A channel with a zero pair correlation has zero raw mass. Formula PB5 introduces no division by that correlation.

On \(E_4\), fix the ordered tuple \(q=(a,b,c,d)\), the complete vertex set \(K\), and every internal total count \(k_e=n_1(e)+n_2(e)\). Crossing counts are zero. The positive support of \(k\) connects \(K\), with a singleton permitted. Let \(p_x\) be the number of physical occurrences at \(x\), \(m=\sum_{e\subset K}k_e\), \(e_+=|\{e\subset K:k_e>0\}|\), and \(v=|K|\). Compatibility includes \(\partial k=\{x:p_x\text{ is odd}\}\). Distinguishing the \(k_e\) copies of each edge, the mod-two incidence rank is \(v-1\); hence every feasible first-color source fiber has
\[
 N_\ell(k)=2^{m-v+1}
\]
allocations. The entire source-free exterior contributes \(Z_0(\mathcal G\setminus K)^2\), where the complement is vertex-induced and retains all its vacuum components and isolated vertices. Therefore
\[
 Q_f(q,K,k)
 =\frac{f_af_bf_cf_d\,w_K(k)\,N_\ell(k)\,
             Z_0(\mathcal G\setminus K)^2}
            {V_f^2 Z_0(\mathcal G)^2},
 \qquad
 \widehat Q_f(q,K,k)
 =\frac{2f_af_bf_cf_d\,w_K(k)\,N_\ell(k)\,
             Z_0(\mathcal G\setminus K)^2}
            {D_f Z_0(\mathcal G)^2}.
 \tag{PB6}
\]
All quantities in PB6 are unchanged by a permutation of the four formal positions. This equality concerns raw weights, not equality of three separately normalized source experiments.

There is also a convenient collapsed parity description. Put \(E_+=\{e:k_e>0\}\), \(\tau=\operatorname{odd}k\), and
\[
 \Omega_{a\triangle b}
 =\{\eta\subset E_+:\partial\eta=a\triangle b\},\qquad
 N_o=|\Omega_{a\triangle b}|=2^{e_+-v+1}.
\]
For \(k_e>0\), the sum of \(\binom{k_e}{j}\) over either parity of \(j\) is \(2^{k_e-1}\). Thus, conditional on \(q,K,k\), the ORIGINAL first parity \(\eta=\operatorname{odd}n_1\) is uniform on this affine space, the second parity is \(\tau\triangle\eta\), and \(N_\ell=2^{m-e_+}N_o\). Conditional on \(\eta\), the original counts are recovered edgewise by
\[
 P(n_1(e)=j\mid q,K,k,\eta)
   =\frac{\binom{k_e}{j}}{2^{k_e-1}}
       {\bf1}_{\{0\le j\le k_e,\ j\equiv\eta_e\pmod2\}},
 \qquad k_e>0,\qquad n_2(e)=k_e-j .
 \tag{PB7}
\]
Zero total counts force both counts to zero. This is the factorial current allocation law, not uniformity among numerical splits.

Use CK's category-local compatible \(\mathbb Z_4\) residue kernel \(\mathscr R_{p,\operatorname{cat}(k)}\). Fix edge orientations once. A zero edge has residue zero, an odd total edge has residue 1 or 3, and a positive-even total edge has residue 0 or 2; the allowed residues satisfy \(\operatorname{div}r=-p\pmod4\). CK's labeled-copy orientation count proves that the kernel is uniform among compatible residues and depends only on \(p\) and these total categories. It can be sampled on the finite complete \(K\), with zero crossing residues, without sampling an infinite exterior field.

Append this lift INDEPENDENTLY of the original color allocation conditional on \(q,K,k\):
\[
 P(\eta,r\mid q,K,k,E_4)
   =\frac{{\bf1}_{\{\eta\in\Omega_{a\triangle b}\}}}{N_o}
       \mathscr R_{p,\operatorname{cat}(k)}(r).
 \tag{PB8}
\]
Together with PB7 this is an explicit joint extension retaining the exact original colors. Its total-record/residue marginal is CK's proved marginal. Neither directed-flow colors nor fresh residual vacuum colors are identified with restrictions of the two original sourced currents. Outside \(E_4\) one may attach a cemetery residue record; it will never enter the assertions involving \(I\).

## 3. The credited fixed-fiber injection and repeated occurrences

Here is a direct reconstruction of unit 2's theorem in collapsed parity coordinates. First suppose \(a,b,c,d\) are distinct. For each \(i\in\{b,c,d\}\), take \(\eta\in\Omega_{a\triangle i}\), with the complementary blue boundary at the other two marks \(j,k\). All three fibers have size \(N_o\). A bad element has disjoint red and blue marked odd components.

For a bad element let \(B\) be the ENTIRE blue odd component containing \(j,k\). The red marked component supplies an \(a\)-to-\(i\) path avoiding every vertex of \(B\). In the fixed total positive graph \(E_+\setminus V(B)\), select the first simple such path \(P=P(k,B,a,i)\) under an order fixed before the allocation. In particular, the tie rule does not use the changing red graph. Replace \(\eta\) by \(\eta\triangle P\). The red boundary becomes empty, and the blue boundary becomes \(\{a,b,c,d\}\).

No edge incident to \(B\) has been toggled. Thus \(B\) remains exactly the same complete blue odd component. In the target graph the blue component of \(a\) must contain \(i\), since it contains an even number of the four odd-degree vertices and cannot contain \(j,k\), which are together in \(B\). The target recovers \(i\) as the unique other mark in the component of \(a\), then recovers \(B\), then the fixed path \(P\). Toggling it again recovers the input. This injects the disjoint union of all three bad fibers into the empty-red-boundary fiber, of size \(N_o\). Consequently
\[
 \sum_{i\in\{b,c,d\}}
 \#\{\eta\in\Omega_{a\triangle i}:
       C_a(\eta)\cap C_j(\tau\triangle\eta)\ne\varnothing\}
 \ge 2N_o .
 \tag{PB9}
\]
This is the same common-target injection as unit 2's distinguishable-link proof; passage to collapsed parities is justified by the constant factor \(2^{m-e_+}\). Its two-thirds constant is not a new result here.

If two formal occurrences coincide, exactly two of the three formal pairings put those two occurrences in different colors. Both marked components then contain their common physical vertex in every allocation. Each feasible fiber still has \(N_o\) elements, even when two formal channels give the same physical source sets. They remain separately counted. This proves PB9 for repetitions as well. All-four-coincident tuples are always successful, including the empty-edge singleton record.

For a single fixed pairing PB9 can fail completely: unit 2's doubled-corridor example has no native intersection in its aligned channel. Nor does the proof require that the total ODD graph connects the marks; only the total POSITIVE support is connected.

## 4. Pairing-invariant weights and a bounded density on the coarse record

Realize the three formal pairings by the reversible tuple permutations
\[
 \pi_0(a,b,c,d)=(a,b,c,d),\qquad
 \pi_1(a,b,c,d)=(a,c,b,d),\qquad
 \pi_2(a,b,c,d)=(a,d,c,b).
 \tag{PB10}
\]
The last channel has blue endpoints \(c,b\), whose marked component is the same as that anchored at \(b\). These are bijections of the complete ordered-tuple sum, including repetitions and zero-weight tuples. The first physical mark \(a\), multiplicity vector \(p\), total record \((K,k)\), and residue \(r\) stay fixed when comparing fibers.

Let \(\mathcal H\) be the sigma-field on the extended collision record generated by functions of \((q,K,k,r)\) invariant under \(\pi_1,\pi_2\). Equivalently, it forgets the ordering of the last three formal occurrences while retaining \(a\), the total record and residue. It contains no original color-allocation information. A nonnegative \(\mathcal H\)-measurable function \(\psi\) has one value on all three fibers of PB9. It need not be invariant under arbitrary changes of the physical marks.

For bounded such \(\psi\), multiply PB9 divided by \(N_o\) by the common PB6 collision-record weight, the common PB8 residue probability, and \(\psi\), then sum. The three integrated intersection terms are equal: changing the ordered-tuple variable by the corresponding bijection PB10 recovers the original term, because the product \(f_af_bf_cf_d\), all raw factors in PB6, the residue kernel, and \(\psi\) are invariant. The right side integrates to \(2E_{\widehat Q_f}\psi\). Dividing by three proves PB4. Truncating \(\psi\) and using monotone convergence proves it for every nonnegative \(\psi\), with infinite expectations allowed.

In particular the regular conditional probability on this COARSE sigma-field satisfies
\[
 \frac23\le E_{\widehat Q_f}[{\bf1}_I\mid\mathcal H]\le1
 \quad\text{almost surely},\qquad
 \frac23\delta_f\le\theta_f\le\delta_f .
 \tag{PB11}
\]
The statement does not apply after retaining the full ordered pairing and original colors. It results from the original raw pairing average, not from postulating a new experiment that chooses the three normalized channels uniformly.

Since \(I\subset E_4\), for any such \(\psi\)
\[
 \frac{2\delta_f}{3\theta_f}E_{\widehat Q_f}\psi
 \le E_{Q_f(\cdot\mid I)}\psi
 =\frac{\delta_f}{\theta_f}E_{\widehat Q_f}[\psi{\bf1}_I]
 \le\frac{\delta_f}{\theta_f}E_{\widehat Q_f}\psi .
 \tag{PB12}
\]
Thus the restrictions of \(Q_f(\cdot\mid I)\) and \(\widehat Q_f\) to \(\mathcal H\) have a density bounded between \(2\delta_f/(3\theta_f)\) and \(\delta_f/\theta_f\), in particular between \(2/3\) and \(3/2\). This gives mutual comparison for any nonnegative coarse observable and its moments. It is NOT a two-sided comparison of the full colored laws, since \(Q_f(\cdot\mid I)\) gives zero mass to \(I^c\). Removing conditioning still retains the factor \(\theta_f\), equivalently \(\delta_f\) up to these constants.

## 5. Why the actual JW mass, cost and two means belong to this coarse field

Fix an arbitrary nonnegative observer \(g\), independently of the formal source pairing. All edge orientations, vertex choices, path ties and seed orders are fixed using the ambient graph. Apply CK's stopping algorithm to \(p\) and \(r\). It starts with no queried edges, keeps charge \(p+\operatorname{div}r_{\mathrm{queried}}\pmod4\), and stops when every vertex charge is zero. Its ordered-tuple metadata is retained in \(\alpha\), but its decisions use only the multiplicity vector and residues.

Under PB10 the queried edge set \(F\), every queried residue including zero, the mandatory core \(A\), and the edge-deleted residual graph \(H_\alpha=\mathcal G\setminus F\) are identical. In the all-four-coincident case \(F=\varnothing\), \(A=\{a\}\), and \(U=A\cup V(F)\) retains the physical singleton. In other cases the active core is the same unique connected marked core of CK. No first-endpoint tie is changed by a pairing permutation.

Given \(\alpha\), CK represents the residual TOTAL-current law by a fresh independent double-vacuum pair on \(H_\alpha\). Queried zero-residue edges have the stated independent even padding, and the outside endpoints of those that open activate optional seeds in addition to \(A\). The resulting full seed set is \(T\). On a complete \((q,K,k,r)\) record, \(T\) is recovered from actual queried total counts and is unchanged by PB10. Independence of the seeds and fresh vacuum law is a statement conditional on \(\alpha\), not conditional on the complete \(k\).

Define on a deterministic residual graph
\[
 \mathfrak m_H(T;g)=
 E_H^{00}\!\left[\sum_zg_z{\bf1}_{\{C_z\cap T\ne\varnothing\}}\right].
\]
CK's conditional kernel, including its normalization, depends on the tuple only through the above geometric record: the common source product cancels on each positive-probability stopping cell. It follows that the actual means are
\[
 \mu_{\alpha,g}=E_{\widehat Q_f}[M_g(K)\mid\alpha]
       =E_{T\mid\alpha}\mathfrak m_{H_\alpha}(T;g),\qquad
 \nu_{\alpha,T,g}=E_{\widehat Q_f}[M_g(K)\mid\alpha,T]
       =\mathfrak m_{H_\alpha}(T;g).
 \tag{PB13}
\]
Both right sides are invariant under PB10, although the full \(\alpha\) metadata names an ordered tuple. Null cells can be assigned zero on their entire permutation orbit. The same conclusion follows from positive-cell ratios of the common uncolored record weights, without treating the original colors as residual vacuum colors.

The total mass and total-odd mass are
\[
 M_g=\sum_{z\in K}g_z,\qquad
 O_g=\sum_{z\in K:\ z\text{ incident to an odd total edge}}g_z .
\]
They are functions of \(K,k\). For VC's predictable cost, delete ALL queried edges first, reveal complete residual components in a fixed ambient seed order, and skip a seed already covered. If \(D_i\) is the current vertex-induced complement in the initial edge-deleted \(H_\alpha\), the next drift and total cost are
\[
 m_i=\sum_{z\in D_i}g_zG_{D_i}(t_i,z)^2,\qquad
 \mathcal A_g=\sum_i m_i,
 \tag{PB14}
\]
with \(m_i=0\) for a skipped seed. The residual partition and each \(D_i\) are recovered from \((K,k,r)\) and are invariant under PB10. The finite list \(T\), observer and correlations in PB14 are identical in every channel. Hence
\[
 Z_g=(O_g,M_g,\mathcal A_g,\mu_{\alpha,g},\nu_{\alpha,T,g})
 \quad\text{is }\mathcal H\text{-measurable}.
 \tag{PB15}
\]
The cost is a record function AFTER its predictable interpretation is proved with the appropriate unrevealed-component filtration; the full record is not inserted into the initial sigma-field of that proof. The residual components are those of \(H_\alpha\), not the one original joined component \(K\) treated as a single block.

An essential qualification for PB12 is that, when viewed under \(Q_f(\cdot\mid I)\), the five entries of PB15 remain the functions defined under \(\widehat Q_f\). In particular \(\mu_{\alpha,g}\) and \(\nu_{\alpha,T,g}\) are not asserted to be conditional expectations under the newly conditioned law, and \(\mathcal A_g\) is not asserted to have the same predictable drifts there. Conditioning on \(I\) can change the residual kernel. The comparison applies to the existing functions, not to a newly postulated vacuum independence statement.

## 6. Actual critical passage with full original-color records

For this section take the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), and \(f_R(z)=f(z/R)\) for a fixed nonzero nonnegative Schwartz function. Fix a sufficiently large REAL \(R\) first, so the lattice source is nonzero. The conclusions use the actual infinite-current law constructed through free boxes, not an exchange of scale and volume limits.

The retained fixed-source localization input, reconstructed in unit 2's actual-current passage and in CK/SX, gives almost sure finiteness of marked positive-union components at criticality. Here we retain MORE information than just support or total category: the record contains the physical tuple, every vertex of each required complete marked component, both original internal integer currents, and both zero crossing counts. On \(E_4\) there is one component \(K\). Each specified finite colored record is a cylinder event in finitely many discrete integer coordinates. Its probability converges under fixed-source free-current local convergence. The countable limiting record atoms have total mass one by localization, so atomic convergence upgrades to total-variation convergence.

For compactly supported source cutoffs the tuple mixture is finite. At fixed \(R\), remove a Schwartz endpoint cutoff by the summability of \(\prod_{i=1}^4f_R(q_i)\), \(G\le1\), and positive limiting variance. Indeed the original tuple probabilities are bounded by this product divided by \(V_R^2\); its discarded tails tend to zero. Spin moments and the nonzero variance converge by the same summable bounds. Since \(\delta_R=D_R/(2V_R^2)>0\), conditioning on \(E_4\) preserves this fixed-\(R\) total-variation passage. There is no bound uniform in \(R\) on the cutoff or escape radius being claimed.

Append PB8 on each finite \(K\). Its category-local kernel is unchanged once an outer box contains the record and its one-step collar. Thus the FULL original-color record together with the residue lift passes in total variation. This argument retains the colors used by \(I\); a total-support limit alone would not establish that native event.

One can see the limiting weighted inequality directly on atoms. For a fixed positive-probability \((q,K,k)\) atom, all finite-box original-color conditional probabilities are the same uniform affine parity kernel with the PB7 split rule. Ratios of atom probabilities pass to the limit. Ratios between its three permuted uncolored tuple atoms are one by PB6, and the residue kernel is common. Consequently the same PB9 comparison applies on each actual limiting atom. Summing proves PB4 and PB12 directly for all nonnegative pairing-invariant functions of the limiting record.

The actual limiting \(\mathcal A_R,\mu_R,\nu_R\) are those of VC, SX and SMV adopted by JW. On each record, the finite deleted-edge and subsequent deleted-vertex covariances have their prescribed free limits; summable observer tails give the bubble sums in PB14. Conditional means follow by positive-cell ratios of bounded fixed-\(R\) masses, \(M_R\le W_R=\sum_zf_R(z)<\infty\). These formulas remain unchanged under PB10 and hence prove their limiting pairing invariance. No unproved conditional sampling of an infinite exterior is used.

This method does not pass an indicator through a moving threshold at an atom. Instead it establishes the fiber comparison on the actual limiting countable record and then applies it to any bounded function of the already constructed limiting quantities. Thus a JW window with equality at an endpoint is admissible without an additional continuity-of-distribution hypothesis. Only after this fixed-\(R\) construction do we let real \(R\) grow.

## 7. A common native-intersection, mass, mean and cost window

Use the actual JW canonical theorem with \(g=f_R\), and set
\[
 \chi_R=\sum_{\|z\|_\infty\le R}G(0,z),\qquad
 Z_R=(O_R,M_R,\mathcal A_R,\mu_R,\nu_R),\qquad
 J_R=\{\ell_f\chi_R\le\min Z_R\le\max Z_R\le H_f\chi_R\}.
 \tag{PB16}
\]
JW supplies constants \(0<\ell_f<H_f<\infty\) and \(p_f>0\) such that \(\widehat Q_R(J_R)\ge p_f\) for all sufficiently large real \(R\). Its lower quantile is credited to peer Ising 3.3.3's LQ theorem. Its predictable-budget transfer and the two conditional-mean transfers supply the common window without assuming a second-moment budget.

By PB15 the indicator of \(J_R\) is an admissible weight. Therefore
\[
 \boxed{\quad
 \widehat Q_R(J_R\cap I_R)\ge\frac{2p_f}{3},\qquad
 Q_R(J_R\cap I_R)\ge\frac{2p_f}{3}\,\delta_R,\qquad
 Q_R(J_R\mid I_R)\ge\frac{2p_f}{3}.
 \quad}
 \tag{PB17}
\]
The sharper version of the last inequality is
\((2\delta_R/(3\theta_R))\,\widehat Q_R(J_R)\).
Thus the full conditional window can be realized with direct intersection of the two ORIGINAL native odd components, not only total support connection or total-odd occupation.

For any nonnegative Borel \(\varphi\), the stronger coarse-law statement gives
\[
 \frac{2\delta_R}{3\theta_R}
       E_{\widehat Q_R}\varphi(Z_R)
 \le E_{Q_R(\cdot\mid I_R)}\varphi(Z_R)
 \le\frac{\delta_R}{\theta_R}
       E_{\widehat Q_R}\varphi(Z_R).
 \tag{PB18}
\]
For example a finite or uniform moment budget for these EXISTING coarse functions holds under one of the two conditioned laws if and only if it holds under the other, up to the displayed constants. This equivalence proves no presently missing moment bound.

On \(J_R\cap I_R\), each native component is contained in \(K\), so its Gaussian or Schwartz observer mass is at most \(H_f\chi_R\), and the two native components intersect. No lower bound for either native component's mass follows. All five lower bounds in \(J_R\) concern total-current or residual-cloud functions; none concerns an individual original color's mass.

A finite-record check illustrates the distinction. Take a root \(x\), one bridge from it to a large cycle, and no other edges. Put total count two on the bridge and one on every cycle edge, and use the four physical marks \((x,x,x,x)\). The total graph is connected and even. Each original color is sourceless, so its count on the unique bridge is even by the source cut constraint. Hence both marked native odd components are the singleton \(\{x\}\) in every allocation, while total-odd mass on the cycle can be arbitrarily large. Finite positive couplings and positive source at \(x\) give this record positive raw weight. This is only a pointwise distinction; it is not a claim that these records satisfy the JW cost window or occur with scale-uniform probability in the fixed critical model.

The unconditioned factor in PB17 remains \(\delta_R\), and \(\theta_R\) is itself between \(2\delta_R/3\) and \(\delta_R\). Thus neither the native intersection nor the bounded-density comparison supplies a positive critical collision amplitude. An actual native macroscopic-mass or critical-energy event, removal of this small conditioning factor, field convergence and conformal covariance remain open. The formerly sufficient second-moment routes remain open as budgets, but they are not prerequisites for the conditional positive quantile now furnished by LQ and transferred by JW.

## 8. Exact sources, reading scope and roles

The fixed repository checkpoint for published inputs is **d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf**, tree **c08e65dfc3668ffc057cda102b152bb272739076**, whose complete untruncated tree has 3,899 entries. Each published input path below was matched to its exact blob, and the full fetched strings were hashed. Prefixes are: own = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2; unit2 = research/critical-3d-ising-conformal-limit-2; peer333 = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3.

| Exact input path | Git blob | UTF-8 bytes / literal LF | SHA-256 |
| --- | --- | --- | --- |
| unit2/msg/native-pairing.md | 9686faa3fef15cace6315cd5a62e7932700eb72d | 19542 / 286 | c99a9924d1aeb9c9e9424b434acab813efd6a114e5fb960937471340482251e1 |
| unit2/msg/native-pairing-review.md | 56e12b6a7ed60a4547a0532949bf0c587b19acc4 | 12653 / 134 | 20713792bb70d3d992150f2fe6dfe5a9e5b10a3405a8cba55e921a7b2a1d1b61 |
| own/work/same-source-stopping-core-cloud.md | e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6 | 35663 / 352 | 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7 |
| own/work/predictable-vacuum-seed-cost.md | efe7657d54822b4c6b62abf35a541e13fc6df355 | 21238 / 240 | b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd |
| own/work/schwartz-self-source-mass-budget.md | 037aa29e1b389c023648ee979052c218202579df | 23559 / 295 | f6e73ec51864c476da38e4ecebfd0e9b6f6e7d1153d4b43567c47463be198cff |
| own/work/seed-mean-variance-and-cloud-covariance.md | 9d80a942209825a94d220fdd08b539d8ab62752d | 26507 / 320 | af832b39fdc728d14af72ea154b7355084e924f6aa9278265feaf2077ccf50d3 |
| JW actual canonical; planned own/work/joint-collision-mass-and-cost-window.md | e4881fa71ed52272e9f5915725c0378c7983f735 | 21549 / 242 | cb5beca3bf7fddca84cc9103e6ccc7f086e9408d7b880383f4d858808748dc20 |
| peer333/work/collision-mass-laplace-quantile.md | 90b84607033aa38d92a7aed10fe3130232645c5f | 19739 / 267 | c4d0c3a670f17bfffa4f6e2510fb8722faae00c046cfd7a0300cea42836eda17 |
| peer333/work/review-collision-mass-laplace-quantile.md | be7baf8942a0b6113d9387d9d46cff6cb630d3c7 | 36900 / 359 | 43c2d3b22161a1675a043ecd0bab198b9192c3342672f6103ade6542a7bf1967 |

JW is cited by its actually stored and fully fetched immutable canonical object. At this source intake its batch50 path/ref publication was still being prepared; the table does not falsely place that object at the older checkpoint. Root supplied the actual full non-author JW review object 7e41a1ca56b3d8ad9320b6466dbb451edd14e9bc, 30,853 bytes / 157 LF, SHA-256 25343ac4b6e3ebab8429ef6472df93823aa7b645de5d3de2146b8e6414c97523. Its identity and completed review were reported by root and reviewer; the present author has not freshly read that final review object and does not count it as a new read. Subsequently JW was published at actual commit 4e5aa8fbe1bde26cab8d8aa12f69bf904ba9bd56, path work/joint-collision-mass-and-cost-window.md in this unit, together with its complete review; all eleven changed bodies matched in actual-commit readback at 2026-10-08 08:37:49 UTC. This later publication does not alter the source-intake history or claim a new author-side whole JW-review read.

The complete unit2 main and corresponding review were newly read, including the injection, repetitions, raw current weights and finite/actual critical distinction. PB5--PB12 independently reconstruct the finite counting and averaging argument. The unit2 review's verdict is not used in place of the proof. Its cited external no-infinite-path input is retained with the precise reading boundary: this task did not newly open the external primary paper. CK's fixed-source localization and SX's Schwartz passage are separately adopted at their recorded scope.

The complete CK, VC, SX and SMV texts above were read during this research intake; CK and the final JW canonical were additionally reread in full during PB assembly. This author contributed to CK, VC, SMV and JW, so these are author-side source checks, not new non-author reviews. The complete LQ main and review were read in the immediately preceding JW intake and remain the explicitly credited quantile input through JW. Peer-unit uses of the identifier root refer to their own sessions; they are not identified with the present unit's root.

For comparison only, the following complete main/review pairs were also newly read at the same checkpoint: peer335/work/native-recovery-response.md (blob 10c281867c728bb5c10158758028b8c10d1fe722, 15,458 bytes / 351 LF, SHA-256 ee1491eb2d3af823e21d0545e1bc364bdda3e994d42f6bd493a5f3ea5b1c6c3d) and native-recovery-review.md (ba429a42ef95e92ac39312e88647e27358ec0dd6, 15,218 / 274, f6ccd418f0dc0f0d0ba5870bb42a687d86da984d21692881bda4234ccd90716d); peer334/work/native-two-parity-stopping-batch14.md (752eb35dc455cb9465d91a05a6bc9d17e31bbd73, 29,286 / 266, 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911) and its review-native-two-parity-stopping-batch14.md (e731584b99f519c07e95ea6c374c428d5e8bf62d, 14,071 / 173, ef336da1e5a801e98a03048a8e586a4ac675908eda4d9893ecb57ba7f9ca2229). Here peer335 and peer334 abbreviate research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5 and research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4. Their original-law recovery and two-parity kernels were useful scope comparisons but are not premises of PB4, PB12 or PB17. No numerical artifacts or their upstream primary references were newly replayed or fully audited in this task.

No new graph enumeration, current-count truncation, Monte Carlo calculation, source-coefficient search, external literature-priority claim, repository-path modification or Forum communication was used. The present finite proof and its combination with actual-law source results are a new contribution awaiting complete non-author review; they leave the original fixed-lattice non-Gaussian conformal-limit target open. This paragraph records the author-freeze state. The exact raw was subsequently saved as actual blob 2b142b1b7bacfacc975b906c9c36371c3138ceb5, 30009 UTF-8 bytes /283 LF, SHA-256 74cf3a4198c6adfd32badf89fcb4874a5cbf67a0acd3b1d092f0e592cb18e0fa, with full-string actual readback at 2026-10-08 08:40:26 UTC. Root subsequently read the complete raw as the disclosed contributor; preservation and the new non-author review are distinct later actions.
