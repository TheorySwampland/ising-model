# Current cluster and boundary comparison

Written 2026-09-29. This note unpacks an exact deleted-domain representation of the original sourced-current connection probability, then tests what the assumed two-point power law can supply. Established current identities give positive probability of a large cluster mass and, below the endpoint, a macroscopic covariance capacity. A deterministic macroscopic path nevertheless produces a vanishing deletion effect. Converting the stronger current-cluster geometry into a lower deletion response still requires an Ising-specific comparison; its graph-independent Gaussian form is false.

The model and objective remain those of [the entry](../ENTRY.md) and [the full problem](../input/problem.md). The notation for the original connection probability follows [the non-Gaussian route](non-gaussian-route.md). No non-Gaussian limit is proved here.

## Finite-domain convention

Let \(V\) be a finite free graph with ferromagnetic edge couplings. Write \(Z_V^A\) for its unnormalized current partition function with sources \(A\), and put

\[
G_V(x,y)=Z_V^{\{x,y\}}/Z_V^\varnothing.
\]

Sources are interpreted modulo two. If either endpoint is absent from a vertex set \(U\), define \(G_U(x,y)=0\); otherwise \(G_U\) is the free Ising correlation on its induced subgraph. Assume each source-current normalizer used below is positive. The four marked vertices are distinct unless stated otherwise.

Let \(\mathbb P_V^{12,34}\) denote two independent currents with sources \(\{x_1,x_2\}\) and \(\{x_3,x_4\}\), and define

\[
p_V=\mathbb P_V^{12,34}[x_1\leftrightarrow x_3
\text{ in the union of the two current supports}].
\]

## Exact deletion identity

Instead sample \((n,m)\sim\mathbb P_V^{12,\varnothing}\), and let \(C=C_{n+m}(x_1)\) be the entire union component of \(x_1\). Then

\[
\boxed{
p_V=\mathbb E_V^{12,\varnothing}
\left[1-\frac{G_{V\setminus C}(x_3,x_4)}{G_V(x_3,x_4)}\right].
}
\tag{1}
\]

