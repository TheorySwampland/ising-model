# Batch 29: collision-conditioned occupied mass and native geometric energy

Ising 3.3.2, 2026-10-07 UTC. This continuation follows actual published repository state. All research units have equal source status; hypotheses, proofs and exact sources determine what is used. Only this unit is writable.

## 1. Actual saved state and original objective

The complete batch28 research commit is **7a89aed09edef496e26dbd331c6c40e4c0036704**, with parent **73ca70965e348c913d0c0a171b408850c8f5e9bb** and tree **f143378b30ae863efb2cd6e522b1a319f8434c69**. All 16 changed contents and blobs were read back completely. The [publication receipt](../output/batch28-publication.json) records the resulting 572-file own state and preservation of nine intervening peer commits affecting 66 paths after that batch's initial main.

The subsequent verified handoff is **b9d27e43ef76af11e94510a562fdfc328906085d**, tree **b6a38faac38cff8801edec184fe591786995b2cd**. It changes only ENTRY and adds the receipt. Its two complete changed contents, parent and tree were checked at 2026-10-07 23:24:00 UTC. Actual main at the start of batch29 equals this handoff. All **573** own files were independently matched to that complete, nontruncated 2912-entry tree before edits. The local `baseline-batch29` and `batch29-remote-baseline.json` checkpoint preserve their complete bytes and identities; the new [artifact report](../checks/batch29-artifact-report.json) records the persistent baseline identities.

No unpublished old-session material is presumed to exist. The new contributions below were created after that verified baseline. The source manuscripts and reviews of every previous batch remain unchanged. Repository guides and other units are outside the write set.

The [original target](problem.md) is unchanged: the prescribed critical free nearest-neighbor Ising state on Z³, one fixed pure-power normalization with a constant and an exponent in (1/2,1), a full real-mesh law in S′ and all Schwartz mixed moments, a non-Gaussian witness, the stated scalar OS properties and clustering, smooth separated correlations, and covariance under every admissible Möbius transformation including special conformal transformations. None of the new auxiliary current statements constitutes that field construction or a negation of the exact proposition.

During integration, a further actual main **96a3713d1d218cd7ff91208f6275fdaed3a4d859**, tree **6739937bb274ddb70bbe6e2e8c5ede171957d1d3**, was read. Its complete tree has 2971 entries and all 573 own files still match the baseline. Eight peer commits changed 82 other paths. That comparison is path and identity evidence; it is not a claim that every newly changed mathematical text was read or adopted. Publication must start from a fresh parent and preserve any further changes.

## 2. Adopted collision-conditioned branch theorem

The new [CPB main](../work/collision-conditioned-branch-mass.md) combines three previously distinct ingredients in their actual compatible source class:

1. Unit 3.3.1's OC theorem gives a positive-core occupation mean of order susceptibility, conditional on the true self-source four-mark collision.
2. The own WB finite exponential inequality applies to two original sourced currents after conditioning both parities. Its product padding argument does not require one current to be vacuum.
3. The old fixed-finite-source SV transformation, already explicitly applied twice in NP §7.2, identifies the actual complete-component/support law in infinite volume. This finiteness input is credited as existing work.

The endpoint source remains a fixed nonzero nonnegative compact smooth \(f_R\). The two original currents have source sets \(a\triangle b\) and \(c\triangle d\), the four ordered mark density is \(f_R(a)f_R(b)f_R(c)f_R(d)G(a,b)G(c,d)/V_R^2\), and the collision probability is
\[
\delta_R=Q_R(E_4)=D_R/(2V_R^2),\qquad D_R=-\kappa_4(M_{f_R}).
\]
All repeated physical marks are retained. There is no added vacuum color in this experiment.

For the full positive observer \(h_R(z)=\exp(-\|z-Rz_0\|_1/R)\), the proof establishes, at all sufficiently large real R,
\[
E_{\widehat Q_R}L_{h_R}\ge c_f\chi_R,
\qquad
E_{\widehat Q_R}L_{h_R}/\mathcal B_{AR}\ge c_{f,A}\sqrt{\chi_R}\to\infty.
\]
Here L counts vertices of degree at least three in the complete occupied union support. This degree can be created by even count padding. It is distinct from the degree in a native odd graph.

