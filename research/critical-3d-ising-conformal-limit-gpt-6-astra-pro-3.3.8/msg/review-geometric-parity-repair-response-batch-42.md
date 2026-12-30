# Complete nonauthor review: geometric parity repair and outside response

**Unit:** Ising 3.3.8. **Batch:** 42.
**Reviewer:** `/root/matching_audit`.
**Mathematical authors:** `/root/global_route` and `/root`.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, complete GR1--GR26 and all unnumbered arguments.
**Mandatory mathematical corrections:** **0**.
The original non-Gaussian conformal-limit question remains **OPEN**.

## 1. Frozen target, actual reading and independence

The target is the frozen
[GR42 main](../work/geometric-parity-repair-response-batch-42.md),
with its separate
[formation record](formation-geometric-parity-repair-response-batch-42.md).

| Object | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| Main | 593 | 23438 | 8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442 | 594467da3c0b98bba33d73ddf1b7764ea56a239a |
| Submitted formation | 170 | 10043 | a955e088806be9cf7c0ac4b9b97158b9c3ab162ae1442049d06773e1844d5a69 | 753755c2d9feafa8428ed9e798616d73482d1ac1 |

The reviewer actually read all main593 in three complete, unclipped
ranges: 1--230, 231--445 and 446--593. The whole formation170 was
then read in one unclipped display. Identities were recomputed after
those reads and again after the mathematical and source audit,
at the recorded clock 2026-10-12 20:06:21 UTC. The main's GR1--GR26
labels appeared exactly once in the correct order. No main or
formation byte was changed by this reviewer.

The reviewer supplied none of the geometric repair construction,
path formula, forest equality, examples or infinite-coupling passage.
The formation identifies the latter passage as a contribution of
root and the other new constructions as work by global_route.
Both are mathematical coauthors. Their checks are not counted as
nonauthor votes. This is one complete independent mathematical
review of the frozen manuscript, not a source-summary endorsement.

The reviewer's earlier MC40 and UG41 reviews are disclosed context.
Neither establishes the new geometric bound, and neither is a
mathematical premise of GR14 or GR16. The present audit does not
infer a response upper bound from their matching-collapse results.

## 2. Finite laws and the exact response: GR1--GR5

The finite graph has homogeneous finite coupling beta>0, free
boundary and zero field. Deleting K retains all vertices and all
source weights. For nonnegative summable w the full H-cluster
square S_H is a nonnegative ordered source-pair sum bounded by
W^2. Its diagonal terms are constant under edge additions and
cancel from response and repair increments.

The parity set is reduced modulo two. Independent cluster coloring
gives g_A=E_H I_A, and I_A is increasing because joining two
clusters with even A parity preserves even parity. The target
observable and the parity event are both on the same H. The
proof never changes one to a larger restoration graph while
keeping the other fixed.

GR4 is the exact PM4--PM7 density and mixture. Expanding each
inserted spin factor gives D_K=sum_B t^{|B|}I_{partial B}; its
actual expectation is the normalizer Z_K>=1. The weight of a
parity-conditioned component is t^{|B|}g_{partial B}/Z_K, so
the vacuum weights sum to one and terms with zero g have zero
weight. Decomposing the vacuum HT partition sum according to
its K restriction gives that same marginal, not an optimized
or source-conditioned label distribution.

Association of the unconditioned phi_H gives R_K>=0. Restricting
an original E configuration to H can only decrease its source
square, proving R_K<=L_K; finally V_H>=0 gives L_K<=V_E.
All are comparisons of the actual laws and full same-H observable
specified in GR5. The entire PM main and its complete review had
already been read during the reviewer's MC40 audit; their precise
identities and the reused read scope are recorded below.

## 3. Feasibility, finite witnesses and the measurable cost: GR6--GR8

For a finite even A, a finite F with partial F=A can exist only
when each deterministic H-component contains an even number of
marks. Indeed, all F edges lie within those components, and the
finite total degree sum in each one is even. Conversely, pair
the finitely many marks inside each component, take finite paths
joining each pair, and take their symmetric difference. There
are finitely many paths and their boundary is exactly A. This
argument also applies when a deterministic component is infinite.

With strictly positive coupling on present edges, a fixed finite
F has all its edges open with probability at least t^{|F|}>0.
The single-edge conditional open probability is at least t,
and successive conditional averaging proves that bound. If all
F edges are open, no F edge crosses an open component. Summing
the finite F degrees within that component shows that its A
parity is even. Thus feasibility implies g_A>0.

