# P23: terminal finite-island payment and a critical singleton bridge obstruction

2026-10-08 UTC. Unit: Ising 3.3.1. Author-stage scratch manuscript by `p23_island`; no repository file has been edited. This manuscript is a contributor derivation awaiting whole-manuscript nonauthor review. The original non-Gaussian conformal scaling-limit target and O1–O5 remain open.

The positive result is a quantitative payment for **ordinary original-source mass on entire terminal residual components** whose spins remain at bounded graph distance from the actual active pool. Component orthogonality changes the resulting deficit bound from a squared-mass estimate to a linear-mass estimate. The proof retains isolated spins and genuine queried padding. It does not pay the P22 source-normalized extinction clock.

The accompanying obstruction is inside the actual three-dimensional critical experiment: a legal initial prefix leaves a singleton behind a remaining-graph bridge, yet the two source-response losses have an unbounded ratio as the other physical mark recedes. The original mean of this explicitly specified initial prefix family can nevertheless be summed exactly and is at most \(4\|w\|_2^2/V\). The large local ratio therefore does not give a macroscopic counterexample.

## 1. Original experiment and the mass being tested

Use precisely the original one-pair NS law of [SP](single-stop-prediction-budget.md). In a connected finite free zero-field graph, choose ordered physical marks with mass \(w_aw_bG(a,b)/V\), sample the sourced and vacuum currents, and query both parities at the first charged vertex and its first unread incident edge until both original residual boundaries vanish. Retain all repeated marks and assume \(0\ne w\ge0\). Couplings on present edges are \(J>0\), \(t=\tanh J\in(0,1)\), and \(p=t^2\). Write

\[
F_G(x)=\sum_yw_yG_G(x,y),\quad V=\sum_xw_xF_G(x),\quad
\delta=-\kappa_4(M_w)/(2V^2),\quad
\rho_G(x)=w_xF_G(x)/V.
\tag{FI1}
\]

The stopped record is \(\beta\), its queried edge set is \(F_\beta\), its exposed core is \(A_\beta\), its actual edge-deleted graph is \(H_\beta=G\setminus F_\beta\), and

\[
D_\beta=\{x:\deg_{H_\beta}(x)>0\}\cap[A_\beta\cup V(F_\beta)],
\quad \ell_\beta=1-V_{H_\beta}(w)/V,
\quad q_\beta=\mathscr P^+_{H_\beta,w}(D_\beta)/V.
\tag{FI2}
\]

Here \(V(F_\beta)\) denotes edge endpoints. The same symbol \(F_G\) in FI1 denotes an ordinary potential, not an edge set. The cone energy is

\[
\mathscr P^+_{H,w}(D)=\sup_{a\ge0,\ \operatorname{supp}a\subseteq D,\ a\ne0}
\frac{C_H(w,a)^2}{V_H(a)},
\]

with value zero for an empty cone. The adopted SP budget, including its isolated observed-spin term, is

\[
\delta\ge E_\mu\ell_\beta+
E_\mu E_\xi\frac{\sum_{z\in T_{\beta,\xi}:\deg_H(z)=0}w_z^2}{V}
+pE_\mu q_\beta.
\tag{FI3}
\]

For the critical result, \(G=\mathbb Z^3\), \(J=\beta_c\) is the actual critical coupling, and \(w=w_L(x)=e^{-|x|_2^2/(2L^2)}\) for every fixed real \(L>0\). SP and [KS](killed-source-critical-passage.md) supply this law and budget, including an almost surely finite queried trace. Every spin coefficient and normalizer remains the original one.

For a record-dependent set \(S_\beta\), the observable \(\rho_G(S_\beta)=\sum_{x\in S_\beta}\rho_G(x)\) means: first draw the original NS record, then test its random set against the **fixed original marginal** \(\rho_G\). Equivalently, it is the conditional probability that an auxiliary independent first physical mark with this marginal falls in \(S_\beta\). It is not the conditional or unconditional probability that the actual mark \(a\) which helped create \(S_\beta\) lies in that set. The auxiliary interpretation introduces no new law into \(q_\beta\), \(\ell_\beta\), or the experiment.

