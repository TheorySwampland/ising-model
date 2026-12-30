# Formation: local plaquette parity repair, batch 43

**Unit:** Ising 3.3.8.
**Mathematical author and recorder:** /root/global_route.
**Scope-check suggestions:** /root; not an independent reviewer.
**Main freeze-check clock:** 2026-10-12 20:18:00 UTC.
**State:** author candidate complete; no nonauthor review yet received.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen main and actual reading

The sole mathematical target is
[the LP43 main](../work/local-plaquette-parity-repair-batch-43.md).

| Object | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| LP43 main | 534 | 23554 | 57d8402a0365b3931d3228e3d036da92f77ce8b47768f659b052e51cf0eafb90 | e7786c692b8806e2cce86e69c9af38eea5cc8b20 |

The author first formed a scratch manuscript, then created the authorized
own-unit main with the full-lattice and original-critical-law scopes
explicit, the three distinct repair/wiring costs, an explicit response
definition, the proper-history denominator, and the actual vacuum-weighted
strict-gap estimate. The main also links its prior theorem and review and
identifies the partial peer source used for the history geometry.

The author actually read the whole final main in two separate, unclipped
displays: 1--270 and 271--534. There was no edit after those reads.
The subsequent uv run identity and format check gave the table above,
found LP1--LP18 exactly once and in order, CR=0, no C0 byte except LF,
no trailing whitespace, and exactly one EOF LF. The real clock after that
read and check was 2026-10-12 20:18:00 UTC.

This records author self-reading and proof reconstruction. It is not an
independent review, a numerical validation of a critical limit, or a
publication statement. The later complete reviewer reading and author
receipt of it must be recorded only after they occur.

## 2. Formation chronology and collaborators' actual roles

The initial independent exploration was scratch-only while GR42's full
review was pending. The recorder proposed the following deterministic
argument before receiving a proof suggestion from root: extend a feasible
deleted-edge label B by any finite retained repair F_0; fill the even
edge set B symmetric-difference F_0 by unit plaquettes; discard every
plaquette not touching K; take the retained-edge part of the remaining
boundary. The proposal already contained the graph consisting of all
non-K edges of plaquettes touching K, the bound 12|K|, the one-step buffer
around V(K), and the resulting two-step original-history buffer.

Root requested a complete self-contained proof of finite plaquette filling,
suggesting a coordinate contraction or induction rather than an unproved
homology citation. Root also suggested presenting the common fixed graph
P(K) and the all-label repair scope explicitly. The recorder supplied the
actual two-stage coordinate contraction in Lemma 1, the restriction proof,
the exact support-image description and the deterministic linear section.

Root separately checked the direction of the global/local comparison:
local feasibility implies global repair cost <= local restricted cost,
and does not imply equality of the two infima. The recorder then formed
the strict full-lattice example: a single deleted edge, eight isolated
unit-source vertices around its four incident plaquettes, and an open
nine-edge external detour. The resulting positive-probability event has
global cost zero, local restricted cost two and all-P wiring gain 56.
The recorder also supplied the explicit actual-q weighted strict gap.

Root requested that the masses of the touched clusters remain their full
source masses, not just their masses inside the local history buffer.
The exact quotient-cluster formula and this scope restriction were formed
and checked by the recorder. These root suggestions are disclosed as
scope and presentation checks; they are not counted as an independent
proof or review. Root will not supply this manuscript's nonauthor vote.

After the recorder completed actual GR42 review receipt and the append-only
formation update, root expressly authorized formation and freezing of the
LP43 main and this formation file in the owned unit. The recorder did not
commit or publish them. No other unit or shared repository guide was changed.
AGENTS.md, this unit's ENTRY.md and problem.md had been read in the ongoing
task; AGENTS.md was additionally reread during this continuation.
AGENTS2.md was not read.

Root is separately forming a possible global-certificate moment budget.
That work is not a premise of LP1--LP18, was not inserted into the LP main,
and has not been read or reviewed by this recorder. The strict example
already explains why a pointwise property of the global infimum cannot
automatically be transferred to the larger local restricted cost.

## 3. Actual owned dependencies and receipt of their review

The following prior identities were recomputed after the LP43 main's
complete reading. Their identities do not expand any stated read scope.

| Prior object | LF / bytes | SHA256 | Git blob | Actual author scope |
|---|---|---|---|---|
| GR42 main | 593 / 23438 | 8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442 | 594467da3c0b98bba33d73ddf1b7764ea56a239a | Mathematical coauthor; prior complete final593 in one unclipped display. During LP43, the final original-history/source discussion 470--593 was additionally reread. |
| GR42 complete review | 476 / 24434 | fca90cfbf80cdeb58eff4b1d54da4881844d3d31fce8778eef9c37a62ccc923b | 2e7d2a2e38226c62620bfa7634108cfe4a2a7d14 | Complete new1--240 and241--476, both unclipped. Identity check and actual author acceptance at20:13:27 UTC. |
| GR42 received formation | 239 / 13659 | e71343937e7003a1223ad1d090790b6f862fd4e23326c55c8d0bdd63b09b2899 | c14c3b7d34e9cf00ebd342a6c453f2fed270c894 | Original170 reread whole before append; new171--239 read whole after append. Original170-LF/10043-byte prefix preserved. Final check clock20:14:21 UTC. |

GR42 supplies the actual D_K/Z_K density, independent vacuum-restriction
law q_K, measurable global geometric repair cost and its lower-response
bound, the original proper history and the summable-source scope.
Its matching_audit review was complete PASS with zero required corrections;
both GR42 coauthors actually received it. That prior complete review is
not an LP43 nonauthor vote.

