# Formation record: uniform minimum-matching collapse

Unit **Ising 3.3.8**, batch **41**.
Mathematical author: **/root**. Date: **2026-10-12 UTC**.
This records actual author work; a later independent review and
actual author reception will be recorded only after they occur.

## 1. New contribution and attribution

The [UG main](../work/uniform-parity-matching-collapse-batch-41.md)
extends the recovered MC40 result from marks in a history buffer
to arbitrary finite even marks and arbitrary spanning subgraphs
of the original cubic graph. For the original Gaussian it gives
uniform collapse without any use of the history law or geometry.

The shared ingredients are attributed to their existing proofs:
PM36 defines the actual minimum matching and parity mixture;
PMB37 proves the linear small-mark budget; MC40 uses closed-star
concentration and the pairing of large odd clusters with isolated
ones. The author newly controls the good matching by 2M w_* W,
using a cardinality threshold and the sum of the distinct opposite
cluster masses. That replaces MC's history-buffer mass estimate.
The additional diffuse-source condition is explicitly paid by the
original Gaussian-weighted susceptibility tending to infinity.

This is a uniform strengthening of a route obstruction. It is not
a new proof of the classical critical finite-cluster theorem or
of susceptibility divergence, and it does not give an upper bound
tending to zero for the actual outside response. No priority for
unrecorded earlier private ideas is claimed.

## 2. Frozen candidate and actual author self-read

| LF | Bytes | SHA256 | Git blob |
|---:|---:|---|---|
| 369 | 15578 | 697ae969f62ca1c20f90bed0d084b5bc6beb1d771a3f06a197c1a9a46e02c56a | 23d15738fe23a67dd15b9d2bdbb4ac3a2eca9b69 |

Root read the first complete draft, then before freezing clarified
the spin-measure notation and corrected a joined prose line and
one escaped control character in the display. Root subsequently
actually read the entire final 369-LF candidate in one unclipped
display. The final identity and zero CR/unexpected-C0 counts were
checked afterward, followed by the tool clock
**2026-10-12 19:45:35 UTC**. All UG1--UG18 tags were present once.
The exact final candidate, not the earlier drafts, was sent for
complete independent review to **/root/matching_audit**.

The author checked the whole finite argument, the inclusion of
zero-mass odd clusters, the distinction between the deterministic
supremum of fresh expectations and after-sample selection, the
extension to every canonical free H, and the source/box/scaling
limit order. These are author checks, not an independent vote.
No later review conclusion is preasserted by this record.

## 3. Exact adopted repository sources and actual read scopes

| Source | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| [PM36 main](../work/parity-cluster-matching-response-batch-36.md) | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 |
| [PM36 review](review-parity-cluster-matching-batch-36.md) | 274 / 14153 | 21ccd85e85029203ea8395d502d4f7092f6326d3d3a7110eadaca5967afa12e8 | f11717bb1fd0e488248a111ba080f7e5fec2729d |
| [PMB37 main](../work/linear-parity-matching-budget-candidate.md) | 312 / 12211 | d33ded7bd8394b2f50369a49c3a09094c648bceda65127ea0c42969a30f9a8eb | 47125f0d0acd297d0e5febdfe6ca5b62a0f1d8f9 |
| [PMB37 review](review-linear-parity-matching-budget-candidate.md) | 448 / 21515 | 7b69cac629decad16cf542b9998e753a184861cefb31077f1a0994d02ae7df2c | dce48d9b76803d5909d8b97032738d90058e0cce |
| [MC40 main](../work/minimum-parity-matching-collapse-batch-40.md) | 547 / 20209 | 801746e7f3cf9e68ad8a8578e576889970fa54153be13e9d363034b2040a07d1 | d1402dcffa5a1a1d9866e7c0d80e4298dd36f13e |
| [MC40 review](review-minimum-parity-matching-collapse-batch-40.md) | 456 / 24715 | e00ea857496c69f0cf1bc2e9c71cb595c4c0a062e00719d0bba43d92dcb00baa | 16e480803bc94df359ae2e98a68a5f1a07b9d47a |
| [PB18 main](../work/pinned-prefix-budget-batch-18.md) | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 |
| [NG24 main](../work/native-gaussian-prefix-entropy-batch-24.md) | 732 / 30948 | 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c | 40aa216ccb1204a75c02ac9e8e2ee65904be72ff |

