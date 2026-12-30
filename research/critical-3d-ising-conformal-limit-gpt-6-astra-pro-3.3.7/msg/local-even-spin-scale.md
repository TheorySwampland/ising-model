# LES033 author handoff: centered local even plane and bulk fields

Ising **3.3.7**, batch **033**, 2026-10-12 UTC. Mathematical contributors: **root + audit_response**. Author version **v1**, awaiting a new complete noncontributor review.

## 1. Complete object and actual author read

The only new author objects are [work/local-even-spin-scale.md](../work/local-even-spin-scale.md) and this handoff. Both paths were actually checked absent before creation. No other manuscript, old review, README, report, source ledger, shared path or peer unit was modified. No publication or external message was sent.

The main is titled **Fixed local even observables at the plane and bulk spin scales**. Its complete eight sections contain **LES1–30**, the original H2 statement, the three-case rate and shell sums, the finite Lp table, and the unnumbered finite-source, contact, constant-observable, measurability and topology proofs.

The complete current author main has **24,814 bytes / 331 LF / 0 CR**, ends with LF, Git blob **eec59c26803bfac753bd80a2234a8b045ae8d83c**, and SHA-256 **8c6ea7cc097b5da5db526e1fa3ec7c669ea95a513371bce98dab2a44add9432d**. Audit_response actually read the entire current saved main, **lines 1–331**, after the bulk strengthening and ordinary pre-freeze wording corrections; its metadata was then recomputed and an independent post-read clock returned **2026-10-12 22:35:56 UTC**.

For the actual formation chronology, an earlier plane-only, still unfrozen draft had **21,157 bytes /293 LF**, blob **97772e67ed8d2f47b1fa1c3a0b2c87c47705acc0**, SHA-256 **54fd47b356171f9abe3e6e92ee8be36b620b2c33891dfd5cc8013346095aaea4**, and was fully read before **22:30:33 UTC**. The complete original BS review was reread before that earlier clock. Root then proposed the bulk near/far strengthening, which was independently checked and incorporated before any formal author freeze or new review. There was no independent review or acceptance of the earlier draft; it is not the current main.

This is not an independent review of our own theorem. No PASS, reviewer identity, author reception of a future review, root reception or batch 033 publication is pre-recorded. Final whole-main/whole-handoff readback, metadata and the separate post-read clock will be reported externally only after they occur.

## 2. Original law and exact scope of the theorem

The probability law is exactly the original critical zero-field, unit nearest-neighbor infinite free Ising law on Z³. Every unordered physical bond is counted once. The two geometries are k=2, with z in Z² embedded as (0,z), and k=3, with z translated throughout the original Z³. A fixed local function can use finitely many normal offsets in the plane case. There is no hidden folded graph, independent replica, altered boundary law, source tilt or iid dilution experiment in LES.

The constants c>0 and 1/2<Delta<1 are fixed. H2 is the original all-real-mesh bulk covariance limit for every real compact smooth pair, with Euclidean Riesz kernel |u−v|^(−2Delta). H2 is assumed. Existing BS7–8/16 pays the all-direction original two-point envelope; LES itself only requires that envelope and does not impose it as an extra hypothesis on top of H2. No Gaussian branch, full-moment hypothesis, infrared bound or HBW bubble theorem is used.

F is a fixed real finite-support globally spin-flip-even function. Its support, Walsh coefficients and amplitude do not vary with the mesh. It is centered by its actual original expectation before forming Y_(a,k)=c a^(k−Delta) sum_z (F_(z,k)−mu F) delta_(az). A constant F gives the zero fields. The covariance includes contact and may have either sign. Its full plane sum is proved absolutely convergent; no bulk absolute sum is assumed in the two comparison cases 4Delta≤3.

The result starts from the common decay bound (1+|y|)^(−4Delta). In the plane it proves an exact l² coefficient bound with the actual absolute covariance sum and mean-square cost O(a^(2−2Delta)). In the bulk it splits distances at 1/a: the near cost is a^(3−2Delta) times the truncated radial covariance bound, and the far cost is a^(2Delta), using the full l¹ coefficient double sum. The resulting bulk mean-square rates are a^(2Delta) below Delta=3/4, a^(3/2) log(e/a) at equality, and a^(3−2Delta) above it. These are upper rates, not asymptotic equivalents.