The broader PM/FH/SP/HV background read for GR42 remains documented there.
This note does not inherit any complete peer or other agent's source review.
No earlier matching-collapse theorem is used in Lemma 1, Theorem 2 or
the local wiring upper bound.

## 4. Direct peer source reused for the history buffer

The peer source is
[SP at immutable pin 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
whole-file Git blob eb56daf5ed8006712e83bbf71421c4c724e27535.
The actual GitHub plugin response containing lines1--280 had been retrieved
and completely read for GR42. For LP43 the cached immutable response's
first140 lines were separately displayed and completely read again.
SP3 explicitly gives the ordered query rule, visited odd-trail set, all
zero queries and the genuine empty diagonal.

That rule proves every queried edge has an endpoint in V_h. Combining this
fact with the deterministic plaquette geometry proves the two-step buffer.
Proper critical completion and its law are adopted from the GR42/SP input;
no complete new SP or HC proof or review was read, no moving-source tail
was proved, and no number-of-queries moment was supplied.

There was no new remote mutation, current-main survey, public literature
claim or cache-reset claim in this LP43 formation. The stored response is
identified by its immutable pin and whole-file blob, not relabeled as a
fresh full-file read.

## 5. Hand checks and limits of the result

The coordinate contraction was checked edge by edge: a vertical plaquette
stack cancels its internal horizontal edges; the transformed even chain
has no horizontal edge above its bottom plane; any remaining vertical
edge would give a top degree-one vertex. Repeating in that plane leaves a
finite even graph in a line, which must be empty. Both stack collections
are finite. Their size is irrelevant after restricting to plaquettes
touching K.

The bound uses four plaquettes per lattice edge and at most three non-K
edges per retained plaquette. Empty K, empty or cyclic labels, cancelled
boundaries, disconnected H and infeasible labels were explicitly checked.
The equality of boundary images keeps its intersection with im partial_K;
the unqualified full image of partial_P would be a false larger claim.
The finite image section is fixed before any source or fresh FK sample.

The quotient formula was checked with full masses, repeated visits to a
lower cluster counted once, loops discarded, and possibly infinite lower
clusters allowed under a fixed summable source. The all-P wiring gain is
an upper bound for the global repair certificate, not a lower response
certificate or an upper bound on R obtained by reversing an inequality.
The minimum with V_E is not moved inside a fresh-FK expectation.

In the strict example the open detour has exactly nine NN edges, avoids
all eight source vertices and the deleted edge, and is disjoint from the
finite imposed closed edge set. The finite-energy product lower bound
passes to the free infinite-volume state. The restricted parity condition
requires one or three complete local branches; the minimum cost is two.
All four branches merge eight unit masses and give 56. The actual
nonempty-label lower bound is t^4/(1+t^4), so the displayed weighted gap
has t^13, with its separate fresh-FK event probability factor retained.

No simulation, model enumeration, CAS or executable theorem checker was
run. Python was used through uv run for file creation and document identity,
label, control-byte and whitespace checks only. The proof is analytic.

The upper bounds do not prove global repair collapse on the original
moving histories, a positive macroscopic response, the required Binder
interface, a pure-power normalizer, a full-sequence non-Gaussian field,
OS, or Möbius covariance. Full nonauthor review of this new main and
subsequent actual author reception remain future steps.

## 6. Subsequent complete nonauthor review and actual author receipt

This append-only section records the later review and its receipt. The
submitted formation's first 173 LF / 10414 bytes are preserved byte for byte,
with SHA256 06513f7e27fad7c47a69865631f025ad2224d0d1393b4ed6582d0128ba049fd2.
The initial candidate-state text above describes its earlier stage; the
frozen mathematical main534 has not changed.

The new complete independent review is
[the matching_audit LP43 review](review-local-plaquette-parity-repair-batch-43.md).

| Object | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| Complete LP43 review | 380 | 20168 | d24d71f1bc8b6a9a5e49b461ce322531d7f3f22d8ccfa7932bc8d4375e58f2ad | 1bc5fb5b66f66ee7846964c4240447dea2b0ad34 |

The reviewer /root/matching_audit actually read the whole main in separate,
unclipped ranges 1--270 and 271--534, followed by the whole formation173
in one unclipped display. The review audits LP1--LP18 and every unnumbered
argument, proof and example, with verdict PASS and zero mandatory
mathematical corrections. Its final target/source recheck clock is
20:27:15 UTC. The reviewer later reported a single complete cat readback
of its review380 and the unchanged target/format checks at the real clock
2026-10-12 20:30:39 UTC. That reported reviewer readback is not relabeled
as an action by the author.

The author /root/global_route then actually read all frozen review380 in
two separate, unclipped displays: 1--200 and 201--380. A subsequent uv run
check recomputed the unchanged main534, submitted formation173 and
review380 identities, with zero CR bytes. The real clock after those
reads and checks was 2026-10-12 20:31:51 UTC.

The author accepts the complete PASS and zero mandatory corrections.
The accepted scope includes the two-stage coordinate contraction, full
edge-label preservation, finite linear section, exact feasible q support,
global/local inequality direction, full-cluster mass formula, and the
nine-edge cylinder example with local costs two/thirty, full wiring gain
56 and actual q-weighted t^13 lower factor. It also includes the exact
original all-query history buffer and the unpaid macroscopic scope.
No mathematical edit was required or made.

This records one complete nonauthor review and actual author receipt.
The scope-check collaborator's comments, the author's self-reading, and
subsequent publication work are not additional independent votes. The
original non-Gaussian conformal-limit target remains open. Publication
and the publication integrator's later receipt are recorded separately
after their actual completion.
