# Complete nonauthor review: uniform minimum-matching collapse

**Unit:** Ising 3.3.8. **Batch:** 41.
**Reviewer:** `/root/matching_audit`.
**Mathematical author:** `/root`.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, all UG1--UG18 and every unnumbered argument.
**Mandatory mathematical corrections:** **0**.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen target and actual review boundary

The exact target is
[UG41 main](../work/uniform-parity-matching-collapse-batch-41.md).

| LF | Bytes | SHA256 | Git blob |
|---:|---:|---|---|
| 369 | 15578 | 697ae969f62ca1c20f90bed0d084b5bc6beb1d771a3f06a197c1a9a46e02c56a | 23d15738fe23a67dd15b9d2bdbb4ac3a2eca9b69 |

The reviewer actually read the whole frozen main as complete,
unclipped ranges 1--215 and 216--369. Its identity was recomputed
after these reads and again after completing the mathematical
checks, followed by clock 2026-10-12 19:47:30 UTC. No frozen
main byte was changed. At that checkpoint no B41 formation file
was present in the local msg inventory; no missing formation or
author reception is inferred from the main's declaration alone.

Root subsequently supplied the frozen
[UG41 formation](formation-uniform-parity-matching-collapse-batch-41.md).
The reviewer actually read all 125 lines in one unclipped display
and then recomputed its identity: 7455 bytes, SHA256
c4f26cfcf9e5a64adf817ceaf131bc6e86a6d4a105a03de2e149937c1952a87d,
Git blob 9c21c884e431c3518f3e2f34d2fa2fdd799aba4e. This records
the author's actual formation and self-reading; those declarations
are not counted as this reviewer's own displays or as another vote.

This reviewer had just completed the independent MC40 review.
The earlier actual reads and review are dependencies, not a new
MC40 vote. The task context contained an earlier possible uniform
route, but the reviewer did not develop it, supply UG13, write
UG41 or send its author a mathematical repair. This is a complete
nonauthor check of the actual UG manuscript, not its author's
self-read or an independent invention of the result.

The supplied proof was checked in its full graph scope. In
particular the review does not silently weaken UG5 to only
history-generated graphs, or silently strengthen UG18's finite-K
vacuum mixture to an infinite deleted set.

## 2. Source ratios, graph scope and the critical tail: UG1--UG4

The source is nonzero, nonnegative and summable on the fixed cubic
lattice. Thus 0<W<infinity and 0<w_*<infinity. The full two-point
function is nonnegative and at most one, while its diagonal is
one. Consequently 0<V<infinity and 0<F_*<infinity. The quantities
lambda=F_*^2/V and epsilon=w_*W/V are finite and strictly positive.
Their numerators and denominator scale quadratically when the
source is multiplied by a positive constant, so the stated
invariance under source rescaling is exact.

Every H in the first supremum is a spanning edge subgraph of E.
It has the inherited bipartition, degree at most six and incident
coupling sum at most 6 beta_c. It is not an arbitrary contraction
or a wired quotient graph. Canonical free FK on each fixed H is
obtained by increasing finite free subgraphs, with absent edges
closed. All vertices and source coefficients remain present when
edges are deleted; source truncation is a separate limiting step.

The critical no-infinite-cluster premise is the same original-model
input independently inspected during MC40 review. Its actual primary
reading is recorded in section 9 below. It implies that the full
critical cluster at every vertex is finite almost surely. Therefore
the ordinary full-law cardinality tail p_M tends to zero. This p_M
is not MC40's diameter tail and is not a source-biased or history-
biased cluster law.

For any fixed H and a, the event |C_H(a)|>M is increasing and is
a union of finite path witnesses connecting a to M other distinct
vertices. Graph domination by the original full phi_E, followed
by translation invariance of that full law, bounds its probability
by p_M. The graph H itself need not be translation invariant.

A is finite and even. Its odd-cluster count is even, including
zero-mass clusters, so the matching definition agrees with PM10.
The empty case has zero cost. Although there are uncountably many
spanning H, UG4 is a deterministic supremum of real expectations;
no measurable selection of a graph from one FK sample is needed.
The common bound proved below is valid for every H and A before
taking that supremum. It does not bound an expectation of a random
configurationwise supremum.

