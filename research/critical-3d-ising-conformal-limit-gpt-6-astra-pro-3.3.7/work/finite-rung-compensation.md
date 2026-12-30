# Finite rung compensation in the original folded source law

Unit **Ising 3.3.7**, batch **035**, 2026-10-12 UTC. Author candidate **v1**.
Mathematical contributors: **/root** and **/root/peer032**. A complete new noncontributor review is **pending**.
The original three-dimensional critical nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. The comparison proved, and its attribution

For every fixed complete q source component \(C\), the actual FCS exterior is the original physical graph with \(C\cup\theta C\) removed, followed by finitely many positive reflection edges. This manuscript bounds the **full compensation** of those added edges for a nonnegative plane-source square by a conditional FK increment in the actual graph with the hole. It then combines that upper bound with the existing GR42 geometric deletion certificate, before averaging under the unchanged FCS complete-component prior.

The method of maximum insertion density, genuine full-FK association, and same-deterministic-component connection preservation is **CWC37, Sections 2–4**, especially CWC13 and CWC18–19. Here it is proved for finite edge-specific positive coefficients and applied to the original FCS reflection edges. The geometric lower certificate is **GR42**, not a new lower-bound method. The new object is their fully normalized signed application to the original physical FCS law. No ordinary-obstacle prior, cavity-frequency estimate, nearest-neighbor plaquette repair bound for long rungs, or homogeneous critical estimate on a folded \(2\beta_c\) graph is imported.

All bounds below hold at each fixed source and fixed \(C\), without H2, a Gaussian hypothesis, a critical rate, or a macroscopic geometry hypothesis. They do **not** prove a positive normalized averaged response. The decisive right-hand side in FRC33 remains a signed expectation.

## 2. The exact original law and the denominators

Let \(\mu\) be the original zero-field Ising critical free state on \(\mathbb Z^3\), with exponent coefficient \(\beta_c>0\) on every nearest-neighbor bond. Use
\[
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
 q_x=(\sigma_x-\sigma_{\theta x})/2.
 \tag{FRC1}
\]
This \(q_x\) is a folded physical spin, not the FK cluster-weight parameter, which is always 2 below. Let \(w\ge0\) be nonzero and summable on \(H\), and let \(\ell\ge0\) be nonzero and summable on \(P\). Define the original sources and global normalizers
\[
 Q_w=\sum_{x\in H}w_xq_x,\quad z_w=\mu(Q_w^2),\qquad
 T_\ell=\sum_{i\in P}\ell_i\sigma_i,\quad z_\ell=\mu(T_\ell^2),\quad
 W_C=\sum_{x\in C}w_x,\quad L=\|\ell\|_1 .
 \tag{FRC2}
\]
Both normalizers are positive. For \(z_\ell\), the diagonal and GKS give \(z_\ell\ge\sum_i\ell_i^2>0\). For \(z_w\), FCS's nonnegative q two-point kernel and finite-energy q activity give a strictly positive diagonal term at any site with \(w_x>0\). The sums are bounded at every fixed source.

Denote by \(\mathbb B\) the **actual** FSC folded membership/sector-FK law, including its canonical fair sector signs whenever physical spins are observed. FSC supplies complete finite q components almost surely. FCS4 and FCS17 give the ordered-mark law and its component marginal:
\[
 d\widehat{\mathbb B}_w(\omega,x,y)
 =\frac{w_xw_y}{z_w}
   \mathbf1_{\{x,y\ {\rm q\ active},\ x\leftrightarrow y\ {\rm in\ q}\}}
   \,\mathbb B(d\omega),\qquad
 \pi_w(C)=\frac{W_C^2\,\mathbb B(E_C)}{z_w},\qquad
 \sum_C\pi_w(C)=1.
 \tag{FRC3}
\]
Here \(E_C\) says that \(C\subset H\) is a **complete** active q FK component. The sum is over countably many finite nonempty \(C\); impossible or zero-source-mass cases have zero weight. Independent fair q signs conditional on the actual geometry give
\(\mu Q_w^2=\mathbb E_{\mathbb B}\sum_CW_C^2\), proving the displayed mass-one identity. All ordered pairs, including repeated marks, remain. A repeated mark still requires q activity. The q signs have been integrated out for this component tilt; unchanged fair q signs are not being asserted to be the conditional q-sign kernel of the full \(Q_w^2\)-tilted spin law. This prior is neither the ordinary \(w_xw_yG(x,y)/\operatorname{Var}_\mu U_w\) current prior nor a hard-path or uniform-cluster law.

