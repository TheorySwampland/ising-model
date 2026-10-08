# Check

## Batch 18

The new author calibrations are [MF](mean-field-native-mass-gap.py),
[ES](source_extinction_pairing_separation_exact.py) and
[TI](trajectory-information-source-gap.py). Their actual captured outputs are
[MF JSON](mean-field-native-mass-gap.json), [ES JSON](source_extinction_pairing_separation_exact.json)
and [TI JSON](trajectory-information-source-gap.json). They print JSON to stdout;
the following portable commands reproduce the final versions from this unit:

    uv run --offline --no-project python check/mean-field-native-mass-gap.py > check/mean-field-native-mass-gap.json
    uv run --offline --no-project python check/source_extinction_pairing_separation_exact.py > check/source_extinction_pairing_separation_exact.json
    uv run --offline --no-project python check/trajectory-information-source-gap.py > check/trajectory-information-source-gap.json

MF was actually run once by root as author. It uses six fixtures, 140 spin
atoms, 33,930 parity candidates and 31,375 five-category current candidates.
Independent spin, parity-path and complete-component constructions check
the original source normalizers, repeated-root mass and cubic defect identities.
The candidate counts are not counts of all admissible marked records.

ES was actually run twice by peer_survey_b as author, before and after its
pointwise sector-exclusion strengthening; both passed. Four fixtures retain
756 compressed candidates and 3,912 admissible four-mark atoms, including
coincidences. Exact remaining-graph feasibility checks the unchanged nominal
query rule. No peer P22 program was imported or rerun.

TI was actually run once by concurrency_audit as author. Four original product
models and twelve rational mixed posterior fixtures give 1,410 exact
equalities. Scalar generator identities are checked algebraically; infinite
time integrals follow from the written recovery proof, not numerical integration.

All three new programs use exact Fraction arithmetic. Four author executions
were performed; no mathematical checker was rerun by a nonauthor reviewer.
RC and the late SH/P23 same-SQ query-horizon connection have analytic proofs
and separate full nonauthor reviews, with no numerical program.
Hash, JSON and link checks are repository integrity work, not mathematical
calibrations. No finite fixture proves a critical exponent or the original
non-Gaussian conformal scaling limit. Precise roles, versions and commands
are in [batch18-source.json](../input/batch18-source.json).

## Earlier check

All Python checks run with `uv run` as required by the repository. They use the standard library and do not require a network dependency installation.

From this unit directory:

```bash
uv run python check/anisotropic_response.py
uv run python check/ward_bridge.py
uv run python check/auxiliary_response_wick.py
uv run python check/auxiliary_ward.py
uv run python check/bulk_improvement.py
uv run python check/lattice_os.py
uv run python check/eg_wick_obstruction.py
uv run python check/translation_restoration.py
uv run python check/lee_yang.py
uv run python check/single_current_occupancy.py
uv run python check/deletion_response.py
uv run python check/boundary_markov.py
uv run python check/normal_extension.py
uv run python check/fusion_response.py
uv run python check/nonlinear_contact.py
```

Each writes a deterministic JSON report beside its script. The first two enumerate a small cube or star with integer Boltzmann weights at `beta = log(2)/2`; this value is not an estimate of the three-dimensional critical inverse temperature. The auxiliary response check uses exact rational matrices and polynomial dependence on `tanh(1)` to keep noncommuting source directions and omitted-contact errors visible. The stencil check verifies the quadratic-kernel commutator and a nonzero nonlinear-potential defect.

The second-batch pair check verifies conditional block factorization for a range-two observable on an eight-site nearest-neighbor path and checks the exact support separation of a local derivative improvement on a thirteen-cubed periodic lattice. It does not change the interaction graph of the original model. The stress/non-Gaussian certificate is independently checked analytically, including its exact Gaussian benchmark at dimension three quarters, in `work/review-stress-gaussian-criterion.md`.

The third-batch reflection check enumerates all 512 configurations of a three-by-three planar free graph. It checks a positive signed connected projection using a distinct, nonsaturating auxiliary probe, while every individual connected entry is negative. Two repeated-site representations verify exact cancellation between a nonzero Wick form and its contact cumulant. The plane Wick constants and separated-source bounds have independent analytic reviews rather than additional numerical copies of their proofs.

