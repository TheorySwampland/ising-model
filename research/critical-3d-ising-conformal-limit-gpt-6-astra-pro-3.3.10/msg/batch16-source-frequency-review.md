# Independent review of the finite source-frequency response theorem

Ising 3.3.10, batch 16, 2026-10-12 UTC.  
Reviewer: `/root/current_route`. Author: `/root/survey_early`, with the
parent's sum-coordinate contribution disclosed in the manuscript.  
Read baseline: `caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`.

**Verdict: the complete frozen SF1--SF16 manuscript passes this independent
mathematical review at its stated inherited hypotheses.** No mathematical
correction is requested. This is a review of the finite approximation
theorems, not a proof of the remaining stress bound or of the original
three-dimensional Ising limit.

## 1. Reviewed identity and independence

The reviewer read all 577 LF of
[`work/source-frequency-response.md`](../work/source-frequency-response.md),
including every displayed equation, the common-family diagonal selection,
the Gevrey construction, the complete corrected stencil and Taylor terms,
the optional CS projection, and the final scope statements. The file was
read again in two complete ranges before this report was written.

| Exact frozen identity | Value |
|---|---|
| Bytes | 24,727 |
| LF count | 577 |
| Git blob | `541897bdd911eb1ae065763c2461ed46bc2d8f26` |
| SHA-256 | `3576b085399622c34d8cfb0253288abcd25ae7cfbee6c2f8e36b340796650e02` |

The byte count, LF count, Git blob hash, and SHA-256 were independently
computed from the local frozen file. The reviewer did not author, suggest
an argument for, or edit this SF manuscript. The reviewer's collaboration
with the parent on the separate PB theorem does not make that collaboration
an independent review of PB, and is not counted as one here. No SF
manuscript edit or remote write was made during this review.

## 2. Common smooth source families and the subpower diagonal

SF3 is the exact six-dimensional source Fourier identity inherited from
SK, with the source product centered only after using the zero mean of
the original pointwise-tracefree tensor. The review checked the
normalization: the stress remains raw, the external factor is precisely
\(b_a^2\), and there is no newly inserted factor \(a^3\).

The restored factor \(\rho(y)\rho(z)\) in \(P_K\mathbb H\) is necessary
and is present. The full Fourier series gives the original compact
kernel because \(\rho=1\) on its source projections. Every truncated
series still represents a compact physical source sum. In particular,
the argument does not evaluate an uncut periodic polynomial on all
vertices of the infinite lattice.

For \(s>3\), the lattice tail in six dimensions satisfies
\[
\sum_{\|\mathbf n\|_\infty>K}\langle\mathbf n\rangle^{-2s}
\le C_s K^{6-2s}.
\]
Parseval is applied to each actual component-grid difference before
summing those differences. It therefore controls the full zero-extended
Dirichlet quantity, including boundary differences. The spatial
derivative bound \(A_R/R\), the physical step \(a\), and the count
\(O(a^{-3}R^3)\) give
\(\mathcal J_{a,s}\le C_s a^{-1/2}R^{1/2}A_R\).
Together with the frequency-independent AN source norm this proves
SF4, including its displayed radius and mesh powers. Each cap is
estimated in its own Hilbert space.

The dimension and error claims in SF5 follow with
\(K=\lceil a^{-\eta/6}\rceil\):
\[
(2K+1)^6\le 5^6a^{-\eta},\qquad
K^{3-s}\le a^{\eta(s-3)/6}.
\]
The exponent is positive exactly under the displayed strict requirement
\(s>3+3/\eta\). These are upper bounds after the actual OS null quotient;
they require neither linear independence nor a lower Gram eigenvalue.

The single common subpower schedule is also valid. With
\(s_j=6j+4\), its error exponent before the constant is
\(1/2+1/(6j)\). On the part of the mesh set where \(j=j(a)\),
\(a\le a_j\le C_j^{-4}\), so
\[
C_j a^{1/2+1/(6j)}
\le a^{1/4+1/(6j)}\le a^{1/4}.
\]
For each positive fixed \(a\), the set defining \(j(a)\) is finite;
as \(a\downarrow0\), \(j(a)\to\infty\). Thus
\[
\log\bigl(5^6a^{-1/j(a)}\bigr)/\log(1/a)\longrightarrow0.
\]
One obtains a genuinely single family of spaces of dimension
\(a^{-o(1)}\), rather than only a separate family for each prescribed
power. The schedule depends on the common smooth seminorm bounds,
which the theorem explicitly assumes uniform in the selected kernel
family and large fixed radii. It supplies no rate uniform over all
unrestricted smooth functions. The source space in this construction
is common because its generating vectors use only the fixed \(\rho\)
and Fourier modes, not the individual kernel.

## 3. Exact source sum, complete caps, and the actual corrected stencil

Putting \(s=y+z-2c\) and \(t=u-c\) in the complete SK22 profile gives
\[
w+d=t,\qquad w-d=t-s.
\]
Consequently SF6 is an exact algebraic identity for both stencils.
Leaving the arbitrary smooth factors \(f(y)g(z)\) outside the
three-dimensional expansion is legitimate and essential: only the
auxiliary coefficient as a function of \(s\) must be Gevrey in the
stronger construction. The phase in SF7 factors exactly into
\(q_n(y)q_n(z)\), and the plateau \(\kappa\) equals one on every
source sum used by the original finite spin sum. Thus SF8 keeps
all ordered source pairs and all midpoint parity classes.

For the cap geometry, a stress center has signed coordinate at least
\(R/6\), and a full stress endpoint can lose at most \(a\).
Rounding the site plane loses at most a further \(a/2\). Hence the
claimed gap \(R/12-3a/2\) is valid. The source-side gap is separately
\(R/12-r_*-a/2\). Both are strictly positive under the stated
restrictions. The large starting radius contains every bounded
source shift and the corrected \(a/2\) support collar. The caps act
on each actual component center, with a common multiplier on the
three diagonal entries at a vertex. Pointwise trace zero and the
off-diagonal multiplicity are therefore preserved. No angular
derivative has been omitted from a strain identity, because this
is a partition of tensor coefficients after the strain is formed.

The reviewer checked the actual correction, not only a formal
continuum surrogate. The identity
\[
D_{a,i}h(t)=\int_{-1/2}^{1/2}\partial_i h(t+aqe_i)\,dq
\]
and its centered integral Taylor remainder give bounds with no
extra inverse mesh power. Applying them to
\(u_j=v_j-a^2\partial_j^2v_j/24\), \(v=\chi_RK_p\), gives the
second-order error in SF9. The finitely many extra derivative
orders cause polynomial factors in the source derivative order;
these are absorbed in a larger exponential constant. The constant
correction to the quadratic interior generator is killed exactly,
so an artificial inner support component is not introduced.

The flat-function construction has the stated Gevrey-two bound.
On the complex disk of radius \(x/2\), the real part of \(1/z\)
is bounded below by a positive multiple of \(1/x\), which gives
the displayed Cauchy estimate. Maximizing \(x^{-m}e^{-c/x}\)
and applying the product, inverse, and polynomial composition
rules gives \(CA^m(m!)^2\). These choices are available for the
deterministic shell and plateau. The manuscript does not assert
that a cutoff already fixed outside this class has those bounds.

For the recentered difference, the bounded segment integral removes
the initial factor \(R\). A positive source derivative adds at
least one derivative of \(F_R\); derivatives landing on \(\kappa\)
retain the same gain through Leibniz. One more spatial derivative
costs \(R^{-1}\). These facts prove SF10. The caps only require
their first spatial derivative, since Fourier differentiation acts
in \(s\). Their own Gevrey regularity is unnecessary.

Integration by parts in a largest-frequency coordinate, at order
\(m\) comparable to \(\sqrt{\|n\|_\infty}\), gives
\(e^{-c\sqrt{\|n\|_\infty}}\) from the Gevrey-two bound.
Performing the actual mesh difference first preserves the factor
\(a/R\). Counting all component-grid differences proves SF11.
The three-dimensional shell count has order \(j^2\); its sum is
absorbed by reducing the exponential constant. SF12 and
\(K\asymp\log^2(2/a)\) then give the stated positive mesh power
and \(O(\log^6(2/a))\) dimension.

This last span depends on \(f,g\). Uniform source envelopes bound
all of its generating vectors but do not make it a common space
for every source pair. The manuscript explicitly retains this
distinction. For a merely smooth preassigned shell, its stated
three-dimensional Sobolev tail and the common smooth-family result
remain the proved alternatives.

## 4. Complete center terms, CS composition, and the unpaid norm

SF13 is obtained from the exact odd Taylor integral by substituting
\(d=s/2\) and \(w=t-s/2\). Both shifted remainder arguments and
the factor \(1/[2(2N)!]\) agree with SK23/SR14. Differentiating a
bounded polynomial in \(s\) does not reduce the pre-existing
derivative order on \(F_R\); differentiating its affine argument
increases that order. Thus the amplitudes \(R^{-2k}\) and
\(R^{-2N}\) are correct for each fixed order. There is no assertion
of constants uniform in the Taylor order.

The first-term decomposition is exact because the continuous and
corrected strain operators commute with constant directional
derivatives. Both the similarity piece and
\(\mathcal E^\epsilon(((s/2)\cdot\nabla\chi_R)K_p)\) remain.
The latter is not identically zero on the shell. The
corrected-minus-continuous estimates insert an additional
\(a^2R^{-2}\), agreeing with the already paid SK28 scalar comparison.
The manuscript keeps the extra normalization premise needed for
its inherited connected/Wick comparisons.

For SF14, the near mask is applied to the original unordered pair
coefficient vector. The proof uses CS30's direct masked-source norm,
not a fictitious OS contraction of that mask. Only the following
spectral projection is orthogonal. The far low-spectrum source
norm is bounded by \(C\sqrt a\,\zeta_aw_R\), and both original
and retained far source norms are frequency independent. Hence
CS31 can be applied before truncation, followed by the same Fourier
tail estimate for the projected source. These fixed finite linear
operations commute with the exact Fourier representation.

For the displayed choice \(\delta_a=a^{11/12}\), the near-response
factor is at most \(8a^{9/4}\); the spectral tolerance and SF tail
also vanish at each fixed radius. This establishes the physical
comparison without a new normalization cost or an exchange of the
mesh and radius limits. The close-frame theorem remains adopted
only under the bounded-frame hypotheses and selected threshold
stated in CS; no assertion for every preselected spectral cutoff
is introduced.

In SF15, the complex source-side stress vector is correctly
\(\theta\overline T\), so its OS pairing is the original bilinear
physical response. Each retained source vector belongs to the
finite space \(V\), permitting projection of the stress onto that
space before Cauchy--Schwarz. Its dimension is at most both the
frequency count and the CS retained rank. This needs no inverse
eigenvalue bound. A Gram pseudoinverse evaluates the projection
after the null quotient; it does not create a norm estimate.

SF16 is a sufficient remaining bound, not an established one and
not an equivalent reformulation of all of CS33. Under AN10 its
radius exponent gives \(R^{\kappa-2\Delta}\to0\) only after the
fixed-radius approximation errors have vanished in the mesh
limit. A uniform source-family claim correctly puts the supremum
inside that mesh limsup. Even rank one does not bound its remaining
stress amplitude. The unrecentered rank-one expression retains
\(a^{-1/2}R^{3/2}\), and the recentered estimates retain
\(a^{-1/2}R^{1/2}\); neither count alone pays the mesh factor.

## 5. Dependency scope and conclusion

The following is the actual operative reading for this review.
It does not promote existing review labels into a new full audit
of every ancestor. The new deterministic approximation proof has
been checked in full; the inherited Ising analytic theorems keep
their stated hypotheses and prior identities.

| Input | Exact blob | Scope actually checked |
|---|---|---|
| `sct-kernel-response.md` | `ab6a66483a2f77c5729476148818ce14c04bb6f7` | Actual original objects and cutoff restoration SK2--SK18; all complete profiles and remainders SK22--SK27; corrected comparisons SK28--SK29 and exact first-piece decomposition SK30. |
| `sct-annulus-response.md` | `ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a` | Sections 1--3 through the displayed use of AN13, including AN5's allocation explanation, AN7--AN8 source norms, AN10's optional pointwise/pure-power premise, and AN11's actual crossed-plane count. No new proof of AN10 from M0 is claimed. |
| `gram-stress-response.md` | `83a6ad842895e50aa3177008988a791f42a38f09` | GT13--GT21 source projection and fixed-projector Fourier interface; the subsequent error, mesh-first and source-family quantifiers through GT27. The general rank-one nonimplication was independently checked as an elementary Hilbert-space fact. |
| `cubic-stress-response.md` | `ec795479574c975df5d4bf39faf27baa7f34d07a` | Original tensor and OS budget CS4--CS6; Section 7 completely, CS30--CS33, and the stated bounded-frame/selected-cutoff scope. The earlier full close-frame spectral proof is adopted, not newly audited here. |
| `sct-center-response.md` | `1f62e80942d1aa390be51797cbea3ba7d2fedac7` | LF1--330: exact component conventions, actual midpoint inversion, complete correction SR9, support, and odd Taylor formula through SR16. |
| `conformal-shell-phase.md` | `20379617709852cc0a8af2f8f6e15594525df895` | LF1--230: full corrected strain, exact interior cancellation, deterministic derivative/support estimates, and six-cap construction SH14. |
| `diagonal-os-response.md` | `fc15d04a61a85a048f4346d6f7bac748339fa43f` | The initial object and hypothesis statements, then Section 7's exact DO23--DO25 full pointwise-tracefree OS combination and complete-endpoint scope. The earlier spectral proof of its diagonal input is not relabeled as freshly audited. |

No new external theorem is needed for the SF Fourier, Gevrey,
factorial, or finite-span arguments. The inherited Ising pairing,
reflection-positivity, and stress results are used at the precise
scopes above. The optional pointwise decay, same-mesh M0, and
bounded-frame premises remain premises.

The useful new conclusion is a quantitatively paid smooth-source
approximation of the complete recentered response with its correct
radius gain. It does not provide a positive non-Gaussian mass,
the projected stress estimate SF16, compact Ward control, scalar
trace/Weyl control, a finite nonzero common stress normalization,
or a full-mesh conformal field limit. The original joint problem
therefore remains open. These limitations match the manuscript's
claims, and there are no unresolved mathematical corrections from
this review.

## 6. Narrow acceptance of the final publication identity

After the full review and author readback, the parent replaced exactly
the manuscript's pending-review status sentence with its accepted-review
link and scope notice. The reviewer compared the final file bytewise
against `/workspace/scratch/b95d938bf448/batch16-freeze/source-frequency-response.md`.
The complete difference is that one status sentence; every other byte,
including the full mathematical body and source/contribution statements,
is unchanged.

The accepted final manuscript has **24,992 bytes / 577 LF**, Git blob
`2fd40c7707b8a1ccbc154c54df3d5022e3136a19`, and SHA-256
`3c44428c33097c33c30f99572c39b2b997fa47c1fbc5decdc2723d4216b264ff`.
Those identities were independently computed. This status-only identity
check carries the full review above to the final publication body; it is
not an additional mathematical review vote or a rereading claim for
unchanged ancestor proofs.
