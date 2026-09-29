# Local Ising response to vertex deletion

Written 2026-09-29. The free Ising correlation loss from deleting one vertex is comparable, with constants depending only on the coupling and maximum degree, to a sum of local pair covariances in the punctured graph. Both directions follow from a positive star expansion and a replica inequality proved below. This gives an Ising-specific description of the local response, but does not lower-bound that response by the covariance potential used in the [current boundary comparison](current-boundary-comparison.md).

The model and objective remain those of [the entry](../ENTRY.md) and [the full problem](../input/problem.md). The positive identities below hold on arbitrary finite free zero-field ferromagnetic pair-interaction graphs. The counterexamples concern that graph class; they do not refute a proposed estimate restricted to the critical infinite cubic lattice and its random current clusters.

## Covariance comparison

For a finite graph \(H\), write \(\sigma_A=\prod_{v\in A}\sigma_v\), interpreting repeated spin factors modulo two, and put

\[
C_H(xy;A)
=\operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_A),
\qquad x\ne y.
\]

If \(A\) has even cardinality, then

\[
\boxed{
0\le C_H(xy;A)
\le\sum_{\{v,w\}\subset A}C_H(xy;\{v,w\}).
}
\tag{1}
\]

The sum is over unordered pairs of distinct vertices. Overlaps between \(A\) and \(\{x,y\}\) are allowed. The lower bound is the second Griffiths inequality. The following proof supplies the upper bound without an assumption about the sign of a higher truncated correlation.

Take independent spin samples \(\sigma,\tau\), and set

\[
\eta_z=\frac{\sigma_z+\tau_z}{2},
\qquad
\xi_z=\frac{\sigma_z-\tau_z}{2},
\qquad
E=\{z:\sigma_z=\tau_z\},\quad O=H\setminus E.
\]

Conditional on the agreement set \(E\), the nonzero signs of \(\eta\) on \(E\) and \(\xi\) on \(O\) are independent free zero-field Ising systems, with every coupling doubled. Indeed, for an original edge coupling \(J_{ij}\ge0\),

\[
J_{ij}(\sigma_i\sigma_j+\tau_i\tau_j)
=2J_{ij}(\eta_i\eta_j+\xi_i\xi_j).
\]

The covariance identity

\[
C_H(xy;A)
=\frac12\mathbb E\left[
(\sigma_x\sigma_y-\tau_x\tau_y)
(\sigma_A-\tau_A)\right]
\tag{2}
\]

is evaluated by conditioning on \(E\). If \(x,y\) belong to the same sector, the first difference is zero. Suppose \(x\in E\) and \(y\in O\). Write \(A_E=A\cap E\) and \(A_O=A\cap O\). If \(\lvert A_O\rvert\) is even, the second difference is zero. Otherwise both \(\lvert A_E\rvert\) and \(\lvert A_O\rvert\) are odd, and the conditional contribution to (2) is exactly

\[
2\langle\eta_x\eta_{A_E}\rangle_{E,2J}
\langle\xi_y\xi_{A_O}\rangle_{O,2J}.
\tag{3}
\]

For any free zero-field Ising system, any odd set \(B\), and any vertex \(z\), the FK representation gives

\[
0\le\langle\sigma_z\sigma_B\rangle
\le\sum_{v\in B}\langle\sigma_z\sigma_v\rangle.
\tag{4}
\]

If \(z\notin B\), the event that every FK cluster contains an even number of marked vertices in \(\{z\}\cup B\) requires the cluster of \(z\) to contain some \(v\in B\). A union bound proves (4). If \(z\in B\), the right side includes the diagonal term \(\langle\sigma_z^2\rangle=1\), so (4) still holds.

Apply (4) separately in the two sectors. With \(G_{E,2J}\) and \(G_{O,2J}\) denoting their respective two-point functions, (3) is at most

\[
2\sum_{v\in A_E}\sum_{w\in A_O}
G_{E,2J}(x,v)G_{O,2J}(y,w).
\tag{5}
\]

For every pair \(v\in A_E,w\in A_O\), its summand is exactly the conditional contribution of that agreement set to \(C_H(xy;\{v,w\})\) in the replica identity (2). If \(A\) instead splits into two even sets, its conditional contribution is zero, whereas all conditional pair contributions are nonnegative. The case \(x\in O,y\in E\) is identical. Integrating this pointwise conditional comparison proves (1). The argument also proves that label overlaps cause no additional restriction.

## Positive star expansion

