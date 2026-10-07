# Subdivision preserves the signed energy product bound

Research date: 2026-10-08. This note proves a closure property for the coefficient-one comparison with the full positive reference. Together with the separately checked [K4 proof and certificate](k4-energy-certificate.md), it proves the comparison on every subdivision of \(K_4\), with arbitrary finite inhomogeneous signed couplings. No numerical check is used here.

## Closure statement

For a finite loopless graph \(G\), let \(\mathcal P(G)\) mean the following property: for every finite real edge-coupling field \(\kappa\), every nonnegative \(J\ge|\kappa|\), and every pair of edges \(e=xy\), \(f=uv\) with four distinct endpoints,

\[
\left|\operatorname{Cov}_{G,\kappa}
(\sigma_x\sigma_y,\sigma_u\sigma_v)\right|
\le G_{G,J}(x,u)G_{G,J}(y,v)
+G_{G,J}(x,v)G_{G,J}(y,u).
\tag{1}
\]

Every law in this note has free boundary and zero external field. The quantifier over all coupling assignments is essential: subdividing edges induces new effective couplings on the original graph.

**Theorem.** If \(\mathcal P(G)\) holds, it also holds on every subdivision \(\widetilde G\) of \(G\). Each original edge \(c=pq\) may be replaced by a finite simple path \(P_c\) from \(p\) to \(q\); the path interiors are mutually disjoint and have no additional edges. A path of length one is allowed.

## Core law and conditional energy

Give \(\widetilde G\) arbitrary finite signed couplings \(\widetilde\kappa\), and a comparison field \(\widetilde J\ge|\widetilde\kappa|\). Put

\[
t_e=\tanh\widetilde\kappa_e,
\qquad
q_c=\prod_{e\in P_c}t_e,
\qquad
k_c=\operatorname{atanh}(q_c),
\qquad
j_c=\operatorname{atanh}\left(
\prod_{e\in P_c}\tanh\widetilde J_e\right).
\tag{2}
\]

All these quantities are finite, and \(|k_c|\le j_c\). Summing the internal spins of a path at fixed endpoint spins gives

\[
Z_{P_c}(\sigma_p,\sigma_q)
=2^{|P_c|-1}\prod_{e\in P_c}\cosh\widetilde\kappa_e
\,(1+q_c\sigma_p\sigma_q).
\tag{3}
\]

Thus the marginal law on the original vertices is exactly the signed Ising law on \(G\) with couplings \(k\). In the positive reference the marginal core law has couplings \(j\). Conditional on all core spins, distinct path interiors are independent.

Orient \(P_c\) from \(p\) to \(q\), and let an observed edge \(e=xy\) occur in that orientation. Define \(\ell_e\) and \(r_e\) to be the products of \(t\)'s on the portions strictly before and after \(e\). Empty products equal one, so \(q_c=t_e\ell_er_e\). Differentiating (3) gives

\[
\mathbb E[\sigma_x\sigma_y\mid\sigma_{V(G)}]
=a_e+b_e\sigma_p\sigma_q,
\tag{4}
\]

where

\[
a_e=\frac{t_e[1-(\ell_er_e)^2]}{1-q_c^2},
\qquad
b_e=\frac{\ell_er_e(1-t_e^2)}{1-q_c^2}.
\tag{5}
\]

The denominator is strictly positive. In particular,

\[
|b_e|\le|\ell_er_e|,
\tag{6}
\]

because \(1-t_e^2\le1-t_e^2(\ell_er_e)^2\). Formulas (4)–(6) already include zero couplings; they never divide by \(t_e\). For a length-one path, they reduce to \(a_e=0\), \(b_e=1\), as required.

## Repeated core endpoint

The edge product bound needs no additional hypothesis when the two core edges share an endpoint. For \(c=pq\) and \(d=pr\),

\[
\operatorname{Cov}_k(\sigma_p\sigma_q,\sigma_p\sigma_r)
=G_k(q,r)-G_k(p,q)G_k(p,r).
\]

The [signed raw-moment comparison](../work/fk-domination.md) and \(j\ge|k|\) therefore imply

\[
\begin{aligned}
\left|\operatorname{Cov}_k(\sigma_p\sigma_q,\sigma_p\sigma_r)\right|
&\le G_j(q,r)+G_j(p,q)G_j(p,r)\\
&=G_j(p,p)G_j(q,r)+G_j(p,r)G_j(q,p).
\end{aligned}
\tag{7}
\]

This is precisely the repeated-index version of (1). It also covers \(q=r\): the covariance is then a variance bounded by one, while the displayed right side is \(1+G_j(p,q)^2\). Relabeling handles the other shared-endpoint conventions. Consequently \(\mathcal P(G)\), together with (7), gives the core inequality for every edge pair that can arise below.

## Probe on distinct replacement paths

Suppose \(e=xy\) lies on \(P_c\), oriented from \(p\) to \(q\), while \(f=uv\) lies on \(P_d\), oriented from \(r\) to \(s\), with \(c\ne d\). Conditional independence and (4) give the exact identity

