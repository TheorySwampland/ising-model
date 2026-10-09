# Independent review of the connected SCT shell reduction

**Unit:** Ising 3.3.10, batch 09.  
**Reviewer:** /root/ward_match.  
**Author:** /root/shell_cancellation.  
**Manuscript:** [shell-cancellation-response.md](shell-cancellation-response.md),
all 639 lines of the original frozen version, SC1–SC30 and every
unnumbered argument and scope paragraph.  
**Original version reviewed:** Git blob
0e171fd23bf64741ee7dc4053ddf4f09e6ccec1d.  
**Read baseline:** 96ba7624f113684ccb593facf70e3261f019304d.

**Final verdict: PASS after the scope clarification in §9 below.**
The original displayed SC1–SC30 proofs were accepted without change.
The later SC31 simplification was then reconstructed; its readback
required one sufficiently-small-mesh qualification, also synchronized
with the introductory prose after SC2. The accepted substantive
revision is Git blob e1e9501495ed73c31fa4d40bcf42515eade97a96,
726 lines. No mesh exponent, partition coefficient or theorem
conclusion changed. The original and supplemental review histories
are retained explicitly below.

## 1. Independence and actual scope

The reviewer independently developed the two-physical-leg
\(O(a^5/b_a^2)\) Wick estimate in
[ward-matching-response.md](ward-matching-response.md). Root reported
that the two branches had reached related conclusions, then split
work: WM retained a meshwise translated-box proof and a nonzero
conditional two-leg Ward witness; SC developed the complete fixed
external-degree partition and SCT support/symmetry scope. The reviewer
did not read SC until its author had frozen the manuscript.

This is a nonauthor reconstruction with disclosed related prior
work, not a blind review. In particular, the full one-spin cumulant
bound, labeled-partition counting and actual corrected-shell inversion
below were read and rederived in this review. No simulation, numerical
stress fit or previously run checker serves as evidence.

The accepted limiting result always retains the single positive-bump
premise M0 and the required normalization window. It removes a
specified contribution to the actual Ising response. It neither
proves the fused contribution vanishes nor supplies the common
finite nonzero Ward coefficient.

## 2. Source and one-spin propagation

The reviewer opened the versioned primary article
[H. Duminil-Copin and R. Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)
independently during this review. Its model definition (1.1)–(1.3),
the max-norm convention preceding (1.6), and footnote 1 were read.
The footnote states exactly the axis monotonicity and
\(\ell^1/\ell^\infty\) comparisons used in SC6, for all positive
inverse temperatures in this nearest-neighbor model. Thus the fixed
critical free state is covered. No result about four-dimensional
triviality, a three-dimensional exponent, or the paper's gradient
theorem is used. The original MMS paper was not reread.

The entire owned [bubble manuscript](bubble-from-spin-normalization.md)
was read. Its §§2–3 correctly derive SC7 on the same mesh set:
a positive plateau supplies \(ca^{-3}\) possible first endpoints for
each displacement up to a fixed multiple of \(1/a\). This bounds
one susceptibility scale by \(Ca^3/b_a^2\). Summing the MMS lower
comparison over a cube of radius \(L/3\) gives
\(G(Le_1)\le CL^{-3}\chi(L)\). The annulus from \(L\) to a fixed
multiple of \(L\) is then bounded using axis monotonicity and that
average estimate. This changes a radius at the given mesh; it does
not call on a field bound at another mesh.

For SC8, if \(|q|_\infty\le2L\), the translated cube is contained in
the centered cube of radius \(3L\). Otherwise its points have max norm
at least \(L\); each is bounded by the axial correlation at that
radius. Its \(O(L^3)\) points are paid by the same axial average.
Integer rounding changes constants only. Partitioning an arbitrary
Schwartz source into physical unit cubes therefore proves SC9,
uniformly in the spin position. Absolute and complex sources are
legitimate because the covariance is nonnegative and the absolute
cube-supremum sum is finite.

