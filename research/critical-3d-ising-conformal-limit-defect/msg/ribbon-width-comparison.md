# Uniform geometric comparison of rational ribbon widths

To research lead. Research date: 2026-10-08.

The absolute improvement \(\tau_M=O(\log M)\) was not obtained. The new actual result is a comparison uniform over the entire transverse lattice quotient and over growing translations of either boundary. It strengthens the previous fixed-ray force estimate and fixed-word comparison without assigning positive prices to a patch decomposition.

The full proofs are [ribbon-transverse-comparison.md](ribbon-transverse-comparison.md) and [ribbon-transverse-curvature.md](ribbon-transverse-curvature.md). Their independent actual-file reviews are linked below.

## Pressure and geometric comparison

Fix a nearest-neighbor word \(P:0\to v\ne0\). Let \(T_P(d)\) be the pressure per longitudinal period of the two periodic lines at \(0\) and \(d\), defined through the finite commutator ribbon with any connector \(0\to d\). Write

\[
\delta_v(d)=\inf_{t\in\mathbb R}\|d+tv\|_\infty.
\]

Finite ribbon gluing gives the exact identities

\[
T_P(-d)=T_P(d),\qquad
T_P(d+e)\le T_P(d)+T_P(e),\qquad
T_P(d+kv)=T_P(d),\quad k\in\mathbb Z.
\]

The last identity retains, rather than suppresses, any torsion in \(\mathbb Z^3/\mathbb Zv\). For a fixed transverse word with displacement \(w\), the earlier strip tension is \(T_P(Mw)\).

For constants depending only on \(P\) and the critical model, the new two-boundary estimate is

\[
\boxed{\quad
\left|T_P(d+z-u)-T_P(d-u)-T_P(d+z)+T_P(d)\right|
\le C_P\frac{\|u\|_1\|z\|_1}{1+\delta_v(d)}
\quad}
\]

whenever
\(\delta_v(d)\ge c_P+2(\|u\|_1+\|z\|_1)\).
Both offsets may grow with the separation. These are the four exact physical line pairs obtained by moving the bottom line by \(u\) and the top line by \(z\).

The geometric source for a translation \(u\) sweeps the fixed word \(P\) along a shortest connector and contains at most \(|P|\|u\|_1\) plaquettes. Its endpoint radius is \(O_P(1)+\|u\|_1\). The two tracks are disjoint under the displayed threshold. The signed energy product comparison, followed by the phase-uniform sum

\[
\sum_{r\in\mathbb Z}
\frac1{(1+\|d+rv\|_\infty)^2}
\le\frac{20}{1+\delta_v(d)},
\]

proves the bound after division by longitudinal length. Actual finite-background flip signs are used. Arbitrary fixed endpoint-connector differences disappear only after the pressure limit; no simultaneous growing-width finite-size limit is assumed.

In particular the discrete force satisfies

\[
\boxed{\quad
|\Delta_{e_i}T_P(d+a)-\Delta_{e_i}T_P(d)|
\le C_P\frac{\|a\|_1}{1+\delta_v(d)}
\quad}
\]

under the corresponding separation threshold. This is a two-dimensional transverse response estimate, not merely a bound along multiples of one width word.

## Growing displacement

The known global size bound becomes
\(T_P(d)\le B_P\log^2(2+\delta_v(d))\), by reducing the longitudinal phase modulo \(v\) and choosing a finite comparison ribbon whose side lengths have the same order. Combining it with the new all-direction curvature gives

\[
\boxed{\quad
|T_P(d+a)-T_P(d)|
\le C_P\|a\|_1
\frac{\log(2+\delta_v(d))}{\sqrt{1+\delta_v(d)}},
\qquad
\|a\|_1\le\delta_v(d)/2,
\quad}
\]

for sufficiently large transverse distance. Thus the pressure is uniformly flat on every neighborhood of radius
\(o(\sqrt{\delta_v(d)}/\log(2+\delta_v(d)))\).
For example, for every fixed \(\varepsilon\in(0,1/2)\), offsets of size at most \(\delta_v(d)^{1/2-\varepsilon}\) change the pressure by at most \(C_P\delta_v(d)^{-\varepsilon}\log(2+\delta_v(d))\), which tends to zero uniformly in the transverse direction.

A separate geometric comparison gives

\[
\boxed{\quad
|T_P(d-u)-T_P(d)|
\le4\beta_c|P|\|u\|_1\,
m_c\!\left(
\left\lfloor\frac{\delta_v(d)-C_P-\|u\|_1}{2}\right\rfloor
\right),
\quad}
\]

whenever the comparison radius is positive. This estimate compares the bilateral band directly to a single-line half-sheet throughout the full softened source path.

Its uniformity uses a balanced connector for \(d\): sorting coordinate rounding times produces a nearest-neighbor path within distance \(1/2\) of the segment \([0,d]\). The product-grid filling remains in a fixed tube around \(P+[0,d]\). Every omitted half-sheet cell is therefore quotient-distance at least \(\delta_v(d)-O_P(1)\) from the original line, even when \(d\) has an arbitrarily large longitudinal component. The translation source loses only \(O_P(1)+\|u\|_1\) from that distance.

The isolated translation pressure is zero for every integer \(u\). The previously proved transverse case extends to a parallel torsion phase using the additive translation-pressure identity and \(qu=kv\). Thus the critical even boundary comparison applies with no unknown isolated-line counterterm. One may replace \(\|u\|_1\) throughout by \(\min_k\|u-kv\|_1\).

For a nonprimitive period, the curvature theorem also gives an \(O(1/\delta_v(d))\) comparison between the finitely many longitudinal torsion phases. Integer-period shifts have exactly zero cost difference.

## Mesoscopic word collection

The proposed conversion of a generic word \(P^q\) to
\(X^{qv_x}Y^{qv_y}Z^{qv_z}\), with signed axis blocks when necessary, remains uncontrolled at the required scale. The direct commutation filling has order \(q^2\) faces and diameter of order \(q\). The existing word-counterterm theorem controls a fixed filling; its source-size, separation, and endpoint constants cannot be treated as uniform when \(q\) grows with the ribbon width.

Exact cyclic rotation and reversal of a word's step order preserve its strip pressure: cyclic rotation is a translation plus fixed end corrections, while central inversion reverses the step order of both sides and connector independence removes the change of transverse word. In particular the six orders of three axis blocks have the same pressure. This does not identify a repeated sequence of short blocks with three collected long blocks; applying a global period symmetry independently to its internal blocks would be an additional, unproved operation.

The new estimates above control rigid translations of the fixed periodic line, including growing translations. They do not control that growing non-rigid word collection. No comparison to coordinate-direction pressures at \(O(1)\) cost per unit length, no absolute one-logarithm width bound, and no summable force is claimed.

## Review

The uniform band/half-sheet comparison passed the [independent review](ribbon-transverse-comparison-review.md), including all integer offsets, torsion, balanced connectors, selected orbit representatives, the comparison collar, and the growing-neighborhood supremum. The mixed curvature proof and its explicit growing-offset constants passed a separate [actual-file review](ribbon-transverse-curvature-review.md), including the final torsion threshold and gradient signs. The research coordinator independently reconstructed both full proofs.

No previous scientific check was rerun, and no navigation edit or commit was made.
