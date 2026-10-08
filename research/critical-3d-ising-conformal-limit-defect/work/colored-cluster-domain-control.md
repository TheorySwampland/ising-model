# Original colored-cluster domain control

Research date: 2026-10-08. Conditioning on the entire plus FK cluster gives an exact exterior law with a ferromagnetic two-layer boundary interaction. Retaining its original partition normalization yields a boundary penalty for each possible cluster domain. On the cubic lattice this penalty pays the sum over **all** ambient induced-path cluster shapes, with arbitrary backtracking, uniformly at every positive finite coupling.

At criticality, the corresponding source-conditioned path sector has mass \(O(R^3\lambda^{\rho R})\). Its actual signed contribution to the original four-profile deficit is \(O(R^5\lambda^{\rho R})\), and its fraction of that actual positive deficit is \(O(R^7\lambda^{\rho R})\), with a fixed \(\lambda<1\). All four marks and both physical source normalizers are retained. This controls a concrete cluster class after summing its internal FK configurations and exploration histories; it does not establish a positive macroscopic fourth-deficit lower bound.

## Finite cluster identity

Let \(G=(V,E)\) be a finite free zero-field ferromagnetic Ising graph, with \(0<J_e<\infty\). Write \(Z_D\) for the ordinary Ising partition function on \(G[D]\) at the original couplings. Sample two independent replicas, let \(\eta_v=1\) when they agree, and use their original plus and minus FK colors. The conditional color coupling is \(2J\). Let \(A_{uv}^{\pm}\) be the indicator that \(u,v\) lie in one FK cluster of the indicated color.

For a vertex \(x\) in the plus color, let \(C_x^+\) be its entire plus FK cluster; set \(C_x^+=\varnothing\) if \(\eta_x=0\). Fix a nonempty connected vertex set \(S\ni x\), put \(D=V\setminus S\), and define

\[
B_v=\sum_{\substack{u\in S\\uv\in E}}J_{uv}\quad(v\in D),\qquad
\psi_G(S)=
\frac{Z_{S,\,2J}}{Z_S^2}
\phi^{\mathrm f}_{S,\,2J}(\text{all vertices of }S\text{ connected}).
\tag{1}
\]

The quantity \(\psi_G(S)\) is the probability that, in the isolated graph \(G[S]\), all vertices form one plus FK cluster. A singleton is included, with \(\psi_G(S)=1/2\). Let

\[
\Xi_D(B)=
\mathbb E_{\mu_D\otimes\mu_D}
\exp\!\left[-2\sum_{v\in D}B_v\eta_v\right].
\]

Then the exact full-cluster probability is

\[
\boxed{
\mathbb P_G(C_x^+=S)
=\psi_G(S)\left(\frac{Z_SZ_D}{Z_G}\right)^2\Xi_D(B),
\qquad 0<\Xi_D(B)\le1.
}
\tag{2}
\]

To verify the boundary factor, use the spin/Edwards–Sokal joint density. Inside \(S\), the allocation is plus and the plus FK graph is connected, so both replica spins are equal to one common sign. For a boundary edge \(uv\), \(u\in S\), the event \(C_x^+=S\) requires the plus FK edge to be closed. If \(\eta_v=1\), its spin weight times its closed-edge probability is \(e^{-2J_{uv}}\), regardless of the relative spin signs. If \(\eta_v=0\), the two replica edge energies cancel and that factor is one. Thus all boundary factors multiply to \(\exp[-2\sum B_v\eta_v]\). The interior weight is \(Z_S^2\psi_G(S)\), and the exterior's original two-replica weight has partition function \(Z_D^2\). Division by \(Z_G^2\) proves (2).

This sums all internal FK configurations and all histories compatible with the cluster set. It is not conditioning only on the source connection or selecting one route.

## Exact exterior law

Given \(C_x^+=S\), the exterior replicas have density proportional to

\[
\exp\!\left[
\sum_{uv\in E(D)}J_{uv}(\sigma_u\sigma_v+\tau_u\tau_v)
-\sum_{v\in D}B_v\sigma_v\tau_v
\right].
\tag{3}
\]

