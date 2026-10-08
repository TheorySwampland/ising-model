# Review of the collision-component escape theorem

Review date: 2026-10-08. Verdict: **PASS**. The complete manuscript [collision-component-escape.md](../work/collision-component-escape.md) was read and checked independently. No mathematical repair is required. This review concerns manuscript SHA-256 `ab859ab430c42b4024d1df2d6037ff13a5ed89a5217aff4df9cb2178469fd5b5`, including the explicit physical-source convention when parity occurrences cancel and the positive-integer definition of the cube radius. Later backlinks to the separately reviewed logarithmic refinement and thermal-contact theorem change only the scope discussion; the formulas audited here are unchanged.

The proof is independent of any Ginibre inequality, coupling monotonicity of a fourth cumulant, or positive association assertion for current events. The conclusion is a polynomial-radius escape estimate and a canonical critical component-set law. It does not establish a scale-\(R\) escape estimate or a positive limiting fourth amplitude.

## Source record and normalization

Equations (1)–(5) are valid. In the law with sources \(ab,cd\), the event that every source component avoids \(B\) forces all four physical marked coordinates into the remainder \(D\). Every complete component record meeting \(B\) then has empty parity boundary in each current color. Its internal weight is the same as for the two vacuum currents, and the ratio of the two remainder contributions is exactly

\[
\frac{Z_D^{ab}Z_D^{cd}}{Z_G^{ab}Z_G^{cd}}
\bigg/\frac{Z_D^2}{Z_G^2}
=\frac{G_D(a,b)}{G_G(a,b)}
\frac{G_D(c,d)}{G_G(c,d)}.
\]

If a physical endpoint is removed, the corresponding numerator is defined as zero. This condition is essential when repeated occurrences cancel in the parity source set: parity being empty alone would not exclude a component containing a retained physical mark. The manuscript now states the needed convention explicitly. Isolated marked vertices are included, and diagonal pairs obey \(G_D(a,a)=\mathbf1_{\{a\in D\}}\) under that convention. Zero pair correlations have zero unnormalized mass and require no conditional law.

The product of the two remainder covariances is evaluated in the same random induced graph \(D\). Independently summing all four original source coordinates therefore gives the exact product loss in (5). GKS gives each covariance loss a nonnegative sign; no current association is needed for their product. The joined collision component hitting \(B\) is a subevent of the union of source-component hitting events. Its unnormalized mass is \(Q_G\nu_G(K\cap B\ne\varnothing)/2\), so the factor two in (2) is correct.

## Screen dependency

The two credited peer proofs were inspected read-only. Their current SHA-256 values agree with those recorded in the manuscript:

* [white-source-occupation.md](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md): `546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f`.
* [reflected-current-screen.md](../../critical-3d-ising-conformal-limit/work/reflected-current-screen.md): `89dcf6283611897d9788d750b5710130e7e4091899977825312f60a5c4e7bd34`.

The finite reflection proof gives the pair-plus-vacuum screen through the averaged partition-ratio comparison, nonnegative intrinsic pair activities, and Cauchy–Schwarz. It retains the diagonal marked-vertex case and treats zero denominators separately. The free-graph extension keeps the induced interior cube fixed: GKS decreases each exterior-dependent avoidance ratio while increasing the pair covariance, so the unnormalized hitting mass increases. Adding the exterior edges on one common even torus, retaining the companion reflection planes, and then using critical uniqueness gives exactly (6). This argument applies to the pair-plus-vacuum law, as the manuscript states. Equation (2) supplies the separate four-source step. No white-tangent premise or nonlocal infinite-current limit is imported.

## Escape constant and order of limit

For an integer \(L\ge2C_0R+1\), a reflected source displacement has infinity norm at least \(L\). The factor two in the screen and its six faces give precisely \(12K_{\mathrm{IR}}W_iW_j/L\) in (9).

The source-star theorem can be centered at \(x_1\), retaining \(G(x_1,x_2)\), or at \(x_3\), retaining \(G(x_3,x_4)\). The other two legs are at least \(m_R\). Separate summation of all four weights proves both lines of (10), with no endpoint identification. Dividing the two terms of the upper bound separately gives

\[
\frac{2C_{12}H_{34}}{Q_R}
\le\frac{12K_{\mathrm{IR}}}{Lm_R^2},
\qquad
\frac{2C_{34}H_{12}}{Q_R}
\le\frac{12K_{\mathrm{IR}}}{Lm_R^2}.
\]

Thus the coefficient \(24K_{\mathrm{IR}}\) in (11) is correct. The critical pointwise lower bound is applied only after fixed-\(R,L\) free-box exhaustion. The proof does not incorrectly use the infinite-volume \(m_R\) as a finite-box lower bound. The cited critical estimate \(m_R\ge cR^{-2}\) then gives the stated \(CR^4/L\) rate. The factor \(b_R\) cancels throughout.

## Critical law and fractional moment

Equations (12)–(14) are valid. Once an outer box contains \(K\) and all its neighbors, the exponential in (12) deletes exactly the interactions incident to \(K\). Its spins become isolated. With normalized partition functions, their summed contribution is one, so the resulting expectation is \(Z_{\Lambda_N\setminus K}/Z_{\Lambda_N}\), without an additional power of two. This is a bounded local spin observable for each fixed finite \(K\), proving the ratio and atom limits.

There are finitely many connected subsets of each fixed cube. The escape bound gives asymptotic tightness on those finite families. Their limiting masses approach one as the cube grows, while Fatou gives total limiting atom mass at most one. The limiting atoms therefore form a probability measure. Pointwise convergence of probabilities on this countable state space, together with preservation of total mass, proves total-variation convergence. No convergence of internal current colors is required. Expectations of fixed finite-weight occupations converge because these observables are bounded.

The extra argument following (15) correctly addresses unbounded radii. For each fixed \(R\), an eventual outer-box tail satisfies \(Q_{\Lambda_N}\ge Q_R/2\), while GKS gives \(C_{ij,\Lambda_N}\le C_{ij,\mathrm{crit}}\). These facts double the coefficient to \(48K_{\mathrm{IR}}\), uniformly in the eventual \(N\) and all eligible integer \(L<N\). For \(L\ge N\), exit is impossible. Consequently the radius tail is bounded by one below the source scale and by \(\min\{1,A/L\}\) above it, with \(A=48K_{\mathrm{IR}}m_R^{-2}\). Integrating \(pL^{p-1}\) against that bound gives (15) and its finite-box limsup version for every fixed \(0<p<1\). Integer rounding changes only the constant. The threshold outer box may depend on \(R\); no uniform threshold in growing \(R\) is claimed. This argument gives no bound on the first radius moment.

## Slab conclusion and limitation

For (16), the unchanged source-separation assumption and nearest-neighbor connectedness force at least one vertex on each of the \(\ell\) slab levels whenever \(K\subseteq\Lambda_L\). The exponential contact transform is then at most \(e^{-t}\) on containment and at most one on escape. Adding the escape probability proves (16). The finite-volume normalization is \(Q_{\Lambda_N}\); division by \(Q_R\) is legitimate after exhaustion because their ratio tends to one. Total-variation convergence also proves the stated limiting transform directly, since it is bounded.

Taking \(L_R=R^{4+\varepsilon}\), with integer rounding, gives the stated vanishing truncation error. Its transverse size divided by \(R\) diverges. The manuscript correctly distinguishes this conclusion from a fixed compact macroscopic window, superlinear occupation, a scale-\(R\) escape modulus, and a nonzero limiting fourth amplitude. No numerical experiment or automated theorem test was used for this review.
