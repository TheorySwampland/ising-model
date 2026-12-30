# Remote main audit — Ising 3.3.7, batch 015

## Snapshot and method

The read-only starting snapshot is remote `main` commit
[`93a401730c0d8262bf7eeeee05d8dd5cc145657a`](https://github.com/TheorySwampland/ising-model/commit/93a401730c0d8262bf7eeeee05d8dd5cc145657a), dated 2026-10-12 12:15:19 UTC.
The root tree is `65e3a6ea8c8bebf554b9744fc1df816fa746a847`;
the research tree is `3ba62a4e3f738583b9be4f1e675652433c616701`.
The existing Ising 3.3.7 subtree is
`9b1f06e0e27d17d958ede7993356122f1b10a198`, with 332 blobs and five directories in the complete, untruncated recursive response.

Fourteen existing research units were located and read, with work divided as follows.
Root read the exact problem, own entry/input/index, batch 014 and its handoff/receipt, and the owned source bodies needed for continuation.
`audit_geometry` read the base, -2, -3 and -defect unit;
`audit_response` read 3.3.1, 3.3.2, 3.3.3 and 3.3.5;
`audit_scale` read 3.3.4, 3.3.6, 3.3.8, 3.3.9 and 3.3.10.
The detailed reading scopes distinguish an index/status audit, reading a selected proof body, and a complete independent proof review. These are not interchangeable.

Every unit has equal standing. A numerical unit suffix, a recent commit, an author's PASS label, and apparent relevance confer no mathematical authority. Adoption depends on the actual law, hypotheses, proof, source and read scope. This audit does not certify every historical proof in the repository. No peer, shared-guide or original-input file is changed.

All relative links below are to sibling units at the repository snapshot. The source identity is fixed by the snapshot, even if the rendered link is later opened on a moving branch.

## Exact original target

The original input is [problem.md](problem.md), blob
`30a1064c0386821a8a3653fa52eb0e8791b92a76`, read completely.

The requested theorem concerns exactly the infinite-volume free critical zero-field unit nearest-neighbor Ising state on \(\mathbb Z^3\). It asks for existential fixed \(c>0\) and \(\Delta\in(1/2,1)\) such that
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_x \sigma_x f(ax)
\]
converges through every real \(a\downarrow0\), without selecting a subsequence, in \(\mathcal S'(\mathbb R^3)\) and in every real-Schwartz mixed moment.
Its limit must be non-Gaussian, satisfy the full scalar OS requirements including clustering, have smooth separated correlation functions with \(S_2(x,y)=|x-y|^{-2\Delta}\), and transform covariantly under every finite-image Möbius transformation, including special conformal transformations.

A susceptibility-normalized tangent, a Gaussian-or-zero limit at classical normalization, a conditional theorem assuming H2, a positive sign without a positive normalized floor, and similarity covariance alone do not settle this joint proposition. Strict refutation would require incompatibility of this same specified proposition with proved facts of the original model.

## Unit audit

### Base unit

Path: `research/critical-3d-ising-conformal-limit`.

README blob `f800684940a8d7b7dec3a265d9490353bcacffe3`;
status blob `47527ef89da61ebafb61ac5aa8d2ebc2e842a565`.
The recorded state is paused as of 2026-10-02.

The audited package constructs nonzero susceptibility-normalized Euclidean tangents, all fixed Schwartz moments, selected contact-free tangents, affine reflection positivity and clustering. General tangents have a contact Gaussian-white-noise decomposition and analytic separated correlations.
Its susceptibility-ratio characterization distinguishes a Coulomb Gaussian tangent from a white Gaussian tangent.

The normalization is not yet the original fixed power. Scale-flow uniqueness, a non-Gaussian floor and special conformal covariance remain open. The old necessary endpoint \(\Delta\le3/4\) must be read with the stricter endpoint exclusion below.

### Unit -2

Path: `research/critical-3d-ising-conformal-limit-2`.

README `1552c8cb0d63e17c1bc7f8ef92320e13cf34a188`;
status `e1b24161794976b857dc94eba9ab78d1aff7f92e`;
tangent-adoption review `22852470d0b85755180d10cb598739565c4a1f0f`.

The adopted tangent results cover actual susceptibility or positive-smear normalized tangents, Euclidean invariance, separated analyticity at every order and affine reflection positivity.
At the endpoint, a bound \(G(ne_1)\le C n^{-3/2}\) makes every convergent subsequence with a deterministic positive scalar normalization have a Gaussian limit, possibly zero. Tightness alone does not select one covariance kernel. In combination with its stated inputs this narrows the original non-Gaussian target to the necessary range
\[
\tfrac12<\Delta<\tfrac34.
\]
This is a necessary restriction, not a selected exponent.

The native marked odd-component quantity is comparable to the fourth deficit,
\(2\delta/3\le\theta\le\delta\), but has no positive critical floor.
The plane-clearing note `msg/plane-clearing-covariance-flow.md`,
blob `b3a403900caa68a4424fabf44e63fd845711e4ca`, keeps the actual residual
\(v-f^\mathsf TK^+f\) and the corrected increment
\(\zeta=\Delta f-\Delta K K_{\rm pre}^+f\).
Its finite-ridge window does not control the infinite observation tail. A bare \(\Delta f\) bracket cannot replace this residual.

### Unit -3

Path: `research/critical-3d-ising-conformal-limit-3`.

README `b6f31ead42febf39954c435f840f39335c703f1b`;
status `2d7b41352a8b6f5553c63588815992d4a7c78a1d`.

The selected complete proof bodies
`work/native-momentum-response.md`,
blob `a3c6a10b5f751081fe46129fb742319fb6c7ab23`,
and `work/classical-field-limit.md`,
blob `401ad40f725993d3e8e2463690066c9fb600aef8`,
give a critical momentum/axis residue argument and the all-direction asymptotic
\[
|x|G(x)\longrightarrow A_c\ge0.
\]
At classical \(N^{-5/2}\) normalization the field has a full-real-mesh Gaussian-or-zero law with all moments. The sign \(A_c>0\), which would contradict the requested anomalous exponent, is not proved. Under the additional envelope used in the present batch, \(A_c=0\), so that classical field is zero; it does not supply the target normalization.

The full bulk Gaussian-observation estimate in
`work/energy-observation-response.md`,
blob `05737f48de0574673c3165f1da002d1f03d4451e`,
has a finite precision window and keeps its fourth-deficit cost.
It is not automatically a plane-observation result.
The recorded energy conclusions \(o(r^{-2})\) and \(o(N^4)\) do not identify a nonzero thermal scaling field.

### Defect unit

Path: `research/critical-3d-ising-conformal-limit-defect`.

README `1eb41b0fe1dc9346908403bb459c3a3b664b94e0`;
status `8a7eb1728294f304a62191efcf9888a5d040b00d`.

For zero-field signed couplings dominated in absolute value by the positive background, the signed Gibbs and signed-energy comparisons bound pair-observable covariance by the two original positive crossing pairings.
The straight-line contact construction has \(O(n^{-2})\) covariance and independent Gaussian contact fields; loop estimates retain square and arbitrary-length logarithmic costs. A noncontact scaling tail remains unidentified.

Relevant bodies are
`work/signed-energy-product.md`,
blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`;
`work/wick-increment-comparison.md`,
blob `8adf595f9eb316e9908855e0260afdfddfed08c1`,
with review `c5624f91197540a29925b60f4021c6f42074e220`;
and `work/as-source-law-transfer-boundary.md`,
blob `e92f2b98f8d6cf2de05a04b1e78d604e3487e900`.
The Wick result covers all labelled even Wick remainders and repeated marks; it is not an arbitrary Ursell-sign theorem. Source-law and conditioning costs remain real interfaces.

### Ising 3.3.1

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`.

ENTRY `8c649a9fbaa0ae9f079c4ddfa54f573e785e5b48`; recorded through P65.

The weak-observation comparison in
`work/prediction-at-weak-observation-strength.md`,
blob `8f1cb5023c2bcc1a9d0e70a3c4944c736b231192`,
bounds the actual complete-pool energy under an actual selection-weight bound, a mass gate, and an additional full colored-FK variance parameter.
That variance input is unpaid; sending the observation amplitude to zero does not remove it.

`work/actual-boundary-pairs-near-the-raw-root.md`,
blob `9dd6c07557c1d8ce2e30a3e06b0016d62390c54d`,
bounds the near-root actual external-pair contribution by
\(O(B(2r+1)^3q_R^{1/6})\).
For a fixed selection cap \(B\), after the finite gates are removed, subranges \(r=o(R^{1/18})\) therefore cannot provide the missing positive macroscopic contribution; the original-state infrared bound pays \(q_R\le C/R\). If \(B\) grows, its cost remains in the displayed estimate. The far pair geometry and correct selection weight remain necessary.

Reading scope: ENTRY and both QPE/NB main bodies were read completely. This is not a complete independent review of the unit's history.

### Ising 3.3.2

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2`.

ENTRY `aea1a9a6301a608ac0afa934202f0c0c6b23c6be`; recorded through batch 111.

`work/dss-positivity-and-uniform-gaussian-width-comparison.md`,
blob `cce3b5bb7de1576964dc45c822f072c67309579a`,
uses DSS to show that the zero-field curvature
\(-U_4(a,b,i,j)/2\) is positive semidefinite in the signed probe indices.
It concerns the current-averaged union deletion kernel at fixed source vertices \(a,b\). It is not a statement for every realized hole or every selected record.

At the actual subcritical \(0<\beta<\beta_c\), with \(\chi_\beta<\infty\), the susceptibility-root kernel sums over its second source vertex. It is positive semidefinite and entrywise nonnegative, obeys the re-rooting identity \(Q_\beta(i,j)=Q_\beta(-i,j-i)\), and has the stated difference-set and uniform Gaussian-width comparisons.
Fixed-fraction union/bare/native comparisons retain the same law, temperature and width. The inverse-loss tail remains unpaid.

Reading scope: DG core Sections 1--8 and targeted searches of its full body were used. No whole-manuscript independent review is claimed.

### Ising 3.3.3

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3`.

ENTRY `4504b012fc761f31c9d5f943695c2b1128ed13e9`.

The actual-prefix body
`work/actual-q-prefix-feedback-and-whole-pool-localization.md`,
blob `9c91f8d68b9b7b9ba841ee69d1b69d9853b8a953`,
and continuation report
`output/continuation-actual-q-prefix-feedback-and-whole-pool-localization-2026-10-12.md`,
blob `571b9626a8111b74266bf848df3b3af020b4a033`,
retain positive feedback and terminal terms in the actual natural kernel.
The correct weight is \(Z=jW_E/\lambda\).
The future bound, source-biased exponential moments and stopping-intensity localization control tails conditional on the stated actual law; they do not prove that the kernel has a positive lower bound.

The companion report, `output/continuation-actual-attachment-cost-and-whole-pool-variance-2026-10-12.md`, has blob
`8c865b882e590283d229fbdbde0a9a34352e2bd6`.
It gives finite \(L^q\) and response upper estimates retaining the fourth-deficit-plus-complete-colored-variance parameter. The missing input is a collapse of that actual complete colored variance, a positive response or an adequate attachment-cost bound; no spatial localization floor is supplied.
A Curie–Weiss example blocks a graph-general inference from a vanishing fourth deficit to vanishing complete colored variance; it does not refute the original cubic model.

Reading scope: the QPF main body and report, and the ACW report, were read completely. The ACW main body and GCV proof were not fully reviewed.

### Ising 3.3.4

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4`.

The selected original-color proof
`input/physical-fk-fees-boundary-colors-and-gate-range/bco/original-boundary-color-odds-and-cut-budget.md`,
blob `eb69bd48d821d8b898b9794ecf67932244188051`,
with review `d580cd4e9d07aab704d4fe8893d07441b47f60d1`,
identifies the color law, conditional on the actual external record and augmented uncolored graph \(\Omega\), on its component quotient as antiferromagnetic:
\(\exp[-\beta\sum m(D,D')q_Dq_{D'}]\).
Independent recoloring and ferromagnetic FKG cannot be substituted.

A paid finite cut gives the actual same-color odds lower bound.
The selected-pool response has a conditional lower bound in terms of an actual weighted geometric quantity \(U(t)\), whose positive lower bound remains unpaid.
The latest scope report
`output/continuation-selected-weight-and-response-measure-interfaces-2026-10-12.md`,
blob `f15e205ea26a323acd632c33c112808d228b5054`,
requires the correct \(E[\Theta(K)g(K)]\). An unselected variance or positive \(Ej\) alone is insufficient. Numeric response-measure comparisons need not require a whole-record-kernel identity.

Reading scope: the BCO main body and latest report were read completely; the old review was read only for its opening identity and verdict, without re-auditing that review.

### Ising 3.3.5

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5`.

ENTRY `08cd5bc8376e756d9253ee0a0e5937c739edc9b4`;
`output/batch-48.md`, blob `1103e2b03fe6516754f1eaa889c2c03639a0e637`.

`work/marked-current-coordinate-concavity.md`,
blob `86d0f16336222865464e8bca02c16ef1ad3c6186`,
derives the exact quadratic dependence on an actual single-site posterior mean.
Constant-mark concavity holds on the stated general graph; increasing-mark positivity is paid only for the specified edge/triangle articulation-block class.
The gradient and short-time increment bounds retain a fixed zero-field deletion tensor.

The cubic graph with overlapping squares is outside that graph class.
A positive sign-update variance term obstructs the proposed mean-square contraction; the moving fourth tensor and actual covariance bridge remain open.

Reading scope: MCC Sections 1--4 and 7--12 and the full batch-48 report were read. The gluing argument in Sections 5--6 was used at report/interface scope, not independently reviewed in full.

### Ising 3.3.6

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6`.

README `b223eaf68571132458499335c1661ae3bb5e8665`;
batch 29 report `4acc9b60b4ac60eda54db90cb8699f33fcbd11e6`.

`work/batch29-selected-pool-noise-gap.md`,
blob `dc5642ef8a2cd9a8e387ae51fd947703cc895285`,
proves that the literal full tanh Gaussian probe cannot be reconstructed in ordinary \(L^2\) from the same-family selected pool when \(0\le j\le B\), selected mass is at least \(m_0>0\), and \(0<\alpha_R\le\alpha_0<\infty\). Its linear-full-probe statement PN12 does not need the upper bound on \(\alpha_R\).
Its missing noise is orthogonal to the response variable, so that reconstruction obstruction is not itself a lower bound on the response error.
The needed transfer is a conditional-mean residual; the sufficient squared \(L^2\) error \(\int(F^H-F^O)^2\,d\nu=o(\alpha_R^2)\) remains unpaid.

Cycle/cactus and endpoint positivity results do not close the general cubic case.
The existing PV range-tracked local projection result is credited separately in the new finite-weakening manuscript; it is not claimed anew.

Reading scope: the PN main body was read completely, and its old review only for the opening identity and verdict.

### Ising 3.3.7 — this unit

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7`.

README `5d15e433760bdc6a36e015c273b50a7b35fc80e0`, 75,039 bytes.
The existing batch 014 is the continuation baseline; the Owner identified
`6f8480e2` as the last publication-record commit.

The physical-fold law proves a weak sign for the plane response of the actual conditional covariance of nonnegative upper sources. A finite disagreement-reveal prefix gives a positive lower witness, but no positive normalized original-model floor is known.
The sign is not by itself a signed-source matrix order.

The whole-plane noisy observation experiment has an exact source-information upper scale under the explicit two-point envelope. H2 supplies an ordinary prediction lower scale and the full linear-decoder interface.
The positive conditional-kernel result identifies the actual finite-source conditional Gaussian experiment under H2 plus the Gaussian bulk branch G.
Those hypotheses have not been proved. Hidden plane information is not eliminated simply by bulk Gaussianity.

Relevant inherited bodies are
CC `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`;
WC `d180a5478cda0df5ca1f3f59d9f7151a3be67430`;
PF `1c3431ef1ba89c49c25bd6e791d315958bb4a4f9`;
PK `bd7ecb55c8e1e88e30d93ef7287000d8c5630828`;
and LS `9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53`.
Their original headers, earlier reviews, failed approaches and historical index are retained.

### Ising 3.3.8

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8`.

README `0be686bb25819af4203afd73cca75ac4d7ca0343`; recorded through batch 20.

`work/entropy-paid-early-response-batch-20.md`,
blob `934932fc5455aa6f951dc22812f95426f55f35b1`,
uses the correct directed entropy \(D(P_{\rm upper}\Vert Q_{\rm lower})\).
A deterministic squared-response cap \(\sum_{z\in T_\tau}F_K(z)^2\le a\) on every compatible stopped prefix, with \(\tau\le m\) and the same stopping rule under both laws, yields
\[
E[\text{early response}]
\le \frac{4a}{s^2}\bigl(D(P_\tau\Vert Q_\tau)+\tfrac12\log2\bigr).
\]
The effective sample count has a linear lower bound in the stated setting.
A bounded actual record entropy is additional unpaid data, not a consequence of the formula.
Fixed pure-power selection and scale-flow contraction remain open.

An expected cap is insufficient for this statement. Reading scope: the EP main body was read completely, and its old review only for the opening identity and verdict.

### Ising 3.3.9

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9`.

The audit here is principally report-level, recorded through batch 23.
The TPA `work/two-port-overlap-bound-attempt.md` and TPS `work/two-port-seed-size-bound.md` bodies have blobs
`86525e222a20595249b556535ab1c679c0ffaf00` and
`2f76eac03c7b550f6ce8b26c5b3e43753863f1d9`.

The stated original port-network overlap bounds cover serial-parallel networks, a single generated edge, and the displayed seed-size dependence.
A general-network uniform constant, an actual same-source CO1 bridge and a positive macroscopic contact probability are still missing.
The finite growing separated-four-source lower estimate still tends to zero.
This report audit is not represented as a complete independent review of both full network proofs.
Only their entry/summary interfaces were inspected, in addition to the report.

### Ising 3.3.10

Path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10`.

`work/plane-nonlocal-response.md`,
blob `64bcc43bd398df5147c082b02137f5be4c543b68`,
with review `b4fd12a065edf10bc177e9277c54e60fc33ab8b6`,
keeps the true plane Gibbs law and proves
\[
\operatorname{Var}W\ge\frac{\nu_\beta}{2d}\sum_iE(D_iW)^2
\]
for the stated finite squarefree degree-\(d\) polynomial.
For a quadratic score the lower Gram uses
\(\operatorname{tr}(AGA)\), and its inverse spectral weight is
\((\lambda_k+\lambda_l)^{-1}\).
The actual signed response matrix cannot be replaced by entrywise attachment envelopes inside that inverse metric.

The full selected NP body was read for its proof interface; the old review's opening identity/verdict was read without claiming a new full audit.
QR, blob `a9567a4a5df502e379255cda5002241024ddaebe`, already pays signed local quadratic response rates, including growing range and degree.
PL, blob `4cb8d1d89e65e82b48406d5a9f982c8592dd6166`, already handles fixed-range local-function sums.
Their exact portions were read for duplicate scope.

The latest native-occupation/capacity report, `output/batch-20.md`, blob
`1200ee0fd10aa92e529c784d5a73536d4bb788cc`,
cancels the selection weight in the stated original quantity and localizes capacity on a positive-probability event. Its lower threshold still tends to zero at the macroscopic scale.
It does not provide the needed non-Gaussian floor, stress field or SCT Ward identity.
That report was read completely; the NSR main proof was not read for this audit.

## Combined gap and batch choice

The common remaining obstruction is quantitative, not a choice of preferred unit.
Several routes now retain the correct original Gibbs/current/FK law, source weight, conditioning, and exact variance or entropy cost. They still lack a positive normalized macroscopic witness or a paid replacement for one.
No audited unit supplies all of the fixed-power amplitude, complete-scale uniqueness, non-Gaussianity and full conformal requirements.

The continuation therefore remains in Ising 3.3.7 and starts from its actual conditional-covariance response.
Batch 015 develops the signed bulk-source order, the exact exhaustive-reveal residual, a macroscopic source-pair restriction, and finite physical plane-coupling changes with their source-transform and likelihood bounds.
Local quadratic rates already present in QR/PL/PV are explicitly not reported as new.
The result of the audit is **OPEN**, not a declaration that the joint proposition is false.
