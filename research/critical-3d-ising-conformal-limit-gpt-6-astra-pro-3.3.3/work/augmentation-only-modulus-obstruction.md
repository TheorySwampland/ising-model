# Small pair-augmentation gains do not control the rooted covariance

Written 2026-10-06. This note continues the exact sign analysis in [rooted-multiplicity-covariance-sign.md](rooted-multiplicity-covariance-sign.md). It gives finite ferromagnetic models for which both pair-augmentation gains tend to zero while the negative normalized rooted covariance stays bounded away from zero. Consequently, no modulus depending only on those gains and fixed root parameters can control that negative part uniformly over finite graphs. This rules out a square-root or other vanishing modulus as well as a linear bound.

The same phenomenon occurs on finite induced cubic-lattice subgraphs with one common coupling, including a coupling equal to the actual \(\mathbb Z^3\) critical coupling. A separate two-terminal replacement fixes both the full root-pair correlation and the coupling of the actual root edge exactly. These models do not satisfy the per-port two-point ratio estimate already proved for the full critical lattice. They therefore do not refute a comparison that uses that additional spatial input, and they are not counterexamples to the specified infinite-volume critical-state claim.

## 1. The proposed compensation and its exact variables

Use a finite connected zero-field ferromagnetic graph, positive finite couplings, and the complete random-current weights

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=Z_A/Z_0,\qquad \mu_A(n)=w(n)/Z_A.
\tag{1}
\]

Let \(u,w\) be distinct roots and \(P\) an odd set of distinct ports disjoint from them. Put

\[
A_x=\{x\}\cup P,\quad f_x=g_{A_x},\quad
Q_x=\mu_0\otimes\mu_{A_x},\quad
\Omega_x=E_{Q_x}K_x,\quad K_x=|P\cap C_x|,
\]

where connectivity uses the actual positive support of the total integer current. Define

\[
\widetilde Q_w=\mu_{A_w}\otimes\mu_{\{u,w\}},\quad
\widetilde Q_u=\mu_{A_u}\otimes\mu_{\{u,w\}},\quad
\alpha_u=E_{\widetilde Q_w}K_w-\Omega_w,\quad
\alpha_w=E_{\widetilde Q_u}K_u-\Omega_u.
\tag{2}
\]

The [exact singleton-product transport proof](exact-singleton-product-transport.md) shows \(\alpha_u,\alpha_w\ge0\). With

\[
g=G_{uw},\qquad
q_u=Q_u(u\leftrightarrow w)=g\frac{f_w}{f_u},\qquad
q_w=Q_w(u\leftrightarrow w)=g\frac{f_u}{f_w},
\]

and \(\delta_x=\operatorname{Cov}_{Q_x}(K_x-1,\mathbf1_{\{u\leftrightarrow w\}})\), switching gives

\[
\frac{\delta_u}{q_u}=\Omega_w-\Omega_u+\alpha_u,\qquad
\frac{\delta_w}{q_w}=\Omega_u-\Omega_w+\alpha_w.
\tag{3}
\]

In particular, their sum equals \(\alpha_u+\alpha_w\). The proposed missing step was a bound of the form

\[
\left(-\frac{\delta_u}{q_u}\right)_+
\le F_{g,t_0,k}(\alpha_u+\alpha_w),
\qquad \lim_{s\downarrow0}F_{g,t_0,k}(s)=0,
\tag{4}
\]

where \(t_0=\tanh J_{uw}>0\) is the actual root-edge parameter, \(k=|P|\), and the function is uniform in the distant graph. Section 5 disproves (4) with \(g,t_0\), and \(k=3\) all fixed. A fortiori, the special choices \(F(s)=Cs\), \(C\sqrt{s}\), or \(Cs^\theta\), \(\theta>0\), cannot hold in that generality. Allowing the two gains separately as arguments does not help if the proposed bound tends to zero as both arguments do.

## 2. Source-exact five-cycle formulas for both roots

Take the five-cycle in cyclic order \(u-w-a-b-c-u\), with \(P=\{a,b,c\}\), and write

