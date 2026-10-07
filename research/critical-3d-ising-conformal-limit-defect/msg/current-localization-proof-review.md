# Independent review of the localization proof

Research date: 2026-10-08. **The proposed analytical proof passes.** This details the analytical section of the [audit](current-localization-audit.md) and supports the canonical [current-localization theorem](../work/current-localization.md): the argument below proves the localized inequality for five distinct marked vertices in every finite free zero-field Ising ferromagnet with finite nonnegative couplings. No enumeration is used.

Write \(G_{ij}=\langle\sigma_i\sigma_j\rangle\), \(G_B=\langle\prod_{i\in B}\sigma_i\rangle\), and \(\mathbb P^{A,B}\) for two independent currents with sources \(A,B\) on the same graph. Let \(B=\{b,c,d,z\}\), let \(E_5\) be connectivity of all five marked vertices in their union, and let \(Q_B\) be connectivity of all four vertices of \(B\). The verified claim is

\[
T_z:=G_{ab}G_{cd}\mathbb P^{ab,cd}(E_5)
\ge G_{az}G_{bz}G_{cz}G_{dz}.
\]

Initially take all relevant source normalizers positive. If any leg correlation on the right is zero, the inequality is trivial whenever the probability on the left is defined. The denominator-cleared form extends to all zero-coupling or disconnected cases by continuity.

## Source monotonicity

[Duminil-Copin, Lis, and Qian, Lemma 3.3, printed page 17](https://www.ihes.fr/~duminil/publi/2021XORII.pdf) states the required comparison. Its extension to arbitrary finite nonnegative edge couplings follows directly from the following argument, so the paper's global critical square-lattice convention imposes no restriction here.

Fix \(A\subseteq V_0\), and explore the union \(C\) of all double-current components meeting a set \(U\). On \(U\not\leftrightarrow V_0\), the explored set avoids \(A\). For each fixed such \(C\), factor the current weights over \(C\), its complement, and the forced-zero crossing edges. The internal factor and both second-current factors are identical for first-current sources \(A\) and \(\varnothing\). The ratio of the two probabilities for this \(C\), when its denominator is nonzero, is exactly

\[
\frac{Z_A(G\setminus C)/Z_\varnothing(G\setminus C)}
     {Z_A(G)/Z_\varnothing(G)}
=\frac{\langle\sigma_A\rangle_{G\setminus C}}
        {\langle\sigma_A\rangle_G}
\le1.
\]

The inequality is GKS monotonicity under adding the deleted nonnegative couplings, with deleted vertices initially independent. Equivalently use the undivided inequality when a particular factor vanishes. Sum over \(C\) avoiding \(V_0\) and take complements to obtain

\[
\mathbb P^{A,B}(U\leftrightarrow V_0)
\ge\mathbb P^{\varnothing,B}(U\leftrightarrow V_0).
\]

No disjointness between \(A\) and \(B\) is required.

## Switching and parity

On \(E_5\), switch the sources \(b,z\) between the two currents. The total current and the event are unchanged, and the source pair becomes \((az,B)\). Since an \(az\)-current connects \(a\) to \(z\), the event \(E_5\) under this new law is exactly \(Q_B\). Hence

\[
T_z=G_{az}G_B\,\mathbb P^{az,B}(Q_B).
\]

For each \(i\in\{b,c,d\}\), apply the preceding monotonicity with \(A=V_0=\{a,z\}\), \(U=\{i\}\). Under the added-source law, \(i\leftrightarrow V_0\) is equivalent to \(i\leftrightarrow z\); under the base law, its event contains \(i\leftrightarrow z\). Therefore

\[
p_i^{az}:=\mathbb P^{az,B}(i\leftrightarrow z)
\ge p_i^0:=\mathbb P^{\varnothing,B}(i\leftrightarrow z).
\]

Every union component contains an even number of sources of the second current. Thus the component of \(z\) contains exactly one or three of \(b,c,d\), under both laws. Pointwise, and then in expectation,

\[
\sum_{i=b,c,d}\mathbf1_{\{i\leftrightarrow z\}}
=1+2\mathbf1_{Q_B},
\qquad
\mathbb P^{az,B}(Q_B)\ge\mathbb P^{\varnothing,B}(Q_B).
\]

The source overlap at \(z\) causes no difficulty: this parity statement uses the second current separately, not the total source set.

For the base law, switching gives \(G_{iz}G_{B\setminus\{i,z\}}=G_Bp_i^0\). Summing the three choices of \(i\) and using the same parity identity yields

\[
G_B\mathbb P^{\varnothing,B}(Q_B)
=-\frac12U_4(b,c,d,z).
\]

All normalization factors and the factor \(1/2\) therefore agree.

## Rooted GHS

Condition on \(\sigma_z=+1\). The remaining spins form a ferromagnet with nonnegative fields \(h_i=K_{iz}\). Zero-field spin-flip symmetry identifies the conditional one-, two-, and three-spin moments as \(G_{iz}\), \(G_{ij}\), and \(G_B\), respectively. The GHS third cumulant inequality for the distinct spins \(b,c,d\), in the finite nonnegative-field form of [Lebowitz (1974), equation (1.8)](https://doi.org/10.1007/BF01646608), is consequently

\[
0\ge\kappa_3(\sigma_b,\sigma_c,\sigma_d\mid\sigma_z=+1)
=U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}.
\]

Combining the checked steps proves the stronger intermediate bound and the claimed product bound:

\[
T_z
\ge-\frac12G_{az}U_4(b,c,d,z)
\ge G_{az}G_{bz}G_{cz}G_{dz}.
\]

The proof has no lattice, dimension, planarity, criticality, translation-invariance, or homogeneous-coupling requirement. This review covers five distinct marked vertices; coincident insertions require their own formulation. No claim about a many-pivot inverse-bubble inequality follows merely from this review.
