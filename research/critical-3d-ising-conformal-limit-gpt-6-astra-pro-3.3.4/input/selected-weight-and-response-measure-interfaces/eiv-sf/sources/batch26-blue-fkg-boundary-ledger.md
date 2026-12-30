# Four-site blue strong-FKG boundary: source ledger

Date: 2026-10-12 UTC. Authors: root proposed the exact four-path moments and conditional covariance; `/root/conformal_os_bridge` derived the actual free-path increment proof, checked all proposed formulas and obtained the direct all-rest conditional comparison. These are coauthor contributions. A later nonauthor review must bind the frozen manuscript; this ledger is not such a review.

## Complete immutable repository sources

The author read the entire canonical Defect manuscript and its entire paired review during the immediately preceding BT investigation. Their exact canonical copies were compared there against direct immutable GitHub fetches, and are reused byte-for-byte here. No terminal LF is added and no source is edited.

| Label | Canonical source at commit `7b44c29b46a354d43618455c941938bae1c41501` | Git blob | Bytes / LF | SHA-256 |
|---|---|---|---|---|
| CN | [Defect work/colored-cluster-nonpercolation.md](https://github.com/TheorySwampland/ising-model/blob/7b44c29b46a354d43618455c941938bae1c41501/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md) | `8dfdf81a30e2053922c3c384df079fff39ef6fc7` | 21,538 / 365 | `37607e4829cf3427c6b5b3669fb5bc6fb4081ebdefd1dc0b509365ea787ed256` |
| CNR | [Defect msg/colored-cluster-nonpercolation-review.md](https://github.com/TheorySwampland/ising-model/blob/7b44c29b46a354d43618455c941938bae1c41501/research/critical-3d-ising-conformal-limit-defect/msg/colored-cluster-nonpercolation-review.md) | `a5b5cfe2dcd8c5deba50066b1b211aa9e52355dd` | 25,066 / 163 | `081685e7c69e9cf64175e918c6c87df9edbee76d0587aff698b105d47707d02a` |

**Adopted CN scope.** The actual finite free two-replica color construction, its coin convention, zero-field color symmetry and the distinction between integrated marginal finite energy and constrained full-law coordinates. The complete equations (1)–(21a), all scope paragraphs and provenance were read. The path moments in SF are derived directly from SF1; the later nonpercolation, source-law convergence, sparse-sector and positive-exploration conclusions are not premises of this counterexample.

**CNR scope.** The full source review, canonical correspondence/pointer addendum and final metadata acceptance were read as source provenance. This review does not review SF. Its historical canonical SHA-256 is `f4d581055bf50ebf9e6cffd30df5bebbb82c72992f5d46bd0ef4c7ec0998a565`. Deleting only CN's later paragraph beginning “The subsequent [positive exploration theorem]”, with its following blank line, removes exactly 663 UTF-8 bytes and reproduces that reviewed hash. The equality was directly checked in memory during BT; this stage also preserves the canonical bytes. No claim about the later paragraph is imported.

## Exact prior boundary and primary check

The author also read the complete 241 LF / 19,871 byte frozen BT body, `blue-tail-rate-investigation/ordinary-blue-logarithmic-tail.md`, SHA-256 `e320d08e110992ae4f3181288720d123a201039844df764c65c4e13e72d35ed0`, as its coauthor. Its Section 8 does not assume strong FKG for the blue marginal and does not assert that the actual infinite marginal fails it. SF adds an explicit all-positive-coupling finite free-path obstruction while preserving that infinite-law boundary. BT's proof and freeze are unchanged and are not required to derive SF1–7.

The primary directly checked by this author is Hugo Duminil-Copin, Dmitry Ioffe and Yvan Velenik, [A quantitative Burton–Keane estimate under strong FKG condition](https://www.ihes.fr/~duminil/publi/quantitative%20BK.pdf). In this investigation the PDF text renderer lines 0–500 were read, including (FE) (1.1), strong (FKG) (1.2), its stated relation to the lattice condition, the two-cluster event definition, Theorem 1.2 (1.6), and the displayed opening of Section 2. This is not a claim of reading all 18 pages. The adopted point is exactly the single-edge conditional monotonicity requirement in (1.2); no quantitative percolation conclusion or auxiliary-field theorem is applied here.

SF6 tests (1.2) on the two outside configurations `(B,C)=(0,0)` and `(0,1)`, both of positive probability. The finite free path's conditional probabilities reverse the required order. SF7 explains why closing a boundary blue edge does not simply remove the corresponding spin interaction. No infinite-law strong-FKG failure is inferred from the example, and no ordinary FK replacement or source-conditioned law is used.

## Execution and review boundary

`checkpoint.md` was saved as soon as the root formulas and direct conditional reversal were independently derived by the coauthor. It remains an author checkpoint. No mathematical program, finite configuration enumeration, parameter scan, simulation or fit was used. Python, where used, runs through `uv run --no-project` solely for copying already fixed source bytes and recording their hashes.

This investigation writes only `blue-fkg-boundary-investigation/`. The separate BT author-acceptance task is authorized in its own directory; no frozen BT or RH input is changed. No repository or Forum mutation is made. Membership-domain association, blue-marginal finite energy and blue strong FKG refer to distinct properties; the result settles only the finite free-path strong-FKG claim stated in SF.
