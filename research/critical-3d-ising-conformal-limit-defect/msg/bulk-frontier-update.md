# Bulk frontier update

Date: 2026-10-08. Baseline inspected: clean `ab27177`, including [the earlier literature audit](bulk-nongaussian-literature.md). Three bounded search batches targeting 2025–2026 primary results found no theorem establishing the prescribed three-dimensional non-Gaussian limit, exponent, full-mesh uniqueness, or a uniform four-separated-source collision lower bound. This is a search result, not a proof of absence. Earlier source checks were reused.

## New source interface

[Van Engelenburg–Heeney–Lis, arXiv:2609.01362v1](https://arxiv.org/html/2609.01362v1), dated 1 September 2026, gives double cluster swapping: the joint FK representation of two Ginibre-rotated replicas. Definition 4 and Proposition 5 apply on finite ferromagnetic graphs; Definition 3 includes Ising in the potential class of Proposition 6. The latter proves FKG for `(ξ⁺, −ξ⁻, ω⁺, −ω⁻)`. Thus the two colors are negatively associated. Equations (22)–(24) recover the Lebowitz inequality. Neither its Pfaffian theorem nor its sharpness theorem supplies a three-dimensional critical scaling estimate.

The Ising specialization was already proved in [Alcalde López–Heeney–Lis, arXiv:2602.05886v1](https://arxiv.org/html/2602.05886v1), Proposition 3.1, using Definition 2.19 with Ashkin–Teller coupling `U=0`. Its finite-graph correlation inequality requires no planarity; its continuum GFF coupling does require a planar domain. Free boundary is the choice `V⁺=∅`. The FKG assertion is for the pair with reversed ordering of the second color, not for their union. This distinction prevents importing ordinary FK arguments without checking the event's monotonicity.

## Four-point calculation

Here is an elementary zero-field normalization check, not a new inequality. In a finite free ferromagnetic Ising graph, sample independent replicas `σ, σ′` and put

\[
\varphi_x^\pm=(\sigma_x\pm\sigma'_x)/2,\qquad
\xi_x^\pm=|\varphi_x^\pm|,\qquad
A_{xy}^{\pm}=\xi_x^\pm\xi_y^\pm
\mathbf1\{x\leftrightarrow y\text{ in }\omega^\pm\}.
\]

Conditional cluster-sign symmetry and replica independence give

\[
\mathbb EA_{xy}^\pm=G_{xy}/2,\qquad
\mathbb E[A_{xy}^+A_{zw}^-]
=\frac18\bigl(G_{xyzw}+G_{xy}G_{zw}-G_{xz}G_{yw}-G_{xw}G_{yz}\bigr).
\]

The second equality follows by expanding the four factors of `φ`; the two four-spin terms and six two-pair terms are the only surviving replica expectations. Subtracting the product of means yields

\[
U_4(x,y,z,w)=8\operatorname{Cov}(A_{xy}^+,A_{zw}^-).
\tag{1}
\]

For nonnegative finitely supported weights, absorb the field multiplier into `w_j`, set `M_j=∑_x w_j(x)σ_x`, `C_{ij}=E[M_iM_j]`, and

\[
Q_{ij}^{\pm}=\sum_{x,y}w_i(x)w_j(y)A_{xy}^{\pm}.
\]

Linearity gives the exact separated-leg interface, whenever `C_{12}C_{34}>0`,

\[
\boxed{
\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=1-\frac{\mathbb E[Q_{12}^+Q_{34}^-]}
{\mathbb EQ_{12}^+\,\mathbb EQ_{34}^-}.
}
\tag{2}
\]

Reflection-paired smooth weights need no special modification. These are finite-volume identities; no convergence of a nonlocal percolation event is asserted. Thermodynamic cumulants can instead be taken through the spin-polynomial side.

## Remaining estimate

The new usable tool is negative association under a joint measure that does not depend on the external source tuple. It proves that the right side of (2) is nonnegative. Proving it stays above a positive constant as the mesh vanishes remains an additional quantitative theorem, equivalent to the weighted current-collision gap in the earlier audit. The Ising exclusion `ξ_x⁺ξ_x⁻=0` is microscopic and supplies no uniform macroscopic deficit by itself. FKG also requires the ferromagnetic baseline, so it cannot be applied directly after inserting a frustrated twist sheet.

An independent algebra review confirmed the factor `8`, the finite free zero-field hypothesis, and the direction of the FKG implication. No numerical test was needed.

The research lead separately inspected the September primary source's Ising inclusion in Definition 3 and the exact statements of Propositions 5–6, together with the February source's Proposition 3.1. The original joint measures and reversed second-color order match the interface stated here. Independent expansion of the two rotated plus spins and two rotated minus spins verifies (1), and weighted summation verifies (2). This check supplies no quantitative lower deficit beyond the cited sign inequality.

No source in this update changes the recorded limitations concerning dimension four, shared endpoints, periodic near-critical limits, or nonquantitative three-dimensional mixing. No canonical result, navigation, or commit was changed.
