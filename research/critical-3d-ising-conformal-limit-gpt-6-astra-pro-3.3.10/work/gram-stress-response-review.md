# Independent full review of the actual Gram spectral response

Unit **Ising 3.3.10**, batch 13, 2026-10-12 UTC.
Reviewer: **/root (Lacia)**. Sole new-proof author:
**/root/sct_annulus**.

**Verdict: PASS for GT1--GT29 and the complete manuscript at
Git blob eb4bc3c50dbe1e14e845cf8885db0672a2379b7b.**
The reviewer found no required mathematical revision. This is a
full nonauthor review of the new actual-spectrum comparison,
not a proof of the retained-stress estimate GT27 or the original
conformal-limit problem.

## 1. Exact review object, independence, and complete reading

The reviewed [main manuscript](gram-stress-response.md) has
31,043 bytes / 729 LF. Its exact author freeze also exists at
/workspace/scratch/85835e247d5d/batch13-gram-stress-proof-freeze.md.
The reviewer read all 729 lines, including every proof, exception,
source table and final obligation. Continuous displays were
LF1--255, LF256--510, LF511--729; a clipped tail of the last
display was recovered by a complete LF670--729 read. The
[handoff](../msg/gram-stress-response.md), initially
acc25b0fa43051d15506553d3854ccdae39471ed, was also read in full.

Root assigned the actual AN22/AN29 research question and received
the author's findings after their derivation. Root supplied no
mathematical step to GT. The separate SP/PV collaboration is not
an input to this manuscript. Thus root is a nonauthor reviewer
of GT; neither its author's self-check nor this integrator's
later source-ledger work creates a second independent vote.

All baseline owned inputs below retain read reference
**a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9**. The complete
ENTRY, input/problem.md, input/README.md and repository guide
were read this batch. Other units and shared files remain read-only;
AGENTS2 was not read.

## 2. Original pair basis and complex OS geometry: GT1--GT5, GT12--GT16

The tensor is the actual centered pointwise-tracefree one from
AN2, with diagonal values at vertices, off-diagonal values at
their plaquette centers, factor two for \(i<j\), and no volume
factor \(a^3\). Its scalar mean is zero by the original cubic
symmetry. The individual source-side basis is
\[
 B_{\{u,v\}}=b_a^2a^{-3}
                 (\sigma_u\sigma_v-G(u,v)),\quad u\ne v.
\]
The reviewer directly expanded the centered product of two
field sums. Diagonal source labels cancel by \(\sigma_u^2=1\).
The two ordered off-diagonal coefficients combine to
\[
 \alpha_{\{u,v\}}=a^3[h(au)j(av)+h(av)j(au)].
\]
There is no missing factor two or power of \(b_a\). Squaring,
using \(|z+w|^2\le2(|z|^2+|w|^2)\), and summing unordered pairs
gives GT5 with its factor two. Compact source lattice counting
then bounds the Euclidean norm independently of mesh. For
Fourier-modulated sources its constant is frequency independent.

Original RP gives the real positive semidefinite matrix
\(\mathsf K=d_a^2\mathsf G\). Since only this positive scalar
multiple changes, the full OS subspace is exactly the old AN
quadratic space. The spectral operation is performed on the
finite actual infinite-state matrix at each mesh, after local
free-box limits. No continuity of a spectral projector through
a thermodynamic limit is assumed.

For the real eigenprojections at threshold \(\ell>0\), source
coefficients split as \(Q_-\alpha+Q_+\alpha\). Their actual spin
polynomials add to the original centered source; their OS classes
are orthogonal. Direct diagonalization gives
\[
 \|A_-\|_\theta^2
       =\alpha^*Q_-\mathsf K Q_-\alpha
       \le\ell\|\alpha\|_2^2.
\]
An OS-null spin polynomial need not vanish as an ordinary random
variable, but its pairing with every legal opposite-side
observable vanishes by RP Cauchy--Schwarz. The zero eigenspace
can therefore be placed in the omitted part without changing
the physical response.

