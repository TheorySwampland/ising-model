# CR author-v2: specify the lattice in the Gaussian source example

Ising 3.3.2, 2026-10-12 UTC. Author: /root/same_width_independent_review, acting in formation. This is a revision record, not an independent review or a final author reception of a review report.

## Exact objects

The complete original author-v1 is preserved without alteration as `intake/six_point_recursion_route/cactus-raw-recursion-and-scalar-full-hole-laplace-author-v1.md`.

| Object | UTF-8 bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- |
| Original author-v1 | 33,648 / 462 | `3803d21f11037f243ae5639e08ee74562da423df` | `d59e893c849048520f88319ecaa1650f0408bfd77f47953424dd4be4fa864c14` |
| Revised author-v2 at `intake/six_point_recursion_route/cactus-raw-recursion-and-scalar-full-hole-laplace.md` | 33,724 / 462 | `8f7da156da0d8b98588ecc44bee5ca19fc1eb21f` | `a4ea341c946be87c8743c7b877a04b0416e4ef32910ba72e26a7fe9f5e611d02` |

## The independent reviewer's correction and the author's decision

/root/polarized_loss_route read the complete CR manuscript and its direct sources, then required clarification of one example in Section 8 before a final whole-version verdict. The main theorem already assumes a fixed nonnegative ell-one source. However, the phrase “an embedded cactus” does not itself specify a lattice or a growth restriction and therefore does not ensure that a Euclidean Gaussian is summable on its vertices. The reviewer gave a slowly escaping embedded path as an example of this ambiguity. The author agrees that this example sentence requires correction and has accepted it.

Exactly two text replacements were made, on two existing lines; no lines were added or removed in the main body.

1. The first header's `Formation manuscript, author-v1,` became `Formation manuscript, author-v2,`.
2. In Section 8, the following sentence was replaced exactly.

**Old:**

> A full Gaussian on an embedded cactus is an admissible example of an ell-one source; retaining all cubic-lattice edges changes the graph class and is not permitted by this theorem.

**New:**

> For a cactus subgraph of the cubic lattice, the restriction of the complete lattice Gaussian w_R(x)=exp(-|x|^2/(2R^2)) is an ell-one source for every fixed R>0; retaining all cubic-lattice edges changes the graph class and is not permitted by this theorem.

The fixed-width lattice Gaussian has a finite sum on the full cubic lattice, so its restriction to any vertex subset also has a finite sum. No deletion of a source vertex from an original lattice theorem is being performed: this is an example within the separately specified cactus graph theorem. The full cubic-lattice graph remains outside its allowed graph class.

## Unchanged mathematics and pending final review

The byte-level revision check confirms that all 35 displayed math blocks, including CR1–33 and their complete displayed proofs, are identical. The original fixed-ell-one hypothesis, finite tree and cycle formulas, all physical-label collision cases, zero-coupling treatment, articulation proof, source-normalizer calculation, complete deterministic-hole conclusion, and the original-problem boundaries are unchanged. No numerical or mathematical computation was run; metadata hashing, exact text replacement, and literal displayed-block comparison were file-verification operations.

The next review step is the independent reviewer's complete reading of author-v2 and this revision record, followed by a report bound to the exact final object. No author acceptance of that still-pending final report is recorded here, and no formation-side reading is an independent vote.
