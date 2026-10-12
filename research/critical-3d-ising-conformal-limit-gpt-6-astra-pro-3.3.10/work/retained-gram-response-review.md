# Independent full review of retained Gram improvements

**Unit:** Ising 3.3.10. **Batch:** 14, 2026-10-12 UTC.  
**Reviewer:** /root/variance_loss. **Author:** /root/gram_response.  
**Verdict:** **PASS for RG1--RG33 and the complete corrected manuscript**
at Git blob **1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88**,
after the coefficient-cap definition correction described below.
The initial freeze received a request for that correction; it is
not retrospectively labeled an unqualified PASS.

The result is a conditional invariance theorem for the actual
retained OS stress criterion under a specified bounded finite
local class. It does not prove GT27, stress conservation, a
nonzero Ward amplitude, or the original conformal scaling limit.

## 1. Exact object, complete reading and independence

The initial [main](retained-gram-response.md) freeze was Git blob
**8e8dec274ad3db5bcb334eafc00994bab2abda55**,
**27,810 UTF-8 bytes /694 LF /0 CR**, SHA-256
63efb3a4a8178dc2c51785f6831380c6ef13cb481580da6cd4552d16d4626578.
Its byte-identical scratch copy remains at
/workspace/scratch/85835e247d5d/batch14-retained-gram-response-freeze.md.
The reviewer read every line in continuous displays 1--245,
246--490 and 491--694, including all proofs, sources and failure
paragraphs. No part of this full read was clipped.

The corrected freeze contains **28,315 bytes /707 LF /0 CR**,
with SHA-256
20db59cce804a665227c0fa9b79f82ca2ef80da1370168447dc55fd2d015d752.
Its byte-identical scratch copy is
/workspace/scratch/85835e247d5d/batch14-retained-gram-response-cap-freeze.md.
The reviewer verified the entire exact diff against the fully read
initial freeze and read the new definition in its complete local
context. The sole change replaces the two-line reference to GT18
by its explicit capped definition and fixed-parameter convention.
Thus the complete corrected object is covered, rather than a
summary of its mathematics.

The current ENTRY, input/problem.md, input/README.md and exact
root-supplied repository guide were read completely in this batch.
The baseline is **63a39a234d604e289221b6c7de66893e6e23f8b2**,
owned tree **c50aca2ecf75e2e09581dd04b7b5e7e41f1f1e60**.
The original fixed-state, all-real-mesh, one-normalization target
has not been replaced by a conditional stress statement.

This reviewer froze the separate HV proof before opening RG.
The RG author supplied no HV derivation; this reviewer supplied
no RG derivation before its mathematical freeze. Root supplied
the direction and independent review assignment, not a proof.
The cap correction below is explicitly a review contribution.
The concurrent RG review of HV is a separate proof audit.
Neither author readback counts as another independent vote.
No simulation, old proof checker or finite enumeration was run.

## 2. Required correction: the cap is part of this norm

In the initial freeze, RG20 defined the correction norm using
\(\mathbb H^\gamma=w_\gamma\mathbb H\). The sentence before
RG21 instead referred to GT18 with raw insertion \(T\), while
RG21 and RG24--RG26 used the argument \(\mathbb H\) without
the cap. GT18 itself does not automatically insert a cap.
Taken literally, those two norms did not concern the same
coefficient, and an uncut shell can cross the chosen plane.
Projection contraction alone cannot repair that mismatch.

The corrected definition now reads
\[
\mathcal N_{a,4,+}^{\gamma,T}(\mathbb H)^2
=\sum_{|\alpha|\le4}\int_{Q^2}
 \|P_+^\gamma\theta_\gamma
 T_a(\partial_Y^\alpha\mathbb H^\gamma(\cdot;Y))
 \|_{\theta_\gamma}^2\,dY.
\]
It explicitly evaluates GT18 at \(\mathbb H^\gamma\).
The cap, plane, source set, Gram matrix, threshold and projector
remain fixed during \(Y\) differentiation, and the convention
applies to every subsequent occurrence. This exactly resolves
the request. There is no second mathematical correction.

