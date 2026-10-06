# Deterministic source paths: removal of the geometric loss

Written 2026-10-06. This note proves a finite-graph cluster-removal estimate and applies it to the factorial occupation tilt that transports a current source along an entire deterministic lattice path. Under a stated two-point ratio bound, a path with order \(a^{-1}\) vertices changes the four-source connection event with probability \(O(a^{2\Delta-1})\). In particular, the one-edge pivotal term in the older source-transport formula is \(O(a^{2\Delta})\), rather than merely bounded by the four-source connection probability.

The factorial source move itself was already present for one edge in [the read-only source-transport note](../../critical-3d-ising-conformal-limit/work/current-source-transport.md), at baseline `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`. Its covariance-minus-pivotal identity is retained, not claimed as new. The new estimate here removes the pivotal contribution from a first-order Ward response under the target \(\Delta>1/2\) hypothesis, and controls whole deterministic paths. Macroscopic occupation-response cancellation remains unproved; this note does not prove conformal covariance.

**Continuation, 2026-10-06.** Equations (O2)–(O7) of [annealed-domain-mixing.md](annealed-domain-mixing.md) justify the one-edge factorial identity directly in the infinite critical law and prove that its particular global connection covariance tends to zero when the edge stays in a fixed source window and the other three sources escape. This uses a new unconditional bridge bound and an averaged source comparison; it does not use the target two-point power law. The proof still does not control the macroscopic signed conformal response. Its distinction from an ordinary or weak derivative limit is made explicit in [first-order-conformal-gap.md](first-order-conformal-gap.md).

## 1. Finite graph conventions and cluster removal

Let \(G=(V,E)\) be finite, connected, and carry strictly positive zero-field ferromagnetic couplings \(J_e\). Write

