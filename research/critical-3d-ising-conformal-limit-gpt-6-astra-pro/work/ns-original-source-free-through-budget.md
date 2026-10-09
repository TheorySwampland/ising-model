# Original completed payment for source-free components crossing the two target balls

Ising 3.3.1; P49 author candidate, 2026-10-09 UTC. New scratch manuscript, pending a new complete nonauthor review. Mathematical authors: root and p42_active_response. No frozen P48, P47, GN, peer or canonical object is modified.

**Result.** In the original logarithmic-radius GN experiment, the part of the through-but-disconnected fee carried by a complete two-current component avoiding every auxiliary source is at most
\[
3(24L_\delta^2+2)^2\delta_R^\gamma=o(1).
\]
This is an actual original-completion estimate, requiring no initial \(L^p\) bound. The auxiliary source normalization is handled by the precise source-free component ratio; the original \(s_2/s'\), four Gaussian weights, common \(L\), retained tests and true exterior marginal remain. The complementary fee, in which all components crossing the balls contain sources, is still unpaid. This does not pay the whole through gap or the no-through fee \(J_0\).

The general source-free component comparison is the classical partial-monotonicity mechanism of Aizenman–Duminil-Copin, Appendix A.1. The new application here is its exact use inside GN's original completed through gap, followed by the unchanged original low-\(G_0\) mark test. No general current monotonicity, new IIC law or new critical two-point asymptotic is asserted. O1–O5 remain open.

## 1. The same experiment and the same old logarithmic radius

Keep the actual critical free zero-field nearest-neighbour Ising model on \(\mathbb Z^3\), with \(t=\tanh\beta_c\in(0,1)\). Write \(g_J(B)=\langle\sigma_B\rangle_J\) and \(G_J(u,v)=g_J(u\triangle v)\), cancelling repeated marks only in parity. The original full Gaussian is \(w_R(z)=\exp[-|z|_2^2/(2R^2)]\), \(R>0\), and \(M_w=\sum_z w_R(z)\sigma_z\), with
\[
V_R=E_GM_w^2,\qquad
\delta_R=\frac{3V_R^2-E_GM_w^4}{2V_R^2}.
\]
The original generating marks have law \(w_aw_bG_G(a,b)/V_R\), followed by currents with sources \((a\triangle b,\varnothing)\). The independent ordered physical target pair has the joint prior
\[
\pi(x,y)=\frac{w_xw_yG_0(x,y)}{V_R},\qquad G_0=G_G.
\]
Write \(P=\mu\otimes\pi\) for the resulting original record law. There is no independent replacement of the two target coordinates.

The original initial density is
\[
\xi=R_0=\frac{g_G(a\triangle b\triangle X)}
                  {G_G(a,b)G_0(x,y)},\qquad X=x\triangle y.
\]
Keep the old NS rule, ordinary completion \(\tau\), proper observation \(\nu\le T\), initial event \(A\), common alive density \(L_k\), and original actual answered weights
\[
h_k=\mathbf1_{\{k<\nu\}}\mathbf1_{\mathcal E_{R,k}}(L_k-L_{k+1}),\qquad
\mathcal E_{R,k}=\{G_0(x,y)<\delta_R^\gamma\}\cap\{Z_k<\delta_R^\sigma\}.
\tag{SFT1}
\]
Here all old parameters are retained: \(0<\theta<1\), \(0\le\alpha<1-\theta/2\), \(\gamma=\alpha+\theta/2>0\), \(0<\sigma<1/2\), \(\Lambda_R=\delta_R^{-\theta}\), and the same \(\rho,p,n_A\). \(Z_k\) is FD's original maximum over feasible post-answer first-source correlations. Neither the mark condition nor the weak-source condition is changed.

Use exactly GN12's radius
\[
L=L_\delta=\left\lfloor\frac{\gamma\log(1/\delta_R)}{12|\log t|}\right\rfloor,
\qquad
0<\delta_R\le\min\{1/2,e^{-12|\log t|/\gamma}\}.
\tag{SFT2}
\]
Thus \(L\ge1\). This proof concerns the old logarithmic radius; it makes no payment claim at frozen PGN's polynomial radius.

At a supported prefix put \(H=G\setminus F_k\), \(S=S_{1,k}\), \(S_2=S_{2,k}\), \(X=x\triangle y\), and use \(\mathcal B=S\triangle X\) for the complete auxiliary source. The source ratios are used only where
\[
s=g_H(S)>0,\qquad s'=g_H(\mathcal B)>0,\qquad s_2=g_H(S_2)>0.
\]
Let \(\mathcal C_k\) be the queried odd genealogy. On
\[
\mathsf{Far}_{k,L}=\{\operatorname{dist}_\infty(\{x,y\},\mathcal C_k)>L+1\},
\]
intersected with the retained region \(\mathcal E_{R,k}\), GN proves \(|x-y|_\infty>4L\), and both \(Q_j=j+[-L,L]^3\cap\mathbb Z^3\), \(j=x,y\), have their complete incident edge layers unqueried. In particular \(S,S_2\) lie outside the balls, and \(\mathcal B\cap Q_j=\{j\}\).

The already normalized test law is
\[
\mathbb A_k=P_H^{\mathcal B,\varnothing},\qquad
\mathsf D=\{x\not\leftrightarrow y\},\qquad
\chi_k=\mathbb A_k(\mathsf D).
\tag{SFT3}
\]
The actual proper-N1 remaining pair has sources \((\mathcal B,S_2)\). It is not reset to this test pair.

## 2. The four actual interior kernels and the exact through split

Remove only \(E(Q_x)\dot\cup E(Q_y)\) when defining the exterior edge set \(E_{\rm out}\); every crossing edge belongs to the exterior. Given its two complete integer currents \(\omega\), the boundary flux sets and interior sources are exactly GN19:
\[
T_{i,j}(\omega)=\left\{v\in Q_j:\sum_{\substack{e\ni v\\e\in E_{\rm out}}}\omega_i(e)
\text{ is odd}\right\},\qquad
A_{1,j}=\{j\}\triangle T_{1,j},\quad A_{2,j}=T_{2,j}.
\]
On the supported exterior, \(T_{1,j}\) is odd, \(T_{2,j}\) is even, and all four \(A_{i,j}\) are feasible even sources. They have no cardinality restriction. The actual conditional kernel is
\[
\mathcal K_\omega=\bigotimes_{j=x,y}\bigotimes_{i=1,2}P_{Q_j}^{A_{i,j}(\omega)}.
\tag{SFT4}
\]
Here \(Z_Q^A=\sum_{\partial n=A}\prod_{e\in E(Q)}\beta_c^{n_e}/n_e!\) is the finite factorial-current partition sum. The exterior marginal \(\Pi_k^{\rm out}\) retains all four factors \(Z_{Q_j}^{A_{i,j}}\). In finite volume its global normalizer is \(Z_H^{\mathcal B}Z_H^\varnothing=(Z_H^\varnothing)^2s'\); at criticality it is the actual pushforward probability, not an infinite partition ratio. Conditional independence in SFT4 is asserted before further conditioning on global events.

Let \(\mathsf T(\omega)\) mean that some positive-union component using only exterior edges touches both balls. Put
\[
r_{0,k}=\Pi_k^{\rm out}(\mathsf T^c),\qquad
J_{0,R}=E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}}r_{0,k},\qquad
\mathcal I_R^{\rm ball}=E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}}\chi_k .
\]
On \(\mathsf T^c\), every inside completion leaves the targets disconnected. Indeed take a connecting path up to its first entrance into \(Q_y\), and then its last preceding exit from \(Q_x\); the intervening segment is an exterior through path. Therefore
\[
\chi_k-r_{0,k}=\mathbb A_k(\mathsf D\cap\mathsf T).
\tag{SFT5}
\]
The converse is not used: an exterior through component does not itself connect the two targets.

