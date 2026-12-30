# Complete independent review of IDU029 v2: iid dilution and a quenched uniqueness window

2026-10-12 UTC. Unit **Ising 3.3.7**. Reviewer and sole author of this review: **audit_020**. Mathematical contributors to the reviewed manuscript: **root** and **audit_response**. This is one new, complete, noncontributor, nonblind mathematical review of the final **v2** object. The v1 correction round and this full v2 reassessment are parts of the same review, not two independent votes.

**Verdict: PASS for the exact v2 objects below, with no remaining required changes.** The proved result concerns externally sampled iid induced graphs and their actual zero-field Gibbs laws. It gives an explicit almost-sure uniqueness window for each fixed retention parameter. It does not supply an original Ising-generated environment law, a positive response floor, a scaling-field theorem, or a solution or refutation of the original problem. The original problem remains **OPEN**.

## 1. Exact objects, complete reading and the single revision

The objects personally read in their entirety and mathematically assessed are the entire [main](iid-dilution-uniqueness-window.md), all ten sections, IDU1–IDU34, all unnumbered proofs and source/scope statements, and the entire [pre-acceptance handoff](../msg/iid-dilution-uniqueness-window.md), all eight current sections, including its explicitly preserved historical v1 prefix.

| Object | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| Final v2 main | 31,326 / 354 | fc48a0fc38cad2adf7a8a1763d4fbe5979e8a6c8 | c28cf2915a0158da26e94ccf8a8905eed59821249fddc3d10343bf053a02b3cd |
| Final v2 pre-acceptance handoff | 18,603 / 134 | f56617678ab55fa90be21852a7294b012c8592ba | af4d0964eab5055ef986b78d1948bddc5796bb9f78261515b8d65e1ed1aa1761 |
| Historical v1 main | 31,204 / 354 | e63a3c9758a1ad9ab756ccb19f3236abaf0e2597 | 690fc038ecc00686b3bf3a9b471a09a3b1c7b63077799a2acbbe586f42e378ea |
| Historical v1 handoff / exact first 96 LF of v2 handoff | 14,849 / 96 | 167407e80480a08d0db0f953df1d957cc0aa5203 | da41a0b5f4026482d293fe70150ae93bb5b70b857534c38b5624fea12217c507 |

All four byte objects have CR count zero and a terminal LF. Git identities were computed from the raw bytes with the canonical blob header, rather than treating a filesystem path or reported title as an identity. The final author objects were actually rechecked against the delivered v2 metadata. Applying the three exact reverse replacements disclosed in handoff §8 to the current main in memory, each with occurrence count one, actually recovered the complete v1 bytes and both hashes above. The current handoff's first 96 LF were actually hashed and exactly recover its historical v1 identity. No author file was modified for that verification.

The reviewer first actually read v1 main LF1–180 and 181–354 and pre-handoff LF1–96, together with the necessary original sources. One required source-description correction was reported: main LF336 called FV Lemma 3.23, extracted LF2203–2329, a free-limit proof; preserved handoff LF81 called it a free passage. The original passage proves a finite-volume boundary-order comparison, including the free-boundary case, and does not construct an infinite free state. The author accepted this correction, revised the main's source phrase and two version markers, and appended a precise retraction of the old handoff wording. The author reported actual reopening of that original passage and final complete v2 self-reading followed by the 21:06:05 UTC clock. That author record is not the reviewer's own read or an independent vote.

After v2 delivery the reviewer actually read its complete main again in LF1–180 and 181–354 and its complete handoff LF1–134. An intervening exec-server recovery produced no text from three attempted reads; those attempts are explicitly not counted as reading. The queued single read eventually returned LF1–180 successfully, after which the remaining main and full handoff reads succeeded. The final verdict binds this complete v2 reassessment, not only its textual difference from v1. The mathematical statements and proofs IDU1–34 were unchanged by the source correction.

