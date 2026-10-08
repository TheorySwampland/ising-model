# Written review of quadratic slab affinity

Research date: 2026-10-08. **Verdict: PASS.** The complete written [slab-affinity extension](slab-affinity-extension.md), equations (1)–(33), was read after the proposed pressure cancellation had been independently reconstructed in [slab-affinity-pressure-review.md](slab-affinity-pressure-review.md). No mathematical correction is required.

The exact half-source vector includes \(M_\theta\psi_0\), the slab transfer numerator has precisely \(2h\) central steps, and the scalar Hölder exponent is three. The preliminary bound (8) therefore has the verified constant \(4\beta(s+t)h\). All transfer identities are asserted at finite width.

The contiguous-source length curvature (11) follows from two physically distinct endpoint additions at separation \(\ell+1\). Its absolute summable tail proves (12)–(13); a positivity assumption for the second difference is unnecessary. The pressure in these equations is explicitly the finite-width pressure, whose derivative is the homogeneous strip mean. The central mean comparison (16) has the correct coefficient \(4Dbh/n\).

The auxiliary model's central source has half weights at two distinct boundary slices and weight one inside. The written proof explicitly defines it to be zero when \(h=0\), resolving the degenerate endpoint case. Its total weight \(2h\), variance bound \(2C_Eh\), and doubled-tilt admissibility give (21) and (26) with the stated coefficients.

Conversion of the transfer norms in (17)–(18) gives exactly \(\Psi\) in (20). The pressure remainder is \(h[p(b)-p(a)-(b-a)p'(b)]\), which is nonpositive by convexity for either orientation. The absolute errors combine into (23); \(n\ge2h\) gives \(R_{N,h}\le5Dh/n\le5D/2\). No pressure limit or nonphysical boundary variance enters this cancellation.

The two Cauchy–Schwarz inequalities in (27) have the needed direction. Together with the central Rényi bound they yield \(6\Phi_n+2C_Ehd^2+2R_{N,h}\), hence the exact constants in (28). Orientation with \(2a-b\in[0,1]\) exists whenever \(d\le1/3\), including the endpoint case.

The finite-width inequality is passed to the canonical complete slab before invoking the canonical Fisher theorem. In the regime \(x=W_{N,h}d^2\le4\), affinity is at least one half and \(-\log\mathcal A\le x/4\). For \(x>4\), the constant \(5D\) is absorbed into \((5D/4)x\). Equation (30) is a valid common bound. The large-increment estimate (31) and thick-slab estimate (32) cover the remaining range; \(d=0\) and \(h=0\) are correctly harmless.

Thus (4) is proved for every admissible pair of amplitudes and every stated slab size. The literal unit-strength corollary (33) retains the correct exponent \(12\beta^2K_{\rm IR}^2\). The result controls order-one-half Rényi divergence. It does not, by itself, improve the relative-entropy window or establish positive overlap for entire translated infinite lines. No earlier verification was rerun.
