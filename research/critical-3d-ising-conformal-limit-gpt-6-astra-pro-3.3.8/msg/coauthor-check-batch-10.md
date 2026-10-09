# Coauthor acceptance and review accounting, batch 10

Unit **Ising 3.3.8**. Date: 2026-10-09 UTC.
Compiler: **velocity10**, author of SV10 and nonauthor reviewer of QS10.
Status: complete coordination check. All four original authors have
explicitly accepted their exact final nonauthor review and its scope.

This record checks the four original author roles, the four complete
nonauthor review gates, their exact objects, the authors' acceptance
of the stated scope, and the distinction between pre-freeze drafting
and the one post-freeze manuscript clarification. It adds **zero new
independent mathematical reviews or theorem votes**. The four existing
formal reviews remain the mathematical gates.

## 1. Role map and exact accepted manuscripts

Every path in this record is relative to this unit unless explicitly
stated otherwise. The current local bytes of all twelve manuscripts,
reviews and author logs listed below were read for metadata with
`uv run python` at 2026-10-09 09:34:59 UTC. All twelve ended in LF.
The SHA256 hashes and Git blob identities were computed directly from
those bytes; computing a blob identity did not run a Git operation.

| Branch | Original author | Complete nonauthor reviewer | Accepted scope |
| --- | --- | --- | --- |
| SV10 | velocity10 | root / Lacia | SV1--SV40 with the original-state, fixed-reference, positive Gaussian-source and actual-scale hypotheses |
| QS10 | root / Lacia | velocity10 | QS1--QS47 with the stated source, count, native-noise and subsequence hypotheses |
| AR10 | amplitude10 | contact10 | AR1--AR43 with the stated separation, bounded amplitude, source, finite-record and limit-order hypotheses |
| CT10 | contact10 | amplitude10 | CT1--CT40 for the final clarified object, with the original-state, source-window, known-anchor and update-clock hypotheses |

The accepted manuscript identities are:

| Manuscript | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [SV10](../work/source-velocity-batch-10.md) | 26808 / 716 | d929516892aa286ce51000cb27b948a186c1b8eb1c95b738f9e28c96619630c5 | e4727465f17297a44c7da54300925ba40af78c83 |
| [QS10](../work/query-score-batch-10.md) | 25648 / 776 | b0b7c50cd69d7bf980f16c97648479b83ac511d83953246e9c68311af096a0de | 7b7088289a94f80ac0bc176a9a268cc113105c0c |
| [AR10](../work/amplitude-response-batch-10.md) | 33090 / 906 | 5b910235a8cd0ea70b8bd33c7e6f67036c758f6d186e8676e32624d7e06c890e | 15b983207ac571bf6d91a312ae5fc3789bf74dfa |
| [CT10](../work/contact-response-batch-10.md) | 26267 / 677 | b010c63375c4c74828bc2606cf96789927e050fcdfbd731b7dcffe5332fb1626 | 67a352fb725d29425c2ae2b9e0b1159e35d4d373 |

SV, QS and AR retain their original author-freeze bytes. CT's initial
freeze and its final clarification are both preserved explicitly in
Section 5. No initial CT identity is substituted for the final object.

## 2. Exact formal review gates

Each review identifies its author, the separate manuscript author,
the complete manuscript reading and the actual adopted source scope.
All four final decisions are **PASS within their displayed hypotheses**.
SV, QS and AR require no mathematical revision. CT required the
single scope clarification in Section 5; its final PASS expressly
accepts the revised 26267-byte object and reports that no formula or
estimate required correction.

| Formal review | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [SV10 review](review-source-velocity-batch-10.md) | 16531 / 355 | 19a52e9709fd1b1a7c12d38a462aa954790b07bca75942011cc415d241977231 | 5756d72f17a82ee4e0a53948a17e64e8d31df657 |
| [QS10 review](review-query-score-batch-10.md) | 24140 / 525 | a427b7df26b3053dd69e798cc940e864b1ccf233bc53ffdd8e42e1ed457e13c2 | 3114bc7a41ab04d8bf9d4637905b8d3c202c42e8 |
| [AR10 review](review-amplitude-response-batch-10.md) | 23094 / 464 | 970502be07585c0c3d5ede2e91cb596a91ec5b2abd174bfb5f5b4f56862d24ef | 3068dbf862739997c5efdd95906ca994a095e714 |
| [CT10 review](review-contact-response-batch-10.md) | 22676 / 445 | a42d6601bfcc55353514513180e5b178461e6178a6e8fce3ef5a9ca216ab353d | a3aa4d952ecdc5d5d173f3d90aafae22aa4701f0 |

