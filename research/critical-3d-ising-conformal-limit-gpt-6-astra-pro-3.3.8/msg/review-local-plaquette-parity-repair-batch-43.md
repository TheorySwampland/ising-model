# Complete nonauthor review: local plaquette parity repair

**Unit:** Ising 3.3.8. **Batch:** 43.
**Reviewer:** `/root/matching_audit`.
**Mathematical author:** `/root/global_route`.
**Disclosed scope-check suggestions:** `/root`, not an independent reviewer.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, complete LP1--LP18 and all unnumbered arguments.
**Mandatory mathematical corrections:** **0**.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen target and actual complete reading

The target is
[LP43 main](../work/local-plaquette-parity-repair-batch-43.md),
with its separate
[submitted formation](formation-local-plaquette-parity-repair-batch-43.md).

| Target | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| Main | 534 | 23554 | 57d8402a0365b3931d3228e3d036da92f77ce8b47768f659b052e51cf0eafb90 | e7786c692b8806e2cce86e69c9af38eea5cc8b20 |
| Submitted formation | 173 | 10414 | 06513f7e27fad7c47a69865631f025ad2224d0d1393b4ed6582d0128ba049fd2 | c64f4f203de7da1a3551d05a91f38e9e9af3ff4e |

The reviewer actually read the entire main in separate complete,
unclipped displays 1--270 and 271--534. The complete formation173
was read in one unclipped display. Both identities matched the
submission before proof checking. After the complete mathematical
audit and operative source reread, they were recomputed at clock
2026-10-12 20:27:15 UTC and still matched. The main's LP1--LP18
labels appeared exactly once and in order. No main or formation
byte was edited by this reviewer.

The reviewer contributed none of the coordinate filling, retained
plaquette proof, support map, linear selector, quotient mass formula
or strict full-lattice example. Root's scope suggestions are
disclosed by the manuscript and formation and are not counted as
a nonauthor vote. The reviewer's earlier complete GR42 and VB44
reviews are context, not contributions to LP43. In particular the
separately formed moment theorem is not a mathematical premise of
this review. This is one complete independent review of the exact
frozen LP manuscript, including its unnumbered proofs and example.

## 2. Fixed lattice graph, feasibility and geometric constants: LP1--LP2

The deterministic theorem concerns the full NN edge set of Z^3,
with a finite deleted subset K and every vertex retained. Chains
are finite and have coefficients in F_2. The statements do not
silently replace the ambient graph by a finite box, a periodic
graph or a graph missing additional plaquettes.

For an edge in one coordinate direction, either of the two other
coordinate directions and either side determines an incident unit
plaquette. There are exactly four. Hence the number touching K is
at most 4|K|, with repeated counting harmless. Each such plaquette
contains at least one K edge, so has at most three retained boundary
edges. Taking their union proves |P(K)|<=12|K|.

For a fixed edge of a square, each of its two remaining vertices
is a NN translate of one of that edge's endpoints. Thus every
vertex in T(K) is at l1 distance at most one from V(K), proving
the last assertion in LP2. Empty K gives empty plaquette, edge
and vertex sets, consistent with all three bounds.

Necessity of even parity in each deterministic H-component follows
by summing degrees of any finite F_0 inside that component.
Conversely, pair the finitely many marked vertices within each
component and take finite connecting paths. Their symmetric
difference has the required boundary. This works for infinite
components and requires neither connected H nor finite random
FK clusters. It is a feasibility criterion, not a cost estimate.

## 3. Complete finite plaquette filling: Lemma 1

The first contraction starts at the minimum third coordinate m
of the finite chain's edge endpoints. For each horizontal edge
above that plane, the indicated vertical stack has boundary its
top edge, its translate at height m, and its two vertical sides.
Each internal horizontal edge appears twice within a stack and
cancels. Taking a symmetric difference of stacks preserves this
boundary calculation, even if different stacks overlap.

Every original horizontal edge strictly above m is removed once;
no other stack boundary adds a horizontal edge there. All new
horizontal edges are at height m, and no edge below m is introduced.
The resulting chain remains even because boundary of boundary
vanishes over F_2.

If a vertical edge remained in a column, choose one with the
highest upper endpoint. That vertex is above m and has no
horizontal edge and no vertical edge above it. There is exactly
one remaining downward edge there, so its degree is one. This
contradicts evenness and excludes every vertical edge. The chain
has therefore been pushed into the plane x_3=m.