The fourth-batch Eg check enumerates all 4096 configurations of an actual free three-by-two-by-two nearest-neighbor box, and checks three exact transfer eigenvectors at three rational values of `exp(2 beta)`. The associated proofs establish the signed-Wick obstruction at every positive coupling and an unbounded norm-to-Wick ratio on an infinite strip; no critical extrapolation is made from the finite check. The translation check uses exact Fraction arithmetic for derivative stencils of orders two through twenty, plus a Laurent-polynomial calculation of a nonzero real fourth-order translation residual. The Lee–Yang check enumerates four finite ferromagnets with positive probes and verifies even-moment defect bounds through order twelve; it also records the exact repeated-label audit `944 > 630` for a raw-remaining-moment formula that must not be used as printed.

The fifth-batch current check uses K = log 2 and exactly sums each edge multiplicity into zero, positive-even and odd states with weights 1, 1/4 and 3/4. Four graphs, including the three-dimensional unit cube, give twenty-five edge-response and finite-energy checks and eighty-two nonempty deleted-vertex-set checks. The source-cluster open-edge bound is included. All arithmetic is rational; there is no multiplicity cutoff. The infinite tree-branch formula is independently proved, and its first ten exact ratios are recorded. These finite checks do not estimate a critical source-occupation exponent.

The sixth-batch deletion check uses K = log 3, four even cycles, and independent spin enumeration on recursive double trees of depths zero through two. It verifies soft single-edge tilts, original energy derivatives, and both failures of universal baseline-response aggregation. Rational recursion bounds, a selection-score example, and source-adaptive path deletion are also recorded. The actual critical Z3 block-source upper bound is proved analytically, with the source weight and outer-volume order retained.

The sixth-batch boundary check enumerates all thirty-two configurations of a K(2,3) ferromagnetic cell at fixed rational values of exp(K). It compares the original Boltzmann sums, conditional means, full three-color boundary covariance, and two independent expressions for the strictly positive Gaussian Schur residual. These cells prove a failure of formal conditional-independence inheritance, not a counterexample to the specified critical Z3 model. The associated field CLT, plane-trace theorem, and normal analyticity estimates have independent analytic reviews; no numerical copies of those proofs are used as substitutes.

The seventh-batch geometry check uses exact fractions. All nine native reflection normals and every strict threshold cut give rank eleven at a nonsquare planar rectangle, with its missing vertical checkerboard covector explicitly checked. An escape velocity in the original cut span moves it into a rank-twelve coordinate chamber. All seventy four-point subsets of the eight cube vertices have ranks ten, eleven or twelve; all 124 nonzero displacements in the small two-point scan have rank six. These examples verify that the proof must handle rank-deficient configurations. The all-configuration escape lemma, Hilbert-valued analytic propagation, local uniform lattice convergence and actual boundary-query estimates are established by written proofs and independent reviews, not inferred from finite enumeration.

The eighth-batch fusion check enumerates all 1,048,576 configurations of a twenty-spin, thirty-one-edge induced free nearest-neighbor domain in Z3, isomorphic to P4 times P5. Two commuting geometric reflections each have ordinary finite-domain RP, but their product has a strictly negative reflected expectation for an even directional-bond source at every positive coupling. The exact numerator is -32 q^7 (q-1)^8 P(q), with all ten coefficients of P strictly positive. The script checks the full induced graph, strict source support, both reflections, the exact partition and numerator polynomials, and all twenty-four choices of the unimodular native bases used in the analytic proof. The author and root each ran the checker. No critical temperature approximation or finite-size inference is involved. Rotation, contact removal, the actual fused covariance estimates, and full microscopic thermal-density comparison have separate written independent reviews.

The tenth-batch contact check enumerates all 64 configurations of a six-spin, seven-edge ferromagnet at tanh(beta)=1/3 with exact rational weights. Two isolated two-spin blocks conditionally factor given two exterior spins. It checks the second through fourth response differences against the full conditional-cumulant partition formulas, including the coefficients 6, 3 and 4 at fourth order; it checks the separated product and conditional normal products pointwise in the exterior. The nonzero second difference is -64000/104907, equal to Cov(F,V). This finite algebra verifies the need to retain the random quadratic contact. The critical even-cylinder rate, slow-time Gaussian subtraction, strong topology, tensor source costs and accepted-history entropy have independent analytic proofs and reviews. No critical numerical fit or numerical estimate of the missing positive gap was made.

