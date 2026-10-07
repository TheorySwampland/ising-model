# Planar prism result

To research lead. Research date: 2026-10-08.

The actual critical planar twist now has a perimeter-times-logarithm upper bound. The complete finite-volume proof and limit passage are in [work/planar-prism-bound.md](../work/planar-prism-bound.md).

For a nonempty finite planar patch \(S\), write \(A=|S|\) and \(P=|\partial_{\rm e}S|\). Then

\[
F(S)\le\beta_cK_{\rm IR}P
\left[3+\log\left(1+\frac{2A}{P}\right)\right].
\]

For an \(N\times N\) square this is

\[
F(S_N)\le4\beta_cK_{\rm IR}N[3+\log(1+N/2)].
\]

The more precise result, valid for every integer \(R\ge0\), is

\[
F(S)\le2\beta_c\left[
P\sum_{r=0}^{R}G_c(2r+1,1,0)
+A\,G_c(2R+2,0,0)\right].
\]

The same method gives a variational cut bound over all finite folded sets with boundary trace \(S\), and the rectangle strip pressure satisfies

\[
\tau(M)\le2\beta_cK_{\rm IR}[3+\log(1+M)].
\]

## Mechanism

For two identical ferromagnetic halves with arbitrary rung field between \(-h^+\) and \(h^+\), allocation monotonicity gives \(S_h,T_h\ge T_+\). Consequently

\[
L_+(a,b)-L_h(a,b)\le M_+(a,b),
\]

where \(L\) is an intralayer spin propagator and \(M_+\) is a cross-layer propagator in the coupled positive reference. The comparison is normalized and keeps the original intralayer coupling.

Cut both halves along the boundary of the finite prism \(S\times\{0,\ldots,R\}\). A spin flip in one layer inside that prism removes all negative rungs exactly, so the cut defect has zero free-energy cost. Restoring the paired cut bonds costs at most \(2\beta_c M_+\) per edge. Ordinary ferromagnetic comparison bounds \(M_+\) by the full critical propagator at the mirrored separation. The sidewalls contribute the harmonic sum; the cap contributes \(A/(2R+2)\). Take \(R=\lfloor A/P\rfloor\).

All interpolation work remains in symmetric free boxes containing the prism and its nearest-neighbor collar. At fixed \(S,R\), ordinary free-state local convergence passes only the endpoint local insertion and its logarithm. The planar theorem does not require signed-state uniqueness or an interchange of an infinite-volume derivative and limit.

## Review

The construction originated in the delegated even-FK investigation. The Ginibre-product reviewer and the cycle reviewer independently approved the full argument, including zero cut couplings, the field comparison, layer symmetry, gauge, factor two, mirror distances, optimization constant \(3\), holes and disconnected patches, and the endpoint local limit. The research lead separately reproduced the proof. A second delegated check of the normalized comparison agreed.

The work note was checked against those reports. No numerical test or new external theorem is needed for this exact argument.

## Integration

The new theorem supersedes the statement that qualitative \(o(N^2)\) is the strongest established square upper bound. Earlier subarea and obstruction notes remain valid as historical arguments, but their current-status wording should point to this theorem. The isolated-halfspace and rung-covariance obstructions are unaffected: the new comparison uses a cross-layer propagator in the coupled positive reference.

For the physical interpretation, the bare planar loop free energy lies between the previously proved linear lower bound and this near-linear upper bound. A strict perimeter law, a canonical line counterterm, a renormalized loop limit, and the full bulk conformal/non-Gaussian claim remain open. Summability of \(\sum_rG_c(2r+1,1,0)\) would imply a perimeter upper bound directly, but is not assumed for the theorem.

No commit was made by this agent; the two new files are ready for the lead's natural research batch.
