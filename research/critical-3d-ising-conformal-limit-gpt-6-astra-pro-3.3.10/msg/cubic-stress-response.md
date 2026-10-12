# Cubic stress and contact-pair Gram handoff

Unit Ising 3.3.10, batch 15, 2026-10-12 UTC.
Author /root/gram_response.
Status: complete nonauthor review PASS, followed by full author readback.
Fixed read baseline **130f3e61688ddd472afa8d188106836ecd306800**;
owned tree **693ed8d0d70b38c687e1b3cd7775e3e4810446ca**.
Only the assigned main and this handoff have been written for this branch.
No other unit, navigation file, shared file, commit or forum was changed.

## Complete author freeze

Main: [cubic-stress-response.md](../work/cubic-stress-response.md).

- Git blob: **059c585c7561ab3977224f53bf2d05675a130135**.
- Bytes: **38,339**; LF: **887**; CR: **0**.
- SHA256: **f934536d84a96c914a3864ef2dbbda84793c1542edd56255db0b6fb55d749916**.
- Byte-identical scratch freeze:
  /workspace/scratch/85835e247d5d/batch15-cubic-stress-response-freeze.md.
- Metadata:
  /workspace/scratch/85835e247d5d/batch15-cs-freeze.json.
- Author read the entire initial 871-line draft in LF1--290,
  291--580 and 581--end, without clipping.
  Every final clarification was then read in its complete local context:
  LF1--31, 185--255, 330--425, 512--547 and 718--747.
  The final status prefix was read separately.
- Those clarifications made the raw contraction and group intertwining
  explicit, named the tracefree tensor precisely, stated that the
  translation quotient is not injective, normalized the frame eigenvector,
  fixed both cap norm subscripts and made Fourier absolute convergence explicit.
  They changed no estimate.
- Tags CS1--CS33 occur exactly once in order. This was an identity check,
  not a mathematical test.
- The complete frozen manuscript passed the full nonauthor review.
  The author then read all 712 LF of the review; Section 5 records
  the exact review and final status identities.

## 1. Constructive scalar classification

Every bounded fixed spin-even scalar record has a specified center
\(x+\eta_\ell\) and must individually obey
\[
\mathscr U_A B_{\ell,x}
 =B_{\ell,Ax+A\eta_\ell-\eta_\ell},
\qquad A\eta_\ell-\eta_\ell\in\mathbb Z^3 .
\]
The individually invariant cosets are vertices and cube centers,
modulo integer shifts. An orientation multiplet with permuted labels
is not silently called a scalar record of this class.

A finite combination of such translates, if it is an actual
tracefree rank-two tensor on the original vertex/plaquette grids,
has an equivalent coefficient template satisfying RG4.
The construction first averages over all 48 cubic transformations,
keeping the exact component anchor shifts, then projects the
diagonal coefficient trace. The average represents the same
random polynomial because that polynomial is assumed covariant.
No uniqueness of the original template is needed.

Off-diagonal sign reversals and diagonal tracefreeness force its
zeroth moments to vanish; full inversion kills its first moments
about the true relative centers. The zeroth moments then remove
the offset from those first moments. All supports and coefficient
bounds remain fixed. The full previous RG theorem therefore applies.

There is a concrete nonunique-template witness using the actual
scalar NN energy \(B\) and its symmetric nearest-neighbor average:
their exact linear relation can be inserted into a zero tensor
whose original separate coefficient sums do not vanish.
The proof constructs a new template instead of claiming otherwise.

The original \(\widetilde Q^0\) has nonzero local translation
coinvariants:
\[
-\frac\beta2\left(e_{2e_i}-\frac13\sum_k e_{2e_k}\right),
\qquad
\frac\beta2(e_{e_i-e_j}-e_{e_i+e_j}).
\]
Thus it has no tensor identity in this scalar-generated finite class.
This is a quotient of actual finite Walsh functions, justified by
positive finite-energy pattern probabilities.
It is not an OS norm, and supplies no Ward amplitude or global-shell
lower bound.

## 2. New control of the actual retained space

Use the original normalized source vectors
\(B_e=(b_a^2a^{-3})(\sigma_u\sigma_v-G(u,v))\)
and their frame \(\mathsf F=\sum_e|B_e\rangle\langle B_e|\).
Its positive eigenvalues and OS projections are exactly those of
the original physical Gram matrix.

Let \(\mathsf E_\delta\) be the positive frame suboperator for
source pairs \(a\|u-v\|_\infty\le\delta\).
The actual four-label diagonal estimate and pair count prove
\[
\operatorname{tr}\mathsf E_\delta
 \le C (b_a^2a^{-6}g_{a,R})^2(\delta+a)^3.
\]
With sampled M0 plus MMS use \(w_R=1\); under the separate GT10
power premise use \(w_R=R^{-2\Delta}\).
The scaled original frames and their deleted parts then have
uniform trace and \(C(\delta+a)^3\) perturbation budgets.
Actual IR alone has the additional \(b_a^4a^{-10}\) cost and
does not supply those uniform constants.

The near-pair span itself is not claimed small.
The new estimate concerns the weighted frame suboperator and
then a genuine spectral perturbation of the original retained
projection.

For a preselected threshold \(h_a=a\zeta_a^2\), direct Sylvester
integrals give the two-sided comparison with far thresholds
\(h_a/2\) and \(2h_a\), at cost
\[
C(\delta+a)^3a^{-3/2}\zeta_a^{-2}R^{1/2}A_R.
\]
For \(\delta=a^{2/3}\) and logarithmic \(\zeta_a\), this vanishes
as \(a^{1/2}\log(2/a)\).

