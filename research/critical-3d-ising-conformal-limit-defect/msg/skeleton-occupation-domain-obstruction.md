# Skeleton occupation has no uniform domain comparison

Research date: 2026-10-08. There is no universal finite constant comparing the unnormalized residue-skeleton occupation at a deterministic root in an induced subgraph with that occupation in the larger graph. The failure occurs on induced cubic graphs with a common coupling equal to any fixed \(\beta>0\), including \(\beta_c(\mathbb Z^3)\), and four fixed source leaves. The ratio grows exponentially with the number of vacuum theta blocks. This rules out a general domain-comparison route from filled-root estimates to skeleton-root estimates. It does not refute conditional neutral inclusion at a skeleton root or a terminal-core root.

## A vacuum connection decreases under restoration

Let a theta graph have three internally disjoint paths \(P_+,P_-,P_0\) between its endpoints. Each path has the same tangent product \(x\in(0,1)\). Choose an internal vertex \(v\) of \(P_+\) and an internal vertex \(w\) of \(P_-\). Write \(\nu_\theta^0\) for the vacuum nonzero-residue flow law with edge weight \(t_e^{h(r_e)}\), where
\[
h(0)=0,\qquad h(1)=h(3)=1,\qquad h(2)=2.
\]

Orient all three paths in the same endpoint direction. Zero divergence at internal vertices makes each path residue constant, and the three residues obey
\[
r_++r_-+r_0=0\pmod4.
\]
The vacuum partition function is
\[
\Psi_0(\theta)=(1+3x^2)^2.
\]
For example, the Ising parity polynomial is \(1+3x^2\), and the vacuum residue partition is its square.

The event \(v\leftrightarrow w\) occurs precisely when \(r_+\ne0\) and \(r_-\ne0\). Its complement consists of the zero flow and the two families \((k,0,-k)\), \((0,k,-k)\), \(k=1,2,3\). Its weight is \(1+4x^2+2x^4\). Therefore
\[
\boxed{
p_\theta(x):=\nu_\theta^0(v\leftrightarrow w)
=\frac{2x^2+7x^4}{(1+3x^2)^2}.
}
\tag{1}
\]

Now delete the internal vertices of \(P_0\), leaving the cycle formed by \(P_+\) and \(P_-\). Its residues are opposite and constant on the two paths. The active cycle has weight \(2x^2+x^4\), so
\[
\boxed{
p_\circ(x):=\nu_\circ^0(v\leftrightarrow w)
=\frac{2x^2+x^4}{(1+x^2)^2}.
}
\tag{2}
\]

Direct subtraction gives
\[
\boxed{
p_\circ(x)-p_\theta(x)
=\frac{2x^4(1+4x^2+x^4)}
{(1+x^2)^2(1+3x^2)^2}>0.
}
\tag{3}
\]

This is an actual increasing connection event of the occupied residue graph. It is not a complete-record event with zero-edge constraints. Restoring the third path strictly decreases its probability. It does not contradict GKS monotonicity of Ising spin correlations; the residue connection probability is a different observable.

## Induced cubic block

An explicit uniform-coupling template has endpoints \(a=(-2,0,0)\), \(b=(2,0,0)\), ports \(v=(0,2,0)\), \(w=(0,-2,0)\), and the three length-eight paths
\[
\begin{aligned}
P_+:\;&a,(-2,1,0),(-2,2,0),(-1,2,0),v,
(1,2,0),(2,2,0),(2,1,0),b,\\
P_-:\;&a,(-2,-1,0),(-2,-2,0),(-1,-2,0),w,
(1,-2,0),(2,-2,0),(2,-1,0),b,\\
P_0:\;&a,(-2,0,1),(-2,0,2),(-1,0,2),(0,0,2),
(1,0,2),(2,0,2),(2,0,1),b.
\end{aligned}
\tag{4}
\]

The induced nearest-neighbor graph on these 23 vertices has exactly the 24 indicated edges. The interiors of \(P_+\) and \(P_-\) have opposite nonzero \(y\)-coordinates. Their nearest possible distinct cross-path vertices have distance two. The interior of \(P_0\) has \(y=0\) and positive \(z\); its nearest distinct vertices on the other two path interiors likewise have distance at least two. Thus there are no extra edges. If every present coupling is \(\beta\), then
\[
t=\tanh\beta,\qquad x=t^8,
\tag{5}
\]
and (1)–(3) apply.

## A chain with fixed sources

Fix an integer \(m\ge1\), and let \(R(x,y,z)=(z,y,-x)\), a quarter turn about the \(y\)-axis. For \(i=0,\ldots,m-1\), use the unrotated template when \(i\) is even and its image under \(R\) when \(i\) is odd, then translate it by \((0,-4i,0)\). Denote the resulting ports by
\[
v_i=(0,2-4i,0),\qquad w_i=(0,-2-4i,0).
\]
Then \(w_i=v_{i+1}\) for consecutive blocks.

Their union is induced and the only intersection of consecutive blocks is their shared port. To check this, the two boundary rows in their common \(y\)-plane are perpendicular coordinate lines, one parallel to the \(x\)-axis and the other to the \(z\)-axis. They intersect only at the port. Non-port points on the different rows are at Manhattan distance at least two. A vertex one layer inside a block has transverse coordinate \(\pm2\); its distance from the other block's boundary row is at least three. Vertices farther inside opposite blocks have \(y\)-separation at least two. Nonconsecutive blocks have separated \(y\)-ranges and cannot be nearest neighbors.

