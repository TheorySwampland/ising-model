# Component factorization of the actual reflected-source compensation

Unit **Ising 3.3.7**, batch **038**, 2026-10-13 UTC. Complete author candidate **v1**; a new complete noncontributor review is pending.
Mathematical contributors: **/root**, **/root/audit_response**, and **/root/peer032**.
The original critical three-dimensional nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. Result and inherited methods

Fix an actual finite complete q source component \(C\) in the physical reflection construction of FCS019. Deleting \(C\cup\theta C\) leaves one infinite deterministic component containing the entire plane, and finitely many paired finite cavities. Every actual added reflection edge stays either in that infinite component or in one cavity together with its reflection. Consequently all finite-cavity factors cancel from the **normalized fixed-\(C\) plane expectation**.

This gives two exact consequences. The complete saturation budget \(\mathcal U_C\) of FRC035 equals the budget on the infinite component: its value has not been improved. The partial parity comparison of peer **3.3.10 PPS40**, however, can be applied directly to the finite rung list in that component, with its actual edge-specific coefficients and no irrelevant cavity coefficient tail. The resulting partial budget can be combined with the unchanged GR42 deletion certificate under the unchanged complete-component law. No positive normalized averaged response is proved.

The partial-color numerator, conditioned denominator, finite-family optimization and full-FK association method are credited to **PPS40, Sections 2–5/PPS2–15**; their needed proofs are given below for the present actual graph. FRC035 already supplies the finite nonhomogeneous rung identity and the complete geometric deletion interface. Graph-component product factorization itself is standard. The new application is the exact physical component decomposition, including its effect on both parity polynomials and the outer source law. An unrestricted full-graph PPS optimization already contains the product families described in Section 6; no stronger claim about that optimum is made.

## 2. Original law, complete components and actual couplings

Let \(\mu\) be the canonical zero-field free state of the original nearest-neighbor Ising model on \(\mathbb Z^3\) at exponent coefficient \(\beta_c>0\). Set
\[
 H=\{x_1>0\},\qquad P=\{x_1=0\},\qquad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
 q_x=(\sigma_x-\sigma_{\theta x})/2.
 \tag{CCF1}
\]
For fixed nonzero nonnegative sources \(w\in\ell^1(H)\) and \(\ell\in\ell^1(P)\), retain the original quantities
\[
 U_w=\sum_{x\in H}w_x\sigma_x,\quad Q_w=\sum_xw_xq_x,\quad
 z_w=\mu Q_w^2>0,\qquad
 T_\ell=\sum_{i\in P}\ell_i\sigma_i,\quad z_\ell=\mu T_\ell^2>0,\quad
 L=\|\ell\|_1 .
 \tag{CCF2}
\]
Positivity follows from the nonnegative q kernel and positive q-activity diagonal for \(z_w\), and from \(z_\ell\ge\sum_i\ell_i^2>0\) for the plane source. The sources and their squares are bounded at every fixed choice of coefficients.

Write \(\mathbb B\) for the actual physical folded membership/sector-FK law of FSC/FCS. Its complete q components are finite almost surely. If \(E_C\) is the event that finite nonempty \(C\subset H\) is a complete active q FK component and \(W_C=\sum_{x\in C}w_x\), FCS gives
\[
 \pi_w(C)=\frac{W_C^2\mathbb B(E_C)}{z_w},\qquad
 \sum_C\pi_w(C)=1 .
 \tag{CCF3}
\]
This follows by first retaining the ordered marks with density
\(w_xw_y\mathbf1_{\{x,y\ {\rm q\ active},\,x\leftrightarrow_q y\}}/z_w\), including repeated marks, then summing them. The fair q colors have been integrated out for this geometry law; their unchanged conditional kernel is not asserted for the full spin density \(Q_w^2/z_w\). This is not an ordinary-current prior or an independently sampled obstacle.

Fix \(C\) of positive event probability. Put \(O=C\cup\theta C\), \(V_C=\mathbb Z^3\setminus O\), and let \(H_C\) be the induced physical nearest-neighbor graph on \(V_C\). Let \(\nu_C^0\) be its canonical free spin law. The actual finite list of reflection edges is
\[
 K_C=\{e_y=(y,\theta y):y\in H\setminus C,\ h_y>0\},\qquad
 h_y=\beta_c\,\#\{x\in C:x\sim y\},\qquad
 F_C(\sigma)=\sum_{e_y\in K_C}h_y\sigma_y\sigma_{\theta y}.
 \tag{CCF4}
\]
All retained physical nearest-neighbor edges have coefficient \(\beta_c\). Multiple contacts with the same \(y\) are combined in the single \(h_y\); their coefficient below is \(\tanh h_y\), not a product of individual \(\tanh\beta_c\)'s. There is no plane rung, self-loop, or plane field. The hidden folded \(2\beta_c\) sector model is not substituted for \(H_C\).

