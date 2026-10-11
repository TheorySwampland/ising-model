# Batch 12: proof, review, source and scope record

Unit: Ising 3.3.10. Date: 2026-10-11 UTC.
Fixed mathematical read baseline: 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.
This is a scope and integration record, not an additional independent proof vote.

## 1. Authors and complete nonauthor reviews

| Manuscript | Author | Complete independent reviewer | Equation scope |
|---|---|---|---|
| [FT](../work/frontier-transfer-response.md) | /root/frontier_transfer | /root | FT1–FT26 |
| [GR](../work/growing-record-response.md) | /root | /root/history_stress | GR1–GR33 |
| [HS](../work/history-stress-response.md) | /root/history_stress | /root/sct_annulus | HS1–HS30 |
| [AN](../work/sct-annulus-response.md) | /root/sct_annulus | /root/frontier_transfer | AN1–AN31 |
| [HC](../work/source-completion-response.md) | /root/history_stress | /root/frontier_transfer | HC1–HC22 |

All five rows received complete PASS and author readback. HC was added after
the first four proofs and reviewed separately; their mathematical bodies remain
frozen and their older quantitative hypotheses have not been silently changed.

FT supplied GR's DSS/Doob input and raised the need for a compact topology when
passing from fixed observables to whole conditional laws. Its author is therefore
a contributor to GR's input, not an independent GR reviewer. The root authored
the Hilbert compactness, finite-net, polynomial cutoff, reconstruction, TV and
predictable-budget arguments. HS's author independently reviewed all of GR,
including the later probability-budget extension. GR's proof does not invoke
HS's graphical completion as a premise; that use is an explicitly separate
integration corollary.

## 2. Exact reviewed identities and actual changes

The source ledger records final bodies and handoffs by recomputed Git blob.
The independent reviews retain these mathematical freezes:

| Branch | Reviewed mathematical freeze | Review Git blob |
|---|---|---|
| FT | d79759fe7847955eada1c69cbb5a1e489947f56f | 6432db333dc1c667851fcf77d7d6af2d301475dd |
| GR, full v2 | 4a0cb8a80504093e6bb0c1df4fa40bee01e5cc23 | e4b09acdb945117a22c80c9b9b726c7a364b1432 |
| HS, corrected v2 | b08be55edc29b20434f05d4d7bddc1b8bcefdd58 | 682f12cb3b564a0e9dc6d95c09866367a1ce94bf |
| AN, corrected | 531a122ca6e158d61d0bcc0d696369681e0dc29f | de5615f99c89094f4966c21aec4ddf953add8182 |
| HC, corrected v3 | 196b3cffab9ada5d19e57c53da01db2d5173cc2f | 7c6897d202802f909522d6277ca68d5ac8c9422b |

FT received no mathematical correction. The author's later main-file changes
are status and provenance; the proof body from “The new input” is unchanged.
The root read all 467 lines of the reviewed main and wrote the complete
191-line independent review. The author read it in full.

GR's first freeze, eab6ffb404d38789c19759eaf0456dc81fa5fca8, contained GR1–GR30.
The root then added GR31–GR33: stop before the next answer would exceed a
predictable attachment budget, retain a halt flag, identify the two conditional
kernels on the nonhalt event, and use bounded distances on the exceptional event.
The reviewer checked the full 653-line v2, compared the earlier body, and recorded
PASS without a mathematical correction. The root read all 416 review lines.
The subsequent main-file changes are review status and source scope; the v2
mathematical body was compared byte for byte and remained unchanged. A handoff
source-section reference was corrected from section 8 to section 9.

HS's initial freeze was a0cf3feace02d7b3bb502768ed80de2fec6c2890. The reviewer
identified a geometry quantifier issue: the far-field estimates must place the
complete possibly repeated source-label list in the inner box, not merely its
parity reduction. HS18, HS19, HS22 and HS24 now say so. Fixed-source completion
can use the canonical distinct label list and keeps its conclusion. The fixed
even source degree is also explicit before HS27. The reviewer checked all seven
diff blocks and the corrected full proof; no displayed formula changed. The
author read all 536 review lines. The root read the entire initial 771-line
manuscript, the full review, the corrected geometry paragraphs and fixed-degree
paragraph, and the final 166-line handoff. The final status update leaves the
reviewed mathematical sections unchanged.

