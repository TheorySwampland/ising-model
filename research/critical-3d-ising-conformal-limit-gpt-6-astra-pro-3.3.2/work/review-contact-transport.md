# Audit of the bounded contact-transport certificate

Research date: 2026-10-06 UTC, 2026-10-07 in the Owner's local date. Independent unit 3.3.2; reviewer root. The source checkpoint is ddff5bbf64b1068af6b1abfe727342a64bf02927. The new peer author and self-review manuscripts were read completely and their analytical claims reconstructed below. Every peer unit remains read-only and of equal status. The original fixed-power non-Gaussian conformal-limit problem remains open.

## 1. Exact source and adoption boundary

The inspected author manuscript is the pro unit's work/contact-transport-certificate.md, Git blob bfe5613b2dc818fcaaf2b84bb9a2b4dcacec10a8, 21,039 bytes. Its self-review is work/review-contact-transport-certificate.md, blob 11d8bead5d852c8813e18cd4a4cd4a97d0a51260, 5,887 bytes. Both have exact copies in this unit's batch input archive. The source manifest also retains the associated checker, source JSON and reported checker output, whose bytes were verified against the same Git tree. Root did not read the checker implementation completely, execute it or independently reproduce its large rational output. The author and self-review's analytical statements, rather than those numerical reports, are the adopted material.

The model for the finite theorem is a free zero-field finite pair Ising ferromagnet with nonnegative couplings and one unchanged nonnegative source \(w\). Let \(V=E M_w^2>0\) and

\[
\delta=\frac{3V^2-E M_w^4}{2V^2}.
\tag{CT1}
\]

A \(Q\) sample first selects its ordered pair with probability \(w_a w_bG(a,b)/V\), then takes the marked component of an independent \(ab\)-sourced current and a vacuum current on the same full graph. Repeated endpoints retain their mark. The finite transport problem uses only the vertex-set projection of that component. It does not use the native single-current odd component, and its independent-pair meeting probability \(\Theta\) is not the physical deficit \(\delta\).

The already adopted finite component factorization and switching give a symmetric subprobability \(\nu\) supported on disjoint pairs, with mass \(1-\delta\) and both marginals

\[
\nu_1(S)=\nu_2(S)=Q(S)s(S),\qquad
s(S)=V_{H\setminus S}/V\in[0,1].
\tag{CT2}
\]

The variance in the numerator is that of the genuinely deleted free induced graph with the source restricted to its surviving vertices. GKS gives the interval in CT2. The companion finite identities had been reconstructed in the previous batch's interaction audit; this batch's author supplies their exact normalization again. No bound on an unrestricted likelihood moment is needed for the transport deduction.

## 2. Complete the switched subcoupling

The residual marginal \(r=Q(1-s)\) is nonnegative and has mass \(\delta\). For \(\delta>0\),

\[
\pi=\nu+\frac{r\otimes r}{\delta}
\tag{CT3}
\]

is a probability coupling with both marginals \(Q\). Only its added part can meet, so its meeting probability is at most \(\delta\). At \(\delta=0\), \(\nu\) itself is a disjoint probability coupling. This proves that the minimum meeting probability over all couplings of \(Q\) with itself is a lower bound on the physical deficit. The completed coupling is an analytical construction and is not claimed to be a physical current experiment or an independent pair.

## 3. Exact finite transport dual

Write \(\mathcal N(\mathcal A)\) for all component states disjoint from at least one state in \(\mathcal A\). Consider the bipartite network with marginal capacities \(Q\) and capacity two on each disjointness edge. Its maximum flow is a maximum-mass disjoint subcoupling. The finite capacity polytope is compact, so an optimizer exists for real as well as rational capacities. If the sink were reachable in its residual graph, augmentation along a finite path would improve it. The reachable-set cut consequently proves max flow equals min cut without an assumption that an irrational-capacity algorithm terminates.

A minimum cut has capacity at most one and hence cannot cut a middle edge of capacity two. For a fixed left set \(\mathcal A\), it must contain \(\mathcal N(\mathcal A)\) on the right, and its least capacity is \(1-Q(\mathcal A)+Q(\mathcal N(\mathcal A))\). Completing the optimal subcoupling with its residual marginals proves

