# Magnetic source intake, batch 03

Date: 2026-10-09 (Asia/Shanghai). Unit: Ising 3.3.9. Branch: `magnetic_intake`.
Read-only repository checkpoint: `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`.

## Decision and outcome

The entire own `ENTRY.md`, `input/problem.md`, `input/README.md`, `work/field-screening.md`, `work/source-audit.md` and `msg/field-source-intake.md` were read. The previous blocked Newman, Shlosman and Ellis–Newman retrieval routes were not repeated. The full original target remains the critical nearest-neighbor three-dimensional free state with a fixed pure-power normalization, full real-mesh field and all Schwartz mixed-moment convergence, non-Gaussianity, OS including clustering, smooth separated kernels and full Möbius covariance.

This window chose one narrow alternative to the failed independent-even-current insertion: the physical FK cluster's complete source mass. Its actual ghost attachment has cost \(hW_C\), while the physical-cluster law changes by a cosh product. The finite coupling and its proof were found in an accessible primary source. The resulting manuscript is [magnetic-cluster.md](../work/magnetic-cluster.md).

The useful independent output is uniform upper source-mass control under the original variance normalization. For \(Q=\sum_CW_C^2/V\) and \(A=\max_CW_C/\sqrt V\), it gives

\[
E Q^k\le(2k-1)!!,\quad
E e^{\lambda Q}\le(1-2\lambda)^{-1/2}\ (\lambda<1/2),
\quad E e^{sA}\le2e^{s^2/2}.
\]

The largest-source-mass bound also survives a fixed normalized magnetic tilt, with an explicit bound in MC14. No critical exponent or plus-boundary amplitude is needed. These are upper bounds and uniform-integrability tools, not lower saturation amplitudes.

The source-law check gives a second concrete research filter: same-positive-field raw-two-point-weighted double-current ghost attachment is already at least \(9/25\) at \(h=V^{-1/2}\). An independent-spin sequence has that attachment tending to \(1/2\) while its fourth deficit tends to zero. The marks and raw normalizer have changed. Thus this event alone is an insufficient replacement for the original zero-field source experiment.

No independent strict upper comparison for the physical FK law's reweighting variance or entropy was obtained. No new three-dimensional upper equation of state or variance-normalized first-zero upper bound was located. These are bounded-window outcomes, not theorem-nonexistence claims.

## Primary source

### Camia–Jiang–Newman, finite physical FK field coupling

F. Camia, J. Jiang and C. M. Newman, *FK-Ising coupling applied to near-critical planar models*, [arXiv:1709.00582v2](https://arxiv.org/html/1709.00582v2), revised 7 February 2019; Stochastic Processes and their Applications 130 (2020), 560–583, [DOI](https://doi.org/10.1016/j.spa.2019.02.003). Journal metadata were checked against the author's university publication record.

Read scope: model definitions §2.1; complete Proposition 1–2 proofs §3.1; complete Proposition 5–6 proofs; Theorem 2–4 statements; full Theorem 4 proof; and the whole general finite-graph appendix including the derivation preceding Propositions A/B and their proof. The proof of Theorem 3 was inspected through its explicit dependence on the planar magnetization-field mgf bound. The continuous-field construction and its historical planar scaling-limit dependencies were not re-audited as three-dimensional inputs.

The source's appendix is already for arbitrary finite graphs, nonnegative couplings and arbitrary nonnegative inhomogeneous dimensionless fields. It gives exactly

\[
\frac{d\phi_g}{d\phi_0}\propto
\prod_C\cosh\left(\sum_{x\in C}g_x\right),\qquad
P_g(C\leftrightarrow\mathfrak g\mid\omega)
=\tanh\left(\sum_{x\in C}g_x\right).
\]

The source itself credits Cioletti–Vila (2016) for earlier versions, with some formulas implicit there. No novelty of this coupling is claimed. The appendix applies directly in each genuine outer free graph for the task's compact source. Its planar results outside the appendix do not apply directly in three dimensions.

The manuscript's Gaussian upper cluster-mass tail follows the same elementary cosh comparison as the source's Propositions 5–6, with the task's actual variance normalization and the ordinary positive-source Ising moment bound. The more precise planar largest-cluster tail \(e^{-c x^{16}}\), the planar magnetic exponent \(1/15\), and its positive amplitude all use planar results already proved elsewhere. In particular the short Theorem 4 argument assumes convergence and moment bounds of the planar magnetic scaling field; transporting it to dimension three would assume part of the original goal.

Retrieval note: the explicit `pdf/1709.00582v2` URL initially failed in the search tool; the versioned HTML and unversioned PDF succeeded. The HTML provides the relevant complete finite proof, so no theorem was adopted from an abstract alone.

### Ott, current normalizer

S. Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2), §2.2–2.4 and the beginning of §3.

This reopened only the source convention, switching identity and displayed covariance representation needed to check MC21 and repeated marks. The previous full Lemma 3.2 / even-insertion audit was not rerun. It is the same-field untruncated two-point function that occurs before the avoidance probability. The new weighted identity MC22 retains that exact normalizer.

