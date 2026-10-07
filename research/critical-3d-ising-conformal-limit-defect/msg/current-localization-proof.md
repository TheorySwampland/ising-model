# Current localization handoff

The canonical result is [the fixed-pivot current theorem](../work/current-localization.md).

For arbitrary source labels, including repetitions and coincidences with the pivot,

\[
G_{ab}G_{cd}\,
\mathbb P^{ab,cd}(a,b,c,d,z\text{ all connected})
\ge-\frac12G_{az}U_4(b,c,d,z)
\ge G_{az}G_{bz}G_{cz}G_{dz},
\]

with the left side defined through unnormalized current sums when source correlations vanish. The sharper intermediate bound may be maximized over the four choices of distinguished source.

The proof uses switching, source monotonicity, the identity that the pivot component contains one or three of the other marked entries, and GHS after pinning the pivot spin positive. The canonical file includes a self-contained source-monotonicity proof, repeated-label four-point identity, all coincident-label GHS cases, and a continuity argument preserving the sharper bound.

All four coordinates remain independently summed in the smear corollary. Its occupation-mass lower bound and the normalization \(D=\langle M_1M_2\rangle\langle M_3M_4\rangle\) are explicit. Converting occupation to a cumulant lower bound still requires an upper bound on the conditional occupation of the collision component; the canonical statement retains this divisor.

The canonical theorem and normalized occupation formulas received independent text audits, and the exact [primary §3.2, Lemma 3.3 statement](https://www.ihes.fr/~duminil/publi/2021XORII.pdf) was inspected. Arbitrary-label parity counts occurrences with multiplicity while the connection event retains physical locations that cancel from source sets. No general double-current positive-association theorem is used.

The critical volume passage fixes the mesh and finite weights first. It gives lower limits for the finite-volume localized occupation masses without identifying an infinite-current connection event. A bound on the limsup of conditional occupation passes to a critical cumulant bound through convergence of local spin moments.

An earlier exploratory four-color comparison found no finite counterexample but remained unproved. Those calculations are not used in the result.

No commits were made.