Fix such a finite \(C\), put \(V_C=\mathbb Z^3\setminus(C\cup\theta C)\), and let \(H_C\) denote its induced **physical** nearest-neighbor graph. Its canonical free spin law is \(\nu_C^0\). The finitely many actual rungs and their exponent coefficients are
\[
 K_C^{\rm r}=\{e_y=(y,\theta y):y\in H\setminus C,\ h_y>0\},\qquad
 h_y=h_C(y)=\beta_c\,\#\{x\in C:x\sim y\}.
 \tag{FRC4}
\]
Zero coefficients are omitted. Each rung is an edge with these physical endpoints, however far apart they are. FCS15–16 identify the actual exterior:
\[
 \nu_C^h(d\sigma)
 =\frac{\exp(\sum_yh_y\sigma_y\sigma_{\theta y})}
        {\nu_C^0\exp(\sum_yh_y\sigma_y\sigma_{\theta y})}\,
     \nu_C^0(d\sigma),\qquad
 \operatorname{Law}_{\mathbb B}(\sigma|_{V_C}\mid E_C)=\nu_C^h .
 \tag{FRC5}
\]
This is a statement about the physical spins after conditioning the whole q component. The hidden sector q and t kernels use folded couplings \(2\beta_c\) (with the once-counted plane edges at \(\beta_c\)); \(H_C\) and every retained physical edge in FRC5 instead have coefficient \(\beta_c\). No \(2\beta_c\) critical model appears in the following FK comparisons. The plane is present, and all source vertices belong to the one deterministic \(H_C\) component containing its connected plane graph.

For the exact finite-volume normalization, take a symmetric free box \(\Lambda\) containing \(C\) and all its neighbors, put \(\Lambda_C=\Lambda\setminus(C\cup\theta C)\), and let the \(Z\)'s below be unnormalized physical spin partition sums on their indicated graphs. Let \(E_H(C)\) be the internal upper nearest-neighbor edges of \(C\). Write
\[
 H_C^{\rm bd}=\sum_yh_y,\quad p_q=1-e^{-4\beta_c},\qquad
 a_C=2e^{2\beta_c|E_H(C)|}
       \mathbf P_{p_q}^{E_H(C)}(C\text{ is internally connected}).
 \tag{FRC6}
\]
For a singleton the Bernoulli probability is 1. FCS11 states
\(\mathbb B_\Lambda(E_C)=a_Ce^{-H_C^{\rm bd}}Z_{\Lambda_C}^{h}/Z_\Lambda\).
Its boundary factor follows directly by fixing the common q sign on \(C\): a crossing q-active neighbor contributes \(e^{-2\beta_c}\), including its required closure, and a t-active neighbor contributes 1. Their product is
\(e^{-H_C^{\rm bd}}\exp(\sum_yh_y\sigma_y\sigma_{\theta y})\).
The two edges incident to a plane neighbor cancel because the two spins over \(C\) are opposite. There is no plane rung or extra plane field. This recalls the precise FCS factor rather than redefining its prior.

Let \(\phi_{\Lambda,C}^0\) be free FK on the retained physical edges, and use the density \(\mathcal D_C^{\rm r}\) and normalizer \(\mathcal Z_C^{\rm r}\) defined below, with finite-volume indicators in this display. Then
\[
 \begin{split}
 Z_{\Lambda_C}^{h}
 &=Z_{\Lambda_C}^{0}\Big(\prod_{e\in K_C^{\rm r}}\cosh h_e\Big)
                     \mathcal Z_{\Lambda,C}^{\rm r},\\
 \mathbb B_\Lambda(E_C)
 &=\frac{a_Ce^{-H_C^{\rm bd}}Z_{\Lambda_C}^{0}
               (\prod_e\cosh h_e)\mathcal Z_{\Lambda,C}^{\rm r}}
             {Z_\Lambda}.
 \end{split}
 \tag{FRC7}
\]
Thus the true insertion normalizer is present inside the true event probability. Neither it nor \(Z_\Lambda\) replaces the original global \(z_w\). The infinite statement uses limits of these finite partition ratios, never an infinite partition function.

## 3. Finite graph identity with every edge coefficient retained

