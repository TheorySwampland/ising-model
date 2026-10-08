# Query boundary from local conditional resampling

Research date: 2026-10-08. Under the original four-profile critical law and the unchanged complete adaptive charge-stopping rule, the mean retained plaquette boundary controls the mean query count away from the response-window boundary. An auxiliary inner band then puts the actual retained loss in the original thermal collar above a positive constant times \(\log R/\tau_R\), with exactly the original cooling staircase. The local proof conditions a full finite-volume flow outside a fixed small box, preserves the first query entering that box, and allows its subsequent complete record to follow the same rule afresh. It never changes a fixed record while discarding its zero-query constraints.

## Fixed local box

Give every cubic edge its positive coordinate orientation. For \(e=\{x,x+e_i\}\), define the vertex box

\[
B_e=x+\{v\in\mathbb Z^3:-1\le v_i\le2,\ -1\le v_j\le1\text{ for }j\ne i\},
\qquad E_e=E(B_e).
\tag{B1}
\]

This box has dimensions \(4\times3\times3\), thirty-six vertices, and

\[
m_B=3\cdot3\cdot3+4\cdot2\cdot3+4\cdot3\cdot2=75
\]

internal edges. Its only interior vertices are the two endpoints of \(e\). Every edge incident to either endpoint belongs to \(E_e\). Its thirty-four boundary vertices induce a connected graph.

Let \(S_R\) be the union of the original lattice source supports. For a finite response window \(W\), retain only the deep edges

\[
W^{\mathrm{deep}}=
\{e\in W:E_e\subseteq W,\ B_e\cap S_R=\varnothing\},
\qquad N_{\mathrm{deep}}=|F\cap W^{\mathrm{deep}}|.
\tag{B2}
\]