For the **complete** two-current positive-union support, define
\[
\mathsf E_0=
\{\text{some complete component }C\text{ touches }Q_x,Q_y
                  \text{ and }C\cap\mathcal B=\varnothing\}.
\tag{SFT6}
\]
The avoidance condition is checked after all four interiors have been filled. An exterior block merely avoiding \(\mathcal B\), or a component avoiding only the two targets, does not suffice. The same path argument gives \(\mathsf E_0\subset\mathsf T\).

Define the two bounded, predictable prefix scores by their genuine disintegrations,
\[
\begin{aligned}
a_{0,k}
&=\int\Pi_k^{\rm out}(d\omega)\int\mathcal K_\omega(dm)\,
       \mathbf1_{\mathsf D\cap\mathsf E_0}(\omega\oplus m),\\
a_{S,k}
&=\int\Pi_k^{\rm out}(d\omega)\int\mathcal K_\omega(dm)\,
       \mathbf1_{\mathsf D\cap\mathsf T\cap\mathsf E_0^c}(\omega\oplus m).
\end{aligned}
\tag{SFT7}
\]
They are numbers determined by the actual prefix and marks; they are not future observations of the original experiment. Set them to zero off the supported selected Far region before any division. Then, exactly,
\[
\chi_k-r_{0,k}=a_{0,k}+a_{S,k},\qquad
0\le a_{0,k},a_{S,k}\le1
\quad\text{on that region}.
\tag{SFT8}
\]

