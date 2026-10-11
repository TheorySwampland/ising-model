# Independent full review of the SCT annulus response, AN1–AN31

**Unit:** Ising 3.3.10. **Batch:** 12. **Reviewer:** `/root/frontier_transfer`.
Date: 2026-10-11 UTC. Fixed research baseline:
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`.

**Status: PASS after the source-family quantifier correction below.**
The corrected complete manuscript, AN1–AN31 and all prose, has been
read and independently checked. No unresolved mathematical objection
remains within its explicitly stated conditional scope.

Reviewed main: [sct-annulus-response.md](sct-annulus-response.md).
The final reviewed proof is Git blob
`531a122ca6e158d61d0bcc0d696369681e0dc29f`, 32,915 bytes and 796 lines.
The initial complete manuscript was frozen as Git blob
`36c7b80a37210cef5f5f65010aef9ac611dc2e67`, 32,111 bytes and 777 lines.
All of its mathematical text, AN1–AN31, and its source/limitation record
were read. Its [handoff](../msg/sct-annulus-response.md) was also read;
the handoff was not treated as a substitute for the proof.

The reviewer did not derive or contribute to AN1–AN31 before the author's
freeze. Root assigned the review after a separate full review of FT1–FT26.
The reviewer authored FT's DSS/Doob contribution; that does not supply
an independent review vote for root's downstream GR manuscript. The
present review is of the independently authored SA manuscript alone.
The author disclosed root's problem selection and the prior MI allocation
lemma. No blind-review claim is made. The feedback below was sent only
after the complete initial manuscript had been read and reconstructed.

## 1. Disposition and the exact correction requested

The new proofs of the two-crossing source estimate, the centered cosine
estimate, the complete source-coordinate Fourier bound, the finite
Gram projection formula, and the positive-kernel failure example are
correct. The displayed conditional implications have the stated
mesh-first consequences. They supply no presently unproved stress
budget, M0, Ward amplitude, or full conformal scaling limit.

One quantifier correction was requested in the final paragraph of
Section 6. A bound AN29 for one fixed pair `(f,g)`, with a possibly
pair-dependent constant, does not give a uniform bound on a compact
source family merely by choosing a common envelope. In particular,
the extra projected-stress Sobolev budget is not supplied by M18.

The correct distinction is:

- AN26 and each fixed-degree AN28 concern the same stress and, for
  AN28, a fixed central source set/projection. A common envelope then
  gives uniform conclusions over the corresponding bounded source
  family directly from AN12.
- A source-family or time-tube version of AN29 separately requires
  a uniform version of that additional estimate. A sufficient precise
  hypothesis places the supremum over the family inside the mesh
  limsup and uses a common constant, exponent and large-radius
  starting point. Its fixed-source implication is unchanged.

The author accepted this correction. Two accompanying terminology
changes were also requested: the joint OS spectral variables are
`(1−lambda,p_1,p_2)`, so six is the required mass exponent, not their
dimension; and AN26 is a full stress norm condition, whereas AN28–AN29
use projections. Neither changes AN30–AN31's calculation.

There is no other unresolved mathematical objection in the complete
proof. The corrected final version was read in full. Its identity,
exact diff scope and final disposition are recorded in Section 9.

## 2. Exact original objects and finite-current reconstruction

AN1–AN4 use the prescribed zero-field critical free NN Ising state.
The diagonal source trace is taken at one vertex; the off-diagonal
observables remain on their actual plaquette-center grids, with the
factor two of the symmetric contraction. The raw stress contains
no inserted factor `a^3`. Cubic symmetry centers each tracefree
component: equal axis correlations center the diagonal projection,
and a coordinate reflection exchanges the two off-diagonal pairs.
The complete stress is spin-even, including complex coefficients.

At a legal coordinate site/bond plane, the OS form is antilinear in
its first argument. Every use below keeps complete source and stress
spin endpoints on their respective strict sides. For a real positive
envelope, the reflected two-point pairing `C` is nonnegative and
ordinary Cauchy–Schwarz gives `C <= V`; reflection invariance makes
the two ordinary variances equal. Neither this inequality nor the
finite-mesh formulas require M0 or a pointwise power law.

Here is an independent reconstruction of AN5–AN6. For parity sets
`A,B`, fixing the total current and labeling its edge copies makes
the red-boundary map linear over the two-element field. All nonempty
boundary fibers have the same cardinality. The allocation event is
exactly that every component meets `B` evenly. Subtracting its weight
from the unrestricted `(A triangle B,empty)` current sum gives the
actual nonnegative covariance, with denominator `Z_empty^2` only.

On allocation failure a component meets both `A` and `B` oddly, so
it contains a cross-list connection. Taking the union bound over
this first connection and applying the two-source switch gives
the sum in AN5. Zero couplings cause no division problem. If the
chosen endpoints coincide, a length-zero connection and `G(x,x)=1`
give the identical parity cancellation. Enlarging the parity sets
to the full labeled lists only adds nonnegative terms.

After one label is removed from each of two even lists, each residual
list is odd. Thus every perfect pairing of the remaining labels has
another cross pair. Select one in a deterministic order; this does
not multiply the number of residual pairings. In a smeared term,
the first and selected second cross pairs each cost `C`; every other
pair costs at most `V`, using reflection invariance or `C <= V`.
There are `m n` choices for the first pair and `(m+n−3)!!` residual
pairings. This gives exactly

\[
m n(m+n-3)!!\,C^2 V^{(m+n-4)/2}.
\]

In particular no estimate for a high connected cumulant is smuggled
into the proof. All sums initially concern finite spin lists in
finite zero-field ferromagnetic graphs; only spin correlations are
passed to the fixed free infinite-volume limit. At each mesh the
compact field sums are finite. There is no infinite-current-event
limit to justify and no thermodynamic/mesh limit exchange.

## 3. Centered all-even sources and characteristic summation

Putting `m=n` in AN6 and using the exact centered OS covariance
gives AN7 after taking a square root:

\[
\|A-\mu A\|_\theta
\le n\sqrt{(2n-3)!!}\,C V^{(n-2)/2}.
\]

For two fields, the four-label pairing inequality gives three
products. Subtract the exact internal product, leaving the two
crossed products. Their smear is at most `2 C^2`, proving the
sharper constant `sqrt(2)` in AN8. This argument remains valid
at repeated labels. It subtracts a known exact term from a single
inequality, rather than subtracting unrelated upper bounds.

The vacuum subtraction is essential. Its omitted OS contribution
would be `|mu A|^2`, which has no reason to decay with the reflection
distance. Complex sources are legitimate: take absolute values of
their coefficients only after forming the exact covariance, then
use the same positive envelope for every labeled pair.

For AN9, the centered degree-`2m` cosine term is bounded by

\[
\frac{|t|^{2m}}{(2m)!}\,
2m\sqrt{(4m-3)!!}\,C V^{m-1}.
\]

Let `r_m=sqrt((4m−1)!!)/(2m−1)!!`. Its consecutive squared
ratio is `4−1/(2m+1)^2 < 4`, and `r_1=sqrt(3)<=2`.
Thus the stated `r_m<=2^m` induction is valid. The displayed
term is consequently bounded by

\[
2 C t^2\frac{(t^2 V)^{m-1}}{(m-1)!}.
\]

Summation yields `2 C t^2 exp(t^2 V)`, exactly AN9. At fixed mesh
the real spin sum is bounded uniformly over configurations, so
the cosine Taylor series converges to the actual function in
ordinary `L^2` and hence in OS norm. The series is not merely a
formal vector. The case `V=0` is covered by `C=0`. A compact set
of real characteristic parameters has one common positive
envelope. Global spin flip kills its sine response against this
even stress. No series of unknown stress moments is used.

The conclusions are for each fixed degree and for this explicitly
summed cosine. They do not assert the same estimate for every
bounded source-side record, nor infer a degree-uniform projection
bound from a collection of fixed-degree assumptions.

## 4. Physical separation, normalization, and the complete SCT kernel

AN10 is an additional original-model premise. When M0 and the
specified pure power hold on all sufficiently small real meshes,
the complete proof of the cited bubble Theorem 4.1 does supply it:
one positive bump gives the susceptibility bound at radius `1/a`;
availability of all small meshes supplies every large radius; the
MMS cube/axis comparison then gives `G(x)<=C(1+|x|_infty)^(-2Delta)`.
No interpolation from an arbitrary sparse mesh set is justified
or asserted. A direct AN10 premise can instead be retained.

For the actual six SK caps, every reflected central source pair
has physical separation at least a constant times `R`. A fixed
compact envelope has `O(a^(-3))` sample points. The powers in AN11
therefore cancel as

\[
b_a^2 a^{-6}(a/R)^{2\Delta}
=c_\Phi^2 R^{-2\Delta}.
\]

The lattice reflection is legal at each mesh, with its bounded
rounding error. The cap plane acts on the complete tensor
observable, including component signs. The mean-zero stress
permits exact source centering before applying OS Cauchy–Schwarz,
giving AN12. With M0 the `V` powers are uniformly bounded on the
same original mesh set. DO24 on an ordinary SCT cap gives
`C|p| a^(-1/2) R^(3/2)`, hence AN13 at all fixed even degrees.

For AN14–AN19, the full SK source-coordinate Fourier identity is
used at fixed mesh. The source cutoff equals one on the source
projections, and `|rho e_k|=rho` for every mode. Thus AN8 has no
frequency loss. Each Fourier coefficient remains pointwise
tracefree. In six source dimensions,

\[
\sum_{k,l}(1+|k|^2+|l|^2)^{-4}<\infty,
\]

so Hilbert-valued Parseval and weighted Cauchy–Schwarz require
exactly the stated source Sobolev order four. Each cap is estimated
in its own OS space; only six scalar bounds are added afterwards.
The common cap multiplier on the three diagonal entries preserves
their trace condition before DO24 is applied.

The elementary stress Dirichlet count is also consistent. A
coefficient of amplitude `A_R`, spatial gradient `A_R/R`, and
support volume `O(R^3)` has squared Dirichlet sum at most
`C a^(-1) R A_R^2`. The norm is
`C a^(-1/2) R^(1/2) A_R`. Multiplying by AN11 proves AN17.
The complete SK22 recentered profile has `A_R=O(|p|)`; its
order-`2k+1` piece and full remainder have, respectively,
`A_R=O_k(|p|R^(-2k))` and `O_N(|p|R^(-2N))` through source
derivative order four. These give every exponent in AN18.

This review checked the exact pair-midpoint inversion and its
integer anchor/coset in SR8–SR11, the integral Taylor remainder
SR14, and the full SK22 source tensors. No midpoint is replaced
by a common lattice site. SK24 identifies the complete recentered
response with the physical common-center two-field response.
Both terms of the derivative decomposition remain: the cutoff
similarity and the derivative of the cutoff. The latter's explicit
nonzero strain in SR34 rules out discarding it algebraically.
Each has the same coefficient order, as used in AN19.

The fixed-radius Wick and stencil transfers retain SK's existing
conditions, including M0 and `a^5/b_a^2 -> 0` where invoked.
The new bounds are proved on the full physical response first;
no connected subkernel is substituted without the already paid
comparison. For target pure powers the latter ratio is
`c_Phi^(-2) a^(2Delta−1)`, which vanishes in the stated interval.
The remaining `a^(-1/2)` in AN18 still diverges at every fixed
radius. No diagonal choice `R=R(a)` proves an iterated limit.

## 5. The finite Gram formula, conjugation, and source projection

In AN20 the basis consists of centered unordered distinct spin
pairs from the actual finite source set. Repeated spin pairs are
zero after centering and may be omitted. A centered two-field
product expands in this basis without a normalization change;
the coefficients automatically collect both ordered pairs.

The reflected Gram matrix is real symmetric positive semidefinite
by original RP. It contains actual connected four-spin moments,
not a diagonal or independent-spin approximation. If `z` is in
its null space, the OS vector `sum z_e E_e` is null, so its inner
product with `U=theta S` vanishes. Hence `z^*r=0` and `r` lies
in the finite matrix range. Solving the normal equations with
`G^+r` gives

\[
\|P U\|_\theta^2=r^*\mathsf G^+r.
\]

The finite spectral decomposition proves the regularized-inverse
limit; no inverse eigenvalue is applied to a null component.
Completing the square on `Ran G` proves both the least-`B` block
positive-semidefinite characterization and the variational formula
AN22. They also hold for an empty source-pair index set.

For complex stress coefficients, reflection invariance gives
`(E_e,theta S)_theta=mu[E_e S]`, the `r_e` in AN21. The response
`mu[S A]` is `(theta overline S,A)_theta`. Conjugation is an
antiunitary on this real-measure OS space and preserves the real
span of the `E_e`, hence commutes with its orthogonal projection.
Consequently `||P theta overline S||=||P theta S||`. This verifies
AN23 with the displayed convention, without an omitted conjugate
or a real-only restriction on Fourier coefficients.

In AN24 the source set, projection and plane are fixed during
all six source-variable derivatives. At fixed mesh the stress
sum involves finitely many coordinates, so the resulting function
is a smooth function with values in a finite-dimensional OS
space. Hilbert-valued Parseval is therefore immediate. Applying
the same Fourier Cauchy–Schwarz proves AN25's first line, while
projection contraction followed by DO24 proves its second.

The projection formula is an exact description of what the
central quadratic probes can see. The full block Gram matrix
already gives the trivial budget `B=||U||^2`; it does not give a
smaller mesh-uniform `B`. Establishing an improved `r^*G^+r`
bound is still a substantive additional estimate. Neither
positivity of `G` nor projection contraction establishes AN29.

## 6. Conditional shell consequences and their limits

AN26 bounds the sum of actual cap norms at each fixed large
radius before taking the radius limit. Combining it with the
uniform source factor in AN11–AN12 proves
`C_P |p| R^(1−2Delta)`. This tends to zero for every allowed
`Delta>1/2`. The fixed characteristic estimate uses the already
summed cosine, and odd polynomial responses vanish exactly.
Unsubscripted mesh limsups in this section retain the original
mesh set introduced in AN1 and AN26.

For a degree-`n` product, reducing spin powers by `sigma_x^2=1`
and subtracting the mean leaves a combination of centered even
spin monomials of degree at most `n`. It belongs to the finite
space in AN28. Projection onto this space gives the same result
at that fixed degree. Degree two does not cover a generic
four-field product; no growth control in `n` is supplied that
could sum these separate projected-stress assumptions.

AN29 concerns the source Sobolev norm of the *whole* recentered
profile. AN25 and SK24 then give
`C_fg |p| R^(kappa−2Delta)`. The exponent condition
`kappa<2Delta`, with one constant independent of the large fixed
radius, is sufficient. Linear radius growth therefore suffices
throughout the target interval. There is no residual finite-order
Taylor term left outside this condition.

The distinction between fixed sources and a uniform source family
is the correction in Section 1. A common positive envelope
controls the proved source norms. It does not supply a new
estimate on the stress projection as the source-dependent kernel
varies. Placing the family supremum inside the additional AN29
mesh limsup is a sufficient way to pay a uniform time tube.

All such conclusions only pay the stated signed shell response.
There is no compact Ward identity or trace/source matching in
the proof. Multiplication by an independently supplied finite
`Z_T` would preserve these inequalities, but no nonzero value
or existence of such an amplitude follows. Strictly separated
compact source support is retained throughout; a general
Schwartz source may cross the annulus and requires an additional
uniform response-tail estimate. Ordinary field tightness alone
does not pay a tail against the diverging raw stress.

## 7. Exact failure evidence and its restricted scope

The integral in AN30 follows from
`int_0^infty exp(−(j+1)s)s^2 ds=2/(j+1)^3`.
Mixing the positive-definite sequences `lambda^|j|` gives a
nonnegative ordinary Fourier multiplier; absolute summability
of the `c_j` makes it bounded. The transverse factor is the
identity covariance, so its multiplier error is exactly zero.
The normal Hankel form is positive by the moment integral.
Its safe-lag-four measure has density
`lambda^4 (−log lambda)^2/2`, which is comparable to
`(1−lambda)^2` near one, giving mass comparable to `epsilon^3`.

For the smooth positive-gap profile in AN31, the transverse
square sum is comparable to `L^2`. The normal double sum has
`O(L^2)` nonzero terms of size `O(L^(−3))`, with a matching
lower bound on fixed smaller intervals where the bump is positive.
It is comparable to `L^(−1)`. Thus the full reflected form is
comparable to `L`, as claimed. The rescaled finite differences
give `D(h_L)` comparable to `L`; compact nonzero smooth bumps
have a strictly positive limiting gradient energy. These are
analytic counts/Riemann-sum bounds, not numerical evidence.

At `L=R/a`, the example permits norm
`a^(−1/2) R^(1/2)` despite the positive physical gap. Equivalently,
the three joint variables consisting of two transverse momenta
and normal spectral distance have low-block mass of order five,
not the required order six. The example fits the cubic-tail and
transverse-error interface used in SB. It does not assert the
full collection of Ising tensor reflection characters, an Ising
scalar field, or a realization of the projected source response.
In particular it does not satisfy the stronger diagonal
inverse-third-moment conclusion DO27, and is not offered as a
counterexample to that theorem. Its limited non-implication is
valid: the cubic normal tail plus a normal gap alone cannot
force the missing improvement of the raw mesh power.

## 8. Actual read scope and proof provenance

The following is the reviewer's own read record. It is distinct
from the author's source table. Existing review labels were not
used as substitutes for the operative proofs, and this pass does
not create fresh review votes for the old manuscripts.

| Source | Exact reviewed scope | Git blob |
|---|---|---|
| Current repository guide | Complete `batch12-remote-repository-guide.md`; AGENTS2 was not read | `0f0b092d419aeb62b1cccce22a8c66929b38e05a` |
| Owned ENTRY | Complete fixed-baseline file; full target retained | `3984b6adefee02935ebe9b234777453ba1474f63` |
| Owned problem | Complete 18-line problem | `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| Owned input README | Complete file | `900acd4fa53f3bb5ce4c5524a1c43387a612e159` |
| `moment-transfer.md` | Complete M1–M18; finite switching/pairing, collisions, arbitrary positive bump and envelope transfer | `7bb8d3ce97680dc8e090ef863e077c9bf85d811e` |
| `sct-kernel-response.md` | Complete SK1–SK33 and all prose; actual grids, six caps, Fourier identity, complete source tensors, remainder, translation and stencil interfaces | `ab6a66483a2f77c5729476148818ce14c04bb6f7` |
| `sct-center-response.md` | Complete SR1–SR34 and all prose; source midpoint cosets, exact inversion, Taylor remainder and cutoff displacement | `1f62e80942d1aa390be51797cbea3ba7d2fedac7` |
| `diagonal-os-response.md` | Complete DO1–DO28 and all prose; full pointwise-tracefree coordinate OS theorem and the stronger diagonal-only tail distinction | `fc15d04a61a85a048f4346d6f7bac748339fa43f` |
| `microscopic-insertion-response.md` | Sections 4–6 completely, MI17–MI27; finite allocation failure and covariance, not its unrelated later stress conclusions | `1048c58f1054d35ca7fa11f53f16f655eb085ba7` |
| `sparse-upward-response.md` | Sections 1–2 completely, SU1–SU14; only SU8's finite four-label covariance contract is needed here | `527dfe5f7158b5b9242a423b6236a9bcdd077fba` |
| `bond-ward-response.md` | Complete finite-current proof of BW26 in Section 5, including collisions and free limits | `cab446978ca44a1c0847ac9bed13b1a425efb013` |
| `bubble-from-spin-normalization.md` | Sections 1–4 completely, including all of Theorem 4.1's proof and the exact full-mesh premise | `eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f` |
| `shear-spectral-boundary.md` | Sections 1–5 completely, SB1–SB23; actual cubic-tail/Hardy and transverse-interface scope | `dc840b8bb5332418f015b2573583691568e6ebe9` |
| `shear-contact-spectrum.md` | Sections 1–5 completely, C1–C20; canonical safe-lag measure, positive tail, joint mass and gap scope | `fabd8bf072be5479eeabdb5d68085a65bdaaa313` |

No new peer theorem is adopted in this review. The operative
profile/geometry identities were checked in the fully read SK/SR
proofs; this record does not claim a fresh full read of SH, SC,
or every ancestor in the old DO source chain. The already
established ordinary variance and RP inputs remain identified
inputs, not new discoveries or new independent proof votes.

The external primary was independently reopened as
H. Duminil-Copin and R. Panis,
*New lower bounds for the (near) critical Ising and phi-four
models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
10 January 2025. The actual model/free-limit definitions
(1.1)–(1.3), infinity norm convention, the complete MMS comparisons
and axis monotonicity in footnote 1, and real-space IR (1.6)
with its `beta<=beta_c` restriction were read directly. This
verifies the published input's applicability. No later exponent
result, positive derivative formula, or new field limit is
imported from that paper. The original historical MMS/IR papers
were not freshly reread; no claim of such a read is made.

The first complete SA read was untruncated in two consecutive
ranges. A later combined source replay exceeded the output budget
and clipped part of an already read SA range; its clipped portion
was explicitly retrieved again. No proof conclusion was based
on a truncated excerpt. No numerical experiment, simulation,
enumeration, or old checker was run. The new risks were exact
source counts, conjugation, support and quantifiers; they were
checked analytically. Only this review file is authored by the
reviewer for the SA task. Navigation and publication remain with root.

