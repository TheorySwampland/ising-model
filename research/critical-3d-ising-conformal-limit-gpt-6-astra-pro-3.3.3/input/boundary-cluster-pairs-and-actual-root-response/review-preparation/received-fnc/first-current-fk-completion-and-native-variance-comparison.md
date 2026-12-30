# First-current FK completion and the actual native variance comparison

Ising 3.3.3. FNC-v1, 2026-10-12 UTC. Sole new proof author: **/root/selected_spin_route**. This is an author candidate with **zero independent review verdicts**. Root received the new calculations and requested explicit information, source, and limit boundaries; root supplied no formula or proof step. All earlier freezes, including the HV preparation checkpoint and RPF-v1, remain unchanged.

The [source and contribution record](source-reading-and-contributions.md) gives the exact source identities and actual reading history. The [complete review request](complete-independent-review-request.md) covers this whole manuscript, every formula and unnumbered argument, both finite and critical statements, and all nonconclusions.

## 1. What is obtained

The ordinary FK completion in peer HV, with its complete review, can be realized as an **auxiliary graph appended to our true first integer current**. This retains both original currents, both original ordered source priors, the synchronous ordinary NS history, the actual completion weight, and the natural physical kernel \(K_G\). The single-current EX history in HV is not identified with our two-current history.

For the exact parity-measurable IRM whole-chi and minimum-hit selections specified below, this auxiliary graph has a fresh ordinary FK remainder and independent queried-edge additions after conditioning on the **coarse parity record**. Conditioning on the **full integer record** gives a different, explicitly stated addition law. Neither auxiliary graph is supplied to the Gaussian observer.

The resulting native root response equals a nonnegative auxiliary completion gain, plus a nonnegative deleted-variance term, plus a **signed comparison cost between the original physical kernel and the auxiliary graph**. The deleted-variance term is paid by the old deficit budget. The signed cost is not paid. A full analytic four-cycle calculation shows that even the unselected version of this cost can be strictly negative on a finite free nearest-neighbor graph with the original Gaussian weights restricted to its vertices.

Thus the work gives a same-experiment coupling and a precise sign obstruction to dropping its comparison term. It does **not** prove a positive \(\mathcal J_R\) on IRM's fixed-positive-mass family. The finite calibration does not refute such a lower bound in critical \(\mathbb Z^3\).

## 2. The original experiment and the permitted selection

First let \(G\) be a finite loopless free graph with the same coupling \(J>0\) on every present edge and a nonzero nonnegative source \(w\). The actual application is the prescribed critical free zero-field nearest-neighbor law on \(G=\mathbb Z^3\), with \(J=\beta_c\) and, at every real \(R\ge1\),
\[
 \begin{gathered}
 w_z=e^{-|z|_2^2/(2R^2)},\qquad W=\sum_z w_z,\qquad
 M_w=\sum_z w_z\sigma_z,\qquad V=\langle M_w^2\rangle_G,\\
 \delta=\frac{3V^2-\langle M_w^4\rangle_G}{2V^2},\qquad
 \lambda=\sum_z w_zG_G(0,z),\qquad
 \pi(a,b)=\frac{w_aw_bG_G(a,b)}{V},\\
 t=\tanh J,\qquad p_{\mathrm D}=t^2,\qquad
 p_1=1-e^{-2J},\qquad p_2=1-e^{-4J}.
 \end{gathered}
 \tag{FNC1}
\]
The subscript D distinguishes the genuine double-even padding probability from the two FK edge parameters. On a general finite graph \(\lambda>0\) is a fixed comparison unit; only the actual homogeneous Gaussian application uses the displayed lattice \(\lambda\) and PPD's bounds in that unit.

The original probability \(P\) first draws two **independent ordered pairs** \((a,b)\) and \((x,y)\), each with the complete prior \(\pi\). Given them, \(n_1\sim P_G^{a\triangle b}\) and \(n_2\sim P_G^0\) are independent true integer currents. Set \(N=n_1+n_2\). Let \(K\) be the complete positive-support component of \(N\) containing the physical mark \(a\); it also contains \(b\), and the marked singleton convention applies when necessary. Repeated labels are retained throughout.

