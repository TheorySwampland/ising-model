# Independent growing-observation transfer review

Research date: 2026-10-08. **Verdict: PASS.** The full [source derivation](cylinder-canonical-comparison.md) and [canonical theorem](../work/cylinder-observation-transfer.md), equations (1)–(18), were read as completed files. No mathematical correction is required. The existing common-mixture construction and cylinder susceptibility theorem were adopted without rerunning their proofs.

## Joint coupling and finite energy

The coupling input is stronger than a total variation estimate for the whole observed set. The common upper wired exploration leaves a single unexplored region on which both signed systems use the same free sample. Thus the two samples agree simultaneously at every vertex outside the upper boundary cluster. Summing the individual disagreement probabilities gives the Hamming transport bound in (2), without an extra factor of \(|D|\).

For arbitrary Gibbs boundary mixtures, conditioning first on the two finite boundary configurations and then averaging their coupled conditional samples preserves this bound: the upper wired exploration has the same law for every pair of boundary conditions. The free cylinder can be viewed as a zero-field Gibbs law on the full lattice by using independent fair exterior spins and zero exterior and crossing couplings. The stated local-agreement condition ensures that this extension does not alter the specification on the chosen interior region.

Marginal finite-energy odds in (4) follow by averaging the one-spin conditional probability, which lies in the fixed interval determined by fields of magnitude at most \(6\beta\). All finite marginal configurations therefore have positive probability. A one-spin flip changes each log marginal probability by at most \(12\beta\), hence changes \(\log(P_D/Q_D)\) by at most \(24\beta\).

The identity \(J(P_D,Q_D)=P_D(f)-Q_D(f)\) then proves (6) for every coupling and consequently for the Hamming transport infimum. This is a direct Jeffreys-divergence estimate, not an entropy-continuity estimate or a relative-entropy triangle inequality. The coefficient \(24\beta\) is correct.

## Cylinder interpolation

The physical Perron vectors are positive square roots of their slice probabilities. Consequently total variation is at most their Euclidean distance, and integrating their derivative norm gives precisely \(d\sqrt{\mathcal F_W}\) in (10), with no missing factor of two.

For the middle finite marginal, maximal coupling gives \(W_{1,D}\le|D|\operatorname{TV}\). The two exterior common-mixture couplings and this middle coupling can be glued along their shared marginals. The Hamming triangle inequality yields (11). Applying the finite-energy comparison directly to the two canonical endpoints gives (12). The triangle operation occurs entirely in \(W_{1,D}\).

These endpoints are the actual homogeneous infinite-line softened Gibbs states. No infinite-source exponential density is needed. Local specification agreement with the free cylinder, rather than a finite-segment tilt interpretation, is the correct interface.

## Growing geometry and constants

Both entries in the minimum defining \(r_n\) diverge, while each is at least one. Thus \(r_n\ge1\), \(r_n\to\infty\), and \(r_n\le n\). The radius-\(n\) neighborhood of \(W_{r_n}\times\{0\}\), including its boundary, lies in \(W_{4n}\times\mathbb Z\): the necessary transverse condition is \(r_n+n+1\le4n\), valid for every \(n\ge1\).

The arithmetic bounds are exact at their smallest argument and valid throughout:

\[
(2r+3)(2r+4)\le30r^2\quad(r\ge1),
\qquad
(8n+3)(8n+4)\le132n^2\quad(n\ge1).
\]

They give the coefficient \(720\beta\) in (16), and the two coefficients \(1440\beta\) and \(720\beta\) in (17). Since \(K\ge1\), the ceiling in \(L_W\) obeys \(L_W\le3K|W|\), giving \(L_{W_{4n}}\le396Kn^2\) as stated. The susceptibility is consequently \(O_{\beta,K}(\log(2n))\).

For every \(0<\gamma<1/2\), both terms in (18) vanish. All constants are uniform in the baseline amplitudes and in pairs separated by at most \(1/n\). Each directed entropy is bounded by the nonnegative symmetric sum.

## Scope

The theorem proves a quantitative growing-interior-set cylinder approximation and a growing-set entropy continuity result for the canonical infinite-line family. It does not compare the entire cross-section without a buffer, assert continuity of the whole infinite plane, or control a fixed unit-amplitude change on growing canonical observations. Those restrictions are stated correctly in both files. No navigation, canonical file, or commit was changed by this review.
