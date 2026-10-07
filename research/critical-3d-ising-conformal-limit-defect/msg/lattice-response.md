# Lattice-response report

The detailed theorem and proof are in [work/lattice-response.md](../work/lattice-response.md). The finite-graph derivation is unconditional; the critical spatial-decay corollary imports the independently reviewed theorem and sources in [work/thermodynamic-limit.md](../work/thermodynamic-limit.md).

## Main result

For two disjoint local bond-flip sets \(A,B\), the four-defect partition-function ratio

\[
\mathcal M_\eta(A,B)
=\log\frac{Z_{\eta^{A\cup B}}Z_\eta}{Z_{\eta^A}Z_{\eta^B}}
\]

is a gauge-invariant connected line-deformation response. When the four lines differ only in two separated neighborhoods, it exactly cancels every additive subtraction built from geometric neighborhoods that meet at most one move. This covers divergent perimeter and local corner terms without first calculating their coefficients.

The exact interpolation identity is

\[
\mathcal M_\eta(A,B)
=\int_{[0,1]^2}\operatorname{Cov}_{J(s,t)}(H_A,H_B)\,ds\,dt,
\quad H_A=-2\sum_{e\in A}K_e\eta_e\sigma_e.
\]

All interpolation magnitudes are at most \(\beta_c\) if the original magnitudes are. Applying the signed-background boundary comparison to each pair of bond observables gives

\[
|\mathcal M_\eta(A,B)|
\leq16\kappa_A\kappa_B\,m_c(r),
\qquad \kappa_A=\sum_{e\in A}K_e,
\]

for endpoint separation greater than \(r\), with the relevant neighborhood inside the finite box or directly in the canonical infinite-volume signed state. Here \(m_c(r)\) is the critical ferromagnetic plus-boundary magnetization at the center of a radius-\(r\) ball; it tends to zero. Thus bounded local shape changes become asymptotically independent, uniformly in the full twist background. Bondwise expansion avoids an unnecessary factor \(|V(A)|\).

## Additional result

* The exact sheet theorem includes charged spin insertions and topology. Equal plaquette fluxes determine the gauge class in a contractible full cubical box; a domain with holes or periodic boundaries needs noncontractible holonomies as well. Charged insertions acquire the explicit vertex gauge factors.
* A single primal-bond flip changes the physical dual line by the boundary of the crossing dual plaquette. A sheet gauge transformation has no line response. A plaquette move disjoint from the old line creates a small loop and is not automatically a shape deformation.
* The mixed response obeys the sharp range-only estimate \(|\mathcal M|\leq2\log[\cosh(\kappa_A+\kappa_B)/\cosh(\kappa_A-\kappa_B)]\). No ferromagnetism is used.
* Signed couplings still give positive Gibbs weights, but neither FKG, the sign of a mixed bond response, nor ordinary reflection positivity follows. The independent frustrated-square calculation agrees with the one in [work/fk-domination.md](../work/fk-domination.md).
* Fixed finite local-deformation ratios have thermodynamic limits even for infinite sheets by the canonical-state theorem. Interpolation identities pass by bounded dominated convergence.

## Research gap

The bound gives \(o(1)\) for fixed local flips at diverging lattice separation. It gives neither a decay exponent nor control of the increasingly many bonds needed to approximate a macroscopic shape deformation. The next meaningful target is convergence of the separated mixed ratio for fixed macroscopic smooth deformations, followed by a justified mixed shape derivative and operator matching.

An elementary plaquette flip can mix with length, corner, and scalar defect contributions. The subsequent [opposite-bulge vector construction](../work/vector-response.md) supplies the precise reflection/gauge action and eliminates scalar contamination. Its continuum matching theorem remains missing. Neither a displacement law \(\langle D_i(z)D_j(w)\rangle=C_D\delta_{ij}|z-w|^{-4}\) nor nonzero \(C_D\) is proved. Even a proved nonzero coefficient would not alone imply bulk non-Gaussianity.

## Review

The finite-graph identities, topology condition, sharp range optimization, and negative-response counterexample were checked by a separate algebraic reviewer. The reviewer also approved the combined note and coefficient \(16\) after the critical estimate was added, conditional on the independently reviewed comparison theorem; the recommended finite-volume collar qualification was incorporated. No Git commit was made by this worker; the parent can integrate both owned files in a natural batch.