### Chayes–Machta–Redner, navigation only

L. Chayes, J. Machta and O. Redner, *Graphical Representations for Ising Systems in External Fields*, JSP 93 (1998), 17–32, [author-hosted PDF](https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf), [arXiv:cond-mat/9806312](https://arxiv.org/abs/cond-mat/9806312).

Only the introduction and beginning of the duplicated representation were inspected. They distinguish physical FK percolation in field from a thermodynamic transition and describe the cluster field weights. The older scanned formulas were superseded for this task by the fully readable CJN finite appendix. No new CMR theorem is a dependency of this branch.

## Peer intake and attribution

All paths below are in `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.k/` at the checkpoint above. Other units were read only.

| File | Git blob | Read and use |
| --- | --- | --- |
| `3.3.6/work/fk-fourth-geometry.md` | `ba88f645fb378c56c22c4420c8fd65858e53e2f3` | Complete text read. Its finite conditional-sign fourth-mass minus variance decomposition was checked. It prevents claiming the structural variance obstruction anew. Its complete colored-current infinite completion is not used as a premise. |
| `3.3.6/msg/source-variance-literature-note.md` | `aba7a5fdfef5d4b217e86f0cd921be845838ad6f` | Complete text read to avoid duplicating its coupling/source-variance searches. Its single-current-to-FK completion adds independent Bernoulli edges; this does not authorize reverse containment or transfer physical-FK attachment back to the original current component. |
| `3.3.4/work/ghost-critical-geometry.md` | `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b` | Complete text read. The finite GG7–GG12 complete-component factorization and source normalizer were reconstructed; GG8 was sent to the current branch and root. Higher-order identities, the native short-bridge estimate and their historical proof chain were not freshly audited or adopted. |
| `3.3.4/work/ghost-crowding-asymptotics.md` | `b3d66f3bce2723627db491bdb8a89e1e6800f975` | Main finite derivation inspected for navigation. It uses a separately attributed unnormalized-cumulant coupling monotonicity theorem. This branch does not adopt that theorem or the dependent crowding asymptotic without its own proof audit. |
| `3.3.2/work/iic-lee-yang-response-bridge.md` | `bf4ec058b4987debd377401c779b8b10ca52753f` | Search-navigation read of the finite-source response and merging-zero discussion; no theorem adopted. The present branch did not claim an independent normalized-zero location or slope estimate. |

The physical FK law in this branch has edge parameter \(1-e^{-2J_e}\) on the original graph. The colored two-replica FK law in the first peer note has parameter \(1-e^{-4J_e}\) on an agreement graph. Identical-looking fourth-sign algebra does not identify those laws or their source normalizers.

## Exact failure and positive control

The companion manuscript includes these finite checks as explicit algebra rather than a broad new numerical suite:

1. On one edge with \(\tanh J=\tanh h=1/2\), freezing the zero-field physical FK law gives \(13/10\), while the true response is \(4/3\). Thus the frozen-cluster response has the wrong upper-bound direction by exactly \(1/30\).
2. For independent-spin sums at \(h=t/\sqrt n\), the same-field raw-pair attachment converges to \(t^2/(1+t^2)\), the pair-law total variation distance has the same nonzero limit, but the normalized response loss and fourth deficit tend to zero.
3. The reverse physical-cluster entropy appears with a minus sign in the Gaussian log-mgf deficit. Its small-field contribution is exactly the variance term of the fourth conditional-sign identity; no positive cluster fourth mass can simply replace the difference.
4. Jensen on the conditional squared magnetization gives MC12 and supplies upper integrability without a guessed critical power. The cosh comparison supplies the actual-field largest-source-mass bound MC14.

No additional source premise is hidden in these checks. The independent-spin family is a finite-ferromagnet calibration and is explicitly not the task's fixed critical cubic model. The complete-source order in the companion manuscript first exhausts the outer free graph for each fixed real source scale.

## Search record and continuation

The initial queries were `Ising random cluster external magnetic field cluster cosh field ghost tanh cluster magnetization inequality` and `Ising random cluster largest cluster Lee Yang first zero rigorous critical dimension three`. They returned substantial irrelevant or numerical material; none was adopted. The next two exact-title queries located CJN and the CMR author PDF, after which the search was restricted to those original proofs and their applicable finite subsections. The previous Newman/Shlosman/mean-field-direction search was not repeated.

The root and current branch were informed of the automatic same-field attachment bound, the original-source GG8 comparison and the physical FK variance obstruction as soon as each was checked. A concurrent boundary branch has subsequently found a different finite free-boundary variance comparison; this source branch will review that new theorem if requested, rather than trying to claim its scale input through the magnetic representation.

Only the new files `work/magnetic-cluster.md` and this note were written by this branch. No old file, peer file, commit, ref or Forum post was changed. At the initial author freeze the companion manuscript awaits non-author review; any later review or amendment will be recorded separately by the coordinator.
