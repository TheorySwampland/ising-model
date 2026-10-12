# Independent full review of cubic scalar counterterms and retained contact pairs

**Unit:** Ising 3.3.10. **Batch:** 15, 2026-10-12 UTC.  
**Reviewer:** /root/variance_loss, not the author of CS.  
**Verdict:** **PASS**, with no mathematical or textual change requested
to the frozen manuscript identified below.

The verdict covers every statement CS1--CS33, all 887 LF of the main
manuscript, and its source, independence and failure paragraphs.
It certifies the stated finite algebra, original-state OS/frame
identities and conditional estimates. It does not certify any of the
explicitly unpaid critical amplitude or scaling-limit requirements.
The proofs below are independent reconstructions, not the author's
summary or an author self-check.

## 1. Exact object, coverage and independence

The reviewed mathematical freeze is:

| Item | Identity |
|---|---|
| Main | work/cubic-stress-response.md |
| Git blob | 059c585c7561ab3977224f53bf2d05675a130135 |
| Bytes / LF / CR | 38,339 / 887 / 0 |
| SHA-256 | f934536d84a96c914a3864ef2dbbda84793c1542edd56255db0b6fb55d749916 |
| Immutable local copy | /workspace/scratch/85835e247d5d/batch15-cubic-stress-response-freeze.md |
| Mathematical scope | CS1--CS33, Sections 0--9 |

The repository main and immutable copy were checked byte-identical.
All 887 lines were read continuously in four untruncated ranges,
LF1--250, 251--500, 501--750 and 751--887. Targeted later readbacks
recovered exact notation while preparing this review; they do not
constitute extra independent reviews. No correction to the main was
made or requested.

This branch first completed and mathematically froze its own unrelated
macroscopic-history-loss.md, including a complete author readback.
Its freeze was reported to root and the CS author before this reviewer
first opened CS. That MH freeze is blob
1a9826ab4e4e3b6176db88bfb4d6853696000e15, 36,990 B / 876 LF / 0 CR;
the associated handoff was also frozen first. CS had independently
frozen before this cross-review began. Root assigned the review scope
but supplied no CS derivation. This review did not participate in the
author's mathematical construction. The CS author's separate review
of MH is a different audit of a different frozen proof.

The review retains the original prescribed critical free, zero-field,
unit-coupling nearest-neighbor Ising state on \(\mathbb Z^3\).
Its fixed-mesh infinite-volume local moments are the moments used
in every Gram matrix. There is no temperature, boundary-law, current,
source-index or tensor substitution hidden in the following arguments.

## 2. Actual tensor and complete coefficient interface: CS3--CS6

The diagonal record is
\[
 Q^0_{ii}(x)=\frac{\beta}{2}
       (1-\sigma_{x-e_i}\sigma_{x+e_i}),
\]
and the off-diagonal record has the physical center
\(x+\delta_{ij}\), \(\delta_{ij}=(e_i+e_j)/2\):
\[
 Q^0_{ij}(x+\delta_{ij})=\frac{\beta}{2}
  (\sigma_{x+e_i}\sigma_{x+e_j}
             -\sigma_x\sigma_{x+e_i+e_j}).
\]
The diagonal trace subtraction is on the common vertex grid,
and the raw contraction has multiplicity two on \(i<j\), one on
the diagonal, and no additional volume factor. These are the
original objects in the fully read GT and DO inputs. In particular,
replacing the diagonal by an off-center surrogate would change this
problem and is not done in CS.

Cubic symmetry makes the diagonal expectations equal and each
off-diagonal expectation zero. Hence the pointwise tracefree tensor
has zero mean. This verifies the centering used later in the exact
two-source Fourier formula, including its diagonal pair cancellation.

For each of the six coordinate caps, the full source kernel is
\(\mathbb H^\gamma=w_\gamma\mathbb H\), and the cap is inside the
stress insertion. The cap, legal reflection plane, source cube,
sampled source set and endpoint gap are fixed while the six source
coordinates \(Y=(y,z)\) are differentiated. The assumed bounds are
on every \(\partial_Y^\alpha\), \(|\alpha|\le4\), and spatial
derivative through order two, with spatial scale \(R\). They are
not bounds on just a leading Taylor term.

The DO24/GT20 coordinate OS estimate and the full SK coefficient
count give, for each differentiated raw insertion,
the direct-sum bound
\[
 \mathcal U_{a,4}^\gamma(\mathbb H)
   \le C a^{-1/2}R^{1/2}A_R.
\]
The finite sum over \(|\alpha|\le4\) and integration over the fixed
source cube produce CS6, without changing the power of \(a\) or \(R\).
The extra spatial derivative in CS5 is needed for the improvement
theorem, not for the spectral projection argument.

