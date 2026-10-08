# Concentration of the queried plaquette boundary

Research date: 2026-10-08. The local inactive-interior completion can be used sequentially on disjoint boxes. Under the original four-profile critical law, it gives an exponential moment relating the retained plaquette boundary to the deep query count. The accepted inner-band contact estimate then gives a retained-loss lower bound of order \(\log R/\tau_R\) with probability \(1-O(R^{-2})\), in the original thermal window and at the original staircase.

The subsequent [full-window theorem](query-full-window-cost.md) extends the exponential moment to \(N_{W_R}\) without excluding boundary queries and gives an expectation-level retained-loss floor \(cS(\tau_R)\) for the actual entropy term. Its same-record joint tail does not give a high-probability fraction of \(S\); the probability statement below retains its guaranteed-contact scale.

## Fixed law and local box

Keep the original four fixed source profiles, their endpoint weights and normalization, and the prescribed homogeneous critical free state. Use the complete adaptive charge-stopping rule: each query selects an unqueried edge at a vertex with nonzero exposed residual charge, and the rule stops when all such charges vanish. The policy is a fixed nonanticipating function of its exposed history and, if used, an independent random seed. Queried zero residues remain part of the complete queried set \(F\).

For an edge \(e=\{x,x+\mathbf e_i\}\) in its positive coordinate orientation, retain the box and its internal edges

\[
B_e=x+\{v\in\mathbb Z^3:-1\le v_i\le2,\ -1\le v_j\le1\ (j\ne i)\},
\qquad E_e=E(B_e).
\tag{C1}
\]

There are thirty-six vertices and seventy-five internal edges. Its only interior vertices are the endpoints of \(e\), and its boundary vertices induce a connected graph. Every edge incident to either interior vertex belongs to \(E_e\).

For a finite response window \(W\), let \(S_R\) be the original lattice source support and define

\[
W^{\mathrm{deep}}=\{e\in W:E_e\subseteq W,\ B_e\cap S_R=\varnothing\},
\qquad N_{\mathrm{deep}}=|F\cap W^{\mathrm{deep}}|.
\tag{C2}
\]

Let \(B=B_W^\square(F)\) count the distinct edges \(g\in W\setminus F\) sharing an elementary plaquette with at least one edge of \(F\). Its queried witness need not lie in \(W\). Set

\[
t_c=\tanh\beta_c,\qquad \kappa=\frac{t_c^{150}}{4^{75}}>0,
\qquad
a_\lambda=-\log(1-\kappa+\kappa e^{-\lambda}),\quad\lambda>0.
\tag{C3}
\]

The local completion and geometric boundary facts used below are the finite ones from [query-boundary-resampling.md](../msg/query-boundary-resampling.md). Their conditional use is reconstructed here to specify the additional filtration.

## Disjoint class and conditional product law

Partition central edges into \(J=108\) deterministic classes. First fix the orientation \(i\), then the anchor residue modulo four in direction \(i\) and modulo three in each other direction. There are \(3\cdot4\cdot3\cdot3=108\) classes. Within one class, the vertex boxes \(B_e\) are pairwise disjoint: their coordinate intervals contain respectively four, three, and three consecutive lattice sites, and distinct anchors differ by a nonzero multiple of the corresponding length in at least one coordinate.

First work in a finite free outer box containing all sources and local boxes under consideration. Fix one class \(\mathcal C\subseteq W^{\mathrm{deep}}\). Condition on the original endpoint tuple, the independent policy seed, and every full charged-flow residue outside \(\bigcup_{e\in\mathcal C}E_e\). Edges joining two different vertex boxes are included in this conditioned exterior.

After this conditioning, the internal flows of the boxes are independent. Indeed, the residue weight factors over edges, and each divergence equation contains internal edges of at most one vertex box. The remaining constraints therefore specify a separate forced divergence in each box. The conditional normalizer factors as the product of their finite constrained partition functions. Exterior data of positive probability make every factor feasible.

For each box, its forced internal divergence is supported on its boundary and has total charge zero modulo four. There is no source or exterior incident edge at either interior vertex. The boundary charges can be routed on a fixed spanning tree of the connected boundary graph. Thus at least one feasible internal completion sets every edge incident to the two interior vertices to zero.

