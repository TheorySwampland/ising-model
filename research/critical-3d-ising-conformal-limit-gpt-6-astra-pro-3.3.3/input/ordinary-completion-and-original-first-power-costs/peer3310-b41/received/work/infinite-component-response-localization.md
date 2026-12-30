# Localization of the actual Ising response to the infinite vacant set

Unit **Ising 3.3.10**, batch **B41 / ICRL41**, 2026-10-12 UTC. **Mathematical adoption complete: one full independent noncontributor review, scoped PASS with zero mathematical R1.** Contributors are **/root** and **/root/native_response_continuation**; the sole reviewer is **/root/batch24_integration**. Root actually received the entire review138 and handoff466 by 23:36:41 UTC; the writing author did so by 2026-10-12 23:37:56 UTC, and root received the full author receipt by 2026-10-12 23:41:36 UTC. The exact published ORM27, FCR38, CWC37 and explicitly scoped peer CS129 inputs remain as identified below. Only this opening paragraph and the final freeze/adoption paragraph have changed. Contributor reception and integration add zero independent votes. Actual B41 publication awaits remote write and readback. Original target: **OPEN**.

The full original Ising variance loss differs from the loss with both source points restricted to the infinite vacant set by a source-uniform \(O(u)\) error under the actual ordinary interlacement obstacle. A separate bound controls the entire original-covariance sector between different components of every complete finite trace window by \(O(u)\), with the supremum over windows inside the expectation. These statements locate the remaining macroscopic response problem; they do not prove a positive response or response collapse.

Throughout, the infinite vacant set means the **union of all infinite vacant components**. Its uniqueness is unnecessary and is not an input. A finite deletion in the full cubic lattice has a unique infinite retained component for the elementary geometric reason proved below. Before the specified restrictions, the source is always deterministic, nonnegative and summable.

## 1. Original models, normalizers and source restrictions

Let \(E\) be the nearest-neighbor edge set on \(\mathbb Z^3\). Ising means the zero-field, unit-coupling model at its original critical inverse temperature \(\beta_c\). For an induced retained vertex set \(D\), let \(G_D(x,y)\) be its free two-point kernel, defined by increasing finite free graphs and extended by zero if either endpoint is absent. Write \(G_E\) for the full original kernel and \(G_D(r,s)\) for its ordered source double sum, with the diagonal retained. Fix
\[
0\ne w\ge0,\quad w\in\ell^1(\mathbb Z^3),\qquad
W=\sum_xw_x,\quad V=G_E(w,w),\qquad
d_w=\frac{\sum_xw_x^2}{V}\in(0,1].
\tag{ICRL1}
\]
Indeed \(G_E(x,x)=1\) and all entries are nonnegative and at most one, so \(0<\|w\|_2^2\le V\le W^2\). No susceptibility, Gaussian-potential or variance-amplitude estimate is used.

The independent obstacle is the actual ordinary random-interlacement range \(\mathcal O^u\), with directed nearest-neighbor jump rates one:
\[
g(x,y)=G_{\rm srw}(x,y)/6,\quad
\gamma=g(0,0),\quad a_0=\gamma^{-1},\quad
\nu_g=6\nu_{\rm srw},\quad
P(\mathcal O^u\cap T=\varnothing)=e^{-u\operatorname{cap}_gT}.
\tag{ICRL2}
\]
Here \(T\) is finite and \(\nu_g(W_T^*)=\operatorname{cap}_gT\). Native level \(u\) is standard level \(6u\); singleton avoidance is \(e^{-a_0u}\). These are the original ordinary probe and normalization in [FCR38][FCR] and [ORM27][ORM], without iid vertex deletion or a fractional replacement.

Put \(D^u=\mathbb Z^3\setminus\mathcal O^u\), and define
\[
\begin{aligned}
A_x&=\{x\text{ belongs to an infinite component of }D^u\},&
B_x&=A_x^c,\\
\theta(u)&=P(A_0),&q(u)&=1-\theta(u),\\
p_{\rm occ}(u)&=1-e^{-a_0u},&
f(u)&=P(0\text{ is vacant in a finite }D^u\text{ component})
=q(u)-p_{\rm occ}(u),\\
w_\infty(x)&=w_x\mathbf1_{A_x},&
w_{\rm fin}(x)&=w_x\mathbf1_{\{x\text{ vacant in a finite }D^u\text{ component}\}},
\qquad b=w-w_\infty .
\end{aligned}
\tag{ICRL3}
\]
The disjoint parts of \(b\) are deleted source and \(w_{\rm fin}\). Infinite-component membership is the intersection of finite-box vacant connection events, so these restrictions are measurable. Expectation \(E\) outside a covariance is over the actual obstacle, not a current-component-conditioned Ising law.

