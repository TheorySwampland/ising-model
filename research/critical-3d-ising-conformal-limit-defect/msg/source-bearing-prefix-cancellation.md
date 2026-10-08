# Source-bearing prefix cancellation in a fixed window

Research date: 2026-10-08. A homogeneous induced cubic family has four fixed source sites, one fixed four-edge response window, and a legal first-source-joining policy for which

\[
\delta_W>0,\qquad \delta_W\longrightarrow0,
\qquad \mathbb E\mathcal B_W\longrightarrow b_*>0,
\qquad -\frac{\mathbb E S_{\rm join}}{\mathbb E\mathcal B_W}\longrightarrow1.
\tag{1}
\]

Here \(\mathcal B_W\) is exactly the residual-star packing in [stopping-residual-charge-bonus.md](stopping-residual-charge-bonus.md), and \(S_{\rm join}\) is the signed exposed-degree minus vacuum-deletion cost from the [query-response theorem](../work/stopping-query-response.md). For every finite member, the window belongs to a source-bearing block with two attachment ports. There is no neutral articulation separating that window from the source transport.

Thus no uniform positive fraction of the bonus survives the signed cost for every legal joining policy, even within this fixed-source, fixed-window, uniform-critical family. This is not an obstruction to optimizing the policy, and it is not a counterexample for the prescribed full infinite critical lattice. No script, scan, source retuning, navigation edit, or commit is used.

## Fixed induced graph

Put \(t=\tanh\beta_c\in(0,1)\), and retain the four sites of [the two-port calibration](stopping-two-port-calibration.md):

\[
x_1=(-1,0,0),\quad x_2=(0,0,-1),\quad
x_3=(3,0,0),\quad x_4=(2,0,-1).
\tag{2}
\]

The first two attach to \(u=(0,0,0)\), and the last two to \(v=(2,0,0)\). Include the fixed baseline path \(u-b-v\), where \(b=(1,0,0)\), and the fixed plaquette

\[
u-a-c-d-u,
\qquad a=(0,1,0),\quad c=(0,1,1),\quad d=(0,0,1).
\tag{3}
\]

The response window \(W\) consists of these four plaquette edges, independently of the graph parameter below.

For an integer \(L\ge2\), add the long path from \(a\) up the column \((0,j,0)\), \(1\le j\le L\), across through \((1,L,0)\) to \((2,L,0)\), and down the column \((2,j,0)\) to \(v\). Its length and tangent product are

\[
M=2L+1,\qquad z=t^M.
\tag{4}
\]

Let \(G_L\) be the nearest-neighbor graph induced by all listed vertices. For \(L\ge2\), its only edges are the four source spokes, the two baseline edges, the four plaquette edges, and the long path. In particular, the lifted plaquette vertices \(c,d\) have no additional neighbor on the baseline or long path, and the two long-path columns do not have cross edges away from the top. Every present edge has coupling \(\beta_c\).

After removing the four source leaves, the graph is a theta graph between \(u\) and \(a\): its three internally disjoint paths are the direct edge \(ua\), the three-edge plaquette arc, and the baseline followed by the long path in reverse. This core is two-vertex-connected and contains both source hubs \(u,v\). Therefore the plaquette lies in the same source-bearing block as the transport between the two source pairs. At every finite \(L\), it is not a neutral appendage attached at a single vertex.

The four unit point weights can be realized at lattice scale one by the same four fixed nonnegative disjoint smooth bumps used in the earlier calibration. Neither their sites nor their profiles, normalization, or scale depend on \(L\). The general theorem's original arbitrary profiles on the full critical lattice are not replaced by this finite calibration.

## Exact finite response

Orient the spokes from their hubs to their sources, the baseline from \(u\) to \(v\), the long path from \(a\) to \(v\), and the plaquette cyclically as \(u\to a\to c\to d\to u\). Keep the convention \(\operatorname{div}r=-p\pmod4\). Every source spoke has forced residue one.