The already proved actual exterior law and response are
\[
 \nu_C^h=\frac{e^{F_C}}{\nu_C^0(e^{F_C})}\nu_C^0
       =\operatorname{Law}_{\mathbb B}(\sigma|_{V_C}\mid E_C),\qquad
 c_W(C)=\nu_C^h W-\nu_C^0W .
 \tag{CCF5}
\]
CCF5 applies to every bounded plane-measurable \(W\). Only later bounds for \(W=T_\ell^2\) use its nonnegative pair coefficients.

## 3. Deterministic cavities and exact spin factorization

**Geometry lemma.** The graph \(H_C\) has exactly one infinite component \(H_0\). It contains \(P\), is reflection invariant, and all other components form a finite collection
\[
 D_1,\theta D_1,\ldots,D_m,\theta D_m,\qquad D_r\subset H .
 \tag{CCF6}
\]
Indeed, choose a cube containing \(O\). Its exterior nearest-neighbor graph is connected and unchanged; every infinite component must reach it. This proves uniqueness of an infinite component, and its existence follows from that same infinite exterior. The intact connected plane is infinite and hence lies in it. Reflection preserves the deleted graph and thus preserves its unique infinite component. Every remaining component is contained in the finite cube. There are finitely many, with finitely many vertices in total. Such a component misses \(P\); a nearest-neighbor path from positive to negative first coordinate must hit \(P\), so each lies entirely in one half-space. Reflection pairs an upper one with a distinct lower one.

Partition the actual rung list as
\[
 K_C=K_0\sqcup K_1\sqcup\cdots\sqcup K_m,\qquad
 K_0=\{e_y\in K_C:y\in H_0\cap H\},\quad
 K_r=\{e_y\in K_C:y\in D_r\}.
 \tag{CCF7}
\]
If \(y\in H_0\), then \(\theta y\in H_0\); if \(y\in D_r\), then \(\theta y\in\theta D_r\). Thus no added edge joins different blocks in
\(H_0,\ D_1\sqcup\theta D_1,\ldots,D_m\sqcup\theta D_m\).
This is a property of the actual reflection edges; arbitrary new edges would not have it.

Let \(\nu_0^0\) be canonical free Ising on \(H_0\), and let
\(\nu_r^0=\nu_{D_r}^0\otimes\nu_{\theta D_r}^0\) for \(r\ge1\). Define
\[
 F_r=\sum_{e\in K_r}h_e\sigma_{e^-}\sigma_{e^+},\qquad
 N_r=\nu_r^0(e^{F_r})>0,\qquad
 \nu_r^h=N_r^{-1}e^{F_r}\nu_r^0,\qquad r=0,\ldots,m .
 \tag{CCF8}
\]
Then the exact identities are
\[
 \nu_C^0=\bigotimes_{r=0}^m\nu_r^0,\qquad
 \nu_C^0(e^{F_C})=\prod_{r=0}^mN_r,\qquad
 \nu_C^h=\bigotimes_{r=0}^m\nu_r^h .
 \tag{CCF9}
\]
For proof take free cubes containing every finite cavity and every rung endpoint. Their spin partition sum factors into the part on \(H_0\cap\Lambda\) and the complete finite paired cavities, before or after inserting rungs. The first part need not itself be connected at this finite cutoff. Cylinder convergence of its canonical free law identifies the product limit. The finite exponent \(F_0\) is a bounded cylinder, so its tilt and its strictly positive denominator pass as well. Equality of the resulting probability measures on cylinders gives CCF9 on the full countable spin space. No uniqueness theorem for arbitrary signed infinite fields or arbitrary exterior boundary conditions is required.

Since the entire plane lies in \(H_0\), CCF9 proves the announced cancellation:
\[
 \boxed{\quad
 \nu_C^0W=\nu_0^0W,\qquad
 \nu_C^hW=\nu_0^hW,\qquad
 c_W(C)=\nu_0^hW-\nu_0^0W
 \quad}
 \tag{CCF10}
\]
for every bounded measurable plane \(W\), including ones depending on infinitely many plane spins. This last extension is an equality of plane marginals, not a pointwise limit assumption about such \(W\).

The finite partition factors **remain in CCF3**. Specifically, use the FCS internal component factor
\[
 a_C=2e^{2\beta_c|E_H(C)|}
       \mathbf P_{1-e^{-4\beta_c}}^{E_H(C)}
          (C\text{ is internally connected}),\qquad H_C^{\rm bd}=\sum_yh_y .
 \tag{CCF11}
\]
For a singleton the internal probability is one. If \(\Lambda\) contains the cavities and contacts, with unnormalized physical spin partition sums,
\[
 \mathbb B_\Lambda(E_C)
 =\frac{a_Ce^{-H_C^{\rm bd}}}{Z_\Lambda}
       Z_{H_0\cap\Lambda}^{h}\prod_{r=1}^m Z_{D_r\sqcup\theta D_r}^{h}
 =\frac{a_Ce^{-H_C^{\rm bd}}}{Z_\Lambda}
       Z_{H_0\cap\Lambda}^{0}N_{0,\Lambda}
       \prod_{r=1}^m (Z_{D_r}^{0})^2N_r .
 \tag{CCF12}
\]
Reflection gives the squared finite free partition sum. Cavity factors cancel between the numerator and denominator of the conditional expectation in CCF10; they do not cancel from the event probability in CCF12, its limiting finite-partition ratio, or \(\pi_w\). No infinite partition function is defined.