The translation estimate for the source seminorm in SC3 has constant
eight, not sixty-four: after bounding the supremum on one shifted
cube by the sum of suprema over its intersections, each original cube
is counted at most eight times in the final sum. Integer shifts merely
reindex. The same statement holds for every source derivative.

### Extension from a covariance to one-spin cumulants

The complete [moment-transfer proof](moment-transfer.md), including
its finite-current pairing proof with repeated labels, had been read
in the reviewer's own branch and was retained here as the actual
inequality used. For a moment with one distinguished spin and
\(2k-1\) external field labels, every pairing connects that spin to
exactly one external label. Absolute summation of that leg yields
\[
 |b_a|\sum_yG(x-y)|g_r(ay)|,
\]
which is bounded by SC9. Every remaining pair is an actual covariance
of two nonnegative source fields, bounded by M0 and moment transfer.
This reconstructs every factor in SC13, including signs and
normalization for real or complex sources.

In the finite cumulant expansion SC14, every nonzero moment block
has even size by global spin symmetry. The single block containing
the distinguished spin has a nonempty odd set of external labels,
and contributes exactly one factor \(a^3/|b_a|\) by the preceding
argument. All other blocks are controlled fixed-degree field moments.
The finite partition sum therefore proves SC12 at derivative order
zero. It does not require a general sign theorem for higher cumulants.

The interpolation convention is also correct. At \(z=ax\), reindexing
\[
 b_a\sum_y\sigma_y f_i(ay+ax)
      =b_a\sum_u\sigma_{u-x}f_i(au)
\]
and translating every spin by \(x\) gives the lattice cumulant in SC11.
Continuous derivatives in \(z\) act on the Schwartz sources only.
At fixed mesh those sums and all required derivatives converge
locally uniformly. The finite multilinear derivative expansion,
followed by the same one-spin estimate and the translation-uniform
seminorm bound, proves every fixed derivative order in SC12. A unit
lattice step is a physical step \(ae_i\), so integration of these
derivatives gives the stated factors \(a^m\).

## 3. Bilinear cancellation on the true component grids

The tensor and raw sum SC4–SC5 coincide with CW1 and the previous
SH2–SH3 conventions. A diagonal pair has actual midpoint \(ax\);
each plaquette pair has midpoint \(a(x+s_{ij})\). The off-diagonal
coefficient is counted twice, and there is no volume factor.

The definition of \(\mathcal B_a\) explicitly assigns
\(c[U(y)V(z)+V(y)U(z)]\) to \(c\sigma_y\sigma_z\). This fixes its
normalization, irrespective of alternative conventions for the word
polarization. In particular its two terms will count the two distinct
assignments in SC19 exactly once each.

For a diagonal pair, expansion about its true vertex gives constant
term \(2UV\), zero linear term, and the exact remainder SC16. The
constant cancels after the three diagonal coefficient entries are
summed at that same vertex. Centered second differences cost \(a^2\);
the two products of first differences also cost \(a^2\).

For a plaquette, write each shifted value as its base value plus
a forward increment. Direct expansion gives
\[
 \delta_iU\,\delta_jV+\delta_jU\,\delta_iV
       -U\,\delta_i\delta_jV-V\,\delta_i\delta_jU,
\]
exactly SC17. All zeroth and first-order terms cancel. The coefficient
is still evaluated at its plaquette center; expanding a deterministic
source from the base vertex does not relocate that coefficient or
any spin observable. The complete line segments needed for these
differences lie in the declared radius-\(2a\) coefficient collar.
Thus SC15 follows with \(Ca^2A_UA_V\|F\|_{1,a}\).

No derivative of \(F\), spin-gradient estimate, stress covariance
bound or continuum rotational symmetry is needed. The algebra is
valid for the stated complex source functions as well.

## 4. Complete labeled-partition count

