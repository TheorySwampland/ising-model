# Proof v2 correction and freeze

Unit: Ising 3.3.4. Author: `/root/audit_root_star`. This record extends the unchanged `formation-source-and-failure.md`, whose initial SHA-256 is `10ec4892bb50a28fe141d1101d84789d77dd5c3bba9d24d705b75959bf5d5ebb`.

Root relayed that independent reviewer B had completed the MC1--17 mathematical check without a blocker and had identified a literal carriage return in the diagonal physical-mark formula. The author then inspected the raw bytes: the initial proof contained exactly one CR, at zero-based byte offset **7304**. Its context was the intended LaTeX command in `b_{\rm mark}`. This transport-escape defect had not been caught by the author's earlier LF/hash check.

Exactly two corrections were made:

1. Replace the single CR byte `0d` at the original offset by bytes `5c72`, restoring the literal backslash followed by `r` in the intended command.
2. Replace the opening's overly absolute contribution sentence by: “Root discussed the route and suggested disjoint finite separators and true-cost extensions; the author supplied the complete statements and proofs below. The conservative contribution scope is recorded in formation-source-and-failure.md.” This aligns the opening with the already recorded provenance.

No mathematical assertion, formula, constant, source or proof step was otherwise changed. The exact old/new attribution strings and ordered byte operations are retained in [the reversible delta](proof-v1-to-v2.json), SHA-256 `f469c1171b637ef361b1770cd856e8b2c4c34da95cad4f0196d5c3e0c1b9b40d`. Reverse application was verified to reconstruct every v1 byte, including its original CR. Thus the initial version is fully recoverable rather than silently rewritten.

| Version | Byte | LF | CR | SHA-256 |
|---|---:|---:|---:|---|
| Initial v1 | 16,655 | 178 | 1 | `5303927ee7037ee8fe73b6c7bb2f237ed8e62e6a0dda3bb182735625bbad74f8` |
| Corrected v2 | 16,686 | 178 | 0 | `a4c8fdc65fcaf38595a014febde98f0870d5ca68a75847a61e3f07d98bcecd14` |

After the two changes, the author displayed and read back the **entire v2 proof**, then rechecked its SHA-256. The observed final freeze clock was **2026-10-12 21:29:12 UTC**, or **2026-10-13 05:29:12 Asia/Shanghai**. The proof remains at `mandatory-color-budget-and-path-overcount.md`.

This is the actual author correction and format/provenance freeze, not the final author reception of B's complete written review. That review had not yet been received and read when this record was written. The original-critical average estimate and all mathematical scope limitations remain unchanged.

Only self-authored text bytes, JSON, counts and hashes were processed with a metadata-only `uv run python` operation; no mathematical program or received helper was run. The initial formation record, old source files and every other unit were left unchanged.
