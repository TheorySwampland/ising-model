# Complete non-author review of HM: vacuum multihit deletion

Review date: 2026-10-08 UTC. Reviewer: occupied-proof-review, unit Ising 3.3.2. Reviewed author: branch_energy_audit; the coordinator selected the research question and the complete-component direction. The reviewer did not contribute the HM restricted monotonicity proof, its exploration identities, the covariance criterion or its finite calibration. The reviewer previously supplied separate complete non-author reviews of CK and CO and has authored other current-law results in this unit. Those historical roles are disclosed rather than counted as new independent authorship or review of HM. VC is not being completely reviewed here.

**Verdict: PASS for the stated finite results and the precisely limited calibration.** The complete 159-line HM author manuscript, both complete executable drivers and both complete outputs were freshly read. HM1-HM12 were reconstructed independently. The two existing drivers were replayed without changing their graph or parameter lists, and both exact JSON outputs matched byte for byte. No necessary mathematical correction was found. General multihit domain monotonicity and HM12 remain unproved; the manuscript correctly refrains from using either as a theorem.

This is a full review of the new HM manuscript, not merely a metadata check. It does not certify general current-event association, a current monotonicity theorem covering arbitrary deletions, the complete primary literature, an infinite-volume extension, or a susceptibility-scale second moment for the actual collision-conditioned mass.

## 1. Exact reviewed objects and read scope

All five immutable objects below were actually fetched from TheorySwampland/ising-model and independently hashed before review. Their actual contents, not the author's expectation or a PASS label, were read. The first driver contains 39 LF characters and has no terminal LF, so it has 40 logical lines; its author's LF metadata is correct. The other listed text objects end with LF.

| Object | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| HM author manuscript | 82d1d793d34429aad32baa3009171c6ab87b2f7f | 12559 / 159 | 0543dcd6fe0ca4aee5e35abf93a7db16c7c93e0a7981281a43309cfb3a6b5423 |
| Exact comparison driver | 0621099668c9696190eebab52e6f1c993d091ef1 | 2822 / 39, no final LF | 0f8294d3fd68bf4eb6fd7e1212fc88cc00d9b5f9dfc7ca9dc84e64501ebf754a |
| Exact comparison output | 0fb81af49b0febe3c3d1a1e036431cf0a6e1fc7d | 5626 / 369 | 252e18bd5bceeeee982bf41262a35088e05c268244781c52aaaf846c2e483818 |
| Independent-normalization verification driver | d614196a72847254b245540e38487de52139d00c | 4051 / 60 | 5313c36538c713f6c29dd807832b5d8ac8db754cd1f12d6ec6dcbb9f601da72e |
| Verification output | eb67573efbc0cc00150a884f2b3d70bf94badd98 | 305 / 7 | e29306fdab5d17303a5b438022dd30113a634eacbce9b5352aac1659f5a8816a |

The HM author manuscript has 15 displayed mathematical blocks and the 12 numbered tags HM1-HM12. Its original storage-history statements are historical author-freeze text: the subsequent actual existence of these loose objects is recorded above. They do not by themselves assert attachment to a published tree or ref. No canonical replacement was presumed while reviewing this raw version.

The necessary CK input was freshly fetched at actual canonical blob e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6, 35663 bytes / 352 LF, SHA-256 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7. The present fresh reading was bounded to lines 41-79, the labelled-copy/residue edge-weight mechanism, and lines 159-219, the deterministic vacuum-cloud setup, three-visit estimate, same-component estimate and surrounding distinctions. The reviewer had earlier completed CK's full independent review, but does not call this bounded reread another full CK review. The relevant CK arguments were reconstructed for the uses below. No new full HP, CO or VC audit was performed.

Primary-source scope was checked by fresh web reads, separately from the HM author's own reading history. In Klausen's ALEA paper at https://alea.math.cnrs.fr/articles/v19/19-07.pdf , the adopted fresh scope is extracted lines 0-118 and 446-459: title/date, the sourceless traced laws, Question 1.1, Table 1.1 and the Question 5.1 discussion. The retrieved extraction has 770 lines, and no full-paper review or full-byte PDF hash is claimed. In Duminil-Copin, Lis and Qian at https://www.ihes.fr/~duminil/publi/2021XORII.pdf , the fresh adopted scope is extracted lines 1090-1266, including the complete statements and proofs of Lemmas 3.2 and 3.3. The retrieved extraction has 4959 lines; the rest of that paper is not an input here. Surrounding search/open snippets do not enlarge these declared audit scopes.