## 3. Actual even local records and the two crossings: RG2--RG9

The finite support, bounded coefficients and spin-evenness are
substantive hypotheses. Every such record has a finite exact
Walsh expansion in even spin monomials. Subtracting its mean
removes the empty term and leaves centered even monomials.
Reflection need not preserve the seed as a scalar; it permutes
the finite spin support and conjugates its coefficients in the
actual OS form.

The reviewer rebuilt the allocation input to AN5 through MI17.
For even source sets \(A,B\), the product \(Z_AZ_B\) is the
sum over currents with boundaries \(A\mathbin\triangle B\)
and empty boundary, restricted to total-current components
having even \(B\)-parity. One way to see the equality is to
label the total current's parallel edges: feasible red-edge
boundary assignments are affine fibers of the same incidence
map over \(\mathbb F_2\), and hence have equal size.
No source partition function is divided out.

In the covariance difference, a failing component has odd
intersection with both lists. It therefore contains a cross
connection between some label \(x_i\) and \(y_j\).
Union over that first cross pair and switch its two endpoints.
After dividing by the original \(Z_\varnothing^2\), this gives
\[
0\le\operatorname{Cov}
   (\sigma_{\boldsymbol x},\sigma_{\boldsymbol y})
\le\sum_{i,j}G(x_i,y_j)\,
 \mu(\sigma_{\boldsymbol x\setminus i}
                  \sigma_{\boldsymbol y\setminus j}).
\]
The residual total number of labels is \(m+n-2\).
The finite pairing inequality from M bounds this moment by
the sum over its \((m+n-3)!!\) pairings.
Both residual lists have odd cardinality, so every pairing
contains another cross pair. That factor is at most \(g_*\);
the first selected factor is also at most \(g_*\), and all
remaining two-point functions are at most one. This proves
the coefficient \(mn(m+n-3)!!\) in RG6.

Repeated labels within a list are compatible with the parity
and pairing argument. The later separated supports have no
cross-list coincidence. All these statements hold first in
finite free graphs and then for fixed local lists in the
prescribed free limit.

Taking absolute values only after the finite Walsh expansion
proves RG8 with a constant depending on the fixed records.
It does not assign entrywise positivity to signed-record
covariances. For a centered sum \(V=\sum h_{\ell,x}B^\circ_{\ell,x}\)
whose full supports lie on one side of a legal site plane,
reflection positivity and this covariance bound give
\[
0\le\|V\|_\theta^2
\le C_Bg_*^2\left(\sum_{\ell,x}|h_{\ell,x}|\right)^2.
\]
The square root gives RG9. Without exact mean subtraction,
the product of vacuum means would invalidate this estimate.
Ordinary variance is not being used as an OS norm.

## 4. Exact stencil transfer, component centers and cap: RG10--RG14

The component grids are kept as
\(\Gamma_s^a=a(\mathbb Z^3+\delta_s)\), with diagonal
\(\delta_s=0\), off-diagonal
\(\delta_{ij}=(e_i+e_j)/2\), and contraction factors one
and two respectively. All translations in a stencil are
integer translations on that component's own grid.
There is no inserted volume factor or divided derivative.

Reindexing \(x+z\) in a finite coefficient sum gives
\[
h_{s\ell}(u)=\sum_zc_{s\ell}(z)H_s(u-az).
\]
Its total sum over the translated component grid is zero
by \(\sum_zc_{s\ell}(z)=0\). Thus replacing every remaining
record by \(B^\circ_{\ell,x}\) changes the sum by exactly zero.
The same argument holds for an already capped coefficient.

Taylor's integral formula, together with both stencil moments,
gives the exact identity
\[
h_{s\ell}(u)=a^2\sum_zc_{s\ell}(z)
 \int_0^1(1-t)\,
 z^{\mathsf T}D^2H_s(u-taz)z\,dt.
\]
The factor \(1/2\) for a constant Hessian is already contained
in the integral. No lower-order term or Taylor remainder has
been omitted. Therefore a coefficient of size \(A_R\) with
its first two derivatives at scales \(R^{-1},R^{-2}\) has
\(|h|\le Ca^2A_R/R^2\). Counting \(O(a^{-3}R^3)\) sites
in the fixed collar proves the \(Ca^{-1}RA_R\) budget RG12.