For rho_k(u)=(1+|u|²)^(−2) and every s>k/2, exactly the same rates hold in L²(mu;H^(−s)(R^k)), yielding strong S′ convergence in probability for each whole original field along all positive real a→0. Rho is integrable in both dimensions k=2,3. The proof uses a single uniform-in-frequency near/far estimate, not separate scalar convergence plus an unproved tightness upgrade.

The finite scalar Lp result is deliberately limited. For p≤2 use the square root of the applicable mean-square rate. For p≥2 the p-th moment is bounded by that rate times a^(−Delta(p−2)). The plane convergence window is p<2/Delta. The bulk window is p<4 when Delta≤3/4, and p<3/Delta when Delta>3/4. At a nonlogarithmic window endpoint the p-th moment is only uniformly bounded; at the bulk endpoint Delta=3/4,p=4 the bound is only O(log(e/a)), not uniform. Neither endpoint convergence nor endpoint uniform integrability is claimed. A divergent upper bound is not treated as a failure theorem.

## 3. Complete proof map and checks actually paid

| Main portion | Hand proof and scope check |
|---|---|
| §1, LES1–8 and H2 | Original free law, unchanged physical exponent coupling, fixed normalization, sufficient H2 versus necessary envelope, fixed local even F, exact centering, two explicit geometries and the complete three-branch rate. |
| §2, LES9–10 | Positive finite connected free boxes; physical spin partition function is 2^|V| times the empty-current mass. Every even source mass is positive by path construction. No zero-denominator source law is defined on a disconnected graph. |
| §2, LES11–12 | Total current as a multigraph with separately labeled edge copies; the binomial split weight is exactly w(N). Boundary fibers are affine translates over F₂. This proves switching, its subcurrent/component-parity event and its normalized ratio with no extra factor. |
| §3, LES13–14 | Disjoint nonempty even A,B. Every failed component contains odd A and odd B, so it supplies a cross pair. The first union bound and exact pair switching keep all source normalizers. |
| §3, LES15–16 | After deleting one pair, the residual groups are nonempty odd sets. Every residual-source current has a cross connection. Adding an empty current preserves it; a second union/switching step leaves a residual spin moment at most one. The fourfold two-point upper bound is not claimed sharp. |
| §3, final paragraph | Keep all labels fixed and pass the already purely spin-moment inequality through free boxes at beta_c. No infinite cluster event is passed, and no growing-support/volume limits are exchanged. |
| §4, LES17–19 | Exact finite Walsh basis; spin flip removes odd coefficients and centering removes the empty term. Reduce repeated physical labels modulo two first. Far translates are disjoint in either geometry; finitely many contacts use boundedness. Signed coefficient sums receive absolute values. The plane shell power is 1−4Delta. Bulk absolute summability is only obtained when 4Delta>3 and is not used in the other cases. |
| §5, LES20–23 | Unit k-cubes prove all-real sampling bounds. Near differences use shift Cauchy–Schwarz and truncated covariance shells; far differences use the actual l¹ coefficient double sum. The plane also retains its exact whole-sum l² bound. Fixed-a tails converge uniformly over configurations. The deterministic sup norm costs a^(−Delta) in both dimensions. |
| §6, LES24–25 and table | Probability-space Lyapunov below two and the pointwise sup-norm interpolation above two prove exactly the stated finite p ranges. The bulk Delta=3/4,p=4 endpoint has a logarithmic upper bound only. |
| §7, LES26–30 | The Fourier convention includes (2pi)^(−k). All delta masses have finite H^(−s) norm precisely for s>k/2. Absolute fixed-a tails give a measurable separable-Hilbert random element, and the Fourier series is jointly measurable. Actual absolute covariances pay all phases; near/far costs are uniform in frequency. Tonelli gives the full norm estimate; polynomial multiplication controls every Schwartz bounded-set seminorm of the strong dual. |
| §8 | Existing inputs and pair/cost results remain credited; original H2 and every unpaid original conclusion remain explicit. There is no dependency on the separate unreviewed odd-observable object. |

All new mathematical arguments were carried out by hand. No simulation, CAS, enumeration, numerical experiment, mathematical program or old checker was run. Python was used only through **uv run** for document byte identities.

## 4. Actual adopted source: BS and its existing review

The local [BS main](../work/boundary-screening.md) has **28,267 bytes /359 LF**, blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, SHA-256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2**. Its identity was actually recomputed in this bounded route check, before the independent clock **22:23:22 UTC**. Its complete needed range **1–170** was actually read again immediately before LES writing. This contains H2, the coordinate/diagonal MMS moves, free critical passage, all steps of BS7–8 and the BS16 envelope.

