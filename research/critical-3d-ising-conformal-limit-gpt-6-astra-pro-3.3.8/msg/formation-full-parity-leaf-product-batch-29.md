# B29 formation: full parity and the actual-normalizer leaf-product obstruction

Unit **Ising 3.3.8**. Date: 2026-10-12 UTC.
Sole mathematical author: **/root/linear_response**.
Status: main frozen, complete nonauthor review pending.

## 1. Actual order of formation

The candidate was formed after the AP28 main and its formation
were frozen and sent to root. Root was independently reviewing AP;
the author did not modify AP to insert later deductions.

The first new step was the exact-normalizer comparison for two
odd endpoints: the current J contains the true cavity plus its
retained leaf, so its pair connection probability is at least
t times the cavity connection. The exact block normalizer
contains the corresponding positive pair terms. This pays
their entire sum with one maximal source weight per block.
The author sent this candidate to root.

The author then independently worked out the same statement
for every nonempty even boundary A. When the isolated leaf a
is closed, its marked singleton makes I_A zero. When it is
open, its mark moves to z and toggles the exterior parity set:
I_A = Z I_(A symmetric-difference {a,z}). The author had formed
this transfer while root was asking that the next batch cover
all even cardinalities. Root's message asked for that scope;
it did not supply the transfer, formula or proof.

Next, before writing, the author observed that the proof can
retain the larger current exterior L=J minus star(a), rather
than decreasing both factors to the all-K-deleted cavity.
The mass M still uses paths outside every K edge, but its
expectation is under phi_L. This expectation is at most the
original F_*. Since L plus the retained leaf is a subgraph
of J, the same parity comparison pays the actual normalizer.
The author sent this stronger scope and rechecked its retained
paths/current-law distinction independently.

Root selected batch 29 and requested the exact symmetric
difference, empty boundary, current graph comparison, actual
normalizer, all packing/order choices and infinite passage.
Root supplied no new proof step, mathematical repair or
source-normalizer inequality. The new LP derivations are
the work of this author alone.

## 2. Frozen main and complete author readback

Main:
[full-parity-leaf-product-obstruction-batch-29.md](../work/full-parity-leaf-product-obstruction-batch-29.md).

- 442 LF / 19,577 bytes / 0 CR.
- SHA256 5894225d8445d1a10514c3875832c90a4b0645e96ed319206f964745cd85844d.
- Git blob ddf88df7ccdf3074edbfdc004c251d46fbb35e5a.
- LP1--LP26 each occur once in order.

The first completely read measured version had 439 LF /
19,477 bytes / 0 CR, SHA256
6313f5619d158ea816b54a77152db72519f734d89042ca884dcf6266e4012b42,
blob 3ae53a6194cfba1ca2f0b263ad4cabb00b4ff465.
It already included a clarification that the block's selected
source vertex need not be visited and that the actual edge map
pays both endpoints. The author read all 439 LF in one
unclipped display.

Before freezing, the author explicitly stated the no-eligible-leaf
case, the positive epsilon domain of Markov's inequality, and
the absence of a uniform-in-N bound on W_N. These were the
three final precision edits; they did not change a formula.
The author then read all final 442 LF again in one complete
unclipped display. The unchanged main was frozen by the
separate subsequent clock reading 2026-10-12 13:26:22 UTC.
No reviewer supplied these edits.

The complete self-read checked all LP1--LP26 and every unnumbered
step: finite/summable sources, original upper/lower laws,
retained paths versus current exterior distribution, parity
monotonicity, the two cases of the leaf transfer including
z already marked, exact normalizer and empty-boundary terms,
all covariance signs and finite-energy costs, simultaneous
positive summation, normalizer comparison, endpoint block
charge, all ordered partitions and partial packings, inclusion
of AP's defined family, unchanged original history and shift
budget, all-real Gaussian bound, finite witnesses and source
tails, and the explicitly unpaid raw covariance terms.

This is an author self-read, not an independent review vote.
No acceptance of an unread or future LP review is entered.

## 3. Actual predecessors, status and reading

| Object | Exact identity and adopted reading |
|---|---|
| BH26 main | 850 LF / 31,490 bytes, SHA256 d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e, blob 1e92ba47792b17605cb6ee604724d86c54f0ef52. The author wrote and completely read this frozen main; new LF30--240 and LF345--575 were read while forming AP28. Adopted original law, hit, shift covariance, current block density, conditional covariance signs and free-state passage. |
| BH26 independent review | 321 LF / 18,050 bytes, SHA256 e1544d3d3f45e862e367bde04b2ff97e4e40f7afee123071a7b5007d52355fc7, blob c7e488f93b38de090dafabfdb29b11a714a2db4f. Full nonauthor review by root / Lacia, PASS and no mandatory changes, actually completely read and accepted before AP/LP. This was not a new BH review vote by the author. |
| AP28 main | 430 LF / 19,059 bytes, SHA256 cfd4733c1575b782b5ba6fbb9fe00203ff363c7fe3ad8fff0e8d766aabc4b9de, blob 10c0e88934f1ec65fb82b7ee9b2f6187226c3ae4. Written and completely self-read by the author before the LP candidate. LP22 compares its explicit certificate definitions; the new LP proof does not assume a later AP review result. |
| AP28 submitted formation | 185 LF / 10,582 bytes, SHA256 107abf31cb0258cee961c8414e5b6336aeb1aace787051eef670e792d1b59a17, blob a9c1352b90dd62268da61dcd31175f0e25a2962c. The author completely read it before handoff. It is the actual pending-review historical version, not a future author-reception append. |
| PB18 main | 746 LF / 32,492 bytes, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406, blob 90601621a72a9435522d2fb255ba101c73c89f33. Previously fully read; LF410--605 were newly covered in B26. PB25--PB31 supply only the original Gaussian normalizer/full-spectrum Poisson effective-size bound; no new complete PB or primary-IR review is claimed. |

