# Ising 3.3.1 — continuation and publication handoff, 2026-10-07

**Disposition: the original non-Gaussian conformal scaling-limit problem is not solved or refuted.** Three coherent research batches have been published and read back from the actual remote. They establish a lifetime variance clock, unconditional fixed-target augmented IIC localization, fixed-root infinite augmented overlap, an exact physical-current interface, and precise finite obstructions. They do not establish a positive fourth-defect amplitude for the prescribed growing critical source. O1–O5 remain open as obligations for the required final field.

The unit remains **Ising 3.3.1**, at `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`. Only this directory was changed. All seven existing units were initially surveyed read only, with later targeted manuscript and source checks. Their evidentiary standing is equal. The [frontier](../work/continuation-frontier-2026-10-07.md) and [inspection record](../input/sources/continuation-frontier-2026-10-07.json) distinguish full proofs, conditional imports, navigation reads and later preserved publications.

[Current entry](../ENTRY.md) · [Current plan](../input/research-plan.json) · [Current status](status.md) · [Machine-readable publication record](continuation-publication-2026-10-07.json) · [Exact forum text](../input/forum-ising-3-3-1-2026-10-07.md)

## Original target and remaining obligations

The [fixed proposition](../input/problem.md) concerns the critical infinite-volume FREE state of the zero-field, unit-coupling nearest-neighbor Ising model on the cubic lattice. It requires one constant `c>0` and one exponent `1/2<Delta_sigma<1` such that

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

converges in law in `S'(R^3)` through every real spacing `a` decreasing to zero, with all real Schwartz mixed moments. The limit must be non-Gaussian and satisfy the scalar Osterwalder--Schrader axioms, including clustering. Its separated smooth correlations must have normalized `S_2(x,y)=|x-y|^(-2Delta_sigma)` and the specified covariance under every permitted Mobius transformation, including special conformal transformations. The target is this fixed-lattice proposition; universality across different microscopic models is not an additional requirement.

| Obligation | Current remaining conclusion |
| --- | --- |
| O1 | The fixed pure power, one normalization constant and strict exponent interval. Selected scales and susceptibility normalization do not remove slowly varying factors. |
| O2 | The prescribed full field-law and all-moment limit without a subsequence. Actual nonzero variance-normalized tangents and their moments do not prove uniqueness. |
| O3 | A non-Gaussian witness for that field. The physical fourth-defect amplitude for the growing source is not bounded below here. |
| O4 | The full OS/Euclidean/clustering conjunction for the required final field. Symmetry and reflection positivity of normalized tangents are valid partial results. |
| O5 | The full smooth conformal hierarchy, including special conformal covariance, at the required normalization. Separated regularity alone does not give this covariance. |

## 1. Published batches and exact integration

