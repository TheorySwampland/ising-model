# Batch 02

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch follows the published [bounded-source and collar batch](https://github.com/TheorySwampland/ising-model/commit/b8490728fd7e6368fde0f9ba0a750b19ee18b92c). It resolves two concrete calibration questions while retaining the complete original target as unresolved.

## Complete odd source cut

The first energy example had a two-source/two-source cut. The new [one-source/three-source calculation](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/odd-cut-energy.md) instead uses the exact source partition of the original collar, with a complete cut that avoids the sources on a finite induced cubic graph. A square core has four source arms of any fixed positive length, and the two edges adjacent to the first core vertex form the cut. All baseline couplings may equal the original \(\beta_c\).

At complete positive parity, the original clock source insertion satisfies
\[
\mathbb E(X\mid p=+,E_B=4)
=-\frac H6\tanh(2K)<0.
\]
The layer remains negative after conditioning on \(|E_B|=4\). The full conditional source kernel stays positive because the positive energy-8 contribution exceeds the negative energy-4 contribution by an explicitly calculated factor. Both layer weights and source numerators are tabulated with their actual conditional normalization.

The original unnormalized source amplitude, as a function of the common physical cut coupling, has strictly negative logarithmic curvature. This excludes a parameter-independent positive physical-energy Laplace representation on any open interval. It does not negate the exact energy decoder for the positive lift or a positive representation in a different integer counting variable.

The [nonparticipant review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/odd-cut-energy-review.md) independently reconstructs the microscopic orbit calculation and full amplitude. The dedicated check retains 4,096 original core configurations, all parity sectors and the complete integer/Laurent identities. The critical-lattice caveats remain explicit: the graph omits surrounding bonds, the sources are points, the cut has two edges, and the observed finite parity event has no established macroscopic source frequency.

## Physical common even mode

The [free-chain calculation](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/physical-even-mode-calibration.md) uses all \(N\) source weights equal to one on the original zero-field path at fixed coupling \(J>0\), with \(t=\tanh J\). It proves
\[
N\operatorname{Var}(m_N)\to\frac{4t^2}{1-t^2},\qquad
N\delta_N\to\frac{1+4t+t^2}{1-t^2},\qquad
\frac{\operatorname{Var}(f_N)}{\delta_N}
\to\frac{1+4t+9t^2}{1+4t+t^2}.
\]
The actual overlap-edge independence supplies the even variance; the exact two-by-two spin transfer matrix supplies the original fourth cumulant. The source identity from batch 01 then gives the ratio, with all finite source normalization retained.

Taking \(N\to\infty\) first and then \(t\uparrow1\) shows that any constant in an all-graph/all-coupling bound \(\operatorname{Var}f\le K\delta\) must satisfy \(K\ge7/3\). A value of two already fails for fixed \(t>(2+\sqrt{11})/7\) and sufficiently long finite paths. This says nothing about a comparison restricted to the prescribed critical cubic source, and is not an upper bound with constant \(7/3\).

The [nonparticipant review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/physical-even-mode-review.md) reconstructs every moment and the transfer calculation. It checks that the bounded random truncation yields the needed \(o(N)\) variance error, without an unsupported claim of a bounded variance error. No numerical fit is used as proof.

## Continuing question

The useful positive result remains the exact bounded-information physical source of batch 01. Its common even mode cannot simply be dropped, and pointwise physical-energy positivity is not restored by an odd source cut. The next task is a quantitative actual-source response comparison retaining its geometry and compensation.

A broader tree-path identity and a targeted branching recursion are under development in separate files. No unreviewed tree asymptotic is imported into this batch. Concurrent work and other units remain untouched by the publication.
