# Local plaquette parity repair on the full cubic lattice

**Unit:** Ising 3.3.8. **Batch:** 43.
**Mathematical author:** /root/global_route.
**Scope-check suggestions:** /root; not counted as an independent reviewer.
**Status:** complete author candidate; full nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

For a finite deleted edge set of the full cubic lattice, every label with
positive actual vacuum weight has a parity repair in one fixed, explicitly
bounded neighborhood. This localizes feasibility, and gives an upper bound
on the global geometric certificate through full masses of boundary-touching
FK clusters. It does not localize the global cost infimum: a positive-probability
full-lattice example below has global cost zero and local cost two.

**Formation:** /root/global_route formed the plaquette restriction argument,
the explicit filling proof, the linear support description, the wiring bounds,
and the strict positive-probability example below. /root requested the scope
check distinguishing local feasibility from localization of the global infimum,
and requested that full masses of touched clusters remain explicit. No result
from the separately forming moment-budget batch is used here.

The starting object is the global geometric parity-repair certificate of
[GR42](geometric-parity-repair-response-batch-42.md), with its original
finite-deletion law and [complete nonauthor review](../msg/review-geometric-parity-repair-response-batch-42.md).
The new lattice theorem is deterministic and is proved here without a
homology theorem or a new external source premise.

## 1. Definitions and exact scope

Let \(E\) be the set of all unoriented nearest-neighbor edges of \(\mathbb Z^3\).
Let \(K\subset E\) be finite and let \(H=E\setminus K\); all vertices are retained.
All sums of finite edge or plaquette sets in Sections 1--4 are over
\(\mathbb F_2\), so addition is symmetric difference.

For a finite edge set \(F\), \(\partial_1F\) is its set of odd-degree vertices.
For a finite collection \(S\) of unit coordinate plaquettes, \(\partial_2S\)
is the symmetric difference of their four-edge boundaries. Thus
\(\partial_1\partial_2S=\varnothing\).

Define the following fixed finite sets, depending only on \(K\):

\[
\begin{split}
\mathscr Q(K)&=\{Q:\ Q\text{ is a unit coordinate plaquette and }
                         \partial_2\{Q\}\cap K\ne\varnothing\},\\
P(K)&=\bigcup_{Q\in\mathscr Q(K)}(\partial_2\{Q\}\setminus K),\\
T(K)&=V(P(K)).
\end{split} \tag{LP1}
\]

In particular \(P(K)\subset H\). An edge of the cubic lattice belongs to exactly
four unit coordinate plaquettes. Each plaquette in \(\mathscr Q(K)\) has at most
three edges outside \(K\). Consequently

\[
|\mathscr Q(K)|\le4|K|,\qquad |P(K)|\le12|K|,\qquad
T(K)\subset V(K)+B_1^{\ell^1}. \tag{LP2}
\]

For the last inclusion, a vertex of a unit plaquette lies at graph distance at
most one from at least one endpoint of any specified boundary edge of that
plaquette. These statements also include \(K=\varnothing\), when all three
sets in (LP1) are empty.

A label \(B\subset K\) is **feasible** when a finite \(F_0\subset H\) exists with
\(\partial_1F_0=\partial_1B\). This condition is equivalent to requiring that
every deterministic connected component of \(H\) contains an even number of
vertices of \(\partial_1B\). Necessity follows by summing degrees in a component;
sufficiency follows by pairing the finitely many marked vertices in each
component and taking the symmetric difference of finitely many finite paths.

The theorem below localizes the existence of a feasible repair. It does not
claim that a global minimum-cost repair can be chosen in \(P(K)\).

## 2. Explicit finite plaquette filling

**Lemma 1 (coordinate contraction).** Every finite edge set \(C\subset E\)
with \(\partial_1C=\varnothing\) is \(\partial_2S\) for some finite set \(S\)
of unit coordinate plaquettes.

**Proof.** The assertion is immediate for \(C=\varnothing\). Otherwise let
\(m\) be the smallest third coordinate among all endpoints of edges of \(C\).
For each edge \(e\in C\) parallel to the first or second coordinate axis, at
height \(k>m\), take the vertical stack of \(k-m\) unit plaquettes between \(e\)
and its translate \(e_m\) in the plane \(x_3=m\). The boundary of this stack
consists of \(e\), \(e_m\), and the two vertical sides: all internal horizontal
edges occur twice and cancel. Let \(S_3\) be the symmetric difference of these
finitely many stacks and put

