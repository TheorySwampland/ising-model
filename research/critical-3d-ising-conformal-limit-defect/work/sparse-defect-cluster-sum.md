# Implicit sum over colored clusters with sparse defects

Research date: 2026-10-08. The exact boundary-normalized cluster law pays the sum over an explicit class larger than induced paths: all finite connected ambient induced supports whose branch-plus-cycle defect is at most \(1/4096\) of their tree size. Locations of branches, cycles, and backward steps are unrestricted. The resulting exponential bound sums every cluster shape in this class, including all its internal FK configurations and compatible exploration histories.

At criticality, its finite-cluster sector has source-conditioned mass \(O(R^2\theta^{\rho R})\), actual signed four-profile contribution \(O(R^4\theta^{\rho R})\), and relative contribution \(O(R^6\theta^{\rho R})\), with \(\theta=99/100\). The original four independent source weights and both pair normalizers are retained. No claim about an infinite sparse-defect geometry class, vanishing outer-boundary escape for this class, or a positive macroscopic fourth-deficit lower bound is made.

## Cluster class and statement

Let \(\Lambda\) be a finite induced cubic-lattice graph with free boundary, zero field, and uniform coupling \(\beta\in(0,\infty)\). Use the original two-replica joint-color law, and let \(C_x^+\) be the full plus FK cluster at \(x\), with \(C_x^+=\varnothing\) when \(x\) is in the minus allocation.

For a nonempty finite connected vertex set \(S\), every degree and edge count below refers to the **ambient induced graph** on \(S\). Write

\[
n=|S|-1,\qquad
c(S)=|E(S)|-n,\qquad
b(S)=|\{v\in S:\deg_S(v)\ge3\}|.
\tag{1}
\]

Thus \(c\) is the number of edges in excess of a spanning tree. Set

\[
\gamma=\frac1{4096},\qquad
\mathscr A_{\gamma,n}(x)=
\{S\ni x:\ |S|=n+1,\ S\text{ connected},\
b(S)+c(S)\le\gamma n\}.
\tag{2}
\]

Let \(S^{+1}=\{v:\operatorname{dist}_1(v,S)\le1\}\). Requiring \(S^{+1}\subset\Lambda\) ensures that every ambient boundary edge of \(S\) is present.

**Finite-cluster sum theorem.** There is an explicit constant \(C_\gamma\le2^{15}\) and a number \(\lambda_\gamma<99/100\), both independent of \(\beta,\Lambda,x,n\), such that, for every \(n\ge1\),

\[
\boxed{
\sum_{\substack{S\in\mathscr A_{\gamma,n}(x)\\S^{+1}\subset\Lambda}}
\mathbb P_\Lambda(C_x^+=S)
\le C_\gamma\lambda_\gamma^n
\le2^{15}(99/100)^n.
}
\tag{3}
\]

The same statement holds for finite-cluster probabilities in any local limit of these free-box joint-color laws. Consequently the summed probability of this finite-cluster class with \(n\ge L\ge1\) is at most
\[
F_\gamma(L):=\frac{2^{15}}{1-\theta}\theta^L,\qquad
\theta=\frac{99}{100}.
\]
The theorem concerns the full cluster vertex set. A larger cluster merely containing a sparse-defect connected subset does not satisfy its hypothesis.

## Exact boundary weight and spanning tree

Use the [companion cluster identity and boundary comparison](colored-cluster-domain-control.md), equations (1)–(7). If \(\psi(S)\) is the probability that every vertex of the isolated graph on \(S\) belongs to one plus cluster, that comparison is

\[
\mathbb P_\Lambda(C_x^+=S)
\le\psi(S)\prod_{e\in\partial_E S}\operatorname{sech}^2\beta.
\tag{4}
\]

It retains the original Ising partition functions: the exact probability is \(\psi(S)(Z_SZ_{\Lambda\setminus S}/Z_\Lambda)^2\Xi\), with \(0<\Xi\le1\), while GKS expansion across the physical cut gives \(Z_\Lambda/(Z_SZ_{\Lambda\setminus S})\ge\prod_{\partial_E S}\cosh\beta\). No conditional FKG property after a source tilt is used.