The second contraction applies the same argument to first-axis
edges above the smallest second coordinate n in that plane.
After it, any remaining second-axis edge would have a highest
endpoint of degree one above the line. There are consequently
no such edges. A finite nonempty even graph cannot lie in a
copy of the integer line, since an extreme occupied edge has
a degree-one endpoint. The final chain is empty.

Both stack collections are finite: the original chain, its first
image, and every integer displacement being used are finite.
Adding the two plaquette collections gives precisely the original
chain as its boundary. The empty-chain branches of the argument
are correctly specified. This is a complete elementary filling
proof, including disconnected chains and overlapping cycles.
No unproved homology statement or bound on filling area or
diameter is needed for the later local restriction.

## 4. Retaining the complete label and the simultaneous section: LP3--LP7

For a feasible B choose a finite F_0 in H with the same vertex
boundary. C=B symmetric-difference F_0 is finite and even, so
Lemma 1 applies. Every discarded plaquette in S minus Q(K) has
boundary disjoint from K. Consequently discarding them changes
no coefficient on K, and the retained boundary C' has exactly
C' intersect K=B, not merely the same vertex boundary as B.

The remainder F=C' minus K is contained in P(K). Since C'=B
symmetric-difference F is even, partial_1 F=partial_1 B. The
cardinality and vertex-radius claims follow directly from LP2.
This proves all of LP3, including cyclic B, disconnected H and
finite isolated components. The potentially distant F_0 and the
potentially large filling have disappeared from the final bound.

For LP4, a source set in the left intersection has a representing
B in K and a finite repair in H, so LP3 places a representative
in P(K). The reverse inclusion follows from P(K) subset H.
Keeping the intersection with im partial_K is essential: the
boundary image of P(K) can include marks outside V(K).

The restriction of a plaquette boundary to K is a finite linear
map over F_2. The restriction proof above supplies a preimage of
every feasible B under d_K. Conversely, a preimage S with d_K(S)=B
has retained boundary (partial_2 S) minus K in P(K), with the same
vertex boundary as B. Hence its image is exactly the feasible
label set, proving LP5--LP6 as an equality of complete edge labels.

Finite Gaussian elimination with fixed orders chooses basis
columns for the image and their preimages, giving a linear section
on that image. Composing the section with boundary and restriction
to H proves LP7. All these maps are linear, so the selector respects
symmetric difference, including the zero label. It is determined
by K,B before the FK sample and before source weights. The paper
does not claim optimal edge count or optimal mass cost for it.
The existence of this section does not assign a conditional FK
law to the chosen repaired configuration.

## 5. Actual vacuum support and infinite probability scope: LP8--LP9

The stochastic statements use finite positive beta_c and the
canonical free law on the original full cubic lattice with exactly
K deleted. A finite retained repair F is all open with probability
at least t^{|F|}>0. Successively conditioning its edges in finite
free boxes gives this bound from the lower single-edge open
probability t=p/(2-p). The fixed-cylinder bound survives the free
limit. If F is open, finite degree parity shows every open cluster
has even A parity.

Conversely, a configuration with even A parity in every cluster
provides finite open paths pairing the finite marked set within
its clusters. This gives a finite retained repair. Thus feasibility
is equivalent to g_A>0, with no finite-cluster assumption in this
argument. Infeasible labels have probability zero.

The exact density and original vacuum restriction in LP8 are
adopted from the previously reviewed GR/PM identity. Since t>0
and Z_K>=1, its q_K(B) is positive exactly when g_{partial B}>0.
Combining that criterion with LP6 proves the full support equality
LP9. Empty and nonempty even labels are included. The measure
on this image is the actual t^{|B|}g/Z law, not a uniform measure
on a vector space and not a chosen positive-label event.

## 6. The direction of every cost bound: LP10--LP13

Opening retained edges has nonnegative source-square increment
and adding more proposed edges can only increase that increment.
For feasible labels the finite local family is nonempty by LP3,
so its minimum exists. It is a subset of the global family, which
proves global cost<=local cost. The selector is one member of the
local family, and is itself contained in P(K). This proves the
entire pointwise chain LP11, ending at W^2.

For infeasible labels the global zero convention from GR is
retained, no local minimum is asserted, and their q mass is zero.
For empty A the empty repair gives zero global and local minima,
although a particular nonzero even B may have a nonempty selector.
The inequalities still hold. They also include zero source weights.

Averaging the pointwise chain with the genuine q weights and
fresh phi_H gives LP12. The last all-P wiring bound is independent
of B and the feasible q masses sum to one. The earlier GR actual
response comparison separately gives LP13. Combining the two
expectation inequalities bounds only the global certificate by
min(V_E,phi_H W_K).