\[
C_3=C\mathbin\triangle\partial_2S_3.
\]

Every horizontal edge above \(x_3=m\) has now canceled. The only new horizontal
edges lie in that plane; the other remaining edges, if any, are vertical.
No edge below the plane has been introduced. Also
\(\partial_1C_3=\varnothing\).

Suppose a vertical edge remained. In a column containing one, choose a remaining
vertical edge with highest upper endpoint. That endpoint lies above \(x_3=m\).
There is no horizontal edge there, and there is no vertical edge above it by
the choice. It therefore has degree one in \(C_3\), contradicting
\(\partial_1C_3=\varnothing\). Thus \(C_3\) lies entirely in the plane
\(x_3=m\).

If \(C_3\ne\varnothing\), let \(n\) be the smallest second coordinate among its
edge endpoints. For every edge of \(C_3\) parallel to the first axis, at second
coordinate \(j>n\), take the stack of \(j-n\) unit plaquettes in the plane
\(x_3=m\) between that edge and its translate to the line
\(x_2=n,x_3=m\). Let \(S_2\) be the symmetric difference of these stacks.
The same cancellation argument shows that
\(C_2=C_3\mathbin\triangle\partial_2S_2\) has all first-axis edges on this
line. Any remaining second-axis edge would have a highest endpoint with degree
one above the line, so no such edge remains.

The finite even graph \(C_2\) lies in a copy of the integer line. A nonempty
finite edge subset of that line has an endpoint of degree one; hence
\(C_2=\varnothing\). If \(C_3=\varnothing\), simply take \(S_2=\varnothing\).
We have proved \(C=\partial_2(S_3\mathbin\triangle S_2)\), with a finite
plaquette set, as claimed. \(\square\)

The size and diameter of this auxiliary filling have not been bounded. Neither
quantity will enter the repair theorem: the proof will retain only plaquettes
touching the already fixed finite deletion set.

## 3. One fixed local repair graph for every feasible label

**Theorem 2 (local feasibility).** For every feasible \(B\subset K\), there is
a finite \(F\subset P(K)\) such that

\[
\partial_1F=\partial_1B,\qquad |F|\le12|K|,\qquad
V(F)\subset V(K)+B_1^{\ell^1}. \tag{LP3}
\]

**Proof.** Choose a finite feasible \(F_0\subset H\). Then
\(C=B\mathbin\triangle F_0\) is a finite even edge set, so Lemma 1 gives a
finite plaquette set \(S\) with \(\partial_2S=C\).
Keep only the plaquettes touching \(K\):

\[
S_K=S\cap\mathscr Q(K),\qquad C'=\partial_2S_K.
\]

