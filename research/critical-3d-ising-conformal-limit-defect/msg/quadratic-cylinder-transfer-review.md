# Quadratic cylinder entropy transfer review

Research date: 2026-10-08. The complete [source note](quadratic-cylinder-transfer.md) and [canonical theorem](../work/quadratic-cylinder-transfer.md), equations (1)–(16) in both files, were read independently after writing. The mathematical and scope review passes without correction.

## Metric bridge

The pointwise quotient used in (4) is exactly \(z\coth(z/2)\), with its even continuation at negative \(z\). The bound by \(|z|+2\) is valid, so \((P+Q)(f^2)\le(M+2)J(P,Q)\) follows. Positivity is required only for \(P,Q\); the comparison laws \(R,S\) may have zeros.

Transporting \(f\) costs at most \(e=L[W_1(P,R)+W_1(Q,S)]\). Transporting \(f^2\) costs at most \(2Me\), because its Lipschitz constant is at most \(2ML\). The square-root factorization of \((R-S)(f)\) gives the coefficient two in front of \((R+S)(f^2)\), and hence the expression \(2(M+2)J+4Me\) in (5). Applying Young's inequality to \(h\sqrt{2(M+2)(J+2e)}\) yields

\[
J\le2e+\tfrac12J+(M+2)h^2,
\]

which is precisely (3). This is a transport and Hellinger argument, with no triangle inequality for relative entropy.

## Physical constants and passage

The finite-energy interval applies under arbitrary partial conditioning by the tower property. Multiplying the sequential one-spin probabilities gives (6), so the uniform logarithmic ratio bound is \(M=12\beta k\), not an exponential factor in \(k\). The one-spin odds estimate separately gives \(L=24\beta\).

Hellinger distance contracts under restriction to \(D\), and the normalized positive cylinder Perron vectors are the square roots of the full physical slice densities. Integrating the established derivative norm therefore gives the second line of (8) with no extra factor. The two common-mixture comparisons sum to \(\delta\le2k m_c(b)\). Thus (3) gives exactly

\[
4L\delta\le192\beta k m_c(b),\qquad
2(M+2)H^2\le(24\beta k+4)|t-s|^2\mathcal F_W.
\]

The vertex-dependent replacement in (10) has the same coefficient. All comparisons concern finite physical observations of the canonical homogeneous infinite-line states, or their finite-width cylinder counterparts. The proof introduces no global density between the canonical infinite-line states, no conditional factorization across an infinite plane, and no finite-segment-to-Perron spectral identification.

## Growing observation

For the rectangles in (11), the cardinality estimates \(k_n\le30r_n^2\), \(|W_{4n}|\le132n^2\), and \(L_{W_{4n}}\le396Kn^2\) hold for every integer \(n,r_n\ge1\) in the stated range. The collar includes the external vertex boundary and fits because \(r_n+n+1\le2n+1\le4n\).

Writing \(\ell_n=1+\log n\), the harmonic estimate bounds the susceptibility by

\[
\beta^2\left[1+8K^2\left(\frac{37}{9}+\log(396K)+2\log n\right)\right].
\]

The larger constant \(C_F\) in (12), with \(55/9=37/9+2\), therefore gives \(\mathcal F_{W_{4n}}\le C_F\ell_n\) as asserted.

For (13), both entries in the minimum diverge, their minimum is at least one, and \(r_n\le n\). The boundary contribution in (10) is at most \(5760\beta\sqrt{m_c(n)}\). The amplitude contribution is at most \((720\beta+4)C_F n^{2\gamma-2}\ell_n\), using \(n^{-2}\le n^{2\gamma-2}\). This tends to zero for every fixed \(0<\gamma<1\).

For the concrete radius (15), \(n/\ell_n\ge1\), \(n/\ell_n\to\infty\), and \(\ell_n\le n\). The main amplitude term is at most \(720\beta C_F/\ell_n\), while the extra term \(4C_F\ell_n/n^2\) is at most \(4C_F/\ell_n\). This proves (16) with the displayed constant.

The actual radius retains its magnetization-dependent cap. The note correctly states an improved upper radius allowance, without claiming a polynomial lower growth rate for the observation or a complete-plane unit-shift entropy theorem.

## Review result

All sixteen equations, constants, links, and limit qualifications in the source and canonical files pass. No source or canonical edit was made. This review used the established common-mixture and cylinder-susceptibility inputs without repeating their proofs; no numerical scan, navigation change, or commit was performed.
