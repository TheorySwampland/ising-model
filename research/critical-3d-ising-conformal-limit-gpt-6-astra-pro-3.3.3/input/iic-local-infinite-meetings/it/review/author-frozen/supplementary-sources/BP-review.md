# Independent review of boundary parity and the source martingale

Date: 2026-10-06. **Verdict: accepted as stated.** I read all 595 lines of the frozen author manuscript and independently checked the complete current weights, source normalizers, conditional expectations, limiting measures, cube geometry, and remaining scale issue. The bounded boundary likelihood and the all-walk conditional identity hold under the stated finite hypotheses. The actual critical IIC passage, qualitative \(L^2\) limit, orthogonal annular budget, full support of the finite odd cut, and finite-cut \(\chi^2\) pairing are valid. They do not supply a first-order spatial response estimate.

The reviewed object is [boundary-parity-source-martingale.md](../../../../../../work/boundary-parity-source-martingale.md).

| Property | Frozen value |
| --- | --- |
| Bytes | 25050 |
| Lines | 595 |
| SHA256 | d6d6126096013d506265f22988e5841de51c864d59e1701c1e442493420c9c97 |
| Git blob | 9e490b0739ab81c9761d60d259597fdbc3e36411 |

This is a complete mathematical audit within the collaborating research unit. Before the manuscript froze, I participated in checks of the finite conditional law, the sharp centered \(L^2\) constant, the TV-attaining cylinder passage, and the surface construction. The root investigator supplied that surface construction and also reviewed the manuscript. The author developed and wrote the complete argument. These contributions are disclosed because a separate recomputation is useful but is not external certification or an unaffiliated referee report.

No mathematical code, checker, simulation, or graph enumeration was run for this review. Only file reads and metadata hashing were used locally. The author manuscript and all earlier frozen files were left unchanged.

## 1. Hypotheses, source collisions, and the finite exterior likelihood

The finite argument uses a connected graph \(G\), zero field, and finite strictly positive edge couplings. The induced window \(W\) is also connected, contains distinct adjacent roots \(u,w\), and therefore contains their edge \(e\). The odd source set \(P\) lies outside \(W\). Thus the only source in \(W\) is \(u\) under \(A_u=P\triangle\{u\}\), or \(w\) under \(A_w=P\triangle\{w\}\). No restriction on the positions of the other sources outside \(W\) is required.

Strict positivity of every even internal partition is justified without a correlation inequality: for any even \(B\subset W\), a binary \(B\)-join in a spanning tree is an admissible current of positive weight. These internal partitions are finite because they are bounded by the unconstrained product \(\prod_{f\in E(W)}e^{J_f}\); the same argument with \(E(G)\) proves finiteness globally. Consequently the ratios in the author note never divide by a zero internal partition.

Write \(E_W\) for the edges with both endpoints in \(W\), and \(E_{\mathrm{out}}=E(G)\setminus E_W\). The latter includes crossing edges. Fix an entire exterior count record \(m\), and put \(T=\partial m\cap W\). At every vertex outside \(W\), all incident edges lie in \(E_{\mathrm{out}}\), so \(m\) must already have the prescribed exterior source parity \(P\). This exterior feasibility condition is identical for the two roots. Inside the window, completion requires

\[
B_u(T)=\{u\}\triangle T,
\qquad
B_w(T)=\{w\}\triangle T.
\tag{R1}
\]

The internal source set must be even, and hence \(T\) must be odd. Conversely, for any exterior record with the correct exterior parities and odd \(T\), both completions are possible because \(W\) is connected. The exact exterior atom masses are therefore

\[
p_u(m)=\frac{w_{\mathrm{out}}(m)Z^W_{B_u(T)}}{Z_{A_u}(G)},
\qquad
p_w(m)=\frac{w_{\mathrm{out}}(m)Z^W_{B_w(T)}}{Z_{A_w}(G)}.
\tag{R2}
\]

This verifies author (8)–(9), including equality of the feasible exterior supports. The conditional internal current under the first law is exactly \(\mu^W_{B_u(T)}\). There is no additional boundary coupling to insert: the crossing-edge weights have already been assigned to the fixed exterior record.