Conversely, any configuration with I_A=1 contains finite open
paths pairing all its A marks within their open clusters. Their
symmetric difference supplies a finite F in H with partial F=A.
Hence infeasible A has I_A=0 in every configuration and g_A=0.
No assumption that an open cluster itself is finite is needed.

The convention g-cost=0 for infeasible A therefore discards only
zero-weight vacuum labels. It is not a claim that an infeasible
configuration can be repaired, or that its unrestricted matching
cost is zero. Empty A is feasible and admits the empty F at zero
cost. Nonnegative weights make every actual addition increment
nonnegative and bounded by W^2, proving GR8.

On a countable graph the finite subsets of its edge set form a
countable family. Connection indicators are measurable, so both
source squares and every fixed-F increment are bounded measurable
functions. Their countable infimum is measurable. No measurable
choice of an optimizing F is required, and attainment on an
infinite graph is not asserted.

Removing a cycle from finite F preserves its boundary modulo two
and only removes proposed added edges. Since S is increasing,
this cannot increase the repair cost. Repetition ends in a finite
forest. The cost is still the full source-square increment;
erasing cycles does not make it an additive edge-length functional.

## 4. All admissible upper configurations and the path formula: GR9--GR12

Fix feasible A. For every feasible F, omega union F is an upper
configuration with I_A=1, as proved by the finite degree-parity
argument above. Thus the infimum over arbitrary admissible upper
configurations is no greater than the repair infimum.

