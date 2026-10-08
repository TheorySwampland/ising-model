# Growing ribbon response review

Research date: 2026-10-08. Independent full read of [growing-ribbon-response.md](../work/growing-ribbon-response.md): **pass**. All numbered equations (1)–(22), the subsequent bounded-aspect-ratio estimate, the constants' independence from both side lengths, and the stated limitations were checked. No correction is required.

The signed energy product comparison, finite-flux gauge invariance, disorder composition, and the general nonplanar free-energy bound are treated as the already reviewed inputs. This review checks their use in the new ribbon geometry and the discrete response argument; it does not repeat their prior proofs or tests.

## Physical deformation

The cell boundary in (4) telescopes modulo two when summed over the \(N\)-by-\(M\) translated cells. This gives the literal commutator boundary in (6), including cancellations from microscopic crossings. Replacing the finite cell filling by another one adds a finite closed sheet, which is a finite gauge change in the cubic complex.

The two masks used for the mixed response are the actual bottom row \(R_N-w\) and top row \(R_N+Mw\). Starting with row indices \(0,\ldots,M-1\), the four resulting index sets are

\[
\{0,\ldots,M-1\},\qquad
\{-1,\ldots,M-1\},\qquad
\{0,\ldots,M\},\qquad
\{-1,\ldots,M\}.
\]

Translation by \(w\) identifies the second and fourth costs with \(F_{N,M+1}\) and \(F_{N,M+2}\), respectively. These identities survive all modulo-two cancellations. Thus the mixed logarithmic partition ratio is exactly the sign in (15),

\[
-F_{N,M+2}-F_{N,M}+2F_{N,M+1}.
\]

The proof estimates a response of this one physical family. It does not replace the nonplanar target loop by unrelated planar patch costs.

## Separation and admissibility

The constant \(c\) in (11) is strictly positive because the linear map \((s,t)\mapsto sv+tw\) is injective and the \(\ell^1\) unit sphere is compact. Homogeneity therefore gives (12) for either sign of the longitudinal offset.

Let \(a=M+1\). Endpoint differences between opposite-row bonds have the form \((j-i)v+aw+\eta\), with \(\|\eta\|_\infty\le D\). For \(a\ge a_0\),

\[
c(|j-i|+a)-D
\ge \frac c2(|j-i|+a)\ge1.
\]

The choice \(ca_0\ge2(D+1)\) proves both inequalities. In particular, the two row masks are disjoint as sets of primal bonds, even if either row has internal overlap or intersects the original sheet.

Hence each changed bond belongs to at most one interpolation mask. Its physical coupling moves linearly between \(\kappa_e\) and \(-\kappa_e\), with \(|\kappa_e(1-2s)|\le\beta_c\). The two-parameter interpolation never doubles a flip on an overlapping bond. All its states lie in the scope of the signed energy comparison.

## Kernel count and every-width constant

The source coefficient product is \(4\beta_c^2\). Each of the two crossing products of critical spin correlations is at most

\[
\frac{4K_{\rm IR}^2}{c^2(|j-i|+a)^2}.
\]

There are at most \(b^2\) bond pairs per pair of cells. This yields exactly

\[
K_B=32\beta_c^2K_{\rm IR}^2b^2/c^2.
\]

Unreduced row lists may be used for this absolute upper bound: cancellations remove terms, while retained bonds may only be counted more than once by such lists. The number of cell pairs with difference \(r\) is \(N-|r|\), giving (16).

Both bounds in (17) are valid. The first counts all \(N^2\) pairs with denominator at least \(a^2\). The second uses

\[
N\sum_{r\in\mathbb Z}(a+|r|)^{-2}
\le N(a^{-2}+2/a)\le3N/a.
\]

The conversion

\[
\min\{N^2/a^2,3N/a\}
\le3\min\{N^2/a^2,N/a\}
\]

justifies the \(3K_B\) part of (18).

