# Separator cost for the critical stopping core

Research date: 2026-10-08. The vacuum edge-deletion cost of a charge-stopping record admits an enclosing-separator bound. Response edges inside the enclosure pay their bounded local degree; exterior response edges pay a Green-product sum over its boundary. Optimizing the enclosure gives a bounded geometric functional, with no collision-probability divisor. For a distant window, quadratic covering content replaces occupied volume. The stopping-record entropy identity also passes to the actual critical law at fixed source scale and finite cooling window, so the optimized cost bounds its actual critical endpoint certificate.

The argument preserves the original four fixed nonnegative smooth source profiles and normalization. It does not identify the charge-stopping core with the terminal block core, and does not supply a critical source-scale upper bound for the new averaged geometric functional.

## Critical constant and deletion cost

Write

\[
t_c=\tanh\beta_c,\qquad
a_c=\frac{t_c}{1-t_c^2},\qquad
m_*=\frac{2t_c}{1+t_c}<1.
\tag{1}
\]

Use the prescribed full critical propagator \(G_c\), and put \(K_*=2K_{\rm IR}\), so that the standing infrared bound implies
\(G_c(x,z)\le K_* /(1+\|x-z\|_\infty)\).

First work in a finite free nearest-neighbor graph \(G\subset\mathbb Z^3\), with couplings between zero and \(\beta_c\). Let \(W\) be a finite edge window, and delete a set of edges \(F\), retaining every vertex. Set \(H=G\setminus F\) and \(U=V(F)\). A deleted edge has degree zero in the vacuum mean on \(H\). The cost is

\[
\mathcal M_W(F)
=\sum_{e\in W}\left[
\mathbb E_{\nu_G^0}h(r_e)
-\mathbb E_{\nu_H^0}h(r_e)
\right]\ge0.
\tag{2}
\]

Here \(h(0)=0\), \(h(1)=h(3)=1\), \(h(2)=2\). For a present edge \(e=xy\) of tangent \(t_e\), the vacuum residue identity gives

\[
\mathbb E_{\nu_G^0}h(r_e)
=\frac{2t_e}{1-t_e^2}\,[G_G(x,y)-t_e].
\tag{3}
\]

GKS makes each term in (2) nonnegative. Moreover (3) and \(G_G(x,y)\le1\) imply

\[
0\le\mathbb E_{\nu_G^0}h(r_e)
\le\frac{2t_e}{1+t_e}\le m_*.
\tag{4}
\]

These constants remain valid along any finite cooling of tangents in \(W\), because every coupling stays at most \(\beta_c\).

## A vertex-deletion screen with coefficient one

For any finite vertex set \(B\) and vertices \(x,y\notin B\),

\[
\boxed{
0\le G_G(x,y)-G_{G\setminus B}(x,y)
\le\sum_{z\in B}G_G(x,z)G_G(y,z).
}
\tag{5}
\]

Here is a complete current proof of the upper bound. Sample two vacuum currents and let \(S_B\) be the union of their components meeting \(B\), with marked isolated vertices included. Define the remaining two-point function to be zero when an endpoint is deleted. Complete-component factorization, with the vacuum and source component revealed in either order, gives the one-pair clearing identity

\[
\mathbb E_G^{00}G_{G\setminus S_B}(x,y)
=G_G(x,y)\,
\mathbf P_G^{xy,\varnothing}(C_x\cap B=\varnothing).
\tag{6}
\]

