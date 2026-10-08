# Batch 004 independent synthesis, scope and source review

Unit: **Ising 3.3.7**. Reviewer: **spectral_bridge**. Author of the synthesis and source ledger: **root**.

**Verdict: PASS**, after the source-completeness, numerical-provenance wording and summed-index corrections recorded below. No mathematical scope or source-attribution issue remains in the frozen report, ledger and README.

This is an independent audit of the synthesis and its dependencies. It is not a second mathematical review of the four manuscripts and does not replace their separately signed reviews. The reviewer read the complete final report, source ledger and README; checked the report against the four manuscripts' conclusions and dependencies; inspected the existing review records; and independently compared all six `own_dependency` and all four `new_result` SHA-256 values with the actual files. All ten match. No checker, floating-point search or unchanged proof was rerun for this audit.

## 1. Frozen objects

The starting remote snapshot recorded for this batch is `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. The following hashes identify the final objects reviewed here, after all requested corrections.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| [`output/batch-004.md`](../output/batch-004.md) | 26348 | `c05d9e3100ecab9d66e1a43550aae47bff3ef5ffbe67db7c962b97c59fc615bb` |
| [`input/source-004.json`](../input/source-004.json) | 18118 | `b8ba2dbee480ec96eaafc45e85d541dcee4282da060be61882ad30b6052be956` |
| [`README.md`](../README.md) | 15921 | `6d79e649703e91723b7fe9ab37ffa545774c55fc9c00a2f4ddf093e3712debaa` |

The four proof objects are unchanged by this synthesis review.

| Manuscript | Final SHA-256 | Independent mathematical review |
| --- | --- | --- |
| [`work/scale-density.md`](../work/scale-density.md) | `09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1` | [cluster_flow: PASS](scale-density-review.md) |
| [`work/cluster-flow.md`](../work/cluster-flow.md) | `770364f508f81cadcc279067adcc7be0f45586884cf8a224fea912089c0c363b` | [spectral_bridge: PASS](cluster-flow-review.md) |
| [`work/mixed-response.md`](../work/mixed-response.md) | `590c71df8b985acc80e5f1bc19c362cb4da370976462505150851e186cbe9fc0` | [root: PASS](mixed-response-review.md) |
| [`work/spectral-bridge.md`](../work/spectral-bridge.md) | `0d51e0840a2b375721a81fcff0f59af7ea9b07c09f22fa4bd37e721f6ba02b5b` | [root: PASS](spectral-bridge-review.md) |

The corresponding review-file hashes at this freeze are:

| Review | SHA-256 |
| --- | --- |
| `msg/scale-density-review.md` | `0f1cbc2d1c8cb2cb91d6ddf0777d8986a8e385ea60832d0e6f14b78f98166f43` |
| `msg/cluster-flow-review.md` | `81aab7feba11f0087e4ee9019a0b8f411249bba9e442b56b3b4ef63d10d7ed3f` |
| `msg/mixed-response-review.md` | `ed1e6626459a5f22de3e4f141a60409b0b78a63614f45d7776968f6dc6208bd5` |
| `msg/spectral-bridge-review.md` | `d60e02e2e6fff3948b09c4ab4c7581ea26d2872ba79394155cc1c6083512c831` |

The cluster review already reconciles its mathematical freeze `92f41f134ad944beadc26ee00dd306d8a802365d8dab28342879bd23e771a708` with the final status-only update. The mixed-response review likewise records the reversible status, interval-display and archive clarifications. Those reconciliations are preserved; they are not new mathematical changes in the synthesis.

## 2. Scope retained in the report and README

### 2.1 Original problem and normalization

The report continues to work toward the complete `input/problem.md` target in the original zero-field critical nearest-neighbor model on the full cubic lattice. Its variance-normalized positive Gaussian source is a research interface. It does not establish the requested fixed constants in a power normalization of the field.

Neither the report nor the README asserts a positive limiting fourth deficit, a fixed scaling dimension, convergence along the full real mesh, a non-Gaussian limiting random distribution, the full Osterwalder-Schrader properties, smooth off-diagonal correlations or special conformal covariance. The next pulse-gap target in the report is explicitly unproved. Its hypothetical resolution would still leave the other parts of the complete problem to be proved.

### 2.2 Scale ranges and the direction of the dependency

| Result used in the synthesis | Valid scope | Inference correctly left open |
| --- | --- | --- |
| Gaussian susceptibility doubling and comparison with the true source variance | All real scales in the stated ranges | No regular variation or exact critical exponent follows. |
| Ordinary-FK short-pair variance bound `Var(U_N,r) <= C (r/N)^3` | All real `N,r >= 1` | Small variance does not imply a small mean at all scales. |
| Centered long-pair replacement | All scales with `r=o(N)` | The uncentered small-cluster terms still require a mean estimate. |
| Small-cluster fourth-mass and variance-compensation localization | On the set `E_eta`, using its susceptibility-ratio bound | No all-scale disappearance of the small-cluster mean is asserted. |
| Uniformly small early heat-bath response and close marked pairs | On `E_eta`, with the stated time and distance choices | Positive lower logarithmic density is not bounded gaps, density one or full-mesh control. |
| The deterministic increment example | An obstruction to deduction from the available scalar increment bounds | It is not a counterexample realized by the original Ising susceptibility. |

For `0 < eta < 1`, the lower logarithmic density bound `(1-eta)/(3-eta)` is a statement about the selected set of scales. The auxiliary `eta` is not an Ising critical exponent. The old record-sequence result and its improvement to this positive-density set remain separately identified.

The cross-manuscript dependency is legitimate: the ordinary-FK localization estimate first proves its all-scale variance statement without scale-density input, then uses the susceptibility ratio for its optional small-cluster application. The pulse estimate is uniform wherever its early-response probability tends to zero, so applying the new scale-density bound supplies an improved range without adding a new pulse theorem. These uses do not require either FK cluster geometry to be a heat-bath configuration or a fourth-deficit lower bound as a premise.

### 2.3 Three configuration laws

| Object | Actual law and role | Boundary retained |
| --- | --- | --- |
| Ordinary FK clusters | One-replica Edwards-Sokal law; cluster weights give the exact fourth-mass minus variance-compensation formula. | The peer two-replica agreement graph is a different law. Its budgets are not imported. |
| Heat-bath endpoint `tilde Y` | The positive source/response law with time and marked sites; it enters the late endpoint bias. | Sharing a marked-pair marginal does not identify this configuration with an ordinary-FK configuration. |
| Heat-bath chord `Y*` | The endpoint law augmented by a uniform single-flip chord; it supplies the exact derivative identity and exponential pulse tilt. | The chord is not silently replaced by the endpoint. The cubic endpoint formula retains its diagonal correction. |

The magnetic field in the pulse experiment is the dimensionless initial tilt `h a_x`; after time zero the dynamics use the original zero-field generator. The report does not claim a persistent-field response identity or invoke dynamic GHS.

The exact pulse inequalities are uniform for `0 < h <= 1`. In particular, their fixed-field `h=1` use has no residual Taylor remainder that stays nonzero as the scale grows. The equivalence between a positive pulse deficit and a positive fourth deficit is used only when the early-response error tends to zero. No sign or positive amplitude is produced by the equivalence itself.

### 2.4 Raw force, spectral weight and projection

The strict microscopic force coefficient and the relative eigenfunction obstruction hold in the original full critical cubic model. They exclude the specified strong `L2` approximation of the unfiltered growing source by an eigenfunction of its actual heat-bath generator, even after optimizing a scalar clock. The statement does not exclude a static Gaussian limit, a process limit, corrected or smoothed observables, or closure after conditional projection on the scalar source.

The report keeps the energy-weighted spectral law distinct from the unweighted source spectral law. A fixed microscopic interval has positive mass under the former, while its mass under the latter is of order the source Dirichlet energy. Thus the force norm divergence is not presented as an order-one microscopic component of the limiting field or as a proof of a non-Gaussian fourth moment.

The carré du champ is the actual heat-bath quantity `sum a_x^2 (1-sigma_x m_x)`. Its self-averaging supports the weak scalar Stein interface. It does not prove that the raw force closes in `L2`, nor does it prove that its conditional projection closes. The scalar/Hermite correlation still has an unproved sign and amplitude. These distinctions agree with the separately reviewed spectral manuscript.

### 2.5 Finite-model obstructions

The binary-tree example refutes the constant-one assertion `D >= E S4` for the stated leaf source. It does not refute every positive comparison constant, and it is not a counterexample in the full critical cubic model. The single-bridge identity applies to joining previously disconnected zero-field systems; it is not arbitrary normalized-deficit monotonicity under every bond change.

The three-site continuous-time path violates the FKG lattice condition for its stationary two-time law in the usual coordinate order. By finite log-supermodular marginal closure, this obstructs the specified finite ferromagnetic representation retaining those coordinates. It does not prove that every notion of positive association fails, and it does not exhibit a positive actual response covariance. The report correctly distinguishes this finite-model obstruction from the original critical-lattice target.

## 3. Error rates are not combined beyond their proofs

The synthesis retains the following separation.

| Interface | Available error | Scope |
| --- | --- | --- |
| Joint late-time/marked-pair heat-bath localization | `O(N^-4) + O_eta((log N)^(-eta/4))` for the displayed choices | Along `N` in `E_eta`; follows from the quantitative discarded-mass estimates. |
| Fixed-field pulse reduction at `t=N^2/log N` | An additive `O_eta((log N)^(-eta/4))` early-response error | Along `E_eta`; no independent fixed-`h` Taylor error is added. |
| Small-cluster localization with `r=N/log N` | The explicit susceptibility-ratio and short-pair-variance errors, in particular `O_eta((log N)^(-eta))` for the stated control quantity | Along `E_eta`; the short-pair variance itself is an all-scale statement. |
| Spectral weak Stein and cubic interface | Error controlled by `gamma_N=||Gamma_N/d_N-1||_2` and the vanishing discrete correction | `gamma_N -> 0` is proved without a rate. No logarithmic rate is inferred for this contribution. |

The tail-triviality argument establishing the last row gives qualitative decay of local covariances. It supplies no modulus that could be substituted into the quantitative first two rows. Consequently a combined force/pulse/endpoint identity still carries the spectral `o(1)` term unless a new estimate controls it. The final report states this limitation explicitly.

## 4. Source and attribution audit

The ledger distinguishes adopted input, candidate comparison, read-only peer awareness, and metadata-only encounters. Its recorded read scopes agree with the author handoffs and the independent mathematical reviews inspected for this audit.

- **Inherited unit input.** The six exact file hashes match. The previously reviewed local filter is credited to legacy unit 2 through the batch003 intake and `work/response-scales.md`. Batch004 neither presents it as a new construction nor repeats its unchanged proof. The fixed-source critical-state passages are traced to the already reviewed own-unit inputs.
- **Pliss counting.** The root records reading the stated lemma and proof in the author-hosted Alves-Bonatti-Viana PDF, after deriving the specialized argument. Original Pliss provenance remains bibliographic. No SRB or hyperbolicity theorem enters the Ising result. This reviewer checked the source identity and statement location during the synthesis audit, without claiming a fresh independent review of the whole primary proof.
- **Lebowitz input.** The historical Lebowitz paper is explicitly metadata-only in this batch, with the failed legacy-PDF retrieval recorded. The actual sign input comes from the accessible dimension-independent finite switching argument in Aizenman-Duminil-Copin, independently reconstructed in the cluster review. The displayed infinite-volume notation is not treated as an unproved finite formula. No four-dimensional triviality theorem is applied to three dimensions.
- **Markov diffusion comparison.** The retrieved Azmoodeh-Campese-Poly PDF is identified as version 1. The diffusion, spectral and eigenfunction/product-spectrum hypotheses were actually checked for the candidate comparison. Its fourth-moment theorem is not applied to the jump generator of the Ising model. The raw-force obstruction is proved locally in the original model.
- **Finite FKG obstruction.** The lattice condition, its relation to positive association and finite marginal closure are tied to the stated Fortuin-Kasteleyn-Ginibre and Ruozzi portions and to the complete closure argument in the root's mixed-response review. No Bethe approximation theorem is imported.
- **Peer comparison.** The new `fk-edge-response.md` ledger entry records Sections 1-6 as read-only comparison and attribution, with the pinned starting reference and blob `0ec370f3f9cd2c0bc065deffa8b817d725206a5d`. The parent checked that blob against the starting tree. This review does not claim a separate remote-fetch audit. Neither that entry nor the peer batch-09 awareness entry supplies a new adopted two-replica theorem.
- **Other primary encounters.** Shirai is recorded as abstract and metadata only. The Borgnia-Chung-Shapiro Appendix A check is an awareness safeguard concerning a constrained auxiliary assertion. The report does not claim the main Ursell monotonicity theorem has been disproved and adopts no planar exponent or higher-dimensional conditional consequence from it.

This reviewer directly read the relevant Azmoodeh-Campese-Poly material as spectral author and the relevant Aizenman-Duminil-Copin switching material as independent cluster reviewer. Other primary read scopes in the ledger remain attributed to their actual named readers; this synthesis audit does not relabel them as all independently reread by this reviewer.

## 5. Corrections made before this freeze

The parent completed all four corrections below; the final bytes were inspected.

1. Added the omitted peer `work/fk-edge-response.md` entry, specifying the Sections 1-6 reading, pinned blob and comparison-only use.
2. Added the historical Lebowitz metadata and failed-PDF-retrieval entry, while identifying the accessible finite switching source actually used for the sign proof.
3. Replaced “optional exact scripts” with “optional exploratory scripts” in the floating-search failure record. The scans are not exact proof certificates.
4. Replaced the report's ambiguous `q sum_{x,j=1}^3` notation by separate sums over `x in Z^3` and `j=1,2,3`, matching the unchanged spectral manuscript.

The earlier CF22 missing plus sign belongs to the completed cluster mathematical review. The explanation supporting the spectral `sqrt(15)` constant uses the exact orthogonality to the linear source and was a clarification, not a changed inequality. Neither issue is newly introduced or silently omitted in the synthesis ledger.

## 6. Verification, retained history and publication boundary

The synthesis distinguishes finite exact identities and the certified negative determinant interval from the exploratory floating-point scans. The latter found no witness beyond their stated tolerances and produced no general sign theorem. Their scripts, summaries, portability qualifications and stopping decision remain available. The finite enumerations serve the algebraic and finite-model checks stated in the manuscript reviews; they do not certify the infinite-volume scaling claims.

The README retains the historical batch001-003 results and indices while adding the four new manuscripts, their checks and reviews, and the batch004 report and ledger. Its advertised progress matches the report's scope. No historical conclusion is upgraded to a solution of the complete input problem.

The batch manifest and publication receipt were intentionally pending at this review freeze. Their absence is not a content defect. This PASS covers the frozen files and the source/scope consistency described above. It is not an attestation that a later remote compare-and-swap publication, full-tree preservation check or forum follow-up has already occurred; those are the parent's subsequent publication gates. No remote write or forum action was performed by this reviewer.

**Final disposition:** the four reviewed research advances, their unsuccessful candidates, their provenance and their remaining gaps are represented accurately in the frozen synthesis. The full non-Gaussian conformal scaling-limit problem remains open.

## 7. Publication display repair and superseding freeze

After the preceding synthesis freeze, the publication integrity gate found one form-feed control byte (`U+000C`) in SB24 of `work/spectral-bridge.md`, where the intended LaTeX fraction command should begin. Root replaced the malformed command by the literal `\frac`, restoring the display of the already reviewed `r_N/3` term. The coefficient, inequality, argument and scope did not change. Root appended this version record to the independent spectral proof review and updated the source ledger's manuscript hash and review-status explanation.

This reviewer independently checked that the repaired substring `+\frac{r_N}{3}` occurs once. Reversing that occurrence to the previous form-feed followed by `rac{r_N}{3}`, in memory only, recovers the entire preceding 21953-byte manuscript and exactly SHA-256 `0d51e0840a2b375721a81fcff0f59af7ea9b07c09f22fa4bd37e721f6ba02b5b`. Thus there is no other manuscript difference. Reversing the ledger's one manuscript-hash replacement and removing its added display-repair status clause likewise recovers exactly the previously reviewed ledger hash `b8ba2dbee480ec96eaafc45e85d541dcee4282da060be61882ad30b6052be956`.

The preceding sections are retained as the original freeze history. The source ledger, spectral manuscript, spectral proof review and author handoff now have the following superseding final hashes:

| Object | Bytes | Final SHA-256 |
| --- | ---: | --- |
| `input/source-004.json` | 18223 | `acfb675e448dd0f12bfa2de935c3abd2033ddb261bd6c4429ba187c256094dfd` |
| `work/spectral-bridge.md` | 21954 | `602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5` |
| `msg/spectral-bridge-review.md` | 11049 | `f17a2c856e590a18965542beb7052dc4f8e8667d350e779220cfa1bbae47c590` |
| `msg/spectral-bridge.md` | 7550 | `8a607f0e8e91732352e21ca4ab9a182ef96adc0c6baeecdbe98016f85725216c` |

The report remains at `c05d9e3100ecab9d66e1a43550aae47bff3ef5ffbe67db7c962b97c59fc615bb` and the README at `6d79e649703e91723b7fe9ab37ffa545774c55fc9c00a2f4ddf093e3712debaa`; both were checked unchanged. The spectral checker remains at `29390c906a16be95518cb7d4d63da66a4c0d40fef48f3e13719a9110e6374de0` and its saved output at `1c447e55552f8681ba816a5186ada0bfc83b207c3c37fe6fec5709c42bf02089`. No checker, proof or search was rerun.

Before this appendix was added, this synthesis review itself had SHA-256 `3f12d91a81e584ff2b6299d3af48c8bfb4bc254a661340c9e80b221f82b924cf`. **PASS extends to the display repair and the superseding ledger and review records above.** The publication boundary and all substantive scope restrictions in Sections 2-6 are unchanged.
