# A vacuum domain switch and the bounded avoidance cost

Ising 3.3.3. SC continuation, 2026-10-08 UTC.

Author: coordinating root. This companion was written after the first
shared-current manuscript was frozen. It gives a separate finite current
proof and a declared auxiliary law; it does not change the law or the
component coordinates used in the earlier manuscript.

## 1. What is proved

For disjoint vertex sets \(S,T\) in a finite ferromagnetic graph, write
\(U=G\setminus(S\cup T)\). The vacuum partition difference

\[
 \mathcal Z_0(G)\mathcal Z_0(U)
 -\mathcal Z_0(G\setminus S)\mathcal Z_0(G\setminus T)
 \tag{VS1}
\]

has an explicit nonnegative two-current representation. All its
multivariate Taylor coefficients in the nonnegative couplings are
nonnegative. In particular, the bounded function

\[
 h(S,T)=1-
 \frac{\mathcal Z_0(G\setminus S)\mathcal Z_0(G\setminus T)}
      {\mathcal Z_0(G)\mathcal Z_0(U)}
 \tag{VS2}
\]

is exactly a probability under the mixed-domain **vacuum** law
\(\mu_{0,G}\otimes\mu_{0,U}\). The event is defined below by a
finite parity test and positive support, not by a partition ratio.

Combining this with the separately proved
[shared-current avoidance identity](shared-current-avoidance-affinity.md)
represents its first and second cost moments by genuine auxiliary
events. These laws are specified explicitly. The formula does not say
that \(h(S,T)\) is the conditional probability of the original
shared-current extra-intersection event given its original native
component record. Those first component coordinates differ between
the native and shared experiments.

No bound of the averaged cost by the fourth defect is proved. The
original critical non-Gaussian conformal-limit problem remains open.

## 2. Currents and the obstruction event

Let \(G=(V,E)\) be finite, with finite couplings \(J_e\ge0\), zero
field and free boundary. Initially the graph is loopless; parallel
edges are separately labeled. Define

\[
 w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
 \mathcal Z_0(H)=\sum_{\partial n=\varnothing\ {\rm on}\ H}w_J(n).
 \tag{VS3}
\]

All deletions are induced vertex deletions. Isolated vertices contribute
one to this current partition function, including in the empty graph.
Every vacuum partition is at least one. A current on a subgraph is
extended by zero to missing edges.

Take disjoint \(S,T\subset V\), and let the vertex set of \(U\) be
\(V\setminus(S\cup T)\). For

\[
 \partial a=\varnothing\text{ on }G,
 \qquad \partial b=\varnothing\text{ on }U,
 \qquad N=a+b,
 \tag{VS4}
\]

write \(N_U\) for the restriction of \(N\) to the edges of \(U\).
Let \(q_S(N)\subset U\) be the parity boundary at vertices of \(U\)
of the edge copies joining \(S\) to \(U\):

\[
 q_S(N)=\left\{x\in U:
       \sum_{y\in S}N_{\{x,y\}}\text{ is odd}\right\}.
 \tag{VS5}
\]

The sum includes parallel edges. Since \(b\) vanishes outside \(U\),
these outside counts are also the counts of \(a\).

A set \(q\subset U\) is **admissible in \(N_U\)** if every
connected component of its positive support, including isolated
vertices of \(U\), contains an even number of vertices of \(q\).
Equivalently, some subcollection of the labeled edge copies of
\(N_U\) has parity boundary \(q\). Necessity follows by counting
degrees in each component. For sufficiency, pair the marked vertices
within each component, take paths joining the pairs, and take their
symmetric difference as edge copies. A spanning-tree construction
gives the same conclusion.

Define the event

\[
 \mathcal O_{S,T}(a,b)=
 \{N\text{ has a positive edge from }S\text{ to }T\}
 \ \cup\
 \{q_S(N)\text{ is not admissible in }N_U\}.
 \tag{VS6}
\]

Both tests depend only on the total integer multigraph and the fixed
sets \(S,T\). The second test is applied as written even when the
first succeeds; no value on that overlap affects the event.

## 3. The exact switch

**Theorem.** With these definitions,

\[
\begin{aligned}
 &\mathcal Z_0(G)\mathcal Z_0(U)
 -\mathcal Z_0(G\setminus S)\mathcal Z_0(G\setminus T)\\
 &\qquad=
 \sum_{\substack{\partial a=\varnothing\ {\rm on}\ G\\
                 \partial b=\varnothing\ {\rm on}\ U}}
 w_J(a)w_J(b)\,
 \mathbf1_{\mathcal O_{S,T}(a,b)} .
\end{aligned}
 \tag{VS7}
\]