This is the two-source version of the adopted [component clearing identity](../work/current-separator-clearing.md#exact-clearing-identity): in a complete vacuum record on \(S_B\), multiplying the remaining connected-source activity cancels the remaining vacuum normalizer, and exchanging the order of the two disjoint records gives (6).

Since \(S_B\supseteq B\), GKS and zero extension give
\(G_{G\setminus S_B}(x,y)\le G_{G\setminus B}(x,y)\). Subtract (6) from \(G_G(x,y)\) and take a union bound over \(B\). Switching at a physical marked vertex \(z\) gives exactly

\[
G_G(x,y)\,
\mathbf P_G^{xy,\varnothing}(z\in C_x)
=G_G(x,z)G_G(y,z).
\tag{7}
\]

Indeed, switching on the all-connected event produces currents with sources \(xz\) and \(yz\); their two source paths both meet \(z\), so that event is automatic in the switched ensemble. The undivided identity handles a zero two-point normalizer. Equations (6)–(7) prove (5). No positive association of current connectivity events is used.

## An enclosing separator

Let \(D\subset\mathbb Z^3\) be any finite vertex set containing \(U\). Write its ambient inner boundary as

\[
\Sigma_D=\{z\in D:\text{some nearest neighbor of }z\text{ lies outside }D\}.
\]

In a finite graph only \(\Sigma_D\cap V(G)\) needs to be deleted; using the full ambient boundary in a positive upper sum is harmless. The set \(D\) may extend beyond the outer free box.

For \(x,y\in V(G)\setminus D\),

\[
G_{G\setminus F}(x,y)
\ge G_{(G\setminus F)\setminus\Sigma_D}(x,y)
=G_{G\setminus\Sigma_D}(x,y).
\tag{8}
\]

The inequality is GKS. To see the equality, deleting \(\Sigma_D\) separates \(D\setminus\Sigma_D\) from \(G\setminus D\). Every deleted edge has both endpoints in \(D\). Restoring those that survive the vertex deletion changes only components disjoint from the two exterior vertices, and their partition factors cancel. Missing finite-box edges cannot create a crossing of this separator.

Combine (5) and (8). For an exterior response edge \(e=xy\in W\) with \(e\cap D=\varnothing\), the edge is not deleted and its tangent is unchanged. Equations (3) and (5) give

\[
\mathbb E_{\nu_G^0}h(r_e)
-\mathbb E_{\nu_{G\setminus F}^0}h(r_e)
\le2a_c\sum_{z\in\Sigma_D}G_c(x,z)G_c(y,z).
\tag{9}
\]

For an edge meeting \(D\), use (4). Define the explicit separator cost

\[
\begin{aligned}
\mathfrak B_W(D)
={}&m_*\,\#\{e\in W:e\cap D\ne\varnothing\}\\
&+2a_c\sum_{z\in\Sigma_D}
\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
G_c(x,z)G_c(y,z),
\end{aligned}
\]
\[
\mathfrak C_W(U)
=\inf_{\substack{D\subset\mathbb Z^3\ {\rm finite}\\U\subseteq D}}
\mathfrak B_W(D).
\tag{10}
\]

The collection of finite lattice sets is countable. Taking \(D\) to contain both \(U\) and \(V(W)\) gives the uniform bound

\[
\boxed{
0\le\mathcal M_W(F)
\le\mathfrak C_W(U)
\le m_*|W|.
}
\tag{11}
\]

This is a deterministic estimate for every finite \(F\). In particular, the domain in (10) may be optimized after the stopping record is known. No independence or change of source law is needed. The functional is a weighted separator bound, not an identification with a classical electrical capacity.

## A distant response window

Let \(A\) be a finite vertex set with \(U\subseteq\mathcal N_1(A)\), as holds for the [charge-stopping core](../work/charge-stopping-core.md). For an integer \(L\ge4\), define the quadratic covering content

\[
\mathcal H_{2,L}(A)
=\min\left\{
\sum_j(r_j+1)^2:
A\subseteq\bigcup_j B_\infty(a_j,r_j),\quad
a_j\in A,\quad
0\le r_j\le\lfloor L/4\rfloor
\right\},
\tag{12}
\]

where the radii are integers. This is the covering convention of the [conditional stopping-core separator bound](core-separator-bound.md). Singleton cubes show \(\mathcal H_{2,L}(A)\le|A|\).

Suppose \(\operatorname{dist}_\infty(A,V(W))\ge L\). Enlarge each cube of a minimizing cover by one lattice step and let \(D\) be their union. It contains \(U\). Its inner boundary lies in the union of the enlarged cube shells, so

\[
|\Sigma_D|\le26\sum_j(r_j+1)^2.
\]

Every shell vertex has distance at least \(L-r_j-1\ge L/2\) from every response endpoint. In particular, no response edge meets \(D\). The two Green factors in (10) are each at most \(2K_*/L\), proving

\[
\boxed{
\mathcal M_W(F)
\le\mathfrak C_W(U)
\le\min\left\{
m_*|W|,\,
\frac{208a_cK_*^2|W|}{L^2}\,
\mathcal H_{2,L}(A)
\right\}.
}
\tag{13}
\]

A dense core of diameter \(r\ll L\) can be covered with cost \(O((r+1)^2)\), even when it has order \(r^3\) vertices. The response cost therefore admits an area bound in that geometry. Equation (10), with its explicit interior-window term, remains valid when the response window is near the core; the distant-window assumption is used only in (13).

## Actual critical stopping entropy

Fix the source scale \(R\), the four original weights \(w_{i,R}(x)=b_Rf_i(x/R)\), and a finite window \(W\) of size \(m\). Fix the deterministic charge-stopping query rule. For \(u\ge0\), cool its tangents by \(t_e(u)=t_e(0)e^{-u}\). In a free box \(\Lambda\), let \(\zeta_{u,\Lambda}\) be the stopping-record law and \(D_{u,\Lambda}\) the original mixed fourth deficit.

For a fixed record \(\alpha=(\boldsymbol x,F,\eta)\), set

\[
T_{F,W}=\sum_{e\in F\cap W}h(\eta_e),\qquad
\Phi_{\Lambda\setminus F}(u)
=\frac{\Psi_{0,u}(\Lambda\setminus F)}
{\Psi_{0,0}(\Lambda\setminus F)},
\qquad
a_\Lambda(u)=\frac{\mathcal A_{u,\Lambda}}{\mathcal A_{0,\Lambda}}.
\]

The ordinary vacuum fiber gives the exact density

\[
f_{u,\Lambda}(\alpha)
=\frac{d\zeta_{u,\Lambda}}{d\zeta_{0,\Lambda}}(\alpha)
=\frac{e^{-uT_{F,W}}\Phi_{\Lambda\setminus F}(u)}{a_\Lambda(u)},
\qquad
a_\Lambda(u)=\frac{D_{u,\Lambda}}{D_{0,\Lambda}}\Phi_\Lambda(u).
\tag{14}
\]

The internal and residual window degrees use disjoint edge sets. Consequently the numerator in (14) lies in \([e^{-2mu},1]\). The full charged normalizer ratio has the same bounds, by its finite exponential-family representation. Thus

\[
\boxed{
e^{-2mu}\le f_{u,\Lambda}\le e^{2mu},\qquad
|\log f_{u,\Lambda}|\le2mu.
}
\tag{15}
\]

The baseline joint internal-flow theorem gives \(\zeta_{0,\Lambda}\to\zeta_0\) in total variation on the common countable space of finite stopping records. For each positive \(\zeta_0\)-atom, its entire finite query neighborhood eventually lies in \(\Lambda\), so the query interpretation stabilizes. Deleting its fixed finite edge set \(F\) amounts in the spin model to the bounded positive reweighting \(\exp[-\sum_{e\in F}J_e\sigma_e]\) of the established critical state. The remaining finite cooling is a second bounded local tilt. Therefore \(\Phi_{\Lambda\setminus F}(u)\) has a positive pointwise limit \(\Phi_F(u)\), with its fixed-window first derivatives also converging.

Likewise, the scalar \(a_\Lambda(u)\) converges through local spin moments and the full vacuum tilt. Its limit \(a(u)\) stays in \([e^{-2mu},1]\), so is strictly positive. Extend \(f_{u,\Lambda}=1\) off its finite-volume support. Pointwise convergence is required only on positive \(\zeta_0\)-atoms; (15), total variation and bounded convergence give

\[
\zeta_{u,\Lambda}\longrightarrow\zeta_u=f_u\zeta_0
\quad\text{in total variation},\qquad
\mathcal K(\tau):=D_{\rm KL}(\zeta_0\Vert\zeta_\tau)
=\lim_\Lambda D_{\rm KL}(\zeta_{0,\Lambda}\Vert\zeta_{\tau,\Lambda}).
\tag{16}
\]

This constructs actual critical stopping-record laws at each finite cooling parameter and their genuine relative entropy. It constructs no full infinite exterior-flow law.

Let \(M_F(u)\) denote the limiting vacuum mean window degree after deleting the fixed record edges, and let \(M_\varnothing(u)\) be the corresponding full value. Define the local scalar vacuum entropy

\[
B_0^F(\tau)=\tau M_F(0)+\log\Phi_F(\tau),\qquad
0\le B_0^F(\tau)\le2m\tau.
\]

Finite-volume means, entropies and the costs
\(\mathcal M_W(u,F)=M_\varnothing(u)-M_F(u)\in[0,2m]\)
have pointwise limits at fixed records and uniform bounds. Their record averages and their integrals over a finite \(u\)-interval therefore converge. Full charged-flow entropies, when used in the finite chain rule, are interpreted in the limit only as their bounded local exponential-family scalar limits. No global infinite-flow KL is asserted.

Put

\[
L(\tau)=\log(D_0/D_\tau),\qquad
\delta_0=-\partial_u\log D_u\big|_{u=0}\ge0.
\]

Bounded local-spin differentiation identifies the limit of the finite-volume derivative. Passing the finite stopping entropy chain rule gives the actual critical identities

\[
\boxed{
L(\tau)=\tau\delta_0
+\mathbb E_{\zeta_0}[B_0^\varnothing(\tau)-B_0^F(\tau)]
-\mathcal K(\tau),
}
\tag{17}
\]
\[
B_0^\varnothing(\tau)-B_0^F(\tau)
=\tau\mathcal M_W(0,F)
-\int_0^\tau\mathcal M_W(u,F)\,du.
\tag{18}
\]

All expectations in (17)–(18) use the original critical record law, not a cooled law.

## An averaged separator certificate

For each fixed critical record, pass the deterministic inequalities (9)–(11) through the same local spin limits, then take the infimum over finite enclosing domains. The functional \(\mathfrak C_W(U)\) is bounded by \(m_*|W|\), so its expectation is finite without a moment assumption on \(|A|\) or \(|F|\). Equations (17)–(18) yield, for \(\tau>0\),

\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathfrak C_W(V(F))
\right]_+.
}
\tag{19}
\]

