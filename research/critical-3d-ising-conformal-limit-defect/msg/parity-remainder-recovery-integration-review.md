# Navigation review of parity remainder and recovery

Review date: 2026-10-08. This review covers the complete current diffs of [README.md](../README.md), [status.md](../output/status.md), and [research-direction.md](research-direction.md) against the six committed science batches below. Every changed paragraph and new display was read. The summaries were compared with the committed theorem statements, their scope, and completed proof-review records; previously accepted mathematical proofs and numerical checks were not rerun. Two independent scoped reads additionally checked the retained-cost/tree material and the sparse-profile/finite-graph material.

**Final verdict: pass after the stated precision corrections.** The navigation now preserves the actual source law, critical-versus-cooled bounds, compensated-versus-uncompensated distinction, complete-parity observation, actual-entropy expectation scope, exact isolated-sector scope, and sparse-versus-homogeneous distinction. It does not upgrade any auxiliary result into a solution or negation of the original bulk proposition.

## Committed batch

| Commit | Scientific content checked in the navigation | Authoritative artifact |
| --- | --- | --- |
| `c7f7ed2` | Source-conditioned color and coefficient-one squared-overlap obstruction | [Color source](source-conditioned-color-obstruction.md), [capacity source](overlap-capacity-fourpoint-obstruction.md), and their nonauthor reviews |
| `f751dd2` | Full-window retained fraction of actual entropy and relative query remainder | [Full-window theorem](../work/query-full-window-cost.md), [independent source review](full-window-retained-cost-independent-review.md), and disclosed contributor integration audit |
| `8d46858` | Exact isolated-tree and source-fan cap throughout the cooling path | [Exact sector theorem](../work/parity-tree-sector-budget.md) and [complete review record](parity-exact-tree-sector-review.md) |
| `c9ebd8c` | Mutual sparse-profile plane densities and fixed-strength susceptibility transport | [Sparse likelihood theorem](../work/symmetric-sparse-plane-likelihood.md), [primary review](symmetric-sparse-plane-renyi-review.md), and [second technical review](symmetric-sparse-plane-renyi-second-review.md) |
| `4b4fbc3` | Higher-replica moments, actual source transport, and mean-kernel compensation | [Local-score consolidation](../work/parity-local-score.md), [moment review](replica-remainder-moment-review.md), [kernel review](parity-kernel-cancellation-review.md), and disclosed-provenance consolidation audit |
| `5373d2e` | Two directed thermal information gaps and one-kernel reconstruction | [Information-transfer theorem](../work/parity-thermal-information-transfer.md) and its [source, canonical, and pointer review](parity-thermal-information-transfer-review.md) |

The unrelated concurrent synchronization merge `32d6ae6` is not counted as one of these scientific batches or attributed to this review. The reviewed navigation is an uncommitted integration above the committed scientific results; no science file was changed for this audit.

## Higher-replica source scope

The three summaries correctly distinguish the new moment theorem from the earlier covariance-only result. The \(Cp^2\|a\|_2\) estimate is asserted for nonnegative critically dominated physical couplings, with \(\ell^2\) completion of the remainder and a stretched-exponential consequence. It is not promoted to a signed-background moment theorem or a uniform ordinary exponential bound at the same scale.

The source transport uses the actual lift's ceiling \(P_R/\bar c_R\le e^{\eta_R}\). The navigation explicitly distinguishes this ceiling from a mere entropy bound, and gives the transported order \(C(q+\eta_R)^2\|a\|_2\). The \(R^{3/2}(1+\log R)^2\) allowance is confined to uniformly bounded coefficients on the original critical window. At cooled parameters the actual \(\eta_R(0)+L_R(u)\) remains present. The thermal score still has finite support, and the source-weighted conditional variance is correctly identified as the matching-vacuum conditional variance averaged under the actual source law.

The kernel identity retains the coefficient \(m_e^2B_{R,e}/D_R\) before division and \(B_{R,e}/(m_eD_R)\) afterward. The global \(\ell^2\) estimate concerns the compensated field and the positive part of the uncompensated source-mean kernel field. The text does not assert separate square summability of the two compensated summands or a bound on a random positive part before the source expectation. Its critical compensated error is two-sided; the improved uncompensated allowance is one-sided. The separate full score mean and its cancellation against the pair-covariance term remain unresolved inputs for improving the complete thermal response.

## Finite thermal information scope

The information summary preserves finite support, the nonnegative critically dominated interpolation, the common positive coupling floor, and the endpoint-kernel restriction \(\alpha(t-s)r<1\). The conditional-variance moment has order \(p^4\), and its transport uses the actual endpoint observed density.

The displayed forward gap correctly has weight \(u-s\) and expectation under \(\pi_t\); the reverse gap has weight \(t-u\) and expectation under \(\pi_s\). The reconstruction statement uses one baseline kernel \(K_0\), independent of the unknown interpolation parameter. The weak \(\varepsilon R^{-2}\) regime on \(O(R^3)\) edges retains its \(O(\varepsilon^2/R)\) entropy loss and \(O(\varepsilon/\sqrt R)\) total-variation error, with an absolute rather than relative information conclusion.

Complete discrete parity is explicitly distinguished from continuum parity white noise and from the positive source-conditioned law. The navigation does not place the original prescribed staircase in this weak diffuse sufficient regime. The removed historical exclusion of information transfer is therefore replaced by the proved conditional result, without removing the unresolved original bulk or source-response problem.

## Full-window retained cost

The full-window summaries retain the clipped-box/pendant geometry, the protected retained edge inside the original window, and the possibility that its ambient plaquette lies outside that window. The probability \(\kappa_*=t_c^{152}/4^{76}\) and the overlap/class count 600 agree with the committed statement. Vertex disjointness is asserted within each class, not between all domains.

