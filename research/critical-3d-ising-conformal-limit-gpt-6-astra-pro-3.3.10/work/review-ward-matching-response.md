# Independent review of the two-leg Wick and fusion response

Unit Ising 3.3.10, batch 09. Date: 2026-10-09 UTC.  
Reviewer: `/root/shell_cancellation`. Author: `/root/ward_match`.  
Manuscript: [ward-matching-response.md](ward-matching-response.md),
original 636 lines, WM1–WM30 and all unnumbered scope/provenance
paragraphs, then the complete WM31 addition and its adjoining scope.
Original version reviewed: Git blob
`9938152aa84e2c00e06f40b2ca6fae4f2fb65a5c`.
WM31 version reviewed: Git blob
`45778c235dd7a2cd8ead7876758f9acd9ed07f2c`, 691 lines.
Final status/provenance readback: Git blob
`e1ae97ef5265ca174a2da040232b3f767c233050`, 706 lines. The author
reported no mathematical changes after WM31 approval; the reviewer
read the revised opening status and the complete revised provenance
section. The author also read this review and its supplement in full.

**Verdict: PASS, no required mathematical correction.**

The reviewer reconstructed every displayed estimate, actual midpoint
and coefficient, the local-translation witness, and the regularity
threshold. The one-bump premise and the additional Ward/two-point
limit assumptions remain explicit. No result here is adopted as an
unconditional stress construction or a proof of the original problem.

## 1. Collaboration disclosure

Before reading this manuscript, the reviewer independently derived
the two-leg bound \(O(a^5/b_a^2)\), using the old MMS and same-mesh
susceptibility route, and reported it to root. Root then reported
the author's independently obtained matching two-leg conclusion and
split the work: this manuscript retained the two-leg convolution and
fusion witness, while the reviewer's shell branch extended the
different-block partition to all fixed external degrees. No proof was
exchanged before that first report of agreement.

The reviewer finished and froze the shell manuscript before reading
WM. In particular the covariance-of-translated-box proof in WM3–WM5
was first encountered in this review. It is a stronger simplification
than the reviewer's MMS proof: it needs only positivity, lattice
translation invariance and the stated bump variance. The review is a
nonauthor reconstruction with disclosed prior related work, not a
blind review.

## 2. Original-state translated-box argument

For \(N=\lfloor1/a\rfloor\), the physical vertices of
\(I_a=[-N,N]^3\) lie in \([-1,1]^3\), where the assumed bump is at
least one. Since \(G\ge0\), discarding all other terms of the bump
variance proves WM3. A translate by an integer vector has exactly the
same variance in the prescribed original infinite free state.
Ordinary covariance Cauchy–Schwarz and nonnegativity of every summand
then give WM4, uniformly for that translation.

For a prescribed difference \(u\), the multiplicity in the two-box
sum is exactly
\[
\prod_{j=1}^3(2N+1-|u_j-w_j|).
\]
On \(|u-w|_\infty\le N\), each factor is at least
\(N+1\ge1/a\). Positivity permits retention of just these
differences, proving WM5 with precisely \(a^3/b_a^2\). No factor of
\(a^3\), scale change or comparison of physical and lattice volumes
is missing. This argument works for negative \(b_a\) too, because
the covariance statement contains \(b_a^2\).

For the source cube in WM6, a lattice point in its preimage lies at
distance at most \(1/(2a)+1/2\) from an integer nearest the cube
center. If \(a\le1/4\), that is at most \(\lfloor1/a\rfloor\), as
used in the manuscript. WM5 applies uniformly to every such cube,
even when the physical variable \(z\) is not a lattice vertex.
Summing the cube suprema proves WM7 globally in \(z\).

At fixed mesh, bounded \(G\) and Schwartz summability justify every
fixed derivative locally uniformly. The global derivative bound then
uses WM5, rather than differentiation of an unproved bound on the
unsmeared spin covariance. The interpolation sign is correct:
\(G(-u)=G(u)\) and the substitution \(u=x-y\) give
\(F_{a,f}(ax)=\mu[\sigma_x\Phi_a(f)]\) exactly.

The all-space bound is therefore proved from the one given bump at
the same mesh. No MMS inequality, real-space infrared estimate,
continuum rotation or intervening scale is needed. At the target
normalization \(a^3/|b_a|=c^{-1}a^\Delta\), confirming WM8.

## 3. Four-point decomposition and real tensor centers

