# Full-window retained cost and actual entropy

Research date: 2026-10-08. In the original thermal window, the mean retained loss is at least a fixed positive fraction of the actual entropy term \(S=(L+\mathcal K)/\tau\). Along the unchanged staircase, the query-refund remainder is negligible relative to either retained mean. Local rectangular domains with an optional pendant edge remove the window-boundary error and also give an exponential moment for the full query count. The compensated bracket's sign remains open.

This lower floor concerns the baseline retained loss. The later [compensated-cost cap](retained-cost-compensation.md) retains its cooled integral, bounds the signed difference, and saves a fixed positive fraction of actual \(S\) from the previous observer correction. The result here therefore does not obstruct net compensated improvement. Control of the remaining aggregate cap relative to \(S\), and the bracket's sign, remain open.

## Original window and local obstruction

Keep the four original fixed nonnegative smooth profiles, their product endpoint weights and common normalization, the prescribed homogeneous critical free state, and the complete adaptive charge-stopping rule. The policy may be any fixed nonanticipating function of exposed history and an independent random seed; each query starts at a vertex with nonzero exposed residual charge. It stops when those charges vanish. All queried zero residues remain in its edge set \(F\).

Retain the [original collar](fourth-monotone-response.md#fixed-source-excluding-geometry) \(\Omega\) and thermal window

\[
W_R=\{e:m(e)/R\in\Omega\}.
\tag{F1}
\]

The accepted cubical construction writes \(\Omega\) as a finite union of open axis-parallel product boxes, with closures a positive distance from every source support. Fix a deterministic order on these constituent boxes.

A centered rectangular domain need not fit at every edge. Near a flat outer face at coordinate \(L\), if \(m+1/2<L\le m+1\), the normal edge from level \(m\) to level \(m+1\) belongs to the midpoint window, while its outer endpoint may have degree one in the window graph. The construction below retains such an edge as a pendant. Its connecting plaquette is allowed to extend outside \(W_R\), as permitted by the definition of the retained plaquette boundary.

## One-sided domain

Write the positively oriented target edge as \(e=\{x,x+\mathbf e_i\}\). Select the first constituent box containing \(m(e)/R\), and denote its dilation by

\[
O=\prod_{j=1}^3(\alpha_j,\beta_j).
\]

For all sufficiently large \(R\), every coordinate interval of every dilated constituent box contains at least four consecutive integers. At least one endpoint \(v\) of \(e\) belongs to \(O\). Indeed, the transverse endpoint coordinates equal those of the midpoint and lie in their open intervals. In the edge direction, an interval of length greater than one containing the midpoint cannot exclude both adjacent integer endpoints. Choose \(v=x\) if it belongs to \(O\), and otherwise choose \(v=x+\mathbf e_i\).

Let

\[
L_j=\lfloor\alpha_j\rfloor+1,\qquad
U_j=\lceil\beta_j\rceil-1,\qquad
d_i=4,\quad d_j=3\ (j\ne i).
\]

These are the smallest and largest allowed integer coordinates in the open intervals. Define the clipped lower corners

\[
\ell_j=\min\{\max\{v_j-1,L_j\},\ U_j-d_j+1\},
\qquad
B_e=\prod_{j=1}^3\{\ell_j,\ldots,\ell_j+d_j-1\},
\]

\[
C_e=E(B_e)\cup\{e\}.
\tag{F2}
\]

The coordinate choice gives \(v\in B_e\subset O\), including at corners of \(O\). Every internal edge midpoint of \(B_e\) belongs to \(O\), so

\[
e\in C_e\subseteq W_R,
\qquad |C_e|\le76.
\tag{F3}
\]

The box itself has seventy-five internal edges. If the other endpoint of \(e\) is outside \(B_e\), it has exactly one neighbor in \(B_e\), namely \(v\). Since it differs from \(v\) in direction \(i\), this can happen only when \(v\) lies on the corresponding boundary face of \(B_e\). Thus the extra edge is a genuine pendant attached at a box boundary vertex, never at a strict interior vertex.

There are exactly two strict interior vertices of \(B_e\). They are adjacent in direction \(i\); write their joining edge as \(g_e\). Every edge incident to either vertex is in \(E(B_e)\). The remaining thirty-four box vertices induce a connected boundary graph. If a pendant tip is present, adjoining it and its attachment edge keeps that graph connected.

The whole vertex set of \(C_e\) is source-free for large \(R\). Box vertices lie in \(R\Omega\), whose closure has a fixed positive physical source gap; a pendant tip lies within one lattice step of the selected endpoint. All choices in (F2) depend only on the fixed geometry and the target edge, not on the flow or query history.

## Conditional completion and first entry

First work in a finite free outer box large enough to contain the original sources, all the local domains, and their one-step neighborhoods. This also includes any ambient plaquette used below, even when one of its edges lies outside \(W_R\).

For a fixed \(e\in W_R\), condition on the original endpoint tuple, the independent policy seed, and every full charged-flow residue outside \(C_e\). The remaining law has weights

\[
\prod_{f\in C_e}t_c^{h(r_f)},\qquad t_c=\tanh\beta_c,\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2,
\]

subject to the forced divergence. Its forced charges vanish at the two strict interior vertices: neither has an original source charge or an incident exterior edge. All other forced charges lie on the connected boundary graph, including the pendant tip if present, and sum to zero modulo four by feasibility.

Route these charges along a spanning tree of that graph. This gives a feasible completion in which every edge incident to either strict interior vertex is zero. Let \(A_e\) be this inactive-interior event, allowing all feasible boundary completions. At least one assignment belongs to it. Since \(|C_e|\le76\), its conditional probability is uniformly bounded below by

\[
\boxed{
\mathbb P(A_e\mid\text{exterior, original tuple, seed})
\ge\kappa_*:=\frac{t_c^{152}}{4^{76}}>0.}
\tag{F4}
\]

The weight of the chosen completion is at least \(t_c^{152}\), and the total feasible partition sum is at most \(4^{76}\). The original endpoint coefficient cancels under the conditioning.

Let \(H_e\) be the event that the query record enters \(C_e\). It is measurable with respect to the conditioned exterior, tuple, and seed. Any two feasible internal completions generate exactly the same query history, residual charges, next selection, and stopping decision until the first internal query. They either stop before entry in both runs or enter at the same edge. In particular, \(\{e\in F\}\subseteq H_e\).

On \(A_e\), both protected interior vertices retain residual charge zero at every later prefix. Even an outside-driven query of another incident edge reveals residue zero and cannot activate them. Neither endpoint of \(g_e\) can be selected, so \(g_e\notin F\) in the resulting complete record.

## Ambient plaquette boundary

The edges of \(E(B_e)\) form a connected graph under adjacency by a shared elementary plaquette. Perpendicular incident edges share a plaquette inside the rectangular box; collinear incident edges can be connected through a perpendicular edge. If \(e\) is a pendant, choose any perpendicular cube edge incident to its attachment vertex \(v\). It shares a global elementary plaquette with \(e\). The fourth vertex can lie outside the domain and outside \(W_R\); this does not invalidate the adjacency.

Thus all edges of \(C_e\) form a connected graph under shared ambient plaquettes. On \(H_e\cap A_e\), this graph contains a queried edge and the unqueried protected edge \(g_e\). A path between them has a first queried-to-unqueried transition. Its retained edge lies in \(C_e\subseteq W_R\) and shares an elementary plaquette with an edge of \(F\).

Writing \(\mathcal B_{W_R}^\square(F)\) for the set of distinct retained response edges sharing a plaquette with \(F\), this proves

\[
\begin{aligned}
\mathbb P(\mathcal B_{W_R}^\square(F)\cap C_e\ne\varnothing)
&\ge\mathbb P(H_e\cap A_e)\\
&\ge\kappa_*\mathbb P(H_e)
\ge\kappa_*\mathbb P(e\in F).
\end{aligned}
\tag{F5}
\]

This compares complete future records produced by the same policy. It does not alter one fixed record while dropping its zero-query constraints. The full present ambient plaquette is needed when applying the later local cost floor; it need not be contained in the response window or resampling domain.

## Uniform overlap and critical passage

For the positive anchor \(x\) and orientation \(i\) of \(e\), every vertex of \(C_e\) lies in

\[
x+\{z:-3\le z_i\le4,\ -2\le z_j\le2\ (j\ne i)\}.
\tag{F6}
\]

Indeed, a box vertex is within coordinate distances three in direction \(i\) and two transversely from the chosen endpoint \(v\), which is either \(x\) or \(x+\mathbf e_i\). A pendant tip is even closer.

Fix one endpoint of a possible boundary edge. For each proposed orientation \(i\), (F6) permits at most \(8\cdot5\cdot5=200\) positive anchors. Across the three orientations, a fixed edge therefore belongs to at most 600 domains \(C_e\). Summing (F5) over every \(e\in W_R\) gives in finite volume

\[
\mathbb E B_{W_R}^\square(F)
\ge\frac{\kappa_*}{600}\,\mathbb E|F\cap W_R|.
\tag{F7}
\]

There is no excluded boundary strip. At fixed \(R\), both counts are bounded by \(|W_R|\). The accepted total-variation convergence of complete records therefore passes the inequality to the actual original critical law \(\zeta_0\). For an independent policy seed, take the product with that same seed law before applying the stabilized query-record map. Only finite full flows were conditioned on an exterior.

Set \(N_W=|F\cap W_R|\), and retain the accepted actual plaquette cost constant

\[
a_c=\frac{t_c}{1-t_c^2},\qquad c_\square=2a_c\beta_c^3e^{-40\beta_c}>0.
\]

The [local cost floor](retained-plaquette-cost-floor.md) and [refined observer](queried-edge-cost-refund.md#retained-edge-observer) then give the actual full-window comparison

\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F)
&\ge\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)\\
&\ge c_\square\mathbb E_{\zeta_0}B_{W_R}^\square(F)
\ge\frac{c_\square\kappa_*}{600}\,
\mathbb E_{\zeta_0}N_W.
\end{aligned}}
\tag{F8}
\]