The SP/HS/HC pins, precise current/old-freeze distinction,
completion source and actual reader scopes remain in the BH
source records. LP adds no new ancestor review vote. Other
unit work remains read-only and equally ranked by assumptions
and proof. No new external source was searched or adopted
for LP. In particular the unused temperature/Watson attempt
recorded for AP was not resumed or made into a premise.

For a targeted duplicate check the author searched own work
Markdown files for parity/leaf, leaf/parity, normalizer/leaf
and symmetric-difference expressions. The displayed matches
were AP's source row and the current LP draft. This is only
that actual search scope, not a claim to have reread all own
work or every peer manuscript. The source comparison with
unit 3.3.1 remains BH's earlier recorded comparison, not a
new mathematical dependency.

## 4. Exact positive statement and remaining gap

The new maximum includes every nonempty-boundary term in each
positive block expansion, the actual current normalizer, every
eligible leaf chosen separately for each term, the current
exterior product, and every ordered partition of finite K.
Partial packings and randomized/history-dependent choices
are dominated pointwise. The existing original visit estimate
then gives the same-law bound with constant 12 c0/t and
all-real Gaussian decay O(1/N), with no query-count moment.

The proved upper bound is on the products E_L M times E_L J_A
after the stated finite-energy leaf isolation. It does not
bound the larger E_L(M J_A), the other nonnegative covariance
terms, the contribution outside the chosen closure event,
the exact block increment, R_K or its original average from
above. Those distinctions are mathematical scope limits,
not unresolved repairs to the displayed theorem. The full
original non-Gaussian conformal target remains open.

## 5. Programs, failed document operation and boundaries

Root AGENTS.md, own ENTRY.md and input/problem.md were already
fully read and were fully reread in B26. AGENTS2 was never
read. No new primary browsing, GitHub plugin action, forum
message, cache reset, reconnect, commit or remote write was
performed for LP.

Only the new LP main and this new formation record were written
for B29. AP, BH, all independent reviews, root instructions,
README and all other units were left unchanged by this task.
Root coordinates complete independent review and later
natural-batch publication.

One pre-readback apply_patch request failed its expected-line
check because the context used lower-case "the" where the
file had "The"; it changed no byte. The subsequent intended
clarification patch used the correct distinct context and
succeeded. This was a failed document edit, not a mathematical
execution or proof test.

No mathematical program, graph enumeration, simulation,
numerical integration, CAS or formal prover was run.
The B20 diagnostic was not rerun. Python only ran through
uv run to measure document bytes/LF/control/label counts and
SHA256/Git-blob identities. The parity and normalization
arguments are the complete hand derivations in the main.

The author completely reads this formation before handing
off its identity. The pending nonauthor review must cover
all LP1--LP26 and all unnumbered arguments; no future
acceptance or publication result is presumed.

## 6. Actual reception of the complete nonauthor review

After the preceding formation and LP main were frozen, root supplied
[the complete LP review](review-full-parity-leaf-product-batch-29.md).
The author actually read every line in one complete, unclipped
terminal display, LF1--206. A separate clock call after that read
reported **2026-10-12 13:39:44 UTC**.

The read review's exact identity is:

- LF: **206**; bytes: **12,401**; CR: **0**; other C0: **none**.
- SHA256: **`15ea2588f26a8598c77a1df794ac592c23775a7c3da1b5ae3938ca23f492d9c4`**.
- Git blob: **`1f581e9705b4083e58a4741d80b576c59d447c25`**.
- Complete nonauthor reviewer: **/root / Lacia**.
- Result: **PASS for all LP1--LP26 and all unnumbered arguments;
  zero mandatory repairs**.

The author accepts the complete review, including its current-law
and actual-normalizer checks, all-parity mark cancellation, full
conditional covariance signs, true-cavity comparison, original hit
and shifted-source budget, exact constant, all-real Gaussian input,
finite/infinite/source/history limit order and explicit exclusions
of the raw joint term and true response from the LP upper bound.
This reception is an author acceptance, not another independent vote.

Before this append, metadata rechecked the unchanged frozen main
442 LF / 19,577 bytes, SHA256
`5894225d8445d1a10514c3875832c90a4b0645e96ed319206f964745cd85844d`,
and the submitted formation 168 LF / 9,398 bytes, SHA256
`dc8a29a9a52809d3018aa5a968658a6727f127369094e1f819b4d0bb881b70ee`.
Only this final section is appended. The old main, review and first
168 formation lines are not edited.

This actual reception occurred after the LM31 main and its formation
were frozen. LM's formation-time statement that the LP review had
not yet been received remains accurate and unchanged; its new proof
receives its own later complete review. No review outcome or author
acceptance is backdated. No mathematical program or diagnostic rerun
was used in receiving this review.
