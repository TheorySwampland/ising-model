# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. This unit has not proved the pure-power normalization, unique full scaling limit, non-Gaussianity or special conformal covariance for the prescribed critical model.

## Latest: complete binary even gaps on all forests

The [two-fiber Bochner theorem](../work/discrete-bochner-even-gap.md) controls the actual arithmetic-conductance generator A of a positive binary output law. If K is a symmetric nonnegative envelope of the absolute two-coordinate conditional covariances, and the output bias/lower-probability budget is a<1, put epsilon=||K||/(1-a)^3. A direct conditional two-bit identity proves

\[
 ||Af||_2^2\ge(1-\varepsilon)\mathcal E(f)
       +\sum_{i\ne j}\mathbb E(\partial_i\partial_j f)^2.
\]

If epsilon<1 this gives full gap at least 1-epsilon. Under global inversion symmetry, signed derivatives of even functions are odd and mean zero under the SAME law. Applying the full gap to those derivatives proves the complete even gap at least 2(1-epsilon). There is no degree truncation. The norm is taken after the entrywise conditional envelope; a supremum of covariance operator norms is not interchangeable with it.

For a noised pairwise ferromagnetic Ising input, Ding--Song--Sun Corollary 1.3 bounds every relevant punctured-field covariance by its zero-field two-point function. A forest's matched overlap field is exactly pairwise Ising with edge couplings atanh(tanh(K)^2). Hence the [forest theorem](../work/tree-binary-even-gap.md) gives

\[
 \lambda_{\rm ev}^{\rm bin}\ge2\left(1-\frac{\Lambda(q)}{(1-\sqrt{q_*})^3}\right),
 \qquad \Lambda(q)\le1/9\Longrightarrow\lambda_{\rm ev}^{\rm bin}\ge5/4.
\]

Here Lambda uses the ORIGINAL overlap covariance on the observed marginal. It covers arbitrary numbers of dependent branching junctions, hidden vertices, heterogeneous finite couplings and strengths, and all source locations. The complete information corollary has B^2 Var(H) normalization; the sharper B sum F_i^4 source-profile inequality remains unproved in that generality. The older all-tilt Gaussian forest consequence is acknowledged; the new theorem directly controls the binary generator.

## Loop correction: positive results beyond trees

The [cyclic theorem](../work/loop-corrected-binary-gap.md) proves the exact overlap density relation mu=nu W/E_nu W. The reference nu is pairwise Ising at beta_e=atanh(tanh(K_e)^2), and

\[
 W(x)=\sum_{F:\partial F=\varnothing}\prod_{e\in F}\tanh(2K_e)
                  \prod_{ij\in F}{\bf1}_{x_i=x_j},
 \qquad1\le W\le\Xi:=\sum_{F:\partial F=\varnothing}\prod_{e\in F}\tanh(2K_e).
\]

The positive Walsh coefficients and base GKS imply C_nu<=C_mu ENTRYWISE at zero field. After binary observation, density comparison bounds the actual complete even gap by

\[
 \lambda_{\rm ev}^{\rm bin}\ge2(1-\varepsilon_q)/\Xi,
 \qquad\varepsilon_q=\Lambda(q)/(1-\sqrt{q_*})^3<1.
\]

In particular Xi<2 and Lambda<=(2-Xi)/16 give a gap at least 1+(2-Xi)/(2Xi)>1. Bridges never enter an even edge subset, so arbitrary observed, source-bearing tree attachments do not change Xi. Their effect on the full covariance norm is retained.

For two edge-sharing homogeneous squares at tanh K=1/3, Xi=1+2(3/5)^4+(3/5)^6=20404/15625. The complete even gap is at least 359375/275454>1 at Lambda<=1/16, independently of all attached trees. This is a small-noise spectral result, not the earlier disproved fully calibrated coefficient-one partition representation.

The sharp forest covariance comparison cannot be used on general loops even at the punctured fields relevant here. A square at tanh K=1/4 has Cov_h(X_0,X_1)>Cov_0(X_0,X_1) when h_0=h_1=0 and h_2=h_3=atanh(sqrt(q)), for EVERY 0<q<1. The exact q=1/16 excess is 15021273236/72665957971489. Nevertheless the loop-corrected gap bound remains greater than one for that example.

On a homogeneous N-cube, edge-disjoint plaquettes give Xi_N>=(1+tanh(2K)^4)^[N floor(N/2)^2]. Thus the global loop cost is exponentially large at the fixed positive critical coupling. The new comparison does not prove a critical-volume gap or solve the original problem.

## Retained routes and outstanding obligations

The [binary flow identity](../work/binary-spectral-flow.md), q I'(q)=E_q(f_q), and its even-gap non-Gaussianity criterion retain their exact scope. A uniform critical gap greater than one, plus a positive macroscopic source ratio, would give the required fourth-defect conclusion; neither premise is newly established here for critical cubic windows. Binary information order does not itself transfer spectral gaps to Gaussian output generators.

[Gaussian/binary bracketing](../work/binary-channel-bracketing.md) still compares complete measurable prediction with no dimension loss. The [source inverse form](../work/binary-ising-source-reduction.md) and the [square-free bound](../work/squarefree-source-bound.md) are exact, but their broad-graph norm/termwise shortcuts fail. The [critical bubble result](../work/critical-binary-channel-scales.md) gives B_N>=c sqrt(log N) for infinite-state cubic marginals, not B_N~N or the same lower bound for free measures on exactly those cubes.

The [polynomial](../work/polynomial-cumulant-hierarchy.md), [quadratic](../work/quadratic-overlap-information.md) and [pure fourth-tensor](../work/overlap-fourth-cycle-control.md) estimates do not substitute for complete source information. Their previous checks and caveats remain in the notes. The covariance domains and inflation examples, readout admissibility, optimal completion, graph transfer and partition obstructions remain retained; they are not retrospectively independently certified by this batch.

## Verification and publication

The new standalone Bochner checker passed 666 exact fiber identities, 30 summed Bochner checks, 10 general full-gap and 5 general even-gap PSD certificates, 6 original-replica forest identities, 114 conditional covariance bounds and 20 forest parity certificates. The loop checker passed 548 exact overlap density atoms on 11 models, 267 base-correlation comparisons, 408 output-density bounds and 66 complete parity-form certificates, plus the punctured square guard and bridge-invariance examples. See [Bochner report](discrete-bochner-checks.json), [loop report](loop-gap-checks.json), [self-review](../work/review-bochner-loop-gap.md) and [ledger](../work/bochner-loop-ledger.md).

Both checkers were run and rerun locally with byte-identical reports. Arithmetic is rational; PSD tests use Schur elimination, not rounded eigenvalues. The DSS theorem is an explicitly checked primary-source input, not numerically certified by these finite tests. Older suites were not rerun here. There is no independent-agent, proof-assistant or literature-wide novelty claim.

All changes remain within this continuation unit. The predecessor and repository-level files are unchanged. Next work must control critical macrocycle effects without a global exponential loop factor, or bound the actual averaged Bochner correction/source information by a different argument. Pure-power normalization, full-limit uniqueness and special conformal covariance remain separate obligations.