## 2. Noncontributor status, prior roles and actual source ledger

Before opening IDU, the reviewer confirmed no prior reading of this candidate and no contribution to its formation. Root and audit_response formed the theorem and its proof. The reviewer did not supply a new proof or coauthor the revised source sentence; identifying an inaccurate attribution during review does not convert this role into an author role. The author’s correction was assessed against independently read original text.

The reviewer's earlier roles include coauthoring MSC/MSIL and reviewing FPO, MIO, AMJ, PSB and IDF, together with bounded source intake and assembly-scope checks. Those are disclosed historical roles. In particular, the immediately preceding IDF review supplies a genuinely retained complete reading of the old published IID source, but IDF itself is expressly not an IDU premise. Neither the old IID vote, the IF reading, the IDF vote, nor any assembly check is a second vote for IDU.

| Actual original object | Immutable identity or official location | Reviewer's actual reading and use |
|---|---|---|
| Ising 3.3.10 IID canonical main | Commit ebf4cedc367189b9a986ad778e154d7a9c007c38; [IID]; blob 615582b90d2eca18aeb209d320f37ee351b6e65c; 20,454 B / 219 LF; SHA256 7fb8cb5d5304b2efb165529e6be5dcc2a7ab5e075a38f301b4eea0019add225d | Retained actual whole reading from the immediately preceding IDF review, LF1–115 and 116–219, including the actual native acceptance at LF219. The stored exact UTF-8 bytes were rehashed during IDU and matched. This is not relabeled as a fresh IDU remote fetch or fresh whole reading. |
| Ising 3.3.10 IID complete review | Same commit; [IIDR]; blob e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8; 29,536 B / 320 LF; SHA256 059445adb4663b2174c4676ab77038a34aa573c4c7b271c7ffac50264c4ee452 | Retained actual whole LF1–160 and 161–320 reading, all fourteen sections. Exact retained bytes rehashed during IDU. Its historical target is a different pre-adoption main; no newly recovered old pre-adoption byte object is claimed. |
| Own IF main | Commit fb22c4ebe822a3ba4c148fbdf56de3b2516a333e; [IF]; blob aa38b75deb4bfb22ef40f08631ab311bac009acb; 12,473 B / 159 LF; SHA256 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | Fresh original GitHub-plugin retrieval and complete actual LF1–159 reading for IDU; original §2 attribution and the distinction from the new iid window checked. |
| Geoffrey R. Grimmett, Correlation inequalities for the Potts model | [GR], arXiv:0901.1625v2; displayed v2 date 28 March 2016 and manuscript date 2 December 2015; eight pages / 527 extracted lines | Fresh direct original text read. Adopted domains: model LF44–128; statements LF129–202; complete Theorem 3.5 proof LF227–344; complete Theorem 3.6 proof LF345–380. The initial return displayed LF0–501; the unread end is not called a whole-paper read. |
| Friedli–Velenik, Ising chapter | [FV], official author-book PDF, revised 22 August 2017; 88 pages / 8,924 extracted lines | Fresh direct original statement/proof reads, detailed in the following table. No full-chapter, local PDF byte identity or pixel-level inspection is claimed. |

The old IID review binds pre-adoption main blob 4e21b937639e5907fb565b0855b86d223612b739, 19,394 B / 219 LF. The directly read canonical main records the author's actual review reading and acceptance. An earlier optional fetch of that old pre-adoption blob returned 404; it is not represented here as a successful reading or a bytewise historical reconstruction. The full canonical main and complete review were actually read, and the only inherited mathematical mechanism needed in IDU is reconstructed in its own §§2–4.