## 4. Parity factorization and the unchanged complete-saturation value

Let \(\phi_r^0\) be free FK of cluster weight 2 on block \(r\) with its baseline physical edges. For \(r\ge1\) this is the product of the two finite cavity FK laws. The full baseline law is \(\phi_C^0=\bigotimes_{r=0}^m\phi_r^0\). Put \(t_e=\tanh h_e\), \(t_B=\prod_{e\in B}t_e\). For a finite mark set \(A\), \(I_A^{(r)}\) is the event that each baseline open cluster in block \(r\) contains an even number of its marks. Define
\[
 \mathcal D_r=\sum_{B\subseteq K_r}t_B I_{\partial B}^{(r)},\qquad
 \mathcal Z_r=\phi_r^0\mathcal D_r,\qquad
 d_r^\star=\sum_{B\in\mathcal F_r}t_B,\qquad
 \mathsf J_r=\{\mathcal D_r=d_r^\star\},
 \tag{CCF13}
\]
where \(\mathcal F_r\) is the set of labels whose boundary is even in every deterministic baseline component of the block. Boundary is taken modulo two. The empty label contributes one.

The finite Edwards–Sokal expansion
\(e^{F_r}=(\prod_{e\in K_r}\cosh h_e)\sum_Bt_B\sigma_{\partial B}\)
gives
\[
 N_r=\Big(\prod_{e\in K_r}\cosh h_e\Big)\mathcal Z_r,\qquad
 \frac{d\psi_r^h}{d\phi_r^0}=\frac{\mathcal D_r}{\mathcal Z_r},
 \tag{CCF14}
\]
where \(\psi_r^h\) is the baseline-edge marginal of the **actual full** FK law with all the block's rungs. To check this latter assertion, tilt the baseline spin/FK joint law by \(e^{F_r}\), then append the independent eligible new-edge coins of probabilities \(1-e^{-2h_e}\). The baseline conditional edge kernel given spins is unchanged, so the resulting joint law is exactly the full Edwards–Sokal law. Conditional fair baseline colors give \(I_{\partial B}\). It is this identification, rather than a generic increasing density, that permits full-FK association below.

Every \(B\subseteq K_0\) is feasible because its finitely many odd-degree marks have even total number in the connected \(H_0\); pair them and take a symmetric difference of finite \(H_0\) paths. On a finite cavity pair each rung has one endpoint in each component, so feasibility is exactly \(|B|\) even. Consequently
\[
 d_0^\star=\prod_{e\in K_0}(1+t_e),\qquad
 d_r^\star=\frac12\left[\prod_{e\in K_r}(1+t_e)
                           +\prod_{e\in K_r}(1-t_e)\right]\quad(r\ge1).
 \tag{CCF15}
\]
For \(B\subseteq K_r\) let \(A_r(B)\subset D_r\) be its upper endpoint set, with parity multiplicities if necessary. Independence and reflection of the two finite copies also give the explicit genuine normalizer
\[
 \mathcal Z_r
   =\sum_{\substack{B\subseteq K_r\\ |B|\ {\rm even}}}
          t_B\,[\,\nu_{D_r}^0(\sigma_{A_r(B)})\,]^2,\qquad r\ge1 .
 \tag{CCF16}
\]
Thus finite paired cavities need not have trivial parity or trivial partition factors. CCF10 removes them only from the normalized plane marginal.

Define \(\mathcal D_C,\mathcal Z_C,d_C^\star,\mathsf J_C\) by CCF13 on the whole baseline \(H_C\) with list \(K_C\), retaining feasibility in every component. Splitting any full label into its block restrictions proves, pointwise and then by product expectation,
\[
 \mathcal D_C=\mathcal D_0\prod_{r=1}^m\mathcal D_r,\qquad
 d_C^\star=d_0^\star\prod_{r=1}^m d_r^\star,\qquad
 \mathcal Z_C=\mathcal Z_0\prod_{r=1}^m\mathcal Z_r,\qquad
 \mathsf J_C=\mathsf J_0\cap\bigcap_{r=1}^m\mathsf J_r .
 \tag{CCF17}
\]
For the last equality each factor is positive and at most its own maximum; equality of the product with the product of maxima forces equality in every factor. Feasibility similarly factors because all deterministic components are accounted for. The genuine vacuum label law factors too:
\[
 \lambda_C(B)=\frac{t_B\phi_C^0 I_{\partial B}}{\mathcal Z_C}
             =\prod_{r=0}^m
                  \frac{t_{B_r}\phi_r^0I_{\partial B_r}}{\mathcal Z_r}.
 \tag{CCF18}
\]
It is not the coefficient law \(t_B/d_C^\star\) on feasible labels.