These checks verify signs, coefficients, and explicit counterexamples. Infinite-volume arguments, non-tightness, distribution-space transfer, and any conditional continuum implication are proved in the linked mathematical notes; no finite check is presented as their replacement.


## Batch 11

From this unit run uv run --offline python check/even-moment-finite-check.py, uv run --offline python check/accepted_interaction_check.py, or uv run --offline python check/accepted_graph_audit.py. Each standard-library script writes its deterministic JSON next to itself and does not require an external repository file.

The first compares centered moments, independent-replica differences, and one fixed Gaussian polynomial at orders 2, 4, 6 for a signed degree-two/four function on a four-cycle, checking every allocation lattice condition. The second uses 115941 exact parity/occupancy states on a six-vertex seven-edge graph and checks activity, original source normalization, accepted conditional identities and rational supersolution constants. Both were run by their authors with uv run; root read their complete scripts/reports and copied them byte-exactly, without claiming a duplicate execution.

The third is an explicitly author-side reverse audit, not the separate nonauthor proof review. It checks all 33867 simple labelled graphs with at most six vertices, 18248 labelled trees through seven vertices, independent actual-tree versus slot-polynomial coefficient counts, and 6231 long-cycle activity formulas. Its four explicit invalid simplifications are preserved in [accepted-graph-audit.md](../work/accepted-graph-audit.md). Root read the complete script and report without rerunning it. These exact finite tests do not prove the uniform graph theorem, a critical exponent or any original scaling limit.

## Batch 12

From this unit, run any requested finite calibration:

- uv run --offline python check/dominated_contact_check.py
- uv run --offline python check/nonlinear_prediction_check.py
- uv run --offline python check/accepted_domain_check.py

Each script uses only the standard library and writes its JSON beside itself. The nonlinear script's docstring preserves its original scratch invocation; the relative command above is the durable equivalent. Its bytes and original run output are unchanged.

The dominated-contact script was run once by root as its author: 84 formal Fourier coefficient identities, all 16 signed four-cycle coupling patterns and three moment orders (48 centered/replica/clock/Gaussian chains), and an exact frustrated-triangle failure of centered positive-Ising variance domination. A single ten-monomial Gaussian polynomial is used at every order.

The nonlinear-prediction script was run by nonlinear_frontier: 62,208 exact contraction inequalities over finite ferromagnetic graphs, including mixed fields, and two finite counterexamples. On the six-vertex induced NN tree the loss for the even Lipschitz target is exactly 256/24057 while the positive target's posterior mean is completely preserved by the optimal linear score. The identification of that score's sigma field is also proved analytically.

The accepted-domain script was run by accepted_geometry: all 59,049 nested pairs of five-vertex graphs, 944,784 even-moment comparisons and 59,049 full-marginal TV bounds with sharp factor 1/2; local insertion and pair-loss checks on four graphs; forest, cycle and diamond calibrations. Elapsed time in its JSON describes the author's run and is not a deterministic mathematical datum.

Root read both branch scripts and complete reports, then copied them byte-exactly into this directory. No duplicate root execution is claimed. Independent mathematical reviews are separate from all three author calibrations. No finite enumeration proves critical asymptotics, a positive original Binder gap or the original conformal limit.

## Batch 13

From this unit directory:

- uv run --offline python check/boundary_recovery_check.py
- uv run --offline python check/accepted_cost_check.py
- uv run --offline python check/posterior_information_check.py
- uv run --offline python check/boundary_recovery_review_check.py

All four scripts use only the standard library and write their JSON next to the script.
The posterior script preserves its original scratch filename in its docstring; the command above is the durable equivalent.

The boundary checker covers 36 exact integer separator geometries, 98 thin-tail and 96 thick-tail rational cases.
Root changed only its two output-location lines to use the script directory and durable output basename, ran this
portable copy once, and checked that every output byte equals the author's original JSON. The algorithm was unchanged.
This is a portability verification plus the same finite geometry check, separate from the nonauthor BR proof review.

