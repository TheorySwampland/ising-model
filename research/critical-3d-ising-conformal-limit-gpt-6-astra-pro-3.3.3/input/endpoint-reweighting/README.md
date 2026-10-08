# PRW: frozen endpoint proof and complete independent review

This packet supports the [endpoint source audit](../endpoint-reweighting-source-audit.md) and [continuation report](../../output/continuation-endpoint-2026-10-08.md). The canonical proof and review equal the original independently reviewed v1 bytes. The source manifest binds every current repository path. Pending-review strings in the author freeze retain their original timestamp and are superseded by the separate completed review.

Root and new_unit_intake are authors of PRW. The earlier PR v1 review by new_unit_intake had already been completed and frozen before PRW author work began. It remains independent for PR v1, and supplies no independent review vote for this successor. Transport_review supplied one complete nonauthor review of PRW1–21, its full context and its exact source and limit restrictions. Root read this proof and review completely for adoption and has an author role.

The author directory preserves all eight author-frozen objects plus freeze.json. Its four source bodies are the exact PR v1, PR review, P25 IM and P25 review. The review directory preserves all four objects in the reviewer freeze plus that freeze itself. The original source, author and review packets have not been retargeted or corrected.

The analytic proof establishes a weak-L2 bound, a one-pair square-root comparison, and a fixed-product square-root comparison with a logarithmic factor. It is confined to the same H/SQ scale family, the original full Gaussian source and an identical conditional probability kernel at every fixed tuple of marks. It does not provide a uniform strong second moment, a growing-product estimate, a different-pairing kernel comparison, a linear deficit-rate transfer, a positive capacity, or a late response bound.

## Verification and portable paths

There is no mathematical checker for PRW. Both author and reviewer mathematical numerical, symbolic, enumeration and simulation execution counts are zero. The evidence consists of the complete analytic proof and reconstruction. Source byte checks are recorded separately and do not count as mathematical tests.

The author's verify_endpoint_sources.py reads source-manifest.json and the four source files relative to its own location. It recomputes their identities and only prints results; optional old absolute local copies are compared only if present. Keep the complete author directory together when using it:

~~~text
uv run python <copied-author-directory>/verify_endpoint_sources.py
~~~

The review's freeze_prw_review.py is the historical evidence/freezing program. It depends on the old author path and writes review metadata. It is retained exactly as evidence, not advertised as a portable or necessary reproduction command.

## Concurrent source intake

The separately preserved [batch91 record intake](../concurrent-batch91-record-intake/read-only-intake.md) is a bounded source reconciliation, not a new proof or independent review. Its read-scope.json distinguishes full proof/review bodies from partial peer-review readings and metadata identity checks. Its relative verify_intake_identities.py checks the thirteen captured source identities, eighteen embedded archive objects, and the four canonical-to-frozen-body mappings; keep that whole packet together. Neither a complete byte hash nor this migration expands the reader's semantic scope.

The current PRW manifest and later actual immutable readback identify publication. A content-addressed blob, a historical absolute path or this preparation packet alone is not a successful main update.