For each feasible label choose one finite baseline repair. All these repairs lie in a finite set. Requiring that set open shows each \(\phi_r^0(\mathsf J_r)>0\), since a baseline edge's conditional open probability is at least \(t=\tanh\beta_c>0\). In particular all subsequent fixed-\(C\) conditional expressions have positive denominators.

On \(H_0\) there is a simpler description:
\[
 \mathsf J_0
   =\bigcap_{e_y\in K_0}\{y\leftrightarrow\theta y
                         \text{ in the baseline }H_0\text{ FK graph}\}.
 \tag{CCF19}
\]
Necessity uses the feasible singleton labels. Conversely, if each rung's endpoints already belong to the same baseline cluster, each subset has even boundary in every baseline cluster. Endpoints of different rungs need not lie in one common open cluster. The same observation shows that inserting any of the rungs cannot change connectivity on \(\mathsf J_0\).

For the ordered plane connection square
\[
 S_0(\omega;\ell)=\sum_{i,j\in P}\ell_i\ell_j
                   \mathbf1_{\{i\leftrightarrow_{H_0}j\}},\qquad
 S_{\rm off}=S_0-\|\ell\|_2^2,\qquad
 Q(\ell)=L^2-\|\ell\|_2^2 ,
 \tag{CCF20}
\]
the full-hole baseline square \(S_C\) is exactly \(S_0\). Product independence and CCF17 imply
\[
 \boxed{\quad
 \mathcal U_C(\ell)
 =\phi_C^0(S_C\mid\mathsf J_C)-\phi_C^0S_C
 =\phi_0^0(S_0\mid\mathsf J_0)-\phi_0^0S_0
 =:\mathcal U_0(\ell).
 \quad}
 \tag{CCF21}
\]
This is **equality with the existing FRC035 full-saturation value**. By baseline association and \(0\le S_{\rm off}\le Q\), \(0\le\mathcal U_0\le Q\le L^2\). The possible small probabilities of cavity saturation have disappeared from this normalized expectation, without changing its value.

## 5. Partial saturation on the actual infinite component: finite proof

First work on a finite free graph containing the relevant vertices and connecting baseline witnesses. Its baseline edges have coefficient \(\beta_c\), and its finite extra list is \(K_0\) with coefficients \(h_e\). Let \(\phi_0^h\) denote its full FK law and \(S^h\) its full-graph plane connection square. Every rung label is feasible; finite sources lie in the plane component. Expectations and the increment in this finite argument are interpreted at that cutoff; Section 7 passes them to the canonical laws in CCF10.

Fix, **before the fresh FK draw**, any family
\(\mathcal F\subseteq2^{K_0}\) with \(\varnothing\in\mathcal F\), and put
\[
 d_{\mathcal F}=\sum_{B\in\mathcal F}t_B\ge1,\qquad
 T_{\mathcal F}=d_0^\star-d_{\mathcal F},\qquad
 \mathsf E_{\mathcal F}=\bigcap_{B\in\mathcal F}\{I_{\partial B}^{(0)}=1\},
 \qquad
 \mathcal D_{\rm tail}=\sum_{B\notin\mathcal F}t_B I_{\partial B}^{(0)} .
 \tag{CCF22}
\]
Parity events are increasing: joining clusters with even mark counts preserves evenness. The all-open event for a finite union of paths connecting each rung pair is contained in \(\mathsf J_0\), hence in \(\mathsf E_{\mathcal F}\), and supplies a fixed positive probability. On the selected event,
\[
 \mathcal D_0=d_{\mathcal F}+\mathcal D_{\rm tail},\qquad
 0\le\mathcal D_{\rm tail}\le T_{\mathcal F}.
 \tag{CCF23}
\]
The tail in CCF23 is random. The density is not declared constant on this event.

For marked plane sites \(i,j\) define
\[
 N_{ij}(\omega)=\sum_{B\subseteq K_0}
                 t_B I_{\partial B\triangle\{i\}\triangle\{j\}}^{(0)}(\omega).
 \tag{CCF24}
\]
The same finite color expansion as CCF14, now with insertion \(\sigma_i\sigma_j\), proves for every baseline-edge event \(A\)
\[
 \phi_0^h\!\left(\mathbf1_A\mathbf1_{\{i\leftrightarrow_{\rm full}j\}}\right)
       =\mathcal Z_0^{-1}\phi_0^0(\mathbf1_A N_{ij}),\qquad
 \phi_0^h(A)=\mathcal Z_0^{-1}\phi_0^0(\mathbf1_A\mathcal D_0).
 \tag{CCF25}
\]
In the full Edwards–Sokal law the conditional spin pair expectation is its full connection indicator; in the original baseline-color expansion it is the parity indicator in CCF24. This proves the genuine integrated identity, including \(N_{ii}=\mathcal D_0\). It is not a statement that one may draw a coefficient label independently of the actual vacuum probability.

