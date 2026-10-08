# Query geometry and retained-cost floor

Research date: 2026-10-08. Under the original four-profile critical law, the retained plaquette boundary controls the mean number of queries away from the response-window boundary. An auxiliary inner band then gives an actual retained-loss floor \(c\log R/\tau_R\) in the original thermal window, at exactly the original staircase. A separate deterministic crossing argument and a linear lower bound on the refund coefficient give a pathwise floor \(cR\) for the whole refunded correction. Neither floor compares that correction with the actual positive entropy term or settles the sign of the refunded certificate.

The subsequent [query-boundary concentration theorem](query-boundary-concentration.md) strengthens the mean comparison to an exponential moment linking the retained boundary and deep query count. In the same original law, window, and staircase, the retained loss is at least \(c\log R/\tau_R\) with probability \(1-O(R^{-2})\). This remains a bound at the guaranteed contact scale, with no fixed-fraction comparison to the actual positive entropy term or conclusion about the refunded bracket.

The later [full-window retained-cost theorem](query-full-window-cost.md) removes the boundary-strip error and proves \(\mathbb E\mathcal M_{W_R}^{\mathrm{ret}}\ge cS(\tau_R)\) for the actual entropy term. It also makes the query-refund remainder negligible relative to either retained mean. The earlier proofs remain valid; a useful fractional upper bound and the compensated bracket's sign remain open.

## Original record and thermal geometry

Keep the four original fixed nonzero nonnegative smooth profiles, their product endpoint weights and common normalization, and the prescribed homogeneous critical free state. Let \(\zeta_0\) be the complete charge-stopping record law and \(F\) its queried edge set, with revealed residues \(\eta_e\), including queried zeros. The [complete stopping rule](charge-stopping-core.md#fixed-law-and-stopping-rule) exposes an active connected graph containing all four sampled physical marks; all its edges belong to \(F\).

The local resampling argument below also permits any fixed nonanticipating rule that selects an unqueried edge at a vertex with nonzero exposed residual charge and stops when those residual charges vanish. It may use an independent random seed. The policy is a fixed function of exposed history and that seed throughout finite-volume exhaustion and cooling.

Use the original [source-excluding collar](fourth-monotone-response.md#fixed-source-excluding-geometry). A finite union \(P\) of closed physical cubes contains the first source support in its interior and misses the other three. Every support is at sup-norm distance at least \(10\eta\) from \(\partial P\), and
\[
\begin{gathered}
\Omega=\{u:\operatorname{dist}_\infty(u,\partial P)<3\eta\},
\qquad W_R=\{e:m(e)/R\in\Omega\},\\
Z_R=\{z\in\mathbb Z^3:\operatorname{dist}_\infty(z,R\partial P)\le1\},
\qquad r_R=\lfloor\eta R\rfloor,
\end{gathered}
\tag{1}
\]
where \(m(e)\) is the lattice-edge midpoint. For large \(R\), every edge touching the closed cube \(\mathcal Q_{r_R}(z)=\{w:\|w-z\|_\infty\le r_R\}\) belongs to \(W_R\), for every \(z\in Z_R\). Also \(|Z_R|\le CR^2\).

For a finite edge window \(W\), define
\[
\begin{gathered}
N_W(F)=|F\cap W|,\\
\mathcal B_W^\square(F)=
\{g\in W\setminus F:\text{some elementary plaquette contains }g
\text{ and an edge of }F\},
\qquad B_W^\square(F)=|\mathcal B_W^\square(F)|.
\end{gathered}
\tag{2}
\]
This counts distinct retained response edges; a queried witness may lie outside \(W\). Write
\[
t_c=\tanh\beta_c,\qquad a_c=\frac{t_c}{1-t_c^2},\qquad
c_\square=2a_c\beta_c^3e^{-40\beta_c}>0.
\]
The accepted [plaquette floor](retained-plaquette-cost-floor.md) and [refunded observer](queried-edge-cost-refund.md#retained-edge-observer) give, with \(G_{c,F}\) the covariance after deleting \(F\),
\[
\boxed{
\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)
=2a_c\sum_{e\in W\setminus F}[G_c(e)-G_{c,F}(e)]
\ge c_\square B_W^\square(F).}
\tag{3}
\]

## Deterministic crossing tradeoff

Choose an exposed active path from the source-1 mark to the source-2 mark. Its interpolation crosses \(R\partial P\), so it visits some \(z\in Z_R\). Both marks lie outside \(\mathcal Q_r(z)\), where \(r=r_R\), by the \(10\eta R\) source gap. Follow the path from \(z\) toward one mark until its first sup-norm displacement \(r\). This queried segment stays in the cube, and some signed coordinate \(i\), with sign \(\varepsilon\in\{-1,1\}\), reaches \(\varepsilon r\).

For each \(0\le k<r\), form the transverse array
\[
\mathcal A_k=
\left\{\{z+\varepsilon k\mathbf e_i+w,
z+\varepsilon(k+1)\mathbf e_i+w\}:
w\in\mathbb Z^3,\ w_i=0,\ \|w\|_\infty\le r\right\}.
\tag{4}
\]
These are disjoint arrays of \((2r+1)^2\) edges inside the cube and hence inside \(W_R\). The path crosses every indicated coordinate interval and supplies a queried edge in each array, including if it backtracks. Neighboring transverse positions give opposite edges of an elementary plaquette inside the cube.

If \(j\) arrays are completely queried, they contribute \(j(2r+1)^2\) distinct queried edges. Each remaining array has both queried and unqueried positions. Connectivity of its transverse square grid supplies neighboring positions of opposite status, hence a retained plaquette-boundary edge. Different arrays supply distinct retained edges. Therefore
\[
\boxed{
\begin{gathered}
B_{W_R}^\square(F)+\frac{N_{W_R}(F)}{(2r+1)^2}\ge r,\\
N_{W_R}(F)\ge\frac{r(2r+1)^2}{2}
\ \text{or}\ B_{W_R}^\square(F)\ge\frac r2.
\end{gathered}}
\tag{5}
\]
The alternatives have thresholds of order \(R^3\) and \(R\), respectively. This is a pathwise assertion for the complete queried set, independently of its size outside the collar.

By (3) and then convexity of the positive part,
\[
\boxed{
\begin{aligned}
\mathfrak R_{W_R}(F)&\ge\mathcal M_{W_R}^{\mathrm{ret}}(F)
\ge c_\square\left[r-\frac{N_{W_R}(F)}{(2r+1)^2}\right]_+,\\
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F)
&\ge\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)
\ge c_\square\left[r-\frac{\mathbb E_{\zeta_0}N_{W_R}(F)}{(2r+1)^2}\right]_+.
\end{aligned}}
\tag{6}
\]
At fixed window all these quantities are bounded. No count estimate or moment of the full record is assumed.