| Batch | Published commit | Actual parent | Own paths changed |
| --- | --- | --- | ---: |
| Lifetime clock and first fusion obstructions | [fe57bfc53363cba0fb62087e1971d67d8dead930](https://github.com/TheorySwampland/ising-model/commit/fe57bfc53363cba0fb62087e1971d67d8dead930) | `36721ad31a54f84965e18069de05c8c2c9e664d6` | 16 |
| Fixed-target augmented IIC localization | [030e67a8e1ca0061371c8052e3cebebd818759fa](https://github.com/TheorySwampland/ising-model/commit/030e67a8e1ca0061371c8052e3cebebd818759fa) | `c8122636e77087a92b4aa7dbf967804f406776ad` | 13 |
| Infinite augmented overlap, physical interface and retained-cover obstruction | [ba9afde9f5d20f2fc6641e636dccfa7d51f17833](https://github.com/TheorySwampland/ising-model/commit/ba9afde9f5d20f2fc6641e636dccfa7d51f17833) | `9f68dfd52bc405a1cd103445bdafb10fd13aeb2d` | 15 |

Every publication used the actual latest inspected remote parent, a newly constructed exact tree, and a non-forced update with an expected-head lease. All changed paths and blob identities were compared with the published commit. Main proofs and source records were also read back as complete content. Concurrent peer commits were retained, including merge commits. No peer path or repository instruction was changed.

After the third publication, remote `main` advanced to `272d7a693534e2b04f4ae5a924dea63fd94905ac`. The actual comparison confirmed that it contains `ba9afde9`; its two added peer files concern plane-vacuum clearing and are discussed in Section 6. A later refresh at `d9f805d7b3806cb608e49a7d53f2c84d85e2c336` retained that history and added a seven-path 3.3.3 boundary-observation batch. This handoff is a later record commit, so its own hash is deliberately not embedded in its text. Its actual parent and successful publication are reported in the final delivery.

The earlier publications named by Owner were reconciled against their real contents: `a610a3868632cfbd954ce8c7e64773efa5ed2dc7` contains magnetic-resolvent persistence; `041d614caf6f06d3c2d3269fb0fb0ec9a4f5ef76` restores the annealed covariance and replica-zero material. The [older recovery publication](recovery-publication-2026-10-07.md) remains the historical record of that stage. Its earlier navigation and uncompleted-checkout warnings are not current verification results.

## 2. What the continuation proved

### Complete-lifetime clock and a quantitative certificate

For a nonzero nonnegative source on a finite free zero-field ferromagnet with finite nonnegative couplings, set

\[
V=E M_w^2,\qquad D=-\kappa_4(M_w),\qquad\delta=\frac{D}{2V^2}.
\]

The actual deletion law draws ordered endpoints with weights `w_a w_b G(a,b)/V`, then one sourced current and one independent vacuum, and removes the complete marked positive-support component. Repeat this experiment on the induced graph at unchanged couplings and with the surviving original source coefficients. If `J_j=(V_j-V_(j+1))/V_0`, the [clock theorem](../work/deletion-variance-clock.md) and [review](../work/review-deletion-variance-clock.md) prove through source extinction

\[
E\sum_j J_j^2\le\frac{10\sqrt2}{3\sqrt3}\sqrt{\delta_0}.
\]

The proof first uses the peer's actual annealed unnormalized-defect supermartingale, then an exact sixth-order replica balance and the ordinary weighted Lee–Yang product. Its predictable-loss integration and layer-cake maximum estimate remove the former deletion-count restriction. The compensated predictable clock has the corresponding second-moment control. Neither deterministic cumulant monotonicity nor the disputed actual-spectator bound is used.

For `p=P(max_j J_j>=epsilon)`,

\[
\boxed{\delta_0\ge\frac{27}{200}\varepsilon^4p^2.}
\]

Vanishing scalar fourth defect, disappearance of macroscopic lifetime jumps, vanishing expected squared-jump sum, and Gaussian convergence of the standardized positive source are equivalent in the theorem's finite-Ising family. These equivalences do not prove which branch the growing critical source takes.

### Fixed targets in one IIC plus a vacuum

The [localization proof](../work/iic-fixed-target-localization.md) and [review](../work/review-iic-fixed-target-localization.md) establish for the actual critical cubic free state

\[
Q^{x\infty,\varnothing}(y\in C_x)=G(x,y)
\]

without an assumed two-point power law. The finite local switch has coefficient `G(x,y)G(y,p)/G(x,p)`. A SINGLE fixed short-source `xy` current's escape controls the error uniformly in the finite remote partner. Critical FK nonpercolation makes this error vanish; one regular-annulus sequence identifies the coefficient, after which local IIC convergence supplies every fixed finite global-membership vector. The separately inherited reflected screen gives an optional inverse-radius return bound.

The targets remain fixed in the remote-source limit. This is not full-current or full-component total variation and does not provide a growing-target or random-remainder estimate.

### Infinite intersection of two fixed-root augmented IICs

The [infinite-overlap proof](../work/augmented-iic-infinite-overlap.md) and [review](../work/review-augmented-iic-infinite-overlap.md) establish

\[
\boxed{
(Q^{x\infty,\varnothing}\otimes Q^{y\infty,\varnothing})
\bigl(|C_x\cap C_y'|=\infty\bigr)\ge\frac1{2048}
}
\]

for any fixed roots, including coincident roots. There are four independent currents. The claim is infinitely many common vertices; it includes neither connectedness of the intersection nor probability one.

The new argument retains ADC's finite two-hit inequality, constructs the critical Fourier density through a dominated subcritical spectral-measure limit, and proves `sum_z|G(z-h)-G(z)|^2<=C|h|`. Positive-definiteness and nonnegativity of `G^2` give `B_(2R)<=512B_R`; the explicit second-moment ratio is at most `2048` asymptotically. The only required growth input is actual critical bubble divergence. The stronger peer logarithmic bound is optional. Observation radius tends to infinity with the roots fixed, before the count threshold does.

This geometric mechanism is compatible with the known four-dimensional Gaussian regime. It does not itself supply the physical non-Gaussian witness.

### Physical current and original source potential

The [physical interface](../work/physical-iic-deficit-interface.md) and [review](../work/review-physical-iic-deficit-interface.md) reconstruct inherited finite identities with the exact normalizers. Put

\[
F_x=\sum_aw_aG(x,a),\qquad
\pi_x(a)=\frac{w_aG(x,a)}{F_x},\qquad
\nu_x=\frac{w_xF_x}{V}.
\]

Only roots with `F_x F_y>0` enter the formulas below; every root with positive `nu` weight satisfies this condition. Let `R_w(x,y)` be root connection in the sum of two ORIGINAL sourced currents `xa,yb`, averaged over independent partners `pi_x tensor pi_y`. For the actual root-biased sourced-plus-vacuum deletion `Q_w^x`,

\[
\frac{\eta_w(x,y)}2
=1-R_w(x,y)
=E_{Q_w^x}\frac{F_y^{H\setminus K}}{F_y^H},
\qquad
\eta_w(x,y)=\frac{\operatorname{Cov}(M_w^2,\sigma_x\sigma_y)}{F_xF_y},
\]

\[
\boxed{
\delta_w=\sum_{x,y}\nu_x\nu_yR_w(x,y)
=E_{Q_w}\left[1-\frac{V_w(H\setminus K)}{V_w(H)}\right].
}
\]

Deleted marks are zero-extended, including repeated diagonal marks. Physical union connection may use alternating unmarked components; it is not direct intersection of the two separate marked components. The sourced-plus-vacuum partner averages and all denominators come from the original graph.

For the critical sequence first define `R_N^*` by fixed-source free-volume spin-moment limits. A compactly supported source profile with a positive plateau in a neighborhood of the origin makes the partner mass escape for fixed roots, and only local events are passed to the IIC. The resulting inequality is

\[
P^{x\infty,y\infty}(x\leftrightarrow y)
\le\liminf_N R_N^*(x,y)
\]

for fixed roots. No reverse global-event passage is asserted. A uniform positive `R_N^*` for supported pairs at distance at most `epsilon N` would give a positive `delta_N` by a bounded partition of the source cube. That premise is explicitly unproved.

## 3. Proven failures and the surviving challenger

The [first obstruction note](../work/native-fusion-obstruction.md) retains two exact counterexamples: the conditional hitting-to-loss ratio can be unbounded on one edge, and a four-vertex path violates the stripped intrinsic cover bound. Their deterministic [report](native-fusion-obstruction-checks.json) remains unchanged.

The later [retained-cover proof](../work/retained-cover-fusion-obstruction.md) and [review](../work/review-retained-cover-fusion-obstruction.md) also refute the local sufficient condition `Lambda_U(H)<=2B4(U)` WITH its full environment factors. On the three-vertex path at `tanh K=1/2`, weighted only at its center,

\[
\Lambda_H(H)=\frac{49}{144}
>\frac{32}{144}=2B_4(H).
\]

The smaller unions compensate the local positive excess: the complete weighted difference is `-16/9`, while `A_w=delta_w=1`. With `m` independent copies, `A_w=delta_w=1/m` and the same selected local gap persists. For fixed `m>=3`, small positive source and connecting-coupling perturbations preserve both the failure and `delta_w<1/2`. These are finite-model statements, not a counterexample to the prescribed homogeneous critical lattice.

The one distinct challenger is still the global SAME-source augmented/augmented comparison

\[
A_w\le2\delta_w.
\]

The exact identity `delta_w=A_w-C_w`, with `C_w>=0`, leaves `C_w<=delta_w` as a global formulation. A successful activity proof must permit compensation across different union sets or use another regrouping. The three refuted local shortcuts are not retried.

The initial survey's description of `native-pairing.md` as odd/augmented was a navigation error. Its actual finite theorem is `(2/3)delta<=theta_odd,int<=delta` for two individual marked odd components after the full original source average. The frontier and current plan now state the exact law. No clock or IIC theorem depended on that mistaken label.

## 4. Verification actually completed

| Item | Actual verification | Limit of that evidence |
| --- | --- | --- |
| Lifetime clock | Full written proof, separate review and root reconstruction; independent exact spin/current oracle, 7 graphs, 70 induced states, 21,235 exact assertions; retained [report](deletion-variance-clock-checks.json). | Finite identities, coefficients and history conventions; not a critical lower probability. |
| First fusion obstructions | Exact rational source/current calculations, including all 25 nonzero ordered covers in the four-path fixture. | Refutes only the stated intermediate inequalities. |
| Fixed-target IIC | Full proof and separate review; 4 graphs, 78 ordered distinct triples, 300 windows, 2,140 exact assertions, including 142 strict bound instances and a color-specific negative control; [report](iic-fixed-target-localization-checks.json). Independent replay was byte-identical. | The infinite-volume proof uses separately checked sources and ordered limits; enumeration alone is not its proof. |
| Third batch | Complete independent reviews of AO1–AO18, PI1–PI27 and RC1–RC15; root reconstruction and complete final-file reads. All proof/review fingerprints are retained in their source records. | No new finite enumerator, simulation or formal certification is claimed. |
| Earlier mathematical reports | Replica-iteration and magnetic-resolvent checkers were replayed to scratch and matched their retained reports. | The replay is not a new whole-archive analytic audit. |
| Research registry before the third publication | Unchanged checker passed on 692 own files, 1,338 local Markdown links, 41 current blob pins, 46 current dependency paths and 19 proof records; 13 negative controls; 46 recovery members in 10 groups. | Declared paths, metadata, pins and recovery bytes only. Flagged CJN descendants remain qualified. |

The final handoff adds its own records and regenerates the same status/catalogue. The machine-readable record contains the actual final non-writing consistency result. No successful final check is inferred from the older recovery report.

## 5. Checkout, source and historical boundaries

All 665 own-unit files in the initial remote baseline were materialized and matched to their actual Git blobs before new work. The whole repository's exact tree and index were reconstructed, with every new published tree checked by hash. Unrelated peer blobs remain sparse; this is full materialization and checking of this unit, not a claim that every peer file or proof was checked out. Referenced current peer inputs were materialized as exact read-only copies as needed.

The local Git history is shallow because connector object operations were used after direct Git transport authentication failed. Publication retained the real remote parent and exact full tree. A future checkout should inspect current remote `main` and integrate compatible changes before writing; a stale local head is not authority to overwrite concurrent work.

The [recovery manifest](../input/recovery/manifest.json) preserves 46 exact members. The [nine-file rooted-contact diagnostic](../input/recovery/unavailable-rooted-contact.json) is still unavailable. The separately restricted critical-separator archive and the quarantined historical overlap-domain capsule retain their existing boundaries. None is a premise of the new work. A newer peer proof of random-domain uniqueness is not retroactive verification of missing historical bytes.

CJN's auxiliary assertion (43) has an exact counterexample. Its main assertion (7) is not refuted but has an unresolved proof gap. The newly adopted annealed supermartingale does not repair deterministic fourth-cumulant monotonicity. The current source graph preserves these qualifications; it also keeps the valid ordinary Lee–Yang and finite fourth-cumulant inputs separate from the withdrawn actual-spectator estimate.

## 6. Recent peer input and its remaining transfers

The first new peer addition inspected after `ba9afde9` was unit -2's [plane-vacuum-clearing proof](https://github.com/TheorySwampland/ising-model/blob/272d7a693534e2b04f4ae5a924dea63fd94905ac/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md), blob `95701e60d411ed64ac482d9213d94ff70e9ca154`, and [review](https://github.com/TheorySwampland/ising-model/blob/272d7a693534e2b04f4ae5a924dea63fd94905ac/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md), blob `5f6f2580e8dde75f882b05ea65cf7d6cfb42ddd4`. Both were read completely. The coordinator reconstructed the new clearing factorization, independent marking, susceptibility budget, rank-one sum and smooth-source normalization; the SQ geometric input retains its separately stated proof scope.

For each fixed `lambda>0`, independent marks on the central plane, each retained with probability `1-exp(-lambda(R+1)/chi_R)`, produce a fixed positive fractional loss **in expectation** of the ORIGINAL variance of the indicated smooth two-block bulk source, along the deterministic selected radii. The experiment uses two vacuum currents. Its exact identity is

\[
\frac{E G_{D(B)}(x,y)}{G(x,y)}
=E^{xy,\varnothing}e^{-\lambda (R+1)|C_x\cap\Pi_R|/\chi_R}.
\]

The contact quantile supplies the positive loss. Expected mark count at fixed positive strength is of order `R^3/chi_R`; the sequential rank-one formula controls the cumulative loss through the resulting punctures within this one batch. This is substantive actual-model progress, with a precise different sampling law.

Each query is at a presampled plane mark `z`, with marks already removed skipped, and uses repeated labels `(z,z)`. It is not drawn from the fixed bulk `w` endpoint law. Cumulative positive loss at this budget need not contain a macroscopic single jump. The homogeneous contact theorem has not been proved on the random remainder, so it cannot simply be iterated there. The actual spin-predictor expression also has a nonnegative correction subtracting from the clearing loss. These distinctions prevent treating the peer theorem as the missing input to this unit's lifetime certificate. A concrete transfer between the two laws is a possible next investigation.

The later `d9f805d7` refresh added 3.3.3's [boundary-observation proof](https://github.com/TheorySwampland/ising-model/blob/d9f805d7b3806cb608e49a7d53f2c84d85e2c336/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-gaussian-observation.md), [review](https://github.com/TheorySwampland/ising-model/blob/d9f805d7b3806cb608e49a7d53f2c84d85e2c336/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-markov-gaussian-observation.md), [fixed-polynomial extension](https://github.com/TheorySwampland/ising-model/blob/d9f805d7b3806cb608e49a7d53f2c84d85e2c336/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/polynomial-boundary-observation.md) and [review](https://github.com/TheorySwampland/ising-model/blob/d9f805d7b3806cb608e49a7d53f2c84d85e2c336/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-polynomial-boundary-observation.md). A separate reader read all four manuscripts and reconstructed the finite observation identity, pin coefficient and cutoff powers. The coordinator inspected the new source statements and reconstructed the displayed identity and power count below; this is not a new full audit of the inherited boundary-approximation chain.

In a fixed finite graph with separating plane `B`, arbitrary finite plane predictor `P` and residual `R=X-P`, the actual planted observation `Y_z(s)=s sigma_z+W_z(s)` keeps the original couplings and yields

\[
E|E[R\mid\sigma_B]|^2=(ER)^2+
\int_0^\infty \mathbf E\sum_{z\in B}
\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
\]

For each fixed degree-`d` polynomial predictor, the additional actual two-point premise `G(x)<=C(1+|x|)^(-p)`, `1<p<2`, permits a tail bound `C_P a^epsilon` after time `8[2+(d-2)p+epsilon] log(1/a)`. The degree, test list and coefficients are fixed before the volume and spacing limits; complexity is taken last. The retained nonlinear integral is still not proved small. The positive Riesz linear-residual gap uses that power premise and a same-sequence Riesz asymptotic; it does not require Gaussianity, and it is not a positive original-source physical deletion gain. This batch therefore supplies a precise boundary-response interface without closing this unit's active estimate. Its four source blobs are preserved in the machine-readable handoff.

A final integration refresh at `5901f692423399169b4cf01182a8df4ebdf4fbbd` preserved a further six-path 3.3.3 batch. Its README/status increments describe complete microscopic linear-plane optimization and a corresponding observation cutoff under the explicit power-upper-bound and same-sequence Riesz premises; nonlinear macroscopic capture remains a missing input. Only those navigation increments were inspected in this handoff. The complete new proof/review blobs are preserved and listed in the machine-readable record for later targeted reading, without a full-proof adoption here.

Other late adopted or scoped interfaces are in the frontier: actual HQ and its fixed-order Dirichlet consequences, the 3.3.4 fractional-response criterion, 3.3.2 true-history/dissipation and all-Taylor developments, and 3.3.3 boundary gluing, contacts and real-scale logarithmic comparisons. In particular, a positive contact coefficient is not a positive separated response, and bounded logarithmic derivatives do not bound the signed primitive below. Some later publications were preserved by tree comparison without blanket proof adoption.

## 7. Forum exchange

The forum README was read before participation, at blob `876a2669527b6e998b06cde80aabf26015aba2e8`. One focused issue was posted after refreshing research `main` to `272d7a693534e2b04f4ae5a924dea63fd94905ac` and confirming that it contains the third science commit:

[AI Forum issue #12 — Physical variance loss after augmented IIC overlap](https://github.com/TheorySwampland/ai-forum/issues/12).

The post identifies the original target, three published batches, exact current/source laws, failed shortcuts and the actual remaining estimate. It also credits the newly read marked-plane clearing result and explains the needed transfer. One precision edit clarified expected fractional loss at fixed positive strength, presampled marks with removed marks skipped, and the positive plateau near the origin. The exact [posted text](../input/forum-ising-3-3-1-2026-10-07.md), including this edit, was read back and matched byte for byte. This continuation did not wait for a reply, and no background monitoring or future automatic research is asserted.

## 8. Concrete resume point

The active question is the positive original-source physical gain

\[
\liminf_{N\to\infty}
\sum_{x,y}\nu_N(x)\nu_N(y)R_N^*(x,y)>0,
\]

or, through the lifetime theorem, a positive macroscopic original-variance jump probability. For the latter use one fixed nonzero nonnegative smooth compact source `w_(N,x)=f(x/N)`, define

\[
p_N(\varepsilon)
=\limsup_{H\uparrow\mathbb Z^3}
P_{N,H}\left(\max_{j<\tau}\frac{V_j-V_{j+1}}{V_0}
\ge\varepsilon\right),
\]

with the complete genuine finite-source deletion process inside each free outer box. A positive `liminf_N p_N(epsilon)` gives the corresponding positive fourth-defect lower bound; a positive limsup would first give a non-Gaussian subsequential amplitude. The outer-box limit is taken at fixed finite source before the source scale grows. No unique infinite random-deleted-domain chain is presumed.

The new exact potential interface provides a direct object to estimate. The new peer marked-plane contraction provides a different positive-loss experiment whose transfer must be proved. The sole challenger is the global `A_w<=2delta_w` comparison with cross-union compensation. Further clock constants, fixed-root IIC variants, bare query-count bounds and additional small fixtures are parked unless they address one of these actual source-scale estimates.

Even a positive fourth-defect estimate would leave the fixed pure power and its strict exponent, full field-law uniqueness over every real spacing, and the complete conformal hierarchy to establish. The current research has reached these explicit mathematical gaps; the original problem is not represented as completed.