For this section take any finite graph \(G_0=(V,E_0)\), all present edges having exponent coefficients \(J_e>0\), with free zero-field Ising law \(\nu_0\) and free FK law \(\phi_0\). Allow a finite list \(K\) of extra edges, with distinct edge labels and \(h_e>0\); parallel edge labels cause no change to the proof. Set
\[
 p_e^0=1-e^{-2J_e},\qquad p_e^{\rm r}=1-e^{-2h_e},\qquad
 t_e=\tanh h_e,\qquad t_B=\prod_{e\in B}t_e .
 \tag{FRC8}
\]
For a finite vertex set \(A\), understood modulo two, write
\[
 I_A(\omega)=\mathbf1_{\{\text{every }E_0\text{-open cluster contains an even number of }A\}},
 \quad
 \mathcal D_K(\omega)=\sum_{B\subseteq K}t_BI_{\partial B}(\omega),
 \quad
 \mathcal Z_K=\phi_0\mathcal D_K .
 \tag{FRC9}
\]
The empty label contributes 1. Here \(\partial B\) is the odd-degree vertex set of the labeled edge subset.

Let \(\nu_h\) and \(\phi_h\) be the actual free spin and FK laws on \(E_0\cup K\), and \(\psi_h\) the \(E_0\)-edge marginal of \(\phi_h\). Then
\[
 \frac{d\psi_h}{d\phi_0}=\frac{\mathcal D_K}{\mathcal Z_K},
 \qquad
 \nu_0\exp\Big(\sum_{e\in K}h_e\sigma_{e^-}\sigma_{e^+}\Big)
   =\Big(\prod_{e\in K}\cosh h_e\Big)\mathcal Z_K .
 \tag{FRC10}
\]
Indeed,
\[
 \prod_{e\in K}e^{h_e\sigma_{e^-}\sigma_{e^+}}
 =\Big(\prod_e\cosh h_e\Big)
       \sum_{B\subseteq K}t_B\,\sigma_{\partial B}.
 \tag{FRC11}
\]
In the baseline Edwards–Sokal joint law, the conditional fair cluster colors give
\(E(\sigma_{\partial B}\mid\omega)=I_{\partial B}(\omega)\), with repeated spin labels reduced modulo two. Tilting this joint by the left side leaves the baseline edge kernel conditional on spins unchanged. Appending the independent eligible new-edge coins produces exactly the full modified Edwards–Sokal law. Integrating the colors therefore proves both identities FRC10. In particular \(\psi_h\) is the marginal of a genuine associated FK measure. Association is not inferred merely from positivity or monotonicity of a density.

## 4. Feasible labels and a positive saturation event

Call a label \(B\subseteq K\) feasible when a finite edge set \(F\subseteq E_0\) satisfies \(\partial F=\partial B\). Equivalently, \(\partial B\) has even cardinality in each deterministic \(G_0\) component. Necessity follows by handshaking in each component. For sufficiency pair its finitely many marks within each component, choose paths and take their symmetric difference. The same proof applies to a countable locally finite baseline graph.

Put
\[
 \mathcal F_K=\{B\subseteq K:B\text{ is feasible}\},\qquad
 d_K^\star=\sum_{B\in\mathcal F_K}t_B,\qquad
 \mathsf J_K=\{\mathcal D_K=d_K^\star\}.
 \tag{FRC12}
\]
An infeasible indicator vanishes pointwise. Conversely, if \(I_{\partial B}=1\), finite paths pairing its finitely many marks inside their open clusters give a feasible repair. Every feasible indicator has positive probability: require one finite repair to be open. Since every \(t_B>0\),
\[
 1\le\mathcal D_K\le d_K^\star<\infty,\quad
 1\le\mathcal Z_K\le d_K^\star,\qquad
 \mathsf J_K=\bigcap_{B\in\mathcal F_K}\{I_{\partial B}=1\}.
 \tag{FRC13}
\]
For each feasible \(B\), choose one finite repair \(F_B\) and set \(F_*=\bigcup_{B\in\mathcal F_K}F_B\). This is a finite set because \(K\) is finite. If all edges of \(F_*\) are open, every indicator in FRC13 equals 1. Free FK's conditional open probability at an edge with coefficient \(J_e\) is either \(p_e^0\) or \(p_e^0/(2-p_e^0)=\tanh J_e\). Sequential conditioning consequently gives
\[
 \phi_0(\mathsf J_K)
 \ge\phi_0(F_*\text{ all open})
 \ge\prod_{e\in F_*}\tanh J_e>0.
 \tag{FRC14}
\]
The empty product is 1. No independence of edges is used.

Each parity indicator is increasing: merging two clusters whose mark counts are even preserves evenness. It is also an increasing union of finite-path events. Thus \(\mathsf J_K\) is increasing and measurable. On it the true marginal density is constant, whence
\[
 \psi_h(\,\cdot\mid\mathsf J_K)=\phi_0(\,\cdot\mid\mathsf J_K),
 \qquad
 \phi_h(\mathsf J_K)=\frac{d_K^\star}{\mathcal Z_K}\phi_0(\mathsf J_K)>0.
 \tag{FRC15}
\]
The event on the full graph depends only on its baseline edges.

