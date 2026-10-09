# Boundary-screening handoff

Ising **3.3.7**, batch **010**. Author: \(\mathtt{boundary\_screening010}\). Research and freeze date: **2026-10-09 UTC**.

## Result and exact scope

The branch produced a new conditional bridge for the original critical nearest-neighbor free Ising state. Assume the exact full-real-mesh bulk covariance limit
\[
 E[\Phi_a(f)\Phi_a(g)]\to
 \iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy,
 \quad c>0,\quad \tfrac12<\Delta<1,
\]
for every real compact smooth pair, with the unchanged normalization in the problem. Then:

1. **BS1, equations BS7--BS8:** the original rescaled two-point kernel converges for every moving off-origin lattice site, locally uniformly away from the origin. No independent directional asymptotic is assumed.
2. **BS3, equations BS18--BS19:** every fixed real Schwartz plane covariance and every mixed bulk--plane covariance converges to the restriction of the same Riesz kernel. Arbitrary integer plane heights with the correct scaled limit are allowed.
3. **BS24:** for the actual lattice plane trace \(T_{a,r}(h)\) and any fixed nonnegative unit-mass normal mollifier,
   \[
   \limsup_{a\downarrow0}
   \|T_{a,r}(h)-\Phi_a(\eta_\epsilon(\,\cdot-r)\otimes h)\|_2^2
   \le\frac{2\pi}{1-\Delta}\|h\|_2^2
       \epsilon^{2-2\Delta}
       \int |u|^{2-2\Delta}\eta(u)\,du.
   \]
   The order is the lattice limit first, then \(\epsilon\downarrow0\). No rate in \(a\) or arbitrary joint \(\epsilon(a)\) statement is claimed.
4. **BS4, equations BS27--BS30:** if bulk field convergence also holds, the plane trace exists on the limiting bulk probability space as an \(L^2\) normal-mollification limit. The original lattice bulk/plane vectors converge jointly, with every fixed Schwartz mixed moment. A Gaussian bulk branch automatically gives the joint Gaussian trace.

This removes the separately stated plane/directional covariance hypothesis from the inherited explicit-decoder calculation in plane-rank Section 8, conditional on the bulk two-point limit itself. It does not solve that bulk limit.

It also does not give the upper bound for the optimal microscopic linear projection \(L_a\), or uniform approximation of \(E[U_a\mid\hbox{all microscopic plane spins}]\) by fixed continuous functions of finitely many macroscopic trace coordinates. Hence it does not pass conditional independence or prove non-Gaussianity.

## Candidate and contribution record

- The coordinator's initial Bessel/exponential-mixture seed reproduces the old positive Gaussian trace residual. The author first identified that duplication by reading the complete old plane-rank manuscript and complete independent review. No new Bessel, rank, Gaussian Markov or infinite-rate realization theorem is claimed here.
- After this negative comparison, the author independently formed the bulk-to-pointwise-to-trace transfer. The coordinator requested careful treatment of MMS direction, integer rounding and limit quantifiers but supplied no proof of this transfer. The author supplied the coordinate-box squeezing, diagonal zero-coordinate moves, full real-mesh pointwise conclusion, surface diagonal estimate and normal \(L^2\) modulus.
- The all-scale power envelope under bounded full pure-power bulk second moments was already present in the pinned peer boundary-information text, with credit there to an older exponent-obstruction argument. It is inherited. That peer explicitly retained its equation (18), the locally uniform directional asymptotic, as a separate hypothesis. The new BS1 pays that equation under bulk covariance convergence.
- The Gaussian current pairing moment bound is classical. The manuscript includes a short switching recovery and uses absolute coefficient envelopes for signed sources. No signed-variance Gaussian bound is asserted.
- The old point-decoder constant \([2^{-2\Delta}-(1-\Delta)]R^{-2\Delta}\) is quoted only as an already reviewed consequence whose covariance assumptions are now paid by BS1/BS3.
- The deletion branch communicated a finite cubic-graph nonlinear boundary channel and a six-neighbor local odd-Walsh lower bound. These are potentially useful native illustrations, but neither is used as a mathematical premise here and no independent review of them is claimed by this author.

