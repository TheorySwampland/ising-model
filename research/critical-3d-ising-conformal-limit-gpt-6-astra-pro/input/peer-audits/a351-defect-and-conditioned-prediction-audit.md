# a351 peer audit: conditioned prediction and defect folding

Read-only audit, 2026-10-08. Fixed repository ref:
**a3514b234d3ada80f3469226d35216fef4c38659**.

**Conclusion.** The new unit-2 supplements prove additional actual
observation bounds, and the defect unit proves a useful special-geometry
product bound and contact control. None supplies the missing original
bulk contact-count likelihood estimate, a positive nonlinear gain on
the Gaussianizing branch, or a positive smooth-source fourth amplitude.
There is no retraction of the unit-2 prediction results already adopted
by Ising 3.3.1.

Exact paths, blobs, byte counts, SHA256 values and local caches are in
[a351-source-survey-pins.json](a351-source-survey-pins.json).
Every cached file's Git blob was recomputed and matched the connector
at the fixed ref. No repository file was edited.

## 1. Reading boundary

Inspected current status and direction in both units, concentrating on
their new results and their stated next estimates. The defect ENTRY,
status and direction were read. The very large unit-2 status/direction
were used as navigation, with their latest prediction, contact and
remaining-gap passages read; this is not a claim to re-audit all their
historical programs.

Complete new unit-2 proofs (39)–(49) and the entire corresponding
appended independent review were read. The older source paragraphs
and proof interfaces were already part of the earlier adoption audits;
their unchanged-byte identity is checked below. The adopted spatial
envelope, trace estimate and ridge-smoothing proof were not rederived
from primary sources again in this audit.

For the defect unit, the complete proofs and their associated written
review/handoff records were read for:

- spatial folding: work/replica-localization.md and
  msg/replica-localization.md;
- bulk bridge: work/bulk-bridge.md and msg/bulk-bridge.md;
- contact response: work/vector-contact-response.md and
  msg/vector-contact-review.md;
- transfer comparison: work/vector-coboundary.md and
  msg/vector-coboundary.md.

The line-average CLT and all-order line-moment theorem were located via
status/direction and the explicit interfaces in these full proofs.
Their complete proofs were not independently re-audited: their
one-component contact-law scope does not supply a missing original
bulk estimate. Conclusions using that CLT below retain it as an
adopted input. No primary literature, simulation or old checker was
reopened or rerun in this audit.

## 2. Unit-2 original-source cubic tensor control

Path: research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction.md,
blob **7be15de54b2f23dcb7abba1355774b40fd95168c**.
Review blob **71f6abe544da8cfe670b2c126ca402d4c1f15c65**.

On the existing selected critical scales, \(X\) is the original
variance-one positive bulk smear, \(P\) the independently normalized
flat plane smear, and \(\delta\) the original bulk fourth defect.
With the original natural intensity \(a\), (39)–(40) prove
\[
 \mathcal B_3(Z)=a^3\sum_{i,j,k\in\Pi_R}
     \mathcal D(Z,\sigma_i,\sigma_j,\sigma_k)^2,\qquad
 \mathcal B_3(X)\le C\delta^{1/7},\quad
 \mathcal B_3(P)\le C\delta^{2/35}.                       \tag{A1}
\]
All microscopic ordered triples, including repeated sites, are counted.

Independent check: the minimum-pair switching bound gives
\[
 0\le T^Z_{ijk}\le
 C h^{3/2}\left(\frac R{1+d_{ijk}}\right)^{3/2}.
\]
For fixed first site, diameter shells have \(O((1+r)^3)\) ordered
pairs. The squared bound, \(O(R^2)\) first sites, and
\(a^3\asymp R^{-6}h^{-3}\) give the near term
\(C(\varepsilon+R^{-1})\). On the far region, one pointwise bound and
one positive tensor sum give
\[
 \mathcal B_3(Z)\le C[\varepsilon+R^{-1}
       +\varepsilon^{-3/2}\mathcal D(Z,P,P,P)].
\]
The positive fourth-root comparison gives the exponent
\(1/4+3/28=5/14\) for \(\mathcal D(X,P,P,P)\). Balancing yields
the two exponents in A1. The lower bound
\(\delta\ge ch\ge cR^{-3/2}\) absorbs the lattice-cutoff term.
This derivation is for the original state, not a later conditional
or deleted state.

