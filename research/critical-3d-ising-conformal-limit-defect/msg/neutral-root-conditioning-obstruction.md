# Neutral branch conditioning at an occupied root

Research date: 2026-10-08. The unnormalized root-occupation mass \(H_a^{\rm sk}(G)=Q_G\rho_G(a\in K_{\rm sk})\) need not increase under domain enlargement. This failure occurs on an induced cubic graph with every present edge at the same coupling \(\beta_c\). Adding two long paths makes the deleted set an admissible neutral branch attached at \(a\), while preserving the failure. The same conclusion holds for \(H_a^{\rm core}(G)=Q_G\rho_G(a\in C_{\rm term})\), where \(C_{\rm term}\) is the terminal block core. Consequently, the complete-record comparison in [neutral-branch-domination.md](neutral-branch-domination.md) cannot in general be multiplied by either charged root-occupation probability. The four source locations and weights remain fixed throughout the construction. Below, \(H_a\) without a superscript denotes \(H_a^{\rm sk}\).

The example refutes the comparison with coefficient one. It does not rule out every constant-factor estimate, a theorem using further homogeneous-lattice geometry, or a different way to control all attachments of an adaptive terminal core.

Here the terminal block core is the union of all simple occupied paths joining pairs of the four marked vertices. Equivalently, it retains the blocks and bridges on the terminal-spanning part of the block-cut tree; a source-free pendant block is removed except for its attachment vertex.

## Fixed source and square

Put

\[
x=(0,0,0),\quad y=(1,1,0),\quad
a=(1,0,0),\quad b=(0,1,0),
\]
\[
s_1=(0,0,1),\quad s_2=(2,1,0),\quad
s_3=(1,2,0),\quad s_4=(1,1,1).
\tag{1}
\]

Let \(G_0\) be the induced nearest-neighbor graph on these eight vertices. Its edges are the square \(xaybx\), one source leaf \(xs_1\), and three source leaves \(ys_2,ys_3,ys_4\). Give each present edge the same finite positive coupling \(\beta\), and write

\[
t=\tanh\beta\in(0,1),\qquad w=t^2,\qquad c=t^4.
\tag{2}
\]

The construction will use \(\beta=\beta_c(\mathbb Z^3)\), but every computation is valid for any \(\beta>0\). The four source weights are unit point weights at the four listed leaves. They can also be realized by four fixed nonnegative smooth profiles: choose disjoint smooth bumps supported in sup-norm balls of radius less than \(1/3\) about the \(s_i\), with value one at their centers, and use the lattice scale \(R=1\). Those same profiles and the normalization remain fixed as the graph below changes with \(L\). This is a finite-graph test of the proposed domination, not an assertion about the growing-\(R\) homogeneous critical model.

Use the charged residue convention of [four-charge-flow.md](../work/four-charge-flow.md), with residue weight \(t^{h(r)}\), where \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). The four source-leaf residues are forced and contribute the common factor \(c\). After their removal, the hub charges are opposite residues \(+1,-1\): there is one original source on the \(x\) side and three on the \(y\) side.

Orient both two-edge square paths from \(x\) to \(y\). In the convention \(\operatorname{div}r=-p\), the hub \(x\) requires total outgoing core residue three. Let \(r\) be the constant residue on the path through \(a\); the path through \(b\) then has residue \(3-r\) modulo four. Each path has tangent weight \(w^{h(r)}\). The four possibilities are

| \(r\) on the \(a\)-path | Residue on the \(b\)-path | Charged weight without \(c\) | \(a\in K_{\rm sk}\) |
| --- | --- | --- | --- |
| \(0\) | \(3\) | \(w\) | No |
| \(1\) | \(2\) | \(w^3\) | Yes |
| \(2\) | \(1\) | \(w^3\) | Yes |
| \(3\) | \(0\) | \(w\) | Yes |

The vacuum square normalizer is \(1+2w^2+w^4=(1+w^2)^2\). Thus

\[
Q_{G_0}=\frac{4cw}{1+w^2},\qquad
H_a(G_0)
=2c\frac{w+2w^3}{(1+w^2)^2}.
\tag{3}
\]

Deleting \(b\) leaves the single source-bearing path \(xay\). Its residue is forced, the vacuum residue flow on the remaining tree is zero, and \(a\) belongs to its source skeleton with probability one. Hence