Indeed \(-2B_v\eta_v=-B_v-B_v\sigma_v\tau_v\). Flip the entire second replica, \(\tau\mapsto-\tau\). The resulting law is the ordinary free ferromagnet on two copies of \(D\), with original within-layer couplings \(J\) and rung coupling \(B_v\) between the two copies of \(v\). Denote its partition function by \(Z_D^{\rm dup}(B)\) and its correlations by \(G_D^{\rm dup,B}\). Then

\[
\Xi_D(B)=
e^{-\sum_vB_v}\frac{Z_D^{\rm dup}(B)}{Z_D^2}.
\tag{4}
\]

For original minus-color connection indicators \(A_{zw}^-\), the exact conditional expectation is

\[
\boxed{
\mathbb E_G(A_{zw}^-\mid C_x^+=S)
=\frac{\mathbf1_{\{z,w\in D\}}}{2}
\left[
G_D^{\rm dup,B}((z,1),(w,1))
+G_D^{\rm dup,B}((z,1),(w,2))
\right].
}
\tag{5}
\]

Conditional color-sign symmetry identifies the left side with the mean of the two rotated minus spins. After the second-replica flip those become \((\sigma+\tau)/2\); layer symmetry gives (5).

Extend every correlation on \(D\) by zero when an endpoint lies outside \(D\). Turning on the nonnegative rungs increases the same-layer correlation from \(G_{G[D]}(z,w)\), and every cross-layer correlation is nonnegative. Thus

\[
\begin{aligned}
\mathcal R_S(z,w)
&:=G_D^{\rm dup,B}((z,1),(w,1))
+G_D^{\rm dup,B}((z,1),(w,2))-G_{G[D]}(z,w)\ge0,\\
\Delta_S(z,w)&:=G_G(z,w)-G_{G[D]}(z,w)\ge0,\\
\frac{G_G(z,w)}2-\mathbb E_G(A_{zw}^-\mid C_x^+=S)
&=\frac12[\Delta_S(z,w)-\mathcal R_S(z,w)].
\end{aligned}
\tag{5a}
\]

The two inequalities are ordinary GKS comparisons. The term \(\mathcal R_S\) is the positive boundary-rung compensation for domain deletion. It cannot be discarded in a lower bound on the deficit. In particular, the exterior in (3)–(5) is not the original pair of independent replicas on \(D\), and (5) is not asserted to be bounded by the original full-graph correlation. Individual cluster-conditioned deficit scores may have either sign.

For this fixed complete cluster \(S\), the exterior allocation \(A=\{v\in D:\eta_v=1\}\) has density

\[
\mathbb P_G(A\mid C_x^+=S)
\ \propto\
Z_{G[A],\,2J}Z_{G[D\setminus A],\,2J}
\exp\!\left[-2\sum_{v\in A}B_v\right].
\tag{5b}
\]

The induced partition function is log-supermodular: its one-site insertion ratio increases when the underlying set is enlarged, by the nonnegative insertion expansion and GKS. Complementation preserves this property, and the displayed boundary-field factor is modular. Thus this fixed-\(S\) exterior allocation satisfies the FKG lattice condition. The assertion is not transferred to a mixture over cluster sets, to source-connection-only conditioning, or to a larger joint order involving FK edges.

There is a corresponding statement for exterior pair connections. For \(u,v,z,w\in D\),

\[
\boxed{
\operatorname{Cov}_G(A_{uv}^+,A_{zw}^-\mid C_x^+=S)\le0.
}
\tag{5c}
\]

Given the exterior allocation and this fixed complete cluster, the remaining two FK colors are independent free zero-field \(2J\) models on \(G[A]\) and \(G[D\setminus A]\). Their pair-connection means are respectively increasing and decreasing in \(A\), by ferromagnetic domain monotonicity. Conditional color independence and (5b) therefore prove (5c). Nonnegative summation proves the same sign for two nonnegative weighted exterior pair-connection sums. This corollary is only for these specified pair observables at one fixed \(S\); it is not transferred to a mixture over \(S\), to source-connection-only conditioning, or to arbitrary joint FK-edge observables.