All original source profiles, their normalization, and the original response window are unchanged.

## Fraction of the actual entropy term

Cool the same \(W_R\) at any fixed \(\tau>0\), retaining the original rule and seed law. Let \(D_\tau\) be the four-profile deficit and \(\zeta_\tau\) the complete record law at that cooling. Write \(L(\tau)=\log(D_0/D_\tau)\), \(\mathcal K(\tau)=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau)\), and

\[
S(\tau)=\frac{L(\tau)+\mathcal K(\tau)}\tau,
\qquad
\bar v_c(\tau)=\frac1\tau\int_0^\tau v_{\mathrm{hom}}(u)\,du.
\]

For a randomized policy, the exact identity is unchanged whether the independent seed is retained or marginalized in the record. At fixed complete record \(\alpha=(\mathbf x,F,\eta)\), its seed-compatibility factor is independent of the cooling parameter. The density of the cooled joint seed-and-record law relative to its original law is
\[
\frac{D_0}{D_\tau}
\exp\left[-\tau T_{F,W_R}+\int_0^\tau\mathcal M_{W_R}(u,F)\,du\right],
\]
which depends only on the record. Integrating over the seed preserves this ratio, so the joint and marginal record relative entropies agree. The original policy and its actual entropy term are unchanged.

The accepted [exact complete-record entropy identity and homogeneous refund comparison](queried-edge-cost-refund.md#entropy-floor-and-refund) give

\[
S(\tau)=\mathbb E_{\zeta_0}T_{F,W_R}
-\frac1\tau\int_0^\tau\mathbb E_{\zeta_0}\mathcal M_{W_R}(u,F)\,du
\le[2-\bar v_c(\tau)]\mathbb E_{\zeta_0}N_W.
\tag{F9}
\]

Here \(v_c=2a_c[G_c(0,\mathbf e_1)-t_c]\) and \(0<\bar v_c(\tau)\le v_c<1\), so the displayed denominator is positive. For this cooling, the accepted fourth-deficit monotonicity gives \(D_\tau\le D_0\); thus \(L\ge0\) and \(S\ge0\). Combining (F8)–(F9) proves

\[
\boxed{
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F)
\ge\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)
\ge\frac{c_\square\kappa_*}{600[2-\bar v_c(\tau)]}\,S(\tau).}
\tag{F10}
\]

