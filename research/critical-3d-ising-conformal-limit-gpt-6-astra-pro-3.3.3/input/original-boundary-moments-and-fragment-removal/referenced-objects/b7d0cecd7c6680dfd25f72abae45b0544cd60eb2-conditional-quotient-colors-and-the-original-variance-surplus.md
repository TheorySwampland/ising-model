# Conditional quotient colors and the original colored-variance surplus

Ising 3.3.3. CQA-v1 author candidate, 2026-10-12 UTC. Sole new-proof author: /root/p70_source_recovery. Root supplied the surplus/variance question, source navigation and coordination, not a new proof step. This manuscript requires a complete independent nonauthor review. The original three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.

The complete colored density has an exact conditional color law which is not the independent color law of the earlier raw-current step. On a finite graph it is an antiferromagnetic Ising law on the graph obtained by contracting the actual augmented components, with its true partition function. On the already constructed critical joint, its finite-component conditional law has the same interactions and the actual exterior color fields. This gives an original-law contact/exterior decomposition of the remaining variance.

The nearest-neighbor geometry pays two specific statements: the quotient has a frustrated triangle with strictly positive probability, and the small-diameter part of its fourth component-mass budget is \(O((\ell+1)^6/R^3)\). A source-weighted finite-quotient comparison then gives an explicit upper interface for \(s_R=\delta_R+\operatorname{Var}_{\mathcal B}\rho_R\). Its large-component comparison budget is still unpaid; neither variance collapse nor a positive original pool response follows.

## 1. The original finite joint and its complete conditional normalizer

Let \(G=(V_G,E_G)\) be a finite loopless free zero-field pair-ferromagnetic graph, with finite \(J_e\ge0\), and
\[
 Z_G=\sum_{\sigma\in\{\pm1\}^{V_G}}
             \exp\!\left(\sum_{e=uv}J_e\sigma_u\sigma_v\right),\qquad
 \eta=\mu_G\otimes\mu_G,\qquad q_x=\sigma_x\tau_x.
 \tag{CQA1}
\]
Here \(Z_G\) is the unnormalized spin sum for the original graph. The base \(\mathcal B\) is the original [CCV][ccv] and [P64][p64] construction: conditional on the two physical replicas, edges are independent and
\[
 \mathcal B(\omega_e=1\mid\sigma,\tau)
 =(1-e^{-4J_e})\,1_{\{\sigma_u=\sigma_v,\ \tau_u=\tau_v\}}.
 \tag{CQA2}
\]
Write \(\Omega=\{e:\omega_e=1\}\), with every isolated vertex retained as a component. This base coin is not the sourced-current augmentation coin \(1-e^{-2J_e}\).

For an open set of positive probability, every open edge has positive coupling, and \(q\) is constant on every complete \(\Omega\) component. Direct multiplication of the physical-spin weights and the conditional coin probabilities gives
\[
 \boxed{\ 
 \mathcal B(q,\Omega)=
 \frac{2^{k(\Omega)}}{Z_G^2}\,
 1_{\{q\ {\rm constant\ on\ }\Omega\}}\,
 \prod_{e\in\Omega}2\sinh(2J_e)
 \prod_{e=uv\notin\Omega}e^{-J_e(1+q_uq_v)} .
 \ }
 \tag{CQA3}
\]
To verify every factor, fix \((q,\Omega)\) and write \(\tau=q\sigma\). An open edge forces both replicas to agree and has combined weight \(e^{2J}(1-e^{-4J})=2\sinh(2J)\). On a closed equal-\(q\) edge, the combined weight is \(e^{2J}e^{-4J}=e^{-2J}\) if the first spins agree and \(e^{-2J}\) if they disagree. A closed unequal-\(q\) edge has weight one. After these cancellations the first-spin choices are exactly one independent sign for each open component, producing \(2^k\). In particular their conditional uniformity does not imply independent component \(q\)'s.