Put \(t=\tanh\beta\), and let \(\tau(S)\) be the number of spanning trees of the induced graph. For a fixed spanning tree \(T\), requiring all its \(n\) edges to be plus-open forces plus allocation at every vertex of \(S\) and forces both replicas there to equal one common sign. Its unnormalized spin/FK weight is therefore \(2e^{2\beta(n+c)}(1-e^{-4\beta})^n\). The high-temperature expansion gives
\[
Z_S\ge2^{n+1}\cosh^{n+c}\beta,
\]
since its even-subgraph sum contains the empty graph and has nonnegative terms. Every connected FK configuration contains a spanning tree, so a union bound gives

\[
\boxed{
\psi(S)\le\frac12\,t^n(1+t)^{2c}\tau(S),
\qquad
\tau(S)\le\binom{n+c}{c}.
}
\tag{5}
\]

Here the identities
\[
\frac{e^{2\beta}(1-e^{-4\beta})}{4\cosh^2\beta}=t,
\qquad
\frac{e^{2\beta}}{\cosh^2\beta}=(1+t)^2
\]
give the stated coefficients. The spanning-tree events may overlap; only their upper union bound is used.

The full ambient boundary has \(6(n+1)-2(n+c)=4n+6-2c\) edges. Thus, with \(w(t)=t(1-t^2)^4\), (4)–(5) become

\[
\boxed{
\mathbb P_\Lambda(C_x^+=S)
\le\frac12(1-t^2)^6\,w(t)^n(1-t)^{-2c}\tau(S).
}
\tag{6}
\]

This is an estimate for each exact cluster domain, after all its internal configurations and histories have already been summed.

## Canonical tree and path segment

Fix a deterministic ordering of lattice neighbors. From each \(S\), choose one spanning tree by a fixed deterministic rule. Mark its root \(x\), every vertex whose induced degree is not two, and both endpoints of each of the \(c\) removed edges.

Let \(\ell\) be the number of induced degree-one vertices and put
\[
d_{\rm br}=\sum_{\deg_S(v)\ge3}(\deg_S(v)-2)\le4b.
\]
For \(n\ge1\), connectedness rules out degree-zero vertices. The degree identity gives

\[
\ell=d_{\rm br}-2c+2,\qquad
|\mathcal M|\le1+b+\ell+2c
=b+d_{\rm br}+3\le5b+3.
\tag{7}
\]

Here \(\mathcal M\) is the set of marked vertices. Outside \(\mathcal M\), both induced incident edges remain in the chosen tree, so the tree degree is exactly two. Contract its maximal paths between marked vertices. The result is a tree rooted at \(x\), with \(k=|\mathcal M|-1\le5b+2\) edges, each representing a path segment of positive length. The segment lengths sum to \(n\). Order children by the fixed lattice-neighbor rule, making this a rooted plane tree.

Every internal vertex of a segment has induced degree two. For a segment of length at least four, a three-step plaquette arc is impossible: the edge joining the arc's first and last vertices would give a third induced neighbor to at least one internal vertex. The only possible exception is a segment of length exactly three whose **two marked endpoints** have an additional edge. This endpoint chord need not create an internal degree-three vertex, so it is retained in the count.