The seed radius, stencil radius and component offset enter
one fixed \(L_*\). The original cap centers satisfy a margin
of order \(R\) beyond the site plane. Taking
\(a(1+L_*)\) sufficiently small relative to \(R\) leaves all
record endpoints, including the reindexed collar, strictly
on that same side with a uniform physical margin.
Their reflected partners are therefore separated by
\(c_0R/a\) in lattice units. This checks complete supports,
not just the nominal midpoint of an off-diagonal component.

The cap commutator was also reconstructed:
\[
L^*(wH)-wL^*H
=\sum_zc(z)[w(u-az)-w(u)]
                [H(u-az)-H(u)]
  +H(u)L^*w(u).
\]
The first term has two first differences. The last has
both vanishing stencil moments and two derivatives of the
smooth cap. Both cost \(O(a^2A_R/R^2)\). The cutoff can be
smoothly extended across the fixed annular collar; no value
at its angular singularity at the origin enters.
All diagonal coefficients use the same cap at their vertex.
Consequently the exact commutator preserves, rather than
loses, the two-difference budget.

Combining this coefficient count and the two-crossing OS
bound gives RG14 with
\(g_{a,R}=\sup_{\|z\|_\infty\ge c_0R/a}G(0,z)\).
This is an actual original-state estimate.

## 5. Three distinct two-point inputs: RG15--RG18

The three rows in RG1 have different premises.

1. The classical critical three-dimensional real-space IR
   bound gives \(g_{a,R}\le Ca/R\), hence \(CA_R\).
   This row requires no M0 and proves boundedness, not a
   vanishing correction.
2. Sampled M0 is used on exactly its original mesh set.
   For \(L=\lfloor1/a\rfloor\), the positive-bump overlap
   count in GT8 gives
   \(\chi(L)\le C\mathfrak M a^3/b_a^2\).
   MMS and axis monotonicity imply
   \(G(z)\le G(Le_1)\le CL^{-3}\chi(L)\) whenever
   \(\|z\|_\infty\ge L\). To verify the second inequality,
   each site in the cube of radius \(\lfloor L/3\rfloor\)
   has correlation at least \(G(Le_1)\), and that cube has
   at least \(cL^3\) sites. Thus
   \(g_{a,R}\le C\mathfrak M a^6/b_a^2\) once the fixed
   starting radius ensures \(c_0R/a\ge L\).
   Multiplying the raw coefficient budget gives RG16.
   Vanishing further requires \(a^5/b_a^2\to0\).
3. The separate pointwise assumption
   \(G(z)\le C(1+\|z\|_\infty)^{-2\Delta}\) gives RG18
   directly, with the mesh factor \(a^{2\Delta-1}\).
   This OS estimate itself does not need M0 or the field
   normalization. The accompanying fixed normalization
   in RG17 is used when applying the physical source
   estimate AN11 later.

The M0 overlap argument uses only a fixed bump and positivity.
If its support radius differs from one, the already proved
same-mesh envelope or susceptibility-dilation argument changes
only a constant. It never asks for the variance at a nearby
unobserved mesh.

For every-small-mesh M0 and the fixed pure power, selecting
a mesh proportional to \(1/L\) proves the susceptibility
power at every large radius; MMS then gives the pointwise
power. This is the complete conditional argument in
bubble-from-spin-normalization, Section 4. Sparse sampled
M0 alone does not permit that selection. RG maintains this
distinction and does not claim to have proved M0, a scaling
exponent, or the target normalization.

The external IR and MMS statements were checked directly
in the fixed primary source specified in Section 10 below.
No pointwise inverse Fourier transform, new decay theorem,
modified-graph estimate or sourced posterior is substituted.

## 6. Actual retained projection and the mesh-first criterion: RG19--RG26

