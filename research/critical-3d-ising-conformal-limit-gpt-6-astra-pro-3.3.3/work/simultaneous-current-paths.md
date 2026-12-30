# Simultaneous source paths: separating connection gains from measure changes

Written 2026-10-06. This note proves a finite-graph comparison and a conditional macroscopic consequence for the prescribed critical lattice. The comparison controls the new connections created by deterministic source paths. The remaining change of the source-current measure is explicit and is not proved negligible.

The single-edge factorial transport identity and its pivotal decomposition already occur in the read-only predecessor's [current-source-transport.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/current-source-transport.md), Eqs. (2), (7), and (12). The present result adds a cluster-domination bound that remains useful for simultaneous paths of macroscopic length, including a term for a sourceless cluster joining the two path families. Merely restating the one-edge identity is not the result.

## 1. Finite model and a cluster-domination lemma

Let \(G=(V,E)\) be a finite connected graph with positive Ising couplings \(J_e\), zero magnetic field and free boundary. Use

\[
Z_A=\sum_{\partial n=A}\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad g_A=Z_A/Z_\varnothing,\qquad
G_{uv}=g_{\{u,v\}},\quad G_{uu}=1.
\tag{1}
\]

The current measure with sources \(A\) is \(\mathbb P^A\). In a pair of currents the word component always means a component of their union support. A current connects its own two sources because every support component contains an even number of sources.

Take four distinct vertices, \(A=\{y,r\}\), \(B=\{s,t\}\), and independent currents with laws \(\mathbb P^A,\mathbb P^B\). Write \(C_s\) for the union component containing \(s\). If \(C\) contains \(s,t\) and avoids \(y,r\), then

\[
\mathbb P^{A,B}(C_s=C)
=\frac{g_A(G\setminus C)}{g_A(G)}
  \mathbb P^{\varnothing,B}(C_s=C)
\le\mathbb P^{\varnothing,B}(C_s=C).
\tag{2}
\]

The last inequality is GKS monotonicity under deletion of vertices/bonds. The deleted-graph correlation is zero if its sources are disconnected.

**Proof of the equality.** All current counts on edges crossing the boundary of \(C\) are zero. The constrained internal sum is identical in the two measures: its first current has no sources and its second has sources \(s,t\). Call this sum \(H_C\), including the condition that the union component of \(s\) is all of \(C\). The exterior contributions are respectively

\[
\frac{H_C Z_A(G\setminus C)Z_\varnothing(G\setminus C)}
 {Z_A(G)Z_B(G)}
\quad\hbox{and}\quad
\frac{H_C Z_\varnothing(G\setminus C)^2}
 {Z_\varnothing(G)Z_B(G)}.
\]

Their ratio is the factor in (2). Thus the comparison does not assume stochastic monotonicity of the connection event under a change of source set.

There is a second version. If \(C_z=C\) avoids all four sources, then

\[
\mathbb P^{A,B}(C_z=C)
=\frac{g_A(G\setminus C)g_B(G\setminus C)}
 {g_A(G)g_B(G)}
 \mathbb P^{\varnothing,\varnothing}(C_z=C)
\le\mathbb P^{\varnothing,\varnothing}(C_z=C).
\tag{3}
\]

Its proof is the same factorization with two sourceless internal currents.

The switching lemma gives the two exact rooted identities

\[
\mathbb P^{\varnothing,\{s,t\}}(z\leftrightarrow s)
=\frac{G_{zs}G_{zt}}{G_{st}},
\qquad
\mathbb P^{\varnothing,\varnothing}(u\leftrightarrow v)
=G_{uv}^{\,2}.
\tag{4}
\]

For the first, switch between source pairs \(\{s,z\},\{z,t\}\) and \(\varnothing,\{s,t\}\); the admissibility condition is precisely that \(z\) join the sourced component. For the second, switch between \(\{u,v\},\{u,v\}\) and \(\varnothing,\varnothing\). These proofs also cover a repeated rooted vertex using \(G_{uu}=1\).

The primary switching statement is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3 and Eq. (3.6). Only its finite-graph identity and finite ferromagnetic correlation inequalities are used; none of that paper's four-dimensional limiting conclusions is imported.

## 2. Adding two path families