Let \(j\) be the long-path residue and \(k\) the residue on \(ua\). Divergence fixes the other path residues:

\[
\ell=k-j\pmod4\quad\text{on }a\to c\to d\to u,
\qquad r=2-j\pmod4\quad\text{on }u\to b\to v.
\tag{5}
\]

All sixteen pairs \((j,k)\in(\mathbb Z/4\mathbb Z)^2\) are admissible and have positive intrinsic weight. Put

\[
b_0=t^2,\qquad A=1+t^4,\qquad B=t+t^3,
\qquad g=\frac BA.
\tag{6}
\]

After removing the common source-spoke factor \(t^4\), the weight of a pair is

\[
w_{j,k}=b_0^{h(2-j)}z^{h(j)}
t^{h(k)+3h(k-j)}.
\tag{7}
\]

The four sums over the plaquette residue are

\[
\sum_k t^{h(k)+3h(k-j)}
=\begin{cases}
A^2,&j=0,\\
AB,&j=1,3,\\
B^2,&j=2.
\end{cases}
\]

It follows directly that the residual charged and full vacuum normalizers are

\[
\boxed{\Psi_q=(b_0A+zB)^2,
\qquad \Psi_0=(A+b_0zB)^2.}
\tag{8}
\]

In the vacuum calculation the baseline residue is \(-j\), so its weight is \(b_0^{h(j)}\). The source spokes have vacuum residue zero. Restoring their charged factor, the original mixed fourth deficit is

\[
\boxed{D_L=2t^4\left(\frac{b_0+gz}{1+b_0gz}\right)^2.}
\tag{9}
\]

Cool only the fixed plaquette tangents to \(t_s=te^{-s}\). The baseline product \(b_0\), the long-path product \(z\), and the source-spoke tangents remain fixed. With

\[
g(s)=\frac{t_s+t_s^3}{1+t_s^4},
\qquad
G:=-g'(0)
=\frac{t(1-t^2)(1+4t^2+t^4)}{(1+t^4)^2}>0,
\tag{10}
\]

differentiating (9) gives the exact endpoint response

\[
\boxed{
\delta_W:=-\left.\partial_s\log D_L(s)\right|_{s=0}
=\frac{2zG(1-b_0^2)}{(b_0+gz)(1+b_0gz)}>0.
}
\tag{11}
\]

In particular, \(\delta_W=O(z)\to0\) at the fixed critical coupling. This positivity holds for every finite \(L\); the limit is not obtained by setting an edge of a finite graph to zero.

For later use define the mean single-edge degree in the vacuum plaquette by

\[
\mu=\frac{2t^4}{1+t^4}>0.
\]

Since the vacuum normalizer under window cooling is
\((1+t_s^4)^2[1+b_0zg(s)]^2\), its total window degree is

\[
\boxed{
M_W(G_L)=4\mu+\frac{2b_0zG}{1+b_0gz}.
}
\tag{12}
\]

## A fixed legal joining policy

Use a deterministic vertex order with the following priority classes:

* The four source leaves, in any fixed order.
* All internal vertices of the long path, in any fixed order.
* The six fixed core vertices in the order \(a,b,u,v,c,d\).

This is the restriction of a single ordering convention: after the four distinguished sources, all vertices outside the fixed core precede the listed core vertices. At \(u\), put \(ua\) before \(ub\) before \(ud\); at \(a\), put \(ac\) before the long-path edge; at \(v\), put \(vb\) before the long-path edge. The source spokes have already been queried whenever these preferences matter. All other incident-edge orders may be arbitrary and fixed.

The algorithm is the usual charge-stopping rule: select the first vertex with nonzero residual charge and query its first unqueried incident edge. Let \(\sigma\) be the first time all four sources belong to one exposed active component. This is an adapted prefix and satisfies \(\sigma\le N\), where \(N\) is complete charge stopping.