| FV adopted domain | Actual extracted lines read sufficiently to include the complete used statement/proof |
|---|---|
| Finite free and fixed-boundary normalization | 36–108 and 172–293. This is not a claim of a fresh continuous 36–281 read. |
| Finite-volume boundary order, including free boundary | 2203–2329, including the closing free-boundary comparison. This is the corrected source description. |
| Plus-state construction and cofinality | 2384–2533. |
| Homogeneous uniqueness proof | 2658–2765. The homogeneous single-site reduction is background only; IDU proves the inhomogeneous all-site criterion separately. |
| Positive-field/plus convention and critical definition | 2788–3059, including Proposition 3.29, Remark 3.30, Lemma 3.31 and Definition 3.32 and their relevant complete proofs. The small extraction gaps at 2971–2976 and 2992–2993 were actually filled. |
| General-interaction GKS proof | 4922–5176, including the model, Theorem 3.49 and both complete displayed proofs. The bridge at 5011–5071 was actually read. |
| Finite heat-bath and ordered stationary coupling | 6193–6344. The bridge at 6267–6304 was actually read. |

These are source-text reads, not merely reads of the author's source ledger. They do not turn cited historical random-cluster, Kelly–Sherman, IHR, DSS, ADS or other ancestors into freshly read proofs. The source author's unsuccessful original-1968 Kelly–Sherman retrieval is not represented as a successful retrieval or as an attempt personally made by this reviewer. The preceding DCT source read is unnecessary for IDU; no DCT susceptibility or critical-continuity theorem is adopted here. The bounded UG source intake saved for a possible later batch is likewise not an IDU premise.

## 3. Exact graph, boundary, normalization and critical convention: IDU1–9

The finite exponent in IDU2 is the stated unordered nearest-neighbor unit-coupling Ising exponent, with each internal edge once and each crossing edge once by its inside endpoint. Actual plus boundary pins retained sites of the same deterministic \(D\) outside the box. Deleted sites inside the box have no interaction or boundary term and are independent fair spins. Summing them gives a factor \(2^{|\Lambda\setminus D|}\) in both numerator and partition function, so the retained-spin marginal is precisely the desired individually normalized induced-graph Gibbs law.

For an observed deleted site the auxiliary magnetization is exactly zero. For a retained site it is the actual physical plus magnetization. Finite GKS supplies its nonnegativity, and a spin is bounded by one; therefore \(0\le M_{\Lambda,\beta}^{D,+}(x)\le D_x\) holds with the stated convention. There is no undefined evaluation of a spin absent from \(D\), and no implicit conditioning on root retention or division by \(q\). The handoff's indicator notation is properly explained by the main's zero extension.

The pure critical convention IDU1 is compatible with the usual vanishing-positive-field convention in the directly read FV material. Pure plus states are translation invariant by their construction and cofinality. The new proof uses only \(m^+(\beta)=0\) for \(\beta<\beta_c\), following the stipulated threshold and nonnegative monotonicity; it does not insert the unneeded value at \(\beta_c\), finite susceptibility, or a quantitative critical estimate. Finite \(0\le\beta<\infty\), externally sampled iid \(q\), and the actual same-\(D\) boundary are maintained through the theorem.

The endpoint \(\beta_*(q)\) is an explicit lower bound for the possible quenched nonuniqueness threshold, not an assertion that the actual threshold is finite or equals this bound. Every probability-one assertion quantifies over environments for one fixed \(q\). These conventions match both the main and the complete handoff.

## 4. Full finite GKS proof, overlap and repeated labels: IDU10–11

The expansion proof of the first correlation inequality is correct for a finite collection of nonnegative spin-product coefficients, including positive singleton fields and repeated parameter supports. Each uniform spin sum after expansion vanishes or is nonnegative, because parity either leaves an odd coordinate or reduces the integrand to one. Absolute convergence on the finite spin space permits the displayed expansion.