\[
w_G(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad Z_A(G)=\sum_{\partial n=A}w_G(n),\qquad g_A(G)=\frac{Z_A(G)}{Z_\varnothing(G)},\qquad G_{uv}=g_{\{u,v\}}(G).
\tag{1}
\]

The notation \(\mathbb P_G^{A,B}\) means two independent currents with sources \(A,B\). Let \(C_s\) be the vertex cluster of \(s\) in their union support. Fix an even source set \(A\), a two-source set \(B=\{s,t\}\), and assume \(A\cap B=\varnothing\). For every \(S\subseteq V\) with \(s\in S\) and \(S\cap A=\varnothing\),

\[
\boxed{
\mathbb P_G^{A,B}(C_s=S)
=\mathbb P_G^{\varnothing,B}(C_s=S)\frac{g_A(G\setminus S)}{g_A(G)}
\le\mathbb P_G^{\varnothing,B}(C_s=S).
}
\tag{2}
\]

Here \(G\setminus S\) is the induced graph on \(V\setminus S\); if a component has an odd number of \(A\)-sources, its current partition function is zero and the formula still holds.

**Proof.** The two \(B\)-sources are connected in the second current, so either both lie in \(S\) or both sides of (2) vanish. On \(C_s=S\), every edge between \(S\) and its complement has zero count in both currents. The inside current sum, constrained to have union cluster exactly \(S\), is identical for the two probability laws in (2). The outside current sums are respectively \(Z_A(G\setminus S)Z_\varnothing(G\setminus S)\) and \(Z_\varnothing(G\setminus S)^2\). Taking their normalizations gives the equality. Removing the vertices of \(S\), while leaving all \(A\)-sources, is equivalent to turning off their incident interactions and then discarding independent spins. GKS correlation monotonicity yields \(0\le g_A(G\setminus S)\le g_A(G)\), proving the inequality. No stochastic monotonicity of source-conditioned currents is assumed. \(\square\)

The switching lemma further gives, for every \(u\notin B\),

\[
\mathbb P_G^{\varnothing,\{s,t\}}(u\in C_s)
=\frac{G_{us}G_{ut}}{G_{st}}.
\tag{3}
\]

Indeed switching \(s,u\) between the currents changes their source sets to \(\{s,u\},\{u,t\}\); under these source constraints the required connection is automatic. The general switching statement is in Duminil-Copin, *Random currents expansion of the Ising model*, [arXiv:1607.06933v2](https://arxiv.org/abs/1607.06933v2), Lemma 3.1 on PDF p. 9. A counting proof is given in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/abs/1912.07973v4), Lemma 3.3 and Eq. (3.6); the rooted identity used here is also Eq. (A.10) there. Only the finite zero-field ferromagnetic identities, valid in every dimension, are used here. The preliminary draft incorrectly attributed a counting proof to pp. 10–11 of the survey; this source-location error was corrected after independent review.

Combining (2), (3), and a union bound proves the useful finite-set estimate

\[
\boxed{
\mathbb P_G^{A,B}\bigl(C_s\cap D\ne\varnothing,\ C_s\cap A=\varnothing\bigr)
\le\sum_{u\in D\setminus A}\frac{G_{us}G_{ut}}{G_{st}}.
}
\tag{4}
\]

When a vertex of \(D\) equals \(s\) or \(t\), interpret its ratio as one. The applications keep \(D\) separated from \(B\).

## 2. Path occupation identity and exact geometric gain

Take original sources \(A=\{u,r\}\), opposite sources \(B=\{s,t\}\), and a finite lattice walk \(\gamma\) from \(u\) to \(v\), where \(v,r,s,t\) are distinct. Let \(k_e\) count the traversals of edge \(e\); its parity boundary is \(\partial k=\{u,v\}\) when \(u\ne v\), and empty when \(u=v\). Put

\[
A'=A\mathbin\triangle\partial k,\qquad
T_\gamma(n)=\prod_{e\in E}\frac{(n_e)_{k_e}}{J_e^{k_e}},\qquad
(n)_k=n(n-1)\cdots(n-k+1),
\tag{5}
\]

with \((n)_0=1\) and \((n)_k=0\) for \(n<k\). A closed walk is allowed and then \(A'=A\). The factorial weights give exactly

\[
\mathbb E_G^A[T_\gamma F(n-k)]
=\frac{Z_{A'}(G)}{Z_A(G)}\mathbb E_G^{A'}F(n),\qquad
\widehat T_\gamma=\frac{Z_A(G)}{Z_{A'}(G)}T_\gamma,\qquad
\mathbb E_G^A\widehat T_\gamma=1.
\tag{6}
\]

Terms with some \(n_e<k_e\) are defined as zero. This is proved edge by edge from \((n_e)_{k_e}J_e^{n_e-k_e}/n_e!=J_e^{n_e-k_e}/(n_e-k_e)!\), followed by the change of variables \(n'=n-k\). An independent current with source set \(B\) can be retained in \(F\).

Use fixed anchors \(r,s\), so

\[
E=\{r\leftrightarrow s\},\qquad
p_A=\mathbb P_G^{A,B}(E),\qquad p_{A'}=\mathbb P_G^{A',B}(E).
\tag{7}
\]

Let \(\Gamma\) denote the vertex set of the walk. Under the final source law \(\mathbb P_G^{A',B}\), adding the deterministic current \(k\) can only create a connection. If \(E\) initially fails, \(C_s\) avoids the final source pair, while the other sourced cluster contains \(v,r\). Since the walk joins every one of its vertices to \(v\), addition creates the connection precisely when \(C_s\) intersects \(\Gamma\). Hence its gain probability is

\[
R_\gamma
=\mathbb P_G^{A',B}\bigl(E^c,\ C_s\cap\Gamma\ne\varnothing\bigr)
=\mathbb P_G^{A',B}\bigl(C_s\cap A'=\varnothing,\ C_s\cap\Gamma\ne\varnothing\bigr).
\tag{8}
\]

This also applies to a closed walk anchored at \(u\in A\). Equations (4), (6) give the complete transport statement

\[
\boxed{
\begin{aligned}
\mathbb E_G^{A,B}[\widehat T_\gamma\mathbf1_E]&=p_{A'}+R_\gamma,\\
p_{A'}-p_A&=\operatorname{Cov}_G^{A,B}(\widehat T_\gamma,\mathbf1_E)-R_\gamma,\\
0\le R_\gamma&\le\sum_{z\in\Gamma\setminus A'}\frac{G_{zs}G_{zt}}{G_{st}}.
\end{aligned}
}
\tag{9}
\]

The quantity \(\widehat T_\gamma\) is nonnegative with mean one. No smallness of its variance, entropy, or distance from one follows; §5 proves quantitative lower bounds in the opposite direction. Repeated edges require the falling factorials in (5); replacing them by powers \(n_e^{k_e}\) would make (6) false.

## 3. A macroscopic curve is asymptotically nonpivotal under a two-point bound

Set the mesh to \(a\). It is enough to assume, for the actual critical free state and the specified path/source family,

\[
\sup_{z\in\Gamma_a}G(z,s_a)\le C a^{2\Delta},\qquad
\sup_{z\in\Gamma_a}G(z,t_a)\le C a^{2\Delta},\qquad
G(s_a,t_a)\ge c a^{2\Delta},\qquad
|\Gamma_a|\le L/a.
\tag{10}
\]

These estimates concern macroscopically separated arguments. They follow from a positive separated two-point scaling limit of exponent \(\Delta\), uniformly on the relevant compact sets; they do not assume a local stress tensor, conformal symmetry, or even existence of higher-point limits. Equation (9) yields

\[
\boxed{R_{\gamma_a}\le(C^2L/c)a^{2\Delta-1}\longrightarrow0\quad\text{if }\Delta>1/2.}
\tag{11}
\]

More generally the criterion is the explicit sum in (9) tending to zero; neither a power law nor a Riesz covariance is essential for that formulation. Under the power estimates, sets with \(|\Gamma_a|=o(a^{-2\Delta})\) have vanishing gain.

The finite-graph proof is uniform in a box once its correlations obey (10). For the required order of limits, first exhaust the lattice at fixed \(a\). The spin correlation ratios in (9) converge to those of the prescribed critical free state, so (11) is valid for the resulting box limsup. In particular,

\[
\lim_{a\downarrow0}\limsup_{G\uparrow\mathbb Z^3}
\left|\mathbb E_G^{A_a,B_a}[\widehat T_{\gamma_a}\mathbf1_E]-p_{A'_a}^{\mathrm{crit}}\right|=0.
\tag{12}
\]

Here \(p_{A'_a}^{\mathrm{crit}}\) is defined from the four-spin switching identity, which is a ratio of finite spin correlations. Equation (12) does not require a separately established infinite-volume limit of a global pivotal event or of its occupation-weighted counterpart at each fixed mesh. The error statement is kept as a limsup for exactly that reason.

## 4. One-edge improvement and a closed-walk consequence

For one edge \(e=\{u,v\}\), let \(m_e=\mathbb E_G^A n_e=J_eG_{vr}/G_{ur}\). The older source-transport note defines the deletion-pivotal event \(\Pi_{u,e}\), under the original pair of currents, by requiring that deleting the single quantum on \(e\) destroys the fixed-anchor connection. Formula (6) identifies

\[
\mathbb P_G^{A,B}(\Pi_{u,e})=m_e R_e,
\qquad
R_e\le\frac{G_{us}G_{ut}}{G_{st}}.
\tag{13}
\]

Removing edge \(e\), and then restoring its even/odd count, gives \(m_e\le J_e\coth J_e\) regardless of source positions or volume. Therefore under (10),

\[
\boxed{\mathbb P_G^{A,B}(\Pi_{u,e})\le J_e\coth J_e\frac{G_{us}G_{ut}}{G_{st}}=O(a^{2\Delta}).}
\tag{14}
\]

Consequently a finite source-weighted sum of these pivotal probabilities, divided by \(a\), tends to zero for \(\Delta>1/2\). The old current Ward expression therefore has the same scaling limit as its centered occupation term alone. The remaining centered occupation term is not bounded by (14), and its special-conformal cancellation remains open.

For a closed walk anchored at \(u\), \(A'=A\) and \(\widehat T_\gamma=T_\gamma\). Equation (9) becomes

\[
0\le\operatorname{Cov}_G^{A,B}(T_\gamma,\mathbf1_E)=R_\gamma\le\sum_{z\in\Gamma\setminus A}\frac{G_{zs}G_{zt}}{G_{st}}.
\tag{15}
\]

A separated closed macroscopic curve of bounded length thus has vanishing covariance with the source-connection event under (10). This concerns a current occupation product. It does not assert that \(T_\gamma\to1\) or that every observable is insensitive to such a product. For open paths, the limiting covariance may equal a nonzero \(p_{A'}-p_A\); closed-path control therefore does not establish conformal transport invariance.

## 5. The occupation tilt is far from the original current law

The geometric smallness above cannot be upgraded to small relative entropy or a small \(L^2\) norm of the likelihood ratio. There is a finite exact obstruction. Set \(\varrho=Z_{A'}(G)/Z_A(G)\), let \(\mu=\mathbb P_G^A\), and let \(\nu\) have density \(\widehat T_\gamma\) with respect to \(\mu\). Its support event is

\[
S_\gamma=\{n_e\ge k_e\text{ for every }e\}.
\]

Changing variables \(n=m+k\) in the unweighted probability of this event gives

\[
\begin{aligned}
\mu(S_\gamma)
&=\varrho\,\mathbb E_G^{A'}
\prod_e\frac{J_e^{k_e}m_e!}{(m_e+k_e)!}\\
&\le\varrho\prod_e\frac{J_e^{k_e}}{k_e!}.
\end{aligned}
\tag{16}
\]

The inequality uses \((m+k)!/m!\ge k!\) for nonnegative integers. In particular, for a uniform coupling \(0<J<1\), a walk with \(\ell=\sum_e k_e\) traversals has \(\mu(S_\gamma)\le\varrho J^\ell\). Since \(\nu(S_\gamma)=1\), total variation in the convention \(\|\nu-\mu\|_{\mathrm{TV}}=\sup_D|\nu(D)-\mu(D)|\), Cauchy–Schwarz, and entropy conditioned on \(S_\gamma\) respectively imply

\[
\boxed{
\begin{aligned}
\|\nu-\mu\|_{\mathrm{TV}}&\ge1-\mu(S_\gamma),\\
\mathbb E_\mu\widehat T_\gamma^2&\ge\mu(S_\gamma)^{-1},\\
D(\nu\|\mu)&\ge-\log\mu(S_\gamma)
\ge\ell\log(1/J)-\log\varrho.
\end{aligned}
}
\tag{17}
\]

The entropy step follows from \(D(\nu\|\mu)=D(\nu\|\mu(\cdot\mid S_\gamma))-\log\mu(S_\gamma)\). All measures here are finite-graph current measures with Poisson tails, so the polynomial tilt has finite moments and entropy.

For a closed walk \(\varrho=1\) exactly. Thus long closed walks give total variation tending to one, second moments at least \(J^{-\ell}\), and entropy at least \(\ell\log(1/J)\), even when their connection covariance tends to zero by (15). For an open macroscopic path, the same conclusion holds whenever the separated source ratio \(\varrho\) is bounded. The strict inequality \(\beta_c(\mathbb Z^3)<1\) needed for this specialization follows, for example, from ferromagnetic comparison with a coordinate plane and \(\beta_c(\mathbb Z^2)=\tfrac12\log(1+\sqrt2)<1\); the latter value is stated in the cited Duminil-Copin survey, §1.3, PDF p. 3. Consequently an attempt to control the remaining conformal response solely by showing that the full current likelihood ratio is close to one cannot work for these deterministic path tilts.

There is also a direct nondecorrelation test. Temporarily allow the walk to join the two sources \(u,r\) of the first current, so its final source set is empty. The general factorial identity (6) still applies, although the separated-endpoint transport setting in §2 does not. Now \(\widehat T_\gamma=G_{ur}T_\gamma\), and addition of the walk to a sourceless current creates a connection from \(r\) to the opposite pair exactly when the \((\varnothing,\{s,t\})\) cluster hits the walk. Consequently

\[
\begin{aligned}
0\le\mathbb E_G^{\{u,r\},\{s,t\}}[\widehat T_\gamma\mathbf1_E]
&=\mathbb P_G^{\varnothing,\{s,t\}}(C_s\cap\Gamma\ne\varnothing)\\
&\le\sum_{z\in\Gamma}\frac{G_{zs}G_{zt}}{G_{st}}.
\end{aligned}
\tag{18}
\]

For a bounded-length macroscopic walk separated from \(s,t\), (10) makes this bound tend to zero. If the original separated connection probability tends to \(p_*>0\), then the covariance with this source-annihilating tilt tends to \(-p_*\). Thus a decorrelation hypothesis for arbitrary deterministic source paths would be false in a nonzero four-current channel. This source annihilation is outside the distinct-endpoint conformal transport problem; it is a check on the scope of a proposed proof mechanism, not a counterexample to conformal covariance.

## 5b. Randomizing the path does not remove the endpoint support obstruction

Fix three distinct vertices \(u,v,r\) and source sets \(A=\{u,r\}\), \(A'=\{v,r\}\). Let \(\pi\) be any probability distribution on finite walks from \(u\) to \(v\) in the finite graph. It may depend on the graph, couplings, endpoints, and mesh, and may have unbounded walk lengths. Define the nonnegative mixture of the normalized tilts (6),

\[
L_\pi(n)=\sum_{\gamma:u\to v}\pi(\gamma)\widehat T_\gamma(n),
\qquad \mu=\mathbb P_G^A,
\qquad d\nu_\pi=L_\pi\,d\mu.
\tag{19}
\]

The set of finite walks is countable. Tonelli and \(\mathbb E_\mu\widehat T_\gamma=1\) give \(\mathbb E_\mu L_\pi=1\), so the density is finite almost surely and \(\nu_\pi\) is a probability measure. Unlike one fixed finite polynomial tilt, a general infinite mixture need not have finite second moment or relative entropy; the lower bounds below are valid in the extended sense.

Let

\[
H=\{u\leftrightarrow v\text{ in the support of the first current alone}\},
\qquad q_G(u,v;r)=\frac{G_{uv}G_{vr}}{G_{ur}}.
\tag{20}
\]

Every path tilt vanishes outside \(H\): if its falling-factorial product is nonzero, every edge of that walk is present in the first current. Therefore \(L_\pi=0\) outside \(H\), independently of which paths were mixed. Adding an independent sourceless current can only enlarge a support cluster; switching then gives

\[
\boxed{
\mu(H)\le
\mathbb P_G^{\{u,r\},\varnothing}(u\leftrightarrow v)
=q_G(u,v;r)\le1.
}
\tag{21}
\]

The switching equality changes source sets \((\{u,r\},\varnothing)\) to \((\{u,v\},\{v,r\})\); the latter two sourced currents already supply the connection through \(v\). The last inequality also follows directly from GKS applied to \(\sigma_u\sigma_v\) and \(\sigma_v\sigma_r\). All three correlations are positive on the connected positive-coupling graph.

Since \(\nu_\pi(H)=1\), the same support inequalities used in (17) give

\[
\boxed{
\begin{aligned}
\|\nu_\pi-\mu\|_{\mathrm{TV}}&\ge1-\mu(H)\ge1-q_G(u,v;r),\\
\mathbb E_\mu L_\pi^2&\ge\mu(H)^{-1}\ge q_G(u,v;r)^{-1},\\
D(\nu_\pi\|\mu)&\ge-\log\mu(H)\ge-\log q_G(u,v;r).
\end{aligned}
}
\tag{22}
\]

These estimates are uniform over every path distribution \(\pi\). They require neither a bound on path lengths nor separated supports of the individual paths. More generally they hold for any normalized nonnegative density supported on \(H\), whether or not it has a path-mixture representation.

For the actual critical lattice, suppose the three endpoints remain mutually macroscopically separated and the required two-point bounds are

\[
G(u_a,v_a),G(v_a,r_a)\le C a^{2\Delta},\qquad
G(u_a,r_a)\ge c a^{2\Delta},\qquad \Delta>0.
\tag{23}
\]

Then \(q_a^{\mathrm{crit}}\le(C^2/c)a^{2\Delta}\). At each fixed \(a\), free-box exhaustion makes the finite spin-correlation ratio \(q_G\) converge to \(q_a^{\mathrm{crit}}\). The mixture itself may change with the box. Equation (22) remains uniform and yields the ordered bounds

\[
\begin{aligned}
\liminf_{G\uparrow\mathbb Z^3}\|\nu_{\pi,G}-\mu_G\|_{\mathrm{TV}}
&\ge1-q_a^{\mathrm{crit}},\\
\liminf_{G\uparrow\mathbb Z^3}\mathbb E_{\mu_G}L_{\pi,G}^2
&\ge(q_a^{\mathrm{crit}})^{-1},\\
\liminf_{G\uparrow\mathbb Z^3}D(\nu_{\pi,G}\|\mu_G)
&\ge-\log q_a^{\mathrm{crit}}.
\end{aligned}
\tag{24}
\]

Only the spin ratios are passed through the thermodynamic limit. No infinite-volume connection-event limit, density limit, or entropy-continuity theorem is used. Sending \(a\downarrow0\) after this limit gives total variation tending to one, second moment at least of order \(a^{-2\Delta}\), and entropy at least \(2\Delta\log(1/a)-O(1)\), uniformly over path averaging. This conclusion needs only \(\Delta>0\); the stricter \(\Delta>1/2\) belongs to the preceding geometric-gain estimate.

The result differs from the fixed-path bound in §5. Averaging can spread mass over many walks and potentially remove the exponential cost of forcing one specified path, but every resulting first current still has to visit the fixed new endpoint \(v\). Equation (21) controls that common requirement. A closed walk has \(v=u\), for which this endpoint bound is trivial and the separate length-dependent argument remains relevant. For a one-lattice-step displacement the numerator \(G_{uv}\) is a short-distance correlation, so the macroscopic bound (23) does not apply. The exact finite inequality still holds, but it supplies no asserted infinitesimal-generator obstruction.

### Observable-specific interpretation

The lower bound on full-measure distance does not decide the conformal connection observable. For a fixed opposite source current and \(E=\{r\leftrightarrow s\}\), averaging (9) gives, by nonnegativity,

\[
\mathbb E^{A,B}[L_\pi\mathbf1_E]
=p_{A'}+\overline R_\pi,
\qquad
\overline R_\pi=\sum_\gamma\pi(\gamma)R_\gamma\ge0,
\tag{25}
\]

with \(\overline R_\pi\) bounded by the average of the explicit path-visit sum in (9). If this average tends to zero, the remaining quantity is still the single centered response \(\operatorname{Cov}(L_\pi,\mathbf1_E)\). At \(p_A>0\), it can be written

\[
\operatorname{Cov}(L_\pi,\mathbf1_E)
=p_A\bigl(\mathbb E[L_\pi\mid E]-1\bigr).
\tag{26}
\]

Thus path averaging may still be useful if it gives a tractable conditional expectation in (26), or a signed switching identity for that expectation. Global small relative entropy or a small \(L^2\) likelihood norm is unavailable for every mixture by (22). No estimate making the conditional expectation tend to one is proved here. The existing closed-walk result demonstrates why this distinction matters: an occupation tilt can be globally singular while its covariance with this particular event vanishes.

There is also a bounded common-measure formulation of the same source response. Keep the opposite pair \(B=\{s,t\}\) fixed and, for any source pair \(A\) disjoint from \(B\), define

\[
h_A(C)=
\begin{cases}
g_A(G\setminus C)/g_A(G),&C\cap A=\varnothing,\\
0,&C\cap A\ne\varnothing.
\end{cases}
\qquad 0\le h_A(C)\le1.
\]

Summing the exact cluster identity (2) gives

\[
\boxed{
1-p_A=\mathbb E_G^{\varnothing,B}h_A(C_s),\qquad
p_{A'}-p_A
=\mathbb E_G^{\varnothing,B}\bigl[h_A(C_s)-h_{A'}(C_s)\bigr].
}
\tag{27}
\]

Indeed, under the \((A,B)\) law, the absence of a cross-connection is exactly the event that \(C_s\) avoids the two \(A\)-sources. Equation (2) then supplies its mass relative to the \((\varnothing,B)\) cluster law, which is common to both source positions. Unlike \(L_\pi\), the ratio observable in (27) is bounded. It measures how deleting the random opposite-pair cluster changes a two-point function relative to its undeleted value. This supplies an explicit domain-response object for further analysis; controlling its signed changes for conformal motions would still require new critical-lattice estimates. Equation (27) is a finite-graph identity and imports no infinite-volume cluster limit.

## 6. Exact finite audit

The accompanying [rational support enumeration](../code/check_current_path_transport.py) uses a six-vertex seven-edge graph with positive nonconstant couplings chosen so that \(e^{J_e}\) is rational. It sums all nonnegative current counts exactly by reducing each edge to the statuses zero, positive even, and odd, with rational weights \(1,\cosh J_e-1,\sinh J_e\). The factorial-tilted sums are also rational. There is no Poisson cutoff and no floating-point equality test.

The audit compares current partitions with independent spin enumeration, verifies three nonvacuous cluster-removal equalities and their GKS inequalities, checks (3) at every nonsource vertex, and verifies (9) for a one-edge move, a two-edge path, a walk that traverses an edge twice, and an anchored closed cycle. All gains in those four checks are strictly positive. Their decimal values, shown only for readability, are respectively \(0.0133450178\), \(0.0792463406\), \(0.0792463406\), and \(0.0520012819\). The exact identities are checked with rational arithmetic.

The same audit tests a convex mixture of two distinct paths with a common moved endpoint. It verifies mean one, vanishing density outside the first-current endpoint-hit event, and the switching upper bound for that event. In this example the first-current hit probability is approximately \(0.3517734\), strictly below the double-current ratio \(q\approx0.4586016\). It also checks the support lower bounds for total variation and the second moment after conditioning on the finite support/parity status; full-current quantities are at least these coarse quantities. Finally, it evaluates (27) for both source pairs by combining the independently enumerated current cluster law with spin correlations on every required deleted graph. These finite checks validate the support argument and distinguish the first-current event from the larger double-current event.

Run with `uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/code/check_current_path_transport.py` from the repository root. These checks audit finite formulas; they supply no evidence that (10) is established for the critical three-dimensional model.

## 7. Remaining mechanism gap

The available improvement is geometric: after positive anomalous-power input, deterministic curves cannot create an order-one connection between the separated source clusters. A conformal movement of sources still changes the probability law through the normalized factorial occupation tilt. Proving that its covariance with the connection event vanishes for the relevant simultaneous conformal movement remains necessary. The finite identities hold at all positive couplings; critical cancellation cannot follow from those identities alone. The full scaling-limit, non-Gaussianity, and higher-moment Ward problems remain open.