In the physical application, FRC14 becomes
\(\phi_C^0(\mathsf J_C)\ge(\tanh\beta_c)^{|F_*|}>0\).
This is only a fixed-\(C\) assertion. No uniform bound on \(|F_*|\), its radius, or this probability has been proved. A finite deleted set can leave finite cavities; not all rung endpoints need belong to the plane's deterministic component. A singleton label joining different deterministic components is infeasible, and its term is zero. Requiring all rung endpoints to belong to one open cluster would change the event and can be impossible. The feasible-label intersection is essential. CWC37's special nearest-neighbor plaquette cardinality estimate is not being asserted for the present long rungs.

## 5. The full same-component increment, not only a marginal increment

For nonnegative weights \(a\) supported in one deterministic component of \(G_0\), write \(T_a=\sum_i a_i\sigma_i\) and define on the baseline and full configurations
\[
 S_0(\omega;a)=\sum_{i,j}a_ia_j\mathbf1_{\{i\leftrightarrow j\text{ in }E_0\}},
 \quad
 S_h(\widetilde\omega;a)=\sum_{i,j}a_ia_j\mathbf1_{\{i\leftrightarrow j\text{ in }E_0\cup K\}} .
 \tag{FRC16}
\]
All pairs are ordered. Both are between 0 and \(\|a\|_1^2\), and the diagonal terms do not change under edge insertion.

**Connection lemma.** On \(\mathsf J_K\), every two vertices of the same deterministic \(G_0\) component are connected in the full open graph exactly when they are connected in its baseline restriction. Consequently \(S_h=S_0\) there.

To prove the nontrivial direction, let a finite simple full open path \(\Gamma\) join distinct \(i,j\) in that deterministic component. Choose a deterministic finite baseline path \(F_0\) joining them and set \(B=\Gamma\cap K\). The baseline edge set \((\Gamma\cap E_0)\mathbin{\triangle}F_0\) has boundary \(\partial B\), so \(B\) is feasible. On \(\mathsf J_K\), the set \(\partial B\) has even parity in every baseline open cluster. The finite open edge set \(\Gamma\cap E_0\) also has even total boundary in each such cluster, by handshaking. Since
\(\partial\Gamma=\partial(\Gamma\cap E_0)\mathbin{\triangle}\partial B=\{i,j\}\),
each baseline cluster contains an even number of these two marks. They must lie in the same cluster. The case \(i=j\) is immediate. No bound on the lengths of \(\Gamma\), \(F_0\), or inserted edges occurs.

Actual full-FK association and then FRC15 give
\[
 \nu_h(T_a^2)=\phi_h S_h
 \le\phi_h(S_h\mid\mathsf J_K)
 =\phi_0(S_0\mid\mathsf J_K).
 \tag{FRC17}
\]
The equality uses the connection lemma before hiding the added edges. Define
\[
 \mathcal U_K(a)=\phi_0(S_0(a)\mid\mathsf J_K)-\phi_0S_0(a).
 \tag{FRC18}
\]
Baseline association gives its nonnegative sign, and positive-edge GKS, or monotone FK comparison, gives the sign of the full increment. Therefore
\[
 0\le \nu_h(T_a^2)-\nu_0(T_a^2)
       \le\mathcal U_K(a)\le\|a\|_1^2.
 \tag{FRC19}
\]
This bounds the full change, including connections using inserted edges. A bound on the baseline-edge marginal alone would not imply it without the connection lemma.

The single deterministic component condition is substantive. If the baseline has two isolated vertices and a new edge joins them, its only feasible label is empty, so \(\mathsf J_K\) is the whole space and \(\mathcal U_K=0\). A source charging both vertices nevertheless has a strictly increased spin square after insertion. In our application the intact connected plane supplies exactly the required condition.

One may instead condition on any fixed common-repair all-open event \(\mathsf Q\subseteq\mathsf J_K\): it is increasing, positive and has the same constant density, so the same proof gives its conditional upper increment. Its minimum with FRC18 is also a valid upper bound. Inclusion of events alone does not order their conditional laws or their increments. No such alternate event is needed below.

## 6. Fixed finite \(C\), canonical infinite law, and summable sources

Apply Sections 3–5 first in free boxes containing the fixed \(C\), all rung endpoints, and a chosen finite \(F_*\) for every globally feasible label. Every sufficiently large box then has exactly the global feasible-label set: a box repair is a global repair, and each chosen global repair lies in the box. The coefficients \(d_K^\star\) are fixed from that point on. A finite set of plane source vertices is connected by deterministic plane paths in all sufficiently large boxes.