## 3. A complete source-free component retains a bounded exact source ratio

Here is the needed standard finite comparison, with the source condition made explicit. Fix a finite zero-field free ferromagnetic graph \(H\), a feasible even source \(\mathcal B\), a physical vertex \(u\), and let \(K_u\) be its complete two-current union component. For \(u\in C\) and \(C\cap\mathcal B=\varnothing\), component factorization gives
\[
P_H^{\mathcal B,\varnothing}(K_u=C)
=P_H^{\varnothing,\varnothing}(K_u=C)
     \frac{g_{H\setminus C}(\mathcal B)}{g_H(\mathcal B)}
\le P_H^{\varnothing,\varnothing}(K_u=C).
\tag{SFT9}
\]
An infeasible exterior source has correlation zero. No normalized law is assigned to it.

To verify the identity, all counts crossing \(C\) are zero on \(\{K_u=C\}\). Both internal currents are sourceless, so their common connected-component weight cancels. The remaining partition ratio is
\[
\frac{Z_{H\setminus C}^{\mathcal B}Z_{H\setminus C}^{\varnothing}}
     {Z_H^{\mathcal B}Z_H^{\varnothing}}
\Big/
\frac{(Z_{H\setminus C}^{\varnothing})^2}{(Z_H^\varnothing)^2}
=\frac{g_{H\setminus C}(\mathcal B)}{g_H(\mathcal B)}.
\]
GKS makes this ratio lie in \([0,1]\). This is the classical complete-cluster source-removal comparison, a special case of [Aizenman–Duminil-Copin, Appendix A.1](https://arxiv.org/html/1912.07973v4), with the two colours interchanged. It is not stochastic domination of the whole sourced-current law.

Summing SFT9 over components containing also \(v\), and using the switching identity with two copies of \(u\triangle v\), gives
\[
P_H^{\mathcal B,\varnothing}
   (u\leftrightarrow v,\ K_u\cap\mathcal B=\varnothing)
\le P_H^{\varnothing,\varnothing}(u\leftrightarrow v)
=G_H(u,v)^2.
\tag{SFT10}
\]
The last equality is the usual specialization of the same paper's switching formulas (3.6)–(3.7).

For the actual critical \(H=G\setminus F_k\), first fix \(F_k,\mathcal B,u,v\) and each finite \(C\). KS/SG/GN construct the finite-source current laws and their local integer-cylinder limits. Their component-finiteness argument obtains double vacuum on \(H\) by positive finite zero-count conditioning, and then uses bounded tilts along fixed surviving T-joins for feasible sources; all complete components remain finite almost surely. The event \(K_u=C\) is a finite support cylinder, including its zero edge boundary. Its probabilities converge, and the additional finite deletion correlation in SFT9 converges as well. Thus SFT9 passes for every fixed \(C\). Countable summation over finite \(C\) proves SFT10 in the actual critical law. Equivalently, the finite component distributions converge in total variation because their limiting finite-set masses sum to one. No uniform source-distance estimate, infinite partition function, or nonlocal event passed through weak convergence is needed.

## 4. The original low-correlation marks pay the boundary union

Write
\[
\partial Q_j=\{z:|z-j|_\infty=L\},\qquad
m_L=|\partial Q_j|=(2L+1)^3-(2L-1)^3=24L^2+2.
\]
Every component witnessing \(\mathsf E_0\) contains \(u\in\partial Q_x\) and \(v\in\partial Q_y\). The union bound and SFT10 therefore give, after integration under the **actual** test law,
\[
a_{0,k}\le\mathbb A_k(\mathsf E_0)
\le\min\!\left\{1,\sum_{u\in\partial Q_x}\sum_{v\in\partial Q_y}G_H(u,v)^2\right\}.
\tag{SFT11}
\]
This is not a uniform bound on the conditional kernel at each fixed exterior \(\omega\). The actual exterior integration is essential.

The two balls are intact in the same graph \(H\). Coordinate paths within them and GKS give
\[
G_H(x,u)\ge t^{3L},\qquad G_H(v,y)\ge t^{3L},\qquad
G_H(x,y)\ge G_H(x,u)G_H(u,v)G_H(v,y).
\]
Since \(G_H(x,y)\le G_0(x,y)\), the unchanged selected mark condition and SFT2 yield
\[
\begin{aligned}
G_H(u,v)^2
&\le t^{-12L}G_H(x,y)^2
\le t^{-12L}G_0(x,y)^2\\
&<t^{-12L}\delta_R^{2\gamma}
\le\delta_R^\gamma .
\end{aligned}
\tag{SFT12}
\]
The last step uses the floor in the original radius: \(12L|\log t|\le\gamma\log(1/\delta_R)\). No infrared bound, prescribed two-point power law or extra mark threshold is used. Thus, on every selected supported Far prefix,
\[
0\le a_{0,k}\le q_R^0:=\min\{1,m_{L_\delta}^2\delta_R^\gamma\}.
\tag{SFT13}
\]

Define the two actual finite completed means
\[
\mathcal A_R^0=E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}}a_{0,k},
\qquad
\mathcal R_R^S=E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}}a_{S,k}.
\tag{SFT14}
\]
The original pathwise bound is \(\sum_kh_k\le\mathbf1_A\xi\), and the unchanged full-mark normalization gives
\[
E_P\xi=E_GM_w^4/V_R^2=3-2\delta_R\le3.
\]
Multiplying SFT13 by the actual nonnegative answered \(h_k\), and only then summing, proves
\[
\boxed{\quad
0\le\mathcal A_R^0\le M_R q_R^0
\le3\min\{1,(24L_\delta^2+2)^2\delta_R^\gamma\}
=O_{t,\gamma}\!\left(\delta_R^\gamma\log^4(1/\delta_R)\right)=o(1),
\quad M_R=E_P\sum_kh_k\le3 .
\quad}
\tag{SFT15}
\]
The limit is along any specified positive-deficit family of the original experiment; none is constructed. No H/IP-H assumption is used for this upper estimate. In particular, an unmatched auxiliary occupation has not been multiplied by \(\Lambda\): the uniformly bounded predictable score was kept with the true completed \(h\).