\[
t_{uw}=x,\quad t_{wa}=y,\quad t_{ab}=z,\quad
t_{bc}=r,\quad t_{cu}=s,
\qquad x,y,z,r,s\in(0,1).
\tag{5}
\]

Let \(T=xyrzs\) and \(C_J=\prod_e\cosh J_e\). The complete even/odd current sums on a single edge are \(\cosh J_e\) and \(\sinh J_e\). The vacuum parity sectors on the cycle are its empty and full edge sets, while the source sectors are the two joins of the marked source set. Hence the exact partition functions are

\[
\begin{aligned}
Z_0&=C_J(1+T),\\
Z_{A_u}&=C_J(xyr+zs),\\
Z_{A_w}&=C_J(yr+xzs),\\
Z_{\{u,w\}}&=C_J(x+yrzs).
\end{aligned}
\tag{6}
\]

In particular,

\[
g=\frac{x+yrzs}{1+T},\qquad
f_u=\frac{xyr+zs}{1+T},\qquad
f_w=\frac{yr+xzs}{1+T}.
\tag{7}
\]

These formulas keep the source normalizers, which will tend to zero in the family below. Every finite member still has strictly positive source partitions and defines the normalized laws in (1)–(2).

For either root, let \(\mathcal C_x\) denote the event that all four sources \(A_x\) are connected, and use \(p_x=Q_x(\mathcal C_x)\). Source parity gives \(K_x-1=2\mathbf1_{\mathcal C_x}\). Set

\[
j_x=Q_x(\mathcal C_x,\ u\leftrightarrow w),\qquad
U=\frac{j_u}{q_u},\qquad V=\frac{j_w}{q_w}.
\tag{8}
\]

Thus \(j_x\) is the probability that all five displayed vertices are connected, under the corresponding source law. Put

\[
\mathscr D_u=(1+T)(xyr+zs),\qquad
\mathscr D_w=(1+T)(yr+xzs).
\]

The full parity calculation in the sign note yields

\[
\begin{aligned}
p_u&=\frac{xyr(z^2+s^2)+zs(r^2+x^2y^2)}{\mathscr D_u},\\
p_w&=\frac{xzs(r^2+y^2)+yr(z^2+x^2s^2)}{\mathscr D_w},\\
j_u&=p_u-\frac{zs\,r^2(1-x^2)(1-y^2)}{\mathscr D_u},\\
j_w&=p_w-\frac{yr\,z^2(1-x^2)(1-s^2)}{\mathscr D_w}.
\end{aligned}
\tag{9}
\]

For completeness, the support rule behind (9) integrates all counts. In each color, a chosen parity sector has the product of its \(\cosh\) and \(\sinh\) weights. Conditional on the two sectors, an edge is forced present when at least one color is odd; when both colors are even, its presence probability is \(1-\cosh^{-2}J_e=t_e^2\), independently across edges. Under \(Q_u\), the source joins are \(\{uw,wa,bc\}\) and \(\{ab,cu\}\), with weights \(xyr\) and \(zs\). Only the latter, together with empty vacuum parity, can realize \(\mathcal C_u\) while missing \(u\leftrightarrow w\); its conditional probability is \(r^2(1-x^2)(1-y^2)\). This gives the third line of (9). Under \(Q_w\), the source joins have weights \(yr\) and \(xzs\). Reversing the cycle about the root edge gives the fourth line. Summing the all-source connection probabilities in the same sectors gives the first two lines. The full-vacuum sector is included and forces every cycle edge to be present.

The finite switching identity identifies the augmented total law \(\widetilde Q_w\) with the total law of \(Q_u\) conditioned on \(u\leftrightarrow w\), and similarly with the roots reversed. These observables depend only on the total current, so exchanging the two current colors causes no change. Consequently,

\[
\boxed{
\begin{aligned}
\alpha_u&=2(U-p_w),&\alpha_w&=2(V-p_u),\\
\frac{\delta_u}{q_u}&=2(U-p_u),&
\frac{\delta_w}{q_w}&=2(V-p_w).
\end{aligned}}
\tag{10}
\]