Call this inactive-interior event \(A_e\). At least one such completion has weight at least \(t_c^{2\cdot75}\), whereas the sum of the weights of all feasible internal assignments is at most \(4^{75}\). Hence, under the conditional product law,

\[
\mathbb P(A_e\mid\text{conditioned exterior, tuple, seed})\ge\kappa
\quad\text{for every }e\in\mathcal C.
\tag{C4}
\]

The endpoint weight is constant under this conditioning. No modification of the original endpoint mixture is involved.

## Analytical block-reveal filtration

With that exterior fixed, simulate the original query policy. The analysis knows the exterior residues, but the policy continues to receive only its ordinary queried values. Whenever its next query enters a box in \(\mathcal C\) that has not previously been entered, reveal that entire box to the analysis. Resume the policy with its unchanged history rule; future individual queries in that already revealed box simply use the stored values.

Before the next fresh box is revealed, its identity, or the fact that the policy stops without another fresh entry, is determined by the exterior, the seed, the marks, and the previously revealed blocks. Until that next entry all queried residues are among these known data. Thus selecting the next fresh box is predictable for the analytical block filtration. The policy is not allowed to use the analytically revealed but unqueried values in making its choices.

Let \(K\) be the number of boxes entered before complete stopping, and let \(X_j\) indicate \(A_e\) for the \(j\)-th entered box. There are at most \(|\mathcal C|\) stages. Conditional independence and predictability imply

\[
\mathbb P(X_j=1\mid\text{analytical history before the }j\text{-th reveal})
\ge\kappa
\tag{C5}
\]

whenever that stage occurs. Conditioning on earlier success outcomes is harmless because they are functions of already revealed blocks. The terminal number \(K\), however, may depend on those outcomes. No claim that the successes conditional on \(K\) have a binomial law is made.

Put \(Y=\sum_{j=1}^KX_j\). For \(\lambda>0\), the stopped process

\[
Z_k=
\exp\left[a_\lambda(k\wedge K)
-\lambda\sum_{j=1}^{k\wedge K}X_j\right],
\qquad 0\le k\le|\mathcal C|,
\tag{C6}
\]

is a nonnegative supermartingale under the conditional product law. At an active stage its conditional multiplier is at most

\[
e^{a_\lambda}(1-\kappa+\kappa e^{-\lambda})=1,
\]

and after stopping its multiplier is one. Bounded optional stopping therefore gives

\[
\mathbb E\left[e^{a_\lambda K-\lambda Y}
\mid\text{conditioned exterior, tuple, seed}\right]\le1.
\tag{C7}
\]

## From successful boxes to the boundary

On \(A_e\), both interior vertices have zero residual charge at every query prefix. Their original charges vanish, and all incident residues are zero, including any later zero residues queried from neighboring vertices. Neither endpoint can be selected by the policy, so their common central edge is never queried.

An entered successful box therefore contains a queried internal edge and an unqueried central edge. Its internal-edge graph, with adjacency given by a shared elementary plaquette inside the box, is connected. A path from the queried edge to the central edge has a first queried-to-unqueried transition. The latter edge belongs to the retained plaquette boundary and lies in \(E_e\subseteq W\).

Different successful boxes in this class have disjoint internal edge sets, so they supply distinct boundary edges. Consequently

\[
Y\le B_W^\square(F).
\]

Let \(N_{\mathcal C}=|F\cap\mathcal C|\) count queried central edges in this class. Each such edge requires its box to have been entered, so \(N_{\mathcal C}\le K\). Applying these two pointwise comparisons in (C7), then averaging the exterior, proves

\[
\boxed{
\mathbb E\left[e^{a_\lambda N_{\mathcal C}-\lambda B}
\mid\text{original tuple and seed}\right]\le1.}
\tag{C8}
\]

All complete future records are those produced by the unchanged policy. The argument does not retain an old post-entry record while removing any of its query constraints.

## Exponential moment and critical passage

The 108 classes partition \(W^{\mathrm{deep}}\), so their central query counts sum to \(N_{\mathrm{deep}}\). Conditional Hölder applied to (C8) gives

\[
\begin{aligned}
\mathbb E\left[
\exp\left(\frac{a_\lambda}{108}N_{\mathrm{deep}}-\lambda B\right)
\mid\text{tuple and seed}\right]
&=\mathbb E\left[
\prod_{\mathcal C}
\left(e^{a_\lambda N_{\mathcal C}-\lambda B}\right)^{1/108}
\mid\text{tuple and seed}\right]\\
&\le1.
\end{aligned}
\tag{C9}
\]

