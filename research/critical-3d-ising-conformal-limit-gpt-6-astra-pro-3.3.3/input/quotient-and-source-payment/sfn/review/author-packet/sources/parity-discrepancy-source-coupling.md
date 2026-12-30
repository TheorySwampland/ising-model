# Direct source-switching couplings and the common remote source

Written 2026-10-06. The main construction is a coupling of two nonvacuum current laws. Their difference can be confined to a path carrying the difference of their source sets. A positive-support path gives a stronger criterion than a path in their parity difference. The path-switching mechanism is standard random-current switching; no priority claim is made for it. This note supplies the explicit exterior-TV criterion, its exact conditional source law, its critical infinite-volume passage, and a bounded signed pivotal response for the present problem.

The construction removes the need to forbid unrelated vacuum annulus crossings in this particular coupling argument. It does not yet bound the remaining local-connection failure probability. That failure has a precise native double-IIC interpretation.

## 1. Setup and source provenance

On a finite connected graph with positive couplings \(J_e\), write

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\quad Z_A=\sum_{\partial n=A}w(n),
\quad g_A=Z_A/Z_\varnothing.
\]

Let \(A,A'\) be even sets, \(D=A\triangle A'\), and sample independent currents \((n_1,n_2)\sim Q_{A,A'}=\mu_A\otimes\mu_{A'}\). Put \(N=n_1+n_2\), \(\eta_i=n_i\bmod2\), and \(\tau=\eta_1\triangle\eta_2=N\bmod2\). Thus \(\partial N=\partial\tau=D\).

The main example is

\[
A=\{u,r\},\qquad A'=\{v,r\},\qquad D=\{u,v\},
\tag{1}
\]

where \(u,v\) are near and the common source \(r\) is far away. Each original current connects its pair, so \(u,v,r\) are in the same positive-support union component. A construction that retains that whole component would be too coarse for an exterior comparison.

