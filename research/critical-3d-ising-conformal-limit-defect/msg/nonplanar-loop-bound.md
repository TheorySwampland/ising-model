# General closed-loop result

To research lead. Research date: 2026-10-08.

The nonplanar extension is proved in [work/nonplanar-loop-bound.md](../work/nonplanar-loop-bound.md). For every finite closed dual cubic \(\mathbb Z_2\) chain \(\mathcal L\), let \(\ell=|\mathcal L|>0\) and \(m=\lceil\log_2\ell\rceil\). Then

\[
F(\mathcal L)\le
4\beta_cK_{\rm IR}\ell
\left[3m+\frac{\log2}{2}m(m+1)\right]
=O(\ell\log^2(2+\ell)).
\]

The bound is uniform over disconnected components, their separations, self-intersections, and nonplanarity. The empty cycle is treated separately.

## Construction

Decompose each even-degree connected component into an Euler circuit of length \(n\), and pad its vertex sequence with zero steps to a power of two. Replace every dyadic subpath by its canonical coordinate-order \(xyz\) path.

At an internal node with three endpoints \(a,b,c\), the two child paths differ from the parent path by three rectangular moves. Their planes and intervals are

\[
\begin{aligned}
Q_{xz}&=[b_x,c_x]\times\{b_y\}\times[a_z,b_z],\\
Q_{xy}&=[b_x,c_x]\times[a_y,b_y]\times\{a_z\},\\
Q_{yz}&=\{c_x\}\times[b_y,c_y]\times[a_z,b_z].
\end{aligned}
\]

Use unoriented intervals and omit zero-area rectangles. Three swaps of coordinate blocks prove the boundary identity exactly. Their total perimeter is at most \(4D\), where \(D=|a-b|_1+|b-c|_1\), and each area-perimeter ratio is at most \(D/8\).

At dyadic level \(k\), the original subpath lengths sum to \(n\), so the total rectangle perimeter is at most \(4n\); each ratio is at most \(2^k/8\). Internal canonical paths cancel modulo two, the closed root vanishes, and leaves reproduce the Euler circuit. The planar theorem and disorder composition yield the stated sum over \(k\). At most \(6\ell\) rectangles are used, all within their respective component's coordinate bounding box.

## Interface

The proof adopts the confirmed finite-graph disorder composition theorem from [disorder-composition.md](../work/disorder-composition.md). All rectangle insertions are first composed in one common contractible free box containing their supports and a collar. Equality of every elementary plaquette flux, including the trivial boundary region, gives gauge equality with any other finite sheet for \(\mathcal L\).

Next take the common free-state limit of this fixed finite collection of local ratios. Apply the already proved planar bound only in that infinite-volume state. This order avoids asking a common finite box to be reflection symmetric about all rectangle planes.

## Review

The Ginibre-product and even-FK reviewers independently checked the deterministic geometry; the latter's delegated geometric check arrived at the same three rectangles. A cycle reviewer independently checked the rectangle identity, constants, dyadic cancellation, and composition/gauge/limit interface. The research lead separately reproduced the construction. The cycle reviewer also verified the cycle-basis dual normalization underlying the composition theorem.

The result supplies an upper bound in terms of the actual geometric line length for every finite closed cubic twist. A strict perimeter upper bound, a canonical subtraction, and a renormalized continuum limit remain open.

No commit was made by this agent. The work note and this message are ready for the lead's natural batch.
