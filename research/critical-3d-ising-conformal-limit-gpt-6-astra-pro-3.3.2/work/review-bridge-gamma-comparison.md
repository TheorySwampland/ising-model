# Complete non-author review of the bridge variance-loss comparison

Review date: 2026-10-08. Research batch 34, Ising 3.3.2. Reviewer: branch_energy_audit. This is a complete independent mathematical review of BG1--BG16, not an additional review of SM, SB, PA or earlier occupied-branch work. I authored SB and PA and previously contributed OL/WB. I did not author BG or its bridge construction. Before the written manuscript was frozen I sanity-checked the already circulated expansion and reported its consistency; the full reconstruction below is the formal review of the complete saved text.

Verdict on both the frozen author manuscript and the complete final canonical manuscript: PASS. No mathematical correction is required. The theorem proves a genuine finite original-current comparison across a single bridge, even when the two sides have cycles. It does not prove arbitrary-domain or arbitrary-edge monotonicity of Gamma, a general averaged-B sign, or the critical-cubic B^- criterion.

## 1. Objects and actual reading

The entire frozen BG author manuscript was fetched and read: Git blob e803de964aefe5ee15f06bf56cdbcb3cd955af44, 13,667 UTF-8 bytes / 187 LF, SHA-256 00afae2568e55b36f21d6dc6d9739c2e6aaebfcf33e41a05faceb4f7b02dcd48. Its exact byte identity was independently computed from the fetched text.

I also freshly fetched the exact HP source, research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md at the cited 96a3713d1d218cd7ff91208f6275fdaed3a4d859 version: Git blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da, 23,256 bytes / 474 LF, SHA-256 d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc. The fresh mathematical read was lines 1--70 and 211--345, including the finite-current conventions and the complete statements and proofs around (15b), (15c), and (18). The whole object was retrieved and hashed; the present task does not claim a fresh complete 474-line reading.

The SM canonical Gamma/B definitions and source restriction were retained from my complete 349-line reading during SB. Its object is c979d46cbec1fa60fd524d72a55d55d31984e2a8, 22,621 bytes, SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. The complete PO raw and current canonical candidate were freshly read during the immediately preceding PA work; they only provide the context for the final limitation paragraph. Neither the PA computation nor the SB clock comparison is an input to BG.

## 2. Finite definitions and switching input

All graphs are finite, free and zero field; pair couplings are finite and nonnegative. The two vertex sets are disjoint, and vu is their only joining edge. The sources g and h are fixed and nonnegative, and may vanish. Every variance or potential in an induced remainder retains the original surviving source coefficients. A deleted potential endpoint is zero.

The quantity Gamma is the expectation of the squared loss, not the square of the mean loss. The expectation is over two independent original sourceless integer currents. Every root is physically retained, even if it is isolated. Those conventions cover t=0, missing endpoints, disconnected cores and zero source vectors.

For a fixed root z, HP(15b) gives G_K(r,s)-E^{00}G_{K minus C_z}(r,s)=H_rs({z}). The finite switching identity HP(18) gives H_rs({z})=G_K(r,z)G_K(s,z). Switching changes the pair of source sets (r triangle s, empty) into (r triangle z,s triangle z); the connection to z needed for switching is automatic on the latter source pair. This includes r=s, z=r and z=s, since physical labels remain when parity sources cancel. No division by a vanishing two-point function is necessary.

Taking r=s=x gives P^{00}(x in C_z)=G_K(x,z)^2. Summing the same kernel identity with the original coefficients a_r a_s gives E[V_K(a)-V_{K minus C_z}(a)]=F_z^K(a)^2. These are precisely BG3. Ordinary ferromagnetic domain monotonicity, together with nonnegative coefficients and zero extension at removed vertices, gives both losses in BG4. There is no fourth- or higher-cumulant sign premise.

## 3. Independent spin and current bridge factorizations

In an isolated zero-field core, its distinguished spin is uniform. Conditional on the spin configuration of A, summing exp(J sigma_v sigma_u) against the independent B law gives cosh J. Therefore the tilted marginal on A is its unchanged isolated law; the same argument holds for B.

For a in A and b in B, the numerator after expanding the bridge factor is
cosh J E_A sigma_a E_B sigma_b + sinh J E_A(sigma_a sigma_v)E_B(sigma_u sigma_b).
The first term vanishes by spin flip. Division by cosh J gives t G_A(a,v)G_B(u,b). Independently summing the original source coordinates yields the exact variance V_A(g)+V_B(h)+2tFQ in BG5. If a bridge endpoint is deleted, the remaining graphs are independent and the corresponding potential is zero. No source coefficient is altered to obtain that statement.

