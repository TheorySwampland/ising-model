# Batch 01

Unit: Ising 3.3.6. Research date: 2026-10-09, Asia/Shanghai. Frozen input: Defect Ultra at `11f4cb071a9f4fc96087f31676fd34b64c152979`. The complete original problem remains unresolved; this batch proves neither its conclusion nor its negation.

## Physical source

For a finite nonnegative smearing \(X=\sum_xw_x\sigma_x\), let \(Y\) be an independent replica, \(C=\mathbb EX^2\), \(P=(X+Y)/2\), \(Q=(X-Y)/2\), and let \(\eta\) be the complete replica allocation. The physical source densities

\[
f=\frac{2\mathbb E(P^2\mid\eta)}C,\qquad
g=\frac{2\mathbb E(Q^2\mid\eta)}C
\]

have mean one. With the original spin fourth deficit

\[
\delta=\frac{3C^2-\mathbb EX^4}{2C^2},
\]

the [source proof](../work/query-bridge.md) establishes

\[
1-\mathbb E(fg)=\delta,\quad
D(f\mu\Vert\mu)\le\log(3-\delta)\le\log3,\quad
\mathbb E f^k\le(2k-1)!!.
\]

It also gives an exact nonnegative allocation-query telescope for this same physical deficit, bounded source/coexistence information budgets, and a two-observation response formula retaining its common even fluctuation. Its extension to the actual critical free state does not interchange full infinite conditioning with a finite-volume limit: it proves the required factorization by a finite FK boundary coupling, local free-box convergence, and the frozen absence of infinite colored clusters, in that order. Source scale is increased only after this fixed-smearing passage.

The [independent review](../msg/query-bridge-review.md) reconstructs the identities, constants, even-mode correction and critical limit. The recorded finite rational-coupling check is development evidence, not a replacement for that review. No positive macroscopic lower bound follows from the information ceiling alone.

## Physical collar

The [endpoint proof](../work/endpoint-bridge.md) improves the original-average support-bridge and ordinary thermal-response floor from \(R^{-8}\) to \(R^{-6}\). The inherited charged-leg comparison therefore improves the logarithmic fourth-response floor from \(R^{-27}\) to \(R^{-23}\). This thermal logarithmic tangent is a different observable from the dimensionless fourth amplitude \(\delta\) above. Original source weights, source-free collar, physical tangent coordinate and limit order are retained.

The gain comes from a three-dimensional family of admissible endpoint probes. The same note proves that the available scalar axial spectral assumptions cannot alone strengthen the loss per probe to the desired logarithmic-derivative scale. Its [independent review](../msg/endpoint-bridge-review.md) checks the geometric count and the spectral counterexample. Neither result supplies a nonzero continuum four-point amplitude.

## Boundary of information arguments

The [energy proof](../work/energy-bridge.md) gives exact finite cubic-tree examples where complete parity plus physical energy has a signed conditional source insertion. In a tree family, the full positive source law tends to its baseline in both relative-entropy directions and total variation while the original fixed pair-normalized fourth amplitude loses any prescribed polynomial factor. The family has a \(2|2\) window and exponentially small starting amplitude; these limitations prevent it from refuting the full critical target or a theorem restricted to the original \(1|3\) collar. The [independent review](../msg/energy-bridge-review.md) and exact integer/rational enumeration record this scope.

The separate [soft-source boundary](../work/soft-source-information-boundary.md) is an abstract symmetric product construction. It retains conditional association, all numerical likelihood-moment ceilings and positive self-information budgets while the opposite-source deficit tends to zero. Its [independent review](../msg/soft-source-information-review.md) proves that generic information bounds leave an even-mode compensation problem. The construction is not an actual Ising allocation source.

## Handoff

The [failed finite-search record](../msg/global-transfer-attempt.md) retains code, parameters and outputs without claiming a universal inequality. No wider numerical search is justified by the present evidence. The leading next question is a quantitative inequality for the actual physical source's even and odd modes, or an equivalent accumulated opposite-domain response. A separate exact \(1|3\) loop calculation is being developed in a later batch; it is excluded from this batch's accepted claims.

The three instruction files were fully read and remain byte-identical to the initial remote unit. Other units and their local worktrees remain read-only. Each proof's source ledger specifies the frozen predecessor inputs that it adopts.