The author's repository title inventory and its 3698-entry tree were not freshly repeated by this reviewer. Their mention in HM is a record of the author's bounded intake, not a premise of HM2-HM12 or independent evidence of a theorem elsewhere.

## 2. The finite law and the two different activities

Let H be a finite zero-field ferromagnetic graph, with its original sourceless integer-current partition function
\[
 Z_H=\sum_{\partial n=\varnothing}\prod_eJ_e^{n_e}/n_e!.
\]
The probability of a pair of currents is their product weight divided by Z_H^2. All isolated vertices remain present. A root's component is the component of the full positive support of n_1+n_2; it includes the root even if no incident edge is occupied. All sums are finite at the level of vertices, and the current-weight sums converge absolutely at finite couplings. Zero couplings can be reached continuously. The event in HM1 is a multiple-target hit in this double-vacuum law. It is neither an odd-current component nor a collision-conditioned sourced-current event.

For a specified complete component C_x=C, each crossing edge has zero count in BOTH currents. Its weight is exactly c_H(C) Z_{H\setminus C}^2/Z_H^2, where c_H(C) is the product-current connected activity on H[C]. A pair of sourceless currents on C and an independent pair on its complement reconstruct the original event after setting all crossing counts to zero; there is no missing boundary partition factor or factor of two. Singleton C is included. Summing over C containing x and avoiding T proves HM2. If x is already a seed, the complement event is empty and the hit probability is one.

For an edge e incident to T, a component C avoiding T cannot contain both endpoints of e. Thus c_H(C) does not depend on J_e. If both endpoints survive outside C, logarithmic differentiation of the ratio gives
\[
 2\partial_{J_e}\log Z_{H\setminus C}
 -2\partial_{J_e}\log Z_H
 =2(G_{H\setminus C}(e)-G_H(e))\le0.
\]
Here \partial_{J_e} log Z_H=G_H(e), with Z_H the integer-current partition function. Ordinary finite GKS monotonicity compares the free induced-complement correlation with the full-graph one. If the edge is missing from the complement because an endpoint lies in C, its numerator derivative is zero instead. That also gives a nonpositive derivative because G_H(e)>=0. These are finite sums over vertex subsets; disconnected C may simply have zero activity. It is unnecessary to logarithmically differentiate a zero activity.

Every nonnegative summand of the avoidance probability is therefore nonincreasing in a target-incident coupling. The avoidance probability decreases, and the hit probability increases, proving HM4. This is spin-correlation GKS applied to a partition ratio, not FKG for current supports. No source insertion or arbitrary current-event switching has been used.

The root-incident conclusion cannot be obtained from that first activity decomposition: an edge incident to x may lie inside C_x and change its connected activity. HM correctly changes the exposed object. Let C_T be the union of ALL components meeting T. For a specified C containing T, the internal activity d_{H,T}(C) counts every internal current pair all of whose components meet T. The event C_T=C requires zero crossing currents, and the exterior is an unrestricted fresh double vacuum. On avoidance of x, the summation only uses x outside C. An edge incident to x is then never internal to this d-activity, so its coupling enters only the same partition ratio. The derivative argument applies and proves root-incident monotonicity too.

This second activity generally describes several components, not one connected component. Replacing d_{H,T} by c_H would lose valid records. The text keeps that distinction. If T is empty, C_T is empty, the sole avoidance term is one, and the hit probability is zero; if x belongs to T, the hit probability is identically one. Graph disconnection, isolated seeds, seed/root coincidences and zero observer weights cause no exception.

## 3. The restricted vertex deletion theorem

For a deterministic D contained in T, reduce all couplings of edges incident to D to zero one at a time, keeping the full vertex set, the original seed set T and the original observer weights during that operation. Each changed edge is target incident and therefore covered by HM4 for every observer root. The original mean cloud mass is no smaller than the resulting one.