For each sourceless integer current on the joined graph, summing all source parities in A forces the unique crossing count to be even. Conversely an even bridge count and independently sourceless restrictions on A and B give precisely every allowed global current. The one-current bridge normalizer is cosh J. Hence the two core-current pairs and the two even bridge counts factor under the actual normalized double-vacuum law.

Each even bridge count is zero with probability 1/cosh J. Thus their union-occupancy indicator eta has parameter 1-cosh(J)^(-2)=t^2 and is independent of both complete core-current records. This is an exact product decomposition, rather than a comparison or an FKG assertion. It includes J=t=0 without a limiting argument.

## 4. Complete loss and the cubic polynomial

Fix z in A, sample the core components C=C_z^A and D=C_u^B independently, and use L, Delta, L_B and E={v in C} from BG7. The root component in the joined graph is C unless both eta=1 and E occur, in which case it is C union D.

The subtraction must retain the spin interaction even on current records with eta=0. The three cases in BG9 do so:

- If v is not in C, the spin bridge remains in the induced remainder. Its cross covariance changes from 2tFQ to 2tF_v^{A minus C}(g)Q, giving exactly 2tQ Delta.
- If v is in C and eta=0, B remains intact but the bridge endpoint v is removed. The cross variance 2tFQ is lost even though the sampled bridge current is empty. Here Delta=F.
- If v is in C and eta=1, the same cross term is lost and B additionally loses its rooted component D, contributing L_B.

Thus the whole squared-loss observable is the square of L+2tQ Delta+eta 1_E L_B, under one explicitly identified independent coupling of the original law. The component of the marked root and all variances belong to their actual graphs.

The first square has expectation Gamma_z^A(g)+4tQ E(L Delta)+4t^2Q^2 E Delta^2. The additional terms are
2t^2 E[L_B] E(L1_E)+4t^3Q E[L_B] E(Delta1_E)+t^2 E[L_B^2] P(E).
BG3 gives E[L_B]=Q^2 and P(E)=p=G_A(z,v)^2, while Delta=F on E gives E(Delta1_E)=Fp. Substitution yields exactly
Gamma_z^A(g)+4tQ E(L Delta)
+t^2[4Q^2 E Delta^2+2Q^2 E(L1_E)+p Gamma_u^B(h)]
+4t^3FQ^3p.
In particular the final coefficient is Q cubed; the term does not lose a factor of Q.

All coefficients depend only on the fixed isolated cores and their sources. They are nonnegative because L,Delta,F,Q are nonnegative. This proves the degree-at-most-three polynomial and its monotonicity in t, hence in the single bridge coupling J. Derivatives in t through order three have nonnegative coefficients; higher coupling derivatives in J are not claimed to have one sign. Interchanging the two cores proves the rootwise assertion for roots in B.

## 5. Weighted superadditivity and the exact domain scope

Multiplying the rootwise A and B inequalities by g_z or h_z and summing proves BG12. At t=0 the two graph components are independent. A root's current component stays in its own graph, and the untouched graph's variance cancels from the loss, so the weighted quantity is exactly the sum of the two isolated weighted quantities. This also verifies the equality statement at t=0.

For BG13, contract each connected component of H[S] and H minus S. If the resulting crossing graph had a cycle, traversing that cycle and connected paths inside the pieces would give an alternative path around each crossing edge, contradicting the hypothesis that every crossing edge is a bridge of H. Hence that quotient is a forest.

Starting with the disconnected pieces, every added crossing edge joins two different current graph components. The theorem applies successively with those two finite graphs as its cores, including any cycles already internal to them. At each step all source coefficients remain the original ones. In the initially disconnected union a root's Gamma equals the Gamma in its own connected piece, because the variances of all other untouched pieces cancel from the loss. Therefore the resulting rootwise inequality identifies exactly Gamma_z^{H minus S} on the right, even when H minus S is disconnected. Weighted summation gives both terms displayed in BG13, including the H[S] contribution.

For a particular realized deleted set C_w whose entire edge boundary has this bridge property, Gamma_f(H)-Gamma_{f restricted to H minus C_w}(H minus C_w) is thus nonnegative. That is a deterministic comparison of two quantities that have each already averaged their appropriate double-vacuum laws. It is not the sign of the unsymmetrized or fully symmetrized one-partition integrand. It also does not imply that every deletion appearing in the general B_f average satisfies the bridge-boundary hypothesis.

The coordinating investigator's weighted summation observation is distinct from the author's main bridge factorization; the scope of that contribution should remain recorded in the canonical provenance. It does not affect the proof or the reviewer role.