On \(\mathsf E_{\mathcal F}\), each selected label has even baseline-cluster parity, so toggling \(i,j\) gives precisely \(\mathbf1_{\{i\leftrightarrow_{H_0}j\}}\). Each omitted parity indicator is at most one. Thus, summing only \(i\ne j\) with nonnegative coefficients,
\[
 N_{\rm off}(\ell):=\sum_{i\ne j}\ell_i\ell_jN_{ij}
       \le d_{\mathcal F}S_{\rm off}+T_{\mathcal F}Q(\ell)
       \quad\hbox{on }\mathsf E_{\mathcal F}.
 \tag{CCF26}
\]
Write
\[
 s_{\mathcal F}=\phi_0^0(S_{\rm off}\mid\mathsf E_{\mathcal F}),\quad
 \tau_{\mathcal F}=\phi_0^0(\mathcal D_{\rm tail}\mid\mathsf E_{\mathcal F}),\quad
 C_{\mathcal F}=s_{\mathcal F}-\phi_0^0S_{\rm off}\ge0.
 \tag{CCF27}
\]
Here the sign uses association of the unconditioned baseline FK law. Association of the **actual full FK law**, applied before conditioning, gives
\(\phi_0^h S_{\rm off}^h\le\phi_0^h(S_{\rm off}^h\mid\mathsf E_{\mathcal F})\).
Using CCF25–26 and subtracting the unchanged baseline mean yields
\[
 \begin{split}
 0\le c_{T_\ell^2}(C)
 &\le
   \frac{d_{\mathcal F}s_{\mathcal F}
                   +T_{\mathcal F}Q(\ell)}
        {d_{\mathcal F}+\tau_{\mathcal F}}
                  -\phi_0^0S_{\rm off}\\
 &= C_{\mathcal F}
       +\frac{T_{\mathcal F}Q(\ell)-\tau_{\mathcal F}s_{\mathcal F}}
                    {d_{\mathcal F}+\tau_{\mathcal F}}
       =:\mathcal V_{\mathcal F}(\ell)\\
 &\le C_{\mathcal F}
                    +\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(\ell).
 \end{split}
 \tag{CCF28}
\]
The sign of the actual increment follows from positive-edge GKS. The displayed sharper budget is nonnegative: \(C_{\mathcal F}\ge0\), \(0\le\tau_{\mathcal F}\le T_{\mathcal F}\), and \(0\le s_{\mathcal F}\le Q\). These also prove the final, coarser PPS bound. The denominator \(d_{\mathcal F}+\tau_{\mathcal F}\) is the actual conditional mean of \(\mathcal D_0\). No random denominator has been replaced by a mean, and no association of the conditioned law has been assumed.

Choose any fixed finite union of baseline paths connecting every rung pair, and let \(\mathsf A_*\) be its all-open event. It is increasing, positive, and contained in \(\mathsf J_0\). CCF14 has constant density there and no rung changes connectivity, so full-FK association also gives the common-repair upper increment
\(\mathcal U_*=\phi_0^0(S_0\mid\mathsf A_*)-\phi_0^0S_0\).
The finite optimization
\[
 \mathfrak U_C(\ell)=
       \min\left\{\mathcal U_*(\ell),\,
            \min_{\substack{\mathcal F\subseteq2^{K_0}\\\varnothing\in\mathcal F}}
                         \mathcal V_{\mathcal F}(\ell)\right\}
 \quad\hbox{satisfies}\quad
 0\le c_{T_\ell^2}(C)\le\mathfrak U_C(\ell)
                   \le\mathcal U_0(\ell)=\mathcal U_C(\ell)\le Q(\ell).
 \tag{CCF29}
\]
The full family has \(T_{\mathcal F}=\tau_{\mathcal F}=0\) and \(\mathcal V_{\mathcal F}=\mathcal U_0\), which proves the last comparison. Empty lists and \(Q=0\) give the appropriate zero increment. The optimum may depend on \(C,\ell\) and their deterministic conditional expectations, but is selected before the fresh FK realization. No source monotonicity for the sharper rational budget or order between different conditioned laws is needed or asserted.

## 6. What the cavity reduction saves, and what it does not improve

Set \(\alpha=\prod_{r=1}^m d_r^\star\ge1\). Applying a partial family on the entire graph while selecting only the empty label in each cavity would use \(\mathcal F\times\{\varnothing\}^m\). Its selected event depends only on \(H_0\), so its \(C_{\mathcal F}\) agrees with CCF27, but its coarse coefficient tail is
\[
 \left(\frac{\alpha d_0^\star-d_{\mathcal F}}{d_{\mathcal F}}\right)Q
 =\left(\frac{d_0^\star-d_{\mathcal F}}{d_{\mathcal F}}\right)Q
        +(\alpha-1)\frac{d_0^\star}{d_{\mathcal F}}Q .
 \tag{CCF30}
\]
The last term is an unnecessary cavity charge for this particular choice.

