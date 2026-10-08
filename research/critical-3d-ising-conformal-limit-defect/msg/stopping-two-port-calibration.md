# Two-port stopping-reward calibration

Research date: 2026-10-08. A source-bearing cycle gives a strict sign obstruction for the immediate reward in the stepwise charge-stopping decomposition. At the same residual-charge state, two candidate first edges have identical endpoint charge labels and identical transition relative entropy and Fisher information. The long-arc query has negative expected immediate compensated reward, while the short-arc query has positive expected reward. The example has no neutral articulation appendage supporting the response window.

The construction uses an explicit induced cubic graph, uniform critical coupling on every present edge, and four fixed source sites throughout the graph family. It concerns a local sign rule, not the positivity of the full charged response or the possibility of a nonlocal charge-sensitive estimate. No scan, change to a canonical file, navigation edit, or commit is used.

## Fixed graph and source

Write \(t=t_c=\tanh\beta_c\in(0,1)\). For an integer \(L\ge2\), put

\[
u=(0,0,0),\qquad v=(2,0,0),\qquad n=2L+4.
\tag{1}
\]

The short arc \(\gamma_s\) runs from \(u\) through \((1,0,0)\) to \(v\), so has length two. The long arc \(\gamma_\ell\) runs from \(u\) up the column \((0,j,0)\), \(0\le j\le L\), across the two top edges through \((1,L,0)\) to \((2,L,0)\), and down the column \((2,j,0)\) to \(v\). Its length is \(2L+2=n-2\).

Attach two source leaves to each hub:

\[
x_1=(-1,0,0),\quad x_2=(0,0,-1),\quad
x_3=(3,0,0),\quad x_4=(2,0,-1).
\tag{2}
\]

Let \(G_L\) be the nearest-neighbor graph induced by the vertices of the two arcs and these four sites. For \(L\ge2\), its only edges are the cycle edges and the four source spokes. In particular, there is no chord between the two vertical columns or between the middle vertices of the top and bottom arcs. Every present edge has coupling \(\beta_c\).

Use four unit point weights at (2). These can be realized at lattice scale one by four fixed disjoint nonnegative smooth bumps, each supported in a sufficiently small neighborhood of its indicated lattice site and equal to one there. The sites and profiles do not change with \(L\). This is a calibration within the finite induced-graph setting, not a claim about the sign of a specified query in the full infinite critical lattice. The original four profiles in the general critical theorem are not replaced by this family.

Orient each spoke from its hub to its source, and orient both arcs from \(u\) to \(v\). The convention is

\[
\operatorname{div}r=-\sum_{i=1}^4\mathbf1_{x_i}\pmod4,
\qquad h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2.
\tag{3}
\]

Every spoke has residue one, since its source endpoint is a leaf with charge one.

## Common stopping prefix

Choose a deterministic vertex order that puts all four source leaves before every cycle vertex, and puts \(u\) before \(v\). The charge-stopping algorithm of [charge-stopping-core.md](../work/charge-stopping-core.md) therefore first queries all four source spokes. These residues are forced, so this prefix has probability one at every positive choice of the cycle couplings. Its exposed edges carry all four physical source charges at the leaves, and the remaining residual charge is

\[
q(u)=q(v)=2,\qquad q(z)=0\quad(z\ne u,v).
\tag{4}
\]

After this common prefix, compare two incident-edge orders at \(u\): one first queries the edge \(e_\ell=\{u,(0,1,0)\}\) of the long arc, and the other first queries \(e_s=\{u,(1,0,0)\}\) of the short arc. Both are legal next queries. In each case the query tail has residual charge two and the other endpoint has residual charge zero. Both edges have the same initial tangent \(t\).

The response window \(W\) is the entire cycle, with all four spokes excluded. Cool every cycle tangent by \(t_e(a)=te^{-a}\), keeping the source spokes and source coefficients fixed. The first query on either arc determines the full residue field on the cycle. This statement does not mean that the stopping algorithm has already finished: it can require further queries to cancel the exposed residual charges. Those later query outcomes are deterministic once the first outcome is known.

## Exact conditional law

Set

\[
X=t^{n-2},\qquad Y=t^2,\qquad z=XY=t^n,
\qquad b=\frac X Y=t^{n-4},\qquad p=\frac{b}{1+b}.
\tag{5}
\]

Interior divergence zero forces the residue to be constant on each oriented arc. If the long-arc residue is \(k\), the short-arc residue is \(2-k\pmod4\), by (4). The four possible configurations and their intrinsic cycle weights are

| Long residue \(k\) | Short residue \(2-k\) | Cycle weight | Conditional probability |
| --- | --- | --- | --- |
| \(0\) | \(2\) | \(Y^2\) | \((1-p)^2\) |
| \(1\) | \(1\) | \(XY\) | \(p(1-p)\) |
| \(2\) | \(0\) | \(X^2\) | \(p^2\) |
| \(3\) | \(3\) | \(XY\) | \(p(1-p)\) |