## 3. The moment and small-label inputs: UG7--UG9

For any matching, 2u_i u_j<=u_i^2+u_j^2, with each odd cluster
appearing once. Thus even the cost of that matching is at most
the sum of the odd-cluster squares. Taking the minimum gives
m_A<=S_H. The deleted/full FK comparison gives V_H<=V. These
are exactly UG7, and averaging supplies e_A/V<=1 for every H,A.
There is no pointwise bound m_A<=V.

The finite moment proof in UG8 is complete. With nonnegative w,
the directional third derivative of log E exp(sX_w) along h=sw
is a nonnegative weighted sum of the GHS three-spin truncated
correlations, hence nonpositive for s>=0. Spin reversal makes
that derivative zero at s=0. Finite-graph analyticity identifies
its nonpositive right derivative with the fourth cumulant at
zero, giving E X_w^4<=3V_H^2. Repeated source indices are included.
This does not assert a fourth-cumulant sign for arbitrary signed
coefficients.

Independent fair FK signs give E(X_w^2|bonds)=S_H. Conditional
Jensen for X_w^2 yields E_H S_H^2<=E X_w^4<=3V_H^2<=3V^2.
The fixed-source passage, checked in section 7, pays the same
statement on every canonical H. It is a bound under fresh phi_H,
not under the parity-conditioned upper law.

UG9 adopts PMB4 on this same unconditioned graph. The full PMB
proof and complete existing review were actually read in the
immediately preceding MC40 audit. Its one- and two-exact-cluster
factorizations are finite free-graph arguments; its fractional
mark counts and exterior reciprocal-count estimate give the
linear factor |A|. The inherited two colors and incident sum
6 beta_c supply exactly C_lin=2 exp(12 beta_c). Edge deletion
preserves these hypotheses. Nonnegative correlation comparison
gives F_{*,H}<=F_*, proving the last step in UG9. Zero-vacuum-
probability labels are included since the estimate is a fresh
expectation, not a conditional parity expectation.

## 4. Uniform singleton supply and the large-cluster count: UG10--UG12

For k=|A|>0 the larger bipartition class has n>=k/2 marks. Two
vertices in that class cannot be adjacent, so their incident
stars are disjoint as sets of edges. Sharing a neighboring
vertex does not violate this fact.

For a present FK edge the full one-edge conditional open
probability is p or p/(p+2(1-p)), both at most p. Successively
closing the at most six edges of one star costs at least
(1-p)^6=exp(-12 beta_c)=tau. It also costs at least tau after
any earlier selected-star outcomes: those outcomes involve
edges outside this star and conditional averaging preserves
the uniform lower bound. A star with no present edges succeeds
with probability one.

Writing I_j for successive star indicators, the conditional
factor E(exp(-s I_j)|earlier indicators) is at most
1-tau+tau exp(-s). Iteration gives UG10's generating-function
bound without assuming independence. At s=log 2, n>=k/2 gives
E 2^{-Y}<=exp(-tau k/4). Exponential Markov at zeta k=tau k/4
then gives exp[-tau(1-log 2)k/4]=exp(-kappa k), with exactly
the constants in UG3. Noninteger thresholds retain their literal
integer-valued event meaning.

Every successful star is a distinct singleton odd cluster.
Every large odd cluster contains a mark, so counting all marks
in all large clusters overcounts Z_M. Full-law comparison gives
E_H Z_M<=k p_M. Markov at zeta k>0 proves the final bound in
UG11, even when that upper bound exceeds one. The union bound
then proves UG12. No independence between Y and Z_M, or between
different marked-cluster sizes, is assumed. On the good event
the integer counts obey Y>=Z_M.

These arguments can all be performed in finite graphs with the
same constants and p_M. The later limiting proof does not require
conditioning an infinite collection of outside edge bits.

## 5. The new uniform good-event cost: UG13--UG14

For each large odd cluster, choose a different successful singleton
odd cluster. M>=1 ensures that no singleton belongs to the large
class. Removing these 2Z_M clusters leaves an even number of odd
clusters, all of cardinality at most M. Pair them arbitrarily.
This gives an actual perfect matching of every odd cluster,
including any of source mass zero.

Select one small member from each pair. Each selected mass is
at most M w_* because the cluster has at most M vertices. The
opposite members are different clusters, so their total source
mass is at most W. Accordingly the cost of the constructed
matching is bounded by