## 6. Attachment-root and leaf identities

At z=v, E is certain, p=1, and Delta=F. Moreover E L=F^2. Substituting those four facts into BG10 gives the linear coefficient 4F^3Q, the quadratic coefficient 6F^2Q^2+Gamma_u^B(h), and the cubic coefficient 4FQ^3. This is exactly BG14.

For the leaf specialization, set B={ell}, h_ell=alpha and g'=g+alpha t delta_v. The sourceless current law on A is independent of its observer source; thus it is the same law for Gamma_z^A(g) and Gamma_z^A(g'). On a sampled C=C_z^A, the loss with shifted source is
L+2alpha t Delta+alpha^2 t^2 1_E.
The actual joined-graph loss is
L+2alpha t Delta+alpha^2 eta 1_E.
Their difference is alpha^2(eta-t^2)1_E, with zero mean conditional on the complete A record and conditional variance alpha^4 t^2(1-t^2)1_E. The cross term with the shifted loss therefore vanishes in conditional expectation. Averaging gives BG15, including its G_A(z,v)^2 factor. This is a special exact source-shift identity; the earlier domain comparisons still use unchanged sources.

At root ell, an unoccupied bridge leaves the root singleton, whose complete variance loss is K=alpha^2+2alpha tF. An occupied bridge additionally removes C_v^A and has loss K+L_A. Independence of eta and the A record, with E L_A=F^2, gives K^2+2t^2KF^2+t^2 Gamma_v^A(g), proving BG16. Expanding it also agrees with BG14 after swapping the two cores. At alpha=0, BG15 leaves every old-root Gamma unchanged, while BG16 gives Gamma_ell=t^2 Gamma_v^A(g). All t=0 and vanishing-source endpoints are therefore covered directly.

## 7. Boundary of the result

The argument uses a single topological bridge in the original finite graph. With multiple crossing edges, individual crossing parities need not be even, neither core-current law need retain the product decomposition, and the spin cross covariance need not factor into the product in BG5. BG contains no missing-case assertion that would bypass those obstacles. A bridge only in a realized occupied-current support does not by itself satisfy the theorem: other original interaction edges still enter the Gibbs and current normalizations. The theorem does not replace the original graph by that random support.

The graph may have arbitrary cycles on either side, but this is not monotonicity under arbitrary cyclic-domain deletion. No infinite-volume limit is taken, and no scale-uniform critical estimate is asserted. In particular the proof leaves the general sign and critical susceptibility-scale negative-part bound for averaged B_f unresolved. It is consistent with PO's negative finite partition integrand and with PA's separate fixed-graph positive mean, neither of which supplies a general domain comparison.

The review is analytic: no numerical experiment is needed to verify BG1--BG16, and no PA driver replay is counted as evidence for the bridge theorem. The full written proof was checked rather than adopting another review's verdict. No frozen proof, code, repository entry or remote reference was modified during this review.

## 8. Final canonical reread and exact two-object binding

After completing the independent reconstruction of the frozen author text, I freshly fetched and completely reread the final canonical work/bridge-gamma-comparison.md, Git blob 985dbca20580c2f592a84de02f0ec4d5ce4a6cfc: 15,250 UTF-8 bytes / 187 LF, SHA-256 c1e6982346508ab15d9ffd48a309edee0ad357d983f2882e2b2f9f9e6df7da86. This review binds that exact final text as well as the frozen 13,667-byte author manuscript identified in section 1. It does not substitute a review of selected edits for the full final reread.

I also fetched and completely read the canonical binding ledger, Git blob 53b2e917b2e3a49e9f8bef508f27cbe0e7bab769: 7,739 bytes / 42 LF, SHA-256 d2bd01c7f2a374df2917da9ae0017ee20d84251ff99c47afa4e87aa5728dda3c. I independently applied all five listed replacements to the exact raw text. Each old passage occurred once, and the result was byte-for-byte the fetched final text. Applying the five inverse replacements in reverse order, each target passage again occurred once, and the result was byte-for-byte the complete frozen raw text. All three objects' UTF-8 byte counts, LF counts, SHA-256 digests and Git blob identities were independently recomputed.

The five changes record the final contributor/reviewer roles and navigation; explicitly distinguish a bridge of the original interaction graph from a bridge of a sampled support; add the exact HP source link; connect the retained raw SM source to its published canonical interface; and record the review and manuscript-storage roles. The original-interaction-graph sentence makes an existing hypothesis explicit and agrees with the independent scope analysis in section 7. It does not extend the theorem. The canonical attribution records frontier_intake's main derivation and root's suggestion to state the two-side weighted corollary; it does not recast this reviewer or root as the author of the bridge derivation.

