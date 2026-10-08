# Independent byte review of the MR formatting repair

Ising 3.3.4, batch 20. Reviewer: `/root/audit_scale`. Date: 2026-10-08 UTC.

**PASS: the current MR v2 differs from the archived, mathematically reviewed v1 only by the two specified control-character replacements. The mathematical statements and the conclusions of the existing MR/MS/RL review are unchanged.** This is a version and formatting review, not a new mathematical derivation or a replay of any checker.

## 1. Byte identities independently recomputed

| Object | Bytes | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| Archived exact v1, `input/archive/marked-sign-recovery-batch20-v1.md` | 18,756 | `9d933c7f87427294a57e33a99c23e508ea3fc190` | `4e097ee5fb1ae23b2e7c8817a7fad12ce684f15b58d8eb1a6f005cc2483bd130` |
| Current v2, `work/marked-sign-recovery-batch20.md` | 18,758 | `88b54786dd929e1c3dc48167138e83e4975593ab` | `6b30388557bce77aaa1b0756fe4fea56fd75947d3f52ec098a7452191d742e0a` |
| Machine change record, `input/marked-sign-recovery-batch20-format.json` | — | — | `9f0022891018885bd3b45f27cdf2cfe82f050026c5a59a876fe98ecbf0b0a6de` |

Both manuscripts were read as raw bytes, without universal-newline translation. Git blob identities were recomputed from the standard `blob <byte length>\0` header followed by the exact bytes. The reviewer also read the complete machine change record and checked its lengths, offsets, paths and recorded hashes against the actual files.

The old file has exactly two carriage-return bytes `0x0d`, at zero-based byte offsets **9238** and **9697**. They occur in the odd-cardinality restrictions in MR18 and MR20. Each old control byte is replaced by the two literal ASCII bytes `0x5c 0x72`, backslash followed by `r`; together with the following `m`, these restore the intended LaTeX command `\rm`.

The complete binary comparison was

```python
assert old.count(b"\r") == 2
assert new.count(b"\r") == 0
assert old.replace(b"\r", b"\\r") == new
```

All assertions passed. Thus “two replacements” means two one-byte control-character occurrences replaced by two-byte literal sequences, increasing the file length by two bytes. There are no other byte edits, no mathematical coefficient or quantifier changes, and no general newline normalization.

## 2. Preservation of the existing review binding

The complete mathematical review was issued for MR v1, together with the frozen MS and RL manuscripts. MR v1's exact bytes now remain available in the archive above. Its old SHA-256 and Git blob have not changed, so the v1 identities already written in MS, RL and the old review remain verifiable.

The reviewer recomputed the following unchanged SHA-256 values:

| Unchanged file | SHA-256 |
| --- | --- |
| `work/review-replica-recovery-batch20.md` | `d98ed1b4a56a58341e847ec7a3ace46afda9c45cfbf743c6468be9ce798fc68c` |
| `work/marked-sign-mmse-batch20.md` | `7616e0a3ecd7f7edf981a7f8adcfc18e623b5587968d0ac6eada533394a106ae` |
| `work/replica-recovery-ceiling-batch20.md` | `0625e6c32f59ca52aa6b5ec42868341e7b19ffa098402f1cff2f46e86dfdae65` |

Those documents were not rewritten to replace their historical v1 hashes. The current MR path now resolves to v2; this separate review and the machine change record provide the explicit binding from the archived, previously reviewed v1 to the formatting-corrected v2. The two odd-set restrictions have the same intended mathematical meaning, and the prior nonauthor PASS for MR1–25 applies unchanged to v2 through this exhaustive byte comparison.

No mathematical program was rerun for this repair. No peer unit, author theorem, existing review text or historical result was modified by this reviewer.