## 2. Orthogonal component capture

Fix a stopped record and let \(C\) run through connected components of \(H=H_\beta\). Put \(w_C=w\mathbf1_C\), \(V_C=V_H(w_C)\), and \(D_C=D_\beta\cap C\). Distinct component spin blocks are orthogonal under the zero-field free law. Thus

\[
\boxed{\mathscr P^+_{H,w}(D_\beta)
=\sum_C\mathscr P^+_{C,w_C}(D_C).}
\tag{FI4}
\]

Only finitely many \(D_C\)'s are nonempty because the record is finite. To prove FI4, write \(a=\sum_Ca_C\), \(c_C=C_H(w_C,a_C)\ge0\), and \(e_C=V_H(a_C)\ge0\). Then \(C_H(w,a)=\sum_Cc_C\) and \(V_H(a)=\sum_Ce_C\), so Cauchy–Schwarz gives

\[
\frac{(\sum_Cc_C)^2}{\sum_Ce_C}\le\sum_C\frac{c_C^2}{e_C}
\le\sum_C\mathscr P^+_{C,w_C}(D_C).
\]

Zero vectors contribute zero. Conversely, choose a maximizing ray in each nonzero finite-dimensional cone and rescale its vector by \(c_C/e_C\ge0\). On each rescaled component its covariance and variance both equal \(c_C^2/e_C\), so the combined ratio is the sum. Approximation by near-maximizers gives the same conclusion if attainment has not been invoked. No conditional spin law from a different current experiment is used.

For a finite nonisolated component \(C\), define its **retained depth to the actual active pool** by

\[
d_\beta(C)=\max_{x\in C}\operatorname{dist}_{H}(x,D_C),
\tag{FI5}
\]

with \(d_\beta(C)=\infty\) if \(D_C=\varnothing\). This is a distance along the surviving edges. Neither Euclidean distance nor distance through previously queried edges substitutes for it.

Suppose \(d_\beta(C)\le r\). Choose deterministically for each \(x\in C\) an anchor \(z_x\in D_C\) reached by at most \(r\) surviving edges. The nonnegative boundary vector

\[
a_C(z)=\sum_{x:z_x=z}w_xG_C(x,z_x)
\tag{FI6}
\]

is legal and is read solely from the parity record and its actual residual covariance. The one-sided form of the already proved P20 RG1–RG3 transport gives

\[
V_C(a_C)\le V_C,
\qquad C_C(w_C,a_C)\ge t^{2r}V_C.
\tag{FI7}
\]

For completeness, the first inequality follows termwise from two applications of GKS:

\[
G_C(x,z_x)G_C(z_x,z_y)G_C(z_y,y)\le G_C(x,y).
\]

For the second, \(G_C(y,z_x)\ge G_C(y,x)G_C(x,z_x)\), while path GKS gives \(G_C(x,z_x)\ge t^r\). Summing with \(w_xw_y\ge0\) proves FI7. Hence

\[
\boxed{q_\beta\ge t^{4r}
\sum_{\substack{C\text{ finite, nonisolated}\\d_\beta(C)\le r}}V_C/V.}
\tag{FI8}
\]

The transport mechanism is inherited from `ns-residual-positive-transport.md`, read in full here. The new use is one-sided transport of an entire component and FI4, rather than a new claim for the P20 two-port experiment.

## 3. The terminal finite-island payment

Let \(S_r(\beta)\) be the union of the nonisolated finite components in FI8 and all isolated vertices created by the queried deletions. On the prescribed lattice every initial vertex has degree six. Therefore an isolated terminal vertex \(z\) has an incident queried edge. SP3 says that each queried edge touches the exposed core. If \(z\in A_\beta\), then \(z\in T_{\beta,\xi}\) surely. If \(z\notin A_\beta\), choose a queried edge joining \(z\) to the core. Its two revealed parities are zero, for otherwise \(z\) already belongs to the exposed core. Its genuine independent union padding is positive with probability \(p\), and that event puts \(z\) in the padded core. Thus