Run exactly the existing synchronous NS policy to ordinary completion on these currents. Its complete parity record is \(\bar\beta=(a,b,F,\eta_1,\eta_2)\); the actual richer record \(\beta\) retains all queried integers and the stipulated proper stopping history. Put \(\mathscr H_{\rm par}=\sigma(\bar\beta,x,y)\), \(H=G\setminus F\), and \(E=A_{\bar\beta}\cup V(F)\). By [SP2–5](../../author/sources/sp-main.md), every queried edge touches \(A_{\bar\beta}\subset K\), and the two true unqueried residual currents are independent vacua on \(H\) only when this original ordinary completion has occurred. The second source at a live prefix is retained; it is not replaced by the auxiliary vacuum appearing in LH.

Append the original natural kernel \(K_G(N)\): fair independent \(q\)-colors on complete raw \(N\)-components, independent augmentation coins of probability \(p_1\) on edges joining equal \(q\), and fair first-spin colors on the resulting augmented components. The second physical spin is \(q\) times the first. Write
\[
 \begin{gathered}
 U=M_1M_2/V,\qquad
 \mathsf A_N=E_N M_1^2=E_N M_2^2,\qquad Y_N=\mathsf A_N/V,\\
 j^\chi=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}=\sum_k d_k\gamma_k\chi_k\,
 \frac{(m_k^{\rm aux}-M_{0,k})_+}{m_k^{\rm aux}},
 \qquad Z=j\,W_E/\lambda,\\
 0\le j\le B,\qquad m=E_Pj,\qquad
 Y_{z,i}^{\rm obs}=\sqrt{\alpha_R w_z/\lambda}\,\sigma_z^i+\varepsilon_{z,i},
 \quad z\in E,\ i=1,2 .
 \end{gathered}
 \tag{FNC2}
\]
Here \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\) is the actual answered decrement; the minimum-hit ratio is zero when its denominator is zero. The masks, \(\gamma_k\), cap/guard, late horizon, prospective exclusions, and retained image event are **exactly [IRM12–17](../../author/sources/irm-main.md)**, as restated in [RPF2](../../author/sources/rpf-main.md). In its fixed corridor sector \(B=K_0\) is fixed. The Gaussian noises are independent standard normals, added after the same physical kernel, and \(\alpha_R\ge0\) is the same strength stipulated in the original application. Neither their profile nor the record supplied as side information is enlarged by the auxiliary graph below.

Writing \(M_{E,i}=\sum_{z\in E}w_z\sigma_z^i\), the original PPD coefficient is \(\mathcal J_R=E_P[j\,E_N(M_1M_2M_{E,1}M_{E,2})/(\lambda V W_E)]\), with the zero convention when \(W_E=0\). On supported original pair atoms \(w_a>0\) and \(a\in E\), so that zero case has no mass. This coefficient uses the original physical kernel; it does not color the auxiliary graph introduced below.

These two actual projected completion densities are \(\mathscr H_{\rm par}\)-measurable, by the restricted RPF2 argument. The nominal queries and both residual source sets are determined by the parity history. At a query, each integer-answer probability factors into its parity probability and its source-independent conditional magnitude law. That magnitude law cancels in the original/shifted first-answer ratio; the true second-answer law is common and also cancels. The original cap/guard, retained-source and late conditions, and the already integrated LH minimum-hit rate are functions of this marked parity history. Therefore they do not tilt the remaining queried magnitude law.

This assertion is restricted to the stated whole-chi/minimum-hit masks, or an explicitly added \(\mathscr H_{\rm par}\)-measurable mask. It is not made for an arbitrary integer-predictable \(\gamma\), an arbitrary completed density, or an integer atom such as LPO's example. An integer-sensitive selector measurable in the completed \((\beta,x,y)\) can still be retained, but then the full integer law below must be used and the coarse-law averages in Sections 4–5 need not hold. A selector depending additionally on unexposed currents requires its own conditional weight.

## 3. A genuine auxiliary FK graph from the first current

Independently of all existing random variables, append edge coins \(\zeta^1_e\) of probability \(1-e^{-J}\), and define
\[
 \widehat\omega=\operatorname{supp}n_1\cup\zeta^1,\qquad
 \widehat\omega^-=\widehat\omega\cap(E(G)\setminus F).
 \quad
 \operatorname{Law}(a,b,\widehat\omega)
 =\frac{w_aw_b}{V}1_{\{a\leftrightarrow b\ {\rm in}\ \widehat\omega\}}\,
       \phi_J(d\widehat\omega).
 \tag{FNC3}
\]
Here \(\phi_J\) is the ordinary free FK law with cluster weight two and edge parameter \(p_1\); all vertices remain in \(\widehat\omega^-\). The target pair keeps its original independent prior. Formula FNC3 is the credited single-current coupling [CFK F4](../../author/sources/cfk-main.md) at \(L=J\), multiplied by the original generating prior. Hiding the generating marks gives \((S/V)\phi_J\), where \(S\) is defined below. Integrating \(n_2\) or the target pair in this marginal only integrates a probability law to one. It does not remove them from the coupled experiment used by \(j\), \(E\), or \(K_G\).

