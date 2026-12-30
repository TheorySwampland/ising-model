# True vacuum parity, local flips, and exact rank

**Unit:** Ising 3.3.8. **Batch:** 45.
**Mathematical author:** /root/global_route.
**Status:** complete author candidate; full nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

The full cubic lattice admits a uniform local flip bound for the *actual*
vacuum restriction law, even though an individual prescribed label can have
very small probability. Combined with the finite plaquette-generated support,
this gives two-sided probability bounds for every nonempty affine parity fiber.
For a fresh deleted-graph FK configuration, the relevant rank is the number
of finite cluster mergers caused by restoring all deleted edges, minus the
number already forced by deterministic disconnection of the retained graph.
It gives a zero-cost probability estimate for the global repair when the
source is positive at all possible marked vertices. Cost amplitudes still
require a separate estimate.

The first scratch draft was formed while LP43's review was pending. Its
complete nonauthor review subsequently passed, and this author actually read
and accepted that review before forming the present repository candidate.
GR42 also has its complete review and actual author receipt. No statement
from the separately forming batch 44 is used.

## 1. The same graph and true label law

Let \(E\) be all NN edges of \(\mathbb Z^3\), let \(K\subset E\) be finite, and
let \(H=E\setminus K\), retaining every vertex. Use the original critical free
state, \(t=\tanh\beta_c\in(0,1)\).
For a finite even source set \(A\), let \(I_A\) be the event that each lower FK
cluster has even \(A\)-parity and let \(g_A=\phi_H(I_A)\).
The exact GR42 density and original vacuum-restriction law are

\[
D_K=\sum_{B\subset K}t^{|B|}I_{\partial B},\qquad
Z_K=\phi_H(D_K),\qquad
q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K}. \tag{QF1}
\]

The label is independent of a fresh \(\phi_H\) configuration at this fixed \(K\).
It is not drawn from a source-conditioned vacuum or a selected parity event.

Let \(\mathscr Q(K)\) be the finite set of unit coordinate plaquettes whose
boundary meets \(K\), and let

\[
s_Q=(\partial_2\{Q\})\cap K\in\mathbb F_2^K.
\]

Here \(\partial\) is the mod-two vertex boundary and \(\partial_2\) is the
plaquette edge boundary. LP43 proves, by finite coordinate contraction and
discarding plaquettes not touching \(K\), that

\[
\mathcal S_K:=\operatorname{supp}q_K
=\operatorname{span}_{\mathbb F_2}\{s_Q:Q\in\mathscr Q(K)\}
=\{B\subset K:\partial B\text{ has a finite repair in }H\}.
\tag{QF2}
\]

Thus \(\mathcal S_K\) is a finite linear space, and \(q_K\) is strictly positive
at every one of its elements. When \(K=\varnothing\), it is the one-element
space and all the statements below use dimension zero.

## 2. Uniform actual-law comparison under a unit plaquette flip

**Lemma 1.** For every unit plaquette \(Q\) and every \(B\subset K\),

\[
t^4q_K(B)\le q_K(B\mathbin\triangle s_Q)
\le t^{-4}q_K(B). \tag{QF3}
\]

For a feasible label both probabilities are positive, so this also bounds
their ratio. For an infeasible label both are zero. A plaquette not touching
\(K\) has \(s_Q=\varnothing\) and gives the trivial comparison.

**Proof in a finite free box.** Choose a free box containing \(K\) and the
whole boundary \(C_Q=\partial_2\{Q\}\). Its original vacuum HT configurations
are finite even edge sets \(\eta\), with probability proportional to
\(t^{|\eta|}\). The involution \(\eta\mapsto\eta\mathbin\triangle C_Q\)
preserves the even-boundary constraint and changes the restriction to \(K\)
from \(B\) to \(B\mathbin\triangle s_Q\). Since \(|C_Q|=4\), the ratio of
the two unnormalized weights is exactly

\[
t^{|\eta\triangle C_Q|-|\eta|}
=t^{\,4-2|\eta\cap C_Q|}\in[t^4,t^{-4}].
\]

Summing over every vacuum configuration with restriction \(B\), and keeping
the same full partition denominator, proves (QF3) in the finite box.
No independence of edges, of plaquette bits, or of overlapping plaquettes
has been assumed.

For the fixed finite \(K\), the finite-box restriction probabilities converge
to (QF1): each marked finite partition in the increasing free FK coupling
eventually stabilizes, so \(g_{A,n}\to g_A\), and the finite sum defining
\(Z_{K,n}\) converges with denominator at least one. This is the fixed-graph
passage adopted in GR42. Passing the two finite inequalities to the limit
proves (QF3) directly on the original law. \(\square\)