The baseline free FK measures admit an increasing exhaustion coupling after exterior edges are padded closed. For a finite mark set \(A\), membership of all its marks in a specified open-cluster pairing has finite path witnesses. Therefore \(I_A\) in this coupling increases to the infinite indicator. The finitely many such indicators in \(\mathcal D_K\), and their saturation intersection, converge. They are bounded by fixed constants. FRC14 gives a fixed positive lower bound on the conditional denominator throughout sufficiently large boxes.

For a bounded baseline edge cylinder, bounded convergence passes FRC10 to the limit. The corresponding full free FK measures have their canonical free limit too, and cylinder probabilities identify its baseline marginal with
\[
 \frac{d\psi_C^h}{d\phi_C^0}
   =\frac{\mathcal D_C^{\rm r}}{\mathcal Z_C^{\rm r}},\qquad
 \mathcal D_C^{\rm r}
   =\sum_{B\subseteq K_C^{\rm r}}
        \Big(\prod_{e\in B}\tanh h_e\Big)I_{\partial B}^{H_C},
 \quad \mathcal Z_C^{\rm r}=\phi_C^0\mathcal D_C^{\rm r}.
 \tag{FRC20}
\]
This also proves the exact infinite spin-tilt denominator in FRC10: its spin exponential is a fixed bounded cylinder, so its finite expectations converge. The original critical spin state is unique, as already adopted and used in FCS. Removing the finitely many incident physical bonds and then adding the finite rungs are bounded local exponent changes. The map \(\lambda\mapsto e^F\lambda/\lambda(e^F)\), with inverse using \(-F\), is a bijection between the two DLR state sets: in a finite conditional kernel the factors depending only on exterior spins cancel. Thus both modified spin laws are unique; isolated removed spins can be integrated out. Their free-box limits are exactly \(\nu_C^0,\nu_C^h\) in FRC5, not an auxiliary hidden-sector law.

Full-FK association passes first for cylinders. Approximate the increasing saturation event and each connection by finite-path events and then use bounded monotone convergence. This proves FRC15 and FRC17 for the infinite laws. No assumption that their FK clusters are finite is used: any connection between a fixed pair, and any pairing of a finite mark set, still has finite witnesses.

For a finite source set \(A\subseteq P\), write \(\ell^A=\ell\mathbf1_A\), \(L_A=\sum_A\ell_i\). In every baseline or full configuration,
\[
 0\le S(\ell)-S(\ell^A)\le L^2-L_A^2\longrightarrow0 .
 \tag{FRC21}
\]
The same absolute bound holds for the corresponding spin-square difference. It is deterministic and applies under the conditional laws as well; no division by a vanishing source-tail probability occurs. The finite-source comparisons therefore pass to every fixed \(\ell\in\ell^1(P)\). Set
\[
 \mathsf J_C=\{\mathcal D_C^{\rm r}=d_{K_C^{\rm r}}^\star\},\quad
 S_C=S_{H_C}(\,\cdot;\ell),\quad
 \mathcal U_C(\ell)=\phi_C^0(S_C\mid\mathsf J_C)-\phi_C^0S_C .
 \tag{FRC22}
\]
We have proved the fixed-component statement
\[
 \boxed{\quad
 0\le c_{T_\ell^2}(C):=\nu_C^h(T_\ell^2)-\nu_C^0(T_\ell^2)
       \le\mathcal U_C(\ell)\le L^2 .
 \quad}
 \tag{FRC23}
\]
The order is fixed finite \(C\), fixed finite rung list, fixed finite source, free volume, then restoration of the summable source at that fixed physical scale. The positivity of each fixed conditioning probability supplies no uniform cluster-size or mesh estimate.

## 7. The existing geometric deletion certificate, with its proof

We now use **GR42**, with no change to its two laws. Let \(E\) be the original full nearest-neighbor edge set and
\[
 K_C^{\rm d}=\{e\in E:e\text{ has an endpoint in }C\cup\theta C\},
 \qquad \overline H_C=(\mathbb Z^3,E\setminus K_C^{\rm d}),\qquad t=\tanh\beta_c .
 \tag{FRC24}
\]
Unlike \(H_C\), this spanning graph retains the deleted vertices as isolated vertices. Denote its free spin law by \(\overline\nu_C^0\); it is \(\nu_C^0\) times independent fair signs at the isolated deleted vertices. The plane source vanishes on those vertices. Thus its source square \(S_C^{\rm d}\) and mean agree with \(S_C\) and \(\nu_C^0(T_\ell^2)\). Isolated vertices must nevertheless be retained when deciding feasible deletion-label parity.