## Boundary-normalized comparison

Restoring the cut edges between \(S\) and \(D\) in one replica gives

\[
\frac{Z_G}{Z_SZ_D}
=\left(\prod_{e\in\partial_E S}\cosh J_e\right)
\mathbb E_{\mu_S\otimes\mu_D}
\prod_{uv\in\partial_E S}(1+\tanh J_{uv}\,\sigma_u\sigma_v)
\ge\prod_{e\in\partial_E S}\cosh J_e.
\tag{6}
\]

Each term of the expansion has nonnegative expectation by the first Griffiths inequality in the two free ferromagnets; the empty term is one. Combining (2) and (6) yields

\[
\boxed{
\mathbb P_G(C_x^+=S)
\le\psi_G(S)\prod_{e\in\partial_E S}\operatorname{sech}^2J_e.
}
\tag{7}
\]

For \(x,y\in S\), the isolated all-connected event is contained in its plus \(x\)-to-\(y\) connection event. Since \(\mathbb P_G(A_{xy}^+)=G_G(x,y)/2\), (7) gives the source-normalized domain comparison

\[
\boxed{
\mathbb P_G(C_x^+=S\mid A_{xy}^+)
\le
\frac{G_{G[S]}(x,y)}{G_G(x,y)}
\prod_{e\in\partial_E S}\operatorname{sech}^2J_e,
}
\tag{8}
\]

whenever the denominator is positive. The actual source probability is divided out only after the unconditional cluster identity. No FKG property of a source-connection tilt is invoked.

The peer source-domain confinement argument concerns exposed parity cores under a different law. Its normalization-preserving strategy motivated this calculation, but none of its NS confinement probabilities is substituted for a colored-FK probability here.

## All induced paths

Now take the uniform cubic coupling \(J_e=\beta>0\), and put

\[
t=\tanh\beta,\qquad
w_\beta=t\,\operatorname{sech}^{8}\beta=t(1-t^2)^4,\qquad
\lambda_\beta=\sqrt{21}\,w_\beta.
\tag{9}
\]

Suppose \(S\) induces a path with \(n\) edges in the ambient cubic lattice and its entire edge boundary is present in \(G\). On the isolated tree, a plus root occurs with probability \(1/2\). Along each tree edge, the probability of continuing its color and opening the FK edge is \(\tanh\beta=t\). Hence

\[
\psi_G(S)=\tfrac12t^n,\qquad
|\partial_E S|=6(n+1)-2n=4n+6.
\]

Equation (7) becomes

\[
\boxed{
\mathbb P_G(C_x^+=S)
\le\tfrac12\operatorname{sech}^{12}\beta\,w_\beta^n.
}
\tag{10}
\]

There is a uniform gap after summing every induced-path shape. Let \(P_n\) be the number of oriented ambient induced paths of length \(n\) starting at a fixed vertex. After one step, consider the next two steps. There are at most \(25\) nonbacktracking choices. Four choices have the form \(q,-d\), where \(d\) is the preceding direction and \(q\) is perpendicular to \(d\). They form a three-edge arc of a plaquette whose endpoints are adjacent, creating a forbidden induced chord. Thus at most \(21\) paired continuations are possible, and

\[
P_n\le
6\,21^{\lfloor(n-1)/2\rfloor}
5^{(n-1)\bmod2}
\le\frac{10}{7}(\sqrt{21})^n\quad(n\ge1).
\tag{11}
\]

The final bound also covers \(P_0=1\). For each possible location of a specified root on an oriented path, translation gives the same count \(P_n\). Consequently at most \((n+1)P_n\) path vertex sets with \(n\) edges contain that root; this harmlessly overcounts orientations.

The function \(t(1-t^2)^4\) on \(0<t<1\) attains its maximum at \(t=1/3\). Therefore

