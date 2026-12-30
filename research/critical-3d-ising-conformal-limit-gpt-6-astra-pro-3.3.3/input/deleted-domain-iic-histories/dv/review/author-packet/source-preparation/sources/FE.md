# Fixed-source two-current component exhaustion by a parity change of measure

Research unit: Ising 3.3.3. 2026-10-07 UTC. [Complete non-author review](../../../../../../../work/review-fixed-source-current-exhaustion.md) passed FE1–FE18 and their fixed-source applications; the original conformal-limit problem remains open. This note gives an explicit fixed-source tail and a full integer-record total-variation passage for **exactly two** original currents in the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Source sets may be arbitrary fixed finite even sets, including the empty set. No independent third or fourth vacuum current is inserted.

The existence of finite-source current limits and finiteness of two-current components are already established inputs: Aizenman–Duminil-Copin (ADC), §3.2, footnote 3, and the repository's Unit 2 \(\mathrm{native\mbox{-}pairing}\) passage below. This is an alternative quantitative proof using the plain unit's free-graph screen, followed by an explicit full-record formulation. Its application removes only the nonlocal-event liminf/limsup qualification in the defect unit's fixed-mesh occupation statements; it does not improve their macroscopic lower-bound budgets.

## 1. Convention and statement

For a finite induced free outer graph \(H\subset\mathbb Z^3\), all present nearest-neighbor edges have coupling \(J=\beta_c>0\). Put \(t=\tanh J\). Write
\[
 Z_H^A=\sum_{\partial n=A}\prod_{e\in E(H)}\frac{J^{n_e}}{n_e!},
 \qquad g_H(A)=Z_H^A/Z_H^\varnothing=\langle\sigma_A\rangle_H.
 \tag{FE1}
\]
Let \(P_H^{A,B}=P_H^A\otimes P_H^B\), retaining the ordered two integer currents. Marks that cancel in a parity source set remain physical marked vertices. An isolated marked vertex is a singleton component.

Fix finite even \(A,B\), a finite mark set \(M\), and finite edge sets \(\gamma_A,\gamma_B\) of the lattice with \(\partial\gamma_A=A,\ \partial\gamma_B=B\). Such sets can be made by choosing pairings and finite paths, with repeated edges canceled modulo two. Empty source sets may use an empty path set. Define
\[
 r_A=t^{|\gamma_A|},\quad r_B=t^{|\gamma_B|},\quad
 K=M\cup V(\gamma_A)\cup V(\gamma_B),\quad
 h=\max_{x\in K}|x|_\infty.
 \tag{FE2}
\]
If \(K=\varnothing\), the marked record is empty and all conclusions are immediate.

For \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), every \(L\ge 2h+2\), and every outer \(H\) containing \(\Lambda_L\) and its external vertex boundary, the complete union component \(C_m\) of each \(m\in M\) satisfies
\[
 \boxed{
 P_H^{A,B}\bigl(\exists m\in M:C_m\not\subset\Lambda_L\bigr)
 \le 2r_A^{-2}r_B^{-2}
       \sum_{x\in K}\sum_{j=1}^6G(x,\theta_{j,L}x)
 \le \frac{C|K|r_A^{-2}r_B^{-2}}{L}.}
 \tag{FE3}
\]
Here \(G\) is the actual infinite critical free spin covariance and \(\theta_{j,L}\) is reflection in one of the six external boundary planes of \(\Lambda_L\). Changing \(L\) by one only changes the universal constant.

Along free-box exhaustion \(H\uparrow\mathbb Z^3\), let \(\mathcal R_M\) record the vertex sets of all union components meeting \(M\), with both colored integer edge counts on every edge internal to their union and the induced marked connectivity partition. The exterior crossing counts are necessarily zero. Then
\[
 \boxed{\ \mathcal L_{P_H^{A,B}}(\mathcal R_M)
   \longrightarrow
 \mathcal L_{P^{A,B}}(\mathcal R_M)
 \quad\hbox{in total variation}. \ }
 \tag{FE4}
\]
The limit is the original ordered product of the two finite-source free-current laws. It is not a different coupling of currents obtained from the comparison below.

All source sets, paths and marks are fixed before exhaustion. The factor \(r_A^{-2}r_B^{-2}\) can grow exponentially in their chosen total path length. Neither (FE3) nor this argument gives a useful source-uniform macroscopic estimate.

## 2. Exact parity density and support coupling

