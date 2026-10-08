# Query morphology and the retained cost

Research date: 2026-10-08. A complete charged query record in the unchanged thermal collar obeys the deterministic tradeoff
\[
B_{W_R}^{\square}(F)
+\frac{|F\cap W_R|}{(2\lfloor\eta R\rfloor+1)^2}
\ge\lfloor\eta R\rfloor.
\]
Thus either a volume-order number of collar edges is queried or a linear number of retained collar edges share plaquettes with queried edges. The actual retained-loss floor converts this geometry into a cost bound. A lower bound on the homogeneous refund coefficient, combined with the existing staircase cap, then gives an unconditional linear lower bound for the entire correction in the refunded certificate. No comparison of that correction with its positive entropy term is asserted.

## Unchanged collar and record

Use exactly the four original nonzero nonnegative smooth profiles, their product endpoint weights and common normalization, and the prescribed homogeneous critical free state. Retain the fixed geometry from [fourth-monotone-response.md](../work/fourth-monotone-response.md#fixed-source-excluding-geometry): a finite union \(P\) of physical cubes contains the first source support in its interior and misses the other three. Every source support has sup-norm distance at least \(10\eta\) from \(\partial P\), and
\[
\Omega=\{u:\operatorname{dist}_\infty(u,\partial P)<3\eta\},
\qquad
W_R=\{e:\text{the midpoint of }e/R\text{ lies in }\Omega\}.
\tag{QM1}
\]
Let
\[
Z_R=\{z\in\mathbb Z^3:\operatorname{dist}_\infty(z,R\partial P)\le1\},
\qquad r=\lfloor\eta R\rfloor.
\]
For all sufficiently large \(R\), \(r\ge1\), and the accepted collar construction ensures that every edge touching
\[
\mathcal Q_r(z)=\{w:\|w-z\|_\infty\le r\}
\]
belongs to \(W_R\), for every \(z\in Z_R\).

Fix a complete charge-stopping record with queried edges \(F\), including queried zero residues. Its exposed active graph is connected and contains all four sampled physical marks. Every edge of that active graph belongs to \(F\). These are the accepted [stopping-core properties](../work/charge-stopping-core.md#fixed-law-and-stopping-rule); no filled collision component is used below.

Write
\[
N_W(F)=|F\cap W|,
\qquad
B_W^\square(F)
=\#\left\{e\in W\setminus F:
\begin{array}{l}
\text{some elementary plaquette contains }e\\
\text{and an edge of }F
\end{array}\right\}.
\tag{QM2}
\]
The boundary counts distinct retained response edges. Its queried witness need not lie in \(W\).

## Crossing cube

Choose a path in the exposed active graph from the sampled source-1 mark to the sampled source-2 mark. Its linearly interpolated lattice path crosses \(R\partial P\), so it visits a vertex \(z\in Z_R\). Both source marks are outside \(\mathcal Q_r(z)\): their distance from \(R\partial P\) is at least \(10\eta R\), whereas that of \(z\) is at most one.

Follow the path from \(z\) toward one of those marks and stop when its sup-norm distance from \(z\) first reaches \(r\). All edges of this segment belong to \(F\), and the segment stays in \(\mathcal Q_r(z)\). At its endpoint some coordinate \(i\) has signed displacement \(\varepsilon r\), for \(\varepsilon\in\{-1,1\}\). The segment therefore crosses each of the \(r\) coordinate intervals from \(\varepsilon k\) to \(\varepsilon(k+1)\), \(0\le k<r\).

For each such \(k\), consider the transverse array of parallel edges
\[
\mathcal A_k=
\left\{
\{z+\varepsilon k\mathbf e_i+w,\,
z+\varepsilon(k+1)\mathbf e_i+w\}:
w_i=0,\ \|w\|_\infty\le r
\right\}.
\tag{QM3}
\]
The offsets \(w\) are lattice vectors. Every array has \((2r+1)^2\) edges, all inside \(\mathcal Q_r(z)\), and hence all in \(W_R\). The arrays are pairwise disjoint as edge sets. The path segment supplies at least one queried edge in every \(\mathcal A_k\), including when it crosses the chosen coordinate interval more than once.

Two neighboring positions in a transverse array correspond to opposite parallel edges of one elementary plaquette. That plaquette lies inside the same cube. The two-dimensional array is connected under these transverse nearest-neighbor moves.

## Coordinate-array tradeoff

Call an array full if every one of its edges belongs to \(F\), and let \(j\) be the number of full arrays. Their disjointness gives
\[
N_{W_R}(F)\ge j(2r+1)^2.
\]
Each of the remaining \(r-j\) arrays contains a queried edge and an unqueried edge. Along a transverse array path between them, a queried position is next to an unqueried position. The unqueried parallel edge shares an elementary plaquette with a queried edge, so it belongs to the boundary in (QM2). Edges selected from different arrays are distinct. Consequently
\[
B_{W_R}^\square(F)\ge r-j.
\]
Combining these two inequalities proves

\[
\boxed{
B_{W_R}^\square(F)
+\frac{N_{W_R}(F)}{(2r+1)^2}\ge r,
\qquad r=\lfloor\eta R\rfloor.
}
\tag{QM4}
\]

The argument uses only the queried active crossing, the fixed collar cube, and finite coordinate arrays. It applies to every complete query record, independently of query order, the observed zero residues, and the size of the record outside \(W_R\).

In particular, every record satisfies the unconditional alternative
\[
\boxed{
N_{W_R}(F)\ge\frac{r(2r+1)^2}{2}
\quad\text{or}\quad
B_{W_R}^\square(F)\ge\frac r2.
}
\tag{QM5}
\]
For large \(R\), the two thresholds are respectively at least \(cR^3\) and \(cR\), with constants depending only on the fixed collar geometry.

## Retained-loss consequence

Retain
\[
t_c=\tanh\beta_c,\qquad a_c=\frac{t_c}{1-t_c^2},\qquad
c_\square=2a_c\beta_c^3e^{-40\beta_c}>0.
\]
The accepted [plaquette floor](../work/retained-plaquette-cost-floor.md) gives
\(\mathcal M_W^{\mathrm{ret}}(F)\ge c_\square B_W^\square(F)\). The [refunded observer](../work/queried-edge-cost-refund.md#retained-edge-observer) satisfies
\(\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)\). Therefore (QM4) gives

\[
\boxed{
\mathfrak R_{W_R}(F)
\ge\mathcal M_{W_R}^{\mathrm{ret}}(F)
\ge c_\square
\left[r-\frac{N_{W_R}(F)}{(2r+1)^2}\right]_+.
}
\tag{QM6}
\]

Apply this pointwise statement to the actual original critical record law \(\zeta_0\). The count and both costs are bounded at each fixed finite window. Convexity of the positive part yields
\[
\boxed{
\mathbb E_{\zeta_0}\mathfrak R_{W_R}(F)
\ge\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\mathrm{ret}}(F)
\ge c_\square
\left[r-\frac{\mathbb E_{\zeta_0}N_{W_R}(F)}{(2r+1)^2}\right]_+.
}
\tag{QM7}
\]
Thus a query-count upper estimate can have a retained-cost consequence in the opposite direction: if the mean count is subvolume, this formula forces a linear retained-cost floor. No such count estimate is assumed in (QM4)–(QM7).

