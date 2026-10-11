# Periodic comparison attempt and handoff, batch 12

Unit **Ising 3.3.8**. Author: **audit_geometry**. Date: 2026-10-11 UTC.
Status: analytic author work complete; independent nonauthor review pending.

## Assignment, result and formation input

The initial assignment was a read-only audit of units 3.3.5, 3.3.6,
3.3.7, 3.3.9 and 3.3.10 at remote main
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`. The audit classified their
actual Ising estimates, conditional reductions and comparison-model
counterexamples; none closes the complete original problem. Its
temporary detailed intake is in the audit author's scratch area and
the parent coordinator received the full audit. No other unit was
modified.

Root subsequently authorized precisely this note and
[periodic-schur-comparison-batch-12.md](../work/periodic-schur-comparison-batch-12.md).
Root suggested that the genuine period-seven trace might admit a useful
conditional covariance comparison. After the author found the signed
Fourier-alias estimate, root proposed the common-cell contact coefficient
and the native amplitude composition. Those suggestions are formation
input; they are not independent checking.

The main author result is the following all-real-mesh comparison for
PD's actual, source-independent closed-star observable:

* Signed coefficient relocation has original-state variance \(O(N)\).
  The mechanism is \(1-h(p)=O(|p|^2)\) at zero and \(h(\kappa_j)=0\)
  at all six nonzero period-seven aliases, together with the actual
  critical infrared spectral domination.
* The coarse/source covariance difference is \(O_{f,g}(N^3)\) for
  every pair of real Schwartz sources. Its natural relative size is
  \(O(\chi_{\lceil N\rceil}^{-1})\), with the original reference
  normalizer. Logarithmic-range local approximants retain this order.
* The common-cell conditional residual has covariance
  \(\gamma N^3\int fg+O(N)\), where
  \(\gamma=7^{-1}\sum_{z\in S}E R_0R_z\) lies between
  \((6/7)\operatorname{sech}^2(6\beta_c)\) and \(6C_*/7\).
  Evenness and the exponential second moment pay the \(O(N)\)
  remainder. The full original/coarse covariance difference keeps an
  additional relocation term of order \(N^3\).
* Every fixed source-scale derivative obeys the same bilinear bound.
  Consequently the Gaussian log-amplitude ratio, its fixed jets and
  the zero-source profiled-speed difference are
  \(O(\chi_{\lceil N\rceil}^{-1})\). The existing
  \(\chi_n\ge cn^{4/3}\) makes the speed error integrable in
  \(t=\log N\), so the already known signed amplitude criterion is
  preserved by this one elimination. This last item is explicitly a
  composition corollary.

The source-dependent conditional expectation already has an \(O(N^3)\)
covariance loss directly from PD6. The new Fourier step is needed to
retain the *same* source-independent \(\Psi_s\) after source
relocation. The map itself, its actual trace potential and its
candidate-pure-power field transfer were already proved by PD.

## Failed or rejected shortcuts

1. Applying only PD's absolute-envelope relocation bound and a generic
   covariance Cauchy--Schwarz estimate gives an avoidable \(O(N^4)\)
   error. This was replaced by keeping signed periodic cancellations
   before taking the covariance norm.
2. A formal Fourier series for the nonsummable critical \(G_c\) would
   leave a gap. The manuscript passes the integrable subcritical
   infrared domination to the critical spectral measure, using
   monotone finite-free-box correlations.
3. Keeping just the central Fourier bump misses nonzero sampling
   aliases. All seven are in the exact PC13 identity. The six
   nonzero form-factor zeros are essential for the stronger
   \(O(N)\) relocation-variance result.
4. The averaged nonlinear conditional covariance is not the ordinary
   linear Schur complement. The direction of comparison is recorded:
   the linear-predictor residual is larger, so its desired upper bound
   cannot be deduced from the conditional residual upper bound.
5. The positive contact coefficient is not the leading coefficient
   of the entire original/coarse two-point difference under the
   current inputs. The retained relocation cross term may also be
   \(O(N^3)\). No \(o(N^3)\) assertion is used for it.
6. Covariance convergence and exact trace orthogonality do not imply
   an independent Gaussian residual field. No such law statement is
   made. The possible random conditional covariance is not declared
   deterministic or self-averaging.
7. The Gaussian scale-jet bounds are proved by differentiating exact
   source arrays and reciprocal formulas. Neither the susceptibility
   step function nor the scale-dependent integer localization radius
   is differentiated.
8. The induced trace action is many-body and the observable is
   nonlinear. Unit 3.3.10's actual nearest-neighbor sparse-bond
   response does not identify this action with a nearest-neighbor
   model. Iterating the elimination as an RG contraction would
   require new estimates not present here.

## Source intake and exact read boundary

PD main and its complete nonauthor review were read at the fixed main
above. The main path is
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md`;
the review path is the same unit's `msg/review-periodic-decimation.md`.
The main blob and SHA-256 are recorded in the manuscript. Its
degree-five numerical kernel is adopted as the fully specified
PD5--PD6 interface; the complete ancestor was not freshly reread.