In the resulting graph every vertex of D is an isolated seed and contributes exactly its observer weight. All other current edges have the original double-vacuum law on H\setminus D, and the remaining seeds are T\setminus D. Consequently
\[
 \mu_H(T)\ge\sum_{z\in D}g_z+
          \mu_{H\setminus D}(T\setminus D).
\]
This is the stronger HM6, and dropping the nonnegative isolated-seed term gives HM5. The equality at the completely cut graph justifies restricting the observer and seed set together; no observer mass is silently transferred.

A typical whole component discovered from a seed can contain many vertices outside the original T. Deleting that whole set may change internal activities of avoiding components, so the preceding target-incident argument does not apply. The manuscript expressly maintains this restriction. Even the additional root-incident monotonicity covers only a specified observer root's incident edges, not all edges removed by an arbitrary explored component. No general domain theorem follows by iterating the restricted result with a silently enlarged seed set.

## 4. Complete exploration and the weighted covariance identity

Fix a root z and expose its complete component C_z, including enough internal record and its zero crossing edges to apply exact current factorization. Given this record, the two remaining currents on the induced complement are fresh independent vacuums. The hit indicator I_z is already determined. The original cloud decomposes into X_z I_z plus the cloud in the complement with seeds T\setminus C_z and the restricted observer. Taking conditional expectation and then total expectation gives
\[
 E R_z=\mu_H(T)-E[X_zI_z].
\]
This is HM8. It holds for every root, including a seed, and makes no pointwise comparison between \mu on two deterministic domains. Conditioning only on the vertex set rather than its full internal record gives the same remaining law by summing that record, since the factorization is independent of its particular current counts.

For a fixed ordered list of distinct deterministic seeds, a step already covered by earlier revealed components has zero new mass and zero drift. At any other step the next root is a remaining seed, so its whole newly revealed component belongs to the cloud. The same factorization in the current remaining graph yields
E[R_i|F_{i-1}]=R_{i-1}-m_i.
All these variables are finite and integrable. Thus R_i is a nonnegative supermartingale. The total of revealed cloud mass plus R_i is the conditional expectation of the final cloud mass and hence is its Doob martingale. HM9 has exactly these meanings. It does not assert that R_i decreases on every realized history, and it does not supply stochastic domination of arbitrary deleted-domain clouds.

For the exact square, use M=\sum_zg_z I_z and expand M^2 by selecting the first ordered observer z. If I_z=1, the part in z's own component has mass X_z. The mass in the other components has conditional mean R_z. Thus
\[
 E M^2=\sum_zg_zE[X_zI_z]+\sum_zg_zE[I_zR_z],
\]
with every ordered pair and every diagonal included. The first term is the same-component contribution, the second the different-component contribution. This independently reconstructs HM10 without a monotonicity step.

Set p_z=E I_z, q_z=E[X_zI_z] and \mu=\sum_zg_zp_z. Here q_z is HM's local mass mean, not an Ursell tensor, not an auxiliary joining probability and not a spin-channel benchmark. The exact covariance expansion is
\[
 E[I_zR_z]=p_zE R_z+\operatorname{Cov}(I_z,R_z)
         =p_z(\mu-q_z)+\operatorname{Cov}(I_z,R_z).
\]
Multiplying by g_z and summing proves HM11:
\[
 A_{\rm different}
 =\mu^2-\sum_zg_zp_zq_z+
             \sum_zg_z\operatorname{Cov}(I_z,R_z).
\]
Accordingly A_different<=\mu^2 is equivalent, with exactly the same law and weights, to HM12. The subtraction has the sign and coefficient displayed; no unweighted tower identity permits its covariance term to be omitted. Since all terms are finite, the equivalence involves no limiting or integrability qualification.

A pointwise bound R_z<=\mu on each hit component would suffice, but HM12 is only an averaged inequality and can hold without every such pointwise comparison. The manuscript proves neither. A nonnegative or nonpositive sign for the covariance is not inferred from GKS. This is a useful exact location of the missing estimate, not its solution.

## 5. CK's same-component estimate and the conditional improvement