The field-theory distinction is sharp: the limiting spin trace is now identified under the bulk hypothesis; the complete boundary state which mediates the microscopic local interaction is still not identified with that trace.

## Frozen proof identity

The complete initial body was read back. The subsequent complete deltas added the contact-measure clarification, the second-moment uniform-integrability explanation and the polynomial decoder-tail estimate. These deltas were read in full before freeze. The final exact file is:

| File | Bytes | LF | SHA256 | Computed Git blob |
| --- | ---: | ---: | --- | --- |
| work/boundary-screening.md | 28267 | 359 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |

This is author version 1, frozen before independent review. The SHA above names exact UTF-8 bytes; the Git blob was recomputed with the ordinary Git header. It is not a claim that the file has already been published. This handoff has a separate identity to be recorded by the coordinator.

## Actual input read and identity

The following local files were completely read, except where a more limited scope is explicitly stated below. Paths are relative to the unit unless prefixed by repo/.

| Input | Bytes | LF | SHA256 | Computed Git blob |
| --- | ---: | ---: | --- | --- |
| repo/AGENTS.md | 998 | 31 | 800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43 | 7420ad91d0284bae8b03d6ade14b414c04de92a6 |
| ENTRY.md | 5979 | 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 | 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 | 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| output/plane-rank.md | 20427 | 325 | 48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44 | 4d54bc88620c9ebbe0c6eba40e25a2620169cbd4 |
| msg/plane-projection-review.md | 21097 | 373 | 5cbc0a9fea6b15d1a48f83ac9b51a23ef99c885eb83dde71ef524679a75ab097 | 5086ba8f706a4bd0a88da039ca9d9be0dc91bad3 |
| work/information-flow.md | 12473 | 159 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |

The repository guide identity is the actual local body read; it has an extra LF relative to some earlier remote guide records. No repository guide was modified. The coordinator's separate pinned remote intake should retain its own actual identity rather than silently equating these byte strings. AGENTS2 was not opened.

## Primary source scope