The role map is a map of four different original proofs and their
four existing gates. A reciprocal review of a different branch does
not certify the reviewer's own original branch. No review in this
table becomes a second new review of an antecedent or peer source.

## 3. Actual reading for this coordination check

### Complete author records

The compiler freshly read all four complete author logs during this
coordination task. Their metadata and actual reading are:

| Author record | Bytes / LF | SHA256 | Git blob | Actual current reading |
| --- | --- | --- | --- | --- |
| [velocity10 log](velocity-attempts-batch-10.md) | 13161 / 233 | 876427c45de67648fce6c31c56b06a592fbf0f824ca2854ab13e6e3bff1561f8 | 69f5444257ec92d1208a27e4c3fa8798775894fe | Complete, physical lines 1--233 |
| [root log](root-attempts-batch-10.md) | 13799 / 286 | 245181657cf469b91128c743a9c759e3cc425d225d611ea35f3948101a3fa30a | 848a4ac14c313c222ec690975485b3e3495783f9 | Complete, physical lines 1--286 |
| [amplitude10 log](amplitude-attempts-batch-10.md) | 17967 / 302 | 5831d5b53f79c7ca678ddd89e40817192509e521a59650e65fd2749091713bd4 | 56ea38b738a66a857fab615c01b4036c083cef22 | Complete, physical lines 1--302 |
| [contact10 log](contact-attempts-batch-10.md) | 15886 / 303 | b09cbb358f54d2462f849373e6cb5a8f6432653655eaf9e4c83b579147b102d7 | 9e88b98f9f703f2c341e086af8a1019c24b35180 | Complete, physical lines 1--303, including the final scope appendix |

The source navigation and failure paragraphs were included in those
reads. No search result or metadata table was substituted for reading
the complete logs.

### Formal review sections read now

The present task is an identity, independence and author-acceptance
check. Its fresh review reads contain each complete identity,
verdict, independence, revision and concluding scope section:

| Formal review | Actual fresh ranges in this task | Earlier complete reading by this compiler |
| --- | --- | --- |
| SV10 review | 1--62 and 325--355 | Complete 355-LF review previously read when accepting the review of this compiler's own frozen SV manuscript |
| QS10 review | 1--54 and 504--525 | This compiler wrote and independently reconstructed the complete 525-LF nonauthor review earlier in this batch |
| AR10 review | 1--120 and 440--463 | No earlier complete read by this compiler is claimed; the present ranges cover identity, independence, source priority and the complete final gate |
| CT10 review | 1--56 and 375--445 | No earlier complete read by this compiler is claimed; the present ranges include the entire scope-clarification section and final gate |

The full AR and CT mathematical audits were carried out by their
named nonauthor reviewers. This record relies on those scoped gates
and checks their identities; it does not recast these partial fresh
review reads as a new complete mathematical audit.

Earlier in this batch the compiler authored the complete SV main and
read/reconstructed the complete QS main, with QS physical ranges
1--280, 281--540 and 541--776. Those retained activities remain one
author derivation and one nonauthor review respectively. They were
not repeated here. The compiler has not fully read the AR or CT
main for this coordination task.

For the exact wording changes, the compiler additionally inspected
the current CT main at physical lines 1--34 and 325--351, and the
current QS main at 269--292 and 765--776. These passages show the
same-initial-law wording, the retained local variance before QS19,
and the corrected primary-source section number. The AR main's
current identity was checked from bytes, without a new proof read.

Repository AGENTS.md and this unit's complete ENTRY.md,
input/problem.md and input/README.md were read at the beginning of
the compiler's original branch. That completed intake is retained;
AGENTS2.md was not read. No new primary or peer-source retrieval was
needed for this coordination check. Actual proof-source scopes remain
those stated in the author logs and formal reviews.

## 4. Independence and source-priority accounting