Every discarded plaquette has boundary disjoint from \(K\). Thus restricting
edge chains to \(K\) gives
\(C'\cap K=C\cap K=B\), since \(F_0\cap K=\varnothing\).
Set \(F=C'\setminus K\). Each edge of \(F\) lies in \(P(K)\), and
\(C'=B\mathbin\triangle F\) is even. Therefore
\(\partial_1F=\partial_1B\). The remaining conclusions follow from (LP2).
\(\square\)

The argument preserves the complete edge label \(B\) on \(K\), not merely its
vertex boundary. It applies also to nonempty even labels \(B\) with
\(\partial_1B=\varnothing\), and to finite \(K\) that disconnect \(H\) or isolate
vertices. No assumption that \(H\) is connected is made.

For a finite or countable graph \(G\), write
\(\operatorname{im}\partial_G^{\rm fin}\) for boundaries of its finite edge sets.
The precise equality of feasible source sets is

\[
\operatorname{im}\partial_K\ \cap\
\operatorname{im}\partial_H^{\rm fin}
=
\operatorname{im}\partial_K\ \cap\
\operatorname{im}\partial_{P(K)}. \tag{LP4}
\]

The intersections are essential: \(\operatorname{im}\partial_{P(K)}\) by itself
usually contains source sets involving vertices outside \(V(K)\).

### 3.1. Finite linear description and a simultaneous selector

Define the finite linear map

\[
d_K:\mathbb F_2^{\mathscr Q(K)}\longrightarrow\mathbb F_2^K,\qquad
d_K(S)=(\partial_2S)\cap K. \tag{LP5}
\]

Then the complete set of feasible labels is exactly

\[
\mathcal B_K^{\rm feas}=\operatorname{im}d_K. \tag{LP6}
\]

Theorem 2's proof gives containment from left to right. Conversely, if
\(B=d_K(S)\), the set \((\partial_2S)\setminus K\subset P(K)\) has boundary
\(\partial_1B\), so \(B\) is feasible.

Fix deterministic orders of \(K\) and \(\mathscr Q(K)\). Finite Gaussian
elimination over \(\mathbb F_2\), with pivots selected in those orders, gives a
linear right inverse \(s_K:\operatorname{im}d_K\to\mathbb F_2^{\mathscr Q(K)}\)
of \(d_K\). Define, simultaneously for every feasible label,

\[
F_K(B)=(\partial_2s_K(B))\setminus K. \tag{LP7}
\]

It is a deterministic function of \(K,B\), before choosing the FK configuration
or source weights; it has all the properties in (LP3), and it respects symmetric
differences. The latter holds because restriction to \(H\), like the boundary
maps and the chosen section, is linear. This construction asserts neither
minimal edge count nor minimal source-mass cost.

## 4. The original finite-deletion law

For the probability statements below use the original finite critical coupling
\(\beta=\beta_c>0\), and put \(t=\tanh\beta\). Let \(\phi_H\) be the free
infinite-volume FK-Ising measure on \(H\), with its free-box construction as in
GR42. The preceding deterministic statements do not depend on the coupling.
For a finite even vertex set \(A\), let \(I_A\) be the event that each FK cluster
contains an even number of marks from \(A\), and set \(g_A=\phi_H(I_A)\).

The feasibility criterion above agrees with \(g_A>0\). Indeed, any finite
parity repair \(F\) has a positive all-open probability, at least \(t^{|F|}\),
and its opening implies \(I_A\). Conversely, any configuration in \(I_A\)
contains finitely many finite paths pairing the finitely many marks within its
clusters. Their symmetric difference is a finite parity repair in \(H\).
This argument allows infinite FK clusters.

Adopt the exact finite-deletion density and vacuum-restriction law from batch 42:

\[
D_K=\sum_{B\subset K}t^{|B|}I_{\partial_1B},\quad
Z_K=\phi_H(D_K),\quad
q_K(B)=\frac{t^{|B|}g_{\partial_1B}}{Z_K}. \tag{LP8}
\]

Thus

\[
\operatorname{supp}q_K=\mathcal B_K^{\rm feas}
=\operatorname{im}d_K. \tag{LP9}
\]

All positive-probability labels of the actual vacuum restriction, including
empty and even labels, are represented by this one fixed finite plaquette map.
There is no replacement of \(q_K\) by a selected event or a uniform label law.

The vacuum-restriction law used here is the GR42 identity (LP8), including its
proof through the earlier finite-deletion work. The plaquette theorem and its
support consequence are new deterministic deductions, not a new derivation of
the random-current restriction identity. The response and original-history
inputs adopted later are identified separately in Sections 5 and 8.

## 5. Legal upper bounds for the global repair certificate

Let \(w:\mathbb Z^3\to[0,\infty)\) have finite total mass \(W=\sum_xw_x\).
For \(\omega\) on \(H\), let

\[
M_w(C)=\sum_{x\in C}w_x,\qquad
S_H(\omega;w)=\sum_{C\in\mathcal C_H(\omega)}M_w(C)^2.
\]

As in GR42, write \(V_E(w)=\phi_E(S_E(\,\cdot\,;w))\), let
\(\psi_K=(D_K/Z_K)\phi_H\) be the restriction of the original full FK law to
\(H\), and define the actual response by

\[
R_K(w)=\psi_K(S_H)-\phi_H(S_H)
=\frac{\operatorname{Cov}_{\phi_H}(S_H,D_K)}{Z_K}.
\]

For a finite \(F\subset H\), write
\(\delta_F S_H(\omega;w)=S_H(\omega\cup F;w)-S_H(\omega;w)\).
Opening edges only merges clusters, so
\(0\le\delta_FS_H\le W^2\), and \(\delta_FS_H\le\delta_{F'}S_H\) whenever
\(F\subset F'\).

For a feasible label \(B\) with \(A=\partial_1B\), distinguish three objects:

\[
\begin{split}
\mathfrak g_A^H(\omega;w)
 &=\inf_{\substack{F\subset H\ {\rm finite}\\\partial_1F=A}}
                       \delta_FS_H(\omega;w),\\
\mathfrak g_{A;P(K)}^H(\omega;w)
 &=\min_{\substack{F\subset P(K)\\\partial_1F=A}}
                       \delta_FS_H(\omega;w),\\
\mathcal W_K(\omega;w)&=\delta_{P(K)}S_H(\omega;w).
\end{split} \tag{LP10}
\]

The local feasible set is nonempty by Theorem 2. For infeasible labels use the
batch-42 convention \(\mathfrak g_A^H=0\); no local minimum is needed for them.
For every feasible label, pointwise,

\[
0\le\mathfrak g_A^H
\le\mathfrak g_{A;P(K)}^H
\le\delta_{F_K(B)}S_H
\le\mathcal W_K
\le W^2. \tag{LP11}
\]

The first comparison is in the displayed direction because the global infimum
ranges over more repairs. The first inequality between the two repair costs
can be strict on an event of positive FK probability; see Section 7.

With the original vacuum weights, batch 42 defines
\(\mathcal P_K(w)=\sum_{q_K(B)>0}q_K(B)\phi_H(\mathfrak g_{\partial_1B}^H)\).
Define \(\mathcal P_K^{\rm loc}\) by the same sum with the local cost. Then

\[
\begin{split}
0\le\mathcal P_K(w)
&\le\mathcal P_K^{\rm loc}(w)\\
&\le\sum_Bq_K(B)\phi_H(\delta_{F_K(B)}S_H)
\le\phi_H(\mathcal W_K).
\end{split} \tag{LP12}
\]

The sum in the middle is over feasible labels only. The original global
certificate also retains the batch-42 lower-response inequality

\[
\mathcal P_K(w)\le R_K(w)\le V_E(w). \tag{LP13}
\]

Combining (LP12) and (LP13) gives the legitimate upper bound
\(\mathcal P_K(w)\le\min\{V_E(w),\phi_H(\mathcal W_K)\}\).
It gives neither \(R_K\le\phi_H(\mathcal W_K)\) nor
\(\mathcal P_K^{\rm loc}\le R_K\). Neither statement follows by reversing a
comparison in (LP11)--(LP13). Nor may the minimum with \(V_E(w)\) be moved
inside the \(\phi_H\) expectation without a separate argument.

## 6. Exact finite quotient formula, retaining full cluster masses

For fixed \(\omega\), list the distinct lower FK clusters meeting \(T(K)\).
Make a finite graph whose vertices are these clusters and whose edges are
the edges of \(P(K)\), with endpoints replaced by their lower clusters.
Multiple edges do no harm and loops can be ignored. Let \(\mathcal D_K(\omega)\)
be its collection of connected components, each represented by its vertex set. Opening \(P(K)\) merges precisely
the lower clusters within each \(D\in\mathcal D_K(\omega)\). Therefore

\[
\mathcal W_K(\omega;w)=
\sum_{D\in\mathcal D_K(\omega)}
\left[
\left(\sum_{C\in D}M_w(C)\right)^2
-\sum_{C\in D}M_w(C)^2
\right]. \tag{LP14}
\]

Only finitely many lower clusters are involved, even if some are infinite.
The masses in (LP14) are the masses of the entire clusters, including source
arbitrarily far from \(T(K)\). Replacing them by
\(\sum_{x\in C\cap T(K)}w_x\) would be a different quantity and would not be an
upper bound. A coarser, valid bound is obtained by merging all touched clusters
into one:

\[
\mathcal W_K\le
\left(\sum_{C:C\cap T(K)\ne\varnothing}M_w(C)\right)^2
-\sum_{C:C\cap T(K)\ne\varnothing}M_w(C)^2. \tag{LP15}
\]

## 7. Strict locality gap under the actual full-lattice FK measure

Take \(u=(0,0,0)\), \(v=(1,0,0)\), and \(K=\{\{u,v\}\}\).
Then \(P(K)\) consists of four internally disjoint three-edge paths from \(u\)
to \(v\), one around each unit plaquette incident to the deleted edge. Let

\[
U=\{u\pm e_2,\ v\pm e_2,\ u\pm e_3,\ v\pm e_3\}.
\]

These are its eight internal vertices. Give each vertex of \(U\) source mass
one and every other vertex source mass zero. Let \(\gamma\subset H\) be the
nine-edge simple nearest-neighbor path through the following vertices, with
the intermediate lattice vertices on each straight segment included:

\[
(0,0,0),\ (-1,0,0),\ (-1,2,0),\
(2,2,0),\ (2,0,0),\ (1,0,0).
\]

Its successive segment lengths are \(1,2,3,2,1\), and it avoids \(U\).
Let \(\mathcal E\) be the event that every edge of \(\gamma\) is open and every
edge of \(H\) incident to any vertex of \(U\) is closed. The imposed open and
closed edges are disjoint. This is a finite cylinder event of positive
\(\phi_H\) probability: in finite free boxes the conditional open probability
of an edge is either \(p/(2-p)=t\) or \(p\), where
\(p=1-e^{-2\beta}<1\). Thus successive conditioning bounds the probability
below by \(t^9(1-p)^{|J|}>0\), with \(J\) the imposed closed edge set.
The same lower bound passes to the free infinite-volume measure.

For \(A=\{u,v\}\), the path \(\gamma\) shows on \(\mathcal E\) that
\(\mathfrak g_A^H=0\): one may choose the already open parity repair
\(F=\gamma\), whose additional cost is zero.

Each of the eight source clusters is a singleton on \(\mathcal E\), and all
other lower clusters have source mass zero. Also \(u\) and \(v\) are in one
common zero-mass lower cluster. Every subset \(F\subset P(K)\) with
\(\partial_1F=A\) must select a complete path or no edge on each of the four
three-edge branches, because their internal vertices have degree two. The
number \(k\) of selected branches must be odd, so \(k=1\) or \(k=3\).
Opening such an \(F\) joins the \(2k\) selected unit-mass singleton clusters
to the common \(u,v\) cluster, at cost

\[
(2k)^2-2k.
\]

It follows, on this same positive-probability event, that

\[
\mathfrak g_A^H=0,\qquad
\mathfrak g_{A;P(K)}^H=2,\qquad \mathcal W_K=8^2-8=56. \tag{LP16}
\]

In particular the local restricted cost is not a pointwise lower bound for
the increase in every ordered coupling whose upper configuration satisfies
\(I_A\): on this event the lower configuration already satisfies \(I_A\) and
can itself be such an upper configuration, with zero increase.

The label \(B=K\) is feasible and has actual weight
\(q_K(K)=t g_A/(1+t g_A)>0\). In fact a fixed three-edge branch is open with
probability at least \(t^3\), so \(g_A\ge t^3\) and
\(q_K(K)\ge t^4/(1+t^4)\). The empty label has both repair costs zero, and the
nonempty label has a nonnegative gap everywhere with gap two on \(\mathcal E\).
Consequently the genuine weighted certificates satisfy

\[
\mathcal P_K^{\rm loc}(w)-\mathcal P_K(w)
\ge 2q_K(K)\phi_H(\mathcal E)
\ge \frac{2t^{13}}{1+t^4}(1-p)^{|J|}>0.
\]

No explicit infinite-lattice value of \(g_A\) or \(R_K\) is required. A
normalizer from the isolated finite cycle example of GR42 cannot be imported
into this full-lattice example.

This is a calibration of a proposed deterministic localization, not a
counterexample to a scaling-limit assertion. The displayed source is finitely
supported and has not been substituted for the original Gaussian source.

## 8. Original history geometry and the remaining unpaid estimate

For the original proper source-pair exploration, each queried edge has one
endpoint among the visited odd-trail vertices \(V_h\). This follows directly
from the actual rule and definition in SP3, read at the immutable source in
Section 9. Retaining both positive
and zero answers gives a finite deleted set \(K_h\) almost surely. Thus
\(V(K_h)\subset V_h+B_1^{\ell^1}\), and (LP2) gives

\[
T(K_h)\subset V_h+B_2^{\ell^1}. \tag{LP17}
\]

This statement uses the adopted original exploration rule, not an exploration
which drops zero answers. The genuine empty diagonal history gives empty sets
throughout. Each positive-probability actual vacuum label on \(K_h\) has the
repair in (LP3) within this fixed two-step buffer.

For fixed nonzero nonnegative summable \(w\), retain the exact proper law of
GR24,

\[
\nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}{V_E(w)}\,\pi_{x\to y}(h).
\]

The adopted critical completion premise makes \(K_h\) finite almost surely.
The additional original vacuum is independent of the history, and conditional
on \(h\) the deleted-graph FK sample is fresh and independent of that vacuum.
The fixed-history theorem can therefore be averaged under these same laws:

\[
\mathbb E_{\nu_w}\mathcal P_{K_h}(w)
\le \mathbb E_{\nu_w}\phi_{E\setminus K_h}
                 (\mathcal W_{K_h}(\,\cdot\,;w))
\le W^2. \tag{LP18}
\]

All sums and averages are integrable by \(W^2\); no moment of \(|K_h|\) is
required. The simultaneous prior estimate
\(\mathbb E_{\nu_w}\mathcal P_{K_h}(w)\le V_E(w)\) still holds. Neither the
possibly growing \(W_N^2\) bound nor the finite-buffer geometry supplies a
uniform macroscopic positive lower bound.

The same deterministic construction applies to a history-dependent
\(0\le z_h\le w\) while keeping the original law \(\nu_w\). Even if \(z_h\)
vanishes throughout \(V_h+B_2\), its mass may lie in remote parts of FK
clusters touching \(T(K_h)\). Those full masses still occur in (LP14).
Consequently the buffer inclusion does not by itself imply that the global
repair certificate vanishes, or that its far-source version is zero.

What is newly paid is uniform local feasibility for every actual finite
vacuum label, with a finite algebraic selector, plus a concrete finite
quotient expression bounding the new certificate. What remains unpaid is
the original joint-law quantitative control of masses and connectivity of
the boundary-touching fresh clusters, a positive normalized response on
the required source histories, and every further original-law interface
needed for the non-Gaussian conformal-limit target.

## 9. Sources, formation, and review boundary

The adopted density, original vacuum restriction, measurable global repair,
actual response bound and proper history law are GR4--GR8, GR15--GR17 and
GR24--GR26 of [GR42](geometric-parity-repair-response-batch-42.md).
The author formed and completely read that main593, and later completely
read its matching_audit review476 and accepted its exact scope. Those actual
reads are documented in the GR42 formation record. The lattice theorem here
uses GR42 as a prior result; its review is not a review of LP1--LP18.

For the history geometry, the actual query and visited-set definitions were
read directly in [SP at immutable pin 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
whole-file blob eb56daf5ed8006712e83bbf71421c4c724e27535.
The prior actual returned range was 1--280; for this note the stored immutable
response's lines 1--140 were displayed separately and read again, including
SP3. This is an actual partial source read, not a fresh remote-main survey or
a complete SP/HC proof or review. Proper critical completion is adopted
through GR42/SP; no query-count moment or moving-source tail follows from it.

Lemma 1's coordinate contraction, Theorem 2's restriction of the filling,
the finite support image, the linear selector and the strict full-lattice
example were formed by /root/global_route. Root requested the explicit scope
check that local feasibility supplies global-cost <= local-cost, requested
the distinction between full touched-cluster masses and buffer-restricted
source masses, and suggested making the common fixed graph and all-label
scope explicit. These suggestions and their chronology are recorded in the
[formation record](../msg/formation-local-plaquette-parity-repair-batch-43.md).
Root's comments are not counted as independent review.

The proof and the example are hand derivations. No numerical model check,
simulation, CAS or executable theorem checker supplies a mathematical premise.
Document checks use uv run. No other unit or shared repository file is edited.
The complete new manuscript, including its unnumbered arguments and example,
requires its own full nonauthor review. A positive original macroscopic
response and the original non-Gaussian conformal-limit target remain unpaid.
