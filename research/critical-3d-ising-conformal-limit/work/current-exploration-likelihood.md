# Likelihood of a stopped current exploration

Written 2026-09-29. Stopping a current exploration integrates the unvisited edges into residual source partition functions. For the entire root component on a connection event, those residual sources disappear, giving an exact likelihood for the weighted fourth defect. Its partition term admits bounds through the explored component's covariance potential or edge boundary.

These identities do not yet close a thermal comparison. A four-cycle shows that an unqueried changed edge can alter the connection probability. An induced nearest-neighbor comb shows the opposite problem: exploring the entire root component can retain extensive entropy from branches that do not affect that probability. The remaining task is control of the conditional likelihood, rather than merely counting changed edges that were queried.

The model and objective are those of [the entry](../ENTRY.md). The [full-current budget](current-tilt-budget.md), [parity comparison](parity-holder-transfer.md), and [Hölder transfer](current-holder-transfer.md) are unchanged.

## A general stopped record

Work on a finite free graph \(\mathcal G=(V,E)\), with zero field. Write

\[
w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_{J,H}^{A}=\sum_{\substack{n\text{ on }H\\\partial n=A}}w_J(n).
\]

The notation \(H\) may specify an edge-deleted graph on the original vertex set. Omit \(A\) for the empty source set. Fix feasible even source sets \(A_0,B_0\), and sample independent currents with those sources.

Consider a deterministic adaptive procedure that reveals both current counts on successive edges. Its next query and its stopping decision depend only on the counts already revealed. A terminal record \(r\) includes its query history, the revealed edge set \(F\), and the restricted currents \(n_F,m_F\). Define

\[
A_r=A_0\triangle\partial n_F,\qquad
B_r=B_0\triangle\partial m_F,\qquad
H_r=(V,E\setminus F).
\]

For every valid terminal record,

\[
\boxed{
\mathbb P_J^{A_0,B_0}(r)=
\frac{w_J(n_F)w_J(m_F)
Z_{J,H_r}^{A_r}Z_{J,H_r}^{B_r}}
{Z_{J,V}^{A_0}Z_{J,V}^{B_0}}.
}
\tag{1}
\]

Indeed, the stopping rule imposes no restriction on unqueried edges beyond the two residual source constraints. Summing their weights proves (1). A procedure using an independent random seed can be treated after conditioning on that seed.

Let \(K\ge L\ge0\), with \(L_e>0\) on every changed edge; unchanged zero edges are allowed. The exact likelihood of the stopped record is

\[
\boxed{
\frac{\mathbb P_L^{A_0,B_0}(r)}
{\mathbb P_K^{A_0,B_0}(r)}
=
\prod_{e\in F:\,K_e>0}
\left(\frac{L_e}{K_e}\right)^{n_e+m_e}
\frac{Z_{L,H_r}^{A_r}Z_{L,H_r}^{B_r}}
{Z_{K,H_r}^{A_r}Z_{K,H_r}^{B_r}}
\frac{Z_{K,V}^{A_0}Z_{K,V}^{B_0}}
{Z_{L,V}^{A_0}Z_{L,V}^{B_0}}.
}
\tag{2}
\]

An unchanged zero edge contributes one. Positivity of the changed lower couplings keeps the feasible supports the same. Records retaining only parity or union support are obtained by summing compatible count records; that operation does not justify dropping the residual partition factors.

The residual sources matter even when the procedure stops at a first witnessed connection. In general,

\[
\partial_{J_e}\log Z_{J,H}^{A}
=\frac{Z_{J,H}^{A\triangle\partial e}}{Z_{J,H}^{A}},
\qquad e\in E(H).
\tag{3}
\]

This need not be an ordinary two-point function bounded by one. For a single edge with its endpoints as sources, it equals \(\coth J_e\). A likelihood bound involving only changed queried edges therefore requires additional control of the source partition functions on the remaining graph.

## The root-component defect measure

Now fix a nonzero nonnegative spin weight \(f\) on \(V\), and put

\[
M=\sum_xf_x\sigma_x,\qquad
\chi_J=\mathbb E_JM^2,\qquad
U_J=-\kappa_{4,J}(M).
\]