The bounded CK reread uses the same deterministic finite H, observer g and geometric seed set T as HM. Singleton switching gives P^{00}(t connected to z)=G_H(t,z)^2. Its three-visit bound is
\[
 P^{00}(t,z,w\hbox{ in one component})
 \le2G_H(t,z)G_H(t,w)G_H(z,w).
\]
The CK proof retains repeated labels. For distinct z,w it obtains the bound from the complete two-spin prediction identity and the exact finite hitting inequality, with its nonnegative partition-ratio remainder; for z=w, singleton switching handles the diagonal. This prior nontrivial hitting input is explicitly retained from the already reviewed CK chain, rather than asserted as positive association of an arbitrary event.

For each seed t let v_t(z)=sqrt(g_z)G_H(t,z) and L=diag(sqrt g)G_H diag(sqrt g). The same-component observer sum is at most
2\sum_{t in T}v_t^T L v_t<=2\Lambda\sum_{t in T}\|v_t\|^2=2\Lambda S_T.
The covariance matrix is positive semidefinite, and all matrix/vector entries and weights in this sum are nonnegative. This gives the exact CK same-component contribution cited in HM. It is valid for g=0, disconnected graphs and seed/observer coincidences.

If HM12 were proved, the different-component term would be at most \mu^2, giving E M^2<=\mu^2+2\Lambda S_T as stated. Without HM12 the prior CK bound uses S_T\mu instead of \mu^2, obtained by a singleton union bound and ordinary two-point GKS after exposing a component. Replacing that union-bound budget by the smaller true mean is exactly the unproved improvement. HM's distinction is correct; no new scalar bound at that strength has been silently claimed.

## 6. Exact five-state law behind the calibration

The numerical records are exact finite Ising/current computations, not arbitrary covariance witnesses or count-truncated current sums. Here is an independent reconstruction of their probability law.

For a fixed total multiplicity k, label its edge copies. With no physical sources, a coloring into two even currents exists precisely when k has even degree at every vertex. The number of such colorings is 2^{m-|V|+c(k)}, where m is the total number of copies and c(k) includes isolated components. Orienting the copies so that their signed divergence is zero modulo four gives a binary incidence system of the same rank and compatibility. Each compatible orientation contributes the same factor product_e J_e^{k_e}/k_e!. Therefore the total-multiplicity law of the divergence-zero directed-count representation is exactly the original double-vacuum total law. This is the zero-charge instance of CK's labelled-copy mechanism, and has no four-source normalization or collision conditioning.

On one edge, summing directed counts with residue r modulo four gives c_0=cosh^2 J, c_1=c_3=sinh J cosh J and c_2=sinh^2 J. For residue zero, the unique empty configuration has weight one; the remaining positive-even weight is sinh^2 J. Dividing by the common cosh^2 J, the five residue/support weights are therefore
\[
 (1-t^2,\ t^2,\ t,\ t^2,\ t),
 \quad t=\tanh J,
\]
for (closed,0),(open,0),(open,1),(open,2),(open,3). For t=r/s, multiplication by the harmless common denominator s^2 yields exactly
(s^2-r^2,r^2,rs,r^2,rs).
They are constrained only by zero residue divergence at each vertex. Thus the finite enumeration integrates all integer-current magnitudes exactly.

Deleting an edge gives only the absent state of weight one. Its common denominator must also be omitted, as the code does. On an existing edge, zero residue does not imply a closed edge: the separate open-zero state is essential, and it is correctly included. This prevents confusion between the total odd graph and the full occupied support being tested.

For completeness, write
h_S=\sum_{\partial\eta=S}\prod_{e in\eta}r_e\prod_{e notin\eta}s_e
over binary high-temperature subgraphs of the retained graph. If Q is the product of the retained denominators s_e, then h_empty/Q is the high-temperature sourceless sum. The five-state raw normalizer is h_empty^2, because the original double-current normalizer divided by product cosh^2 J is the square of that high-temperature sum. Furthermore G_H(a,b)=h_{ab}/h_empty. These formulas explain the separate verification driver's integer comparisons and their normalization; no numerical approximation is required.

## 7. Complete code audit and exact replay