Write \(\phi_C^{\rm d}\) for this spanning free FK law and define
\[
 \mathcal D_C^{\rm d}=\sum_{B\subseteq K_C^{\rm d}}t^{|B|}I_{\partial B}^{\overline H_C},
 \quad \mathcal Z_C^{\rm d}=\phi_C^{\rm d}\mathcal D_C^{\rm d},\quad
 \lambda_C^{\rm d}(B)=
   \frac{t^{|B|}\phi_C^{\rm d}(I_{\partial B}^{\overline H_C})}
        {\mathcal Z_C^{\rm d}} .
 \tag{FRC25}
\]
These weights sum to 1. The finite identity in Section 3, now restoring the original removed bonds, says that \((\mathcal D_C^{\rm d}/\mathcal Z_C^{\rm d})\phi_C^{\rm d}\) is the actual \(\overline H_C\)-edge marginal of the **original full** FK measure \(\phi_E\). Its fixed-finite-cut infinite passage is exactly the finite-witness argument in Section 6. In finite volume, \(\lambda_C^{\rm d}\) is also the restriction to \(K_C^{\rm d}\) of the original vacuum high-temperature even-edge law: for restriction \(B\), the remaining edge sum has boundary \(\partial B\); its ratio to the zero-source remaining sum is \(\overline\nu_C^0(\sigma_{\partial B})=\phi_C^{\rm d}I_{\partial B}\), with the isolated spins included. This is the old GR4 vacuum parity marginal, not the source-component prior \(\pi_w\). These finite-pattern probabilities have the stated fixed-cut free limit.

For a finite even set \(A\), let
\[
 \mathscr F_{\overline H_C}(A)=
     \{F\subseteq E\setminus K_C^{\rm d}:F\text{ finite},\ \partial F=A\},\qquad
 g_A(\omega;\ell)=
 \begin{cases}
 \displaystyle\inf_{F\in\mathscr F_{\overline H_C}(A)}
   [S_C^{\rm d}(\omega\cup F;\ell)-S_C^{\rm d}(\omega;\ell)],
      &\mathscr F_{\overline H_C}(A)\ne\varnothing,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{FRC26}
\]
It is a countable infimum of measurable nonnegative quantities, bounded by \(L^2\). The infeasible convention only affects zero-weight labels. For \(A=\varnothing\), the empty repair gives \(g_A=0\). No infinite minimizer is asserted.

For every ordered pair \(\omega^-\le\omega^+\) with \(I_A(\omega^+)=1\), choose finitely many finite paths inside \(\omega^+\) pairing the marks of \(A\). Their symmetric difference is a finite repair \(F\subseteq\omega^+\). Since \(\omega^-\cup F\subseteq\omega^+\),
\[
 S_C^{\rm d}(\omega^+;\ell)-S_C^{\rm d}(\omega^-;\ell)
       \ge g_A(\omega^-;\ell).
 \tag{FRC27}
\]
Conversely every \(\omega\cup F\) has even \(A\) parity, so the infimum is precisely the least possible source-square increment among all ordered upper configurations satisfying that parity. This is a pointwise bound, not a claim that a chosen repair has the conditioned FK law.

If \(\phi_C^{\rm d}I_A>0\), association gives
\(\phi_C^{\rm d}(f\mid I_A)\ge\phi_C^{\rm d}f\) for every bounded increasing \(f\). Here is the required ordered-coupling step, as in GR13–17. In a finite edge cube, connect each lower configuration to every greater upper one. For any collection of lower configurations, its upper neighbors are its upward closure; their upper probability is at least the lower probability of that closure, hence at least the original collection's lower probability. The weighted Hall, equivalently finite transport-flow, criterion supplies a coupling with both exact marginals supported on this order.

For the infinite graph, use finite free boxes. A feasible finite repair eventually lies in each box, giving positive conditioning probability, and finite-path witnesses give \(I_A^{(n)}\to I_A\) in the monotone exhaustion coupling. Thus both conditional and unconditioned marginals converge on cylinders to the two stated infinite laws. The pair configuration space is compact metrizable; extract a subsequential weak limit of the finite ordered couplings. Each coordinate order condition is closed, so this coupling is ordered. Its exact identified upper marginal is \(\phi_C^{\rm d}(\cdot\mid I_A)\), and hence has \(I_A=1\) almost surely. Apply FRC27 there and integrate. The bound \(L^2\) makes this valid directly for summable \(\ell\), without a limit of finite-box infima. Consequently
\[
 \operatorname{Cov}_{\phi_C^{\rm d}}(S_C^{\rm d},I_A)
       \ge (\phi_C^{\rm d}I_A)\,\phi_C^{\rm d}g_A .
 \tag{FRC28}
\]
If \(\phi_C^{\rm d}I_A=0\), both sides are zero. If it equals 1, almost every configuration itself contains a finite repair, so \(g_A=0\) there.

