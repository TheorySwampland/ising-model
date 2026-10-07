# Dense allocation handoff

Research date: 2026-10-08. Main derivation: [allocation-dense-model.md](../work/allocation-dense-model.md).

The general odd conditional term obeys

\[
\mathbb E_\nu[A^2/P]\ge b^{\mathsf T}K^{-1}b,
\qquad b_z=\langle M\sigma_z\rangle^2,
\quad K_{uv}=\langle\sigma_u\sigma_v\rangle^2.
\]

This removes the need for a pointwise density comparison in that term. The even correction remains \(\mathbb E_\nu[E^2/P]\). It cannot be omitted: a four-vertex path, with source sum \(M=\sigma_x+\sigma_y\), source-edge \(\tanh J=1/2\), and the two pendant pivot-edge \(\tanh J=49/50\), has \(-\kappa_4(M)=15<2b^{\mathsf T}K^{-1}b\).

An exact finite star has four disjoint source groups \(M_j\), conditional source means \(a_j\sigma_0\), and \(m\) pivot leaves with \(\tanh J=N^{-1/2}\). Its full four-source deficit is \(2\prod_ja_j\), its even numerators vanish, and its allocation certificate equals \(2\prod_ja_j I_B\), where

\[
\frac{m}{N^2+m-1}\le I_B\le\min\{1,m/N^2\}.
\]

Consequently the additive four-leg pivot sum is retained for every \(m\le N^2\), although the original sparse budgets diverge whenever \(m/N\to\infty\). At larger \(m\), the information saturates, ruling out an unrestricted additive bound even with four independently summed source groups and zero even correction.

This is finite-tree calibration with unrestricted degree and varying couplings. It supplies no improved estimate for the nearest-neighbor critical cubic lattice. A dense lattice theorem still needs even-sector control or a different collective mechanism.

The supporting star derivation is [tree-dense-allocation.md](tree-dense-allocation.md). The [independent review](allocation-dense-model-review.md) passed the complete proof and finite constants, with direct replica enumeration as a supplemental check. No commit was made.