## Linear lower bound for the refund coefficient

Use the exact homogeneous degree mean and refund coefficient from [the refund identity](queried-edge-cost-refund.md#homogeneous-comparison):
\[
\begin{gathered}
v_c=2a_c[G_c(0,\mathbf e_1)-t_c],\qquad p_c=v_c/2,\\
t(u)=t_ce^{-u},\quad \beta(u)=\operatorname{arctanh}t(u),\quad
a(u)=\frac{t(u)}{1-t(u)^2},\\
v_{\mathrm{hom}}(u)=2a(u)[G_{\beta(u)}^{\mathrm f}(0,\mathbf e_1)-t(u)],
\qquad
\epsilon_c(\tau)=\frac1\tau\int_0^\tau[v_c-v_{\mathrm{hom}}(u)]\,du.
\end{gathered}
\tag{7}
\]
The established plaquette comparison gives \(0<v_c<1\), hence \(0<p_c<1/2\).

For one edge tangent in a finite graph, the even-subgraph polynomial is \(A+t_eB\) with nonnegative coefficients, and the vacuum residue polynomial is its square. Its edge degree is therefore binomial with two trials and parameter \(p=t_eB/(A+t_eB)\). Cooling only that edge gives the exact ratio \((1-p+pe^{-u})^2\). The fixed-edge local-spin limit sends \(p\) to \(p_c\), without constructing an infinite vacuum-flow law. Thus its cooled mean is
\[
\nu_{\mathrm{one}}(u)=\frac{2p_ce^{-u}}{1-p_c+p_ce^{-u}}.
\tag{8}
\]
The homogeneous model has the same coupling at this edge and no larger coupling elsewhere. GKS for the edge endpoint correlation, multiplied by the common positive factor \(2a(u)\), gives \(v_{\mathrm{hom}}(u)\le\nu_{\mathrm{one}}(u)\). For \(0\le u\le1\),
\[
v_c-v_{\mathrm{hom}}(u)
\ge\frac{v_c(1-p_c)(1-e^{-u})}{1-p_c+p_ce^{-u}}
\ge v_c(1-p_c)e^{-1}u.
\]
The denominator is at most one, and \(1-e^{-u}\ge u/e\). Integration proves
\[
\boxed{
\epsilon_c(\tau)\ge c_{\mathrm{lin}}\tau,
\qquad c_{\mathrm{lin}}=\frac{v_c(1-p_c)}{2e}>0,
\qquad 0<\tau\le1.}
\tag{9}
\]
This complements the accepted \(\epsilon_c(\tau)\le C\sqrt\tau\); neither estimate claims its exact critical asymptotic.

## Original staircase and whole correction

Retain the actual [thermal staircase](fourth-monotone-response.md#a-deterministic-vanishing-weakening), including its fixed exponential constant \(\gamma=\eta/2\):
\[
\begin{gathered}
n_R=\max\left\{1\le n\le\lfloor R\rfloor:
\mathfrak m(\beta_c/(2n))\ge\frac{12\log R}{\gamma R}\right\},\\
s_R=\frac{\beta_c}{2n_R},\qquad
\tau_R=\log\frac{t_c}{\tanh(\beta_c-s_R)}\longrightarrow0.
\end{gathered}
\tag{10}
\]
Here \(\mathfrak m(s)>0\) is the original homogeneous subcritical exponential mass. In particular \(s_R\ge\beta_c/(2R)\). Since
\[
\beta_c-\operatorname{arctanh}(t_ce^{-u})=\int_0^u a(v)\,dv\le a_cu,
\qquad
\boxed{\tau_R\ge\frac{\beta_c}{2a_cR},}
\tag{11}
\]
the original integer cap supplies a lower bound on the tangent parameter.

For every \(N\ge0\), \(r\ge1\), and \(\epsilon\ge0\), elementary minimization on the two linear pieces gives
\[
c_\square\left[r-\frac{N}{(2r+1)^2}\right]_++\epsilon N
\ge r\min\{c_\square,\epsilon(2r+1)^2\}.
\]
For large \(R\), (9)–(11) and \(r\ge\eta R/2\) imply
\(\epsilon_c(\tau_R)(2r+1)^2\ge c_{\mathrm{lin}}\beta_c\eta^2R/(2a_c)\), which eventually exceeds \(c_\square\). Hence (6) proves the pathwise floor
\[
\boxed{
\begin{aligned}
\mathfrak R_{W_R}(F)+\epsilon_c(\tau_R)N_{W_R}(F)
&\ge\mathcal M_{W_R}^{\mathrm{ret}}(F)+\epsilon_c(\tau_R)N_{W_R}(F)\\
&\ge c_\square r\ge\frac{c_\square\eta}{2}R.
\end{aligned}}
\tag{12}
\]
Taking the original-law expectation preserves this inequality. Replacing \(\epsilon_c(\tau_R)\) by its larger explicit bound \(C\sqrt{\tau_R}\) cannot decrease the correction.

## Local box and first entry

Orient cubic edges in their positive coordinate direction. For \(e=\{x,x+\mathbf e_i\}\), let
\[
\begin{gathered}
B_e=x+\{v\in\mathbb Z^3:-1\le v_i\le2,\ -1\le v_j\le1\ (j\ne i)\},
\qquad E_e=E(B_e),\\
W^{\mathrm{deep}}=\{e\in W:E_e\subseteq W,\ B_e\cap S_R=\varnothing\},
\qquad N_{\mathrm{deep}}=|F\cap W^{\mathrm{deep}}|,
\end{gathered}
\tag{13}
\]
where \(S_R\) is the union of the original lattice source supports. The box has \(4\cdot3\cdot3=36\) vertices and \(27+24+24=75\) internal edges. Its only two interior vertices are the endpoints of \(e\), every edge incident to either endpoint is internal, and its thirty-four boundary vertices induce a connected graph. Fix
\[
\kappa=\frac{t_c^{150}}{4^{75}}>0.
\tag{14}
\]

First work in a finite free outer box. For \(e\in W^{\mathrm{deep}}\), condition on the original ordered endpoint tuple, every full charged-flow residue outside \(E_e\), and the independent policy seed if used. The remaining local law has weights
\[
\prod_{g\in E_e}t_c^{h(r_g)},\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2,
\tag{15}
\]
subject to the divergence forced by the exterior and marks. The original endpoint coefficient is constant under this conditioning.

Let \(H_e\) be the event that the complete record enters \(E_e\). This event and the first entering query are determined by the conditioned data: two feasible internal completions produce identical histories until that first query, since every earlier revealed residue is exterior. They have the same residual charge, next query, and stopping decision. Both therefore stop before entry, or both enter at the same edge. The finite graph makes the comparison exhaustive. No equality of the later records is asserted.

## Inactive interior and retained boundary

There is no source or exterior incident edge at either interior vertex. The forced internal divergence is supported on the boundary, whose charges sum to zero modulo four by feasibility. Route them on a fixed spanning tree of the connected boundary graph, assigning each leaf edge the residue cancelling its leaf charge. The root charge vanishes by the sum condition. This gives a feasible completion with every edge incident to the two interior vertices zero.

Let \(A_e\) be the event of that zero interior, allowing all feasible boundary completions. At least one such completion has weight at least \(t_c^{2\cdot75}\), while the total feasible partition sum is at most \(4^{75}\). Thus
\[
\mathbb P(A_e\mid\text{exterior, endpoint tuple, seed})\ge\kappa.
\tag{16}
\]
On \(A_e\), each interior vertex has zero residual charge at every query prefix: its initial charge is zero and all incident residues are zero. Later queries elsewhere cannot change this. Neither interior endpoint can be selected, so their common edge \(e\) is never queried. Zero edges queried from a boundary vertex remain part of the resulting complete record.

The graph of internal edges, adjacent when they share a plaquette contained in \(B_e\), is connected. Perpendicular incident edges have their plaquette in the rectangular box. Collinear incident edges connect through a perpendicular incident edge, which exists because all side lengths are at least two. Ordinary grid connectivity then proves the claim.

On \(H_e\cap A_e\), this graph contains a queried internal edge and the unqueried central edge. A path between them has a first queried-to-unqueried transition. Its latter edge lies in \(\mathcal B_W^\square(F)\cap E_e\). Exterior measurability of \(H_e\) and (16) consequently give
\[
\mathbb P(\mathcal B_W^\square(F)\cap E_e\ne\varnothing)
\ge\mathbb P(H_e\cap A_e)
\ge\kappa\mathbb P(H_e)
\ge\kappa\mathbb P(e\in F).
\tag{17}
\]
This compares complete records produced afresh by the same rule, keeping all queried zeros. It does not modify one fixed record and discard its constraints.

## Mean query count and critical passage

A fixed edge \(g\) belongs to at most 108 sets \(E_e\). Fix an endpoint \(y\) of \(g\). For each of three proposed central orientations, \(y\in B_e\) permits four anchor values in the long direction and three in either other direction: at most 36 anchors. Requiring \(g\in E_e\) only decreases this bound.

Sum (17) over \(W^{\mathrm{deep}}\) and bound each indicator of a nonempty boundary intersection by its cardinality. The overlap estimate proves the finite-volume inequality \(\mathbb E B_W^\square\ge(\kappa/108)\mathbb E N_{\mathrm{deep}}\). At fixed \(R,W\), both counts are bounded functions of the complete record. The accepted total-variation convergence therefore gives, for the actual original critical law,
\[
\boxed{
\begin{gathered}
\mathbb E_{\zeta_0}B_W^\square(F)\ge\frac{\kappa}{108}\mathbb E_{\zeta_0}N_{\mathrm{deep}},\\
\mathbb E_{\zeta_0}\mathfrak R_W(F)
\ge\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)
\ge\frac{c_\square\kappa}{108}\mathbb E_{\zeta_0}N_{\mathrm{deep}}.
\end{gathered}}
\tag{18}
\]
For an independent seed, take the product of the convergent internal-flow law with that same seed law before applying the record map. Each finite source component determines a finite query neighborhood, eventually contained in the outer box; the fixed ambient rule stabilizes there. Taking products and measurable images preserves total-variation convergence. Only finite-volume full flows were conditioned outside a local box; no infinite exterior-flow conditional law is assumed.

Equivalently, if \(N_{\mathrm{bd}}=|F\cap(W\setminus W^{\mathrm{deep}})|\),
\[
\mathbb E_{\zeta_0}N_W
\le\frac{108}{c_\square\kappa}\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)
+\mathbb E_{\zeta_0}N_{\mathrm{bd}}.
\tag{19}
\]
This also holds with the larger observer in place of the actual retained loss.