Use the [retained plaquette boundary](retained-plaquette-cost-floor.md#actual-critical-record)

\[
\mathcal B_W^\square(F)=
\{g\in W\setminus F:\exists\text{ an elementary plaquette }P
\text{ with }g\in E(P),\ F\cap E(P)\ne\varnothing\},
\qquad B_W^\square(F)=|\mathcal B_W^\square(F)|.
\tag{B3}
\]

Edges, rather than incidences or plaquettes, are counted in (B3). Set the fixed positive constant

\[
\kappa=\frac{t_c^{150}}{4^{75}},\qquad t_c=\tanh\beta_c.
\tag{B4}
\]

## First entry is determined outside

First work in a finite free box containing all sources and the relevant local boxes. Allow any nonanticipating query rule that chooses an unqueried edge at a vertex with nonzero exposed residual charge and stops when all exposed residual charges vanish. If the rule uses an independent random seed, condition on that seed as well as the original ordered endpoint tuple and every full charged-flow residue outside \(E_e\). Once its seed is fixed, the rule is a deterministic function of the exposed history. The conditional law inside \(E_e\) has weights

\[
\prod_{g\in E_e}t_c^{h(r_g)},\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2,
\tag{B5}
\]

subject to the divergence forced by those exterior residues and the fixed endpoint tuple.

Let \(H_e\) be the event that the complete query record enters \(E_e\). This event, and its first queried edge in \(E_e\), are determined by the conditioned exterior data, marks, and seed. Indeed, run any two feasible internal completions with these same data. Until the first query in \(E_e\), every revealed value is exterior, so both runs have exactly the same exposed charge, history, next query, and stopping decision. They either stop before entering in both runs, or enter at the same edge in both runs. Finiteness of the original finite graph makes this comparison exhaustive.

This argument applies in particular to the fixed vertex and incident-edge orders of the accepted complete charge-stopping rule. It also applies to every rule in the allowed class just stated, after fixing its independent seed. It does not assert that the entire later record is exterior-measurable.

## A uniformly possible inactive interior

The two interior vertices have no original source charge and no incident exterior edge. The forced internal divergence is therefore supported on the boundary vertices. Feasibility implies that these boundary charges sum to zero modulo four. Since the boundary graph is connected, they can be routed on a fixed spanning tree of that graph: successively remove leaves and assign each leaf edge the residue needed to cancel its leaf charge. The final root charge is zero by the sum condition.

Thus every feasible conditioned exterior admits an internal completion supported entirely on the boundary graph. In that completion, all edges incident to the two interior vertices are zero. Let \(A_e\) denote this latter event, allowing every feasible boundary completion. At least one completion belongs to \(A_e\). Its weight is at least \(t_c^{2m_B}=t_c^{150}\), while the sum of the weights of all feasible internal assignments is at most \(4^{m_B}=4^{75}\). Consequently

\[
\boxed{\mathbb P(A_e\mid\text{exterior residues and endpoint tuple})\ge\kappa.}
\tag{B6}
\]

On \(A_e\), the residual charge at either interior vertex stays zero throughout every query prefix: its original charge is zero, and all incident residues are zero. This remains true after any later queries selected elsewhere, since revealing another incident zero residue cannot change that charge. Neither endpoint can ever be selected for a query. Hence the central edge \(e\) is absent from the resulting complete query record, for the unchanged rule and seed. Queried zero edges elsewhere are still part of that complete record.

On \(H_e\cap A_e\), at least one internal edge is queried, while \(e\) is not. The graph whose vertices are the edges of \(E_e\), with adjacency when two edges share an elementary plaquette contained in \(B_e\), is connected. To verify this, perpendicular grid edges meeting at a vertex lie on a plaquette in the rectangular box. Two collinear grid edges meeting at a vertex can be joined through a perpendicular incident edge; such an edge exists because all three side lengths are at least two. Connectivity of the ordinary grid therefore gives the claimed edge connectivity.

Follow an edge-adjacency path from a queried internal edge to the unqueried central edge. Its first transition out of the queried set gives an unqueried internal edge sharing a plaquette with a queried internal edge. Since \(E_e\subseteq W\), this is an element of \(\mathcal B_W^\square(F)\cap E_e\). Combining this deterministic conclusion with (B6) and exterior measurability of \(H_e\) gives

\[
\begin{aligned}
\mathbb P(\mathcal B_W^\square(F)\cap E_e\ne\varnothing)
&\ge\mathbb P(H_e\cap A_e)\\
&\ge\kappa\mathbb P(H_e)
\ge\kappa\mathbb P(e\in F).
\end{aligned}
\tag{B7}
\]

The conditioning and completion comparison were performed at the original parameter. They preserve the original source tuple law after averaging; no source weights are retuned.

## Summation and the actual critical law

Each fixed edge \(g\) belongs to at most 108 sets \(E_e\). Indeed, fix one endpoint \(y\) of \(g\). For a proposed central orientation \(i\), the condition \(y\in B_e\) allows four values for the anchor coordinate in direction \(i\), and three in each transverse direction. This gives at most \(4\cdot3\cdot3=36\) anchors per orientation and 108 across the three orientations. The stronger condition \(g\in E_e\) cannot increase this number.

Sum (B7) over \(e\in W^{\mathrm{deep}}\), and bound an indicator of a nonempty intersection by its size. The finite-volume conclusion is

\[
\boxed{
\mathbb E B_W^\square(F)
\ge\frac{\kappa}{108}\,\mathbb E N_{\mathrm{deep}}.}
\tag{B8}
\]

All constants are independent of the outer box, source scale, endpoint tuple, and allowed query policy. At fixed \(R,W\), both sides are bounded functions of the complete record, each at most a constant times \(|W|\). The accepted total-variation convergence of complete records therefore passes (B8) to the actual original critical law \(\zeta_0\). For a policy using an independent seed, take the product of the accepted internal-flow law with that same seed law before applying the query-record map; taking a product with a fixed independent law and then a measurable image preserves total-variation convergence. Thus

\[
\boxed{
\mathbb E_{\zeta_0} B_W^\square(F)
\ge\frac{\kappa}{108}\,
\mathbb E_{\zeta_0}|F\cap W^{\mathrm{deep}}|.}
\tag{B9}
\]

Only the full finite-volume flow was conditioned outside a local box. No global infinite exterior-flow law, or conditional resampling theorem for such a law, is assumed in this passage.

## Unchanged thermal collar

Keep exactly the collar \(\Omega\) and window \(W_R\) of the [thermal-shell theorem](../work/fourth-monotone-response.md#fixed-source-excluding-geometry). Their closures are a fixed positive physical distance from every source support. Thus every \(B_e\) for \(e\in W_R\) is source-free for sufficiently large \(R\).

The midpoint of any internal edge of \(B_e\) is at sup-norm distance at most \(3/2\) from the midpoint of \(e\). Hence \(E_e\subseteq W_R\) whenever that central midpoint is at distance greater than two lattice units from the complement of \(R\Omega\). The fixed cubical geometry gives

\[
|W_R\setminus W_R^{\mathrm{deep}}|\le C_\Omega R^2.
\tag{B10}
\]

For detail, partition \(\partial P\) into finitely many bounded axis-parallel rectangles. Its open sup-norm \(3\eta\)-neighborhood \(\Omega\) is a finite union of open axis-parallel boxes. The boundary of this union lies in finitely many bounded coordinate-plane faces. A lattice strip of fixed width around their dilates has \(O(R^2)\) edge midpoints, which proves (B10).

With \(N_R=|F\cap W_R|\), (B9) gives the actual unchanged-window comparison

\[
\boxed{
\mathbb E_{\zeta_0}B_{W_R}^\square(F)
\ge\frac{\kappa}{108}\,
\mathbb E_{\zeta_0}N_R-CR^2.}
\tag{B11}
\]

The window has not been enlarged or replaced. The boundary error is essential to the stated argument; (B11) is not asserted without it.

## Retained cost

The [local plaquette cost floor](retained-plaquette-cost-floor.md) supplies

\[
\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)
\ge c_\square B_W^\square(F),\qquad
c_\square=2a_c\beta_c^3e^{-40\beta_c}.
\]

Consequently the actual retained loss and its explicit refunded observer control the mean deep query count:

\[
\boxed{
\mathbb E_{\zeta_0}\mathfrak R_W(F)
\ge\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)
\ge\frac{c_\square\kappa}{108}\,
\mathbb E_{\zeta_0}|F\cap W^{\mathrm{deep}}|.}
\tag{B12}
\]