For distinct components define
\[
 J^\Omega_{CD}=\sum_{\substack{e=uv\\u\in C,\ v\in D}}J_e,\qquad
 Z^-_\Omega=\sum_{\xi\in\{\pm1\}^{\mathcal C(\Omega)}}
        \exp\!\left(-\sum_{C<D}J^\Omega_{CD}\xi_C\xi_D\right).
 \tag{CQA4}
\]
Parallel contacts are summed. All edges between different components are closed; closed edges within a component contribute constants. Thus
\[
 \boxed{\quad
 \mathcal B(q\mid\Omega)
 =\frac{\exp(-\sum_{C<D}J^\Omega_{CD}q_Cq_D)}{Z^-_\Omega}.
 \quad}
 \tag{CQA5}
\]
For example, the exact \(\Omega\) marginal is \(2^k A_\Omega Z^-_\Omega/Z_G^2\), where
\[
 A_\Omega=\prod_{e\in\Omega}2\sinh(2J_e)
 \prod_{\substack{e\notin\Omega\\{\rm intercomponent}}}e^{-J_e}
 \prod_{\substack{e\notin\Omega\\{\rm intracomponent}}}e^{-2J_e}.
\]
Consequently neither \(Z^-_\Omega\) nor an original \(Z_G\) is replaced by a ferromagnetic comparison normalizer. Components of source weight zero remain in CQA4–5 and can transmit color interactions.

## 2. The actual critical conditional law, with exterior colors retained

Now take the prescribed free critical nearest-neighbor state on \(\mathbb Z^3\), its independent replica, and the same conditional coins at \(\beta=\beta_c>0\). The already adopted complete-component construction, stated in [BFV][bfv] §9 and [WPV][wpv] §10, makes every base \(\Omega\) component finite almost surely. This is an inherited complete-component input; local convergence of current cylinders would not suffice.

Enumerate components measurably by a fixed enumeration of \(\mathbb Z^3\). Let \(\mathcal S\) be a finite collection of actual components specified from \(\Omega\) alone, for example a fixed finite set of indices in that enumeration; selection using their colors is not allowed here. Each \(J^\Omega_{CD}=\beta\) times its number of original contact edges is finite. Only finitely many components contact \(\mathcal S\). The following finite conditional probability on the existing critical joint is exact:
\[
 \boxed{\quad
 \mathcal B(q_{\mathcal S}=\xi\mid\Omega,q_{\mathcal S^c})
 =
 \frac{\exp\!\left[-\sum_{\substack{C<D\\C,D\in\mathcal S}}J^\Omega_{CD}\xi_C\xi_D
                  -\sum_{\substack{C\in\mathcal S\\D\notin\mathcal S}}
                         J^\Omega_{CD}\xi_Cq_D\right]}
      {Z^-_{\mathcal S\mid q_{\mathcal S^c}}}.
 \quad}
 \tag{CQA6}
\]
The denominator sums the displayed numerator over all \(2^{|\mathcal S|}\) assignments. It is positive and finite. This does not assert that the full infinite conditional law is a free Gibbs state on the random quotient or identify an infinite partition function.

Here is a direct proof with the actual boundary. First fix deterministic disjoint finite vertex sets which are complete open components on the event under consideration. Their being exact components is determined by their internal edges and closed complete boundaries. Flip \(\tau\) on any subcollection, preserving \(\sigma\) and \(\Omega\). This is an involution of the corresponding event. The original Ising finite-energy specification multiplies the physical probability by \(e^{-2J_e\tau_u\tau_v}\) on each edge crossing the flipped union.

