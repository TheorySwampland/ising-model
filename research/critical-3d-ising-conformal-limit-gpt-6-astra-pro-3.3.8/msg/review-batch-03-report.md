# Independent scope review of the batch-03 report

Unit: **Ising 3.3.8**. Date: 2026-10-08 UTC. Reviewer: curvature/contact-mass branch. Report author: root.

**Final disposition: PASS after the scope correction recorded below.** The complete [batch report](../output/batch-03.md) was read and checked against the five frozen proof texts and their review records. This is an independent report-fidelity review, not a second author vote for the reviewer's own contact-mass proof. That proof has root's separate independent review. No mathematical experiment, commit or push was performed for this assignment, and no frozen proof was edited.

Final reviewed report SHA256:

`a1a753ddfebba26bf20cd903c1a184d41b98845a2ed7488d484b9ad3764a9bfb`.

## 1. A required scope correction found and resolved

The initial report described the zero-error joint-limit certificate B3.7 for an unqualified joint subsequential limit. The underlying conditional-covariance manuscript, Section 6, requires `L->infinity` and a deterministic `r(L)=o(L)` (or another assumption ensuring `lambda_L->0`). Without a vanishing pressure error, B3.5 does not have right-hand side tending to one.

The author corrected the report before the frozen identity above. It now explicitly states `L->infinity`, `r(L)=o(L)`, and consequently `lambda_L->0`, before claiming either the limiting exponential bound or the Gaussian integral B3.7. The corrected statement faithfully matches CQ23--CQ25. The conclusion `P_*=0` on `D_*=0` is consequently within its proved scope.

Two notation/completeness clarifications were also made and inspected:

* Section 1 uses `q=chi_s/chi_floor(L)` for the terminal hierarchy radius, whereas Section 2 and the later single-grid estimates now explicitly use `q=chi_r/chi_floor(L)`.
* The joint tail states `u>0` and supplies the limiting convention when `delta=0` or `lambda=0`. The introduction also describes the desired field convergence as convergence **in distribution**, avoiding the ambiguity of an unexplained “strong limit.” It does not claim that this target has been obtained.

No remaining required correction was found.

## 2. Frozen texts actually compared

| Proof | SHA256 |
| --- | --- |
| `work/contact-mass-batch-03.md` | `0c6aa74384fb7859c5e53fc02f4a771c80dc4df603cf9395a10853ac4522683e` |
| `work/source-response-batch-03.md` | `517cc4ab0a11c95ec9b17673245382989471cd91dcd3650ac90fec102783037d` |
| `work/hierarchy-gaussianization-batch-03.md` | `8c9c5e23d45b336e2e6f96840e8b11596c53c77a4319da7dbb425c3a7e839983` |
| `work/hierarchical-local-noise-batch-03.md` | `85b6ccdf097204cee6bf4af5db11d98c70755625cd36dd72e9fdfd0c2c426ecd` |
| `work/conditional-covariance-batch-03.md` | `3a6087da3feee25a72b67f5bd03f263b81601fbdbd90c101c1b6cfd98e61f852` |

Their mathematical texts were read in full during this batch; the source-response, conditional-covariance and hierarchy Gaussianization texts were read in full again for the report comparison. The contact and local-noise texts had already received this branch's full author derivation or independent proof review. Their identities were checked again without re-running their numerical calibrations. The five separate nonauthor review records exist at the report's listed paths and match these identities.

## 3. Hierarchy approximation, regularity, and physical scale

B3.1 faithfully gives the whole-record cubic replacement order
`q^(3/2)(s/L)^(3/2)`, with derivative norms in the maximum norm over levels. B3.4 adds exactly the whitening order `q(s/L)^2`, with a second-derivative norm. The absence of a factor equal to the number of levels is the proved Doob/whole-cell statement; the report does not upgrade it to comparison of original field laws at two physical scales.

The conditional kernels in B3.2 remain random functions of the actual coarsest boundary. Their sum is the conditional covariance `Q_s`, and their nonnegative row sums share one `chi_s` budget. The positive Laplacian correction and its charge B3.3 have the correct factor one-half. Exact conditional first and cross-level second moments are attributed to the colored approximation, not incorrectly to its spatially whitened version.

The report correctly distinguishes `h>5/2` for Lipschitz spatial whitening of weighted distributions from `h>3/2` for the colored construction alone. Fixed physical-interval jets hold with every grid held fixed. Coarsening consistency is stated only for deletion of intermediate levels with the same terminal sigma-field. The example `s_j asymp 2^j/(1+j)` pays the displayed summable errors, but the report explicitly says this does not prove the retained physical curvature integral or a pure-power normalizer.