For \(U=\theta S\), the actual vector is
\(t_e=(B_e,U)_\theta=d_a\mu[S E_e]\). RP forces it orthogonal
to the kernel of \(\mathsf K\). Expanding \(U\)'s projection
along the positive eigenvectors proves the filtered inverse
formula GT14. The response is bilinear in the complex source
and stress, so its OS expression uses \(\theta\overline S\).
The author's conjugation step is valid: \(\mathsf K,Q_\pm\)
are real and the original measure is real, making the norms
of the two conjugate projected stress states equal. This
proves both lines of GT16, including use of AN8 for the
retained source norm. A positive replacement of \(t\) is
neither required nor permitted.

## 3. Every trace power and the single sampled radius: GT6--GT11

The four-label inequality subtracts the exact internal
pairing, which is \(G(u,v)^2\) by reflection invariance.
This leaves precisely the two cross-plane products in GT6.
The diagonal entry's nonnegativity comes from RP. Thus this
step is not a subtraction of two unrelated upper bounds.

The cap geometry gives cross-plane distances at least \(cR/a\)
and at most \(C_\rho a^{-6}\) unordered source pairs. The
reviewer recalculated each trace estimate:

| Premise | One cross-correlation bound | Total trace |
|---|---|---|
| Actual critical real-space IR | \(Ca/R\) | \(Cb_a^4a^{-10}R^{-2}\) |
| M0 at the sampled mesh plus MMS | \(C\mathfrak M a^6/b_a^2\) | \(C\mathfrak M^2\) |
| GT10 fixed normalization and actual pointwise power | \(Ca^{2\Delta}R^{-2\Delta}\) | \(CR^{-4\Delta}\) |

In the second row set \(L=\lfloor1/a\rfloor\). The original
bump gives \(\chi(L)\le C\mathfrak M a^3/b_a^2\).
MMS and axis monotonicity imply
\[
 \|z\|_\infty\ge L\Rightarrow G(z)\le G(Le_1),\qquad
 \|w\|_\infty\le\lfloor L/3\rfloor
                    \Rightarrow G(w)\ge G(Le_1).
\]
The smaller cube contains at least \(cL^3\) sites, yielding
\(G(Le_1)\le CL^{-3}\chi(L)\). Since \(L\asymp a^{-1}\),
this proves GT8 using one actual sampled radius. Multiplying
the squared correlation estimate by \(d_a^2=b_a^4a^{-6}\)
gives \(C\mathfrak M^2a^6\) per diagonal entry; the source-pair
count cancels the final \(a^6\). No normalization window,
interpolated mesh, or radius-decay claim has entered GT9.

For the third row the complete power is
\[
 b_a^4 a^{-6}a^{-6}a^{4\Delta}=c^4.
\]
GT10 is explicitly stronger than sampled M0. The previously
proved full-small-mesh implication in the bubble note is
reused only with all of its hypotheses. The IR-only first
row also does not assume M0. These premise distinctions are
preserved in the theorem and examples.

## 4. Complete physical source kernel and four derivatives: GT17--GT21

The reviewer checked the exact Fourier identity SK7--SK14:
the source cube is fixed, its zero extension is smooth,
and the same compact \(\rho\) equals one on both source
projections. Consequently GT17 expands the complete original
two-source sum, with every tensor on its own actual grid.
Centering the two-field product changes no summand because
each Fourier coefficient is pointwise tracefree.

For a cap the filter is a finite linear operation on central
source-pair coefficients. Applying it before or after the
source Fourier expansion therefore gives the same function.
In particular the filtered response does not depend on a
chosen expansion of the fixed sampled kernel into modes.
The source envelope, plane, pair set and projector stay
fixed as \(Y=(y,z)\) is differentiated. No eigenvector
derivative is omitted.

Six-dimensional Fourier Cauchy--Schwarz uses
\(\sum_{k,l}(1+|k|^2+|l|^2)^{-4}<\infty\).
Hilbert-valued Parseval controls the remaining square sum
by source derivatives through order four. GT5 carries no
extra frequency factors. Combining with the omitted-source
norm gives the first line of GT19; using the retained stress
projection instead gives its second line.