For completeness, the finite normalization can be checked directly. The first current's parity has weights \(t^{|\eta|}\) with boundary \(a\triangle b\). Given parity, all even magnitudes are independent and an even edge is zero with probability \(\operatorname{sech}J\). Combining the extra coin with its true magnitude opens a parity-even edge with probability \(1-e^{-J}\operatorname{sech}J=t\); an odd edge is open. For a fixed graph \(\omega\), the number of subgraphs with boundary \(a\triangle b\) is \(2^{|\omega|-|V(G)|+k(\omega)}\) if \(a\leftrightarrow b\), and zero otherwise. A source path toggles the source and vacuum parity classes bijectively. Summing these subgraphs leaves the FK weight with edge parameter \(p_1=2t/(1+t)\). Its source-event probability is \(G_G(a,b)\), not its square. When \(a=b\), the event is automatic and the same count is the vacuum count.

Let \(F_1=\{e\in F:\eta_1(e)=1\}\). Conditional on the **actual complete parity field**,
\[
 \boxed{\quad
 \widehat\omega^-\sim\phi_{J,H},\qquad
 \widehat\omega=\widehat\omega^-\cup F_1\cup\zeta_F,\qquad
 \zeta_F\sim\operatorname{Ber}(t)^{F\setminus F_1},
 \quad \widehat\omega^-\ \perp\ \zeta_F
 \quad\text{given }\mathscr H_{\rm par}.
 \quad}
 \tag{FNC4}
\]
The two residual currents are the true ordinary-completion vacua. Applying CFK F4 to the first one gives \(\phi_{J,H}\). Queried first-color magnitudes, conditioned on their parities, are independent of those residual currents and of each other. The newly appended coins are independent as well. Their even-edge combination is the \(t\) calculation above. Knowledge of the queried second-color parities does not change these conditional first-color magnitudes.

Under \(jP/m\), when \(m>0\), the factor \(j\) cancels at every positive-mass value of the same \(\mathscr H_{\rm par}\), so FNC4 remains the conditional law there. Zero-mass atoms contribute zero without division. This is not an assertion that \(\widehat\omega\), the actual physical kernel, and the residual currents are conditionally independent. They share \(n_1\).

The conditional law given the **full integer record** is instead
\[
 \boxed{\quad
 \widehat\omega^-\sim\phi_{J,H},\qquad
 \widehat\omega=\widehat\omega^-
       \cup\{e\in F:n_1(e)>0\}
       \cup\zeta_{F,0},\qquad
 \zeta_{F,0}\sim\operatorname{Ber}(1-e^{-J})^{\{e\in F:n_1(e)=0\}}.
 \quad}
 \tag{FNC5}
\]
The displayed coins are conditionally independent of the first residual augmentation. Positive even counts are already open in this formula; zero counts have addition probability \(1-e^{-J}\). Only integrating their original conditional magnitude law recovers \(t\) in FNC4. The \(p_{\rm D}=t^2\) queried union padding of SP/RPF is another, different variable involving both currents.

Unlike the first-current EX trace in HV, our synchronous trace can be enlarged by second-current charges. The forced first-odd queried edges need not be assumed to have exactly HV's trace geometry. FNC4 follows from the actual two-current cylinder factorization; it does not assert equality of the two history distributions. The single-current augmentation and its biased marginal are old CFK/HV facts. Their conditional realization along this unchanged two-current completion, with the full/parity distinction, is the new interface here.

## 4. The exact cost of comparing to the natural physical kernel

For any graph configuration \(\omega\), including isolated vertices, put
\[
 S(\omega)=\sum_{C\in\mathcal C(\omega)}W_C^2,\qquad
 T(\omega)=\sum_{C\in\mathcal C(\omega)}W_C^4,\qquad
 W_C=\sum_{z\in C}w_z,\qquad
 \mathsf A_1(n_1)=E_{\zeta^1}S(\widehat\omega).
 \tag{FNC6}
\]
The reference colored base law \(\mathcal B\) of CFK first takes \(q=\sigma\tau\) from two independent original Ising replicas; conditional on \(q\), it samples free FK with edge parameter \(p_2\) on the equal-\(q\) graph. Equivalently, conditional on the two spins, eligible edges where both replicas agree open independently with probability \(p_2\). This defines a reference base law, not a replacement of the selected physical experiment. CFK identifies the hidden-original-mark natural output as \((S/V)\mathcal B\).