Let \(\mu=\sqrt{21}\). Starting at a fixed vertex, a segment of length \(\ell'\ge4\) has at most six choices for its first step. For each subsequent pair of steps, there are at most \(25\) nonbacktracking continuations, of which four close a three-edge plaquette arc and are forbidden. A possible final single step has at most five choices. Therefore the number of embeddings of a segment, with its far endpoint unspecified, is at most

\[
6\,21^{\lfloor(\ell'-1)/2\rfloor}
5^{(\ell'-1)\bmod2}\le2\mu^{\ell'}.
\tag{8}
\]

The same upper bound holds for lengths one and two. At length three, including the endpoint-chord exception gives at most \(6\cdot25=150<2\mu^3\), so the uniform \(2\mu^{\ell'}\) bound holds for every positive segment length. Ignoring collisions with other segments only enlarges this count.

There are at most \(4^k\) rooted plane-tree shapes with \(k\) edges, and \(\binom{n-1}{k-1}\) ordered positive length compositions. The embedded tree determines its complete vertex set \(S\). Because \(S\) is ambient induced, every deleted cycle edge is then recovered from those vertices and needs no additional encoding. The canonical choice therefore gives an injective encoding of the supports into the counted data. With \(b\le\gamma n\),

\[
|\mathscr A_{\gamma,n}(x)|
\le\mu^n
\sum_{\substack{1\le k\le n\\k\le5\gamma n+2}}
8^k\binom{n-1}{k-1}.
\tag{9}
\]

The root is itself marked, even if it has degree two. Its possible positions along a long path are already represented by this rooted skeleton; no further factor \(n+1\) is required.

For \(0<z<1\), every retained \(k\) has \(z^k\ge z^{5\gamma n+2}\). Summing the full binomial series and taking \(z=\gamma\) gives

\[
\begin{aligned}
\sum_{k\le5\gamma n+2}8^k\binom{n-1}{k-1}
&\le
\gamma^{-5\gamma n-2}\,8\gamma(1+8\gamma)^{n-1}\\
&=
\frac{8}{\gamma(1+8\gamma)}
\left[(1+8\gamma)\gamma^{-5\gamma}\right]^n.
\end{aligned}
\tag{10}
\]

The sum on the left still has \(1\le k\le n\), as in (9). The displayed estimate also covers \(5\gamma n+2\ge n\).

## Uniform scalar gap

The spanning-tree factor has the bound

\[
\tau(S)\le\binom{n+c}{c}
\le\gamma^{-c}(1-\gamma)^{-n-1}
\le\frac1{1-\gamma}
\left[(1-\gamma)^{-1}\gamma^{-\gamma}\right]^n.
\tag{11}
\]

This follows from \(\sum_{j\ge0}\binom{n+j}{j}\gamma^j=(1-\gamma)^{-n-1}\) and \(c\le\gamma n\).

The maximum of \(w(t)\) on \(0<t<1\) is \(\alpha=4096/19683\), attained at \(t=1/3\). Since \(n-c/2\ge0\),

\[
\begin{aligned}
w(t)^n(1-t)^{-2c}
&=w(t)^{n-c/2}\,[\sqrt t(1+t)^2]^c\\
&\le\alpha^n(4/\sqrt\alpha)^c
\le\left[\alpha(4/\sqrt\alpha)^\gamma\right]^n.
\end{aligned}
\tag{12}
\]

Combining (6), (9)–(12), and \((1-t^2)^6\le1\), proves (3) with

\[
C_\gamma=\frac{4}{\gamma(1+8\gamma)(1-\gamma)}
\le\frac8\gamma=2^{15},
\]
\[
\boxed{
\lambda_\gamma
=\sqrt{21}\,\alpha
\frac{1+8\gamma}{1-\gamma}
\gamma^{-6\gamma}(4/\sqrt\alpha)^\gamma.
}
\tag{13}
\]

The gap can be checked without numerical critical input or decimal approximation. First, \(\sqrt{21}\alpha<24/25\); squaring and clearing denominators gives the exact inequality
\[
220200960000<223154201664.
\]
Also \(\alpha>1/5\), so \(4/\sqrt\alpha<9<e^3\). Using \(\log2<1\) and \(\gamma=2^{-12}\),

\[
\begin{aligned}
\log\!\left[
\frac{1+8\gamma}{1-\gamma}
\gamma^{-6\gamma}(4/\sqrt\alpha)^\gamma
\right]
&<8\gamma+2\gamma+72\gamma+3\gamma\\
&=85/4096
<1/33\le\log(33/32).
\end{aligned}
\tag{14}
\]

The last inequality uses \(\log(1+u)\ge u/(1+u)\) at \(u=1/32\). Therefore
\[
\lambda_\gamma<(24/25)(33/32)=99/100.
\]
This proves the stated explicit defect fraction uniformly at every positive finite \(\beta\).

## Original four-profile sector

Keep nonzero nonnegative finitely supported weights \(w_i\), set \(W_i=\sum_xw_i(x)\), \(M_i=\sum_xw_i(x)\sigma_x\), and retain

\[
q_{ij,\Lambda}=
\frac{\mathbb E_\Lambda(M_iM_j)}{2W_iW_j},
\qquad
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i}.
\tag{15}
\]

Assume \(q_{12,\Lambda}q_{34,\Lambda}>0\). Draw the four marks independently with this prior and condition on the original first-pair event \(A_{x_1x_2}^+=1\), whose normalizer is \(q_{12,\Lambda}\). Suppose the first-pair source separation in the \(\ell^1\) metric is at least \(L\ge1\).

Let \(\mathcal A_{\gamma,\Lambda}\) denote the source-conditioned sector in which the full first plus cluster is some \(S\) in (2), contains both first marks, and satisfies \(S^{+1}\subset\Lambda\). Such an \(S\) has \(n\ge L\). The exact prior tuple weights sum to one, so (3) gives

\[
\mathbb P_\Lambda^{12,+}(\mathcal A_{\gamma,\Lambda})
\le\frac{F_\gamma(L)}{q_{12,\Lambda}}.
\tag{16}
\]

For each fixed tuple and \(S\), put \(y_{\mathbf x,S,\Lambda} =\mathbb E_\Lambda(A_{x_3x_4}^-\mid C_{x_1}^+=S)\). The cluster event certifies the original first-pair event, so its conditional law is unchanged by that additional conditioning. Define \(D_{\gamma,\Lambda}\) by restricting the exact cluster decomposition of the normalized fourth deficit to these sets:

\[
D_{\gamma,\Lambda}=
\sum_{\mathbf x}
\sum_{\substack{S\in\mathscr A_\gamma(x_1),\ x_2\in S\\S^{+1}\subset\Lambda}}
\frac{\pi_{\mathbf x}\mathbb P_\Lambda(C_{x_1}^+=S)}
{q_{12,\Lambda}}
\left(1-\frac{y_{\mathbf x,S,\Lambda}}{q_{34,\Lambda}}\right).
\tag{17}
\]

Here \(\mathscr A_\gamma(x)=\bigcup_{n\ge1}\mathscr A_{\gamma,n}(x)\). This is the same original four-source identity as [the cluster-domain note, equation (18)](colored-cluster-domain-control.md). The summands may have either sign. Since \(0\le y\le1\) and \(0<q_{34,\Lambda}\le1\),

\[
|D_{\gamma,\Lambda}|
\le\frac{F_\gamma(L)}{q_{12,\Lambda}q_{34,\Lambda}}.
\]

Write
\[
\bar c_\Lambda=
\frac{-\kappa_\Lambda(M_1,M_2,M_3,M_4)}
{2\prod_iW_i},\qquad
\delta_\Lambda=\frac{\bar c_\Lambda}
{4q_{12,\Lambda}q_{34,\Lambda}}.
\]
Whenever \(\bar c_\Lambda>0\), the exact cancellation gives

\[
\boxed{
\frac{|D_{\gamma,\Lambda}|}{\delta_\Lambda}
\le\frac{4F_\gamma(L)}{\bar c_\Lambda}.
}
\tag{18}
\]

There is no enumeration budget for individual cluster shapes or histories in (16)–(18): their entire sparse-defect family has been summed.

## Critical scale and finite-cluster limit

Now take unchanged coupling \(\beta_c\), keep the original source scale \(R\), assume that the **union of all four supports** has maximum-norm diameter at most \(C_0R\), and that the first pair is separated by at least \(\rho R\) in the \(\ell^1\) metric, for fixed \(\rho>0\). Take \(L=\lceil\rho R\rceil\). At each fixed \(R\), the accepted critical two-point lower bound and source-star inequality give
\[
q_{12,\Lambda},q_{34,\Lambda}\ge cR^{-2},
\qquad
\bar c_\Lambda\ge cR^{-6}
\]
throughout a sufficiently large free-box tail. Their original four-profile normalization and exhaustion argument are recorded in [the transcript budget, equations (16)–(18)](admissible-transcript-budget.md). No field multiplier or source weight is changed here.

Consequently

\[
\boxed{
\begin{aligned}
\limsup_{\Lambda\uparrow\mathbb Z^3}
\mathbb P_\Lambda^{12,+}(\mathcal A_{\gamma,\Lambda})
&\le CR^2\theta^{\rho R},\\
\limsup_{\Lambda\uparrow\mathbb Z^3}|D_{\gamma,\Lambda}|
&\le CR^4\theta^{\rho R},\\
\limsup_{\Lambda\uparrow\mathbb Z^3}
\frac{|D_{\gamma,\Lambda}|}{\delta_\Lambda}
&\le CR^6\theta^{\rho R}.
\end{aligned}
}
\tag{19}
\]

The scale is taken large only after this fixed-source exhaustion. The absence of an extra factor \(R\) comes from the rooted skeleton count (9)–(10), which already includes all possible root positions.

For precision, these sectors also have well-defined limits as sums of fixed finite-cluster weights. For any fixed \(S\), the event \(E_S=\{C_{x_1}^+=S\}\) is local: it requires connected plus FK edges inside \(S\) and closed plus boundary edges. The joint colors can be constructed from the two replicas and independent Edwards–Sokal edge coins. Thus \(\mathbb P_\Lambda(E_S)\) has the corresponding local critical limit.

The partner numerator also has a local representation,
\[
\mathbb E_\Lambda[\mathbf1_{E_S}A_{zw}^-]
=
\mathbb E_\Lambda[\mathbf1_{E_S}\varphi_z^-\varphi_w^-],
\qquad
\varphi_v^-=(\sigma_v-\widetilde\sigma_v)/2.
\]
Conditional minus-cluster sign symmetry proves this identity, since \(E_S\) reads only allocation and plus FK data. The right side is a local spin/coin expectation, so its limit needs no convergence theorem for an arbitrary nonlocal minus connection event. At fixed \(n\), only finitely many connected sets containing the root exist; the geometric bound (3) controls the tails. It therefore justifies summing the fixed-\(S\) limits in (16)–(17).

The normalized weights are defined as limits of the original finite-volume quantities \(\pi_{\mathbf x}\mathbb P_\Lambda(E_S)/q_{12,\Lambda}\). They form a subprobability sector. No identification of the limiting source normalizer with the probability of an infinite-volume FK connection event is required.

## Scope and contribution

The class includes sparse cycles and branches of arbitrary lengths and locations, with arbitrary backward steps. It excludes defect density above \(\gamma\) and does not include a larger cluster merely because one of its subgraphs has sparse defects. Ambient induced degrees and cycles, rather than the degrees of a selected open spanning tree, are essential.

The finite-box sector requires the entire ambient boundary of each counted domain to be present. No estimate here removes the possible mass of boundary-touching sparse-defect clusters. The uncounted sector may contain other finite clusters and outer-volume escape or infinite-cluster mass. No infinite sparse-defect geometry class is defined or excluded, and no claim that this residual mass vanishes is made.

The exact cluster identity and boundary-normalized comparison are the companion result of the [cluster-domain note](colored-cluster-domain-control.md). The present authored extension is the implicit sparse-defect animal sum, its explicit \(\gamma\), and the corresponding original-source sector bounds. The lead coordinator suggested extending the all-path aggregation to a positive sparse-defect fraction; the author and coordinating contributor derived the proof and explicit constants. The coordinating contributor independently checked the marked-skeleton cancellation, spanning-tree weight, uniform scalar gap, exact source-normalizer cancellation, and finite-cluster limit formulation. These are contributor checks. The completed [fresh nonparticipant review](../msg/sparse-defect-cluster-sum-review.md) accepts equations (1)–(19) within the stated finite-cluster scope after the source-normalizer positivity condition and defect-density scope were made explicit. The completed [canonical correspondence and pointer audit](../msg/sparse-defect-cluster-sum-review.md#canonical-correspondence-and-pointer-audit) also accepts the transfer and its scope pointers. The [original message manuscript](../msg/sparse-defect-cluster-sum.md) records the source proof; this canonical copy preserves its complete argument.

## Later critical scope

The limitations above describe what the sparse-counting proof itself establishes. The separately accepted [colored-cluster nonpercolation and source-law convergence](colored-cluster-nonpercolation.md), equations (1)–(21a), proves nonpercolation at the unchanged critical coupling and total-variation convergence of the actual source-conditioned root-cluster law. That companion result removes the possible infinite-cluster and outer-boundary residual in the critical source law and applies the sparse-defect bounds to the whole actual first plus cluster. It first exhausts the free volume at each fixed source scale and only then takes the scale large; no convergence rate uniform in growing source scale is asserted. The finite-box theorem (3) retains its full-boundary hypothesis, and the later scope upgrade is not a consequence of sparse counting alone. Neither result supplies a positive macroscopic fourth-deficit lower bound.

For this partner-independent full-cluster sector, the later [rung-compensation refinement](cluster-rung-compensation.md) uses the same partition envelope to prove \(|D_{\gamma,c}|\le F_\gamma(L)/q_{12,c}\), improving the absolute critical bound to \(CR^2\theta^{\rho R}\). Its relative bound is \(4q_{34,c}F_\gamma(L)/\bar c_c\); this becomes \(CR^5\theta^{\rho R}\) when the original second source pair also has \(\ell^1\) separation at least \(\rho_{34}R>0\). The four profiles, both normalizers, and fixed-source-first order of limits are unchanged. The stronger comparison does not establish a positive macroscopic deficit or assume convergence of an unrestricted infinite counterfactual cluster sum.