The existing complete geometric certificate is
\[
 \mathcal P_C^{\rm del}(\ell)
     =\sum_{B\subseteq K_C^{\rm d}}
             \lambda_C^{\rm d}(B)\,
                \phi_C^{\rm d}g_{\partial B}(\,\cdot;\ell).
 \tag{FRC29}
\]
Its label is drawn with the original vacuum marginal FRC25; its FK configuration is a fresh independent draw from the actual deleted graph. These are fixed-\(C\) auxiliary draws, and neither replaces \(\pi_w\). Summing FRC28 with the full coefficients \(t^{|B|}/\mathcal Z_C^{\rm d}\) yields
\[
 \begin{split}
 0\le\mathcal P_C^{\rm del}(\ell)
 &\le
 \frac{\operatorname{Cov}_{\phi_C^{\rm d}}(S_C^{\rm d},\mathcal D_C^{\rm d})}
      {\mathcal Z_C^{\rm d}}\\
 &=\phi_E S_C^{\rm d}-\phi_C^{\rm d}S_C^{\rm d}
 \le\phi_E S_E(\ell)-\phi_C^{\rm d}S_C^{\rm d}\\
 &=\mu(T_\ell^2)-\nu_C^0(T_\ell^2)
   =d_{T_\ell^2}(C).
 \end{split}
 \tag{FRC30}
\]
The last inequality uses the pointwise increase of the connection square when the removed original bonds are restored. Thus \(0\le\mathcal P_C^{\rm del}\le d_{T_\ell^2}\le z_\ell\le L^2\). This proof retains every deletion label and its denominator; it does not optimize a probability law after seeing a fresh FK configuration.

## 8. The signed average in the original q-source law

Let \(\mathcal B_P=\sigma(\sigma_i:i\in P)\) be the full microscopic physical plane, \(U_w=\sum_{x\in H}w_x\sigma_x\), and \(v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B_P)\). FCS20–22, using CC's actual conditional-iid fold identity, give
\[
 \begin{split}
 B_{T_\ell^2}
 &:=-\operatorname{Cov}_{\mu|_{\mathcal B_P}}(v_w,T_\ell^2)\\
 &=2z_w\Big[z_\ell-\sum_C\pi_w(C)\nu_C^h(T_\ell^2)\Big]
  =2z_w\,\mathbb E_{\pi_w}[d_{T_\ell^2}(C)-c_{T_\ell^2}(C)] .
 \end{split}
 \tag{FRC31}
\]
The covariance notation means covariance under the original plane marginal. The factor 2 comes from
\(E_\mu(Q_w^2\mid\mathcal B_P)=v_w/2\); it is not a convention that can be absorbed into either source normalizer. CC proves \(B_{T_\ell^2}\ge0\) for the present nonnegative plane pair coefficients, including all diagonal terms. The FCS identity itself holds for any bounded plane test, but the compensation upper bound proved here concerns the stated source-square class.

Combining FRC23 and FRC30 **at every fixed \(C\)** gives
\[
 d_{T_\ell^2}(C)-c_{T_\ell^2}(C)
       \ge\mathcal P_C^{\rm del}(\ell)-\mathcal U_C(\ell).
 \tag{FRC32}
\]
There are countably many finite \(C\); each quantity is a well-defined deterministic function of that \(C\) and the fixed sources. Their bounds by \(L^2\) give measurability and integrability under the actual mass-one \(\pi_w\), regardless of how small \(\phi_C^0(\mathsf J_C)>0\) becomes as \(C\) varies. Therefore the final normalized comparison is
\[
 \boxed{\quad
 \frac{B_{T_\ell^2}}{2z_wz_\ell}
   =\frac{\mathbb E_{\pi_w}[d_{T_\ell^2}-c_{T_\ell^2}]}{z_\ell}
   \ge
   \max\!\left\{0,\;
       \frac{\mathbb E_{\pi_w}
          [\,\mathcal P_C^{\rm del}(\ell)-\mathcal U_C(\ell)\,]}
            {z_\ell}\right\}.
 \quad}
 \tag{FRC33}
\]
The maximum with zero uses the old **averaged** CC sign only after the full expectation. Taking the positive part inside the expectation, dropping negative clusters, or replacing the complete \(\pi_w\) by a geometric conditional prior is not justified. No pointwise inequality \(d_{T_\ell^2}(C)\ge c_{T_\ell^2}(C)\) is asserted.