Let \(\Gamma_1,\Gamma_2\) be deterministic finite subgraphs. Every connected component of \(\Gamma_1\) must contain a vertex of \(A\); every component of \(\Gamma_2\) must contain a vertex of \(B\). Isolated vertices are allowed and included in their vertex sets. Define

\[
E_0=\{r\leftrightarrow s\text{ in the original union}\},
\qquad
E_\Gamma=\{r\leftrightarrow s
 \text{ after adjoining }\Gamma_1\cup\Gamma_2\}.
\]

Let \(R_\Gamma=\mathbb P^{A,B}(E_\Gamma\setminus E_0)\). The following estimate is unconditional:

\[
\boxed{\begin{aligned}
0\le R_\Gamma\le {}&
\sum_{u\in V(\Gamma_1)}
 \frac{G_{us}G_{ut}}{G_{st}}
+\sum_{v\in V(\Gamma_2)}
 \frac{G_{vy}G_{vr}}{G_{yr}}\\
&+\sum_{\substack{u\in V(\Gamma_1)\\v\in V(\Gamma_2)}}G_{uv}^{\,2}.
\end{aligned}}
\tag{5}
\]

The upper bound can of course be replaced by its minimum with one.

**Proof.** On \(E_0^c\), denote the distinct sourced union components by \(C_1=C_y=C_r\) and \(C_2=C_s=C_t\). Both \(C_1\cup\Gamma_1\) and \(C_2\cup\Gamma_2\) are connected. A new connection between them must have at least one of three causes:

1. A vertex of \(\Gamma_1\) lies in \(C_2\).
2. A vertex of \(\Gamma_2\) lies in \(C_1\).
3. A source-free original union component meets both \(\Gamma_1\) and \(\Gamma_2\).

To see completeness, contract each original union component to one vertex. Every \(\Gamma_1\) component already attaches to \(C_1\), and every \(\Gamma_2\) component already attaches to \(C_2\). A connecting path must therefore have a first component common to the two enlarged connected sets. If this is \(C_1\) or \(C_2\), it is case 1 or 2; otherwise it is case 3. A deterministic intersection of \(\Gamma_1\) and \(\Gamma_2\) is also covered: their common vertex belongs to one of those original components.

For a fixed \(u\), (2) and the first identity in (4) bound the probability in case 1 by \(G_{us}G_{ut}/G_{st}\); interchange the pair roles for case 2. For a fixed \(u,v\), sum (3) over source-free components containing both and use the second identity in (4). This bounds case 3 by \(G_{uv}^2\). Union bounds prove (5). When \(u=v\), this last bound is one, so the finite theorem needs no artificial disjointness assumption.

## 3. Exact simultaneous transport

Now let the original pairs be \(A_0=\{x_1,x_2\}\), \(B_0=\{x_3,x_4\}\), and the final pairs \(A_1=\{x'_1,x'_2\}\), \(B_1=\{x'_3,x'_4\}\), with four distinct sources in each tuple. For each label choose a deterministic finite walk from its original to its final vertex. A stationary label has a trivial walk containing that vertex.

For pair \(\alpha\), let \(k_{\alpha,e}\) count edge traversals of its two walks, including multiplicity; let \(\Gamma_\alpha\) be their support with all endpoint vertices. Thus

\[
\partial k_1=A_0\triangle A_1,\qquad
\partial k_2=B_0\triangle B_1.
\]

Each component of \(\Gamma_\alpha\) contains an endpoint of the corresponding final pair, as required for (5). For integer \(k\ge0\), set \((n)_k=n(n-1)\cdots(n-k+1)\), with \((n)_0=1\) and \((n)_k=0\) when \(n<k\). Define

\[
L_1(n)=\frac{g_{A_0}}{g_{A_1}}
       \prod_e\frac{(n_e)_{k_{1,e}}}{J_e^{k_{1,e}}},
\qquad
L_2(n)=\frac{g_{B_0}}{g_{B_1}}
       \prod_e\frac{(n_e)_{k_{2,e}}}{J_e^{k_{2,e}}},
\qquad L=L_1(n^{(1)})L_2(n^{(2)}).
\tag{6}
\]

All these random variables are nonnegative and have expectation one in their original source laws. The factorial identity proves, for every bounded function \(F\),

\[
\mathbb E^{A_0}[L_1(n)F(n)]
=\mathbb E^{A_1}[F(m+k_1)],
\tag{7}
\]

