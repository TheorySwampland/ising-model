# Review of uniform transverse comparison

Research date: 2026-10-08. Independent reviewer: `graphical_estimate/ginibre_product`. The complete actual file [ribbon-transverse-comparison.md](ribbon-transverse-comparison.md), equations (1)–(25), was read and checked. The review found no mathematical correction. It covers the new geometry and pressure interfaces; the previously reviewed signed comparison and canonical uniqueness theorems were not rerun. No navigation changes or commits were made.

## Verdict

The uniform bound passes:

\[
|T_P(d-u)-T_P(d)|
\le4\beta_c L_P|u|_1\,m_c\!\left(
\left\lfloor\frac{\delta_v(d)-C_0-|u|_1}{2}\right\rfloor
\right),
\]

whenever the displayed radius is at least one. The same statement holds with \(|u|_1\) replaced by \(\ell_v(u)=\min_k|u-kv|_1\). Its constant is independent of the length, direction, and longitudinal component of \(d\).

The growing-neighborhood corollary is also valid. It concerns already defined infinite-longitudinal pressures. It does not exchange a growing offset with a finite-length remainder.

## Exact ribbon algebra

For every displacement \(d\), a finite filling of the one-period commutator supplies a repeated finite sheet. This proves existence of \(T_P(d)\), including parallel displacements. Connector changes contribute two translates of a fixed finite closed chain at the longitudinal ends; their free-energy difference is at most \(4\beta_c|E|\), independent of the longitudinal length.

Expanding both sides of equation (3) verifies its exact mod-two identity: the intermediate long side \(P^N+d\) appears twice and cancels. Disorder composition then proves subadditivity in \(d\). Translating the negative-displacement ribbon and reversing its connector proves evenness. The empty connector gives \(T_P(0)=0\).

For an integer-period displacement \(kv\), use the actual periodic path as the connector. The four intervals of translated copies of \(P\) cancel as chains, including when \(k<0\). Thus \(T_P(kv)=0\), and subadditivity in both directions gives \(T_P(d+kv)=T_P(d)\). This proves the quotient statement and its triangle inequality without replacing \(\mathbb Z^3/\mathbb Zv\) by the quotient by the primitive direction.

In particular, a torsion class may have positive \(T_P\). The later vanishing statement concerns the additive isolated-line pressure, which is a different object.

## Translation pressure and torsion

For two translations \(u,z\), the chain

\[
A_u\oplus(A_z+u)
\]

is a legitimate cell for their combined displacement, with the concatenated endpoint connector. The exact finite partition ratio factors through the state after the first finite change. The second ratio uses the **actual couplings of that intermediate state**, including on overlap.

At a translated period whose distances from both longitudinal ends diverge, the intermediate state converges locally to the fully translated isolated-line field. The source-pressure integral established in the preceding ribbon review therefore identifies the second limiting pressure with the pressure of translating that line by \(z\). Translation invariance and gauge covariance identify it with \(p_P(z)\). Normal-form endpoint corrections are finite at fixed \(u,z\) and disappear per period. This proves the additive law in equation (14); it does not multiply or differentiate infinite partition functions.

The full line after the first translation need only be gauge-equivalent to a literal translate of the original half-sheet. That is sufficient because the source signs transform together with their spin products. No periodicity of the chosen vertex gauge is needed for this identification of finite ratios.

Integer-period translations have zero pressure by the exact chain cancellation. If \(u\parallel v\), integer lattice arithmetic gives \(qu=kv\) for some \(q\ge1\), so real-valued additivity yields \(p_P(u)=0\). Together with the previously proved transverse translation result, this establishes equation (15) for every integer \(u\), including torsion phases of a nonprimitive period.

## Controlled packet geometry

The product-grid sweep in equation (7) is valid for signed steps, parallel steps, backtracking in \(P\), and repeated faces. Perpendicular step pairs contribute a unit plaquette; parallel pairs have zero commutation boundary as mod-two chains. Summing the grid boundaries telescopes to the stated commutator. There are at most \(L_P|u|_1\) contributing pairs before cancellation.

Every vertex of a contributing face is a sum of a vertex of \(P\) and a vertex of the chosen connector. The elementary radius estimate for \(A_u\), with a fixed allowance for crossed primal endpoints, follows. In each odd translation orbit, choose its normal-form representative from an actual face of \(A_u\). Then \(D_u\subset A_u\), so normalization preserves both the cardinality bound and the source radius. The auxiliary chain \(E_u\) need not satisfy a uniform size bound; the pressure limit is taken first at each fixed \(u\), exactly as stated.