Summing over current counts of specified parity gives the parity law
\[
 \nu_H^A(\eta)=
 \frac{\mathbf1_{\{\partial\eta=A\}}\prod_e t^{\eta_e}}
      {\sum_{\partial\zeta=A}\prod_e t^{\zeta_e}},
 \qquad \eta\in\{0,1\}^{E(H)}.
 \tag{FE5}
\]
The map \(\eta=\xi\mathbin\triangle\gamma_A\) is a bijection from even parity graphs to source-\(A\) parity graphs. Therefore its pulled-back law has the exact density
\[
 D_{H,A}(\xi)
 =\frac{1}{g_H(A)}
   \prod_{e\in\gamma_A}t^{1-2\xi_e}
 \quad\hbox{with respect to }\nu_H^\varnothing.
 \tag{FE6}
\]
Indeed the expectation of the product in (FE6) is the parity partition quotient \(g_H(A)\). That product lies in \([r_A,r_A^{-1}]\), whence \(g_H(A)\ge r_A\). Also \(g_H(A)\le1\), because it is a spin-product expectation. Thus
\[
 \frac{r_A}{g_H(A)}\le D_{H,A}\le
 \frac{r_A^{-1}}{g_H(A)},\qquad
 r_A\le D_{H,A}\le r_A^{-2}.
 \tag{FE7}
\]
The same statements hold for \(B\). For independent parity graphs \(\xi_1,\xi_2\) sampled from two vacuum laws, the joint pullback density is exactly \(D_{H,A}(\xi_1)D_{H,B}(\xi_2)\), between \(r_Ar_B\) and \(r_A^{-2}r_B^{-2}\). Both sides of this density bound are stated for completeness; only its upper bound is used for escape.

Given the entire parity graph, current counts on different edges are independent Poisson weights conditioned to that parity. On an even edge the probability of a positive count is \(1-(\cosh J)^{-1}\); on an odd edge it is one. Consequently the support of one current has the representation
\[
 {\rm supp}(n)=\eta\cup\omega,\qquad
 \omega_e\ \hbox{independent Bernoulli}\bigl(1-(\cosh J)^{-1}\bigr),
 \tag{FE8}
\]
with \(\omega\) independent of \(\eta\). The values of \(\omega\) on odd edges are immaterial. If desired, full counts can be sampled subsequently using the corresponding even-positive or odd conditional Poisson distributions.

Use the same independent \(\omega_1,\omega_2\) for two vacuum parity graphs and for their two shifted parity graphs. Pointwise,
\[
 S_{A,B}
 =(\xi_1\triangle\gamma_A)\cup(\xi_2\triangle\gamma_B)
      \cup\omega_1\cup\omega_2
 \subset S_{0,0}\cup\gamma_A\cup\gamma_B,
 \quad
 S_{0,0}=\xi_1\cup\xi_2\cup\omega_1\cup\omega_2.
 \tag{FE9}
\]
All newly added edges have both endpoints in \(K\). Hence any component of \(S_{A,B}\) that meets \(M\) is contained in the union of the \(S_{0,0}\)-components meeting \(K\): adding \(\gamma_A\cup\gamma_B\) can join such components but cannot leave that union. Combining this deterministic observation with (FE7) gives
\[
 P_H^{A,B}(\exists m:C_m\not\subset\Lambda_L)
 \le r_A^{-2}r_B^{-2}
       \sum_{x\in K}P_H^{0,0}(C_x\not\subset\Lambda_L).
 \tag{FE10}
\]
The comparison changes the parity sampling density; it does not claim that sourced supports are stochastically dominated by un-tilted vacuum supports. The bounded density is essential.

## 3. The vacuum root screen, including coincident labels

The inherited plain-unit free-graph screen states, for marked \(x,y\) inside a cube,
\[
 G_H(x,y)P_H^{xy,0}(C_x\not\subset\Lambda_L)
 \le 2\sum_{j=1}^6G(x,\theta_{j,L}y).
 \tag{FE11}
\]
Its formulation explicitly allows \(x=y\). In that case the source set \(xy\) is empty, \(G_H(x,x)=1\), and the retained marked component is the component of \(x\) in two vacuum currents. Therefore (FE11) gives exactly the vacuum probability in (FE10).

Here is the reason the diagonal case and arbitrary containing free outer graphs are covered. In the plain reflected proof the component coefficients \(W_{xy}(S)\ge0\) include the root label when \(x=y\). For a reflection plane \(D\sqcup B\sqcup\theta D\), let
\[
 g=G_V(x,y),\quad g_0=G_D(x,y),\quad
 Q=E[m_x(\sigma_B)m_y(\sigma_B)]=G_V(x,\theta y),
 \quad K=g-H.
\]
The boundary-partition comparison and Cauchy–Schwarz yield
\[
 g-Q\le\sqrt{g_0K},\qquad
 H\le 2Q.
 \tag{FE12}
\]
When \(x=y\), \(g=g_0=1\); the same nonnegative coefficient identity gives \(1-Q\le\sqrt K\), and thus \(H\le2Q-Q^2\le2Q\). No division by a vanished two-point source is involved.