Equations (6)–(10) provide both source experiments with their complete normalizations.

## 3. Vanishing gains with a nonvanishing negative covariance

Fix \(t\in(0,1)\), and use the one-parameter family

\[
x=r=t,\qquad y=h,\qquad z=s=\sqrt h,
\qquad 0<h<1.
\tag{11}
\]

The two source joins for \(Q_u\) now have weights \(t^2h\) and \(h\). Their ratio stays fixed as both weights tend to zero. This is distinct from a limit in which one source sector becomes negligible. Let

\[
D_t=1+t^2h^2.
\]

The exact spin and connection normalizers are

\[
\begin{aligned}
f_u&=\frac{(1+t^2)h}{D_t},&
f_w&=\frac{2th}{D_t},&
g&=\frac{t(1+h^2)}{D_t},\\
q_u&=\frac{2t^2(1+h^2)}{(1+t^2)D_t},&
q_w&=\frac{(1+t^2)(1+h^2)}{2D_t}.&&
\end{aligned}
\tag{12}
\]

Substitution into (9)–(10) gives four simple probabilities:

\[
\begin{aligned}
p_u&=\frac{t^2(1+h)^2}{(1+t^2)D_t},\\
p_w&=\frac{(1+h)(t^2+h)}{2D_t},\\
U&=\frac{t^2+2h+(2-t^2)h^2}{2(1+h^2)},\\
V&=\frac{t^2+2t^2h+(2-t^2)h^2}{(1+t^2)(1+h^2)}.
\end{aligned}
\tag{13}
\]

In particular, both gains have explicit nonnegative factorizations:

\[
\boxed{
\begin{aligned}
\alpha_u&=
\frac{(1-t^2)h(1-h^2)[1+(1-t^2)h]}
{(1+h^2)(1+t^2h^2)},\\
\alpha_w&=
\frac{2(1-t^2)h^2[(2-t^2)-2t^2h+t^2h^2]}
{(1+t^2)(1+h^2)(1+t^2h^2)}.
\end{aligned}}
\tag{14}
\]

The bracket in the second numerator equals \(2(1-t^2)+t^2(1-h)^2>0\). Thus \(\alpha_u,\alpha_w>0\) throughout the displayed parameter range, and

\[
\alpha_u=(1-t^2)h+O(h^2),\qquad
\alpha_w=\frac{2(1-t^2)(2-t^2)}{1+t^2}h^2+O(h^3).
\tag{15}
\]

At the same time, (13) gives

\[
p_u\longrightarrow\frac{t^2}{1+t^2},\qquad
p_w,U\longrightarrow\frac{t^2}{2},\qquad
V\longrightarrow\frac{t^2}{1+t^2}.
\]

It follows that

\[
\boxed{
\alpha_u+\alpha_w\longrightarrow0,\qquad
\frac{\delta_u}{q_u}\longrightarrow
-\frac{t^2(1-t^2)}{1+t^2}<0,
\qquad
\Omega_w-\Omega_u\longrightarrow
-\frac{t^2(1-t^2)}{1+t^2}.
}
\tag{16}
\]

The normalizing probability does not vanish:

\[
q_u\longrightarrow\frac{2t^2}{1+t^2}>0,
\qquad q_w\longrightarrow\frac{1+t^2}{2}>0,
\qquad g\longrightarrow t>0.
\tag{17}
\]

Thus the raw negative covariance also stays away from zero. In the sum identity (3), the second normalized covariance tends to the equal positive constant and cancels the first. This is an actual normalized-current family exhibiting the cancellation, rather than a freely chosen scalar example.

For example, \(t=1/2\) gives

\[
p_u\to\frac15,\qquad p_w\to\frac18,\qquad
q_u\to\frac25,\qquad q_w\to\frac58,
\qquad
\frac{\delta_u}{q_u}\to-\frac3{20},\qquad
\delta_u\to-\frac3{50}.
\tag{18}
\]

