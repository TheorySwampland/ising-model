# Batch 02: local improvement obstruction and a four-point certificate

Date: 2026-10-07. Original target: [the complete fixed Ising proposition](../input/problem.md). Status: two proved statements with different scopes. The finite-range fluctuation result is unconditional for the stated finite-temperature lattice state; the non-Gaussian certificate requires explicitly identified continuum Hilbert and mixed-response inputs. The original full conformal scaling-limit problem remains open in this unit.

## 1. The raw-stress obstruction survives local derivative improvements

The first batch treated arbitrary signed nearest-neighbor bond sums. The new proof covers every collected finite-range pair observable

\[
S_a=\sum_{\{x,y\}}c^a_{xy}\sigma_x\sigma_y,
\qquad |x-y|_1\le R,\quad |c^a_{xy}|\le C,
\]

with fixed \(R,C\). Write \(W_a=\sum(c^a_{xy})^2\), after combining all occurrences of the same unordered pair. Explicit constants give

\[
|\mathbb E e^{itS_a}|
\le\exp\left[-\frac{2e^{-24\beta}t^2}{\pi^2q_R}W_a\right],
\qquad |t|\le\frac{\pi}{2C(1+2N_R)},
\]

where \(N_R=|B_R|-1\) and \(q_R=1+2|B_R|N_R\). Thus \(W_a\to\infty\) rules out any tight subsequence after deterministic centering. This includes the finite-range shear probes introduced in the first batch.

The proof selects well-separated pairs by coloring a finite conflict graph. After conditioning on all other spins, the selected blocks are independent, and finite energy leaves a uniformly nonzero quadratic component in every retained two-spin block. An independent-copy characteristic-function estimate, rather than variance alone, proves non-tightness.

The stronger statement concerns an arbitrary exterior observable. If at least a constant times \(a^{-3}\) nonzero pairs lie inside a fixed physical region \(U_0\), any real random addition depending only on spins outside \(U_0\) becomes a constant phase under the same conditioning and cannot repair tightness. No amplitude or independence assumption on that addition is needed.

Now take a smooth tensor source constant on \(U\), with \(U_0\Subset U\), and a local improvement

\[
J_a=\lambda_a\sum_{x,i,j}h_{ij}(ax)
\left(D_iD_j-\delta_{ij}\sum_kD_k^2\right)L_a(x).
\]

Assume only that the support radius \(\ell_a\) of \(L_a(x)\) satisfies \(a\ell_a\to0\). Exact summation by parts transfers both differences to the source. Their coefficients vanish identically in its constant region, so \(J_a\) eventually depends only on spins outside \(U_0\). The exterior-observable theorem applies for arbitrary \(\lambda_a\), even if those coefficients diverge.

This excludes a particular raw probability construction. It does not exclude non-derivative mixing that changes the collected bulk coefficients, a coarse-scale observable, or stress defined through contact-renormalized Schwinger insertions. Proof and independent review: [bulk-improvement.md](../work/bulk-improvement.md), [review-bulk-improvement.md](../work/review-bulk-improvement.md).

## 2. A finite bounded response can force a nonzero connected four-point function

Suppose a centered scalar limiting field has the target normalized two-point function

\[
S_2(x,y)=|x-y|^{-2\Delta},\qquad \Delta>\tfrac12.
\]

For an area-normalized real degree-two spherical harmonic \(Y\), the radial pair construction gives a candidate positive Hilbert norm

\[
N(s)=\int Y(n)Y(m)
S_4(n/s,-n/s,sm,-sm)\,d\Omega(n)d\Omega(m).
\]

The theorem assumes that \(N(s)=\|v_s\|^2\) in a positive Hilbert space and that one bounded linear functional satisfies

\[
\|L\|\le M<\infty,\qquad |L(v_s)|\ge c_*s^3,
\qquad c_*>0.
\]

These assumptions must be proved for an Ising application. A correctly Ward-normalized finite-norm conformal stress is one sufficient way to obtain them. A full radial spectrum or interacting OPE expansion is not needed for the abstract implication.