The four source spokes are queried first and leave \(q(u)=q(v)=2\). The next query is always \(ua\), with outcome \(k\). If \(k\ne0\), the new charge at \(a\) has priority, so \(ac\) is queried next, with outcome \(\ell=k-j\). If \(j\ne0\), \(a\) remains unbalanced and its next query enters the long path. The priority of all internal path vertices then propagates that nonzero residue to \(v\) before any other core vertex is processed. The exposed path \(u-a\) followed by the long path first joins the source hubs.

If \(k\ne0\) and \(j=0\), the query of \(ac\) balances \(a\). The baseline is then exposed, from \(u\) for odd \(k\) and from \(v\) for \(k=2\), and the hubs join through it. If \(k=0\), the next query is \(ub\). A nonzero baseline residue completes the joining path through \(b\). The remaining exceptional row \((j,k)=(2,0)\) has zero baseline and direct-plaquette residues; the fixed orders expose the other three plaquette edges and the long path, joining the hubs along that active route.

These cases also show that by the joining time the residual graph is a forest. For \(k\ne0\), the first two core deletions \(ua,ac\) destroy both cycles. For \(k=0\), the first two core deletions \(ua,ub\) do so. All later deletions preserve acyclicity. Consequently every residual vacuum edge mean vanishes, including on the unqueried part of \(W\), and

\[
S_\sigma=T_{\sigma,W}-M_W(G_L).
\tag{13}
\]

## Exact residual bonus