Every such edge is closed. If \(\sigma_u=\sigma_v\), the conditional closed-coin likelihood contributes \(e^{4J_e\tau_u\tau_v}\); if \(\sigma_u\ne\sigma_v\), it contributes one. In both cases the combined ratio is exactly \(e^{2J_eq_uq_v}\). Unchanged edges have ratio one. Multiplying yields precisely the ratio between the two CQA6 weights. These finitely many ratios are strictly positive, so normalization determines the conditional law on all assignments. Testing against arbitrary bounded functions of \((\Omega,q_{\mathcal S^c})\) proves the conditional statement. Finally sum over the countable possible finite component sets. The finite-range spin specification used here itself passes from the free boxes by its bounded local conditional formula; no new thermodynamic theorem for the quotient is needed.

In particular,
\[
 \mathcal B(q_C=\xi\mid\Omega,q_{D\ne C})
 =\frac{e^{-\xi H_C}}{2\cosh H_C},\qquad
 H_C=\sum_{D\ne C}J^\Omega_{CD}q_D,\qquad
 \frac1{1+e^{2\beta|\partial C|}}\le
 \mathcal B(q_C=\xi\mid\Omega,q_{D\ne C}),
 \tag{CQA7}
\]
where \(\partial C\) is the set of original edges with exactly one endpoint in \(C\). Both colors have positive probability. The bound depends on the actual boundary size and is not a uniform positive bound for growing components.

For two components \(C\ne D\), condition on \(\mathscr F_{CD}=\sigma(\Omega,q_E:E\ne C,D)\). Put \(J=J^\Omega_{CD}\), \(H_C=\sum_{E\ne C,D}J^\Omega_{CE}q_E\), and similarly \(H_D\). If
\[
 Z_{CD}=\sum_{\xi,\zeta=\pm1}e^{-J\xi\zeta-H_C\xi-H_D\zeta},
 \qquad m_C^{CD}=E[q_C\mid\mathscr F_{CD}],\quad
 m_D^{CD}=E[q_D\mid\mathscr F_{CD}],
\]
then the exact two-by-two determinant gives
\[
 \boxed{\quad
 \operatorname{Cov}(q_C,q_D\mid\mathscr F_{CD})
 =-\chi_{CD},\qquad
 \chi_{CD}=\frac{8\sinh(2J^\Omega_{CD})}{Z_{CD}^2}\ge0.
 \quad}
 \tag{CQA8}
\]
Indeed the products of the two diagonal and the two off-diagonal unnormalized weights are \(e^{-2J}\) and \(e^{2J}\); covariance of two signs is four times the normalized determinant. The exterior fields cancel only in that numerator and remain in \(Z_{CD}\). For a pair with no direct contact, \(J=0\) and \(\chi_{CD}=0\).

## 3. Complete-source variance balances

Let \(w\ge0\) be nonzero and summable, with the original \(V=E_\mu M_w^2>0\), and define
\[
 W_C=\sum_{x\in C}w_x,\quad r_C=W_C^2/V,\quad
 \rho=\sum_Cr_C,\quad d=\sum_Cq_Cr_C,\quad T_4=\sum_Cr_C^2,
 \qquad v=\operatorname{Var}_{\mathcal B}\rho,\quad
 \delta=\frac{3V^2-E_\mu M_w^4}{2V^2}.
 \tag{CQA9}
\]
All sums use complete augmented components, not odd-support cores or the original raw-current root. The [BFV/WPV][wpv] moment contracts give
\[
 E\rho=1,\quad E\rho^k\le k!,\quad
 0\le v\le1-\delta,\qquad
 Ed^2=\delta+v,\qquad ET_4=\delta+\tfrac32v.
 \tag{CQA10}
\]
These identities are credited to those sources. Their constants can also be checked by the already valid conditional first-spin signs: the two fourth expansions are \(3\rho^2-2T_4\) and \(\rho^2+2d^2-2T_4\); the original replicas have unconditional mixed square \(E(M_1^2M_2^2)/V^2=1\).