Let \(V\) be a finite graph with uniform coupling \(\beta>0\), let \(u\notin\{x,y\}\), put \(H=V\setminus\{u\}\), and write \(N=N_V(u)\) and \(k=|N|\). Set \(t=\tanh\beta\). Integrating the spin at \(u\) gives

\[
\begin{aligned}
W_u(\sigma_N)
&=2\cosh\left(\beta\sum_{v\in N}\sigma_v\right)\\
&=2(\cosh\beta)^k
\sum_{\substack{A\subset N\\|A|\text{ even}}}
t^{|A|}\sigma_A.
\end{aligned}
\tag{6}
\]

Every coefficient in this spin polynomial is nonnegative. No positivity of the coefficients of \(\log W_u\) is asserted or needed.

Define

\[
P_u=\sum_{\substack{A\subset N\\|A|\text{ even}}}
t^{|A|}\langle\sigma_A\rangle_H,
\qquad
Q_j(t)=\sum_{\substack{0\le\ell\le j\\\ell\text{ even}}}
\binom j\ell t^\ell
=\frac{(1+t)^j+(1-t)^j}{2}.
\]

The first Griffiths inequality and \(\lvert\sigma_A\rvert=1\) give

\[
1\le P_u\le Q_k(t).
\tag{7}
\]

Writing \(G_V(x,y)=\langle\sigma_x\sigma_y\rangle_V\), the exact response is

\[
\begin{aligned}
D_u(x,y)
&:=G_V(x,y)-G_H(x,y)\\
&=\frac{1}{P_u}
\sum_{\substack{A\subset N\\|A|\text{ even},\ |A|\ge2}}
t^{|A|}C_H(xy;A).
\end{aligned}
\tag{8}
\]

In particular, every summand in (8) is nonnegative.

Put

\[
\mathcal E_u^H(x,y)
=\sum_{\{v,w\}\subset N}C_H(xy;\{v,w\}).
\tag{9}
\]

Retaining the terms \(\lvert A\rvert=2\) proves the lower bound below. Applying (1) to every term and then summing over the subsets containing a fixed pair proves the upper bound. For \(k\ge2\),

\[
\boxed{
\frac{t^2}{P_u}\mathcal E_u^H(x,y)
\le D_u(x,y)
\le\frac{t^2Q_{k-2}(t)}{P_u}\mathcal E_u^H(x,y).
}
\tag{10}
\]

If \(k\le1\), both \(D_u\) and \(\mathcal E_u^H\) vanish. Consequently, on every graph of maximum degree at most six,

\[
\boxed{
a_\beta\mathcal E_u^H(x,y)
\le D_u(x,y)
\le b_\beta\mathcal E_u^H(x,y),
\qquad
a_\beta=\frac{t^2}{1+15t^2+15t^4+t^6},
\quad
b_\beta=t^2(1+6t^2+t^4).
}
\tag{11}
\]

Thus the response is controlled in both directions by local even pair observables in the punctured graph. On the cubic lattice, two distinct neighbors of \(u\) are not themselves nearest neighbors: the factors \(\sigma_v\sigma_w\) in (9) are local quadratic observables, rather than original nearest-neighbor bond terms. Equation (11) does not identify their scaling dimension or establish a critical energy exponent.

For nonuniform nonnegative couplings, (6) and (8) remain valid after replacing \(t^{|A|}\) by \(\prod_{v\in A}\tanh J_{uv}\). The uniform constants in (11) are stated only for the uniform-coupling case.

## Finite deletion and exhaustion

For a finite set \(D=\{u_1,\ldots,u_m\}\) disjoint from \(\{x,y\}\), put

\[
V_i=V\setminus\{u_1,\ldots,u_i\},\qquad V_0=V,
\]

and evaluate the \(i\)-th local pair sum in \(V_i\), over neighbors of \(u_i\) in \(V_{i-1}\). Summing (11) gives

\[
a_\beta\sum_{i=1}^m
\sum_{\{v,w\}\subset N_{V_{i-1}}(u_i)}
C_{V_i}(xy;\{v,w\})
\le G_V(x,y)-G_{V\setminus D}(x,y)
\le
b_\beta\sum_{i=1}^m
\sum_{\{v,w\}\subset N_{V_{i-1}}(u_i)}
C_{V_i}(xy;\{v,w\}).
\tag{12}
\]

The intermediate graphs and their pair covariances are part of this statement. They cannot be replaced by full-domain quantities by Griffiths monotonicity: that monotonicity applies to spin moments, and does not imply monotonicity of a covariance difference under graph deletion.

