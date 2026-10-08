# Signed cycle and three-energy bound

Research date: 2026-10-08. This note proves the coefficient-one connected Gaussian cycle bound for arbitrary signed, finite, zero-field Ising models on a unicyclic graph when the three energy insertions are actual graph edges. Repeated probes satisfy the same bound on every finite graph. The argument is exact and uses no numerical scan.

## Statement

Let \(\Gamma=(V,E)\) be a finite simple connected graph with exactly one cycle \(C\). The Ising measure has free boundary and density proportional to

\[
\exp\!\left(\sum_{h\in E}\kappa_h\sigma_{h_-}\sigma_{h_+}\right),
\qquad \sigma\in\{-1,1\}^V,
\]

where all couplings are finite and real. Zero couplings are allowed. Write \(E_h=\sigma_{h_-}\sigma_{h_+}\). Let \(J\) be any finite ferromagnetic reference on \(V\) with \(J_h\ge |\kappa_h|\), extending \(\kappa\) by zero if the reference has additional edges, and put

\[
G_J(u,v)=\langle\sigma_u\sigma_v\rangle_J,
\qquad G_J(u,u)=1.
\]

For three endpoint pairs \(e_i=(u_i,v_i)\), regard the six endpoint occurrences as labeled even when some underlying vertices coincide. Let \(\mathcal M_\triangle\) be the eight perfect matchings with no pair internal to one \(e_i\). Each such matching joins the three energy labels in a triangle. Define

\[
S_J(e_1,e_2,e_3)
=\sum_{M\in\mathcal M_\triangle}
\prod_{\{r,s\}\in M}G_J(r,s).
\tag{1}
\]

Then, for any three actual edges \(e_1,e_2,e_3\in E\), with repetitions allowed,

\[
\boxed{
\left|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})\right|
\le S_J(e_1,e_2,e_3).
}
\tag{2}
\]

The proof for three distinct cycle edges below is the new signed-cycle step. It does not establish (2) for three arbitrary pair observables on a general signed graph, or on a signed graph with several independent cycles.

## Repeated probe

This part holds on any finite zero-field graph, without the unicyclic assumption. For \(A=\sigma_a\sigma_b\) and \(B=\sigma_c\sigma_d\), the identity \(A^2=1\) gives

\[
\operatorname{cum}_\kappa(A,A,B)
=-2\langle A\rangle_\kappa\operatorname{Cov}_\kappa(A,B).
\tag{3}
\]

Use the established signed spin comparison and [energy covariance envelope](../work/clock-response-comparison.md), namely

\[
|\langle A\rangle_\kappa|\le G_J(a,b),
\qquad
|\operatorname{Cov}_\kappa(A,B)|\le K_J(ab,cd),
\]

\[
K_J(ab,cd)=G_J(a,c)G_J(b,d)+G_J(a,d)G_J(b,c).
\]

Enumerating the eight labeled matchings gives exactly

\[
\begin{aligned}
S_J(ab,ab,cd)
=2\bigl[&G_J(a,c)G_J(a,d)+G_J(b,c)G_J(b,d)\\
&+G_J(a,b)K_J(ab,cd)\bigr].
\end{aligned}
\tag{4}
\]

Every term is nonnegative, so (3)–(4) prove (2) whenever two probes coincide. This includes three equal probes. The counting is by endpoint occurrence, so overlap among the underlying vertices causes no exception.

## Distinct cycle probe

It remains to consider three distinct edges on \(C\). First take the reference \(H=|\kappa|\). Orient the cycle so that the probe edges occur in the order

\[
e_i=(u_i,v_i),\qquad i=1,2,3.
\]

Let \(P_i\) be the intervening cycle arc from \(v_i\) to \(u_{i+1}\), with indices modulo three. An arc can be empty when the probe edges are adjacent. Set

\[
x=\tanh H_{e_1},\qquad y=\tanh H_{e_2},\qquad z=\tanh H_{e_3},
\]

\[
a=\prod_{h\in P_1}\tanh H_h,\qquad
b=\prod_{h\in P_2}\tanh H_h,\qquad
c=\prod_{h\in P_3}\tanh H_h,
\qquad p=abcxyz.
\tag{5}
\]

An empty product is one. All these numbers lie in \([0,1]\), and finite couplings imply \(p<1\).

### Signed derivative

Put \(t_h=\tanh\kappa_h\) and \(q=\prod_{h\in C}t_h\), so \(|q|=p\). The high-temperature expansion has only the empty even subgraph and the cycle:

\[
Z_\kappa
=2^{|V|}\prod_{h\in E}\cosh\kappa_h\,(1+q).
\tag{6}
\]

For the three distinct probe edges, differentiation of \(\log Z_\kappa\) therefore gives the exact formula

\[
\begin{aligned}
\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})
={}&\left(\prod_{h\in C\setminus\{e_1,e_2,e_3\}}t_h\right)
\prod_{i=1}^3(1-t_{e_i}^2)\\
&\times\frac{1-q}{(1+q)^3}.
\end{aligned}
\tag{7}
\]

For example, writing \(q=Rt_{e_1}t_{e_2}t_{e_3}\), the triple derivative of \(\log(1+q)\) with respect to the three \(t\)-variables is \(R(1-q)/(1+q)^3\). Multiplication by the three factors \(\partial_{\kappa_e}t_e=1-t_e^2\) yields (7). This expression has no division by a probe weight and remains valid when a coupling is zero.