The accepted-cost checker analytically integrates every current multiplicity into exact parity/support factors.
At tanh(beta)=1/5 it checks 64 finite graphs, 16384 marked channels, 3648 positive nonconnection/parity laws,
22656 conditional edge probabilities and 11136 exact lifted accepted-record equalities, including diagonal partners.
Its finite records aggregate internal parity/support rather than enumerate every integer count separately.
Ladder and rational flow/tail constants are also checked. The script and original output were copied byte-exactly.

The posterior checker includes 20 exact rational erasure-moment cases, 20 binary Gaussian-filter cases with two
Simpson meshes, five exact convolved erasure laws and a seven-size rare-erasure counterexample.
The Gaussian numbers are a numerical calibration, not certified quadrature errors; the two distinct asymptotic laws
are proved analytically in PI27-PI30. Its script and original output were copied byte-exactly.

Root read both complete latter scripts and reports without a duplicate execution. Author names, numerical limitations
and original elapsed time remain accurate. The ST branch uses an exact two-spin analytic calibration in its manuscript.

The separate boundary-review checker was written and run by the nonauthor BR reviewer, accepted_geometry.
It sums all 512 spin configurations on a nine-vertex domain at tanh(beta)=1/5 under three actual fixed boundaries
and three trace-free directions: nine exact conditional-variance, observable-score and lower-bound checks.
The domain consists of a complete star and two nonadjacent hidden singleton blocks; it calibrates the local Gibbs
mechanism, while the cube geometry is covered by the general proof and the author's separate count script.
It also checks all 52 partitions of five labelled points and 358 ordered partition pairs, including 50 nontrivial
equalities for the factor 1/2 in the cluster-coloring TV bound. Root read the full script and report and copied both
byte-exactly, without claiming a duplicate run. The JSON binds the executed script's SHA256.

None of these checks estimates a critical exponent, proves the original positive Binder gap or replaces the original
non-Gaussian conformal-limit problem.

## Batch 14

From this unit directory, all seven scripts use the standard library and write their JSON beside the script:

```sh
uv run --offline python check/posterior_tail_check.py
uv run --offline python check/odd_prediction_check.py
uv run --offline python check/native_recovery_check.py
uv run --offline python check/residual_recovery_check.py
uv run --offline python check/posterior_tail_review_check.py
uv run --offline python check/native_recovery_review_check.py
uv run --offline python check/residual_recovery_review_check.py
```

The first is root's exact PT author calibration: 11 Hermite levels, six cubic Schur cases and
72 two-spin covariance-only erasure/Gaussian linear comparisons. It was executed once.
OP checks the partition majorant through m=12 and four exact original star laws.
NR author checks the conditional Bernoulli-support identities on all four-vertex environments,
including forced graphs beyond those arising from a prescribed current parity.
RR author separates exact gradient/Walsh/four-cycle algebra from floating conditional-pressure
and explicit Gaussian-torus diagnostics; the torus covariance is not the critical Ising covariance.

The three review scripts were independently written by the respective nonauthors.
PT review computes eight Hermite quotient orders against an independent tanh ODE recursion.
NR review integrates all integer current multiplicities analytically, retaining the original finite
source/partner mixture: 552 W² internal-record equalities and 192 reserve capture identities, over
6116 physical states and 49700 posterior label states. RR review checks original four-cycles,
960 Walsh cases and the actual eight-spin free cube's 240 conditional moment generating functions.
The cube is at an explicit finite coupling, not the unknown critical coupling.

See [batch14-check-integration.json](../input/batch14-check-integration.json) for all exact hashes,
original reports, output-path-only differences and execution identities. OP author, RR author and
NR reviewer archive copies each changed only one output-path statement and were executed by
the integrator; all finite results matched their originals, with OP's script checksum changed as expected.
Their .original.json files preserve original output bytes. The other three delegated pairs were
copied byte-for-byte and were not redundantly rerun. Root did not claim these integration executions.

All Fraction checks are finite algebra or explicitly enumerated finite laws. Floating logarithms or
torus values are diagnostic and retain their stated tolerance. None of these checks proves a
critical exponent, a positive original Binder amplitude, an original residual exponential moment,
or the non-Gaussian conformal full limit.

## Batch 15

The [integration record](../input/batch15-check-integration.json) binds twenty exact archived files:
seven finite validation programs (exact or exact plus explicitly floating stages) and three exploratory
floating programs, each with its actual captured JSON. Author executions total eight; nonauthor executions
total three. One of the latter is an unchanged TE script replay, while NW and MT each have a separately
written nonauthor implementation. Root performed no integration replay.