There is also an exact full-graph representation of every active-component choice:
\[
 \widetilde{\mathcal F}
       =\mathcal F\times\mathcal F_1\times\cdots\times\mathcal F_m,\qquad
 \mathsf E_{\widetilde{\mathcal F}}
       =\mathsf E_{\mathcal F}\cap\bigcap_{r=1}^m\mathsf J_r.
 \tag{CCF31}
\]
Under this event the cavity density product is the constant \(\alpha\). Product independence gives the same \(s_{\mathcal F}\) and \(C_{\mathcal F}\), while \(d_{\mathcal F},T_{\mathcal F},\tau_{\mathcal F}\) are each multiplied by \(\alpha\). Hence both the sharper and coarser full-graph PPS budgets for CCF31 equal their CCF28 values exactly. In particular this reduction does not prove a strict improvement of full saturation, or domination of the unrestricted full-graph optimum over every possible family. It identifies a physically sufficient block and an exact useful family class within the inherited method. No conditional-law monotonicity is being inferred from event inclusion.

## 7. Canonical free limits and fixed summable sources

Here are the passages behind Sections 4–6. Fix \(C\), its finite cavities and rung list, and a finite plane source. Take free cubes containing all cavities, all rung endpoints, the common path union for \(K_0\), repairs for the feasible cavity labels, and deterministic plane paths joining the source sites. At these cutoffs the relevant feasibility sets already equal the global ones. It is unnecessary to require that all of \(H_0\cap\Lambda\) be connected.

Couple the padded baseline free FK configurations increasingly along exhaustion. Any connection or pairing of a finite mark set in the limiting configuration has finite open witness paths; those edges all occur eventually in the coupling. Thus all indicators in the finite parity polynomials, \(N_{ij}\), and the finite intersections \(\mathsf E_{\mathcal F},\mathsf J_r\) converge to the stated infinite indicators. A fixed finite all-open repair set supplies positive conditioning probabilities uniformly along this particular exhaustion. Coefficients and numerators have fixed finite bounds.

Bounded convergence first passes CCF14 and CCF25 for baseline-edge cylinders. Both sides define finite measures on the countable edge space, so their equality extends from cylinders to all baseline-measurable events. Full modified free FK laws have their canonical cylinder limits as well; this identifies the actual baseline marginal rather than postulating a tilted conditional law. Association passes from cylinders and increasing finite-path approximations to the required events and connection sums. Infinite auxiliary FK clusters cause no difficulty: only connections among finitely many marks need witnesses. Bounded finite spin tilts pass under the canonical free limits as in Section 3. These arguments do not require an arbitrary signed-field uniqueness assertion.

For any finite \(A\subset P\), put \(\ell^A=\ell\mathbf1_A\), \(L_A=\sum_{i\in A}\ell_i\). In every baseline or full FK configuration,
\[
 0\le S(\ell)-S(\ell^A)\le L^2-L_A^2\longrightarrow0,\qquad
 |T_\ell^2-T_{\ell^A}^2|\le L^2-L_A^2 .
 \tag{CCF32}
\]
The second inequality follows by expanding the ordered spin pairs and bounding their absolute values by one. The bounds hold under each fixed conditional law too. Thus \(s,C,\mathcal V,Q\) and the physical increments converge under finite source truncation. For fixed \(C\) the number of families is finite, so their minimum converges. CCF10, CCF21, CCF28–31 therefore hold for every fixed nonnegative summable plane source.

The order is fixed \(C\), finite rung list, finite source, outer canonical free volume, then the summable source at that fixed physical scale. No growing-\(C\) conditioning event, common repair length, uniform positive saturation probability, or mesh-dependent exhaustion rate has been paid. A family can be selected from the already fixed \(C,\ell\); it cannot be chosen from the fresh FK draw.

## 8. The unchanged deletion law and the actual signed average

For completeness retain the entire FRC035/GR42 deletion experiment. Let \(E\) be all original nearest-neighbor edges and let \(K_C^{\rm d}\) contain all those incident to \(O\). The spanning baseline graph \(\overline H_C=(\mathbb Z^3,E\setminus K_C^{\rm d})\) retains every removed vertex as an isolated vertex. Let \(\phi_C^{\rm d}\) be its canonical free FK law and \(S_C^{\rm d}\) its plane-source connection square. Isolated removed vertices have no plane weight but still impose parity constraints.
\[
 \mathcal D_C^{\rm d}=\sum_{B\subseteq K_C^{\rm d}}t^{|B|}
                     I_{\partial B}^{\overline H_C},\quad
 \mathcal Z_C^{\rm d}=\phi_C^{\rm d}\mathcal D_C^{\rm d},\quad
 \lambda_C^{\rm d}(B)=
       \frac{t^{|B|}\phi_C^{\rm d}I_{\partial B}^{\overline H_C}}
                    {\mathcal Z_C^{\rm d}},\qquad t=\tanh\beta_c .
 \tag{CCF33}
\]
These are the true restriction probabilities of the original full-graph vacuum even-edge law at this fixed deletion, as follows from the finite spin insertion expansion. For even marks \(A\), define \(g_A(\omega;\ell)\) as the infimum of
\(S_C^{\rm d}(\omega\cup F;\ell)-S_C^{\rm d}(\omega;\ell)\)
over finite retained-edge sets \(F\) with \(\partial F=A\); set it to zero when no such set exists. This is a countable measurable nonnegative infimum bounded by \(L^2\). Infeasible cases have zero weight in CCF33. The complete certificate is
\[
 \mathcal P_C^{\rm del}(\ell)
   =\sum_{B\subseteq K_C^{\rm d}}\lambda_C^{\rm d}(B)
                       \phi_C^{\rm d}g_{\partial B}(\,\cdot;\ell).
 \tag{CCF34}
\]
The label and the fresh deleted-FK sample here are separate auxiliary draws; neither is the outer component prior \(\pi_w\).

