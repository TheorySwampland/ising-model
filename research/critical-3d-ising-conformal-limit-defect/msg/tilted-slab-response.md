# Tilted slab response handoff

Research date: 2026-10-08. The new canonical proof is [tilted-slab-response.md](../work/tilted-slab-response.md). It closes the actual nonzero-amplitude complete-slab Fisher question:

\[
I_{N,h}(\theta)\le C[h+\log(2N)],
\qquad 0\le\theta\le1,\quad 0\le h<N.
\]

The input is the actual signed energy covariance bound along admissible couplings. At the right boundary, shorten the softened segment to \([2h-N,N]\), which is reflection symmetric about \(h\). The actual law adds only \(2h\) far-left rungs at distance at least \(N-h+1\). The conditional right source mean remains the same function of the boundary spins in the two finite-strip laws.

Reflection of this additional source gives a projected likelihood bound

\[
\chi^2\le
\exp\!\left[D\theta^2h^2/(N-h+1)^2\right]-1.
\]

A canonical fourth moment \(M(N-h)^2\) for the right source follows from allocation stochastic order, the homogeneous softened fourth-moment theorem, and an inward-tilt patch near amplitude zero. Cauchy–Schwarz then transfers the reference boundary variance \(D\log(2(N-h))\) to the actual law at additive cost \(C\theta h\). For \(h>N/2\), the full-source variance already gives \(O(h)\).

The proof keeps all physical spin orientations. It uses the fourth moment only after transverse exhaustion of a fixed finite source. Finite observed Fisher information is bounded before that limit, then observation exhaustion uses the bounded-source \(L^2\) martingale. No infinite-plane conditional factorization or uniform finite-width fourth-moment theorem is assumed.

For arbitrary admissible baselines \(s,t\),

\[
1-\mathcal A(P_s,P_t)\le \frac18W_{N,h}(t-s)^2,\qquad
\operatorname{TV}(P_s,P_t)\le\frac12\sqrt{W_{N,h}}\,|t-s|,
\quad W_{N,h}=O(h+\log(2N)).
\]

There is also an arbitrary-baseline entropy extension. For \(d=|t-s|\le1/3\), orient the pair as \(a,b\) so that \(2b-a\) remains admissible. With \(\varepsilon=W_{N,h}d^2\le1/(4e)\) and \(A=2C_E(2N+1)d^2\), the established likelihood-tail lemma gives

\[
D(P_t\Vert P_s)+D(P_s\Vert P_t)
\le\varepsilon\left[8+5A+4\log\frac1{4\varepsilon}\right].
\]

Thus complete slabs become indistinguishable in total variation when \(d^2(h+\log(2N))\to0\), and both relative entropies vanish when \(Nd^4(h+\log(2N))\to0\), uniformly in all admissible initial amplitudes. The entropy window retains the earlier factor \(N\).

The unrestricted thicker-slab exponential affinity, the unit-amplitude long-segment overlap, and the Perron overlap remain open. Fisher path integration alone cannot establish them. The independent [gluing audit and final canonical review](tilted-slab-gluing.md) passed all 36 equations. The separate [variance review](tilted-slab-variance-review.md) and [entropy review](tilted-slab-entropy-review.md) passed the final interfaces, constants, and uniform limits. The research lead independently reconstructed the full proof. No navigation or prior canonical file was edited, and no commit was made.
