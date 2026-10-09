# RS independent-review handoff

Unit **Ising 3.3.7**, batch **009**. Date **2026-10-09 UTC**.
Reviewer **iic_capacity009**. Reviewed author **radial_spatial009**.
Disposition: **PASS; no author revision requested; zero mathematical checker executions during review**.

The complete review is [work/review-radial-spatial.md](../work/review-radial-spatial.md). It contains the independently reconstructed path-response proof, all constants and limiting arguments, full input identities, checker audit, primary-source reading scope and the precise remaining gap. This handoff does not replace that proof review.

## 1. Review identity and independence

| Review artifact | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| work/review-radial-spatial.md | 25869 | 207 / 0 | a6a351ea869d2a5205607af58ee21884e7debe06343d639c03a9c627761390ed | c66bff1eb983f7825c8355b295826c6cba74021f |

The work review was frozen at **2026-10-09T10:59:51.917846+00:00**. Its external metadata are saved at /tmp/iic009-rs-review-work-freeze.json. This handoff's own identity is to be bound externally, avoiding a recursive self-hash.

I contributed no RS candidate, derivation, proof, checker or source selection before receiving the frozen packet. My own IC manuscript had already been frozen. Root identified the review targets; I then read the packet and reconstructed the proof. The root/GW and author/RS contribution relationships are disclosed in the source files and do not count as nonparticipant reviews. No author artifact was changed.

## 2. Exact reviewed author packet

| Artifact | Bytes | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| work/radial-spatial.md | 37958 | c1d52f24d2a3f7e09fd8993e26b83917dffd233f4f0db3198405c76bf493eaac | d52e597df149f0aa0e33a60291e50f4cb4972c73 |
| msg/radial-spatial.md | 20904 | 4110e4ed117f57893759517f152970865e7b4a1ad7516aa9b9d210262654d407 | 7b2798ce7c3358649c3e188cff19287777c876e3 |
| check/radial_spatial.py | 19720 | 1cf3eab463999f077455e14f198a07156a35ba12a48b765bc743ac85040594bb | 5f9867d1e562aa50c51a5a6591c78fd9109e9c41 |
| check/radial_spatial.json | 12381 | 05b9a45919d9016543e023e2c990faafd75c9de81390a659397ed7bafb3a213d | a1eb7e55b46063e9441870dde7f96b42d512f0d0 |

The complete proof has 629 LF lines and labels RS1–RS46. The complete handoff has 265 LF lines, checker 435, output 516; all have zero CR bytes. Every file was read fully. The packet agrees exactly with /tmp/ising337-radial-spatial009-freeze.json and was checked unchanged when the review froze.

The metadata-only independent check at **2026-10-09T10:56:40.513922+00:00** is saved in /tmp/iic009-rs-review-input-identities.json. It checks bytes, SHA-256, Git blob identities and the source identity/count metadata recorded in the JSON. It executes no model calculation.

## 3. Principal independently checked points

The finite FK proof includes all nonnegative inhomogeneous external fields through a fixed positive ghost. The nonghost even-parity event is increasing, including odd source degree when a ghost is present. The cluster lattice condition and the Boolean-cube association induction have complete proofs in the manuscript. The edge derivative has the exact factor \(2/p_e\).

The endpoint and path constraints are distinct. An infinite added \(xy\) coupling changes the mean by \(D_{xy}/(1+G_{xy})\). Increasing all path couplings first proves that the path constraint has at least this effect. FK conditioning on all those path edges being open equals that path-constrained spin law. Association with the increasing function sum of path edges minus their product then gives the response sum bound. Together with the product of \(\tanh J_e\) lower probabilities, this gives RS25 with its factor two and coth costs.

The Schur count was checked independently. The unordered interaction contributes half the oriented walk sum; the path estimate contributes two; a fixed unordered lattice edge has step incidence at most \(2\ell6^{\ell-1}\). The resulting budget is precisely
\[
 \delta=2\kappa[(1-r)^{-2}-1],\qquad
 \theta=\kappa+\delta,\qquad
 r=\frac{6\kappa}{t\tanh\kappa}<1 .
\]
Every finite graph keeps diagonal \(q=t+6\beta\), including boundary sites. Infinite walk sums are taken at a fixed finite graph with finitely many distinct pair parameters; their response cost is summable under the displayed stronger condition. No infinite-volume derivative or infinite-range state-selection theorem is inserted.

The magnetic upper bound is an actual positive-field argument. Gaussian integration gives mean \(\Sigma_Hh+T_H\varepsilon\) and sign field \(T_Hh\). The coupling comparison is applied with that field fixed. Row sums and original Ising field monotonicity give the bound by \(h/t+\sqrt{q/t}\,m_{\rm I}^+(\theta,h\sqrt{q/t})\). RP provides the actual thermodynamic state and its subsequent field limit. Original critical continuity permits equality \(\theta=\beta_c\). The positivity interval follows from RP's rescaling of the a priori measure, rather than an unjustified monotonicity of the physical magnetization's magnitude.

Exact inversion on \(\beta_-(t)\), monotonicity of \(x/\tanh x\), and monotonicity of \(F\) prove \(\theta\le\beta_c\) for every real \(t>a_c\). The RP lower comparison gives the other endpoint. Thus the explicit \(O(t^{-1})\) magnetic window passes.