and similarly for the second current. This is an exact change of measure, not a small-perturbation expansion. It covers repeated edges and loops.

Let \(p_0,p_1\) be the cross-pair connection probabilities in the original and final double currents; let \(E_{\rm original}\) be the original event. After adding the walks to final currents, each original endpoint and its final endpoint are connected. Consequently (7), applied to both currents, gives

\[
\boxed{
p_1-p_0=\operatorname{Cov}^{A_0,B_0}
             (L,\mathbf1_{E_{\rm original}})
          -R_\Gamma .
}
\tag{8}
\]

Here \(R_\Gamma\) is computed in the final current law, and its bound (5) uses the final two-point functions and final pair labels. The sign of the remainder is fixed. Replacing a covariance by an absolute-moment estimate before this decomposition would lose the useful distinction.

For a single source walk, adjoining the unmoved pair's isolated endpoints adds no edges. The sharper one-path remainder is just

\[
0\le R_\gamma\le
\sum_{z\in V(\gamma)}\frac{G_{zs}G_{zt}}{G_{st}},
\tag{9}
\]

because only the first case of the topological argument can then occur. A closed walk based at one source has identical initial/final source sets; (8) becomes the nonnegative identity
\(\operatorname{Cov}(L,\mathbf1_E)=R_\gamma\). A loop far from the opposite pair can have negligible connection covariance despite a very singular occupation-product weight.

## 4. Macroscopic thin paths at a candidate critical exponent

Return to the prescribed critical free nearest-neighbor model. All assertions up to this point hold in every finite free box. For each mesh, choose the box large enough to contain the paths and approximate the finitely many required spin correlations; take this free-box limit before the mesh limit.

Suppose the two path families lie in a fixed macroscopic compact region, remain a positive macroscopic distance apart, and satisfy

\[
|V(\Gamma_\alpha)|\le C/a .
\tag{10}
\]

Suppose, in addition, the actual critical two-point function has the separated bounds used along these paths:

\[
G_{uv}\le C_K a^{2\Delta}
 \quad\hbox{for opposite-family vertices},\qquad
G_{x'_1x'_2},G_{x'_3x'_4}\ge c_Ka^{2\Delta},
\qquad \Delta>\tfrac12.
\tag{11}
\]

For example a locally uniform positive Riesz scaling limit would imply (11). It is an extra input, not a theorem about the critical model proved in this note. Source-to-opposite-path bounds are included because every final source belongs to its own path family. They remain uniform in sufficiently large free boxes: GKS gives the infinite-volume upper majorant and the two denominator correlations converge to positive values.

Then (5) yields

\[
\boxed{
R_\Gamma\le C_K
\left(a^{2\Delta-1}+a^{4\Delta-2}\right)\longrightarrow0 .
}
\tag{12}
\]

This gives an ordered finite-volume formulation without importing convergence of infinite current connection events. Let \(p_j^{\rm crit}(a)\) be the finite-volume limit of the spin ratio (14), which exists at each fixed mesh because its two denominator correlations are positive. Precisely,

\[
\lim_{a\downarrow0}\limsup_{\Lambda\uparrow\mathbb Z^3}
\left|\operatorname{Cov}^{A_0,B_0}_{\Lambda}
(L,\mathbf1_{E_{\rm original}})
-\bigl[p_1^{\rm crit}(a)-p_0^{\rm crit}(a)\bigr]\right|=0.
\tag{12a}
\]

For each fixed \(a\), sufficiently large boxes have both final-pair denominators at least \((c_K/2)a^{2\Delta}\), so (12) holds uniformly there. Finite spin correlations make \(p_j^\Lambda(a)\to p_j^{\rm crit}(a)\); combine this with (8). A diagonal sequence of boxes is valid only if these ratio errors tend to zero and the denominators are approximated relatively. Mere absolute approximation to correlations that themselves tend to zero would not suffice.

More generally, for path sets with \(O(a^{-s_1})\), \(O(a^{-s_2})\) vertices, the three errors are respectively

\[
O(a^{2\Delta-s_1}),\qquad
O(a^{2\Delta-s_2}),\qquad
O(a^{4\Delta-s_1-s_2}).
\tag{13}
\]