The relevant RG23, SK22--SK30 and SR5--SR16 passages were checked
with their complete profiles: the exact recentered kernel,
the fixed center terms, corrected and continuous stencils, both
SK30 pieces, midpoint offsets and the entire integral Taylor
remainder. Their amplitudes are \(A_R=C_{f,g}|p|\),
\(C_{k,f,g}|p|R^{-2k}\), or
\(C_{N,f,g}|p|R^{-2N}\), as specified.
The cap derivative and finite-record collar do not disappear
when one uses these bounds.

The later projections need not preserve the fixed local stress-record
form or support; at fixed mesh they still have finite spin-polynomial
representatives. CS applies the local Dirichlet/OS estimate only before
projection, then uses an actual Hilbert-space operator norm.
That distinction is valid throughout CS22--CS32.

## 3. Constructive scalar classification: CS7--CS14

### 3.1 The scalar hypothesis and its genuine centers

Let \(A\) be a signed permutation, with
\(Ae_i=\epsilon_i e_{\pi(i)}\). For the unordered tensor component
\(s=(i,j)\), the character is
\(\chi_A(s)=\epsilon_i\epsilon_j\) if \(i<j\), and one on the
diagonal. Its physical grid transforms with
\[
 n_A(s)=A\delta_s-\delta_{As}\in\mathbb Z^3.
\]
For example, reflecting just one of the two plaquette coordinates
changes the integer anchor as well as the tensor sign. Directly
substituting the two diagonal products in the displayed original
off-diagonal record verifies CS10 with exactly this shift.

CS8 requires each scalar label to remain fixed under all 48
signed permutations. It is stronger than saying that a family of
orientation records transforms among itself. For an individual
center coset \(\eta+\mathbb Z^3\), invariance under coordinate sign
changes gives \(2\eta_i\in\mathbb Z\); invariance under permutations
makes all fractional coordinates equal. Thus the only two
individual invariant cosets, modulo integer translation, are
the vertex and the cube center. This verifies the stated list,
including the cube-center anchor shifts. A face or bond multiplet
does not satisfy this hypothesis with its labels individually fixed.

At finite \(\beta\), either value of a single spin, conditioned on
all other spins, has probability at least
\(p_*=(1+e^{12\beta})^{-1}\). The same lower bound holds after
conditioning on any smaller sigma-algebra, by conditional
expectation. Successively fixing \(m\) sites therefore gives every
finite pattern probability at least \(p_*^m>0\).
Equivalently, this finite-energy statement follows first in free
boxes and then for the fixed finite pattern in their limit.
Consequently any almost-sure equality of the finite local functions
in CS is an equality of their unique finite Walsh expansions.
No faithful infinite-dimensional norm is being asserted.

### 3.2 Group averaging in the presence of template relations

Write the physical relative offset for seed \(\ell\) in component
\(s\) as \(v=z+\eta_\ell-\delta_s\). The proposed action is
\[
 (\mathcal R_A C)_{As,\ell}(Av)=\chi_A(s)C_{s\ell}(v).
\]
The new integer offset is
\[
 z'=Az+A\eta_\ell-\eta_\ell-A\delta_s+\delta_{As}.
\]
Both center hypotheses make this an integer. At the transformed
anchor \(Ax+n_A(s)\), its seed sits at
\[
 Ax+n_A(s)+z'=A(x+z)+A\eta_\ell-\eta_\ell.
\]
CS8 therefore gives the exact intertwining identity
\[
 \mathcal L(\mathcal R_A C)_{As}(Au)
    =\chi_A(s)\mathscr U_A\mathcal L(C)_s(u).
\]
If the actual tensor obeys CS10, the right side is
\(\chi_A(s)^2\mathcal L(C)_{As}(Au)\), which is the original
actual tensor. This is the reason every group image represents
the same function. It does not require the map \(\mathcal L\)
from templates to functions to be injective.

The finite group average is coefficientwise equivariant. All
diagonal relative-offset grids coincide, so subtracting one third
of their coefficientwise trace is legal and commutes with the
group action. The actual tensor is already tracefree, so that
operation also preserves its function. Rotations and the fixed
anchor shifts enlarge a finite support by only a fixed finite
union. Averaging is bounded in total coefficient variation;
the trace projection changes that bound by a fixed numerical
factor. Thus fixed finite support and bounded coefficient families
remain fixed and bounded.