## Boundary of the original collar

Every internal edge midpoint and every vertex of \(B_e\) is within sup-norm distance \(3/2\) of \(m(e)\). The fixed source gap makes all \(B_e\), \(e\in W_R\), source-free for large \(R\). If \(m(e)\) is more than two units from the complement of \(R\Omega\), then \(E_e\subseteq W_R\).

The boundary of \(P\) has finitely many bounded rectangular faces. Its open sup-norm \(3\eta\)-neighborhood \(\Omega\) is a finite union of open axis-parallel boxes, whose boundary lies in finitely many bounded coordinate-plane faces. A fixed-width strip around their dilates has \(O(R^2)\) edge midpoints. Hence
\[
\boxed{
|W_R\setminus W_R^{\mathrm{deep}}|\le C_\Omega R^2,
\qquad
\mathbb E_{\zeta_0}B_{W_R}^\square(F)
\ge\frac{\kappa}{108}\mathbb E_{\zeta_0}N_{W_R}-CR^2.}
\tag{20}
\]
The boundary error is part of this comparison. Multiplying (19) by \(\sqrt{\tau_R}\) bounds the query correction by a fixed multiple of \(\sqrt{\tau_R}\mathbb E\mathfrak R_{W_R}\), plus \(CR^2\sqrt{\tau_R}\); this does not establish smallness of either budget.