The Wick comparison with the same two-point function can be computed exactly. With \(p=2\Delta\),

\[
N_G(s)=4\pi s^{4\Delta}\int_{-1}^1P_2(z)
(1-2s^2z+s^4)^{-p}\,dz.
\]

Two integrations by parts using Rodrigues' formula yield a positive integral and the explicit bound

\[
0\le N_G(s)\le
\frac{64\pi\Delta(2\Delta+1)}{15}
\frac{s^{4\Delta+4}}{(1-s^2)^{4\Delta+4}}.
\]

Consequently the same projection of the connected four-point function satisfies

\[
\boxed{
\mathcal K_Y(s)\ge
\frac{c_*^2}{M^2}s^6-
\frac{64\pi\Delta(2\Delta+1)}{15}
\frac{s^{4\Delta+4}}{(1-s^2)^{4\Delta+4}}.
}
\]

Since \(4\Delta+4>6\), the right side is positive for sufficiently small \(s\). The manuscript gives an explicit sufficient scale. At \(\Delta=1/2\), the powers coincide and the strict conclusion is unavailable, consistently with the ordinary free scalar.

For the standard continuum stress convention, \(0<C_T<\infty\), a unit traceless polarization \(e\), and its matched harmonic, the Ward three-point structure gives

\[
\lambda_\rho=
-\frac{3\Delta}{8\pi}
2^{3-2\Delta}\rho^3
\sqrt{\frac{8\pi}{15C_T}}\ne0.
\]

This statement uses the additional continuum stress structure and its contact normalization, not merely a cubic lattice tensor or a formal conservation equation. The independent review checked the radial prefactors, the sphere normalization, the Ward coefficient, and the stress polarization. It also gives the exact benchmark \(N_G(s)=8\pi s^7/(1-s^4)\) at \(\Delta=3/4\).

All four points in the norm remain separated for fixed \(s<1\). Off-diagonal continuity therefore turns a nonzero connected projection into a nonzero cumulant of four disjoint smooth tests. Real polarization then gives one \(f\in C_c^\infty\subset\mathcal S\) with \(\kappa_4(\Phi(f))\ne0\), the non-Gaussian condition requested in the original problem. Signed angular weights are essential; positivity of this projection is not a claim about the pointwise sign of the connected function.

Proof and independent review: [stress-gaussian-criterion.md](../work/stress-gaussian-criterion.md), [review-stress-gaussian-criterion.md](../work/review-stress-gaussian-criterion.md).

## 3. A distinction that prevents a false obstruction

The first result concerns ordinary probability tightness of raw Euclidean stress smears. The second uses a positive reflection Hilbert norm, in which bra and ket supports are separated. These norms are different. Contact fluctuations may obstruct the first while disappearing in the reflection quotient. Therefore the raw non-tightness theorem does not invalidate the finite-norm stress route.

Conversely, the finite-norm or bounded-functional condition cannot be removed. The primary-source example of Dütsch and Rehren has a generalized-free-field stress as a singular quadratic form with infinite vacuum fluctuations. Formal generator action alone does not give the Hilbert vector required by Cauchy–Schwarz. These boundaries, the relevant Osborn–Petkou formulas, and all source versions are recorded in [input/literature.md](../input/literature.md).

## 4. Verification and next concrete estimates

The new finite-range proof was independently read and its exact checker rerun. It verifies an eight-site conditional pair calculation and nonzero summation-by-parts value on a thirteen-cubed periodic lattice, including independence from all twenty-seven chosen interior spins. The four-point proof received an independent analytic derivation of its kernel and constants; no numerical spectrum or critical fit is used.

The next batch develops the bounded-functional criterion directly in the plane-reflection setting of OS and gives a finite-lattice Gram inequality. This should isolate two inputs: a uniformly bounded separated reflection norm for an actual stress candidate, and a nonzero local mixed response with the quadrupole of a spin pair. Neither estimate is established for the critical Ising model by this batch. Fixed-power normalization, full-sequence and all-moment convergence, reconstruction, trace/virial control, and the special-conformal tail estimate remain obligations of the original goal.
