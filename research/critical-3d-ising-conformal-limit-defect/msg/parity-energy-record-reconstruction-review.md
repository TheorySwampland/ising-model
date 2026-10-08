# Independent review of the physical energy record

Review date: 2026-10-08. Outcome: **PASS for the frozen source and its stated scope.** Lacia, acting in the fresh energy_record_review branch, read the complete actual saved [source](parity-energy-record-reconstruction.md), including all 552 lines and all 37 numbered equations, and independently reconstructed every new proof step. No consequential mathematical defect or required source correction was found.

The reviewed source SHA-256 is:

    8beaf0310b0242af74f5d39ced1ba0ad8dbc88f62522f46ffc815e248d2436fc

The hash was verified against the saved source before the audit and again before writing this review. This verdict concerns that exact file, rather than an outline, a prior manuscript, or a development participant's reconstruction.

## Accepted input and scope

The audit inspected the exact applicable statements and arguments in the following accepted sources:

* [Original source family, common support, bounded score, and source Fisher loss](../work/parity-source-information-transfer.md#original-source-family), together with that file's directed conditional entropy identities and baseline reconstruction section.
* [Separated edge selection, conditional block law, and four internal characters](../work/parity-conditional-information-floor.md#separated-edge-selection), together with that file's conditional-variance passage, simultaneous parameter version, affinity convention, and original collar/staircase estimate.
* [Original profile normalization and cooling staircase](../work/fourth-monotone-response.md#a-deterministic-vanishing-weakening), including the finite physical tilt identifying the actual canonical state.

These are accepted proof inputs, not new theorems established by this review. Their precise hypotheses fit the application: the collar is finite at each fixed \(R\), the cubic graph has degree six, the physical couplings remain between \(\beta_c/2\) and \(\beta_c\), the four source sums and \(A_R\) remain unchanged, and \(s_R\) is the original prescribed endpoint. No old review, numerical scan, or verifier was used as a substitute for reconstructing the new proof.

The family throughout is the original positive source lift \(\nu_u=(P_u/c_u)\mathbb V_u\), with \(c_u=D_R(J_u)/(2A_R)>0\). It is not four independently modified source Gibbs laws. The decoder class consists specifically of the critical vacuum conditional kernels given complete parity and the designated deterministic record. The query count measures acquisition through the stipulated bounded physical supports; it does not charge for reading parity or claim an efficient sampler for the conditional decoder.

## Source law and deterministic record

Equations (1)–(4) retain the physical cooling coordinate and its sign. The four-replica vacuum tilt is proportional to \(e^{-uE}\), where \(|E|\le4n\). Conditioning on \((p,Z)\) removes the parity-measurable factor \(P_u(p)/c_u\) from the source law. Conditioning the bounded vacuum tilt then gives precisely

\[
L_u^Z(d\sigma\mid p,z)
=\frac{e^{-uE}}{L_0^Z(e^{-uE}\mid p,z)}L_0^Z(d\sigma\mid p,z).
\]

The denominator is positive and finite. Vacuum equivalence passes to the observation laws, and boundedness of \(E\) supplies common continuous conditional versions. Source observation laws are absolutely continuous with respect to the vacuum observation laws; equivalence of source and vacuum laws is not needed.

The record map is parameter independent and deterministic. A regular conditional kernel given that map is supported on its fiber almost surely. Both compared laws therefore live on the same observation graph. Projection onto spins and the deterministic map back to the graph are inverse on this support, so joint and spin-marginal total variations agree. This justifies the later spin likelihood and affinity arguments; a one-way data-processing inequality would not suffice for those lower bounds.

For (5), the full score has the form

\[
\partial_u\log P_u-\partial_u\log c_u-E+\mathbb V_uE.
\]

The observed score is its conditional expectation given \((p,Z)\). Their difference is \(-E+L_u^ZE\), whose conditional mean is zero. Orthogonal decomposition gives exactly the displayed Fisher gap. The accepted bounded-score argument permits differentiation through any such fixed observation, including a countable record. This cancellation removes the source term only from the residual score. The manuscript correctly retains it in the observed source score and draws no new sign or full-response conclusion from its disappearance in the gap.

## Exact record and quantization

For (6), the tilt is constant on every \((p,E)\) fiber, so \(L_u^E=L_0^E\) and the conditional variance vanishes. These statements hold throughout the original interval with one baseline kernel.

For (7), an edge contributes \(4-2k_e\), and its parity bond is \((-1)^{k_e}\). Reduction modulo four gives the stated residue of \(E\). There are at most \(4n+1\) possible even energies globally and at most \(2n+1\) at fixed parity. The conditional entropy bound follows. Subtracting a known \(g(p)\) is invertible once parity is observed, so it does not change the additional information represented by exact energy.

For (8), the bounded predictor places the residual in \([-8n,8n]\); the stated \(\lfloor16n/\Delta\rfloor+2\) alphabet bound is valid, including endpoint rounding. At fixed \((p,Z_\Delta)\), the energy lies in an interval of width at most \(\Delta\) under every conditional tilt. Centering at its midpoint bounds the variance by \(\Delta^2/4\).

The two directions in (9) were reconstructed separately. With \(\psi(v)=\log L_0^{Z_\Delta}(e^{-vE})\), one has \(\psi''(v)=\operatorname{Var}_{L_v^{Z_\Delta}}E\), and

\[
D(L_u\Vert L_0)=u\psi'(u)-\psi(u)
=\int_0^u v\psi''(v)\,dv,
\]

\[
D(L_0\Vert L_u)=\psi(u)-u\psi'(0)
=\int_0^u(u-v)\psi''(v)\,dv.
\]

Here \(\psi(0)=0\). Both full reconstruction divergences average these identities under the same endpoint law \(\lambda_u^{Z_\Delta}\). They are not the two opposite source-family entropy gaps, whose endpoint weights could differ. Integration yields \(u^2\Delta^2/8\) in both directions, and Pinsker in the stated convention yields \(u\Delta/4\). Equation (10) follows from (5).

Substitution of \(\Delta=4\varepsilon/s_R\) verifies every term in (11): uniform TV at most \(\varepsilon\), each KL at most \(2\varepsilon^2\), the alphabet bound, and normalized-coordinate Fisher gap at most \(4\varepsilon^2\). The last step multiplies physical Fisher information by \(s_R^2\), since \(u=s_R\theta\). The manuscript correctly does not infer vanishing physical-coordinate Fisher loss from this choice.

## Conditional anti-concentration

Equations (12)–(16) constitute a new argument and were checked beyond the accepted variance input. A 72-color selection leaves at least \(n/72\) separated two-vertex blocks. Conditional on parity and exterior raw spins, their laws are independent on 64-state fibers, each atom having mass at least \(a_\beta/64\), where \(a_\beta=e^{-88\beta_c}\).

Each block's contribution to the full window energy has absolute value at most 44: at most eleven incident window edges contribute four signs each. Its four internal Walsh terms are distinct, mean zero, and orthogonal to all boundary functions of just one endpoint's three free spins. Their coefficients have squared sum four, regardless of exterior values or the internal parity sign. Thus the block energy is nonconstant. This checks the accepted Walsh statement's applicability to the full energy, including boundary contributions.

A deterministically chosen distinct-energy pair has an integer gap between one and 88. Pigeonholing the gap leaves \(m\ge n/(72\cdot88)=n/6336\) blocks. Reserving \(a_\beta/64\) at each member produces a fair-pair mixture with weight \(r_\beta=a_\beta/32\). Independent mixture representations give \(M\sim\operatorname{Bin}(m,r_\beta)\). Conditional on the indicators and all other outcomes, the remaining randomness is a constant plus \(k\operatorname{Bin}(M,1/2)\), as in (15).

The lattice spacing is at least one, so an interval of length \(L\) contains at most \(L+1\) possible points. The binomial maximum bound \(\sqrt{2/(M+1)}\) also covers \(M=0\). The supplied central-binomial induction and adjacent odd case verify it with the stated direction. Formula (16) follows by integrating the binomial generating function. Cauchy–Schwarz gives

\[
(L+1)\sqrt{\frac{2}{(m+1)r_\beta}}
\le\frac{L+1}{\sqrt n}\sqrt{\frac{12672}{r_\beta}}.
\]

Thus \(C_\beta=\sqrt{405504}\,e^{44\beta_c}\) is correct. Pair and gap choices may depend on the conditioned exterior because the final bound is uniform in those choices. Averaging over that exterior proves (13). The finite energy range permits a common full set for all interval events, including record-dependent centers. Absolute continuity transfers that set to the original source parity law without a density-ceiling bound.

## Necessary conditional information

For (17), the actual law and its reconstruction have the same \((p,Z)\) marginal and equivalent fiber kernels. Record consistency gives the asserted spin log likelihood \(-sE-\psi_{p,Z}(s)\). Under the actual law, the positive and negative likelihood tails are controlled by the two equal TV expressions. At thresholds \(\pm\log3\), their probabilities are at most \(3\varepsilon_s/2\) and \(\varepsilon_s/2\); (18) follows with coefficient two.

The auxiliary product law in (19) retains the actual parity marginal and both actual conditional marginals, and removes only conditional dependence between \(E\) and \(Z\). The relative entropy of the actual joint law with respect to this product law is exactly \(I(E;Z\mid p)\). The inequality \(I(E;Z\mid p)\le H(Z\mid p)\) is the proper one for a general additional record; equality is not assumed. Infinite conditional record entropy causes no difficulty for this lower bound, while energy itself has a finite alphabet.

Under that product law, the conditional energy distribution is \(K_s(E\in\cdot\mid p)\). For each \((p,z)\), the good likelihood band is an energy interval of length \(2\log3/s\). Applying (13) before averaging the conditional record law gives (20), with \(s\le\beta_c/2\) explaining \(C^\dagger=C_\beta(\beta_c/2+2\log3)\). Record dependence of the interval center introduces no independence assumption beyond the expressly constructed product law.

Binary relative-entropy contraction gives

\[
D(\mathsf P\Vert\mathsf Q)
\ge\mathsf P(G)\log\frac1{\mathsf Q(G)}-\log2.
\]

The omitted complement term is nonnegative and binary entropy is at most \(\log2\). Since \(\varepsilon_s<1/2\), inserting (18) and the capped bound in (20) has the correct direction and yields the positive logarithmic part in (21).

Equation (22) uses the actual fixed open collar and the existing integer cap in the endpoint definition. It implies \(s_R\sqrt n\ge cR^{1/2}\) and \(s_R^2n\ge cR\), without a new cooling grid or a claimed power-law formula for \(s_R\). Equation (23) follows with coefficient \(1/2-o(1)\), while exact-energy upper entropy is at most \(3\log R+O(1)\). The asserted \(\Theta(\log R)\) is the necessary and attainable order in the specified decoder class; it does not say every successful record has entropy of exactly that order, since redundant information may be retained.

## Adaptive acquisition

The policy restrictions suffice for the transcript argument. A fixed transcript contains query identities and answers. At fixed parity, the deterministic policy determines every subsequent choice and the stopping decision from those answers. On a consistent transcript fiber, there is no additional condition on unqueried spins. Finite stopping under the critical vacuum passes to other vacua by bounded-tilt equivalence and to the source by absolute continuity. A countable query family with finite answer alphabets gives countably many finite transcripts even with unbounded stopping length.

For (24), at most \(6|A_T|\le6bN(T)\) window edges touch queried vertices. Selecting separated blocks only among the \(m_T\) untouched edges makes the transcript event measurable in parity and exterior raw spins. Further conditioning on that event leaves the block DLR laws intact. The unchanged internal Walsh contribution gives

\[
\operatorname{Var}_{L_u^T}E
\ge\frac{4e^{-88\beta_c}}{72}m_T
=c_*m_T.
\]

Conditional total variance supplies the passage back from exterior conditioning. Countable transcript cells, rational parameters, equivalent vacuum observation laws, and continuous bounded-tilt kernels justify the single full set used for all \(u\). The selected blocks need not be independent after conditioning only on the transcript; independence is used after the additional exterior conditioning.

For (25), the conditional log normalizer has curvature at least \(c_*m_T\) throughout the physical interval. Subtracting \(c_*m_Tu^2/2\) and applying midpoint convexity gives conditional affinity at most \(e^{-c_*s^2m_T/8}\). The \(1/8\) coefficient and sign are correct. Affinity is averaged under \(\lambda_s^T\), and TV is at least one minus affinity. Graph consistency makes these spin-marginal statements. Replacing \(m_T\) by \((n-6bN)_+\) has the displayed directions.

For (26), the concave function \(1-e^{-\mathcal A_sy}\) lies above its chord on \([0,1]\). The positive-part function is convex, so the subsequent Jensen step gives the stated expected-count bound. Equation (27) follows by restricting (25) to the event on which the untouched lower bound is at least \(\alpha n\). At the original endpoint \(\mathcal A_{s_R}\ge cR\), these bounds prove error tending to one for \(o(n)\) expected queries and both necessary conclusions in (28). Infinite expected query count offers no finite-cost counterexample.

## Compression and untouched-edge coverage

For the deterministic hard cap in (29), \(\sigma(p,Z)\subseteq\sigma(p,T)\). Conditional total variance preserves the uniform lower curvature \(c_*(n-6bk)_+\) after compression, and affinity gives the stated spin TV bound. The proof does not assume reconstruction TV is monotone under record compression.

For (30), the fair-pair argument repeats with \(m_T\) untouched edges: exterior conditioning already determines the transcript, and boundary terms still cannot cancel the internal characters. The same \(C_\beta\) applies. The trivial convention at \(m_T=0\) is necessary and correct.

For (31), the two likelihood-tail coefficients are \(1/(1-e^{-a})\) and \(1/(e^a-1)\), whose sum is \(\coth(a/2)\). This needs no assumption \(\varepsilon_s^Z<1/2\). The good-band center is a function of \((p,Z)\) and hence of \((p,T)\), so (30) applies under the actual endpoint conditional law. On \(N\le\alpha n/(6b)\), at least \((1-\alpha)n\) edges are untouched. Splitting off the complementary event gives \(q_{\alpha,a,s}\); solving for error, taking a positive part, and applying Markov proves both lines of (32).

For (33), one can choose \(a_R=(s_R\sqrt n)^{1/2}\), which tends to infinity while \(a_R/(s_R\sqrt n)\to0\). Thus \(q\to0\) and \(\tanh(a_R/2)\to1\). The conclusion for subvolume expected acquisition and arbitrary deterministic compression follows. Conversely, vanishing compressed error forces \(\mathbb P\{N>\alpha n/(6b)\}\to1\) for every fixed \(\alpha<1\), giving both probability and expectation conclusions stated after (33).

The refinement argument (34) was checked as a separate measure-theoretic step. The compressed reconstruction has a density relative to \(\mathbb V_0\) measurable in \((p,Z)\), hence in \((p,T)\). Its conditional kernel at the finer observation is therefore \(L_0^T\), the same kernel as the full-transcript reconstruction. Common kernels give one direction of the TV equality, and observation consistency gives the reverse direction. Observation contraction against the actual law and the triangle inequality give \(\varepsilon_s^T\le2\varepsilon_s^Z\), with the necessary factor two retained.

Equation (35) follows by combining that inequality with the exact \(m_T\) form of (25). Restriction to \(s_R^2m_T\ge h\) proves convergence of \(s_R^2m_T\) to zero in probability. Finally,

\[
\frac{m_T}{R^2}\le\frac4{\beta_c^2}s_R^2m_T,
\]

so (36) follows from the original endpoint lower bound. This is a necessary coverage condition and is not promoted to a sufficient reconstruction criterion.

## Acquisition upper bound and limitation

Equation (37) follows by multiplying the four replica bond products to obtain \(p_{e_-}p_{e_+}\). Reading three products per window edge computes \(E\) in \(3n\) binary queries, each supported on two physical vertices. The quantized record can use the explicit allowed predictor \(g=0\), so its acquisition need not compute \(K_0E\).

One minor scope clarification is useful but does not require correcting the claimed order: the displayed \(3n\)-query construction applies when \(b\ge2\). For \(b=1\), the allowed raw-spin queries give an upper bound of \(6n\): query the first three replica spins at every vertex incident to \(W_R\), of which there are at most \(2n\), and use parity to obtain the fourth. This preserves the claimed \(\Theta(n)=\Theta(R^3)\) acquisition order throughout the stated \(b\ge1\) model.

All query lower bounds refer to deterministic policies without an unqueried raw-spin side channel and to the baseline conditional decoder class. The manuscript correctly separates full-transcript error, compressed-record error, and retained conditional Shannon information. It also correctly excludes a spin-marginal conclusion obtained by discarding independent policy randomness: conditional-seed or joint-law arguments do not automatically survive that marginalization. No assertion about arbitrary parameter-estimating decoders, efficient sampling, a source remainder sign, improved full thermal response, or continuum non-Gaussianity follows.

## Independence and correction history

The energy_record_review branch did not develop the theorem, propose its proof, write its source, or participate in its earlier checks. Lacia performed the complete actual-file read and independent reconstruction reported above before issuing this verdict. A newly spawned nonparticipating compression_check reader separately checked the adaptive-acquisition, compression, refinement, and acquisition-scope arguments (24)–(37) against the applicable accepted inputs. That reader found no substantive defect and independently noted the same harmless \(b=1\) upper-bound clarification. Its narrower check is supplementary; it is not represented as a second complete-source review.

The coordinating finite_audit branch, source author slice_markov, development branch sparse_record, and research lead are development participants as identified by the source. None is credited here as an independent manuscript reviewer. Their stated contributions were not substituted for the fresh reconstruction.

No source correction was requested or made during this review. The only clarification recorded above supplies an explicit single-vertex upper construction already permitted by the model. This review created only this new review file; it did not edit the source, an existing proof, a canonical theorem, shared navigation, a verifier, or a commit, and it ran no numerical scan. The mathematical verdict remains tied to the frozen hash stated at the beginning.

## Canonical correspondence and pointer audit

Audit date: 2026-10-09. Outcome: **PASS for the frozen canonical transfer, the single-vertex acquisition clarification, and the two scoped pointer additions.** The original mathematical review above remains intact as a historical review of its original frozen source. This supplement extends its coverage to the expressly identified revision and canonical copy; it does not silently replace the original source identity.

Lacia waited for the author's four-file freeze, then read the complete actual saved message source and complete actual saved canonical file, each 552 lines. The audit also read the complete diffs against HEAD for both existing theorem files and checked their actual added paragraphs and destinations. The frozen identities verified directly from the saved files are:

| File | SHA-256 |
| --- | --- |
| [Canonical energy theorem](../work/parity-energy-record-reconstruction.md) | e4fa3577ddca7e535fcc36fdf7de363add0624adeabe8444a3d133929400cfe0 |
| [Revised message source](parity-energy-record-reconstruction.md) | cc751ef981e9ca5c48b37b5293215d120c0f82a6a876cd05138920e6c69e38ca |
| [Conditional information floor with pointer](../work/parity-conditional-information-floor.md) | 847c82a8fb955bc86e7402e92dc1394f76527f0034b8ff683b2936dec619e360 |
| [Source information theorem with pointer](../work/parity-source-information-transfer.md) | d2ace4a30246f700677e2af74ab2ec4af583e42821804b68cfb8a51067a6a452 |

### Source revision and complete correspondence

The message source differs from the initially reviewed source only by three expressly checked changes:

* The pending-review sentence becomes a completed-review statement linked to this review.
* The acquisition paragraph adds the single sentence stating that \(b=1\) permits at most \(6n\) single-vertex queries because at most \(2n\) vertices meet the window.
* The final historical write-scope paragraph becomes the canonical backlink and promotion metadata.

An exact in-memory reversal of these three changes recovers SHA-256 8beaf0310b0242af74f5d39ced1ba0ad8dbc88f62522f46ffc815e248d2436fc. Thus no additional source change is being accepted implicitly. The completed-review sentence accurately describes the full mathematical audit above, and the new canonical backlink resolves to the promoted file.

The canonical text equals the complete revised message source after precisely five relative work-link adjustments, one relative review-link adjustment, and replacement of the final paragraph by canonical source/backlink metadata. This equality was checked against the actual full texts, in addition to reading both files completely. Every displayed math block is byte-identical among the reconstructed original source, the revised message source, and the canonical text: 44 displayed blocks, containing exactly one occurrence of each numbered tag (1) through (37) in the same order. The transfer preserves every proof paragraph, conditional kernel, normalizer, parameter convention, endpoint weight, constant, and limitation apart from the explicit acquisition sentence.

In particular, the original source law, physical coordinate, source-score qualification, conditional mutual-information distinction, adaptive stopping assumptions, compressed-record argument, and spin-versus-joint scope all survive the transfer. The canonical version retains the development provenance without relabeling the author, coordinator, sparse-record development branch, or research lead as independent reviewers. Its final frozen paragraph correctly says the correspondence audit is pending at that file state; the PASS recorded here supplies that audit and does not assert that the frozen footer already contains a completed-transfer statement.

### Single-vertex acquisition clarification

The new sentence is identical in source and canonical line 544. An \(n\)-edge set has at most \(2n\) incident vertices. At each such vertex, three binary raw-spin queries reveal the first three replicas. The already observed site parity determines the fourth spin by multiplying parity with those three known signs. Every four-replica bond product in \(W_R\), and therefore \(E\), is then known after at most \(3(2n)=6n\) queries.

These queries each have one-vertex support, belong to the allowed raw-spin family, and can be chosen deterministically without knowing \(u\). This proves the added sentence directly under the existing model. It is the same clarification independently established in the original review, and preserves the claimed acquisition order for \(b=1\). It changes neither a lower bound nor the exact or quantized decoder.

### Exact pointer scope

For [the conditional information floor](../work/parity-conditional-information-floor.md), the full HEAD comparison contains exactly one inserted prose paragraph and its blank separator, at current line 376, with zero removed or altered existing lines. Removing that insertion recovers the full HEAD text with SHA-256 aa870c48f6106aff6457f45bbb29dd811cce6067cb9952de47273c22f349e385. The paragraph accurately points to exact-energy reconstruction over the original interval, uniform quantized KL/TV and normalized-coordinate Fisher bounds, necessary and attainable conditional Shannon order \(\Theta(\log R)\), and deterministic bounded-support acquisition order \(\Theta(R^3)\). It explicitly retains the baseline-conditioned decoder restriction and does not claim an impossibility theorem for arbitrary parameter-adapting kernels.

For [the source information theorem](../work/parity-source-information-transfer.md), the full HEAD comparison likewise contains exactly one inserted prose paragraph and its blank separator, at current line 388, with zero removed or altered existing lines. Removing that insertion recovers the full HEAD text with SHA-256 dd1423e0d2361345836432f3cfc33bdcbd889bd60463917c63e82a0ac7abc036. Its two directed reconstruction bounds \(u^2\Delta^2/8\), TV bound \(u\Delta/4\), and physical-coordinate Fisher loss \(\Delta^2/4\) match (9)–(10). Its zero-loss exact-energy assertion matches (6), and its final sentence preserves the qualification concerning the observed source score and full thermal response.

Neither pointer enlarges the mathematical conclusion of the promoted theorem. The two existing proofs were compared for preservation, not rerun or presented as new work.

### Link and review integrity

All seven links in the revised source, all seven in the canonical file, and the two inserted pointer links were checked against actual local target files. Every referenced heading fragment exists. The source and canonical links to the five accepted-input sections still resolve to the same statements; both completed-review links resolve to this review; and the source/canonical backlinks resolve in both directions. The source-information pointer's exact-energy-and-quantization fragment resolves to the actual canonical heading.

The original review was verified before appending as 19,431 bytes with SHA-256 1b451291c4f6190d69cf8bab46d2b8c0dd22b717ba5d3e47d30e40580a4f25bd. This supplement is append-only and preserves that complete prefix. Its audit scope is the four frozen identities listed above. Any later footer status change is a further metadata revision, rather than part of those frozen hashes.

The same nonauthor energy_record_review branch performed this full correspondence audit. The nonparticipating compression_check reader supplied a separate narrower check of the two complete HEAD diffs, added pointer claims and links, and the identical single-vertex sentence. That supplementary reader did not claim a full canonical read. The main reviewer's complete actual-file comparison supplies that coverage. No development participant is credited as an independent reviewer.

No issue requiring source correction was found. This audit appended only this review supplement; it did not edit any of the four frozen theorem/source files, shared navigation, a verifier, or a commit. It ran no numerical scan and did not reprove unchanged accepted inputs.

### Final canonical status confirmation

Audit date: 2026-10-09. Outcome: **PASS for the final metadata revision.** The final canonical SHA-256 is 8a3a2eb4484119e7fda7742bae386379a3a93bcc0f5a120e5921978f6935a289. Reading the actual footer and reversing its sole pending-to-completed audit sentence recovers the previously audited canonical SHA-256 e4fa3577ddca7e535fcc36fdf7de363add0624adeabe8444a3d133929400cfe0 exactly. No other canonical text changed.

The completed-audit wording accurately reports the preceding PASS, and its relative review link resolves to the actual Canonical correspondence and pointer audit heading above. This narrow confirmation appends to the complete 27,519-byte review prefix with SHA-256 e58e746b8b61c6ccf8a425993d43e72f73f6dd255e6159e3cbc8acf78cc09f53. No unchanged proof was reread or rerun, and no other file was written.