Thus the residual charged partition function and the vacuum partition function on the cycle are

\[
\Psi_q=(X+Y)^2,\qquad \Psi_0=(1+XY)^2.
\tag{6}
\]

In the vacuum field the two arc residues are negatives of each other, giving cycle weights \(1,z,z^2,z\). The four source spokes have vacuum residue zero and contribute no further vacuum factor. The original mixed fourth deficit of \(G_L\) is therefore

\[
D_L=2t^4\frac{(X+Y)^2}{(1+XY)^2}.
\tag{7}
\]

The long-query degree has the distribution \(\operatorname{Binomial}(2,p)\), because the two residues of degree one each have probability \(p(1-p)\). The short-query degree is its reflection, since

\[
h(2-k)=2-h(k).
\]

Consequently

\[
\mathbb E h(r_{e_\ell})=2p,
\qquad
\mathbb E h(r_{e_s})=2(1-p).
\tag{8}
\]

After cooling, the same table holds with

\[
b(a)=b e^{-(n-4)a},\qquad p(a)=\frac{b(a)}{1+b(a)}.
\tag{9}
\]

Every entry stays positive for finite \(a\), and the correspondence between the long and short outcomes is the fixed permutation \(k\mapsto2-k\).

## Opposite immediate reward

Let \(H\) be the unqueried graph after the common source prefix; its only nonisolated part is the cycle. For a candidate next edge \(e\), write the ordinary vacuum deletion cost for this fixed window as

\[
C_e=M_0(H;W)-M_0(H\setminus e;W).
\tag{10}
\]

Deleting either candidate edge turns the cycle into a tree. Every vacuum residue on a finite tree is zero, by summing divergence over an edge cut. Differentiating \(\Psi_0=(1+t^n)^2\) under whole-cycle cooling therefore gives the same cost for both queries:

\[
\boxed{
C_{e_\ell}=C_{e_s}=\frac{2n t^n}{1+t^n}=:C_n.
}
\tag{11}
\]

The immediate compensated reward in the stepwise decomposition is

\[
Y_e=h(r_e)-C_e,
\tag{12}
\]

because both candidate edges belong to \(W\). Combining (8) and (11) gives

\[
\boxed{
\mathbb E Y_{e_\ell}
=2\left[\frac{t^{n-4}}{1+t^{n-4}}-
\frac{n t^n}{1+t^n}\right],
\qquad
\mathbb E Y_{e_s}
=2\left[\frac1{1+t^{n-4}}-
\frac{n t^n}{1+t^n}\right].
}
\tag{13}
\]

The long-arc reward is strictly negative exactly when

\[
1<n t^4+(n-1)t^n.
\tag{14}
\]

For the fixed \(t=t_c\in(0,1)\), choose any sufficiently large even \(n=2L+4\) such that

\[
n t^4>1,\qquad n t^n<\frac12.
\tag{15}
\]

Such integers exist because the first left side tends to infinity and the second tends to zero. Then (14) holds, so \(\mathbb E Y_{e_\ell}<0\). Also \(t^{n-4}<1\), whence \(2/(1+t^{n-4})>1\), while (15) gives \(C_n<1\). Therefore \(\mathbb E Y_{e_s}>0\).

The full charged window degree is not small or negative. On the row indexed by \(k\) in the table,

\[
T_W(k)=(n-2)h(k)+2h(2-k)=4+(n-4)h(k).
\]

Its mean and its full excess over vacuum are

\[
m_q(H;W)=4+2(n-4)p,
\qquad
\delta_q(H;W)=4+2(n-4)p-C_n>3
\tag{16}
\]

under (15). In particular, the negative long-query reward is compatible with a strictly positive residual-state response: after that query, the deterministic completion carries the remaining charged transport.

## Identical transition information

Let \(P_{e,a}\) be the conditional law of the first queried residue at cooling parameter \(a\). Define its reverse relative entropy and its Fisher information at zero by

\[
\mathcal K_e(\tau)
=D_{\rm KL}(P_{e,0}\Vert P_{e,\tau}),
\qquad
\mathcal I_e
=\mathbb E_{P_{e,0}}
\left[\left(\left.\partial_a\log P_{e,a}(r_e)\right|_{a=0}\right)^2\right].
\tag{17}
\]

For the long query, the cooling log-likelihood depends on the residue only through \(h(k)\). Direct substitution of (9) into the four probabilities gives

\[
\log\frac{P_{e_\ell,\tau}(k)}{P_{e_\ell,0}(k)}
=-(n-4)\tau h(k)
-2\log\frac{1+b e^{-(n-4)\tau}}{1+b}.
\]