\[
H_a(G_0\setminus\{b\})
=Q_{G_0\setminus\{b\}}=2cw,
\]
\[
\boxed{
H_a(G_0\setminus\{b\})-H_a(G_0)
=\frac{2cw^5}{(1+w^2)^2}
=\frac{2t^{14}}{(1+t^4)^2}>0.
}
\tag{4}
\]

In this square, whenever \(a\) is occupied it belongs to the terminal block core: either it lies on the only occupied path between the two source-bearing hubs, or the occupied square is one block containing both hubs. Thus the same calculation already disproves monotonicity for the unnormalized event that \(a\) belongs to that core. However, the singleton \(\{b\}\) is not an admissible neutral branch attached at \(a\). The following extension addresses that extra requirement.

## Two induced cubic paths

Fix an integer \(L\ge3\). Add a horizontal path \(P_H\) whose vertex set is

\[
\begin{aligned}
P_H={}&\{(1,j,0):-L\le j\le0\}
\cup\{(i,-L,0):-L\le i\le1\}\\
&\cup\{(-L,j,0):-L\le j\le1\}
\cup\{(i,1,0):-L\le i\le0\}.
\end{aligned}
\tag{5}
\]

It runs from \(a\) successively through \((1,-L,0)\), \((-L,-L,0)\), and \((-L,1,0)\) to \(b\), and has length \(4L+2\). Add a second path \(P_D\) with vertex set

\[
P_D=
\{(1,0,k):-L\le k\le0\}
\cup\{(1,1,-L)\}
\cup\{(0,1,k):-L\le k\le0\}.
\tag{6}
\]

It descends from \(a\) to \((1,0,-L)\), crosses through \((1,1,-L)\) to \((0,1,-L)\), and ascends to \(b\). Its length is \(2L+2\).

Let \(G_L\) be the induced cubic graph on \(V(G_0)\cup P_H\cup P_D\), again with coupling \(\beta\) on every present edge. Its edges are exactly those of \(G_0\) and the two added paths. To check that there are no extra induced edges:

* The four separated sides of \(P_H\) have no nonconsecutive nearest-neighbor pair for \(L\ge3\); its only vertices neighboring the old graph from outside are its first and last newly added vertices, adjacent to \(a,b\), respectively.
* The two vertical columns of \(P_D\) have planar distance two. Its bottom vertex \((1,1,-L)\) neighbors only their bottom endpoints. Its non-endpoint vertices lie strictly below the old square and the four fixed leaves.
* \(P_H\) lies in \(z=0\), whereas the interior of \(P_D\) has \(z<0\). The closest non-endpoint pairs near \(a,b\) have lattice distance two; all other such pairs have larger distance.
* The leaves \(s_1,s_4\) lie at height one, and \(s_2,s_3\) lie beyond the positive sides of \(y\). None acquires a new neighbor on either added path.

The paths meet only at \(a,b\), whose degrees become four. All other added vertices have degree two. Thus this is a family of actual finite induced cubic graphs with uniform positive coupling, not an abstract graph with a tunable extra edge.

## An admissible neutral record

Set

\[
B_L=(P_H\cup P_D)\setminus\{a\}.
\tag{7}
\]

This set contains \(b\) and no source vertex. Orient both added paths from \(a\) to \(b\). Give every edge of \(P_H\) residue one, every edge of \(P_D\) residue three, and the two edges \(bx,by\) residue zero. Call the resulting complete branch record \(\mathscr E_L\).

Each path interior has zero divergence. At \(b\), the incoming residues sum to \(1+3=0\pmod4\), and their net contribution at \(a\) is zero as well. The occupied graph on \(B_L\) is connected through \(b\). By the geometry above, its only nonzero crossing edges go to \(a\), and the two other possible crossing edges \(bx,by\) have been fixed to zero. It is therefore a genuine complete neutral branch record at \(a\), with positive intrinsic weight

\[
\mathfrak b_L=t^{(4L+2)+(2L+2)}=t^{6L+4}.
\tag{8}
\]

The induced remainder \(D_L=G_L\setminus B_L\) is exactly the tree consisting of the path \(xay\) and the four original leaves. In particular,

\[
Q_{D_L}=H_a(D_L)=2cw,
\tag{9}
\]

and \(a\) belongs to its terminal block core with probability one. Every charged configuration completing \(\mathscr E_L\) therefore places that neutral branch inside its charged source component.

