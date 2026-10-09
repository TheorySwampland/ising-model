# Same-source forest overlap and the extra vacuum interaction

**Unit:** Ising 3.3.9. **Batch:** 06. **Author:** `vacuum_remainder`.
**Date:** 2026-10-09, Asia/Shanghai. The root repository guide, this unit's
ENTRY, complete problem and input README were read in full. This is new
work following the reviewed batch-05 current manuscript. It changes no
old manuscript or other unit.

## Result and boundary

For every finite zero-field ferromagnetic **forest**, every nonzero
nonnegative source, and two independent complete components drawn from
the same original sourced-plus-vacuum law, the proposed reverse comparison
does hold:
\[
\boxed{
\frac{K_4(w)}2\le I_w
\le\frac{1+t_*}{2}K_4(w)\le K_4(w),
\qquad t_*:=\max_e\tanh J_e<1.
}
\tag{VR1}
\]
The maximum is defined as zero for an edgeless forest. An exact positive
edge formula, rather than an estimate for each fixed quadruple of marks,
proves this result. It includes disconnected forests, isolated vertices,
zero couplings, arbitrary nonnegative site weights and retained diagonal
marks. In particular the long-path obstruction to a *fixed-mark* reverse
inequality does not survive the full same-source average on any forest.

A second result, valid on every finite ferromagnetic graph, writes three
genuine current experiments as the first three moments of one positive
measure. They are the original two-source connection experiment, the
overlap of two complete components sharing one vacuum, and the overlap
of two complete components with independent vacua. The extra costs of the
last two experiments differ by at most a factor two. This gives an exact
zero-field partition-interaction version of the batch-05 remainder. It
does not bound that interaction in the three-dimensional original model.

The forest theorem is **not** an assertion for a true three-dimensional
free cube, which has cycles. No original critical fourth-amplitude lower
bound, scaling exponent, full-mesh field limit, OS completion or Möbius
covariance follows from this batch's forest comparison.

## 1. The unchanged finite source and component law

Let \(H=(\mathcal V,\mathcal E)\) be finite, with finite pair couplings
\(J_e\ge0\), zero magnetic field and free boundary. Write
\[
M_w=\sum_xw_x\sigma_x,\qquad
F_x=E_H(\sigma_xM_w),\qquad
V=E_HM_w^2>0,
\]
\[
D_w:=-\tfrac12\kappa_4(M_w)
      =\tfrac12(3V^2-E_HM_w^4),\qquad
\delta_w=D_w/V^2=K_4(w)/2.
\tag{VR2}
\]
All \(w_x\ge0\). Spins with zero source weight remain part of the graph.

The law \(Q_w\) chooses ordered physical marks with probability
\(w_aw_bG_H(a,b)/V\), and then samples independent currents
\((n_1,n_3)\) with boundaries \((a\triangle b,\varnothing)\).
The random set \(K\) is the full positive-support component of the retained
mark \(a\) in \(n_1+n_3\). If \(a=b\), the parity boundary is empty but
the physical mark is retained. The second independent copy uses marks
\((c,d)\) with the same law and currents \((n_2,n_4)\). Thus
\[
I_w=P(K_{13}(a)\cap K_{24}(c)\ne\varnothing).
\tag{VR3}
\]
The already reviewed finite switching identities give
\[
Q_w(x\in K)=F_x^2/V,
\qquad
P^{w,w}(a\leftrightarrow c\text{ in }n_1+n_2)=\delta_w.
\tag{VR4}
\]
In the second experiment the two ordered mark pairs are independently
drawn from the unchanged original law; only two sourced currents are
sampled. These are DG1/DG4 and the usual four-point identity under the
specified source average, including coincident physical marks. A sector
with zero source partition is handled at the unnormalized level and
contributes zero.

## 2. Three exact avoidance measures on an arbitrary graph

This section is not restricted to forests. Let
\[
Z_D=\sum_{\partial n=\varnothing\text{ on }H[D]}
             \prod_{e\in E(H[D])}J_e^{n_e}/n_e!.
\]
The convention is \(Z_\varnothing=1\), and a disconnected induced graph
has the product partition. This is the current partition, equivalently
the spin partition divided by \(2^{|D|}\).