\[
 2\sum_{\text{pairs}}u_{\rm small}u_{\rm opposite}
 \le 2M w_*\sum_{\text{opposite clusters}}u_C
 \le 2M w_* W.
\]

The global minimum cannot exceed this constructed cost. This
proves UG13. No position of a mark, distance from a history,
or source mass inside a random neighborhood appears in the
argument. W is the total source mass over distinct clusters;
there is no extra multiplicity factor |A| hidden in this step.

On the complement of the good event, use m_A<=S_H and
Cauchy--Schwarz to get

\[
 E_H[m_A;\mathcal G^c]
 \le\sqrt{E_H S_H^2\,P_H(\mathcal G^c)}
 \le\sqrt3 V\sqrt{e^{-\kappa k}+p_M/\zeta}.
\]

Adding the good-event bound yields exactly UG14. This does not
multiply an exceptional probability by an uncontrolled growing
W^2. Its actual law and probability remain in the estimate.
The source cost of a rare large cluster is covered by the
fresh-law second moment, not assumed uniformly small pointwise.

## 6. The two deterministic suprema and source limit: UG5--UG6

If k<=m, UG9 bounds the normalized expectation by
C_lin m lambda. If k>m, UG14 bounds it by
2M epsilon+sqrt[3(exp(-kappa m)+p_M/zeta)]. The sum of those
nonnegative upper budgets applies to both cases, including
A empty. All quantities on the resulting right side are
independent of H and A. Taking the two deterministic suprema
and retaining e_A/V<=1 proves UG5, with no uniform-convergence
interchange or union bound.

For a source family satisfying the two ratios in UG6, both
ratios are positive at every index. Thus integer parts of
lambda^{-1/2} and epsilon^{-1/2} are legitimate choices for
large indices, tend to infinity, and multiply their respective
ratios into quantities tending to zero. The exponential term
then vanishes, and p_{M_N} vanishes because M_N tends to infinity
under the fixed critical full law. No tail rate is needed.

The alternative order is also valid: fix m,M, take the source
limsup in UG5, then let m and M go to infinity. Both orders
prove the relative-variance conclusion U(w_N) to zero. For
arbitrarily rescaled sources this alone need not make an
unnormalized cost vanish; the V factor in UG18 is retained.
The later original Gaussian has V_N=1, so its raw-cost
consequence does not have this limitation.

## 7. Fixed H, finite support and arbitrary deleted graphs

Start with finite free subgraphs and finite source support,
containing all marks. Such subgraphs retain the degree,
bipartition and coupling bounds and are dominated by the
original full critical phi_E. The same p_M therefore controls
each finite-graph marked-cluster tail.

For a fixed spanning H, increase its finite free subgraphs.
In a monotone FK coupling each limiting connection among a
finite set of marks and source vertices has a finite path
witness and is eventually present. The partition of this
finite set stabilizes. Parity, masses on finite support and
the finite matching minimum consequently stabilize as functions
of that partition; they need not themselves be increasing in
the bonds. This passes their expectations and the S_H moments
using the fixed finite-source bounds.

It is sufficient to pass the proved bound UG14 with the common
full-law right side. No monotonicity of the changing list of
small odd clusters is required. An exact infinite cluster is
not conditioned on in any step.

Then increase source cutoffs to the fixed summable w. On a
fixed FK configuration, A determines a finite odd-cluster list.
Each candidate matching's products increase and converge, so
the minimum over the finitely many candidate matchings converges
as well. W^2 and W^4 provide fixed-source domination for costs
and moments. The limiting variance and fields have their usual
nonnegative series limits and full/deleted comparisons.

These arguments apply to an arbitrary fixed H, even when its
complement in E is infinite. Only after their proof on each
canonical H is its deterministic supremum taken. No claim of
joint almost sure stabilization for all H, or an exhaustion
uniform in H,N,A, is needed. All source limits occur after
the fixed-source graph construction; no free-box limit is
exchanged with N tending to infinity.

## 8. Original Gaussian constants, actual labels and raw mixed cost

