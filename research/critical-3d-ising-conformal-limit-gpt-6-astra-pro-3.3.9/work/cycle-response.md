# Complete-current overlap on cyclic cores and unicyclic graphs

Unit: Ising 3.3.9. Batch 07. Author: cycle_remainder.
Date: 2026-10-09 UTC. Status: complete draft, independent review pending.

## Result

Let every positive-coupling connected component of a finite zero-field
ferromagnet be a tree or contain exactly one cycle. The graph, finite
nonnegative couplings, original nonzero nonnegative source, cycle lengths
and attached trees are arbitrary. Under the unchanged source-pair and
independent-vacuum law of the preceding manuscript,
\[
\boxed{\qquad \delta_w\le I_w\le9\delta_w,\qquad
 \delta_w=-\kappa_4(M_w)/(2V_w^2).\qquad}
\tag{CY1}
\]
For a graph consisting of one cycle the proved constant is 5. Trees
retain their previously proved constant at most 2. Consequently the
general partition interaction in VR28? is paid on this entire unicyclic
class:
\[
R_w^{\rm sh}\le R_w=I_w-\delta_w\le8\delta_w.
\tag{CY2}
\]
The constants do not depend on cycle length, unequal couplings, source
locations or support size, attached-tree depth, or the number of
disconnected components. They are not claimed optimal.

The new exact ingredient first strips source-bearing leaves from an
arbitrary cyclic core. It tracks the original component law, variance
and raw fourth cumulant simultaneously. For a pure cycle, proper
components are intervals in its periodic covering line, with an exact
activity factor. An overlap-density comparison on that line and a
two-by-two transfer identity pay the entire range of cycle products.
The extension over attached trees uses the leaf identity, a two-cut
correlation cover, and a newly audited peer fourth-cumulant monotonicity
theorem. The latter theorem and the two-cut construction are credited
below; they are not original claims of this manuscript.

Genuine three-dimensional cubes have many cycles in the same connected
component. CY1 does not cover those cubes. A further fixed-core result
below permits several cycles, but its constant depends on a finite core
correlation parameter. No original critical positive amplitude, full
field limit, pure-power normalization, OS completion or conformal
covariance is asserted.

## 1. Objects and adopted finite interfaces

All graphs in this note are finite, simple, zero-field and free, with
finite pair couplings \(J_e\ge0\). Remove zero-coupling edges when
classifying connected components. Zero edges are also checked directly
in the leaf identities. Write
\[
 M_w=\sum_xw_x\sigma_x,\quad F_x=E(\sigma_xM_w),\quad
 V_w=EM_w^2,\quad D_w=-\tfrac12\kappa_4(M_w),\quad
 \mathscr H_w=V_w^2I_w,\quad \mathscr R_w=\mathscr H_w-D_w.
\tag{CY3}
\]
The source is nonnegative. If it vanishes, define the three raw
quantities \(V,D,\mathscr H\) to be zero and do not normalize a
component law.

For nonzero source, \(Q_w\) samples ordered retained marks \(a,b\) with
probability \(w_aw_bG(a,b)/V_w\), and independent currents with boundaries
\((a\triangle b,\varnothing)\). Its set \(K\) is the full marked
positive-support component. Diagonal marks remain physical marks.
Then \(I_w\) is the intersection probability of two independent copies
of \(Q_w\), with separate independent vacuum currents. Shared vacua
occur only in \(R^{\rm sh}\) from the predecessor.

The following already reviewed finite interfaces are used:

* [vacuum-remainder.md](vacuum-remainder.md), VR4--VR10:
  \(Q_w(x\in K)=F_x^2/V_w\), \(\delta_w\le I_w\), and the exact
  \(\mu_w,r\) representation, including
  \(0\le R^{\rm sh}\le R\le2R^{\rm sh}\).
* Its VR13--VR21: on any finite forest,
  \(0\le\mathscr R_w\le D_w\) and \(\mathscr H_w\le2D_w\),
  with the exact nonnegative bridge-edge sum for \(\mathscr R_w\).
* [deletion-geometry.md](deletion-geometry.md), DG4, DG7--DG8:
  \[
  \delta_w=E_{Q_w}\frac{V_w-V_{H\setminus K}(w)}{V_w},
  \qquad \delta_w\ge\frac{V_w}{W_w^2},\qquad W_w=\sum_xw_x.
  \tag{CY4}
  \]
  The second inequality follows from the first, the direct-source
  lower bound and Jensen, or from pinned GHS. In particular,
  \(Q_w(K=V(H))\le\delta_w\). Every integrand in CY4 is nonnegative
  by free-domain GKS. This last consequence includes components that
  contain all vertices but omit a cycle edge.