The inherited proof retains all these labels. Association orders \(\phi_C^{\rm d}(\cdot\mid I_A)\) above \(\phi_C^{\rm d}\). Finite ordered couplings exist by the weighted Hall/transport criterion: for any collection of lower configurations, its upward closure has upper mass at least its lower mass. Fixed finite repairs and increasing free exhaustion identify both infinite marginals on cylinders; compactness of the pair edge space preserves coordinate order. In the identified upper law \(I_A=1\) almost surely. Pair its finitely many marks by finite upper open paths. Their symmetric difference gives a finite repair inside the upper configuration, so the source increment is at least \(g_A\) of the lower one. Therefore
\(\operatorname{Cov}_{\phi_C^{\rm d}}(S_C^{\rm d},I_A)\ge
  (\phi_C^{\rm d}I_A)\phi_C^{\rm d}g_A\).
For probability-zero parity the terms vanish; for probability one almost every lower configuration already contains a finite repair and \(g_A=0\).

Sum with the full coefficients and normalizer in CCF33. The actual full-FK baseline marginal is \(\mathcal D_C^{\rm d}\phi_C^{\rm d}/\mathcal Z_C^{\rm d}\); adding the restored original edges can only increase the connection square. This proves the existing complete deletion bound
\[
 0\le\mathcal P_C^{\rm del}(\ell)
 \le\frac{\operatorname{Cov}_{\phi_C^{\rm d}}
                    (S_C^{\rm d},\mathcal D_C^{\rm d})}
                    {\mathcal Z_C^{\rm d}}
 \le\mu T_\ell^2-\nu_C^0T_\ell^2
 =:d_{T_\ell^2}(C)\le z_\ell .
 \tag{CCF35}
\]
No finite-box infimum is passed through a limit: the ordered infinite coupling proves the bound directly for the countable infimum. Summable sources obey the deterministic bound in CCF32. This is the GR42 argument reproduced in FRC035, not a new lower-bound mechanism.

Restoration of \(K_C^{\rm d}\) can reconnect cavities through \(O\). Thus CCF9 does not permit removal of their vacuum labels, isolated vertices, coefficient factors or \(\mathcal Z_C^{\rm d}\) from CCF33–35. Even when a cavity makes no direct contribution to the baseline plane square, its parity probabilities and its connections in the restored graph remain in this deletion experiment.

Let \(\mathcal B_P\) be the whole microscopic plane sigma field and \(v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B_P)\). The actual conditional-iid identity \(E(Q_w^2\mid\mathcal B_P)=v_w/2\) and FCS's complete-component law give
\[
 B_{T_\ell^2}:=-\operatorname{Cov}_{\mu|_{\mathcal B_P}}(v_w,T_\ell^2)
  =2z_w\,E_{\pi_w}[d_{T_\ell^2}(C)-c_{T_\ell^2}(C)]\ge0 .
 \tag{CCF36}
\]
The equality holds by the original physical source law; the sign is the already proved CC sign for nonnegative plane pair coefficients. Neither is inferred from an auxiliary covariance matrix. Combining CCF29 and CCF35 at each fixed \(C\), and only then averaging, yields
\[
 \boxed{\quad
 \frac{B_{T_\ell^2}}{2z_wz_\ell}
 \ge \max\!\left\{0,\,
       \frac{E_{\pi_w}
          [\,\mathcal P_C^{\rm del}(\ell)-\mathfrak U_C(\ell)\,]}
            {z_\ell}\right\}.
 \quad}
 \tag{CCF37}
\]
This right side is at least the FRC035 right side, because
\(\mathfrak U_C\le\mathcal U_C\) pointwise. There is no assertion of strict improvement or positivity. The maximum with zero follows from the **averaged** sign and stays outside the complete signed expectation. One cannot discard negative components or take their positive parts first.

All entries in CCF37 are deterministic measurable functions of finite \(C\) once the sources and finite-family choice are fixed. Finite subsets of the lattice are countable, and every budget is bounded by \(L^2\). Thus the unchanged mass-one law \(\pi_w\) gives finite integrals, without a lower bound on conditional probabilities uniform in \(C\).

## 9. Outer source passage, scope, and precise provenance