At this value of \(t\), the exact gains are

\[
\alpha_u=
\frac{3h(1-h^2)(4+3h)}{4(1+h^2)(4+h^2)},\qquad
\alpha_w=
\frac{6h^2(7-2h+h^2)}{5(1+h^2)(4+h^2)}.
\tag{19}
\]

One may take \(h=n^{-2}\) so that every edge \(\tanh J_e\) in this five-cycle is rational. All assertions above follow from exact finite formulas at positive \(h\); the limiting graph with zero source partitions is never assigned a current probability law.

## 4. Two-terminal replacement preserves the required laws

We record a useful extension of the series reduction in the sign note. Let \(H\) be a finite zero-field ferromagnetic network attached to the rest of a graph only at two retained vertices \(u,w\). It has no other retained marked vertices and no internal sources in either current color. Assume

\[
0<t_H:=G_H(u,w)<1.
\]

The network may be replaced, for retained spin correlations and retained-mark two-current connectivity, by one edge with \(\tanh J_{\rm eff}=t_H\).

To prove this, fix the current outside the network in one color. Its parity constraints force the network's internal vertices to have even boundary. The two terminal parities are either both zero or both one, so the two complete inside weights are \(Z_0(H)\) and \(Z_{\{u,w\}}(H)=t_H Z_0(H)\). For the effective edge they are \(\cosh J_{\rm eff}\) and \(t_H\cosh J_{\rm eff}\). Their ratio differs by the same factor \(Z_0(H)/\cosh J_{\rm eff}\) in both sectors. This factor cancels in every normalized source law. It also cancels between each retained source partition and its vacuum partition, preserving the retained spin correlations.

Conditional on the two colors' network sectors, if at least one is sourced at \(\{u,w\}\), that current contains a terminal path and their total connects the terminals surely. If both are vacuum, the ordinary finite switching identity gives

\[
Z_0(H)^2\,
\mathbb P_H^{0,0}(u\leftrightarrow w)
=Z_{\{u,w\}}(H)^2,
\]

and hence

\[
\mathbb P_H^{0,0}(u\leftrightarrow w)=t_H^2.
\tag{20}
\]

This is precisely the effective edge's two-even-color support probability. For networks with disjoint edge interiors, the corresponding inside conditional laws are independent. Outside connectivity can use a two-terminal network only through its terminal connection event, since it has no third attachment or internal marked vertex. Thus the entire connectivity partition of retained marks is preserved under every two-current source law with sources at retained vertices.

This is a statement about source partition ratios and retained connectivity, not an identity of the internal integer-count configurations. It applies in particular to the four laws \(Q_u,Q_w,\widetilde Q_w,\widetilde Q_u\), including their overlapping root source sets. Therefore it preserves both augmentation means, both rooted covariances, their connection normalizers, and \(g\).

## 5. Fixed full correlation and fixed actual root edge

The family in Section 3 has a fixed root-edge parameter but \(g\to t\). To exclude a dependence on varying root parameters in (4), fix any two numbers

\[
0<t_0<g_*<1.
\tag{21}
\]

Retain \(r=g_*\), \(y=h\), \(z=s=\sqrt h\), and set

\[
R(h)=r h^2,\qquad
x(h)=\frac{g_*-R(h)}{1-g_*R(h)}.
\tag{22}
\]

For all sufficiently small positive \(h\), \(t_0<x(h)<1\) and \(x(h)\to g_*\). The exact root correlation of this effective five-cycle is

\[
\frac{x(h)+R(h)}{1+x(h)R(h)}=g_*.
\tag{23}
\]

Replace its root edge of effective parameter \(x(h)\) by a two-terminal network consisting of the actual edge \(uw\) with fixed parameter \(t_0\), together with an internally disjoint three-edge path in parallel. Choose the path parameters to have product

\[
\tau(h)=\frac{x(h)-t_0}{1-t_0x(h)}\in(0,1).
\tag{24}
\]