\[
E_\xi\sum_{\substack{z\in T_{\beta,\xi}\\\deg_H(z)=0}}w_z^2
\ge p\sum_{\deg_H(z)=0}w_z^2.
\tag{FI9}
\]

Linearity of expectation suffices here; no assertion of independent membership of all the isolated vertices is needed. For a finite-graph version, include in \(S_r\) only isolated vertices already in the core or incident to the queried set. This avoids importing a pre-existing isolated vertex with no available queried anchor.

Write \(Q_r(\beta)=\sum_{C\subseteq S_r}V_C/V\), counting an isolated component's variance as \(w_z^2\). FI3, FI8 and FI9 yield

\[
\delta\ge E_\mu\ell_\beta+p t^{4r}E_\mu Q_r.
\tag{FI10}
\]

The entire-component condition now matters. For any union \(S\) of terminal components,

\[
\begin{aligned}
V\rho_G(S)-\sum_{C\subseteq S}V_C
&=\sum_{x\in S,y}w_xw_y[G_G(x,y)-G_H(x,y)]\\
&\le V-V_H(w)=V\ell_\beta.
\end{aligned}
\tag{FI11}
\]

The equality uses that \(G_H(x,y)=0\) between different components. The inequality uses entrywise GKS monotonicity, not Loewner monotonicity or a random-source stability theorem. Combining FI10–FI11 proves the quantitative theorem

\[
\boxed{E_{\mu_L}\rho_G(S_r(\beta))
\le \frac{\delta_L}{p t^{4r}}
\quad\text{for every fixed real }L>0\text{ and integer }r\ge0.}
\tag{FI12}
\]

Equivalently, a scale-uniform positive original mean of the fixed-source mass on these actual terminal finite components would be a sufficient fourth-deficit certificate. Such a positive mean is **not** proved here.

This linear-in-\(\delta\) estimate is stronger than the generic squared-coverage certificate because the transported source fills entire mutually orthogonal residual components. The statement cannot be extended to an arbitrary subset by dropping its covariance with the rest of its component.

There is a direct logarithmic-depth consequence. If \(0<\delta_L<1\), fix \(0<\varepsilon<1\) and choose any deterministic integer

\[
0\le r_L\le\frac{1-\varepsilon}{4|\log t|}\log(1/\delta_L).
\]

Then \(E_\mu\rho_G(S_{r_L})\le\delta_L^{\varepsilon}/p\). Along a vanishing-deficit sequence the fixed-source mass in this retained-depth class vanishes. This is not a Euclidean-radius conclusion, a bound on actual mark membership, or payment of the source-normalized P22 clock.

## 4. Disjoint first-detachment islands and ordinary cut charge

Deleting a finite edge set from \(\mathbb Z^3\) leaves exactly one infinite component: outside a cube containing every deleted edge the lattice is connected, and every infinite component meets that exterior. During the finite NS trace, record only bridges queried in the currently infinite component. Such a bridge detaches a finite component \(U_i\). The \(U_i\)'s are pairwise disjoint: later queries in the infinite component cannot reach an earlier detached component. Their union is exactly the set of vertices lying in finite terminal components. Later bridges inside an already finite component may fragment \(U_i\), but do not create a new first-detachment island.

For each \(U_i\), all original lattice boundary edges have been queried by its detachment, so \(\partial_EU_i\subseteq F_\beta\). In the final \(H_\beta\), every \(U_i\) is a union of whole components. Define

\[
\nu_G(U)=\sum_{x\in U}w_xF_G(x),\qquad
Q_G(U)=\sum_{x\in U,y\notin U}w_xw_yG_G(x,y)
=\nu_G(U)-V_G(w\mathbf1_U).
\]

An ordered pair \((x,y)\) occurs in at most one of the sums \(Q_G(U_i)\). Since its residual correlation is zero there,

\[
\boxed{\sum_i Q_G(U_i)\le V\ell_\beta.}
\tag{FI13}
\]

This also holds for any record-chosen subcollection. For one island alone \(2Q_G(U_i)\le V\ell_\beta\), but this extra factor two cannot be put in front of the full sum, because cross pairs between two distinct islands would then be counted twice.

For the original Gaussian source, evenness and translation invariance give