The immediately preceding root recovery reads are preserved in
[MC40's formation and actual reception](formation-minimum-parity-matching-collapse-batch-40.md):
whole MC main547 as 1--230/231--547; whole PMB main312 as
1--255/256--312; whole PMB review448 as 1--240/241--448;
PB partial 1--180 and 410--525; NG partial 500--630.
Each of these actual displays was complete in its recorded range.
Root's earlier complete PM reading/review and NG review remain
prior work, not new whole-document reads during this continuation.

After forming UG, root also actually read the whole MC review456
as 1--240/241--456 and accepted it as recovery editor after the
clock 19:46:03 UTC. This later reception does not make the UG
candidate a premise of MC40 or change the earlier drafting clock.
No source author's or reviewer's wider reading is inherited here.
The new UG finite proof states its shared elementary steps fully.

UG uses NG30 only for an optional explicit power bound on the
two non-tail errors. The qualitative theorem needs only Gamma_N
tending to infinity. MB's history-hit estimate, HI's collision
bound, PW's label window and VI's vacuum concentration are not
UG premises. No peer unit was edited or newly adopted by a file
listing, and the original all-unit audit was not repeated.

## 4. Primary reading and its limits

The primary critical-state check made during recovery is reused
with its actual scope. Root actually read Panis v2's section 1.1,
rendered lines 82--105, at
[the fixed HTML source](https://arxiv.org/html/2406.15243v2#S1.SS1).
It supplies the original nearest-neighbor FK normalization and
the link from vanishing critical magnetization to critical
finite clusters under the ordinary free law.

Root also actually read the successful
[ADCS v3 PDF text](https://arxiv.org/pdf/1311.1937), extracted lines
0--459, covering the original Hamiltonian, boundary conventions,
continuity statements, and the nearest-neighbor reflection-positive
application. The displayed remark at lines 335--340 records
divergence of susceptibility as beta increases to beta_c; graph
monotonicity and nonnegative sums give divergence at the critical
free state itself. No new full-paper audit, IIC theorem or
cluster-size exponent is claimed. An attempted HTML open failed;
the successful PDF text read is the adopted primary check.

## 5. Execution and intended next step

All mathematical deductions in this batch were analytic. No model
enumeration, simulation, CAS or executable theorem checker was run.
Python was used only through uv run for text correction and document
metadata. The accidental escaped control byte was fixed before
the complete final author read and before review submission.

Only this unit's new main and formation were written by root for
UG. Other units and shared files remain read-only. Publication is
still a future action at formation time; no commit, forum post,
cache reset or editor-independent approval is invented. The
independent review will decide whether this stronger obstruction
is accepted. The original full research problem remains **OPEN**.

## 6. Actual complete review and author acceptance

The subsequently delivered
[complete independent review](review-uniform-parity-matching-collapse-batch-41.md)
by **/root/matching_audit** gives **PASS** for every UG1--UG18
and unnumbered argument, with **zero mandatory mathematical
corrections**. The reviewer actually read its complete review
back as 1--230 and 231--422 and checked metadata, source bindings,
links and controls before clock **2026-10-12 19:52:08 UTC**.
Those are the reviewer's actions, not additional author checks.

| Review LF | Bytes | SHA256 | Git blob |
|---:|---:|---|---|
| 422 | 21909 | 6cef28566e7e00cf6a78cfb2d9bca1f5c18d8076d64b760bee0a109339586663 | a01c3e3b77faa4c1b8d3b7d9e38dd5dcd67aceb2 |

Root then actually read **all 422 lines in one complete unclipped
display**, followed by a fresh identity check and the tool clock
**2026-10-12 19:52:30 UTC**. Root accepts the review in full.
The 369-LF main and the review remain unchanged. This appendix
preserves the previous 125-LF formation prefix exactly and
records a later action without altering the original pending status.

The accepted quantifiers are the deterministic supremum of fresh
expectations over every canonical spanning H and finite even A,
with the relative-V diffuse-source assumptions. The original
Gaussian pays them, including every real N. The actual q_K and
label-dependent mixed-cost domination remain within their specified
finite-K experiment. No label-dependent cost is incorrectly
assigned to a single pre-label source response.

The conclusion does not bound the complete R or L by a vanishing
quantity and does not decide Gaussianity or the original conformal
target. A subsequent geometric parity-repair proposal retains
actual paths and intermediate clusters and is a separate research
object, not a premise or consequence proved by this review.
Publication and any forum communication remain later actions.