UG15 uses the same variance A_N^2 and Gaussian as PB, for every
real N>=4. The previously read PB410--525 supplies
F_*^2<=1/(c_eff N) and A_N^2>=c_G N^3 Gamma_N. Since g_N
attains one at the origin, w_*=1/A_N and W=sum g_N/A_N.
The one-dimensional decreasing function obeys

\[
 \sum_{k\in\mathbb Z}e^{-k^2/N^2}
 \le1+2\int_0^\infty e^{-x^2/N^2}\,dx
 =1+N\sqrt\pi.
\]

Taking its cube and using 1/N<=1/4 proves C_1=(1/4+sqrt pi)^3
and the exact epsilon bound in UG16. This calculation has no
integer-N restriction.

Only Gamma_N tending to infinity is needed for this application
of UG6. The newly read NG25--NG30 concern the original infinite
critical correlation summed over a box, not finite-volume Gibbs
susceptibility. They already supply Gamma_N>=cN^{4/3}, hence
the needed qualitative divergence as well. Alternatively,
critical susceptibility divergence and g_N increasing to one
give it directly by monotone convergence. The previously read
ADCS remark at extracted lines 335--340 states susceptibility
divergence as beta increases to beta_c. The critical free
two-point function dominates each subcritical one by GKS, so
its susceptibility is also infinite. Thus this alternative
qualitative route has a checked source and needs no continuity
interchange of infinite sums. No new critical susceptibility
theorem is claimed here.

With m=floor(sqrt N) and M=max(1,floor(sqrt Gamma_N)), the first
two errors in UG17 are O(N^{-1/2}) and O(Gamma_N^{-1/2}), and
M tends to infinity. With m=M=floor(sqrt N), the optional NG30
bound gives the second error O(N^{-5/6}). The remaining p_M
has no asserted power rate. These parameter choices are made
after the every-real-N estimate, and they prove the entire
limit rather than merely convergence on a selected sequence.

For finite K, q_K in UG18 is precisely PM's original vacuum
marginal. Its true t^{|B|}, parity factor and normalizer are
retained, and its total mass is one. Boundaries are finite
even sets. No infinite-K partition sum is introduced here.

For each fixed label and pre-FK probe choice 0<=f_B,g_B<=w,
evaluate the mixed cost on a scalar minimizing matching.
Each mixed pair product is at most the corresponding scalar
2M_w(C_i)M_w(C_j). The mixed minimum is therefore at most
m_A(w) pointwise. Taking the fresh phi_{E minus K} expectation
and then the actual q_K average proves UG18 with the V factor.
Additional seeds and different label distributions are allowed
only with the stated fresh conditional law. This is not an
after-FK optimization.

At V_N=1, the uniform estimate permits averaging over any
proper original history without a geometry or lifetime cost.
The adopted completion premise supplies finite K_h, retaining
all zero queries and the empty diagonal. The raw nonnegative
mixed cost has mean tending to zero under the exact nu_N q_K
phi_H law, so Markov gives its probability convergence.

The true response comparison has a different, explicitly
retained condition: probes are fixed before the vacuum label.
For such probes PM/PMB give M_K<=R_K<=L_K. Arbitrary
label-dependent probes in UG18 are still valid controlled
costs, but are not assigned a single R_K by that formula.
In neither case does a vanishing lower certificate upper-bound
the actual response or Ising loss by a vanishing quantity.

## 9. Actual sources and existing review coverage

The complete actual MC40 reading and the complete review were
finished before this task. The reviewer also actually read
all PM36 and PMB37 main/review bytes, and PB main ranges
1--120 and 410--525, during that immediately preceding audit.
These are reused readings, not fresh repeated displays here.
The MC40 history-buffer theorem and MB's hit bound are not
needed for the new uniform source-cost step.

The following current identities bind those dependencies and
the new NG reading. Their numerical source-row metadata was
checked separately from body coverage.

