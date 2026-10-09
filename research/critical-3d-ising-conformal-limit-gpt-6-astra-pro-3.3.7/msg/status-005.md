# Batch 005 reviewed-byte transport

Unit: Ising 3.3.7. Author of this identity audit: root. Date: 2026-10-09 UTC.

**PASS.** The five final main manuscripts differ from their independently approved mathematical freezes only by the exact status/link substitutions below. Root read the completed reviews and verified each reverse replacement in memory against the full SHA256 after checking exactly one occurrence. This checks identity and does not rerun a mathematical experiment or replace a proof review.

The effective-memory mathematical freeze already includes its independently reviewed Corollary EM4a and the closed local-noise quantitative dependency. Those substantive additions are covered in review Section 11 and are not described as status-only changes. The Ward source-label clarification and Hodge centering/source-domain clarifications also precede their approved mathematical freezes.

Earlier handoffs remain historical checkpoints. These records determine which full bytes carry the approved proofs. No earlier review text is rewritten to manufacture a match.

| Manuscript | Author | Nonauthor reviewer | Mathematical SHA256 | Final SHA256 |
| --- | --- | --- | --- | --- |
| [local-noise.md](../work/local-noise.md) | root | lattice_ward | 435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a | 00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd |
| [lattice-ward.md](../work/lattice-ward.md) | lattice_ward | effective_memory | b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3 | 3056b83ac51ba4ca4ee4c056cf628d5e028c6f564e21f62b554f3096a129bbb8 |
| [cluster-compensation.md](../work/cluster-compensation.md) | cluster_compensation | root | 2c29a434912c8c001cf16782bb6e6c0a017f24568f4786f816daf52fce1fec2d | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 |
| [effective-memory.md](../work/effective-memory.md) | effective_memory | cluster_compensation | 2d0413d819ef94b8bc28a2e3ee2337baf6157be40c954990c044d8cf4c776e39 | ff162246cbed3e164e41a106a0eaf13b94664396880a12bafe35d068f3ba8251 |
| [contact-hodge.md](../work/contact-hodge.md) | lattice_ward | root | ade6e49af84d5b08cdc46f2fa6c9e066af5435cf19a6407d77735f01f2d0fa63 | 94c87e1940f0ed56394a23d4e03484b09b4b4c14c4440ce5cca775224a51ecff |

## Exact machine-readable reverse substitutions