All possible collisions in (R1) are covered by symmetric difference. For example, \(T\) may contain \(u\), \(w\), both, or neither, provided its cardinality is odd. Toggling \(e\) always changes \(B_u(T)\) into \(B_w(T)\). The proof does not require a root to remain present in the internal source set. In particular, it never invokes a partition with an odd internal source set. The broader factorial calculation below is valid for every even \(B\), including \(B=\varnothing\).

To check the ratio bound directly, condition an internal current on all its counts except \(n_e\). In every feasible record the parity \(q\) of the missing count is determined. The total missing-edge weight is

\[
s_q=\sum_{j\equiv q\;(\mathrm{mod}\,2)}\frac{J_e^j}{j!},
\qquad
s_0=\cosh J_e,\quad s_1=\sinh J_e.
\]

The opposite source sector uses \(s_{1-q}\). Thus its weight relative to the original sector is \(s_{1-q}/s_q=t^{1-2q}\), where \(t=\tanh J_e\). Averaging this identity under any even internal source law proves

\[
R_W(T):=\frac{Z^W_{B_w(T)}}{Z^W_{B_u(T)}}
=E_{\mu^W_{B_u(T)}}\Psi_e,
\qquad
t\le R_W(T)\le t^{-1}.
\tag{R3}
\]

Combining (R2)–(R3) yields the conditional score identity and its uncentered finite-source mean:

\[
E_{\mu_{A_u}}[\xi_e\mid\mathcal F_W^{\mathrm{out}}]
=H_W(T_W),
\qquad
E_{\mu_{A_u}}H_W=r_P-1,
\qquad
H_W=R_W-1.
\tag{R4}
\]

The normalization in the exterior likelihood is essential. Since \(r_P=Z_{A_w}(G)/Z_{A_u}(G)\), taking the ratio in (R2) gives

\[
\frac{dp_w}{dp_u}=\frac{R_W(T_W)}{r_P}.
\tag{R5}
\]

Accordingly the centered finite-source score is \(\Psi_e/r_P-1\), whose conditional expectation is

\[
\frac{H_W-(r_P-1)}{r_P}.
\]

This checks author (14)–(16): the TV denominator is \(2r_P\), and the \(\chi^2\) denominator is \(r_P^2\). A finite-source calculation with density \(R_W\) or centered score \(H_W\) would be incorrectly normalized unless \(r_P=1\). The frozen manuscript retains the correct factors.

The likelihood (R5) concerns the exterior after deleting the internal window. The full current laws with source sets \(A_u\) and \(A_w\) are singular, since their vertex parities differ at the roots. The one-edge parity score does not claim to be a density on that full count space.

## 2. The factorial identity covers every internal walk

Let \(k\) be any finite nonnegative integer edge vector supported in \(E_W\), with \(\partial k=\{u,w\}\). It can be the traversal count of a walk with repeated edges; it can also have extra cycles or additional even multiplicities. Only its support and parity boundary enter the calculation. Define

\[
W_k(n)=\prod_{f\in E_W}\frac{(n_f)_{k_f}}{J_f^{k_f}}.
\]

The elementary identity

\[
\frac{J_f^{n_f}}{n_f!}\,
\frac{(n_f)_{k_f}}{J_f^{k_f}}
=\frac{J_f^{n_f-k_f}}{(n_f-k_f)!}
\quad(n_f\ge k_f)
\]

is exact. Terms with \(n_f<k_f\) vanish. The substitution \(m=n-k\) is a bijection between all contributing currents of boundary \(B\) and all nonnegative currents of boundary \(B\triangle\partial k\). Hence

\[
\sum_{\partial n=B}w_W(n)W_k(n)
=Z^W_{B\triangle\partial k},
\qquad
E_{\mu_B^W}W_k=\frac{Z^W_{B\triangle\partial k}}{Z_B^W}.
\tag{R6}
\]

This supplies an independent check of author (18), with no replacement of a falling factorial by an ordinary power and no uncounted parity-sector approximation. The formula remains valid when either endpoint of \(k\) belongs to \(B\), or both do.

Insert \(B=B_u(T_W)\) in (R6) and use the conditional law from §1:

\[
E_{\mu_{A_u}}[W_k\mid\mathcal F_W^{\mathrm{out}}]
=R_W(T_W).
\tag{R7}
\]

Thus every admissible internal walk has the same conditional expectation, and the normalized tilt \(W_k/r_P\) has the exterior density (R5). Taking \(k=\mathbf1_e\) verifies the Palm score \(n_e/(J_e r_P)-1\) in author (15). Moreover,

\[
E\!\left[\left(E[W_k\mid\mathcal F_W^{\mathrm{out}}]\right)^2\right]
=ER_W^2\le t^{-2}.
\tag{R8}
\]

There is no dependence on the length of the walk in (R8), because all its internal count information has been integrated out. This does not bound \(EW_k^2\), and does not contradict the previously proved growth of raw path-weight moments.

The mixture statement also has the correct measurability restriction. For a countable family of such \(k\), let \(a_k\ge0\) be exterior-measurable and satisfy \(\sum_k a_k=1\). Conditional Tonelli gives

\[
E\!\left[\sum_k a_kW_k\mid\mathcal F_W^{\mathrm{out}}\right]
=\sum_k a_kR_W=R_W.
\tag{R9}
\]

Nonnegativity makes this argument valid before integrability has been established; the bounded right side then proves integrability. A choice of coefficients inspecting the internal counts would not pass through this conditional expectation. The author excludes that different operation.

## 3. The actual IIC conditional law is obtained from local identities

The passage to infinite volume is made in the prescribed homogeneous nearest-neighbor critical state on \(\mathbb Z^3\). It does not assert finite-volume-uniform mixing for arbitrary graphs. The local source-channel theorem already established in local-odd-cluster-source-channel.md supplies the finite-count local convergence and \(r_P\to1\) in author (22), uniformly for a fixed odd number of escaping ports. I previously read and reviewed that complete proof; it does not require mutual separation among the remote ports.

For fixed \(W\), take a bounded internal function \(U\) and an exterior cylinder function \(V\). The finite identity to pass is

\[
E[UV]=E[K_u^W(T_W;U)V],
\qquad
K_u^W(T;U)=E_{\mu^W_{B_u(T)}}U.
\tag{R10}
\]

Both sides depend on finitely many complete count coordinates. In particular \(T_W\) depends on finitely many crossing edges, and \(|K_u^W(T;U)|\le\|U\|_\infty\). Free exhaustion at fixed \(P\), followed by the local source-channel limit, therefore passes (R10). The singleton-port construction gives the same IIC passage.

Finite-coordinate weak convergence on the discrete count space, when expressed as convergence to its probability limit, also implies total variation on those fixed coordinates. Equivalently, convergence of all point masses and total mass one gives the discrete Scheffé conclusion. Thus arbitrary bounded functions of the retained complete counts, rather than only finitely supported count tests, are legitimate in (R10).

After the local limit, fix \(U\) and apply the monotone-class argument to exterior \(V\). Cylinder tests generate the full exterior sigma field, and the two sides define finite signed measures in that variable. Their equality extends to every exterior event. This establishes the conditional kernel on the full sigma field, without defining or manipulating an infinite exterior product weight.

The bounded score identity then gives

\[
E_{\mu_{u\infty}}[\xi_e\mid\mathcal F_W^{\mathrm{out}}]=H_W(T_W),
\qquad
E_{\mu_{u\infty}}H_W=0.
\tag{R11}
\]

The mean is zero because the bounded local score has finite-source mean \(r_P-1\), which tends to zero. The full exterior likelihood requires one additional measure-identification step, correctly supplied in the manuscript. Define

\[
\nu(F)=E_{\mu_{u\infty}}[R_W(T_W)\mathbf1_F],
\qquad F\in\mathcal F_W^{\mathrm{out}}.
\]

This is a probability measure because \(R_W>0\) and \(ER_W=1\). Passing (R5) against any exterior cylinder identifies \(\nu(F)=\mu_{w\infty}(F)\). Equality on the generating cylinder algebra implies equality of the measures on the full exterior sigma field:

\[
\frac{d\mu_{w\infty}^{\mathrm{out},W}}
     {d\mu_{u\infty}^{\mathrm{out},W}}
=R_W(T_W).
\tag{R12}
\]