This is an actual critical estimate at fixed \(R,W,\tau\), with an optimized separator cost in place of the previous occupied-volume footprint. The same four source profiles and normalization occur in \(D_0,D_\tau\), the record entropy, and the expectation.

For example, on the event \(E_L=\{\operatorname{dist}_\infty(A,V(W))\ge L\}\), (13) gives

\[
\mathbb E[\mathcal M_W(0,F)\mathbf1_{E_L}]
\le |W|\,\mathbb E\left[
\mathbf1_{E_L}
\min\left\{m_*,
\frac{208a_cK_*^2}{L^2}\mathcal H_{2,L}(A)\right\}
\right].
\tag{20}
\]

The clipping makes the right side finite even if the covering content has no known first moment. Near the window, retain the explicit interior term in (10). Neither the critical thermal-contact lower bound nor the conditional excursion theorem supplies an upper bound for this averaged separator cost on the scale needed to force a positive macroscopic fourth amplitude.

## A strict gain on actual stopping records

The area improvement occurs on positive-probability stopping records of homogeneous finite critical boxes, with four fixed source sites. Let \(n\ge2\) be even and put \(Q_n=\{0,\ldots,n-1\}^3\), \(v=(0,0,0)\), \(w=(1,0,0)\). There is a Hamiltonian cycle of \(Q_n\) containing the edge \(vw\). One explicit construction starts in each horizontal layer with the following planar cycle: traverse the row \(y=0\) from \(x=0\) to \(x=n-1\), snake through the remaining rows using \(x=1,\ldots,n-1\), finish at \((1,n-1)\), step to \((0,n-1)\), and descend the reserved \(x=0\) column to the start. Even \(n\) makes the stated endpoint of the snake correct.

