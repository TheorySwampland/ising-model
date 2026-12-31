# Existing-unit audit for the 3.3.3 conformal mechanism task

Read-only baseline: `TheorySwampland/ising-model` commit `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`, tree `4e0dc824e1da55224921cec50116590e36c91b5d`. Root `AGENTS.md` was read first. Other units were not edited. Proofs were read at the pinned baseline; the blob ledger below records their provenance. This is a scoped proof audit, not certification of the entire repository.

## Original target

The exact model is the infinite-volume limit of critical zero-field nearest-neighbor Ising free-box states on Z³. The target combines a fixed exponent Δσ∈(1/2,1), a single constant c>0, full real-mesh convergence in S′ without subsequences, every mixed Schwartz moment, the scalar OS axioms and clustering, non-Gaussianity, normalized separated covariance |x−y|^(−2Δσ), and every admissible finite Möbius transformation. A theorem conditional on full scaling/continuum hypotheses does not complete this conjunction.

The old units establish useful conditional consequences and some unconditional tangent constructions. No read proof establishes the full target or strict negation. The existing pro status keeps O1–O5 open and focuses its active work on native growing-source variance capture/non-Gaussianity.

## Conclusions already proved or reduced, with precise scope

### Symmetry kinematics and continuation

* `work/symmetry-reduction.md`: under full prescribed pure-power field/moment convergence, exact dilation covariance follows from the mesh identity; uniqueness of a nonzero exponent and normalized coefficient follows by comparing tight evaluations. Isolated subsequential limits do not give this conclusion.
* `work/conformal-bridge.md`, “Finite Möbius lemma”, equation (W): smooth separated functions, similarity covariance, orthogonal covariance including reflections and the scalar SCT Ward identity imply the exact finite Möbius-domain target. The proof uses a path of SCT parameters avoiding a finite pole set and a factorization of inversion whose intermediate points remain finite. This finite-transformation step is closed under its hypotheses.
* The same bridge note audits Delamotte–Tissier–Wschebor. Their local-composite matching and RG eigenoperator framework are additional hypotheses, not consequences of magnetization convergence in S′. The retrieved old note points to 1501.01776v4, 1802.07157v1 and the version distinction in 1802.02319. This audit has read the existing source audit, not independently reread all those papers.

### Rotations are substantially farther advanced than SCT

* `work/rotation-response-route.md`, equations (3)–(11): from full isotropic covariance convergence, nearest-neighbor spectral convexity upgrades covariance first differences to local mesh L¹ convergence, and an exact current decomposition isolates the fourth angular response. Its original final cancellation is superseded conditionally by the later rotation theorem.
* `work/higher-rotation-bootstrap.md`, equations (5)–(20): conditional on the bounded point-operator construction, round polynomial spectrum, a global covariance envelope C≤A|x|^(−p), 1<p<2, and radial C, endpoint cluster norms are invariant under imaginary rotation using only the previously proved lower-order moment. Two bounded middle insertions give order-independent angular growth e^(p|Im θ|), below the first cubic frequency 4. Induction yields every moment and then law rotation invariance. The full proof was read; no error was found in its heat-slack factorization, conjugation, induction or cubic-frequency argument. Its imported bounded point insertion and round-spectrum theorems were not independently re-proved by this audit.
* `work/rotation-propagation-obstruction.md` is a deliberately weaker comparison random field. It lacks stationarity, reflection positivity and covariance decay, so it does not obstruct the later OS-based bootstrap. It only shows low-order symmetry plus ordinary moment inequalities alone do not propagate symmetry.

### SCT analytic transport has two explicit obstructions

* `work/higher-rotation-bootstrap.md`, “Conformal-flow limitation”, equations (23)–(27): for two distinct positive-time points an explicit imaginary SCT parameter makes their bilinear squared separation negative real; their gap then belongs to no strict ordered round tube for any real time axis. This blocks a global copy of the imaginary-rotation proof.
* `work/conformal-cut-defect.md`, equation (6): after translating an imaginary-SCT endpoint relative to the image of a shifted cut, the primary-weighted one-endpoint norm acquires an endpoint-dependent residual factor. Equations (11)–(15) give an interior two-endpoint reflected tuple with positive Euclidean cross-ratio discriminant, impossible for any real Euclidean four-point tuple under a common complex Möbius map. Thus the norm-identification repair also fails inside the available tube, not merely at its boundary.

These results do not refute conformal invariance. They specify why a new analytic domain/norm argument is needed before invoking Liouville or global complex continuation.

### Direct lattice Ward score already exists