For a nonempty vertex set \(A\), define the internal source activity
\(c_w(A)\) as follows: sum over ordered \(a,b\in A\), multiply by
\(w_aw_b\), and sum the weights of a sourced current and a vacuum current
on \(H[A]\) whose union is connected and contains all of \(A\). Singleton
connectivity is allowed, so \(c_w(\{a\})=w_a^2\). There is no division by
an internal source correlation. Complete-component factorization gives
\[
Q_w(K=A)=\frac{c_w(A)Z_{\mathcal V\setminus A}^{\,2}}
                    {V Z_{\mathcal V}^{\,2}}.
\tag{VR5}
\]
All crossing current counts are zero when a complete component is fixed.
The two exterior currents are unrestricted vacua, which proves VR5.

For ordered, disjoint, nonempty \(A,B\), put \(U=\mathcal V\setminus(A\cup B)\)
and define
\[
\begin{split}
\mu_w(A,B)&=
 \frac{c_w(A)c_w(B)Z_U^2}{V^2Z_{\mathcal V}^2},\\
r(A,B)&=
 \frac{Z_{\mathcal V\setminus A}Z_{\mathcal V\setminus B}}
      {Z_{\mathcal V}Z_U},
\qquad \Lambda(A,B)=-\log r(A,B).
\end{split}
\tag{VR6}
\]
The sums below range over precisely these ordered pairs. Empty or
zero-activity pairs contribute zero. Every partition in VR6 is positive.

The ratio obeys
\[
0<r(A,B)\le1,\qquad \Lambda(A,B)\ge0.
\tag{VR7}
\]
For completeness, scale every coupling incident to \(A\) by \(s\in[0,1]\),
and compare the resulting full graph with the same graph with \(B\)
deleted. The derivative of the difference of their log current
partitions is nonnegative. For edges surviving deletion it is
\(J_e(\langle\sigma_e\rangle_{H_s}-
\langle\sigma_e\rangle_{H_s\setminus B})\ge0\) by GKS; edges touching
\(B\) contribute \(J_e\langle\sigma_e\rangle_{H_s}\ge0\).
At \(s=0\), all vertices of \(A\) are isolated and their current
partition is one. Integrating from zero to one proves
\[
\log Z_{\mathcal V}+\log Z_U
 -\log Z_{\mathcal V\setminus A}-\log Z_{\mathcal V\setminus B}\ge0,
\]
which is VR7. No FKG property of a sourced-current measure is used.

Define the shared-vacuum experiment by keeping the same two independent
mark pairs and the two independent sourced currents \(n_1,n_2\), but
using one independent vacuum \(n_3\) in both components. Put
\[
I_w^{\mathrm{sh}}=P(K_{13}(a)\cap K_{23}(c)\ne\varnothing).
\]
Each of its component marginals is \(Q_w\), but the components are not
independent. The exact formulas are
\[
\boxed{
1-\delta_w=\sum_{A,B}\mu_w(A,B),\qquad
1-I_w^{\mathrm{sh}}=\sum_{A,B}\mu_w(A,B)r(A,B),\qquad
1-I_w=\sum_{A,B}\mu_w(A,B)r(A,B)^2.
}
\tag{VR8}
\]

### Complete factorization of all three experiments

For two sourced currents, on the event that their two marked components
in \(n_1+n_2\) are disjoint, call these components \(A,B\). Inside
\(A\), current 1 has the first source pair and current 2 is a vacuum;
inside \(B\) their roles are reversed. This gives
\(c_w(A)c_w(B)\). Both currents are unrestricted vacua on \(U\), and
all boundaries of \(A,B\) have zero counts. The raw source-averaged
denominator is \(V^2Z_{\mathcal V}^2\). The resulting weight is
\(\mu_w(A,B)\); VR4 proves the first equality of VR8.