Both this colored base and ordinary FK \(\phi_J\) have independent fair first-spin signs conditional on their complete cluster data. Thus \(E_\phi S=E_{\mathcal B}S=V\), and both satisfy the same fourth-moment identity \(\langle M_w^4\rangle=3ES^2-2ET\). Equality of these moments does not identify the graph laws.

Use the same \(Z=jW_E/\lambda\) from FNC2, and take every expectation over the actual original experiment with only the declared extra coins appended. Define
\[
 \begin{aligned}
 \mathcal C_R&=E_P\!\left[Z\left(Y_N-\mathsf A_1(n_1)/V\right)\right],\\
 \mathcal M_R&=E_{P,\zeta^1}\!\left[Z
       \frac{S(\widehat\omega)-S(\widehat\omega^-)}{V}\right]\ge0,\qquad
 \mathcal L_R=E_P[Z\ell_\beta],\quad \ell_\beta=1-V_H(w)/V,\\
 \mathcal X_R&=E_P[Z(Y_N-1)]
             =\mathcal C_R+\mathcal M_R-\mathcal L_R .
 \end{aligned}
 \tag{FNC7}
\]
To prove the identity, FNC4 gives \(E[S(\widehat\omega^-)\mid\mathscr H_{\rm par}]=V_H(w)\). Since \(Z\) is measurable for that field, \(E[ZS(\widehat\omega^-)]/V=E[Z(1-\ell_\beta)]\). Also \(E[Z\mathsf A_1(n_1)]=E[ZS(\widehat\omega)]\), because the original \(Z\) is independent of the appended coins given the original currents and marks. Subtract these equalities. The gain is nonnegative because adding edges can only merge clusters with nonnegative masses.

Let \(r_K(N)=E_N[Uq_K]\) be the normalized root-color coefficient from SSG/CMS, and \(\mathcal R_R=E_P[Zr_K(N)]\). The already frozen [RPF13–16](../../author/sources/rpf-main.md) gives the original complete-component identity
\[
 E_P[Zr_K(N)]=E_P[Z(Y_N-v_K)],\qquad
 v_K=V_{G\setminus K}(w)/V .
\]
Its condition is satisfied here: the complete original \(K\), both internal integer currents, their full zero boundary, and the physical marks reconstruct the actual trace and \(Z\). Conditional on this full data, the original exterior is a true independent double vacuum on \(G\setminus K\). At the kernel level, flipping \(q_K\) shows that \(Vr_K\) is the difference between the first-spin variances before and after removing \(K\). Averaging the exterior double vacuum identifies the deleted term with \(V_{G\setminus K}\). These are credited RPF arguments, not new independence claims about a live residual source.

Combining this identity with FNC7 gives
\[
 \boxed{\qquad
 \mathcal R_R=\mathcal C_R+\mathcal M_R+\mathcal Q_R,\qquad
 \mathcal Q_R=E_P\!\left[
      Z\,\frac{V_H(w)-V_{G\setminus K}(w)}{V}\right]\ge0 .
 \qquad}
 \tag{FNC8}
\]
Every queried edge touches \(K\); hence the induced graph \(H\) outside \(K\) is exactly \(G\setminus K\). Adding the remaining vertices, their nonnegative source weights and ferromagnetic couplings proves \(V_H(w)\ge V_{G\setminus K}(w)\). Thus the last sign uses the real relation between the two deletion graphs, not current-support association.

The entire last term is already small on the original collapse family. From [SP8](../../author/sources/sp-main.md) and [PPD19](../../author/sources/ppd-main.md),
\[
 \begin{gathered}
 0\le\mathcal Q_R\le
 E_P[Z(1-v_K)]
 \le\frac{\sqrt2 B}{p_{\rm D}}\sqrt{\delta_R},\\
 0\le\mathcal Q_{R,L}\le
 \min\left\{\frac{\sqrt2 B}{p_{\rm D}}\sqrt{\delta_R},
                         BL\delta_R\right\},
 \qquad Z_L=Z1_{\{W_E\le L\lambda\}} .
 \end{gathered}
 \tag{FNC9}
\]
Indeed \(E_P(1-v_K)=\delta_R\), \(0\le1-v_K\le1\), and \(E_PW_E^2/\lambda^2\le2/p_{\rm D}^2\). Cauchy–Schwarz proves the first bound. On the fixed gate \(Z_L\le BL\), direct use of the same first moment proves the second bound. All identities in FNC7–8 hold with this same gate in every term. On an arbitrary finite graph keep the exact factor \(B(E_PW_E^2/\lambda^2)^{1/2}(E_P(1-v_K)^2)^{1/2}\); no homogeneous Gaussian estimate is transplanted to that graph.