Spatial covariance passes by monotone convergence of nonnegative killed-resolvent and original free Ising entries. At infinite volume \(P\) has mass one. For finite nonnegative sources the transformed source converges in \(\ell^1\); only then does Jensen and translation invariance remove \(P\) from the even-moment bound. RP moment bounds extend the result to all nonnegative \(\ell^1\) sources. The variance factor in RS13 is exactly \(1+(6\beta+1)/t\). The entire MGF follows from even moments and symmetry, not by differentiating a modulus estimate.

## 4. Ancestors and source-reading scopes

The following complete files were freshly read for this review and independently hashed:

| File | Bytes | SHA-256 |
|---|---:|---|
| work/gaussian-wells.md | 26363 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f |
| msg/review-gaussian-wells.md | 29908 | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e |
| work/radial-phase.md | 42063 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 |
| msg/review-radial-phase.md | 31320 | 29e76b3d6ec994a96cedc3b4354726266fa789f1d7131e746ab81c9e34a867be |

The long GW display during initial preparation was truncated. Both files were then read in full contiguous bounded ranges; the complete-read statement does not rest on the truncated output. The first inventory also guessed two nonexistent radial-pressure names, corrected through the file inventory to radial-phase. These retrieval imperfections changed no mathematical input.

The actually used ancestor arguments are the full noncompact upper and lower Wells comparisons, the exact Gaussian integration, the complete finite repeated-label current pairing argument, the RP retained-diagonal moment/state construction and its magnetic positivity interval. Unrelated endpoint and infrared statements were read as part of the full files but are not new premises for the routed proof.

Fresh primary-source reading:

1. **FKG**, CMP 22 (1971), 89–103. Primary scan: <https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf>. Complete Proposition 1, lemma and proof, printed pp. 90–93; complete random-cluster application, printed pp. 100–102, including (3.29)–(3.33). Fifteen-page scan. Tool records turn309view0, turn310view0, turn314view0; text ranges include 75–224 and 464–576. These were text-extraction reads; no screenshot or image inspection is claimed. The ghost and response identities were checked directly in RS.
2. **ADCS**, arXiv:1311.1937v3, 29 June 2014. Primary: <https://arxiv.org/pdf/1311.1937v3>. Definitions (1.1)–(1.4), C1–C4, critical convention, Theorem 1.2 and Corollaries 1.4–1.5, with the nearest-neighbor/transience specialization. Records turn309view1, turn310view1, turn314view1; text ranges 48–177 and 246–465. This matches the original three-dimensional model and its plus-field limit. It is not a new audit of the entire historical current proof.

Duminil-Copin–Tassion's strictly subcritical susceptibility theorem is inherited at the precise scope already identified in the complete GW proof/review; no fresh full source read is claimed. It is needed only for the optional strictly subcritical summation in RS41. The principal finite and critical comparison uses no susceptibility bound. Earlier FSS/MSW/GC/RE source chains likewise retain their previously audited scopes; their checkers were not repeated.

The root guide and complete own ENTRY, input/problem and input/README were already fully read at intake. AGENTS2 was not read. No other unit was read for this independent RS review. No git/forum action, report/README change or author-file modification occurred.

## 5. Execution history and finite-check interpretation

The complete checker/output audit confirms one saved new author run:

| Item | Recorded value |
|---|---|
| Start | 2026-10-09T10:48:43.147988+00:00 |
| End | 2026-10-09T10:48:43.411903+00:00 |
| Runtime | Python 3.12.14 |
| Arithmetic | Integer weights and fractions.Fraction |
| Status | PASS |
| Assertions | 18855 |
| Review executions of mathematical checkers | 0 |

The source enumerates Ising and FK weights independently, includes zero/sparse/positive fields and every parity set, and separately tests actual cubic walk counts. Source loops account for 192 parity identities, 936 edge derivatives, 84 paths, 1680 source/path instances per response identity and 2218 oriented walks. The fixed-source saved identity matches the actual code. No recorded failure, resumed stage or dependency substitution occurs in this RS run.

The checks calibrate finite identities, constants and formal window algebra. They do not certify FKG in all finite dimensions, all-order moments or any thermodynamic assertion. The analytic proof audit supplies those conclusions. No remaining concrete discrepancy justified another mathematical execution.

## 6. Disposition and remaining work

**PASS for the unchanged exact author packet.** No correction request, alternative proof supplied to the author during derivation, or unresolved review issue is being hidden.

The result proves an explicit \(O(t^{-1})\) window for the actual magnetic boundary and useful spatial/source comparisons. The lower comparison curve is demagnetized and need not be critical. The upper moment bound permits vanishing radial variance relative to original critical variance on growing sources. Monomial inequalities do not give a connected fourth-cumulant lower bound by subtraction.

Uniform original-Ising thermal-response control over the shrinking interval remains a concrete next requirement. The full original target—fixed pure-power normalization, all-real-mesh law and Schwartz mixed moments, original non-Gaussianity, complete OS/clustering, off-diagonal regularity and Möbius covariance—remains open.

Root's separate RT row-norm-tilt manuscript was received only as a subsequent frozen review assignment. No RT claim was used in deciding this RS verdict. The reviewer can now proceed to that independent task.