Let \(A_{CD}(\Omega)=E[q_Cq_D\mid\Omega]\), so \(A_{CC}=1\). On a finite graph this is CQA5's actual antiferromagnetic correlation; on the critical joint it is the regular conditional correlation of the constructed field, with CQA6's local specification. Absolute summability, \(|A_{CD}|\le1\) and \(\rho<\infty\) imply
\[
 E[d^2\mid\Omega]=r^{\mathsf T}A r,\qquad
 \boxed{\quad \frac v2=E[T_4-r^{\mathsf T}A r]
                     =-2E\sum_{C<D}r_Cr_DA_{CD}.\quad}
 \tag{CQA11}
\]
The integrand in CQA11 can have either sign. Define
\[
 n_\Omega=2\sum_{C<D}r_Cr_D(-A_{CD})_+,\qquad
 p_\Omega=2\sum_{C<D}r_Cr_D(A_{CD})_+ .
\]
Then
\[
 \boxed{\quad v+2Ep_\Omega=2En_\Omega,\qquad
 \delta=E[T_4-3n_\Omega+3p_\Omega].\quad}
 \tag{CQA12}
\]
Both budgets in the first equality are nonnegative; the positive color correlations have not been dropped.

CQA8 gives a second, spatially explicit balance. Set
\[
 L=2E\sum_{C<D}r_Cr_D\chi_{CD},\qquad
 R_\pm=2E\sum_{C<D}r_Cr_D(m_C^{CD}m_D^{CD})_\pm .
\]
The conditional identity \(E[q_Cq_D\mid\mathscr F_{CD}]=m_C^{CD}m_D^{CD}-\chi_{CD}\), followed by the tower property, proves
\[
 \boxed{\qquad \frac v2+R_+=L+R_- .\qquad}
 \tag{CQA13}
\]
Here \(L\ge0\) uses only direct original contacts between distinct augmented components. \(R_\pm\ge0\) retain the exterior-color mean products, including pairs without a direct contact. They are not discarded by the sign of the conditional covariance. All series are integrable: \(\chi_{CD}\le1\), \(|m_C^{CD}m_D^{CD}|\le1\), and \(2\sum_{C<D}r_Cr_D\le\rho^2\), whose expectation is at most two.

The hidden-mark, unselected colored source law remains exactly \(\rho\,\mathcal B\), as in [FQE7][fqe]. Since \(\rho\) is \(\Omega\)-measurable, its conditional \(q\) law given \(\Omega\) is unchanged wherever its marginal has positive mass. This is only that stated marginal. Inserting a completed density \(j\) gives a further factor \(E_{\overline P}[j\mid q,\Omega]\); CQA5 or CQA6 cannot erase it, either original ordered source pair, or retained integer data.

## 4. Two actual obstructions and the already paid general counterexample

A bipartite original lattice does not make its contracted quotient bipartite. Consider one elementary square in the actual critical \(\mathbb Z^3\) joint. Require exactly one of its four edges to be open and every other original edge incident to its four vertices to be closed. There are twenty distinct incident edges: four in the square and sixteen leaving it. The resulting components at that square are its contracted pair and two isolated vertices, with a triangle of positive quotient couplings between them.

This event has a genuine lower probability. Put
\[
 a_\beta=(1+e^{12\beta})^{-1},\qquad p_*=1-e^{-4\beta}.
\]
The original finite-energy formula gives probability at least \(a_\beta^4\) that one replica is plus on all four sites. Both independent replicas give at least \(a_\beta^8\). Conditional on those spins, the required open edge is eligible, and each of the other nineteen edges has closed probability at least \(1-p_*\). Thus
\[
 \boxed{\quad
 \mathcal B(\hbox{the specified contracted triangle})
 \ge a_\beta^8p_*(1-p_*)^{19}>0 .
 \quad}
 \tag{CQA14}
\]
Extra edges between the three quotient vertices and outside components do not remove that triangle. A sign change \(q_C\mapsto s_Cq_C\) which made every negative interaction positive would require \(s_Cs_D=-1\) on all three triangle edges, an impossibility after multiplying them. Hence an almost-sure unfrustrated gauge reduction is excluded in the original critical model. This statement is qualitative; its local lower bound has not been turned into a growing-source variance floor.