For actual independent Gaussian site records
\(Y=\eta+\sqrt\alpha\,\xi\), \(\xi_i=\sqrt a\,\sigma_i\), the
new theorem compares the best degree-at-most-three prediction of
\(X\) to its best linear prediction \(Q_R(\alpha)\):
\[
 0\le\mathcal G_3(R,\alpha)
 \le C\alpha^3[
       \delta^{1/7}+\alpha^2(1+\alpha)^4\delta^{2/35}].       \tag{A2}
\]
It optimizes over the entire microscopic cubic coefficient array,
not merely a fixed finite list of smooth probes.

The marked tensor in the exact bound (44) is
\[
 \mathcal G_3\le\frac{\alpha^3}{6}
 \|\mathcal D(X-\alpha u_\alpha\cdot\xi,\xi^{\otimes3})\|_{\rm HS}^2,
 \qquad u_\alpha=(I+\alpha K)^{-1}E[X\xi].
\]
The correction \(-\alpha u_\alpha\cdot\xi\) is essential. After
removing a cubic's linear projection, its independent Gaussian
third chaos remains and has variance \(3!\|A\|_{\rm HS}^2\).
Linear orthogonality cancels all pair contractions; optimizing the
remaining contraction gives the factor \(1/6\). I reconstructed these
normalizations. The uniform ridge envelope dominates possibly signed
\(u_\alpha\) by the positive plane source, so no inverse-positivity
assumption enters.

For large \(\alpha\), the restrictive term is
\(\alpha^9\delta^{2/35}\). Hence
\(\alpha_R=o(\delta_R^{-2/315})\) makes the whole cubic gain vanish.
This is a quantitative upper bound on an additional fixed-degree
sector. It is not a positive physical gain, a whole posterior theorem,
or an erasure-mask cubic theorem. The finite-test Gaussian/erasure
comparison SO25 does not transfer this growing full coefficient class.
No later conditional tensor, all-degree tail or complete-plane
nonlinear deficit is controlled by A1–A2.

## 3. Unit-2 conditional linear-mask comparison

The genuinely useful extension (46)–(49) applies after arbitrary
finite signed site fields and hard pins. It includes finite Gaussian
site-observation baselines, because their spin-square likelihood term
is constant, and finite erasure baselines. General Gaussian linear
measurements changing pair interactions are excluded.

For the actual conditional covariance \(C\), conditional diagonal
variance matrix \(D_v\), and \(S=D_v^{-1/2}CD_v^{-1/2}\), the theorem is
\[
 S\succeq\tfrac12e^{-24\beta_c}I,\qquad
 0\le S_{ij}\le G_H(i,j),\qquad
 \max_j\sum_{i\ne j}S_{ij}^2\le C\log(2+R).               \tag{A3}
\]
There is no field-uniform lower bound on the raw \(v_i\).

Independent checks: both the cavity correction and the fully
conditioned neighbor field have magnitude at most \(6\beta_c\);
their difference gives the factor \(e^{-24\beta_c}\) in the local
variance comparison. Conditioning outside each checkerboard class
and adding the two variance inequalities gives the factor \(1/2\).
The binary slope \(C_{ij}/v_i\) is unchanged by retuning the field
at \(i\) to make its marginal mean zero. DSS then bounds that slope
by the zero-field two-point function. Reversing the indices yields
\(C_{ij}\le G_H(i,j)\min(v_i,v_j)\), proving the standardized entry
bound. This is not an arbitrary-field Loewner upper comparison.

For a fresh independent reveal probability \(q\), the deterministic
coefficient benchmark retains
\[
 M_q=(1-q)D_v+qC,\quad
 q_{\rm lin}=q\,c^{\mathsf T}M_q^{-1}c .
\]
If \(Q_{\rm mask}\) optimizes linear coefficients separately for each
entire fresh mask, then
\[
 0\le Q_{\rm mask}-q_{\rm lin}
       \le Cq\log(2+R)\,q_{\rm lin}.                      \tag{A4}
\]
The diagonal cancellation in the residual is exact. The weighted mask
second moment is
\[
 q^2(1-q)\sum_jv_ju_j^2\sum_{i\ne j}S_{ij}^2,
 \qquad u=M_q^{-1}c,
\]
and the inverse bound from A3 gives A4. These calculations were
independently checked, including zero scores and empty masks.