For any fixed finite deletion set and fixed marked sites in the infinite lattice, take free-box exhaustion in the finite identities and bounds. Each spin moment appearing in (8), (11), and (12) has its free infinite-volume limit, so the identities and bounds pass to that limit. This argument does not exchange an exhaustion limit with a growing deletion set or a random-set limit.

## Full-degree obstruction

The induced cubic-lattice graph

\[
V=\{0,\pm e_1,\pm e_2,\pm e_3,2e_1,3e_1\}
\]

is a tree. Set \(u=0\), \(x=2e_1\), and \(y=3e_1\). The deleted site has all six of its cubic-lattice neighbors in \(V\). At any fixed \(0<\beta<\infty\), tree factorization gives

\[
G_V(x,y)=t=G_{V\setminus\{u\}}(x,y),
\qquad
G_V(x,u)=t^2,\qquad G_V(y,u)=t^3.
\]

Hence

\[
D_u(x,y)=0,
\qquad G_V(x,u)G_V(y,u)=t^5>0.
\tag{13}
\]

Local degree six therefore does not rescue a graph-independent positive-factor Gaussian-product lower bound. More generally, a free zero-field component attached to the rest of a graph through one vertex contributes a partition factor independent of the spin at the attachment vertex, by spin-flip symmetry. Deletions inside that attached component, away from the attachment vertex, leave correlations in the rest of the graph unchanged. This observation does not assert that the full critical cubic lattice has such an attachment structure.

## Connected-complement obstruction

A second example avoids an articulation vertex. Let \(V=C_{5n}\) be a homogeneous cycle, with \(n\) a positive even integer. Choose the cyclic arc lengths

\[
x\longrightarrow y:n,\qquad
y\longrightarrow u:3n,\qquad
u\longrightarrow x:n.
\]

For example, take the induced boundary graph of the lattice rectangle \([0,n]\times[0,3n/2]\times\{0\}\), with

\[
x=(0,0,0),\quad y=(n,0,0),\quad u=(0,n,0).
\]

The original graph is biconnected, the complement of \(u\) is connected, and the marked graph distances are \(n,n,2n\). The displayed lattice realization has Euclidean distances \(n,n,\sqrt2n\). Cycle factorization yields

\[
G_V(x,y)=G_V(x,u)
=\frac{t^n+t^{4n}}{1+t^{5n}},
\qquad
G_V(y,u)=\frac{t^{2n}+t^{3n}}{1+t^{5n}},
\qquad
G_{V\setminus\{u\}}(x,y)=t^n.
\]

Therefore

\[
D_u(x,y)=\frac{t^{4n}(1-t^{2n})}{1+t^{5n}},
\]

and

\[
\boxed{
\frac{D_u(x,y)}{G_V(x,u)G_V(y,u)}
=\frac{t^n(1-t^{2n})(1+t^{5n})}
{(1+t^{3n})(1+t^n)}
\longrightarrow0.
}
\tag{14}
\]

The coupling is fixed while \(n\) grows. Thus even a connected deletion complement, absence of articulation vertices before deletion, and comparable marked-point separations do not supply a uniform graph-independent lower comparison with \(G_V(x,u)G_V(y,u)\). The example is a finite nearest-neighbor subgraph family and does not settle the response in the prescribed critical infinite-volume state.

## FK sprinkling lower bound

There is also a direct graphical lower bound on the deletion response. Let \(D\subset V\) avoid \(x,y\), put \(H=V\setminus D\), and write \(\phi_H^{\mathrm f}\) for the free FK measure with cluster weight two and edge parameter \(p=1-e^{-2\beta}\). Regard the vertices of \(D\) as isolated when sampling this measure. Independently open each removed edge in \(E(V)\setminus E(H)\) with probability \(t=\tanh\beta\), and denote the resulting product law by \(Q_D\).

The full FK measure \(\phi_V^{\mathrm f}\) stochastically dominates \(Q_D\). Indeed, the conditional open probability of an FK edge is \(p\) if its endpoints are connected without that edge, and otherwise it is

\[
\frac{p}{p+2(1-p)}=t.
\tag{15}
\]

For an old edge, the product law tests connectivity using only \(H\), whereas the full law can use every other edge. For a removed edge the product-law conditional probability is always \(t\). Thus the full conditional probability is at least the product-law conditional probability on every ordered pair of configurations. The finite-volume Holley comparison proves the asserted domination.

Let \(\eta\) be the old FK configuration and \(\omega\) the independent sprinkled edge set. The Ising–FK identity and the inclusion of old connections in new ones then give

\[
\boxed{
G_V(x,y)-G_H(x,y)
\ge Q_D[x\not\leftrightarrow y\text{ in }\eta,
\ x\leftrightarrow y\text{ in }\eta\cup\omega].
}
\tag{16}
\]