Separately, the CQA11 integrand is not pointwise nonnegative even on a finite free nearest-neighbor subgraph with positive Gaussian source coefficients. On a three-vertex path \(u-v-z\) at coupling \(J>0\), take \(\Omega=\varnothing\), an event of positive original probability. CQA5 gives
\[
 A_{uv}=A_{vz}=-t,\qquad A_{uz}=t^2,\qquad t=\tanh J.
\]
For end weights \(a>0\) and middle weight \(a\sqrt\eta\), put \(r=a^2/V\). Then
\[
 T_4-E[d^2\mid\Omega=\varnothing]=2tr^2(2\eta-t)<0
       \quad\hbox{if }0<\eta<t/2.
 \tag{CQA15}
\]
This follows by summing the two negative edge terms and the positive endpoint term; \(V\) is the actual variance of that finite model. It can be an exact restriction of the unshifted Gaussian \(w_R\): take \(v=(L,L,0)\), \(u=(L-1,L,0)\), \(z=(L,L-1,0)\). The middle-to-end squared weight ratio is \(\eta=e^{-(2L-1)/R^2}\), which is less than \(t/2\) for sufficiently large integer \(L\). This is a finite three-site restriction, not a counterexample for the complete critical Gaussian source.

Finally, [GCV][gcv] has already proved a different original-kernel obstruction: Curie–Weiss graphs with \(J_n=(1-\varepsilon_n)/n\), \(\varepsilon_n\to0\), \(n\varepsilon_n^2\to\infty\) and \(n\varepsilon_n^3\to0\) have Gaussian physical magnetization moments and \(\delta_n\to0\), while \(v_n\to1\) and \(\rho_n\) tends to an exponential law. This is the actual colored-FK base of those graphs, not a freely chosen latent model. Their degree and individual couplings vary; they are not the original nearest-neighbor critical \(\mathbb Z^3\). GCV, its complete review and [LTS][lts]'s existing thermal-score/noise identities were read before this candidate. None is claimed anew.

## 5. A finite source-weighted comparison with a measurable remaining budget

For each finite quotient let \(G^+_\Omega(C,D)\) be the zero-field ferromagnetic correlation with couplings \(+J^\Omega_{CD}\) and its own true partition function \(Z^+_\Omega\). The fully read [Defect fourth-clock comparison][defect] permits repeated labels and gives
\[
 |A_{CD}|\le G^+_\Omega(C,D).
 \tag{CQA16}
\]
Indeed its four-label comparison at \((C,C,C,D)\) has fourth cumulants \(-2A_{CD}\) and \(-2G^+_\Omega(C,D)\). This is an application of that paid finite signed comparison, not a new comparison theorem or an equality between the two partition functions.

Define the actual nonnegative finite-quotient quantity
\[
 \Theta_\Omega=2\sum_{C<D}r_Cr_DG^+_\Omega(C,D),\qquad
 \mathcal G_a=\{\Theta_\Omega\le aT_4\},\qquad
 e_a=E_{\mathcal B}[T_4\,1_{\mathcal G_a^c}],
 \qquad 0\le a<\tfrac13.
 \tag{CQA17}
\]
The weights and expectation remain those of the original model. CQA16 and positivity of the conditional square give simultaneously
\[
 T_4-r^{\mathsf T}Ar\le\Theta_\Omega,\qquad
 T_4-r^{\mathsf T}Ar\le T_4 .
\]
Apply the first on \(\mathcal G_a\), the second on its complement, and use CQA10–11:
\[
 \frac v2\le a\,ET_4+(1-a)e_a
           =a\delta+\frac{3a}2v+(1-a)e_a.
\]
Solving only with the positive denominator \(1-3a\) proves
\[
 \boxed{\quad
 v\le\frac{2a}{1-3a}\delta+\frac{2(1-a)}{1-3a}e_a,\qquad
 s=\delta+v\le\frac{1-a}{1-3a}(\delta+2e_a).
 \quad}
 \tag{CQA18}
\]
The restriction \(a<1/3\) is essential to this absorption. No pointwise sign for the CQA11 loss was needed.