The distinct classes need not be independent. Their separate conditional moment bounds suffice for Hölder.

At fixed \(R,W,\lambda\), both counts are bounded by \(|W|\), so the exponential in (C9) is a bounded function of the complete record. Pass through the accepted total-variation convergence of complete records. For an independent policy seed, use the product of the converging internal-flow law with that same seed law before applying the record map, as in the accepted resampling passage. This proves on the actual original critical law

\[
\boxed{
\mathbb E_{\zeta_0}
\exp\left[\frac{a_\lambda}{108}N_{\mathrm{deep}}
-\lambda B_W^\square(F)\right]\le1,
\qquad\lambda>0.}
\tag{C10}
\]

The conditional version also survives almost surely: multiply the finite inequality by any bounded nonnegative function of the tuple and seed, pass the bounded joint expectation, and disintegrate. The unconditional form (C10) is sufficient below. Only full finite-volume flows were conditioned on an exterior; no infinite exterior-flow conditional law is assumed.

Set

\[
\theta=\frac{a_1}{216}
=\frac{-\log(1-\kappa+\kappa/e)}{216}>0.
\tag{C11}
\]

On the event \(B_W^\square(F)\le\theta N_{\mathrm{deep}}\) and \(N_{\mathrm{deep}}\ge n\), the exponent in (C10), with \(\lambda=1\), is at least \(\theta n\). Markov's inequality gives the joint lower tail

\[
\boxed{
\mathbb P_{\zeta_0}\left(
B_W^\square(F)\le\theta N_{\mathrm{deep}},\quad
N_{\mathrm{deep}}\ge n\right)
\le e^{-\theta n},\qquad n\ge0.}
\tag{C12}
\]

This is not a binomial assertion conditional on the final query count.

## Original-staircase retained-loss probability

