# Independent review of the complete surrounding-shell phase transfer

Unit **Ising 3.3.10**, batch 08. Reviewer: root / Lacia.
Author reviewed: /root/shell_phase. Date: 2026-10-09 UTC.
Manuscript: [conformal-shell-phase.md](conformal-shell-phase.md),
SH1–SH24, all proofs, the dipole extension and all scope paragraphs.

**Verdict: PASS, no required mathematical correction.**
The reviewer proposed the six-cap research direction and the expected
coefficient budget. The author constructed and checked the actual
partition, endpoint geometry, corrected-stencil estimates and the
direct original-phase interface. The review is a nonauthor independent
derivation check, not a blind review.

## 1. The input is exactly the original tensor and original OS form

The tensor entries, staggered centers and off-diagonal factor two agree
with CW1. The diagonal coefficients must have zero trace at each
vertex. DO24 applies to this entire object with arbitrary finite
profiles and a position-uniform coordinate-plane constant.
It is not a scalar-trace estimate.

The reviewer re-read the actual DO24–DO26 and RT12–RT13 interfaces.
RT13 really does control both \(\Psi-\Xi\) and \(\Phi-\Xi\) in every
fixed \(L^p\), including the rough odd mask, without (M).
Thus the second difference used in SH20 is already a valid original-law
input. Nothing relies on an OS contraction for \(\Pi\).

## 2. Corrected SCT stencil, support and scalar error

Writing the strain at its own center gives exactly
\[
 e^a_{ij}=\tfrac12(D_{a,i}u_j+D_{a,j}u_i).
\]
This is the actual plaquette formula; no coefficient has been moved
to a common vertex. For \(K_p(z)=2(p\cdot z)z-|z|^2p\),
\(\partial_i^2K_{p,i}=2p_i\), so the fourth-order correction is a
constant vector in the interior. Hence \(F_R^a=0\) exactly wherever
all half-step inputs lie in the SCT region.

The support enlargement by \(a/2\), the order
\(|p|R^{1-|\alpha|}\), and the difference
\(|p|a^2R^{-1-|\alpha|}\) in SH10 follow directly.
The diagonal centered-difference correction cancels the \(a^2\) error,
leaving the scalar error \(|p|a^4R^{-3}\).
Counting \(O((R/a)^3)\) sites gives the deterministic \(O(|p|a)\)
trace error. Applying the actual D11 to the tracefree difference gives
the squared bound \(O(|p|^2aR)\), as in SH12.
No unproved scalar covariance or OS bound appears.

## 3. Smooth caps and complete support separation

The denominator in SH14 has a strictly positive minimum on the sphere,
since some \(|n_i|\ge1/\sqrt3>1/3\). Every cap is smooth and supported
where its signed coordinate is at least \(|z|/3\).
The same mask multiplies all three diagonal entries at a vertex,
preserving their pointwise trace. Exact partition of the coefficient
array proves the first part of SH16.

Both terms in the derivative of the cap profile cost \(O(|p|)\).
A lattice difference therefore costs \(O(|p|a)\), and the full
zero-extended support count gives
\(\mathscr D\le C|p|^2a^{-1}R^3\).
The proof uses smooth masks, so it has no uncounted angular jump term.

For the plane nearest \(R/4\), the stress endpoints lie at signed
coordinate at least \(R/3-7a/6\). Their gap is at least
\(R/12-5a/3\ge R/15\) under \(a\le R/100\).
The central probe, including the extra NN collar of \(\Psi\), lies
on the other side because \(r_0+a\le R/12\). Its gap is at least
\(R/6-a/2>R/15\).
This checks full spin supports rather than only coefficient centers.
Coordinate site reflections preserve the checkerboard, though the
proof uses only the original \(\mu\) OS theorem.

## 4. Six separate OS inequalities are used correctly

For each cap, reflect the stress into the probe half-space and apply
OS Cauchy–Schwarz in that cap's own coordinate OS space.
Ordinary Cauchy–Schwarz bounds the probe OS norm by its \(L^2(\mu)\)
norm. Reflection preserves the trace and the coefficient Dirichlet
sum, with the correct signs for shear components.

Only the resulting six scalar inequalities are added. No inner product
between different reflection spaces is formed.
This proves SH18 with
\[
 C|p|a^{-1/2}R^{3/2}\|A_a\|_2 .
\]
Applied to a full bounded phase this bound diverges at fixed \(R\);
the manuscript explicitly retains that limitation.

Applied instead to the actual source-field differences, RT13 supplies
the extra \(|b_a|a^{-3/2}\), proving SH19 and SH20.
The direct \(\Phi\)-comparison is legitimate even though \(\Phi\)
is not odd-measurable. Odd measurability of \(H\) is needed only for
the last projected \(\nu\)-expectation. General central original-spin
records are permitted in the unprojected comparison.

## 5. Fixed products and cutoff limits

For a fixed \(n\), telescoping the product and applying Hölder with
\(2n\) gives exactly one small field difference and bounded moments
for the other factors. This is where (M) is used; the characteristic
bounds do not use it.

SH12 combined with the phase/product estimate gives SH22.
For every fixed \(R\), both errors tend to zero in the target range.
Therefore the two iterated signed-shell vanishing conditions are
equivalent. This step does not require or assert a uniform cutoff
rate for the unknown shell response.

For \(R(a)=a^{-\kappa}\), the comparison powers are
\[
 a^{1-\Delta-3\kappa/2},\qquad
 a^{(1-\kappa)/2}.
\]
Both vanish for \(0<\kappa<2(1-\Delta)/3\).
This is a joint window only for the proved comparison, not for
the full Ward insertion or the unproved physical shell.
The compact safe-tube application retains one common probe ball.

The stated dipole profile has the same support, size, derivative and
pointwise trace properties, so the same partition argument applies.
It is not identified with the cutoff strain; its continuum charge
interpretation still depends on the earlier Ward hypotheses.

## 6. Adopted conclusion and remaining gap

This proof closes the previous **single-plane geometry restriction**
for transfer of a complete surrounding SCT shell to the original odd
linear field. It also supplies a direct original-field transfer on this
strictly separated geometry.

The signed shell itself, the common nonzero Ward amplitude, general
overlapping raw-stress sources and arbitrary Schwartz tails remain
unestimated. Applying the direct comparison cannot delete the
Bernoulli/Gaussian factors in a different overlapping Ward identity.

The reviewer read the full submitted SH proof, checked the displayed
source-link addition, and reconstructed every geometric and mesh
estimate above. No numerical checker or repetition of an old checker
was needed. The complete original non-Gaussian conformal scaling limit
has not been proved or disproved by these results.