| Group | Program | Actual result and scope |
| --- | --- | --- |
| TE exact | [batch15_three_pin_check.py](batch15_three_pin_check.py) | [JSON](batch15-three-pin-check.json): 9 graphs, 18 sources, 336 triples, 1008 orientations, 1746 repeated-fourth identities; one author run and one byte-identical reviewer replay |
| TE exploration | [batch15_three_pin_probe.py](batch15_three_pin_probe.py) | [JSON](batch15-three-pin-probe.json): 700 graphs / 24500 triples; no universal contrast-sign theorem |
| AG gates | [batch15_accepted_depth_check.py](batch15_accepted_depth_check.py) | [JSON](batch15-accepted-depth-check.json): exact conditional thinning, Jensen, Harris, capture and optimized-tree comparisons |
| AG paths | [batch15_accepted_depth_path_check.py](batch15_accepted_depth_path_check.py) | [JSON](batch15-accepted-depth-path-check.json): 6132 support states, 27 models and harmonic selection calibration |
| NW author | [batch15_native_witness_check.py](batch15_native_witness_check.py) | [JSON](batch15-native-witness-check.json): rational spin sums / component recursion; finite sign checks remain diagnostic |
| NW exploration 1 | [batch15_native_curvature_search.py](batch15_native_curvature_search.py) | [JSON](batch15-native-curvature-screen.json): actual floating no-candidate screen |
| NW exploration 2 | [batch15_native_curvature_fast.py](batch15_native_curvature_fast.py) | [JSON](batch15-native-curvature-fast-result.json): imports the preceding script's functions; no generic sign proof |
| NW nonauthor | [batch15_native_witness_review_check.py](batch15_native_witness_review_check.py) | [JSON](batch15-native-witness-review-check.json): independent exact five-category two-current support enumeration; 931 states / 169 admissible |
| MT author | [batch15_metric_pressure_check.py](batch15_metric_pressure_check.py) | [JSON](batch15-metric-pressure-check.json): original free cube, rational conditional algebra and floating real tilts |
| MT nonauthor | [batch15_metric_pressure_review_check.py](batch15_metric_pressure_review_check.py) | [JSON](batch15-metric-pressure-review-check.json): new original 3×2×2 cuboid implementation; 4225 rational checks and 2048 floating cross-boundary kernels |

All actual Python executions used `uv run --offline python <script>`. The source records preserve the
original commands and working directories. These archival copies are byte-identical: some write beside
the script, some in the current directory, and the MT review script retains its historical absolute
scratch output path. For a future replay, use a temporary copy and explicitly choose a temporary output
destination; do not overwrite the frozen captured JSON. No output relocation or new execution is claimed
for this integration. The floating NW screens and MT nonauthor implementation require NumPy; the
original runtime already supplied it. No dependency version or interval certification is inferred.

TE's eighteen weighted identities include nine degenerate single-site-source cases. None of these finite
results is a positive critical amplitude. The NL polarization connection is checked by a direct analytic
one-edge calculation in its proof and nonauthor review, with no new program execution.

## Batch 16

[The integration record](../input/batch16-check-integration.json) binds six original programs and six captured JSON outputs, with **five author executions and one nonauthor execution**. All actual Python executions used `uv run --offline python`. No integration replay or new independent execution is inferred from reading or hashing a file.