Taking the negative baseline expectation, and using \(\operatorname{Var}(h(k))=2p(1-p)\), yields

\[
\boxed{
\mathcal K_{e_\ell}(\tau)
=2\left[(n-4)\tau p+
\log\frac{1+b e^{-(n-4)\tau}}{1+b}\right],
\qquad
\mathcal I_{e_\ell}=2(n-4)^2p(1-p).
}
\tag{18}
\]

The short-query law is the pushforward by the same fixed bijection \(k\mapsto2-k\) at both parameters. Relative entropy and Fisher information are invariant under that bijection, so

\[
\boxed{
\mathcal K_{e_s}(\tau)=\mathcal K_{e_\ell}(\tau),
\qquad \mathcal I_{e_s}=\mathcal I_{e_\ell}.
}
\tag{19}
\]

After either first query, the unqueried graph is a forest with a uniquely prescribed residue field. All subsequent transition laws are point masses independent of the cooling parameter, conditional on their prefixes. They consequently have zero transition relative entropy and zero Fisher information, even when the algorithm makes further active queries before stopping. The first-query information in (18) is therefore the complete stopping-record information after the deterministic source prefix, for either incident-edge order.

The ordinary vacuum entropy lost on the first deletion is also order-independent:

\[
B_0(H;\tau)-B_0(H\setminus e;\tau)
=2\left[\frac{n\tau t^n}{1+t^n}
+\log\frac{1+t^n e^{-n\tau}}{1+t^n}\right].
\tag{20}
\]

Thus the opposite signs in (13) do not arise from different first-query entropy, Fisher information, or vacuum deletion cost. They arise from allocating different amounts of the same total charged transport to the first revealed edge.

## Deterministic transport comparison

For a companion calibration, remove the long arc and retain the two-edge short path with the same four source leaves and the same uniform coupling. This is another induced cubic graph on fixed source sites. Each source spoke has residue one, and each edge of the hub path has residue two. There is exactly one charged residue configuration, and every vacuum residue is zero.

Cooling the two-edge hub path therefore gives

\[
D(\tau)=2t^8e^{-4\tau},\qquad
\delta_0=4,\qquad
\mathcal M_W(F)=0.
\tag{21}
\]

Every stopping-query transition is deterministic and has zero relative entropy and zero Fisher information. Positive essential charge transport can therefore occur without any transition information. This observation concerns the fixed endpoint calibration; arbitrary smooth source sums can additionally carry information in their sampled endpoint tuple.

## Strict source-joining prefix

The same rectangle also separates the first source-joining prefix from complete charge stopping. Let \(\sigma_{\rm join}\) be the first time that all four physical marks lie in one exposed active component, and let \(N\) be the charge-stopping time. Continue to use the long-first incident-edge order at \(u\), but refine the fixed vertex order after the four source leaves to put

\[
u\prec b_0\prec\text{every other cycle vertex},
\qquad b_0=(1,0,0),\qquad a_0=(0,1,0).
\tag{22}
\]

The remaining vertices may use any fixed deterministic order. This preference between the displayed fixed sites is independent of \(L\). Consider the positive-probability table row \(k=1\), on which both arcs have residue one. After the four source spokes, the next three queries and their nonzero residual charges are

| Newly queried edge, with residue one | Nonzero residual charges after that query |
| --- | --- |
| \(u\to a_0\) | \(q(u)=3,\ q(a_0)=3,\ q(v)=2\) |
| \(u\to b_0\) | \(q(a_0)=3,\ q(b_0)=3,\ q(v)=2\) |
| \(b_0\to v\) | \(q(a_0)=3,\ q(v)=1\) |

These are legal successive queries. After the first row, \(u\) is still the first unbalanced vertex. After the second, \(u\) is balanced and \(b_0\) has priority over the other unbalanced vertices. At \(b_0\), its only unqueried incident edge is the second short-arc edge to \(v\).

The third row first joins the two source pairs through the complete short arc. At that moment,

\[
\boxed{
\sigma_{\rm join}=7<N=n+4,
\qquad
A_{\rm join}=\{x_1,x_2,x_3,x_4,u,v,b_0,a_0\},
\qquad |A_{\rm join}|=8.
}
\tag{23}
\]

The residual field is still nonzero: it is the dipole \(3\mathbf1_{a_0}+\mathbf1_v\). The unqueried graph has a path of \(n-3\) edges from \(a_0\) along the rest of the long arc to \(v\), with residue one forced on every edge. All of those edges must be queried before residual charge can vanish; an omitted path edge would separate a nonzero endpoint charge from its partner. Consequently

\[
\boxed{
A_{\rm stop}=V(\gamma_s\cup\gamma_\ell)\cup\{x_1,x_2,x_3,x_4\},
\qquad |A_{\rm stop}|=n+4,
\qquad A_{\rm join}\subsetneq A_{\rm stop}.
}
\tag{24}
\]