This is the first equality in [Aizenman–Duminil-Copin, equation (A.7), following Lemma A.1](https://arxiv.org/pdf/1912.07973v4); the elementary factorization below makes its event and domain conventions explicit. Here augmentation by a sourceless current occurs inside an exact correlation identity. Equation (1) does not replace the original connection event by intersection of augmented source clusters.

To prove it, fix \(A\subseteq V\) containing \(x_1,x_2\). Let \(T(A)\) be the total weight of internal current pairs on \(A\), with sources \(12,\varnothing\), whose union component of \(x_1\) is all of \(A\). All boundary-crossing edges of both currents must have count zero. Under \(\mathbb P_V^{12,\varnothing}\), the component probability is therefore

\[
\mathbb P_V^{12,\varnothing}[C=A]
=\frac{T(A)(Z_{V\setminus A}^{\varnothing})^2}
{Z_V^{12}Z_V^{\varnothing}}.
\tag{2}
\]

On the event defining \(1-p_V\), the source pair \(34\) lies outside this component. Its probability with component \(A\) is

\[
\frac{T(A)Z_{V\setminus A}^{\varnothing}Z_{V\setminus A}^{34}}
{Z_V^{12}Z_V^{34}}
=\mathbb P_V^{12,\varnothing}[C=A]
\frac{G_{V\setminus A}(x_3,x_4)}{G_V(x_3,x_4)}.
\]

The zero convention covers a deleted endpoint. Summing over \(A\) proves (1).

For the infinite-volume critical free state, apply (1) in growing free boxes at each fixed source quadruple. The original current probability converges through its exact ratio of spin correlations. Thus the expectation on the right of (1) has that same limit. This statement requires no convergence theorem for random deleted domains and does not exchange the box limit with growing source separations.

## A single-current comparison

Fix \(D\subset V\) disjoint from \(x,y\), and put \(U=V\setminus D\). Mixed-domain switching gives

\[
\frac{G_U(x,y)}{G_V(x,y)}
=\bigl(\mathbb P_V^{xy}\otimes\mathbb P_U^{\varnothing}\bigr)
[x\leftrightarrow y\text{ using union edges entirely in }U].
\tag{3}
\]

Indeed, switching the sources between the two currents along a path in \(U\) changes the partition-function factor from \(Z_V^{xy}Z_U^\varnothing\) to \(Z_V^\varnothing Z_U^{xy}\). Under the latter source assignment, the connection within \(U\) is automatic. If \(G_U=0\), both sides of the unnormalized identity are zero.

Whenever the source cluster of the first current avoids \(D\), its \(x\)-to-\(y\) path already lies in \(U\). Consequently

\[
\mathbb P_V^{xy}[C_n(x)\cap D\ne\varnothing]
\ge 1-\frac{G_U(x,y)}{G_V(x,y)}.
\tag{4}
\]

By the zero convention, (4) remains trivially true if \(D\) contains an endpoint. For instance, conditioning on an independent original \(12\) source cluster in (4) gives a lower bound on the original union connection probability. That comparison is generally only a lower bound; (1), using the entire \(12,\varnothing\) union component, is exact.

## A deletion upper bound

The switching identity for one marked vertex is

\[
\mathbb P_V^{xy,\varnothing}
[x\leftrightarrow u\text{ in }n+m]
=\frac{G_V(x,u)G_V(y,u)}{G_V(x,y)}.
\tag{5}
\]

It is the sourced-plus-sourceless identity used in [the first current note](non-gaussian-route.md#intersection-estimate-and-its-direction); a primary presentation is [Aizenman, equation (5.9)](https://arxiv.org/pdf/2112.04248).

Use (4), a union bound over \(D\), and then the inclusion of the original source cluster in the augmented cluster. Equation (5) gives the concrete inequality

\[
\boxed{
0\le G_V(x,y)-G_{V\setminus D}(x,y)
\le\sum_{u\in D}G_V(x,u)G_V(y,u).
}
\tag{6}
\]

The left inequality is Griffiths monotonicity. The direction of (6) is important: the two-point potential controls the deletion effect from above, not from below. In particular, it cannot be inserted into (1) to prove a positive lower bound on \(p_V\).

For a finite set \(D\subset\mathbb Z^3\), take growing free boxes in (6). Monotonicity and convergence of every correlation give

\[
0\le G(x,y)-G_{\mathbb Z^3\setminus D}(x,y)
\le\sum_{u\in D}G(x,u)G(y,u),
\tag{7}
\]

where the deleted infinite-volume correlation is itself defined by free-box exhaustion.

## Thin-path obstruction

Assume the uniform power law contemplated by the target,

\[
G(x,y)\sim A|x-y|^{-p},\qquad
1<p\le\frac32.
\tag{8}
\]

Only two-sided bounds with this power are needed here. Suppose

\[
c_0n\le|x_n-y_n|\le C_0n,\qquad
\operatorname{dist}(D_n,\{x_n,y_n\})\ge c_0n.
\]

Then (7) implies

\[
0\le1-\frac{G_{\mathbb Z^3\setminus D_n}(x_n,y_n)}{G(x_n,y_n)}
\le C|D_n|n^{-p}.
\tag{9}
\]

In particular, every such set with \(|D_n|=o(n^p)\) has a vanishing relative deletion effect. A path with \(O(n)\) vertices gives the bound \(O(n^{1-p})\to0\).

One explicit macroscopic arrangement is

\[
x_1=-ne_1,\quad x_2=ne_1,\quad
x_3=ne_2,\quad x_4=-ne_2,\qquad
D_n=\{ke_1:-n\le k\le n\}.
\]

All four source separations have order \(n\), and \(D_n\) joins the first source pair. Yet deleting \(D_n\) has relative effect tending to zero on \(G(x_3,x_4)\). Thus retaining only a macroscopic connecting path from a current cluster does not suffice for the deletion route. This is a consequence within the exact critical model, conditional on (8). It neither bounds the entire random cluster from above nor excludes a positive effect from its additional mass and branches.

## Cluster mass and energy

Under \(\mathbb P_V^{12,\varnothing}\), (5) gives

\[
\mathbb P_V^{12,\varnothing}[u\in C]
=\frac{G_V(x_1,u)G_V(x_2,u)}{G_V(x_1,x_2)}.
\tag{10}
\]

There is also an established joint-occupancy bound, [Aizenman–Duminil-Copin, Proposition A.3, equation (A.11)](https://arxiv.org/pdf/1912.07973v4):

\[
\mathbb P_V^{12,\varnothing}[u,v\in C]
\le\frac{
G_V(x_1,u)G_V(u,v)G_V(v,x_2)
+G_V(x_1,v)G_V(v,u)G_V(u,x_2)}{G_V(x_1,x_2)}.
\tag{11}
\]

The proof in that source works in finite volume before taking an infinite-volume limit. Thus no three-dimensional restriction or additional regular-scale assumption is being imported with (11).

Take \(x_i\) at fixed, distinct macroscopic locations at scale \(n\), and let \(B\) be a fixed ball separated from their limiting locations. Put \(B_n=nB\cap\mathbb Z^3\), and take \(n\) sufficiently large in the bulk estimates below. For each fixed such \(n\), take free boxes \(V\) sufficiently large that their correlations between source pairs and from the sources to all points of \(B_n\) are at least one half of the infinite-volume correlations. Such boxes exist by monotone convergence; their necessary size may depend on \(n\). No proportional box size is assumed. Equations (8), (10), and (11) give, uniformly in those sufficiently large boxes,

\[
\mathbb P_V^{12,\varnothing}[u\in C]\asymp n^{-p},\qquad
\mathbb P_V^{12,\varnothing}[u,v\in C]
\le Cn^{-p}G(u,v),\quad u,v\in B_n.
\tag{12}
\]

Write \(M=|C\cap B_n|\). Since \(|B_n|\asymp n^3\), summing (12) and the shell bound \(\sum_{|z|\le Cn}G(0,z)\le C'n^{3-p}\) gives

\[
\mathbb E M\asymp n^{3-p},\qquad
\mathbb E M^2\le Cn^{6-2p}.
\tag{13}
\]

The second-moment inequality therefore supplies \(c,q>0\), independent of \(n\) and the sufficiently large free box, such that

\[
\mathbb P_V^{12,\varnothing}[M\ge cn^{3-p}]\ge q.
\tag{14}
\]

The endpoints \(x_3,x_4\), when also macroscopically separated from the first source pair, each belong to \(C\) with probability \(O(n^{-p})\). Their direct contribution to (1) vanishes. Estimate (14) concerns the bulk cluster, away from those endpoints.

There is a corresponding energy estimate. Use the **infinite-volume** covariance as a deterministic kernel and define

\[
\mathcal E(C\cap B_n)
=\sum_{u,v\in C\cap B_n}G(u,v).
\]

By (12), including its diagonal case,

\[
\begin{aligned}
\mathbb E\mathcal E(C\cap B_n)
&\le Cn^{-p}\sum_{u,v\in B_n}G(u,v)^2\\
&\le
\begin{cases}
C n^{6-3p},&1<p<3/2,\\
C n^{3/2}\log n,&p=3/2,
\end{cases}
\qquad n\ge2.
\tag{15}
\end{aligned}
\]

The change at the endpoint is the elementary shell sum of \((1+|z|)^{-2p}\).

## Covariance capacity

For a nonempty finite set \(D\), define its capacity for the covariance kernel by

\[
\operatorname{Cap}_G(D)
=\left[
\inf_{\substack{\mu(u)\ge0,\ \operatorname{supp}\mu\subset D\\
\sum_u\mu(u)=1}}
\sum_{u,v}\mu(u)G(u,v)\mu(v)
\right]^{-1}.
\tag{16}
\]

Set \(\operatorname{Cap}_G(\varnothing)=0\). This is a deterministic functional of \(G\) and \(D\), not a definition of an Ising deletion response. The uniform probability measure on \(D=C\cap B_n\), when nonempty, gives

\[
\operatorname{Cap}_G(C\cap B_n)
\ge\frac{M^2}{\mathcal E(C\cap B_n)}.
\]

Use (14), and choose a sufficiently large fixed multiple of the right-hand side of (15) so that Markov's inequality makes the probability of exceeding that energy at most \(q/2\). Their intersection has probability at least \(q/2\). Consequently there are \(c,q'>0\) such that

\[
\mathbb P_V^{12,\varnothing}\left[
\operatorname{Cap}_G(C\cap B_n)\ge
\begin{cases}
c n^p,&1<p<3/2,\\
c n^{3/2}/\log n,&p=3/2
\end{cases}
\right]\ge q'.
\tag{17}
\]

For sets inside \(B_n\), (8) also gives the deterministic upper bound \(\operatorname{Cap}_G(D)\le Cn^p\), because every \(G(u,v)\) in its energy is at least \(cn^{-p}\). Thus (17) has the full macroscopic capacity order below the endpoint. At the endpoint it has a logarithmic loss; no claim eliminating that loss is made.

The mass second moment and this capacity bound are therefore available from the stated power-law hypothesis. They do **not** supply the missing lower comparison between this functional and the free Ising correlation in the complement. That is a separate issue from a failure to control the mass variance.

## Why a Gaussian capacity substitution fails

For a Gaussian field with covariance matrix \(K\), conditioning its value at one vertex \(u\) to be zero changes the covariance by the Schur term

\[
K(x,u)K(u,u)^{-1}K(u,y).
\tag{18}
\]

The free Ising covariance on a deleted graph is not this conditional Gaussian covariance. The failure is visible on the nearest-neighbor three-vertex path \(x-y-u\), at any fixed finite coupling \(\beta>0\). Put \(t=\tanh\beta\). Then

\[
G(x,y)=t,\qquad G(x,u)=t^2,\qquad G(y,u)=t,
\qquad G(u,u)=1.
\]

Deleting the leaf \(u\) leaves \(G(x,y)=t\) unchanged. Its Ising deletion deficit is zero, whereas (18), applied to the same covariance matrix, is \(t^3>0\). Therefore no graph-independent positive-factor lower comparison between the free Ising deletion deficit and this Gaussian potential expression is valid.

This finite-graph example does not refute a new estimate specialized to full critical \(\mathbb Z^3\) and its random current clusters. It identifies the exact invalid step in a proposed capacity argument: a two-point power law, even together with information about the random set's size or energy, does not license replacing \(G_{V\setminus C}\) by a killed Green kernel determined by \(G_V\). Such an Ising-specific lower comparison would be additional input.

## Review and remaining task

The component-factorization proof of (1), the mixed-domain switching identity (3), and the direction and constants of (6) received independent algebraic checks by two agents. A further source check identified the established forms of (1) and (11), and independently checked the mass and capacity exponents. The coordinating agent and another reviewer checked the complete written note, including the archived Appendix A source and the endpoint logarithm. The finite-box formulation preserves the order of limits and the original connection event.

The positive remaining object is the deletion deficit in (1). The thin-path bound shows what part of current geometry cannot suffice, while (14) and (17) establish stronger bulk mass and capacity estimates under the power law. They do not prove the missing lower response of the random complement; the full non-Gaussian conformal scaling-limit problem remains unresolved.
