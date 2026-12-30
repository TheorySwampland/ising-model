# Original-source interaction and a positive ghost-component expansion

Date: 2026-10-07, batch 10. Author: green_interaction. **Status: adopted after non-author review and the independently checked GI27–GI28a extension; see [review](review-green-interaction-transfer.md).** The prescribed three-dimensional non-Gaussian conformal-limit problem remains open.

The exact interaction weight from [augmentation-transfer.md](augmentation-transfer.md) admits a positive global expansion, with every complete component and exterior partition factor retained. Its one-pair sector is the accepted original-source deletion history. The expansion gives a sharp finite-history estimate
\[
1-T_m\le {m\choose2}\delta,
\qquad
\|\operatorname{Law}(\text{first }m\text{ endpoint pairs})-p_H^{\otimes m}\|_{\rm TV}
\le {m\choose2}\delta.
\]
The full component history is approximately exchangeable on this scale; its components are not asserted independent. A second consequence bounds the complete positive weight of components with at least four magnetic ghost legs by the original fourth deficit. These are finite-graph statements with the actual source throughout. They do not estimate the disjoint-configuration interaction \(W^2\) under independent components, or prove positive critical deficit.

## 1. The Green-source reading and a method boundary

The following peer files were read in full through the GitHub plugin at [034ce36d67131b45cf5e7a38ae7e2df74ee69a1e](https://github.com/TheorySwampland/ising-model/tree/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e). Exact scratch copies were checked against their Git blobs.

| File in unit 3.3.3 | Git blob | Reading and reconstruction |
| --- | --- | --- |
| [green-source-budget.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/green-source-budget.md) | 28d98ffdbae0e5bd92e02c5e2148ced24a48e045 | All 309 lines, GP1–GP31 |
| [review-green-source-budget.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-green-source-budget.md) | eb1f4a9929d0085a9354173299141f70644e89ad | All 154 lines, including source and method limitations |

The actual susceptibility refinement is consistent with the inherited B/DF interfaces. With \(r_R=\chi_R/R^2\), the full-bond and mixed point bounds acquire factors \(r_R^2\) and \(r_R\), respectively; the normal primitive obeys \(|\langle a,T^Rb_e\rangle|\le C\chi_R R^{-7/2}\). The MMS endpoint substitution, uniform comparison \(\chi_S\le C(S/R)^3\chi_R\), and the convergent normal sum \(\sum_n(n+1)(R+n+1)^{-5/2}\) were reconstructed. The historical native-space cutoff and HQ proofs are imported interfaces, not freshly audited in their entirety here.

The Fourier barrier was independently reconstructed without an Ising approximation. The positive-half Poisson profile has
\[
|\widehat h(k)|=\frac1{\alpha(p)W(k)}\asymp |k|^{-2},\qquad
W=4\sin^2(k_0/2)+4\sin^2(p_1/2)+4\sin^2(p_2/2).
\tag{GI1}
\]
For any finite signed trace-free symmetric-bond profile \(g\), its collected physical-edge coefficient mass \(\mathsf B(g)\) bounds \(|\widehat g(k)|\le2\mathsf B(g)\) on a fixed small ball. Integrating the target-dominated ball of radius \(c(1+\mathsf B)^{-1/2}\) gives
\[
\mathcal E(vh-g)\ge c(1+\mathsf B(g))^{-1/2}.
\tag{GI2}
\]
The Abel approximation has mass \(2\varepsilon^{-2}\) and Dirichlet squared error of order \(\varepsilon\), so the exponent is attained. Certifying OS norm error \(O(R^{-1})\) by the existing Dirichlet upper bound requires \(\mathsf B\gtrsim R^4\), beyond the proposed \(CR^2/\chi_R\) budget. This does not lower-bound the actual OS error or exclude general centered-bond approximants. Nor does it control the bond interpolation on arbitrary punctured graphs in AT10: its native reflection premises must not be silently transferred there.

The remaining sections pursue the exact original-current interaction instead. Own AT1–AT28, GP1–GP16 in [gaussian-plane-selection.md](gaussian-plane-selection.md), PC1–PC17 in [plane-conductance-obstruction.md](plane-conductance-obstruction.md), and PB12–PB25 in [plane-clearing-bridge.md](plane-clearing-bridge.md) were read with their source and limit distinctions retained.

## 2. One source and the finite accepted history

Let \(H\) be a finite free zero-field ferromagnetic graph, \(k_e\ge0\), with normalized zero-source current partition \(Z(H)\). Fix \(w_x\ge0\), not identically zero. On every induced remainder \(D\), retain \(w|_D\), and define
\[
M_D=\sum_{x\in D}w_x\sigma_x,\quad
V_D=E_DM_D^2,\quad D_D=-\kappa_{4,D}(M_D),\quad
p_D(a,b)=\frac{w_aw_bG_D(a,b)}{V_D}.
\tag{GI3}
\]
Use \(D_D\) only for the quartic quantity; induced domains are also denoted \(D\). A missing endpoint has zero \(G_D\). Repeated endpoints retain their marked vertex while their parity cancels. Terms with zero source mass are omitted before normalization.

The law \(Q_{w,D}\) first chooses the ordered pair with \(p_D\), then independent currents of boundaries \(a\triangle b\) and \(\varnothing\), and keeps the complete component \(K\) of the marks. Let \(c_{a,b}(K)\) be its raw internal two-current connected mass and put
\[
c_w(K)=\sum_{a,b\in K}w_aw_b c_{a,b}(K),\qquad
Q_{w,D}(K)=\frac{c_w(K)Z(D\setminus K)^2}{V_DZ(D)^2}.
\tag{GI4}
\]
The internal activity is unchanged by deleting vertices outside \(K\). All crossing current counts are zero. These facts require complete components.

Starting with \(D_0=H\), draw \(K_i\sim Q_{w,D_{i-1}}\), set \(D_i=D_{i-1}\setminus K_i\), and keep the endpoint marks. At source extinction append cemetery components and cemetery endpoint pairs. Freeze
\[
V=V_H>0,\quad \delta=\frac{D_H}{2V^2},\quad
v_i=V_{D_i}/V,\quad J_i=v_i-v_{i+1},\quad
A_m=\prod_{i=1}^{m-1}v_i,\quad T_m=EA_m.
\tag{GI5}
\]
Here \(A_0=A_1=1\), and \(0\le v_i\le1\) by GKS. Define the accepted subprobability \(\Sigma_m=A_m\,\mathsf P_m\), where \(\mathsf P_m\) is the actual first-\(m\) marked deletion law. For nonempty disjoint components, AT17 gives
\[
\Sigma_m(dK_1\cdots dK_m)
=\frac{\prod_{i=1}^m c_w(K_i)\,Z(D_m)^2}{V^mZ(H)^2}
=\mathbf1_{\rm disj}\bigl(W_H^{(m)}\bigr)^2\prod_{i=1}^m Q_{w,H}(dK_i),
\tag{GI6}
\]
\[
W_H^{(m)}=\frac{Z(H)^{m-1}Z(D_m)}{\prod_iZ(H\setminus K_i)}.
\]
Keeping marks replaces each \(c_w(K_i)\) by \(w_{a_i}w_{b_i}c_{a_i,b_i}(K_i)\), so the full marked subprobability is permutation invariant. There is no terminal \(v_m\) in \(A_m\). In particular,
\[
T_2=1-\delta.
\tag{GI7}
\]

## 3. An exact positive component expansion

Add a single ghost vertex \(g\) and edges \(\{x,g\}\) of coupling \(h w_x\), \(h\ge0\), to two independent zero-source currents. This is an auxiliary generating experiment; it does not change the zero-field law in GI3–GI6. Its normalized partition is
\[
\frac{Z(H\cup\{g\};h)^2}{Z(H)^2}
=\phi_H(h)^2,\qquad \phi_H(h)=E_He^{hM_H}.
\tag{GI8}
\]
Delete the ghost and its incident edges. Partition the remaining vertices into complete components of the union of the two internal currents, including isolated vertices. In any component, the number of ghost legs belonging to each current is even, by the handshaking parity identity. Let \(a_r(K)\) be its raw internal activity with exactly \(2r\) ghost legs in total, after removing the factor \(h^{2r}\).

More explicitly, sum over internal currents \(n^1,n^2\) whose union is connected on \(K\), and over ghost multiplicities \(m_x^i\ge0\), with
\[
\sum_{i,x}m_x^i=2r,\qquad
m_x^i\equiv\partial n^i(x)\pmod2,
\]
using weight
\[
\operatorname{wt}(n^1)\operatorname{wt}(n^2)
\prod_{x\in K}\frac{w_x^{m_x^1+m_x^2}}{m_x^1!m_x^2!}.
\tag{GI9}
\]
Thus every \(a_r(K)\ge0\), depends only on the induced internal graph and \(w|_K\), and retains every internal integer-current multiplicity. At \(r=0\) this is the connected double-vacuum activity. At \(r=1\), the two legs must belong to one current. The choice of that current cancels \(2!\) for coincident legs; distinct legs reproduce the two ordered endpoints. Consequently
\[
\boxed{a_1(K)=c_w(K).}
\tag{GI10}
\]
For a singleton with weight \(w\), \(a_0=1,a_1=w^2,a_2=w^4/3\), a useful multiplicity check.

The complete exact expansion is
\[
\phi_H(h)^2=
\frac1{Z(H)^2}\sum_{\mathcal P\text{ partition of }H}
\prod_{K\in\mathcal P}\left[\sum_{r\ge0}a_r(K)h^{2r}\right].
\tag{GI11}
\]
For nonnegative \(h\), regrouping follows from Tonelli. Coefficients also follow from finite-order Taylor expansion. Each unmarked exterior partition remains \(Z(H\setminus\bigcup K_i)^2\).

Set \(z=h^2\), and retain only \(r=0,1\) in every component. The resulting polynomial is
\[
\begin{split}
P_H(z)
&=\frac1{Z(H)^2}
\sum_{m\ge0}\frac{z^m}{m!}
\sum_{K_1,\ldots,K_m\ {
m disj}}
\prod_i a_1(K_i)Z(D_m)^2\\
&=\boxed{\sum_{m\ge0}\frac{(Vz)^m}{m!}T_m}.
\end{split}
\tag{GI12}
\]
The \(m=0\) term is one. There are at most as many marked components as positive source sites. This is a global positive regrouping; no comparison is made separately for a fixed retained current union.

Define the single-component global activities
\[
\mathcal A_r(H)=\frac1{Z(H)^2}\sum_{K\ne\varnothing}a_r(K)Z(H\setminus K)^2.
\tag{GI13}
\]
Then \(\mathcal A_1(H)=V\). Write \(C_m=[z^m]\phi_H(\sqrt z)^2\), \(B_m=[z^m]P_H(z)\), and \(R_m=C_m-B_m\ge0\). At order two the only omitted possibility is a single four-leg component, so
\[
\begin{split}
\mathcal A_2(H)=R_2
&=\left(\frac{E M_H^4}{12}+\frac{V^2}{4}\right)
-\frac{V^2}{2}(1-\delta)\\
&=\boxed{\frac{D_H}{6}=\frac{\delta V^2}{3}}.
\end{split}
\tag{GI14}
\]
This identifies a new convenient normalization of the positive quartic component activity. For \(r>2\), \(\mathcal A_r\) is not identified with an ordinary spin cumulant.

## 4. Activity contraction and the history bound

For every \(r\ge1\), GI4 and GI13 give the exact exchange
\[
\begin{split}
E_{Q_{w,H}}\mathcal A_r(H\setminus K)
&=\frac1{VZ(H)^2}
\sum_{K,L\ {
m disj}}a_1(K)a_r(L)Z(H\setminus(K\cup L))^2\\
&=\sum_L\frac{a_r(L)Z(H\setminus L)^2}{Z(H)^2}
\frac{V_{H\setminus L}}V
\le\mathcal A_r(H).
\end{split}
\tag{GI15}
\]
Thus every positive activity \(\mathcal A_r(D_i)\) is an annealed supermartingale along the actual deletion process. In particular, GI14 reproves \(E[D_{D_{i+1}}\mid\mathcal F_i]\le D_{D_i}\) with its exact source and denominator. It asserts no pointwise domain monotonicity of \(D_D\).

The one-deletion identity gives
\[
E[J_i\mid\mathcal F_i]=\frac{D_{D_i}}{2V_{D_i}V},\qquad
E[v_iJ_i]=\frac{E D_{D_i}}{2V^2}\le\delta.
\tag{GI16}
\]
All expressions are zero after extinction; the first quotient is used only before it. Since \(A_m\) contains \(v_i\) for \(1\le i\le m-1\), while \(A_m\le1=v_0\),
\[
\begin{split}
T_m-T_{m+1}
&=E[A_m(1-v_m)]
=\sum_{i=0}^{m-1}E[A_mJ_i]\\
&\le\sum_{i=0}^{m-1}E[v_iJ_i]\le m\delta.
\end{split}
\tag{GI17}
\]
Dropping the other nonnegative factors of \(A_m\) is legitimate before conditioning on \(\mathcal F_i\); no future component is treated as predictable. Summation from \(T_1=1\) proves
\[
\boxed{\quad 0\le1-T_m\le\min\{1,{m\choose2}\delta\}.\quad}
\tag{GI18}
\]
The constant at \(m=2\) is exact. Using only the earlier \(E(1-v_j)\le2j\delta\) and a union bound would lose a factor of two. The accepted factors provide the additional predictable \(v_i\) needed to cancel the changing variance denominator.

If \(T_m>0\), the normalized law \(\widehat\Sigma_m=\Sigma_m/T_m\) is exactly exchangeable and
\[
\boxed{\|\mathsf P_m-\widehat\Sigma_m\|_{\rm TV}\le1-T_m.}
\tag{GI19}
\]
Indeed the two probabilities share the submeasure \(\Sigma_m\), because \(0\le A_m\le1\) and \(T_m\le1\). Therefore for any permutation \(\pi\),
\[
\|\mathsf P_m-\pi_\ast\mathsf P_m\|_{\rm TV}
\le2(1-T_m)\le m(m-1)\delta.
\tag{GI20}
\]
These statements concern whole components with their marks. They are not independence statements.

## 5. Joint transfer of the actual source endpoints

Let \(\eta_m\) be the endpoint-pair marginal of \(\Sigma_m\). It is a submeasure of the actual endpoint-sequence law. It is also a submeasure of \(p_H^{\otimes m}\):
\[
\boxed{\eta_m\le p_H^{\otimes m}.}
\tag{GI21}
\]
To see the latter pointwise, fix an ordered sequence \((a_i,b_i)_{i\le m}\) with positive original pair mass. At each surviving step retain the fixed-pair component law \(Q_{D_{i-1}}^{a_i,b_i}\), independent of the source averaging. The factors \(v_{i-1}\) in the acceptance cancel every \(V_{D_{i-1}}\) except the original \(V\). Relative to \(p_H^{\otimes m}\), the remaining density is exactly
\[
f_m(\boldsymbol a,\boldsymbol b)
=E_{\text{successive fixed-pair components}}
\prod_{i=1}^m\frac{G_{D_{i-1}}(a_i,b_i)}{G_H(a_i,b_i)}
\in[0,1].
\tag{GI22}
\]
A zero numerator terminates this fixed-pair subprobability with weight zero. The first ratio is one. Every later ratio lies in \([0,1]\) by GKS, including deletion of a mark. This proves domination without assigning independence to the components.

The two endpoint probabilities therefore share a submeasure of mass \(T_m\). With the cemetery included in the endpoint state space,
\[
\boxed{\quad
\left\|\operatorname{Law}_{\mathsf P_m}((a_i,b_i)_{i\le m})
-p_H^{\otimes m}\right\|_{\rm TV}
\le1-T_m\le {m\choose2}\delta.
\quad}
\tag{GI23}
\]
Consequently every bounded endpoint event can be moved between these laws with this additive error. For a signed test \(F\), the expectation error is at most \(2\|F\|_\infty{m\choose2}\delta\). The endpoint source is the original \(w_aw_bG_H(a,b)/V\), not uniform roots, a new compact source, or IIC endpoints.

For \(m=2\), \(f_2\) is exactly the physical two-current nonconnection probability for the prescribed pairs, by the finite complete-component switching identity. For \(m\ge3\), it is the sequential density in GI22; it must not be renamed the avoidance probability of \(m\) independent sourced currents. For example, on a three-vertex path, fix three repeated pairs at its three different vertices. Requiring the three retained components to be singleton gives \(f_3=Z(H)^{-2}\). Three independent vacuum currents avoid joining these marked vertices only when all three vanish, of probability \(Z(H)^{-3}\). These differ whenever a path edge has positive coupling.

## 6. A uniform bound on every crowded ghost sector

The ordinary zero-field Gaussian pairing bound gives
\[
0\le C_m\le\frac{V^m}{m!}.
\tag{GI24}
\]
One direct derivation applies that bound to \(M^{(1)}+M^{(2)}\) on the disjoint union of two independent copies of \(H\), whose variance is \(2V\). For completeness, the ordinary pairing recursion follows by summing the finite switching identity
\(G(x,y)S_{A\setminus\{x,y\}}=S_A P^{A,0}(x\leftrightarrow y)\)
over \(y\ne x\), because the component of a source contains another source. Induction gives the pairing envelope. Repeated labels can be canceled first and their equal-site Gaussian pairs retained. This uses neither the withdrawn actual-spectator upper bound nor a high-order cumulant sign assertion.

Combining GI12, GI18, GI24 and positivity coefficient by coefficient gives, for every integer \(m\ge2\),
\[
\boxed{\quad
0\le\mathcal A_m(H)\le R_m
\le\frac{V^m}{m!}(1-T_m)
\le\frac{\delta V^m}{2(m-2)!}.
\quad}
\tag{GI25}
\]
The first inequality identifies the configurations with exactly one \(2m\)-leg component and all other components unmarked as a subset of the omitted positive configurations. This is a scalar, same-source global bound. It does not give a pointwise retained-union inequality or an arbitrary mixed positive-measure cumulant comparison.

Writing \(t=Vh^2\ge0\), summation yields
\[
\boxed{\quad
0\le\phi_H(h)^2-P_H(h^2)
\le\tfrac12\delta t^2e^t,\qquad
0\le e^t-P_H(h^2)\le\tfrac12\delta t^2e^t.
\quad}
\tag{GI26}
\]
In the actual two-current ghost experiment of GI8, let \(E_{\ge4}\) denote the event that, after deleting the ghost, some complete internal component has at least four ghost legs. Then
\[
P_h(E_{\ge4})
=1-\frac{P_H(h^2)}{\phi_H(h)^2}
\le \min\{1,\tfrac12\delta t^2\},
\tag{GI27}
\]
Indeed GI24 gives \(\phi_H(h)^2\le e^t\), so the displayed probability is at most \(1-e^{-t}P_H(h^2)\), which GI26 bounds by \(\delta t^2/2\). This avoids a loss from dividing the crowded weight by the weaker lower bound one.

Conditional on \(E_{\ge4}^c\), the number of marked components has probability mass proportional to \(t^mT_m/m!\). Its distance from a Poisson variable of mean \(t\) is at most
\[
1-e^{-t}P_H(h^2)\le\tfrac12\delta t^2.
\tag{GI28}
\]
To verify the first inequality, the unnormalized masses \(e^{-t}t^mT_m/m!\) are a common subprobability of the Poisson law and the stated conditional law. Conditional on this number \(m\), the ordered complete components have the accepted law GI6. Thus the \(W_m^2\) geometry remains present even when the count approaches Poisson and its source endpoints approach independence.

There is a stronger joint statement for the entire actual ghost experiment. If a crowded component occurs, record a cemetery symbol. Otherwise, uniformly order the \(m\) two-leg components and retain their ordered source endpoint pairs. Both legs of a two-leg component belong to the same current; regard this current as sourced and the other as vacuum inside that component. For different endpoint vertices, choose either order with probability one half; coincident legs have their single repeated order. The color choices and the factorial for coincident legs are exactly the cancellations in GI10. The uncrowded endpoint submeasure at count \(m\) is therefore
\[
\frac{t^m}{m!\,\phi_H(h)^2}\,\eta_m.
\]
Compare this full record with a Poisson count of mean \(t\), followed by independent pairs of law \(p_H\), and with no cemetery mass. On its count-\(m\) sector,
\[
\nu_m=\frac{e^{-t}t^m}{m!}\,\eta_m
\]
is dominated by the actual record law because \(\phi_H(h)^2\le e^t\), and by the marked Poisson law because of GI21. Its total mass is \(e^{-t}P_H(h^2)\). Thus
\[
\boxed{\quad
\left\|\operatorname{Law}(\text{actual ghost record})
-\operatorname{MarkedPoisson}(t,p_H)\right\|_{\rm TV}
\le\min\{1,\tfrac12\delta t^2\}.
\quad}
\tag{GI28a}
\]
There is a single common subprobability, hence no additional factor two. For \(t=0\), both records are the empty record. The comparison concerns count and endpoint marks, with crowding sent to the cemetery; it does not replace complete component geometry by an independent process or assert convergence of any posterior sigma-field.

## 7. Why a termwise intrinsic Cauchy estimate still fails

A tempting local replacement for the global bound would be
\(a_1(K)^2\le C a_0(K)a_2(K)\).
It fails even at a fixed positive edge coupling on paths. Let \(K\) be a path of length \(L\ge1\), put source weight one at its two endpoints and zero elsewhere, and write \(s=\sinh k,c=\cosh k\). Direct parity summation, with the union connected across every path edge, gives
\[
a_0=s^{2L},\qquad
a_1=2s^{2L}+2(sc)^L,\qquad
a_2=\tfrac43 a_1.
\tag{GI29}
\]
Indeed its ghost generating activity is
\[
s^{2L}(\cosh^4h+\sinh^4h)
+2(sc)^L\cosh^2h\sinh^2h.
\]
The three terms correspond to both currents having no internal endpoint sources, both having the two endpoint sources, or just one having them. Therefore
\[
\boxed{\frac{a_1^2}{a_0a_2}
=\frac32\bigl[1+\coth(k)^L\bigr]\longrightarrow\infty.}
\tag{GI30}
\]
This holds for each fixed \(k>0\), including \(k=\beta_c\), on degree-two subgraphs of the cubic lattice. It is not a counterexample on the full prescribed critical state or its full Gaussian source. It excludes a dimension-independent termwise estimate of this specified type. The proof explains the failure: a singly sourced path has a single odd-current factor per edge, while its unmarked connected counterpart pays two even-current factors.

The global activity contraction GI15 and the bounds GI25–GI28 survive this counterexample because they sum all complete components with their true exterior weights. No bound for the forum's separately defined retained-cover quantity \(C\) follows without a further map of that quantity to these particular activities.

## 8. Actual source, dimension and the remaining input

For every fixed real \(N\ge1\), take the complete Gaussian \(w_N(x)=e^{-|x|^2/(2N^2)}\), restrict it only to finite free outer boxes, and apply every finite statement above. The source, \(V_{N,H}\) and \(\delta_{N,H}\) are those of the original model. At fixed \(N\), their spin moments and MGFs converge as \(H\uparrow\mathbb Z^3\), because \(w_N\in\ell^1\). Moreover \(p_{N,H}\to p_N\) in total variation by nonnegativity and convergence of \(V_{N,H}\); finite products converge in total variation too.

Accordingly GI23 yields the unambiguous ordered-limit statement
\[
\limsup_{H\uparrow\mathbb Z^3}
\left\|\operatorname{Law}_{\mathsf P_{m,N,H}}(\text{endpoint pairs})
-p_N^{\otimes m}\right\|_{\rm TV}
\le {m\choose2}\delta_N.
\tag{GI31}
\]
No infinite-domain whole deletion history is needed or constructed. Along a hypothetical branch \(\delta_{N_j}\to0\), choose any finite integer \(m_j\) at each scale with \(m_j^2\delta_{N_j}\to0\), and exhaust \(H\) first. Then the error in GI31 vanishes. The finite-volume exchangeability distance and ghost-sector bounds admit the same ordered interpretation. This is not an interchange of a growing horizon with an unconstructed infinite-volume process.

These facts locate a real remaining geometric issue. In three dimensions, mere connectedness and an arbitrary fixed finite pairing of distinct macroscopic endpoints do not force two components to meet. In any open cube containing these endpoints, construct polygonal arcs successively. A finite union of arcs has dimension one; a generic intermediate point gives two segments avoiding all previous arcs and all other endpoints, since the excluded intermediate points lie in finitely many sets of dimension at most two. Each resulting arc can be chosen simple. Finitely many disjoint compact arcs have positive mutual distance and positive distance from the cube boundary. Their thin disjoint tubular neighborhoods therefore contain nearest-neighbor lattice paths between the corresponding rounded endpoints for all sufficiently fine meshes. Taking odd count one on each prescribed path in its sourced current and all other local counts zero realizes complete components with positive finite-current weight.

This is only a support statement. The weights of those thin paths can become extremely small; it does not describe a typical critical component. It shows why approximate endpoint independence plus disjointness gives no three-dimensional topological contradiction. The planar alternating-boundary-endpoint argument requires paths confined to the plane and its boundary ordering, precisely the sort of dimensional premise recorded in [planar-method.md](planar-method.md).

The new finite quantitative target can now be posed without changing the source: a positive-probability geometric obstruction to these approximately independent endpoint realizations, or an actual crowded ghost sector of positive probability at one fixed \(t=Vh^2\), would force a positive \(\delta\). The latter requires a lower probability estimate in the actual ghost experiment; the expansion alone supplies upper estimates only. Neither the Green majorant, the scalar plane budget, nor the fixed-root augmented overlap supplies that lower bound. The original fixed power, all-mesh law, non-Gaussian amplitude and full conformal covariance remain unproved.

## 9. Verification and provenance

The [exact checker](../check/green_interaction_transfer.py) and its [result](../check/green-interaction-transfer-result.json) enumerate complete internal current supports and sum all internal integer multiplicities into zero, positive-even and odd edge states. Ghost coefficients through six legs are computed by finite Taylor convolution with their factorials; this is exact for the requested coefficients, not a current cutoff. Spin MGFs and moments are evaluated independently from the finite spin sum. The checker targets the factors in GI10, GI14, GI15, the polynomial GI12, the bound GI18, the endpoint submeasure GI21, and the fixed-coupling path calibration GI29–GI30. Its numerical counts and review status are recorded in the result, with no claim of a critical-scale estimate.

The primary current expansion, switching lemma and complete-component factorization were reopened in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (3.3)–(3.7), (3.11), and Lemma A.1 with its proof. The ordinary pairing recursion was additionally read in own [gaussian-detection-repair.md, §4](gaussian-detection-repair.md) and [review-boundary-observation-clock.md, §5](review-boundary-observation-clock.md). The withdrawn literal actual-spectator strengthening of (6.44) is not used. The ghost expansion, global activity hierarchy, accepted-history estimate, joint endpoint submeasure and the path counterexample are proved in this note; source audit details are retained with the batch record.

During the non-author review, root identified the sharper normalization in GI27 and the joint common-subprobability construction GI28a. The author independently recomputed the ghost color, repeated-leg factorial, uniform component ordering and both measure dominations before adopting that extension. Earlier weaker bounds with an extra exponential factor are superseded by GI27.