## Lower bound on the refund coefficient

Let
\[
v_c=2a_c[G_c(0,\mathbf e_1)-t_c],\qquad p_c=v_c/2.
\]
The established plaquette comparison gives \(0<v_c<1\), so \(0<p_c<1/2\).

The single-edge vacuum tilt has an exact elementary form. In any finite graph, the Ising even-subgraph polynomial is \(A+t_eB\) as a function of one edge tangent, with nonnegative coefficients. The vacuum residue polynomial is its square. Thus the vacuum degree at that edge has the binomial law with two trials and parameter \(p=t_eB/(A+t_eB)\), and its mean is \(2p\). Equivalently, its single-edge cooling ratio is
\[
\frac{\Psi_0(t_e e^{-u})}{\Psi_0(t_e)}
=(1-p+p e^{-u})^2.
\]
At fixed edge, the local-spin limit sends \(p\) to \(p_c\). This passes the finite scalar identity without introducing an infinite vacuum-flow law. The resulting mean after cooling only that edge is
\[
\nu_{\mathrm{one}}(u)
=\frac{2p_c e^{-u}}{1-p_c+p_c e^{-u}}.
\tag{QM8}
\]

In the homogeneous comparison model used for the refund, every edge tangent is \(t_ce^{-u}\). At the displayed edge this is the same tangent as in the single-edge perturbation, and all other couplings are no larger. GKS for its endpoint correlation therefore gives
\[
v_{\mathrm{hom}}(u)\le\nu_{\mathrm{one}}(u).
\]
The comparison can be made in finite free boxes before taking the fixed-edge limits. For \(0\le u\le1\),
\[
\begin{aligned}
v_c-v_{\mathrm{hom}}(u)
&\ge v_c-\nu_{\mathrm{one}}(u)\\
&=\frac{v_c(1-p_c)(1-e^{-u})}
{1-p_c+p_c e^{-u}}\\
&\ge v_c(1-p_c)e^{-1}u.
\end{aligned}
\]
Here the denominator is at most one, and \(1-e^{-u}\ge e^{-1}u\). Hence the exact homogeneous coefficient obeys