Neither inequality supplies R_K<=phi_H W_K or local certificate
<=R_K. The minimum with V_E also cannot be moved inside the fresh
expectation merely from these two bounds: a global expected bound
does not give the required per-sample bound by V_E. The manuscript
keeps all of these directions and averaging levels distinct.

## 7. Exact quotient and full source masses: LP14--LP15

There are at most |T(K)| distinct lower clusters meeting T(K).
Replacing each by one vertex and using the P(K) edges gives a
finite quotient graph. Existing connectivity is already encoded
by these vertices, so opening P(K) merges precisely the clusters
in each component of the quotient. A lower cluster not touching
T(K) has no incident added edge and cannot merge in this operation.

For each component, its new square is the square of the sum of
its full lower cluster masses. Subtracting their previous squares
and summing components proves LP14 exactly. Repeated appearances
of one lower cluster are counted once; loops cause no change and
parallel edges do not affect the component calculation. Empty
P(K) gives the empty sum. Infinite lower clusters are permitted,
because there are finitely many touched clusters and w is summable.

Merging all touched clusters into a single class adds only
nonnegative cross terms between different quotient components.
This proves LP15. Both formulas require full cluster masses,
including source beyond any fixed buffer. Truncating those masses
to T(K) decreases them and cannot serve as the claimed upper
bound on the actual full-source increment.

## 8. Full-cubic strict gap, cylinder probability and true q: LP16

For the single deleted horizontal edge, its four incident
plaquettes give exactly four three-edge branches. Their eight
internal vertices are the stated distinct set U; no extra edge
between branches is introduced into P(K).

The given segmented detour expands to the ten distinct vertices
u, (-1,0,0), (-1,1,0), (-1,2,0), (0,2,0), (1,2,0),
(2,2,0), (2,1,0), (2,0,0), v. Successive vertices differ by
one coordinate unit. Hence it is a simple nine-edge retained
path, contains no deleted edge and avoids every vertex of U.
Its edges are therefore disjoint from the entire imposed closed
edge set J incident to U. Nearest-neighbor adjacency between a
detour vertex and a source vertex causes no conflict: that joining
edge is not part of the detour.

In every sufficiently large free box, each prescribed open edge
has conditional probability at least t and each prescribed closed
edge at least 1-p. The finite set of compatible prescriptions has
probability at least t^9(1-p)^{|J|}. This cylinder probability bound
passes to the actual infinite phi_H. No values of remote edge
bits or infinite connectivity event have been conditioned upon.

On this event all eight source vertices are singleton clusters.
The endpoints u,v belong to one common zero-mass cluster, and
every other cluster also has zero source mass. The already open
detour is a feasible global repair of zero addition cost, proving
the first equality of LP16.

At an internal vertex of a P(K) branch, even boundary requires
its two incident selected bits to agree. Each branch is therefore
selected completely or not at all. The endpoint parity requires
an odd number k of branches, so k=1 or 3. Opening them merges
2k unit-mass singletons into the already common zero-mass endpoint
cluster. Its increment is (2k)^2-2k, whose minimum is two.
Opening all four branches instead merges all eight unit masses,
at cost 64-8=56. This proves every number in LP16.

The lower configuration already satisfies I_A on this event.
It can itself be an admissible ordered upper configuration with
zero increment. Thus the restricted positive cost cannot supply
GR's pointwise lower bound against every admissible upper
configuration. This demonstrates the exact failed localization;
it does not assert an unproved inequality about all local-cost
averages versus R_K.

For K a singleton, LP8 gives q_K(K)=t g_A/(1+t g_A).
A fixed three-edge retained branch has all-open probability at
least t^3, so g_A>=t^3. The function s mapsto ts/(1+ts) is
increasing, giving q_K(K)>=t^4/(1+t^4). This is the true
full-lattice label probability, with its actual correlation
normalizer, not the isolated-cycle normalizer from GR.

The empty-label costs are both zero. For the other label the
local-global gap is everywhere nonnegative and at least two on
the cylinder event. The independent label/fresh-FK averaging
therefore gives the unnumbered strict bound

\[
 \mathcal P_K^{\rm loc}-\mathcal P_K
 \ge 2q_K(K)\phi_H(\mathcal E)
 \ge \frac{2t^{13}}{1+t^4}(1-p)^{|J|}>0.
\]