Each layer cycle contains the two distinct edges \(e_A=\{(0,n-1),(1,n-1)\}\) and \(e_B=\{(0,0),(0,1)\}\). To join layers \(k\) and \(k+1\), remove the two copies of \(e_A\) when \(k\) is even and of \(e_B\) when \(k\) is odd, then add the two matching vertical edges. Each splice joins two cycles into one; an intermediate layer loses distinct splice edges. The edge \(vw\) in the bottom layer is never removed. Deleting it from the final cycle gives a Hamiltonian path \(\gamma_n\) from \(v\) to \(w\).

Use the four fixed source sites

\[
x_1=(-1,0,0),\quad x_2=(0,-1,0),\quad
x_3=(1,-1,0),\quad x_4=(1,0,-1),
\tag{21}
\]

with unit weights. The first two attach to \(v\), the last two to \(w\). In the full free box \(G_n=[-2n^2,2n^2]^3\), orient each of the four source spokes outward from its hub to its source. Put residue two on every edge of \(\gamma_n\), residue one on those four outward spokes, and zero on every other edge. Extra ambient edges, including the edge between \(x_2,x_3\), are present and assigned residue zero. Each source has divergence \(-1\); the two hub contributions are \(2+1+1=0\pmod4\); all path interiors have zero divergence. Thus this is an admissible charged residue configuration, with positive intrinsic weight \(t_c^{2n^3+2}\).