| Source | LF / bytes | SHA256 | Git blob | Actual body scope |
|---|---:|---|---|---|
| [MC40 main](../work/minimum-parity-matching-collapse-batch-40.md) | 547 / 20209 | 801746e7f3cf9e68ad8a8578e576889970fa54153be13e9d363034b2040a07d1 | d1402dcffa5a1a1d9866e7c0d80e4298dd36f13e | Prior whole 547 |
| [MC40 review](review-minimum-parity-matching-collapse-batch-40.md) | 456 / 24715 | e00ea857496c69f0cf1bc2e9c71cb595c4c0a062e00719d0bba43d92dcb00baa | 16e480803bc94df359ae2e98a68a5f1a07b9d47a | Own completed review; whole 456 read back |
| [PM36 main](../work/parity-cluster-matching-response-batch-36.md) | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 | Prior whole 524 |
| [PM36 review](review-parity-cluster-matching-batch-36.md) | 274 / 14153 | 21ccd85e85029203ea8395d502d4f7092f6326d3d3a7110eadaca5967afa12e8 | f11717bb1fd0e488248a111ba080f7e5fec2729d | Prior whole 274 |
| [PMB37 main](../work/linear-parity-matching-budget-candidate.md) | 312 / 12211 | d33ded7bd8394b2f50369a49c3a09094c648bceda65127ea0c42969a30f9a8eb | 47125f0d0acd297d0e5febdfe6ca5b62a0f1d8f9 | Prior whole 312 |
| [PMB37 review](review-linear-parity-matching-budget-candidate.md) | 448 / 21515 | 7b69cac629decad16cf542b9998e753a184861cefb31077f1a0994d02ae7df2c | dce48d9b76803d5909d8b97032738d90058e0cce | Prior whole 448 |
| [PB18 main](../work/pinned-prefix-budget-batch-18.md) | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 | Prior partial: 1--120, 410--525 |
| [NG24 main](../work/native-gaussian-prefix-entropy-batch-24.md) | 732 / 30948 | 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c | 40aa216ccb1204a75c02ac9e8e2ee65904be72ff | New complete range 500--630 only |
| [NG24 review](review-native-gaussian-prefix-entropy-batch-24.md) | 305 / 16076 | b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580 | ddb682e7471ac16f9db93225ac0ca6c19724d77f | New whole: 1--165, 166--305 |

The new NG reads include its original-state versus finite-box
distinction, its credited susceptibility lower bound, and the
all-real Gaussian restriction argument. The reviewer did not
newly read the peer susceptibility note or the Duminil-Copin--Panis
primary proof cited there; those are the explicitly retained NG
source chain and existing review coverage, not new personal reads.
No NG entropy theorem or observer construction is a UG premise.

The primary critical-finiteness check remains the actual reading
recorded in the MC40 review: [Panis v2](https://arxiv.org/html/2406.15243v2#S1.SS1)
rendered lines 0--177, especially section 1.1 at 82--105, and
[ADCS v3](https://arxiv.org/pdf/1311.1937) PDF extracted lines
0--459. They cover the
original nearest-neighbor normalization, the critical magnetization
statement and FK relation, and the d=3 reflection-positive
application. This reviewer did not newly browse or reread them
for UG41, did not read either entire paper, and did not turn
that source-applicability check into an independent proof of
the classical continuity theorem.

## 10. Scope tests, execution and disposition

The audit checked the empty A and empty graph cases, zero-mass
odd clusters, k<=m versus k>m, noninteger concentration thresholds,
shared star neighbors, arbitrary disconnected H, infinite edge
deletions, nonattainment of the graph supremum, source rescaling,
label-dependent probes and all-real parameter choices. None
contradicts the stated estimates or requires a missing assumption.
On an edgeless graph equal positive masses can make m_A=S_H;
the proof retains that possibility and pays it through the actual
source ratios rather than falsely bounding raw costs by one.

Mathematical simulations, enumerations, CAS, executable theorem
provers and old diagnostic reruns: **0**. All proof checks were
analytic. Python was used only through `uv run` for document
identities and format checks. This reviewer wrote only this
own-unit review, leaving the frozen main and predecessors intact.

The complete result passes in the stated scope: the minimum
matching expectation, normalized by the original source variance,
collapses uniformly over every canonical spanning deleted graph
and finite even preselected label for the specified diffuse source
families. The original Gaussian satisfies those conditions, so
its entire actual matching certificate tends to zero regardless
of label placement or history geometry. This closes that lower
certificate route and leaves the complete upper merger response
unpaid. It does not prove or refute the fixed-power, all-real-mesh,
non-Gaussian conformal scaling-limit target.

Author reception, acceptance and publication are later actions.
They are not preasserted by this mathematical PASS.