For the remaining finite set of widths, the direct bound \(F_{N,M}\le2\beta_cbNM\) gives
\(|\Delta_M^2F_{N,M}|\le8\beta_cbNa\). If \(N\ge a\), dividing \(Na\) by the minimum \(N/a\) gives \(a^2\le a_0^3\). If \(N<a\), dividing by the minimum \(N^2/a^2\) gives \(a^3/N\le a_0^3\), since \(N\ge1\). Thus the second term in (18) handles every small width without a potentially inadmissible overlapping-mask interpolation. The zero-length cases vanish separately.

The passage from a common finite free box to the prescribed critical free state is legitimate for fixed finite sheets: all insertion densities are bounded, and the signed covariance comparison has constants independent of the box. No rotated reflection is invoked.

## Strip pressure and first difference

Disorder composition and translation invariance give subadditivity in \(N\), so the finite nonnegative costs have the Fekete limit (7). Taking \(N=M\) in its infimum and using (8) yields

\[
\tau_M\le2C_F\log^2(2+2M)\le8C_F\log^2(M+2).
\]

Consequently the displayed value \(C_\tau=8C_F\) is sufficient. The \(M=0\) case is exact.

For each fixed \(M\), dividing (1) by \(N\) and taking the three existing limits gives (19). Only the \(N/(M+1)\) part of the minimum is needed. There is no exchange of a growing-width limit with a fixed-width error term.

To check (20), set \(d_j=f(j+1)-f(j)\). Then

\[
f(m+h)-f(m)-h d_m
=\sum_{r=0}^{h-2}(h-1-r)\Delta^2f(m+r).
\]

The denominator \(m+r+1\) is at least \(m+1\), proving the stated remainder. Nonnegativity of \(f\) gives
\(|f(m+h)-f(m)|\le\max\{f(m+h),f(m)\}\), and hence (21).

For the chosen \(h=\lceil\sqrt{m+1}\log(m+2)\rceil\), the ceiling is harmless. In fact \(\log(x+1)\le\sqrt x\) for \(x\ge1\), because the difference \(\sqrt x-\log(x+1)\) has derivative

\[
\frac1{2\sqrt x}-\frac1{x+1}
=\frac{(\sqrt x-1)^2}{2\sqrt x(x+1)}\ge0
\]

and is already positive at \(x=1\). Thus \(h\le m+1\), which is stronger than the stated \(h\le m+2\). It follows that \(\log(m+h+2)\le2\log(m+2)\). Also \(h\ge\sqrt{m+1}\log(m+2)\) and \(h-1<\sqrt{m+1}\log(m+2)\). Substitution gives exactly the coefficient \(4A+C/2\) in (22).

The resulting force bound tends to zero. Summing it over an integer width change \(h_M=o(\sqrt M/\log M)\) proves the subsequent local-width conclusion; negative changes are treated over indices asymptotic to \(M\). Its lack of summability correctly prevents any claim of convergence or boundedness of \(\tau_M\).

## Bounded aspect ratio

For \(M/N\ge\rho_->0\), every forward index obeys
\(|\Delta^2 F_{N,m}|\le C N/(m+1)\le C/\rho_-\).
Take \(h=\lceil\sqrt N\log(N+2)\rceil\). The same elementary logarithm estimate gives \(h\le N+1\le2N\) for \(N\ge1\). Since \(M/N\le\rho_+\), both endpoint free energies in the discrete Taylor bound are at most \(C_{\rho_+}N\log^2(N+2)\).

Divide this height bound by \(h\), and bound the curvature remainder by \(C(h-1)/(2\rho_-)\). This proves (2) with the displayed \(\sqrt N\log(N+2)\) scale. No differentiability, force sign, or concavity is needed.

The stated example \(v=(1,2,3)\), \(w=(0,0,1)\) is linearly independent and lies directly within the proof. The conclusions remain fixed-lattice estimates. The note correctly leaves the overall \(O(\ell\log^2\ell)\) free-energy bound, the stronger \(O(\log M)\) strip bound, and continuum displacement matching unresolved.

No numerical or symbolic scan, prior-proof rerun, canonical edit, navigation change, or commit was performed for this review.