This condition has concrete finite instances. If the matrix \(G^+_\Omega-I\) has Euclidean operator norm at most \(a\), then \(\Theta_\Omega=r^{\mathsf T}(G^+_\Omega-I)r\le aT_4\). For a graph of disjoint edges with \(\tanh J_e\le a<1/3\), every realized quotient is still a disjoint union of edges and isolates. Its off-diagonal correlation blocks have norm \(\tanh J_e\), so \(e_a=0\) and CQA18 is an unconditional bound for that entire class. The same norm assertion is not made for the critical cubic quotient.

For later probability estimates, let \(\epsilon=\mathcal B(\mathcal G_a^c)\). The already paid factorial moments give the actual tail conversion
\[
 e_a\le
 \min\left\{\frac32,\sqrt{24\epsilon},
       \epsilon\,[1+4\log^2(16/\epsilon)]\right\},\quad 0<\epsilon\le1,
 \qquad e_a=0\ \hbox{if }\epsilon=0 .
 \tag{CQA19}
\]
Here \(T_4\le\rho^2\), \(ET_4\le3/2\), and Cauchy uses \(E\rho^4\le24\). For the logarithmic bound, the nonnegative series and \(E\rho^{k+2}\le(k+2)!\) give \(E[\rho^2e^{\rho/2}]\le16\). Split at \(H=2\log(16/\epsilon)\): the lower part is at most \(H^2\epsilon\), and the upper part is at most \(16e^{-H/2}=\epsilon\). This uses no independence of the event and the source density.

The condition is not automatically paid by moments or Gaussian physical limits. Applied to the existing GCV family, CQA18 forces
\[
 \liminf_n e_{a,n}\ge\frac{1-3a}{2(1-a)}>0 .
 \tag{CQA20}
\]
This follows from its actual \(\delta_n\to0\), \(v_n\to1\). It is a qualification of this sufficient comparison route, not a new critical-lattice impossibility theorem.

## 6. A paid cubic component part and a legal critical comparison interface

Fix a real \(R\ge1\) and the entire original \(w_R(x)=e^{-|x|_2^2/(2R^2)}\), its \(W_R\), \(V_R\) and \(\delta_R\). For a component of \(\ell^\infty\) diameter at most \(\ell\ge0\), the number of vertices is at most \((\lfloor\ell\rfloor+1)^3\). Since \(w_R\le1\), in any finite precursor, or directly on the completed critical joint,
\[
 \sum_{\operatorname{diam}_\infty C\le\ell}r_C^2
 \le\frac{(\ell+1)^6}{V}\rho,\qquad
 E\sum_{\operatorname{diam}_\infty C\le\ell}r_C^2
 \le\frac{(\ell+1)^6}{V}.
 \tag{CQA21}
\]
The same estimate holds with a truncated source using that model's true \(V\). For the full original source, nonnegative two-point correlations and the cube \(|x|_\infty\le\lfloor R\rfloor\) give
\[
 V_R\ge\sum_x w_R(x)^2
 \ge e^{-3}(2\lfloor R\rfloor+1)^3
 \ge e^{-3}R^3 .
 \tag{CQA22}
\]
Thus this small-diameter contribution is at most \(e^3(\ell+1)^6/R^3\), without a small-Binder or a selected-scale assumption.