\[
F_G(x)=w_L(x)\sum_zG_G(0,z)w_L(z)
\cosh(x\cdot z/L^2)\ge w_L(x)F_G(0).
\tag{FI14}
\]

Consequently, for every finite \(U\),

\[
V_G(w\mathbf1_U)\le\Big(\sum_{x\in U}w_x\Big)^2
\le |U|\sum_{x\in U}w_x^2
\le\frac{|U|}{F_G(0)}\nu_G(U).
\]

For \(0<\theta<1\), let \(S^{\rm small}_\theta(\beta)\) be the union of first-detachment islands with \( |U_i|\le\theta F_G(0)\). FI13 therefore gives another exact ordinary-source bound:

\[
\boxed{E_\mu\rho_G(S^{\rm small}_\theta)
\le \frac{\delta_L}{1-\theta}.}
\tag{FI15}
\]

This bound uses only the cut charge, not cone capture. Its threshold is cardinality measured against the original window potential \(F_G(0)\), not a macroscopic volume or a source-response normalizer. It remains subject to the independent-marginal interpretation after FI3.

Three-dimensional isoperimetry gives complementary geometry. For finite \(U\subset\mathbb Z^3\), let \(\pi_iU\) be its projection orthogonal to coordinate \(i\). Each nonempty coordinate fiber has at least two boundary edges, so \( |\partial_EU|\ge2\sum_i|\pi_iU|\). The discrete projection inequality \( |U|^2\le\prod_i|\pi_iU|\) follows from Cauchy–Schwarz twice applied to the three projection indicators; AM–GM then yields \( |\partial_EU|\ge6|U|^{2/3}\). Since an edge belongs to at most two of the disjoint islands' boundaries,

\[
\sum_i|U_i|^{2/3}\le |F_\beta|/3\le2|A_\beta|.
\tag{FI16}
\]

A localized expectation avoids assuming a moment of the entire critical core. Let \(B_R=[-R,R]^3\cap\mathbb Z^3\). For the subcollection \(U_i\subseteq B_R\), every boundary edge has both endpoints in \(B_{R+1}\), and each queried boundary edge touches \(A_\beta\cap B_{R+1}\). Thus the complete-component one-visit identity already adopted in EP3 gives

\[
\boxed{E_\mu\sum_{i:U_i\subseteq B_R}|U_i|^{2/3}
\le \frac2V\sum_{z\in B_{R+1}}F_G(z)^2.}
\tag{FI17}
\]

The inclusion used is \(A_\beta\subseteq K\), with \(K\) the complete component of the same original sourced-plus-vacuum currents and \(P(z\in K)=F_G(z)^2/V\). No lower active-pool visitation bound is inferred. FI16–FI17 control ordinary geometry and cannot upper-bound the P22 source-inserted potentials.

There is a stronger **boundary-size cut payment** using the already adopted critical pointwise infrared/MMS bound \(G_G(x,y)\le C_{\rm IR}/(1+|x-y|_\infty)\), whose inherited scope is recorded in P20 RG14. For any set of \(m\ge1\) lattice vertices and any \(x\), split its correlation row at radius \(m^{1/3}\). The inner cubic shells contribute at most \(Cm^{2/3}\), and the at most \(m\) exterior sites contribute at most \(Cm/m^{1/3}\). Thus the largest row sum is at most \(C m^{2/3}\). Applying \(2w_xw_y\le w_x^2+w_y^2\), then the isoperimetric bound above, gives a fixed finite constant \(C_\partial\) such that

\[
V_G(w\mathbf1_U)
\le C m^{2/3}\sum_{x\in U}w_x^2
\le C_\partial|\partial_EU|\sum_{x\in U}w_x^2
\le \frac{C_\partial|\partial_EU|}{F_G(0)}\nu_G(U).
\tag{FI17a}
\]

The last step uses the exact full Gaussian comparison FI14. Since \(Q_G(U_i)\ge0\), FI13 now yields

\[
\boxed{E_\mu\sum_i
\left(1-\frac{C_\partial|\partial_EU_i|}{F_G(0)}\right)_+
\rho_G(U_i)\le\delta_L.}
\tag{FI17b}
\]