The tensor in WM9 matches CW1, SH2 and the actual contraction in
the previous batches: diagonal distance-two pairs live at vertices,
and plaquette pairs at \(a(x+(e_i+e_j)/2)\); each off-diagonal
component is counted twice. There is no raw volume multiplier.

The vacuum cancellation is exact. Diagonal means are equal by cubic
symmetry and cancel against the trace at the same vertex.
The off-diagonal mean is zero because a coordinate reflection takes
\(e_i-e_j\) to \(e_i+e_j\). This applies to every allowed finite
array, even without any coefficient derivative bound.

WM12 is precisely the zero-mean four-variable cumulant with two
smeared legs. In particular the stated repeated-spin value
\(C_a(r,r;f,g)=-2F_f(ar)F_g(ar)\) is correct; setting it to zero
would have been erroneous. Fixed-mesh Schwartz summability permits
the passage to WM13 with all repeated labels.

The even function \(R_a(z,h)\) in WM14 has the correct actual
midpoints. A diagonal pair has half-displacement \(ae_i\). At a
plaquette center the positive pair has
\(a(e_i-e_j)/2\), and the negative pair has
\(a(e_i+e_j)/2\), up to a harmless overall sign absorbed by the
evenness in \(h\). No component is moved to a common vertex.

The diagonal projections in WM15 and WM16 preserve the contraction
because the three coefficient entries are tracefree at the same
vertex. They are not an estimate on a scalar trace. Substitution of
the fourth-moment decomposition gives exactly WM17: vacuum, the two
cross pairings, and the connected remainder exhaust the expansion.

## 4. Quantitative Wick removal

For fixed \(z\), exchanging \(h\) and \(-h\) exchanges the two terms
of WM14. Thus its first relative derivative at zero is exactly zero.
Its second derivative is bounded by products of at most two physical
source derivatives. Taylor's integral formula gives WM18.

WM7 makes the product of the two \(C_b^2\) norms at most
\(C\mathfrak M^2a^6/b_a^2\). The extra \(|h|^2=O(a^2)\)
therefore gives \(C\mathfrak M^2a^8/b_a^2\) per tensor entry.
A fixed compact physical support has \(O(a^{-3})\) actual component
centers; their bounded coefficients, the finite component count and
the exact off-diagonal factor yield
\[
|\mathsf W_a|\le C\mathfrak M^2a^5/b_a^2.
\]
This confirms both WM1 and the target exponent \(2\Delta-1>0\).

This controls the complete Wick part of the two-leg response. It
does not bound WM16, and it does not assert that the original field
or its limit is Gaussian. Coefficient smoothness was not used;
bounded arrays with one common compact physical support really are
covered. The assertion remains on the mesh set carrying the bump
premise.

## 5. Nonzero local-translation witness

The source operator in WM21 agrees with the actual CW29/WF17
convention. Integrating the two \(v\cdot\nabla f\) terms by parts
adds \(-\operatorname{div}v\), which combines with
\((3-\Delta)\operatorname{div}v/3\) to give
\(-\Delta\operatorname{div}v/3\). This verifies the sign and
weight of WM24.

For the displayed probes near \(0\) and \(4e_1\), the vector field
equals \(e_1\) on the first support and zero near the second.
Hence \(L_v^\Delta f=\partial_1f\) and
\(L_v^\Delta g=0\). Differentiating the required kernel gives
\[
\partial_{x_1}|x-y|^{-2\Delta}
=-2\Delta(x_1-y_1)|x-y|^{-2\Delta-2},
\]
so the sign in WM25 is negative after integration by parts.
The support bounds imply
\(y_1-x_1\ge15/4\) and \(|x-y|\le17/4\); therefore its explicit
strict lower constant for \(-\mathcal B_v\) is correct. Both bumps
have positive integrals.

The strain lives in the fixed annulus between the constant and zero
parts of the cutoff. It has a positive physical gap from both probe
supports; eventual radius-one lattice endpoint collars preserve the
gap. Its pairing thus tests separated stress–spin response, rather
than an overlapping raw contact.

Under the **additional** target two-point convergence and common
finite nonzero Ward coefficient, WM20 and WM21 force WM22, including
its sign \(-\mathcal B_v/Z_T\). The source test does not establish
either premise, nor the sign or existence of \(Z_T\). The manuscript
keeps that conditional status throughout.

## 6. Fusion lower bound and regularity threshold