## Inner band at the same staircase

For an auxiliary proof experiment only, set
\[
I_R=\{e:\operatorname{dist}_\infty(m(e),R\partial P)<2\eta R\}.
\tag{21}
\]
The target window remains \(W_R\), of width \(3\eta R\). For \(z\in Z_R\), an edge touching \(\mathcal Q_{r_R}(z)\), including a boundary-crossing edge, has midpoint within \(r_R+1/2\) of \(z\). Its boundary distance is therefore at most \(r_R+3/2<2\eta R\) for large \(R\). Every internal and crossing edge of every original screening cube belongs to \(I_R\).

Conversely, when \(e\in I_R\), every internal midpoint and every vertex of \(B_e\) has boundary distance less than \(2\eta R+3/2<3\eta R\), while every source site has boundary distance at least \(10\eta R\). Thus
\[
\boxed{I_R\subseteq W_R^{\mathrm{deep}}.}
\tag{22}
\]

Let \(D_{I_R}(s)\) be the original four-profile deficit with couplings \(\beta_c-s\) on \(I_R\) and \(\beta_c\) elsewhere, and set \(D_0=D_{I_R}(0)\). The original conditional FK screening proof applies to the same cubes: every internal and crossing coupling is softened, and the exterior induced wiring is dominated by full wiring. The same GHS boundary-field bound and union over \(|Z_R|\le CR^2\) give
\[
\begin{gathered}
\sup_{\substack{x\in\operatorname{supp}w_{1,R}\\y\in\operatorname{supp}w_{2,R}}}
G_{I_R,s}(x,y)\le CR^4e^{-\gamma R\mathfrak m(s)},
\qquad \gamma=\eta/2,\quad 0<s\le\beta_c/2,\\
\frac{D_{I_R}(s)}{D_0}\le CR^8e^{-\gamma R\mathfrak m(s)},
\qquad
\boxed{\frac{D_{I_R}(s_R)}{D_0}\le CR^{-4}.}
\end{gathered}
\tag{23}
\]
The ratio bound uses the unchanged switching upper bound and critical source-star denominator. All endpoint weights and normalization cancel as in the original thermal proof. The ball radius gives exactly the same \(\gamma\), so the final inequality uses precisely (10), with no retuned staircase.