The density stays in \([t,t^{-1}]\). This extension does not exchange a limiting operation with a supremum over exterior events.

For unbounded \(W_k\), the already established conditional law is enough. Replace \(U\) by bounded increasing truncations of \(W_k\), and apply conditional monotone convergence. The finite internal expectation is exactly (R6), so (R7) and (R9) hold in the IIC. No uniform-integrability assertion for a growing walk is needed.

The separate exponential-moment argument in author (25) is also valid. Conditional on all counts off an edge, the two possible moment-generating functions are the ratios of \(\cosh(J_fe^\lambda)\) or \(\sinh(J_fe^\lambda)\) to their original values. Their maximum bounds the unconditional moment. Hölder then bounds a finite sum of counts. These bounds give uniform integrability for each fixed factorial polynomial; their constants are allowed to depend on the fixed edge set and the fixed polynomial.

Finally, the limiting source parity at any fixed vertex is a finite-count event. Local convergence yields odd parity at \(u\) and even parity at every other fixed vertex. A countable intersection makes this simultaneous at all lattice vertices. The resulting odd cut parity is thus valid in the IIC without an assumption on component finiteness or one-endedness.

## 4. Exact TV, the centered \(L^2\) constant, and the exterior limit

Put \(d(W)=\operatorname{TV}(\mu_{w\infty}^{\mathrm{out},W},\mu_{u\infty}^{\mathrm{out},W})\), with TV defined as the supremum over events. From (R12),

\[
d(W)=E_{\mu_{u\infty}}H_W^+
=E_{\mu_{u\infty}}H_W^-
=\frac12E_{\mu_{u\infty}}|H_W|,
\qquad
\chi^2(\mu_{w\infty}^{\mathrm{out},W}\Vert\mu_{u\infty}^{\mathrm{out},W})
=EH_W^2.
\tag{R13}
\]

The attaining event is \(F_W^*=\{H_W(T_W)>0\}\). It is a finite crossing-parity cylinder. Since the density is already a function of \(T_W\), pushing both measures forward to \(T_W\) preserves these two divergence values. This is an equality for this particular likelihood, stronger than the generic contraction inequality.

Let \(a=t^{-1}-1\) and \(b=1-t\). The two-sided bound \(-b\le H_W\le a\) gives the pointwise inequality

\[
H_W^2\le aH_W^++bH_W^-.
\]

Using the centered positive and negative masses in (R13) proves

\[
EH_W^2\le(a+b)d(W)=(t^{-1}-t)d(W).
\tag{R14}
\]

The constant is correctly obtained from centering, not from an unspecified bound on \(|H_W|\). The two-vertex case in §5 below attains equality, so the sharper form is consistent with an actual admissible window.