GT constructs the retained space from the original centered
two-spin OS vectors and the original normalized Gram matrix.
The chosen source envelope, source set and each legal cap
plane determine a finite positive semidefinite matrix.
The retained part of its positive spectrum defines an actual
orthogonal projection \(P_+^\gamma\) in the OS quotient
Hilbert space. Zero Gram modes represent null vectors.
The retained threshold does not depend on the stress
insertion or on the differentiated continuous source labels.

With the corrected common cap convention, let \(U_T\) be
the direct-sum Hilbert-valued function formed by the
\(\partial_Y^\alpha\) stress insertions in the definition
of \(\mathcal N^{\gamma,T}\). Then
\[
\big|\|P_+^\gamma(U_{T^0}+U_I)\|
          -\|P_+^\gamma U_{T^0}\|\big|
\le\|P_+^\gamma U_I\|\le\|U_I\|.
\]
This proves RG21 by ordinary Hilbert norm inequalities.
Its last term is exactly RG20. No inverse eigenvalue or
inverse cutoff is required. Nothing is asserted about
locality or Dirichlet energy of a projected spin polynomial.
The same argument applies to the full quadratic span and
any orthogonal subprojection.

For the corrected SCT coefficient from SR9,
\(\|D^qF_R^\epsilon\|_\infty\le C_q|p|R^{1-q}\).
Indeed the vector \(\chi_RK_p\) has derivatives of scale
\(|p|R^{2-q}\); a centered half-step difference is the
integral of a first derivative. The explicit
\(a^2\partial_i^2/24\) correction costs only an additional
\((a/R)^2\). This holds for every required fixed derivative
order, uniformly when \(a\le R/100\).

Write \(m=(y+z)/2\), \(w=u-m\), \(d=m-c\).
The complete recentered kernel is
\[
f(y)g(z)\frac{F_R^\epsilon(w+d)-F_R^\epsilon(w-d)}2.
\]
Its exact first-derivative integral retains at least one
derivative of \(F\). A source derivative hits \(f,g\),
the bounded linear vector \(d\), or an affine argument;
it never removes the derivative of \(F\) already present.
Two additional spatial derivatives add two further
derivatives. For the \(k\)-th center term and the complete
order-\(N\) remainder, the corresponding minimal derivative
orders are \(2k+1\) and \(2N+1\).
This checks the full mixed budget
\(|\alpha|\le4,\ 0\le k\le2\), with
\[
A_R\le C|p|,\qquad
A_{R,k}\le C_k|p|R^{-2k},\qquad
A_{R,\mathrm{rem},N}\le C_N|p|R^{-2N}.
\]
The bounded source cube and sufficiently large \(R\) keep
both shifted pieces in one fixed annular collar. The
half-step profile, component cosets and entire remainder
are retained; this is not a finite Taylor replacement.

The finite number of derivatives, finite source-cube volume
and six caps introduce constants only. Thus RG24 follows
from RG16 or RG18. At each fixed sufficiently large \(R\),
the absolute difference of the two nonnegative norm sums
tends to zero in either stated vanishing regime. Their
extended-real inner limsups are therefore equal, including
the case \(+\infty\). This proves RG25 and the equivalence
of the same large-radius GT27 condition.

For a source family with a common compact envelope/cube,
fixed original projectors and uniform stated derivative
constants, the error bound is uniform. Taking its supremum
before the mesh limsup proves RG26. It does not exchange
supremum and limsup or cover a Schwartz family without the
required common support. No simultaneous choice \(R(a)\)
has been made, and the original GT27 is not proved to
hold or to diverge.

## 7. Signed physical response and inversion scope: RG27--RG28