An equivalent finite proof switches the retained plaquette part
\(C_Q\setminus K\) between the two corresponding HT source sectors on \(H\).
The proof above makes the complete original vacuum and its normalizer explicit.

## 3. Conditional probabilities in a plaquette basis

Choose a linearly independent subcollection
\(s_1,\ldots,s_d\) of the single-plaquette vectors spanning \(\mathcal S_K\);
this is possible by (QF2). Write the unique label coordinates as

\[
B(c)=\sum_{i=1}^d c_i s_i,\qquad c\in\mathbb F_2^d,\qquad
\widehat q(c)=q_K(B(c)),\qquad
\alpha=\frac{t^4}{1+t^4}\in(0,1/2). \tag{QF4}
\]

Flipping just coordinate \(c_i\) adds the boundary restriction of one actual
unit plaquette. Applying (QF3) to the two labels, for every assignment to the
other coordinates, gives

\[
\alpha\le
\widehat q(c_i=1\mid c_j,\ j\ne i)
\le1-\alpha. \tag{QF5}
\]

The same bounds hold for the probability of either specified bit value.
Every conditioning assignment has positive probability. Conditional bounds
given only an arbitrary subset of the other coordinates follow by averaging
the full conditional probability over the unspecified coordinates.

These coordinates need not be independent or local functions of the \(K\)
edge bits individually. The result is a bound on their true conditional law,
not a replacement by independent Bernoulli bits. A fixed label probability
may still be exponentially small in \(d\).

## 4. Every affine fiber, with its exact rank

**Theorem 2.** Let \(L:\mathcal S_K\to\mathbb F_2^m\) be any linear map of
rank \(r\). For every \(a\in\operatorname{im}L\),

\[
\alpha^r\le q_K\{B:L(B)=a\}\le(1-\alpha)^r. \tag{QF6}
\]

If \(a\notin\operatorname{im}L\), the fiber is empty and has probability zero;
the displayed lower bound is not claimed. For \(r=0\), its sole nonempty
fiber has probability one.

**Proof.** Select \(r\) of the plaquette-basis coordinates whose images under
\(L\) form a basis of \(\operatorname{im}L\). Fix all the other \(d-r\) bits.
There is exactly one assignment to the selected \(r\) bits making \(L(B)=a\):
their images form a basis, and the difference between \(a\) and the already
fixed contribution is in \(\operatorname{im}L\).

Conditioned on the unselected bits, the probability of this unique selected
assignment factors, in any chosen order, into \(r\) one-bit conditional
probabilities. Each conditions on a subset of the other bits and is bounded
between \(\alpha\) and \(1-\alpha\) by (QF5) and conditional averaging.
The product lies between \(\alpha^r\) and \((1-\alpha)^r\). Averaging over
the unselected bits proves (QF6). \(\square\)

In particular every nonzero linear parity functional has both values with
probability in \([\alpha,1-\alpha]\). Taking \(L\) to be the identity gives
\(\alpha^d\le q_K(B)\le(1-\alpha)^d\) for each feasible *individual* label.
The distinction between a high-rank fiber and an individual selected label
is retained throughout.

## 5. The fresh-FK parity map and the deterministic correction

Let \(c_H\) be the number of deterministic connected components of \(H\).
This is finite: deleting one edge increases the number of components by at
most one, so \(1\le c_H\le|K|+1\).

For a fixed configuration \(\omega\) on \(H\), form a finite graph
\(\Gamma_K(\omega)\) as follows. Its vertices are all distinct lower FK clusters
meeting \(V(K)\), and each edge of \(K\) joins the two clusters containing its
endpoints. A \(K\) edge whose endpoints are in the same lower cluster is a loop.
Let \(n_K(\omega)\) be the number of these vertices and \(k_K(\omega)\) the
number of connected components of this finite graph, including vertices
with loops only. If \(K=\varnothing\), set \(n_K=k_K=0\).

Let \(A_\omega:\mathbb F_2^K\to\mathbb F_2^{n_K(\omega)}\) be its incidence
map over \(\mathbb F_2\); loops have zero incidence columns. It records exactly
the odd \(\partial B\)-parity of every lower FK cluster. Clusters not meeting
\(V(K)\) contain no marks and need not be listed.
The relevant rank is the restriction to actual feasible vacuum labels:

\[
r_K(\omega):=
\operatorname{rank}(A_\omega|_{\mathcal S_K})
=n_K(\omega)-k_K(\omega)-(c_H-1). \tag{QF7}
\]

Here is a full proof of the equality, rather than an assumption that the rank
equals the number of restored mergers.

Let \(A_H:\mathbb F_2^K\to\mathbb F_2^{c_H}\) be the incidence map of the
deterministic graph whose vertices are components of \(H\), with edges \(K\).
The graph is connected because restoring \(K\) restores the connected full
lattice \(E\). Hence \(\operatorname{rank}A_H=c_H-1\). Also feasibility of
\(B\) is precisely even boundary in each deterministic component, so
\(\mathcal S_K=\ker A_H\).
In particular, the support dimension is \(d=|K|-(c_H-1)\).

Each lower FK cluster is inside one deterministic \(H\)-component.
Let \(C_\omega\) send its incidence coordinate to that component's coordinate.
Then \(A_H=C_\omega A_\omega\). Moreover

\[
A_\omega(\ker A_H)
=\operatorname{im}A_\omega\cap\ker C_\omega.
\]

Indeed, one inclusion follows from the displayed factorization, and if
\(y=A_\omega B\) satisfies \(C_\omega y=0\), then \(A_HB=0\).
Rank-nullity on \(\operatorname{im}A_\omega\) now gives
\[
\dim A_\omega(\ker A_H)
=\operatorname{rank}A_\omega-\operatorname{rank}A_H.
\]
Finally, the incidence rank of the finite graph \(\Gamma_K(\omega)\) is
\(n_K-k_K\): in each connected component a spanning tree gives that many
independent columns, and the sum of its incidence rows is zero.
This proves (QF7), including nonnegativity.

The number \(n_K-k_K\) is the finite number of lower-cluster mergers caused by
opening all edges of \(K\), defined through this finite quotient even when the
ambient graph has infinitely many clusters. Only when \(H\) is connected is
this number itself the desired rank. The correction \(c_H-1\) removes the
mergers already required by deterministic disconnection, which the feasible
vacuum labels automatically respect.

There is a positive-probability full-lattice calibration of this correction.
Take \(K\) to be the six edges incident to \(u=0\). Then \(H\) has the two
deterministic components \(\{u\}\) and \(\mathbb Z^3\setminus\{u\}\).
To see the latter is connected, every segment of a lattice path passing
through \(u\) can be replaced by a path between its two neighbors avoiding
\(u\). Such neighbor connections are furnished by the following fixed tree:
for each \(s\in\{\pm e_2,\pm e_3\}\), take the two-edge path
\(e_1,e_1+s,s\), and also take \(e_2,e_2-e_1,-e_1\).
This is a ten-edge tree in \(H\) connecting all six neighbors.
Its all-open event has probability at least \(t^{10}>0\).
On that event the lower clusters meeting \(V(K)\) are exactly the isolated
\(u\) cluster and the common neighbor cluster. Hence \(n_K=2,k_K=1,c_H=2\):
restoring \(K\) merges two clusters, but \(r_K=0\).
Every feasible \(B\) has even degree at \(u\), and consequently even parity
also in the common neighbor cluster. Thus \(I_{\partial B}=1\) for all such
labels. Omitting \(c_H-1\) would give the false upper bound \(1-\alpha<1\)
for this probability on an event of positive original fresh-FK probability.

Applying (QF6) to \(A_\omega|_{\mathcal S_K}\), with \(a=0\), yields the
pointwise true-law statement

\[
\boxed{\quad
\alpha^{r_K(\omega)}
\le \sum_Bq_K(B)I_{\partial B}(\omega)
\le(1-\alpha)^{r_K(\omega)} .
\quad} \tag{QF8}
\]

No distribution of \(\omega\) was required for this fixed-configuration
inequality; it may subsequently be sampled from the actual fresh \(\phi_H\).
The label law remains \(q_K\), independent of that sample.

## 6. Exact zero-cost event, and the unremoved amplitude

For a nonnegative summable source \(w\), let \(S_H(\omega;w)\) be its full
lower-cluster source square and let \(\mathfrak g_A^H\) be the GR42 global
infimum over all finite \(H\)-edge repairs with boundary \(A\), with the zero
convention for infeasible labels. For a feasible label,

\[
I_A(\omega)=1\quad\Longrightarrow\quad
\mathfrak g_A^H(\omega;w)=0. \tag{QF9}
\]

An open finite pairing witness for \(I_A\) itself is a repair contained in
\(\omega\), so it adds no source-square cost.