Use precisely the original window \(W_R\), original tangent staircase \(\tau_R\downarrow0\), and auxiliary inner band \(I_R\) from the accepted [inner-band proof](query-retained-cost.md#inner-band-at-the-same-staircase). It establishes, under the original critical complete-record law,

\[
I_R\subseteq W_R^{\mathrm{deep}},\qquad
\mathbb E_{\zeta_0}e^{-\tau_R T_{F,I_R}}\le CR^{-4},
\qquad 0\le T_{F,I_R}\le2N_{I_R}.
\tag{C13}
\]

The inner-band cooling is only the existing auxiliary proof experiment. No target response window, source profile, or staircase is changed here.

Since \(e^{-2\tau_RN_{I_R}}\le e^{-\tau_RT_{F,I_R}}\), the threshold

\[
n_R^*=\frac{\log R}{\tau_R}
\]

satisfies

\[
\mathbb P_{\zeta_0}(N_{\mathrm{deep}}<n_R^*)
\le\mathbb P_{\zeta_0}(N_{I_R}<n_R^*)
\le e^{2\tau_Rn_R^*}CR^{-4}
\le CR^{-2}.
\tag{C14}
\]

If \(B_{W_R}^\square(F)<\theta n_R^*\) while \(N_{\mathrm{deep}}\ge n_R^*\), the event in (C12) occurs. Therefore

\[
\boxed{
\mathbb P_{\zeta_0}\left(
B_{W_R}^\square(F)<\theta\frac{\log R}{\tau_R}\right)
\le CR^{-2}
+\exp\left[-\theta\frac{\log R}{\tau_R}\right]
=O(R^{-2}).}
\tag{C15}
\]

The last estimate uses only \(\tau_R\to0\): eventually \(\theta/\tau_R\ge2\). The threshold can be real; the strict inequality in (C14) and conservative weak event in (C12) avoid an integer-rounding issue.

Finally, the accepted actual plaquette floor and refined observer give

\[
\mathfrak R_{W_R}(F)\ge\mathcal M_{W_R}^{\mathrm{ret}}(F)
\ge c_\square B_{W_R}^\square(F),
\qquad a_c=\frac{t_c}{1-t_c^2},\quad c_\square=2a_c\beta_c^3e^{-40\beta_c}>0.
\]

Consequently

\[
\boxed{
\begin{aligned}
\mathbb P_{\zeta_0}\left(
\mathcal M_{W_R}^{\mathrm{ret}}(F)
<c_\square\theta\frac{\log R}{\tau_R}\right)
&\le CR^{-2}+e^{-\theta\log R/\tau_R},\\
\mathbb P_{\zeta_0}\left(
\mathfrak R_{W_R}(F)
<c_\square\theta\frac{\log R}{\tau_R}\right)
&\le CR^{-2}+e^{-\theta\log R/\tau_R}.
\end{aligned}}
\tag{C16}
\]

## Retained-loss Laplace transfer

There is also a direct Laplace consequence. Put \(a=a_1/108=2\theta\), \(\tau=\tau_R\), and

\[
p_R=\frac{a}{a+2\tau},\qquad q_R=\frac{2\tau}{a+2\tau}.
\]

Then \(p_R+q_R=1\) and \(q_Ra=2\tau p_R\). Since \(N_{\mathrm{deep}}\ge N_{I_R}\), (C13) also bounds \(\mathbb E e^{-2\tau N_{\mathrm{deep}}}\) by \(CR^{-4}\). Hölder and (C10) therefore give

\[
\begin{aligned}
\mathbb E e^{-q_RB}
&=\mathbb E\left[
\left(e^{aN_{\mathrm{deep}}-B}\right)^{q_R}
\left(e^{-2\tau N_{\mathrm{deep}}}\right)^{p_R}\right]\\
&\le (CR^{-4})^{p_R}.
\end{aligned}
\tag{C17}
\]

The same actual retained-loss comparison consequently yields

\[
\boxed{
\mathbb E_{\zeta_0}
e^{-(q_R/c_\square)\mathcal M_{W_R}^{\mathrm{ret}}(F)}
\le(CR^{-4})^{p_R},\qquad
\mathbb E_{\zeta_0}
e^{-(q_R/c_\square)\mathfrak R_{W_R}(F)}
\le(CR^{-4})^{p_R}.}
\tag{C18}
\]

At the same threshold as (C16), Markov gives the sharper bound

\[
\boxed{
\mathbb P_{\zeta_0}\left(
\mathcal M_{W_R}^{\mathrm{ret}}(F)
<c_\square\theta\frac{\log R}{\tau_R}\right)
\le C^{p_R}R^{-3p_R},}
\tag{C19}
\]

and the same bound holds for the observer. Indeed, \(q_R\theta/\tau_R=p_R\), so the Markov factor changes the exponent from \(-4p_R\) to \(-3p_R\). Since \(p_R\to1\), this is in particular \(O(R^{-2})\) once \(p_R\ge2/3\). The transfer keeps the original-law and fixed-window limiting conventions used above.

## Scope

The advance beyond the mean comparison is the actual-law exponential moment (C10), joint tail (C12), and original-staircase probability bound (C16). The policy may adapt to all exposed history, and independent policy randomness is conditioned on rather than averaged prematurely. Fresh-box independence is used only after conditioning the common exterior of one vertex-disjoint class. No independence between color classes, between entry indicators, or conditional on the terminal number of entries is asserted.

All conclusions retain the original four profiles, their normalization, the original critical record law, queried zeros, response window, and staircase. The retained-loss scale is the guaranteed thermal-contact scale \(\log R/\tau_R\). The actual positive entropy term \(S(\tau_R)\) may be larger. These lower bounds give neither a fixed fraction of that unknown term nor the sign of the refunded entropy bracket, and they do not obstruct the full compensated method or prove a continuum fourth amplitude.

The thermodynamic-limit and hub authors independently derived the fresh-box mechanism, and the hub author sharpened the deterministic coloring to 108 classes. The research lead subsequently supplied a parallel route suggestion. The thermodynamic-limit author supplied the final two-factor Hölder transfer (C17); its cancellation, coefficients, and Markov exponent were independently checked before inclusion. The [complete source](../msg/query-boundary-concentration.md) and [actual-file review](../msg/query-boundary-concentration-review.md) retain the proof and development provenance. The research lead separately read both in full and reconstructed the geometry, filtration, algebra, and critical passage without correction. The [canonical promotion addendum](../msg/query-boundary-concentration-review.md#canonical-promotion-addendum) passes source-to-canonical correspondence for every equation (C1)–(C19), the link and provenance updates, and the single opening pointer in the preceding retained-cost note. No numerical experiment, shared-navigation edit, or commit was used.