Thus \(s_1,s_2<2\Delta\) is a sufficient regime. This is a vertex-count estimate, not a claim about a fractal dimension without counting bounds. Surface-size path sets with \(s_\alpha=2\) are outside the stated regime when \(\Delta<1\).

The finite bound (5) remains available without any exponent hypothesis. A valid alternative is to estimate its three explicit sums using the actual critical correlations. The ordinary infrared bound alone does not presently make these source-normalized sums small.

## 5. What this does and does not do for conformality

The switching identity for four distinct spins is

\[
U_4(x_1,x_2,x_3,x_4)
=-2G_{x_1x_2}G_{x_3x_4}p(x_1,x_2,x_3,x_4).
\tag{14}
\]

If the normalized two-point function has the required conformal covariance, four-point conformal covariance is equivalent to invariance of this dimensionless \(p\). In a small regular segment of a conformal flow, the four endpoints can be moved by separated deterministic paths of length \(O(a^{-1})\). Equations (8) and (12) then leave the following exact target:

\[
\operatorname{Cov}^{A_0,B_0}
(L_{\Gamma_1}L_{\Gamma_2},\mathbf1_{E_{\rm original}})
\longrightarrow0
\quad\hbox{for those conformally related endpoint tuples.}
\tag{15}
\]

Subject to existence of the separated limits and (11), (15) is both necessary and sufficient for four-point invariance for the chosen finite map. A general permitted Möbius map would also require a valid finite decomposition into regular flow segments and the other generators, with all tuples avoiding poles and collisions. No full hierarchy result follows from (15) alone.

The measure factor in (6) is not close to one merely because \(R_\Gamma\) is small. It can vanish on most current configurations and be large on a rare event. The exact equality \(\mathbb EL=1\), positivity of currents, and vanishing path-induced connection probability do not bound its centered covariance with the macroscopic connection event. No claim of such decorrelation is made.

The useful change in the obstruction is therefore precise: the geometric gain from both finite source paths is controlled, including bridges carried by a sourceless component. What remains is a response of the unchanged macroscopic connection observable to a specified positive source-measure tilt. Proving that signed response vanishes for conformal motions while preserving a nonzero \(p\) would be a genuine additional dynamical step.

### Why decoupling for every thin source motion would be too strong

Assume the positive Riesz two-point limit and a continuous separated limit \(p\). If the covariance in (15) vanished for every separated deterministic source motion, then (8) and (12) would make \(p\) constant on the configuration space of four distinct points: in three dimensions any two tuples can be connected by finitely many single-source motions avoiding the other three points.

Switching the pairing in (14) gives the exact finite bound

\[
0\le p_{12|34}
\le \min\left\{1,\frac{G_{13}G_{24}}{G_{12}G_{34}},
                    \frac{G_{14}G_{23}}{G_{12}G_{34}}\right\}.
\tag{16}
\]

In the limit, keep the within-pair separations fixed and move the second pair distance \(R\) from the first. The right side is \(O(R^{-4\Delta})\), so the hypothetical constant must be zero. Thus such a universal decoupling statement would annihilate the connected four-point sector. It cannot be the mechanism for retaining a positive non-Gaussian four-point defect. The useful target is covariance cancellation under conformal motions, with dependence on conformal cross ratios allowed; arbitrary endpoint changes must remain distinguishable.

## 6. Verification

The proofs above use exact factorial reweighting, cluster factorization, finite GKS and switching. The [independent review](review-current-paths.md) checked the two-family topology, the source-free component term, repeated edges, and the sign and normalization of (8); its ordered-limit clarification is incorporated in (12a).

[The exact checker](../code/check_simultaneous_current_paths.py) and [its results](../output/simultaneous-current-path-checks.json) use a nearest-neighbor eight-cycle. The check includes a strictly positive connection gain carried only by a sourceless component; this prevents the third term of (5) from being a vacuous test. It also covers repeated edge traversals and intersecting deterministic paths, and compares current partitions with independent spin enumeration. All current occupations are summed analytically through support/parity weights, without a cutoff. A first proposed six-vertex test geometry could not isolate a sourceless bridge because deleting that bridge's component disconnected a final source pair; it was replaced by the eight-cycle for this specific reason.

Finite enumeration verifies the stated identities and comparison on these examples; (11), (15), and the original critical-limit proposition remain unproved.