I separately extracted every displayed mathematical block and every BG tag from both manuscripts. The complete ordered lists are exactly identical: 18 display blocks and 16 numbered tags, BG1 through BG16. The complete textual reread found no other mathematical change and no required correction. The final non-author verdict is therefore PASS on both exact manuscripts.

The binding ledger's statement that the final reread was pending records its own earlier creation time; the completed reread and checks are recorded here. The linked batch34 source index, eventual report text, tree assembly, commit, ref update and publication readback are outside this mathematical review. Their future existence or correctness is not pre-certified by the manuscript's navigation links. This final review was prepared with read-only repository operations; it does not authorize or claim any remote storage or publication.

## 9. Final v2 reread: explicit expectation of squared loss

This section is a subsequent supplement. Sections 1--8 above reproduce the complete earlier frozen review without changing a byte: Git blob a768ce20bf65bb49a1cae7a57c6aef4f5be59923, 15,792 bytes / 101 LF, SHA-256 f2c88e9a1465e389a8c9ac90658784a0a2f88f49d5e3996ce706b01a51681f98. Its references to the final canonical and to 18 unchanged display blocks are the historical checks of version 1, blob 985dbca20580c2f592a84de02f0ec4d5ce4a6cfc. The current final text and current verdict are specified in this section.

After that review was frozen and saved, root identified a necessary notational clarification in BG2. The earlier display put the square outside the expectation's square brackets and could be read as the square of the mean. The intended definition, explicitly stated in review section 2 and used in the complete original proof, is the expectation of the squared loss. The first review reconstructed that meaning but did not flag the ambiguous placement of the square. Version 2 now writes
\[
\Gamma_z^K(a)=\mathbb E_K^{00}\left[\bigl(V_K(a)-V_{K\setminus C_z^K}(a)\bigr)^2\right].
\]
This clarification is necessary for an unambiguous displayed definition. It changes no random variable, law, source convention, theorem hypothesis, coefficient or proved identity. In particular, the proof squares the recordwise loss BG9 before averaging; it does not square its mean.

I freshly fetched and completely reread all 187 lines of the corrected canonical work/bridge-gamma-comparison.md, Git blob 8213e1fa5afd00cb35999bc4655a7598f15f7ca8: 15,430 UTF-8 bytes / 187 LF, SHA-256 fe0a3849f640625b2de3b92ef2de3b3f5007992ed58d3284a9da0bb61d5a8408. I also completely read its full v2 binding ledger, Git blob 4372f10b67767134257860e67b955d629d52c92b: 11,929 bytes / 80 LF, SHA-256 c773fd6b5762ca72cef6efc4d74b0759bdb55861418057f9d599dacfdf5599cd. I independently recomputed both complete identities from the actual fetched texts.

The ledger records seven sequential raw-to-v2 replacements: the five historical changes from section 8, the BG2 bracket clarification, and one opening sentence disclosing that clarification. Every replacement matched exactly once at its proper step. Applying all seven replacements produced the actual complete v2 text byte-for-byte; reversing them in reverse order recovered the original frozen raw text byte-for-byte. Independently applying just the two incremental replacements to version 1 produced version 2 exactly, and their inverses recovered version 1 exactly. No prior immutable object was edited.

Direct extraction and comparison found 18 displayed mathematical blocks in each version. Exactly 17 are byte-identical. The only changed block is BG2, the second display block in document order: only the scope of the square and its grouping brackets is made explicit, while the weighted-Gamma definition in the same block is unchanged. The complete ordered list of 16 tags, BG1 through BG16, is byte-identical. The current review does not claim that all 18 displays remain byte-identical.

The full v2 reread confirms that all BG1--BG16 arguments still use precisely the squared-loss expectation independently reconstructed in sections 2--6. No new numerical calculation or new source theorem is needed for this correction, and none is claimed. The bridge must still belong to the original interaction graph; all finite-graph, nonnegative-source and limitation statements remain as reviewed. There is no new arbitrary-deletion comparison or critical-cubic conclusion.

Final verdict on the exact v2 canonical: PASS, with the necessary notational clarification now present and no further required correction. This supplement and the verbatim complete earlier review form the current integrated review. The earlier frozen review's later one-object storage was separately authorized and completed; this supplemental reread uses only read-only repository operations and does not itself claim or authorize new remote storage, tree assembly, ref changes or publication. The report and publication exclusions in section 8 continue to apply.