For example, each of the three path parameters can be \(\tau(h)^{1/3}\), so all couplings are positive and finite. The path is an edge of effective parameter \(\tau(h)\) by the series identity. The parallel combination with the actual root edge has effective coupling equal to the sum of the two effective couplings, and therefore has parameter

\[
\frac{t_0+\tau(h)}{1+t_0\tau(h)}=x(h).
\tag{25}
\]

The parallel assertion can also be checked directly for a single current: summing two parallel counts with fixed total \(n\) gives \((J_1+J_2)^n/n!\), and the terminal support event is unchanged by merging their counts. Section 4 now shows that the constructed simple graph has exactly the same retained connectivity and source ratios as the effective five-cycle. Its actual root edge has fixed parameter \(t_0\), and its full root-pair correlation is exactly \(g_*\) for every \(h\).

For clarity, the limit does not rely on subtracting uncontrolled error terms. In the general formulas (7)–(10) with \(y=h\) and \(z=s=\sqrt h\), all source denominators have a common positive factor \(h\). After cancelling it, the probabilities extend continuously to \(h=0\) whenever \(x,r\) stay in a compact subset of \((0,1)\). Their limiting values are

\[
\begin{aligned}
p_u,V&\longrightarrow\frac{r^2}{xr+1},\\
p_w,U&\longrightarrow\frac{x r^2}{r+x}.
\end{aligned}
\tag{26}
\]

Taking \(x(h)\to g_*\) and \(r=g_*\) therefore gives

\[
\boxed{
g\equiv g_*,\qquad \tanh J_{uw}\equiv t_0,\qquad
\alpha_u,\alpha_w\longrightarrow0,
\qquad
\left(-\frac{\delta_u}{q_u}\right)_+
\longrightarrow\frac{g_*^2(1-g_*^2)}{1+g_*^2}>0.
}
\tag{27}
\]

This contradicts (4) for fixed \((g_*,t_0,k=3)\). The same family rules out a uniform modulus for \(|\Omega_w-\Omega_u|\) using only the two gains and those root parameters. It also rules out separate bounds in terms of either gain, or any function of the pair of gains that vanishes at \((0,0)\).

Pendant source paths may be added to move the three ports to arbitrary distances without changing any of these quantities. In every law used in (2), the color containing the ports is odd along each pendant path and the other color is even. Thus each port is surely connected to its foot, and all path weights factor from the retained normalized laws. The zero-field root correlation also stays unchanged. The obstruction does not depend on keeping the ports close to the roots.

## 6. Homogeneous induced cubic domains with distant ports

There is also a homogeneous realization of the family in Section 3. Fix \(J\in(0,\infty)\) and \(t=\tanh J\). For integers \(L\ge3\), let the base graph be the induced perimeter of the rectangle \([0,L+1]\times[0,L]\) in the plane \(z=0\). Choose retained marks

\[
\begin{aligned}
u&=(0,0,0),&w&=(1,0,0),&a&=(L+1,L,0),\\
b&=(1,L,0),&c&=(0,L,0).&&
\end{aligned}
\tag{28}
\]

In cyclic order \(u-w-a-b-c-u\), the five arc lengths are \(1,2L,L,1,L\). Every perimeter edge has coupling \(J\). The series reduction therefore gives exactly

\[
x=r=t,\qquad y=t^{2L},\qquad z=s=t^L,
\tag{29}
\]

which is (11) with \(h=t^{2L}\). Both side lengths of the rectangle are at least three, so no extra nearest-neighbor edges join opposite sides; the induced perimeter graph has precisely its cycle edges.

To make all pairwise port distances grow, attach a positive \(z\)-direction pendant path of length \(L\) at \(a\), a negative \(z\)-direction path of length \(2L\) at \(b\), and a positive \(z\)-direction path of length \(3L\) at \(c\). The actual ports are

\[
P_L=\{(L+1,L,L),\ (1,L,-2L),\ (0,L,3L)\}.
\tag{30}
\]

