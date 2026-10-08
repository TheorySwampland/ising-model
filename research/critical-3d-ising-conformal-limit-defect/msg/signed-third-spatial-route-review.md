# Historical review of the interior signed response route

**Historical stage, superseded.** This review concerns the earlier interior-margin version of the manuscript. The current [uniform source proof](signed-third-spatial-route.md) removes the margin restriction by a positive-reference bootstrap and uses a uniform dyadic tail. Any boundary limitation below describes only the earlier argument; it is not a limitation of the current theorem. The current full proof has a separate [uniform-theorem review](signed-spatial-third-response-review.md).

Research date: 2026-10-08. **Historical verdict: PASS for the interior theorem, infinite-profile Lipschitz consequence, and interior third pressure derivative.** The normalized comparison, infrared estimate, fixed-order response theorem, and canonical uniqueness were accepted inputs; this audit did not independently reprove them. No numerical scan was run.

## Complex normalization and derivative estimate

For a finite real unit vector \(v\), its real tilt changes each row coupling by at most \(|x|\), so the stipulated interior margin makes all real tilts with \(|x|\le\varepsilon\) admissible. Canonical uniqueness identifies the resulting finite local tilt with the canonical state for that modified field. The uniform variance bound therefore applies under every such real tilt.

Centering the characteristic function in the real tilted state gives the stated denominator modulus at least \(1/2\) for \(|y|\le A^{-1/2}\). Bounded spin products consequently have normalized complex expectations of modulus at most two. The covariance is holomorphic on the required disk and has modulus at most \(2+2^2=6\). No unnormalized comparison is being used.

With \(h=\rho a^{1/5}/8\), every Cauchy circle of radius \(\rho/2\) centered in \([-2h,2h]\) lies strictly within the original disk. The fifth-derivative bound is therefore valid. The stencil weights give the claimed Taylor error \(M_5h^4/18\), and the two contributions are exactly bounded by

\[
12\rho^{-1}a^{4/5},\qquad
\frac5{16}\rho^{-1}a^{4/5}.
\]

Thus the constant 13 is valid. The directional derivative is exactly the finite contraction of the third cumulant, including repeated indices. Duality over all finitely supported real unit vectors gives the asserted infinite-sequence \(\ell^2\) bound.

## Summability and infinite profile

The sequence interpolation constant 5 is valid. If \(L=\|x\|_2\le B\), the cutoff \(M=\lceil(B/L)^{2/3}\rceil\) bounds the interior and exterior contributions by \(\sqrt5 B^{1/3}L^{2/3}\) and \(2B^{1/3}L^{2/3}\), respectively. If \(L>B\), the direct inverse-square sum is below \(5B\). The zero sequence is handled separately. This proves the constants and exponents in (5)–(6).

Write

\[
D_\varepsilon=5B^{1/3}(13/\rho)^{2/3}.
\]

Finite profile interpolation gives the stronger entrywise statement

\[
|C(k')_{ij}-C(k)_{ij}|
\le D_\varepsilon a_{ij}^{8/15}\|k'-k\|_\infty.
\]

For an infinite difference, its finite truncations stay in the same interior box. Local convergence of the coupling fields and the established unique canonical specification identify every limiting covariance with the target state. The entrywise inequality passes to the limit, and its summable row envelope gives the Schur bound. Equivalently, the uniform self-adjoint operator bound passes through finite quadratic forms. Neither argument infers operator-norm convergence merely from local convergence. No square-summability of the profile difference is needed.

## Interior pressure derivative

The pressure consequence is valid, and the uniform double-sum tails can be made explicit. Third-cumulant symmetry and (5) imply, uniformly over the interior class,

\[
\begin{aligned}
&\sum_{\substack{j,l:\max(|j-i|,|l-i|)>R}}|T_{ijl}|\\
&\qquad\le
2D_\varepsilon\sum_{|n|>R}a_{i,i+n}^{8/15}
\le60D_\varepsilon(2K^2)^{8/15}R^{-1/15},
\qquad R\in\mathbb N,\ R\ge1.
\end{aligned}
\]

The first inequality uses a union bound for the two distant coordinates and exchanges those coordinates by cumulant symmetry. Thus (5) gives uniform tightness of the double sum, rather than merely a uniform bound on its total mass. Every fixed cumulant is locally continuous by canonical uniqueness. Their absolutely convergent double sum is therefore continuous in the homogeneous softened parameter on compact subintervals of \((0,1)\).

To justify differentiation under an infinite homogeneous change, first change only finitely many row couplings. The local-tilt derivative formula is exact there. Enlarge the changed interval; local canonical convergence identifies the pointwise integrand, while the displayed uniform double-sum tail permits passage through its sum and parameter integral. This proves

\[
\chi'(t)=2\beta_c\sum_{j,l\in\mathbb Z}T_{0jl}(t).
\]

The previously established identity \(p''(t)=4\beta_c^2\chi(t)\) then yields

\[
\boxed{
p\in C^3((0,1)),\qquad
p'''(t)=8\beta_c^3\sum_{j,l\in\mathbb Z}T_{0jl}(t).
}
\]

For \(t\in[\eta,1-\eta]\), take \(\varepsilon=2\beta_c\eta\), giving \(|p'''(t)|\le8\beta_c^3S_\varepsilon\). No endpoint third derivative follows from the interior estimate, and no bulk field or fidelity conclusion follows from this pressure regularity.

## Conditional boundary lemma

The optional one-sided analytic lemma was also checked independently. This is an abstract conditional statement, not a proof of an additional Ising continuation input. Assume a full complex disk of radius \(\rho\) with \(|f|\le6\), and the sharper real bound \(|f(x)|\le a\le1\) on \([0,\rho]\). For \(h=\rho a^{1/5}/16\), the one-sided stencil

\[
\frac{-25f(0)+48f(h)-36f(2h)+16f(3h)-3f(4h)}{12h}
\]

reproduces the derivative through degree four. Its absolute fifth-order Taylor remainder is at most

\[
\frac{48+36\cdot2^5+16\cdot3^5+3\cdot4^5}{12\cdot5!}M_5h^4
=\frac{17}{3}M_5h^4.
\]

Since \(4h\le\rho/4\), the same Cauchy construction gives \(M_5\le23040/\rho^5\). Consequently,

\[
|f'(0)|\le
\left(\frac{512}{3}+\frac{255}{128}\right)\rho^{-1}a^{4/5}
=\frac{66301}{384}\rho^{-1}a^{4/5}
<173\rho^{-1}a^{4/5}.
\]

The case \(a=0\) follows separately by the identity theorem.

For a real row profile \(|k_j|\le\beta\), fix \(s_j=-\operatorname{sign}(k_j)\), choosing either sign when \(k_j=0\). Every finite real unit direction \(v_j=s_ju_j\), \(u_j\ge0\), remains admissible under \(0\le x\le\beta\). In using this fact for the stencil, its samples must remain in that interval; \(\rho\le\beta\) is sufficient. For the real cumulant vector, split \(s_jT_j\) into its positive and negative parts. The directional bound controls the \(\ell^2\) norm of each part, giving

\[
\|T\|_2\le173\sqrt2\,\rho^{-1}a^{4/5}
<245\rho^{-1}a^{4/5}.
\]

Reality is essential to this two-sign-class argument; the generic complex-vector version does not automatically have the same factor. The missing full complex disk must still be supplied by a separate argument. For precision, the source note's extension criterion should specify a uniform one-sided real interval issuing from zero, rather than an unspecified remote subinterval.