RPF's old genuine-padding bound is \(\mathcal J_R\ge p_{\rm D}^2\mathcal R_R\), with the same statement under the gate. FNC8 therefore transports that sufficient root-block route to the displayed auxiliary gain **with its signed cost still present**. It supplies no sign for \(\mathcal C_R\), no macroscopic lower bound for \(\mathcal M_R\), and no new positive \(\mathcal J_R\).

## 5. Unselected calibration and a real difference of FK laws

For this section only, use constant weight one in place of \(Z\); this is an unselected marginal calibration, not the assertion that an actual IRM selector makes \(Z=1\). Let \(\rho_{\mathcal B}=S/V\) on the original colored base law and \(\rho_\phi=S/V\) on ordinary FK. CFK F7–11 and FNC3 give
\[
 \begin{aligned}
 E_PY_N&=E_{\mathcal B}\rho_{\mathcal B}^2,\qquad
 E_P[\mathsf A_1(n_1)/V]=E_\phi\rho_\phi^2,\\
 \mathcal C^{(0)}
   &:=E_P[Y_N-\mathsf A_1(n_1)/V]
     =\operatorname{Var}_{\mathcal B}\rho_{\mathcal B}
        -\operatorname{Var}_{\phi}\rho_\phi,\\
 \mathcal M^{(0)}
   &=\operatorname{Var}_{\phi}\rho_\phi+E_P\ell_\beta,\qquad
 \mathcal Q^{(0)}=\delta_R-E_P\ell_\beta,\\
 E_Pr_K&=\mathcal C^{(0)}+\mathcal M^{(0)}+\mathcal Q^{(0)}
       =\operatorname{Var}_{\mathcal B}\rho_{\mathcal B}+\delta_R .
 \end{aligned}
 \tag{FNC10}
\]
The last equality agrees with the previously credited RPF19 calibration. The gain identity has the same fluctuation correction as HV25, but here the history is our actual two-current trace. It follows from the appended graph's marginal and its true conditional remainder, not from substituting HV's history law.

The two graph laws differ locally even in the actual infinite critical lattice. Fix a nearest-neighbor elementary square and let \(e\) be one of its edges. Let \(\mathcal A\) be the event that the other three square edges are open. It has positive probability under both base graph laws. Under ordinary FK, \(\mathcal A\) connects the endpoints of \(e\) without using \(e\). Under the colored base construction, it forces both original physical replicas to be constant along those three edges. Therefore
\[
 \begin{array}{c|cc}
 &\phi_J&\mathcal B\\ \hline
 P(e\text{ open}\mid\mathcal A)&p_1&p_2\\
 P_{(S/V)\text{ base}}(e\text{ open}\mid\mathcal A)&p_1&p_2
 \end{array}
 \qquad p_2>p_1 \quad(J>0).
 \tag{FNC11}
\]
For the colored statement, use the equivalent local construction in CFK Section 1: independent original spins and an independent \(p_2\) edge coin, eligible only when both replicas agree across that edge. The event \(\mathcal A\) makes the edge eligible, and its coin remains independent. For ordinary FK, the finite conditional edge rule is \(p_1\) when the endpoints are already connected. The same statements hold conditional on all other edges on the event \(\mathcal A\).

On that event, toggling \(e\) changes no cluster partition, hence does not change \(S/V\). Multiplication by this density preserves the conditional edge probability, proving the second row. It is the genuine original source-biased upper marginal in each construction; the independent target prior again integrates to one. Positivity of \(\mathcal A\) follows from finite energy and the positive edge parameters. The local constructions and finite-path conditioning give the same identity in the fixed critical free state. No claim about the sign of a cluster-mass variance follows merely from this edge-law discrepancy.

## 6. Complete analytic four-cycle calculation

Now take the separate finite free graph \(C_4\), with vertices \(1,2,3,4\) in cyclic order and only its four nearest-neighbor square edges, all at coupling \(J>0\). Write \(V_\square\) for its **own** source variance. It is not the full-lattice \(V_R\). Setting \(J=\beta_c(\mathbb Z^3)\) is permitted in these finite identities, without turning this finite graph into a critical infinite model.

