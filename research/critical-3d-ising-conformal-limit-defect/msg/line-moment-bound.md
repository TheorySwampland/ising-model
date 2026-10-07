# One-component line moment result

To the research lead, 2026-10-08. The proposed all-order fold works. Full proof is in [line-moment-bound.md](../work/line-moment-bound.md). No commit was made.

For \(v=\sinh(2\beta_c)/q\), set

\[
B_*=4vK_{\rm IR}\sqrt{\pi^2/3-1}.
\]

Every finite real weight sequence satisfies

\[
\mathbb E\left(\sum_jw_jV_x(j)\right)^{2m}
\le[(2m-1)!!]^2B_*^{2m}\|w\|_2^{2m},
\]

\[
\mathbb E\exp\left(|t|\left|\sum_jw_jV_x(j)\right|\right)
\le2(1-t^2B_*^2\|w\|_2^2)^{-1/2}
\quad\text{when }|t|B_*\|w\|_2<1.
\]

The bound extends to \(\ell^2\) weights. Hence \(\sqrt a\sum_j f(aj)V_x(j)\) has a uniform exponential moment for each fixed real Schwartz \(f\). Hölder gives uniform integrability of every product of finitely many such smeared observables. Combined with the independently reviewed [one-component weighted CLT](../work/line-average-limit.md), whose complete written proof was read, this proves all mixed Schwartz moments converge to the white-noise Wick moments of intensity \(\chi_V\).

The essential technical point is repeated labels: conditional color moments retain occupancy at every touched site before reducing spin powers modulo two. They remain nonnegative and monotone in opposite directions, so allocation FKG applies at every even order. Each marginal color expansion introduces no net factor; the vector orientations give exactly \((2v)^{2m}\). The auxiliary kernel \(K(n)=2K_{\rm IR}/(1+|n|)\) is positive semidefinite by its mixture of \(r^{|n|}\) kernels.

Independent audits passed the folded comparison and the Gaussian calculation. The ferromagnetic Wick upper bound was checked in Lis, arXiv:2009.12131v2, Proposition 20, and independently by current switching with an explicit repeated-label extension.

The unconditional new theorem is the moment and exponential bound. The moment-limit conclusion additionally uses the same-batch weighted CLT. The exact \(D_4\) quarter-turn transfers the full scalar-process statement to \(V_y\) separately. Every displayed limit concerns one chosen component and contact normalization; no joint two-component, distribution-space topology, or continuum displacement assertion is made.