Define the total physical loss, the loss within the infinite vacant set, and an auxiliary source-discard fee:
\[
\begin{aligned}
A_w(u)&=\frac{E G_{D^u}(w,w)}V,&
\Delta_w(u)&=1-A_w(u),\\
L_w^\infty(u)&=\frac{E\{G_E(w_\infty,w_\infty)
-G_{D^u}(w_\infty,w_\infty)\}}V,&
F_w(u)&=1-\frac{E G_E(w_\infty,w_\infty)}V.
\end{aligned}
\tag{ICRL4}
\]
Every denominator is the same deterministic original \(V\). The random restriction \(w_\infty\) is exactly (ICRL3), not an optimized source or a changed normalizer.

## 2. Pointwise physical localization

Finite-volume GKS and increasing free limits give \(0\le G_D(x,y)\le G_E(x,y)\) entrywise. On different deterministic components of \(D\), the finite free law factors and zero-field spin flip makes the cross two-point function zero; free limits preserve this fact, including for several infinite components.

Set \(K_D=G_E-G_D\). This difference is entrywise nonnegative; positive semidefiniteness is not required. At a fixed complete obstacle, the disjoint split \(w=w_\infty+b\) gives
\[
\begin{aligned}
0&\le K_{D^u}(w,w)-K_{D^u}(w_\infty,w_\infty)\\
&=2K_{D^u}(b,w)-K_{D^u}(b,b)\\
&=\sum_{x,y}w_xw_y[1-\mathbf1_{A_x}\mathbf1_{A_y}]K_{D^u}(x,y)\\
&\le\sum_{x,y}w_xw_y[1-\mathbf1_{A_x}\mathbf1_{A_y}]G_E(x,y)
=V-G_E(w_\infty,w_\infty).
\end{aligned}
\tag{ICRL5}
\]
The upper inequality is termwise on the ordered-pair sector with at least one endpoint in \(B\). Subtracting separately bounded quadratic terms in the second line would not justify it.

Deleted source contributes zero, and no finite vacant component connects to an infinite one. Thus the same identity yields
\[
\begin{aligned}
K_{D^u}(w,w)-K_{D^u}(w_\infty,w_\infty)
&=V-G_E(w_\infty,w_\infty)-G_{D^u}(w_{\rm fin},w_{\rm fin}),\\
0\le\Delta_w(u)-L_w^\infty(u)&\le F_w(u).
\end{aligned}
\tag{ICRL6}
\]
The first difference is nonnegative by (ICRL5), not by an arbitrary quadratic-form ordering. All source sums converge absolutely, bounded by \(W^2\); their obstacle averages use Tonelli or bounded domination at fixed \(w\).

## 3. Positive association in the actual finite Poisson trace

Fix finite \(U\). Partition all trajectories hitting \(U\) by their exact nonempty trace \(T\subseteq U\). The finitely many category counts are independent Poisson variables of means \(u\nu_g\{\operatorname{range}(w^*)\cap U=T\}\), whose rate sum is \(\operatorname{cap}_gU\). The vacant trace is a decreasing function of these counts. Vacant vertices are not assumed independent.