The columns at \(b\) and \(c\) are horizontally adjacent, but their added vertices have opposite signs of \(z\); hence they create no extra horizontal rungs. The column at \(a\) is horizontally at distance at least \(L\) from the other two. A positive- or negative-height vertex can meet the original plane by a nearest-neighbor edge only at its own foot. Thus the entire graph, with its induced nearest-neighbor edges, consists exactly of the perimeter and the three pendant paths. All included edges have the same coupling \(J\).

Every port is at distance at least \(L\) from both roots and from every other port. The pendant parity and factorization argument following (27) preserves \(\Omega_x,\delta_x,q_x,\alpha_x\), and \(g\). We have proved:

> For each fixed \(J\in(0,\infty)\), there are finite induced nearest-neighbor subgraphs of \(\mathbb Z^3\), with all couplings equal to \(J\), fixed adjacent roots, and three mutually distant ports, such that \(\alpha_u+\alpha_w\to0\) but \(\delta_u/q_u\to-t^2(1-t^2)/(1+t^2)\), where \(t=\tanh J\). The root-edge parameter is fixed, and \(G_{uw}\to t>0\).

The theorem permits \(J=\beta_c(\mathbb Z^3)\). It requires no numerical value of that coupling and no exponent. The fixed-\(g\) replacement in Section 5, by contrast, uses nonuniform auxiliary couplings. These two realizations have separate roles: one preserves homogeneity and induced cubic geometry; the other fixes both root parameters exactly.

## 7. The actual bulk two-point input is absent

The homogeneous domains above are thin rectangles with attached paths. They do not exhaust the full cubic lattice. Their failure to reproduce a key actual bulk input can be displayed explicitly, rather than left as a general warning about geometry.

For the effective cycle in (11), the two spin paths between a pair of vertices give

\[
G_{ua}=\frac{2th}{1+t^2h^2},\qquad
G_{wa}=\frac{(1+t^2)h}{1+t^2h^2}.
\]

Thus

\[
\boxed{\frac{G_{wa}}{G_{ua}}=\frac{1+t^2}{2t}>1}
\tag{31}
\]

for every \(L\). For the other two ports,

\[
\frac{G_{wb}}{G_{ub}}=\frac{t^2+h}{t(1+h)}\longrightarrow t,
\qquad
\frac{G_{wc}}{G_{uc}}=\frac{t(1+h)}{1+t^2h}\longrightarrow t.
\tag{32}
\]

Adding a pendant path multiplies both root-to-port correlations by the same power of \(t\), so the ratios (31)–(32) remain exactly the same for the distant endpoint ports in (30).

The full critical lattice estimate instead gives a relative root-shift ratio tending to one for each remote port. Our family violates that requirement by a fixed amount. It therefore does not rule out a bound involving both augmentation gains and those relative two-point errors. Nor does it settle the actual rooted covariance after its source laws are constrained by the full cubic-lattice environment.

The current logical conclusion is narrower and exact: small augmentation means, even with positive fixed root parameters and distant distinct ports, do not by themselves control the negative rooted covariance. Hence the actual \(\alpha_u+\alpha_w=o(1)\) theorem cannot close the odd-root translation problem through an augmentation-only modulus. A successful argument of this form must make substantive use of additional actual bulk information. The original critical scaling-limit problem is unaffected by these finite-domain counterexamples.

## 8. Verification boundary

This note derives the family analytically from the already frozen complete cycle parity formulas. Both source laws, both conditional normalizers, and both positive augmentation means are displayed. There is no generic finite-graph search, no current-count cutoff, and no numerical extrapolation in the proof. The formulas remain valid at each positive parameter; all limiting statements are limits of the displayed normalized rational functions.

The root independently checked the balanced source-sector limits, including the reverse-source conditioning. The two-terminal replacement has its complete sector-normalization and terminal-support proof above, and the homogeneous construction includes an explicit check of induced edges and source-path factors. The final author file is frozen for a separate complete review. Previously frozen notes, indices, checkers, and reports have not been changed.