## 4. Positive-source joint constraints and signed-source pressure

Section 2 is expressly confined to the nonnegative reference source normalized to variance one. Accordingly its pathwise `Q<=1`, sharp global Gaussian MGF ceiling, and original Lebowitz sign have the right source hypotheses. Those properties are not asserted for an arbitrary signed probe normalized by its own variance.

B3.5 has the correct sign `tP-t^2D/2`, with `D=1-Q` and `lambda=2S/3`. The tail exponent is the minimum of `u^2/delta` and `u^(3/2)/sqrt(lambda)` with coefficient `1/4`. The moment order `delta^(p/2)+lambda^(p/3)` yields exactly `delta+q r/L` at degree two. B3.8 has the proved `q^(3/2)(r/L)^(3/2)` remainder. Its precursor fourth-cumulant identity retains `4 E(P T_3)`; the report correctly notes that spin flip does not remove this term.

The final version preserves the finite-scale cubic damping needed before Gaussian integration. The comparison Gaussian disclosure examples are explicitly non-Ising demonstrations of non-implications, and are not promoted to original-model counterexamples or uniqueness theorems.

Section 4 separately permits arbitrary fixed real signed Schwartz probes for the all-real conditional-pressure statement. B3.12 reproduces the constants `2/3`, `2`, and `4`, and B3.13 reproduces the bound `2 S_r^2 |t|^6/9` for both entropy orientations on the **same grid marginal**. It does not claim finite entropy between the full discrete and Gaussianized source laws.

## 5. FK mass, the auxiliary clock, and the native counterexample

B3.9--B3.11 preserve the original FK law and distinguish the spin-grid observation from that record enlarged by the entire FK geometry. The internal-cluster placement factor has its required `span_i+1`, and the lower bound has coefficient `1/8` and radius condition `r>=4T+2`. The escaping mass is weighted by `|K(0) cap B_R|`. Neither ordinary cluster finiteness nor the peer sourced-current section mass is substituted for a uniform estimate of this quantity.

The report accurately labels `mathfrak m_r` monotonicity and `m_r->infinity` as qualitative, and identifies the delayed-kernel example as a limitation of the listed abstract kernel properties. It does not call this an alternate Ising state or a disproof of a native critical gain.

B3.14 agrees with the exact reset-bracket equality and the factor `32` in SR19. The final error has order `(T wedge T^2)q^2(r/L)^3`, with concentration around the still-random `Q_r`. The report explicitly excludes identification of whole-cell reset time with physical dilation or ordinary single-spin Glauber time, and does not infer self-averaging from this auxiliary concentration.

The 57-spin obstruction is accurately reproduced in the prescribed cubic critical model: 54 external nearest-neighbor boundary sites are plus, three distinct interior fine-grid sites are minus, the singleton fine cell has variance one, and the coarse plus-boundary mean is positive. The probability lower bound is `(1+exp(12 beta_c))^(-57)`. The negative realized diagonal difference refutes the omission of an intervening conditional expectation; it does not refute the averaged innovation kernel or the target conformal limit.

## 6. Exact-check count and evidence scope

The four saved result files were read. They record respectively:

| New calibration | Exact assertions |
| --- | ---: |
| Conditional hierarchy and whitening bookkeeping | 5,079 |
| FK/color observation and placement bookkeeping | 338 |
| Signed source and whole-cell reset identities | 900 |
| Conditional fourth identity and comparison algebra | 186 |
| **Total** | **6,503** |

The arithmetic is `5079+338+900+186=6503`. The report correctly describes finite exact rational checks and does not treat them as simulations of critical asymptotics. No checker was executed during this review.

The completed source ledger was read for consistency of its five proof/review identities, check counts and declared adopted/non-adopted scope. Root separately performs the mechanical relative-link and peer-blob metadata checks; this review does not duplicate that repository audit or claim to have read the other branches' peer texts anew. The ledger's claim that peer sources do not provide the missing critical rates is consistent with the proof inputs actually used.

The final report leads and ends with the unresolved complete problem. Its no-level-count theorem, joint predictor bound, auxiliary bracket and FK decomposition remain finite-scale original-model results. None is reported as fixed pure-power amplitude, full-sequence field uniqueness, non-Gaussian limiting amplitude, OS completion or complete conformal covariance.