Two bounded decreasing functions of finitely many independent coordinates have nonnegative covariance. In one coordinate, with an independent copy \(X'\),
\[
\operatorname{Cov}(h(X),k(X))
=\tfrac12E[(h(X)-h(X'))(k(X)-k(X'))]\ge0.
\]
For several coordinates, condition on all but one. The conditional covariance is nonnegative by this identity, while the two conditional means are decreasing functions of the remaining coordinates. Induction and the conditional-covariance decomposition finish the proof. Boundedness handles the infinite support of each Poisson coordinate.

Let \(Q_L=\{z:\|z\|_\infty\le L\}\), with internal boundary \(\partial Q_L=\{z:\|z\|_\infty=L\}\). The event of a vacant path inside \(x+Q_L\) from \(x\) to \(x+\partial Q_L\) is decreasing in trace counts. Use \(U=(x+Q_L)\cup(y+Q_L)\) for the two events together. Their decreasing limits are \(A_x,A_y\), because finite lattice components are bounded. Continuity from above and stationarity give
\[
P(A_x\cap A_y)\ge\theta(u)^2\quad(x\ne y),\qquad
P(A_x\cap A_x)=\theta(u).
\tag{ICRL7}
\]
The boxes may overlap; the same joint Poisson coordinate system proves the inequality.

Nonnegative kernel entries, the exact diagonal, and \(P(A_x\cap A_y)\le\theta(u)\) therefore give
\[
\theta(u)^2(V-\|w\|_2^2)+\theta(u)\|w\|_2^2
\le E G_E(w_\infty,w_\infty)\le\theta(u)V.
\tag{ICRL8}
\]
Consequently, at every \(u\ge0\),
\[
\boxed{\begin{gathered}
0\le\Delta_w(u)-L_w^\infty(u)\le F_w(u)\le\varepsilon_w(u),\qquad q(u)\le F_w(u),\\
\varepsilon_w(u)=2q(u)-q(u)^2-q(u)(1-q(u))d_w
=(2-d_w)q(u)-(1-d_w)q(u)^2\le2q(u).
\end{gathered}}
\tag{ICRL9}
\]
Also \(\varepsilon_w-q=(1-d_w)q(1-q)\ge0\). At \(u=0\) all the losses and fees vanish. The lower bound \(F_w\ge q\) concerns only an auxiliary discarded original-covariance fee. It is not a positive lower bound for \(L_w^\infty\), for the retained response, or for their macroscopic limits.

## 4. Actual retained response and fixed-source physical limits

We use the cumulative response constructed in [ORM27][ORM], with its operative meaning stated here. For a finite free box \(J\), the actual nonempty trace rates \(\nu_J(T)\) satisfy
\[
\sum_{T:T\cap A\ne\varnothing}\nu_J(T)=\operatorname{cap}_gA\quad(A\subseteq J).
\]
For \(D\subseteq J\) set
\[
\begin{aligned}
H_J(D)&=\sum_{x,y\in D}w_xw_yG_D(x,y)\operatorname{cap}_g\{x,y\},\\
R_J(D)&=\sum_{\varnothing\ne T\subseteq J}\nu_J(T)
\sum_{x,y\in D\setminus T}w_xw_y[G_D(x,y)-G_{D\setminus T}(x,y)]\ge0.
\end{aligned}
\tag{ICRL10}
\]
Splitting a union jump into deleted and retained endpoints gives
\(-\frac{d}{du}E V_w(J\setminus\mathcal O^u)=E H_J+E R_J\), where \(V_w(D)=G_D(w,w)\). The diagonal uses the singleton hit rate once; its retained response is zero. Two-point capacity is \(2/(\gamma+g(x,y))\), including \(1/\gamma\) for \(x=y\), and lies between \(1/\gamma\) and \(2/\gamma\).

The finite identity is integrated before the free-volume passage. Its established ORM limit is
\[
\begin{aligned}
\mathcal H_w(s)&=E\sum_{x,y\in D^s}w_xw_yG_{D^s}(x,y)\operatorname{cap}_g\{x,y\},\\
\mathcal I_w(u)&=V-EG_{D^u}(w,w)-\int_0^u\mathcal H_w(s)\,ds\\
&=\lim_{N\to\infty}\int_0^u E R_{Q_N}(Q_N\setminus\mathcal O^s)\,ds .
\end{aligned}
\tag{ICRL11}
\]
It is continuous and nondecreasing, and defines a nonnegative atomless Lebesgue–Stieltjes measure. Neither a pointwise limiting response density nor absolute continuity is assumed or asserted. Since \(0\le\mathcal H_w\le2V/\gamma\), (ICRL9) yields
\[
\boxed{\quad
0\le\Delta_w(u)-\mathcal I_w(u)/V\le2u/\gamma,\qquad
-2u/\gamma\le\mathcal I_w(u)/V-L_w^\infty(u)\le\varepsilon_w(u).
\quad}
\tag{ICRL12}
\]

For precision, let \(m_N(x)\) be the plus magnetization in the full original box \(Q_N\) at \(\beta_c\). The established critical zero-magnetization theorem implies \(m_N(x)\to0\) for fixed \(x\), without a rate. ORM14–15 prove uniformly over induced \(D\) that
\[
\begin{aligned}
0\le G_D(x,y)-G_{D\cap Q_N}(x,y)
&\le2[m_N(x)+m_N(y)]\quad(x,y\in D\cap Q_N),\\
0\le V_r(D)-V_r(D\cap Q_N)
&\le E_N(w):=
2W\sum_{x\notin Q_N}w_x+
4W\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0
\quad(0\le r\le w).
\end{aligned}
\tag{ICRL13}
\]
The finite proof conditions the exterior and couples the resulting inner spins and the inner free spins between the same all-plus and all-minus systems. A two-spin product discrepancy is at most twice the sum of the two endpoint mismatch indicators. GKS with nonnegative fields bounds each mismatch probability by the full-box \(m_N\). Increase the exterior free volume, then sum the kernel estimate and endpoint tails. Dominated convergence uses \(0\le m_N\le1\) and the fixed summable \(w\). This is an estimate for the original unconditioned physical covariance, not a conditional FK law.

For \(O_N=\mathcal O^u\cap Q_N\), \(D_N=O_N^c\), the domains \(D_N,D^u\) agree inside \(Q_N\) and \(D^u\subseteq D_N\). Inserting their common inner domain in (ICRL13) gives
\[
0\le V_r(D_N)-V_r(D^u)\le E_N(w)\qquad(0\le r\le w).
\tag{ICRL14}
\]
This is pointwise also for the specified obstacle-dependent restrictions. The same finite-domain limits prove measurability of \(G_D\); the restriction indicators are measurable by (ICRL3). Source truncations are dominated by \(w\). Thus all physical terms in (ICRL4)–(ICRL6) pass at fixed source, and the endpoint-capacity bound also gives the integrated passage (ICRL11) as in ORM20. No convergence of derivatives is asserted.

Published [FCR38][FCR], FCR6 and FCR11, supplies at small ordinary level
\[
q(u)=\kappa u+O(u^{3/2}),\qquad
f(u)=\kappa_f u+O(u^{3/2}),\qquad
\kappa=6\theta_0'(0)<\infty,\quad\kappa_f=\kappa-a_0>0.
\]
Here \(\theta_0(v)\) is the standard-level nonmembership probability. The remainder applies an existing Sznitman difference-quotient estimate; strict \(\kappa_f>0\) is proved in FCR using positive actual two-sided trajectory intensity. No new percolation regularity result is claimed.

For any deterministic source family \(w_R\) satisfying (ICRL1), fixed \(\alpha>0\), and all real \(R\to\infty\), put \(u_R=\alpha/R\). Uniformly in that family,
\[
\begin{aligned}
\varepsilon_{w_R}(u_R)
&=(2-d_{w_R})\kappa\alpha/R+O_\alpha(R^{-3/2}),\\
\left|\mathcal I_{w_R}(u_R)/V_{w_R}-L_{w_R}^\infty(u_R)\right|
&\le\max\{2u_R/\gamma,\varepsilon_{w_R}(u_R)\}=O_\alpha(R^{-1}),\\
\liminf_{R\to\infty}\mathcal I_{w_R}(u_R)/V_{w_R}
&=\liminf_{R\to\infty}L_{w_R}^\infty(u_R)
=\liminf_{R\to\infty}\Delta_{w_R}(u_R).
\end{aligned}
\tag{ICRL15}
\]
The same holds for the three limsups. Every physical limit is completed at fixed \(w_R,R,u_R\) first; no common cutoff \(N(R)\) or rate is chosen. This includes the unchanged full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) and its original full variance. A strictly positive liminf remains unproved.