## 5. Exact original coefficients and the remaining through fee

For a nonbridge query put \(D=H\setminus e_k\), \(n_k=|O_{1,k}|+|O_{2,k}|\), \(W_4=w_aw_bw_xw_y/V_R^2\), and keep
\[
\mathfrak d_k=
g_D(S)g_D(S\triangle\partial e_k\triangle X)
-g_D(S\triangle\partial e_k)g_D(S\triangle X).
\]
Write \(\mathcal W_{0,R}=\mathcal A_R^0\) and \(\mathcal W_{S,R}=\mathcal R_R^S\). For either \(j=0\) or \(j=S\), its original completed mean has precisely the CE17/GN18 coefficient
\[
\mathcal W_{j,R}
=\sum_{k,\beta_k,x,y}
W_4G_0t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
\mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L_\delta}\}}
L_k\frac{s_2}{s'}|\mathfrak d_k|\,a_{j,k}.
\tag{SFT16}
\]
Only the whole predictable score \(a_{j,k}\mathbf1_{\mathsf{Far}}\) uses OC11 here. The same legal prefixes and all original Gaussian coefficients remain. Zero-disagreement bridges contribute zero and an unanswered separating query is excluded by \(T\); no nonbridge formula is assigned to either. The \(\zeta\) is the genuine finite vacuum parity-cylinder probability at criticality.