Attach four unit-weight source leaves to the first port \(v_0=(0,2,0)\), at the four fixed sites
\[
x_1=(0,3,0),\quad x_2=(0,1,0),\quad
x_3=(0,2,1),\quad x_4=(0,2,-1).
\tag{6}
\]
Each leaf has only \(v_0\) as a neighbor in the resulting induced graph. In particular, the inward leaf \((0,1,0)\) is distance two from the template's lateral columns in that layer. The two \(z\)-leaves are separated from the \(P_0\) row by at least three; every pair of distinct source leaves is distance two. The source hub has degree six and every shared block port has degree four.

Call this graph \(G_m\). It has \(22m+5\) vertices and \(24m+4\) edges. Every present edge has coupling \(\beta\), and the four source sites and their unit weights in (6) do not depend on \(m\). The deterministic root is
\[
a_m=w_{m-1}=(0,2-4m,0).
\]
It is fixed for the comparison of \(G_m\) with its subgraph below; a uniform comparison over graphs and roots must apply to these choices.

Let \(D_m\) be the induced subgraph obtained by deleting the seven internal \(P_0\)-vertices from every block. None is a shared port or source site. Thus \(D_m\) is a chain of \(m\) length-sixteen cycles, with the same four source leaves. It has \(15m+5\) vertices and \(16m+4\) edges.

The point weights can, if desired, be realized at this fixed lattice spacing by four fixed nonnegative smooth functions, each equal to one at its source site and supported within a radius less than \(1/2\) of that site. No source weight changes with \(m\). This is a finite-graph comparison, not a change to the original scaling profiles in the critical-limit task.

## Source law and exponential ratio

For four fixed source weights, let
\[
Q_H=-\kappa_H(M_1,M_2,M_3,M_4),\qquad
\mathcal H_a^{\rm sk}(H)=Q_H\,\rho_H(a\in K_{\rm sk}),
\tag{7}
\]
where \(\rho_H\) is the exact charged residue mixture. In the present construction the tuple is fixed at (6).

A vacuum flow on two graphs joined at one articulation vertex factors into vacuum flows on the two pieces. Indeed, summing divergence over either piece away from the articulation forces its net divergence at that vertex to vanish. The same argument applies successively along the block chain.

Under the charged law, the four source-leaf residues are forced, and their net divergence at \(v_0\) is zero modulo four. Their tangent-weight product is \(t^4\). The entire chain is consequently an independent vacuum residue system, with its different theta blocks independent. Under the vacuum law, the leaf edges are bridges and have zero residue. Hence
\[
\mathcal A_{G_m}=t^4\Psi_0(G_m),\qquad
Q_{G_m}=Q_{D_m}=2t^4.
\tag{8}
\]

The source skeleton reaches \(a_m\) if and only if it crosses each block from its upper port to its lower port. No block can be bypassed, since consecutive blocks share only one vertex. Independence therefore gives
\[
\boxed{
\mathcal H_{a_m}^{\rm sk}(G_m)=2t^4p_\theta(t^8)^m,\qquad
\mathcal H_{a_m}^{\rm sk}(D_m)=2t^4p_\circ(t^8)^m.
}
\tag{9}
\]

Both quantities are positive. By (3),
\[
\boxed{
\frac{\mathcal H_{a_m}^{\rm sk}(D_m)}
{\mathcal H_{a_m}^{\rm sk}(G_m)}
=\left(\frac{p_\circ(t^8)}{p_\theta(t^8)}\right)^m
\longrightarrow\infty.
}
\tag{10}
\]

For any fixed \(\beta>0\) and any proposed finite comparison constant, choosing \(m\) sufficiently large violates that comparison. This includes uniform coupling \(\beta_c(\mathbb Z^3)\), on induced cubic graphs with unchanged four source sites.

## Distinction from filled occupation

The construction does not conflict with the fourfold domain estimate for the filled collision occupation in [filled-root-neutral-branch.md](filled-root-neutral-branch.md). The filled and residue connections are different even though their underlying source mixtures agree.

One can see the gap explicitly. Within a theta block of the constructed chain, whose ports bisect the two paths, the ordinary Ising port correlation is
\[
g_\theta(x)=\frac{2x(1+x)}{1+3x^2}.
\]
The two-vacuum-current port connection probability is \(g_\theta(x)^2\). The integer-flow version of articulation factorization gives the corresponding filled source-root probability \(g_\theta(x)^{2m}\). Thus
\[
\frac{\rho_{G_m}(a_m\in K_{\rm sk})}
{\rho_{G_m}(a_m\in K)}
=\left(\frac{2+7x^2}{4(1+x)^2}\right)^m
\longrightarrow0,\qquad x=t^8,
\tag{11}
\]
because \(4(1+x)^2-(2+7x^2)=2+8x-3x^2>0\) on \(0<x<1\). Both conditioning events have positive probability. There is no constant-factor replacement of filled occupation by skeleton occupation in this family.

## Scope

The obstruction in (10) concerns a comparison for arbitrary induced subgraphs and deterministic roots. It does not prove that the same ratios are unbounded when the deleted set is restricted to an admissible neutral-branch record at that root. In particular, it does not refute conditional neutral inclusion, occupation moments, or radius estimates given \(a\in K_{\rm sk}\).

All four marks are attached to \(v_0\). The terminal block core is always the four-leaf source star, so \(a_m\) never belongs to it. Therefore the construction also leaves open a domain comparison for terminal-core occupation and the corresponding core-conditioned branch estimates.

The new increasing-event fact is (3), and the new unbounded comparison is (10). They identify a strict limitation of the proposed skeleton domain-comparison route. They supply no counterexample specific to the full homogeneous infinite critical state or to the required continuum non-Gaussian limit. The argument is analytic; no numerical scan or repository navigation change is used.