For the comparison involving \(G^+_\Omega\), an infinite free-quotient identification would be an extra unsupported step. Use instead these explicit ordered finite quantities. Let \(\Lambda_n=[-n,n]^3\cap\mathbb Z^3\), \(w_R^{(n)}=w_R1_{\Lambda_n}\), and first take the original free Ising graph \(\Lambda_L\) at \(\beta_c\), \(L\ge n\), with that source and its own true \(V_{L,n}\). Use CQA17 on its complete finite quotient. Define
\[
 b_{a,R}(\ell)=
 \limsup_{n\to\infty}\ \limsup_{L\to\infty}
 E_{\mathcal B_{\Lambda_L}}\!
 \left[
  1_{\{\Theta_{L,n}>aT_{4,L,n}\}}
  \sum_{\operatorname{diam}_\infty C>\ell}r_{C,L,n}^{\,2}
 \right].
 \tag{CQA23}
\]
The geometry is that of the whole finite graph's augmented components, including portions outside the source cutoff. The real parameters \(R,a,\ell\) and integer \(n\) are fixed before the outer \(L\) limit. The successive limsups define a finite number in \([0,3/2]\); they assert no convergence or uniqueness of an auxiliary infinite ferromagnetic quotient.

For each \(L,n\), split \(e_a\) by component diameter and apply CQA21 to its small part. CQA18 gives the corresponding bound for \(s_{L,n}\). At fixed \(n\), the inherited complete-component construction passes the original \(\rho,d,T_4\) moments through the outer free boxes, and \(V_{L,n}\to V_n>0\). It does not require convergence of the auxiliary \(\Theta\) or its threshold event, since only the indicated upper limit is used. Then remove the source cutoff at this fixed \(R\).

For clarity, this last removal has deterministic bounds: if \(W_n=\sum w_R^{(n)}\), then for any partition into components,
\[
 0\le\sum_C W_C^2-\sum_C(W_C^{(n)})^2\le W_R^2-W_n^2,
 \qquad
 0\le\sum_C W_C^4-\sum_C(W_C^{(n)})^4\le W_R^4-W_n^4 .
\]
The signed \(d\) numerator has absolute difference at most \(W_R^2-W_n^2\). Spin second and fourth moments obey the same deterministic source-tail controls, and \(V_n\to V_R>0\). These prove convergence of the needed normalized moments and \(s_n\to s_R\), with the complete original source restored before any \(R\) limit. They yield
\[
 \boxed{\quad
 s_R\le\frac{1-a}{1-3a}
 \left[
 \delta_R+2e^3\frac{(\ell+1)^6}{R^3}+2b_{a,R}(\ell)
 \right],\qquad R\ge1\ {\rm real}.
 \quad}
 \tag{CQA24}
\]
This is an unconditional inequality with an explicitly defined remaining budget. The limiting masses and \(\delta_R\) retain the original \(V_R\); the displayed cubic term uses its lower bound CQA22. A finite-box variance has not been substituted into the original physical experiment.

Consequently, on one specified unbounded real-\(R\) family, \(\ell_R=o(R^{1/2})\), \(\delta_R\to0\) and \(b_{a,R}(\ell_R)\to0\) would imply \(s_R\to0\). The displayed small-component term is paid. The large-component budget, including its actual quotient correlations, has not been shown to vanish on the original critical model. CQA24 is sufficient; it is not a necessity claim or a proof that this particular comparison route is optimal.

## 7. The unchanged physical observation interface and remaining work

To connect only what is justified, retain [FQE1–10][fqe]'s exact experiment. The original \(P_R\) samples both independent ordered priors
\(\pi_R(a,b)=w_R(a)w_R(b)G_{ab}/V_R\) and \(\pi_R(x,y)\), the full integer currents with sources \((a\triangle b,\varnothing)\), and their actual ordinary completed record \(\beta\). The original pool is \(E_\beta\), including queried-zero endpoints. A nonnegative \(j_R\) is measurable before the unchanged physical kernel and independent Gaussian noise, with \(B_{2,R}=\|j_R\|_{L^2(P_R)}<\infty\) and mass \(m_R=E_{P_R}j_R\).