Finite ferromagnetic GKS and GHS are used only in their established
field domains. No current-event monotonicity is assumed.

### The newly adopted fourth-cumulant monotonicity input

For finite positive coupling fields \(J'\le J\), and every formal
quartet including repetitions, the newly read Defect manuscript proves
\[
0\le\mathcal K_{J'}(x_1,x_2,x_3,x_4)
 \le\mathcal K_J(x_1,x_2,x_3,x_4),\qquad
\mathcal K=-U_4/2.
\tag{CY5}
\]
Thus \(D_{J'}(w)\le D_J(w)\) for the same nonnegative source, before
normalization by either variance.

The adopted source is
[signed-energy-product.md, equation (16)](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md),
Git blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0.
Its entire finite proof was independently reconstructed for this batch;
the review record is [cycle-response.md](../msg/cycle-response.md).
For an explicit local proof interface, two independent Ising replicas
give the clock variable
\[
z_x=\frac{\sigma_x+\tau_x}{2}
       +i\frac{\tau_x-\sigma_x}{2}
       \in\{1,i,-1,-i\}.
\]
The clock interaction is \(2J_e\cos(\theta_x-\theta_y)\), and direct
replica expansion gives
\(\langle\cos(\theta_{x_1}+\cdots+\theta_{x_4})\rangle
=\mathcal K_J(x_1,x_2,x_3,x_4)\).
The real-character Ginibre positivity in that source applies to
arbitrary integer charges and repeated factors. It makes
the covariance of two real characters nonnegative at positive clock
couplings, so differentiation in \(J_e\) proves CY5. The source supplies
the stronger signed comparison and keeps the mixed partition
normalizers. Only the finite positive CY5 is needed below.

## 2. Exact elimination of a source-bearing leaf

Let \(u\) be a leaf of \(H\), joined to \(v\in R=H\setminus\{u\}\).
Put \(t=\tanh J_{uv}\in[0,1)\), \(\alpha=w_u\), and keep \(w\) for
the source on \(R\). Define
\[
B=E_R(\sigma_vM_w),\qquad
\widetilde w=w+t\alpha\,\mathbf1_{\{v\}},\qquad
\widetilde V=V_R(\widetilde w).
\]
The actual variances satisfy
\[
V_H=V_R(w)+2t\alpha B+\alpha^2,\qquad
\widetilde V=V_H-(1-t^2)\alpha^2.
\tag{CY6}
\]
These equations use the exact bridge density
\(1+t\sigma_u\sigma_v\) relative to an independent fair leaf and the
original free law on \(R\).

### Projecting the complete component, with all mark sectors

The projected random set is \(K\cap R\). Its exact subprobability law is
\[
\boxed{\quad
Q_{H,w+\alpha\delta_u}(K\cap R=A)
 =\frac{\widetilde V}{V_H}\,Q_{R,\widetilde w}(K=A)
 \quad(A\ne\varnothing),\qquad
Q_H(K=\{u\})=\frac{\alpha^2(1-t^2)}{V_H}.
\quad}
\tag{CY7}
\]
If \(\widetilde V=0\), the first statement is the zero raw measure,
with no division by a zero effective variance.

To prove this, first condition on the original ordered physical marks.
When both lie in \(R\), the current on the bridge is even in both
copies. The restrictions to \(R\) are the original sourced and vacuum
currents there. Attaching a leaf cannot join two components of \(R\).
Their raw projected source weight is exactly the original \(w_aw_b\).
When one mark is \(u\) and the other is \(b\in R\), the sourced bridge
current is odd and forces the connection to \(v\). Deleting that bridge
changes its boundary to \(v\triangle b\), and
\(G_H(u,b)=tG_R(v,b)\). The two mark orders give the two cross terms
\(t\alpha w_b\) in the effective source. This includes \(b=v\).

When both marks equal \(u\), the restrictions to \(R\) are two
independent vacua, and the retained mark remains \(u\). Each even
bridge count is zero with probability \(\operatorname{sech}J_{uv}\).
Both are zero with probability \(1-t^2\); this is precisely
\(K=\{u\}\). Otherwise the bridge is occupied and the projection is
the full two-vacuum component rooted at \(v\). Its coefficient
is \(t^2\alpha^2\), exactly the extra effective diagonal mark in CY7.
Independence of bridge counts and restrictions follows from its fixed
parity and product current weights. No conditional FKG assertion is
involved. Summing the three raw sectors proves CY7 and its normalizer
\(\widetilde V\).

Apply CY7 separately to the two independent component copies. Put
\[
s=\frac{\alpha^2(1-t^2)}{V_H},\qquad
p=Q_H(u\in K)=\frac{(\alpha+tB)^2}{V_H}.
\]
Overlap in \(R\) has probability
\((\widetilde V/V_H)^2I_{R,\widetilde w}\).
If both projections are nonempty and both sets contain \(u\), then
both contain \(v\), so that overlap has already been counted in \(R\).
The remaining event is overlap at \(u\) with at least one singleton
projection, of probability \(2sp-s^2\). Consequently
\[
\boxed{\quad
\mathscr H_H(w+\alpha\delta_u)
=\mathscr H_R(\widetilde w)
+ (1-t^2)\{(1+t^2)\alpha^4
             +4t\alpha^3B+2t^2\alpha^2B^2\}.
\quad}
\tag{CY8}
\]

### The matching fourth-cumulant identity

For formal arguments define
\(\mathcal K_R(X_1,X_2,X_3,X_4)
=-\kappa_R(X_1,X_2,X_3,X_4)/2\).
The same bridge density, or direct expansion of the fourth moment,
gives
\[
\begin{split}
D_H(w+\alpha\delta_u)
={}&D_R(w)+4t\alpha\,\mathcal K_R(M_w,M_w,M_w,\sigma_v)\\
&+6t^2\alpha^2B^2+4t\alpha^3B+\alpha^4 .
\end{split}
\]
The repeated-label identities used here are
\(\mathcal K(M,M,\sigma_v,\sigma_v)=
E(M\sigma_v)^2\) and
\(\mathcal K(M,\sigma_v,\sigma_v,\sigma_v)=E(M\sigma_v)\).
Subtract the identical polynomial for \(D_R(w+t\alpha\sigma_v)\):
\[
\boxed{\quad
D_H(w+\alpha\delta_u)
=D_R(\widetilde w)
+ (1-t^2)\{(1+t^2)\alpha^4+4t\alpha^3B\}.
\quad}
\tag{CY9}
\]
In particular,
\[
\boxed{\quad
\mathscr R_H(w+\alpha\delta_u)
=\mathscr R_R(\widetilde w)
+2t^2(1-t^2)\alpha^2B^2.
\quad}
\tag{CY10}
\]
These three are exact finite identities on an arbitrary remainder
graph \(R\), which may have any number of cycles. They require identical
source laws on the two independent current experiments.

At \(t=0\), the isolated leaf contributes \(\alpha^4\) to both raw
\(D\) and \(\mathscr H\), and no remainder. At \(\alpha=0\), the
source-free leaf can enlarge a realized component but cannot create an
additional overlap: the raw quantities and effective source are
unchanged. A source-free remainder, retained repeated marks, or
\(B=0\) causes no normalization problem. Finite \(t<1\) is the proved
domain; the polynomial formulas also have their stated continuous
limits as \(t\uparrow1\), without introducing infinite couplings into
the current law.

## 3. An arbitrary cyclic core with attached trees

Let \(\Gamma\) be a finite connected core. At each core vertex attach
any finite tree, with different trees disjoint outside their root.
Every edge outside the core is then a bridge. Orient it \(u\to v\)
toward the core, and let
\[
A_e=\sum_{x\text{ on its outward side}}w_x
                  \prod_{f\in[u,x]}t_f,\qquad
B_e=E_{H\setminus T_e}(\sigma_vM_{w|H\setminus T_e}),
\tag{CY11}
\]
where \(T_e\) is the outward vertex set. This definition uses the
actual zero-field complement of the bridge cut. It is not a pinned
state. It also gives \(B_e=F_v-t_eA_e\).

Eliminating leaves toward the core produces the effective core source
\[
a_z=\sum_{x\text{ in the tree rooted at }z}w_x
                         \prod_{f\in[z,x]}t_f.
\]
All core source weights and the variance in its residual experiment
are therefore explicit. Iterating CY8--CY10 gives
\[
\begin{split}
D_H(w)&=D_\Gamma(a)
+ \sum_{e\notin E(\Gamma)}
(1-t_e^2)\{(1+t_e^2)A_e^4+4t_eA_e^3B_e\},\\
\mathscr R_H(w)&=\mathscr R_\Gamma(a)
+2\sum_{e\notin E(\Gamma)}
 t_e^2(1-t_e^2)A_e^2B_e^2 .
\end{split}
\tag{CY12}
\]
The positive first increment proves \(D_\Gamma(a)\le D_H(w)\).
The leaf update preserves every source response at each remaining
vertex, so the \(A_e,B_e\) appearing during the elimination are exactly
the original quantities CY11, independent of elimination order.
For a forest choose one root in each component; its one-vertex core
has zero remainder, recovering the previous positive bridge sum.

The same reasoning extends the predecessor's source-free subdivision
calculation to any bridge in these attached trees. If its coarse
parameter is \(q=\prod_{j=1}^\ell t_j\in(0,1)\), subdivision preserves
the whole original source spin marginal and the effective core source.
Its contribution to the raw remainder becomes
\[
2q^2 A_e^2B_e^2\sum_{j=1}^{\ell}(1-t_j^2),\qquad
1-q^2\le\sum_j(1-t_j^2)\le-2\log q.
\tag{CY13}
\]
Both sides of the cut may carry a source. On every segment the two
partial-path transfer factors cover the other segments once, giving
\(t_j^2 A_j^2B_j^2=q^2A_e^2B_e^2\). This is an exact check for
source-free degree-two insertions on an attached bridge, not an
assertion that an arbitrary cyclic edge can be removed by CY7.

## 4. A pure cycle: periodic interval activities

Assume first that \(H=C\) is a simple cycle with \(m\ge3\) vertices,
strictly positive finite couplings, and nonzero nonnegative source.
Put
\[
P=\prod_{e\in E(C)}t_e\in(0,1),\qquad
a=\frac{1-P}{1+P},\qquad b=1-a^2=\frac{4P}{(1+P)^2}.
\tag{CY14}
\]
The letter \(a\) in this section is a scalar; the effective core source
from Section 3 is restored only in Section 5.

Unroll the cycle into the infinite line, periodically repeating its
couplings and source weights. For each nonempty finite interval \(A\)
on this line, let \(c_w(A)\) be the connected sourced-plus-vacuum
activity of VR5, with ordered marks inside \(A\). Define
\[
\mathfrak b(A)=
\frac{c_w(A)}{Z_A^2}
 \prod_{e\in\partial A}(1-t_e^2),
\qquad Z_A=\prod_{e\in E(A)}\cosh J_e .
\tag{CY15}
\]
There are two distinct boundary edges on the covering line.

Every proper connected vertex subset of \(C\) has a unique interval
lift with left endpoint in one fixed period and length less than \(m\).
If \(A\) denotes this lift, complete-component factorization gives
\[
\boxed{\quad
V_C Q_{C,w}(K=\pi A)=\frac{\mathfrak b(A)}{(1+P)^2}.
\quad}
\tag{CY16}
\]
Indeed the current partition on the cycle is
\(Z_C=(1+P)\prod_{e\in C}\cosh J_e\). The complement of a proper
connected set is a path. The internal factors cancel against
\(Z_C^2\), and the two crossing edges have zero counts in both
currents, giving the two factors \(1-t_e^2\).
This is an identity for complete vertex components, not an
edge-connectivity approximation.

The value \(K=V(C)\) is excluded from CY16. A component can contain
all vertices while omitting one cycle edge; its two apparent boundary
edges in a line lift would be the same physical edge. The one-edge
closure cost cannot be squared a second time. Instead CY4 pays this
entire exceptional value:
\[
Q_{C,w}(K=V(C))\le\delta_C .
\tag{CY17}
\]

### Absolute convergence and the overlap density on the line

For an interval \(A\), unique source parity on a path gives exactly
\[
\frac{c_w(A)}{Z_A^2}
 =\sum_{x,y\in A}w_xw_y
   \prod_{e\in[x,y]}t_e
   \prod_{e\in E(A)\setminus[x,y]}t_e^2 .
\tag{CY18}
\]
For \(x=y\) the first path is empty, and the retained diagonal mark
contributes the all-even occupation term. Every summand is at most
\(w_xw_y\prod_{e\in E(A)}t_e\). Hence, with \(L=|A|\),
\[
0\le\mathfrak b(A)
\le \|w\|_\infty^2 L^2 P^{\lfloor(L-1)/m\rfloor}.
\tag{CY19}
\]
All interval sums below are absolutely convergent. Constants used to
justify limits may depend on this fixed cycle; the final comparison
constants will not.

Define the nonnegative per-period overlap density
\[
\mathfrak h=
\sum_{\substack{A\text{ finite interval}\\
                 \min A\text{ in one fixed period}}}
\ \sum_{\substack{B\text{ finite interval}\\A\cap B\ne\varnothing}}
\mathfrak b(A)\mathfrak b(B).
\tag{CY20}
\]
For fixed lengths, the number of relative placements intersecting
one interval is at most \(L_A+L_B-1\). Thus CY19 proves finiteness.

Take a free path \(T_n\) of \(n\) consecutive periods with the repeated
source. Its raw overlap is
\[
\mathscr H_{T_n}
 =\sum_{A,B\subseteq T_n,\ A\cap B\ne\varnothing}
       \mathfrak b_n(A)\mathfrak b_n(B),
\]
where an interval touching an outer endpoint has only the existing
boundary factors. Interior intervals have exactly CY15.
Each missing boundary factor changes the positive interval activity
by a bounded fixed-cycle factor, at most
\(\{\min_e(1-t_e^2)\}^{-2}\). The exponential length bound CY19 then
shows that the total contribution affected by either endpoint is
\(O(1)\): sum first over the lengths and then over left endpoints
whose distance to an endpoint is at most that length. The same bound
controls the discarded intervals beyond an endpoint in CY20.
Grouping all other first-interval left endpoints by their period gives
\[
\lim_{n\to\infty}\mathscr H_{T_n}/n=\mathfrak h.
\]
The finite forest theorem gives \(\mathscr H_{T_n}\le2D_{T_n}\).
Denote \(d=\lim D_{T_n}/n\), justified just below. Consequently
\[
\boxed{\qquad \mathfrak h\le2d.\qquad}
\tag{CY21}
\]
This uses a limit of finite positive sums. It introduces no normalized
infinite-support source-pair probability.

If two proper cycle components meet, some periodic translate of their
two interval lifts meets on the line. Their intersection indicator
is bounded above by the sum of these translated indicators. CY16,
CY20, and enlargement from lengths less than \(m\) to all finite
intervals therefore give
\[
V_C^2P(K,K'\text{ proper and intersect})
 \le\frac{\mathfrak h}{(1+P)^4}.
\]
The two exceptional full-vertex events have total probability at most
\(2\delta_C\), by CY17. Thus
\[
\boxed{\qquad
I_C\le2\delta_C+\frac{2d}{(1+P)^4V_C^2}.
\qquad}
\tag{CY22}
\]
The two component copies and their vacua are independent throughout.
The periodic translation step is a union bound, not an equality and
not a rank or covariance comparison.

### The exact transfer identity for \(V_C,D_C\)

Use the standard spin transfer matrix at each step,
\[
T_i(h)_{s,t}=\exp(J_i st+h w_i s),\qquad s,t\in\{-1,1\}.
\]
Its determinant is \(2\sinh(2J_i)>0\), independent of \(h\).
The product over one period has positive entries for real \(h\);
its two eigenvalues \(\lambda_+(h)>\lambda_-(h)>0\) are analytic near
zero. At zero the matrices have common even and odd eigenvectors, so
\(\lambda_-(0)/\lambda_+(0)=P\).
The determinant of the product is constant in \(h\), while spin flip
makes both eigenvalues even near zero. Put
\[
y(h)=\log\{\lambda_+(h)/\lambda_+(0)\}.
\]
Taking the trace of the product gives the exact normalized cycle
generating function
\[
\log E_C e^{hM_w}
=y(h)+\log(1+P e^{-2y(h)})-\log(1+P).
\tag{CY23}
\]

For the open path \(T_n\), Perron decomposition gives
\(\log E_{T_n}e^{hM}/n\to y(h)\) locally analytically near zero.
More explicitly, the positive Perron coefficient of the two boundary
vectors is nonzero at zero, remains analytic and nonzero nearby, and
the second eigenvalue ratio remains strictly below one in modulus on
a sufficiently small complex neighborhood. Boundary choices and the
last field factor contribute an analytic \(O(1)\) term. Differentiating
therefore proves
\[
v:=y''(0)=\lim V_{T_n}/n,\qquad
d:=-y^{(4)}(0)/2=\lim D_{T_n}/n.
\]
There is no interchange with a critical thermodynamic limit.
The scalar map on the right of CY23 has first derivative \(a\) and
second derivative \(b\) at \(y=0\). Since \(y\) is even,
\[
\boxed{\qquad
V_C=a v,\qquad D_C=a d-\frac32 b v^2.
\qquad}
\tag{CY24}
\]
The coefficient \(3/2\) uses \(D=-\kappa_4/2\). The subtracted term
cannot be dropped in a lower bound on \(D_C\).

For two vertices of the cycle, the complementary arc products \(A,B\)
satisfy \(AB=P\) and
\(G_C(x,y)=(A+B)/(1+P)\), including diagonal labels with
\(A=1,B=P\). Hence every pair correlation is at least
\[
\rho(P)=\frac{2\sqrt P}{1+P}.
\]
Nonnegative source weights and CY4 imply
\[
\delta_C\ge V_C/W_w^2\ge\rho(P).
\tag{CY25}
\]
Substitute CY24 into CY22 and use CY25 to pay the residual scalar
term. This yields
\[
I_C\le
\left\{2+\frac{2}{(1+P)^3(1-P)}
 +\frac{6\sqrt P}{(1+P)^2(1-P)^3}\right\}\delta_C.
\tag{CY26}
\]
For \(0<P\le1/64\), the second term is at most 2 because
\((1+P)^3(1-P)\ge1\), and the last is at most
\((3/4)(64/63)^3<1\). The bracket is therefore less than 5.
For \(P\ge1/64\), CY25 directly gives
\(\delta_C\ge16/65\), so \(I_C\le1\le(65/16)\delta_C<5\delta_C\).
We have proved, uniformly for every finite heterogeneous cycle,
\[
\boxed{\qquad I_C\le5\delta_C,\qquad
 \mathscr R_C\le4D_C.\qquad}
\tag{CY27}
\]

## 5. All unicyclic graphs, with arbitrary attached trees

The following two-cut cover was first supplied in the newly read
Ising 3.3.6 manuscript
[batch12-linear-unicyclic-budget.md, UC15--UC16](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-linear-unicyclic-budget.md),
Git blob 0b4aa752c342d406f7fbbfcd3b9e545324a1389d.
Its object is a positive linear observation budget, distinct from
the original current overlap here. Only the explicitly reconstructed
cover below is adopted from that manuscript.

Assign length \(\ell_e=-\log t_e>0\) to each cycle edge and total
length \(L=-\log P\). Choose two edges so that every arc containing
both complete chosen edges has length at least \(L/2\). If an edge
has length at least \(L/2\), choose it twice. Otherwise choose a point
and its antipode on the weighted circle, both away from vertices,
and take their containing edges. These are distinct: an edge shorter
than \(L/2\) cannot contain antipodes. The two gaps avoiding both
edges have length at most \(L/2\). The complement of an arc containing
both entire edges lies in one such gap, proving the requirement.

Let \(T_1,T_2\) be the two spanning trees formed by the cuts, retaining
every attached tree and every original source vertex. For cycle
vertices \(x,y\), write their two arc products as \(A,B\).
If the cuts lie in opposite arcs, the two tree correlations sum to
\(A+B\). If they lie in the same arc, that arc has length at least
\(L/2\), hence its product is at most the other arc product. Both
tree correlations equal the larger product. Diagonal labels give
\(1\le2/(1+P)\). Multiplying by unchanged attached-tree path factors,
or using the unchanged free marginal when both vertices are in the
same attached tree, proves
\[
G_H(x,y)\le
\frac{G_{T_1}(x,y)+G_{T_2}(x,y)}{1+P}.
\tag{CY28}
\]
This is entrywise, not a Loewner statement.

For an attached bridge \(e\), its outward response \(A_e\) is identical
in all three models. Apply CY28 to the remainder graph obtained by
deleting its whole outward tree, with its original restricted source.
It remains unicyclic with the same cycle and cuts. Therefore
\[
B_e^H\le(B_e^{T_1}+B_e^{T_2})/(1+P).
\]
It is essential to apply the cover on this actual remainder: simply
subtracting \(t_eA_e\) from the full-response cover would leave an
extra positive term.

Write \(r_e=2t_e^2(1-t_e^2)A_e^2B_e^2\). The square inequality gives
\[
\sum_{e\notin C}r_e^H
\le\frac2{(1+P)^2}
 \left(\sum_{e\notin C}r_e^{T_1}
       +\sum_{e\notin C}r_e^{T_2}\right)
\le\frac2{(1+P)^2}(D_{T_1}(w)+D_{T_2}(w))
\le\frac4{(1+P)^2}D_H(w).
\tag{CY29}
\]
The middle step enlarges each sum to all nonnegative forest edge
terms and uses VR21. The last step is CY5 on the same original
source and before normalization. It is not a comparison of current
events or variances.

Apply CY12 with the cycle as core and its effective source \(a_z\).
If that source is nonzero, CY27 gives
\(\mathscr R_C(a)\le4D_C(a)\le4D_H(w)\). A zero effective source is
handled at the raw level. Adding CY29 yields the sharper displayed
version of CY1 on a connected unicyclic graph:
\[
\boxed{\qquad
\mathscr R_H(w)
\le\left(4+\frac4{(1+P)^2}\right)D_H(w),\qquad
I_H\le\left(5+\frac4{(1+P)^2}\right)\delta_H\le9\delta_H .
\qquad}
\tag{CY30}
\]
Zero-coupling cycle edges instead leave a forest, with the old
constant at most 2. For disconnected graphs, cumulants add, and a
single original component belongs to connected graph component \(j\)
with probability \(V_j/V\). Two components can intersect only in the
same graph component. Thus
\(D_H=\sum_jD_j\) and
\(\mathscr H_H=\sum_j\mathscr H_j\).
No factor in the number of graph components is lost. Components
with zero source contribute zero. This proves CY1--CY2 in their
entire stated scope.

## 6. A separate bound for an arbitrary fixed cyclic core

The leaf identities also give a useful theorem permitting several
cycles in the core. Let \(\Gamma\) be any finite positive-connected
core, with arbitrary attached trees as in Section 3. Put
\[
\rho_\Gamma=\min_{x,y\in\Gamma}G_\Gamma(x,y)>0,\qquad
\gamma_\Gamma=\min_{x_1,\ldots,x_4\in\Gamma}
\mathcal K_\Gamma(x_1,x_2,x_3,x_4).
\]
All repeated formal quartets occur in the minimum. Pinned GHS gives
\[
\rho_\Gamma^3\le\gamma_\Gamma\le\rho_\Gamma^2\le\rho_\Gamma\le1.
\tag{CY31}
\]
Positivity of \(\rho_\Gamma\) follows by retaining a positive path
between each pair and using GKS and its strictly positive path product.
For completeness, condition on \(\sigma_x=+1\). Every remaining site
field is a nonnegative incident coupling. The exact conditional
third cumulant is
\[
\kappa_{3,x}^+(\sigma_a,\sigma_b,\sigma_c)
 =U_4(x,a,b,c)+2G_{xa}G_{xb}G_{xc}\le0.
\]
For repeated remaining spins its sign follows from
\(\kappa_3(\sigma_a,\sigma_a,\sigma_b)
=-2E\sigma_a\,\operatorname{Cov}(\sigma_a,\sigma_b)\le0\);
a pinned constant has zero cumulant. This proves the lower bound
in CY31. The upper bound follows by choosing
\((x_1,x_2,x_3,x_4)=(x,x,y,y)\) at a minimum correlation, since
\(\mathcal K(x,x,y,y)=G(x,y)^2\).

Identify every core vertex to a single root, remove the resulting
core loops, and sum their source weights at that root. The resulting
graph \(T\) is a genuine tree with all the original attached edges.
It is a comparison graph; no infinite-coupling current law is used.
For all original vertices, with quotient map \(\pi\),
\[
G_H(x,y)\le G_T(\pi x,\pi y),\qquad
G_H(x,y)\ge\rho_\Gamma G_T(\pi x,\pi y).
\]
Within one attached tree the correlations are unchanged; between
different roots they are the common path factors multiplied by the
core correlation.

The corresponding fourth-kernel lower comparison is
\[
\mathcal K_H(x_1,x_2,x_3,x_4)
\ge\gamma_\Gamma\,
\mathcal K_T(\pi x_1,\pi x_2,\pi x_3,\pi x_4).
\tag{CY32}
\]
Here is a complete bridge reduction. Across any bridge \(uv\) of
parameter \(t\), with sides \(L,R\), the zero-field density relative
to their product is \(1+t\sigma_u\sigma_v\). Four formal positions
split as follows:
\[
\begin{array}{ll}
4+0:&\mathcal K_H=\mathcal K_L,\\
3+1:&\mathcal K_H(a,b,c,d)
 =tG_R(v,d)\mathcal K_L(a,b,c,u),\\
2+2:&\mathcal K_H(a,b,c,d)
 =t^2G_L(a,u)G_L(b,u)G_R(c,v)G_R(d,v).
\end{array}
\]
The first follows by integrating the unused side, the second by
factoring all four moment terms, and in the third the within-side
pair product cancels the four-spin moment while the two cross
pair products agree. Repetitions are retained.

If an outward subtree contains at least two formal positions, the
three displayed cases prove CY32: the kernel on that subtree is
unchanged and nonnegative, and each changed two-point factor loses
at most \(\rho_\Gamma\). The worst loss is \(\rho_\Gamma^2\),
which is at least \(\gamma_\Gamma\). Otherwise each outward subtree
contains at most one position. Move each such position to its core
root along its unique path, using the \(1+3\) case. The extracted
path factors are common to both models; the paths cannot share an
outward edge carrying two formal positions. The remaining core
kernel is at least \(\gamma_\Gamma\), whereas the four labels at
the identified root have kernel one. This completes CY32.
Write \((\pi_*w)_y=\sum_{x:\pi x=y}w_x\). Smearing the same
nonnegative original source gives
\(D_T(\pi_*w)\le\gamma_\Gamma^{-1}D_H(w)\).

There is also an unnormalized overlap upper comparison
\(\mathscr H_H\le\mathscr H_T\). To see it without a current coupling,
use CY8 iteratively in both graphs. Their outward \(A_e\) agree and
their inward \(B_e\) satisfy \(B_e^H\le B_e^T\) by the two-point
comparison on the actual remainder. The CY8 increment is
nondecreasing in \(B_e\). At the residual core,
\[
\mathscr H_\Gamma(a)\le V_\Gamma(a)^2
\le\left(\sum_za_z\right)^4
=\mathscr H_{\{\text{one root}\}} .
\]
The same statement is literal when \(a=0\). Sum the increments and
then use the forest theorem on \(T\) to obtain
\[
\boxed{\qquad
I_H\le2\gamma_\Gamma^{-1}\delta_H
\le2\rho_\Gamma^{-3}\delta_H .
\qquad}
\tag{CY33}
\]
This constant is independent of all attached trees and their source
supports, although it depends on the core. A singleton core has
\(\rho=\gamma=1\). A disconnected core is handled componentwise
when the attached construction is disconnected; taking a zero
minimum correlation across unrelated components is unnecessary.
For a connected graph with cycles, its nonempty leaf-pruned core
fits this construction, including bridges that connect different
cyclic blocks inside the core.

CY33 is not a uniform bound for critical cubic boxes. Taking the
whole box or its leaf-pruned core leaves an uncontrolled,
scale-dependent \(\rho_\Gamma^{-3}\). The source remains the original
one on \(H\); its effective source on \(\Gamma\) and its identified
source on \(T\) are explicitly comparison objects.

## 7. Limits of the method, failed shortcuts, and source record

The point at which the length-independent theorem uses a single cycle
is exact: every proper component is a path interval, its complement is
a forest, and the cycle partition correction is one scalar \(1+P\).
With two or more independent cycles, proper components can themselves
contain cycles, different lifts can have branching, and a single
two-by-two periodic trace no longer expresses the correction. The
two-cut cover also gives no stated bounded-size cover for a genuine
cubic graph. Extending CY1 by repeating its constant once per cycle
would lose scale control and is not claimed.

The following tempting shortcuts were deliberately not used:

* The probability that all cycle edges are occupied is not the
  probability that the marked component contains all cycle vertices.
  The latter can have one missing edge. CY17 handles the complete
  vertex event directly by the already proved deletion formula.
* A two-cut bound on the full response cannot simply be followed by
  subtraction of the outward bridge response. CY29 applies it on
  the true bridge complement, which pays the required constant.
* The scalar fourth-order correction in CY24 is negative. Treating
  \(D_C\) as \(a d\) would reverse a necessary estimate. CY25 is the
  separate Ising source input paying this correction.
* Neither CY5 nor the component projection proves normalized
  current-overlap monotonicity under arbitrary edge additions.
  Both comparison variances remain visible, and all assembly
  comparisons of \(D,\mathscr H,\mathscr R\) are unnormalized.

Actual reading and adoption boundaries:

1. The repository guide, this unit's ENTRY, full problem and input
   README were read completely. The full frozen VR manuscript and
   its non-author review were read. An initially truncated combined
   return was completed by two separate full VR reads. The present
   text changes neither predecessor nor other unit.
2. DG Sections 1--2 through DG8 were personally read to check the
   exact source law, deletion identity and its Jensen consequence.
   The source-erasure estimates later in DG are not premises here.
3. Defect's full signed-energy-product manuscript at the pinned
   blob above was read, and equations (2)--(16) were independently
   reconstructed. Only finite positive fourth monotonicity enters
   CY29. Its claimed current phase identity, infinite signed-state
   uniqueness, separate review and full external ancestry were not
   adopted as premises in this task.
4. Ising 3.3.6's full unicyclic-budget manuscript at the pinned blob
   above was read. Its two-cut cover is credited and fully reproved
   here. Its positive-observation optimization, logistic channel,
   forest energy theorem and their ancestry are not premises of
   this current-overlap argument. Its original status on that
   snapshot was review pending. The leaf projection, periodic
   interval activity comparison and CY1 are separate derivations.
5. The locally available full Ising 3.3.1 pinned-GHS manuscript was
   read to check the conditional-third-cumulant identity, already
   credited by this unit's field-screening and wired-response notes.
   The actually read local file has 17,300 bytes, 227 LF, and Git blob
   556e85d3ce8b1904e70ab4b2cc3ee62e90192c72; its content is not
   silently identified with a different earlier pinned version.
   The exact elementary pin argument is reproduced in CY31;
   none of its critical macroscopic estimates is adopted here.
6. Two targeted public searches for a four-point lower/current
   comparison produced no theorem used in this proof. This is not
   evidence that the present inequalities are historically new.
   No new full primary-paper audit is claimed.

No simulation, numerical scan, old checker rerun, or critical exponent
fit is a mathematical premise. The transfer calculation and all leaf
coefficients are analytic. The finite open-path limit is justified
by positive transfer matrices and an absolutely summable interval
expansion. There is no construction of an infinite random deleted
graph or exchange of the original source-scale and outer-volume
limits. The complete original conformal-limit problem remains open.

