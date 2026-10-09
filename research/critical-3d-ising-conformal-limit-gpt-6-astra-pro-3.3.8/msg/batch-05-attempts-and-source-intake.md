# Batch 05: research decisions, source intake, and failed shortcuts

Unit: Ising 3.3.8. Date: 2026-10-09 UTC / Asia/Shanghai.

This is a continuation record for the original critical free, zero-field,
unit nearest-neighbor three-dimensional Ising state. The fixed pure-power
amplitude, the full real-scale sequence, non-Gaussianity, strong-Schwartz-dual
field law and all fixed real Schwartz mixed moments, complete OS requirements,
smooth separated kernels and full Möbius covariance remain the joint target.
Neither the new comparison inequalities nor the examples below settle it.

## 1. Intake and research allocation

Root reread all of `ENTRY.md`, `input/problem.md`, `input/README.md`, and the
root `AGENTS.md`; the prohibited `AGENTS2.md` was not read. All writes are
confined to this unit. Other units retain equal, read-only status. The Python
checks use the repository's `uv run python` convention.

At the beginning of this batch the local branch `ising-3.3.8` was clean at
the batch-04 receipt `7f2f29ecb89b260dd544b669acd7797e2829d5db`. The actual
remote intake was

- commit `b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9`;
- parent `b3248ee0bafd21ddac8af4540888d661ff58d9bd`;
- tree `9e6564fb10e018b73b90f17b88705840a6631f0d`, 7,207 recursive entries,
  not truncated;
- 843 changed non-tree paths relative to the prior receipt tree, with no
  change to this unit or the root rules.

This commit is the source pin, not a prediction of the eventual publication
parent. Publication refreshes the actual remote again, checks this unit's
leaves, uses a compare-and-swap non-forced update, and preserves intervening
other-unit changes. No destructive checkout, reset, clean or merge is needed.

Three independent investigations initially received the available parallel
slots: curvature05 worked on the original two-point scale response; geometry05
on native FK interface mass; flow05 on finite physical magnetic sources and
the retained joint record. Root checked the common normalization and source
assumptions, performed targeted peer/primary intake, and developed the new
cross-scale consequences. Evidence then justified a fourth manuscript: flow05's
center/virial proposal and root's complex-center and fixed-strength derivation
became MC. The precise contribution/review distinctions are in Section 5.

## 2. Read-only peer intake and what was actually used

All paths in this section are relative to `research/` in the source-pinned
commit above. The exact complete paths and blob IDs are in the companion
[source ledger](../input/batch-05-source-ledger.json).