After appending that same kernel, the actual target and observer remain
\[
 U_R=M_1M_2/V_R,\qquad
 Y_z^i=\sqrt{\alpha w_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i,\qquad
 \mathcal O_R=\sigma(\beta,Y_{E_\beta}^1,Y_{E_\beta}^2).
\]
The unnormalized energy is \(\mathcal E_{j_R}(\alpha)=
\int(E_{j_R\overline P_R/m_R}[U_R\mid\mathcal O_R])^2
\,d(j_R\overline P_R)\) if \(m_R>0\), and zero otherwise. FQE's already paid fifth original pool moment and density theorem give
\[
 \mathcal E_{j_R}(\alpha)
 \le C_{20}\alpha^2 B_{2,R}K_5^2\Psi_{20}(s_R)^2.
 \tag{CQA25}
\]
Here \(K_5=p_D^{-1}\mathfrak C_5^{1/5}\), \(p_D=\tanh^2\beta_c\),
\(\mathfrak C_5=(73368+259\cdot10^{12})/16\);
\(C_{20}=[1+2\sqrt2(3/2)^{1/20}]^2\);
and \(\Psi_{20}(0)=0\),
\(\Psi_{20}(s)=\{s[1+\{2\log(A_{20}/s)\}^{19}]\}^{1/20}\) for \(0<s\le1\), with \(A_{20}=2+2^{22}21!\). All these constants and the whole-predictor theorem belong to FQE/LQE/F5, not this candidate.

Let \(h_R\) be the right-hand side of CQA24 and set
\(\overline\Psi_{20}(u)=\sup_{0\le t\le\min(u,1)}\Psi_{20}(t)\) for \(u\ge0\).
Since the modulus is continuous at zero and \(0\le s_R\le1\), the justified substitution is
\[
 \boxed{\quad
 \mathcal E_{j_R}(\alpha)
 \le C_{20}\alpha^2 B_{2,R}K_5^2
             \overline\Psi_{20}(h_R)^2 .
 \quad}
 \tag{CQA26}
\]
This keeps the real physical observer and both true source priors. Uniform \(B_{2,R}\), together with the three same-family vanishing conditions following CQA24, would make \(\alpha^{-2}\mathcal E_{j_R}(\alpha)\to0\) for every choice of positive finite strengths on that family. Normalization by a positive selected mass instead requires the actual \(B_{2,R}/m_R\); a positive mass at each scale alone does not pay that ratio.

CQA26 supplies an upper interface only. The actual completed density, its mass, the same-pool response \(J_R\), terminal restoration and any positive original response floor remain separate. Conditioning raw residual-current colors before augmentation is also a different sigma field from the present \(q\mid\Omega\). Neither the finite conditional partition in CQA5 nor its critical local version makes a color constraint free under a selected current law.

The contribution here is the explicit original quotient-color law and critical local specification, the contact/exterior variance identities, the two genuine sign/gauge obstructions, and the small-component payment in a carefully ordered sufficient comparison. GCV's general counterexample, BFV's original boundary-fragment variance representation, WPV's moment/source identities, LTS's thermal-score/noise decomposition, and FQE's optimal-energy upper theorem remain credited to their authors. AV's annealed-mask variance collapse was also completely read; its different mask and its pair-ferromagnetic representation do not identify the present original \(\mathcal B\) variance.

The separate formation and source records distinguish complete current readings, same-actor earlier readings, navigation-only bodies, historical self-reviews and genuine complete nonauthor reviews. No received helper or mathematical program was executed. No other unit or remote file was modified. The missing large-component/outer-color estimate is left visible; the original conformal-limit theorem has not been proved.

[ccv]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/current-colored-variance-capture.md
[p64]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/prediction-at-weak-observation-strength.md
[bfv]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-fragments-and-the-original-colored-fk-variance-budget.md
[wpv]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-pool-response-and-colored-fk-variance.md
[gcv]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/curie-weiss-gaussian-field-and-colored-variance-gap.md
[lts]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-thermal-scores-and-the-original-colored-variance-gap.md
[defect]: https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[fqe]: https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-current-moment-and-all-real-quadratic-prediction.md