* `work/lattice-ward-route.md`, equations (1)–(10): an exact signed spin-flip operator implements the correct linear lattice action and yields a finite-star score W_A. Generator/product errors are O(a^(2−Δ)+a^(3−2Δ)); vanishing of inserted E[W_A∏Φ_a(f)] is equivalent to the desired limiting Ward cancellation once the limit exists.
* Equations (11)–(12): each score summand is conditionally centered on every spin except its central spin. Its correlations with separated spin insertions are identically zero, so a separated-point decay estimate is empty information. The required residual consists of collective contact contributions after smearing.
* Equations (13)–(UV2): a raw heat-bath H^(−1) norm criterion fails; the norm is Θ(a^(−5)). The coefficient and conditional-block argument were read, including the unique maximal monomial and volume-independent finite-energy comparison.
* Equations (17)–(20): an exact Gaussian lift preserves the candidate smeared limit, the bare quadratic rotation commutator vanishes in the bulk, and a nonlinear discrete chain-rule defect remains. Its microscopic increments have a nonvanishing conditional Gaussian variance. Smearing away the added Gaussian field does not remove this composite defect.
* `work/projected-ward-score.md` was read through the setup and ultraviolet estimate. It projects onto finitely many noisy smears and gets an O(1) norm after smoothing; the note itself states the eventual norm-zero property is equivalent to the original Ward condition. No independent SCT cancellation can be claimed from this projection alone. The remaining strong convergence proof was fetched but not audited line by line here.

### Current/bond response is already a concrete native lattice criterion

* `work/current-source-transport.md`, equations (2)–(9): source displacement is size-biased edge occupation followed by deletion of one current quantum. The fourth-current change is centered occupation minus a pivotal loss; incident pivotal events at a fixed source are disjoint. The anchor convention is important because the moved source must not remain one of the fixed connection anchors.
* Equations (12)–(20): multiplication by the paired covariance cancels the transport denominator exactly. At all even orders the source-carrying current is compared with a covariance-weighted mixture of pair currents; this is not a claim of a coupling of the two laws.
* Equations (21a)–(21f): a bounded matrix spectral measure on a fixed cut upgrades separated lattice values to generic-coordinate first differences. It does not give a rate for the limiting derivative or pointwise convergence at coordinate ties.
* Equations (27)–(30): the retained full-limit hypotheses reduce SCT to a weighted, signed occupation balance divided by a. Mere convergence of the unscaled response to zero has no adequate rate. Translation/rotation/scale identities only cancel constant or linear weights; the SCT weights are quadratic.
* `work/source-bond-defect.md`, equations (11)–(17): the active-current response is replaced by genuine coupling derivatives of log(g_A/W_A), retaining all spectator pair currents and m−1 vacuum copies. The spectator correction is O(a^(2Δ)), so it vanishes after division by a for Δ>1/2. This source-supported dipole still has no cancellation estimate.
* Equations (19)–(27) of that note: remote bonds have O(a^(2Δ)) normalized response. Bounded total coupling changes are invisible at o(a), but the absolute estimate does not sum over an order-one sheet or volume of perturbations. Rebuilding a bounded-budget remote universality statement would duplicate prior work.

### Continuum contact and geometric reductions are closed conditionally

* `work/angular-conformal-ward.md`, equations (15)–(22): the common smooth geometric vector field is tangent to every collision diagonal. A collision cutoff plus the Ising pairing bound proves that a Ward identity valid at separated points extends to the full moment distribution. It excludes a purely contact-supported Ward defect without assuming absolute integrability of its classical derivative.
* Equations (23)–(36): for nondegenerate tetrahedra, four-point SCT covariance is equivalent to four vertex equations L_i p=0, where p=−u₄/(2C₁₂C₃₄), L_i=Σ_(j≠i) s_ij∂_(s_ij). Scale invariance supplies their sum, leaving three independent equations. These are equivalent locally to dependence on two cross ratios instead of five similarity-shape variables.
* Equations (37)–(43): every real SCT orbit has a uniform Wick upper bound and a direction-independent infinity endpoint equal to the Kelvin-transformed correlation. Real boundedness and local complex analyticity do not show that the orbit is constant.

### Positive response bounds do not retain an exact non-Gaussian conclusion

* `work/conformal-response-bound.md`, equations (8)–(24): a positive fractional-Poisson lift averages the actual current probability, obeys a Doob-transformed elliptic equation and quantitative hyperbolic logit/derivative estimates. The lift has a separately proved failure of reflection positivity, which the note does not repair.
* Equations (25)–(40): independent-height boundary recovery, positive-mass analytic interpolation and the all-order Wick-defect bound give |K S_n|/G_n≤Cδlog¹³(e/δ), and pointwise estimates involving p(1−p). Their zero-response conclusion at δ=0 is the Gaussian case. At nonzero δ there is only a bound, no sign or cancellation.

### Local vector/contact classification and what is new