Every correction cap has zero mean by the exact finite
stencil sum. Its physical quadratic source can therefore
be centered before the source Fourier expansion.
AN8 gives an OS bound \(\sqrt2C_{a,\theta}(\rho)\) for
each centered quadratic source, uniform in both Fourier
frequencies. Fourier Cauchy--Schwarz in six source
dimensions is summable with four derivatives, since
\(\sum_{\boldsymbol k\in\mathbb Z^6}
(1+|\boldsymbol k|^2)^{-4}<\infty\).
Hilbert-valued Parseval bounds the weighted Fourier norm
by the mixed derivative norm RG20, with fixed cube constants.
This proves RG27 with the complete physical
source summation done first. There is no extra
\(b_a^2a^{-6}\) source-pair counting factor.
Projection contraction gives the same bound for the
filtered response.

Under sampled M0, \(C_{a,\theta}(\rho)\le C\mathfrak M\);
combining it with RG16 produces the stated
\(C\mathfrak M^2(a^5/b_a^2)R\) recentered response.
Under RG17, AN11 gives \(C_{a,\theta}(\rho)\le CR^{-2\Delta}\),
so RG18 gives \(Ca^{2\Delta-1}R^{1-4\Delta}\).
The extra \(R^{-2k}\) and \(R^{-2N}\) factors remain for
the exact center terms and remainder.

Spin-evenness alone does not give a rank-two tensor's
character under pair-midpoint inversion. RG correctly
restricts its sharpened recentering identification.
For an arbitrary even seed the displayed recentered
kernel is still a valid coefficient and obeys RG28,
but equality to the literal common-center shell is
not presumed. That literal shell can instead be bounded
directly with \(A_R=C|p|R\); the extra factor \(R\)
does not affect the fixed-radius mesh vanishing.
For the tensor example below, the actual lattice
inversion identity justifies the sharper recentering.

## 8. Genuine nearest-neighbor example: RG29--RG33

The six-bond average \(B_x\) is a bounded scalar under
the signed coordinate permutations, not merely spin-even.
Its diagonal tracefree second differences have zero
trace at each vertex. The off-diagonal four-corner
stencil lives at \(x+(e_i+e_j)/2\).
All displayed stencils have zero zeroth and first
moments.

Under reversal of coordinate \(i\), the mixed stencil
changes sign and its anchor changes by the corresponding
integer shift. Under inversion \(x\mapsto r-x\) about
a legal pair midpoint, its anchor becomes
\(r-x-e_i-e_j\); the two sign reversals give positive
rank-two parity. The plaquette-center coset is preserved.
Coordinate permutations exchange the components.
Thus this particular example has the inversion character
needed in the previous section. No discrete conservation
or canonical improvement theorem follows just from it.

After reindexing, the scalar coefficient satisfies
\(\sum_xh_x=0\). Each original bond \(\{x,x+e_k\}\)
appears once from each endpoint, giving
\[
k_{\{x,x+e_k\}}=(h_x+h_{x+e_k})/6,\qquad
\sum_e k_e=\sum_xh_x=0.
\]
The displayed \(\ell^\infty\) and \(\ell^1\) bounds
follow from those for \(h\).
For real compact coefficients and
\(|s|\max_e|k_e|\le\beta/2\), every actual coupling
\(\beta+sk_e\) is positive and only finitely many
existing NN edges change. The bounded finite RN
definition BW2 is therefore applicable. Differentiating
that normalized expectation at zero gives
\(\operatorname{Cov}(I_a(H),F)=\mu[I_a(H)F]\),
because the original mean is zero. This is RG32.
Complex directions are an algebraic extension only.
The derivative identity supplies no mesh-uniform
estimate along a nonzero finite metric path.

Fixed microscopic smoothing with coefficients \(A\)
of total mass one and zero first moment has difference
stencil \(A-\delta_0\), which lies exactly in RG4.
Every original tensor component is itself a bounded
even finite local seed, on its own grid. Cubic-symmetric
smoothing preserves its tensor symmetries.
This proves the claimed application RG33 without
extending the theorem to mesoscopic averaging.

## 9. Failure boundary and what remains unpaid

Only bounded fixed local even records, fixed finite
stencils and their uniformly bounded coefficient
families are covered. The complete-support collar
and finite Walsh constant are indispensable.
With only the zeroth stencil moment, the same argument
gives \(Ca^{-2}R^2A_R\) in coefficient \(\ell^1\)
and \(C\mathfrak M(a^4/b_a^2)R^2A_R\) in OS norm.
For the target pure power that mesh factor is
\(a^{2\Delta-2}\), which need not vanish.