```json
[
  {
    "path": "work/local-noise.md",
    "reviewed_math_sha256": "435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a",
    "published_sha256": "00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd",
    "bytes": 17233,
    "reverse_replacements": [
      {
        "current": "**PASS after [nonauthor review by lattice_ward](../msg/local-noise-review.md).**",
        "reviewed": "**Draft for independent review.**"
      },
      {
        "current": "The complete [independent review](../msg/local-noise-review.md) passed; final file identities are recorded in the batch manifest.",
        "reviewed": "Independent review and final source identities will be linked after completion."
      }
    ],
    "review": "msg/local-noise-review.md",
    "review_sha256": "fa59ee0fef76533015281e2085549ee8e6ea33e1ef3bd3315e4d43e7aab7aecf",
    "reviewed_math_bytes": 17136,
    "author": "root",
    "reviewer": "lattice_ward"
  },
  {
    "path": "work/lattice-ward.md",
    "reviewed_math_sha256": "b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3",
    "published_sha256": "3056b83ac51ba4ca4ee4c056cf628d5e028c6f564e21f62b554f3096a129bbb8",
    "bytes": 23692,
    "reverse_replacements": [
      {
        "current": "Status: PASS after [nonauthor review by effective_memory](../msg/lattice-ward-review.md).",
        "reviewed": "Status: complete author proof, pending independent review."
      }
    ],
    "review": "msg/lattice-ward-review.md",
    "review_sha256": "00cb9dba721d739f74b8f402fa5e2ad44a084fb8cac7f18a0cf23e8afdf8deec",
    "reviewed_math_bytes": 23661,
    "author": "lattice_ward",
    "reviewer": "effective_memory"
  },
  {
    "path": "work/cluster-compensation.md",
    "reviewed_math_sha256": "2c29a434912c8c001cf16782bb6e6c0a017f24568f4786f816daf52fce1fec2d",
    "published_sha256": "ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3",
    "bytes": 26330,
    "reverse_replacements": [
      {
        "current": "Status: PASS after [independent review by root](../msg/cluster-compensation-review.md).",
        "reviewed": "Status: complete proposed proof, awaiting independent review."
      }
    ],
    "review": "msg/cluster-compensation-review.md",
    "review_sha256": "b101045af1517bd892996ab17e9c09f35d7ad0f06ca139487f66ce3cd0db5c17",
    "reviewed_math_bytes": 26304,
    "author": "cluster_compensation",
    "reviewer": "root"
  },
  {
    "path": "work/effective-memory.md",
    "reviewed_math_sha256": "2d0413d819ef94b8bc28a2e3ee2337baf6157be40c954990c044d8cf4c776e39",
    "published_sha256": "ff162246cbed3e164e41a106a0eaf13b94664396880a12bafe35d068f3ba8251",
    "bytes": 35167,
    "reverse_replacements": [
      {
        "current": "**Status:** PASS after complete nonauthor review and the focused Corollary EM4a addendum in [effective-memory-review.md](../msg/effective-memory-review.md). The separate quantitative local-average input has passed [local-noise-review.md](../msg/local-noise-review.md).",
        "reviewed": "**Status:** the main manuscript has passed nonauthor review in [effective-memory-review.md](../msg/effective-memory-review.md); the added Corollary EM4a awaits its focused addendum review. The separate quantitative local-average input has passed [local-noise-review.md](../msg/local-noise-review.md)."
      },
      {
        "current": "The nonauthor [effective-memory-review.md](../msg/effective-memory-review.md), including its focused Corollary EM4a addendum, passes the complete mathematical manuscript and closes the quantitative local-average dependency.",
        "reviewed": "The nonauthor [effective-memory-review.md](../msg/effective-memory-review.md) passes the core manuscript; its focused Corollary EM4a addendum remains pending at this freeze."
      }
    ],
    "review": "msg/effective-memory-review.md",
    "review_sha256": "3cac09c3565f7fa2bbb0cc5cc85d0161fa3b6c3fcf55f3378208a8ae53540279",
    "reviewed_math_bytes": 35149,
    "author": "effective_memory",
    "reviewer": "cluster_compensation"
  },
  {
    "path": "work/contact-hodge.md",
    "reviewed_math_sha256": "ade6e49af84d5b08cdc46f2fa6c9e066af5435cf19a6407d77735f01f2d0fa63",
    "published_sha256": "94c87e1940f0ed56394a23d4e03484b09b4b4c14c4440ce5cca775224a51ecff",
    "bytes": 15924,
    "reverse_replacements": [
      {
        "current": "Status: independently reviewed PASS; see [contact-hodge-review.md](../msg/contact-hodge-review.md).",
        "reviewed": "Status: complete author proof, pending root's independent review."
      }
    ],
    "review": "msg/contact-hodge-review.md",
    "review_sha256": "fdf18dd6b1c15e780cfb09b941fc515ee23096f437377cd8d2f30470f38a0fbd",
    "reviewed_math_bytes": 15890,
    "author": "lattice_ward",
    "reviewer": "root"
  }
]
```

For each record, start with the final UTF-8 file, replace each current string by its reviewed string, and compute SHA256. It must equal reviewed_math_sha256. The stable nonauthor review contains that mathematical hash and its explicit PASS disposition. Final Git blob identities are also recorded in the batch manifest.

Generic conditional-centering discussions and root parity/Hoeffding contributions are disclosed in the mathematical reviews. This identity audit makes no stronger claim of blind independence.