For each seed separately, let \(M_{s\ell}\) be the total mass of
the resulting coefficient array. A reflection in one of the two
off-diagonal axes preserves the component and changes its sign;
the offset permutation leaves the sum unchanged. Hence
\(M_{ij,\ell}=0\). Coordinate permutations make the three
diagonal masses equal, and their coefficientwise trace is zero;
all three are zero. Full inversion has tensor character one,
so the equivariant relative array is even in \(v\). Its first
relative moment vanishes. Returning to integer offsets gives
\[
 \sum_z z_kc^\sharp_{s\ell}(z)
  =\sum_vv_kC^\sharp_{s\ell}(v)
        +(\delta_{s,k}-\eta_{\ell,k})M_{s\ell}=0.
\]
These are exactly the two RG4 cancellations, with the true physical
component and record centers retained.

### 3.3 Why the hypotheses and the analytic regimes matter

The original representation need not have these cancellations.
For the actual six-bond scalar \(B_1\), let
\(B_2=A*B_1\), where \(A(\pm e_j)=1/6\).
Then \(B_2-A*B_1=0\) is an exact local spin identity.
Placing it in component 11 and its negative in component 22 gives
an identically zero covariant tracefree tensor, but the separate
original seed coefficient sums are nonzero. This independently
verifies the nonuniqueness witness and explains why averaging an
equivalent template is necessary.

For the constructed template, applying the already reviewed RG
theorem gives exactly CS14:
\[
 C A_R,\qquad
 C\mathfrak M(a^5/b_a^2)RA_R,\qquad
 C a^{2\Delta-1}R^{1-2\Delta}A_R.
\]
They correspond, respectively, to critical IR, same-sampled M0
plus MMS, and the separate GT10 normalization and pointwise power.
The first is merely bounded at fixed \(R\); the second tends to
zero only if \(a^5/b_a^2\to0\) on the same sampled meshes; the
third tends to zero for the stated \(\Delta>1/2\).
The group argument proves none of these analytic premises.
The four-source norm version follows from the complete capped RG
definition, with every source derivative retained.

A general spin-even seed need not itself have the tensor inversion
character. Here that issue is resolved by the individual scalar
transformation and the equivariant coefficient construction.
The proof does not extend the vanishing claim to orientation
multiplets, divided differences with growing coefficients,
growing stress supports or nonlocal records.

## 4. The original translation coinvariant: CS15--CS16

Finite spin functions have a unique Walsh expansion after reducing
\(\sigma_x^2=1\). Modulo constants, group the nonempty even sets
by their integer-translation orbits. Summing coefficients in each
orbit defines \(\Pi_{\rm tr}\). Each polynomial has only finitely
many terms, so no summability or choice-of-representative limit
is involved. Translating a polynomial permutes each orbit and
does not change its total coefficient.

For any fixed scalar record, a zero-sum finite linear combination
of its translates has zero image. Hence the equivalent template
from Section 3 implies \(\Pi_{\rm tr}I_s=0\), separately for each
component and regardless of relations among the scalar records.

For two-spin sets, a translation preserves their displacement up
to reversal. It does not rotate the displacement. Applying this
to the original records gives
\[
 \Pi_{\rm tr}\widetilde Q^0_{ii}
  =-\frac{\beta}{2}\left(e_{2e_i}
                  -\frac13\sum_k e_{2e_k}\right),
 \qquad
 \Pi_{\rm tr}Q^0_{ij}
  =\frac{\beta}{2}(e_{e_i-e_j}-e_{e_i+e_j}).
\]
The three axis classes are distinct, as are the two plaquette
diagonal classes; both displayed expressions are nonzero.
Thus the tensor cannot belong to the actual finite scalar-record
class under CS8--CS10. The verification uses its true midpoint
and vertex anchoring, although the integer translations vanish
only after passing to the quotient.

This quotient is an algebraic quotient of local spin functions.
It is not the OS quotient and supplies no positive norm, continuum
stress amplitude, lower Ward bound or nonvanishing global
contraction. Those limitations in CS are necessary and correctly
stated. In particular, taking a special coefficient contraction
can introduce its own cancellations even when each local
component has nonzero coinvariant.

## 5. Actual positive frame and contact columns: CS17--CS21