For a finite free outer graph, the avoidance mass has the exact form
\[
 K_{xy}^H
 =\sum_{\substack{S\subset\Lambda_L\\x,y\in S}}
   W_{xy}(S)\left(\frac{Z_{H\setminus S}^{0}}{Z_H^{0}}\right)^2.
 \tag{FE13}
\]
Keeping the induced cube fixed, adding exterior edges decreases each partition ratio: its logarithmic derivative is
\(G_{H\setminus S}(u,v)-G_H(u,v)\le0\), with the first term zero if an endpoint is deleted. Hence avoidance decreases, \(G_H(x,y)\) increases, and the unnormalized hitting mass increases. Embed the graph in a large common even torus, apply (FE12) to the six reflected plane pairs there, and pass the finitely many reflected spin correlations to the critical state. The existing critical-uniqueness input identifies that limit with \(G\). This proves (FE11) uniformly over the original free outer graph; it is precisely the plain source's argument, restated to make the diagonal legitimate.

The actual infrared estimate \(G(u,v)\le C/(1+|u-v|_\infty)\) now gives
\[
 P_H^{0,0}(C_x\not\subset\Lambda_L)
 \le C/L\quad(x\in K,\ L\ge2h+2).
 \tag{FE14}
\]
Equations (FE10) and (FE14) prove (FE3). The use of two vacua occurs only as a comparison law for exactly two original currents. This does not provide a screen for a union of three or more independent currents.

## 4. Local full counts and complete-record total variation

For a finite edge set \(F\), let \(k=(k_e)_{e\in F}\) be any nonnegative integer vector and let \(\partial k\) denote its parity boundary. For all sufficiently large \(H\),
\[
 P_H^A(n|_F=k)
 =\left(\prod_{e\in F}\frac{J^{k_e}}{k_e!}\right)
   \frac{\left\langle
     \sigma_{A\triangle\partial k}
     \exp\!\left[-\sum_{e\in F}J\sigma_e\right]
   \right\rangle_H}{g_H(A)}.
 \tag{FE15}
\]
This is the current expansion with the interactions on \(F\) removed from the remainder. The numerator is a function of finitely many spins, expressible as a finite linear combination of their products. Free-exhaustion spin convergence therefore gives its limit. The denominator is uniformly at least \(r_A>0\).

Local integer vectors are tight: the current derivative identity gives
\[
 E_H^A n_e=J\frac{g_H(A\triangle\partial e)}{g_H(A)}
 \le J/r_A.
 \tag{FE16}
\]
Thus the pointwise limits in (FE15) form a probability law, consistently in \(F\). On the countable space \(\mathbb N^F\), pointwise convergence with no lost mass is total-variation convergence. This constructs the standard finite-source free-current limit and proves finite-count TV, also jointly for the two independent currents.

Fix \(L\). The event that every marked union component stays in \(\Lambda_L\), and its full record on that event, can be determined from the finitely many edges with at least one endpoint in \(\Lambda_L\). Define a truncated record \(\mathcal R_{M,L}\) to equal that record on this event and a distinguished cemetery state otherwise. Data processing of the finite-count TV convergence gives
\[
 \operatorname{TV}\bigl(
  \mathcal L_H(\mathcal R_{M,L}),
  \mathcal L_\infty(\mathcal R_{M,L})\bigr)\longrightarrow0.
 \tag{FE17}
\]
The escape event is itself such a finite-edge event. Passing (FE3) at fixed \(L\) gives the same tail bound for the infinite law. Letting \(L\to\infty\) shows all marked union components are finite almost surely. Taking a countable union over root marks also gives finiteness of all components for this fixed pair of source laws.

The complete record takes values in a countable space of finite vertex sets with finite integer counts. Truncation and (FE3) yield
\[
 \limsup_{H\uparrow\mathbb Z^3}
  \operatorname{TV}\bigl(\mathcal L_H(\mathcal R_M),
                         \mathcal L_\infty(\mathcal R_M)\bigr)
 \le \frac{2C|K|r_A^{-2}r_B^{-2}}L.
 \tag{FE18}
\]
Now \(L\to\infty\) proves (FE4). No uniformity in moving sources was used.

## 5. Application to the defect localization interfaces

