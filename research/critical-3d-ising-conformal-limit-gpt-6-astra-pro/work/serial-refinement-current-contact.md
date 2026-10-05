# Serial refinement of source-current clusters: an exact contact formula

Research date: 2026-10-05. Read starting main: `b1dc007ec7b05d9265eae84f8639e8364dd5ec91`. Original obligation investigated: O3. Only the existing pro unit is writable; the predecessor remains read-only. No original CFT obligation is completed.

This note proves an exact all-graph relation under a transformation that preserves every spin observable on the original vertices. Replace an edge by a path, choosing its couplings so that the product of their hyperbolic tangents equals the original hyperbolic tangent. Source weights on new vertices are zero. The original spin marginal and physical fourth defect are unchanged. The augmented source-current collision probability is generally NOT unchanged: its increase is an explicit, independently activated contact between two disjoint projected clusters. The complete projected cluster law is also preserved, including repeated source endpoints.

This is not a reverse inequality for the fixed cubic lattice. It identifies exactly which part of an augmented-cluster comparison is sensitive to serial refinement and gives the sharp supremum over all such refinements of a fixed finite graph. It does not prove or refute the still open same-source comparison A <= 2 delta. Unlike a single-edge weak-coupling heuristic, the formula retains all base-graph loops and all contacts simultaneously.

## 1. Fixed source and exact spin marginal

Let H=(V,E) be a finite graph with finite strictly positive couplings K_e and no fields. Disconnected graphs are allowed. Put t_e=tanh K_e in (0,1). A zero-coupling edge can simply be removed; self-loops are omitted. Fix nonzero weights w_x>=0, and define

\[
 M_w=\sum_{x\in V}w_x\sigma_x,\quad
 v_w=E M_w^2,\quad D_w=-\kappa_4(M_w),\quad
 \delta_w=D_w/(2v_w^2).
 \tag{1}
\]

Choose an ordered endpoint pair with probability w_x w_y G_xy/v_w. Endpoints with x=y are included: their current parity is empty, but x remains a marked vertex. Given the pair, sample independent currents n_1,n_2 with respective sources {x} triangle {y}, and empty. Their union component at the mark is C, with law Q_w^H. Let

\[
 A_H=P(C_1\cap C_2\ne\varnothing),\qquad C_1,C_2\text{ independent with law }Q_w^H.
 \tag{2}
\]

The standard finite switching formula identifies delta_w with the corresponding two-SOURCED-current connection probability. This is the physical quantity, not (2). The earlier [source-average note](source-averaged-current-transfer.md) supplies the full definitions and a separately checked subset algorithm. The only imported current convention is the usual weight product K_e^(n_e)/n_e! and parity-source conditioning; the edge calculations below are direct sums of these weights.

For every e=uv replace e by a path with m_e>=1 edges and fresh internal vertices. Different path interiors are disjoint and contain no source weights. Require

\[
 t_e=\prod_{r=1}^{m_e}t_{e,r},\qquad 0<t_{e,r}<1.
 \tag{3}
\]

Write tilde H for the refined graph and retain w on V, zero elsewhere. Summing the zero-field internal spins of a path gives a positive factor times 1+t_e sigma_u sigma_v. For instance this follows by expanding product_r (1+t_(e,r) sigma_(r-1) sigma_r): summing each internal spin leaves only the empty and the full path edge selections. The common product of cosh factors is independent of the endpoint signs. Doing this independently on every path proves

\[
 \boxed{\mathcal L_{\widetilde H}(\sigma_V)=\mathcal L_H(\sigma_V).}
 \tag{4}
\]

Thus all original-spin joint moments and every source distribution, v_w, D_w and delta_w are identical. No cumulant or coupling monotonicity is invoked. This is an exact marginal identity, not a universality claim concerning newly weighted internal spins.

## 2. Exact projection of the marked double-current cluster

For one edge write c=cosh K and t=tanh K. The sum of current weights with even multiplicity is c, with odd multiplicity c t, and with even positive multiplicity c-1. For TWO currents, classify an edge by whether their union is open and their two parities. The five unnormalized weights are

\[
\begin{array}{c|ccccc}
(\text{open},a,b)&(0,0,0)&(1,0,0)&(1,1,0)&(1,0,1)&(1,1,1)\\ \hline
\text{weight}&1&t^2/(1-t^2)&t/(1-t^2)&t/(1-t^2)&t^2/(1-t^2).
\end{array}
\tag{5}
\]

These are infinite multiplicity sums, not a cutoff approximation.

Every new degree-two vertex is unmarked. Consequently each individual current has the SAME parity along every edge of one replacement path. If either parity is odd, the union opens every subedge. Define a coarse edge as open if the whole replacement path is open in the union. Write q_(e,r)=t_(e,r)^2, q_e=t_e^2, and C_e=product_r cosh(K_(e,r))^2. Summing the interior states gives the five coarse weights

\[
 C_e(1-q_e),\quad C_eq_e,\quad C_et_e,\quad C_et_e,\quad C_eq_e.
 \tag{6}
\]

