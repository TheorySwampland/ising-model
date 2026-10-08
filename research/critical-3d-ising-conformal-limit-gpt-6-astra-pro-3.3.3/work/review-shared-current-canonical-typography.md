# Independent binding review of the SC and VS canonical typography

Ising 3.3.3. SC continuation. Reviewed 2026-10-08 UTC by the separate
`transport_review` agent, which authored the two existing independent
mathematical reviews but did not make the canonical manuscript edits.

**Verdict: PASS for the exact typography mapping and preservation of
the prior review subjects.** Complete raw-byte comparisons establish
that the canonical SC and VS manuscripts differ from their original
frozen objects only by the four specified malformed TeX token repairs:
one in SC and three in VS. There is no change to a mathematical
assumption, formula, domain, claim, proof argument, or prose statement.

## 1. Objects and comparison method

The original frozen files remain under
`/workspace/scratch/028fc82c1e64/averaged-transport-application/`.
The canonical files are the same basenames under `work/` in
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3`.
The archive is that unit's
`input/shared-current-avoidance-frozen-manuscripts.json`.

I read each manuscript as bytes, without universal-newline conversion.
For each file I independently verified the full-file equality
`canonical == original.replace(old_token, new_token)`, with exactly
the following byte strings:

```text
old: 7b 0d 6d 20 6f 6e 7d
new: 7b 5c 72 6d 20 6f 6e 7d
```

Thus one CR byte in each affected token becomes the two literal bytes
backslash and r, restoring its intended TeX roman-font command. I also
verified that these are all CR bytes in the originals and that neither
canonical file contains a CR byte. The number of LF bytes is unchanged.

I parsed the complete archive, UTF-8 encoded each `exact_frozen_text`
string, and compared the resulting bytes with the respective original
file. Both comparisons were exact. Every archived old/new identity
field, occurrence count, token mapping, and original CR offset matched
independently computed values. JSON escaping preserves the original CR
bytes on decoding; the archive's own text contains no raw CR byte.

## 2. Exact original and canonical identities

LF and CR below count byte values 0a and 0d, respectively. Git blob
identities are SHA1 of the Git blob header followed by the exact bytes.

| Manuscript object | Bytes | LF | CR | SHA256 | Git blob |
| --- | ---: | ---: | ---: | --- | --- |
| SC original frozen | 21613 | 362 | 1 | `8b85a05b6cff24a4d761ff90407b378e1bcc5ad4ce1d3c40348785e6073fa5cd` | `bed1340885b5354cbc9d352d0eafa12940c9d95c` |
| SC canonical | 21614 | 362 | 0 | `0dce98dc5bc7e6174e3ba8b22f69d5aba3c743c474be4af007871c2b437b1e2f` | `f5c8ac9e0049df5933a22a5f29b71f324e213ddf` |
| VS original frozen | 13555 | 354 | 3 | `4de5bda7931aa4f943e8812e5f7aaaad5ede873d1ea26444127e3cc7673d3ce8` | `c50b35e41943bee8d4f2a2dc6175dc308b01bc3b` |
| VS canonical | 13558 | 354 | 0 | `5856bacec96a8a7cc83edba74e916d7d0bfdddb04149be2cfa12e5ce935d6a3b` | `a3368dfc29e154cab9a97eab16147ad9389d53ed` |

SC denotes `shared-current-avoidance-affinity.md`; VS denotes
`vacuum-domain-switch-and-avoidance-cost.md`.

| Location | Original CR offset, zero based | LF-based line, one based | Mathematical context |
| --- | ---: | ---: | --- |
| SC | 2268 | 32 | Domain qualifier in the definition of the vacuum partition on G[U] |
| VS | 2071 | 56 | Domain qualifier in the vacuum partition definition VS3 |
| VS | 4089 | 121 | Full-G vacuum-current summation qualifier in VS7 |
| VS | 4143 | 122 | U-domain vacuum-current summation qualifier in VS7 |

The token start is one byte before each listed CR. In particular,
these are formatting commands for the word "on" in already specified
summation domains. The full-byte equality above excludes other edits.

The exact-original archive has **38786 bytes, 59 LF, and 0 CR**:

```text
SHA256:   9fc0e18293bb101f2d6f47e4a49c1f77e93f556a75e3140a92aaaabaed0f33d8
Git blob: ec762544240699d879265fbe11b5106613ccfd92
```

## 3. Binding of the existing independent reviews

The existing reviews remain unchanged and continue to name the original
frozen proof identities, not the canonical identities. I compared each
unit copy against this reviewer's retained scratch copy and its previously
reported hash; both were byte-identical. Their identities are:

| Existing review | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `review-shared-current-avoidance-affinity.md` | 19560 | 467 | `ef7f2f138b29c85fbd991a0c1df0997f1a054106df060e8175f6f22000ba6a17` | `3e47abd566fdffff24cbd87c568066b484203372` |
| `review-vacuum-domain-switch-and-avoidance-cost.md` | 16790 | 330 | `e3e32ceb2b4aca03b07d032b7eced71fc92501295505871cc6aa76a75697c3a5` | `167820ab13ccff5e3cf2ed26c55d9ed3ea69b4c9` |

Neither review contains a raw CR byte. The newly archived original
texts preserve their exact mathematical review subjects. This note
adds an explicit binding from those subjects to the separately identified
canonical typography; it does not silently retarget either prior review.

I also compared both unit checker files and both unit JSON reports
against their original frozen scratch files and the pins in the prior
reviews. All four were byte-identical. This typography check therefore
does not change the input code or output reports of the previously
documented independent executions. No new checker execution is claimed
or needed for these four text-only substitutions.

## 4. Scope and record

The byte comparison was executed independently at
`2026-10-08T19:46:23.183357+00:00`. Its complete machine-readable
record is `canonical-typography-byte-comparison.json` in the reviewer's
scratch directory. This note records a typography and provenance audit;
the complete mathematical audits and actual checker replays remain in
the two earlier reviews.

Their finite-result conclusions and explicit limitations are unchanged.
In particular, the uniform averaged cost comparison and the original
three-dimensional critical Ising non-Gaussian conformal scaling-limit
problem remain unresolved. No existing proof or review was modified by
this reviewer during this binding audit.
