# Baseline stopping-law deletion need not decrease during cooling

2026-10-08 UTC. Ising 3.3.5 continuation. Author: `peer_survey_a`.
This is a new finite-graph obstruction, with an explicit analytic proof and
separate exact spin/flow calibration. It has passed a complete independent
[nonauthor review](review-baseline-cooling-nonmonotonicity.md).

The original four-source stopping law is kept at its baseline coupling. On an
eight-vertex induced subgraph of the cubic lattice, cooling a source-free
three-edge window makes the averaged two-point deletion loss **strictly
increase at every finite cooling time**. All baseline couplings may equal the
actual cubic critical coupling. This rules out a coefficient-one monotonicity
shortcut for the baseline-law transport interface. It neither disproves a
theorem restricted to the full critical lattice nor supplies a source-scale
lower bound for its fourth deficit.

## 1. Fixed source and geometry

Let the vertices be
\[
\begin{aligned}
x_0&=(0,0,0),&x_1&=(1,0,0),&x_2&=(1,1,0),&x_3&=(0,1,0),\\
a_1&=(-1,0,0),&a_2&=(0,-1,0),&a_3&=(0,0,1),&a_4&=(0,0,-1).
\end{aligned}
\tag{BC1}
\]
Take the induced nearest-neighbor graph. Its edges are the square
\(e_j=x_jx_{j+1}\), with indices modulo four, and the four spokes
\(s_i=x_0a_i\). There are no additional nearest-neighbor pairs in this vertex
set. The degree of \(x_0\) is six. All other degrees are at most two.

Use zero field and free boundary. Every edge initially has physical coupling
\(J>0\), with \(t=\tanh J\in(0,1)\). The four source observables are the
distinct spins \(M_i=\sigma_{a_i}\); arbitrary fixed positive coefficients
can multiply them without changing the normalized record law. The source
weights and labels do not change during cooling.

Conditionally on \(\sigma_{x_0}\), the four leaves are independent with
conditional means \(t\sigma_{x_0}\). Summing their spins therefore gives
\[
-\kappa(M_1,M_2,M_3,M_4)=2t^4.
\tag{BC2}
\]
The square is attached through a single articulation vertex and changes no
moment of the four leaves. In particular (BC2) remains unchanged under all
the square-edge changes below. The original normalized charged law is
nondegenerate; its fourth-deficit denominator has not been replaced by a
different experiment.

## 2. Exact original charge-stopping law

Use the defect unit's finite residue representation and stopping rule,
at the immutable source pin
`859a3c951396457ab5c9139b4f4fe0d29161fcdc`:

* [charge-stopping core, (1)–(3)](../../critical-3d-ising-conformal-limit-defect/work/charge-stopping-core.md);
* [four-charge flow](../../critical-3d-ising-conformal-limit-defect/work/four-charge-flow.md).

The residue \(r_e\in\mathbb Z/4\mathbb Z\) has divergence \(-p\), where
\(p=\sum_i\mathbf1_{a_i}\), and edge degree
\[
h(0)=0,\qquad h(1)=h(3)=1,\qquad h(2)=2.
\]
Orient the square \(x_0\to x_1\to x_2\to x_3\to x_0\), and each spoke
\(x_0\to a_i\). The source constraint forces every spoke residue to be one.
Every square residue must equal one common \(c\in\{0,1,2,3\}\). Consequently
there are exactly four admissible complete residues, with unnormalized
weights \(t^4t^{4h(c)}\). The normalized baseline law is
\[
\zeta_0(c)=\frac{t^{4h(c)}}{(1+t^4)^2},\qquad
p_0:=\zeta_0(c=0)=\frac1{(1+t^4)^2}.
\tag{BC3}
\]
Equivalently the square sector is the ordinary double-vacuum parity law.
The source factor \(t^4\) cancels against the exact charged normalizer
\(t^4(1+t^4)^2\), in agreement with (BC2) and
\(\mathcal A_G=(-\kappa/2)\Psi_0(G)\).

Here is one fully specified legal stopping policy. Order the vertices as
\[
a_1,x_0,x_1,x_2,x_3,a_2,a_3,a_4.
\]
At \(x_0\), order incident edges as
\[
s_1,e_0,s_2,s_3,s_4,e_3.
\]
At \(x_1,x_2,x_3\), use the incoming square edge before the outgoing square
edge. Each leaf has its unique incident edge. Starting from no queries,
at each step choose the first vertex with nonzero
\(q=p+\operatorname{div}(r|_F)\pmod4\), reveal its first unqueried incident
edge, and stop exactly when \(q=0\). Thus no unqueried value is used in the
choice or termination test.

The first two queries are always \(s_1\) and \(e_0\). If \(c=0\), the
algorithm subsequently queries \(s_2,s_3,s_4\) and stops. If \(c\ne0\),
every spoke is necessary to cancel its leaf charge, and every square edge
is necessary: a nonempty proper subset of a nonzero constant circulation
has nonzero boundary. Hence the complete queried set is exactly
\[
F(c)=
\begin{cases}
F_0=\{s_1,s_2,s_3,s_4,e_0\},&c=0,\\
E(G),&c\ne0.
\end{cases}
\tag{BC4}
\]
In particular the first branch retains the queried **zero** on \(e_0\).
Its remaining graph is the three-edge path from \(x_1\) to \(x_0\);
the other branch has no remaining interaction edge. Both are actual
unrestricted vacuum remainders of the displayed stopping rule.

## 3. Cooling with the record law frozen at its baseline