Both factors are probabilities in the specified original finite-
deletion experiment. No explicit value of g_A or R_K is needed.
The source has finite support U and has not been identified with
the original Gaussian source or a macroscopic scaling family.

## 9. Original two-step buffer and source/history quantifiers: LP17--LP18

The actual SP rule queries from the current odd-trail vertex;
that vertex belongs to V_h, including the initial endpoint.
Thus every queried edge has one endpoint in V_h, even when its
answer is zero. Its other endpoint lies at distance at most one.
Consequently V(K_h) is contained in V_h+B_1, and LP2 gives
T(K_h) subset V_h+B_2. The genuine empty diagonal has empty
V_h,K_h and T(K_h), as required by LP17.

Proper critical completion makes each K_h finite almost surely
under the fixed-source pair law and its countable source mixture.
The prior endpoint weight remains w_xw_yG_E(x,y)/V_E(w), with
w nonzero and summable when that normalizer is used. The original
vacuum is independent of the history; conditional on the history,
the lower deleted FK sample is fresh and independent of the vacuum.

Apply LP12 to each fixed finite K_h and then average. Every
integrand is between zero and the fixed W^2, so LP18 is integrable
without a moment of |K_h|. The separate expected bound by V_E(w)
still concerns the global certificate. No bound on W_N uniform
in a moving normalization, uniform completion tail, or physical
mesh limit is supplied by this finite-buffer argument.

The deterministic repairs and quotient identity also apply to
history-dependent 0<=z_h<=w with the same original nu_w. Vanishing
source in the two-step buffer does not remove source carried by
remote portions of lower clusters meeting it. Those portions are
still in the full masses in LP14. The conclusions correctly stop
short of proving either global-certificate collapse or a positive
normalized original-law response from buffer geometry alone.

## 10. Exact sources, actual coverage and execution

The prior owned source identities were recomputed with the final
main check. Their previous complete reading was performed by this
reviewer, and is reused without counting author reading as its own.

| Source | LF / bytes | SHA256 | Git blob | Actual reviewer scope |
|---|---:|---|---|---|
| [GR42 main](../work/geometric-parity-repair-response-batch-42.md) | 593 / 23438 | 8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442 | 594467da3c0b98bba33d73ddf1b7764ea56a239a | Prior complete 1--230, 231--445, 446--593 in this reviewer's full GR audit |
| [GR42 complete review](review-geometric-parity-repair-response-batch-42.md) | 476 / 24434 | fca90cfbf80cdeb58eff4b1d54da4881844d3d31fce8778eef9c37a62ccc923b | 2e7d2a2e38226c62620bfa7634108cfe4a2a7d14 | This reviewer's own preceding review, actually read back 1--240 and 241--476 before freeze |

The direct peer source is
[SP at 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
whole-file Git blob **eb56daf5ed8006712e83bbf71421c4c724e27535**.
This reviewer had just read its full 677 lines during the separate
VB44 review: a fresh plugin retrieval of 281--474 and separately
displayed exact cached ranges 1--280 and 475--677. For LP43 the
same immutable response's 1--140 was separately displayed and
completely reread, including the operative query and visited-set
definition SP3. This is an actual cached-source reread, not a new
remote-main survey or another agent's inherited source coverage.

Proper critical completion remains an adopted GR/SP premise.
No complete HC proof or complete peer review was newly read in
this batch. No GHS, spectral rate or VB44 moment result is needed
for the new deterministic lattice theorem or its finite-cylinder
example. No new external homology theorem, public literature
claim, search or current-model classification is asserted.

The audit explicitly checked empty K, empty and cyclic labels,
cancelled boundaries, disconnected H, isolated deterministic
components, infeasible labels, zero source weights, empty quotient
graphs, repeated touched clusters, loops and infinite clusters
with summable mass. Filling and strict-example calculations were
reconstructed analytically. Mathematical simulations, model
enumerations, numerical diagnostics, CAS and executable theorem
checkers: **0**. Python was used only through `uv run` for document
identity, label and format checks. No plugin reset or remote write
is claimed. Only this own-unit review was written; no main,
formation, predecessor, other unit or shared file was edited.

The complete local-feasibility theorem, support description,
simultaneous section, valid global upper bounds and exact full-
lattice locality gap pass in their stated scope. The result does
not pay the original moving-history cluster-mass estimate, a
positive normalized macroscopic response, the fixed pure-power
normalizer, a unique full field limit, its non-Gaussianity, OS,
clustering or complete conformal covariance. The original problem
remains OPEN. Actual author receipt, acceptance and publication
are subsequent actions and are not preasserted by this review.