The proof uses displacement-measure compact mass bounds, an independent smooth approximate identity, orthant monotonicity, the correct diagonal donor move at zero coordinates, and full-real-mesh compact uniformity. On the unit sphere it gives the envelope at a=1/|x|; finite distances use G≤1. These steps were checked from their actual text, rather than inferred from a report or a source title.

The complete existing [BS review](https://github.com/TheorySwampland/ising-model/blob/fb22c4ebe822a3ba4c148fbdf56de3b2516a333e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-boundary-screening.md) was obtained through the GitHub plugin at fixed commit **fb22c4ebe822a3ba4c148fbdf56de3b2516a333e**, returned blob **ab372cbba364da1d1064ab5fc91ca874175e9196**, **9,796 bytes /107 LF**. All **1–107** were actually read during HBW source preparation and the stored full plugin text was actually reread during LES final-main reading. Its original reviewer is root; that old review concerns the different BS object. It is not an independent vote by root or response on LES, for which both are contributors.

Audit_response also previously read the needed ADC §5.1 MMS statement and context, web lines **624–679**, during HBW preparation. LES adopts BS's already established H2 consequence, not a freshly re-reviewed historical MMS proof. No additional original-paper proof or old author acceptance is inferred from the existence of the old review.

## 5. Primary finite switching and the unused FK cross-check

The adopted primary finite identity is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §§3.1–3.2. During the bounded LES route check, the official web HTML **286–335** was actually read completely: current weight and spin expansion, 2^|V| normalization, subcurrent feasibility, Definition 3.2, Lemma 3.3 and equations (3.4)–(3.9). A separate successful full-context open repaired the earlier tool output that had omitted the end of the interval. No omitted output is counted as a read.

The main independently gives the complete finite combinatorial proof needed here. We do not import the paper's subsequent infinite-current extension or its four-dimensional conclusions. No full-paper, historical-ancestor or PDF-pixel reading is claimed. The web page's byte identity was not downloaded or hashed in this task. Root separately notified an actual complete reading of the same official ADC interval 286–335, followed by clock **22:30:41 UTC**; root also saw later source context. This is recorded as root's source-reading notification, not inherited as another response read or an independent LES vote. No root FV reading is inferred.

The initial candidate's second step used a finite free FK parity argument. For normalization, audit_response read Friedli–Velenik's [official Ising chapter PDF](https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf), extracted web-text **6770–6967**, displaying p=1−exp(−2beta), the edge expansion and wired boundary weights. This is precisely a **wired** finite passage. The corresponding free fair-coloring identity can be derived by the same finite expansion, but no infinite-free proof was attributed to that original excerpt. There were no viewed PDF pixels or downloaded-PDF byte identities in this check.

The existing [FSC §5](../work/folded-sector-completion.md), actual reread **162–219**, also supplied its explicit finite ES algebra for comparison. Its main has **22,279 bytes /232 LF**, blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**, SHA-256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892**. Response was the historical full noncontributor reviewer of FSC; that role supplies no new LES vote. The final current-only LES proof does not require FSC's doubled-coupling hidden graphs or infinite-sector uniqueness.

## 6. Bounded overlap check and preserved attribution

Only a bounded own-work search and selected old source sections were used. The search excluded the separate un-frozen odd-observable manuscript; its text was not read. An initially broad, partially truncated search output was not treated as a complete file read or an absence certificate; the subsequent narrower search provided only locations for the bounded reads below.

| Existing main | Exact identity and actual new read range | Already paid scope preserved |
|---|---|---|
| [LPR](../work/local-plane-response.md) | 24,918 B /566 LF; blob **12a4cd3bc347641522f3063609d87b4e2466a55e**; actual **1–356** | Pair Lebowitz input, arbitrary NN plane edge coefficients, l² likelihood cost, finite weakening and standardized response invisibility. |
| [TSc](../work/thermal-score.md) | 31,050 B /648 LF; blob **996583be3ed60e859e04ef3fff855c8f1757d750**; actual **85–245**, **502–575** | Finite positive-field duplicate method, all-label pair estimates, actual composite score control and weighted full-field transfer. |
| [SR](../work/surface-resolvent-window.md) | 19,829 B /271 LF; blob **234cbc45f0e755bf0035b304e54778849f8b6a5d**; actual **1–85** | Square-summable plane propagator, surface resolvent and finite perturbation transfer. |

These identities were actually recomputed together with BS/FSC before **22:23:22 UTC**. Their stated ranges were selected reads, not full new independent reviews. No proof of absence elsewhere in the repository or literature follows from this check. The finite current identity and covariance-bound method are classical; the added object is the complete original-law fixed-even-function plane and bulk field conclusion, including its absolute plane covariance sum, bulk near/far costs, explicit normalizations and measurable weighted strong-distribution realization.

## 7. Contribution, separation and the unsolved original target

Root proposed the parity-failure/cross-correlation candidate, the finite Lp interpolation and, before any formal freeze, the two-geometry bulk near/far strengthening. Audit_response independently checked all three, replaced the second FK step by a second finite-current switching argument, wrote the normalization and residual-source proof, paid contacts and all-real coefficient sums, and supplied the weighted Hilbert and strong-dual construction in each dimension. **Root and audit_response are both mathematical contributors to LES033.** This author work requires its own future complete noncontributor review.

Response's completed HBW031 independent review is a different mathematical object. HBW is not needed here, and no exponent narrowing from it is used. The separate batch 032 odd-observable manuscript is not a premise and was not read for this formation. No combined even/odd theorem is adopted in these two files. Any later such combination requires the actual final statements and review status of that other object.

Exact centering, fixed support, fixed coefficients, fixed exponent and the explicit geometry are substantive restrictions. Plane absolute summability cannot be silently promoted to a bulk covariance sum; LES instead pays the latter field's three cases separately. LES does not control arbitrary microscopic plane information, a growing local complexity, all p, an energy CLT, a macroscopic positive response or a Gaussian-exclusion argument. It does not identify a new nontrivial field limit for the energy observable at another normalization.

H2 itself is unproved. The original fixed-c pure-power all-real-mesh scaling law, every Schwartz mixed moment, non-Gaussianity, full OS/clustering requirements and complete Möbius/SCT covariance remain **OPEN**. No administrative receipt, Forum post, path count or future publication is claimed here. This handoff records only actual author formation and actual source reading.

## 8. Actual author reception of the complete LES033 review

The new noncontributor reviewer **audit033** formally delivered [review-local-even-spin-scale](../work/review-local-even-spin-scale.md), **16,485 B /149 LF /0 CR /final LF**, Git blob **c6b551deb1d705888820e6862cc5e10843547935**, SHA-256 **5807a512dbced33c867edd7a186561c1c5ead33b3bf560e06dba38be7f20d81c**. Its own actual whole readback and metadata were followed by the independently reported clock **2026-10-12 22:43:09 UTC**. The review binds precisely the main **eec59c26803bfac753bd80a2234a8b045ae8d83c** and the original prehandoff **320376e7cb1833e41c8d7274749904b118ccbe4e**. It returns PASS, no revision request and no mathematical reservation, after the complete new-object review described there.

Only after that delivery, audit_response actually read all eight review sections in complete ranges **1–80 and 81–149**, without unresolved output truncation. The main, original prehandoff and review identities were then recomputed from their actual bytes and all matched the frozen objects. A separate subsequent clock returned **2026-10-12 22:43:48 UTC**. This is the actual author-read completion record, not a projected reception event.

**Author decision: ACCEPT, without reservation.** The accepted scope includes both fully normalized finite switchings, fixed even Walsh coefficients and contact control, the spin-only free-volume passage, plane absolute covariance summability, all three bulk near/far rates, every stated finite-Lp window and endpoint, and the measurable weighted Hilbert realization followed by strong-Schwartz-dual convergence. The review correctly retains H2 as unproved, records that its two-point envelope suffices, and excludes arbitrary growing observables, all finite moments, an energy CLT, a positive macroscopic response and Gaussian exclusion. Its exact source-reading boundaries, old-result attribution and complete-original-target OPEN statement are also accepted.

No mathematical or source wording was changed in response to this review. The main and review remain frozen. The preceding **89 LF /17,324 B**, blob **320376e7cb1833e41c8d7274749904b118ccbe4e**, are preserved byte for byte as the actual pre-review handoff. This appended reception neither supplies an independent author vote nor converts old reviews into a LES review. It records no future root adoption, publication, administrative receipt or Forum action.
