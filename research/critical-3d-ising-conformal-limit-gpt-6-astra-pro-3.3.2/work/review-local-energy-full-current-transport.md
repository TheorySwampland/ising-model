# Canonical CT reception and preserved independent review

Date: 2026-10-12 UTC. Unit: Ising 3.3.2. Reception editor: root.

Root read the complete CT1--CT22 manuscript, the complete independent
review below and the formation author's complete acceptance. The mathematical
conclusion is adopted at the inherited-input scope specified in that review.
The original non-Gaussian conformal-limit proposition remains open.

The canonical [CT text](local-energy-full-current-transport.md) has 20429
UTF-8 bytes, 420 LF, SHA256
`eb292d6ed08b8bdd1d13c0b06bfc8823727612f775a12a9d3c9051b218dae788`
and Git blob `c252a8239deac0b5e09db56168f59de612138ab6`.
Compared with the independently reviewed freeze, root changed only the
opening publication status, the bounded peer-scope checkpoint paragraph,
and appended four pinned source links with their stated dependency scope.
The entire difference was read; CT1--CT22, the theorem, every proof and
all parameter restrictions are unchanged. This editorial reception does
not manufacture an additional independent review of CT or its ancestors.

The old FM-binding discrepancy described in the preserved review was
resolved before the actual batch104 publication
[80f8b2a6](https://github.com/TheorySwampland/ising-model/commit/80f8b2a6910cee83768b037f71f87714a4e875ee).
The published FM body is Git blob `a567f491a43e178a5c53923f9dcf73ee7111d78e`
and its corrected review is `d20bf748c255ca7b277a5248cda6b1550077860f`;
both were fetched in full at that actual commit and matched. The historical
review paragraph remains unchanged below rather than being backdated.

The formation author's acceptance is also preserved in full at the end.
Its then-pending publication tasks are completed only as stated in this
reception and the eventual actual commit, not retroactively attributed to
the author. The following original review has SHA256
`cddc3ec86215f5d5f766b55a57b94621ba5405094c8bb9bb4ec533e08491d757`
and Git blob `a88f0525d51df62988d6db556f733f8f77551532`.

---

# Independent review of complete local current and physical FK transport

Reviewer: **survey_early**, Ising 3.3.2, 2026-10-12 UTC.

**Decision: PASS at the stated inherited-input scope; zero outstanding
mandatory mathematical corrections.** The entire frozen manuscript was
read and checked, including CT1–CT22, every unnumbered argument, all
parameter quantifiers, the full infinite-current passage, the summable
mark tail, both physical FK specializations, the FM consequences, and
the final limitations. No formula or assumption was changed during this
review. The author's later optional inverse-half-moment suggestion is
not part of the reviewed object or this decision.

## 1. Exact binding, independence, and source read scope

| Item | Reviewed value |
| --- | --- |
| Draft path | intake/survey_middle/local-energy-full-current-transport.md |
| UTF-8 bytes | 18288 |
| LF count | 399 |
| SHA256 | 2484b0b00a9914e7045002513cef44c6cc077ce6c092704110504e69a57acc26 |
| Git blob | 1d317e1c9750c4893fda310aa44fc7dff6b7af4e |
| Coverage | Complete manuscript, CT1–CT22 |

The formation author is survey_middle. Survey_late proposed the current
transport direction and power-parameter mechanism, so it is not the
independent reviewer of this composition. This reviewer did not develop
CT, propose its power identity, construct its complete-law passage, or
derive its FK extension before receiving the frozen manuscript.

The reviewer is an author of the substantial upstream LHC and GLH
heating inputs. That role is disclosed: this is an independent review of
the new current/FK composition, not an additional independent vote for
those ancestors. Their exact stated hypotheses and conclusions are
adopted here.

The following sources were read in the necessary full scope.

* **LHC**, own unit work/local-energy-heating-continuation.md. Previously
  read in full as its coauthor, then fully read and accepted in canonical
  form. Published source commit
  4af10b00ac22092d1e9f75960ca2123916ded156; local/read source Git blob
  944588a69d7fd3440feb4003c6d76a29afe332f9. The complete fixed-strength
  signed spin likelihood and its positive-source fourth-moment bound
  are used, with its declared energy-collapse ancestry.
* **GLH**, own unit work/growing-local-energy-heating-window.md. This
  reviewer is its author. The exact adopted object has SHA256
  1e5bd2c5a6a68e21f1b6134edc97b776357d03404353d132fd47bc32438dc92e,
  Git blob 79681ed0353d552997e1e5912cebad2ff394dedb. Its signed transform
  interval is \(|u|\le h_R/2\); its all-fixed-order claim is on
  \(|s_R|=o(h_R)\), not on every constant fraction of that interval.
* **FM**, own unit work/physical-fk-source-mass-separation.md. The complete
  present canonical FM1–FM29 and root's complete independent review
  were read. The actually read canonical has 21722 bytes, 436 LF,
  SHA256 282fae9d7fc898458afc7af975b749fb6f3075e5059483e76e4dfa5c17292a3a,
  Git blob a567f491a43e178a5c53923f9dcf73ee7111d78e.
* **Current construction and coupling**, unit 3.3.6,
  work/current-fk-completion.md, F1–F23 and the full surrounding proof.
  In particular F4, F15–F16 and F21–F23 were checked for the finite
  physical coupling, the original finite-edge current limit, and the
  exact summable-source truncation. The GitHub plugin was used to
  re-fetch this source at frozen main
  070dcdf05c3784093e896738009e50a0c6670f56; it returned Git blob
  bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a.
  The shared intake copy has exactly one additional terminal LF;
  removing that LF in an in-memory identity calculation reproduces
  the returned Git blob. No source text was edited.

There is a resolved provenance detail for FM. Root's existing review
records the earlier canonical SHA256 bdf567ff9a6184fd4ceb5db17f376f63ee2d3a4a162969e5a658a236ee6cbbc6
and Git blob 993a80fddee78cecc822cd2d7423b1747a0a0687. The author reports
that root subsequently requested only the opening model-scope sentence
be made explicitly “finite free nearest-neighbor subgraph of Z^3,
0 <= J_e <= beta_c.” This reviewer independently verified the exact
one-sentence delta: undoing only that sentence in memory reproduces
both old recorded identifiers. Every FM equation and every other byte
is unchanged. The more precise present scope was read and accepted
directly here. Root should update its own FM review binding when
available; no stale-hash vote is silently transferred, and this
narrowing creates no mathematical gap in CT.

This review does not independently recertify the external critical
magnetic-continuity theorem, colored-FK nonpercolation ancestor, DSS
ancestor, or the Euclidean tangent chain named by these sources.
CT's current likelihood construction itself needs the finite-edge
current law from F15–F16, not a new component-finiteness claim. The
additional complete-component ancestry enters only through the
explicitly adopted FM geometry.

## 2. Actual marked-current law and the power identity: CT1–CT5

The base couplings are the fixed physical \(J_e=\beta_c>0\). The
perturbation has finite support at each scale, fixed profile/diameter
constants, and size \(d_e=s_Ra_e/R^2\). For every fixed likelihood order,
all invoked coupling arrays are positive for sufficiently large \(R\).

The marked law is normalized with its own variance \(V_J\). For one
sourced current and \(k-1\) independent vacuum currents, multiplying
the mark prior by the conditional current densities gives
\[
 \frac{w_xw_yG_J(x,y)}{V_J}
 \frac{\omega_J(n_1)}{z_{x\triangle y}(J)}
 \prod_{i=2}^k\frac{\omega_J(n_i)}{z_0(J)}
 =\frac{w_xw_y}{z_0(J)^kV_J}
   \prod_{i=1}^k\omega_J(n_i)
\]
on the stated source constraints. This proves CT2 and retains every
coincident ordered mark. Summing the currents and marks returns
\(z_0(J)^kV_J\), including when \(k=1\).

The ratio of count weights is exactly
\(\prod_e(1+d_e/J_e)^{N_e}\), where \(N_e\) sums all \(k\) original
integer currents. The vacuum partition ratio contributes
\(e^{-kF(d)}\); the changing mark normalizer contributes
\(V_J/V_{J+d}\). Thus CT3 is the full marked-law derivative, not a
conditional source-current derivative missing its mark weights.

For each real \(p\), multiplying the current count factor by its
\(p\)-th power is precisely the replacement
\[
 J_e\longmapsto J_e(1+d_e/J_e)^p=J_e+d_e^{[p]}.
\]
These couplings are positive, even for negative \(p\). Summing CT2
with this replacement gives CT5 with both powers of the actual
variance normalizer. No source event or even multiplicity is
discarded, and no domain monotonicity for sourced currents is invoked.

## 3. Count correction and uniform source payment: CT6–CT12

For fixed real \(p\), the second derivative of \((1+t)^p\) is bounded
on \([-1/2,1/2]\). Taylor expansion at zero therefore gives
\[
 \sum_e|d_e^{[p]}-pd_e|
 \le C_{p,\beta_c}\sum_e d_e^2.
\]
The edge count is \(O_L(R^3)\), so this is
\(O_{p,K,L}(s_R^2/R)\), with the correct factor \(R^{-1}\).
The terms vanish for \(p=0,1\), and the estimate remains valid for
all other fixed real \(p\). The remainder is not silently omitted
from the nonlinear current power parameter.

For arbitrary finite increment arrays, boundedness of the spin
products gives CT7. The normalized spin density between the two
arrays lies between \(e^{-2\|r\|_1}\) and \(e^{2\|r\|_1}\).
Integrating the nonnegative observable \(X^2\) proves CT8.
This step does not require a sign condition on the remainder.

For a nonnegative source, repeated-label Wick gives
\(E_JX^4\le3V_J^2\), and hence
\[
 \operatorname{Var}_J(X^2/V_J)\le2.
\]
The centered density identity then yields the coefficient
\(\sqrt2\) in CT9. The elementary bound
\(|\log(1+x)|\le2|x|\) for \(|x|\le1/2\) yields CT10.
Neither estimate has an inverse mark probability, a source-mass
constant, a source-diameter constant, or a condition locating the
source near the perturbed region. Small rescalings of the nonzero
source do not change these normalized estimates.

The deterministic spin mean cancels exactly in CT11:
\[
 F(pd)-pF(d)=g_R(ps_R)-pg_R(s_R).
\]
The second identity in CT11 is the original-base spin likelihood
second moment at parameter \(ps_R\), not a current second moment.

Combining the bounds produces CT12 with the displayed constants.
There is a cost \(kD_p\) from the \(k\) vacuum partition factors,
another \(2D_p\) from the perturbed source variance, and the two
remaining source log ratios cost
\(2\sqrt2[\epsilon(pd)+|p|\epsilon(d)]\).
The bound on the centered transforms uses \(g_R\ge0\) and
\[
 |g_R(ps_R)-p g_R(s_R)|
 \le g_R(ps_R)+|p|g_R(s_R).
\]
Thus the coefficient \(k+2\) and the treatment of negative \(p\)
are correct. The nonlinear remainder is paid by its deterministic
\(\ell^1\) norm, rather than by assuming the slightly changed
profile already lies in an unproved larger heating window.

## 4. Likelihood limits and growing parameter multipliers: CT13–CT15

LHC pays every fixed signed spin argument uniformly for bounded
\(s_R\). GLH pays the needed fixed multiples when
\(|s_R|=o(h_R)\). Its \(h_R=O(\log\log R)\) also gives
\(s_R^2/R\to0\), so the separate integer-count cost vanishes.
CT12 therefore proves CT13 for every fixed real \(p\), uniformly
over the prescribed source and perturbation class.

For the original expectation \(E_J\mathcal R_d^p\), CT14 is a
correct sufficient budget. The largest spin-transform argument
in the source comparisons is \(2\max\{1,|p|\}|s_R|\);
GLH controls signed transforms through \(h_R/2\).
In using the reverse moment of order \(p\), the displayed identity
\(E_{J+d}\mathcal R_d^{-p}=E_J\mathcal R_d^{1-p}\)
requires applying CT14 with \(1-p\). A combined budget, if one
wishes to state both at once, is
\[
 4\max\{1,|p|,|1-p|\}|s_R|\le h_R.
\]
The manuscript's all-fixed-order \(o(h_R)\) assertion pays every
such fixed multiplier and does not make the stronger false
constant-fraction assertion.

Both chi-square identities in CT15 are correct:
the reverse divergence is \(E_J\mathcal R_d^{-1}-1\),
not \(E_J\mathcal R_d^{-2}-1\). For forward chi-square use
\(p=2\), while the reverse uses \(p=-1\).
The relative-entropy and TV consequences follow from the
usual chi-square inequalities.

For fixed finite \(p\ge1\), convergence in probability of the
likelihood follows already from its second moment. CT13 at a
larger fixed power pays uniform integrability of its \(p\)-th
power and of \(|\mathcal R_d-1|^p\). Hence the stated \(L^p\)
convergence is justified. The number of current copies \(k\)
must remain fixed, as stipulated.

## 5. Full infinite-current identification and mark-tail order

The finite-edge current construction in F15–F16 was checked directly.
At fixed finite source and observed edge set, the generating functions
are bounded local spin expectations divided by a positive fixed
source correlation. Local tightness and uniqueness of those generating
functions determine the prescribed original free current law.
This construction itself does not assume finiteness of a complete
current component.

CT needs convergence of unbounded local count factors, not merely
bounded cylinder functions. The manuscript pays this separately.
More explicitly, for a fixed finite set and nonnegative \(t_e\),
put \(c_e=J_e(e^{t_e}-1)\ge0\). CT2 gives
\[
 E\exp\{\textstyle\sum_e t_eN_e\}
 =e^{kF(c)}\frac{V_{J+c}}{V_J}
 \le e^{k\sum_e c_e}
      \frac{(\sum_xw_x)^2}{\sum_xw_x^2}.
\]
At a fixed nonzero finite-support source this is finite and uniform
over all sufficiently large outer free boxes. It gives higher
exponential moments as needed. Absolute values of any signed
count exponent are bounded by such a positive exponent.
Thus every fixed power of the local count factor is uniformly
integrable.

The scalar factors in CT3 converge because the local spin exponential
is bounded and the source variance is initially a finite sum.
Local count convergence plus the just-proved uniform integrability
passes CT3 and CT5, also after multiplication by a bounded cylinder.
The resulting density has expectation one and identifies the locally
perturbed free current limit on every cylinder. Cylinders determine
the measure on the countable full-current product space. This is a
full-configuration Radon–Nikodym identification under a finite
coupling perturbation; it is not a claim that finite outer-box
currents converge globally in TV.

At fixed scale the density is positive and finite: it depends on
only finitely many finite integer counts and positive scalar
normalizers. Hence the two entire current laws are mutually
absolutely continuous. No infinite-component assumption is used
to obtain this equivalence.

For a fixed nonnegative summable source, truncating to \(B\) conditions
exactly on the two original marks lying in \(B\). Its probability is
\(V_B/V\), so the full marked-law TV error is exactly \(1-V_B/V\).
The conditional current laws given those marks remain unchanged.
Nonnegative summability gives \(V_B\uparrow V>0\) and uniform
convergence of the spin sums.

The count exponential-moment bounds are also uniform over these
source truncations once one fixed nonzero source piece is retained:
their denominators have a positive fixed lower bound, and their
numerators are bounded by the full finite squared \(\ell^1\) mass.
Thus CT3–CT5 pass to the complete summable-source law, not just
to each mark cylinder separately.

It is legitimate that the auxiliary uniform-integrability constant
in this fixed-source passage can depend on that source. After the
passage, CT9 and CT12 have source-independent constants. Those
inequalities hold for every summable source before the physical
scale varies, and therefore imply the stated uniform conclusion
for arbitrary scale-dependent sources. No uniform outer-volume
rate in a growing source is being assumed.

## 6. Complete ordinary FK augmentation: CT17–CT20

The augmentation uses the full positive support of the first sourced
current, including every positive even count, together with
independent Bernoulli probability \(1-e^{-J_e}\). It does not use
the other vacuum currents in the physical FK map.

The finite normalization can be checked directly. For a fixed
resulting open graph, a closed edge has summed weight \(e^{-J_e}\).
For an open edge, either current parity has summed weight
\(\sinh J_e\), since
\(\cosh J_e-e^{-J_e}=\sinh J_e\). Counting compatible parity
subgraphs then gives
\[
 2^{k(\Omega)}
 \prod_{e\text{ open}}(e^{2J_e}-1)
\]
up to a common graph-independent factor, with source compatibility.
For a two-point source this compatibility is \(x\leftrightarrow y\),
and its probability is the single spin correlation \(G_J(x,y)\).
For a repeated mark it is automatic. Multiplication by the original
pair prior gives exactly CT18.

The infinite physical FK identification is consistent with the
free-volume passage. The augmentation is a local map of counts
and bits, so its finite cylinder laws converge. Ordinary free FK
measures have the monotone free-domain construction at fixed
nonnegative couplings. For a fixed pair, connection is the union
of finite path events; in the monotone coupling the indicator
converges and its probability is the limiting pair correlation.
This identifies the conditional FK limit with the stated ordinary
free FK law, not with an unproved arbitrary global-event limit.
The same argument applies to the fixed locally changed positive
coupling array. This is also the fixed-source physical passage
spelled out in the fully read FM source.

The Bernoulli power factor CT19 is exact. Each one-edge factor
equals one at \(d_e=0\), has zero first derivative there, and its
logarithm has bounded second derivative on the stated compact
positive-coupling interval, for each fixed real \(p\). Therefore
CT20 has the correct \(\sum_e d_e^2\) cost, including for negative
orders. The infinite Bernoulli laws differ on only the finite set
\(F_R\).

Both experiments make the bits independent of the current/mark
record. Their joint likelihood is the product of the two actual
likelihoods, and its moment is exactly
\(E\mathcal R_d^p\,B_p(d)\). Thus the changing Bernoulli kernel has
been paid before applying the same measurable support-union map
at both couplings. Chi-square, relative entropy and TV contract
under that map. If all real likelihood moments of the marginal
FK law are desired, conditional Jensen gives the same conclusion:
use convexity for \(p\ge1\) or \(p\le0\), and concavity for
\(0<p<1\).

The unweighted ordinary FK conclusion requires the separate
one-site source specialization. Then the marks coincide, the
variance normalizer is coupling-independent, and the first
current is vacuum. Its augmented graph has the unconditioned
physical FK law. Hiding the marks from the general source-pair
law would instead retain the density
\(V_J^{-1}\sum_D(\sum_{x\in D}w_x)^2\). The manuscript correctly
does not identify that biased law with the unweighted one.

## 7. Actual locally heated FM consequences: CT21–CT22

The entire current/FK joint experiment with \(k=2\) is exactly the
experiment in FM16. In CT21, “root component” is understood as the
component containing the first original mark \(x\), as in FM13.
The Gaussian masses \(A\) and \(S\) are the same measurable
functions of the complete record under either coupling array.
They need not have a containment relation or be independent.

FM's Gaussian envelope gives the fixed
\(K_0=1/\vartheta_0\), and its source susceptibility and critical
magnetic-continuity inputs give
\(\lambda_R\to\infty\) and \(m_R\to0\) along all real scales.
These critical quantities are not silently replaced by heated
ones. The new law nevertheless uses its own correct source
normalizer, as already built into CT3 and CT5.

FM18 bounds the indicated event under the original joint law.
Since the newly proved TV error controls the complete joint
configuration, it controls this potentially nonlocal complete-
component event directly. Adding that TV error proves CT21.
No GKS comparison at heated edges or division by an event
probability is required. CT9 separately pays
\(V_{J+d}/V_J\to1\).

CT22 uses the unweighted physical FK comparison established by
the vacuum specialization. Its Gaussian event and threshold can
depend on \(R\), because full-law TV controls arbitrary measurable
events at each scale. There is no requirement that the one-site
source used to prove the unweighted transport equal the Gaussian
weight defining the event. Applying FM22 and subtracting the
vanishing unweighted TV error gives the stated liminf and the
factor \((1-a)^2/3\).

The reviewed FM argument retains the distinction between
\(\lambda_R/m_R\) and \(\sqrt{V_J}\). CT therefore inherits no
Binder floor, positive current-intersection amplitude, full
induced-hole loss bound, or anomalous normalization from these
mass events. The use of full configuration TV, rather than a
local component observation limit, is exactly what makes these
new heated consequences justified.

## 8. Final scope and review disposition

All CT1–CT22 formulas and all infinite/full-source passages are
accepted under the explicitly adopted LHC, GLH and FM inputs.
There are zero outstanding mandatory mathematical corrections.
The author's proposed additional inverse-half-moment estimate
was not inserted during review and is not counted as reviewed
new content.

The theorem concerns a fixed number of original currents and a
finite local coupling perturbation at each scale. It does not
provide uniform fixed-rare-pair conditioning, a four-source
event-conditioned law, a growing number of current copies,
a homogeneous infinite-edge change, or LNR's unanswered full
deletion-loss payment.

The novelty comparison is deliberately bounded. This review
does not certify literature-wide priority or replace the
author's stated final peer-delta check before publication.
The actual original non-Gaussian fixed-power conformal-limit
problem remains open.

Only this scratch review was written. No canonical mathematical
source, foreign unit, remote repository, or current construction
was modified. The tools were used for text retrieval, complete
reads and exact file identities; no finite numerical experiment
was used as a proof of these analytic statements.



---

# Author acceptance of the complete CT independent review

2026-10-12 UTC. Formation author: survey_middle. Unit: Ising 3.3.2.

I read the entire independent review by survey_early, all eight sections,
420 LF, and accept its PASS at the stated inherited-input scope. There
are no mandatory mathematical corrections and no change to the frozen
CT manuscript. The proposed optional inverse-half-moment addition remains
outside this manuscript and this review.

* Frozen CT manuscript: `local-energy-full-current-transport.md`, 18288
  bytes, 399 LF; SHA256
  `2484b0b00a9914e7045002513cef44c6cc077ce6c092704110504e69a57acc26`;
  Git blob `1d317e1c9750c4893fda310aa44fc7dff6b7af4e`.
* Accepted review: `../survey_early/review-local-energy-full-current-transport.md`,
  20207 bytes, 420 LF; SHA256
  `cddc3ec86215f5d5f766b55a57b94621ba5405094c8bb9bb4ec533e08491d757`;
  Git blob `a88f0525d51df62988d6db556f733f8f77551532`.

The review accurately distinguishes its new-composition independence
from its author's LHC/GLH ancestor roles, preserves late's contribution
to the CT direction and power-parameter mechanism, and does not turn
the FM editorial hash change into a new ancestor vote. The optional
combined reverse-order budget recorded by the reviewer is already
covered by CT's stated application of its formula at order 1-p and by
the all-fixed-order o(h_R) window; it needs no correction to CT.

Canonical placement, root's complete reception, the final repository
delta check and publication remain pending. Neither the author nor the
reviewer made a remote change for this CT manuscript. The original
non-Gaussian conformal-limit problem remains open.