Suppose in addition \(w_x>0\) for every \(x\in V(K)\). This finite positivity
condition is sufficient; strict positivity on the entire lattice is stronger.
If \(I_{\partial B}(\omega)=0\), the finitely many odd lower clusters include
at least two. Every such cluster contains a marked vertex in \(V(K)\), so has
positive full source mass. Any repair must merge the odd lower clusters into
groups of even cardinality. In particular at least one pair of distinct odd
clusters must merge, and its cross term is twice the product of their masses.
The minimum of those finitely many positive pair products is positive and is
independent of which repair was chosen. Taking the global infimum therefore
preserves strict positivity.

Thus, on every feasible label, under this source condition,

\[
\mathfrak g_{\partial B}^H(\omega;w)=0
\quad\Longleftrightarrow\quad I_{\partial B}(\omega)=1.
\tag{QF10}
\]

The conclusion does not rely on attainment of an infinite-graph infimum.
Combining it with (QF8) gives

\[
\alpha^{r_K(\omega)}
\le \mathbb P_{B\sim q_K}
       \{\mathfrak g_{\partial B}^H(\omega;w)=0\}
\le(1-\alpha)^{r_K(\omega)}. \tag{QF11}
\]

The nonnegative cost is therefore positive with probability at least
\(1-(1-\alpha)^{r_K(\omega)}\). This is a statement about the event of strict
positivity, not an order-one source-square increment.

For example, at nonempty fixed \(K\) put
\(m_K(w)=\min_{x\in V(K)}w_x>0\). The same pairing argument gives only the
following immediate amplitude bound:

\[
\sum_Bq_K(B)\mathfrak g_{\partial B}^H(\omega;w)
\ge 2m_K(w)^2\,[1-(1-\alpha)^{r_K(\omega)}].
\]

The factor \(m_K(w)^2\) has not been removed or bounded below uniformly in a
physical scale or random history. This explicit factor illustrates why
even a large rank and a small zero-cost probability do not establish a
positive normalized macroscopic repair mean.

For a source with zeros at possible marked vertices, (QF9) remains valid but
(QF10)--(QF11) need not hold. For instance with source mass at only one vertex,
the source square is constant under every edge addition, hence every repair
cost is zero, even on a configuration with positive parity rank. Concretely,
take \(K\) to be one edge \(\{u,v\}\) and close the five retained edges
incident to \(u\). This has positive fresh-FK probability, makes \(u,v\)
different lower clusters, and gives \(r_K=1\), while a one-vertex source
still gives zero repair cost for every label. This is a fixed-\(K\)
source-scope check, not the history law of that one-vertex source.
Far-source masks may have zeros at the marks, so their zero-cost probabilities cannot
inherit the two-sided bound without a new argument.

## 7. Original joint law and scope calibration

For every real \(N>0\), use the original Gaussian

\[
f_N(x)=e^{-|x|_2^2/N^2},\qquad
a_N^2=\sum_{x,y}f_N(x)f_N(y)G_E(x,y),\qquad w_N=f_N/a_N.
\]

It is summable and positive at every lattice vertex, with \(V_E(w_N)=1\).
Retain exactly the proper GR24 law

\[
\nu_{w_N}(x,y,h)=
\frac{w_N(x)w_N(y)G_E(x,y)}{V_E(w_N)}\,\pi_{x\to y}(h),
\]

every zero query, its genuine empty diagonal and the adopted critical
almost-sure finite completion. Draw one additional original vacuum
\(\eta^0\), independently of the history. Conditional on \(h\), set
\(K=K_h\) and \(B=\eta^0\cap K_h\), whose law is exactly \(q_{K_h}\).
Draw a fresh \(\omega_h\sim\phi_{E\setminus K_h}\), independently of that vacuum.

There is a further exact simplification for a nonempty original history.
Its odd trail is a connected finite edge set, all of whose edges are in
\(K_h\). Every query is made from a visited odd-trail vertex, including
every zero query. Attaching these remaining queried edges to that trail
shows that \(K_h\), considered as a finite graph on its edge endpoints,
is connected. Its quotient by lower FK clusters is therefore connected,
so \(k_{K_h}(\omega_h)=1\) and

\[
r_{K_h}(\omega_h)
=n_{K_h}(\omega_h)-c(E\setminus K_h)
\qquad\text{for a nonempty original history}.
\]

This uses the actual SP query rule recorded in LP43, not a new exploration.
The genuine empty diagonal is handled separately with rank zero.