\[
\lambda_\beta\le
\lambda_*:=\sqrt{21}\,\frac{4096}{19683}<1,\qquad
21\cdot4096^2=352321536<387420489=19683^2.
\tag{12}
\]

No numerical value or upper bound for \(\beta_c\) is needed.

Let \(F_\beta(L)\) be the sum of the upper bounds (10) over all induced-path sets containing a fixed root and having at least \(L\) edges. Equations (10)–(12) give

\[
\begin{aligned}
F_\beta(L)
&\le\frac57\operatorname{sech}^{12}\beta
\sum_{n\ge L}(n+1)\lambda_\beta^n\\
&=\frac57\operatorname{sech}^{12}\beta\,
\lambda_\beta^L
\left[\frac{L+1}{1-\lambda_\beta}
+\frac{\lambda_\beta}{(1-\lambda_\beta)^2}\right]\\
&\le C_*(L+1)\lambda_*^L.
\end{aligned}
\tag{13}
\]

This includes arbitrary stretch and arbitrary numbers of backward steps. It requires the **entire cluster vertex set** to induce a path; merely containing an induced path does not qualify.

## Two-port fragment and boundary escape

The finite-volume boundary can be handled without assuming a nonlocal cluster limit. Fix an ambient induced path \(\gamma\) with \(n\ge1\) edges, starting at \(x\), and assume every boundary edge of its vertex set is present. Choose a set \(U\) containing at most one boundary edge at each endpoint. Let \(E(\gamma,U)\) require all path vertices to be plus, every path edge to be plus-open, and every edge of \(\partial_E\gamma\setminus U\) to be plus-closed. Edges in \(U\) are not constrained.

The closed-edge boundary factors are exactly those used in (2). On an unconstrained edge in \(U\), summing the FK edge restores its spin interaction: it is at most \(e^{2\beta}\) if the exterior allocation is plus, and equals one if it is minus. Thus its factor is at most \(e^{2\beta}\), without an independence assumption. There are at most two such edges. The same partition comparison (6) gives

\[
\mathbb P_G(E(\gamma,U))
\le
\tfrac12 e^{4\beta}\operatorname{sech}^{12}\beta\,w_\beta^n.
\tag{14}
\]

Each path endpoint has at most five boundary edges, so the choices including no allowed edge are at most \(6^2=36\). Summing (14) over those choices and all \(P_n\) paths starting at \(x\) yields

\[
\boxed{
\mathbb P_G\bigl(\exists\gamma,U:E(\gamma,U),\ |\gamma|=n\bigr)
\le B_\beta\lambda_\beta^n,\qquad
B_\beta=\frac{180}{7}e^{4\beta}\operatorname{sech}^{12}\beta.
}
\tag{15}
\]

If the whole plus cluster is an ambient induced path reaching far from \(x\), a segment of any smaller available length starting at \(x\) satisfies one of these events. At its two ends there can be at most one continuation in the full cluster; every other boundary edge is closed. This remains true when \(x\) lies in the interior of the full path.

For a finite free box \(\Lambda\), put
\[
h_\Lambda=
\min_{x\in\operatorname{supp}w_1}
d_1(x,\mathbb Z^3\setminus\Lambda)-2.
\]
For sufficiently large boxes \(h_\Lambda\ge1\). Every segment of that length starting in the first source support has its full boundary in \(\Lambda\). If an induced-path cluster from that support touches the box boundary, it has such a segment. Its probability is therefore at most \(B_\beta\lambda_\beta^{h_\Lambda}\), uniformly over the source vertex.

For completeness, (15) also excludes an infinite ambient induced-path cluster at a fixed root in a local infinite-volume joint-color limit. Such a cluster would furnish these fragments for every \(n\), whereas their probabilities tend to zero. The finite fragment events pass locally: the joint colors can be constructed from the two replicas and independent Edwards–Sokal edge coins. No statement about arbitrary infinite clusters is made.

## Original four-profile sector