For a single hole \(D=\{u\}\), write \(K_x,K_y\) for the FK clusters of \(x,y\) in \(H\). On the event that these clusters are distinct and each meets \(N_V(u)\), choose one neighbor from each cluster. The two corresponding sprinkled edges open with probability \(t^2\), so

\[
D_u(x,y)\ge t^2\phi_H^{\mathrm f}
[K_x\ne K_y,\ N_V(u)\cap K_x\ne\varnothing,
\ N_V(u)\cap K_y\ne\varnothing].
\tag{17}
\]

If \(D\) is an independent vertex set, its stars use disjoint removed edge sets. Conditional on \(\eta\), let \(B_D(\eta)\) count the holes whose neighbor set meets both \(K_x\) and \(K_y\). Selecting one witness pair at each such hole gives independent bridge attempts, and therefore

\[
G_V(x,y)-G_H(x,y)
\ge\mathbb E_{\phi_H^{\mathrm f}}
\left[\mathbf 1_{\{K_x\ne K_y\}}
\bigl(1-(1-t^2)^{B_D(\eta)}\bigr)\right].
\tag{18}
\]

Connections using several holes can only increase the event in (16); equation (18) retains direct bridges through individual stars.

## Current-cluster consequence

In a finite nearest-neighbor graph in \(\mathbb Z^3\), use the notation of the [exact current deletion identity](current-boundary-comparison.md#exact-deletion-identity): sample the entire source component \(C\) under \(\mathbb P_V^{12,\varnothing}\), and let \(p_V\) be the original \(12,34\) current connection probability. Fix a finite bulk set \(B\) disjoint from the four sources, and take the parity subset

\[
S(C)=C\cap B\cap\{z\in\mathbb Z^3:z_1+z_2+z_3\text{ is even}\}.
\]

Since \(S(C)\subset C\), monotonicity of free correlations and (16) give

\[
\boxed{
p_V\ge\frac{1}{G_V(x_3,x_4)}
\mathbb E_V^{12,\varnothing}
Q_{S(C)}[x_3\not\leftrightarrow x_4\text{ in }\eta,
\ x_3\leftrightarrow x_4\text{ in }\eta\cup\omega].
}
\tag{19}
\]

Here, conditional on \(C\), the old configuration has exactly the free FK law on \(V\setminus S(C)\); it is not sampled from the full-domain FK measure. The set \(S(C)\) is independent in the cubic graph, so (18) applies conditionally as well. Its sequential deletion also retains every original neighbor of each deleted site, giving the local-pair lower bound in (12) with intact stars.

Equations (18) and (19) provide a positive Ising-specific bridge event. The established current-cluster mass and covariance-capacity estimates do not yet lower-bound this event in its punctured-domain FK law. A scale-independent lower bound on \(p_V\) would follow if its annealed probability were bounded below by a positive multiple of \(G_V(x_3,x_4)\). No such macroscopic bridge estimate is proved here, and no growing-domain or random-set limit has been interchanged with finite-volume exhaustion.

## Verification and remaining task

The replica proof, the treatment of overlapping labels, both constants in (11), and the telescoping formula received independent derivations from two reviewers. An independent finite-graph check also reproduced the cycle formula.

The FK product domination, subtraction of the old connection probability, and independent-star bridge estimate received independent checks. The coordinating agent reviewed the original local-response section and authorized the additional FK comparison; the complete written extension was then checked separately.

Exact rational enumeration at \(t=1/2\), using unnormalized spin weights \(\prod_{\{i,j\}\in E(H)}(2+\sigma_i\sigma_j)\), checked 46,500 instances of (1) across 100 randomly chosen six-vertex graphs, all distinct \(x,y\), and every even set of size two, four, or six. A further 50 random seven-vertex graphs checked the exact star identity and both bounds, including cases with marked vertices among the neighbors. The full-degree tree gave \(G_V(x,y)=G_{V\setminus\{u\}}(x,y)=1/2\) and \(G_V(x,u)G_V(y,u)=1/32\) exactly. A separate floating-point enumeration checked 11,520 covariance inequalities on 24 random six-vertex graphs; its largest numerical excess was \(4.33\times10^{-15}\). These finite checks supplement the proofs and are not used as proofs of the graph-uniform statements.

Equation (11) identifies the missing local observable precisely. The available two-point power law and current-cluster covariance capacity do not bound these punctured-domain local pair covariances from below. Establishing a sufficiently large cumulative response for the random current cluster remains separate work; no non-Gaussian or conformal scaling limit is concluded here.