The normalizations in WM26 are algebraic:
\(\mathfrak C_a=a^{2\Delta}\widehat{\mathfrak C}_a
=a^3\mathscr K_a\). The same component sums and double counting
remain in WM27. There is no second physical volume hidden in the
bracket.

If the witness pairing has a nonzero limit, its absolute value is
bounded below for sufficiently small meshes. Bounding the signed
contraction by \(2\|\mathcal C(v)\|_\infty\sum|\mathfrak C_a|\)
gives
\(a^3\sum|\widehat{\mathfrak C}_a|\ge ca^{3-2\Delta}\).
There are at most \(Ca^{-3}\) component centers in the fixed compact
set, so the stated supremum lower bound has the same power. Both
WM28 inequalities follow and concern this conditional fusion channel,
not ordinary stress covariance.

For WM29, the value \(U_a(z,0)\) cancels separately at each real
component center. A diagonal trace difference compares three pairs
at one vertex; a plaquette difference compares two pairs at one
plaquette center. The normalization then gives component size
\(O(a^{2\Delta+\gamma})\), and raw summation gives
\(O(a^{2\Delta+\gamma-3})\). It tends to zero precisely when
\(\gamma>3-2\Delta\), as claimed.

Evenness of a uniformly \(C^2\) relative-displacement extension
sets the first relative derivative at zero to zero and gives
\(\gamma=2\). For a uniformly even \(C^{1,\alpha}\) extension,
the integral first-derivative remainder gives \(\gamma=1+\alpha\),
hence the threshold \(\alpha>2-2\Delta\). At equality the estimate
is only order one. No asserted Hölder exponent of the actual Ising
fusion is smuggled into this counting.

The near-diagonal regularity assumption is much stronger than the
target's smoothness at separated points. Excluding that closure is
therefore no contradiction to the target. A nonzero microscopic
fusion pairing also does not on its own imply a non-Gaussian law for
a fixed Schwartz test: exchanging this near-diagonal operation with
the field limit remains an additional issue. These limitations are
correctly retained in the manuscript.

## 7. Reading and adopted scope

The entire submitted WM text was read in two complete ranges, with
no missing output. The reviewer also read the entire one-bump moment
proof and its finite-current pairing argument during this branch;
CW1–CW7 and CW29 were separately checked for the tensor and source
convention. The complete SH proof and review, complete original unit
input, and WF Section 5 had already been read. No new numerical
experiment or old checker was needed for these analytic identities.

The accepted conclusion is the same-mesh Wick bound, the exact
original-spin connected split, and the displayed **conditional**
nonzero fusion and regularity obstruction. The unknown one-bump
budget, common Ward coefficient, signed SCT shell, fixed-Schwartz
non-Gaussian limit and complete original statement remain open.

## 8. Supplemental review of WM31

After the initial review, the author proposed making the exact radial
subtraction explicit, and root authorized the addition. The author
added WM31, and the reviewer asked
that an arbitrary scalar radial term not be assigned an unnecessary
value at zero relative distance. The final addition was then read
in full and independently reconstructed.

The conclusion is **PASS, no further mathematical correction**.
The two diagonal endpoints have physical half-distance \(a\), for
each of the three diagonal directions. Thus their common radial
value is removed by the diagonal trace projection at that vertex.
The positive and negative plaquette pairs both have half-distance
\(a/\sqrt2\), so their common radial value cancels at that actual
plaquette center. These are separate equal-radius cancellations;
they compare neither different physical centers nor the two radius
values \(a\) and \(a/\sqrt2\).

It follows that any finite values of \(S_a\) at the required
positive radii cancel before an absolute estimate is made. They may
be arbitrarily large and may diverge as mesh or radius tends to zero.
Neither \(S_a(z,0)\) nor \(U_a(z,0)\) is required. Only
\(V_a(z,0)\) and its stated common-center relative remainder enter
the regularity estimate. Repeating WM30 for \(V_a\) gives exactly
the same exponent \(2\Delta+\gamma-3\), with constants independent
of the magnitude or radial regularity of \(S_a\).

The uniformly even \(C^2\) and \(C^{1,\alpha}\) corollaries therefore
need regularity only of the anisotropic remainder. This does not
prove that any such decomposition or bound exists for Ising, nor
identify a thermal operator or a preferred radial subtraction. The
conditional witness still forces a nonzero signed anisotropic
fusion channel if its separate Ward and two-point premises hold.