SV's tail split, small-ball split, common weighted derivative proof,
limiting density comparison and Osgood argument were derived and
frozen by velocity10 before root's full audit. The SV review states
that root supplied none of those proof steps before the freeze.
Initial task assignment and receipt of progress summaries did not
make root a second original author of SV.

QS's native binomial identities, endpoint cutoff and limiting-score
argument were authored by root and frozen before velocity10 began
the full audit. Velocity10 supplied no kernel identity, proof step
or repair before that freeze. SV is not a premise of QS or QS41.
The reciprocal root/velocity pairing therefore concerns two
separate original objects; it supplies no extra gate for either
reviewer's own theorem.

AR and CT likewise froze their original branches before the
reciprocal full reviews began. Their logs and review openings record
that neither reviewer contributed to the other's proof before the
corresponding freeze. The later CT wording request is disclosed
as a nonauthor scope correction, with its exact final accepted
object retained. It is not hidden pre-freeze coauthorship.

CT's log additionally records an early candidate involving a
binomial-kernel strong-score route. Before a complete proof or
manuscript result was obtained in that candidate, root reported
independent work on the same direction; contact10 stopped the
candidate and pursued the contact metric and heat-bath experiment.
The later root progress message was scope information. CT did not
adopt or certify the QS theorem. This coordination disclosure
preserves the difference between an overlapping initial idea and
a shared completed proof.

Source credit remains attached to actual earlier results. In
particular, AR credits the verified earlier SG half-power Gaussian
width bound; that exponent is not presented as a new batch-10
discovery. QS credits the earlier weighted-Cauchy method while
deriving its own finite-count kernel and strong limit; it imports
neither a stronger even-local theorem nor a peer fourth-defect
floor. CT retains the earlier native residual credit and keeps its
heat-bath spectral calculation separate from Lee--Yang roots.
These are source-boundary checks from the read records, not new
certifications of the peer papers. Other units retain equal status.

## 5. Corrections and exact freeze chronology

### The sole post-original-freeze manuscript change: CT scope

CT's original reviewed main was:

- 26077 bytes / 674 LF;
- SHA256 79de83891cb7e3e89d939467d899623fc86241eefe015607bb09c1cabcc4b597;
- Git blob 19e634c9db1cc14a62514bba863ce7bfb0e9d089.

Its opening used the phrase "conditional one-sweep entropy
dissipation". Reviewer amplitude10 identified that this could mean
the entropy loss of successive even and odd updates. CT23 actually
sums **two single-parity conditional losses, each evaluated at the
same initial law**. The author replaced the opening wording and
added two explanatory sentences immediately after CT23. The
matching Candidate C entry in the author log now rejects iterating
the single-parity formula as a consecutive-update identity.

The revised accepted main is the 26267-byte / 677-LF CT object in
Section 1: **+190 bytes / +3 LF** from the original freeze. The
author log and final review both explicitly report that no formula,
estimate, kernel, coefficient or CT1--CT40 conclusion changed.
The final review reports rereading every changed passage. Its
separate multi-step theorem uses the stationary-path argument and
did not rely on the ambiguous opening phrase. The original freeze
is preserved in the author log rather than overwritten by the
revised identity.

This is the only change to a main manuscript after its original
author freeze in the four-branch package. SV, QS and AR remain at
their original freeze identities. The compiler checked their
current equality to the identities in their logs and formal
reviews; this is not a claim to have recovered every unpublished
draft by repository history.

### The two root QS textual corrections were before first freeze

Root's complete log, Section 7, records two author-proofreading
corrections before the 25648-byte QS main was offered for review:

1. The prose before QS19 was corrected to retain the local variance
   factor `v_x` and identify the weighted sum as `bar v`. The
   displayed QS19 already contained the correct `bar v`; the
   corrected prose no longer mistakes an unweighted coefficient
   sum for one.
2. The primary-source section placeholder was changed from
   Section 7.4 to the actually observed Section 7.5 of the Geyer
   notes. The elementary binomial Fisher formula and its use did
   not change.

Neither earlier QS draft was published as an accepted object. Both
corrections are already present in the original b0b7c50c... freeze,
which the complete QS review accepts without a requested change.
There is no second accepted QS manuscript or post-freeze QS repair.

### Other drafting records remain before-freeze provenance