Use the positive weighted source-current measure from [the Hölder note](current-holder-transfer.md#positive-current-sum). Its source labels are \((x,y,z,w)\), the currents have sources \(xy\) and \(zw\), and the event \(\mathcal E\) is \(x\leftrightarrow z\) in their union. Pairs denote symmetric difference, including repeated labels.

Let \(C=C_{n+m}(x)\) be the entire root union component. On \(\mathcal E\), all four labels lie in \(C\): each current connects its two distinct sources, while a repeated pair is already at one vertex. For a component record

\[
\omega=(x,y,z,w,A,n_A,m_A),\qquad A=C,\qquad R=V\setminus A,
\]

all crossing current counts are zero, the internal union is connected on \(A\), and both currents on \(R\) are sourceless. Define the finite positive measure

\[
d\mathfrak m_J(\omega)=
f_xf_yf_zf_w\,
w_J(n_A)w_J(m_A)
\frac{Z_{J,R}^{\,2}}{Z_{J,V}^{\,2}},
\tag{4}
\]

on records satisfying these source and component constraints. Exterior summation and the sourced-current identity give

\[
\mathfrak m_J(\Omega)=\frac{U_J}{2}.
\tag{5}
\]

Consequently

\[
Q_J^{\mathcal E}=\frac{2\mathfrak m_J}{U_J}
\]

is precisely the weighted source-current law conditioned on connection, projected onto this component record. Nonpositivity of the four-spin Ursell functions gives \(U_J\ge2\sum_xf_x^4>0\), so the normalization is well defined.

Set \(\lambda_e=\log(K_e/L_e)\) on changed edges, and zero on unchanged edges. The exact stopped defect likelihood is

\[
\mathcal L_{K,L}(\omega)=
\exp\left[-\sum_{e\subset A}\lambda_e(n_e+m_e)\right]
\left(\frac{Z_{L,R}}{Z_{K,R}}\right)^2
\left(\frac{Z_{K,V}}{Z_{L,V}}\right)^2.
\tag{6}
\]

Thus

\[
\boxed{\frac{U_L}{U_K}
=\mathbb E_{Q_K^{\mathcal E}}\mathcal L_{K,L}.}
\tag{7}
\]

No source-variance factor occurs in (7). For the normalized connection probability \(p_J=U_J/(2\chi_J^2)\), one additionally has
\(p_L/p_K=(\chi_K/\chi_L)^2\,\mathbb E_{Q_K^{\mathcal E}}\mathcal L_{K,L}\).

## Exact linear-path score

Use the linear weakening path

\[
q_e=K_e-L_e\ge0,\qquad
J_e(s)=K_e-sq_e,\qquad0\le s\le1.
\]

For an edge \(e=\{a,b\}\), write \(G_s(e)=G_{J(s),V}(a,b)\), and extend the deleted-domain correlation by zero when an endpoint is outside \(R\). Define

\[
\Delta_s(A;e)=
G_{J(s),V}(a,b)
-\mathbf1_{\{a,b\in R\}}G_{J(s),R}(a,b),
\qquad
D_s(A)=\sum_eq_e\Delta_s(A;e).
\tag{8}
\]

GKS domain monotonicity gives \(\Delta_s(A;e)\ge0\). Differentiating the exact weight (4) gives the score

\[
\boxed{
\mathcal S_s(\omega)
=
2D_s(A)
-\sum_{e\subset A}\frac{q_e}{J_e(s)}(n_e+m_e),
\qquad
\frac{d}{ds}\log U_{J(s)}
=\mathbb E_{Q_{J(s)}^{\mathcal E}}\mathcal S_s.
}
\tag{9}
\]

Only changed edges occur in the sum, and their couplings remain positive. The factorial current weights justify termwise differentiation on this compact positive-coupling interval. Equivalently, all quantities can be differentiated through finite spin moments.

For a fixed record, integrating (9)'s first formula yields

\[
\log\mathcal L_{K,L}
=
-\sum_{e\subset A}\lambda_e(n_e+m_e)
+2\int_0^1D_s(A)\,ds.
\tag{10}
\]

The negative occupation term and the positive domain-response term are both essential. No sign of their average is asserted. In particular, (9) does not prove monotonicity of the fourth defect.

## A component-potential bound

For \(e=\{a,b\}\), the [vertex-deletion upper bound](current-boundary-comparison.md#a-deletion-upper-bound) and GKS give

\[
\Delta_s(A;e)\le
\min\left\{
G_K(a,b),
\sum_{u\in A}G_K(a,u)G_K(b,u)
\right\}.
\tag{11}
\]

When \(a,b\notin A\), apply the deletion bound and then dominate its correlations by those at \(K\). If, for example, \(a\in A\), the term \(u=a\) in the sum is \(G_K(a,b)\), so the same upper bound still holds. The other bound in the minimum follows directly from nonnegativity of the deleted correlation.

Put

\[
\mathcal V_K(A;q)=
\sum_{e=\{a,b\}}q_e
\min\left\{
G_K(a,b),
\sum_{u\in A}G_K(a,u)G_K(b,u)
\right\}.
\]

Then (6)–(11) prove

\[
\boxed{
\mathcal L_{K,L}(\omega)
\le
\exp\left[
-\sum_{e\subset A}\lambda_e(n_e+m_e)
+2\mathcal V_K(A;q)
\right],
\qquad
\frac{U_L}{U_K}
\le
\mathbb E_{Q_K^{\mathcal E}}
e^{2\mathcal V_K(C;q)}.
}
\tag{12}
\]

This is an actual Ising comparison in terms of the explored component. The last inequality discards the nonpositive occupation term. It requires an exponential-moment estimate under the connection-conditioned law, not merely an unconditioned cluster-mass estimate.

For orientation, on a nearest-neighbor graph, suppose \(q_e\le s\) on a box of side \(O(N)\), zero elsewhere, and \(G_K(a,b)\le C(1+|a-b|)^{-p}\), \(1\le p\le3/2\). The sum without its minimum is at most

\[
Cs\sum_{u\in A}
\sum_{\substack{a\text{ an endpoint}\\\text{of a changed edge}}}
(1+|a-u|)^{-2p}.
\tag{13}
\]

The inner sum is \(O(N^{3-2p})\) for \(p<3/2\), or \(O(\log(2+N))\) at \(p=3/2\), uniformly in \(u\). This observation does not control the required conditional exponential moment. Keeping the minimum in (12) can be substantially sharper.

### A boundary-factor alternative

Let \(\partial_EA\) be the edges between \(A\) and \(R\). Factor the partition function as

\[
\frac{Z_{J,V}}{Z_{J,A}Z_{J,R}}
=
\mathbb E_{J,A}\otimes\mathbb E_{J,R}
\exp\left(\sum_{e\in\partial_EA}J_e\sigma_e\right)
=:\mathcal C_J(A).
\]

The independent zero-field measures on \(A,R\) have zero one-spin means. Jensen's inequality and the pointwise upper bound on the exponential therefore give

\[
1\le\mathcal C_J(A)\le
\exp\left(\sum_{e\in\partial_EA}J_e\right).
\]

Substituting this factorization in (6) proves

\[
\boxed{
\mathcal L_{K,L}(\omega)
\le
e^{\,2\sum_{e\in\partial_EA}K_e}
\exp\left[-\sum_{e\subset A}\lambda_e(n_e+m_e)\right]
\left(\frac{Z_{K,A}}{Z_{L,A}}\right)^2.
}
\tag{14}
\]

This removes the unvisited volume at the price of a boundary factor that does not vanish with the weakening. It is another exact reduction, not a closed thermal estimate.

## An unqueried edge can change connection

Take the nearest-neighbor four-cycle \(a-b-c-d-a\). The first current has sources \(ab\), and the second has sources \(cd\). Write

\[
\tau_{ab}=A,\qquad \tau_{cd}=B,\qquad
\tau_{bc}=\tau_{da}=h,\qquad \tau_e=\tanh K_e.
\]

The first source parity is either the single edge \(ab\), of weight \(A\), or the complementary three-edge path, of weight \(Bh^2\). The second has corresponding weights \(B\) and \(Ah^2\). The connection event \(\mathcal E=\{a\leftrightarrow c\}\) fails only when both short parities occur and both cross edges have closed even-parity support. Hence

\[
\boxed{
\mathbb P^{ab,cd}(\mathcal E^c)
=\frac{AB(1-h^2)^2}{(A+Bh^2)(B+Ah^2)}.
}
\tag{15}
\]

At \(A=B=h=1/2\), the connection probability is \(16/25\). Weakening only \(ab\) to \(A=1/4\) changes it to \(2/3\).

A valid first-witness procedure queries the union support on \(bc\), stops with connection if it is open, and otherwise queries \(da\). These two unchanged edges determine the event. The changed edge \(ab\) is never queried, on any branch. Nevertheless the connection-event relative entropy is strictly positive:

\[
\operatorname{kl}\!\left(\frac23\middle\Vert\frac{16}{25}\right)
=\frac23\log\frac{25}{24}
+\frac13\log\frac{25}{27}>0.
\tag{16}
\]

Thus a universal information-cost upper bound supported only on changed queried edges is false. The residual source partitions in (2) transmit the effect of the unqueried change. This concerns the fixed-source connection probability; it is not a counterexample to a monotonicity assertion about the unnormalized four-spin Ursell function.

## The root component can retain irrelevant entropy

There is also an exact obstruction to treating the entire root component as a minimal relevant exploration. For an integer \(k\ge1\), take backbone vertices

\[
v_i=(i,0,0),\qquad0\le i\le2k+2,
\]

and pendant vertices \(w_j=(2j,1,0)\), \(0\le j\le k-1\). The induced nearest-neighbor graph consists of the backbone path and these \(k\) pendant edges. The pendants are not adjacent to one another.

Give the first current sources \(\{v_0,v_{2k}\}\), and the second sources \(\{v_{2k+1},v_{2k+2}\}\). On a tree, each source parity is its unique path. The root union component \(C(v_0)\) therefore always contains \(v_0,\ldots,v_{2k}\). It reaches the other source pair precisely when
\(e_*=\{v_{2k},v_{2k+1}\}\) has open union support. Both currents have even parity on that edge, so

\[
\mathbb P(\mathcal E)=\tanh^2K_{e_*}\in(0,1).
\tag{17}
\]

Each pendant edge also has even parity in both currents. Its leaf belongs to \(C(v_0)\) independently with probability \(\tanh^2K_{\mathrm{leaf}}\), independently of \(\mathcal E\).

Keep every backbone coupling fixed, and weaken all \(k\) pendant couplings from \(K\) to \(L\), where \(0<L<K\). The connection probability in (17) is unchanged, while the root-component vertex-set laws satisfy exactly

\[
\boxed{
D_{\mathrm{KL}}(P_L^C\Vert P_K^C)
=k\,\operatorname{kl}
\bigl(\operatorname{Ber}(\tanh^2L)
\Vert\operatorname{Ber}(\tanh^2K)\bigr).
}
\tag{18}
\]

The same equality holds after conditioning both laws on \(\mathcal E\). If \(K=\beta\), \(L=\beta-s\), \(0<s\le\beta/2\), Pinsker's inequality and the positive derivative of \(\tanh^2J\) on this interval give a lower bound \(c_\beta ks^2\).

Thus even the vertex set of the full root component retains an extensive cost in irrelevant changed edges, while the connection-event entropy is zero. All couplings may start at the same fixed value, including \(\beta_c\); the graph is an induced bounded-degree nearest-neighbor subgraph, rather than the full critical cubic lattice.

At the level of the original graph, a subgraph attached through a single articulation and carrying no sources away from that vertex can instead be integrated out exactly. Its partition function is independent of the articulation spin's sign, so changes confined there leave core spin moments unchanged. The comb is an explicit instance. In a general cubic graph, a branch of a realized current component need not be attached through an articulation of the underlying graph; that distinction prevents automatic use of the same cancellation.

## Fixed-support volume passage

For this paragraph keep \(f\) and the set of changed edges fixed and finite on \(\mathbb Z^3\). First perform every exploration in a finite free box \(V\) containing both supports. Write \(U_s^V\), \(Q_{K,V}^{\mathcal E}\), \(\mathcal L_{K,L}^V\), and \(\mathcal V_{K,V}\) for the finite-box quantities.

Let \(E_q=\sum_eq_e\sigma_e\). The exact local spin tilt is

\[
\mathbb E_{J(s),V}F
=
\frac{\mathbb E_{K,V}[F e^{-sE_q}]}
{\mathbb E_{K,V}e^{-sE_q}},
\qquad0\le s\le1.
\tag{19}
\]

Both \(E_q\) and the spin sums needed for the second and fourth moments depend on finitely many spins. The exponential is bounded above and below uniformly in \(s\). Convergence of their finite-dimensional spin laws therefore gives uniform convergence on \([0,1]\) of \(U_s^V\) and \(\partial_sU_s^V\) to the corresponding infinite-volume local-tilt quantities. This follows directly from finite sums over those spin configurations; differentiating (19) only inserts the same bounded \(E_q\).

Moreover,

\[
U_s^V\ge2\sum_xf_x^4>0
\tag{20}
\]

uniformly in \(s,V\). Ratios and logarithmic derivatives consequently pass to the limit. In particular, the safe consequence of (7) and (12) is

\[
\boxed{
\frac{U_L^\infty}{U_K^\infty}
=\lim_{V\uparrow\mathbb Z^3}
\mathbb E_{Q_{K,V}^{\mathcal E}}\mathcal L_{K,L}^V
\le
\liminf_{V\uparrow\mathbb Z^3}
\mathbb E_{Q_{K,V}^{\mathcal E}}
\exp\!\left[2\mathcal V_{K,V}(C;q)\right].
}
\tag{21}
\]

Likewise (9) identifies the uniform limit of its finite-box expected scores with \(\partial_s\log U_s^\infty\). A uniform finite-box bound on the right side of (21), or on the expected scores, therefore passes to the specified infinite-volume state.

No convergence of the entire explored current component is asserted. A local current limit alone need not justify passing a global connectivity event or a rooted component record to the limit; an additional argument excluding escape of the relevant connections would be needed to identify an actual infinite-current exploration law. The finite-box expectation limits in (21) avoid that issue. At a macroscopic scale \(N\), this exhaustion is taken with \(N\), its test support, and its changed edges fixed, before letting \(N\) grow.

## Appendix: a sharp conditional-mass bound on a tree

There is an additional bound on a tree, with arbitrary nonnegative couplings and repeated source labels allowed. Let

\[
\mu_J(v)=\mathfrak m_J\{v\in C\},\qquad
F_v=\mathbb E_J[M\sigma_v],\qquad
D_v=-\kappa_{4,J}(M,M,M,\sigma_v).
\]

Then

\[
\boxed{\mu_J(v)\le2F_vD_v.}
\tag{22}
\]

This statement concerns the unnormalized measure (4); its total mass is \(U_J/2\). Consequently, on a tree,

\[
\mathbb E_{Q_J^{\mathcal E}}\mathbf1_{\{v\in C\}}
\le\frac{4F_vD_v}{U_J},\qquad
\mathbb E_{Q_J^{\mathcal E}}
\sum_{v:f_v>0}\frac{f_v}{F_v}\mathbf1_{\{v\in C\}}
\le4.
\tag{23}
\]

The second inequality uses \(\sum_vf_vD_v=U_J\), and \(F_v\ge f_v>0\) on the indicated summation set.

### Proof by the source count across an edge

For fixed labels \(x_1,\ldots,x_4,v\), let \(A_{4;v}\) denote their contribution to \(\mu_J(v)\) before multiplying by \(\prod_i f_{x_i}\). Thus

\[
A_{4;v}=
G_J(x_1,x_2)G_J(x_3,x_4)
\mathbb P_J^{x_1x_2,x_3x_4}
\{x_1\leftrightarrow x_3,\ x_1\leftrightarrow v\}.
\]

First suppose the tree is connected and its couplings are positive. Write \(\tau_e=\tanh J_e\). Let \(T\) be the minimal subtree spanning the four labels and \(v\), rooted at \(v\). For every edge of \(T\), let \(k_e\in\{1,2,3,4\}\) count the source labels on the side away from \(v\), counting multiplicity. The exact tree parity law gives

\[
A_{4;v}=\prod_{e\in T}\tau_e^{\varepsilon(k_e)},
\qquad
\varepsilon(k)=
\begin{cases}
1,&k\text{ odd},\\
2,&k\text{ even}.
\end{cases}
\tag{24}
\]

Indeed, an edge separating an odd number of the four labels is odd in exactly one of the two source parities, supplying one factor \(\tau_e\). When it separates an even number, either both parities are odd, supplying \(\tau_e^2\), or both are even and the required connection supplies the independent support probability \(\tau_e^2\). Edges outside \(T\) impose no connection requirement and sum out.

For each label index \(i\), define

\[
R_i=G_J(x_i,v)\,
\frac{-\kappa_{4,J}
(\sigma_{x_j}:j\ne i,\ \sigma_v)}{2}.
\]

The second factor is the ordinary four-source connected-current amplitude for the three remaining labels and \(v\). Applying the same edge rule to that amplitude and to the path from \(x_i\) to \(v\) gives

\[
\frac{R_i}{A_{4;v}}=
\prod_{\substack{e\in T:\ k_e=3,\\x_i\text{ beyond }e}}
\tau_e^2.
\tag{25}
\]

Only an edge with \(k_e=3\) can produce an extra exponent: if \(x_i\) lies beyond it, the other three-source amplitude has two labels beyond it and contributes exponent two, while the two-point path contributes one. All other edge cases have the exponent in (24).

The descendant subtrees containing three of the four label indices form a nested family. Two such sets cannot be disjoint, since each contains three indices. If the family is nonempty, choose an index \(i\) outside its largest member; otherwise choose any index. That choice has no factor in (25), so \(R_i=A_{4;v}\). Positivity of the other terms proves

\[
A_{4;v}\le\sum_{i=1}^4R_i.
\]

Multiplication by \(\prod_i f_{x_i}\) and summation over the four labels gives (22): each of the four terms sums to \(F_vD_v/2\). Repeated labels cause no change because \(k_e\) counts indices with multiplicity. Zero couplings follow by continuity; different connected components give zero on the left unless all relevant vertices belong to one component.

### Sharp constant and unresolved cyclic extension

The constant two in (22) cannot be decreased uniformly, even on one edge. For spins at its endpoints, let \(\tau=\tanh J\), \(M=a\sigma_1+b\sigma_2\), and \(v=1\). Exact enumeration gives

\[
\begin{aligned}
\mu_J(1)
&=a^4+4ab(a^2+b^2)\tau+(b^4+6a^2b^2)\tau^2,\\
F_1&=a+b\tau,\\
D_1&=2a^3+(6a^2b+2b^3)\tau+6ab^2\tau^2.
\end{aligned}
\tag{26}
\]

Taking \(b=1\), \(a=\tau^\gamma\), and \(1/3<\gamma<1\), both the numerator and denominator of \(\mu_J(1)/(F_1D_1)\) have leading order \(\tau^{1+\gamma}\), with coefficients four and two respectively. The ratio tends to two as \(\tau\downarrow0\).

For any spin-flip symmetric spin law, the repeated-label identity

\[
\kappa_6(M,M,M,M,\sigma_v,\sigma_v)=8F_vD_v
\tag{27}
\]

follows from \(\sigma_v^2=1\). For example, if \(m_v(t)=\mathbb E[\sigma_ve^{tM}]/\mathbb E e^{tM}\), then the second derivative in a field at \(v\) of the joint log moment generating function is \(1-m_v(t)^2\). Taking its fourth derivative at zero gives \(-8m_v'(0)m_v'''(0)=8F_vD_v\). Thus a general-graph extension of (22) would be a specific lower bound on this repeated-label sixth cumulant by a connected-current visitation mass. Identity (27) alone does not prove that bound.

At the time of this appendix, the extension of (22) to graphs with cycles remained unproved. The subsequent [visitation variance identity](current-visitation-identity.md) proves the weighted inequality on every finite free ferromagnetic graph, with two additional nonnegative correction terms. A naive additional sourceless-current switch does not suffice: the vertex \(v\) may lie in a source-free loop of one current which reaches the source paths only through loops of the other current. A proof would need to preserve the remaining source connectivity and the allocation count during rerouting. The all-graph conclusion follows from the separate component-factorization proof, not from the tree argument or that naive switch. It does not supply the conditional exponential-moment estimate needed by the exploration likelihood.

## Remaining estimate and review

The exact likelihood contains the unvisited-domain response, and the exact score contains both a positive domain term and a negative occupation term. The four-cycle rules out discarding unqueried source effects. The comb rules out treating all revealed root-component information as relevant to the connection event.

The component-potential and boundary-factor inequalities provide concrete upper bounds. The trivial estimate \(\mathcal V_K(C;q)\le\sum_eq_e\) is uniform in the exhaustion box, but grows too fast on the macroscopic thermal scales of interest. No bound on the connection-conditioned exponential moment that closes that thermal comparison has been obtained from the current critical two-point information. A smaller exploration would need to control its residual source partitions, or use additional event-specific cancellation. None of these identities proves a fourth-cumulant coupling monotonicity assertion or the non-Gaussian critical scaling limit.

The component decomposition, potential and boundary bounds, comb construction, and four-cycle calculation were derived and cross-checked before drafting. The coordinating agent and both independent branch reviewers read the complete note, including the tree appendix, and passed its mathematical claims. The root agent also read equations (1)–(27) in full and passed the normalization, finite-volume limit, counterchecks, tree proof, and sharpness calculation. The weighted cyclic visitation inequality was unresolved at that checkpoint and was subsequently proved by the separate [variance identity](current-visitation-identity.md).