The rank in (QF7) is finite for every such fixed history and configuration.
It depends only on the connection partition of the finite set \(V(K_h)\),
so is measurable. The possible finite queried sets form a countable family.
All probabilities below are bounded by one, so neither a query-count moment
nor a uniform finite-source minimum is needed to average (QF11):

\[
\begin{split}
\mathbb E_{\nu_{w_N}}\mathbb E_{\phi_{E\setminus K_h}}
       \alpha^{r_{K_h}(\omega_h)}
&\le
\mathbb P_{\nu_{w_N},\,q_{K_h},\,\phi_{E\setminus K_h}}
       \{\mathfrak g_{\partial B}^{E\setminus K_h}(\omega_h;w_N)=0\}\\
&\le
\mathbb E_{\nu_{w_N}}\mathbb E_{\phi_{E\setminus K_h}}
       (1-\alpha)^{r_{K_h}(\omega_h)} .
\end{split} \tag{QF12}
\]

The empty diagonal has \(K_h=\varnothing\), rank zero and cost zero, and is
included exactly. No all-real-scale limiting assertion follows from a
fixed-history finite-dimensional rank identity.

The uniform plaquette constant uses the *full* cubic lattice and its
plaquette-generated support. The isolated finite rectangle cycle in GR42
does not have that ambient graph: its relevant cycle can have length \(L+1\),
and its nonempty-label mass \(t^{L+1}/(1+t^{L+1})\) can tend to zero. That
calibration does not contradict (QF3)--(QF6), and its denominator is not
substituted for a full-lattice \(q_K\).

The new result pays a true-label probability estimate and its exact rank
correction. It does not pay a source-mass or geometric cost amplitude at
critical scaling, the required positive averaged response, or any further
normalization, non-Gaussianity, OS or conformal-limit requirement.

## 8. Formation and proof boundary

The author formed the single-plaquette vacuum flip, the basis conditional
probabilities, the affine-fiber argument, the quotient rank identity, and
the source-positivity criterion. Root requested that the rank be defined
on the actual fresh-cluster quotient and that event positivity not be
relabeled as a macroscopic mean; no mathematical proof from root has been
adopted in this manuscript. No frozen LP43 or batch-44 file was changed.

The proof uses only finite HT weight switching, finite linear algebra, the
LP43 deterministic support theorem and the GR42 adopted original-law limit
and proper-history convention. No numerical model enumeration, simulation,
CAS, new HC packet or external theorem is a proof premise. LP43's completed
review is a prior dependency check, not a review of this new candidate.
The present QF1--QF12 and all unnumbered arguments require their own complete
nonauthor review and actual author receipt.

## 9. Exact prior sources and review boundary

The finite plaquette-generated support is LP5--LP9 of
[LP43](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/local-plaquette-parity-repair-batch-43.md), with its
[complete nonauthor review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-local-plaquette-parity-repair-batch-43.md).
The recorder is the mathematical author of that entire main534 and actually
read the complete review380 in two unclipped ranges before accepting its
PASS and zero required corrections. The support theorem is used here with
its full-lattice, finite-K and genuine-q scope, not merely as a keyword match.

The actual density and vacuum law, fixed-H finite-box limit, global repair
and proper original-history law are GR4--GR8, GR15--GR17 and GR24--GR26 of
[GR42](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md), with its
[complete nonauthor review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-geometric-parity-repair-response-batch-42.md).
The recorder is a GR coauthor, completely read its frozen main593, and
actually read and accepted the complete review476. Both prior reviews are
inputs to source confidence; neither is a nonauthor review of QF1--QF12.

For the original query rule used to prove that nonempty K_h is connected,
SP3 was read directly at
[immutable pin 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
whole-file blob eb56daf5ed8006712e83bbf71421c4c724e27535.
The actual partial read most recently used the stored immutable response's
lines1--140 during LP43 formation, including the query and visited-set
rule. It is reused as that actual read, not a new full SP/HC main or review,
and not another agent's later complete reading. Proper critical completion
is adopted through GR42/SP, with no new moving-source completion estimate.

The finite HT plaquette switch, the affine-fiber linear algebra and the exact
quotient-rank calculation are proved in this manuscript. No external local-
flip theorem, entropy theorem, probabilistic independence claim or new public
literature premise is substituted for those arguments. The all-open finite
tree and single-vertex-source checks are exact hand calculations. Actual
author reading, identities and later review receipt are recorded in the
[formation record](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-true-vacuum-parity-rank-batch-45.md).
The new whole manuscript still requires a complete nonauthor review.