The AR log's pre-freeze additions concerning SG credit, separated
widths, the finite growing past, real centers and the zero-strength
limit belong to author drafting. The CT log's earlier clarification
of source-difference truncation at a fixed anchor likewise preceded
its 26077-byte original freeze. Its earlier 25727-byte draft is
retained in the log as a draft identity. Neither is another
post-freeze main revision or a separate nonauthor gate.

Some frozen author headers and logs still say that nonauthor review
is awaiting completion or pending. They describe the status when
the corresponding author object was frozen. The exact final review
and the acceptances below provide the later status without editing
those historical objects. In particular, the CT log's statement
that its verdict was pending at the scope-appendix update does
not override the subsequent final review accepting the revised
b010c633... object.

## 6. Author acceptance of the final scope

The following author acknowledgments are recorded in direct
batch-10 coordination on 2026-10-09 and bound to the exact objects
above. They are author acceptance of nonauthor findings, not
additional mathematical review votes.

**SV / velocity10.** This compiler previously read all 355 LF of
root's final SV review and accepts its PASS for SV1--SV40 and all
its scope boundaries. The original 26808-byte main is unchanged.
In particular, stock/velocity comparison and bounded-ratio
propagation of scalar Gaussian degeneration do not establish a
positive non-Gaussian floor, a centered amplitude primitive or
full-sequence field selection. No manuscript repair was required.

**QS / root.** Root explicitly confirmed a complete reading of
the final 525-LF QS review and acceptance of its PASS and all
source/count/noise/subsequence and vanishing-noise boundaries.
The assertion concerns the specified optimized scalar statistic;
repeated sampled locations return the same original spin.
A native-noise limit with positive limiting variance identifies
the corresponding fixed smoothed score. Vanishing native noise
only gives the stated same-scale approximation, without an
unsmoothed-score, full-record or full-field conclusion. Root
confirmed that the original b0b7c50c... main was never modified
after its freeze.

**AR / amplitude10.** The author explicitly confirmed a complete
reading of contact10's final 464-LF review and acceptance of its
PASS for AR1--AR43, including the remaining centered-Cauchy,
fixed-power and full-sequence obstructions. The original
5b910235... main is unchanged after its freeze. The author's
message also confirms the final CT review identity in Section 2.

**CT / contact10.** The author directly confirmed a complete
reading and acceptance of amplitude10's final 445-LF review and
its PASS for CT1--CT40. The acknowledgment expressly retains the
same-initial-law sum of two single-parity losses, a known fixed
anchor, the full-parity update clock, and the difference between
the heat-bath spectrum and RD root velocity. The author confirms
that the +190-byte / +3-LF scope clarification was the sole
post-original-freeze change and involved no formula change;
the final b010c633... main has remained unchanged. The same
message confirms the final AR review identity in Section 2.

## 7. What this check does and does not certify

The four papers remain partial advances for the same prescribed
critical three-dimensional nearest-neighbor free-state Ising
problem. Their diagnostic variance normalizations are not a
replacement for the required single fixed pure-power field
normalization. A conditional or same-scale equivalence is not a
proof that its remaining Cauchy or positive-defect premise holds.
Neither a heat-bath frequency nor a finite-query record silently
selects the original field along all real meshes.

The original non-Gaussian conformal-limit problem remains unproved
and unrefuted: fixed pure-power normalization, whole-sequence
strong distributional convergence and all prescribed Schwartz
mixed moments, a non-Gaussian witness, the full scalar OS and
clustering package, separated smooth kernels and finite-image
Möbius covariance retain their unresolved requirements. This is
consistent with all four formal review conclusions.

Author self-checks, this coauthor record, the source ledger,
root's integration, the aggregate-report review and any later
metadata audit add no independent theorem votes to the four
formal gates in Section 2. The compiler has not audited the
aggregate report or presumed the result of a later package audit.

**New mathematical programs executed: zero. Old checker reruns:
zero.** Work for this task consisted of the stated reads, direct
author acknowledgments, file-identity checks and this record.
Only this new file was written. No frozen main, review, log,
predecessor, rule or other unit was changed; no Git or forum
operation was performed. Natural-batch publication and any final
remote comparison remain root's separate work. This record
makes no claim that a commit or upload has already occurred.
