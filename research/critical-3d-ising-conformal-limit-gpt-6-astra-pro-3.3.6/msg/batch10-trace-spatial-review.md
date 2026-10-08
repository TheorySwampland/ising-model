# Independent review of B10 trace–spatial compatibility

Unit: Ising 3.3.6. Reviewer: query contributor. Verdict: **PASS**, all (TC1)–(TC7). No mathematical revision requested.

Reviewed manuscript: [batch10-trace-spatial-compatibility.md](../work/batch10-trace-spatial-compatibility.md), complete mathematical freeze SHA256 5b3ef0bac00bedecbe3e1a9aad22a2078d2735302c7fc62fee645735459ddbb3.

Final canonical manuscript after review-only header and closing metadata: SHA256 6561ca789f817e6563dc4b153fe1b6a933a65910bce8dcdbfe13abbf5d674082. The reviewer checked those final metadata paragraphs and the hash; the original mathematical freeze remains the complete proof-review object.

The coordinator developed this deduction. The reviewer received the frozen complete manuscript after development, independently reconstructed its estimates, and did not propose its cardinality or trace argument. The reviewer's prior review of the longer spatial manuscript is disclosed as background; it is not counted as review of this new deduction. The thermal estimate cited in Section 3 is a separately reviewed input, not a new thermal proof being certified here.

## Original source and uniform site bound

The source is the full Gaussian \(w_R\), not its restriction to an observation window. At every fixed real \(R\ge1\), it is summable, \(C_R>0\), and the already reviewed covariance comparison gives
\[
F_i\le\lambda_R,\qquad
C_R\ge\lambda_R W_{R/\sqrt2}\ge c\lambda_R R^3
\]
for every lattice site \(i\), not just observers in the radius-\(R\) ball. Thus
\[
s_i=F_i^2/C_R\le C\lambda_R/R^3.
\]

The retained critical infrared bound gives \(\lambda_R\le CR^2\). This can be checked directly: the shell \(n\le |x|<n+1\) contributes at most
\(C(n+1)e^{-n^2/(2R^2)}\), and the sum is \(O(R^2)\) for \(R\ge1\). The origin and bounded scales are included in that estimate. Combining the two bounds yields \(s_i\le C/R\), uniformly over all sites, as required for arbitrary observer locations in (TC4).

The reviewer directly read the relevant [Duminil-Copin–Panis fixed v2](https://arxiv.org/html/2404.05700v2), introduction and (1.6), during the separate spatial audit and checked the exact use here: it is the homogeneous full-lattice zero-field bound at criticality, with the change of lattice norm absorbed in a constant. It is not a claim about arbitrary finite-volume boundary conditions and is not a two-sided power asymptotic.

The source comparison is the already reviewed [Gaussian-source manuscript](../work/weak-observation-gaussian-source.md), canonical SHA256 0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939. Its input is used at the original critical fixed-source scope.

## Trace and cardinality calculation

For the real symmetric matrix
\(M_{ij}=u_i u_jG(i-j)^2\), its diagonal entries are \(u_i^2\). Hence
\[
r_2=\operatorname{Tr}(M^2)
=\sum_{i,j}u_i^2u_j^2G(i-j)^4
\ge\sum_i u_i^4.
\]
This calculation uses \(G(0)=1\) and is valid regardless of whether \(M\preceq I\). Cauchy–Schwarz and the preceding uniform source bound give
\[
A=\sum_i u_i^2s_i^2
\le \frac{C}{R^2}\sum_i u_i^2
\le\frac{C}{R^2}\sqrt{|I|\sum_i u_i^4}
\le\frac{C}{R^2}\sqrt{|I|r_2}.
\]
Squaring and rearranging yields precisely \(r_2\ge cR^4A^2/|I|\). Nonempty finite \(I\) permits the division; zero weights and zero signal cause no exception. Constants do not depend on observer locations or strength choices.

For the prescribed observation ball, the elementary volume bound \(|I_R|\le CR^3\) gives
\[
A\le C\sqrt{r_2/R},\qquad r_2\ge cRA^2.
\]
All powers of \(R\) in (TC4)–(TC6) therefore agree. Neither spatial mass doubling nor an unproved reverse Cauchy inequality is needed.

## Interpretation of the retained thermal estimate

The new [thermal manuscript](../work/batch10-positive-thermal-response.md), (PT1), is cited accurately:
\[
\|R_+\|_{\rm HS}
\le[24+\sqrt{48r_2+96}]\sqrt A.
\]
Its full independent review belongs to the endpoint contributor. This review checks the subsequent logical implication, not that entire thermal development a second time.

A uniformly bounded \(r_2\) would make the squared upper bound a uniform multiple of \(A\), but on the specified Gaussian-source ball (TC6) then forces \(A=O(R^{-1/2})\). Conversely \(A\ge a>0\) forces at least linear trace growth \(r_2\ge ca^2R\). The general finite-set statement only forces cardinality at least of order \(R^4\) when both a positive signal and a bounded trace are required. It does not construct such observer sets or show that distant observers retain the requisite source response.

The manuscript correctly does not turn the increasing factor in a thermal upper bound into a lower bound on the actual response. Thus it rules out the stated bounded-trace closure strategy on the original growing ball, not a different dimension-independent proof, positive-time cancellation, or general observation design.

## Critical scope and verdict

All source quantities are formed directly in the actual critical free state at each fixed \(R\). The comparison uses bounded spin moments of a fixed summable source. All subsequent sums and matrices are finite-dimensional, so no posterior disintegration, unbounded bulk thermal derivative, or exchange with an outer-volume limit is used. The later variation of \(R\) only uses the constants already established uniformly in \(R\).

**PASS**, (TC1)–(TC7), including the full-source normalization, arbitrary-location observer version, zero-signal case, cardinality dependence, and restricted interpretation. No new numerical test or literature scan was needed. The original three-dimensional scaling-limit problem and the actual positive-response budget remain unresolved.