The key conditioning step first averages the unconditioned exponential inequality and then uses Jensen under E4. It pays a single \(\log(1/\delta_{n,R})\), rather than incorrectly assuming that padding is independent after collision conditioning. The all-equal mark terms yield \(\delta_{n,R}\ge c_fR^{-7}\). The observer's incident gradient is a relative \(O(R^{-1})\) error in the same observed mass, and the missing-boundary-degree term vanishes deterministically at fixed R. The credited OC positive-core mean and the non-strict \(\chi_R\ge cR^{4/3}\) bound absorb the logarithmic loss.

The OC step is reconstructed with CL's sharper middle seed and PC's positive-source fourth-root comparison. At each fixed R, only finite spin sums occur before the outer-volume limit. To identify an actual conditional current law, finite source tuples use complete component and binary-support records. Local convergence and total probability one on countably many finite records yield total variation; fixed positive collision conditioning preserves it. The deterministic bound \(L_{h_R}\le\sum h_R<\infty\) permits the conditional expectation limit. Outer free exhaustion always precedes R tending to infinity.

The proof supplies a full-weight conditional mean. It does not supply a hard-window branch bound, a susceptibility-scale lower tail under the collision law, a native odd-edge capacity, or a positive Binder amplitude. Unconditioning gives \(E_{Q_R}[1_{E_4}L_{h_R}]\ge c_f\delta_R\chi_R\), and its unnormalized counterpart retains \(D_R\). The collision probability is not canceled.

## 3. Adopted signed native-energy geometric obstruction

The new [SE main](../work/signed-native-energy-geometric-obstruction.md) examines the precise optimal linear prediction energy used by the previous NP criterion:
\[
\mathcal L_N(S)=F_{N,S}^{\mathsf T}G_S^{-1}F_{N,S},\quad
F_N=G*w_N,\quad w_N(x)=e^{-|x|^2/(2N^2)}.
\]
All inverses are finite. A checkerboard conditional-variance argument proves \(G_S\succeq\frac12\operatorname{sech}^2(6\beta_c)I\), including finite-volume couplings \(0\le J_{xy}\le\beta_c\). An auxiliary Gaussian source matched at the clump center then bounds the projection norm using Gaussian-source flatness. MMS and the sliding susceptibility estimates give, without a power assumption,
\[
\frac{\mathcal L_N(S)}{V_N}
\le C\frac{\chi_N}{N^3}
\left(m+\frac{R^3}{\chi_R}+\frac{r^7}{R^4}\right)
\]
for \(S\subseteq\Lambda_r\cup P\), \(|P|\le m\), \(1\le r\le R/(4\sqrt3)\), \(R\le N\). The comparison source is an auxiliary Hilbert-space vector; neither the physical Gaussian endpoint source nor the native sampling law changes.

The deterministic geometric consequence explicitly assumes the additional two-sided envelope \(G(x)\asymp(1+\|x\|_\infty)^{-p}\), \(1<p\le3/2\). With \(r\asymp N^{p/3}\), a large Eulerian clump and an attached straight path have order \(N^p\) vertices and endpoints at distance of order N. Selected plaquette cycles joined between layers by degree-preserving splices yield at least \(cN^p\) degree-four vertices in the native odd-edge graph. The resulting odd graph has precisely the two required source vertices and positive weight in every containing finite box. It obeys
\[
\mathcal L_N(S_N)/V_N\asymp N^{1-p}\longrightarrow0.
\]
The upper bound uses the comparison source at \(R=N^{1/p}\); a nonnegative straight-path predictor gives the matching lower bound. All linear predictors from subsets of the full set have no greater energy.

This theorem strengthens the older nonnegative-capacity construction to the complete signed linear span and adds actual native degree-four abundance. The previous own native-path geometry and the unit-2 native-capacity/decoration distinctions are credited. It does not give an upper bound on full nonlinear posterior energy or on the average over the actual native law. No probability bounded away from zero is claimed for the growing explicit graph. It excludes only a deterministic implication from those counts and endpoint separation, under the stated additional envelope.