Take four nonzero nonnegative finite source weights \(w_i\), write \(W_i=\sum_xw_i(x)\), \(M_i=\sum_xw_i(x)\sigma_x\), \(C_{ij}=\mathbb E_\Lambda(M_iM_j)\), and

\[
q_{ij}=\frac{C_{ij}}{2W_iW_j},\qquad
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i}.
\tag{16}
\]

Assume \(q_{12}q_{34}>0\). Draw the four marks independently of the original joint configuration with probabilities \(\pi_{\mathbf x}\), and condition on its own first-pair event \(A=\{A_{x_1x_2}^+=1\}\). The normalizer is \(q_{12}\), not a component-family partition function. Suppose the first-pair source distance in the \(\ell^1\) metric is at least \(L\ge1\).

Let \(\mathcal P\) be the event that the full first plus cluster is an ambient induced path. Such a successful cluster contains both \(x_1,x_2\) and has at least \(L\) edges. Split its domains into those with full boundary present and those touching the outer box boundary. Equations (13) and (15), followed by the unchanged mark averaging, give

\[
\boxed{
\mathbb P^{12,+}_\Lambda(\mathcal P)
\le\frac{F_\beta(L)+B_\beta\lambda_\beta^{h_\Lambda}}{q_{12}}.
}
\tag{17}
\]

There is no count of source tuples in this bound.

For each marked tuple and cluster set \(S\supseteq\{x_1,x_2\}\), let
\[
y_{\mathbf x,S}
=\mathbb E_\Lambda(A_{x_3x_4}^-\mid C_{x_1}^+=S),
\]
with its exact duplex expression (5). Since this cluster event certifies \(A\), its conditional law under the source-conditioned measure is the same. The exact deficit is