Multiplying by \(Z_a\) preserves vanishing only within
the proved budget \(|Z_a|a^5/b_a^2\to0\).
The reciprocal threshold \(b_a^2/a^5=c^2a^{1-2\Delta}\)
is a limitation of this estimate, not a necessary
physical renormalization rate. A divided derivative
\(a^{-2}\Delta_{\rm lat}\), growing support, unbounded
Walsh constants, adaptive stencils and nonlocal
counterterms are not a bounded instance of this class.

The actual-IR row alone does not imply the obstruction
by vanishing. The sampled-M0 row needs its stated
normalization window; the pointwise row needs its
separate power assumption. Even within the vanishing
regimes, coincident contact data can change.
The retained criterion's invariance does not establish
compact Ward, trace/Weyl matching, a common finite
nonzero stress amplitude, the raw retained response
estimate, or any missing part of the full original
non-Gaussian conformal-field target.

## 10. Exact operative source record

The following are actual readings for this review,
not borrowed PASS labels. A partial file read is
recorded as partial. All adopted arguments were
read completely within the stated operative ranges.

| Source | Baseline Git blob | Read scope and adopted input |
|---|---|---|
| gram-stress-response.md | 83a6ad842895e50aa3177008988a791f42a38f09 | All 737 LF, in continuous displays 1--275, 276--535, 536--640 and 641--737; actual original Gram normalization, OS projection, GT18, the quantified GT27 criterion and its finite-matrix limitation. |
| sct-annulus-response.md | ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a | LF1--405 continuously; complete operative AN1--AN18, two-list covariance, centered quadratic source, actual OS form and full Fourier response interface. |
| microscopic-insertion-response.md | 1048c58f1054d35ca7fa11f53f16f655eb085ba7 | LF305--388; complete allocation identity MI17 and its proof through the operative covariance formula MI19. The following paragraph was only partly displayed; no later result is an input. |
| moment-transfer.md | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | LF1--110 already read completely this batch for HV; LF108--170 freshly read for RG, covering the complete finite pairing proof used above. Original-mesh M0 and envelope transfer remain conditional. |
| sct-kernel-response.md | ab6a66483a2f77c5729476148818ce14c04bb6f7 | LF149--380, 454--595 and 660--755; full operative source Fourier proof, six-cap geometry, complete center/remainder profiles and SK30 pieces. The last display stops in later SK31 discussion, from which no new conclusion is adopted. |
| sct-center-response.md | 1f62e80942d1aa390be51797cbea3ba7d2fedac7 | LF85--320; exact component grids, legal midpoint inversion, corrected half-step profile SR9 and complete required center derivative estimates. |
| bond-ward-response.md | cab446978ca44a1c0847ac9bed13b1a425efb013 | LF1--205; complete finite RN definition BW2 and its free-state interpretation. Later BW perturbation stability estimates are not used. |
| bubble-from-spin-normalization.md | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f | LF1--220; Sections 1--4 completely, including the sampled susceptibility/MMS argument and the full-small-mesh conditional pointwise implication. The partial Section 5 display is not an input. |

The fresh primary check was H. Duminil-Copin and R. Panis,
*New lower bounds for the (near) critical Ising and phi-four
models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
version 10 January 2025. The returned HTML LF0--158 were
read, specifically the NN model/free prescription
(1.1)--(1.3), infinity norm, MMS and axis monotonicity in
footnote 1, and critical real-space IR (1.6) for
\(\beta\le\beta_c\). No full-paper read, original MMS/IR
paper read, numerical exponent or new gradient/lower
bound from the remainder is claimed.

The cap request and its exact correction exhaust the
required changes. The author should read this whole
review before recording a status-only PASS update,
retain both mathematical freeze identities and the
correction record, and keep all conditional and failure
paragraphs. The remaining actual retained-stress estimate
and the complete original problem stay open.