Cool exactly
\[
W=\{e_1,e_2,e_3\},\qquad
t_e(u)=te^{-u}\quad(e\in W),\qquad u\ge0,
\tag{BC5}
\]
and leave the four spokes and \(e_0\) unchanged. The window has no source
vertex. Its physical couplings are \(\operatorname{arctanh}(te^{-u})\), so
all couplings remain nonnegative and no larger than their baseline value.
In particular the whole example is critically dominated when
\(J=\beta_c\).

Write \(G_u\) for the full graph's two-point function and \(G_{u,F}\) for
the graph with the original record's queried edges deleted. Put
\(b_u=t^3e^{-3u}\). The two complementary paths on the square give
\[
G_u(x_0,x_1)=\frac{t+b_u}{1+tb_u},\qquad
G_{u,F_0}(x_0,x_1)=b_u,\qquad
G_{u,E(G)}(x_0,x_1)=0.
\tag{BC6}
\]
These follow either by the even-subgraph expansion or by summing the two
internal path spins. Therefore the precise baseline-law transport object is
\[
\boxed{
\overline D(u)
:=E_{\zeta_0}\bigl[G_u(x_0,x_1)-G_{u,F}(x_0,x_1)\bigr]
=\frac{t+b_u}{1+tb_u}-p_0b_u.
}
\tag{BC7}
\]
The weights in (BC7) are (BC3), held fixed. The matching cooled record law
would instead have \(\zeta_u(c=0)=(1+tb_u)^{-2}\); it is not substituted.

Differentiating the rational expression yields
\[
\overline D'(u)
=3b_u\left[p_0-\frac{1-t^2}{(1+tb_u)^2}\right],\qquad
\boxed{\overline D'(0)=\frac{3t^5}{(1+t^4)^2}>0.}
\tag{BC8}
\]
In fact the sign holds for every finite \(u\). Indeed
\[
p_0-(1-t^2)
=\frac{t^2\bigl[(1-t^2)^2+t^4(1-t^2+t^4)\bigr]}{(1+t^4)^2}>0,
\]
whereas \((1-t^2)/(1+tb_u)^2\le1-t^2\). Since \(b_u>0\),
\[
\boxed{\overline D(u)>\overline D(0)\quad\text{for every }u>0.}
\tag{BC9}
\]
For an additional closed check,
\[
\overline D(0)=\frac{t(1+t^4+t^6)}{(1+t^4)^2},\qquad
\lim_{u\to\infty}\overline D(u)=t,
\]
\[
t-\overline D(0)
=\frac{t^5(1-t^2+t^4)}{(1+t^4)^2}>0.
\tag{BC10}
\]
The strict amplification thus occurs in the actual baseline average, not
only at an adversarially chosen deterministic deletion.

## 4. Exact finite calibration and scope

The companion `check/baseline-cooling-nonmonotonicity.py` uses only standard
library exact rational arithmetic. It independently checks the induced
cubic geometry, enumerates all \(4^8\) candidate residue configurations,
implements the complete adaptive query rule, and obtains precisely the four
states and two queried sets in (BC3)–(BC4). It also sums all \(2^8\) spin
configurations in the full graph and each actual deleted graph, and computes
their tangent-cooling derivatives by differentiating the normalized
high-temperature spin weights. At \(t=1/5\), the independent calculation is
\[
\overline D(0)=\frac{78255}{391876},\qquad
\overline D'(0)=\frac{375}{391876},
\tag{BC11}
\]
as required by (BC8)–(BC10). The full finite output is retained in
`check/baseline-cooling-nonmonotonicity.json`. This calculation checks the
implementation of the original law and the exact rational identity; the
proof for \(t=\tanh\beta_c\), without any numerical value for \(\beta_c\),
is the analytic argument above.

This example invalidates the proposed general inequality
\(E_{\zeta_0}(G_u-G_{u,F})\le E_{\zeta_0}(G_0-G_{0,F})\), including when
all baseline edges have the same critical coupling on an induced cubic
graph, the four marks are distinct, and the cooling window is source-free.
The tested pair has both endpoints in \(V(W)\), as in the matrix interface
of the defect unit's
[cavity theorem, CV25](../../critical-3d-ising-conformal-limit-defect/work/cavity-retained-compensation.md).

The graph has an articulation and a neutral square. It is not the full
critical lattice, and its finite window is not the prescribed sequence of
macroscopic thermal collars. Its fourth source deficit is constant during
cooling by (BC2). This neutral contribution is consistent with the defect
unit's existing articulation/entropy cancellation mechanism; no positive
fourth response is inferred. The example also does **not** disprove
monotonicity of every squared-correlation loss or of an integrated retained
\(\Gamma\) budget. Nor does it prove that the existing
\(\exp(CuR^2)\) transport envelope is sharp. It only prevents replacing
that envelope by coefficient-one contraction on the basis of ferromagnetic
order, clock comparison, and the baseline stopping-law structure alone.

## 5. Deferred exploratory branch

A separate possible route concerned deleting a genuine double-vacuum root
component. The tentative coefficient-one triangle bound for three vertices
in the same double-vacuum component was rejected before adoption: on a
three-cycle at small tangent \(t\), the one-odd-loop sector contributes
\(2t^3+O(t^4)\), whereas the product of its three spin correlations is
\(t^3+O(t^4)\). This graph is only a diagnostic for that proposed general
inequality. No coefficient-two replacement or new root-information theorem
is claimed or used in the proof above.

The mathematical inputs actually used here are the fixed-source finite
residue/stopping representation at the named repository pin, elementary
spin summation, and the displayed finite proof. A brief original-literature
search about possible double-vacuum three-point bounds supplied no theorem
used by this manuscript. There is no new literature-priority claim.