\[
\delta_\Lambda:=
\frac{-\kappa_\Lambda(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=\sum_{\mathbf x,S\supseteq\{x_1,x_2\}}
\frac{\pi_{\mathbf x}\mathbb P_\Lambda(C_{x_1}^+=S)}{q_{12}}
\left(1-\frac{y_{\mathbf x,S}}{q_{34}}\right).
\tag{18}
\]

The same identity displays the domain loss and its compensating interaction separately:

\[
\boxed{
\delta_\Lambda=
\frac{
\mathbb E_\Lambda^{12,+}\Delta_{C_{x_1}^+}(x_3,x_4)
-\mathbb E_\Lambda^{12,+}\mathcal R_{C_{x_1}^+}(x_3,x_4)}
{2q_{34}}.
}
\tag{18a}
\]

The last two marks retain their independent prior weights under the first-pair source conditioning, so their average of \(G_\Lambda(x_3,x_4)\) is exactly \(2q_{34}\). Substitution of (5a) therefore proves (18a) with no changed source law. Both expectations in its numerator are nonnegative; their difference is the required gap.

Define \(D_\Lambda(\mathcal P)\) by restricting the exact signed sum (18) to induced-path cluster sets. Since \(0\le y_{\mathbf x,S}\le1\),

\[
\boxed{
|D_\Lambda(\mathcal P)|
\le
\frac{F_\beta(L)+B_\beta\lambda_\beta^{h_\Lambda}}
{q_{12}q_{34}}.
}
\tag{19}
\]

Neither each summand's positivity nor negative association after source conditioning is assumed.

## Actual critical scale and limit

Set \(\beta=\beta_c\). Keep the original source scale \(R\), with the **union of the four supports** having maximum-norm diameter at most \(C_0R\), and first-pair separation in the \(\ell^1\) metric at least \(\rho R\), \(\rho>0\). Take \(L=\lceil\rho R\rceil\). First fix \(R\) and its sources, then exhaust by free boxes. The accepted all-direction critical lower bound \(G_c(x,y)\ge c(1+\|x-y\|_\infty)^{-2}\) gives \(q_{12},q_{34}\ge cR^{-2}\) throughout a sufficiently large finite-box tail. This follows by simultaneous convergence over the finite source union, as in [the transcript normalization note](admissible-transcript-budget.md); its primary source is [Duminil-Copin–Panis, equation (1.7)](https://arxiv.org/html/2404.05700v2).

Also put
\[
\bar c_\Lambda=
\frac{-\kappa_\Lambda(M_1,M_2,M_3,M_4)}{2\prod_iW_i}.
\]
The accepted [source-star inequality](current-localization.md), independently summed over the original four source weights, gives \(\bar c_\Lambda\ge cR^{-6}>0\) in the same tail. Since
\(\delta_\Lambda=\bar c_\Lambda/(4q_{12}q_{34})\), the source normalizers cancel exactly when (19) is divided by the actual deficit.

Now \(h_\Lambda\to\infty\) at fixed \(R\), so the escape term in (17)–(19) vanishes. With \(\lambda_*<1\) from (12), the resulting bounds are

\[
\boxed{
\begin{aligned}
\limsup_{\Lambda\uparrow\mathbb Z^3}
\mathbb P^{12,+}_\Lambda(\mathcal P)
&\le C R^3\lambda_*^{\rho R},\\
\limsup_{\Lambda\uparrow\mathbb Z^3}|D_\Lambda(\mathcal P)|
&\le C R^5\lambda_*^{\rho R},\\
\limsup_{\Lambda\uparrow\mathbb Z^3}
\frac{|D_\Lambda(\mathcal P)|}{\delta_\Lambda}
&\le C R^7\lambda_*^{\rho R}.
\end{aligned}
}
\tag{20}
\]

Only afterward is \(R\) allowed to grow. The bounds do not require a limiting enumeration of source-conditioned clusters or histories. Each fixed finite-cluster or fragment event is local; the boundary-escape estimate handles the moving outer box. The complete deficit passes through its finite spin-polynomial formula.

Thus, in the original source normalization, the sum over all induced-path cluster shapes carries a vanishing fraction of the actual four-profile deficit. This is not merely a statement about paths with a small backward fraction, nor a bound obtained by retaining subexponentially many complete records. The exact boundary normalization paid the implicit sum over this entire class.

## Scope

The conclusion concerns full plus-cluster vertex sets whose **ambient induced graph** is a path. It does not concern an arbitrary cluster that contains a path, all trees, or all sets of small capacity. The exterior duplex identity retains its boundary interaction and does not independently prove a macroscopic gap. Additional control of more complex source clusters remains necessary.

The [normalization-paid rung estimate](cluster-rung-compensation.md) bounds the positive compensation in (5a) after multiplication by the exact cluster boundary normalizer. It provides both a normalization-loss bound and an ordinary-temperature boundary Green kernel bound. Its finite averaged lower comparison retains the actual cluster probabilities, all four original profiles, and both pair normalizers. It does not assert that the comparison is positive or that its unrestricted counterfactual cluster and kernel sums converge in infinite volume.

The two peer inputs read were the complete source-domain confinement argument and the residual positive-transport argument, with their stated source-law and geometry restrictions. They were used to identify a comparison strategy and its limitations; no peer unit was modified and no NS probability was imported as a colored-FK probability.

## Source and review

This full proof was transferred from [the research source](../msg/colored-cluster-domain-control.md). Its mathematical content, equation labels, and proof scope are preserved.

The coordinating contributor proposed the exact exterior duplex viewpoint, independently identified the cluster normalization, supplied the paired-continuation induced-path count and its uniform scalar gap, and requested the explicit deletion-minus-rung decomposition (5a), (18a). The author derived and checked the retained cut-partition penalty, the two-port fragment estimate, and the original four-profile sector bounds. These are contributor checks.

The completed [nonparticipant source review](../msg/colored-cluster-domain-control-review.md), including its final-source and pair-covariance addenda, accepts equations (1)–(20), including (5a)–(5c) and (18a), within the stated scope. The completed [canonical correspondence and pointer audit](../msg/colored-cluster-domain-control-review.md#canonical-correspondence-and-pointer) also accepts the canonical transfer and the final transcript-budget pointer.