For one fixed cap, work in its original complex OS Hilbert space,
with the inner product linear in the second slot. With
\[
 E_{\{u,v\}}=\sigma_u\sigma_v-G(u,v),\quad
 d_a=b_a^2a^{-3},\quad B_e=d_a[E_e]_\theta,
\]
the map \(J\alpha=\sum_e\alpha_eB_e\) has adjoint
\((J^*V)_e=(B_e,V)_\theta\). Thus \(J^*J\) is exactly the
original GT matrix \(d_a^2\mathsf G\), and
\(JJ^*=\sum_e|B_e\rangle\langle B_e|\) is the corresponding
positive frame operator on the same physical Hilbert space.

If \(v\) is a unit Gram eigenvector of eigenvalue \(\lambda>0\),
then \(\|Jv\|^2=\lambda\) and \(Jv/\sqrt\lambda\) is a unit
frame eigenvector with that eigenvalue. Conversely a positive
frame eigenvector maps back by \(J^*/\sqrt\lambda\).
This proves that the positive spectral projection of the frame
is the actual retained projection defined in GT, including all
normalization factors. OS-null ordinary spin functions are
treated exactly as in GT; no new state or artificial Gram
matrix appears.

Deleting source-pair columns in
\(\mathcal D_{a,\delta}=\{\{u,v\}:a\|u-v\|_\infty\le\delta\}\)
subtracts the positive operator
\(\mathsf E_\delta=\sum_{\mathcal D}|B_e\rangle\langle B_e|\).
The remaining operator is again \(J_{\rm far}J_{\rm far}^*\),
whose Gram is the actual remaining principal submatrix. This
deletes neither a spin nor an Ising bond.

The four-label inequality in GT6, after subtracting the internal
pairing exactly, leaves two cross-plane pairings. If
\(g_{a,R}=\sup_{u,v\in I_a}G(\theta u,v)\), it gives
\(\|B_e\|_\theta^2\le2d_a^2g_{a,R}^2\).
There are at most \(C a^{-3}\) source sites and, for each first
endpoint, at most \(C(1+\delta/a)^3\) possible close endpoints.
Writing \(\eta=\delta+a\) and
\(\mathfrak b=b_a^2a^{-6}g_{a,R}\) therefore gives
\[
 \operatorname{tr}\mathsf F\le C\mathfrak b^2,\qquad
 \|\mathsf E_\delta\|\le\operatorname{tr}\mathsf E_\delta
     \le C\mathfrak b^2\eta^3.
\]
The factors are \(a^{-6}d_a^2g_{a,R}^2\), not
\(a^{-3}d_a^2g_{a,R}^2\). Diagonal pairs are identically zero
after centering and were never included in the count.

The three rows of CS20 have separate hypotheses and consequences:

* Critical IR in \(d=3\), at physical gap \(cR\), gives
  \(g_{a,R}\le Ca/R\). With \(w_R=R^{-1}\), the ratio is
  bounded by \(Cb_a^2a^{-5}\), which need not be uniform.
* Under same-sampled M0 and MMS, use the original radius
  \(L=\lfloor1/a\rfloor\), with \(R_0\) chosen so that the
  gap in lattice units exceeds \(L\). MMS gives
  \(G(z)\le G(Le_1)\) outside that radius. For
  \(\|w\|_\infty\le L/3\), it also gives
  \(G(w)\ge G(Le_1)\); the restricted susceptibility is
  therefore at least \(cL^3G(Le_1)\). The exact same-radius
  M0 bound from GT8 yields
  \(g_{a,R}\le C\mathfrak M a^6/b_a^2\).
  No unsampled mesh or moving-radius interpolation was used.
  Here \(w_R=1\).
* GT10 separately assumes \(b_a=ca^{3-\Delta}\) and the
  pointwise power bound of exponent \(2\Delta\).
  The physical gap gives
  \(g_{a,R}\le Ca^{2\Delta}R^{-2\Delta}\), hence
  \(\mathfrak b\le CR^{-2\Delta}\).
  No M0 premise is inserted into this calculation.

In the latter two rows, divide each cap's frame by \(w_R^2\).
The six traces have a common finite bound \(L_0\), and each
positive deletion has norm at most \(L_1\eta^3\).
These are six scalar trace bounds in six separate OS spaces.
Their numerical sum does not mix reflected states between planes.

The positivity is used correctly: it bounds the operator norm
by its trace. A nonzero projection onto the span of a tiny
positive frame can still have norm one. CS does not make that
invalid inference.

## 6. Buffered spectral control: CS22--CS24

