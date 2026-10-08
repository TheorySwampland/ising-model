# Review of adjacent ribbon response and the Hessian obstruction

Research date: 2026-10-08. Full independent reads of [ribbon-adjacent-response.md](ribbon-adjacent-response.md) and [ribbon-hessian-obstruction.md](ribbon-hessian-obstruction.md) are complete. Both derivations pass. The two notes were written by separate delegated investigators; this review reconstructed their identities and estimates. The adjacent-response investigator also independently cross-checked the full scalar obstruction.

The [main handoff](ribbon-mixed-response.md), equations (21)–(23), accurately states their consequences. Its stronger pressure and word conclusions have a separate [actual-file review](ribbon-word-response-review.md).

## Adjacent response

The three finite masks are the top row, right column, and their missing northeast cell. Expanding their mod-two sums gives the four sheets in the source note exactly, including the missing cell at the double-flip corner. With the convention \(F=-\log(Z/Z_+)\), the sign is

\[
\Delta_N\Delta_MF=\chi-I,
\]

where \(I\) is the mixed logarithmic response of the row and column and \(\chi\) is the added-cell correction. Flipping the corner cell costs at most \(2\beta_c|B|\).

The multiplicative interpolation
\(\kappa_e(s,t)=\kappa_e(1-2s)^{1_A(e)}(1-2t)^{1_C(e)}\) realizes XOR at its four endpoints, including overlapping masks. It remains in the critical coupling interval. Direct normalized differentiation gives the covariance of its two first derivatives and the additional mean term \(4\sum_{e\in A\cap C}\kappa_e\langle\sigma_e\rangle\). The first-derivative coefficients are bounded by \(2\beta_c\); the second coefficient uses the original signed \(\kappa_e\), as written. Thus the covariance coefficient \(4\beta_c^2\) and contact coefficient \(4\beta_c\) are correct.

For a cell pair at offsets \(a,d\ge1\), properness of the rational plane gives endpoint distance at least \(c(a+d)-D\). The two-case estimate using \(G_c\le1\) near the corner and the nonzero-distance infrared bound farther away gives

\[
G_c\le\frac{D+K_{\rm IR}}{c(a+d)}.
\]

The reference to the infrared bound was phrased explicitly for nonzero displacement during review; the proof treats a coincident endpoint through \(G_c\le1\), so it does not require a particular normalization of \(K_{\rm IR}\) at the origin.

Two crossing products and at most \(|B|^2\) bonds per cell pair give the coefficient \(8\beta_c^2|B|^2H_B^2\). Jensen integration on the unit rectangles centered at \((a,d)\) gives exactly

\[
\sum_{a=1}^N\sum_{d=1}^M(a+d)^{-2}
\le\log\frac{(N+1)(M+1)}{N+M+1}.
\]

For a shared physical bond, \(c(a+d)\le D\). Thus both indices lie in a fixed corner range, and the overlap count \(|B|\lceil D/c\rceil^2\) is valid even when individual cell translates overlap or cancel. The finite-energy corner correction and this contact bound prove the final mixed-difference estimate.

Every finite change can be placed in one free box and then passed to the canonical limit by bounded local convergence. The optional corner limit also holds: after translating the corner to the origin, the two-parameter couplings and the finite overlap support stabilize to a quarter-plane background. Local canonical continuity followed by bounded parameter integration gives convergence of its finite corner/contact quantity. The note correctly does not extend this argument to convergence of the unbounded row-column covariance integral.

## Hessian obstruction

For \(T=x+y\), \(r=xy/T\), and \(f(r)=\log^2(e+r)-1\), direct differentiation gives

\[
\mathcal F_{yy}=\frac{x^4}{T^3}f''(r),\qquad
\mathcal F_{xy}=f'(r)+\frac{r^2}{T}f''(r).
\]

The cancellation of the two \(f'\) terms in the pure derivative is exact. The inequalities
\(f'\le2/e\), \(-rf''\le2/e\), and
\((-rf'')/f'\le1\) yield both aspect-ratio-sensitive pure bounds and
\(0\le\mathcal F_{xy}\le2/e\).

The forward unit differences are triangular averages of the pure derivative. For \(M\ge1\), comparison with \(M+1\) costs at most a factor four, so \(8/e<3\) gives the displayed constant. For \(M=0\), the bound \(|f''(r)|\le2r/e^3\) gives the stated \(O(N)\) estimate and the same constant three. The centered convention is separately valid with constant eight, including its first index. No near-axis singularity was left uncontrolled.

Concavity of \(f\), together with \(f(0)=0\), proves nonnegativity, separate concavity and subadditivity, the area bound, and the fixed-width lower remainder. The tangent inequality at \(N\) gives the exact upper remainder

\[
0\le\mathcal F(N,M)-Mf(N)
\le Nf(N)-N^2f'(N).
\]

The perimeter lower bound for positive integer side lengths uses \(r\ge1/2\); the global upper bound uses \(r\le\min(N,M)\). These are compatible with the explicit strip limit \(f(M)\sim\log^2M\).

The obstruction is therefore stronger than required by the newly derived mixed bound: it already has uniformly bounded mixed differences and a bounded fixed-width remainder. Its scope is correctly limited to those scalar constraints. No Gibbs model or extension to all physical cycles is constructed.

Finally, the proposed sufficient stronger input \(|\Delta_N\Delta_MF|\le C/(M+1)\) for all sufficiently long \(N\) really would imply \(|\Delta\tau_M|\le C/(M+1)\), by telescoping in \(N\) and taking the existing strip limit. This identifies an additional estimate that would remove the extra logarithm; the current absolute row-column sum does not provide it.

No numerical scan, old-proof rerun, navigation edit, or commit was performed for this review.