The reviewer reconstructed SC19 from the moment–cumulant formula
with two distinguished stress labels and \(n\) labeled external
variables.

If the two stress labels share one block, the attached external set
\(K\) has even size. Once that block is fixed, summing all partitions
of the remaining labels gives their true moment
\(M_a([n]\setminus K)\). The \(K=\varnothing\) part is the vacuum
two-point stress expectation times \(M_a([n])\). Diagonal means are
equal by cubic symmetry and the coefficient trace is zero vertex by
vertex; the off-diagonal mean vanishes by coordinate reflection.
Thus this vacuum term cancels exactly. Every nonempty permitted
\(K\) has \(|K|\ge2\) and gives SC18.

If the stress labels belong to different blocks, each block has a
nonempty odd external set \(I\) or \(J\). The pair of disjoint external
sets is unordered. Assigning \(I,J\) to the first and second stress
label, or vice versa, gives exactly the two terms of
\(\mathcal B_a(F;\tau_I,\tau_J)\). There is no further factor of two.
The unused external labels again sum to their actual moment. This
proves SC19 before applying any estimate.

Coincident spatial points or identical sources do not identify the
labels of this finite partition sum. Odd \(n\) makes every surviving
total expectation zero by spin symmetry; \(n=0\) gives the already
zero vacuum response. At \(n=2\), the only removed pair is
\(\{\{1\},\{2\}\}\), giving SC22. At \(n=4\), the shared block is either
all four external labels or one of the six two-label sets. The removed
part has six singleton/singleton pairs, each with a remaining
two-point moment, and four singleton/triple pairs. These are exactly
SC23–SC24. A fused six-variable cumulant must therefore be kept in
the four-external-leg problem.

SC12 gives \(A_UA_V=O(a^6/b_a^2)\). Multiplying the SC15 estimate by
the bounded remaining moment and summing the finite set of label
pairs gives
\[
 C_{n,\mathbf f,M0}\frac{a^8}{b_a^2}\|F\|_{1,a},
\]
as in SC20. Compact bounded profiles have \(\|F\|_{1,a}=O(a^{-3})\),
so the normalization condition is exactly \(a^5/b_a^2\to0\).
This part needs \(\Delta>1/2\) for the target power, without separately
using \(\Delta<1\). No all-degree uniform bound or characteristic
series of raw stress moments has been asserted.

## 5. Both SCT budgets and their limits

The reviewer read SH1–SH13 with their displayed proofs in
[conformal-shell-phase.md](conformal-shell-phase.md). In particular,
SH6–SH10 define the same radial cutoff, corrected half-step stencil,
and actual enlarged annulus used in SC25.

On that annulus, each coefficient is \(O(|p|R)\). The number of true
component centers, including the half-step enlargement for \(F_R^a\),
is \(O((R/a)^3)\) when \(a\le R/100\). This proves
\(\|F_R\|_{1,a}+\|F_R^a\|_{1,a}\le C|p|a^{-3}R^4\), with a constant
uniform in \(R\ge1\). The one-spin bound SC12 is global in position,
so its constant does not grow with this support. SC27 follows
directly and permits Schwartz probes, because no source-to-shell
gap is used for that version.

The optional improved estimate retains a stronger premise: M0 at
every sufficiently small mesh and a single pure power. Theorem 4.1
of the bubble manuscript uses those meshes to control susceptibility
at every sufficiently large radius, then applies MMS to get
\(G(x)\le C(1+|x|_\infty)^{-2\Delta}\). That all-radius conclusion
cannot be drawn from an arbitrary sparse mesh set.

For compact sources inside one fixed physical ball and a distant
center on the shell, the distinguished spin-to-source factor in SC13
is bounded by
\[
 |b_a|\,O(a^{-3})\,(a/R)^{2\Delta}
                =O(a^\Delta R^{-2\Delta}).
\]
Every derivative in SC28 still acts on the compact sources, so it
does not require differentiating an unsmeared two-point estimate.
Each term of the cumulant formula has exactly one such distinguished
block. Combining two of these bounds with the same \(a^2\)
polarization remainder and \(a^{-3}R^4\) coefficient count proves
\(C|p|a^{2\Delta-1}R^{4-4\Delta}\), SC29.