In particular the original fixed-marginal mass of the union of first-detachment islands with boundary at most \(\theta F_G(0)/C_\partial\) is at most \(\delta_L/(1-\theta)\), for every \(0<\theta<1\). This strengthens FI15 from an island-volume threshold to a boundary threshold. A useful weaker version, valid for every deterministic \(A\ge0\) without a smallness restriction, is

\[
E_\mu\rho_G\!\left(\bigcup_{i:\,|\partial_EU_i|\le A}U_i\right)
\le\delta_L+C_\partial A/F_G(0).
\tag{FI17c}
\]

For FI17c, sum the first inequality in FI17a over the disjoint selected islands, use the global bound \(\sum_i\sum_{x\in U_i}w_x^2\le\|w\|_2^2\), and use \(V\ge F_G(0)\|w\|_2^2\). Root contributed the cut-plus-isoperimetry/infrared route to this boundary estimate after reviewing the first draft; the author then retained the relative weighting in its stronger FI17b form. No bound on the source-normalized extinction measure follows from FI17b or FI17c.

## 5. A singleton bridge with unbounded response ratio at criticality

Fix a valid deterministic vertex order having \(0\) as its first vertex. Choose the last incident edge in the fixed edge order at \(0\) to be \(e=0v\). For physical pair \((0,b)\), \(b\ne0\), consider the event \(E_0\) that both parities are zero on the first five edges queried at \(0\). Residual charges are still \((\{0,b\},\varnothing)\), so the sixth edge really is queried next. Every intermediate source is feasible; this is a positive-probability original prefix.

Let \(W=\mathbb Z^3\setminus\{0\}\), with all original couplings on its induced edges. Immediately before the sixth query, the remaining graph is \(W\) with the one pendant vertex \(0\) attached to \(v\). The bridge cuts \(U=\{0\}\). Its entire lattice boundary has six edges, five already queried. By SE11,

\[
\mathcal L_1=\frac2t\,w_0\frac{F_W(b)}{G_W(v,b)},\qquad
\mathcal L_2=\Delta=2t\,w_0F_W(v),\qquad
\frac{\mathcal L_1}{\mathcal L_2}
=t^{-2}\frac{F_W(b)}{G_W(v,b)F_W(v)}.
\tag{FI18}
\]

The equality \(\mathcal L_2=\Delta\) is valid here because this particular initial prefix has not created second-color residual sources. It is not asserted at later arbitrary bridges. After the sixth query \(0\) is an isolated terminal vertex regardless of the rest of the trace.

To compare the two ordinary potentials rigorously, a bounded spin-density tilt alone is insufficient for a multiplicative correlation comparison, because \(\sigma_x\sigma_y\) is signed. Use instead an explicit finite-edge comparison. Start with \(W\) and the single edge \(0v\); correlations of vertices outside \(0\) equal those in \(W\). Each other neighbor \(u\ne v\) is linked to \(v\) by a lattice path in \(W\) of length at most four. Before adding the edge \(0u\), this gives \(G(0,u)\ge t^5\).