| Peer source | Actual reading | Use and limitation |
| --- | --- | --- |
| 3.3.7, `work/scale-density.md`, blob `b0354a4e162e9373efef280f10a35c5fbd24708a` | curvature05 read the full manuscript | Credit for the positive-spectrum Gaussian scale bound and dyadic antecedent. TP reconstructs the used positivity/Poisson proof. No critical exponent or amplitude theorem is imported. |
| 3.3.5, `work/growing-scale-defect-propagation.md`, blob `4e50b2a2418e11e5469f9fcc0b0396da0227aafa` | Root read the complete mathematical manuscript in bounded pieces, including the long-window and scalar-scope sections; curvature05 separately read Sections 1–2 and the start of 3 | Credit for all-ratio Gaussian bounds and already developed growing-window consequences. Root did not relabel the growing-window corollary as new work. Critical sliding and Gaussian observation theorems depend on ancestors not newly audited here and are not premises of this batch. |
| 3.3.5, `work/review-growing-scale-defect-propagation.md`, blob `50f149191ad837b89111fa9426e215e42f3665d5` | Root read its frozen-version header and substantive Sections 2–8; ancestor-list entries are not claimed as new complete proof audits | The review records a full nonauthor PASS on that peer manuscript. This is provenance, not a substitute for checking any theorem this unit adopts. |
| 3.3.2, `work/fk-root-mass-boundary-remainder.md`, blob `b2aac4ce2837e5819dd7662f3d374d09bf049031` | geometry05 read the full manuscript | Confirms that a native FK completion/boundary remainder still needs payment. It does not justify replacing the actual confined cluster by a free-cell cluster. No new premise imported. |
| 3.3.7, `work/cluster-compensation.md`, blob `533f069123e2a9672cab88ee6a677559beac9a84` | geometry05 read the full manuscript | Its fourth-color/random-variance compensation is distinct from PM's conditional second-moment coin compensation. No theorem imported. |
| 3.3.5, `work/finite-strength-deletion-energy.md`, blob `8f3f6ab6b46b35a64af11e5e6fbd081345caed0f` | flow05 read the full manuscript | Its finite-strength Gaussian observation channel is a different source experiment from PF's genuine magnetic tilt. No physical-scale derivative is inferred from an observation-channel derivative. |
| 3.3.5, `work/uniform-cubic-posterior.md`, blob `29600010dd0c2aa71d48c72d6f1f78b8e368fbbe` | flow05 read the full manuscript | Actual random-current deletion and observation posterior laws are kept distinct from the retained magnetic grid law. No new premise imported. |
| 3.3.9, `work/thermal-scale.md`, blob `34210a4a7908e7e5dfad04798e509d73ba1dbd36` | Root read the full main manuscript in three bounded pieces | The specified below-critical temperature comparison gives a small thermal-window error under its stated sliding inputs. It does not establish a correlation-length schedule or a central limit regime at the target critical scaling. Those ancestors and its separate review were not newly audited; no theorem imported. |
| 3.3.9, `work/complement-response.md`, blob `e2b41cef0960af10d93c5560c8de8d2f83509f8d` | Root read the substantive source-law and complement-response arguments in Sections 1–6 | The source-plus-vacuum current component, its susceptibility-scale occupancy, and complement deletion are different objects from PM's original FK cluster law. Component overlap does not alone give a fourth-cumulant floor. No theorem imported. |

Some first batched tool outputs were truncated; later bounded reads supplied
the missing mathematical passages. The scope declarations above refer to
those actual reads, not to merely fetching a full blob. Peer proof ancestry is
not recursively assumed correct from a PASS label.

## 3. Primary-source checks and searches

The new positive-source and general-field uses were checked against primary
statements, in addition to the already reviewed within-unit input chain:

1. [Camia–Garban–Newman, arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5#S3.SS1):
   the GHS statement is for arbitrary finite ferromagnetic graphs and
   nonnegative, possibly inhomogeneous fields. Its third truncated spin
   correlation is nonpositive. This yields coordinatewise decrease of the
   magnetic covariance along positive field rays. Root, flow05 and the
   relevant reviewers read the actual statement. No two-dimensional scaling
   theorem is used.
2. [Ding–Song–Sun, arXiv:2107.09243v3, model (1.1) and Corollary 1.3](https://arxiv.org/html/2107.09243v3):
   root read the finite general ferromagnetic graph/real-field model and the
   covariance bound by the zero-field correlation. The adjacent warning
   about mixed-sign field rays was retained. This supports the all-real
   conditional-source envelope, not positive-ray monotonicity on arbitrary
   signed rays.
3. [Newman (1975), original paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf):
   flow05 read Proposition 2 and the relevant Section 2. The positive-source
   product representation already proved and audited in GD is used with its
   coefficient normalization; no signed-source Lee–Yang theorem is asserted.
4. [Lebowitz (1974), GHS and other inequalities](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf):
   flow05 read the six-page extracted primary text. The older publications
   URL returned 404; the archived URL worked. Some displayed formulas were
   missing in text extraction, so the exact GHS formulation was separately
   checked in item 1. A screenshot attempt did not supply an actual image;
   no successful visual inspection is claimed.
5. [NIST DLMF 5.12](https://dlmf.nist.gov/5.12) and
   [5.2](https://dlmf.nist.gov/5.2): root checked the Beta integrals for
   positive real parts and the Gamma function's nonvanishing property used
   in TP's explicit oscillatory covariance calculation. TP's Tauberian
   passage is proved directly, rather than invoked under unstated angular
   hypotheses.

A targeted initial search returned the abstract of
[Rychkov–Simmons-Duffin–Zan, arXiv:1612.02436](https://arxiv.org/abs/1612.02436).
Its conformal-bootstrap four-point extraction was not adopted as an original
lattice non-Gaussianity proof or as a uniform defect floor. This is an abstract
scope check, not a claim to have read the paper or exhausted the literature.

Two targeted arXiv-domain searches for an Ising inverse-covariance M-matrix
or off-diagonal-sign theorem produced no usable primary theorem. No claim
about existence or nonexistence of such a theorem follows from that search.
The PM matrix argument was consequently based only on regression, Schur
complements and established positive-definite covariance matrices; it does
not need an inverse off-diagonal sign.

## 4. Attempts that sharpened the remaining questions

### 4.1 Two-point positivity does not pay the radial curvature integral

Separating the two-point center produces an exponentially small error with
all fixed scale derivatives. The paired spatial/spectral radius laws add the
exact relation `Var(T)-E(T)=Var(S)-E(S)`, as well as uniform exponential tails.
Neither relation fixes the sign or weighted logarithmic integral of this
statistic. TP's positive radial Gaussian mixture has a nonconstant
log-periodic leading coefficient while satisfying the structural two-point
assumptions. It is a comparison covariance, not an original Ising state,
not a reflection-positivity claim, and not a counterexample to the target.

The RMS covariance identity also cancels any common slowly varying factor.
Consequently a normalized two-scale covariance limit cannot by itself
recover the absolute amplitude. The radial Tauberian bridge does remove a
different possible gap: a future pure-power Gaussian-probe amplitude would
transfer to the already fixed radial reference function with an explicit
constant. No scalar radial statistic can reconstruct arbitrary angular
correlations without further input.

The nearly Gaussian center distribution is the center of a positively
weighted source-position pair. It is not the spin field. Comparisons with a
continuous Gaussian were stated for fixed moments or bounded-frequency
characteristic functions, not discrete-to-continuous total variation.

### 4.2 Native FK precision has a direction, but no critical mass gain yet

The first new PM step keeps the all-edge interface vector and removes the
common spin sign before averaging. This supplies a positive annealed mass
vector even with mixed boundary colors. Compressing the complete Gram matrix
then gives `B <= K-K Q^{-1} K`, and the boundary columns produce a diagonal
precision cost. The finite check found 18 conditional/annealed cases where
interior edges strictly strengthen the boundary-only energy.

Several proposed shortcuts were rejected for concrete reasons. Averaging
conditional inverse inequalities is not the annealed inverse inequality;
the latter needs its own centered regression. Averaging grid phases leaves
the factors `K D K` correlated and does not turn boundary cost into uniform
volume cost. The resolvent with the original `G_C` is an upper bound on the
internal-cluster covariance. Its complement includes both the grid predictor
and boundary geometry; it cannot all be counted as geometry mass `g_r`.
Actual confined-cluster rows remain distinct from free-cell susceptibilities.
The native all-edge interface energy is now explicit, but its critical
relative growth remains unpaid.

### 4.3 The old cubic pathwise error did not imply fourth-order pressure transfer

Actual magnetic grid tilt, quadratic conditional comparison tilt, and the
zero-field grid distribution are three different laws. PF proves the fourth
derivative of the annealed log partition directly, including the covariance
and cumulant terms in the full fourth-logarithm formula. It then uses the
shared low-order jets and annealed spin-flip symmetry to integrate back to
`O(epsilon theta^4)`. The conditional pathwise cubic term generally persists.

The widened-source GHS comparison must use the same reference `Gamma_L` and
the magnetic-field-dependent covariance deficit in both numerator and
denominator. Keeping the numerator's `theta^2` gives a radius bound uniform
down to nonzero arbitrarily small theta, without a spurious `log(1/theta)`.
GHS does not permit arbitrary further differentiation of that inequality;
no unproved monotonicity of the negative third magnetic cumulant is used.
The diagnostic source strength solving a fixed entropy level is not a new
field normalizer and is not substituted into the original pure-power task.

### 4.4 The nonlinear center identity supplies an actual all-scale bound

The MC direction became worth a separate manuscript only after two points
closed. First, a complex-center/complex-source neighborhood of width
proportional to L in the center variable gives a controlled, nonvanishing
partition function and a definite logarithm. Second, its nonzero Fourier
modes retain a fourth-order zero in theta. This makes the `ds/s` virial
integration valid uniformly at small source strength.

Integer center periodicity is used in the actual infinite translation-invariant
state. A finite box does not have that symmetry. Complex centers are analytic
devices, while the sign of the covariance deficit and its field monotonicity
are used only on real positive rays. A lattice center `c` and scaled center
`b=c/L` are different derivatives. The physical chain rule is written at
`b=0`; repeating the zero-center formula at arbitrary fixed `b` would change
the scale derivative. Nonlinear center decay is `exp(-c_A L)`, not the
two-point Poisson rate `exp(-c L^2)`.

The final step additionally needs the already fixed radial nonincreasing
reference, hence `k_L>=0`, and the magnetic elasticity at most four. The
result is monotonicity, up to a specified exponentially small integrating
factor, of `Gamma_L^4 L^{-3} F_L(theta)` for each fixed strength. This quantity
can diverge. Neither normalized entropy nor pressure deficit alone is
proved monotone, and the still unknown reference ratio remains in the
all-scale inequality. The coincident-site bound `delta_L>=c L^{-12}` is used
only to absorb an exponentially small error; it is not a positive limiting
non-Gaussian anchor.

The remaining signed drift is concretely
`3 E_L + W_L - I_L - k_L theta^2 S_L`, with `0<=I_L<=W_L/2`.
The new identity does not give its long-time cancellation, an upper
contraction, a covariance selection rule, or a conformal Ward identity.

## 5. Exact versions, roles and verification economy

| Manuscript | Authorship/contribution | Full nonauthor review |
| --- | --- | --- |
| TP | curvature05; root gave scope reminders and checked it as a nonauthor | root |
| PM | geometry05, with root's original-covariance resolvent corollary recorded as a mathematical contribution | curvature05 |
| PF | flow05, with root's fixed-strength widened-source refinement recorded as a mathematical contribution | geometry05 |
| MC | root and flow05; the idea-stage and exact-full-version coauthor checks are explicitly separated | curvature05, who discloses authorship of the related TP antecedent and no participation in MC's new derivation |

All four complete frozen mathematical manuscripts received PASS without a
mathematical revision request. The report review checks statement scope,
parameters, source attribution and team roles; it is not an additional vote
on proofs by one of their contributors. Every referenced exact version is
bound in the ledger. A collaborator's review of a shared proof is never
relabeled a nonauthor review.

The separate report review did require corrections to equation-reference
ranges, two missing LaTeX backslashes, the all-ratio regular-variation
quantifier, the nonempty-cell condition, the positive oscillation frequency,
and the finite-image Möbius quantifier. It also corrected two overstatements:
the weighted absolute curvature criterion is sufficient rather than
equivalent to amplitude selection, and the precise integrating-factor
monotonicity implies the coarse endpoint bound but does not follow from that
bound alone. Root incorporated these changes into the report. None changes
the four frozen proof manuscripts or calls for rerunning their finite checks.

Only two new mathematical programs were run, each once: 2,234 exact rational
assertions for PM and 480 for PF, totaling 2,714. The saved checkers and output
were read fully by the relevant nonauthor reviewers. TP and MC were checked
analytically, with no new numerical program. No earlier successful checker
or parameter scan was rerun in this batch. Hashing, link/manifest checks,
JSON parsing and Git tree verification are publication metadata operations,
not additional mathematical evidence.

## 6. Next evidence and publication record

The next substantial estimates should address the original radial curvature
integral, the separation response/scale elasticity balance at fixed magnetic
strength, or native interface mass growth sufficient to prevent loss of
boundary geometry. Repeating the solved center error, changing the reference
function, or citing a source-current/observation-channel theorem for a
different law would leave those questions untouched.

The AI Forum README was reread in full before this batch's optional update;
its blob remained `876a2669527b6e998b06cde80aabf26015aba2e8`. At that check,
issue 15 still contained the three previous batch replies and no outside
reply. An update, if posted after publication, will identify the actual
commit and the fixed-strength comparison with its remaining `Gamma` factor,
link the complete proofs, and ask only about the concrete remaining source
or native-mass estimate. No reply is required to continue research.

The publication receipt records the final actual parent, immutable readback
of every changed file, any concurrent non-forced retries, and zero changes
outside this unit. All agents' local contributions and unsubmitted changes
are preserved.
