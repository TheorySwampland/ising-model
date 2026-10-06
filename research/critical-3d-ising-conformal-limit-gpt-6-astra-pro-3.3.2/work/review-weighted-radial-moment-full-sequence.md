# Independent review: strict weighted radial moment growth

Date: 2026-10-06. Reviewer: full-sequence branch. Reviewed file: `/workspace/scratch/721cd34a7607/weighted-radial-moment-growth.md`, including every displayed equation and the native-capacity consequence. This report is separate from the source-audit branch's review.

## Verdict

The proof passes. It extends the explicitly credited earlier susceptibility argument to each fixed real \(r\ge2\), and the new \(r=3\) case combines correctly with the native path-capacity bound. It does not infer a pointwise power law, a positive Binder anchor, or full-sequence convergence.

## Checks

* The infrared head/tail interpolation is valid for \(r\ge2\): \(A_2\le C(R^2+R^{2-r}A_r)\) and \(J\le C(R+R^{1-r}A_r)\). Choosing \(R=A_r^{1/r}\) gives the exponents \(2/r\) and \(1/r\). The stated treatment of \(R>N\) and \(r=2\) is correct.

* Monotonicity gives \(q(n)\le C_r A_r(4n)/(4n)^{r+1}\). Inserting this and the interpolation into the actual DCP reflected inequality yields \(A_r(N)\ge c_rN^{r^2/(r+1)}\). No denominator term has been dropped in the wrong direction.

* A putative bounded ratio subsequence implies \(\chi_{N_j}/N_j^2\to0\). The all-ratio sliding estimate, used once from each selected earlier scale, promotes this to the full-sequence limit. It does not introduce a multiplying constant at every dyadic scale.

* Fixing \(K\), the improved infrared coefficient \(q(k)\le C a_K/k\) for \(k\ge K\) gives \(J_N\le J_K+C_ra_KR+C_rR^{1-r}A_r(N)\). With \(R=(A_r/a_K)^{1/r}\), first sending the putative subsequence to infinity and then \(K\to\infty\) proves \(J_{N_j}=o(A_r(N_j)^{1/r})\). Positivity of \(a_K\), the eventual condition \(R\ge K\), and the harmless possibility \(R>N\) are all retained.

* Under the bounded ratio assumption, the first term in the final DCP inequality is \(O(N_j^{-1/(r+1)})\), and the second is a bounded prefactor times a quantity tending to zero. This yields the contradiction and the strict limit. Monotone bracketing by multiples of four extends both the weak and strict conclusions to all sufficiently large real scales.

* The shell comparison to \(A_3\) needs no regular-variation premise: for the block \(3j,3j+1,3j+2\), monotonicity of \(q\) and \((k+1)^3\le C(j+1)^3\) compare its entire contribution to the shell \(j\). The \(j=0\) head and the final incomplete block are handled by the stated positive head and smaller fixed cutoff. The capacity denominator contributes only \(C\log N\). Therefore \(N^{3/4}\log N\,\delta_{f,N}\to\infty\) and the first-zero escape bound have the stated powers.

The one scope clarification sent to the author was that the actual prelimit source is bounded, even for a Schwartz probe, so the displayed \(\sum_jp_{j,N}=1\) is valid: its MGF grows at most linearly in the real exponential parameter, which forces the canonical quadratic Gaussian coefficient to vanish. Alternatively, writing \(g_N+\sum_jp_{j,N}=1\) and using only \(\sum p\le1\) proves the same zero bound. This is an explanatory clarification, not a mathematical defect.

The independently written path theorem applies to every fixed nonzero nonnegative Schwartz probe. Thus the companion's stated compact-probe consequence can also be extended to that class without changing its radial proof.

No simulations or finite enumeration are used in this review.