| Group | Program | Captured result and scope |
| --- | --- | --- |
| DE author | [batch16_deletion_energy_check.py](batch16_deletion_energy_check.py) | [JSON](batch16_deletion_energy_check.json): rational original two-current support compression, repeated-root identities and independent spin-polynomial filtering coefficients; 9 graphs, 7181 support states, 1335 pointwise three-visit checks |
| DE nonauthor | [batch16_deletion_energy_review_check.py](batch16_deletion_energy_review_check.py) | [JSON](batch16_deletion_energy_review_check.json): separately written root-component partition recurrence and raw-moment filtering generator; 62 induced domains, 222 mass identities, 450 symmetric three-visit checks; no imported author implementation |
| PE author | [batch16_posterior_cubic_check.py](batch16_posterior_cubic_check.py) | [JSON](batch16_posterior_cubic_check.json): 8 finite graphs / 342 spin configurations, exact coefficient and relative-source checks; GH 28/40 comparison on three small models, largest observed difference about 6.89e-18 |
| GN author exact | [batch16_native_gain_exact.py](batch16_native_gain_exact.py) | [JSON](batch16_native_gain_exact_result.json): exact native parity and conditional posterior jets, 10 graphs, 294 tested hard sets, 239 native parity records; not all hard sets of the six-vertex ladder |
| GN author quadrature | [batch16_native_gain_quadrature.py](batch16_native_gain_quadrature.py) | [JSON](batch16_native_gain_quadrature_result.json): 88 finite records, imports the GN exact helper; GH 15/25 largest observed discrepancy 0.007069094936312137, not interval-certified |
| MX author | [batch16_metric_predictor_check.py](batch16_metric_predictor_check.py) | [JSON](batch16_metric_predictor_check.json): original 4×2×2 free cuboid (65536 spin configurations), true odd conditional kernels, exact Walsh checks and explicitly floating tilt/Fisher checks |

DE's reviewer checked the Xi cubic coefficient analytically; its independent program does not claim a second numerical verification of that coefficient. PE, GN and MX nonauthor reviews added zero program executions. Root read relevant programs/results to their documented scopes without rerunning them. GN's quadrature helper dependency means its two programs are not two independent derivations.

The files preserve the original output locations and actual captured bytes. For a future replay, use a temporary copy with an explicit temporary output destination so the frozen outputs remain available. Exact checks establish finite algebra under their displayed couplings and weights; floating Gauss–Hermite comparisons are diagnostic. They do not certify the infinite critical coupling, a positive J3 or Binder amplitude, scale-uniform Taylor remainders, or the requested conformal scaling law.

## Batch 17

Four saved standard-library Fraction programs check finite algebra and explicit constants. Run from this unit directory:

~~~bash
uv run --offline python check/fixed_dose_native_collapse_exact.py --output check/fixed_dose_native_collapse_exact_result.json
uv run --offline python check/spectral-component-mass-law.py > check/spectral-component-mass-law.json
uv run --offline python check/baseline-cooling-nonmonotonicity.py > check/baseline-cooling-nonmonotonicity.json
uv run --offline python check/hard-record-gain-nonmonotonicity.py
~~~

The hard-gain program writes its full sibling JSON itself and prints only a short stdout summary. Do not redirect that summary over the full JSON.

| Check | Actual scope | Actual execution record |
| --- | --- | --- |
| [FNC](fixed_dose_native_collapse_exact.py) / [result](fixed_dose_native_collapse_exact_result.json) | 48 field/pin-set cases, 243 pin patterns, 768 entrywise pin covariances, 144 Lipschitz cases on a four-cycle | Author earlier stdin execution had no saved script; one saved reproducible rerun was then actually performed. Both passed. No reviewer rerun. |
| [SL](spectral-component-mass-law.py) / [result](spectral-component-mass-law.json) | Five finite graphs, 44 original Gibbs atoms, 781 pair-current edge-class states, three exact moment identities per graph and 15 rational Laplace intervals | One author execution; full nonauthor script reading, no duplicate execution. |
| [BC](baseline-cooling-nonmonotonicity.py) / [result](baseline-cooling-nonmonotonicity.json) | Induced cubic geometry, all 4^8 residue candidates, full stopping algorithm, original 256-spin-state and deleted-graph derivatives | One author execution and one complete nonauthor replay; stdout JSON matched. |
| [NM](hard-record-gain-nonmonotonicity.py) / [result](hard-record-gain-nonmonotonicity.json) | Eight original Gibbs atoms, rational generator slope, derivative envelope, explicit finite times and integer tail certificate | One direct-Python author run; one separate nonauthor stdin calculation; one root uv replay. The replay-written complete JSON matched the author capture byte-for-byte. |

The NM integration initially compared its summary stdout to the complete JSON and therefore reported a mismatch; comparison of the correct full output file passed, and the summary fields agree. No mathematical check failed and no second uv replay was needed.

NPG is checked by complete nonauthor analytic review of the two-filtration/conditional-FKG/MMSE/Doob proof; no redundant finite simulation was added. No calibration here tests critical SQ, a positive Binder floor, an infinite-volume limit or conformal covariance. All author and reviewer roles remain distinct in [the source record](../input/batch17-source.json).