Let \(A,B\) be nonnegative finite-rank operators on one Hilbert
space, \(D=A-B\), and \(\|D\|\le\varepsilon\). Fix \(h>0\).
Let \(P=1_{(h,\infty)}(A)\), \(Q=1_{(h/2,\infty)}(B)\).
On the cross-block \(X=(1-Q)P\),
\[
 B_-X-XA_+=-(1-Q)DP.
\]
Because \(B_-\le h/2\) and \(A_+\ge h\), the operator integral
\[
 X=\int_0^\infty
       e^{tB_-}(1-Q)DP e^{-tA_+}\,dt
\]
converges in norm and has norm at most \(2\varepsilon/h\).
Differentiating the integrand verifies the sign in the
Sylvester equation: its integrated derivative is
\(-(1-Q)DP\). The same exponential separation proves uniqueness,
so the cross-projection is exactly this solution.

Reversing the high/low roles for the levels \(2h\) of \(B\) and
\(h\) of \(A\) gives the gap \(h\) and bound
\(\varepsilon/h\). Splitting the projected vector into its
opposite projection and cross-block then proves both CS22
inequalities. The argument works in the common finite frame
span and extends by zero on the orthogonal complement.
The sign \(D\succeq0\) is not being used as a substitute for
the spectral buffers.

Take the finite direct sum of all \(|\alpha|\le4\) source
derivative \(L^2(Q^2)\) spaces for this cap. The same projection
acts in each fiber, since the plane, source set, cap, mask,
matrix and thresholds were fixed before differentiation.
Minkowski then combines the cross-projection bound with
CS6. For \(h=a\zeta_a^2\), \(\varepsilon\le L_1\eta^3\),
the resulting error is
\[
 C\eta^3a^{-3/2}\zeta_a^{-2}R^{1/2}A_R,
\]
which is CS24. The norm definitions CS23 explicitly contain
the full cap inside every insertion.

At \(\delta=a^{2/3}\) and
\(\zeta_a=(\log(2/a))^{-1/2}\), one has
\(\eta^3\le8a^2\), giving
\(Ca^{1/2}\log(2/a)R^{1/2}A_R\).
The scalar example \(A=h+\varepsilon/2\),
\(B=h-\varepsilon/2\) has \(D>0\) and small
\(\varepsilon/h\), but its projections above \(h\) differ by
one. This correctly rules out the proposed unbuffered
inference without claiming a physical Ising counterexample.

## 7. Six-spectrum gap and the same-cutoff comparison: CS25--CS29

At fixed \(a,R\), each positive eigenvalue in \([h,2h]\)
costs at least \(h\) from the total six-cap trace budget.
The number \(m\), counted with multiplicity, is at most \(L_0/h\).
Inserting these values between the endpoints partitions the
interval into at most \(m+1\) intervals, allowing zero lengths
from repetitions. A largest interval has length at least
\[
 \frac{h}{m+1}\ge\frac{h^2}{L_0+h}.
\]
Its midpoint has distance at least half this amount from
every listed eigenvalue. Its distance from either outside
endpoint is also at least half the chosen interval length;
an eigenvalue just outside \([h,2h]\) is farther still.
Zero eigenvalues are below the interval. This proves CS25
for every cap simultaneously, including repeated values and
endpoint eigenvalues. The leftmost tie convention defines a
threshold at every real mesh; no continuity in \(a\) is needed.

Suppose now only that the original \(A\) has spectral distance
\(g>0\) from \(s\). For \(P=1_{(s,\infty)}(A)\) and
\(Q=1_{(s,\infty)}(B)\), the two cross-block equations have
gaps at least \(g\):
\[
 A_+\ge s+g,\quad B_-\le s;\qquad
 A_-\le s-g,\quad B_+>s.
\]
Repeating the two convergent integrals gives
\(\|(1-Q)P\|,\|(1-P)Q\|\le\varepsilon/g\).
The identity
\(P-Q=P(1-Q)-(1-P)Q\) yields the valid bound
\(\|P-Q\|\le2\varepsilon/g\). No gap of \(B\) has been
assumed. Equal retained dimensions, when the final bound
is below one, are only a consequence of this estimate.

Substitution of the selected gap and \(\varepsilon\le L_1\eta^3\)
proves the original-frame/far-frame projection bound
\(C\eta^3h^{-2}\). Acting on the complete raw source norm
then gives
\[
 |\mathcal N_{\rm full}^\gamma-\mathcal N_{\rm far}^\gamma|
   \le C\eta^3a^{-5/2}\zeta_a^{-4}R^{1/2}A_R.
\]
This is CS28. No derivative of a spectral projection, eigenvalue,
selected gap or mask is taken.