For parity (0,0), union edges are independently open with probabilities q_(e,r) before conditioning on the coarse open/closed state. This proves the first two entries; the odd entries are products of cosh and sinh sums. Formula (6) equals (5) at the effective t_e, multiplied by the common factor C_e(1-q_e). The factor does not depend on the five-state choice. All parity constraints at original vertices are exactly the coarse constraints.

It follows that the full coarse parity/support configuration has the base double-current law for every fixed original endpoint pair. The common factors cancel in the conditioned normalization. Endpoint mixing also agrees by (4). In particular

\[
 \boxed{\widetilde C\cap V\ \stackrel{\mathrm{law}}=\ C\sim Q_w^H.}
 \tag{7}
\]

A marked empty-source current caused by x=y is covered by the same argument. A closed coarse edge may contain open fragments in its interior; those fragments cannot connect its two original endpoints and hence cannot change (7).

Conditioned on the complete coarse configuration, internal configurations on different replacement paths remain independent. On a CLOSED coarse edge their law is simply independent Bernoulli(q_(e,r)) indicators conditioned not to be all open. This description will be used for each of the TWO independently sampled augmented clusters.

## 3. Collision invisible to the original vertices

Project two independent refined clusters onto S,T subset V. If S intersects T, their refined clusters already intersect. Suppose S and T are disjoint. An internal collision can occur only on an edge with one endpoint in S and the other in T: a degree-two path has no other entrance, and a cluster cannot enter an interior component disconnected from both endpoints. Both corresponding coarse edges are closed, each in its own double-current sample.

On such a path orient the first cluster from left to right, the second from right to left. The visited path vertices are their initial open prefixes. Let q=product_(r=1)^m q_r. Before conditioning, the probability that these prefixes meet is

\[
 q\left[1+\sum_{r=1}^m(1-q_r)\right].
 \tag{8}
\]

Indeed an entirely open first path has probability q. If its first closed edge is r, its prefix has probability product_(j<r)q_j times (1-q_r), and meeting requires the second path to open edges r,...,m. Multiplication gives q(1-q_r). Summing these disjoint first-failure events proves (8), with nonuniform q_r permitted.

If either full path is open, the prefixes necessarily meet. This event has probability 2q-q^2. Subtract it from (8) and divide by (1-q)^2 to obtain the contact probability under the two coarse-closed conditions:

\[
 \boxed{\gamma(q_1,\ldots,q_m)
 =\frac{q[\sum_r(1-q_r)-1+q]}{(1-q)^2}.}
 \tag{9}
\]

For m=1 it is zero. For m>=2 it is strictly positive. Meeting at an internal vertex is the event being counted, not merely overlapping occupied edges. Independence of the two cluster samples is essential.

Denote (9) for edge e by gamma_e, and let E(S,T) be the original edges joining S to T. Path interiors are independent conditional on both full coarse configurations. Moreover each conditional contact probability depends only on its own path parameters; it is the same for every compatible coarse configuration. The product formula therefore survives conditioning only on S,T. This proves the main theorem:

\[
 \boxed{A_{\widetilde H}=A_H+
 E_{Q_w^H\otimes Q_w^H}\left[
 1_{S\cap T=\varnothing}
 \left(1-\prod_{e\in E(S,T)}(1-\gamma_e)\right)\right].}
 \tag{10}
\]

All contacts and all base-graph loops are retained. No probability weights from the source mixture are discarded. Formula (10) does not assert that separate contact contributions can be added without their product correction.

For a transparent exact example, take H to be one edge with t=1/4 and w=(1,1). Its cluster law gives singleton probabilities 3/8 each and whole-edge probability 1/4. Replace the edge by two edges with t_1=t_2=1/2. Then gamma=1/25, and

\[
 \boxed{\delta_H=\delta_{\widetilde H}=7/10,\quad
 A_H=23/32,\quad A_{\widetilde H}=73/100,\quad
 A_{\widetilde H}-A_H=9/800.}
 \tag{11}
\]

Every moment of the original source is identical despite the different augmented collision. This is a pair-ferromagnetic, source-averaged example, not a comparison with fixed four distinct endpoints.

## 4. Sharp bounds and the supremum over all serial refinements

For a fixed effective q in (0,1), union bounds give sum_r(1-q_r)>=1-q. Also 1-x<=-log x, so

\[
 0\le\gamma\le\gamma_*(q):=
 \frac{q[-\log q-1+q]}{(1-q)^2}<\frac12.
 \tag{12}
\]

The last strict inequality is equivalent to 1-q^2+2q log q>0. This function is zero at q=1 and has derivative 2(1-q+log q)<0 on (0,1), proving positivity to its left. The limit of gamma_*(q) as q tends to one is 1/2, by two Taylor derivatives. The upper bound is not attained by a finite nontrivial partition at fixed q: 1-x<-log x for x<1.

With the number m of subedges fixed, AM--GM gives the sharp value

\[
 \boxed{\gamma\le\gamma_m^{\max}(q)=
 \frac{q[m(1-q^{1/m})-1+q]}{(1-q)^2},}
 \tag{13}
\]

