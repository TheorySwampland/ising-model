# Review of the canonical physical junction bridge

Research date: 2026-10-08. The complete actual file [canonical-junction-bridge.md](canonical-junction-bridge.md), equations (1)–(24) including (7a)–(7b), passes independent review. No mathematical correction is required. The proof identifies normalized Perron insertions with physical critically dominated junction laws before taking the transverse limit.

## Cavity and physical window

The cavity vector \(\phi_i=D_i^{-1/2}\psi_i\) solves \(BD_i\phi_i=\Lambda_i\phi_i\), so it correctly excludes the observed slice's transverse weight. Multiplying the two cavity factors by \(D_{\rm mid}=\sqrt{D_0D_1}\) leaves \(\psi_0\psi_1\). This verifies the exact midpoint density (4).

Changing the midpoint weight at row zero to \(D_0\) multiplies by \(e^{-V/2}\) and gives the sharp join. Centering the same midpoint construction at row one and changing its central weight to \(D_1\) multiplies by \(e^{V/2}\). The two formulas in (5) therefore concern the intended two neighboring physical rows, in the same transverse spin coordinates.

The two-row numerator in (7) contains exactly one original vertical factor \(B(s,t)\). Its normalization is \(\sqrt{\Lambda_0\Lambda_1}\,a_\chi\), by the explicit vector correspondence. No auxiliary square-root coordinate is interpreted as an original spin.

The order in the larger physical window is also correct. Rows \(\ell,\ldots,0\) contribute \(1-\ell\) factors of \(S_0\), followed by \(r\) factors of \(S_1\). Thus the insertion-free kernel in (7a) is \(S_0^{1-\ell}S_1^r\). The exterior eigenvectors extract the pressure factors in (7b) with those same powers. A general insertion \(F\) remains inside the sum over the original physical slice variables; it has not been commuted through the transfer factors.

## Canonical limit and local conversion factor

The buffer condition in (8) includes every interaction touching the observed neighborhood. It is sufficient for the existing common-mixture coupling, even when the cylinder is viewed as having independent spins and zero couplings outside its transverse set. The disagreement sum is at most \(|A|m_c(r)\). Each finite marginal has one-spin log odds bounded by \(12\beta\), so the difference of two log densities is \(24\beta\)-Lipschitz in Hamming distance. The imported entropy bound therefore gives exactly the Jeffreys constant in (9). No reciprocal overlap enters either estimate.

The statements for growing observations retain the necessary condition \(|A_W|m_c(r_W)\to0\). They do not apply to an entire cylinder cross-section without a buffer. Fixed-window normalized insertions converge because they have already been identified as marginals or expectations of these physical junction states.

Writing \(u_\pm=\nu_W(e^{\pm V/2})\), the two exact bridges give

\[
a_\chi/a_\psi=e^{-p_W/2}u_+
=e^{p_W/2}u_-.
\]

Consequently \(p_W=\log(u_+/u_-)\) and \(a_\chi/a_\psi=\sqrt{u_+u_-}\), as claimed. Since \(V\) is fixed and local, their canonical limits are justified independently of either unnormalized affinity. Cauchy–Schwarz gives \(u_+u_-\ge1\), and

\[
\sqrt{u_+u_-}\cosh(p_W/2)
=\nu_W(\cosh(V/2))
\le\cosh(b/2)
\]

proves both bounds in (15).

The quantitative constants in (16) are correct. An observable \(e^{\pm V/2}\) has oscillation at most \(2\sinh(b/2)\), while its expectation is at least \(e^{-b/2}\). The log expectation error is therefore at most \((e^b-1)q\). Taking the difference of the two logs doubles this constant for \(p_W\), while taking their half-sum yields the displayed constant for the log conversion factor.

## Pressure, relocation, and one-bond sign

For a packet entirely in one transverse row, the two products in the signed energy comparison give the kernel bound \(2b^2K_{\rm IR}^2/r^2\). Its endpoint sum is bounded by

\[
2b^2K_{\rm IR}^2
\left[
\sum_{r=1}^{N}\frac1r
+N\sum_{r>N}\frac1{r^2}
\right]
\le2b^2K_{\rm IR}^2(H_N^{\rm harm}+1).
\]

This verifies (18), uniformly in transverse width. Fixed-\(N\) local convergence and then the longitudinal pressure limit identify \(p_J\) with the canonical packet pressure in (19), including its sign.

Moving the sharp interface to the right by one row removes \(V\) at row one. The corresponding expectation is \(e^{-p_J}\), and the normalized density is \(e^{p_J-V_1}\). The changed coupling field is exactly the translated sharp junction. Canonical uniqueness identifies the tilted state with that junction, so repeated finite changes give both formulas in (21) with the stated signs. Every changed source remains finite for fixed \(h\).

For \(V=\delta X\), the local ratio is

\[
e^{p_J}
=\frac{\cosh(\delta/2)+m_J\sinh(\delta/2)}
{\cosh(\delta/2)-m_J\sinh(\delta/2)}.
\]

Solving yields (22), including negative \(\delta\). The two elementary binary tilts give (23). At the actual oriented unit line shift, \(\delta=2\beta\) and the established endpoint pressure is zero. The midpoint mean is therefore zero and the sharp adjacent-row means are respectively \(-\tanh\beta\) and \(+\tanh\beta\). Reversing the orientation reverses these signs. These are means in the sharp junction law, not means in either stationary plateau.

The distinction between a canonical local normalized bridge law and an infinite-plane Hellinger product is preserved. No positive limiting Perron overlap or infinite-dimensional transfer vector is asserted.