Use the actual star-packing definition from [the residual-bonus theorem](stopping-residual-charge-bonus.md#packing-the-remaining-star). A vertex is eligible only when its residual charge is nonzero and its entire remaining incident star lies in \(W\). Its weight is

\[
\max\left\{h(q(v))\operatorname{sech}^4\!\left(\sum_{e\ni v}J_e\right),
h(q(v))-\sum_{e\ni v}\mathbb E_0^Hh(r_e)\right\}.
\]

Here the residual graph is a forest, so the vacuum sum is zero and this weight is exactly \(h(q(v))\). The complete joining-policy table below gives \((T_{\sigma,W},\mathcal B_W)\) for all sixteen residue pairs:

| Long residue \(j\) | \(k=0\) | \(k=1\) | \(k=2\) | \(k=3\) |
| --- | --- | --- | --- | --- |
| \(0\) | \((0,0)\) | \((2,2)\) | \((4,4)\) | \((2,2)\) |
| \(1\) | \((0,1)\) | \((1,0)\) | \((3,1)\) | \((3,2)\) |
| \(2\) | \((6,0)\) | \((2,1)\) | \((2,0)\) | \((2,1)\) |
| \(3\) | \((0,1)\) | \((3,2)\) | \((3,1)\) | \((1,0)\) |

For the dominant row \(j=0\), a nonzero \(k\) leaves residual charges \(k\) at \(u\) and \(-k\) at \(c\). Their two remaining stars are the disjoint edges \(ud\) and \(cd\), both in \(W\). Thus \(\mathcal B_W=2h(k)=T_{\sigma,W}\). For \(k=0\), joining is already charge stopping and both values vanish.

For \(j\ne0,k\ne0\), the first joining route is \(u-a\) plus the long path. The only eligible nonzero residual charge is \(-\ell\) at \(c\), if \(\ell\ne0\); the stars at \(u,v\) still contain baseline edges outside \(W\). Thus the table entry is \((h(k)+h(\ell),h(\ell))\). For \(k=0,j=1,3\), the baseline joins first, leaving only \(u\) eligible, with charge \(-j\), giving \((0,h(j))\). The exceptional row \((2,0)\) ends with zero residual charge and all three nonzero plaquette edges exposed, giving \((6,0)\). This proves the table using the exact packing, not a count that ignores cavity means or edges outside the window.

## Cancellation with fixed positive coupling

From (7)–(8), the probability of the row \(j=0\) is

\[
P_0=\left(\frac{b_0A}{b_0A+zB}\right)^2\longrightarrow1,
\qquad 1-P_0=O(z).
\tag{14}
\]

Conditional on this row, \(k\) has exactly the vacuum plaquette law

\[
\mathbb P(k\mid j=0)=\frac{t^{4h(k)}}{(1+t^4)^2},
\qquad \mathbb E[h(k)\mid j=0]=\mu.
\tag{15}
\]

The table and (12)–(13) give the exact conditional expectations

\[
\begin{aligned}
\mathbb E[T_{\sigma,W}\mid j=0]&=2\mu,\\
\mathbb E[\mathcal B_W\mid j=0]&=2\mu,\\
\mathbb E[S_\sigma\mid j=0]
&=-2\mu-\frac{2b_0zG}{1+b_0gz}.
\end{aligned}
\tag{16}
\]

The four-edge window gives uniform bounds \(0\le T_{\sigma,W}\le8\), \(|S_\sigma|\le8\), and \(0\le\mathcal B_W\le8\). Therefore the rare rows in (14) contribute only \(O(z)\), irrespective of the number of long-path queries. Equations (14)–(16) yield

\[
\boxed{
\mathbb E\mathcal B_W\longrightarrow2\mu
=\frac{4t^4}{1+t^4}>0,
\qquad
\mathbb E S_\sigma\longrightarrow-2\mu,
\qquad
-\frac{\mathbb E S_\sigma}{\mathbb E\mathcal B_W}\longrightarrow1.
}
\tag{17}
\]

Together with (11), this also gives

\[
\boxed{
\frac{\delta_W}{\mathbb E\mathcal B_W}\longrightarrow0,
\qquad
\frac{\mathbb E[S_\sigma+\mathcal B_W]}{\mathbb E\mathcal B_W}\longrightarrow0.
}
\tag{18}
\]

For an additional exact check, summing the sixteen table entries against (7) shows that the missing charged window degree is

\[
\Delta_L
=\frac{2b_0z(2t^3+t^5+2t^7)+2z^2t^4}
{(b_0A+zB)^2}\ge0.
\]

Indeed, it is zero on \(j=0\); for \(j\ne0,k\ne0\) the missing degree is \(h(k-j)\); for \(k=0,j=1,3\) it is two; and for \((j,k)=(2,0)\) it is zero. Since the residual vacuum mean is zero, the exact prefix decomposition becomes

\[
\boxed{\mathbb E[S_\sigma+\mathcal B_W]=\delta_W-\Delta_L.}
\tag{19}
\]

No sign of the right side is needed for (17)–(18). This formula also verifies directly that the proposed bonus does not overcount the full response.

## Precise limitation

For every \(\theta<1\), (17) eventually violates
\(-\mathbb E S_\sigma\le\theta\mathbb E\mathcal B_W\).
For every \(c>0\), (18) eventually violates
\(\delta_W\ge c\mathbb E\mathcal B_W\).
Thus neither a uniformly discounted signed cost nor a positive response proportional to the residual bonus follows merely from the presence of a source-bearing block and nonzero residual charge. The signed compensation must remain in the same-law average.

This conclusion concerns the displayed legal first-joining policy. Other orders can avoid its preliminary plaquette excursion on the dominant \(j=0\) sector: for example, prioritizing the baseline at both hubs after the four spokes joins the sources without exposing a plaquette edge on that sector. More generally, the physical source leaves permit orders that defer a final source connection until complete charge stopping. No claim is made about the optimum over all policies.

Every member has a finite homogeneous critical induced graph, the same four physical source sites and smooth point profiles, and the same four-edge window. The small parameter is the tangent product along an increasingly long path of unchanged positive couplings. The finite source response is strictly positive throughout. These observations distinguish the example from exact neutral-articulation cancellation, while making no assertion that this finite-graph behavior occurs with controlled probability under the prescribed full-lattice critical law.