Its active support is a tree whose four leaves are exactly the four physical marks. Every active leaf-edge cut separates one mark from three, and every active path-edge cut separates two marks from two. A stopping exposed field with zero residual charge cannot omit any such edge: summing its charge equation on one side of the omitted cut would contradict that nonzero source count modulo four. Therefore every permitted query rule exposes all active edges, and its stopping core is

\[
A_n=Q_n\cup\{x_1,x_2,x_3,x_4\},\qquad |A_n|=n^3+4.
\]

The resulting deterministic query record has positive probability under the original finite source law. No statement about that probability being uniform in \(n\) is needed.

Choose the single-edge response window

\[
W_n=\{e_n\},\qquad
e_n=\{(n^2+n-1,0,0),(n^2+n,0,0)\}.
\tag{22}
\]

Its distance from \(A_n\) is exactly \(n^2\). The former volume-footprint expression obeys

\[
\frac{n^3+4}{(1+n^2+n)^2}
\le\sum_{z\in A_n}(1+d_\infty(z,e_n))^{-2}
\le\frac{n^3+4}{(1+n^2)^2},
\]

so is of order \(n^{-1}\). In contrast, the enclosure \(D_n=[-2,n]^3\) contains the entire query endpoint set \(U\subseteq\mathcal N_1(A_n)\). Its inner boundary has \(6(n+2)^2+2\) vertices and is at distance at least \(n^2-1\) from both response endpoints. The standing infrared estimate therefore gives

\[
\boxed{
\mathfrak C_{W_n}(U)
\le\frac{2a_cK_{\rm IR}^2[6(n+2)^2+2]}{(n^2-1)^2}
=O(n^{-2}).
}
\tag{23}
\]

Thus the new separator upper certificate is smaller than the old volume upper certificate by an unbounded factor on these actual stopping records. This compares upper bounds, not the true deletion cost with a matching lower bound, and asserts no typicality of the displayed record. The four point weights can be realized at lattice scale one by four fixed disjoint smooth bumps supported near the sites (21), with no change along the graph family. The calibration does not retune the source profiles in the general theorem.

## Scope

The new results are the coefficient-one vertex-deletion screen, the boundary rather than volume cost in (11)–(13), its optimized actual-law average in (19), and the fixed-window critical entropy passage. They are proved bounds, not additional assumptions about core geometry. The distant-window area gain concerns the response geometry; it does not imply that a thermally forced crossing core stays far from the window.

The [filled-root neutral estimate](../work/conditional-neutral-branch.md) remains complementary. It controls discarded terminal-core decorations through occupied-root Green convolutions, while the present separator bound controls the whole queried edge set, including essential charge-bearing parts. Neither argument permits erasing arbitrary neutral query records while forgetting their zero-edge constraints, or replacing the stopping core by the terminal core in its vacuum fiber.

No numerical scan, retuning of source profiles, navigation edit or commit is used. The critical fourth-amplitude and source-scale core-size questions remain open.