## Exact contraction and strict persistence

At a degree-two, source-free path interior, zero residue divergence forces one constant residue along the oriented path. Summing that path is therefore exactly equivalent to a single edge with tangent \(t^{\ell}\), where \(\ell\) is its length; no approximation or extra residue partition factor is involved. Contracting the two added paths reduces the residue sums to the fixed square graph with two parallel extra \(a\)-to-\(b\) edges of tangents

\[
\varepsilon_H=t^{4L+2},\qquad
\varepsilon_D=t^{2L+2}.
\tag{10}
\]

This contraction preserves whether \(a\) lies in the source component and whether it lies in the terminal block core: subdividing an active edge at source-free degree-two vertices does not change either property for the retained vertices. On the fixed contracted multigraph, the charged numerators restricted to these two events and the vacuum normalizer are finite polynomials in the extra tangents, with a strictly positive vacuum denominator at \((0,0)\). The two root events need not coincide when the extra paths are present; for example, those paths can form a pendant neutral cycle containing \(a\) and attached at \(b\). They do coincide on the limiting square. Since both extra tangents tend to zero,

\[
H_a^{\diamond}(G_L)\longrightarrow H_a(G_0)
<2cw=H_a^{\diamond}(D_L),
\qquad \diamond\in\{\mathrm{sk},\mathrm{core}\}.
\tag{11}
\]

Thus for every fixed \(\beta>0\), in particular at \(\beta_c\), all sufficiently large \(L\) satisfy

\[
\boxed{H_a^{\diamond}(G_L\setminus B_L)>H_a^{\diamond}(G_L),
\qquad \diamond\in\{\mathrm{sk},\mathrm{core}\},}
\tag{12}
\]

even though \(B_L\) supports the admissible complete neutral branch record (8).

## Failure of the occupation factor

Let \(\rho_{G_L}\) be the original charged residue law for the four fixed sources, and \(\nu_{G_L}^0\) the vacuum residue law. Complete branch factorization gives

\[
\rho_{G_L}(\mathscr E_L)
=\mathfrak b_L\frac{\mathcal A_{D_L}}{\mathcal A_{G_L}},
\qquad
\nu_{G_L}^0(\mathscr E_L)
=\mathfrak b_L\frac{\Psi_0(D_L)}{\Psi_0(G_L)}.
\tag{13}
\]

The event on the charged side already implies that \(a\) belongs to both the source skeleton and its terminal block core. Write \(\mathscr O_a^{\rm sk}=\{a\in K_{\rm sk}\}\) and \(\mathscr O_a^{\rm core}=\{a\in C_{\rm term}\}\). Using \(Q=2\mathcal A/\Psi_0\),

\[
\boxed{
\frac{\rho_{G_L}(\mathscr E_L)}
{\rho_{G_L}(\mathscr O_a^{\diamond})\,
\nu_{G_L}^0(\mathscr E_L)}
=\frac{Q_{D_L}}{H_a^{\diamond}(G_L)}>1,
\qquad \diamond\in\{\mathrm{sk},\mathrm{core}\},
}
\tag{14}
\]

for all sufficiently large \(L\). For either root event the limiting ratio is explicitly

\[
\frac{(1+w^2)^2}{1+2w^2}
=1+\frac{w^4}{1+2w^2}>1.
\tag{15}
\]

Equivalently, conditioning only on the fixed root being in the charged skeleton, or only on its being in the terminal core, makes this complete neutral branch record more likely than in the unrestricted vacuum law.

There is no contradiction with fixed-root domination. Without the occupation factor, the record ratio is \(Q_{D_L}/Q_{G_L}\le1\), exactly as in the proved branch theorem. The invalid extra step is replacing its surviving-source numerator by the original root-occupation mass. This finite counterexample therefore identifies why that complete-record proof cannot automatically replace a deterministic attachment-set cardinality by the expected size of an adaptive charged core. The record fixes \(bx\) and \(by\) to zero, so it is not an increasing event. No failure of every conditional inclusion-moment, increasing-event, or radius-tail comparison is inferred from this example.

All four source profiles are chosen once, no endpoint is identified with another, and no profile is retuned along the graph family. The calculation is exact and uses no numerical scan or historical-novelty claim. It leaves open stronger estimates exploiting the full homogeneous critical lattice rather than all of its finite induced subgraphs.
