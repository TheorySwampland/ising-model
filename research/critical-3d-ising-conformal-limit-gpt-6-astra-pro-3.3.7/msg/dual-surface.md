# Dual surface route report

Batch 002, Ising 3.3.7. Snapshot `3af321246c5c24f3961748deda8c5d8b2675df69`. Full proof and source scope: [work/dual-surface.md](../work/dual-surface.md). No remote mutation or commit was performed by this collaborator.

## Result

The independent topological/gauge candidate produced an exact finite free-boundary dictionary and two concrete safeguards.

1. **Spin source is a monopole defect.** For the primal chain complex, gauge variables sit on primal faces and have curvature \(q=\partial_2\eta\). At \(e^{-2K_e}=\tanh\beta_e\), free Ising spin correlations are \(Z_G[\gamma]/Z_G[0]\), with \(\partial_1\gamma=A\), when \(H_1=0\). Nonzero \(H_1\) requires the explicit sector sum in (D12). Bond-sign frustrations correspond to relative-cycle Wilson characters, closed dual walks only after the stated exterior-vertex completion. For nonzero \(H_1\), the character must include \((-1)^{\langle J,h\rangle}\) in sector \(h\), as in (D15a). Boundary interactions remain the exact incidence action, including truncation.
2. **Annular flat-sector counting cancels.** The \(2^{\dim\ker\partial_2}\) multiplicity occurs in every source numerator and denominator. Its decomposition into local gauge transformations and \(H_2\) classes has no effect on the spin ratios. Removing only the central open three-cell from the \([0,3]^3\) box changes \(b_2\) from 0 to 1 while leaving the graph, dual action, and total multiplicity identical.
3. **Curvature association is false on a genuine cubic graph.** In the homogeneous free cube, let \(q_1,q_2,q_3\) be the incident flux occupations at a corner. Bianchi parity makes the increasing events \(q_1q_2=1\) and \(q_3=1\) disjoint. With
   \[
   a=\frac{u^4(1+u^2)(1+3u^2)}{1+6u^4+16u^6+9u^8},
   \quad u=\tanh\beta,
   \]
   their covariance is \(-2a^2<0\) for every \(\beta>0\), including the finite cube at \(\beta_c\). Single incident-edge covariances remain positive, so pairwise checks do not establish association.

## Verification and limitation

Wegner's own explicit derivation, arXiv:1411.5815v1 Sections 3, 4.2 and 7.1, was inspected. The finite-chain proofs are self-contained. The nearest peer cycle-syndrome comparison was read and concerns a distinct observation law; no general novelty claim is made.

The [exact checker](../check/dual_surface.py) and its [result](../check/dual_surface.json) verify all 128 cube source cosets, 64 gauge configurations, all 256 spin-source moments at rational \(u=1/5\), the negative event covariance, and the filled/cavity homology ranks. All checks passed.

Independent review by `zero_spectrum` corrected the extended Wilson dictionary: the original draft omitted the explicit homology-sector sign in its final character expression and called the uncompleted finite-boundary chain a loop. Both are now repaired in (D15)–(D15a), with a four-edge square witness showing that the omitted sign would incorrectly replace \((1-u^4)/(1+u^4)\) by one. The annular discussion now distinguishes general flat-sensitive characters from the surface-boundary characters in (D15), which annihilate every flat shift. No uncorrected Wilson identity is used for the general \(H_1\) case.

The original infinite-volume source ratios pass through the prescribed free-box exhaustion for each fixed defect string. This does not provide the uniform long-string estimate needed for the continuum spin field. The remaining target is the weighted monopole-fusion expression (D26), whose positive macroscopic lower bound would establish a connected four-point contribution. Topological multiplicities, path independence at fixed endpoints, and general FKG do not supply it. No claim of an original-model scaling theorem follows from this batch.