attained by equal q_r=q^(1/m). These maxima tend to gamma_*(q) as m tends to infinity. A particular refinement also increases the contact probability: replacing a subedge probability ab by a,b in (9) changes it by

\[
 \boxed{\Delta\gamma=\frac{q(1-a)(1-b)}{(1-q)^2}>0.}
 \tag{14}
\]

Here q is the unchanged full path product, not a new edge parameter. Thus augmented collision is nondecreasing under iterated serial refinement, while physical delta is invariant.

For the fixed FINITE base graph the supremum over all finite serial refinements is consequently

\[
 \boxed{\sup_{\widetilde H} A_{\widetilde H}=A_H+
 E\left[1_{S\cap T=\varnothing}
 \left(1-\prod_{e\in E(S,T)}(1-\gamma_*(t_e^2))\right)\right].}
 \tag{15}
\]

Equal subedges with lengths tending to infinity approach every gamma_* simultaneously; the finite graph and bounded integrand justify passage to the limit. This is not an assertion of convergence of an infinite-volume current process.

Put B(S,T)=sum_(e in E(S,T)) gamma_*(t_e^2). The elementary bounds product(1-gamma)<=exp(-B) and the union bound imply that the excess in (15) lies between

\[
 E[1_{S\cap T=\varnothing}(1-e^{-B(S,T)})]
 \quad\text{and}\quad
 E[1_{S\cap T=\varnothing}\min\{1,B(S,T)\}].
 \tag{16}
\]

Thus repeated subdivisions cannot be counted as an unbounded number of independent new opportunities on one base edge. Their exact cost saturates at gamma_*(t_e^2). Many different base-edge contacts remain a collective quantity.

## 5. One-terminal decorations are different

Attach any finite source-free zero-field ferromagnetic graph J to H at exactly ONE original vertex v, with no other shared vertices or edges. Then the original spin marginal, physical defect, projected marked-cluster law AND augmented collision A are all unchanged.

For spins, the conditional partition function of J given sigma_v is independent of its sign by spin flip. For each current, all vertices of J except possibly v have even parity; the handshaking identity forces its parity contribution at v to be even too. Therefore the current weights on J factor independently of the coarse constraints, and its only possible effect on a marked base cluster is to attach some vertices at v. Two clusters can meet inside J only if both contain v, in which case they already meet on H. This proves the assertion for arbitrary loops inside J, not just for dangling tree leaves. It requires zero source on J\{v}.

The distinction prevents a false amplification device: adding a large hidden source-free one-terminal block does not by itself raise A. A two-terminal serial decoration can raise A, exactly as (10) specifies.

## 6. Relation to the physical loop-compensation problem

The earlier general-graph decomposition writes A-delta as a nonnegative induced-partition compensation. Since (4) preserves delta, (10) is equally an exact formula for the INCREASE of that compensation. It is new information about the comparator, not a positive lower bound on the original physical connection.

In particular any proposed graph-uniform inequality A<=C delta that is to remain valid under exact serial spin marginalization must also bound the right side of (15) by C delta_H. This is a necessary sharpened test on the unrefined graph. The present proof does not establish it, even for C=2; all reported examples are calibration, not evidence of a universal bound. The earlier complete-graph obstruction to a factor tending to one with the maximum edge coupling is preserved.

For a fixed finite box of the actual critical Z3 model, (4) and (10) are valid on its serially decorated graph. Exhausting by decorated copies of free boxes proves the ORIGINAL-SPIN marginal identity in the infinite critical free state for each fixed finite spin source. This does not identify the full augmented infinite-current clusters, exchange finite-box cluster probabilities with their infinite limits, or convert refined-edge contact into a source-normalized positive critical defect. Internal edges can become strongly coupled under finer subdivisions; the transformed graph is not the original homogeneous nearest-neighbor model. No lattice universality is presumed.

The bounded investigation has therefore produced a complete exact coarse/fine relation, rather than settled the needed reverse comparison. The next original-target input would be a source-normalized contact/partition bound on the ACTUAL critical lattice or a direct two-sourced-current meeting lower estimate. Further decorative-graph variants without such an estimate should not be treated as progress on O3. Pure-power amplitude, full-limit uniqueness and special conformal covariance remain separate open obligations.

## Verification

The checker independently computes full original-spin marginals and refined induced-subgraph current-cluster laws, then compares their projection and complete collision probabilities with (10). A separate five-state edge-current enumeration sums all multiplicities on smaller examples. Independent Bernoulli prefix enumeration verifies (8)--(9); overlapping cycles and a subdivided cube test the full contact product. Tests retain source-free vertices, repeated endpoints and disconnected source components. The one-terminal decoration guard is checked independently.

Sharp supremum and all-size statements follow from the explicit proof, not floating-point searches. No independent-agent review, proof-assistant certification, complete-history validation or literature-priority claim is made. The source record identifies the finite switching convention, inherited computational oracle and the absence of CJN coupling monotonicity from the derivation.