The join set has diameter four in the \(\ell^\infty\) metric, independently of \(L\), whereas the stop set has diameter \(\max\{4,L\}\). The complete charged record used here has probability \(p(1-p)>0\). No lower bound uniform in \(L\), typicality statement, or averaged source-scale gain is asserted.

The later path adds no physical source and closes the exposed cycle. It nevertheless carries the nonzero residual dipole left at the joining time. This proves that source joining can omit arbitrarily large subsequent source-free closure; it does not identify the joining remainder with ordinary vacuum or assert a positive sign for its individual immediate rewards. The joining prefix is also not substituted for the terminal block core.

## Averaged prefix calibration

The same fixed long-first query rule permits an exact average over all four rows. Let \(F_{\rm join}\) be the complete source-joining prefix, including queried zero residues, and let \(T_{{\rm join},W}\) be its exposed cycle degree. The values are

| Long-arc residue \(k\) | \(T_{{\rm join},W}\) | Unqueried charged window degree at joining |
| --- | --- | --- |
| \(0\) | \(4\) | \(0\) |
| \(1\) | \(3\) | \(n-3\) |
| \(2\) | \(2(n-2)\) | \(0\) |
| \(3\) | \(3\) | \(n-3\) |

For \(k=0\), the complete short arc has residue two, and source joining coincides with charge stopping. For \(k=2\), the complete long arc has residue two, and the same coincidence holds, independently of how the remaining unbalanced vertices are ordered. For either odd residue, the three cycle edges in the joining prefix all have degree one; the remaining \(n-3\) long-arc edges also have degree one. The charge calculation for \(k=3\) is the sign reversal of the calculation for \(k=1\).

Every row queries \(e_\ell\) before joining. Deleting just that first edge already destroys the only vacuum cycle, so the vacuum mean on \(G_L\setminus F_{\rm join}\) is zero. The four queried source spokes do not affect the vacuum mean. Consequently the joining deletion cost equals \(C_n\) on every row, and its expected endpoint certificate is exactly

\[
\boxed{
J_n:=\mathbb E\left[T_{{\rm join},W}-\mathcal M_W(F_{\rm join})\right]
=4-2p+2(n-3)p^2-C_n>2
}
\tag{25}
\]

under (15). Indeed, averaging the table gives
\(4(1-p)^2+6p(1-p)+2(n-2)p^2=4-2p+2(n-3)p^2\). Also \(p<1/2\) and \(C_n<1\), proving the strict lower bound.

At joining, the remaining graph is a forest, so its vacuum window mean is zero. Its charged completion is unique. The residual-state response is therefore exactly the last column of the table. Averaging yields

\[
\boxed{
\mathbb E\,\delta_{q_{\rm join}}
\bigl(G_L\setminus F_{\rm join};W\bigr)
=2(n-3)p(1-p)>0.
}
\tag{26}
\]

Subtracting (25) from the full response (16) verifies the prefix decomposition without any inequality:

\[
\boxed{
\delta_q(H;W)
=J_n+2(n-3)p(1-p).
}
\tag{27}
\]

Thus the source-joining certificate is positive in this explicit finite example, while the omitted residual response is also strictly positive. At the same time, \(\mathcal M_W(F_{\rm join})=\mathcal M_W(F_{\rm stop})=C_n\) on every row. A smaller joining set does not automatically lower the exact vacuum deletion cost. These are finite induced-graph identities; they assert neither typicality nor a macroscopic critical bound.

## Precise obstruction

Equations (13)–(19) refute a universal assertion that querying an edge incident to a nonzero residual charge has nonnegative expected immediate reward \(\mathbf1_{\{e\in W\}}h(r_e)-C_e\). They also show that the endpoint residual labels \((2,0)\), the local tangent, the scalar vacuum deletion cost, and the first-query relative entropy and Fisher information together do not determine the sign of that reward: all those data agree for the two candidate queries, while their signs differ.

The negative example is not a query into a deterministic neutral articulation appendage. Removing either hub leaves the cycle vertices attached through the other hub, and the cycle connects both charged hubs. The response window is the full source-bearing two-port block. Consequently the sign failure extends the neutral-plaquette example behind [neutral articulation cancellation](../work/stopping-core-cost.md#neutral-articulation-cancellation).

No contradiction with positive clock response is implied: the quantity in (12) subtracts a whole-window graph-deletion cost, not the same-edge vacuum mean. The full response (16) stays positive. The example does not refute a sign rule using the full conditional residue law or a suitable nonlocal residual-state potential, a summed compensation identity, an averaged critical bound for a specified full-lattice rule, or any source-sensitive estimate that retains the deterministic future transport.