The coefficients may depend on the complete baseline and fresh mask,
but not additionally on the fresh revealed spin values. This is the
linear class, not arbitrary nonlinear prediction. The sufficient
natural-clock window is \(T_R=o(\sqrt R/\log R)\).
The finite-baseline exhaustion and subsequent averaging are justified
by fixed finite channel mixtures and bounded prediction energies.
Infinite Gaussian-plane conditioning and infinite histories are not
passed through that argument.

This can be reused in a correctly formulated conditional observation
flow. It does not lower-bound either score by the remaining nonlinear
variance; their common size may be small. It also gives no summable
control of changing optimizers. Consequently it does not restart
homogeneous clearing/source geometry after arbitrary conditioning and
does not close our contact entropy or Schur-residual gap.

## 4. Old adopted prediction theorems remain intact

The current author is 56,569 bytes; its first 39,763 bytes are exactly
old blob **f1d64efc81635b1bbcf4de6238ceeb42e96d0bcd**, SHA256
**d86f20c539ba36d9135156423718ee10c34369925f6521170513d63845806812**.
The append has 16,806 bytes.

The current review is 30,108 bytes; its first 20,733 bytes are exactly
old blob **38a516be6f5fa0c711ca88c4bb2248173a656c8a**, SHA256
**944ea5f5c1e9939b9891519f7df1d2480be1af9f942a1c44e219738f8e879eab**.
The append has 9,375 bytes.

These two prefix identities were recomputed directly from the pinned
current caches in this audit, agreeing with the root's independent
Git-object check. The new append explicitly preserves the earlier
proof through (38), and no appended claim retracts (21), (26)–(38).
A current-checkout source pin may therefore move to a351 with an
explicit note that the old adopted theorem is the unchanged prefix.
That must not relabel a historical reading as a full re-audit of all
new material. The new full-read boundary here is precisely (39)–(49)
and the matching appended review.

## 5. Defect spatial folding: valid product bound, special law

Main path:
research/critical-3d-ising-conformal-limit-defect/work/replica-localization.md,
blob **617875d7af62c2547d47078407154839f23bb933**;
review/handoff blob **7d8150da12301318d13aefed0ea55d5fdb3bc94b**.

For two identical ferromagnetic layers with arbitrary signed on-site
interlayer couplings \(h_a\sigma_a\tau_a\), but no spin-linear fields,
the sum/difference allocation \(A\) has weight
\[
 Z_{H[A],2J}Z_{H[A^c],2J}
                       \exp(2\sum_{a\in A}h_a).
\]
Both partition factors are log-supermodular by ordinary ferromagnetic
GKS; the signed exponential is modular. This does give allocation
FKG. Cross-color correlations are an increasing and a decreasing
function of \(A\), so their expectation is bounded by the product
of their means. Expanding
\(B_{ab}=(\sigma_a\sigma_b-\tau_a\tau_b)/2\) then gives, for
four distinct folded sites,
\[
 0\le E[B_{ab}B_{cd}]
 \le L(a,c)L(b,d)+L(a,d)L(b,c).
\]
The grouping has coefficient one for each pairing, no factor from
a partition ratio, and uses original normalized two-layer \(L\).

The particular straight twist can be folded and gauged into this
law. Both intralayer Hamiltonians become ferromagnetic; all signs
remain in on-site rungs. Raw signed free-moment domination then
bounds \(L\) by the original critical bulk \(G_c\), not a
supercritical \(2\beta_c\) covariance. Thus the actual twist vector
satisfies
\[
 0\le C(n)\le v^2[G_c(0,0,n)^2+G_c(0,1,n)^2]
                  \le2K_{\rm IR}^2v^2/n^2 .
\]
I checked the allocation argument, gauge sign, four-term grouping,
finite-box limit and spectral constants. It proves finite
susceptibility and a spectral-tail upper bound of order
\(\varepsilon^2\), with inverse-gap moments below order two.
The same mechanism controls opposite normal bulges of planar
reflection patches.

