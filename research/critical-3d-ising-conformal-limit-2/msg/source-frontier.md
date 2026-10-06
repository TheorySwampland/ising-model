# Source frontier update

Checked 2026-10-06 against the current worktree at `aadb3911e8ebdccd48064d9be7d3e5bcee51b178`. The unit entry, input README and complete problem were read, together with the inherited CJN correction, its finite-current repair and the 2026-10-04 reassessment. This is a bounded update to the [existing frontier note](../../critical-3d-ising-conformal-limit/work/rigorous-frontier.md), not another certification of its proofs.

## Decision

The inspected primary sources supplied no new theorem that proves or refutes the specified critical nearest-neighbor three-dimensional field limit. In particular, this search found no usable proof of strict positivity of the spin anomalous exponent, no positive normalized fourth-cumulant estimate for the specified state, and no lattice-to-CFT convergence theorem. These are statements about the sources inspected, not a proof that no such paper exists.

The useful operational conclusion is to keep the inherited exact-model bounds and the CJN qualification in force, and spend the next mathematical effort on a missing lattice estimate. The recent mass-scaling and IIC papers already appear in the predecessor's frontier note; rediscovering them does not justify presenting a new research advance.

## Version check

The following version histories were inspected directly on arXiv. None exposed a later replacement than the one already relevant to the inherited record.