The balanced connector for \(d\) supplies the stronger uniform geometry. At a rounding event \(t=(k-1/2)/|d_i|\), the coordinate being updated is at distance exactly \(1/2\) from its old and new integer values. Every other coordinate is already a nearest integer to the corresponding coordinate of \(td\), except possibly another tied coordinate, whose two admissible values also have error \(1/2\). Thus arbitrary tie-breaking preserves the half-unit bound at every intermediate vertex. Negative coordinate directions obey the same calculation. Each edge stays in the tube because it joins points in the convex set

\[
[0,d]+[-1/2,1/2]^3.
\]

Consequently each swept plaquette, being the sum of an edge of \(P\) and an edge of this connector, lies within a fixed \(P\)-dependent distance of \([0,d]\). The same holds for its crossed primal endpoints after increasing that fixed constant. This establishes the uniform support assertion for \(B_d\); a canonical coordinate-order connector would not provide it.

## Uniform separation and pressure identification

The quotient distance

\[
\delta_v(x)=\inf_{t\in\mathbb R}\|x+tv\|_\infty
\]

is a homogeneous seminorm and is 1-Lipschitz for the sup norm. An omitted half-sheet cell has points within \(C_P\) of \(iv+(j+t)d\), with \(j\ge1\) and \(0\le t\le1\). Its quotient distance is therefore at least \(\delta_v(d)-C_P\). This estimate does not involve \(|d|\), and remains valid for a displacement with an arbitrarily large longitudinal component. Local finiteness follows from linear independence of \(v,d\) whenever \(\delta_v(d)>0\).

The source endpoints have quotient distance at most \(R_P+|u|_1+2\). The Lipschitz property of \(\delta_v\) therefore puts every potentially differing coupling endpoint at least

\[
\delta_v(d)-C_P-R_P-|u|_1-2
\]

from every source endpoint. Choosing \(C_0\) to include these fixed constants and an incident-edge margin makes equation (20) safe for the common-interior comparison, including its nearest-neighbor collar. Cancellations in the sheet cannot create additional disagreement edges.

The finite connector identity behind equation (19) also checks directly. Adding \((A_u)_N\) cancels the long side at zero and replaces it by the long side at \(u\). After translation by \(-u\), the two long sides are at zero and \(d-u\). The new endpoint path can run from zero to \(-u\), then follow the shifted old connector to \(d-u\); it is fixed at each \(d,u\) and is removed by connector independence. The interior pressure identity, with actual finite-baseline flip signs, consequently gives

\[
p_{d,u}=T_P(d)-T_P(d-u).
\]

For each fixed \(d,u\), the longitudinal limit precedes all subsequent estimates. This is the appropriate order even if these displacements are later selected from a growing family.

## Boundary modulus and the growing supremum

The two base fields have identical signs on all source bonds. Periodicity propagates this agreement to the complete repeated source, so multiplying the source couplings by \(1-2t\) in both models preserves local agreement and critical domination for every \(t\in[0,1]\).

The pressure integral contains \(d_u\) terms, each with coefficient magnitude \(2\beta_c\). The even boundary comparison bounds the difference of each bond expectation by \(2m_c(r_{d,u})\). Integration therefore gives exactly

\[
|p_{d,u}-p_P(u)|\le4\beta_c d_u m_c(r_{d,u}).
\]

Using \(p_P(u)=0\) and \(d_u\le L_P|u|_1\) proves equation (22). The chosen half-sheet depends on \(d\), but its isolated translation pressure is zero in every gauge; the boundary modulus is uniform over all the signed critically dominated specifications in question. Hence this choice introduces no direction-dependent constant.

The minimum defining \(\ell_v(u)\) is attained, because \(|u-kv|_1\to\infty\) as \(|k|\to\infty\). Exact periodicity of \(T_P\) permits replacing \(u\) by that representative in both the left side and the radius bound, which proves equation (23) while retaining torsion phases.

If \(\delta_v(d)\ge R\) and \(|u|_1\le q(R)=o(R)\), equation (20) gives \(r_{d,u}\ge\lfloor R/8\rfloor\) for all sufficiently large \(R\), uniformly in both variables. This proves the supremum in equation (24). For the stated choice

\[
q(R)=\left\lfloor\min\{\sqrt R,m_c(\lfloor R/8\rfloor)^{-1/2}\}\right\rfloor,
\]

both quantities inside the minimum diverge, \(q(R)=o(R)\), and
\(q(R)m_c(\lfloor R/8\rfloor)\le\sqrt{m_c(\lfloor R/8\rfloor)}\to0\). The zero-modulus convention is harmless. The same conclusion with \(\ell_v(u)\) follows from the exact quotient identity.

The written scope is correct: the result is uniform local flatness of the transverse cost on a growing quotient neighborhood. It supplies no bound for changing the longitudinal direction, no fixed-positive-fraction offset estimate, no finite-length uniformity with growing endpoint corrections, and no absolute \(O(\log M)\) strip-tension claim.