The duplicate-spin identity for the covariance is exact. With \(\tau_i=\sigma_i\sigma'_i\), the map \((\sigma,\sigma')\mapsto(\sigma,\tau)\) is bijective, and \(\sigma'_C=\sigma_C\tau_C\). The factor outside the inner sum is \(1-\tau_B\ge0\); every inner coefficient is \(K_C(1+\tau_C)\ge0\). The inner monomial \(\sigma_A\sigma_B=\sigma_{A\mathbin{\triangle} B}\) is covered by the first inequality. Thus no factor two or independence assumption is missing, and the covariance is nonnegative even when the supports coincide, overlap or reduce to the empty set.

Differentiating the finite normalized expectation with respect to one coefficient gives this covariance. Keeping several identical singleton supports as distinct coefficients is harmless: the same derivative argument applies to each factor while leaving the others present. This pays the fields and label collisions needed later, without importing a zero-field-only GKS statement.

The primary-source specialization is consistent: two Potts states, spin \((-1)^\sigma\), and twice the Ising pair and field coefficients reproduce the Ising exponent up to constants. The Potts state-count parameter is unrelated to site retention \(q\). IDU also supplies the complete elementary proof checked against FV, so no unread random-cluster ancestor is a hidden premise of this finite lemma.

## 5. Normalized single-factor concavity and independent Jensen: IDU12–14

Removing exactly one factor leaves a normalized base measure with all remaining interactions and fields nonnegative. For \(A=\sigma_x\) and the chosen pair or singleton \(O\), both \(r=\nu_0O\ge0\) and \(d=\nu_0(AO)-(\nu_0 A)(\nu_0O)\ge0\) follow from the proved GKS inequalities, including \(x\) at an endpoint and \(O=\sigma_x\).

The identity
\[
F(t)=\frac{a+tb}{1+tr},\qquad
F'(t)=\frac{d}{(1+tr)^2},\qquad
F''(t)=-\frac{2rd}{(1+tr)^3}
\]
is the normalized Gibbs ratio obtained from \(e^{JO}=\cosh J(1+tO)\). The same \(\cosh J\) cancels within numerator and denominator. The denominator is at least one for the allowed nonnegative tangent, so degeneracies \(r=0\), \(d=0\), a repeated observable or a constant reduced monomial cause no problem.

The comparison uses separate concavity in the coordinate \(t=\tanh J\). For finitely many independent coordinates, conditional scalar Jensen replaces one by its deterministic mean; after replacement, the remaining product distribution and all finite nonnegative coefficients retain the same hypotheses. Induction gives IDU14. There is no assertion of concavity in \(J\), joint concavity, Jensen for correlated coordinates, or replacement of a disorder-dependent partition function by an annealed normalization.

## 6. Whole-environment half edges and the order of averaging: IDU15–17

The half-edge construction uses the countable set of all ordered nearest-neighbor pairs before choosing any box. Six different outgoing slots have product-retention probability \((q^{1/6})^6=q\). The collections with different first endpoints are disjoint, so \(D_x\) are iid. Two opposite slots have product-retention probability \(q^{1/3}\); different unordered edges use disjoint slots, so \(B_e\) are iid. These two derived fields are correlated with one another, which is acknowledged and never removed by assumption.

If both endpoints of an induced edge survive, the two particular half edges defining its bond variable survive; hence \(D_xD_y\le B_{\{x,y\}}\) pathwise. This also applies to every crossing edge and its outside endpoint in the same whole \(D\). Keeping all six slots at boundary vertices is necessary for the claimed site marginal and is expressly maintained.

At each fixed half-edge outcome, IDU11 raises the internal and singleton coefficients of the \(D\)-model to those of the \(B\)-model, giving IDU17. The auxiliary spin at a deleted observed site stays fair in the first model, so its lower magnetization is zero. Only after this pointwise comparison are expectations taken: first the true \(D\) marginal, then the independent \(B\) marginal used by Jensen. Mutual dependence between the two fields is therefore irrelevant to the valid two-step argument.

## 7. Parallel crossing edges and the exact finite plus law: IDU18–19, IDU5

Every original crossing edge is a separate factor, even if several have the identical observable \(\sigma_i\) at one inside site. These factors use distinct unordered edges and therefore independent \(T_e=B_e\tanh\beta\). Removing one such factor retains all the other singleton factors in the positive-field base measure. The single-coordinate concavity proof thus applies without requiring distinct observable supports.

Each coordinate mean is \(q^{1/3}\tanh\beta\), so after Jensen each original internal or crossing edge has coefficient
\(\operatorname{atanh}(q^{1/3}\tanh\beta)=\beta_{\mathrm{eff}}\).
Combining deterministic parallel singleton factors only at this stage produces precisely the homogeneous plus-boundary field at that site: the number of ambient crossing edges times \(\beta_{\mathrm{eff}}\). The internal coefficient is the same \(\beta_{\mathrm{eff}}\). This proves IDU5 with exactly the pure box appearing on its right side.

A tangent of a previously combined random boundary field would not be this calculation. No such combination, fresh outside environment, lost crossing factor, averaged partition function or hidden conditional independence is used. The proof holds for every finite \(\beta\), including \(q=1\), because each tangent remains strictly below one. It extends the inherited free-variance mechanism to magnetization and actual plus boundary by an explicit proof, rather than citing an old free-state result for an unproved boundary scope.

## 8. Every fixed environment: heat bath, boundary order and extremal limits: IDU20–23

For a fixed deterministic graph, each finite-volume conditional probability in IDU20 is increasing in the neighboring spin values and lies strictly between zero and one at finite \(\beta\). Common random-site choices and uniform variables preserve coordinate order under ordered boundaries. The finite heat-bath chain is irreducible, has a self-loop, and preserves its Gibbs law under each conditional update. Finite-state convergence in distribution therefore yields an ordered stationary coupling; taking a subsequence of the finite joint distributions, if needed, suffices. No almost-sure eventual convergence of the evolving spin samples is asserted.

This proves the boundary sandwich for increasing cylinder observables at fixed couplings. It does not require or imply coordinatewise stochastic monotonicity of zero-field spin configurations under arbitrary increases of couplings. IDU correctly reserves GKS derivatives for that different comparison.

Conditioning a larger plus box on its retained annular spins gives a boundary no greater than the all-plus boundary in the smaller box. The resulting monotone inequalities IDU22 give bounded limits for all increasing occupancy monomials. Those monomials span every finite cylinder algebra, so limits of finite probabilities remain nonnegative, normalized and consistent. The countable-product extension constructs the actual plus and minus laws. Cofinality gives independence from box exhaustion; spin flip exchanges them. Finite or disconnected components and the empty finite retained volume require no modification.

For each fixed site, the zero-extended magnetization decreases to its plus-state value once that site is inside the boxes. Nonnegativity and the bound by \(D_x\) persist. The finite magnetization depends on only finitely many environment coordinates, including the exterior retained neighbors that contribute boundary terms. Its pointwise limit is measurable. These statements pay exactly the bounded convergence used later.

## 9. The DLR passage and the canonical free state: §§5–6

The infinite plus/minus laws satisfy the actual same-\(D\) specification. For a fixed finite retained set \(K\), the conditional kernel depends only on \(K\) and its finitely many retained nearest neighbors. In boxes containing this set, the finite DLR identity holds. Multiplying by a cylinder test, taking the constructed cylinder limits, and then applying a monotone-class argument extends the identity to the full exterior sigma-field. This is sufficient for arbitrary finite \(K\), without a translation-invariance or connectedness assumption on \(D\).

The free-state construction is independently paid in the manuscript. When extending a free volume, add new independent fair spins first, then turn on its new nonnegative edges. Every old even spin-monomial expectation is nondecreasing by IDU11 and bounded; odd moments are zero by spin flip. The finite spin-monomial basis gives consistent limiting cylinder probabilities, and the same finite-range DLR passage applies. Thus there is an actual canonical free Gibbs state to identify in the unique regime.

This explicit argument is why the corrected FV source description creates no missing proof: the infinite free-state construction is in IDU itself. The source passage LF2203–2329 supports finite-volume boundary order, not that infinite construction. The review does not replace the manuscript's proof by a source-title or source-audit assertion.

## 10. Constant-one local TV, all-site equality and every Gibbs law: IDU24–28

In an ordered plus/minus coupling, a disagreement at a retained site can only be \((+1,-1)\). Its probability is half the difference of the two spin means. Zero-field spin flip makes these means opposite, so the mismatch probability is exactly \(M_{\Lambda,\beta}^{D,+}(x)\). With the convention \(\|P-Q\|_{\rm TV}=\sup_E|P(E)-Q(E)|\), coupling and the union bound give IDU25 with coefficient **one**, not two.

For fixed finite ambient \(A\), the target \(A\cap D\) has a finite state space. Its two cylinder distributions converge in total variation as the volume grows, so the local bound passes to IDU26. There is no growing-target estimate or exchange of a target limit with the volume limit.

Zero magnetization at every retained site makes plus and minus agree on every finite cylinder. Conversely, equality plus spin flip forces all these magnetizations to vanish. A homogeneous one-root criterion would not suffice on arbitrary \(D\); the proof expressly uses all sites. For an arbitrary Gibbs measure of the same fixed-\(D\) zero-field specification, its DLR identity and boundary sandwich give IDU27. Taking the volume limit and then the occupancy-monomial basis identifies it with the common extremal law whenever those extremal laws agree. This covers all Gibbs measures, including measures without spatial invariance.

The separately constructed free state is one of these Gibbs measures and hence equals the unique plus/minus state in that regime. Empty \(D\) has its single empty-configuration law, and \(\beta=0\) has the fair product law on any retained graph. Deleted fair spins remain only a comparison representation, not additional physical retained spins.

## 11. Bounded annealed passage and measurable local comparisons: IDU6, IDU29, IDU32

At fixed \(q,\beta,x\), the volume limit on the left of IDU5 is justified by \(0\le M_\Lambda\le1\) and the measurable fixed-environment limit. The pure right side converges to its plus-state magnetization, the same at each site by the homogeneous cofinal construction. This gives IDU6 without a rate, uniform integrability hypothesis or susceptibility estimate.

If \(\beta_{\mathrm{eff}}<\beta_c\), the right side is zero. A nonnegative random variable with expectation zero vanishes almost surely, giving IDU29. A countable intersection over all ambient sites then gives the all-retained-site criterion required by §6. An assertion just at a typical retained root is neither used nor silently substituted.

The local TV function of a random \(D\) can be represented on the fixed finite target cube by adding the same independent fair coordinates at deleted target sites to both distributions. Tensoring both laws with this same fair factor leaves their TV distance unchanged. The resulting cylinder probabilities are measurable in \(D\); TV is a maximum over finitely many events. Combining IDU26 and IDU6 yields IDU32 with precisely \(|A|m^+(\beta_{\mathrm{eff}})\), for every finite \(\beta\), not only in the unique window. The manuscript does not interpret this order-parameter bound as a quantitative critical decay rate.

## 12. One environment event for every real permitted temperature: IDU30–31

At fixed \(D,\Lambda\), all internal and positive boundary coefficients increase with \(\beta\). The GKS covariance derivative, not a spin-order claim between differently coupled configurations, proves that each plus magnetization is nondecreasing in \(\beta\). Pointwise volume limits preserve that monotonicity.

For one fixed \(q\), IDU30 intersects only countably many measurable zero-magnetization events: rational \(r\) with \(0<r<\beta_*(q)\) and sites \(x\in\mathbb Z^3\). The algebra in §8 places each such rational at a strictly subcritical effective temperature, so every event has probability one and their intersection does too. The construction does not choose a new null set after the final real temperature is selected.

For an arbitrary finite real \(0<\beta<\beta_*(q)\), a rational \(r\) exists strictly above \(\beta\) and below the endpoint, also when that endpoint is infinite. Monotonicity bounds \(M_\beta\) by \(M_r=0\) at every site on the same event. The separate \(\beta=0\) argument completes the interval. Thus the actual quantifier is simultaneous uniqueness for all those real temperatures on one environment event for the fixed iid retention law. No uncountable intersection and no common event across all \(q\) is claimed.

## 13. Endpoint algebra, quenched critical definition and measurability: IDU7–9, IDU33–34

For \(q>q_0\), the argument \(q^{-1/3}\tanh\beta_c\) lies strictly in \((0,1)\). Strict monotonicity of \(\tanh\) and \(\operatorname{atanh}\) proves all equivalences in IDU33. For \(0<q\le q_0\), every finite \(\beta\) satisfies
\(q^{1/3}\tanh\beta<q^{1/3}\le\tanh\beta_c\);
the first inequality is still strict at \(q=q_0\). Thus the infinite endpoint gives every finite inverse temperature, not a zero-temperature conclusion.

At \(q=0\), the environment is empty and \(\beta_{\mathrm{eff}}=0\) directly; no negative power of zero is used. At \(q=1\), the environment and comparison bond field are the full lattice and the endpoint is \(\beta_c\), giving just the ordinary strict subcritical conclusion. At \(q_0<q<1\), \(q^{-1/3}>1\) yields the strict positive gap in IDU34. At smaller \(q\) the lower bound is infinite. These cases agree with the handoff.

The plus/minus definition IDU8 is equivalent to nonuniqueness because §§5–6 constructed the extremal Gibbs laws and proved the criterion for every deterministic \(D\). The nonunique set is upward closed: at some site its plus magnetization is positive, and this remains positive at every larger finite \(\beta\). Its infimum, with the empty-set convention, therefore agrees with the infimum over rational temperatures and countably many sites at which positivity occurs; this supplies the stated measurability. A possible nonunique finite endpoint does not change the infimum argument. No behavior at that endpoint is required for the lower bound.

Consequently IDU9 is proved for each fixed \(q<1\), including infinite critical inverse temperature where the nonunique regime is empty. Neither a finite transition for \(q>q_0\), an upper bound, sharpness, a percolation threshold, optimality nor simultaneous validity across an uncountable family of retention laws follows or is asserted.

## 14. Source attribution and the limits of inherited claims: §9

The old published IID mechanism is correctly credited. Its source-variance theorem is stated for nonnegative summable sources in canonical free states and its stated \(0\le\beta\le\beta_c\) range. The whole half-edge coupling and normalized tangent calculation are the inherited method. IDU's finite plus-magnetization comparison for every finite \(\beta\), its treatment of every crossing factor, and its quenched all-temperature conclusion are paid explicitly here; they are not falsely quoted as the old theorem. The reviewer does not infer a worldwide originality claim from a bounded source search.

The full IF read confirms that its §2 already records the critical deterministic-induced-domain result with arbitrary fixed complementary spins and credits IHR. That is preserved as an older result. Its DSS/critical-continuity route is not used in the new strict-window proof. An IF main reading does not constitute a new whole proof read of DSS, ADS, IHR or their ancestors.

The one source-description correction is necessary and fully resolved. Main LF336 now says finite-volume boundary-order comparison including free boundary conditions. Handoff §8 explicitly withdraws the historical LF81 label and identifies the main's own infinite free-state argument. The complete v2 handoff retains its v1 claims as a labeled historical prefix rather than silently overwriting the record, and its two version references identify the same pending final reassessment. The exact reverse and prefix checks in §1 confirm this record, but the final verdict also rests on actual whole-object reading and proof review.

The directly read FV heat-bath source supports finite-chain stationary coupling; the IDU proof correctly uses convergence in distribution. No source wording is promoted into an almost-sure convergence assertion for heat-bath sample paths. All other book and research-paper scopes in the source ledger remain as precisely stated; no whole chapter or unread primary ancestry is credited.

## 15. Complete handoff, formation chronology and contribution boundary

The current complete handoff describes all new scientific interfaces consistently with the main: actual retained plus pins, fair deletion convention, normalized edgewise Jensen, fixed-\(D\) construction, all sites, rational temperatures, threshold inversion, and all nonclaims. It identifies root and audit_response as contributors and explicitly precludes treating either an old review or source reception as a new IDU independent vote.

The original 96-LF v1 text is retained exactly. The appended §8 makes its supersession explicit, identifies both old identities and the actual v1 freeze time, records the source correction request as a revision request rather than a prior PASS, gives the exact main replacements, and leaves final review/acceptance/publication unrecorded until they actually occur. The v2 author freeze and the actual metadata supplied for review match the present byte objects. The procedure described at the end of the handoff is not misread as an already occurred future review.

The author's source-reading log and the reviewer's source ledger are separate evidence. This review records the reviewer's actual original-text domains and retained complete source readings, rather than adopting another agent's claimed reading as a substitute. The noncontributor role concerns this candidate's formation, not blindness to its authors or absence of every earlier related role. Neither the source correction nor the same-object full v2 reread adds a second independent vote.

No pre-existing author manuscript, handoff, old review, other unit, shared file, navigation or publication record was modified by this reviewer. This review's path was actually checked absent before creation. The review was formed analytically, with only document reading and byte/text bookkeeping; no mathematical program, CAS, enumeration, simulation or numerical test was used.

## 16. Original target, excluded transfers and verdict

The original task is the critical undiluted nearest-neighbor zero-field canonical free model at one fixed \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), all positive real meshes, one common non-Gaussian tempered-field limit and all real Schwartz mixed moments, the scalar OS package including clustering, smooth separated kernels, unit Riesz two-point normalization and full finite-image Möbius/SCT covariance. The present theorem proves neither that conjunction nor a contradiction to it.