The comparison driver uses K4 edges in the fixed order (01,02,03,12,13,23). It retains the three uniform tangent values 1/2, 1/10 and 9/10 and five explicit inhomogeneous six-edge assignments. Its recursion enumerates every five-state edge assignment, updates and restores divergence modulo four exactly, discards nonzero divergences, constructs the positive-support partition by union-find, and accumulates BigInt weights by component-mask partition. Integer union-find and bit masks are safe for the four vertices used; there is no floating-point use in a weight, comparison or probability.

For every full and one-edge-deleted graph, the hit numerator selects the unique support component containing observer x and tests whether its bit mask intersects T. Probability comparisons are cross-multiplied over the positive exact normalizers. The rational-output routine reduces numerator and denominator by their greatest common divisor, including zero cases. Selecting a minimum uses exact cross-products rather than rounded decimals.

There are 8 assignments times 6 deletions times 4 observer roots times 7 nonempty target subsets avoiding that root, giving 1344 comparisons. Target sets containing the root are omitted only because their hit probability is identically one. The full graph has all 15 set partitions represented; the output's 274 allowed five-state arrays are accepted edge-state configurations, not 274 partitions and not integer-current configurations.

The verification driver repeats the same fixed parameter list, then separately computes the high-temperature boundary sums over all retained binary edge subsets. Across 8 full graphs and 48 deletions, it checks all 56 raw normalizers against h_empty^2 and all 6 unordered distinct vertex pairs in each graph against (h_ab/h_empty)^2, giving 336 singleton checks. These verify a normalization and source-boundary interface distinct from the five-state enumeration itself. They do not add any graph or parameter search, and singleton checks alone would not prove all multihit probabilities. The coefficient-level law argument above supplies that identification.

Both complete drivers were executed exactly as supplied as JavaScript function bodies. JSON.stringify(result,null,2) plus one LF reproduced the complete comparison output and the complete verification output byte for byte, including the hashes in Section 1. Both replay checks succeeded. No changed driver, additional parameter family, larger graph or optional numerical search was run by this reviewer.

All 1344 tested full-minus-deleted values are nonnegative. The uniform-half example was also checked directly from the displayed rationals:
13/16-37/49=(637-592)/784=45/784.
Its first selected minimizer deletes edge {0,1}, observes x=2, and has target bit mask 11, namely {0,1,3}. The output's other seven rows and their exact rational minima were read; no unsupported asymptotic conclusion is attached to them. A finite positive list is compatible with either a general theorem or a counterexample elsewhere, exactly as HM states.

## 8. Primary-source and scope assessment

Klausen's 2022 paper explicitly poses set-connectivity and general double-current monotonicity questions, while distinguishing them from the known two-vertex connection identity. Its table and discussion do not provide a double-current counterexample. Failure of a sufficient Holley criterion or of the FKG lattice condition is not by itself failure of positive association. This is a historical claim at that paper's date, not a claim that the entire literature through 2026 has been searched.

The bounded Duminil-Copin--Lis--Qian read confirms that Lemma 3.2 assumes a deterministic graph separation for the couplings it compares. Its proof exposes complete components and uses a partition ratio; Lemma 3.3 concerns specified source insertion. Neither statement licenses arbitrary graph deletion after sampling a component. The paper's broad surrounding association sentence is not used here to supply a theorem or counterexample. HM independently writes the restricted activity argument actually needed, so its finite conclusion does not depend on resolving that broad prose.

No contemporary global literature survey, unpublished result, full primary-paper reproof or claim of methodological priority is part of this verdict. The author's limited title inventory is not upgraded into such a survey.

## 9. Final mathematical assessment and remaining obligations

HM provides three sound finite conclusions: target-incident and root-incident coupling monotonicity by two distinct exact activities; deterministic deletion of seed vertices with the stronger isolated-mass term; and complete-component expectation/martingale identities together with the exact weighted covariance criterion for a sharper different-component bound. Its rational K4 list is correctly normalized actual Ising/current calibration, not a general proof.

The new covariance criterion HM12 remains a genuine missing averaged inequality. HM8 does not imply it, GKS supplies no sign for its covariance term, and no arbitrary sampled-component domain monotonicity has been established. The note does not turn CK's potentially redundant S_T into the true mean without that missing step. It does not certify VC's open averaged second-moment budget, give a positive conditional critical quantile, remove the original collision probability on unconditioning, or prove the non-Gaussian conformal limit.