DO24 is applied to the original local tensor before filtering,
so no new nonlocal spin observable is treated as if it
satisfied a local Dirichlet estimate. Its finite complex
profiles, full endpoint condition and pointwise trace
restriction are all preserved. The six cap estimates are
summed as scalar inequalities, using six separate legal OS
spaces; diagonal entries at a vertex share the same cap.

The scale count is \(O(a^{-3}R^3)\) coefficient differences
of size \(O(aA_R/R)\), hence
\(\mathcal J_{a,4}\le Ca^{-1/2}R^{1/2}A_R\).
The complete SK22 profiles have amplitudes
\(|p|\), \(C_k|p|R^{-2k}\), and
\(C_N|p|R^{-2N}\), respectively. The reviewer read their
source-derivative proof and complete remainder. This
reconstructs every line of GT21.

Both the similarity and the cutoff-displacement profile of
SK30 remain. The original corrected stencil, source-midpoint
cosets, and source translation derivatives are retained.
There is no finite Taylor truncation used to eliminate an
uncontrolled natural-limit remainder.

## 5. Rank, physical comparison, and natural limits: GT22--GT27

For the actual matrix,
\(\#\{\lambda>\ell\}\le\operatorname{tr}\mathsf K/\ell\);
it is also trivially no larger than the original pair count.
Taking \(\ell=a\zeta_a^2w_R^2\) in GT21 gives the stated
omitted-response bound
\[
        C|p|\zeta_a w_RR^{1/2}.
\]
Inserting the three trace bounds yields exactly the table
following GT23. For IR plus the target pure power,
\(b_a^4a^{-11}=c^4a^{1-4\Delta}\), confirming GT24.
For sampled M0 or GT10, \(\zeta_a=a^\delta\) gives the
rank bound \(Ca^{-1-2\delta}\). The manuscript explicitly
restricts \(\delta<5/2\) only when comparing it to \(a^{-6}\).
The logarithmic alternative gives \(Ca^{-1}\log(2/a)\).
No lower bound on the actual number of retained modes follows.

At every large fixed radius, the omitted response tends to
zero as \(a\to0\) on the stated mesh set. The reverse
triangle inequality then identifies the two inner limsups,
including when they are infinite. Their equality at each
fixed radius proves the equivalence in GT26 in the required
mesh-first order. The growing \(R^{1/2}\) in the sampled-M0
row is legitimate for this comparison. Nothing licenses
the reversed order or an arbitrary simultaneous radius.

Under GT10, AN11 pays \(C_{a,\theta}(\rho)\le CR^{-2\Delta}\).
The proposed high-mode Sobolev bound GT27 would therefore
give \(CR^{\kappa-2\Delta}\), which vanishes for
\(\kappa<2\Delta\). The bound itself is clearly marked
unproved. A family version separately requires the order
\(\limsup_a\sup_{(f,g)\in\mathcal K}\), common constants
and a common starting radius. Fixing the envelope alone
does not establish it. Higher-degree probes and
characteristic-source summation are expressly outside this
new quadratic-space argument.

## 6. Actual NN representation and the rank-one obstruction: GT28--GT29

BW11--BW18 provide genuine normalized finite local coupling
responses with their nonzero finite conversion factors.
Multiplying BW18 by \(d_a\) gives the first GT28 equality.
The complete sourced parity identities CF14--CF18, including
the diagonal companion, give the second. Their infinite
interpretation uses fixed finite parity cylinders and fixed
sources, as specified in CF Section 6. Spectral coordinates
are signed sums of these expressions; they cannot be
reinterpreted as a positive sourced probability by discarding
normalizers or signs.

The old exchange and conditional-prediction boundaries are
also accurately stated. E5/E19 retain their nonlinear Gibbs
densities and exact change of variables. E30 has a Weyl
multiplication term which fixed-total-spin permutations do
not generate on a constant source. PI24--PI26 preserve the
separated OS pairing while supports remain apart; they do
not themselves lower the original OS norm. These previous
results are background exclusions, not new GT claims.

For GT29 put \(s=R^{-4\Delta}\) and
\(t=a^{-1/2}R^{1/2-2\Delta}v\). The rank-one pseudoinverse
gives \(t^*\mathsf K^+t=a^{-1}R=B\), so the displayed
block matrix is indeed positive semidefinite. The trace,
entry scale and unit physical coefficient bound all hold.
Its eigenvalue \(s\) exceeds \(a\zeta_a^2s\) at small mesh,
while \(\alpha^Tt\) keeps the negative half mesh power.
Normalized coefficients of a positive fixed compact source
have the asserted size: their squared lattice sum tends to
a positive finite integral, and each coefficient is \(O(a^3)\).

This is precisely a non-implication among the stated matrix
estimates. The manuscript does not claim that the matrix is
the Ising Gram matrix or that it realizes a complete Ising
moment system. Its purpose and logical limitation are correct.

## 7. Operative reading, primary source, and bounded audit scope

All adopted old statements were already fully reviewed within
the unit. This audit checked their operative hypotheses and
proof passages rather than claiming a fresh full review of
every ancestor. Actual new root reading is:

| Input | Fixed baseline blob | Actual batch-13 root coverage used here |
|---|---|---|
| AN | ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a | LF1--211 and 254--652 continuously; exact tensor, source norm, physical Fourier/Gram formula and full natural/family condition |
| SK | ab6a66483a2f77c5729476148818ce14c04bb6f7 | LF149--376, 454--595, 660--755 continuously; Fourier construction, six-cap endpoints, profile/remainder and source-center formulas |
| DO | fc15d04a61a85a048f4346d6f7bac748339fa43f | LF234--272 continuously; actual DO24/25 with all-coordinate, full endpoint and complex-profile scope |
| M | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | All 250 lines this batch; actual finite pairing and conditional same-mesh envelope transfer |
| WM | e1ae97ef5265ca174a2da040232b3f767c233050 | LF48--176 continuously; same-mesh translated-box and convolution proof |
| Bubble | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f | LF7--190 continuously; model, MMS/IR, single-radius count and full-small-mesh theorem with its different hypothesis |
| BW | cab446978ca44a1c0847ac9bed13b1a425efb013 | LF195--399 continuously; complete finite parameter responses and normalized tensor identity |
| CF | bd902462ce68d91e63f4829f3084a753d159d99c | LF271--386 and 580--633 continuously; parity tensor, diagonal and fixed-source free limit |
| PI | 6b9cb974dba315ef68ea01428b961e9a33bb483a | LF283--327 continuously; full PI24--PI26 separated projection proof and scope |
| Exchange | ccdf281da6844366a06e87c28e9a32296f107db8 | LF60--107, 235--292, 365--451 continuously; exact local densities and the nonlinear/Weyl boundary |

The reviewer freshly opened the fixed primary Duminil-Copin--Panis
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
version 10 January 2025. The read explicitly included the
NN model and free-state definitions (1.1)--(1.3), infinity-norm
convention, footnote 1's exact axis monotonicity and
\(\ell^1/\ell^\infty\) MMS comparisons, and real-space IR (1.6)
for \(\beta\le\beta_c\). The root display covered HTML
LF33--118 and part of the next formula; only the stated
model/MMS/IR scope is adopted. The rest of the article,
the original MMS paper, and the original IR papers are not
claimed as fresh full reads. This is a precise reuse of
established NN inputs, not an import of a three-dimensional
scaling exponent or of a continuum CFT assumption.

One combined retrieval display clipped a source-table tail;
the complete missing main-text tail was explicitly read back.
A long navigation-only line search was also truncated; its
results selected subsequent complete operative reads and
were not counted as proof. No simulation, matrix experiment,
numerical enumeration, or previous proof checker was run.

## 8. Changes requested and final boundary

No mathematical change to the 729-line main is required.
The handoff alone has a typesetting typo in its GT27 display:
the literal word “quad” should be the LaTeX spacing command.
That administrative correction does not alter the reviewed
main theorem or add a new review vote.

The author should read this entire review and record a
status-only update with the reviewed main freeze and the
review's final identity. GT23's omitted physical response is
paid and GT15/24/25's rank counts are proved under their stated
premises. GT27 remains unpaid. So do the compact Ward identity,
common finite nonzero stress amplitude, scalar trace/Weyl
matching, all-real-mesh field limit, non-Gaussian amplitude
and full finite-admissible Möbius covariance.