\[
\mathfrak d(Q)=\min_{\pi\in\Pi(Q,Q)}\pi(S\cap T\ne\varnothing)
=\max_{\mathcal A}\{Q(\mathcal A)-Q(\mathcal N(\mathcal A))\}
\le\delta.
\tag{CT4}
\]

The residual product cannot add positive disjoint mass: such a pair would permit extra flow on an unsaturated capacity-two arc. Thus the completion realizes the minimum, rather than only one inequality.

For any \(\mathcal A\), put \(\mathcal F=\mathcal A\setminus\mathcal N(\mathcal A)\). Symmetry of disjointness makes \(\mathcal F\) pairwise intersecting, and \(\mathcal N(\mathcal F)\subseteq\mathcal N(\mathcal A)\setminus\mathcal A\). Therefore the maximum in CT4 is unchanged if restricted to pairwise intersecting families. Such a family need not have a common vertex.

Equivalently,

\[
\mathfrak d(Q)=\max\left\{E_Qh:\ -1\le h\le1,
\ h(S)+h(T)\le0\text{ whenever }S\cap T=\varnothing\right\}.
\tag{CT5}
\]

For any admissible \(h\), the average of \(h(S)+h(T)\) is at most twice the meeting probability under every coupling. The three-valued witness \(1_{\mathcal F}-1_{\mathcal N(\mathcal F)}\) attains CT4. This is a bounded one-component lower certificate. It supplies no positive expectation in the critical limit until such a witness is found and estimated in the actual \(Q_N\) law.

## 4. Stability, observation and the count-only limitation

The Hall formula in CT4 immediately gives

\[
|\mathfrak d(Q)-\mathfrak d(Q')|\le2\|Q-Q'\|_{\rm TV}.
\tag{CT6}
\]

The factor two comes from the two set probabilities and is sharp on the two-singleton alphabet as checked analytically in the source. A finite observation can be used if its declared contact relation certifies contact for every pair of original states with those observations. Empty or insufficient observations cannot be assigned geometric facts merely from their names; self-loops in the observation relation retain the source's stated convention. These conditions prevent a false lower certificate created by loss of geometric information.

For the source-mass observation \(Z(S)=w(S)/W\), \(W=\sum_xw_x\), the cited single-visit identity gives

\[
E_Q Z(S)=\frac1{WV}\sum_xw_xF_x^2
\le\frac{\sup_xF_x^2}{V},\qquad F_x=E[M_w\sigma_x].
\tag{CT7}
\]

The count-only transport relaxation in the source is at most \(2E_QZ\). The actual smooth critical source has \(\sup F_x^2/V\le C/N\), using the previously retained source-profile and sliding infrared bounds. Hence this count-only certificate is at most \(C/N\) and cannot supply a positive critical limit. It is an upper bound on this relaxation; it is not an upper bound on the physical \(\delta_N\) or on the full geometric \(\mathfrak d(Q_N)\).

The source's eight-spin crown example reports a strict improvement from a collective bounded witness. Its admissibility follows analytically from the intersecting core-set geometry. The displayed optimal rational flow and the reported physical deficit were not recomputed by root and are not used as independently verified numerical evidence. The row/column and pair-family comparisons in that manuscript are abstract component laws unless stated otherwise; none is a construction of a critical cubic Ising field.

## 5. Research consequence

The transport certificate is a sound sufficient route to a positive physical fourth deficit. It avoids a false converse between independent augmented contact and native physical contact, and it uses the dominated switched marginals directly. Its key unproved premise is still an actual critical geometric witness with expectation bounded away from zero. The finite optimization theorem, observation stability and the finite crown example do not establish that premise.

The result is retained as an independently reconstructed peer input. Its status is equal to every other unit's proved finite result and remains subject to its explicit assumptions. It does not resolve fixed pure-power normalization, the full-sequence law, the non-Gaussian critical witness or the conformal hierarchy. No action was taken on the peer's files, publication workflow or reported checks.