The primary input used for decay is [Panis, arXiv:2406.15243v1, Theorem 2.4, (2.10)](https://arxiv.org/html/2406.15243v1#S2.SS1): at criticality, one current with fixed nearby roots and a sufficiently distant partner has uniformly close exterior laws when the nearby root changes. Apply its \(s=1\) statement.

The exterior convention requires the layer shift written in the manuscript. If \(W=\Lambda_{N+1}\), an edge not in \(E(W)\) has an endpoint of supnorm at least \(N+2\); its neighbor has supnorm at least \(N+1\). Both endpoints are therefore outside \(\Lambda_N\). This checks the crossing edges as well as edges lying wholly outside \(W\).

For a prescribed error \(\varepsilon\), choose the corresponding \(N\), then hold \(W=\Lambda_{N+1}\) and \(F_W^*\) fixed. Compare \(\mu_{up}(F_W^*)\) and \(\mu_{wp}(F_W^*)\) for distant \(p\), and pass \(p\) to infinity using local IIC convergence. The limiting difference is exactly \(d(W)\), by (R13). Hence \(d(W)\le\varepsilon\). Larger windows only restrict the observation sigma field and cannot increase TV. This proves decay for every sufficiently large cube, not merely along the windows selected for a sequence of errors:

\[
d(\Lambda_R)\longrightarrow0,
\qquad
\|H_{\Lambda_R}\|_2\longrightarrow0.
\tag{R15}
\]

The finite-cylinder maximizer is why the passage is legitimate with only local convergence. The proof does not assert that convergence of all fixed-coordinate marginals by itself implies TV convergence on an infinite exterior.

## 5. Reverse martingale, all exhaustions, and the exact annular budget

For nested finite connected windows \(W_j\) containing \(e\), the exterior sigma fields \(\mathcal F_j\) decrease. Equation (R11) identifies each \(H_j=H_{W_j}(T_{W_j})\) as the conditional expectation of the same bounded random variable \(\xi_e\). Thus

\[
E[H_j\mid\mathcal F_{j+1}]=H_{j+1}.
\tag{R16}
\]

For any exhaustion, a sufficiently large \(W_j\) contains any prescribed cube. Restriction contracts TV, so (R14)–(R15) imply \(H_j\to0\) in \(L^2(\mu_{u\infty})\). This proves the asserted limit for arbitrary such exhaustions, rather than assuming a radial or regular growth schedule.

This also identifies the tail statement precisely. If \(F\) belongs to every \(\mathcal F_j\), then

\[
E[\xi_e\mathbf1_F]=E[H_j\mathbf1_F]\longrightarrow0.
\]

Hence the projection of this score onto the intersection of the exterior sigma fields is zero. Nothing here forces every tail-measurable random variable to be constant.

For \(D_j=H_j-H_{j+1}\), one has \(D_j\in L^2(\mathcal F_j)\) and \(E[D_j\mid\mathcal F_{j+1}]=0\). If \(i<j\), then \(D_j\) is \(\mathcal F_{i+1}\)-measurable; the tower property gives \(ED_iD_j=0\). The same argument makes \(H_L\) orthogonal to \(D_j\) for \(j<L\). The telescoping identity therefore yields

\[
EH_0^2=\sum_{j=0}^{L-1}ED_j^2+EH_L^2,
\qquad
\sum_{j\ge0}ED_j^2=EH_0^2.
\tag{R17}
\]

Each \(D_j\) is a function of two finite sets of crossing parities. The proof is an \(L^2\) projection calculation and does not require a temporal Markov process, a current-cluster exploration, or an infinite-path theorem.

I checked the minimal initial window separately. For \(W_0=\{u,w\}\), its only internal edge is \(e\). The two possible odd cuts and internal parities are

| \(T_{W_0}\) | Internal source set \(B_u(T)\) | Parity of \(n_e\) | \(R_{W_0}(T)\) |
| --- | --- | --- | --- |
| \(\{u\}\) | \(\varnothing\) | even | \(t\) |
| \(\{w\}\) | \(\{u,w\}\) | odd | \(t^{-1}\) |

Thus \(H_0=\xi_e\) pointwise on the IIC source support. If \(p\) is the odd probability, \(E\xi_e=0\) gives

\[
t(1-p)+t^{-1}p=1,
\qquad p=\frac{t}{1+t}.
\]

Combining these parity masses with the complete conditional sectors gives the \(\operatorname{Poisson}(J_e)\) marginal already proved in the Palm note: both parity sectors have common full-count coefficient \(e^{-J_e}\). In particular,

\[
E\xi_e^2=\frac{(1-t)^2}{t},
\qquad
d(W_0)=\frac{1-t}{1+t},
\qquad
(t^{-1}-t)d(W_0)=E\xi_e^2.
\tag{R18}
\]

Equations (R17)–(R18) verify author (32), including the constant and the sharpness check for (R14).

The finite-source cancellation in author (33) has a different mean. For fixed \(P\) avoiding \(W_{j+1}\), both \(H_j\) and \(H_{j+1}\) are conditional expectations of \(\xi_e\) under that same finite-source law, so

\[
E_{\mu_{A_u}}D_j=0,
\qquad
E_{\mu_{A_u}}H_j=E_{\mu_{A_u}}H_{j+1}=r_P-1.
\tag{R19}
\]

The identity passes to the specified infinite fixed-source law by the finite-coordinate conditional argument already given. Once a window contains a remote source, its internal source formula changes and (R19) must not be continued using the old \(H_W\). Before that time, the zero increment means leave the signed response in the terminal expectation. The IIC square-function budget alone does not estimate that terminal mean under \(\mu_{A_u}\).

## 6. The complete odd cut has an area-exponential mass bound

The full-support argument is specific to lattice cubes. It does not assume that an arbitrary connected window has the same boundary geometry. Let \(W=\Lambda_R\), \(R\ge1\), and \(B_R=\{x:\|x\|_\infty=R\}\). Direct subtraction gives

\[
|B_R|=(2R+1)^3-(2R-1)^3=24R^2+2.
\]

The induced nearest-neighbor graph on each surface \(B_R\) is connected: every face is a connected grid, and neighboring faces share edges. The same holds for \(B_{R+1}\). A spanning tree on a finite connected graph contains a binary join for every even vertex set. One explicit construction keeps a tree edge precisely when one component after its deletion contains an odd number of the prescribed marks. This makes its boundary exactly that even set.

For odd \(T,T_0\subset B_R\), set \(S=T\triangle T_0\). Choose an inner tree join \(I\) with boundary \(S\). For each \(x\in S\), choose a coordinate with absolute value \(R\), and step outward along it to \(x^+\). The outer endpoint has exactly one coordinate of absolute value \(R+1\); all other coordinates have absolute value at most \(R\). It therefore determines \(x\) uniquely by reversing that one step. The map \(x\mapsto x^+\) is injective even at edges and corners of the inner cube.

Let \(S^+=\{x^+:x\in S\}\), and choose an outer tree join \(O\) with boundary \(S^+\). The inner edges, selected crossing edges, and outer edges belong to disjoint edge classes. Their union \(D\), interpreted as a binary current, satisfies

\[
\partial D
=S\triangle(S\cup S^+)\triangle S^+
=\varnothing.
\tag{R20}
\]

Only the selected crossing edges change \(T_W\), and they change it by \(S\). Inner edges are omitted from the exterior record; outer edges have no endpoint in \(W\). This proves both the global source preservation and the claimed cut change.

The edge count is

\[
\begin{aligned}
|D|
&\le(|B_R|-1)+|S|+(|B_{R+1}|-1)\\
&\le2|B_R|+|B_{R+1}|-2\\
&=72R^2+48R+28
\le148R^2.
\end{aligned}
\tag{R21}
\]

The last inequality uses \(R\ge1\), and is an equality in this numerical upper bound at \(R=1\). No volume-order number of edges is hidden in either tree.

To verify the direction of the probability comparison, first work in a finite box containing the sources and \(\Lambda_{R+1}\). Sum every integer count sector of a fixed parity \(\eta\). The resulting mass is

\[
\frac{\mathbf1_{\{\partial\eta=A\}}\prod_f t^{\eta_f}}
     {\sum_{\partial\zeta=A}\prod_f t^{\zeta_f}}.
\tag{R22}
\]

All factors \(\cosh J\) have canceled. The closed toggle \(\eta\mapsto\eta\triangle D\) is an involution preserving the source sector. Its new-to-old weight ratio is

\[
\prod_{f\in D}t^{1-2\eta_f},
\]

which lies between \(t^{|D|}\) and \(t^{-|D|}\). On the event \(T_W=T_0\), the toggle produces \(T_W=T\). Summing the new weights over that event gives

\[
\Pr(T_W=T)
=E\!\left[\prod_{f\in D}t^{1-2\eta_f}\,
          \mathbf1_{\{T_W=T_0\}}\right]
\ge t^{148R^2}\Pr(T_W=T_0).
\tag{R23}
\]

The lower bound uses \(t<1\) and \(|D|\le148R^2\); reversing either inequality would be a mistake. The frozen formula has the correct direction. This transformation acts on parities after summing complete count sectors, so it does not need a nonnegative integer subtraction on every original current.

The two sides of the equality in (R23) are bounded local parity observables for fixed \(R,T,T_0\). It passes through finite free exhaustion and then through the local IIC limit. No infinite product version of (R22) is asserted. Closedness also shows that a source on the outer surface creates no exception: its full parity is preserved at every vertex of \(D\).

Under the source laws being used, \(T_W\) is odd with total probability one. There are \(2^{|B_R|-1}\) possible odd subsets. Summing (R23) over every \(T_0\) proves, for each odd \(T\),

\[
\Pr(T_W=T)\ge
t^{148R^2}2^{-(24R^2+1)}
\ge e^{-C_tR^2},
\qquad
C_t=148|\log t|+25\log2.
\tag{R24}
\]

The bound holds both for fixed remote \(P\) and for the IIC. This checks the entire odd-cut state space, including states not selected by an initial construction, and the stated constant. The root investigator's geometric contribution is sufficient as used; there is no unproved uniform finite-energy statement for arbitrary boundary shapes.

## 7. The finite-cut likelihood and the exact first-order obstruction

Let \(q(T)=\mu_{A_u}(T_W=T)\), \(\pi(T)=\mu_{u\infty}(T_W=T)\), and \(L=q/\pi\), on the finite odd-cut space of the cube. These are respectively two probability mass functions and their density; \(q\) itself is not being used as the density. By (R24), all \(\pi(T)>0\). Equations (R4) and (R11) give

\[
r_P-1=E_qH_W-E_\pi H_W
=\langle H_W,L-1\rangle_{L^2(\pi)}.
\tag{R25}
\]

Cauchy–Schwarz and (R14) yield exactly

\[
|r_P-1|^2
\le E_\pi H_W^2\,\chi^2(q\Vert\pi)
\le(t^{-1}-t)d(W)\chi^2(q\Vert\pi).
\tag{R26}
\]

The two factors have different meanings. The first measures the change between two IIC root exteriors. The second compares the finite-source and IIC laws only after projection to \(T_W\). There is no source-normalizer missing from (R25): \(r_P-1\) is already the uncentered finite-source expectation of \(H_W\).

For fixed \(R\), local convergence of the source law includes all crossing edges defining \(T_W\). It therefore gives \(q\to\pi\), uniformly over the fixed number of escaping ports. To make the finite-space implication to \(\chi^2\) explicit, write \(\pi_*=\min_T\pi(T)>0\). Then

\[
\chi^2(q\Vert\pi)
=\sum_T\frac{(q(T)-\pi(T))^2}{\pi(T)}
\le\pi_*^{-1}\!\left(\sum_T|q(T)-\pi(T)|\right)^2
\longrightarrow0.
\tag{R27}
\]

Here \(\pi_*\) is held fixed with \(R\). The separate uniform bound follows from \(\sum_Tq(T)^2\le1\):

\[
\chi^2(q\Vert\pi)
=\sum_T\frac{q(T)^2}{\pi(T)}-1
\le\pi_*^{-1}-1
\le e^{C_tR^2}-1.
\tag{R28}
\]

This checks both author (42) and (43). The second bound is a finite absolute-continuity budget; it is not small for growing windows.

The relevant observation spaces can be summarized exactly:

| Laws compared | Observation | Valid density or conclusion |
| --- | --- | --- |
| \(\mu_{A_w}\) against \(\mu_{A_u}\), same \(P\) | Full exterior of \(W\) | \(R_W/r_P\) |
| \(\mu_{w\infty}\) against \(\mu_{u\infty}\) | Full exterior of \(W\) | \(R_W\) |
| \(\mu_{A_u}\) against \(\mu_{u\infty}\) | Finite cube cut \(T_W\) | \(q/\pi\) |
| \(\mu_{A_u}\) against \(\mu_{u\infty}\) | Full exterior retaining a remote source vertex | Mutually singular |

For the last row, take \(p\in P\subset W^c\). Every edge incident to \(p\) is outside \(E_W\). Its parity is odd under \(\mu_{A_u}\), and even under \(\mu_{u\infty}\), with probability one. This single exterior cylinder distinguishes the two laws completely. The finite cut forgets that remote parity information, which is why its full support does not imply a density on the full exterior.

At lattice mesh \(a\), dividing (R25) and (R26) by \(a\) and \(a^2\) respectively gives the author's precise remaining input:

\[
\frac{r_{P_a}-1}{a}
=\frac{\langle H_{W_a},L_{W_a}^{P_a}-1\rangle}{a},
\qquad
\left|\frac{r_{P_a}-1}{a}\right|^2
\le\frac{t^{-1}-t}{a^2}\,
d(W_a)\chi^2(q_{W_a}^{P_a}\Vert\pi_{W_a}).
\tag{R29}
\]

The qualitative decay of \(d(W)\) and the fixed-window convergence (R27) give no relation to \(a\) for a growing \(W_a\). The exponential bound (R28) cannot be treated as a vanishing fluctuation. An \(O(a^2)\) bound on the product in (R29) would suffice for bounded scaled response; an \(o(a^2)\) bound would force it to vanish. Neither is proved here, and existence of a nonzero signed derivative would require further information on the pairing itself.

The reverse-martingale budget does not resolve this issue by itself. It allocates the fixed IIC variance among orthogonal increments, with no bound tying an increment to the spatial radius of its window. Under each finite remote-source law, the increments before reaching those sources have mean zero and the terminal mean remains \(r_P-1\). Thus the manuscript correctly retains a spatial boundary-response problem rather than identifying zero-order continuity with a derivative.

## 8. Source scope, prior work, and final disposition

I reopened the primary [Panis v1](https://arxiv.org/html/2406.15243v1) statements Theorems 2.4 and 3.1, the proof of Theorem 3.1, and the closing mixing argument (5.28)–(5.37). The earlier complete §5 audit is recorded in this unit's mixing reviews. Only the qualitative three-dimensional statement is used here. No quantitative \(d\ge4\) mixing bound, one-endedness from Proposition 3.2, or full tail-triviality theorem is imported.

The author's comparison with existing unit work is accurate. I reread the indicated earlier projection and factorial formulas and checked the following roles:

| Existing object | Result already present | Role in the reviewed manuscript |
| --- | --- | --- |
| [port-buffer-occupation-response.md](../../../../../../work/port-buffer-occupation-response.md), (5)–(6) | Conditional projection of the occupation score onto an exterior sigma field, with a qualitative estimate | Establishes that the general projection idea is not newly introduced here |
| [review-deterministic-window-augmentation-modulus.md](../../../../../../work/review-deterministic-window-augmentation-modulus.md), (R4)–(R6) | Exact exterior-count factorization for an even source insertion against vacuum | Antecedent of the boundary-parity partition factorization |
| [current-endpoint-response.md](../../../../../../work/current-endpoint-response.md), (5)–(6) | Arbitrary-walk factorial source transport, including repeated edges | Supplies the already established raw Palm identity |
| [root-source-palm-and-spatial-obstruction.md](../../../../../../work/root-source-palm-and-spatial-obstruction.md) | One-edge IIC law, factorial moments, and the full path-weight obstruction | Distinguishes the raw tilt from its new common bounded projection |
| local-odd-cluster-source-channel.md | Fixed-count local source-color IIC convergence and root ratio convergence | Supplies the actual critical finite-source-to-IIC input |

The additions accepted here are the explicit odd-boundary source likelihood, the common bounded conditional mean of all internal walks, its reverse-martingale and exact square-function identities, and the finite cube-cut support and transfer budget. This is a checked comparison with the specified local work, not a claim of exhaustive literature priority.

For reproducibility, the local dependency objects were pinned by recomputing their content hashes. Their Git blob identifiers below are SHA-1 hashes of the canonical blob header and bytes; no Git command was used.

| Dependency | Bytes | Git blob |
| --- | --- | --- |
| port-buffer-occupation-response.md | 15306 | bacbe76c4ab5edeb6707e54f0bdd2a6c0dce97fb |
| review-deterministic-window-augmentation-modulus.md | 19889 | be9d5bce092d8c96bcbdbf94d308259eab38b40f |
| current-endpoint-response.md | 24672 | 9ca6413964b1475290895bf3246978a751a739fc |
| root-source-palm-and-spatial-obstruction.md | 23786 | 6d118aa7610a2a4f8d37f95a08ef354e192cf4c8 |
| local-odd-cluster-source-channel.md | 31843 | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 |
| review-local-odd-cluster-source-channel.md | 26636 | 8d7b75965270e289e91b09e7abed087358f3beea |

No revision of the frozen author manuscript is required by this audit. The accepted conclusions retain their stated finite hypotheses and actual critical limiting procedure. The quantitative control of the signed growing-window boundary pairing remains an explicit missing input; neither a first-order Ward estimate nor conformal covariance is claimed.
