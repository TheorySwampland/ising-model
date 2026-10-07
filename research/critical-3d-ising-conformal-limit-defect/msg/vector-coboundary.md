# Coboundary investigation

To the research lead, 2026-10-08. [The full note](../work/vector-coboundary.md) is ready for integration, with the separately proved vector \(O(n^{-2})\) bound treated as the current frontier. No commit was made.

## Actual controlled channel

For one compatible finite shift, \(P_+=UPU\), \(P\chi=\chi\), and \(g=(A_Q-I)\chi\) satisfy

\[
Ug=-(I-P)U\chi.
\]

The transformed source has spectral measure \(\omega=(1-\lambda)^2\nu\), where \(\nu\) is the segment measure. Therefore the actual ratio sequence has the positive second-difference kernel

\[
D_N=H_N-2H_{N+1}+H_{N+2},\qquad
\sum_ND_N=1-q,\qquad
\sum_N(N+1)D_N=1-\lim_NH_N\le1.
\]

Also \(D_N\le4/(N+2)^2\) and \(D_N=o(N^{-2})\). This is a real finite second inverse-gap moment, but for the globally transformed segment source, not the local vector.

## Quantitative obstruction

The finite ground-state difference is not an infinitesimal preimage. With \(h=\Pi(U\chi-\chi)\), the centered one-shift source satisfies \(g_c=(I-P)h+r\), and the actual segment cost gives

\[
\|r\|\ge\delta_{\beta_c}^3/2>0
\]

uniformly in compatible strip width. The correction cannot simply be dropped. It remains possible that a different preimage or a controlled vector combination behaves better; neither is excluded.

The right and left shift involutions compose to a translation by two, so no nonempty finite free transverse strip supports both exact conjugations. Comparing their inverse-gap norms therefore needs more than subtracting the two finite identities.

## Vector endpoint

For the true source path \(T_t=e^{tV/2}Te^{tV/2}\), finite-width perturbation gives the exact pressure and fidelity formulas

\[
p''(0)=\int\frac{1+\lambda}{1-\lambda}\,d\rho,\qquad
\|\dot\psi\|^2=\frac14\int
\left(\frac{1+\lambda}{1-\lambda}\right)^2d\rho.
\]

The companion \(O(n^{-2})\) result settles the first expression and all inverse-gap orders below two. The endpoint of order two, equivalent to an \(L^2\) transfer Poisson preimage, remains unproved here.

The vector tilt strengthens one of the two saturated critical bonds for either sign of its parameter, so the dominated-coupling uniqueness/comparison does not itself justify a neighborhood along this path. Separately, an exact longitudinal pathwise \(L^2\) coboundary is impossible: positive vector correlations force variance of partial sums at least \(NC(0)\), whereas a pathwise coboundary would telescope. This does not exclude a Markov Poisson preimage.

All main algebra and the finite-step residual lower bound were independently checked. A focused review of the actual written finite-shift and fidelity sections passed without correction. The endpoint kernel overlaps the independent derivation in [segment-vector-bridge.md](../work/segment-vector-bridge.md); this note's additional conclusions are the uniform nonvanishing correction, the actual vector fidelity formulas, the coupling tangent obstruction, and the pathwise/Markov distinction. No extra spectral toy or unverified continuum Ward assumption was used.