The useful new conclusion is an explicit interval where the externally sampled iid induced graph has a uniquely identified actual zero-field Gibbs law, together with the precise finite/annealed magnetization and local TV comparisons and the lower bound on its possible nonuniqueness threshold. It resolves the boundary-law ambiguity for that specific external experiment. No premise identifies this iid environment with an original folded disagreement domain, a complete-source-biased cluster, a native current obstacle or another correlated environment. Doubled couplings, pinned deleted sites or source-dependent tilting cannot be inserted while retaining the proved law without a separate justification.

No original response or conditional-variance fluctuation floor, lost-connection mass, capacity amplitude, Gaussian-branch contradiction, scaling-field non-Gaussianity or conformal limit is inferred. The separately formed IDF028 manuscript is not a premise of this review or of the IDU proof, irrespective of its own completed review status. No H2, Gaussian branch, susceptibility theorem or critical-continuity theorem is needed for the strict iid window.

**Final mathematical verdict for the exact v2 main and complete pre-acceptance handoff identified in §1: PASS, no remaining required changes.** Every section, IDU1–IDU34 and every unnumbered proof was assessed in the complete final object, with the necessary original proof scopes actually read and the single source-description revision fully checked. This is the one new IDU independent review. The saved review requires actual complete self-read, final identity checks and a separate post-check clock for formal delivery; those operations and their resulting review identity are reported only after they occur. Author acceptance, root integration and publication are not prerecordable consequences of this verdict. The original problem remains **OPEN**.

[IID]: https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/iid-dilution-calibration.md
[IIDR]: https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch28-iid-dilution-review.md
[IF]: https://github.com/TheorySwampland/ising-model/blob/fb22c4ebe822a3ba4c148fbdf56de3b2516a333e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md
[GR]: https://arxiv.org/pdf/0901.1625
[FV]: https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf
