# Review of the logarithmic support-entropy criterion

Research date: 2026-10-08. Unit: Ising 3.3.1.

**Verdict: PASS for (HE1)–(HE24), with their stated source geometry,
selected radii, fixed-patch quantifiers and unproved entropy premise.**
The complete final [main proof](horizon-entropy-clearing-criterion.md)
was read and its calculations reconstructed. This review binds:

- SHA256 `64257b47f744204d96c1f057ea8bc0cbebb5589f135a998bf77fcd3e6fcabe8a`;
- Git blob `fdd4af53822352f0f48a36c21ba772cb2671ea10`;
- 22,490 bytes.

The reviewer previously worked on related scratch derivations of the
entropy cutoff and reflected comparison. This is a mathematical audit
of the final composed proof, including its complete enlarged-patch
argument; it is not a claim that the reviewer had no involvement in
the preceding research. The separate fixed-patch reconstruction was
also read, but its pass label is not used in place of the checks below.
No numerical test or simulation is needed for these analytic claims.

## 1. Sources and actual reading scope

The peer inputs were originally fetched read-only at
`18cfbfb38e5737cf6ed73278376a59634ab1a7a2` or its identical preceding
proof checkpoint. Their materialized bytes were checked again with
Git blob hashing during this review:

| Input | Git blob | Directly inspected material used here |
|---|---|---|
| Unit 2, plane-vacuum-clearing.md | `f858933975587f6cb144c791107958c9fa82beb7` | Bulk localization and original opposite-block geometry; complete support-density appendix (53)–(61), including the exterior factor and original-state passage |
| Unit 2, plane-clearing-covariance-flow.md | `b3a403900caa68a4424fabf44e63fd845711e4ca` | Entire main proof through (79) over the preceding refresh; rooted profile identities, posterior comparisons, full adapted-ridge derivation and all-radius plane contact constants re-used here |
| Unit 3.3.3, square-root-plane-contacts.md | `77a199ed444beac95363118679e9e1748b455c94` | Selector and its bounded/unbounded record split, SQ6–SQ14, its actual normalization and stated logarithmic-Hardy dependency |
| Unit 2, visited-deletion-loss.md | `5643076271f091a8193151ca2ae1a05f827703af` | Complete compact-source response argument (16), re-read directly for its arbitrary fixed observation box and comparison to the original defect |
| Unit 2, endpoint-schur-corrector.md | `12f95767dd4b2a8f2e3b6719808085492b148764` | Positive covariance-metric argument and positive-source angle (23)–(25), including zero source coordinates and defect endpoints |

The own-unit positive fourth-root source norm, integer translation
cover and additive-gradient formula (13) in
[defect-norm-spatial-converse.md](defect-norm-spatial-converse.md)
are inherited analytic inputs. The gradient proof and its subcritical
to critical-free passage were re-read; its unrelated stronger
Hilbert–Schmidt conclusion is not a premise. Exact primary provenance
and immutable source locators remain in the
[source record](../input/sources/horizon-entropy-clearing-criterion.json).
This review does not claim to have newly re-proved every historical
primary theorem underlying those accepted inputs.

## 2. Original law and entropy cutoff: (HE1)–(HE9)

The two smooth profiles are fixed, nonnegative and supported in the
stated opposite blocks. Their sum, its variance and its normalized
fourth defect remain the original ones when the queried patch or
remaining graph changes. The enlarged observation rate is a_R, not
a_(LR), and the source is not retuned to scale LR.

The likelihood in (HE2) is the density of the positive-contact bulk
submeasure. Its mass is at most one and is not divided by that mass.
The common exterior partition factor cancels only in the ratio, not
in the two component probabilities. The plane law includes ordered
diagonal endpoints with a retained marked root. Therefore it always
has positive queried contact, while the bulk law has a separate
zero-contact sector. The inherited component localization justifies
the countable finite-support laws at every fixed original source.

The entropy quantity uses L log_+ L and is nonnegative, possibly
infinite. For B>1, its tail gives E[L 1_(L>B)]<=H/log B. The low-density
part is bounded by B times the plane Laplace transform. The bulk
zero-contact term is bounded independently by C/L. With
`B=sqrt(1+t/(32L))` and the original-clock bound c_(R,S)<=32L, these
three terms are exactly those of (HE4). In particular the factor two
comes from log B=(1/2)log(1+t/(32L)); no probability normalization is
missing. An infinite entropy gives only the stated extended inequality.

The exact clearing Laplace identity is first passed at fixed R,L,t.
The proof then applies the entropy cutoff directly to the resulting
original-state support law. It does not infer convergence of finite-box
entropies, and does not posit a new infinite adaptive current process.

At T_R=delta_R^(-1/336), fixed L gives
`log(1+T_R/(32L))~log(1/delta_R)/336`. Thus (HE5) implies the
cross-clearing limit (HE6) with exactly the stated outer-box, R, then
L order. The distinction from UI is correct: sublogarithmic entropy
relative to this growing horizon and general UI do not imply one
another. The criterion alone does not exclude a weak-limit zero
contact atom at every fixed threshold.

## 3. Enlarged-patch spatial inputs: (HE10)–(HE14)

The selector has 16R<=n<16(R+1), and its genuine past-scale estimate
ends at n. For n<r<=B_LR, axial monotonicity gives q(r)<=h, while the
desired power-shaped factor is bounded below by a positive constant
depending only on fixed L. This correctly extends the envelope over
the finite displacement range needed here without inventing an
unbounded-range power law. MMS transfers it to arbitrary directions.

The additive gradient is bounded by a fixed multiple of
q(floor(|x|/4))/|x|. Applying the same finite-range envelope at that
comparison radius gives the second line of (HE11). Sites within a
fixed lattice radius are absorbed by hR^(3/2)>=c. Normal translation
paths in the later slab calculation remain within a fixed O_L(R) box.

The near plane sum has radial integral r^(-1/2), producing
hR^2 rho^(1/2). The far sum for G^(3/2) has dyadic summand
h^(3/2)R^(9/4) r^(-1/4), producing
h^(3/2)R^2 rho^(-1/4). The onsite term fits the near estimate. These
are two-dimensional sums on the same plane and do not import a
three-dimensional squared-kernel bound.

The two source blocks have pair distances of l1 length at most 12R,
so their lower covariance bounds are inside the actual selector
cutoff. The plane variance lower bound uses the smaller Pi_R subset;
there is no unsupported lower correlation estimate at distance LR.

The response estimates retain the correct dimensions: R^(-3) for
the original bulk source and R^(-2) for the plane source. Translation
averaging occurs only in the original state. Its compact envelopes
are bounded by finitely many integer translates of a positive bump
below the fixed original source, using the positive fourth-root norm.
The number of translates may depend on L but not R or the realized
record. The proof does not require the original source to be positive
on the whole enlarged slab. The inherited finite lower defect bound
passes at fixed source to give (HE14), used only at the microscopic
cutoff, not as a positive limiting defect amplitude.

## 4. Profile, slab and ridge estimates: (HE15)–(HE22)

The finite mixed-root second-loss identity and mixed annealed
contraction apply to the enlarged finite index set with the same
original source and rate. Entrywise GKS controls the two-point kernel;
no pathwise monotonicity of a fourth cumulant is assumed.

I separately checked the powers in both bracket budgets. For the
bulk source, the near unnormalized sum is bounded by
R^2 times (R^3h)^2 times hR^2 rho^(1/2); multiplication by
a_R^2/V_R cancels all R,h factors. The far sum uses
sqrt(U_w F_w)<=C_L sqrt(D_R h) and the far G^(3/2) sum; the same
normalization leaves sqrt(delta_R) rho^(-1/4). For the plane source,
V_p~_L R^4h, F_p<=C_LR^2h and U_p<=C_LD_p/R^2 give precisely the
same cancellation with delta_p. Choosing
rho=max(R^(-1),delta_source^(2/3)) and applying (HE14) proves (HE16),
with constants independent of time T.

The normal-shift variance is bounded by C_L(|k|/R)^(1/2). The exact
lattice slab average has source height at most
C/(epsilon R sqrt(V_p)) and total coefficient mass at most
C_LR^2/sqrt(V_p). Keeping the fourth source slot summed, rather than
bounding all four slots by their maximum, gives the cubic height
cost in (HE17):

    D(S_epsilon)<=C_L D_R/(epsilon^3 R^4 V_p^2)
                  <=C_L delta_R epsilon^(-3).

The formula remains a valid upper bound if epsilon R<1, when the
exact average is simply the original plane variable. For small epsilon
the normalized slab has norm bounded away from zero. The positive-source
angle theorem applies to these two actual nonnegative-source variables
and gives (HE18) at epsilon=delta_R^(2/7). Defects outside a small
neighborhood of zero are harmless because delta_p<=1.

The discrete smoothing exponents are correct. The kernel has
L^(5/4) norm at most C_LR^(-2/5); five-fold Young therefore bounds
the diagonal of K_A^5 by C_L/R^2. Its use for K_A^(5/2) is spectral
PSD calculus, not entrywise positivity of a fractional power. The
source/covariance block gives ||K_A^(1/2) beta_eta||_2<=1 even when
K_A is singular or source sites have been deleted. The three-term
resolvent expansion then proves the full eta dependence in (HE20).

The backward ridge eta=(T-t)^(-1) cancels the drift exactly and uses
the post-query inverse. Its norm is at most T-t. Entrywise covariance
loss bounds Delta K applied to a signed predictable coefficient by
the positive plane-source jump; it does not require Delta K to be
PSD. Since a_R V_p<=C_LR^2, (HE16) and (HE20) leave exactly
T^2 delta_R^(1/3) and T^4(1+T)^4 delta_p^(1/3). Substitution of
(HE18) proves (HE21). At T_R, the exponents are 55/168 and 1/42,
so (HE22) follows. The supremum is outside the expectation, as stated.

All these spatial comparisons are made in the original infinite
state. At each fixed R,L,T_R, finitely many source moments pass to
the genuine free-box experiments; a sufficiently late volume tail
may depend on all three parameters. The finite identities then pass
with their existing complete-record limits. This supplies a proved
fixed-L extension, with no uniformity in L and no choice L=L(R).

## 5. Reflected complete-plane comparison: (HE23)–(HE24)

Reflection fixes the closed ordinary L2 span of plane spins. The
two reflected bulk observables therefore have the same projection
g_R. Apply reflection positivity to M_u-g_n for finite plane-linear
approximants g_n and pass in ordinary L2. The limiting reflection
form is C_R-||g_R||_2^2, which proves (HE23). This avoids any
unneeded assertion about infinite half-space conditional independence.

For the independent erasure mask, reflection fixes the complete
observed record pointwise. Both posterior means coincide, as do
the two deterministic masked-linear projections. Consequently
P_t(u,v)-Q_t(u,v)=(P_t(w,w)-Q_t(w,w))/4>=0.

The complete-plane projection dominates the masked-linear projection
for a precise Hilbert-space reason: averaging any deterministic
masked-linear score over its independent mask puts that score in the
finite plane-linear span. Hence M_u-g_R is orthogonal to every masked
linear score on the joint spin/mask space. Its projection there is
zero, so Q_t(u,v)<=||g_R||_2^2.

The current-hit correction has nonnegative entries for nonnegative
sources. This gives 2S_t(u,v)<=S_t(w,w) without requiring its matrix
to be PSD. Combining this with the preceding quarter identity and
the exact cross-clearing identity gives

    N_R<=E C_after(u,v)+S_t(w,w)/2
                         +(P_t(w,w)-Q_t(w,w))/4
       <=E C_after(u,v)+(H_t(w,w)-Q_t(w,w))/2.

The final step uses P_t(w,w)>=Q_t(w,w). The exact erasure-regression
lower bound Q_t(w,w)/V_R>=q_(R,L)(t) then proves (HE24), including
its factor one half and the unchanged original V_R normalization.

The quantities involving a finite observation patch pass before the
scale limit. The complete-plane projection is defined in the original
state; it need not be approximated by patches uniformly in R. At T_R,
(HE6), (HE22) and C_R/V_R<=1/2 bound the radius limsup of N_R/V_R
by C'/L. This quantity itself does not depend on L. Only after taking
that limsup is L sent to infinity, proving the conditional (HE7).

## 6. Scope retained after review

The entropy condition (HE5) is not proved, neither by the cutoff nor
by the companion straight-support calculation. The stronger peer
plane contact results and the reconstructed fixed-L window are
credited as such. The new deduction concerns an original support-law
entropy rate matched to a proved horizon and its reflected linear
cross consequence.

No Gaussian branch is contradicted merely by this conditional
criterion. It proves neither original bulk likelihood UI nor an
unconditional nonzero defect, all-strength environment convergence,
full-sequence field convergence, prescribed power normalization,
the complete OS requirements or conformal covariance. The original
O1–O5 target remains open. No other unit was modified.
