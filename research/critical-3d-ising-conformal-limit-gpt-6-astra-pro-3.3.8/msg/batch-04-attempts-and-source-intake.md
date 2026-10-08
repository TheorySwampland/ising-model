# Batch 04 attempts, scope boundaries, and source intake

Unit **Ising 3.3.8**. Research date: 2026-10-08 UTC.

The complete `ENTRY.md`, `input/problem.md`, and `input/README.md` were read
again. Their current byte counts, SHA256 hashes and Git blob identities are
bound in [the source ledger](../input/batch-04-source-ledger.json), and are
unchanged from the previous batch. The full fixed-power, all-real-mesh,
all-Schwartz-moment, non-Gaussian conformal problem remains the target.

The starting research/receipt commits were
`08c9a2bfb9d68af4985323a87780c2e4225a1098` and
`23cf3b66896c773409f5ac27b44a15b72c34f3d8`. Fresh read-only intake used
`3a3508a4335e81173eb42b3517cce6b2e4fddad2`, tree
`6eac18262bf57f0fddcd11dc8c8d52ff0ca294d4`. The intake recorded 6,036 tree
entries and 72 changed paths, with no own-unit or protected-rule changes.
Other units retain equal status and were not edited. No peer summary is
treated as an additional axiom.

## 1. The four retained advances and their actual gaps

**RF — original physical-scale fourth-defect flow.**
[retained-joint-flow-batch-04.md](../work/retained-joint-flow-batch-04.md)
uses the entrywise sign of the original zero-field four-point Ursell function
as a positive measure. For a Gaussian observed probe, its unnormalized
fourth deficit is a Laplace transform in inverse squared physical scale.
Whole-quadruple Hölder gives genuine comparisons between different physical
scales, and a logarithmic moment bound gives small-defect damping of every
fixed dilation derivative. The normalizer is still the original compact
reference \(\Gamma_L\); the Gaussian probe's variance is \(v_L\), not
silently one. An exact conditional cumulant identity transfers the result to
the bulk functional \(\mathcal J=6\mathbb EP^2D-\mathbb EP^4-3\mathbb ED^2\),
with \(D=v_L-Q\), even at unrelated endpoint grids. No positive limiting
defect, covariance uniqueness, or contraction is obtained.

**CL — original boundary-geometry response.**
[contact-localization-batch-04.md](../work/contact-localization-batch-04.md)
strengthens the old geometry covariance by proving its entrywise
nonnegativity under every fixed, possibly mixed-sign boundary. It decomposes
into a conditional bond covariance and an increasing-spin-response
covariance, each PSD and entrywise nonnegative. Orthogonal projection onto
individual active Bernoulli coins gives a native lower bound through squared
mean pivotal masses. The geometry contact mass consequently dominates a
squared internal-cluster boundary susceptibility trace. The explicit
finite-energy specialization has order \(r^{-1}\); it is not a growing
critical susceptibility estimate. No same-scale comparison to the bulk
susceptibility has been supplied.