For the explicit all-real-mesh choice
\(\delta_a=a^{11/12}\) and logarithmic \(\zeta_a\),
\(\eta^3\le8a^{11/4}\). The stress-norm error is thus
\[
 C A_RR^{1/2}a^{1/4}[\log(2/a)]^2,
\]
and the projection operator error is
\(C a^{3/4}[\log(2/a)]^2\). Both tend to zero at each
fixed large \(R\), proving CS1--CS2 and CS27--CS28.
The physical deletion radius tends to zero, while
\(\delta_a/a=a^{-1/12}\) tends to infinity. This is a growing
number of deleted source-pair indices, not an enlargement of
the stress-record class considered in CS14.

The six cap norm differences have a common vanishing upper
bound. Therefore their sums have equal mesh-first limsups,
also when that extended-real value is infinite. With a common
source envelope and uniformly bounded complete kernel family,
the same error is uniform before taking the supremum:
\[
 \limsup_{a\downarrow0}\sup_{(f,g)\in\mathcal K}
        \sum_\gamma\mathcal N_{\rm full}^\gamma
 =
 \limsup_{a\downarrow0}\sup_{(f,g)\in\mathcal K}
        \sum_\gamma\mathcal N_{\rm far}^\gamma.
\]
The envelope, finite source sets and six planes must be chosen
before the common spectral selection. This is exactly the
ordered uniform-family hypothesis in CS29.

This equality holds for the selected threshold in the
factor-two band. It does not prove equality with the original
preselected threshold at the band's endpoint. For the latter
only CS24 is established. Under sampled M0, every mesh limit
here retains that same sample set. Under the GT10 pointwise
premise, these estimates apply to all real meshes without
adding M0 or extracting a subsequence.

## 8. Full signed source reconstruction: CS30--CS33

For \(|h|,|j|\le\rho\), the original centered source has
the exact unordered-pair expansion
\[
 A_a(h,j)=\sum_e\alpha_eB_e,\qquad
 \alpha_{\{u,v\}}=a^3[h(au)j(av)+h(av)j(au)].
\]
Multiplying by \(B_e=b_a^2a^{-3}[E_e]_\theta\)
recovers the original \(b_a^2\)-normalized spin-pair source.
The \(u=v\) contributions are exactly zero before masking.
The mask is a coordinate restriction of this finite vector;
near and far terms are not assumed OS-orthogonal.

The individual coefficient is bounded by \(C_\rho a^3\).
Combining the pair count with
\(\|B_e\|\le\sqrt2\,b_a^2a^{-3}g_{a,R}\) and using the
Hilbert triangle inequality proves
\[
 \|A_a^{\rm near}\|\le C\mathfrak b\eta^3,\qquad
 \|A_a^{\rm far}\|\le C\mathfrak b.
\]
This is a direct bound on the masked sources, not an assertion
that coordinate restriction contracts the OS norm.
For both bounded-frame premises it becomes
\(Cw_R\eta^3\) and \(Cw_R\), respectively.
Because \(|\rho e_k|=\rho\), these constants are independent
of the source Fourier frequencies.

By contrast, the ordinary Euclidean coefficient norm really
does contract under the mask. Indeed, \(O(a^{-6})\) coefficients
each of size \(O(a^3)\) have uniformly bounded squared
Euclidean norm. In the actual far Gram matrix,
the part of \(J_{\rm far}\alpha_{\rm far}\) at eigenvalues
at most \(\ell\) has squared OS norm at most
\(\ell\|\alpha_{\rm far}\|_2^2\). Thus its norm is at most
\[
 C\sqrt\ell\le C\sqrt a\,\zeta_aw_R
\]
for the selected cutoff. This calculation retains the exact
physical remaining Gram matrix and its OS-null directions.

The smooth compact source kernel has the exact original
Fourier expansion on \(Q^2\), multiplied by \(\rho(y)\rho(z)\).
At fixed mesh the near/far mask is a finite linear operation
on sampled pair coefficients. It commutes with this expansion;
it is not a discontinuous continuum kernel subsequently
differentiated in \(Y\).