Equivalently, with \(N_{\mathrm{bd}}=|F\cap(W\setminus W^{\mathrm{deep}})|\),

\[
\mathbb E|F\cap W|
\le\frac{108}{c_\square\kappa}\,
\mathbb E\mathcal M_W^{\mathrm{ret}}(F)+\mathbb EN_{\mathrm{bd}}.
\tag{B13}
\]

This relation also holds with the larger observer in place of the actual retained loss. For the unchanged collar, \(N_{\mathrm{bd}}\le C_\Omega R^2\), so multiplication by \(\sqrt{\tau_R}\) bounds the query correction by a fixed constant times \(\sqrt{\tau_R}\,\mathbb E\mathfrak R_{W_R}\), plus \(CR^2\sqrt{\tau_R}\).

The boundary error in (B11) does not by itself yield a retained-loss lower bound at the guaranteed thermal-contact scale. The following auxiliary experiment places that contact strictly inside the original window before (B12) is used.

## Auxiliary inner band

Keep the original \(P,\eta,\Omega,W_R,Z_R\), and \(r_R=\lfloor\eta R\rfloor\) from the [thermal-shell proof](../work/fourth-monotone-response.md#fixed-source-excluding-geometry). Define only for this proof

\[
I_R=\{e:\operatorname{dist}_\infty(m(e),R\partial P)<2\eta R\},
\tag{B14}
\]

where \(m(e)\) is the unscaled lattice-edge midpoint. The target response window remains \(W_R\), whose corresponding width is \(3\eta R\).

For \(z\in Z_R\), the midpoint of every edge touching the closed lattice cube \(B_\infty(z,r_R)\) has distance at most \(r_R+1/2\) from \(z\), including edges crossing the cube boundary. Therefore

\[
\operatorname{dist}_\infty(m(e),R\partial P)
\le r_R+3/2<2\eta R
\tag{B15}
\]

for all sufficiently large \(R\). Thus all internal and boundary-crossing edges of every screening cube used in the original proof belong to \(I_R\). Also, for \(e\in I_R\), every midpoint of an edge of \(E_e\) has distance less than \(2\eta R+3/2<3\eta R\) from \(R\partial P\). Every vertex of \(B_e\) obeys the same distance bound, whereas each source site has distance at least \(10\eta R\). Consequently

\[
\boxed{I_R\subseteq W_R^{\mathrm{deep}}}
\tag{B16}
\]

for all sufficiently large \(R\). No boundary-strip error is needed for queries counted in \(I_R\).

Let \(D_{I_R}(s)\) denote the original four-profile deficit when couplings are \(\beta_c-s\) on \(I_R\) and \(\beta_c\) elsewhere. Put \(D_0=D_{I_R}(0)\). The auxiliary experiment changes neither the source profiles nor their common normalization. By (B15), the original conditional FK screening argument still applies to precisely the same cubes: their internal and crossing edges all have coupling \(\beta_c-s\), and the exterior induced wiring is still bounded by full wiring. The same GHS boundary-field estimate and the same union bound over \(|Z_R|\le CR^2\) give

\[
\sup_{\substack{x\in\operatorname{supp}w_{1,R}\\
y\in\operatorname{supp}w_{2,R}}}
G_{I_R,s}(x,y)
\le CR^4e^{-\gamma R\mathfrak m(s)},
\qquad \gamma=\eta/2,
\quad 0<s\le\beta_c/2.
\tag{B17}
\]

The unchanged switching upper bound and critical source-star denominator of that proof then yield

\[
\frac{D_{I_R}(s)}{D_0}
\le CR^8e^{-\gamma R\mathfrak m(s)}.
\tag{B18}
\]

In particular the exponential constant \(\gamma\), not merely its positivity, is exactly the one used in the original staircase. Retain its actual values

\[
n_R=\max\left\{1\le n\le\lfloor R\rfloor:
\mathfrak m(\beta_c/(2n))\ge\frac{12\log R}{\gamma R}\right\},
\quad s_R=\frac{\beta_c}{2n_R},
\quad \tau_R=\log\frac{t_c}{\tanh(\beta_c-s_R)}.
\tag{B19}
\]

Substituting these same values into (B18) gives

\[
\boxed{\frac{D_{I_R}(s_R)}{D_0}\le CR^{-4}.}
\tag{B20}
\]

This is an auxiliary comparison at the unchanged parameter, not a replacement of the original thermal perturbation by a newly tuned one.

## Deep contact under the original law

For the same complete original record, put

\[
T_{F,I_R}=\sum_{e\in F\cap I_R}h(r_e),
\qquad N_{I_R}=|F\cap I_R|,
\qquad 0\le T_{F,I_R}\le2N_{I_R}.
\tag{B21}
\]

Use the accepted [complete-record cooling identity](../work/charge-stopping-core.md#cooling-and-compact-core-contact), now with the finite window \(I_R\) and with the same query rule and seed law held fixed along this auxiliary cooling. In a finite outer box it reads

\[
\frac{D_{I_R}(s_R)}{D_0}
=\mathbb E_{\zeta_0}\left[
e^{-\tau_R T_{F,I_R}}
\frac{\Phi_{G\setminus F,I_R}(\tau_R)}
{\Phi_{G,I_R}(\tau_R)}\right]
\ge\mathbb E_{\zeta_0}e^{-\tau_R T_{F,I_R}}.
\tag{B22}
\]

Here the deficits and record law in the equality are initially those of the finite outer box, and \(\Phi_{H,I_R}\) denotes the vacuum partition-function ratio for tangent cooling on \(I_R\cap E(H)\). The inequality follows from nonnegative vacuum deletion loss, so the displayed vacuum quotient is at least one. At fixed \(R\), the exponential is a bounded function of the complete record. The accepted total-variation convergence and finite-window spin limits pass the inequality to the actual original critical law and the canonical deficits in (B20). This passage does not require constructing an infinite vacuum-flow law. If a random seed is used, its law remains independent and unchanged in both limits.

Jensen's inequality and (B20)–(B22) imply

\[
e^{-\tau_R\mathbb E_{\zeta_0}T_{F,I_R}}
\le\mathbb E_{\zeta_0}e^{-\tau_R T_{F,I_R}}
\le CR^{-4}.
\]

Consequently

\[
\boxed{
\mathbb E_{\zeta_0}N_{I_R}
\ge\frac12\mathbb E_{\zeta_0}T_{F,I_R}
\ge\frac{4\log R-\log C}{2\tau_R}.}
\tag{B23}
\]

Combining (B16), (B23), and the actual original-window inequality (B12) gives the retained-loss floor

\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F)
&\ge\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)\\
&\ge\frac{c_\square\kappa}{216}
\frac{4\log R-\log C}{\tau_R}
\ge c\frac{\log R}{\tau_R}
\end{aligned}}
\tag{B24}
\]

for all sufficiently large \(R\), where \(c>0\) is fixed. The expectation, retained loss, and observer in (B24) concern the original critical record law and the original response window \(W_R\).

## Scope and verification

The retained loss is therefore not negligible relative to the guaranteed logarithmic thermal-contact scale \(\log R/\tau_R\). This conclusion does not compare it with the actual compensated positive term \((L(\tau_R)+\mathcal K(\tau_R))/\tau_R\) for cooling on \(W_R\), which may be larger. It does not show eventual nonpositivity of the refunded bracket, exclude a useful fixed fractional bound, or give a nonzero continuum fourth amplitude. No upper rate for the query count or retained loss is asserted.

Queried zero edges and the complete adaptive stopping rule are retained throughout. The four source profiles, final thermal window, and cooling staircase are unchanged. The inner band is only an auxiliary proof experiment for a bound under that original law. The conditional completion, first-entry argument, and overlap constant were independently checked during development; the thermodynamic-limit author appended (B14)–(B24) after independently reading (B1)–(B13). The [complete actual-file review](query-boundary-resampling-review.md) passed every equation (B1)–(B24), including the inner-band experiment and its actual-law consequence. No numerical experiment, navigation edit, or commit was used.