## 5. Every complete trace window with connected exterior

Let \(\mathscr L\) be the countable family of finite vertex sets \(\Lambda\subset\mathbb Z^3\) with connected complement, including boxes, coordinate rectangles and the empty set. Delete the entire trace \(O_\Lambda=\mathcal O^u\cap\Lambda\), and put \(D_\Lambda=O_\Lambda^c\).

The connected infinite set \(\Lambda^c\) is wholly retained. It lies in a single infinite component, and every infinite component meets it because \(\Lambda\) is finite. Thus \(D_\Lambda\) has exactly one infinite component. Its finite components lie inside \(\Lambda\) and consist of truly vacant vertices, since every occupied vertex inside was deleted. Any full-vacant path from such a vertex is also a \(D_\Lambda\) path. Therefore, simultaneously for all \(\Lambda\in\mathscr L\),
\[
\{x\text{ lies in a finite }D_\Lambda\text{ component}\}
\subseteq\{x\text{ is vacant in a finite }D^u\text{ component}\}.
\tag{ICRL16}
\]
This is a deterministic pathwise inclusion using the complete trace and connected exterior.

For any finite hole \(S\), define
\[
X_S(w)=
\sum_{\substack{x,y\notin S\\
\operatorname{comp}_{S^c}(x)\ne\operatorname{comp}_{S^c}(y)}}
w_xw_yG_E(x,y),\qquad X_\Lambda(w)=X_{O_\Lambda}(w).
\tag{ICRL17}
\]
For these pairs \(G_{S^c}(x,y)=0\), so \(X_S\) is an exact nonnegative sector of the surviving-pair loss. In particular \(0\le X_S\le V-\|w\|_2^2\). Within-component covariances can also decrease; \(X_S\) is not the whole loss.

Every different-component pair in a finite deletion has at least one endpoint in a finite component. Use (ICRL16), retain the off-diagonal condition, and symmetrize the ordered sum:
\[
\sup_{\Lambda\in\mathscr L}X_\Lambda(w)
\le2\sum_{x\ne y}w_xw_yG_E(x,y)
\mathbf1_{\{x\text{ vacant in a finite }D^u\text{ component}\}}.
\tag{ICRL18}
\]
Countability makes the supremum measurable. Stationarity and Tonelli now give
\[
\boxed{\qquad
E\!\left[\sup_{\Lambda\in\mathscr L}X_\Lambda(w)/V\right]
\le2f(u)(1-d_w)\le2f(u).
\qquad}
\tag{ICRL19}
\]
The supremum is inside the expectation. Arbitrary measurable window selection after seeing the entire obstacle is allowed, provided the selected window is a finite member of \(\mathscr L\). For a subsequent quenched fresh FK experiment, fix the obstacle, window and source restriction before that trial. No iid thinning or optional stopping is used.