For both versions, the correct equivalence is first at fixed
enclosing \(R\): subtract the complete finite surviving sum in SC19,
and send \(a\to0\). The limiting upper bounds of absolute values for
the full and reduced sums agree at that \(R\), whether or not their
individual signed limits exist. Only then can the outer
\(R\to\infty\) signed-shell condition be discussed. Neither estimate
controls the surviving fused sum, and neither exchanges the limits.
The reviewer read WF §5, WF17–WF20 including WF18a, to check precisely
this interface and its fixed-degree boundary.

## 6. Exact lattice inversion

Let \(m=2c/a\in\mathbb Z^3\). The graph automorphism \(x\mapsto m-x\)
preserves the original free state by its integer translations and
coordinate inversion symmetries. On a diagonal pair it sends the
same component to its reflected midpoint. On a plaquette, putting
\(x'=m-x-e_i-e_j\), its positive endpoints become \(x'+e_j,x'+e_i\)
and its negative endpoints become \(x'+e_i+e_j,x'\). Thus the same
\(Q^0_{ij}\) is obtained at the reflected plaquette center, with no
anchor error or extra component sign.

The centered \(K_p(w)\) is even in \(w\), and so is its radial
cutoff. Its second coordinate derivative remains even, including
the constant correction \(-a^2p_i/12\) in the SCT interior.
Every centered half-step first difference is therefore odd. The
corrected \(e^a,\omega_a,F_R^a\) and the continuous \(F_R\) all have
the claimed odd coefficient parity at their own centers.
Reindexing the raw tensor sum proves the first SC30 identity.

Invariance of the measure then gives
\(\mu[SA]=-\mu[S(A\circ I_c)]\), hence its stated half-difference
formula for every integrable \(A\). The polynomial and spin
observables used here are integrable at fixed mesh without M0.
A fixed inversion-even observable has zero signed response.
Centering at the midpoint of two lattice spin labels swaps them
exactly, but the center then depends on the pair; it cannot be
inserted unchanged into a sum requiring one fixed shell center.

For a retained checkerboard field, parity transforms as
\(\sum_i(m_i-x_i)\equiv\sum_i m_i+\sum_i x_i\pmod2\).
Thus preservation of that same sublattice requires
\(\sum_i m_i\) even, exactly as stated. The full-spin identity
continues to allow all half-lattice centers.

The source discussion of the exterior \(r^{-4}\) channel was also
checked in [special-conformal-flux.md](special-conformal-flux.md),
§§1–6. Its exterior tensor is spatially odd, and the canonical-contact
construction explicitly remains an insertion-level example without
a positive Ising or OS realization. The manuscript does not use it
as an Ising counterexample or as a proof of shell nonvanishing.

## 7. Simplification available after the original review

The original MMS proof above is valid. The independent WM3–WM7
argument supplies SC9 with fewer dependencies: from M0, moment
transfer first controls any fixed nonnegative bump with a unit
plateau at the same mesh. For \(N=\lfloor1/a\rfloor\), two integer
translated boxes have normalized covariance at most that bump
variance, while each displacement within \(N\) of their relative
center has multiplicity at least \((N+1)^3\ge a^{-3}\). Positivity
gives the uniform translated-box mass bound directly.

Consequently SC9, SC12 and the entire core SC15–SC27 reduction can
be proved with no MMS input at all. The optional all-radius
SC28–SC29 improvement still uses the separately verified MMS
and full-mesh premise. Keeping SC6–SC8 as a historically correct
alternative is consistent if the final manuscript states clearly
which result requires which dependency. This simplification was
suggested after the original frozen proof had been read and
reconstructed, and does not alter the label count or mesh exponents.

## 8. Read range and review limit

The original frozen SC manuscript was read completely in one
untruncated tool result. The entire owned bubble and moment-transfer
manuscripts were read; SH1–SH13, WF §5 and special-conformal-flux
§§1–6 were read with their proofs for the particular adopted
interfaces. These do not constitute fresh review of the unused
spectral, six-cap or auxiliary-score estimates in those files.

The primary MMS source opening and footnote range were independently
opened as described in §2. No original MMS article, new lower-bound
theorem, or infrared gradient theorem was imported. The reference
supports exactly the inequalities used by the original proof and
the optional full-mesh extension.

The full unit ENTRY, input/problem, input/README and current
open-estimate §14 had been read in the reviewer's branch, together
with AGENTS. AGENTS2 and other unit files were not read or modified.
This review writes only its assigned review file.

The accepted result is a fixed-degree original-spin connected-block
reduction with the displayed bounds and exact inversion identity.
The one-bump critical input, the fused signed hierarchy, common
nonzero stress amplitude, fixed-Schwartz non-Gaussianity and full
original scaling-limit problem remain open.


## 9. Supplemental application review and small-mesh correction

The author added the WM-based interface after the full original
review. The first supplemental version was
334527aff977a6653f3da18dac830f0d4c479fcb, 710 lines. The reviewer
read the new §9 completely and reconstructed its covariance
Cauchy–Schwarz, displacement multiplicity and arbitrary source-cube
cover. Those calculations agree exactly with WM3–WM7.

One genuine range qualification was needed. For an arbitrary original
positive bump, the moment-transfer theorem M18 supplies other test
moments only when the mesh is sufficiently small compared with the
original bump's plateau scale. A coarse grid may miss that bump
entirely, leaving its normalization unconstrained by M0. Thus a
global \(\sup_{a\in\mathcal A}\) for the auxiliary unit-plateau bump
was not justified. The reviewer identified this in the new §9;
root then requested the matching qualification in the introductory
prose after SC2. The original SC12 and subsequent asymptotic theorem
already worked at sufficiently small meshes, so their proof and
rates did not change.

The author fixed one \(a_1>0\), no larger than the original bump's
plateau scale and \(1/4\), and restricted to
\(\mathcal A_1=\mathcal A\cap(0,a_1]\). The auxiliary variance
\(\mathfrak M_\rho\), translated-box proof and SC31 now apply on
precisely \(\mathcal A_1\). This discards only irrelevant coarse
meshes and does not rescale or interpolate any mesh. The reviewer
read the complete revised §9 and the revised paragraph after SC2
in version e1e9501495ed73c31fa4d40bcf42515eade97a96 and verified
the correction.

For \(a\in\mathcal A_1\), positivity bounds both translated box
variances by \(\mathfrak M_\rho\). Their covariance is therefore
at most \(\mathfrak M_\rho\). Every retained displacement occurs
at least \((N+1)^3\ge a^{-3}\) times, giving SC31. Each source
cube fits the same integer-centered box because
\(1/(2a)+1/2\le\lfloor1/a\rfloor\). Hence SC9 and its differentiated
one-spin cumulant use are available without MMS, as claimed. A
finite physical covering also gives the fixed-radius SC7 bound
without an intermediate mesh.

The optional SC28–SC29 estimate still explicitly retains the
separate full-mesh pure power and MMS input. No claim is made that
the covariance argument has supplied a pointwise power law or the
remaining two-local-spin fused estimate.

This supplemental check is an application review of an argument
originally developed by the reviewer in WM, whose own nonauthor
review by the SC author is separately preserved. It is not presented
as a new independent discovery of SC31. The independent original
MMS derivation, the nonauthor check of the full SC partition and
inversion argument, and the correct later reuse of WM are distinct
parts of the recorded evidence. No further mathematical correction
was required after the small-mesh qualification.