| Primary record | Current version displayed | Scope relevant here |
| --- | --- | --- |
| [Duminil-Copin–Panis, 2404.05700](https://arxiv.org/abs/2404.05700) | v2, 2025-01-10 | Theorem 1.5 gives $\eta\leq1/2$ in dimension three **if the exponent exists**; Theorem 1.8 gives critical bubble divergence in dimensions three and four. |
| [Panis, 2406.15243](https://arxiv.org/abs/2406.15243) | v2, 2025-11-27 | The IIC construction includes dimension three; the susceptibility asymptotic in the abstract requires dimension greater than four. |
| [van Engelenburg–Garban–Panis–Severo, 2510.23423](https://arxiv.org/abs/2510.23423) | v2, 2025-12-16 | The added Theorem 1.14 extends a double-current one-arm result to dimension four, not three. |
| [Duminil-Copin–Markar–Panis–Slade, 2605.21438](https://arxiv.org/abs/2605.21438) | v2, 2026-05-21 | Its abstract framework allows dimensions greater than two, but the listed model applications are above their upper critical dimensions. |
| [Panis, 2608.24868](https://arxiv.org/abs/2608.24868) | v1, 2026-08-25 | Theorems 1.1 and 1.2 concern dimensions greater than four and equal to four, respectively. |
| [Camia–Jiang–Newman, 2207.12247](https://arxiv.org/abs/2207.12247) | v2, 2023-03-07 | The inspected version history does not provide a repaired proof of the qualified monotonicity input. |
| [Borgnia–Chung–Shapiro, 2609.25348](https://arxiv.org/abs/2609.25348) | v1, 2026-09-21 | Theorem 1.1 concerns the planar subcritical model; Appendix A is the inherited source correction. |

The first row was independently checked by the exponent-search subagent against the primary statement. For the other rows, this table records version and scope checks, not complete new proof audits. The third row concerns the source abstract's explicit statement about the new theorem; it does not re-prove Theorem 1.14.

In particular, [Panis's August 2026 introduction and result statement](https://arxiv.org/html/2608.24868v1#S1.SS2) continue to distinguish three-dimensional predictions from the proved higher-dimensional results. Proposition 3.11 is dimension independent enough to apply to three-dimensional subgraphs, but it is an **upper**, one-sided coupling derivative estimate for a backbone kernel. This does not supply the positive macroscopic thermal response that the inherited non-Gaussianity route lacks. The predecessor has already studied that distinction and its power-counting obstruction.

## Geometric input

One source gives a useful calibration for a proposed boundary-magnetization route. In [2510.23423v2, Theorem 1.12](https://arxiv.org/html/2510.23423v2#S1.Thmthm12), existence of the three-dimensional two-point exponent is assumed, and the conclusion is the infinite-volume FK lower bound $\phi_{\beta_c}[0\leftrightarrow\partial\Lambda_n]\geq n^{-5/4+o(1)}$. The paragraph immediately after the theorem says that a polynomial **upper** bound for either the infinite-volume or wired-box three-dimensional one-arm probability remains open. The unconditional wired lower bound $c/n$ is Theorem 1.1. None supplies a polynomial boundary-magnetization upper bound, strict $\eta>0$, or a non-Gaussian field. These exact statements were checked by both source agents; the full proof was not reaudited.

A newly screened source, [Gunaratnam–Krachun–Panagiotis–Panis–Severo, 2608.18045v1](https://arxiv.org/html/2608.18045v1), submitted 2026-08-18, proves a strong macroscopic cluster statement, but its temperature quantifier matters. Theorem 1.5 treats every **fixed** $\beta>\beta_c$, in dimensions at least two, for an admissible single-site measure (Definition 1.1: even, super-Gaussian and nontrivial). The probability of local uniqueness of a macroscopic component tends to one uniformly over its boundary condition. The strict supercritical hypothesis excludes the target's critical state; the theorem does not give a quantitative critical transfer. It should not be used as a critical current-meeting estimate.

## September source

Two additional September records were screened because their titles or abstracts could otherwise be mistaken for a solution input.

* [Beretta–Codello, *Functional Dimensional Regularization*, 2609.25238v1](https://arxiv.org/abs/2609.25238v1), submitted 2026-09-21: the abstract explicitly places its three-dimensional exponent estimates in a second-order derivative expansion and its fixed-point analysis in a local-potential approximation. The inspected record supplies no exact nearest-neighbor probability-law convergence theorem. It is not imported as a rigorous exponent input.
* [Jiang–Lang, *Coexistence of infinite clusters for percolation and Ising model on the integer lattice*, 2609.29806v1](https://arxiv.org/abs/2609.29806v1), submitted 2026-09-24: its Ising result is for dimensions at least eight, with plus-spin domination under the minus phase at inverse temperatures below a value slightly above criticality. This does not address the dimension-three critical field. Only its abstract and version record were needed to reject that scope mismatch.

The potentially reusable higher-dimensional paragraph of [Borgnia–Chung–Shapiro, Section 1](https://arxiv.org/html/2609.25348v1#S1) is explicit about its missing input: the block expansion needs small **separately wired block-to-shell correlations** at a correlation-length scale. A critical two-point upper bound alone does not imply this. A matching opposite Lee–Yang-gap bound additionally needs a near-critical susceptibility lower estimate and a critical magnetization upper estimate with compatible exponents. Consequently, its planar theorem cannot be transferred by inserting the dimension-three infrared bound. The predecessor's [Lee–Yang route](../../critical-3d-ising-conformal-limit/work/lee-yang-route.md) already records the absent three-dimensional magnetic response input. This paragraph refines the source's conditions; it does not establish them.

## Source correction

The inherited warning is retained exactly: the constrained auxiliary assertion CJN Proposition 2, equation (43), has a counterexample; that counterexample does not disprove the claimed coupling monotonicity itself. Ordinary alternating Ursell signs are distinct inputs. No new enumeration was run, because the current request discourages redundant verification and no new contrary evidence appeared. The [repair note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cjn-free-response-repair.md) is the relevant source for the finite response bound that avoids the qualified monotonicity.

A bibliographic correction should be preserved when importing Batch 3.3 material: the coauthor of 2404.05700 and author of 2406.15243 and 2608.24868 is **Romain Panis**. Some inherited source JSON files call him Christoforos or Christos Panis. The primary records linked above establish the correct name. This is a metadata error, not a changed mathematical statement; the read-only predecessor was not edited.

## Search boundary

Queries targeted 2025–2026 rigorous non-Gaussianity, susceptibility exponents, anomalous dimensions, current geometry and conformal scaling, followed by direct primary-record checks. A parallel search examined recent Duminil-Copin, Panis and Severo material for a strict non-mean-field susceptibility theorem. Search hits from numerical bootstrap, approximate RG, altered lattices and high-dimensional models were screened for applicability before being considered as premises.

The arXiv latest-first search returned a cached first page whose newest displayed submission was 2026-09-24, despite access on 2026-10-06. That page cannot certify the absence of subsequent submissions. The precise inspected version records are stronger evidence about those individual papers, but still do not establish exhaustive literature coverage. No new mathematical premise should be added to the unit on the basis of this search alone.
