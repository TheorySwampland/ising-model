# Two-hub switching review

Date: 2026-10-08. Reviewer: `partition_audit`. Reviewed [two-hub switching and cumulant response](two-hub-switching.md).

## Scope

The independent audit covered the finite-graph source-switching partition identity for six distinct terminals, its coefficients, and the exact fourth-cumulant response algebra. This records the completed analytic audit; it adds no numerical scan or further proof branch. No positive-association or FKG assumption for double currents was used.

## Finding

Write \(C=\{a,b,c,d\}\), \(g=G_{zw}\), and \(\mu_C=G_C\mathbb P^{C,\varnothing}\). Under this common total-current measure, the difference

\[
\sum_{ij\mid k\ell}G_{ijzw}G_{k\ell zw}-gG_{Czw}
\]

has coefficient \(2\) on the all-six-connected event, coefficient \(2\) on \(abcd\mid zw\), and coefficient \(2\) on each of the six partitions placing the hubs in distinct source-pair components. The first two coefficients are \(3-1\); the last is \(2-0\). Every other admissible terminal partition has coefficient zero. This verifies equation (3), including its factor \(2\) and both nonnegative remainder masses \(D_{zw},H_{zw}\).

For \(Q=-U_4\) and \(F_{ij}=G_{ijzw}-gG_{ij}\), direct moment–cumulant expansion verifies

\[
\partial_{J_{zw}}Q_C
=\sum_{i\in C}\bigl[G_{iz}Q_{C\setminus i,w}+G_{iw}Q_{C\setminus i,z}\bigr]-U_6(C,z,w)
\]

and therefore

\[
2(T_{zw}+D_{zw}+H_{zw})
=\sum_{ij\mid k\ell}F_{ij}F_{k\ell}+g^2Q_C+g\partial_{J_{zw}}Q_C.
\]

These verify equations (6)–(8). The source-path contribution is the bond response \(g\partial_{J_{zw}}Q_C\); disconnected-pairing cancellation does not remove it. Taking \(U_6\ge0\) gives equation (9) with the stated inequality direction. Neither the exact algebra nor this upper bound requires a sign theorem for \(\partial_{J_{zw}}Q_C\).

## Attribution and limit

The direct primary-paper verification of Sylvester's Theorem 3.1 and its sixth-order proof was performed by the author of the reviewed note. This reviewer does not claim that verification. The completed audit found no correction needed within the partition-coefficient and response-algebra scope above. The repeated-label extension, tree example, smearing estimates, and scale budget were outside this independent audit's scope. No non-Gaussian closure is certified by this review.

## Research-lead review

The research lead separately read the complete final note and approved the repeated-occurrence convention, including \(z=w\) and repeated original source labels; the source-path tree response coefficients; the four independent source contractions; the fixed-mesh free-box limsup passage; and the actual critical infrared exponents. The lead also independently checked the cumulant derivative algebra, the exact partition coefficients, and the scope of Sylvester's finite zero-field sixth-order sign theorem in the primary paper.

The final volume section correctly avoids identifying an individual finite-box occupation mass with a nonlocal infinite-current event without a separate convergence theorem. The retained \(H_{zw}\)-cancellation paragraph states an unresolved estimate, not an additional theorem. No correction was required in this broader review, and no numerical test was rerun.