For the same-threshold theorem, select a common threshold from
the largest gap in the union of the six actual scaled spectra
inside \([h_a,2h_a]\). Its distance from every cap spectrum is
at least \(h_a^2/[2(L_0+h_a)]\).
The numerical spectral union is not a mixed OS pairing.
The gap, rather than positivity alone, gives the projector norm
comparison. A preselected hard cutoff has no such claimed gap.

Choosing
\[
\delta_a=a^{11/12},\qquad
\zeta_a=(\log(2/a))^{-1/2}
\]
gives the complete four-source-derivative, six-cap retained-stress
norm error \(CA_RR^{1/2}a^{1/4}\log^2(2/a)\).
Thus the original and pair-excised retained norms have equal
mesh-first inner limsups for this selected cutoff, including
infinity and the correctly ordered source-family supremum.

## 3. Exact physical source reconstruction

The close-pair mask acts on the original finite source coefficient
vector before source Fourier expansion. It is not differentiated
as a rough continuum cutoff.
The masked near and far source OS norms are proved directly;
no OS contraction of the coordinate mask is assumed.

The full signed physical response differs from the retained far-pair
response by
\[
Cw_RR^{1/2}A_R
 \left[\zeta_a+a^{-1/2}(\delta_a+a)^3\right].
\]
For the explicit choice, the close-pair term is \(O(a^{9/4})\).
Every source Fourier mode, every derivative through order four,
the full recentered SCT kernel, both SK30 terms, midpoint cosets,
corrected/continuous stencil and complete remainder remain.

The selected-threshold GT27-form condition is still an unproved
estimate on the remaining actual signed stress.
At an arbitrary original hard cutoff only the buffered comparison
has been proved. The adaptive cut leaves the same physical shell
target by the displayed direct response estimate.

## 4. Failure, source and independence record

Direct use of the already paid two-normal, third-normal and
Hankel bounds still leaves \(a^{-1/2}\); no new joint sixth-order
mass was extracted. Classification alone cannot estimate the
primitive angular tensor. Positive frame deletion without a gap
does not control a hard projector; the manuscript gives the
elementary one-dimensional counterexample to that inference.

The remaining pair separation still tends to zero.
No arbitrary fixed positive-separation criterion or every higher
Gram degree is controlled. No growing-support stress counterterm,
divided derivative or unbounded renormalization coefficient is
covered. The outer radius remains after the inner mesh limit;
the source-pair cutoff is not an \(R(a)\) substitution.

The main's Section 9 has every exact current input identity and
actual scope. ENTRY 472 LF, problem 18 LF, input README 23 LF
and the 30-line supplied guide were fully read first.
Unchanged RG and GT complete reviews were reused at their exact
previously read identities. Fresh AN and DO displays were recovered
where a combined output clipped; the SB/ST candidate reads are
explicitly partial. No new external theorem or full-paper read
is claimed. The finite group, quotient, frame and spectral proofs
are supplied in full.

A draft clarification patch had one unmatched stray context and
was rejected without modifying the file; the exact retry succeeded.
No simulation, numerical enumeration or old checker was run.

Root supplied direction and requested completion of the independently
proposed candidates, without a derivation. Its separate Gaussian
Gram manuscript was not read and contributed no proof step.
The separately assigned MH review began only after this proof freeze;
it supplied no derivation or new input to CS.
The entire original non-Gaussian conformal-limit target remains open.

## 5. Complete review and final status identities

The full nonauthor review by /root/variance_loss is
[cubic-stress-response-review.md](../work/cubic-stress-response-review.md):
Git blob 79c0875fb171ec2fdebfeb3a37318f2dcdd30d06,
34,073 B / 712 LF / 0 CR, SHA256
a4a18632d6110fc7de6b541409bee034f1cc379cb513514ec606de12f6c64241.
It returned PASS for CS1--CS33 and the entire 887-LF mathematical
freeze, with no mathematical or textual change requested.

This author read the complete review in LF1--250, 251--500 and
501--712, with no clipping, and accepted its full stated scope.
The review's exact identity was checked; no correction to the
review was needed. Author readback is not an additional review vote.

The final main after only its status and appended provenance update is:

| Identity | Value |
|---|---|
| Git blob | ec795479574c975df5d4bf39faf27baa7f34d07a |
| Bytes / LF / CR | 40,105 / 920 / 0 |
| SHA256 | 5e7d3985351752154b00457780d3d1de1ed064a676aacebad70c7b7b5148378a |

Its original Sections 0--9 were checked byte-identical to the
mathematical freeze 059c585c7561ab3977224f53bf2d05675a130135.
All prior source and failure paragraphs remain unchanged.
This handoff's initial 197-LF author freeze was
df5cefbdb46b4cb6e7934df9d23dc94209011ff7, 8,667 B / 0 CR;
the root's copy at
/workspace/scratch/85835e247d5d/batch15-cubic-stress-handoff-freeze.md
matched it before these status/provenance updates.

Both independent authors froze their mathematical manuscripts
before either CS/MH cross-review began. The separate MH review
is 50d392284cd4d9df9b257c3a17f9844662a659a0, 29,918 B / 709 LF,
and is not an input or an additional review of CS.
The remaining retained-stress bound and the original full
non-Gaussian conformal-limit conjunction remain unproved.