For the shared-vacuum experiment, on disjoint values \(K_{13}=A\) and
\(K_{23}=B\), the two internal weights remain \(c_w(A)c_w(B)\).
Current 1 is an unrestricted vacuum on \(\mathcal V\setminus A\);
current 2 is an unrestricted vacuum on \(\mathcal V\setminus B\);
current 3 is an unrestricted vacuum on \(U\). For example, current 2
can pass through \(A\): the component constraint for \(A\) concerns
currents 1 and 3, not current 2. The exterior factor is consequently
\(Z_{\mathcal V\setminus A}Z_{\mathcal V\setminus B}Z_U\), with
denominator \(V^2Z_{\mathcal V}^3\). This is exactly \(\mu_wr\).

For independent vacua, the exterior of \(A\) carries two unrestricted
vacua, as does the exterior of \(B\). The exterior factor is
\(Z_{\mathcal V\setminus A}^2Z_{\mathcal V\setminus B}^2\), and the
denominator is \(V^2Z_{\mathcal V}^4\). This is \(\mu_wr^2\).
These are unnormalized sums, so repeated marks and vanishing source
sectors require no additional convention beyond the retained physical
marks in Section 1. They prove all of VR8.

### The exact extra interaction and its comparison

Let \(R_w=I_w-\delta_w\) and
\(R_w^{\mathrm{sh}}=I_w^{\mathrm{sh}}-\delta_w\). Then
\[
\boxed{
R_w=\sum\mu_w(1-e^{-2\Lambda}),\qquad
R_w^{\mathrm{sh}}=\sum\mu_w(1-e^{-\Lambda}),\qquad
0\le R_w^{\mathrm{sh}}\le R_w\le2R_w^{\mathrm{sh}}.
}
\tag{VR9}
\]
Thus a uniform upper bound for either extra term by a constant times
\(\delta_w\) is equivalent, with a factor at most two, to such a bound
for the other. This is an exact reformulation on the original mark law;
it does not assert that the shared-vacuum cost has already been bounded.

Cauchy--Schwarz under the positive measure \(\mu_w\) also gives, when
\(\delta_w<1\),
\[
\boxed{
I_w\le1-\frac{(1-I_w^{\mathrm{sh}})^2}{1-\delta_w},
\qquad
R_w\le 2R_w^{\mathrm{sh}}
       -\frac{(R_w^{\mathrm{sh}})^2}{1-\delta_w}.
}
\tag{VR10}
\]
If \(\delta_w=1\), the measure \(\mu_w\) has zero mass and all three
hit probabilities equal one; both extra costs are zero. No quotient in
VR10 is taken in that case.

The mass of \(\mu_w\) is \(1-\delta_w\), not one. When it is nonzero,
its normalization is the law of the two complete marked components in
the two-sourced-current experiment **conditioned on their being
disjoint**. The potential \(\Lambda\) is an actual zero-field partition
interaction of their two vertex deletions. Formula VR9 is the same
nonnegative remainder as CO2, now without an additional sampled vacuum
enlargement in the expression. A bound on this potential under this
particular positive, source-averaged measure is still required in a
genuine cubic graph.

## 3. Exact forest formulas

Assume now that the underlying graph is a forest. Set \(t_e=\tanh J_e\).
For an oriented edge \(u\to v\), let \(H_{u\to v}\) be the component
containing \(u\) after the edge is cut, and define
\[
a_{u\to v}=\sum_{x\in H_{u\to v}}w_x
                 \prod_{e\in[u,x]}t_e.
\tag{VR11}
\]
The empty-path product is one. Sources on other connected components of
the forest do not enter this sum. Write \(A=a_{u\to v}\),
\(B=a_{v\to u}\), and \(t=t_{uv}\) when considering one edge. The
independent tree-bond representation gives
\[
G_H(x,y)=\prod_{e\in[x,y]}t_e
\quad\text{within a connected component},
\qquad G_H(x,y)=0\quad\text{between components},
\]
\[
F_u=A+tB,\qquad F_v=B+tA,
\qquad
F_x=w_x+\sum_{y\sim x}t_{xy}a_{y\to x}.
\tag{VR12}
\]
Indeed each forest component has an independent fair root spin, and its
edge variables \(\sigma_u\sigma_v\) are independent with means
\(t_{uv}\). This also proves VR12 when some \(t_e=0\).