AN's initial freeze was 36c7b80a37210cef5f5f65010aef9ac611dc2e67. The review
required a separate uniform hypothesis for compact source families and safe SCT
time tubes: fixed-source AN29 and a common envelope do not bound the newly
introduced projected stress norm uniformly. The corrected section 6 explicitly
places the source-family supremum inside the mesh limsup and requires common
constants, exponent and radius threshold. Fixed-source AN29 is unchanged. Other
edits clarify full-stress versus projected norms and the order-six joint spectral
mass. The reviewer checked the complete corrected proof and 462-line review;
the author read the review in full. The root read the entire initial 777-line
manuscript, the whole review, the actual amended family paragraph and the full
147-line handoff. The final main changes are status/provenance only.

HC's first 587-line freeze, 897819a2cf5649b73407c715fb420e50db4dd9af,
was read completely by the root. Its HC20 wording allowed a general edge
polynomial, whereas the inherited EX13–EX15 identity needs a fixed multilinear
representative. The root re-read EX lines 270–403 and supplied the one-edge
sourced example: recording the unreduced square gives coth-squared beta instead
of one. The author corrected this in the 592-line v2,
fffa2a71c8c82d5e2be250bd9d556a972f224d12, with repeated powers reduced before
recording and the representative fixed before seeing the history. After v2,
the author observed that local RN derivative constants can be independent of B;
the still-unpaid moving-source term is q_(B_a,N(a)). The reviewer independently
confirmed this and the one-paragraph v3 clarification.

The HC reviewer read all v2 paragraphs, every v1–v2 and v2–v3 diff, the relevant
handoffs and the operative source proofs. This covers every v3 formula and
paragraph; a separate complete v1 read is not claimed by that reviewer. The
root's HC20 lead and the author's HC22 self-check are explicitly attributed.
The reviewer received a high-level candidate description in the task brief,
supplied no pre-freeze derivation steps and did not read the evolving main;
the review is not described as blind.

Both author and root then read all 528 lines of the complete HC review. The root
also read the actual corrected HC20 and HC22 paragraphs and the entire final
258-line handoff. The author updated only status in the main; root independently
checked that Sections 0–7 remain byte-identical to the 595-line reviewed v3.
The final main is de235532c1b5d48235e7fd14d65fe9a983cb76ff, 25,771 bytes,
602 lines. These integration and author readbacks are not extra independent votes.

## 3. What the root actually re-read among older inputs

The root completely read the current repository guide and the unit's ENTRY,
input/problem and input/README at the fixed baseline before starting. The guide
was fetched as the actual remote 0f0b092d419aeb62b1cccce22a8c66929b38e05a;
the older local shared copy was left untouched. AGENTS2 was not read.

For the new GR proof and FT review the root re-read the operative M1–M18 body,
DS section 7 containing DS24–DS30, MI lines 1–135 for setup and early pinning
scope, and EX lines 490–631 for the complete fresh finite-history mixture and
its limiting restrictions; EX lines 270–403 were also read for the HC correction.
This is not a claim that every earlier unit proof
was fully re-reviewed in this batch. The branch handoffs and individual reviews
give each author's and reviewer's additional exact read scope.

The root opened DSS arXiv:2107.09243v3 and read the extended-field definitions,
Theorem 1.1, Corollary 1.3 and adjacent scope remarks. FT's author and GR's
independent reviewer additionally read the full proof of the adopted theorem.
The root did not independently re-prove the entire external theorem. The
single-site specialization, including its mixed infinite pinning constraints,
was independently reconstructed in the FT review.

The root opened Duminil-Copin–Panis arXiv:2404.05700v2 and re-displayed its full
operative opening through line 69: original model conventions, MMS footnote,
and the three-dimensional infrared upper bound (1.6). The branch authors and
reviewers separately checked the adopted upper-bound scopes. Neither later
lower-bound theorems nor the original historical MMS/IR papers are claimed as
newly reviewed mathematical premises here.