\[
\boxed{
\epsilon_c(\tau)
=\frac1\tau\int_0^\tau[v_c-v_{\mathrm{hom}}(u)]\,du
\ge c_{\mathrm{lin}}\tau,
\qquad
c_{\mathrm{lin}}=\frac{v_c(1-p_c)}{2e}>0,
\quad 0<\tau\le1.
}
\tag{QM9}
\]

This complements the accepted upper bound \(\epsilon_c(\tau)\le C\sqrt\tau\). Neither estimate claims the exact critical asymptotic of the coefficient.

## The original staircase and the whole correction

The [unchanged staircase](../work/fourth-monotone-response.md#a-deterministic-vanishing-weakening) is
\[
s_R=\frac{\beta_c}{2n_R},\qquad n_R\le\lfloor R\rfloor,\qquad
\tau_R=\log\frac{t_c}{\tanh(\beta_c-s_R)}\longrightarrow0.
\]
In particular \(s_R\ge\beta_c/(2R)\). Since
\[
\beta_c-\operatorname{arctanh}(t_ce^{-u})
=\int_0^u\frac{t_ce^{-v}}{1-t_c^2e^{-2v}}\,dv
\le a_cu,
\]
the tangent parameter satisfies the lower bound
\[
\boxed{\tau_R\ge\frac{\beta_c}{2a_cR}.}
\tag{QM10}
\]
This uses the actual integer cap of the existing staircase. No new weakening parameter is chosen.

For any \(N\ge0\), \(r\ge1\), and \(\epsilon\ge0\), elementary minimization gives
\[
c_\square\left[r-\frac{N}{(2r+1)^2}\right]_+
+\epsilon N
\ge r\min\{c_\square,\epsilon(2r+1)^2\}.
\]
Applying this to (QM6) proves, for every complete record,
\[
\boxed{
\mathcal M_{W_R}^{\mathrm{ret}}(F)
+\epsilon_c(\tau_R)N_{W_R}(F)
\ge r\min\{c_\square,\epsilon_c(\tau_R)(2r+1)^2\}.
}
\tag{QM11}
\]
The same lower bound holds with \(\mathfrak R_{W_R}\) in place of the actual retained loss.

For all sufficiently large \(R\), \(\tau_R\le1\), \(r\ge\eta R/2\), and (QM9)–(QM10) imply
\[
\epsilon_c(\tau_R)(2r+1)^2
\ge c_{\mathrm{lin}}\frac{\beta_c}{2a_cR}\,\eta^2R^2
=c_1R.
\]
This exceeds the fixed positive \(c_\square\) eventually. Therefore the actual whole correction in the refunded certificate has the unconditional pathwise floor

\[
\boxed{
\begin{aligned}
\mathfrak R_{W_R}(F)+\epsilon_c(\tau_R)N_{W_R}(F)
&\ge
\mathcal M_{W_R}^{\mathrm{ret}}(F)
+\epsilon_c(\tau_R)N_{W_R}(F)\\
&\ge c_\square r
\ge\frac{c_\square\eta}{2}R.
\end{aligned}
}
\tag{QM12}
\]
Taking the original-law expectation preserves (QM12). Replacing the exact coefficient by its larger explicit upper estimate \(C\sqrt{\tau_R}\) cannot lower this correction.

## Scope and verification

The new morphology tradeoff is deterministic and uses \(F\), not a filled current component. The complete-record property supplies its active crossing. The local cost conversion and the staircase calculation then force a linear raw correction budget, without a moment assumption on the full record or a desired query-count bound imposed as a hypothesis.

This rules out making that whole correction \(o(R)\) along the unchanged staircase. It does not compare it with
\[
S(\tau_R)=\frac{L(\tau_R)+\mathcal K(\tau_R)}{\tau_R}.
\]
It therefore establishes neither positivity nor eventual nonpositivity of the refunded entropy bracket, and is not an obstruction to the full compensated method. No upper bound on the query count, retained loss, or continuum fourth deficit is obtained.

The thermodynamic-limit author independently checked the coordinate-array argument before this source was written and supplied the single-edge lower-modulus calculation. The joint-source author independently checked that calculation and its use of the original staircase. The [complete actual-file review](query-morphology-cost-review.md) passed every equation (QM1)–(QM12), separately checking the geometry, coefficient comparison, staircase, and scope. No numerical experiment, changed source profile, navigation edit, or commit was used.