## 9. Final freeze and readback

The author froze the corrected proof as Git blob
`531a122ca6e158d61d0bcc0d696369681e0dc29f`, 32,915 bytes, 796 lines.
The reviewer read the entire corrected main in consecutive ranges
1–430 and 431–796 with untruncated output. A byte-level comparison
against the author's separate frozen copy verified exact equality;
independent Git-blob recomputation matched the reported identity.

The full old-to-new diff has exactly two blocks: Section 6 replaces
the overbroad source-family paragraph by the explicit uniform
additional hypothesis, with the family supremum inside the mesh
limsup; Section 7 corrects the two terminology points. AN1–AN31's
numbered formulas and the remaining proof text are unchanged.
The amended Section 6 implication follows directly by taking the
family supremum in AN25 before its mesh limsup, because the common
envelope makes the AN11 factor uniform. This pays the previously
missing quantifier without asserting that the added premise is proved.

**Final disposition: PASS for the complete corrected manuscript.**
AN5–AN9, AN21–AN25 and the analytic failure calculation are proved
with their displayed finite-mesh/original-state hypotheses. The
radius improvements retain M0 and AN10 where invoked. AN26, AN28,
AN29 and the new uniform family version are sufficient conditions,
not established stress estimates. The full original non-Gaussian
conformal-limit problem remains open. This file is frozen for
complete author readback; that later readback is not counted as
another independent review.