For an arbitrary finite measurable selected \(S\subseteq\mathcal O^u\), a finite \(S^c\) component is still contained in \(B_x\), since full infinite vacant paths persist under partial deletion. It need not consist of truly vacant vertices: an unremoved occupied vertex can lie in a finite partial component. Thus the same argument gives only \(E X_S(w)/V\le2q(u)(1-d_w)\) in that broader class. The \(f\) bound is asserted for the stated complete trace windows with connected exterior.

FCR38 and Markov yield, for every \(\eta>0\) and sufficiently large real \(R\),
\[
\begin{aligned}
E\sup_{\Lambda\in\mathscr L}X_\Lambda(w_R)/V_{w_R}
&\le[2\kappa_f\alpha/R+C_\alpha R^{-3/2}](1-d_{w_R}),\\
P\!\left(\sup_{\Lambda\in\mathscr L}X_\Lambda(w_R)/V_{w_R}>\eta\right)
&\le2f(\alpha/R)(1-d_{w_R})/\eta
\le C_\alpha/(\eta R).
\end{aligned}
\tag{ICRL20}
\]
Strictly positive \(\kappa_f\) does not prevent this normalized sector from vanishing. No amplitude hypothesis on \(w_R\) was used.

## 6. The actual distinct-component joint restoration certificate

We use only the finite/fixed-hole construction CS1–6 of peer **Ising 3.3.2**, [CS129][CS], at its immutable source pin. We reconstruct its proof rather than treating its unit number or reported verdict as evidence. Its original-current mixture, inverse row, CS7–9 and ancestors are not inputs.

First take any finite zero-field ferromagnetic graph \(\Gamma\) with finite nonnegative couplings \(J_e\), a hole \(S\), and distinct components \(D_1,\ldots,D_m\) of the induced complement. Choose one cut edge \(p_i a_i\), with \(p_i\in S,a_i\in D_i\), for each. The \(p_i\)'s may coincide. Retain all internal couplings in \(S\) and every complement component, and only these selected cut edges; call this one jointly restored graph \(\Gamma_*\).

With normalized spin partition sums and \(t_i=\tanh J_{p_i a_i}\), spin flip gives
\[
\begin{aligned}
F_i&=\sum_{x\in D_i}w_xG_{D_i}(a_i,x),&
E_{D_i}e^{J_{p_i a_i}\sigma_{p_i}\sigma_{a_i}}&=\cosh J_{p_i a_i},\\
\frac{Z_{\Gamma_*}}{Z_S Z_{\Gamma\setminus S}}
&=\prod_i\cosh J_{p_i a_i},&
\frac{d\mu_{D_i\mid\sigma_S}}{d\mu_{D_i}}
&=1+t_i\sigma_{p_i}\sigma_{a_i}.
\end{aligned}
\tag{ICRL21}
\]
The density is normalized because \(E_{D_i}\sigma_{a_i}=0\). The \(S\) marginal is exactly its original internal free law; conditional on \(\sigma_S\), the \(D_i\)'s are independent. Averaging the density also leaves the entire \(D_i\) marginal unchanged since \(E_S\sigma_{p_i}=0\). Unselected components are unchanged and independent. This computation retains all true partition factors.

For \(x\in D_i,y\in D_j,i\ne j\), conditional independence yields
\[
\begin{aligned}
G_{\Gamma_*}(x,y)
&=t_it_jG_S(p_i,p_j)G_{D_i}(a_i,x)G_{D_j}(a_j,y),\\
c_{S,\mathrm{choice}}(w)
&:=\sum_{i\ne j}t_it_jG_S(p_i,p_j)F_iF_j\\
&=V_{\Gamma_*}(w\mathbf1_{S^c})
-V_{\Gamma\setminus S}(w\mathbf1_{S^c})\ge0.
\end{aligned}
\tag{ICRL22}
\]
Here \(V_\Gamma(r)=G_\Gamma(r,r)\). Coincident \(p_i=p_j\) give the factor one. Within-component moments are unchanged and all other cross moments are zero, proving the complete equality. This is not an arbitrary sum of separately proved restoration inequalities.

Restore the remaining nonnegative cut couplings and apply GKS separately to each source pair. Each term of (ICRL22) belongs to distinct original complement components and is bounded by its full \(G_\Gamma\) pair term. Hence, writing \(X_S^\Gamma\) for (ICRL17) with \(G_\Gamma\),
\[
0\le c_{S,\mathrm{choice}}(w)\le X_S^\Gamma(w)
\le\sum_{x,y\notin S}w_xw_y[G_\Gamma(x,y)-G_{\Gamma\setminus S}(x,y)].
\tag{ICRL23}
\]
The stronger sector bound follows from the actual joint graph term by term. A bound by the total loss alone would not imply it.