Since \(S(\tau)\ge0\), this is at least

\[
\frac{c_\square\kappa_*}{1200}\,S(\tau).
\tag{F11}
\]

In particular, at the unchanged staircase \(\tau_R\), the accepted thermal estimate makes \(S(\tau_R)>0\) for all sufficiently large \(R\). Neither the actual retained loss nor the refined observer can then be \(o(S(\tau_R))\). This comparison uses the actual original-window entropy term, including its record relative entropy, and not merely a lower estimate for that term.

Since \(\bar v_c(\tau_R)\to v_c\), the exact staircase consequence is

\[
\boxed{
\liminf_{R\to\infty}
\frac{\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)}{S(\tau_R)}
\ge\frac{c_\square\kappa_*}{600(2-v_c)}>0,}
\tag{F11a}
\]

and the same lower bound holds for the observer. No additional scale regime is imposed.

## Query-refund remainder

Put \(d=c_\square\kappa_*/600\). Equation (F8) also controls the other term in the refunded correction directly:

\[
\boxed{
\epsilon_c(\tau)\mathbb E_{\zeta_0}N_W
\le\frac{\epsilon_c(\tau)}d\,
\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)
\le\frac{\epsilon_c(\tau)}d\,
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F).}
\tag{F11b}
\]

Along the original staircase, \(\epsilon_c(\tau_R)\to0\), and the retained means are positive eventually by (F10). Thus the query-refund remainder is little-oh of either retained mean. More precisely, each whole correction equals its respective retained mean times \(1+o(1)\). The accepted modulus \(\epsilon_c(\tau)\le C\sqrt\tau\) bounds the relative error by \(O(\sqrt{\tau_R})\). Replacing \(\epsilon_c(\tau_R)\) by the explicit larger coefficient \(C\sqrt{\tau_R}\) gives the same conclusion, since (F8) directly bounds \(C\sqrt{\tau_R}\,\mathbb EN_W\) by \((C/d)\sqrt{\tau_R}\) times either retained mean.