## 9. Source limits, the remaining cost, and source boundaries

For clarity the upper source \(\ell^1\) passage does not change the law in FRC33. Take a finite exhaustion \(A\uparrow H\), starting from a set containing a site with \(w_x>0\), and let \(w^A=w\mathbf1_A\), \(W=\|w\|_1\), \(W_A=\sum_Aw_x\). Thus \(z_{w^A}>0\). Fair q signs, nonnegative q correlations and the bound by one give
\[
 0\le z_w-z_{w^A}\le W^2-W_A^2,\qquad
 \|\widehat{\mathbb B}_{w^A}-\widehat{\mathbb B}_w\|_{\rm TV}
     =1-\frac{z_{w^A}}{z_w}\longrightarrow0 .
 \tag{FRC34}
\]
Total variation uses the supremum-over-events convention. The equality follows because the truncated ordered-mark law is precisely the full one conditioned on both marks lying in \(A\). A fixed nonzero finite truncation supplies a positive denominator. Hiding the marks leaves at most this distance for \(\pi_w\). For finite sources, fixed-\(C\) cylinder convergence identifies every atom of the outer-volume component law; FSC/FCS's complete finite-component mass one gives total-variation convergence by retaining a finite collection of atoms of mass \(1-\varepsilon\). This is the inherited FCS whole-component passage, not a diameter-tail estimate. Together with FRC21, these facts justify the specified finite-source, outer-volume, complete-component, and fixed-scale summable-source operations. No physical mesh limit is interchanged with them.

In particular FRC33 holds for every specified family of actual finite or summable \(w_a,\ell_a\) separately at each mesh \(a\), keeping their original amplitudes and \(z_{w_a},z_{\ell_a}\). To obtain a uniform positive normalized response by this comparison, one would still have to prove a strictly positive lower bound for
\[
 \frac{\mathbb E_{\pi_{w_a}}
       [\,\mathcal P_C^{\rm del}(\ell_a)-\mathcal U_C(\ell_a)\,]}
      {z_{\ell_a}}
 \tag{FRC35}
\]
on the desired family. Nothing here proves that assertion, or even positivity of this expression at a particular scale. The estimate \(\mathcal U_C\le\|\ell_a\|_1^2\) can have a large normalized cost, and fixed-\(C\) positivity in FRC14 supplies no useful uniform control of it. The result is a legitimate net-gap interface, not a deletion lower bound with compensation silently omitted.

The actual sources used are:

- **FCS019**, [folded-cluster-source-law.md](folded-cluster-source-law.md), FCS1–25: original physical fold, complete-component prior, unique physical hole-plus-rung exterior, and exact signed response. The established FSC complete-component construction and CC sign remain its explicit inputs; this manuscript does not recertify their old review votes.
- **CWC37**, [conditional-wiring-cavity-bound.md][cwc], Sections 2–4/CWC7–20: actual insertion density, feasible labels, constant-density conditioning and same-component full increment. The homogeneous coefficients are replaced here by their individually retained \(\tanh h_e\), with an arbitrary finite common repair; its special plaquette and ordinary-obstacle conclusions are not used.
- **GR42**, [geometric-parity-repair-response-batch-42.md][gr], Sections 1–4 in the actual ranges recorded in the handoff: the geometric repair certificate and its finite/infinite ordered-coupling proof. Section 7 above reproduces precisely the needed proof, not its unneeded forest or scale comparisons.
- A bounded overlap check at peer **3.3.3** pin \(ebead28e961db0b0a69dd194ebc6b8de0d886b60\) read its current report and both complete CQA/WMJ candidate proofs. Those concern two-replica conditional quotient colors and original selected-current whole-matrix response. No matching FCS finite-rung application occurs in those read objects. Their review/acceptance packets and full ancestors were not read or adopted for this result; no repository-wide priority assertion follows.

Exact identities and actor-specific read ranges are in [the formation handoff](../msg/finite-rung-compensation.md), including the earlier bounded CWC intake. The external FK/Ising facts used here are the same ES, FKG/GKS and finite-volume comparison facts employed in those sources; the new proof is written out at its needed scope. No mathematical program, new remote publication, or change to another unit is part of this manuscript. The original all-real-mesh, fixed-amplitude, non-Gaussian full conformal scaling-limit goal, including its original covariance and full symmetry requirements, remains **OPEN**.

[cwc]: https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[gr]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md