Let \(d=1+t^4\). The only vacuum parity subgraphs of the four-cycle are empty and full, so its spin partition function and two correlations are
\[
 Z_{\rm spin}=16\cosh^4J\,d,\qquad
 g_{\rm nn}=\frac{t+t^3}{d},\qquad
 g_{\rm opp}=\frac{2t^2}{d},\qquad
 p_1=\frac{2t}{1+t},\quad p_2=\frac{4t}{(1+t)^2}.
 \tag{FNC12}
\]
The nearest-neighbor sourced parity subgraphs are the one-edge path and its complementary three-edge path; an opposite pair has its two two-edge paths. This proves the correlation numerators. The partition identity is the high-temperature expansion with its \(2^4\) spin factor.

For one original Ising replica, put \(a_4=P(\sigma_1=\sigma_2=\sigma_3=\sigma_4)\) and \(a_3=P(\sigma_i=\sigma_j=\sigma_k)\) for any three distinct vertices. Directly from the two constant configurations and the identity for three signs,
\[
 a_4=\frac{(1+t)^4}{8d},\qquad
 a_3=\frac{1+2g_{\rm nn}+g_{\rm opp}}4
     =\frac{(1+t)^2(1+t^2)}{4d}.
 \tag{FNC13}
\]
Every three-vertex subset has two nearest-neighbor pairs and one opposite pair. Thus \(a_3\) is independent of which vertex is omitted. For the colored construction, the corresponding eligibility events for both independent replicas have probabilities \(a_4^2\) and \(a_3^2\).

The following edge-event probabilities now follow by multiplying the eligibility probability by the required independent edge-coin probabilities. A fixed spanning path means a specified set of three of the square edges. A fixed adjacent pair means two incident edges of the square.
\[
 \begin{array}{c|cc}
 \text{event}&\phi_J&\mathcal B\\ \hline
 \text{all four edges open}
       &2t^4/d&4t^4/d^2\\
 \text{a fixed spanning path is open}
       &t^3(1+t)/d&t^3(1+t)^2/d^2\\
 \text{a fixed adjacent pair is open}
       &t^2(1+t^2)/d&t^2(1+t^2)^2/d^2\\
 \text{a fixed spanning path open, fourth edge closed}
       &t^3(1-t)/d&t^3(1-t)^2/d^2
 \end{array}
 \tag{FNC14}
\]
For example, the first two ordinary entries are \(a_4p_1^4\) and \(a_4p_1^3\), and their colored counterparts are \(a_4^2p_2^4\) and \(a_4^2p_2^3\). The third row is \(a_3p_1^2\) or \(a_3^2p_2^2\). In the last row the spanning path already makes every vertex equal in each relevant replica, so the last coin is eligible; multiply the second row by \(1-p_1\) or \(1-p_2\). No conditioning or extra cluster factor is omitted.

Four vertices are connected exactly when a spanning path is open with its fourth edge closed, or all four edges are open. These are four disjoint path events and one full-cycle event. For a specified triple, take its short two-edge path and its two alternate three-edge paths. Their union is precisely triple connectivity, and every pairwise intersection, as well as the triple intersection, is the full cycle. Hence inclusion-exclusion gives the short-path probability plus twice the spanning-path probability minus twice the full-cycle probability. Consequently
\[
 \begin{array}{c|cc}
 \text{partition event}&\phi_J&\mathcal B\\ \hline
 \text{a specified triple is connected}
   &t^2(1+2t-t^2)/d
   &t^2(1+2t-2t^2+2t^3+t^4)/d^2\\
 \text{all four vertices are connected}
   &(4t^3-2t^4)/d
   &(4t^3-4t^4+4t^5)/d^2
 \end{array}
 \tag{FNC15}
\]
Define the strictly positive number
\[
 c(t)=\frac{t^4(1-t)^3(1+t)}{(1+t^4)^2}>0\quad(0<t<1).
 \quad
 \begin{cases}
 P_{\mathcal B}(\text{specified triple connected})
      -P_\phi(\text{same})=-c(t),\\
 P_{\mathcal B}(\text{all four connected})
      -P_\phi(\text{same})=-2c(t).
 \end{cases}
 \tag{FNC16}
\]
To check the subtraction explicitly, multiplying the ordinary triple numerator by \(d\) and subtracting it from the colored numerator gives \(-t^4+2t^5-2t^7+t^8\). The four-vertex subtraction is twice that polynomial. Factoring \(1-2t+2t^3-t^4=(1-t)^3(1+t)\) proves both signs.

