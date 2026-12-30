# Independent review of the fixed-range local-polynomial obstruction

**Unit:** Ising 3.3.10. **Batch:** 18, 2026-10-12 UTC.  
**Reviewer:** `/root/survey_early`.  
**Decision:** **PASS for the stated finite-range coercivity and normalized-response theorems. No mathematical correction requested. The original scaling-limit problem remains open.**

## 1. Reviewed object, independence, and exact scope

The complete author freeze of
[PL](../work/plane-local-polynomial-response.md) was read, including all
proofs, interpretation, source statements, and formation scope:

| Identity | Reviewed value |
| --- | --- |
| Path | `work/plane-local-polynomial-response.md` |
| LF / bytes | 527 / 21,990 |
| Git blob | `f34e2d1e162332b1184a5e847b452f5aa1353718` |
| SHA256 | `51078b282845f6b19254111f6decb512aa91e1eca163dc3b508bbfcc4e7ed7ff` |
| Status in that freeze | Complete author manuscript; independent noncontributor review pending |

The reviewer did not form, edit, or provide pre-freeze mathematical input
to PL. The reviewer previously independently reviewed LP and QR and
authored the separate SF compression note. Those roles are declared;
they do not constitute authorship of the present anchor-block argument
or its two-recursion extension. Root and `/root/survey_recent` are
contributors to PL and are not substituted for its independent reviewer.

This review reconstructs PL5, PL14, PL19--24 and checks the optional
PL25 interpretation against its declared dependency. It is an acceptance
of these specific statements with their assumptions, not a certification
of every earlier manuscript, every peer ancestor, or the original
non-Gaussian conformal scaling-limit conjunction.

## 2. The precise simultaneous variance statement

The polynomial is first reduced using `sigma_i^2=1`, and equal resulting
subsets are aggregated. Its nonconstant coefficient vector is indexed by
the finite collection of distinct nonempty sets in PL3. The constant
coefficient is excluded from every coefficient norm and does not affect
the variance. This convention is explicit in the denominator of PL20.

The diameter condition applies to each resulting set A, in the lattice
infinity norm, with one fixed integer r. Coefficients are deterministic,
real, and otherwise unrestricted; support size, degrees occurring,
relative signs, and coefficient magnitudes may vary with the mesh.

With

\[
 n_r=(2r+1)^2,\qquad L_r=3r+2,
 \qquad c_{r,\beta}=L_r^{-2}e^{-12\beta n_r},
\]

PL5 asserts

\[
 \operatorname{Var}_\mu W_\alpha
       \ge c_{r,\beta}\sum_{A\in\mathcal F}\alpha_A^2.
\]

The state assumption for this assertion is only the full three-dimensional
nearest-neighbor Ising DLR specification with a fixed finite coupling
`beta>=0`. No spin-flip, reflection, translation, or extremality premise
is used at this stage. The statement concerns the variance of the whole
mixed polynomial, not a sum of variances of its homogeneous parts.

### Anchor separation and the conditional product

For the lexicographically least vertex x of A, every vertex of A lies in
the plane square B_x of radius r. More strongly, *every admissible
monomial containing x* lies in B_x, whether or not x is its anchor.

Color the active anchors by their two plane coordinates modulo L_r. For
two distinct anchors of the same color, one coordinate differs by at
least L_r. The corresponding squares therefore have coordinate gap at
least

\[
 L_r-2r=r+2>r\quad\hbox{and}\quad r+2>1.
\]

These are two separate necessary checks. The first means that no allowed
monomial can meet two chosen blocks. The second means that no physical
nearest-neighbor edge joins two chosen blocks.

Only finitely many active anchors occur. Conditioning on **all spins of
the full three-dimensional lattice outside their block union** gives the
actual finite DLR kernel. Its interaction exponent separates over the
blocks, so it is the product of their conditional laws. The entire
polynomial decomposes as an outside constant plus one function per block.
Consequently its conditional variance is the sum in PL7. This step does
not replace the original state by a two-dimensional Ising model, assume
unconditional block independence, or invoke an infinite half-space
product theorem.

### Exact coefficient retention and mixed-degree cross terms

For a chosen block write its conditional polynomial in the counting
Walsh basis. For an original set A anchored at x, another original term
A' could contribute to the coefficient of `sigma_A` only if

\[
 A'\cap B_x=A.
\]

Since x belongs to A, it then belongs to A'. The diameter restriction
forces all of A' into B_x. Hence A'=A. The coefficient retained in PL9 is
exactly alpha_A, independently of the conditioned outside spins.

This argument also covers singleton A and higher-degree A'. It is the
point that rules out pollution of the selected coefficient by exterior
factors or a different degree. Other conditional coefficients may depend
on the outside and may cancel each other; none can change the selected
coefficients. Thus local counterterms are controlled simultaneously,
without an unjustified addition of separate variance lower bounds.

### Conditional density and the constant

Each square has n_r vertices of physical degree six. If I_x counts its
internal physical edges and J_x its boundary edges, then

\[
 2I_x+J_x=6n_r,
 \qquad I_x+J_x=6n_r-I_x\le6n_r.
\]

With arbitrary fixed outside signs, the absolute conditional exponent
is at most `6 beta n_r`. Every atom of the block law is therefore at
least `2^(-n_r) exp(-12 beta n_r)`. Relative to uniform counting measure,
its density is at least `exp(-12 beta n_r)`.

For any block polynomial f, taking the infimum over constants after
this density comparison gives

\[
 \operatorname{Var}_{\nu_x^\xi}f
 \ge e^{-12\beta n_r}\operatorname{Var}_{\mathrm{unif}}f
 =e^{-12\beta n_r}\sum_{D\ne\varnothing}b_{x,D}(\xi)^2.
\]

The use of counting Walsh orthogonality here is a comparison with the
actual law, not a claim that the actual block spins are uniform or
independent. Total variance and the retained coefficients give PL12 for
one color. Summing those L_r^2 inequalities repeats the same full
variance on the left and counts each original anchor once on the right.
Division by L_r^2 gives exactly PL4--5.

All cross terms are accounted for by the conditional variance identity
and the full Walsh norm. There is no omitted cross-block monomial because
of the first separation check above. The same argument applies to finite
convex mixtures sharing the specification: their finite conditional DLR
kernel is unchanged. The stated fixed-boundary finite-volume version is
also valid when the selected blocks are contained in the volume. None
of these extensions requires an extremal-state decomposition.

## 3. Two actual M12 recursions, including parity and diagonals

The response part returns explicitly to the original critical free
state. It now uses its spin-flip and reflection symmetries, nonnegative
even moments, and the stated finite-current inequalities.

For an even plane set A, first apply M12 to the ordered list x,y,A and
retain the term pairing x with y. This gives the exact upper estimate

\[
 \mu(\sigma_x\sigma_y\sigma_A)-G(x,y)G_A
 \le\sum_{i\in A}G(x,i)
              \mu(\sigma_y\sigma_{A\setminus\{i\}}).
\]

Each list in the moment on the right is even. A second M12 application,
with y as its first entry, bounds it by

\[
 \sum_{j\in A\setminus\{i\}}
       G(y,j)G_{A\setminus\{i,j\}}.
\]

Combining these formulas yields the precise ordered-pair sum in PL14.
This is not subtraction from a final Wick upper bound: the first
recursion itself contains the exact `G(x,y)G_A` term being subtracted.
No uncontrolled internal Wick pairings remain.

The other half of PL14 is the covariance nonnegativity supplied by the
arbitrary-even-set GKS argument read in GG Section 2. Fixed-label finite
current inequalities pass to the specified free state. M12 permits
repeated entries, so x=y is covered; independently its covariance is
zero because `sigma_x^2=1`. The stipulated off-plane x,y avoid
coincidences with the vertices of A.

For odd A the covariance with the even two-spin product is zero by
global spin flip. Empty A is constant. The retained even moment satisfies
`0<=G_(A without {i,j})<=1`; positivity is the zero-field current
expansion, and the upper bound follows from the spin-product bound.
The coefficient `|A|(|A|-1)` counts ordered distinct pairs, and no
factorial full-pairing estimate is needed.

## 4. Reflection, the common interval, and signed sources

Reflection fixes every plane spin. Expanding the literal finite cylinder
`B_UV=(U-theta U)(V-theta V)/2` gives PL18 exactly after identifying its
two reflected pairs. This is a finite correlation identity, available
before the optional conditional interpretation.

For each source pair x,y and even A, the two covariances
`C_(x,y)(A)` and `C_(x,theta y)(A)` are both nonnegative by the preceding
GKS input. Their PL14 upper bounds agree term by term because

\[
 G(\theta y,j)=G(y,j)\qquad (j\in P).
\]

Thus their difference has absolute value at most the common upper bound,
not twice it. Multiplying by the possibly signed source coefficients
and applying the triangle inequality *after* this comparison gives
PL19 with the stated F_U and F_V. This argument requires no ordering
between the two covariances and makes no monotonicity assumption on
signed sources.

For odd A, B_UV is even and the response vanishes; constants also vanish.
Combining these numerator bounds with the simultaneous PL5 lower bound
gives PL20. Odd terms and other counterterms remain in its denominator
and in the full nonconstant coefficient vector. The constant-only case
is handled separately and is not assigned an undefined normalized
response. The older LP/QR factor two is merely coarser and needs no
retrospective correction.

## 5. Same-mesh M0 attachments and the fixed-patch count

PL21 retains the actual sampled mesh set and one-bump M0 premise, with
the same nonzero real b_a. The two uses of M0 in the source attachments
are visible: one attachment contributes `C M q_a`, so their product
contributes `C M^2 q_a^2`.

The cited GG10 argument counts pairs inside the M0 platform to obtain

\[
 \chi(\lfloor1/a\rfloor)
     \le C\mathfrak M\,a^3/b_a^2.
\]

At the bulk-to-plane separation, the stated MMS axis comparison with
`m=floor(c_eta/a)<=floor(1/a)` and susceptibility monotonicity gives

\[
 G(x,i)\le C_\eta\mathfrak M\,a^6/b_a^2
\]

for every sufficiently small mesh in that same set. This bound is
uniform in the plane vertex and all source displacements with the
specified positive physical separation. Multiplication by
`|b_a| sum_x |f(ax)|<=C_f |b_a| a^(-3)` gives exactly
`sup_P F_Ua<=C M q_a`, including the absolute value in q_a. The same
calculation applies to g. No new pointwise scaling law, pure-power
normalization, or information on an unsampled mesh is used in this step.

If every vertex of every monomial lies in one fixed bounded physical
plane patch Q, there are at most `C_Q a^(-2)` anchors. Each anchor's
monomial lies in its n_r-site square and contains the anchor, so at most
`2^(n_r-1)` distinct sets are charged to it. Consequently

\[
 \left(\frac{\|\alpha\|_1}{\|\alpha\|_2}\right)^2
     \le |\mathcal F|
     \le 2^{n_r-1}C_Q a^{-2}.
\]

This count does not presume one monomial per site or a fixed degree.
Together with PL20 and the two attachments, its square root gives
exactly PL1's scale `M^2 q_a^2/a`. The r-dependent constants are large
but finite for fixed r. An arbitrary mesh-dependent normalization,
centering, or addition of local lower-degree terms is allowed after the
required squarefree aggregation.

Under the *additional* target choice `b_a=c_Phi a^(3-Delta)`, one obtains
`q_a^2/a=c_Phi^(-2) a^(2 Delta-1)`. This tends to zero for the stated
`1/2<Delta<1`. The proof supplies neither existence of M0 with that
choice nor nonzero two-point normalization. Its conclusion remains on
the mesh set on which M0 was assumed.

## 6. Optional interpretation and what this result does not settle

The main theorem uses the literal cylinder and ordinary spin variance.
If the original full-plane conditional-product input in CC14--16 is
adopted, its conditional expectation is `v_UV=Cov(U,V | plane)`, as
PL25 states. The covariance and variance in PL1 then coincide with the
plane quantities in CC25--26. This implication retains that extra
dependency; the finite-block product in Section 2 does not prove it.

CC already covers its sign and positive finite-reveal lower bound for
nonnegative sources and nonnegative even plane polynomials. PL correctly
credits this broader pre-existing sign scope. Within the fixed-range
subclass, the new standardized upper bound also sends those normalized
finite lower witnesses to zero. It does not transfer the positive-reveal
sign to arbitrary signed polynomials.

Every finite local spin function has a finite counting Walsh expansion.
A sum of functions whose dependence sets have fixed lattice diameter
at most r is therefore covered, with all mixed-degree terms present.
Neighborhoods of fixed radius R can use r=2R. A nonlinear function of a
macroscopic spin sum need not have that property after expansion.

The limitation to fixed r and a fixed physical patch is material. This
proof gives no favorable growing-range constant and does not supersede
QR's range-independent quadratic coercivity. It gives no upper bound on
the variance of the full conditional predictor and does not exhaust
nonlocal witnesses. Ordinary variance is not a cap OS, retained Gram,
or signed stress norm. No GG14 positive discrepancy, MH restoration
mass, CS33 response estimate, Gaussianity conclusion, or full
conformal-limit assertion follows from the proved obstruction.

## 7. Source identities and personally read dependencies

| Source | Exact identity and personally read scope used in this review |
| --- | --- |
| PL | Frozen blob `f34e2d1e162332b1184a5e847b452f5aa1353718`, complete LF 1--527; equation reconstruction above includes both main proofs and every interpretation in Sections 5--7. |
| [M](../work/moment-transfer.md) | Blob `7bb8d3ce97680dc8e090ef863e077c9bf85d811e`; LF 1--205 personally read during the LP review, including the complete finite-current proof of M10--13 in Section 3 and its repeated-label convention. Unchanged blob rechecked for this review. The unneeded later applications are not recertified. |
| [GG](../work/gaussian-gram-response.md) | Blob `c76f36b4690670c1ac5b336ea7e867b38ff65cb5`; LF 1--330 personally read during the LP review, covering the prescribed state, M0, arbitrary-even-set GKS argument, and GG10's actual same-mesh susceptibility/MMS proof. Unchanged blob rechecked. Later converse and spectrum ancestry are not premises here. |
| [LP](../work/plane-bond-response-bound.md) | Entire mathematical freeze independently reviewed, followed by a narrow status-only identity check; final 212-LF blob `a0f2e7c08cca11b35589b43b4904a01f833418d0` rechecked. Its publication at `59193a54b7b9fb042aa778fd6536368c4e1a6759` was previously fetched and matched. Used for finite-block/cylinder and attachment continuity, not as a substitute for reading PL. |
| [QR](../work/plane-pair-coercivity.md) | Entire 449-LF mathematical freeze independently reviewed, followed by the final status-only comparison. Final blob `a9567a4a5df502e379255cda5002241024ddaebe` rechecked locally here. Used only to check the narrower versus broader range statements; no QR theorem is needed to derive PL5 or PL14. No new verification of the QR publication commit is claimed by this review. |
| [Peer CC](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md) | Blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`; complete returned body, 475 LF, personally read during the LP review. Its actual general-even-polynomial sign, CC14--16 conditional interpretation, and CC24--26 finite-reveal normalization are the scopes used here. The named PK/IF/LS ancestors of the optional conditional-product input are not newly audited. |

M and GG have the same exact blobs as the initial pinned remote snapshot
`caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`. Source evidence and assumptions,
rather than another unit's status label, determine the adoption above.
All peer use was read-only. This reviewer wrote only this assigned
review; the frozen manuscript was not edited.

The result is a valid additional obstruction to fixed-microscopic-range
plane witnesses under M0. No mathematical correction is required for
the reviewed freeze. Author acceptance and any later status-only edit
must be recorded separately with its actual identity.

## 8. Final status-only identity acceptance

After the author reported a complete readback and acceptance of the
332-LF review above, the reviewer independently compared the retained
mathematical freeze at
`/workspace/scratch/b95d938bf448/batch18-freeze/plane-local-polynomial-response.md`
with the final owned manuscript. The retained copy still has exactly the
freeze identity in Section 1.

The complete byte-level difference is one changed line, LF 5: the pending
status now links the accepted independent review and records complete
author readback, the unchanged mathematical freeze, and the open original
problem. Both versions have 527 LF. Every other line is identical; no
mathematical statement, proof, assumption, source, interpretation, or
formation-scope line changed.

The final manuscript is **527 LF / 22,188 bytes**, Git blob
`4cb8d1d89e65e82b48406d5a9f982c8592dd6166`, SHA256
`e096d826dddc4177945180468ab23b076820fdb09df7565636ce00c894fea2a9`.
The original PASS therefore applies to this exact final manuscript.
This is a narrow final-identity acceptance, not a repeated proof audit.
The reviewer did not edit PL.