Among \(q=p\) and \(q=-p\), the negative cycle sign gives the larger absolute factor in (7). Consequently,

\[
\left|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})\right|
\le
abc(1-x^2)(1-y^2)(1-z^2)
\frac{1+p}{(1-p)^3}.
\tag{8}
\]

### Routing bound

For two vertices on the cycle, let \(R_{uv}\) and \(\bar R_{uv}\) denote the two complementary cycle arcs. Their reference correlation is

\[
G_H(u,v)
=\frac{\prod_{h\in R_{uv}}\tanh H_h+
\prod_{h\in\bar R_{uv}}\tanh H_h}{1+p}.
\tag{9}
\]

When \(u=v\), the two arcs are the empty arc and the full cycle, so (9) gives \(G_H(u,u)=1\). Trees attached to the cycle integrate out and leave (9) unchanged.

Index the eight matchings in (1) by \(\delta=(\delta_1,\delta_2,\delta_3)\in\{0,1\}^3\). At energy label \(i\), one endpoint is assigned to the preceding label and the other to the following label. Let \(\delta_i=0\) denote the assignment in which both connections leave their probe edge out of the corresponding cyclic routing, and \(\delta_i=1\) the reversed assignment, in which both connections traverse that edge.

In each matching's product of the three numerators in (9), retain two of the eight nonnegative terms:

* Route all three connections in the cyclic order \(1\to2\to3\to1\), using their intervening arcs. The product weight is
    \[
    W_\delta=abc\,x^{2\delta_1}y^{2\delta_2}z^{2\delta_3}.
    \]
* Replace all three selected arcs by their complementary arcs. The product weight is
    \[
    \bar W_\delta=(abc)^2x^{3-2\delta_1}y^{3-2\delta_2}z^{3-2\delta_3}.
    \]

Each intervening arc appears once in the first routing and twice in the second. Each probe edge appears either zero or two times in the first routing, and respectively three or one times in the second. These are distinct expansion choices even if their numerical weights coincide or some endpoint vertices coincide.

Summing the retained terms over the eight matchings yields

\[
\sum_\delta(W_\delta+\bar W_\delta)
=abc(1+p)(1+x^2)(1+y^2)(1+z^2).
\]

Division by the common denominator \((1+p)^3\) proves

\[
S_H(e_1,e_2,e_3)
\ge
\frac{abc(1+x^2)(1+y^2)(1+z^2)}{(1+p)^2}.
\tag{10}
\]

### Scalar inequality

For \(0<x,y,z<1\), the function

\[
F(u)=\operatorname{arctanh}(e^u),\qquad u<0,
\]

is increasing and strictly convex, since

\[
F''(u)=\frac{e^u(1+e^{2u})}{(1-e^{2u})^2}>0.
\]

Jensen's inequality, followed by \((xyz)^{2/3}\ge xyz\ge p\), gives

\[
\operatorname{arctanh}(x^2)
+\operatorname{arctanh}(y^2)
+\operatorname{arctanh}(z^2)
\ge3\operatorname{arctanh}((xyz)^{2/3})
\ge3\operatorname{arctanh}(p).
\]

Exponentiating its negative double proves

\[
\frac{(1-x^2)(1-y^2)(1-z^2)}{(1+x^2)(1+y^2)(1+z^2)}
\left(\frac{1+p}{1-p}\right)^3
\le1.
\tag{11}
\]

The same inequality holds when a probe weight is zero by continuity. If \(abc>0\), the ratio of the right side of (8) to the right side of (10) is exactly the left side of (11). If \(abc=0\), (7) makes the cumulant zero. Thus (8)–(11) prove (2) with reference \(H=|\kappa|\), including every zero-magnitude case.

The coefficient one is sharp, including for actual underlying cycle-edge probes. If \(x=y=z=0\) and \(abc>0\), deleting the three zero-coupling probe edges leaves three independent components, each containing exactly two of the labeled endpoint occurrences. Exactly one matching in (1) can have nonzero weight. Equations (7) and (9) then give

\[
\left|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})\right|
=S_H(e_1,e_2,e_3)=abc.
\tag{12}
\]

Thus a cumulant of three zero-coupling edge observables need not vanish. The probes remain actual edges of the specified underlying graph. Taking their magnitudes to zero also proves sharpness if positive probe magnitudes are required.

## Bridge and reference

If the three actual edge probes are distinct and at least one is a bridge, (6) shows that the mixed third derivative vanishes: the bridge coupling appears only in its separate \(\log\cosh\kappa_h\) term. Equivalently, bridge energies are independent bond variables, independent also of the cycle energies. Together with the repeated-probe lemma, this covers every list of three actual edges on the unicyclic graph. Attached trees introduce no additional connected contribution.

Finally, ferromagnetic correlation monotonicity gives \(G_H(u,v)\le G_J(u,v)\) for every pair, even if the larger reference includes additional edges. Every term of (1) is a product of nonnegative entries, hence \(S_H\le S_J\). This proves the stated reference enlargement and completes (2).

The result leaves the signed multicyclic case open. It also keeps the distinction between actual edge probes in the unicyclic theorem and arbitrary pair observables in the repeated-probe lemma.