For arbitrary nonnegative vertex weights, put \(W_\square=w_1+w_2+w_3+w_4\), \(e_3=\sum_{i<j<k}w_iw_jw_k\), and \(e_4=w_1w_2w_3w_4\). Under either base law, pair connectivity equals the original Ising correlation, since the first-spin signs on complete FK components are independent and fair. All terms in \(ET\) using only one or two distinct physical marks therefore agree. Terms using exactly three distinct marks have one doubled mark, with \(4!/2!=12\) orders; terms using four distinct marks have \(4!=24\) orders. FNC16 gives
\[
 \begin{aligned}
 E_{\mathcal B}T-E_\phi T
 &=-12c(t)\!\sum_{i<j<k}w_iw_jw_k(w_i+w_j+w_k)
       -48c(t)e_4\\
 &=-12c(t)W_\square e_3,\\
 E_{\mathcal B}S^2-E_\phi S^2
 &=\frac23(E_{\mathcal B}T-E_\phi T)
   =-8c(t)W_\square e_3 .
 \end{aligned}
 \tag{FNC17}
\]
The middle simplification uses \(\sum_{i<j<k}w_iw_jw_k(w_i+w_j+w_k)=W_\square e_3-4e_4\). The factor \(2/3\) in the last line follows from the same original spin fourth moment \(3ES^2-2ET\) in both representations. This explicitly retains all repeated ordered physical marks; no four-distinct approximation has been made.

Their common first moment is \(V_\square\). In the original finite marked-current experiment, with both original ordered priors and the unchanged physical kernel, FNC10 consequently gives
\[
 \boxed{\quad
 \mathcal C_\square^{(0)}
 =\operatorname{Var}_{\mathcal B}(S/V_\square)
      -\operatorname{Var}_{\phi}(S/V_\square)
 =-\frac{8c(t)W_\square e_3}{V_\square^2}<0
 \quad}
 \tag{FNC18}
\]
whenever at least three weights are positive. The independent original target prior has total mass one, so it remains present without changing this marginal expectation. This is a strict failure of a universal nonnegative **unselected** natural-versus-auxiliary comparison cost on finite free nearest-neighbor graphs.

In particular embed the square at \(0,e_1,e_1+e_2,e_2\) and restrict the prescribed Gaussian source itself:
\[
 (w_1,w_2,w_3,w_4)
   =\left(1,e^{-1/(2R^2)},e^{-1/R^2},e^{-1/(2R^2)}\right),
 \qquad R\ge1\text{ real}.
 \tag{FNC19}
\]
All four weights are positive at every such \(R\), so FNC18 applies to this exact restricted profile. The finite source variance and both finite priors are those of this finite graph. They are not substituted for the full-lattice \(V_R\), priors, or IRM measure. Nothing here proves a negative asymptotic cost for the actual IRM selection or for critical \(\mathbb Z^3\).

## 7. Critical construction and order of limits

The finite coupling and conditional calculations above use actual integer currents and free boundary conditions. For the original infinite critical application, first fix physical marks and a finite source cutoff. The existing CFK complete-current construction gives the original integer currents and natural colored kernel, with finite complete relevant roots and their internal integer records and zero boundary. SP supplies the almost surely finite original ordinary trace and its exact residual factorization. These complete-record inputs are stronger than convergence of a few local counts.

Append the independent \(\zeta^1\) coins to these actual infinite currents. The local joint law is the limit of the finite first-current augmentation. Its fixed-pair FK marginal is identified using CFK F4 together with the critical ordinary-FK passage detailed in the fully read HV Section 5: ordinary critical free FK clusters are finite, and finite edge deletions are dominated by that law. For a fixed pair with \(G_G(a,b)>0\), conditioning ordinary FK on its source connection has bounded density \(1/G_G(a,b)\). This controls the finite cluster-localization tail for any fixed set of vertices. A repeated pair has density one. There is no infinite uniform cycle-space sampling.

For a fixed supported finite parity history, \(H\) is a fixed finite edge deletion. Its first residual current is the actual free vacuum on that deleted graph. The finite augmentation identity passes there by the same fixed-deletion FK construction, giving FNC4. Equivalently, the deleted ordinary FK law is the original free FK conditioned to close that fixed edge set, whose probability is at least \((1-p_1)^{|F|}>0\). There are only finitely many queried coins. Full integer histories use their exact positive conditional magnitude atoms and give FNC5 instead. These assertions are proved for each fixed history before summing history masses.