This is useful actual signed-background control. It does not apply
to arbitrary twist geometry, duplicate arbitrary signed models,
or finite posterior fields without further work: the zero-field
color symmetry and identical intralayer structure are used explicitly.
In particular the allocation variable is not our sourced-current
component support or its plane-count subdensity. No density
comparison identifies those laws. The theorem supplies no lower
amplitude or four smooth bulk legs.

## 6. Defect contact and transfer results do not supply a bulk witness

Contact main blob **0db6346634a7f9fa7b39bd0badd3a541de23f190**;
review blob **cf25fde82ab3d5be92f2182529170f2cc6b58f88**.
It proves the exact quadratic subtraction
\[
 \chi\sum_kh_k^2-\operatorname{Var}\sum_kh_kV_k
 =\sum_{n\ge1}C(n)\sum_k(h_{k+n}-h_k)^2\ge0.
\]
For \(h_k=h(ak)\), the remainder is bounded by
\(A(16\|h\|_2^2+5\|h'\|_2^2)\). I recomputed the shift identity,
sampling bound and short/tail split giving 16 and 5.
The contact normalization \(\sqrt a\sum h(ak)V_k\) has limiting
covariance \(\chi\int h^2\). Using the separately proved scalar CLT,
the displacement-sized \(a^{-1}\sum h(ak)V_k\) cannot be tight after
any deterministic centering. The shrinking-interval argument is
valid; variance divergence alone would not suffice.
This concerns one elementary defect component, not the bulk field
or a contact-renormalized Schwinger functional.

Coboundary main blob **3a49f3a8cbab9dfaa93bd19a4025a4635a65ac27**;
review/handoff blob **5151d10a0e2906255adbd17e7ceb4bf9becddfda**.
The transformed segment source \(Ug=-(I-P)U\chi\) has a controlled
second inverse-gap moment, but it is not the local vector source.
The finite-step residual has a width-uniform nonzero lower bound,
while the true vector fidelity requires the still-unproved endpoint
\(\int(1-\lambda)^{-2}\,d\rho<\infty\). The actual pathwise
coboundary is ruled out by linearly growing partial-sum variance;
a transfer Poisson equation has an extra martingale term and is not
ruled out. I checked these distinctions and the residual and fidelity
algebra; the underlying strip construction remains an adopted input.
A local vector tilt also leaves the coupling-magnitude domain
\(|K_e|\le\beta_c\), so the dominated-coupling comparison does not
control a neighborhood of that tilt automatically.

The all-order scalar line moment program concerns this one-dimensional
contact field separately for each component. Its status does not
assert joint two-component or bulk-field convergence. It has not
supplied a missing original estimate, so that separate proof program
was not fully re-audited here.

Finally, the complete bulk-bridge proof and review were read
(blobs **36b60d1ae3ce4c3704828ceac5a72082e7081c35** and
**809ca408de3c79fcbc0fa1f8d967f74ac5c3eb40**).
Its exact quadratic-tilt derivative equals the fourth cumulant after
subtracting the evolving Gaussian Wick response. But the Gaussian
square example has a nonzero literal-flip ratio \(49/45\) with zero
bulk fourth cumulants, and the independent-dimer example has a
nonzero summed fused-bond residual \(-2t\) while its normalized
spin sum becomes Gaussian. These elementary calculations are correct.
The stated remaining bridge needs four fixed smooth bulk legs and a
nonvanishing limit. Neither spatial folding nor the new line results
provides it.

## 7. Consequence for the current Ising 3.3.1 direction

The valid new adoption candidate is A4 when working with a finite
actual conditioned site-record baseline. It is a relative comparison
of two linear scores, so an argument seeking positive physical gain
must still prove a lower bound for their size or control the genuinely
nonlinear remainder. A1–A2 additionally exclude an unproved claim of
persistent cubic gain on the small-defect branch at their stated
strengths.

No new result controls our original opposite-source contact-count
entropy on the branching-dense remainder, even though that remainder
now has asymptotically full bulk probability. No result identifies the
defect allocation law with the bulk-current law. The missing source-law
or physical-gain estimate therefore remains missing. Reusing the new
conditional linear comparison is reasonable only in a concrete flow
that preserves its covariance \(C\), diagonal \(D_v\), finite baseline
scope and uncontrolled optimizer term; replacing those by homogeneous
values would reintroduce the very gap it avoids.