## Original-law deep contact and retained loss

For the same complete original record, let \(T_{F,I_R}=\sum_{e\in F\cap I_R}h(\eta_e)\), so \(0\le T_{F,I_R}\le2N_{I_R}\). Hold the query rule and independent seed law fixed along auxiliary tangent cooling on \(I_R\). The finite [complete-record cooling identity](charge-stopping-core.md#cooling-and-compact-core-contact) gives
\[
\frac{D_{I_R}(s_R)}{D_0}
=\mathbb E_{\zeta_0}\left[
e^{-\tau_R T_{F,I_R}}
\frac{\Phi_{G\setminus F,I_R}(\tau_R)}{\Phi_{G,I_R}(\tau_R)}\right]
\ge\mathbb E_{\zeta_0}e^{-\tau_R T_{F,I_R}}.
\tag{24}
\]
In this equality the deficits and law are initially finite-volume quantities, and \(\Phi_{H,I_R}\) is the vacuum partition-function ratio for cooling on \(I_R\cap E(H)\). The vacuum quotient is at least one by nonnegative deletion loss. At fixed \(R\), the exponential is a bounded record observable. Total-variation record convergence and finite-window spin limits pass the inequality to the actual original critical law and canonical deficit ratio in (23). The independent seed law remains unchanged. No infinite vacuum-flow construction is needed.

Jensen and (23)–(24) yield
\(e^{-\tau_R\mathbb E T_{F,I_R}}\le\mathbb E e^{-\tau_R T_{F,I_R}}\le CR^{-4}\). Hence
\[
\boxed{
\begin{gathered}
\mathbb E_{\zeta_0}N_{I_R}\ge\frac{4\log R-\log C}{2\tau_R},\\
\begin{aligned}
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F)
&\ge\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)\\
&\ge\frac{c_\square\kappa}{216}
\frac{4\log R-\log C}{\tau_R}
\ge c\frac{\log R}{\tau_R}.
\end{aligned}
\end{gathered}}
\tag{25}
\]
These bounds hold for all sufficiently large \(R\). The retained-cost assertion follows by (18) and (22). Both final costs are evaluated in the original \(W_R\) under the original critical record law. The inner band removes the boundary-strip subtraction from this particular lower bound.