There is no boundary-strip term in this comparison. It does not make the retained mean small relative to \(S\); (F11a) gives the opposite fixed-fraction floor.

## Stronger exponential corollary

The same support boxes in (F6) give 600 deterministic classes: fix the orientation \(i\), and the positive anchor modulo eight in direction \(i\) and modulo five in both transverse directions. Distinct domains in one class have disjoint vertex sets.

Condition the original marks, policy seed, and all residues outside the union of the domains in one class. Their internal flow laws factor, because each remaining divergence constraint involves edges of at most one vertex-disjoint domain. Every domain has success probability at least \(\kappa_*\) by (F4).

The accepted [analytical block-reveal argument](query-boundary-concentration.md) applies unchanged: run the original policy, reveal an entire fresh domain to the analysis on its first entry, and retain the policy's ordinary exposed history for its choices. The next fresh domain or termination is predictable from the common exterior and previously revealed domains. Successful entered domains give distinct retained boundary edges; the number of queried target edges in that class is at most the number of entered domains.

For

\[
a_\lambda^*=-\log(1-\kappa_*+\kappa_*e^{-\lambda}),\qquad\lambda>0,
\]

the bounded stopped exponential supermartingale therefore gives the class moment, and Hölder over the 600 classes gives

\[
\boxed{
\mathbb E_{\zeta_0}
\exp\left[\frac{a_\lambda^*}{600}N_W
-\lambda B_{W_R}^\square(F)\right]\le1.}
\tag{F12}
\]

The fixed-window exponential is bounded, so the same complete-record passage proves this actual-law statement. There is no conditioning on the final number of entered domains and no assertion of a binomial law conditional on that number.

For example, with \(\theta_*=a_1^*/1200>0\),

\[
\boxed{
\mathbb P_{\zeta_0}
\left(B_{W_R}^\square(F)\le\theta_*N_W,\ N_W\ge n\right)
\le e^{-\theta_* n},\qquad n\ge0.}
\tag{F13}
\]

Unlike the earlier centered-box version, both the moment and this joint tail use the full original-window query count.

## Scope and verification

The new domain geometry removes the boundary error while preserving arbitrary allowed adaptive query policies, queried zeros, and the original endpoint mixture. Equation (F10) supplies an actual retained-loss fraction of the actual entropy term. It rules out negligible retained cost relative to that term along the original staircase, but does not rule out a useful upper bound with a fixed coefficient below one. It determines neither positivity nor nonpositivity of the refunded bracket and is not a no-go theorem for the full compensated method.

No high-probability comparison with the deterministic expectation-based term \(S\), upper query-count rate, or positive continuum fourth amplitude is asserted. The joint tail (F13) compares two quantities on the same record. No response window, profile, normalization, or staircase was changed, and no infinite exterior-flow law was introduced.

The [complete source](../msg/full-window-retained-cost.md) preserves the development history. The joint-source contributor helped develop the pendant geometry and supplied (F11b); that contributor's [full actual-file development audit](../msg/full-window-retained-cost-review.md) is distinct from the research lead's completed [nonparticipating independent review](../msg/full-window-retained-cost-independent-review.md). The independent review passes the complete proof, including the random-seed likelihood interface, without correction. The contributor-authored [canonical integration addendum](../msg/full-window-retained-cost-review.md#canonical-integration-addendum) passes the complete canonical body, source correspondence, provenance links, and three scoped pointer changes. No numerical experiment, shared-navigation edit, or commit was used.