The \(g_{H\setminus C}(\mathcal B)/s'\) ratio used in SFT9 was an exact internal test-law comparison restricted to complete source-free components. It has not canceled the original \(s_2/s'\) in SFT16 or replaced the actual second source. The four inside partition factors and the actual \(\Pi_k^{\rm out}\) remain inside SFT7, including in the unpaid term.

Combining SFT8, SFT14 and SFT15 yields the original finite identity and paid error
\[
\boxed{\quad
\mathcal I_R^{\rm ball}-J_{0,R}=\mathcal A_R^0+\mathcal R_R^S,
\qquad
0\le(\mathcal I_R^{\rm ball}-J_{0,R})-\mathcal R_R^S
\le3q_R^0=o(1).
\quad}
\tag{SFT17}
\]
On the event defining \(a_{S,k}\), every full component extending an exterior through block contains a source in \(\mathcal B\). Its number of \(\mathcal B\)-sources is positive and even. The disconnection event prohibits containing both physical targets. Hence such a component contains at least one vertex of the original \(S\subset\mathcal C_k\); if it contains neither target, it contains an even positive number of \(S\)-vertices. These are complete auxiliary components, not surviving genealogy paths or components of the original generating current.

This identifies the precise remaining through fee as SFT16 with \(j=S\) and SFT7's actual source-bearing event. No vanishing bound for it follows from the component ratio in SFT9, because the latter requires avoidance of all \(\mathcal B\). No payment of \(J_0\), positive lower bound for \(J_0\), or complete upper bound for \(\mathcal I_R\) is inferred. The earlier finite-energy lower probability of reconnection on \(\mathsf T\) tends to zero with this radius and does not close the residual.

## 6. Passage, attribution and scope

The conditional-current kernel and complete-component comparison are first finite identities. At each fixed physical mark tuple and finite deleted prefix, KS/GN give the actual critical laws and the specified fixed-component passage. The two target balls have fixed finite radius for that fixed real \(R\). Full Gaussian marks are retained throughout the actual measure. For the envelope \(\xi\), exact initial-mark cancellation gives \(P_{\rm marks}(a,b,x,y)\xi=W_4g_G(a\triangle b\triangle X)\le W_4\). Thus all four summable Gaussian tails can alternatively be restored at fixed \(R\), keeping the same current kernels and full-\(R\) common process, thresholds and bounded scores. The original process gives \(E\sum h\le3\). No strict CR/FD threshold is passed through a new weak limit or recomputed from a cutoff. Only afterwards is the original deficit-family limit taken.

Physical repetitions remain in the experiment. The strict mark test excludes \(x=y\) on this selected region; Far excludes target/source or target/genealogy coincidences. If \(a=b\), the nominal query trace is empty while the genuine marked generating component is retained. If the first residual source \(S\) is empty, the auxiliary pair with source \(x\triangle y\) connects the targets and \(\chi=0\); this does not declare every second-colour-driven original query costless. Feasible-source normalization and all boundary sources remain explicit.

Root specified the actual through-gap question and required the complete-source avoidance, actual exterior integration and unchanged h/normalizers. This author derived the full-component split and its original mean payment. Root checked the intended logarithmic-radius scope and noted why a naive boundary-union estimate need not vanish at frozen PGN's larger radius. B's prior GN four-factor and finite-energy work is credited as ancestry; B's separate signed post-answer source-hit manuscript is not an input here. All such contributions are author work, with no independent review vote.

The ADC partial-monotonicity and switching statements were freshly read in the exact declared ranges; their whole paper, four-dimensional estimates and general source changes were not adopted. Bounded own-file searches and the old P21 source-free component navigation establish mechanism ancestry, not a whole-literature novelty claim. The finite comparison is dimension independent; three dimensions determine the displayed boundary count. This paid subcost alone cannot exclude a high-dimensional Gaussian regime.

This is a complete new author candidate awaiting its own proof-plus-ledger nonauthor review. It does not change frozen PGN/SHR, QP/CGN or GN, does not add a third route, and uses no numerical Ising experiment or mathematical computer verification. Original TV/KL payment, positive odd terminal capture and the original non-Gaussian conformal-limit obligations remain open.