**Proof.** Fix a total integer multigraph \(N\), labeling its edge
copies in advance. If it occurs on the left product
\(\mathcal Z_0(G)\mathcal Z_0(U)\), every copy outside \(U\) has
the first color, and each color has empty parity boundary. Call this
set of colorings \(\mathcal L_N\).

For the other product, use first color on \(G\setminus S\) and
second color on \(G\setminus T\). Call its valid colorings
\(\mathcal R_N\). If \(N\) has a positive \(S\)--\(T\) edge,
neither color may carry it in \(\mathcal R_N\), so this set is empty.
If there is no such edge, every edge touching \(S\) has the second
color in \(\mathcal R_N\), while every edge touching \(T\) has the
first color. Inside \(U\), the second color must consequently have
boundary \(q_S(N)\). Thus \(\mathcal R_N\) is empty if this set is
not admissible in \(N_U\).

Suppose that both obstruction tests fail. Choose once and for all a
subcollection \(F_N\) of edge copies inside \(U\) with boundary
\(q_S(N)\). This choice uses only \(N,S,T\) and a fixed ordering;
it does not inspect the coloring. Let \(D_S\) be all copies of
\(N\) on edges touching \(S\). There are no \(S\)--\(T\) copies.
Since \(\partial N=\varnothing\), the boundary of \(D_S\) is
exactly \(q_S(N)\): it is even at vertices of \(S\), zero at
vertices of \(T\), and has the prescribed parity on \(U\).
Therefore \(D_S\mathbin\triangle F_N\) is an even subgraph of
the labeled multigraph.

Exchange the two colors on precisely these copies. This preserves
the empty boundary of each color. It moves all \(S\)-incident
copies to the second color, leaves all \(T\)-incident copies in
the first color, and toggles only allowed copies inside \(U\).
It maps \(\mathcal L_N\) to \(\mathcal R_N\). The same exchange
is its inverse, since its chosen copies depend only on \(N,S,T\).
Hence

\[
 |\mathcal R_N|=
 |\mathcal L_N|\,
 \mathbf1_{\{\mathcal O_{S,T}(N)\text{ does not occur}\}}.
 \tag{VS8}
\]

For clarity, this is a weighted current argument. On a fixed total
\(N\), the factorial product weights are a common factor
\(\prod_e J_e^{N_e}/N_e!\) times the number of labeled colorings.
Grouping colorings by the two color counts gives the usual factors
\(\prod_e\binom{N_e}{a_e}\), exactly recovering
\(w_J(a)w_J(b)\). Outside-domain color constraints give binomial
factor one. Multiplying VS8 by the common factor and summing all
totals proves VS7. All sums are absolutely convergent finite-graph
current partition sums. The coefficients of their difference are
the nonnegative counts on the right, which also proves the claimed
multivariate Taylor-coefficient statement. \(\square\)

The proof treats vanishing couplings by retaining their zero-weight
records; alternatively take a limit from positive couplings. It
does not need graph connectedness. If either fixed set is empty,
the determinant is zero and the same proof shows the obstruction
has zero weight. Parallel edges need no change. Self-loops can
also be included with their usual two incidences in parity: a loop
at \(S\) is exchanged with all other \(S\)-incident copies, and
its parity contribution is zero. Equivalently, its factor cancels
from the ratio in VS2. The exact fixtures accompanying this note
are loopless and do not claim to test this last extension.

## 4. A probability on a declared mixed-domain law

Dividing VS7 by its positive first product gives

\[
 \boxed{\quad
 h(S,T)=
 (\mu_{0,G}\otimes\mu_{0,U})
       (\mathcal O_{S,T})\in[0,1).
 \quad}
 \tag{VS9}
\]

Thus VS7 also supplies a self-contained proof of the partition
inequality used in the shared-current manuscript. That manuscript
credited the existing partition inequality; the present claim is
the stated event representation and its proof. No claim of priority
over the whole literature is made.

The parity obstruction is generally smaller than mere positive
connection between \(S\) and \(T\). For example, a positive even
two-edge path through one vertex of \(U\), with no direct
\(S\)--\(T\) edge and no other positive edge, connects the sets
but has \(q_S=\varnothing\); it is not in \(\mathcal O_{S,T}\).
The probability in VS9 is not to be renamed as that connection
probability.

## 5. Returning to the unchanged source law

Use the source and current conventions of
[the shared-current manuscript](shared-current-avoidance-affinity.md).
In particular, \(0\ne w\ge0\),
\(X_w=\sum_xw_x\sigma_x\),
\(V=E_GX_w^2\),
\(\delta=-\kappa_{4,G}(X_w)/(2V^2)\), and the two ordered source
pairs are independently selected with mass
\(w_aw_b g_G(a,b)/V\), retaining repeated physical marks.