The seed-marginalization statement correctly identifies the retained lower fraction with the original policy's actual entropy term \(S(\tau)\). Its critical lower limiting coefficient is \(c_\square\kappa_*/[600(2-v_c)]\). This remains an expectation-level comparison. The preexisting high-probability bound remains a bound at the guaranteed \(\log R/\tau_R\) signal scale; neither that bound nor the new same-record exponential moment is claimed to give a high-probability fraction of the deterministic actual entropy term.

The query-refund remainder is negligible relative to the retained mean, with the stated \(O(\sqrt{\tau_R})\) relative bound, and the larger retained observer is included where the theorem includes it. The navigation does not replace this with an unproved \(o(S)\) estimate. A useful upper fraction below one and the sign of the compensated bracket remain open. The source and integration provenance correctly distinguishes the nonparticipating proof review from the contributor's canonical correspondence audit.

## Exact tree scope

The tree cap retains the complete exterior partition ratio and is stated throughout the original physical cooling path. The response-tree bound is \(Ce^{-cR}\) times the actual response; the exact isolated source-fan bound is \(Ce^{-cR}\) times the actual normalized source. The navigation retains the specified isolated sector class, positive finite-set passage before exhaustion, and same-vertex-set deletion normalization.

This does not exponentially upper-bound the full physical response, and it does not exclude richer sectors already containing additional incident features or a different connection construction. The updated frontier correctly removes the previously open better-normalizer version of the same isolated-tree method while retaining those broader possibilities. The review attribution distinguishes developmental matrix contributions and transfer checks from the separate independent complete manuscript audit.

## Sparse profile scope

The summability condition, both density directions, and their defining measures agree with the sparse physical theorem. In particular the inverse density is integrated under the actual final plane law, and its proof uses a reverse telescope in that final canonical background. Local stability identifies the limits but is not used alone to infer mutual absolute continuity.

The final status text now confines the identity \(u^2/\mathbb Eu^2\) to a symmetric finite free box. Only the chi-square and bounded-density-range estimates are passed to the canonical complete-plane law. This preserves the source's explicit avoidance of an unproved infinite-plane conditional-independence assertion.

The superexponential profile permits every fixed finite moment order and the stated \(D^{-2}\) centered-moment and Rényi costs. The geometric threshold \(\log q>4\beta_c(p-1)\) is kept order-dependent, while \(q>e^{4\beta_c}\) suffices for all the transported fixed susceptibility moments because that transport uses only the density's second moment. The susceptibility continues to be defined in its own baseline even when averaged under the opposite actual plane law. The displayed \(r\)-th moment rate is not mislabeled as its \(L^r\) norm rate.

The fixed physical profiles may remain unchanged as the row length grows and may include infinitely many unit-strength flips. Their plane equivalence is correctly kept separate from possible singularity of the complete Gibbs laws. Dense masks, nonsymmetric profiles, and the fixed-strength homogeneous endpoint remain outside the theorem. All current-frontier references to fixed-strength transport now preserve this sparse-versus-homogeneous distinction.

## Finite graph scope

The new graph summaries preserve induced cubic realizations at unchanged uniform coupling, including \(\beta_c\), and their four independent positive source groups. Source-connection conditioning can destroy allocation FKG and opposite-color negative association; it is not identified with the more informative legal complete exploration transcript.

The capacity obstruction concerns the coefficient-one expression \(2v^{\mathsf T}K_B^{-1}w\), with the entrywise-square kernel \(K_B=(G(u,v)^2)_{u,v\in B}\) and a two-site pivot set. It does not use the square of the propagator matrix. The summaries retain the exact nonlinear correction, the independent source smearing, and the original normalizers. They exclude neither every smaller coefficient nor the complete nonlinear conditional formula, and they assert no counterexample to the full infinite critical cubic target.

## Correction and final readback

Three precision edits were checked in the final navigation:

* The status likelihood factorization now explicitly has its symmetric finite-free-box scope, with only its estimates transferred to the actual plane law.
* The new relative-refund sentence now uses \(N_{W_R}\), so it cannot be mistaken for the preceding generic-window query count.
* The direction record now writes the entrywise-square matrix \(K_B\) explicitly in the capacity formula.

The historical `parity-transport-integration-review.md` already exists and was not overwritten or appended. The new filename used here was checked absent before creation. Both current navigation footer links were read back after being redirected to this new review.

The final audited navigation SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| `README.md` | `6a4f8f370719ff0e6bc19306eb7960b511ef416d51dbda491b2c71da27ff7ffc` |
| `output/status.md` | `b86cf847f76cdc8d62525e0703fd1ffc6484f2d79ee5587bb9afaa5bdbf899ae` |
| `msg/research-direction.md` | `7ac9ba45245ce0fd3eda04b3aa9dbfca9498d9b2891854923f113f1ee2e2c0a9` |

## Original completion requirement

The current [input problem](../input/problem.md) and the status document's original-obligation table were inspected. The specified critical free-box nearest-neighbor zero-field Gibbs state, existential \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), pure-power normalization, full-mesh \(\mathcal S'(\mathbb R^3)\) law limit, every mixed real Schwartz moment, complete OS property, non-Gaussian law, smooth normalized separated correlations, and full admissible Möbius covariance remain unchanged and unproved as the required package. No rigorous negation for that exact model and those existential quantifiers is asserted.

The revised frontier identifies concrete remaining comparisons rather than treating the new auxiliary estimates as completion: a useful upper retained-cost fraction, the leading thermal cancellation, source-to-collar transfer, the homogeneous endpoint, and the native defect spectral and Ward questions remain open. The full research goal remains active. Only this new integration-review file was written during the audit; the three navigation files remained under the coordinating author's control, and no commit was made.