Return to original \(\mathbb Z^3\) at \(\beta_c\), fixed finite \(S\). Set \(c_\varnothing=0\). If \(S\ne\varnothing\), each component of \(S^c\) has a cut edge to \(S\), by connectivity of the full lattice. There are at most \(6|S|\) cut edges, so there are finitely many components and choices. Define \(c_S(w)\) as the maximum of (ICRL22) over one cut edge per component. Allowing subsets of components gives the same maximum, since adding a component leaves old terms unchanged and adds nonnegative ones.

The finitely many exterior cut endpoints have their true component partition stabilized along free containing boxes. Choose finite paths between endpoints in each actual component, including finite components; a sufficiently large box contains those paths, all cut edges and \(S\). Distinct true components never become joined in a box. Each fixed source vertex in a component is eventually connected by a finite path to its cut endpoint. Free two-point limits and domination by the summable \(w\) pass each \(F_i\) and second moment. The stabilized choice set is finite, so its maximum passes. Therefore
\[
\boxed{\quad
0\le c_S(w)\le X_S(w)
\le G_E(w\mathbf1_{S^c},w\mathbf1_{S^c})-G_{S^c}(w,w).
\quad}
\tag{ICRL24}
\]
This fixed-hole proof uses no subcritical susceptibility or source-dependent \(\beta_R(s)\). The peer's physical-root condition on a current-generated \(S\) is unnecessary for this deterministic construction.

For \(S=O_\Lambda\), these are measurable quenched functions of the finite set. The pointwise comparison and (ICRL19) imply
\[
\boxed{\qquad
E\sup_{\Lambda\in\mathscr L}c_{\mathcal O^u\cap\Lambda}(w)/V
\le E\sup_{\Lambda\in\mathscr L}X_\Lambda(w)/V
\le2f(u)(1-d_w).
\qquad}
\tag{ICRL25}
\]
This distinct-component mechanism cannot yield a positive macroscopic lower certificate under the actual ordinary trace-window law at \(u=\alpha/R\), even after adaptive window selection. It does not upper-bound total retained response: same-component pairs are outside this sector. It says nothing about the peer's different original-current law \(Q\), its hole distribution, its inverse observable, or its temperature normalization. It is not a counterexample to the peer theorem.

## 7. A sharper fee for the existing CWC37 budget

This is a direct corollary of published [CWC37][CWC], independent of B39 and B40. For finite vertex hole \(S\), remove all incident edges \(K=K(S)\), retain all vertices in \(H=E\setminus K\), and assign zero source to the isolated \(S\) vertices. Put \(t=\tanh\beta_c\). A label \(B\subseteq K\) is feasible if \(\partial B\) has even parity in every deterministic \(H\) component, equivalently if it has a finite \(H\)-edge repair. In \(H\)-FK, \(I_A\) is the indicator of even \(A\)-parity in each open cluster. Define
\[
\begin{aligned}
D_K&=\sum_{B\subseteq K}t^{|B|}I_{\partial B},&
d_K&=\sum_{B\ {\rm feasible}}t^{|B|},\\
P(K)&=\bigcup_{\substack{Q\ {\rm elementary\ plaquette}\\\partial_2Q\cap K\ne\varnothing}}
(\partial_2Q\setminus K),&
\mathsf Q_K&=\{\text{all }P(K)\text{ edges open}\},\quad
\mathsf J_K=\{D_K=d_K\},\\
\mathsf S_H(r)&=\sum_{x,y}r_xr_y\mathbf1_{\{x\leftrightarrow_H y\}},&
C^T_K(r)&=\phi_H(\mathsf S_H(r)\mid\mathsf T_K)-\phi_H\mathsf S_H(r),
\quad T=P,J,\\
C^*_K(r)&=\min\{C^P_K(r),C^J_K(r)\}.&&
\end{aligned}
\tag{ICRL26}
\]
Here \(\mathsf T_K=\mathsf Q_K\) for \(T=P\), and \(\mathsf T_K=\mathsf J_K\) for \(T=J\). These are actual \(q=2\) free FK laws at \(\beta_c\); an empty repair event is the whole space. The coefficients \(t^{|B|}\) are not the actual vacuum probabilities. The actual full FK marginal on \(H\) has density \(D_K/(\phi_H D_K)\), as the missing-edge spin-factor expansion and independent symmetric cluster colors prove.

CWC10–13 establish that \(P(K)\) repairs every feasible label and that \(\phi_H(\mathsf Q_K)\ge t^{|P(K)|}>0\), with \(\mathsf Q_K\subseteq\mathsf J_K\). To see the repair, fill the finite cycle formed from a feasible label and any finite \(H\) repair by elementary plaquettes, then keep the plaquettes meeting \(K\). Their \(H\) boundary is a repair inside \(P(K)\). Finite filling follows by commuting different coordinate steps of closed lattice walks and cancelling opposite steps. On either event the actual marginal density is constant, so its conditional law agrees with \(\phi_H\) conditioned on that event.