There are two exact formulas:
\[
\boxed{
D_w=\sum_x w_xF_x^3+
 \sum_{e=uv}t_e(1-t_e^2)
     a_{u\to v}a_{v\to u}
       (a_{u\to v}^2+a_{v\to u}^2),
}
\tag{VR13}
\]
\[
\boxed{
V^2 I_w=D_w+
 2\sum_{e=uv}t_e^2(1-t_e^2)
            a_{u\to v}^2a_{v\to u}^2.
}
\tag{VR14}
\]
In particular the extra vacuum remainder is exactly
\[
\boxed{
R_w=\frac2{V^2}\sum_{e=uv}t_e^2(1-t_e^2)
                     a_{u\to v}^2a_{v\to u}^2.
}
\tag{VR15}
\]

### The actual edge-occupation formula

For a forest edge, the two endpoints belong to one current component
exactly when that edge is occupied in the component. The exact
source-averaged probability is
\[
\boxed{
Q_w(u,v\in K)=
\frac{t^2(A^2+B^2)+2tAB}{V}.
}
\tag{VR16}
\]
To prove it, split the ordered mark pairs according to the two sides of
the cut edge. On a tree, prescribed current sources uniquely determine
every edge parity, and current counts on different edges are independent
once these parities are specified. An even current count is zero with
probability \(1/\cosh J\). Thus a pair of even currents occupies the
edge with probability \(1-\operatorname{sech}^2J=t^2\).

If both marks lie on the \(u\)-side, their component has to reach \(u\)
within that side and the pair of even edge counts then has to occupy the
cut edge. Applying the finite one-point identity in VR4 to that side,
before normalizing by its variance if that variance is zero, gives the
raw contribution \(t^2A^2\). The other side contributes \(t^2B^2\).
If the marks lie on opposite sides, the sourced current has odd count
on the edge, so the edge is forced occupied. The two possible mark
orders have total raw source weight \(2tAB\), by the path product in
VR12. Division by the unchanged full variance \(V\) proves VR16.
Retained diagonal marks are in the corresponding same-side sum; none
has been discarded. At \(t=0\) the cross-source raw weight and both
even-occupation contributions vanish, so the formula remains valid.

### The intersection Euler identity