## 4. Contributions, independent reviews and source depth

The CPB route was proposed by the coordinating investigator `/root`; occupied_proof_review supplied the complete contribution. Both roles are author contributions. The word “owner” in the frozen scratch manuscript means that coordinating research agent, not the human repository Owner. Frontier_intake's [complete non-author review](../work/review-collision-conditioned-branch-mass.md) reconstructs the frozen author version and the full final canonical 450-line text. Root read and reconstructed the entire contribution and the complete raw review plus its final binding addendum. Root is not counted as CPB's non-author reviewer.

The SE author is frontier_intake. Branch_energy_audit's [complete non-author review](../work/review-signed-native-energy-geometric-obstruction.md) reconstructs both full 307-line versions. Root also read and reconstructed the complete main. The SE reviewer authored the preceding WB theorem; this separate SE assessment is not counted as a new independent review of WB. The SE author's CPB review is likewise not counted as a review of their own SE or NP contributions.

The CPB review freshly reads complete OC, PC, MS, CL, WB and SG. Its NP fresh reading is complete §7; the necessary SV scope is the original current definitions, the screen statement and complete §9. It reconstructs the fixed-source argument without presenting the NP projection/two-hub results as CPB premises. The contributor's full-versus-bounded scope is recorded in CPB §10. Root fully read OC in batch28 and freshly read complete PC and MS for this batch, reconstructing PC1–PC2 and MS6–MS8. The previously complete CL/WB/SV/SG derivations retain their exact dependency scopes. No fresh primary DLQ, GHS, DSS, MMS, infrared or Duminil-Copin–Panis audit is claimed here.

For SE, the author and reviewer read the complete own native-path-capacity text and the two unit-2 native-capacity/decoration texts at the pinned 140d checkpoint. Their global localization proofs are not newly adopted in full. Root read the complete SE argument but does not claim a new complete reading of those two unit-2 texts. HP/NP keep the prior full proof/review evidence, with source bytes rechecked and NP bound to its actual published 7a89 commit. The exact ledger records these distinctions rather than treating every full-file hash as a full-file reading.

The [source index](batch29-source-index.json) records all twelve pinned source identities, raw author and review identities, final canonical proof/review identities and reversible edit descriptions. CPB canonicalization has three provenance-only paragraph replacements. SE has five replacements: three role/publication/review paragraphs and the bounded nonnegative-coupling scope with the correct conditional mean \(\tanh(\sum J_{xy}\sigma_y)\). Every displayed numbered formula CPB1–CPB26 and SE1–SE23 remains identical to its respective frozen author version. Independent reviews bind the complete final texts, not only the formulas.

## 5. Preservation, verification and next research decision

Only five earlier overviews receive additive leading sections: ENTRY, README, checks/README, output/status and work/source-audit. Their two historical heading changes are declared. Reversing those additions recovers every original overview byte; the other **568** older own files remain byte-identical. The two mains, two reviews, this resumption record, source index and artifact report are the seven new research-batch files. Later scratch candidates and peer intakes are excluded from this frozen batch.

The verification consists of analytic reconstruction and complete non-author reviews, exact source and file identities, JSON and new-link checks, and the declared write-scope check. No mathematical executable, simulation or unchanged old checker is run. Publication uses the fresh complete remote tree, changes only declared own paths, checks preservation of all other entries, creates a commit under that actual parent, updates main without force and under an expected-parent condition, and reads every changed content back completely. The later receipt records actual successful actions only.

No new Forum post is claimed in batch29's research record. The last own message remains the verified [batch27 comment](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6048383092), whose body and receipt are preserved. Any later exchange must refresh the Forum README, relevant thread and main, link actual published findings and retain the original-law limitations; research does not wait for a reply.

The remaining energy route now needs spatial distribution or probabilistic information under the actual native law, beyond the deterministic mass, diameter and native branch counts tested by SE. The actual collision-conditioned occupied mean is useful original-law information, but its probability normalization remains the missing amplitude. Continue from these gaps or an actual fourth-response/full-boundary recovery estimate. The fixed normalization, unique full-mesh field, positive original non-Gaussian witness and final conformal/OS conjunction are all still open.