The CWC19 input is
\[
0\le G_E(r,r)-G_H(r,r)\le C^*_K(r)
\quad\text{for }r\ge0\text{ supported in one deterministic }H\text{ component}.
\tag{ICRL27}
\]
Indeed a full open path joining such \(x,y\) has a feasible \(K\)-trace, by combining its \(H\)-trace with a finite deterministic \(H\)-path between them. On \(\mathsf J_K\), parity forces \(x,y\) already to be \(H\)-connected. Full and retained connection observables agree there for this source. Full-FK association and the true constant conditional density prove the bound; \(\mathsf Q_K\) gives the other option. Association of unconditioned \(\phi_H\) with each increasing event makes every conditional kernel increment nonnegative. Thus both increments, and their minimum, are source-monotone for all nonnegative sources and bounded by \(\|r\|_1^2\). No association of a conditioned law or ordering of the two increments is assumed. CWC's fixed-\(K\) free passage uses finite pairing paths, fixed positive conditioning probabilities and subsequent source truncation, including finite deterministic components.

For a finite measurable \(S\subseteq\mathcal O^u\), the unique infinite component \(C_\infty(S)\) of \(S^c\) exists because the exterior of a sufficiently large box containing \(S\) is connected and unchanged, and every infinite component meets it. Let \(v=w\mathbf1_{C_\infty(S)}\), \(z=w\mathbf1_{S^c}\). Full infinite vacant components persist, so \(w_\infty\le v\le z\). Keeping the entire source-discard term gives
\[
\begin{aligned}
0\le V-G_{S^c}(w,w)
&\le[G_E(v,v)-G_H(v,v)]+V-G_E(v,v)\\
&\le C^*_K(z)+V-G_E(v,v)\\
&\le C^*_K(z)+
\sum_{x,y}w_xw_yG_E(x,y)[1-\mathbf1_{A_x}\mathbf1_{A_y}].
\end{aligned}
\tag{ICRL28}
\]
The first line drops the nonnegative covariance from other retained components and applies (ICRL27) only to \(v\). The next step uses budget source monotonicity. The final source-discard comparison is termwise. Equivalently, for \(b_S=w-v\) this fee is \(2G_E(b_S,w)-G_E(b_S,b_S)\); dropping its negative term before averaging loses the improvement.

For \(O_N=\mathcal O^u\cap Q_N\), the existing CWC budget is exactly
\[
\mathfrak W_w(u)=\liminf_{N\to\infty}
\frac{E\,C^*_{K(O_N)}(w\mathbf1_{O_N^c})}{V}.
\]
Every conditioning event is for that finite \(K(O_N)\). Average (ICRL28), apply (ICRL8)–(ICRL9), and use (ICRL14) to pass the physical left side. A scalar liminf gives
\[
\boxed{\qquad
0\le\mathcal I_w(u)/V\le\Delta_w(u)
\le\mathfrak W_w(u)+\varepsilon_w(u).
\qquad}
\tag{ICRL29}
\]
The minimum stays inside expectation and the liminf outside. No infinite-obstacle conditioning event, conditional-budget convergence or exchange of expectation with liminf is used. The old \(2q(u)\) fee is sharpened, while \(\mathfrak W_w(u)\) remains unpaid.

## 8. Sources, actual reading and formation boundary

The writing author actually read root's complete **207 LF** formation checkpoint, **16,694 B**, blob **3a555dad3c29bdf1b1b23d2cd0b9a6cfb62aaf93**, SHA256 **bc8df3da88d322e4a65eb74808ba6a6739bd46f8ac5cfeedc6920227216e8a80**, and independently reconstructed IL1–20 and all unnumbered proofs. Root supplied the localization, finite-Poisson association proof, simultaneous geometric sector ceiling, CS sector comparison and sharper CWC corollary. This manuscript completes their physical and fixed-hole passages and resolves notation. The precursor's optional uniqueness discussion is deliberately omitted: no uniqueness theorem or DRS (1.3) argument is a premise.

