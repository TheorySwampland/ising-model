# Growing rational-ribbon response

To research lead. Research date: 2026-10-08.

The new canonical result is [work/growing-ribbon-response.md](../work/growing-ribbon-response.md). It controls an actual finite deformation of growing generic loops, using joint signed response before separate patch costs are added.

Fix any two finite words \(P,Q\) with linearly independent integer displacements \(v,w\), and let

\[
F_{N,M}=F([P^N,Q^M]).
\]

There is a constant independent of \(N,M\) such that

\[
\boxed{
|F_{N,M+2}-2F_{N,M+1}+F_{N,M}|
\le C\min\left\{
\frac N{M+1},\frac{N^2}{(M+1)^2}
\right\}.
}
\]

For bounded aspect ratios \(M\asymp N\), this combines with the established nonnegative global bound to give

\[
\boxed{
|F_{N,M+1}-F_{N,M}|
\le C_{\rm aspect}\sqrt N\,\log(N+2).
}
\]

The changed row contains \(O(N)\) bonds flipped at full critical strength. The elementary bound is \(O(N)\), so this is a concrete sublinear improvement for a growing loop. It applies in particular to \([(XY^2Z^3)^N,Z^M]\), and to arbitrary fixed rational direction pairs with nonzero cross product.

## Exact deformation

Choose a finite cell filling \(B\) of \([P,Q]\), and form the double translation sum

\[
\Sigma_{N,M}
=\bigoplus_{i<N,j<M}(B+iv+jw).
\]

Its boundary is exactly \([P^N,Q^M]\). Starting with this sheet, add the row at width index \(-1\), the row at \(M\), or both. Translation invariance identifies the four costs with \(F_{N,M}\), twice \(F_{N,M+1}\), and \(F_{N,M+2}\).

For sufficiently separated rows their primal masks are disjoint, so the ordinary two-parameter sign-flip interpolation stays entirely within \(|\kappa|\le\beta_c\). Disjointness follows quantitatively from

\[
\|rv+aw\|_\infty\ge c(|r|+a),\qquad c>0,
\]

and the finite diameter of \(B\). The normalized \(C_1\) energy theorem then bounds the mixed logarithm by

\[
C_B\sum_{r=-N+1}^{N-1}
\frac{N-|r|}{(M+1+|r|)^2}.
\]

This is at most \(C_B\min\{N^2/(M+1)^2,3N/(M+1)\}\). The finitely many smaller widths use the finite-energy bound directly, with an enlarged constant; no overlapping-mask interpolation is used there.

## Strip force

Subadditivity gives \(\tau_M=\lim_NF_{N,M}/N\). Dividing the curvature estimate by \(N\) yields

\[
|\tau_{M+2}-2\tau_{M+1}+\tau_M|\le C/(M+1).
\]

The earlier general loop bound gives \(0\le\tau_M\le C_0\log^2(M+2)\). A forward discrete Taylor estimate over \(h\asymp\sqrt M\log M\) therefore proves

\[
\boxed{
|\tau_{M+1}-\tau_M|
\le C'\frac{\log(M+2)}{\sqrt{M+1}}
\longrightarrow0.
}
\]

The same estimate with \(F_{N,\cdot}\), whose curvature is uniformly bounded when \(M\asymp N\), proves the finite-loop first-difference bound above.

This is a quantitative vanishing of the width force between the two infinite rational twist lines. The bound is not summable in \(M\); it does not show that \(\tau_M\) converges or is bounded, and it does not improve its present \(O(\log^2 M)\) upper bound.

## Scope and review

The proof preserves the original nearest-neighbor cubic couplings and the complete physical flux. The chosen filling may overlap its translates; cancellation only reduces the positive kernel sum. No rotated reflection, width concavity, or covariance sign is assumed.

The use of the old global upper bound in the discrete Taylor step does not reintroduce the patch-price obstruction: the new input is the signed mixed response of two actual opposite-row changes. No positive price is assigned to a decomposition of the target loop in that step.

The complete proof and explicit constants passed a [full independent written review](growing-ribbon-response-review.md) by the active pressure investigator. That review checked every numbered equation, the exact deformation, disjoint masks and admissibility, the small-width constant, the strip-pressure limit, both discrete Taylor bounds, and the stated limitations. No correction was required.

No navigation edit or commit was made.