## Scope and verification

Equation (12) excludes an \(o(R)\) whole correction along the unchanged staircase. Equation (25) excludes a retained loss negligible relative to the guaranteed thermal-contact scale \(\log R/\tau_R\). The actual original-window positive entropy term
\[
S(\tau_R)=\frac{L(\tau_R)+\mathcal K(\tau_R)}{\tau_R}
\]
may be larger. Neither result determines the eventual sign of the refunded bracket, excludes a useful fixed fractional upper bound relative to \(S\), or obstructs the full compensated method. No upper rate for the query count or retained loss, and no positive continuum fourth amplitude, is obtained.

Every argument retains the original four profiles, endpoint normalization, queried zero residues, and complete adaptive rule. The response window and cooling staircase remain unchanged; \(I_R\) serves only as an auxiliary proof experiment. The argument never substitutes a filled collision component for the query set or assumes a missing desired count bound.

The complete [morphology source](../msg/query-morphology-cost.md) and [resampling source](../msg/query-boundary-resampling.md) have separate full actual-file reviews: [morphology review](../msg/query-morphology-cost-review.md) and [resampling review](../msg/query-boundary-resampling-review.md). The research lead separately read both entire sources and reviews and reconstructed the original thermal-screening and complete-record cooling interfaces. The [canonical consolidation addendum](../msg/query-boundary-resampling-review.md#canonical-consolidation-addendum) passes this full consolidation and the two scoped pointer paragraphs after explicitly checking their domains, constants, original-law passage, and scope. No numerical experiment, shared-navigation edit, or commit was used.