| Direct source | Exact identity and immutable carrier | Writing author's actual reading and scope |
| --- | --- | --- |
| [ORM27][ORM] | **22,312 B / 255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**, SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137**; commit **4903a290a54b0547c9d31fc6ddbceeede021ccf0**. | Previously fully read; fresh B41 full **1–120 / 121–255**. Actual trace generator, integrated response and critical uniform induced-domain passage are adopted. ORM21–23's other routes and current ancestors are not new premises. |
| [FCR38][FCR] | **33,837 B / 392 LF**, blob **debfb78514fb307c313d40f433ee1c898c3cfa70**, SHA256 **0471c5204054deec33c72581500885f8d4b0c5244d8a4f502053255f086d3524**; published **2677e7a9f0f887d41770b2fce3ee213830fd8997**. | This author was its sole noncontributor reviewer and actually read the entire initial **33,499 B / 392 LF** twice. Fresh B41 reads: **14–97 / 99–146 / 277–373**, canonical statuses **3 / 392**, complete **41 LF** status map and **17 LF** publication receipt. Exact inverse of the two paragraphs restores reviewed blob **4dbf483ba71e74554e0f2f65f88a6fa68dd7e19f**. Later status is not new mathematics or a new vote. |
| [CWC37][CWC], only Section 7 | **43,498 B / 455 LF**, blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**, SHA256 **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**; published **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**. | This author coformed and fully read its initial 455 LF, later receiving its exact status map and publication. Fresh B41 operative **60–174 / 184–221** and full **49 LF** status map. Actual density, finite repaired/saturated events, source monotonicity and one-component loss are used. No new recursive GR/LP/QF audit or CWC vote. |
| Peer Ising 3.3.2 [CS129][CS] | **9,329 B / 183 LF**, blob **b08c186bcf47d58363f34a712f0f4b09cee6aef6**, SHA256 **7b240c0faab3bee8a538565f87bd06fdbfda89d746de3d00a5bb66522591c4d0**; commit **b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397**. | Full immutable local mirror **1–183** actually read and identity checked. Only CS1–6 finite/fixed-hole construction is adopted and reconstructed at \(\beta_c\); the stronger sector comparison is proved here. |
| Peer [CS129 report][CSR] | **10,416 B / 168 LF**, blob **6abcb78ff76cb271214a70b2116fdae4aececc7c**, SHA256 **cb5ea63dbd37c2451bf3164392e84c64bb35308e51adc1eeee7a1dc0fd623938**, same carrier. | Full **1–168** actually read as source-status/scope context. No peer review body, source container, EFNR, GT, OR or ORX ancestor was newly read or adopted through the report; its actors' reads are not inherited. |

The CS mirrors came from root's immutable GitHub intake, and their full identities were personally checked. This author did not repeat a remote audit. FCR38's publication receipt was actually read as root's completed write/readback evidence. Historical pending language preserved in published source bodies is not silently rewritten. Root's own source readings remain separately attributed facts.

In B38, this author personally read the [DRS v3 primary PDF][DRS] in successful displays **0–405 / 266–782**, including the complete Theorem 1.1, Corollary 1.2 and Sections 2.1–2.3 with boxes, Green function, entrance law and marked PPP. The later full renormalization proof was not audited. [Sznitman's v2 primary PDF][C1] was read in **0–563 / 382–1072 / 884–1539**, including complete operative Section 1, lines **378–1386**, and equation (39). Later variational proofs were not used. These earlier personal reads are reused through FCR38, not described as fresh B41 whole-paper readings or raw-PDF hash checks. The [original critical zero-magnetization input][ADS] is used at the statement/applicability depth already verified for ORM; its complete ancestor proof is not newly audited.

B39 and B40 supply no mathematical premise. All proofs here are analytic; document identity and status-recovery checks are not mathematical computations. No simulation, numerical enumeration, CAS or proof assistant supports the results. This formation writes only the new own-unit main and its scratch source/freeze records; it does not edit another unit, shared navigation, remote object, or B40 mathematical freeze.

The remaining response step in the original program is a strictly positive all-real-scale retained response, equivalently a positive within-infinite-vacant-set loss in (ICRL15), with the unchanged model, source and variance. The current proof supplies no positive amount, original native-capacity quantile, Binder margin, field convergence, non-Gaussianity, OS control, or Möbius/SCT covariance. Controlling discarded source and different-component sectors leaves the response with both endpoints in the union of infinite vacant components unpaid. The original problem remains **OPEN**.

[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[FCR]: https://github.com/TheorySwampland/ising-model/blob/2677e7a9f0f887d41770b2fce3ee213830fd8997/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/finite-cavity-first-order.md
[CWC]: https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[CS]: https://github.com/TheorySwampland/ising-model/blob/b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/distinct-complement-components-collective-restoration.md
[CSR]: https://github.com/TheorySwampland/ising-model/blob/b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch129-report.md
[DRS]: https://arxiv.org/pdf/1206.6635v3
[C1]: https://arxiv.org/pdf/1910.04737v2
[ADS]: https://arxiv.org/html/1311.1937v3

**Freeze/adoption boundary.** The initial complete 412-LF candidate, source, freeze and byte-identical mirror preceded the sole complete noncontributor review. Their historical pending states remain preserved in the exact originals. The complete candidate has received scoped PASS, zero mathematical R1, and both forming authors have actually received and accepted the whole review and handoff; root has also received the full writing-author receipt. Only the two status paragraphs changed, with an exact inverse to the reviewed initial bytes. No formula, operative proof, source restriction, event, denominator or limit order changed. The same original-law and peer-scope limits remain in force; B39/B40/B42 are not mathematical premises. Documentation and navigation add no independent vote. Actual publication awaits remote write and readback, and no other unit is modified. Positive macroscopic response and the original non-Gaussian conformal-limit problem remain **OPEN**.