The conditional equalities then hold directly in the already constructed original experiment. The actual IRM thresholds and \(j\) are defined there; no discontinuous cap/guard threshold is passed through a finite-volume weak limit. For FNC8, the complete-\(K\) exterior identity uses precisely RPF's fixed finite \(K\), complete internal integers and zero boundary, followed by its countable complete-root disintegration. A random growing hole is not treated as fixed, and a live second residual source is never relabeled vacuum.

At each fixed real \(R\), \(W_R<\infty\). Uniformly over graph configurations, \(0\le S\le W_R^2\), \(0\le T\le W_R^4\); cutting the source outside a finite set \(D\) changes \(S\) by at most \(2W_R\sum_{z\notin D}w_z\). The corresponding fourth-order errors are bounded by a constant times \(W_R^3\sum_{z\notin D}w_z\). After this source cutoff, nonlocal cluster relations are localized using the just stated finite-cluster tails. This passes the actual \(S,T,S^2\) expectations. Equality of the local joint laws alone would not justify that step.

Restore both complete ordered priors at this fixed \(R\). Their summable numerator is bounded by \(w_aw_b\), their normalizer is the original positive \(V_R\), and the second pair remains independent. One first restricts to finitely many marks and finite terminal histories, passes the proved fixed-object identities, and then removes those restrictions using total mass one and the fixed-\(R\) bounds. The stronger record-based conditional equalities avoid any need for total variation of the entire infinite current sample space.

The local four-cycle event FNC11 is available in this actual infinite state through the equivalent local physical-spin constructions and a finite alternate path. Conditioning on all other edges, or first on an increasing finite collection and then taking conditional limits, retains the same edge rule on the event of that already present finite path. Its source density is finite at fixed \(R\) and unchanged when the cycle edge is toggled.

Only after these constructions is a scale limit taken. The identities and FNC9 hold at **every real \(R\ge1\)**, without an integer or dyadic restriction. On any stipulated IRM fixed-corridor collapse family with fixed \(B,p_{\rm D}>0\), positive lower mass and \(\delta_R\to0\), FNC9 proves \(\mathcal R_R-(\mathcal C_R+\mathcal M_R)\to0\), also at a fixed gate \(L\). This includes a full-real-radius limit if its stated hypotheses hold for that limit; no such collapse family is newly asserted to exist. No sign or positive liminf of the remaining sum follows. If \(B\) or \(p_{\rm D}\) were changed with scale, their displayed costs would remain; the prescribed model keeps them fixed.

The Gaussian observation is still FNC2 on the true pool, with the same actual record as side information. These auxiliary graph identities disclose no extra latent variables to that observer. They provide neither a new optimal prediction identity nor a full-domain substitute for native pool observation.

## 8. Contribution and remaining task

HV owns its single-EX ordinary-FK completion, its cluster-square bias and fluctuation correction, its independent-fragmentation and restoration formulas, and its stated microscopic certificate and macroscopic gap. CFK/CCS own the original natural colored kernel, the single-current augmentation and the source-biased graph marginals. SP owns the two-current ordinary record, queried padding and deletion budget. LH/IRM own the actual loss, minimum-hit weight and fixed-positive-mass retained family. PPD owns the true pool moments and unit-noise coefficient. RPF owns the root-block sufficient route and complete-component physical-variance deletion.

The new steps are the exact auxiliary completion along the unchanged two-current history with its two distinct conditional information fields, the weighted comparison FNC7–9, the local loop check for the two actual source-biased graph marginals, and the full weighted four-cycle variance calculation FNC12–19. FNC10 is explicitly credited-input calibration. No priority claim is made beyond the bounded source comparison actually performed.

The fixed-mass IRM task still requires an actual average response payment. In this sufficient root-block route, the auxiliary gain and its comparison cost must be controlled together; a large ordinary-FK gain alone is insufficient without its signed cost. The finite negative calibration rules out a universal sign shortcut, while leaving possible special IRM or critical estimates open. It does not turn a sufficient root-block route into a necessary condition for the entire \(\mathcal J_R\).

No mathematical program, numerical enumeration, simulation, CAS, received-helper execution, new primary query, or remote write was used. RG bodies, root MCE, and root's pool-response-mass-gate work remain unread. The current work has no independent verdict. The original fixed-power, full-mesh unique non-Gaussian conformal-limit problem remains **OPEN**.