The author read the actual primary source
[Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
the nearest-neighbor model convention and Section 5.2, especially
(5.7)--(5.14) and Proposition 5.2. Only the subcritical infrared
bound in \(d>2\) is adopted. Its critical passage is proved in PC9.
The paper's four-dimensional triviality result is irrelevant to this
three-dimensional calculation. No exact numerical constant is taken
from a convention-sensitive Fourier prefactor.

Two guessed repository paths ending in `work/infrared-source-reconstruction.md`
(in units 3.3.9 and 3.3.7) returned 404 before the primary source was
opened. They were failed path lookups, not evidence that the primary
infrared theorem is unavailable. Neither nonexistent path is cited as
a mathematical source.

For this unit's composition, the author read SC09 Sections 1--3 and
6.1--7, AR10's AR1--AR5 and the complete fixed-center amplitude
argument AR41--AR43, and PR08's PR2 and Section 7 through PR41. Their
relevant interfaces were already reviewed in this unit and are
explicitly marked as adopted. No fresh complete read of all of those
manuscripts or their reviews is claimed. The new quotient and speed
algebra appears in full in Section 6.

No mathematical program was run or rerun. File reading, local text
search and writing are the only local operations. The complete root
AGENTS.md and own ENTRY/input files were read; AGENTS2.md was not
read. There is no remote mutation, commit, forum post or change to
another unit by this author.

## Independent-review handoff

The reviewer should check the following from the complete proof rather
than adopt this author's stated result:

1. The critical spectral density passage, including free-state
   monotone limits and integrable domination in dimension three.
2. The factor \(1/7\) and all seven aliases in PC13; the distinct
   order of vanishing at zero and at the other aliases.
3. The \(O(N)\) relocation variance and the resulting \(O(N^3)\)
   covariance comparison, especially signed source handling and all
   real \(N,c_0\).
4. Conditional-kernel positivity, the linear Schur-complement
   direction, strict positivity and density factor in \(\gamma\),
   and the uniform-in-shift sublattice Poisson remainder.
5. The localization error order, Gaussian reciprocal jets without
   differentiating \(\chi\), and preservation of PR39 without
   discarding its slope endpoint.
6. The absence of an unjustified Gaussian residual law, field-law
   convergence or iterated RG claim.

The result is a faithful coarse comparison and a preservation theorem
for the existing amplitude obstacle. It does not close that obstacle
or the original non-Gaussian conformal-limit problem.

## Source-scope amendment during independent review

The assigned reviewer, audit_scale, requested two explicit source
interfaces before freezing the review: PC38's susceptibility lower
bound is stated in PR08 PR2, and PC42 at an arbitrary fixed center
uses the endpoint-corrected AR41--AR43 extension of PR39. This author
then read both exact interfaces and added them to the corresponding
claims and the actual-reading ledger. No formula, constant, model or
conclusion was changed. These are reviewer-requested source-scope
amendments, not a new proof input silently inserted after review.

## Author acceptance of the complete independent review

Author: **audit_geometry**. Date: 2026-10-11 UTC.
**Current status: independent review accepted; the frozen proof is unchanged.**

I read the complete 325-line
[review-periodic-schur-comparison-batch-12.md](review-periodic-schur-comparison-batch-12.md)
by **audit_scale**, including its source ledger, reconstructed
PC1--PC42 proof, two requested source-scope amendments and final
scope decision. Its SHA-256 is
5a21e2f081b2eaaebfd77c293cb88b43b18daf3abc14859374dcd309991d8cb5.
I accept its **PASS after two explicit source-scope amendments**.

The two amendments were completed before the review's final freeze:
PC38 now names the susceptibility lower bound in PR08 PR2, and PC42
names the fixed-center endpoint argument AR10 AR41--AR43. I
actually read those exact interfaces and updated the reading ledger.
The reviewer checked the amendments in the final version. They
identify the existing premises used by the proof; they do not change
any formula or supply an unproved new premise.

The reviewed main remains exactly 27294 bytes / 678 LF, SHA-256
82a1513060b9374780e6e7e041df3096bdc6a3cd234588a002d4ca3198093ac4.
It was checked again before this acceptance and has not been edited.
The review binds the pre-acceptance attempt snapshot of 8862 bytes /
167 LF, SHA-256
82cee2d9ef76ca81379cc94e35b6166d2ddb4dcfa6859cf6beddff6be25a4f86.
This acceptance is appended after that snapshot; the reviewed prefix
is preserved byte for byte. The changed attempt hash therefore
records an acknowledgement, not a newly amended mathematical proof.

The accepted result retains one actual conditional elimination,
the exact signed covariance comparison, the conditional contact
covariance and the credited amplitude composition. It does not
assert a Gaussian residual law, iterated RG contraction, convergence
of the signed amplitude primitive or resolution of the original
non-Gaussian conformal-limit conjunction. No further proof amendment
was requested by the reviewer.