In six source dimensions,
\(\sum_{k,l}(1+|k|^2+|l|^2)^{-4}<\infty\).
Cauchy--Schwarz with this sum and Hilbert-valued Parseval
bound the response series by the \(L^2\) norm of every
source derivative through order four. Equivalence of the
finite derivative sum with the Fourier weight changes only
the fixed source-cube constant. For the near source, combine
its bound \(Cw_R\eta^3\) with the raw norm CS6. For the
discarded low far spectrum, combine
\(C\sqrt a\,\zeta_aw_R\) with CS6. This proves
\[
 |\mathfrak R^{\rm M}-\mathfrak R_{{\rm far},+}^{\rm M}|
 \le Cw_RR^{1/2}A_R
       [a^{-1/2}\eta^3+\zeta_a],
\]
including the complete signed, nonseparable kernel.
The same estimates show absolute convergence at every
fixed mesh before any limiting statement.

For the retained far source, move its self-adjoint orthogonal
projection onto the stress in the OS pairing. Its source norm
is at most \(\|A_a^{\rm far}\|\le Cw_R\), so the same
four-derivative Fourier argument gives
\[
 |\mathfrak R_{{\rm far},+}^{\rm M}(\mathbb H)|
   \le Cw_R\sum_\gamma
           \mathcal N_{\rm far}^\gamma(s_{a,R};\mathbb H).
\]
For complex coefficients the original OS conjugation is
retained; the real pair mask and the spectral projection of
the real Gram commute with conjugation. None of these steps
requires a positive signed stress response.

At the explicit cutoff, the near-source error has factor
\(a^{-1/2}\eta^3=O(a^{9/4})\), and the low-spectrum error
vanishes logarithmically. This direct physical estimate
justifies changing the sufficient Gram cutoff within its
factor-two band. It does not rely on a false hard-threshold
norm continuity claim.

Under GT10, \(w_R=R^{-2\Delta}\). If the remaining complete
retained norm had the additional bound
\(C_{f,g}|p|R^\kappa\), with one constant for all sufficiently
large fixed \(R\) and \(\kappa<2\Delta\), CS32 would bound
the limiting signed shell by \(CR^{\kappa-2\Delta}\).
CS31 first removes the mesh error, and only then may
\(R\) tend to infinity. This proves the conditional implication
CS33 and, through CS29, its equivalence to the corresponding
original-frame GT27-form bound at this selected cutoff.
The norm bound itself remains unproved. A uniform source
family separately needs its stated inner supremum and
common constants.

No choice \(R=R(a)\) is used. No result here pays a fixed
positive-separation Gram criterion, all higher source degrees,
characteristic-source Ward identities or the full conformal
problem.

## 9. Source ledger and actual reading

All source adoption below is within this unit, except the explicitly
identified primary theorem excerpt. Other units and AGENTS2 were not
read for this review. The current required entry and both full inputs
were read before this branch's batch-15 research and retained as the
task contract; they were not replaced by their summaries.

| Source | Exact blob | Actual reading and adopted scope |
|---|---|---|
| ENTRY.md | 8633b7b257526c0bf5c3981cff29df5024cd8a23 | All 472 LF this batch, including recovery of a clipped display with LF190--350; exact full original target and current task scope. |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | All 18 LF this batch. |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | All 23 LF this batch. |
| Repository guide | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | All 30 LF of the exact root-supplied batch15-remote-repository-guide.md. |
| retained-gram-response.md | b26a0c0f594b0f3dcd10306e0c9494cee675ebe1 | All current 722 LF freshly read for this review. Actual bounded finite-even input theorem, RG4 cancellations, complete caps/collars, centers, separate analytic premises and full source norm. |
| retained-gram-response-review.md | 22520625bf8344f3e05656e9d580ba55764b7386 | This reviewer's own complete batch-14 nonauthor audit at the corrected 707-LF freeze 1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88 is reused; no new independent vote is claimed. Current RG main was freshly read in full. |
| gram-stress-response.md | 83a6ad842895e50aa3177008988a791f42a38f09 | All 737 LF freshly read for this review, in LF1--250, 251--500 and 501--737. Exact source coefficients, actual original Gram, four-label bound, same-sampled M0 argument, retained projections, Fourier identity, raw norm and quantified criterion. |
| gram-stress-response-review.md | aaac12113c6867fe16cc714a7ad9d6b58502aa68 | Existing full nonauthor review metadata and mathematical identity checked; not freshly read here and not counted as this reviewer's new full audit. Its reviewed GT input is also checked directly in the complete current GT main above. |
| diagonal-os-response.md | fc15d04a61a85a048f4346d6f7bac748339fa43f | All 316 LF freshly read. Full DO1--DO28 proof and complete original coordinate OS interface; reviewed older two-normal inputs are reused at this interface, not recertified as a new spectral theorem. |
| sct-annulus-response.md | ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a | LF1--660 continuously, including AN1--AN29, the actual finite two-crossing allocation, caps/source propagation, four-derivative Fourier proof and uniform-family criterion. This is not a full 811-LF read. |
| sct-kernel-response.md | ab6a66483a2f77c5729476148818ce14c04bb6f7 | LF150--745 continuously after joining the actual read ranges. Exact SK7--SK15 Fourier normalization/identity, six caps and endpoints, complete recentering and integral profiles, all source derivatives, both SK30 pieces and the displayed SK31 interface. This is not a full 915-LF read. |
| sct-center-response.md | 1f62e80942d1aa390be51797cbea3ba7d2fedac7 | LF85--310 continuously. Actual raw contraction, SR5--SR16 midpoint inversion and anchor correction, corrected half-step strain, exact Taylor remainder and complete derivative profiles. This is not a full 748-LF read. |

