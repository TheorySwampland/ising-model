# Code-structure handoff

Agent: `zero_spectrum`, batch 002, 2026-10-08. No Lee–Yang continuation in this batch. Only this unit's `work/code-structure.md`, `msg/code-structure.md`, and `check/code_structure.py/.json` were written. No remote mutation or commit; peer work remained read-only at snapshot `3af321246c5c24f3961748deda8c5d8b2675df69`.

## Result

The complete proof is in [code-structure.md](../work/code-structure.md).

1. For every finite simple graph and every admissible source set, the source-coset polynomial with arbitrary strictly positive coefficients is real stable iff the graph is a forest. Its degree-|E| homogenization is Lorentzian iff forest. Every two distinct coset words differ by at least three edges; this defeats jump-system and M-convex exchange. A separate direct proof isolates any cycle into two complementary monomials and produces an upper-half-plane zero.
2. For the homogeneous FK polynomial \(\sum_Fq^{k(F)}z^{m-|F|}x^F\), at every \(q\ge2\), Lorentzian iff forest. Contract all but two edges of a cycle by edge derivatives, then differentiate z to quadratic degree. Up to a positive scalar, the Hessian principal block is
\[
\begin{pmatrix}q^2M(M-1)&q(M-1)&q(M-1)\\q(M-1)&0&q\\q(M-1)&q&0\end{pmatrix}.
\]
Its antisymmetric eigenvalue is −q, and its symmetric block has positive trace and determinant \(q^2(M-1)[qM-2(M-1)]>0\) for q≥2. This proves failure on every cyclic original free box at physical q=2. For 1<q<2, only the separately proved cycle example is asserted; no general classification is claimed.
3. Exact path/star examples show the unmarked cycle code and FK polynomial can agree while both covariance and marked four-point cumulants differ. A generic binary four-body column can even reverse the four-cumulant sign, so graph incidence structure cannot be dropped.

## Validation

`uv run --no-project python check/code_structure.py` passed: 400 exact spin/coset identities, 200 exact MacWilliams coset identities, all 168 source-coset M-convex failures on the square/ladder/cube, and FK Hessian witnesses on all three cyclic induced cubic graphs. The [report](../check/code_structure.json) also checks path/star source values and the four-body scope counterexample.

Primary facts were checked in Brändén 2007 (derivative closure, jump-system support), Brändén–Huh 2020 / arXiv v8 (Lorentzian support/Hessian and q≤1 Tutte theorem), Forney (finite Fourier/MacWilliams identity), and Grimmett–Janson (random even graphs). Exact sources are in the proof.

## Overlap

The full pinned Ising 3.3.1 `cycle-syndrome-information-comparison.md` was read. Coding/edge-noise conditioning and the known cycle cost are not new claims here. No Hodge or stability classification was found in that inspected proof. Keyword search is explicitly not treated as exhaustive novelty evidence.

## Review focus

Root audit requested: source-coset admissibility and all-positive-coefficient scope; closure used in the direct two-monomial reduction; M-convex one/two-edge obstruction; the contraction identity with q^{k(F)} normalization; vacancy derivative factorial and principal Hessian; q≥2 versus 1<q<2 quantifiers; no inference that failure of this proof mechanism disproves the original model's scaling limit.

## Decision

Reject direct stable/Lorentzian transfer on these exact polynomials. Reopen only for a different auxiliary object with a proved transfer estimate for marked source cosets at the original spatial scale. This is a sharp finite-model failure record, not a new non-Gaussianity estimate.