* `work/local-vector-contact.md`, equations (1)–(22b): for a fixed-support, fixed-coefficient local even observable, nonzero translation-orbit coefficient gives a dimension-two smear with characteristic function bounded by exp(−ct²/a), hence no tight subsequence. If every orbit coefficient is zero, the observable is a finite translation divergence. Under G≤C(1+r)^(−2Δ), Δ>1/2, its dimension-two centered smear vanishes with the displayed bubble power/log rates.
* The proof was read in full and the covariance/current, maximal-degree, conditional-block and characteristic-function mechanisms were checked. It explicitly does not cover mesh-dependent coefficients/supports or contact-renormalized composites.
* It does not exploit cubic polar/inversion-odd symmetry to classify the surviving translation quotient. Inversion-odd bilinears are automatically divergences because −{r,s}={r,s}−(r+s); this is a valid new short algebraic corollary, not a new proof of the inherited orbit criterion.
* The stronger new result developed from this audit is saved in the new unit at `work/running-bilinear-vector-bound.md`: arbitrary mesh-dependent bilinear differences obey Var≤C_f a L_a²B_(R/a), with no support-diameter restriction. Native MMS makes its bounded-budget criterion equivalent to χ_N=o(N²), or Nq(N)→0. Under a strict power envelope it allows explicit growing coefficient budgets. This proof subsequently passed the independent review recorded in `../work/review-running-bilinear.md`; its critical-bubble and Schwartz-scope clarifications were incorporated.
* The old `cube-zero-response.md` concerns covariance-inverse/first-Lee–Yang-zero positivity on a homogeneous free cube. The pro `cube-loop-closure.md` concerns current intersection/fourth-defect response on a two-parameter free cube. Neither is a local-vector quotient classification.

## Recommended next mathematical mechanism

The algebraic quotient plus the running-bilinear estimate removes a well-defined class of possible raw or mildly running vector representatives. It leaves the remaining task: classify quartic/higher inversion-odd translation classes and connect a renormalized microscopic conformal score to them with a controlled coefficient budget. A purely formal even-vector dimension bound would still need a construction of that operator space and a proof that every defect is represented in it.

An alternative remains the native source-bond dipole, but its existing exact reduction is already mature. New work there should prove an extended-flux cancellation or a first-order fusion identity for multiple adjacent defects, not repeat one-edge reweighting. The incident-defect note explicitly states that two opposing finite defects introduce a new local product not covered by its single-defect argument.

## Remotely fetched file hashes

All paths below except the last are relative to `research/critical-3d-ising-conformal-limit/`; they were fetched with the exact commit ref, not the moving default branch.

| File | Git blob SHA |
|---|---|
| `work/conformal-bridge.md` | `4b648fe55bf9a8123b987539fdda14b3e96cbd8c` |
| `work/conformal-cut-defect.md` | `81d67f0b5391d8ce789e53370c948aa97f093556` |
| `work/conformal-response-bound.md` | `47ffdd4647788decc35e378aa0e9e58e44ad9bbd` |
| `work/lattice-ward-route.md` | `96fb62f0b6cb06fd58c4a5f8d17dd5f6f8111fe8` |
| `work/rotation-response-route.md` | `6e623e85e7c2a7407fd3f608cc7530859d493c95` |
| `work/rotation-propagation-obstruction.md` | `ffaca9fdc7a036a88ec2ec2b16a11f98374b0323` |
| `work/symmetry-reduction.md` | `4028441811bae4028a4cc42a23e0b4bcdec9898d` |
| `work/angular-conformal-ward.md` | `09e57a231a92739373bbf4c4c211c220cb15d566` |
| `work/projected-ward-score.md` | `a130efbbbf8df9bf73a753fe056dc95d4f8ac7ff` |
| `work/higher-rotation-bootstrap.md` | `e77bbfa4c19cc3c1cfd6bf2b0f158bc774aa9e4f` |
| `work/hyperbolic-lift-obstruction.md` | `23c13f67c1e2743290b6e4029737808edf121c2a` |
| `work/current-source-transport.md` | `2beace67bf155cf0aff62f71cf0e680e7b92a04c` |
| `work/kelvin-reversal-route.md` | `1fba3a93caa8f2857b53d98e87271575757f84d2` |
| `work/source-bond-defect.md` | `190b46a2dc962c57ef9db43c0267425377302817` |
| `work/local-vector-contact.md` | `86d515d27602134c3614371e95a3ff5170e142c2` |
| `work/composite-response.md` | `5084b756b47be71c78faab03d92de8d3e50ca2ac` |
| `work/kelvin-law-dichotomy.md` | `ed497dcd71f0b5cbcd4c25a3c97e2c663961c4f5` |
| `work/kelvin-entropy-amplification.md` | `5dc3ef45426fc42a344ef5369eac5a245d8e84d1` |
| `work/cube-zero-response.md` | `a88bdb12face4af6e8d6cde75995acddcca2ca8e` |
| `../critical-3d-ising-conformal-limit-2/msg/conformal-audit.md` | `2e9c714c0b409d515ebe47c1d0eb99de79c07b0c` |

The Kelvin notes and hyperbolic-lift note were retrieved for route inventory but not fully read here; their hashes are provenance only, not mathematical certification. The inherited unit-2 conformal audit was read in full. It correctly distinguishes its axial/spectral normalization equivalence from any proof of higher conformal covariance.

The pro cube certificate has path `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cube-loop-closure.md`, blob `d0d293adfffc6c4897d683511ca132fd7f208b03`. Its finite-graph scope was checked; its integer certificate was not rerun for this conformal task.