The fixed batch baseline is main
130f3e61688ddd472afa8d188106836ecd306800,
root tree 51a60e642994ecc0deac2476b6a096fcdd6f7a28,
research tree 4ce121c9ca0f3471e73e09798bc01c8b6a9f7aa9
and owned tree 693ed8d0d70b38c687e1b3cd7775e3e4810446ca.
Current source identities were checked rather than inferred from
filenames. The CS main remained equal to its stated freeze.

For the IR and MMS premises, the reviewer freshly opened
[Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2).
The adopted passage is the displayed original nearest-neighbor
zero-field/free-limit setup, the MMS footnote and infrared bound
(1.6), HTML LF33--65. The browser displayed LF0--158; no full-paper
read is claimed. The MMS comparison uses the \(\ell^1\) and
\(\ell^\infty\) endpoint inequalities exactly as in Section 5;
the infrared power is \(d-2\). No later lower-bound, exponent,
bubble or non-Gaussian conclusion from that paper is imported.
These passages verify the IR and MMS inputs; M0 and GT10 remain
separate conditional assumptions. The group, quotient, pair-count
and spectral estimates above are proved directly in this review.

No new mathematical conclusion is imported from the old ST/SB
candidate-screen paragraphs. The already reviewed DO/GT
coordinate estimate is the operative input. The old failure
of an extra spectral power is not counted as a new result,
and no old numerical test or finite checker was rerun.

## 10. Verdict boundary and review completion

The following potentially consequential inference errors were
checked and are absent:

* Individual cubic scalar records are distinguished from orientation
  multiplets; their actual center cosets and anchor changes are kept.
* An equivariant equivalent template is constructed without assuming
  uniqueness of the original scalar-record representation.
* The original nonzero quotient identifies only integer translations,
  and is not promoted to an OS or Ward lower bound.
* Near-pair removal is a positive suboperator of the original frame,
  not a change of spin state or a small-range-projection assertion.
* IR, same-sampled M0/MMS and GT10 pointwise normalization remain
  separate hypotheses with their different mesh scopes.
* Buffers are retained for arbitrary preselected thresholds; a gap
  is actually constructed for the same-cutoff comparison.
* Six cap spectra are combined only as numbers for selecting a
  common threshold; physical OS spaces remain separate.
* Every complete cap and all four source derivatives occur in the
  retained norms and signed response; the pair mask is not
  differentiated as an unstated continuum coefficient.
* The final condition still concerns the remaining actual retained
  stress and remains unpaid. Mesh-first limits and the uniform
  source-family quantifiers are not weakened.

Accordingly the complete frozen CS manuscript receives **PASS**.
Its proved content is the constructive finite scalar exclusion,
the positive actual-frame contact estimate, the buffered and
selected-gap retained-norm comparisons, and the paid reconstruction
of the original signed two-field response under the stated premises.
This is not a proof of CS33, a nonzero finite stress amplitude,
compact Ward identities, scalar trace/Weyl identities, or the
full higher-source theory.

The original target still requires one fixed normalization and
exponent in the stated range, all real meshes without extraction,
convergence in \(\mathcal S'\) and every real Schwartz mixed
moment, a nonzero non-Gaussian limit, the full scalar OS axioms
and clustering, smooth separated kernels, the prescribed
normalized two-point function, and every finite-admissible
Möbius transformation including special conformal transformations.
None of those open conjunctions is certified by this PASS.

The reviewer authored only this independent review file for the
CS task. No CS main or handoff, navigation file, other unit,
commit or forum item was changed. The finished review receives
a complete file readback before its exact identity and verdict
are handed to root and the CS author.