Let \(\nu_2\) be the actual subprobability distribution of the
two root components of the union of the **two sourced currents**,
restricted to their being disjoint. Its total mass is \(1-\delta\).
Let \(A\) be the meeting probability of two independent full
sourced-plus-vacuum components, \(\rho\) the shared-current
meeting probability, and \(\varepsilon=\rho-\delta\). The
proved same-coordinate measure identities give

\[
 \varepsilon=\sum_{S\cap T=\varnothing}\nu_2(S,T)h(S,T),
 \qquad
 Q=\sum_{S\cap T=\varnothing}\nu_2(S,T)h(S,T)^2,
 \qquad A=\delta+2\varepsilon-Q.
 \tag{VS10}
\]

Here \(Q\) is a scalar second cost moment, not the sourced-plus-vacuum
probability law \({\bf Q}_w\). It is called the square remainder in
the companion manuscript.

There is an explicit auxiliary experiment for each term. First sample
the original two sourced currents and their original marks. Discard
the meeting records; do not renormalize the retained ones. Given the
actual two disjoint components \((S,T)\), set
\(U=G\setminus(S\cup T)\). Independently of the retained current
record, sample

\[
 (a^{(i)},b^{(i)})\sim
       \mu_{0,G}\otimes\mu_{0,U},\qquad i=1,2,
 \tag{VS11}
\]

with the two pairs conditionally independent. Denote the resulting
subprobability law by \(\Xi\); it has total mass \(1-\delta\).
Its original source experiment is unchanged. Its four added currents
are new auxiliary samples on the displayed domains. Then VS9--VS10
give the exact event-mass identities

\[
 \boxed{\quad
 \Xi(\mathcal O_1)=\varepsilon,\qquad
 \Xi(\mathcal O_1\cap\mathcal O_2)=Q,\qquad
 \Xi(\mathcal O_1\cup\mathcal O_2)=A-\delta.
 \quad}
 \tag{VS12}
\]

These are identities of masses on the declared auxiliary law. They
do not identify its individual records with the original four-current
augmented meeting experiment, or with the original three-current
extra-event experiment. In particular they do not contradict the
failure of the natural conditional-hazard interpretation of \(h\).

The bounds

\[
 0\le Q\le\varepsilon\le1-\delta,
 \qquad
 Q\ge\frac{\varepsilon^2}{1-\delta}\quad(\delta<1)
 \tag{VS13}
\]

follow from \(0\le h\le1\) and Cauchy--Schwarz on \(\nu_2\).
They recover the finite shared-current inequality without changing
any source average. For \(\delta=1\), the retained submeasure is
zero, so \(\varepsilon=Q=0\) and \(A=\rho=1\).

## 6. A smallest exact example and the remaining comparison

For two vertices joined by one edge with \(e^J=2\), and
\(w=(1,1)\), take the two disjoint singleton sets. Then \(U\)
is empty and \(\mathcal O_{S,T}\) is simply a positive count
on that edge in the first vacuum current. Its probability is

\[
 h=1-\operatorname{sech}J=1/5.
 \tag{VS14}
\]

The original native avoidance mass is \(1-\delta=1/8\).
Consequently \(\varepsilon=(1/8)(1/5)=1/40\) and
\(Q=(1/8)(1/25)=1/200\), giving
\(\rho=9/10\) and \(A=23/25\), exactly as in the independent
complete-support-class replay. This example shows a positive cost;
it does not disprove a graph-uniform averaged constant.

The desired bound \(A\le K\delta\) is now equivalently

\[
 \Xi(\mathcal O_1\cup\mathcal O_2)\le(K-1)\delta.
 \tag{VS15}
\]

The event representation bounds the integrand and removes any need
to treat \(r^2\) as an unbounded integrand on the independent
avoidance law. It does **not** establish VS15. Under a hypothetical
critical sequence with \(\delta\to0\), the mass of \(\nu_2\)
tends to one, and a uniform constant would still require a quantitative
estimate making its bounded obstruction cost of order \(\delta\).
No such estimate, positive critical capture, pure-power normalization,
full-sequence uniqueness, or conformal Ward identity is proved here.

The use of vacuum currents on the actual remaining domain in VS11
is confined to the stated auxiliary identity. It does not permit
replacing the actual residual source denominators in the separately
published response-height or P24 results by a vacuum denominator.

## 7. Verification scope

The accompanying checker evaluates the full zero/positive-even/odd
integer-current sums at rational \(e^{J_e}\), including all disjoint
set pairs in its declared finite fixtures. A separate bounded
integer-multigraph check compares binomial coloring counts with VS8.
The first calculation has no current-count truncation; the second
is explicitly a bounded coefficient check. Neither calculation is
the arbitrary-graph proof, which is the involution in §3.

The shared-current checker separately evaluates the actual sourced
three-current event, the two-source native event, independent
augmented components, and complete spin conditional predictions.
Agreement with its cost moments is a finite consistency check, not
a proof of VS15 or any critical conclusion.