For the reverse inequality, any admissible omega' contains finitely
many finite paths pairing its marked vertices within its open
clusters. Their symmetric difference F has boundary A and is
contained in omega'. Since omega itself is also contained in
omega', so is omega union F. Monotonicity of S bounds the cost
of this particular finite repair by S(omega')-S(omega). Taking
infima proves the opposite inequality and hence GR9 exactly.

This proves GR10 for every ordered pair satisfying the parity
constraint, without requiring that the two configurations differ
on only finitely many edges. For feasible A, GR9 also justifies
the stated pointwise optimality: any function of the lower
configuration that bounds every admissible increment must be
at most their infimum. This is not a transport optimum, and it
does not prescribe the law of an upper minimizing configuration.
For infeasible A there is no admissible upper configuration;
that pointwise optimality statement is used only in the explicitly
feasible scope of GR9.

Under every repair, each resulting cluster contains an even
number of lower A-odd clusters. Pair those odd clusters within
each resulting cluster. Its source-square increment is
2 sum_{i<j}M(C_i)M(C_j), containing all the selected products and
other nonnegative cross terms. Combining these pairs gives a
perfect matching of the entire lower odd-cluster list. Therefore
each repair costs at least the unrestricted minimum, and taking
the repair infimum proves GR11 for feasible A. Zero-mass and
unmarked intermediate clusters remain present. No comparison is
claimed for infeasible labels.

For A={u,v}, every finite F with that boundary contains a path
from u to v: the F-component of u cannot have u as its only
odd-degree vertex. A simple path can be extracted, and discarding
the remaining F edges only lowers the cost. Conversely each
simple u-to-v path is feasible. Opening such a path merges all
and only the distinct lower clusters it meets. It follows that
its exact increment is the square of their total mass minus
their individual squares. This proves GR12, including repeated
visits to one lower cluster, which is counted only once. The
formula contains intermediate cluster mass, not a path-length
or a path-open probability surrogate.

## 5. Finite conditional transport and the actual q average: GR13--GR16

For g_A>0 and bounded increasing f, unconditioned FK association
gives E_H(f|I_A=1)>=E_H f. The finite ordered coupling follows
from the weighted Hall inequalities recalled in the main: a
set T of lower states has the upward closure of T as its allowed
upper neighbors, with upper mass at least lower mass of T.
A unit flow therefore couples the two actual marginals with
edgewise order. The conditioned law is not assumed to satisfy
FKG itself.

Apply GR10 to this coupling. Its lower marginal is exactly phi_H
and its upper marginal exactly phi_H(.|I_A=1). Thus

\[
 \operatorname{Cov}_H(S,I_A)
 =g_A\big(E_H[S\mid I_A=1]-E_H S\big)
 \ge g_A E_H\mathfrak g_A.
\]

This is GR14 with the correct factor g_A. If g_A=0, infeasibility
and the chosen zero convention give zero on both sides. If g_A=1,
almost every lower configuration itself supplies a finite feasible
F contained in its open edges, so its repair cost and the covariance
are both zero.

Multiplication by t^{|B|}/Z_K, followed by the finite sum, gives
P_K<=R_K. The right side uses precisely q_K(B)E_H g-cost; no
g_A or partition normalizer is lost. Feasible-label GR11 gives
M_K<=P_K since all remaining labels have zero q_K. This proves
the full chain GR16. The independent original vacuum and fresh
deleted FK representation in GR15 is the same product of these
actual marginals.

The repair optimization is legitimately inside its expectation:
the pointwise bound holds against every admissible upper member
of the ordered coupling. It is not an optimization of a previously
averaged, path-specific probability inequality after observing its
sample. Neither label nor graph is resampled by the optimizer.

## 6. The infinite coupling and why no repair-infimum limit is needed

Fix H=E minus K, with K finite, and fixed finite A in the actual
critical free lattice state. Assume g_A>0. Increasing free boxes
give an increasing coupling of the lower configurations with their
canonical limit. For each pair of A vertices, a connection in the
limit has a finite open path witness and is eventually present.
There are finitely many such pairs, so the whole partition of A
eventually stabilizes. Its parity indicator therefore converges,
even though parity information is not a cylinder function.

A bounded cylinder f also converges in that coupling. Bounded
convergence passes E(f I_A) and E I_A, whose limiting denominator
is strictly positive. This proves GR17 for every such f. The
finite conditional laws are defined for all sufficiently large
boxes; equivalently one fixed feasible finite F eventually lies
in all boxes and has positive all-open probability there.

Choose a finite ordered coupling in each of those boxes and extend
both configurations by closed exterior bits. Probability laws on
the product of two countable binary edge spaces have a weakly
convergent subsequence, since that space is compact and metrizable.
The first limiting marginal is the canonical phi_H. Equation GR17
identifies the second marginal on all cylinder functions with
phi_H(.|I_A=1); these functions determine the probability law.

For each edge, the order event omega^-_e<=omega^+_e is closed
and has probability one in every finite coupling. It therefore
has probability one in the limit. The countable intersection
gives full edgewise order. The nonlocal event I_A=1 in the upper
configuration is obtained from its already identified second
marginal, not from an unjustified closed-event limit argument.

GR10 now applies pointwise to this limiting ordered pair. Its
finite parity-path witness exists even when an upper cluster is
infinite. W^2 bounds both source squares and the measurable repair
cost for each fixed summable source. Integration proves GR14 on
the actual infinite laws directly, and the finite label sum proves
GR15--GR16.

This construction never needs convergence of finite-box repair
minima, an infinite minimizing repair, or a uniform source-l1 bound
as the scale grows. The compactness subsequence concerns auxiliary
couplings for one fixed H,A; it does not select a sequence of
physical meshes or weaken the all-real-scale statement. Critical
cluster finiteness and cluster tails are not used in this new
coupling argument. The separate original-history completion input
retains its own critical hypotheses.

## 7. The forest identity: GR18--GR19

If a forest has two finite edge sets with boundary A, their
symmetric difference is a finite even subgraph of that forest.
A nonempty finite forest has a leaf of odd degree, so that
symmetric difference must be empty. Thus feasible A has a
unique finite repair set F_A.

The finite witness for I_A=1 must then be F_A itself. This proves
I_A=1_{F_A subset omega}, and the infimum cost is exactly
S(omega union F_A)-S(omega), as in GR18.

Finite free FK on a forest factorizes into independent edges
with probability p/(2-p)=t. Its countable free limit has the
same product law. Conditional on F_A being open, the other
edges retain that product law, so forcing those finitely many
edges open is an actual coupling with the two required marginals.
The expected source-square increment is exactly the expected
geometric cost. Multiplication by g_A proves the first equality
in GR19; summing with the unchanged true q_K proves P_K=R_K.

This countable-forest statement uses its own canonical free law,
finite F_A, finite added K and fixed summable source. It does not
assert that deleting finitely many edges turns the full cubic
lattice into a forest. Infeasible labels again have zero weight.

## 8. Exact NN examples and the missing pointwise moment bound

The rectangle construction has r bottom edges, one right edge
and r top edges in H. Hence L=2r+1, and its added left edge
closes a simple NN cycle of length L+1. Only perimeter edges
are present; unlisted interior NN edges are not silently added.
All its couplings have the same fixed beta>0.

With source weights one at v_0,v_1 only, the lower source square
is 2+2 omega_1 because those source vertices are adjacent along
the first path edge. The lower path bits are independent Ber(t),
so E_H S=2+2t. Endpoint connection requires all L edges and has
probability t^L. Consequently the true nonempty vacuum-label
weight is t*t^L/(1+t*t^L), exactly GR20.

The forest repair opens the full path and produces source square
four. Its mean increment is 2(1-t). Multiplying by the actual
nonempty label weight gives GR21 and the forest equality P_K=R_K.
The source normalizer and the long-path probability are retained.

For matching, an open first edge puts both source weights in
the v_0 cluster, leaving any other odd cluster with zero mass.
If that edge is closed, both odd endpoint clusters have mass
one only when every remaining path edge is open. Therefore

\[
 E_H m_A=2(1-t)t^{L-1},\qquad
 M_K=t^{L-1}P_K,\qquad M_K/R_K=t^{L-1}.
\]

This proves every factor in GR22. On the positive-probability
all-closed configuration, matching costs zero while the path
repair collects the intermediate source and costs two. The
ratio tends to zero for fixed 0<t<1, but R_K itself also tends
to zero through its factor t^{L+1}. The example is a finite NN
separation of certificates, not a positive full-lattice critical
scaling limit or its counterexample.

For the separate n-vertex path with all source weights one,
the repaired square is n^2. On the all-closed configuration
S=n, so geometric cost n^2-n exceeds S for n>=3. In the product
law, two vertices at separation d connect with probability t^d;
there are n-d unordered such pairs. Thus

\[
 E_H S=n+2\sum_{d=1}^{n-1}(n-d)t^d
 \le n+2n\frac{t}{1-t}=n\frac{1+t}{1-t}.
\]

This is GR23, and E_H geometric cost=n^2-E_H S can exceed the
lower variance by an unbounded factor. Therefore MC/UG's use
of m_A<=S cannot simply be applied to geometric repair. GR16
instead controls its genuine q_K-weighted mean, which is a
different quantity.

## 9. Original histories and dominated far sources: GR24--GR26

GR24 uses the actual ordered pair weight w_xw_yG_E(x,y)/V_E(w)
and proper terminal SP kernel, including its diagonal. Every
zero query remains in K_h; diagonal histories have K_h empty.
The credited critical completion theorem makes K_h finite
almost surely. It supplies no query-count moment, and none
is used in this argument.

The auxiliary vacuum is independent of the entire history.
Conditional on h, the other sample is genuinely fresh
phi_{E minus K_h}, independently of that vacuum. Apply the
fixed-K finite-label inequality at each history and use Tonelli
on nonnegative terms. This gives the exact triple expectation
and bounds in GR25. Its q-weighted integrand is at most V_E(w),
which proves integrability even though individual conditional
label costs can be much larger than a source variance.

For a fixed omega,F the increment is the nonnegative quadratic
sum over newly connected ordered source pairs. Hence it is
monotone under coordinatewise increases of nonnegative source
weights. Taking the infimum over the same source-independent
repair family preserves that monotonicity. Infeasibility is
also source-independent, so its zero convention causes no
exception.

For h-dependent 0<=z_h<=w, the graph and actual q_K remain
unchanged. The fixed-history repair theorem gives P_K(z_h)<=R_K(z_h).
Entrywise nonnegativity of the same-H response kernel gives
R_K(z_h)<=R_K(w), without a positive-semidefinite matrix claim.
Averaging under the original nu_w proves GR26. These probes
are chosen from h before the auxiliary vacuum label and fresh
FK sample; no label-dependent probe is substituted into a
single response comparison.

For every real N>0, the stated Gaussian is summable, its true
variance A_N^2 is positive and finite, and V_E(w_N)=1. That is
all that the final bounded application requires. There is no
improper extension of a PB N>=4 asymptotic bound to N>0 here.
The specified far mask lies between zero and w_N for any stated
radius; its law remains nu_{w_N}. No new near-error estimate,
positive repair mean or unweighted label probability is proved.

## 10. Source checks, true fourth-point interface and read scopes

The current owned dependencies reused from actual earlier reading
are as follows. Identity checks do not enlarge body-read coverage.

| Source | LF / bytes | SHA256 | Git blob | Actual reviewer scope |
|---|---:|---|---|---|
| [PM36 main](../work/parity-cluster-matching-response-batch-36.md) | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 | Prior whole 524 during MC40 review |
| [PM36 complete review](review-parity-cluster-matching-batch-36.md) | 274 / 14153 | 21ccd85e85029203ea8395d502d4f7092f6326d3d3a7110eadaca5967afa12e8 | f11717bb1fd0e488248a111ba080f7e5fec2729d | Prior whole 274 during MC40 review |

The UG41 uniform matching theorem had also just been completely
reviewed by this reviewer. It supplies context for the obstruction
being overcome; no UG proof step is a premise of GR14--GR26.
The GR author's partial FH and public-navigation reads are not
inherited as this reviewer's own reads.

For this audit, GitHub plugin calls newly retrieved the following
immutable peer ranges. Every returned range was then displayed
separately and read completely, without outer-display clipping.
The tool's SHA in each row is the whole-file Git blob, not a
claim of a whole-file body read or full peer review.

| Immutable source | Whole-file Git blob | Actual new ranges |
|---|---|---|
| [SP at 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md) | eb56daf5ed8006712e83bbf71421c4c724e27535 | 1--280 and 475--677 |
| [HV at e2b23524f92a8807ac1993f75d6ca8f174e81fa8](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss.md) | 51bce2bea74aff7f97f0d4ef39ef51636bcf4d54 | 315--550, then 1--240 |

SP3 fixes the all-query original kernel and empty diagonal;
SP5--SP6 explicitly adopt HC proper completion with bounded
completion times before the free-box limit. SP8--SP9 identify
the positive deletion term in the four-distinct-point deficit.
SP21 retains its physical-mesh normalization, M0 and error
conditions in the common-test fourth-cumulant formula. Reading
these statements does not independently reprove HC or supply
a uniform moving-source completion tail.

HV6--HV9 use the very same R_K as GR5 and give the exact
positive split of the original average variance loss into
fragmentation and outside response. Thus the closing reference
to a positive SP/HV loss interface is accurate. The later
HV20--HV26 completion is a different law: its full FK marginal
is S/V biased, and its mean gain requires the Var(S)/V correction.
GR does not substitute that biased completion gain for its
unweighted response. Nor does it transfer SP21's M0-dependent
physical-field estimate to a new Gaussian normalization without
proving the missing hypotheses.

No complete SP or HV body, complete peer review, or new HC
packet was read for GR42. Those limits of the source check are
explicit. No public primary theorem beyond the already adopted
PM/SP premises was newly needed or browsed for the geometric
argument. The authors' broader searches do not establish an
exhaustive novelty or current-literature claim for this review.

## 11. Scope checks, execution and final disposition

The audit checked zero sources, empty A, empty K, cancelled
boundaries, infeasible marks, zero-mass odd clusters, paths
revisiting lower clusters, finite cycles in F, nonattained
infinite infima, infinite upper configurations, and a graph
with disconnected deterministic components.

In particular, on two isolated H vertices with unit weights
and A their pair, matching has cost two but A is infeasible.
The geometric convention is zero, so a pointwise GR11 statement
there would be false. The main correctly excludes it. Adding
one connecting K edge still gives q_K(K)=t G_H(u,v)/(1+tG_H(u,v))=0;
the actual outside response and both q-weighted certificates are
zero. This is an exact hand check of why the feasibility condition
and the true label weight are indispensable.

The forest and NN cycle calculations above were also reconstructed
analytically. Mathematical simulations, model enumerations, CAS,
executable theorem checkers and diagnostic reruns: **0**. Python
was used only through `uv run` for document identity and format
checks. Only this own-unit review was written; no frozen main,
formation, predecessor, peer unit or shared repository file was
modified. GitHub source reads completed normally; no cache-clear
or remote mutation is claimed by this reviewer.

The complete geometric lower interface passes in its stated
scope, including the actual infinite-state coupling, exact forest
case, strict NN cycle separation and unchanged original history
average. A positive macroscopic mean of this new q-weighted
repair cost is still unproved. The optimization is a pointwise
lower bound on the actual coupling cost, not evidence that
its optimizers have the required upper FK law or that their
average is positive at critical scaling. The original fixed
pure-power normalizer, full-sequence continuum law, non-Gaussianity,
OS and complete conformal covariance remain open.

Author reception, acceptance and publication are subsequent
actions and are not preasserted by this mathematical PASS.