For one added edge \(e'=ab\), the exact spin expansion and GKS imply, with \(h=G_H(a,b)>0\),

\[
G_{H+e'}(x,y)=\frac{G_H(x,y)+t\,g_H(x\triangle y\triangle a\triangle b)}{1+th}
\le (1+t/h)G_H(x,y).
\]

The inequality follows by applying GKS to the sets \(x\triangle y\triangle a\triangle b\) and \(a\triangle b\). Add the five remaining edges in sequence. For all \(x,y\ne0\),

\[
c_tG_G(x,y)\le G_W(x,y)\le G_G(x,y),\qquad
c_t=(1+t^{-4})^{-5}>0.
\tag{FI19}
\]

This finite calculation passes through actual free boxes containing the fixed local detours. It requires no scale-uniform source tilt.

Take the original Gaussian with real scale \(L=N\in\mathbb N\) and \(b_N=Ne_1\). The full-lattice Gaussian potential facts proved in EP §4 give \(F_G(v)\le F_G(0)\), \(F_G(b_N)\ge e^{-1/2}F_G(0)\), and \(F_G(0)\ge1\). Hence

\[
\frac{F_W(b_N)}{F_W(v)}
\ge c_t\left[e^{-1/2}-\frac{G_G(0,b_N)}{F_G(0)}\right]
\ge\tfrac12 c_t e^{-1/2}
\]

for all sufficiently large \(N\). Critical continuity/uniqueness, already adopted in KS, implies \(G_G(0,b)\to0\) as \(|b|\to\infty\). One direct justification is to condition \(\sigma_0\) on spins outside a fixed box: its conditional mean is bounded in absolute value by the box's plus-boundary magnetization, which decreases to the zero critical spontaneous magnetization. The same bound applies uniformly to \(G_G(0,b)\) outside the box. By GKS, \(G_W(v,b_N)\le G_G(v,b_N)\to0\). Therefore

\[
\boxed{\mathcal L_1/\mathcal L_2=\mathcal L_1/\Delta\longrightarrow\infty
\quad\text{on these legal critical prefixes with }|U|=1.}
\tag{FI20}
\]

No finite function of \(t\), singleton volume, singleton lattice boundary, or its isolated terminal status can give a uniform same-prefix upper comparison of the first source response with the second response or ordinary bridge loss. This is a critical-lattice obstruction, unlike P22's separate long-path calibration. It does not rule out a properly averaged cumulative payment to the total final active pool, and it does not show that the actual critical capture mean is small.

## 6. Exact original-law payment for this initial prefix family

Let \(z\) be the first charged vertex for a distinct physical pair with other mark \(b\), and let \(v_z\) be its last incident neighbor in the predetermined order. Put \(W_z=\mathbb Z^3\setminus\{z\}\). Define

\[
\zeta_z=P^{\varnothing}\{\eta(e)=0\text{ on all six edges incident to }z\}.
\]

This is a genuine vacuum-parity cylinder probability. In a finite box it equals \(Z_0(W_z)/Z_0(G)\), and the critical value is its fixed-cylinder limit. The even-star expansion gives

\[
\frac1{\sum_{m\ {\rm even}}\binom6m t^m}\le\zeta_z\le1.
\tag{FI21}
\]

In particular the normalizer is positive. Translation invariance makes it independent of \(z\) in the infinite lattice, but this fact is not needed for the bound below.

Let \(E_z\) be the initial five-double-zero prefix. Before the sixth query the first residual partition is \(tZ_{v_z\triangle b}(W_z)\), and the second is \(Z_0(W_z)\). The original pair normalizer therefore cancels exactly, giving for **one ordered orientation**

\[
\mu\{(a,b)=(z,b),E_z\}
=\frac{w_zw_b}{V}\,tG_{W_z}(v_z,b)\zeta_z^2.
\tag{FI22}
\]

The reversed physical orientation has the same mass whenever \(z\) is still the first charged vertex. Multiply by FI18 and divide by the original \(V\). The inverse residual correlation cancels, leaving \(2\zeta_z^2w_z^2w_bF_{W_z}(b)/V^2\) per orientation. If \(z\prec b\) denotes the predetermined vertex order, the entire family's normalized expected first-color extinction is exactly

\[
\mathfrak I(w)=\frac4{V^2}\sum_z\zeta_z^2w_z^2
\sum_{b:z\prec b}w_bF_{W_z}(b)
\le \boxed{\frac{4\|w\|_2^2}{V}}.
\tag{FI23}
\]

The inner sum is at most \(V_{W_z}(w)\le V\). Formula FI23 counts only the sixth query on this specified initial prefix, not every later singleton detachment. The events are organized by the actual initial first charged vertex, so no trajectory contributes through more than one such initial prefix. Repeated physical marks have zero-length traces and contribute zero to this family; they remain present in the full original law.

For the critical Gaussian define \(\chi_L=\sum_{|y|_\infty\le L}G_G(0,y)\). Elementary Gaussian overlap gives, uniformly for large real \(L\),

\[
V_L/\|w_L\|_2^2\ge c\chi_L.
\tag{FI24}
\]

Indeed expand \(V_L=\sum_yG_G(0,y)\sum_xw_L(x)w_L(x+y)\). For \(|y|_\infty\le L\), restricting \(x\) to \(|x|_\infty\le L\) bounds the overlap below by \(cL^3\), whereas \(\|w_L\|_2^2\le CL^3\). Thus \(\mathfrak I(w_L)=O(\chi_L^{-1})\to0\). The already adopted all-scale \(\chi_L\ge cL^{4/3}\) yields the optional coarser rate \(O(L^{-4/3})\); that interpolation is credited to the predecessor and is not a new P23 theorem.

FI20 and FI23 must be read together: large source-normalized pointwise response on a bounded island can coexist with a vanishing explicitly computed original average. FI23 does not extend to the cumulative late bridge clock without another argument.

## 7. Passage, remaining inequality, and actual reading

All finite response, transport and deletion identities above are proved first with genuine free finite graphs and the original sources. The critical use takes fixed real \(L\) and the actual almost surely finite NS record supplied by SP/KS. For a fixed completed record, all its finite components, their ordinary potentials, and their cone trials are actual fixed finite-deletion objects. Bounded retained-depth membership stabilizes in sufficiently large free boxes: it is decided by a finite neighborhood of the finite active pool and an edge exiting that neighborhood witnesses failure. The artificial outer-box component cannot remain within a fixed retained distance of that pool as the outer boundary recedes. Component variances are bounded by \(\|w_L\|_1^2\), and \(\rho_G(S),\ell,q\) by one. Fixed-source localization and then the full Gaussian \(\ell^1\) restoration therefore pass the displayed inequalities. FI13–FI17 may also be derived directly from each actual infinite-lattice finite record, avoiding any interpretation of an artificial finite-box component as a detached island. No uniform localization rate in growing \(L\) or \(r\) is claimed.

The new paid quantity is ordinary original-source marginal mass on terminal components with specified actual retained accessibility. The unpaid comparison is still between P22's source-inserted, unequal-anchor bridge response and such ordinary mass, final legal cone energy, or the original deletion loss. Singleton FI20 prevents suppressing the residual source normalizers by a bound depending only on finite-island geometry. FI23 removes one explicit early-prefix candidate from the macroscopic response budget. Neither fact determines the geometry and energy of the remaining late response.

Fresh repository reading for this derivation: `AGENTS.md` in full; SP, SE, KS, EP, and `ns-residual-positive-transport.md` each in full. The first bundled read was truncated and was not counted as a complete read; all five mathematical notes were subsequently read separately without truncation. `cubic-nonlinear-excess.md` was read only at LF140–194, including its entire §4 and the inherited \(4/3\) interpolation at LF178. The predecessor's primary Duminil-Copin–Panis inequality was not freshly opened by this author; the optional rate retains that existing dependency scope. A filename search found the actual `ns-` prefix after an attempted shorter filename did not exist. No broader repository novelty audit is claimed.

A primary-source orientation check opened Duminil-Copin–Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, author-hosted 2018 PDF, §2.1 and §2.2/Proposition 2.2 at displayed pages 9–11. It confirms the critical finite-set criterion and susceptibility divergence; an attempted arXiv HTML open failed. This supplied a possible weaker \(O(L^{-1})\) route during exploration. Root then identified the already adopted stronger \(4/3\) input, so the fresh DCT check is retained as actual exploratory reading and is not installed as a new main dependency. No full-paper review is claimed.

The island author derived the component payment, the first cut/volume estimate, and the singleton response calculation, with the inherited one-sided RG transport explicitly credited. Root checked the singleton normalization cancellation, identified the optional pre-existing susceptibility rate, contributed the boundary-size cut estimate FI17a/FI17c, and requested an explicit distinction between fixed-marginal random-set mass and actual adaptive-mark membership. The author's relative weighting gives FI17b from that shared boundary input. These are contributor inputs. The infrared estimate retains its existing P20 ancestry; this author did not freshly review its primary paper. A separate reviewer has not participated in these derivations and must review the frozen manuscript. No new or old numerical diagnostic was run, no formal proof assistant result is claimed, and no repository or Git mutation was made by this author.