\[
\operatorname{Cov}_{\widetilde G,\widetilde\kappa}
(\sigma_x\sigma_y,\sigma_u\sigma_v)
=b_eb_f\operatorname{Cov}_{G,k}
(\sigma_p\sigma_q,\sigma_r\sigma_s).
\tag{8}
\]

This remains true when the core edges share an endpoint. Applying the core inequality, using (7) when needed, and then (6), bounds the absolute value in (8) by

\[
|\ell_er_e\ell_fr_f|
\left[G_{G,j}(p,r)G_{G,j}(q,s)
+G_{G,j}(p,s)G_{G,j}(q,r)\right].
\tag{9}
\]

It remains to compare (9) with the actual propagators of the full positive subdivided graph. Ferromagnetic GKS II gives, for any three vertices,

\[
G_+(a,c)\ge G_+(a,b)G_+(b,c),
\tag{10}
\]

by applying it to \(\sigma_a\sigma_b\) and \(\sigma_b\sigma_c\). Repeated use of (10), followed by the positive path comparison, gives

\[
\begin{aligned}
G_{\widetilde G,\widetilde J}(x,u)
&\ge G_{\widetilde G,\widetilde J}(x,p)
G_{\widetilde G,\widetilde J}(p,r)
G_{\widetilde G,\widetilde J}(r,u)\\
&\ge |\ell_e\ell_f|G_{G,j}(p,r).
\end{aligned}
\tag{11}
\]

Here the core propagator identity follows from (3), and the two end factors dominate the products of \(\tanh\widetilde J\) on the corresponding path pieces, hence the absolute signed products. The same proof gives

\[
\begin{aligned}
G_{\widetilde G,\widetilde J}(y,v)&\ge|r_er_f|G_{G,j}(q,s),\\
G_{\widetilde G,\widetilde J}(x,v)&\ge|\ell_er_f|G_{G,j}(p,s),\\
G_{\widetilde G,\widetilde J}(y,u)&\ge|r_e\ell_f|G_{G,j}(q,r).
\end{aligned}
\tag{12}
\]

All factors are nonnegative. Multiplying the first pairing and the second pairing proves that the full right side of (1) dominates (9). This proves (1) for probes on distinct replacement paths.

## Probe on one replacement path

If both observed edges belong to \(P_c\), the conditional covariance inside that path is generally nonzero, so (8) is not used.

Delete the edges and internal vertices of \(P_c\), retaining its two distinct endpoints \(p,q\), and call the remaining graph \(H\). Its partial partition weights at fixed \(\sigma_p,\sigma_q\) depend only on their product, by global spin reversal. Thus integrating out the rest is exactly equivalent, for observables on \(P_c\), to adding a single effective closing edge with coupling

\[
K_{\rm rest}=\operatorname{atanh}G_{H,\widetilde\kappa}(p,q).
\tag{13}
\]

The corresponding closing coupling in the full positive reference is

\[
J_{\rm rest}=\operatorname{atanh}G_{H,\widetilde J}(p,q)
\ge |K_{\rm rest}|,
\tag{14}
\]

by raw two-point domination. Finite couplings make the partial weights strictly positive, so the correlations in (13)–(14) have absolute value strictly below one. If the two hubs are disconnected in \(H\), the respective effective coupling is zero.

The reduced signed model is one weighted cycle, and its positive comparison cycle has path magnitudes \(\widetilde J\) and closing coupling \(J_{\rm rest}\). The [weighted-cycle inequality](covariance-product-check.md) therefore proves (1); equivalently, apply the cycle inequality at the absolute reduced couplings and then increase the comparison couplings using ferromagnetic monotonicity. Integrating \(H\) in the full positive graph gives exactly that positive cycle, so its propagators between probe endpoints are the required full-reference propagators. This completes the theorem.

## Consequence and scope

The [K4 theorem](k4-energy-certificate.md) supplies \(\mathcal P(K_4)\) for the full continuous domain of finite real couplings. The closure theorem therefore supplies \(\mathcal P\) for every subdivision of \(K_4\), with arbitrary path lengths and arbitrary signed magnitudes on the subdividing edges. This is an explicit dependency on that separate theorem, which now has both an analytic proof and an independent polynomial certificate; the certificate was not rerun.

The earlier [block argument](energy-product-analytic-review.md) also permits articulation gluing and arbitrary tree attachments. Thus (1) holds whenever each block is either \(K_4\)-minor-free or a subdivision of \(K_4\). The same reasoning applies to subdivisions and block gluing of any additional graph family for which \(\mathcal P\) is independently proved.

Subdivision and articulation gluing do not authorize adding arbitrary extra edges between path interiors. Such additions destroy the conditional path factorization used in (3)–(8). No general signed-graph theorem or uniform three-dimensional critical-lattice product theorem is claimed.

## Review

The proof was derived independently from the parent agent's proposed closure. The repeated-core-endpoint case, the GKS reference chain (11), the constant terms in the conditional regression, the same-path reduction to a two-terminal effective coupling, and zero couplings were checked symbolically. No finite enumeration or numerical sampling was performed.