For finite upper sources the actual fixed-\(C\) event is a spin/edge cylinder; FCS proves convergence of each component atom from original free boxes. The limiting masses sum to one, so retaining a finite set of limiting atoms of mass \(1-\varepsilon\) proves total-variation convergence on the countable complete-component space. This step uses the already established finiteness of the actual q components, not a conclusion about arbitrary modified FK clusters.

For \(w^A=w\mathbf1_A\), starting with a nonzero finite source, the exact ordered-mark truncation gives
\[
 0\le z_w-z_{w^A}\le\|w\|_1^2-\|w^A\|_1^2,\qquad
 \|\widehat{\mathbb B}_{w^A}-\widehat{\mathbb B}_w\|_{\rm TV}
       =1-z_{w^A}/z_w\longrightarrow0 .
 \tag{CCF38}
\]
The convention is supremum over events. Hiding the marks gives at most this error for \(\pi_w\); all fixed plane-source costs are bounded. Together with CCF32 this pays the stated \(\ell^1\) extension without changing the original source normalizers or the exterior law. Each chosen scale family may use these identities separately at every mesh; no physical scale limit is interchanged with fixed-\(C\) exhaustion.

The unresolved quantitative cost is still the complete signed expectation in CCF37, including the actual conditioned-connection increment and coefficient tail divided by \(z_\ell\). No estimate here pays it positively or makes the compensation negligible. A small coefficient fraction alone is multiplied by \(Q(\ell)/z_\ell\), which may be large. CCF10 extends to arbitrary bounded plane tests, but the partial upper comparison, the GR lower certificate as written, and CCF37 retain the nonnegative plane-source-square class. No Bayes-optimal arbitrary test is silently included.

The direct mathematical and reading boundaries are:

- **Own FRC035:** [finite-rung-compensation.md](finite-rung-compensation.md), all **396 LF**, its full [129-LF review](review-finite-rung-compensation.md), and its full accepted [172-LF handoff](../msg/finite-rung-compensation.md) were actually read for this formation. The unchanged main is blob **70c63617a5fac6b1a2dfa1668bb048a7a940129c**. Its physical finite-rung ES identity, canonical limits, GR42 proof and signed normalization are inherited at their displayed assumptions. The source's CWC/GR/primary reading ledger remains attributed to its actors.
- **Peer PPS40:** [partial-parity-saturation-budget.md][pps], fixed commit **883f6137339acd35acd89308c608d950ccf146df**, all **399 LF /37,865 B**, blob **fb4903bc1251a8f1dbbec048cf95b939447ad250**, SHA256 **7706a1587255dca1267934d469a29dfa373c17f15fc98088059751718a866718**; its complete **158-LF /30,157 B** [review][ppsreview], blob **3e223717c14a2a06c4060ba775aa4720b3975a0b**, was actually read and byte-checked. Complete root/author review-reception capsules and the exact two-line status diff were also actually read from its fixed source container. Reversing those two status changes exactly recovers the reviewed **37,297-B** main, blob **07c2d5144d8772fda7282fcebdbed6853046e134**. PPS2–15 and Section 5 are used; its ordinary-obstacle/interlacement Sections 6–7 and its finite calibration supply no new application or premise here.
- **Own FCS019:** [folded-cluster-source-law.md](folded-cluster-source-law.md), blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**. Response was a forming author of that earlier complete object; for this task it freshly read **1–160 and 161–287**, the complete operative source-law, exterior, limiting and response sections. No fresh reading of 288–422 or new vote on FCS is asserted.
- **Own bounded intake:** [remote-update-035.md](../msg/remote-update-035.md), all **143 LF**, was actually read and hashed. Its peer/source history is a navigation and provenance record. Its author's source reads are not inherited by response. Neither the entire PPS source-JSON envelope nor all original embedded records were semantically read. The three selected complete reception/status capsules are identified in the handoff.

CWC37's maximum-density method and GR42's geometric certificate remain credited through the fully read operative proofs in FRC/PPS; this formation did not freshly read their separate remote bodies or reviews. Classical finite ES, FK association, GKS and ordered finite couplings are used at the explicit scopes proved or reconstructed above. No new primary-paper proof audit, pixel reading, numerical experiment, repository-wide novelty search or global priority assertion is made.

Root supplied the component-reduction and original-law application route; peer032 supplied formation-period hand checks; response independently checked the needed complete source objects, proved the exact factors and the partial/product-family algebra, and wrote this candidate. All three are contributors, not independent reviewers of this object. The proposed new review is a separate future action.

This manuscript and its pre-review handoff are the only new files written by this author for CCF038. The original fixed-\(c\), all-real-mesh, all-Schwartz, non-Gaussian field limit with its full OS/clustering, regularity and Möbius/SCT requirements remains **OPEN**. Neither a conditional upper budget nor the present exact cancellation supplies its missing positive macroscopic response.

[pps]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/partial-parity-saturation-budget.md
[ppsreview]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch40-partial-parity-saturation-review.md