At this review freeze, no HM manuscript or code was edited, and no remote blob, tree, commit, ref or Forum message was written by the reviewer. The report is a complete in-memory artifact awaiting the coordinator's exact final binding or separately authorized storage. The raw HM identity in Section 1 remains frozen; a later canonical prose adaptation must be read and checked explicitly rather than silently presumed equivalent.

## 10. Final canonical binding and the reviewer's K4 scope observation

The preceding 23938 UTF-8 bytes / 165 LF of this report are the exact frozen raw-review prefix, SHA-256 588270f0be42faef7d275807d866a308db7bde560819658ec5eb8772345e8fe4, computed Git identity 7ac8df0a9c930499cc919c98f2c02b5ba44990e1. No earlier sentence was rewritten when adding this final record. This prefix identity is not a claim that the raw review was separately stored as a Git object.

The final canonical manuscript was actually fetched and freshly read in full, all 159 lines, including the new scope paragraph. Its intended repository path is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/vacuum-multihit-deletion.md. The complete exact binding JSON was also fetched and read, not merely its success fields.

| Final object | Actual Git blob | Bytes / LF | SHA-256 |
|---|---|---:|---|
| HM canonical | 683f139532c1516043f5971380bff6611a320553 | 13510 / 159 | d0dc44c2c0cfc4928406f53b726c2054c8c031a828a317f2927e67315895567a |
| Four-replacement binding | 25fce6f33c511420b7a898d750f6ca6ce73268a4 | 5487 / 59 | bea7c81aaebc9f2678cdf549a1955c50cad014fd4abe568a24ff77f263754beb |

I independently applied all four replacements to the actual raw manuscript and obtained the complete canonical bytes and all recorded digests. I then applied the inverse replacements in reverse order to the actual canonical string and recovered the complete original 12559-byte raw manuscript and its original digest. Each replacement target occurred exactly once in each direction. The only changed logical lines are 3, 138, 150 and 152: role/navigation; the calibration scope paragraph; the historical storage/reproduction paragraph; and the table header identifying actually preserved blobs. All 15 displayed mathematical blocks and all 12 HM tags compare byte for byte equal. The HM1-HM12 assumptions and derivations are unchanged. This was checked against the strings themselves rather than inferred from the binding JSON's booleans.

The calibration paragraph contains a genuine additional scope diagnosis supplied by this reviewer after the raw review was frozen. If T is a singleton, the tested hit probability is G_H(x,t)^2, so ordinary GKS settles deletion monotonicity without a new multihit theorem. If |T|>=2 and x is not in T, then on four vertices the complement of {x} union T has at most one vertex. Every nonloop edge is therefore incident to x or to a seed and is covered by the two restricted activity arguments in Section 2. These cases exhaust all 1344 existing comparisons. An edge with both endpoints outside {x} union T in a genuinely multiple-target case requires at least five vertices.

Accordingly the K4 computation is a law/code calibration in covered cases; it is not even a test of the remaining interior-edge/multiple-target configuration. This strengthens the scope warning without contradicting the raw conclusion that a finite successful list is not a general proof. It required no new numerical experiment. The canonical text explicitly credits this observation to the reviewer, and the coordinator separately reported reconstructing its elementary counting argument. I do not label my own added scope observation a second independent non-author contribution review. My non-author verdict on the unchanged HM1-HM12 core and code remains separate from this disclosed review-side clarification.

The canonical history accurately distinguishes the later preservation of loose immutable objects from path publication in a commit and preserves the first driver's absent terminal LF. The coordinator's later proposed seed-mean and optional-seed variance refinements are not present in this canonical manuscript, are not premises of this review, and are not pre-certified by this PASS. HM12 and the general multihit monotonicity question remain open.

**Final verdict: PASS for this exact canonical HM, with the reading scope, attribution and limitations above.** The complete final review is intended for work/review-vacuum-multihit-deletion.md in this unit. At its freeze no review blob, tree, commit, ref or Forum write has been performed by this reviewer during the HM task. The mathematical review and exact final binding are complete; any subsequent narrowly authorized preservation or publication must be recorded as a later action.