A complete component is a connected vertex set in the underlying
forest. The intersection of two such sets is either empty or connected:
if two vertices belong to both, the unique path between them belongs
to both. Thus, for every realized pair of components,
\[
\mathbf1_{\{K\cap K'\ne\varnothing\}}
=|K\cap K'|-
  |\{uv\in\mathcal E:u,v\in K\cap K'\}|.
\]
Independence of the two copies, VR4 and VR16 give
\[
\boxed{
V^2 I_w=\sum_xF_x^4-
 \sum_{e=uv}\{t^2(A^2+B^2)+2tAB\}^{\!2}.
}
\tag{VR17}
\]
This is where both the forest property and identical source laws enter
essentially. If the two components lie in different forest components,
both sides of the realized Euler identity are zero.

### A full cavity derivation of the fourth cumulant

Introduce the actual uniform parameter \(h\) multiplying the fixed
source \(w\), so the field at vertex \(x\) is \(hw_x\). This is an
ordinary Ising magnetic field, with the original zero-field partition
as normalizer. For an oriented forest edge, the exact cavity field obeys
\[
B_{u\to v}(h)=hw_u+
 \sum_{z\sim u,\ z\ne v}
 \operatorname{atanh}\{t_{uz}\tanh B_{z\to u}(h)\}.
\]
All fields are analytic and odd near zero on this finite graph. Write
\[
B_{u\to v}(h)=h a_{u\to v}-\frac{h^3}{3}c_{u\to v}+O(h^5).
\]
The elementary expansion
\[
\operatorname{atanh}(t\tanh x)
  =tx-\frac{t(1-t^2)}3x^3+O(x^5)
\]
gives precisely
\[
c_{u\to v}=\sum_{z\sim u,\ z\ne v}
 \{t_{uz}c_{z\to u}
   +t_{uz}(1-t_{uz}^2)a_{z\to u}^3\}.
\tag{VR18}
\]
The full field at \(x\) has linear coefficient \(F_x\) and cubic
coefficient \(-c_x/3\), where the same sum now includes every neighbor.
Its magnetization is its hyperbolic tangent. Therefore
\[
\kappa_4(M_w)
=\left.\frac{d^3}{dh^3}\sum_xw_xE_h\sigma_x\right|_{h=0}
=-2\sum_xw_x(F_x^3+c_x).
\tag{VR19}
\]
To collect the \(c_x\) terms, expand the finite recursion VR18 along
the unique directed paths. An edge contribution
\(t_{up}(1-t_{up}^2)a_{u\to p}^3\) reaches a vertex \(x\) only if
\(x\) lies on the \(p\)-side of that cut edge; its transport factor
is \(\prod_{e\in[p,x]}t_e\). Summing it with coefficient \(w_x\)
over that side gives \(a_{p\to u}\). Thus
\[
\sum_xw_xc_x=
 \sum_{u\to v}t_{uv}(1-t_{uv}^2)a_{u\to v}^3a_{v\to u}.
\]
Each unoriented edge occurs in its two orientations. Combining this
with VR19 proves VR13, including its coefficient and all source terms.
This is an exact finite magnetic-response calculation; a truncated
Taylor polynomial is not being used as a lower bound at a nonzero field.

### The polynomial cancellation and the comparison

From the last relation of VR12,
\[
\sum_xF_x^4=\sum_xw_xF_x^3+
\sum_{e=uv}t\{A(B+tA)^3+B(A+tB)^3\}.
\]
For each edge, direct expansion yields
\[
\begin{split}
&t\{A(B+tA)^3+B(A+tB)^3\}
 -\{t^2(A^2+B^2)+2tAB\}^2\\
&\hspace{12pt}=
t(1-t^2)AB(A^2+B^2)+2t^2(1-t^2)A^2B^2.
\end{split}
\tag{VR20}
\]
Substitution into VR17 and comparison with VR13 prove VR14--VR15.
Every quantity \(A,B,w_x,F_x\) is nonnegative. Consequently
\[
2t^2(1-t^2)A^2B^2
\le t\{t(1-t^2)AB(A^2+B^2)\}
\]
by \(2AB\le A^2+B^2\). Define the unchanged direct source term
\(J_w=\sum_xw_xF_x^3/V^2\), as in the preceding deletion manuscript.
The slightly stronger bound is
\[
\boxed{
0\le R_w\le t_*(\delta_w-J_w),\qquad
I_w\le(1+t_*)\delta_w-t_*J_w.
}
\tag{VR21}
\]
Dropping the last nonnegative term proves VR1. This is the explicit
same-source compensation: the mixed quadratic edge term of the vacuum
remainder is bounded by the sum of the two oriented cubic response terms.
No comparison for each fixed quadruple was inserted.

## 4. A second interpretation of the forest remainder

On a forest, \(Z_D=\prod_{e\in E(H[D])}\cosh J_e\). For disjoint
connected sets \(A,B\), VR6 therefore reduces to
\[
\Lambda(A,B)=\sum_{e\text{ joining }A\text{ directly to }B}\log\cosh J_e.
\tag{VR22}
\]
There is at most one such edge: two would create a cycle. Thus the extra
cost in VR9 is supported on two marked components that are disjoint but
adjacent across a single unused edge in the two-sourced-current union.
It is not supported on all pairs separated by an arbitrarily long gap.

For an edge \(uv\), the \(\mu_w\)-mass of this adjacency event is
\[
\frac{2(1-t^2)A^2B^2}{V^2}.
\]
Indeed the two sourced pairs must be on opposite sides, in either order.
Their two internal source-averaged root-occupation weights are \(A^2\)
and \(B^2\); both counts on the separating edge are zero, giving
\(\operatorname{sech}^2J=1-t^2\). The raw denominators and original
mark weights are the ones in VR8. Different adjacency edges cannot
describe the same disjoint pair of connected components in a forest.
Multiplication by \(1-r^2=1-\operatorname{sech}^2J=t^2\) recovers
VR15. The shared-vacuum version is consequently
\[
R_w^{\mathrm{sh}}=
\frac2{V^2}\sum_{e=uv}(1-t_e^2)
     (1-\operatorname{sech}J_e)a_{u\to v}^2a_{v\to u}^2.
\tag{VR23}
\]
This is a separate factorization check of the extra-term coefficient in
the Euler/cavity calculation. It also explains why the distinct-source
long-path factor does not contradict VR1: averaging the *same* source
creates the two nonnegative oriented response terms in VR13.

## 5. Exact small-graph checks and subdivision

These are analytic checks of the displayed formulas. No current
enumeration, numerical scan, previous checker or simulation was rerun.

For one edge of parameter \(t\), with source weights \(\alpha,\beta\),
direct spin moments give
\[
V=\alpha^2+\beta^2+2t\alpha\beta,
\]
\[
D_w=\alpha^4+\beta^4+
 4t\alpha\beta(\alpha^2+\beta^2)+6t^2\alpha^2\beta^2.
\]
VR13 gives exactly this expression. The two diagonal mark sectors and
the two cross-mark orders give
\[
V^2I_w=D_w+2t^2(1-t^2)\alpha^2\beta^2,
\]
in agreement with VR14. At \(t=0\), both laws select singleton source
vertices and the equality \(I_w=K_4(w)/2\) is immediate.

For a three-vertex path with both edge parameters \(t\) and source one
at **all three** vertices, put \(S=2t+t^2\). Its bond variables give
\[
V=3+2S,\qquad E M^4=21+20S,\qquad D_w=3+8S+6S^2.
\]
The full responses are \(F_{\rm end}=1+t+t^2\) and
\(F_{\rm middle}=1+2t\); the raw edge-occupation weight at each edge is
\(2t+4t^2+2t^3+t^4\). Substituting them in VR17 gives
\[
V^2I_w=D_w+4t^2(1-t^2)(1+t)^2,
\]
exactly VR14. This check includes a positive source at the internal
vertex, not just two terminal sources. An isolated vertex contributes
\(w_x^4\) to \(D_w\) and \(w_x^4/V^2\) to \(I_w\); all edge terms
are absent. Disconnected components add these raw cumulant and overlap
numerators, with the same overall denominator \(V^2\).

### Fixed source marginals under source-free edge subdivision

Replace each edge of a finite source-bearing forest by a source-free
interior path, with parameters \(t_{e,1},\ldots,t_{e,L_e}\) satisfying
\(q_e=\prod_jt_{e,j}\in(0,1)\). Integrating the path interiors gives
exactly the coarse forest with \(\tanh J_e^{\rm eff}=q_e\). Therefore
the entire source spin law, \(V\) and \(D_w\) are unchanged. In the
following formula \(A_e,B_e\) are the two cavity source responses in
that fixed coarse forest. Formula VR15 becomes
\[
\boxed{
R_w^{\rm subdivided}=
\frac2{V^2}\sum_e q_e^2 A_e^2B_e^2
                 \sum_{j=1}^{L_e}(1-t_{e,j}^2).
}
\tag{VR24}
\]
The reason is that, for every segment on a given path,
\(t_{e,j}^2a_{u\to v}^2a_{v\to u}^2=q_e^2A_e^2B_e^2\).
The multiplicative factors from the two source-free partial paths cover
every other segment exactly once before squaring.

The total within one replaced edge satisfies
\[
1-q_e^2\le\sum_j(1-t_{e,j}^2)\le-2\log q_e.
\tag{VR25}
\]
The first inequality is \(1-\prod_jp_j\le\sum_j(1-p_j)\); the second
is \(1-p_j\le-\log p_j\). The upper endpoint is approached by equal
segments with \(t_{e,j}=q_e^{1/L_e}\) as \(L_e\to\infty\).
Thus subdivision can increase this geometric overlap while preserving
the complete source spin marginal. Its increase is bounded, and VR1
continues to hold on every subdivided forest.

For a single subdivided edge with terminal weights \(\alpha,\beta\),
let \(q=\prod_jt_j\) and \(A_0=\sum_j(1-t_j^2)\). The explicit
same-source remainder is
\[
R_w=\frac{2\alpha^2\beta^2q^2A_0}
        {(\alpha^2+\beta^2+2q\alpha\beta)^2}.
\tag{VR26}
\]
For homogeneous segments, this contains the familiar long-path factor
\(L(1-t^2)\), but also its full same-source denominator and fourth
deficit. If \(\alpha\beta>0\), AM--GM in the exact dimer expression
gives
\[
\frac{I_w-\delta_w}{\delta_w}
\le\frac{q^2 A_0}{1+4q+3q^2}
\le\frac{-2q^2\log q}{1+4q+3q^2}.
\tag{VR27}
\]
If a terminal weight is zero, the remainder vanishes. This explicit
formula prevents the old fixed-mark or distinct-source path divergence
from being mislabeled as a counterexample to the identical-source
question. The subdivision operation changes the graph and is not an
operation on the prescribed nearest-neighbor three-dimensional cubes.

## 6. Remaining graph boundary and source record

Three steps in the forest proof are unavailable in a cyclic cubic graph:
the unique-path cavity recursion, the independent edge-parity
factorization, and the connected-intersection Euler identity. Two
connected vertex sets can have a disconnected intersection in a graph
with cycles, and their induced intersection can itself contain cycles.
Deleting cycle edges also changes both the spin variance and the original
\(Q_w\) law. Neither GKS spin monotonicity nor the batch-05 magnetic
continuity estimate supplies a coupling or monotonicity statement for
these sourced-current component intersections. No spanning-tree transfer
or sourced-current FKG assertion is made here.

VR8--VR10 remain valid on the actual finite free cubes and identify a
concrete surviving target:
\[
\sum_{A\cap B=\varnothing}\mu_{w_N}(A,B)
       (1-e^{-\Lambda(A,B)})
\le C\delta_{w_N},
\tag{VR28?}
\]
or a weaker original-source comparison sufficient for the desired
positive-amplitude argument. The current note proves neither VR28? nor
its negation on those cubes. It only proves it, with the stronger exact
formula above, on forests. The finite identities are not used to claim
convergence of random infinite deleted graphs or to exchange source-scale
and outer-volume limits.

The following proof and source boundaries were actually observed:

- This unit's `work/current-overlap.md`, `work/complement-response.md`
  and `msg/late-intake-05.md` were read completely. An initially truncated
  combined return of the complement manuscript was completed by two
  separate full sections. The original law, diagonal convention and
  finite switching identities are retained; no old result was rerun as
  a fresh test. The shared-vacuum factorization, forest theorem and
  subdivision calculation above are new derivations.
- A directed peer intake read the complete Ising 3.3.2
  `work/vacuum-seed-expansion-bounds.md` at main checkpoint
  `608d4b0c7548a225b38057faef6b4ed588ec7d8a`, Git blob
  `c5a5df5c5424de0006018f38e2a70a4c39adb3f7`. Its estimate concerns one
  vacuum expanded from seeds selected independently of that vacuum, with
  plane and random-layer normalizations and stated source-scale premises.
  Its complete-component interface has a separate first-current-record
  conditioning. It is not a proof of VR28? and no estimate from it is a
  premise of VR1--VR27. Its review and full cited ancestry were not freshly
  reread in this task.
- Two targeted public searches for a same-source random-current reverse
  comparison returned, among other material, the already identified
  Aizenman--Duminil-Copin work. No new primary theorem was adopted from
  those search results, and the searches are not evidence of absence of
  such a theorem. No fresh full primary-paper reading is claimed here;
  the new general factorization has been proved explicitly in Section 2.
- Root supplied a bounded summary of the peer's newer bubble queue-count
  result. That manuscript was not personally read by this author and no
  assertion from it enters this proof. Its complete original component
  and seed budgets do not change the component law in VR3.

The complete original non-Gaussian conformal scaling-limit problem
remains open. Non-author proof review is pending at this author freeze.