**M. Aizenman and H. Duminil-Copin,** *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [official arXiv HTML v4](https://arxiv.org/html/1912.07973v4), version **2021-06-17**.

- Freshly read the complete Section 5.1, renderer lines 651--679, including the general MMS inequality (5.2), coordinate and diagonal reflection classes, Proposition 5.1 and consequences (5.3)--(5.4). The setup immediately preceding the section expressly makes the reflection-positive tools dimension-independent and includes Ising. Tool references from this author's retrieval: turn350view0, turn350view1, turn351view0; these identify source views, not newly saved whole-paper hashes.
- Equation (6.44) and its attribution paragraph at renderer lines 1215--1219 were freshly read for the dimension-independent upper Wick inequality. Reference turn361view0. Its four-dimensional refinement is not adopted.
- Section 5.3's spectral representation and Fourier monotonicity statements, including (5.16)--(5.22) and the proof of Proposition 5.4, were inspected while forming a possible next step. They are not premises of the frozen trace proof. No complete Appendix A.3 audit was performed in this branch.
- The old historical MMS proof and the whole ADC paper were not freshly independently audited. The imported classical finite reflection inequality and current pairing inequality are distinguished from the new transfer proof, which is given in full.

The first primary search also retrieved the authors' older PDF at [20194dising.pdf](https://www.unige.ch/~duminil/publi/20194dising.pdf), whose section numbering differs. It was only an orientation result. The actual proof citation and read are the fixed arXiv v4 above; no theorem was cited using the older numbering.

## Pinned peer comparison

All three fetched peer texts are pinned to commit
\(\mathtt{c9944366f9ac6b5638989af62821d8ec0cfbe0e9}\).
Their returned Git identities were recomputed from the entire fetched bytes and matched. Full retrieval is not described as full proof reading.

| Peer file | Bytes | LF | SHA256 | Git blob | Actual reading and use |
| --- | ---: | ---: | --- | --- | --- |
| -2/msg/boundary-information.md | 31211 | 371 | 2d7a62808f25a557cf3ae8b523af41afb643c1750a3237bb4de849666dba62e2 | 8c159fd890cad8aa652a41673d145e54c2963009 | Lines 1--110 and 190--330 were read without truncation; all matching trace/MMS lines were also inspected. Opening upper-envelope proof is prior art; (18) remains separate there; (23)--(28a) distinguish decoder and saturation. Its broader posterior theorems were not adopted. |
| 3.3.2/work/conditional-boundary-projection-continuity.md | 17943 | 264 | 6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b | 6502f046c222f34dda3718408c8605705b318bc5 | Lines 1--135, through CP10, read without truncation. Its CP6/CP7 criterion describes the surviving gap, not a new theorem adopted to prove BS1--BS4. |
| 3.3.3/work/full-plane-hilbert-reconstruction.md | 47250 | 650 | ff5d1f92f64200457b0783b7a55af4c90febec2d8f80ce6265eec86fa08d6f04 | a84a78414aac3d7feddc5125631ea4afad59d1ac | Retrieved in full; the first long display was visibly truncated. Only its opening scope and displayed portions were inspected for orientation. No complete reading or new adoption of this reconstruction is claimed. The trace proof does not depend on it. |

The exact fetched peer bodies and metadata are retained at the temporary checkpoint
/tmp/ising337-boundary010-peer-capture.json for any subsequent targeted review. Immutable links remain in the proof manuscript and the prior plane-rank bibliography. All peer work was read only.

Searches within the GitHub connector for “trace MMS”, “plane projection Fourier”, and then “trace” and “MMS” returned no indexed results. These are recorded as empty search results, not evidence that the repository contains no prior theorem. The novelty comparison is limited to the actual files and ranges above.

## Failure and verification record

1. **Stopped duplicate.** The initial Bessel/continuous-rate boundary-screening argument was already present in the unit and its cited peers. It was not rerun or republished as new mathematics.
2. **Stopped insufficient inference.** A pointwise power domination by itself need not identify a zero-measure surface from a bulk distributional limit. The new argument uses the exact diagonal MMS move to pay this; it does not state generic distributional restriction continuity.
3. **Still unproved.** The operator supremum defining optimal microscopic plane prediction cannot be interchanged with the lattice limit using only convergence of each fixed smooth coefficient. The possible Fourier route is not part of the frozen theorem.
4. **Still unproved.** Joint Gaussian bulk/trace convergence does not imply conditional-independence closure or nonlinear microscopic boundary sufficiency.
5. **Editing failure.** The first complete apply-patch call failed at JavaScript parsing because inline backticks appeared in a raw template literal. No file was written by that failed call. The same proof was then written successfully with the literal corrected; this was a transport/editing issue, not a mathematical failed test.

There were **zero mathematical checker runs**, zero old-checker reruns, and no simulation. The metadata command used the required uv/Python runtime and computed UTF-8 lengths and hashes only. All mathematical verification here is the author's analytic reconstruction. Independent nonauthor review is requested for BS3--BS8, the displacement-measure identification, zero-coordinate squeezing, the \(2\Delta<2\) surface row estimate, normal smoothing constant and moment passage.

Only work/boundary-screening.md, this handoff and a temporary peer capture were created. No shared README, source index, manifest, report, other unit, Git ref or Forum message was changed by this branch.

## Next focused step

After the independent trace review, investigate whether tangential spectral decomposition and the nearest-neighbor Fourier monotonicity give continuity of the **optimal microscopic linear** plane projection for a fixed smooth bulk source. This would be a separate stronger result with a new proof and source scope. Even success would leave the nonlinear boundary sufficiency condition. It must not silently be treated as a consequence of the frozen trace theorem.