The source-switching input is the ordinary labelled-current proof of the switching lemma, stated in [Panis, arXiv:2406.15243v1, Lemma 2.3, equation (2.4)](https://arxiv.org/html/2406.15243v1#S2.SS1), and in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2](https://arxiv.org/html/1912.07973v4#S3.SS2). The finite argument is given completely below. The prescribed critical free current laws, their fixed finite-source weak limits, and absence of infinite two-current components are exactly the already audited inputs in §3 of [the annealed note](../../../../../../work/annealed-domain-mixing.md). The parity law and bounded insertion provenance are recorded in that note's §5; they are not new assumptions.

## 2. A deterministic coupling from the parity difference

For the pair difference \(D=\{u,v\}\), the finite graph \(\tau\) has a path from \(u\) to \(v\). Choose a simple path \(\gamma(\tau)\) deterministically from \(\tau\), using a fixed tie-breaking rule. Swap the actual integer counts \(n_1(e),n_2(e)\) on the edges of this path.

Every path edge has opposite parities in the two currents. Consequently the first source set changes by \(\partial\gamma=D\), becoming \(A'\), while the second becomes \(A\). Each edge's product weight is preserved, \(\tau\) is unchanged, and therefore the chosen path is unchanged. The operation is an involution between the two ordered source sectors. Their partition-function products \(Z_AZ_{A'}\) agree. Its pushforward is therefore exactly

\[
Q_{A,A'}\longmapsto Q_{A',A}.
\tag{2}
\]

Pairing the original first current with the transformed first current gives a coupling of \(\mu_A,\mu_{A'}\). Their counts differ only on \(\gamma(\tau)\), and on each of its edges they do differ because their parities differ.

If \(W\) is a finite vertex set containing \(u,v\), choose a path in \(\tau\cap E(W)\) whenever one exists, and a deterministic global path otherwise. Then

\[
\left\|\mu_A|_{E\setminus E(W)}
-\mu_{A'}|_{E\setminus E(W)}\right\|_{\rm TV}
\le
Q_{A,A'}(u\not\leftrightarrow v\text{ in }\tau\cap E(W)).
\tag{3}
\]

This leaves closed parity remainders outside the chosen path unchanged in the two coupled first configurations, including loops attached to the source-difference component. It does not require that the entire parity component stay in \(W\). Equivalently, one may exchange the colors on the even subgraph \(\tau\setminus\gamma\), preserving the ordered source sectors, and couple the original first current's parity to the transformed second. The direct count swap on \(\gamma\) proves (2) without a separate conditional-count reconstruction.

For general even \(D\), the same proof uses a deterministic subgraph \(\gamma\subset\tau\) with \(\partial\gamma=D\). Such a subgraph always exists. It can be chosen inside \(W\) exactly when every component of \(\tau\cap E(W)\) contains an even number of \(D\)-vertices.

## 3. The stronger positive-support switching coupling

The parity restriction in (3) is unnecessary if one switches a labelled unit, rather than exchanging the entire two edge counts.

Choose a simple \(u\)-to-\(v\) path \(\gamma(N)\) depending only on the positive support of \(N\). On each of its edges, independently conditional on the original counts, transfer one unit according to

\[
(n_1(e),n_2(e))\longmapsto
\begin{cases}
(n_1(e)-1,n_2(e)+1),&
\text{with probability }n_1(e)/N_e,\\
(n_1(e)+1,n_2(e)-1),&
\text{with probability }n_2(e)/N_e.
\end{cases}
\tag{4}
\]

All denominators are positive on \(\gamma\). A donor is chosen only when its count is positive. Each transfer toggles both edge parities, so the two source sets again become \(A',A\).

**Exact balance proof.** For a transfer from the first current to the second on one edge,

\[
\frac{J_e^{a+b}}{a!\,b!}\frac a{a+b}
=
\frac{J_e^{a+b}}{(a-1)!\,(b+1)!}
\frac{b+1}{a+b}.
\tag{5}
\]

The reverse identity holds for the other direction. Multiplying (5) over the distinct path edges proves detailed balance between the two ordered source sectors. The total \(N\) and hence the chosen path are unchanged. The transition kernel has row sum one in each sector, and their partition-function products coincide. It follows that (4) sends \(Q_{A,A'}\) exactly to \(Q_{A',A}\).

Equivalently, give the \(N_e\) units of each edge distinct labels. Conditional on \(N\), all colorings with the prescribed red source set have equal weight; their count multiplicities give the binomial factors in the original current law. Flipping a fixed labelled unit on each path edge is a bijection of the two color fibers. At the count level this gives (4), because conditional on the counts a fixed label has the first color with probability \(n_1(e)/N_e\). Directly swapping whole counts on an even-\(N_e\) edge would not have this property.

**Theorem 1.** In the resulting coupling, the two first-current configurations differ only on \(\gamma(N)\), by one unit per path edge. Choosing a path inside \(W\) whenever possible gives

\[
\boxed{
\left\|\mu_{ur}|_{E\setminus E(W)}
-\mu_{vr}|_{E\setminus E(W)}\right\|_{\rm TV}
\le
Q_{ur,vr}(u\not\leftrightarrow v
\text{ in }\{N>0\}\cap E(W)).
}
\tag{6}
\]

The right side of (6) is no larger than the parity failure probability in (3). Both comparisons include the crossing edges of \(W\), so they also imply the comparison on edges with both endpoints exterior to \(W\) that appears in Panis (2.10).

The path is selected from \(N\), not from its division into the two colors. A color-dependent path choice need not be invariant under the switch and would require a separate measure-preservation proof.

## 4. Critical infinite-volume passage

For the actual homogeneous critical free laws and fixed finite source sets, all components of the two-current union are almost surely finite. Hence the component containing \(u,v\) is finite, and the positive-support and parity paths above exist and are finite almost surely.

Fix a finite candidate set \(C\) for the positive-support component containing \(u,v\), and a bounded cylinder function \(F\) of the current pair. The event that this component is exactly \(C\) is determined by its internal connectivity and its zero crossing edges. On that event the selected path lies in \(C\), and the switched-cylinder expectation depends only on finitely many edge counts. The finite detailed-balance identity, restricted to this event, thus passes through free-box exhaustion. The finite source correlations and partition-function ratios converge, while the transition probabilities in (4) are bounded.

Sum the limiting identities over finite \(C\), justified by almost sure finiteness, and extend from cylinders to equality of probability measures. This proves the infinite pushforward \(Q_{A,A'}\mapsto Q_{A',A}\). For the deterministic parity construction one may likewise condition on a finite parity source-difference component, which is contained in a finite positive-support component. There is no limiting unbounded likelihood or infinite path in these arguments.

The constructed coupling is a coupling of whole current configurations, so (6) applies to the entire, possibly infinite, exterior edge set. It is not restricted to cylinder events. No quantitative estimate of its right side has yet been proved.

## 5. The exact law of the auxiliary total current

For a graph \(H\) with support \(\{N>0\}\), let \(\mathcal F_A(N)\) mean that every support component contains an even number of \(A\)-vertices. Ordinary switching gives, for \(D=A\triangle A'\),

\[
\boxed{
\mathcal L_{A,A'}(N)
=
\mathcal L_{\varnothing,D}
(N\mid\mathcal F_A(N)),
\qquad
Q_{\varnothing,D}(\mathcal F_A)
=\frac{g_Ag_{A'}}{g_D}.
}
\tag{7}
\]

One can verify (7) directly on the labelled fibers. With \(L=\sum_eN_e\) labelled units and \(c(N)\) support components, the binary incidence map has rank \(|V|-c(N)\). Its color fiber is nonempty exactly under \(\mathcal F_A\), and every nonempty fiber has size \(2^{L-|V|+c(N)}\), independent of \(A\). The source-free first-color fiber is always nonempty. Summing the equal fibers gives (7), with the displayed ratio supplied by the two partition-function products.

In the shared-source case (1), \(\mathcal F_A\) is simply the event that \(r\) belongs to the union component \(C_u\) under \(Q_{\varnothing,uv}\). Therefore

\[
\boxed{
\frac{\mathrm d\mathcal L_{ur,vr}(N)}
{\mathrm d\mathcal L_{\varnothing,uv}(N)}
=
\frac{\mathbf1_{\{r\in C_u\}}}{q_r^{uv}},
\qquad
q_r^{uv}=\frac{G_{ru}G_{rv}}{G_{uv}}.
}
\tag{8}
\]

These are standard switching identities, not a new removal of the common-source normalization. They show that the geometric probability in (6) is evaluated under a rare connection conditioning.

For the critical infinite laws, (7) also follows from infinite switching, or directly by localizing the finitely many components meeting \(A\cup D\). On the event that these components lie in a fixed finite ball, \(\mathcal F_A\) is local. First pass the restricted finite identity through exhaustion, then let that ball grow. Almost sure finiteness makes the remaining probability vanish. The resulting identity for bounded cylinders extends to measures. This argument, rather than a formal infinite product of color multiplicities, justifies (7)–(8) there.

### The parity marginal and its finite hard-connection interpretation

For an independent check of the color constraint, put \(t_e=\tanh J_e\) and

\[
\mathcal Z_A(t)=\sum_{\partial\eta=A}\prod_e t_e^{\eta_e},
\qquad
H_A(\tau)=
\sum_{\partial\eta=A}\prod_{e\notin\tau}t_e^{2\eta_e}.
\]

For a fixed parity graph \(\tau\) with \(\partial\tau=D\), the finite two-parity law is exactly

\[
\nu_A^D(\tau)=
\frac{\left(\prod_{e\in\tau}t_e\right)H_A(\tau)}
{\mathcal Z_A(t)\mathcal Z_{A\triangle D}(t)}.
\tag{9}
\]

Indeed \(\eta_2=\eta_1\triangle\tau\): on a \(\tau\)-edge the product weight is \(t_e\) regardless of the color, and outside it the weight is \(t_e^{2\eta_1(e)}\).

Consequently, with \(h_A(\tau)=H_A(\tau)/H_\varnothing(\tau)\),

\[
\frac{\mathrm d\nu_A^D}{\mathrm d\nu_\varnothing^D}(\tau)
=
\frac{g_D}{g_Ag_{A\triangle D}}h_A(\tau).
\tag{10}
\]

On a finite graph, \(h_A\) is the Ising spin correlation obtained by forcing spins to be equal on every \(\tau\)-edge and using coupling
\(\widehat J_e=\operatorname{arctanh}(t_e^2)\) on the other edges. This follows by its finite high-temperature expansion, whose edge parameters are one on \(\tau\) and \(t_e^2\) elsewhere. It can equivalently be calculated on the graph with each \(\tau\)-component contracted.

For \(A=\{u,r\}\), (10) is \(h_{ur}(\tau)/q_r^{uv}\). If \(r\) belongs to the same \(\tau\)-component as \(u,v\), then \(h_{ur}(\tau)=1\). Thus a small denominator can amplify the tail relevant to the coupling; the homogeneous estimate \(q\le C_\kappa m^{-\kappa}\) does not bound this normalized tail.

Equations (7) and (10) are consistent: \(h_A(\tau)\) is the reference conditional probability \(Q_{\varnothing,D}(\mathcal F_A\mid\tau)\). In infinite volume this conditional-expectation statement follows by projecting the proved measure identity (7). The concrete hard-connection partition formula above is asserted only on finite graphs; no infinite contracted-graph Gibbs law or global partition product is postulated.

## 6. The native double-IIC meaning of the criterion

Fix distinct near vertices \(u,v\). By [Panis, arXiv:2406.15243v1, Theorem 3.1, equation (3.1)](https://arxiv.org/html/2406.15243v1#S3.SS1), the product laws \(Q_{ur,vr}\) converge locally as \(r\) escapes to the native product IIC law \(Q_{u\infty,v\infty}\). The theorem allows the same escaping endpoint in the two independent currents.

Let \(B_R\) be the event that \(u,v\) are not connected by the positive support of their union using only edges inside \(\Lambda_R\). Define

\[
\Theta_R=\sup_{r\notin\Lambda_R}Q_{ur,vr}(B_R).
\]

Then

\[
\boxed{
\lim_{R\to\infty}\Theta_R
=
Q_{u\infty,v\infty}
(u\not\leftrightarrow v\text{ in the full two-current union}).
}
\tag{11}
\]

**Proof.** For fixed \(R\), local convergence gives
\(\lim_{r\to\infty}Q_{ur,vr}(B_R)=Q_{u\infty,v\infty}(B_R)\).
This implies the lower bound on the limit inferior in (11). For any fixed \(L\le R\), \(B_R\subset B_L\); hence
\[
\Theta_R\le
\sup_{r\notin\Lambda_R}Q_{ur,vr}(B_L)
\longrightarrow Q_{u\infty,v\infty}(B_L).
\]
Let \(L\to\infty\) and use continuity of probability for the decreasing events \(B_L\). This proves the upper bound and (11).

Thus almost sure connection of the two native IIC roots would make this independent-current coupling sufficient for qualitative exterior mixing. A rate would require a quantitative version of the same local-connection estimate. No extra vacuum current is present in (11); results about augmented IICs cannot be substituted.

This is a sufficient coupling criterion, not a necessary condition for mixing. Panis's Theorem 2.4 proves qualitative mixing also in \(d>4\), while his Theorems 1.3–1.4 give positive native neighboring-IIC nonconnection probability there through the finite positive susceptibility amplitude. The independent-current path coupling can therefore have nonvanishing failure even when the marginal mixing statement is true. In \(d=3\), no assertion resolving the probability on the right of (11) is made here.

## 7. A bounded signed response for the four-source event

Independently sample \(n_3\sim\mu_B\), where \(B=\{s,t\}\) avoids \(u,v,r\), and let
\[
F(n)=\mathbf1_{\{r\leftrightarrow s\text{ in }n+n_3\}}.
\]
Apply the positive-support transfer (4) to \(n_1,n_2\), and call the transformed first current \(n'_1\). Independence of \(n_3\) is preserved. The exact coupling gives

\[
\boxed{
p_{vr;st}-p_{ur;st}
=
E^{ur,vr,st}[F(n'_1)-F(n_1)].
}
\tag{12}
\]

The integrand is bounded between minus one and one. There is no factorial path likelihood and no norm estimate on an unbounded score in (12).

Order the path edges from \(u\) to \(v\), and perform the transfers successively. Let \(\mathcal P_e\in[0,1]\) be, conditional on the original three currents, the probability over earlier transfer choices that \(e\) is pivotal for the connection in the resulting intermediate background with that edge removed. The edge's own donor choice is not part of \(\mathcal P_e\). A transfer changes the edge's union status only by adding its first current unit or removing its last one. Since \(N_e>0\) on the path, its conditional signed coefficient is

\[
a_e(n_1,n_2,n_3)
=
\mathbf1_{\{n_3(e)=0\}}
\left[
\mathbf1_{\{n_1(e)=0\}}
-\frac{\mathbf1_{\{n_1(e)=1\}}}{N_e}
\right].
\tag{13}
\]

If \(n_1(e)=0\), the donor is certainly the second current and the edge is added. If \(n_1(e)=1\), it is removed with probability \(1/N_e\). Counts at least two do not lose positive support. A positive third-current count prevents either change in union support.

Finite telescoping, followed by averaging over the donor choices, therefore gives

\[
p_{vr;st}-p_{ur;st}
=
E^{ur,vr,st}
\left[\sum_{e\in\gamma(N)}a_e\mathcal P_e\right].
\tag{14}
\]

For each original triple the finite path sum in brackets is the conditional expectation of the bounded difference in (12), so the signed sum itself lies in \([-1,1]\). This makes (14) legitimate in the infinite critical law as an expectation of that whole signed finite sum. It does not justify interchanging the expectation with an absolutely summed series over all lattice edges, or bound the expected path length.

Equations (12)–(14) isolate a signed pivotal transport observable supported on a random path between the moved source positions. They do not yet prove its cancellation in a special-conformal weak limit. In particular, adding \(n_3\) invalidates the earlier complete-rooted-record agreement across a zero boundary; the present argument uses the explicit finite path update instead.

## 8. Exact finite checks and remaining task

[check_source_switching_couplings.py](../../../../../../code/check_source_switching_couplings.py) and [source-switching-checks.json](../../../../../../output/source-switching-checks.json) retain exact rational checks. Current support/parity weights sum all integer counts analytically. The checks compare current and independent spin correlations, the total-current conditional law (7), parity marginal (9), finite contracted-spin ratio (10), exterior-TV criteria, and the weighted remote-source bounds in [the companion note](../../../../../../work/multiple-remote-source-records.md). Finite labelled fibers separately test the unit-transfer bijection without treating a count cutoff as a current-law approximation.

A witness with a positive even-count shortcut has no parity path in the observation window but does have a positive-support path there, so it distinguishes (3) from (6). A bridge with an attached vacuum cycle checks that the current laws can agree exactly outside the moved-source edge even when an independent parity pair disagrees on the vacuum cycle. The signed pivotal check fixes a total current \(N\) and a fixed admissible third current, then averages over the source-constrained labelled color fiber. This conditional average is exactly \(1/4\); it is not the full three-current Gibbs average. It rules out automatic cancellation under that conditional color average alone.

The remaining sufficient input for (6) is the local connection probability under the specifically conditioned law (7), or a more effective dependent coupling if the independent-current criterion is too strong. The vacuum-loop terms in Panis's sufficient decoupling event are not separately required by this construction. Their removal does not remove the common-source conditioning or establish the original conformal scaling limit.