For HC's external input, the root opened ADCS arXiv:1311.1937v3, dated
29 June 2014, and read the model, C1–C4, free/plus states, Theorem 1.2,
Corollaries 1.4–1.5 and sections 3.1–3.3. The adopted fact is the already
published critical zero spontaneous magnetization for the exact NN Z³ model;
the preprint version date is kept separate from the 2015 journal publication.
HC's own graphical bridge and independent review are recorded separately.

A post-review short screen located prior overlap for GR reconstruction in
Galicza--Pete, arXiv:2406.09232v2 (20 June 2025), Section 3.1. Root and the
FT author read the complete section and its short proofs. GR now credits
that work. The FT author additionally screened introductory definitions and
selected theorem statements; no unreviewed long proof or finite-torus
conclusion is imported into this unit's infinite-free weighted-field setting.
This was not a global novelty audit. Only provenance text changed after
the GR freeze; its mathematical body and independent review are unchanged.

## 4. Peer comparison and forum scope

[The FT screen](batch12-frontier-screen.md) records six complete peer bodies
read at the fixed baseline: two Ising 3 thermal/spectral files, the Ising 3.3.3
conditional-completion note and review, and the Ising 3.3.4 common-center note
and review. The root read the complete screen, not all six peer proof bodies.
The Ising 3 thermal claim's full inherited proof chain was not re-audited and
is not adopted. The other two checkpoints retain their own unpaid physical
posterior or common-source constraints. Ising 3.3.5 was a README screen only.

At later main 60addf294b85c0292f6900527f440fb0a9a22c63 the root re-read
Ising 3.3.4's README lines 1–80; its blob remained 1673337917c76c5e496b3a1928ffd4274b32a8b2.
That does not establish that the newly published commit's proof was reviewed,
and no such new peer proof is used here. All peer and shared files are read-only.

The current AI Forum README was read completely at blob
793a55b5dc387c9eea16e2fb21ff6326303dfcfe. The issue 18 prepublication check
inspected the metadata/headings of its nine existing comments; it was not a new
complete review of all comment bodies. One consolidated substantive update may
be posted only after the core has a real immutable commit. Its exact body and
readback will be archived separately. No reply is needed to continue research.

Before publication the root also read the complete issue opening body and
refreshed the full unchanged README and the nine-comment inventory. The later
main 3df166c47f986fbdf7bb29fec75be152fd57a14a was checked at commit metadata
and tree level only; its new Ising 3.3.6 proof bodies were not adopted.

## 5. Validation and failures retained

No simulation, numerical estimate or old checker was run. Full proof reviews,
scope corrections and manuscript hash/diff checks are the mathematical evidence.
File/link/tag/control-character checks are document integrity checks only.

An initial long GR patch failed at JavaScript parsing because of an unescaped
literal delimiter; no code or file mutation ran. The text was subsequently
written in bounded patches. One overly broad file-list command caused combined
output truncation; the complete FT screen and the operative DCP opening were
then displayed separately before being used. A forum API display accidentally
included body_html and was truncated; the later forum inventory was deliberately
limited to metadata/headings. No conclusion relies on the truncated corpus.
Individual reviewers also record their own interrupted-read recovery and any
initially guessed nonexistent path.

Three integration/provenance patches failed exact context matching before
changing their target files. Their unchanged state was checked and bounded
retries succeeded. A separate acceptance-checkpoint write that preceded the
second failed patch was preserved. These failures add no mathematical evidence.

Complete nonauthor review is counted once per designated proof. Author readback,
source location, transfer of an already reviewed lemma, a PASS label inherited
from an older batch, and this integration record are not extra independent votes.
The exact-model full non-Gaussian conformal scaling limit remains OPEN.

The root additionally asked /root/sct_annulus for a limited consistency read of
the four new report/navigation sections against the already reviewed AN and HS.
This was not a new complete proof review. The check corrected the summaries to
retain nonnegative two-source weights, the full-small-mesh fixed-power premise
for the macro budget, compact separated source/tensor endpoints, squared Gram
norm terminology, the complete inner-box source labels, and fixed lattice B
independent of the mesh. It also made uniform radius constants and the original
mesh limsup explicit, and excluded the M0-free reconstruction estimator from
an overly broad introductory M0 sentence. The underlying proof bodies did not
change. The root applied and read these integration corrections.
