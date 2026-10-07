# Two-hub gluing handoff

The complete finite-graph derivation is [two-hub-cluster-gluing.md](../work/two-hub-cluster-gluing.md). For one specified partition, it proves

\[
p_{abz\mid cdw}\,\Pr(S\cap T=\varnothing)
\le H_{abz\mid cdw}\le p_{abz\mid cdw},
\qquad p_{abz\mid cdw}=G_{az}G_{bz}G_{cw}G_{dw},
\]

where \(S,T\) are independent source clusters with their explicit hub-conditioned laws. The lower inequality follows from an exact vacuum partition ratio bounded below by one using GKS. Source restriction uses a different ratio, bounded above by one; these two directions are kept separate.

Summing the six partitions gives the actual quantitative cancellation

\[
H_{zw}\ge\tfrac12\sum XX-\mathcal E_{zw},\qquad
\mathcal E_{zw}=\sum_{\text{six assignments}}\sum_x K_{ij}(z,x)K_{k\ell}(w,x).
\]

The source-path estimate for \(K\) is primary-verified in Aizenman–Duminil-Copin, Appendix A, Proposition A.3. Retaining the subtraction in its proof gives

\[
K_{ab}(z,x)\le G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})
-G_{zx}^2\max\{G_{az}G_{bz},G_{ax}G_{bx}\}.
\]

The note also identifies the exact additional nonnegative remainder as a product of two source-correlation losses under removal of a vacuum cluster. Thus the error has a fully correlation-based bound and a seed cap.

This does **not** improve the available critical occupation estimate. The uncapped infrared diagram costs one extra power of the scale; the cap recovers the previous budget. The independent [six-distinct-vertex tree obstruction](two-hub-cancellation-obstruction.md) proves that the error cannot be universally discarded or absorbed into only the retained bubble and bond-response terms. A source-path contribution remains necessary. No inverse-bubble coefficient or stronger critical non-Gaussianity estimate is claimed, and no commit was made.