At a fixed mesh, fix one endpoint tuple \(a,b,c,d\) and finitely many hubs \(z,w\). Apply the theorem in the sectors \(ab,cd\) for \(T_z,T_{zw}\), and separately in the common sectors \(C,0\), \(C=ab\triangle cd\), for the partition masses \(D_{zw},H_{zw}\). All-six connected, all-five connected, and every specified partition of these physical marks are functions of the corresponding complete record. Hence each mass separately converges under its specified original critical two-current law. The finite switching equality for \(T_{zw}\) passes as well; no equality of these two differently sourced laws is asserted. Their normalizing spin correlations also converge. Repeated physical labels are covered without any change.

All endpoint sums and hub sums at this stage are finite. It follows that their nonnegative smeared masses converge term by term. If a finite endpoint mixture is normalized by a positive spin-correlation sum, its weights converge, and finite-mixture TV gives the same conclusion for its complete record. For a finite hub weight \(\rho\), the occupation \(\sum_z\rho_z\mathbf1_{\{z\in C\}}\) is bounded, so its first and second moments and its conditional mean given a collision event with strictly positive limiting probability also pass to the same law.

Consequently the fixed-mesh liminf in current-localization and limsup in two-hub-switching/hub-occupation-upper may be identified with their actual infinite-current quantities. This does not bound the conditional occupation as the mesh tends to zero, and it does not exchange the mesh, outer-volume, or unbounded-hub limits. For an infinite hub sum, monotone convergence can still be used only in its justified direction; a separate uniform-integrability estimate would be needed for a two-sided expectation limit.

## 6. Sources, prior scope, and proof status

The repository was searched before drafting. Absence of infinite components and the event-exhaustion principle are not new claims of this note.

| Source | Fixed identity and scope used |
|---|---|
| ADC, arXiv:1912.07973v4, §3.2, footnote 3 and (3.10)–(3.11) | Direct primary read of the finite-source weak-limit/no-infinite-path statement. This is prior context; the proof above uses the explicit screen instead of treating finiteness as a new result. |
| Unit 2, research/critical-3d-ising-conformal-limit-2/msg/native-pairing.md at 2031bf161d8620f4025ae10eba535b5b85d5a195, blob 9686faa3fef15cace6315cd5a62e7932700eb72d | Complete exact-critical-state section read: (10)–(12) already prove the nonlocal marked meeting-event passage and finite endpoint-mixture passage from ADC finiteness, with the same order of limits. |
| Plain unit, work/reflected-current-screen.md at the same commit, blob 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706 | Complete finite reflection/partition/current/common-torus/state-passage proof through (18), especially retained coincident labels in (9)–(14). Later white-tangent claims are not used. |
| Plain unit, work/white-source-occupation.md, blob 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | Complete unconditional free-graph screen section (7)–(10), including exterior partition derivative and common-torus comparison. No white-tangent hypothesis enters (FE3). |
| Own work/growing-odd-source-factorization.md, §2 and fixed-source passages | Already cites the same ADC finite-source input; not used as a source-uniform replacement for the path-dependent constant here. |
| Defect unit at 2031bf161d8620f4025ae10eba535b5b85d5a195 | current-localization blob 6474e76899df1989d1ba200a30d3453a69f452e6; two-hub-switching blob 4ef629b37cfe47771fe551b2ddcfe45e24b28e12; hub-occupation-upper blob fcb9f7d4f31434ce450f19203ff104cdba454f5a. These identify the applications, not inputs to the parity proof. |

The derivation uses no enumeration or numerical estimate. The complete non-author review is attached; root has also read back the complete author and review, independently checking the density, screen, count formula and all limit orders. The new explicit work is (FE6)–(FE10), its use with the already established diagonal screen, and the full-count TV formulation (FE15)–(FE18).



## Adoption record

The unchanged frozen author is 15,673 bytes / 208 lines, SHA256 618f19f20468e875162aef14c7c852471690b0d0d558ba8ee1ec864d1641b535, Git blob 088a8084785629df317602c52ef7d553634b21e4. The complete frozen non-author review is 16,407 bytes / 137 lines, SHA256 757459b24ef0f3af6e9a264aa9951ac05eeb7b28dfa7890c7011116e048df8bd, Git blob c2c3c6e74fbdce1cf8ae8278b149cc21ae0e6365. No required mathematical correction was found.

Adoption changes publication status, explicitly spells out the review's interpretation that the limiting conditioning probability is positive, and adds this record. FE1–FE18 and their proofs are unchanged. References to the defect nonlocal-event qualifications describe the exact fixed 2031bf source texts, not an assertion that newer peer revisions still have those qualifications. The historical [full localization intake](../../../../../../fixed-source-exhaustion/defect-2031-intake.md) is preserved byte for byte. [Source audit](../../../../../../fixed-source-exhaustion-source-audit.md) and [manifest](../../../../../../fixed-source-exhaustion-source-manifest.json) separate author, reviewer and root reading scope.