**SS — two physical source experiments and changing terminal grids.**
[scale-source-response-batch-04.md](../work/scale-source-response-batch-04.md)
compares two actual magnetic tilts of the same original spin space. The
relative entropy lost by coarsening the terminal observation equals one half
of a final-law conditional innovation variance, up to a cubic cell budget.
For source profiles at \(L,L'\), that remainder contains the genuine factor
\(|\log(L'/L)|^3\varepsilon_{R,s}\). The argument keeps the final tilted
conditional expectation and allows signed baseline and increment fields.
It also identifies a baseline conditional recovery kernel and the physical
Fisher information lost at a coarser grid. The remaining physical derivative
is a signed covariance, not a proved dissipative term. This is relative
information of source experiments, not KL distance between unperturbed
whole-field pushforward laws on different meshes.

**GD — one positive defect controls signed field records.**
[gaussian-defect-transfer-batch-04.md](../work/gaussian-defect-transfer-batch-04.md)
combines scalar positive-source Lee--Yang control with signed polynomial
interpolation and a Gaussian-window/tail argument. It compares signed
characteristic functions, all fixed Schwartz mixed moments, and fixed
physical-scale paths to one common Gaussian lattice field carrying the
actual two-point function. On a vanishing-positive-defect branch, all field
subsequential limits are Gaussian; the covariance subsequence is still
needed. Neither existence nor exclusion of that branch is proved, and no
full-sequence covariance selection or pure-power amplitude follows.

## 2. Attempts that stop at a definite inference boundary

1. **Raw monotonicity does not survive variance normalization.** RF's raw
   Gaussian-source deficit increases with its source window. The normalized
   defect need not increase. Two independent spins with positive weights
   give an exact finite warning. The proof only claims its displayed
   fixed-ratio and small-defect propagation inequalities.

2. **A positive Laplace transform can retain log-periodic freedom.** The
   positive density \(u^{\alpha-1}[1+\eta\cos(\omega\log u)]\) has a
   completely monotone Laplace transform with a nonconstant log-periodic
   coefficient after power normalization. This is an abstract positive-
   measure scope example, not an Ising state. It shows why positivity and
   bounded logarithmic jets alone do not select one positive-defect limit
   or eliminate a slowly varying/oscillatory normalizer.

3. **Whole-quadruple Hölder is not mixed-leg Hölder.** RF interpolates two
   full Gaussian weights under one positive measure. Positivity of a
   symmetric four-tensor alone does not imply the corresponding mixed-leg
   diagonal bound: the measure supported on permutations of \((a,a,a,b)\)
   gives a direct failure. No such mixed-leg inference is used in GD.

4. **A signed fourth cumulant can vanish without Gaussianity.** GD's new
   finite pair-Ising calibration has \(G_{ab}=1/3\) and
   \(F=\sigma_a-\sigma_b\), with
   \(\operatorname{Var}F=4/3\), \(\kappa_4(F)=0\), and
   \(\kappa_6(F)=-128/9\). The positive envelope instead has a nonzero
   fourth deficit. Therefore the envelope cannot be replaced by the signed
   source's own fourth cumulant. This finite homogeneous ferromagnet is not
   asserted to be the critical cubic state.

5. **Entrywise covariance domination is not a signed Loewner statement.**
   The conditional-star quadratic form \(-3/7\) checks the obstruction
   explicitly. The new positive Gaussian probe is kept where its positivity
   is required. Likewise the zero-field entrywise sixth-Ursell sign discussed
   in peers does not contradict the existing signed-direction PSD failure;
   these have different quantifiers. No old S6 checker or broad scan was
   rerun without new evidence of a defect, and no S6 theorem is a premise of
   this batch's four proofs.

6. **Product-coin response is not thermal response.** CL freezes all spins
   and varies an agreeing-edge Bernoulli coin. Its first-order projection is
   a lower variance bound, not an Efron--Stein upper bound reversed. Changing
   the original FK/Ising temperature would also change the spin law, so that
   derivative cannot be identified with the coin response. Product
   association is used conditional on all spins; FKG is not assumed for a
   mixed-color bond marginal conditioned only on the grid.

7. **A boundary row with whole-cluster confinement is not a free-cell
   susceptibility.** CL's boundary trace still contains an original-FK
   confinement event. The newly positive geometry term supplies a second
   native route to a contact-mass lower bound, but does not justify importing
   a free-boundary finite-size lower bound for that row. Its higher-order
   coin-projection remainder is PSD; no entrywise sign is claimed after
   subtracting the first-order projection.

8. **Logarithmic averaging leaves a mass-weighted radius moment.** The
   integral of the old escape remainder equals an expectation of cluster
   mass times a clipped logarithmic radius. Almost-sure cluster finiteness
   does not make this weighted expectation uniformly finite. Sending the
   outer radius to infinity does not close the localization estimate.

9. **Information coarsening is not physical dilation.** SS proves a
   nonnegative loss when the same two experiments are observed on nested
   sigma-fields. Changing physical scale leaves a signed covariance of the
   dilation jet with a conditional log likelihood. FKG and the arbitrary-
   field Schur bound do not assign its sign. Local positive Fisher
   information is a metric statement, not a time-directed Lyapunov law.
   Source tilts on one spin space must also be distinguished from entire
   distribution-valued field laws on different lattice meshes, which can
   have a support singularity.

10. **A Schwartz tail need not admit a Gaussian envelope.** GD separates a
    bounded Gaussian window from an actual Schwartz tail; it does not bound
    every Schwartz function by one Gaussian. The common Gaussian comparator
    is reused over all physical scales. Independent Gaussian redraws would
    lose the cross-scale covariance statement. Vanishing defect determines
    Gaussian character on a chosen branch, not its covariance limit.

No one of these failures is a negative answer to the full Ising problem.
They record why the displayed valid statements cannot be strengthened by the
particular shortcuts considered.

## 3. Parameter and observation dictionary

| Parameter or record | What is varied or revealed | What the batch does not identify it with |
| --- | --- | --- |
| Physical \(L\), \(\log L\) | Sampled test profiles and the actual smooth normalizer in one fixed state | Integer grid radius or heat-bath time |
| Grid \(r,s\) | Actual coordinate-plane spins; conditional projections | Physical dilation, or deletion of intermediate levels with a different terminal law |
| Magnetic strength / source interpolation | Genuine tilted laws \(e^{F_b}\mu_0\), with signed coefficients allowed where stated | A changed pair interaction or an unperturbed field-law comparison |
| Frozen-spin edge coin | Independent active Bernoulli coordinates in Edwards--Sokal given all spins | Original thermal derivative or mixed-color FK association |
| Temperature / pair coupling | Changes the Gibbs interaction and its graphical law | Fixed-state Gaussian-source dilation |
| Single-site heat-bath time | A reversible dynamical semigroup in the peer response work | This batch's static physical parameter or SS observation entropy |
| Whole-cell reset time | Auxiliary clock from batch 03 | Ordinary Glauber critical time or a new physical-flow result |
| Full original FK geometry plus grid colors | More information than grid spins alone | Sourced-plus-vacuum random-current components or two-replica allocations |

In RF, \(\Delta\) denotes a fourth defect. In SS, \(\delta\) denotes a
logarithmic physical displacement. The shared letter should not conceal
their different roles or error powers.

## 4. What was actually read and adopted

The machine-readable ledger records every peer path, pinned Git blob and
reading scope. The following distinctions govern adoption.

**New direct primary use.** Root directly reread Ding--Song--Sun,
arXiv:2107.09243v3, Corollary 1.3 and its finite-model statement; only the
arbitrary-real-field finite-graph covariance bound is adopted. Root read
Srivastava--Szegedy, arXiv:1407.5991v1, Theorem 2 and the complete three-page
HTML/PDF, retaining the strict-coordinate and connected-graph conditions in
the finite-graph zero-free statement. The first direct URL attempt was
disabled, but access subsequently succeeded through the abstract page and
its links; this is not a missing-source case. RF's author directly read
Aizenman--Duminil-Copin, arXiv:1912.07973v4, Sections 3.1--3.2, equations
3.6--3.11. Root separately read the switching definition/equation 3.6 and
the relevant 3.7--3.11 text with following context. Root did not read the
whole paper, and no four-dimensional decay, tree improvement or triviality
theorem is imported.

**Previously reviewed chains retained.** Edwards--Sokal's edge/color
dictionary, qualitative critical cluster finiteness, the original source
envelopes, normalizer jets, cell Gaussianization, and fixed-grid path
approximation are used through their already audited chains. Required
sections were revisited where the manuscripts specify it. This is not a
claim of a new complete audit of all old literature or proofs. CL proves its
new coin/spin decomposition directly; SS proves its change-of-baseline and
endpoint information identity directly.

**Credited scalar Lee--Yang background.** Root read the complete unit-3.3.2
`lee-yang-coordinates.md` at the pinned intake. The actual adopted/rederived
part is Section 2's positive-source paired product and its distinction
between a fixed-source product and a Gaussian factor appearing in a limit.
Section 5 was checked for polarization overlap. No low-root convergence or
response hypothesis is imported. GD derives the quantitative bounds it needs
and keeps fixed-source finite-volume passage explicit.

**Root's other bounded peer intake.** Unit 3.3.4's complete
`source-prior-localization-batch21.md` concerns an H-envelope and a
first-separation marked marginal of a sourced-plus-vacuum component; it is
not the original single-replica FK mass-escape law in CL. Unit 3.3.6's
complete Shlosman/S6 intake and its independent review distinguish entrywise
S6 from signed tensor PSD. Root did not newly obtain the Sylvester primary
PDF, and no claim requiring it enters this batch's proof premises.

**RF author's comparison.** Unit 3.3.6's complete
`fourth-ursell-derivative-attempt.md` and
`source-cumulant-thermal-decomposition.md` change pair couplings or use
two-replica allocation observations. They do not provide the fixed-state
physical-source sign used by RF. Their unproved M4 input is not adopted.

**CL author's comparison.** Unit 3.3.7's complete `cluster-stein.md` and
`mean-field-cancellation.md` retain ordinary-FK square-mass Palm weighting
and exhibit a Gaussian mean-field cancellation regime. Their displayed
binomial and FK/color deductions were inspected. Their imported random-graph
contiguity theorem and full heat-bath endpoint dependency chain were not
independently re-proved, because CL uses neither as a premise. Growing-degree,
variable-coupling mean-field conclusions do not become a critical cubic rate.

**SS author's comparison.** Unit 3.3.7's complete `time-response.md` and
`response-scales.md` were read. Their single-site heat-bath sign regimes,
cross-spectral obstructions, and selected response-time record scales do
not give the physical covariance sign or terminal-grid source-experiment
comparison needed here. `quantum-response.md` received a targeted partial
inspection of its gap/source-weight distinction and relation to the
susceptibility estimate; no complete independent audit is claimed and no
theorem from it is used.

## 5. Nonauthor review, exact checks, and final binding

Each new proof has a complete nonauthor review:

| Proof | Author | Nonauthor reviewer | Disclosed antecedent relation |
| --- | --- | --- | --- |
| RF retained physical flow | `fk_transport` | `source_hessian` | Reviewer authored the old pressure bound, not RF's positive-measure flow |
| CL geometry/pivotal response | `curvature` | `fk_transport` | Reviewer did not develop the new geometry or pivotal arguments |
| SS physical source experiments | `source_hessian` | `curvature` | Reviewer did not author the terminal-grid entropy/Fisher bridge |
| GD signed Gaussian transfer | `root` | `fk_transport` | Reviewer authored RF/FT antecedents, not GD's signed/path deductions; RF is reviewed separately |

All four reviews pass. CL's mathematical body was initially reviewed at
17,822 bytes, SHA256
`322967ca66c993add93c83ffdf6dfd330e6046b29926abfe2d0233a5ec02b842`.
The author then inserted exactly one missing backslash in CL3's `\mid`.
The reviewer reversed that one-byte insertion in memory and recovered the
original identity. The final 17,823-byte proof has SHA256
`b5a6eb0bf4ec7a0a7de7395bf0834b54f5129db01fcda5e60756bb923bf4c0cf`,
covered by the review addendum. No mathematical result or checker changed.

The saved new finite checks record
\[
 301+5,824+249+504=6,878
\]
exact assertions. They respectively target RF's positive transform and
derivative algebra, CL's conditional geometry and pivotal identities, SS's
changed-baseline entropy/innovation bookkeeping, and GD's signed
interpolation and zero-fourth/non-Gaussian obstruction. SS additionally has
three explicitly floating bridge readouts, excluded from that exact count.
Its exact entropy identities use rational coefficients of prime logarithms.
No finite check is presented as a critical asymptotic test.

The handoff process and nonauthor reviews inspected existing code and saved
results; they did not rerun the completed checkers without a specific
discrepancy. No old broad scan, S6 test or earlier publication check was
repeated. The ledger binds the current byte count, SHA256 and Git blob of
all three complete inputs, four proofs, four reviews, and four script/result
pairs. Publication parent selection, remote immutable readbacks, report
integration and receipt binding remain separate root tasks. This handoff
assignment changes only its two new files, not proofs, reviews, README files,
the total report, or another unit.

The remaining research choices now have explicit native quantities: a
positive-defect floor or a covariance-selection mechanism; growth of the
actual boundary pivotal trace or mass-weighted FK localization; and a signed
physical response estimate beyond positive observation-information loss.
The full model and quantifiers have not been relaxed to obtain the batch's
partial results.
