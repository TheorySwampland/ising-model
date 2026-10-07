# Review of the normalized four-replica interface

Research date: 2026-10-08. Reviewer: `finite_audit`. The [interface note](energy-four-replica-interface.md) passes its stated algebraic scope. Its proposed general inequalities remain unproved; this review does not promote any of them to a theorem.

## FK expansion

The reviewer checked the expansion directly from the spin sum. At an occupied edge, \(1+\eta_e\sigma_i\sigma_j\) equals twice the indicator of the required relative sign. A balanced occupied graph \(H\) therefore has \(2^{k(H)}\) compatible spin assignments and edge multiplier \(2^{|H|}\). Dividing by \(2^{|V|}\) gives exactly \(2^{|H|-|V|+k(H)}\), including isolated vertices. The source sum is zero when a component contains an odd number of sources; otherwise its sign is the product of the component gauge at the sources. Root-gauge independence follows from that evenness condition.

The physical partition prefactor \(2^{|V|}e^{-\sum J_e}\) is correct because each edge Boltzmann weight is

\[
e^{\eta_eJ_e\sigma_i\sigma_j}
=e^{-J_e}\bigl[1+u_e(1+\eta_e\sigma_i\sigma_j)\bigr],
\qquad u_e=(e^{2J_e}-1)/2.
\]

All denominators remain strictly positive at zero and finite couplings. The two pointwise polynomial inequalities are exactly equivalent to the coefficient-one covariance bound after dividing by the squared signed and positive vacuum factors. Their grouped four-color coefficient formula has the correct placement of both balancedness indicators and every source-parity character. Coefficientwise nonnegativity is explicitly a stronger sufficient condition, not an equivalent restatement. The negative fixed-coloring example on two disconnected edges is correct and demonstrates why any proposed injection must group colorings.

## Ursell and local measure

The implication from \(|U_\kappa|\le-U_J\) to the coefficient-two energy bound is valid:

\[
|\operatorname{Cov}_\kappa|\le|U_\kappa|+S_J,
\qquad
0\le-U_J=S_J-\operatorname{Cov}_J\le S_J.
\]

It uses raw two-point domination and ordinary ferromagnetic GKS/Lebowitz inequalities. Independence and cumulant multilinearity also give the stated paired-field cumulant \([U_J+(-1)^mU_\kappa]/16\).

The Hadamard matrix is orthogonal and its fourth row has the intended sign reversal. Its local support is half the uniform law on the eight axial points \(\pm2e_i\), and half the uniform law on the eight unit-cube points with coordinate product positive. This checks both nonnegative raw monomial moments and the identity \(\mathbb E[a_xb_yc_uD_v]=-U_\kappa/4\). For \(M=abcD\), the cube half gives \(M=1\), while the axis half gives \(M=0\); hence

\[
\mathbb EM=\tfrac12,
\quad
\mathbb Ea^{2r}=\tfrac12+2^{2r-3},
\quad
\mathbb E[Ma^{2r}]=\tfrac12.
\]

Their covariance is \(1/4-2^{2r-4}\), in particular \(-3/4\) at \(r=2\). This is a genuine failure of a naive local Ginibre premise. The note correctly does not call it an Ising counterexample: an isolated coordinate tilt is not an admissible four-replica diagonal interaction, and a source-free one-boundary gadget has constant trace in each original Ising replica.

## Current normalization

The two-current identity \(U_\kappa=-2I_\kappa/z_\kappa^2\) is an algebraic switching identity. Its signed version is justified without a signed probability measure. For \(\kappa=\eta J\), each signed summand is its positive counterpart multiplied by \(\chi_\eta(n_1+n_2)\). Therefore, when \(I_J>0\),

\[
\frac{|U_\kappa|}{-U_J}
=\left|\mathbb E_{\nu_J^{\rm conn}}\chi_\eta\right|
\left(\frac{z_J}{z_\kappa}\right)^2.
\]

This proves the exact equivalence with the proposed phase bound by \((z_\kappa/z_J)^2\). When \(I_J=0\), absolute domination of the unnormalized sum makes \(I_\kappa=0\), so the separately stated zero case is valid. Direct absolute values retain the inverse squared disorder ratio; the four-replica raw-moment expansion retains the inverse fourth power. Neither removes the missing normalization.

The primary current identity was checked directly. The Camia–Jiang–Newman monotonicity statement was checked for its stated ferromagnetic scope, not certified through a complete proof audit. Subsequent evidence prompted the [separate auxiliary-assertion audit](cjn-source-qualification.md), which confirms a counterexample to Proposition 2(43) and leaves the main monotonicity unadopted here without claiming it false. None of the reviewed interface algebra uses that monotonicity or a signed extension of it. No computation or source-sign scan was required for this review.
