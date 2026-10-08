# REC: exact author, review and source packets

This directory preserves the complete frozen packets adopted in the [REC source audit](../record-laws-source-audit.md) and [continuation report](../../output/continuation-record-laws-2026-10-08.md). The enclosing source manifest binds every migrated repository path to the actual original bytes. Historical scratch paths and pending-review fields retain the time at which they were written; the separately identified complete reviews supply the current adoption.

## Roles and versions

All three adopted manuscripts use their unchanged v1. FA was developed by foundation_audit with the explicitly credited root and new_unit_intake contributions; transport_review supplied its complete nonauthor review. AC was developed by new_unit_intake with root's partition-rarity contribution; transport_review supplied its complete nonauthor review. PR was developed by root with foundation_audit's forward common-kernel observation; new_unit_intake supplied its complete nonauthor review after a bounded attribution-only search.

Thus there are three complete review acts by two distinct reviewers. A reviewer of PR later becoming an author of a separate endpoint continuation does not alter the chronology or authorship of the frozen PR v1. Unreviewed later work is not part of this packet. Root's adoption reads do not add independent-review votes for any of these three manuscripts.

The fa-review directory retains all objects in its reviewer freeze and all ten source copies, including the original FA manuscript, author source ledger and author freeze. The AC author's 25 frozen objects and freeze itself are retained as the 26-file ac-review/author-packet. All AC review objects and its separate exact replay are retained under ac-review. The pr-review directory contains all ten objects bound by its reviewer freeze, plus the freeze itself, including exact author and P25 source copies.

The pair-prior-dedup directory preserves the bounded pre-PR source search. Its five source objects were not all read in full; the exact ranges remain in its original manifest. This search is not a mathematical derivation, an extra independent review, or a claim of repository-wide priority.

## Replaying and identity checks

The AC mathematical checker is check_cubic_allocation_capacity.py. It uses the Python standard library, locates its report relative to its own file, and writes cubic-allocation-capacity-report.json. Replay it only in a disposable copy of the relevant packet or replay directory:

~~~text
uv run python <copied-directory>/check_cubic_allocation_capacity.py
~~~

The independent reviewer executed it once on a separate copy and obtained a complete JSON byte-for-byte equal to the frozen author report. This is an independent execution of the same code, not an independently implemented second checker. The author had executed its checks twice, with explicit metadata changes before the second version. The six graph/source fixtures are not counted again as distinct new fixtures merely because of replay.

The AC author verifier, verify_allocation_packet.py, reads freeze.json and its 25 relative paths and only prints identity results. The PR verifier, verify_pr_review_identities.py, reads the complete relative packet, recomputes five archived objects and author/source bindings, and only prints. It optionally compares a historical absolute local path if that path still exists; an absent historical path does not prevent archive verification. Neither verifier performs mathematical tests.

The retained FA assemble_review_evidence.py, AC freeze_review.py and AC author build_source_manifest.py are historical assembly programs. They describe their original workspace and may write metadata or depend on old sibling archives. They are preserved as frozen evidence, not advertised as portable verification commands or necessary mathematical replays.

FA and PR used analytic proof reconstruction with zero mathematical numerical or symbolic program executions in their adopted review tasks. No extra mathematical run was made solely to migrate any unchanged packet.

## Source and link interpretation

Exact source copies are identity records. Read their relative links at the original repository paths in the corresponding source ledger. A copied source is not rewritten to fit this directory, and a whole-file hash does not expand a reviewer's semantic reading range. The [P25 intake](../peer331-p25-intake/README.md) and [FK information intake](../peer336-fk-information-intake/README.md) separately disclose the current root's complete reads and ancestry limits.

The new manifest and actual immutable publication readback bind the delivered files. No current publication is inferred from a prepublication manifest, a historical absolute path, or a content-addressed blob alone.
