# Complete nonauthor review of hit-source anchor payment

2026-10-09 UTC. Ising 3.3.4. Reviewer: audit_native. **PASS, with no required mathematical or source-scope revision.** This review binds the author-frozen HSA manuscript and ledger below. It covers all HSA1–24, the unnumbered proofs, finite and actual critical laws, normalization, stopping and source scopes. HSA23–24 remain explicitly unproved sufficient inputs.

I did not participate in HSA's development and received its mathematical text only after final freeze. I previously independently reviewed DRC, and authored some older adopted N/AF/RA/BT/NC/NCS inputs. Those roles are disclosed, and reused premises receive no additional independent review vote here. Root requested this independent audit; root's route and scope requests are not represented as HSA proof contributions.

## 1. Exact objects and execution boundary

| Object | B / LF / CR | Git blob | SHA-256 |
| --- | --- | --- | --- |
| next-batch-hit-source-anchor-payment.md | 21494 / 309 / 0 | 2925c3ec80ec2cdd35d5aef4a9a91c3acfcee4c2 | 37eae9538f538c0d2933c3b802d92b029de81e97baca7ae33bbe47389af6dfbe |
| next-batch-hit-source-anchor-payment-sources.json | 13609 / 180 / 0 | 724fbaff8fbd77cf4fd92db7dd639e23512f3149 | 202d468ef43c381bbfa0d20b77f4fc0f1d7e88073d2d3f51094622439f6d6588 |
| adopted DRC v2 | 24945 / 301 / 0 | 3e6d35c08f430da7f0ed970d241b08812f3c5b3d | 67684253f573babb6315969ecce8a8c1e50b1d43d2a9414447c716937eb57779 |
| existing complete DRC review | 28453 / 240 / 0 | 80a57fe7c40613c8bc05b5d9f97ff296f4c43c2c | 601aeeec83287d783b4181eb51a27d348f79a14dfcd44956717b40575b917509 |

All paths in this table are under /workspace/scratch/8e5a123ef71e; the DRC main and review names are next-batch-double-root-source-hit-payment-v2.md and review-next-batch-double-root-source-hit-payment.md. The separate reviewer source ledger records full absolute paths, exact identities, fixed tree matches, and fresh versus inherited reading scopes.

I read the entire HSA main and its complete ten-row author ledger. A later combined display truncated part of the manuscript's final scope paragraphs; LF282–309 were then displayed again untruncated. The independent proof audit did not depend on unread output. Every author's listed byte/LF/CR/blob/SHA identity was rechecked. All 23 listed published source paths in the six published-source rows match the complete c7096116896b587e2d19d4882a231cc704618627 tree. Local frozen predecessors are bound as exact objects without inferring a publication from their existence.

There was no mathematical program, symbolic calculation, enumeration, simulation or old-checker execution. Commands only read text, inspect source metadata and hash bytes. This review and its ledger are new scratch files. No author manuscript, old version, existing review, repository file or other unit was edited.

## 2. Actual local graph and probability scopes

HSA starts from a connected finite free zero-field Ising ferromagnet with a fixed common J>0 and t=tanh J in (0,1). The critical application has the same microscopic t=tanh beta_c throughout. At a legal nonbridge query e=uv, C is the actual remaining queried component before that answer, and D=C-e is connected. The first-colour residual source S is the actual finite even set in C; its size is unrestricted. There is no charge-following replacement policy or assumption that S stays a pair.

The four correlations a,b,a',b' in HSA1 are all positive on a connected D because their sources have even parity and possess finite path witnesses. Other components factor and cancel from the displayed local source ratios. The one-bond identities give
\[
 g_C(S)=\frac{a+tb}{1+t\gamma},\qquad
 g_C(S\triangle xy)=\frac{a'+tb'}{1+t\gamma}.
\]
Thus the normalized edge Bernoulli parameters p and q, insertion ratio r and weighted local variation are exactly
\[
 p=\frac{tb}{a+tb},\quad q=\frac{tb'}{a'+tb'},\quad
 r=\frac{a'+tb'}{a+tb},\quad
 r|q-p|=\frac{t|ab'-ba'|}{(a+tb)^2}.
\]
No partition factor or target source factor is missing. The ordinary two-point deletion is
\[
 G_C(x,y)-G_D(x,y)=\frac{t(h-\gamma G_D(x,y))}{1+t\gamma},
\]
and the empty-first-source variation is this quantity divided once more by d=1+t gamma. HSA1–2 therefore have the correct d versus d squared distinction.

The auxiliary law is a separately specified pair of integer currents of sources (uv triangle xy, empty) on D. It is not asserted to be the conditional law of either of the two exploration currents. This distinction remains true after the original prefix and target have been sampled.

## 3. Adopted root decomposition, parity and repetitions

DRC v2 supplies the exact auxiliary allocation on E={u not connected to v}. The complete u and v support clusters are disjoint, and together contain all four formal root occurrences. The word “occurrences” is essential when x or y is a queried endpoint: parity of the number of formal roots in each connected component gives the allocation even when the current source set cancels some labels.

For a fixed complete datum on E of positive mass, both integer currents vanish on the boundary of U=C_u union C_v. No auxiliary source remains outside U. The exterior law is consequently the product of two vacuum currents on D minus U. Its probability that the exterior source is feasible is the square f squared, where f=g_(D minus U)(S outside U). This is precisely DRC v2's normalized exterior identity; it is not a factor of one, a connectivity probability under a changed law, or a source-independent completion assumption.

The signed determinant identity adopted as HSA4 is
\[
 ab'-ba'=hE_{\rm aux}\!\left[
 1_E(-1)^{|S\cap C_u|}f^2\right],
 \qquad hP_{\rm aux}(E)=h-\gamma G_D(x,y).
\]
The sign distinguishes both clusters having even S parity from both having odd S parity. Since S is even, an odd total hit count forces the exterior source to have odd cardinality, hence f=0. Restriction to E_ev is therefore exact. It does not discard a possibly negative nonzero term: both-cluster-odd data remain in E_ev with their negative sign.

The manuscript handles physical repeats correctly. If x=y, the auxiliary pair has source uv and E is impossible. If xy=uv, the auxiliary source is empty, but the two formal copies of each endpoint preserve the root allocation on E. Residual charges in W are vertices of the actual symmetric-difference set S, not a count of repeated initial mark labels. Empty W is allowed, and a single source hit gives a zero integrand. An infeasible exterior source has f=0 without any division by it.

This review reuses the independently audited DRC decomposition; it does not count that prior review as a second vote on DRC or silently revert to the pre-clarification v1 exterior statement.

## 4. Independent reconstruction of the new GKS split

Fix one datum in E_ev. The sets W=S intersect U and S_out=S outside U are disjoint finite even sets with union S. Apply ordinary GKS in the actual predeletion component C:
\[
 g_C(S)\ge g_C(W)g_C(S_{\rm out}).
\]
Next delete the unread edge e and all edges incident to U. Because S_out lies entirely outside U, correlation monotonicity gives
\[
 g_C(S_{\rm out})\ge g_{D\setminus U}(S_{\rm out})=f.
\]
The comparison is valid even if D minus U is disconnected and its source is infeasible. It is a deterministic graph comparison after the datum is fixed. U need not be independent of any current, be a one-vertex attachment, or be a separator in C.

Writing chi=g_C(W), s=g_C(S), and B=f squared/s squared proves
\[
 s\ge\chi f,\qquad \chi^2 B\le1.
\]
This verifies HSA5–7. C is the required graph for both s and chi: replacing chi by a postdeletion or exterior correlation would change the claimed paid class. Because C is connected and W even, chi is strictly positive; empty W gives chi=1. No reciprocal of an odd source correlation occurs.

When W={u,v}, the edge uv is still present in C. Its single-edge two-point comparison gives chi at least t, regardless of the length of an alternative path in D. This checks HSA8 and explains the concrete constant t to the minus two later. Arbitrary other first-colour sources may lie outside U; no hypothesis on the second-colour source is introduced. This is a bound on a data contribution, not a positive-frequency assertion for those data.

The new inference is an actual hit-subset split of the exterior square. It is not a new proof of GKS, a new generic source-joining inequality, or a replacement of the real history by an initial source prior.

## 5. Original-law measure, normalization and one budget

The original generating law mu draws ordered marks with mass w_a w_b G_G(a,b)/V, then the actual sourced-plus-vacuum currents, and uses the original synchronous NS rule. For each target xy, sigma is a common prefix stop no later than the normal/pre-target-separation stop T, and z is a [0,1]-valued predictable mask. These choices are fixed from original recorded information, not from an auxiliary outcome.

At a counted prefix, the positive coefficient used in nu is
\[
 \frac{w_xw_y}{V}\frac{th}{d^2}.
\]
This is the correct coefficient: N=s d, and the local determinant variation has coefficient th/N squared multiplying f squared. Substitution of B=f squared/s squared leaves exactly th/d squared. In particular there is no extra factor G_G(x,y); its earlier cancellation in the actual P/Q response-to-mu identity has already occurred.

For each prefix and target,
\[
 \frac{th}{d^2}P_{\rm aux}(E_{\rm ev})
 \le\frac{t(h-\gamma G_D(x,y))}{d^2}
 =J^{\rm vac}_{xy}\le\Delta_{xy}.
\]
Summing under the actual mu, preserving the target coefficients and actual query multiplicities, and using sigma<=T and 0<=z<=1 yields
\[
 \nu_z^\sigma(1)\le
 \frac1V E_\mu\sum_{k<\tau}\sum_{x,y}w_xw_y\Delta_{xy,k}
 =l\le\delta.
\]
The larger right-hand sum is the ordinary complete original-path deletion loss, including any bridge loss it may have. There is no claim that only nonbridges exhaust l. HSA9–10 correctly use an inequality before this complete-path equality.

Nu is a finite nonnegative measure, not a probability law and not an alternative current experiment. It may have very small total mass while an inverse-source-weighted integral is large. Normalizing it would not give an estimate for the needed conditional moment. One l pays the entire prefix/target/datum sum; no payment is made separately for each root, source, target or possible joining witness.

## 6. Signed variation, unsigned amplitude and weighted payment

Substituting N=s d into the signed root identity gives exactly HSA11:
\[
 J_{xy}=\left|\frac{th}{d^2}E_{\rm aux}
 [1_{E_{\rm ev}}(-1)^{|S\cap C_u|}B]\right|.
\]
The local absolute value is outside the auxiliary expectation. Hence the global variation is at most the unsigned amplitude integral, not generally equal to it. HSA does not drop this distinction.

DRC's Xi already integrates f squared on positive even hit counts. Therefore its original global remainder is exactly
\[
 {\mathfrak X}_z^\sigma=\int1_{\{W\ne\varnothing\}}B\,d\nu_z^\sigma.
\]
This checks HSA12 with the original source and target normalizations. It is not an unweighted probability that a root cluster hits S.

Integrating the pointwise split then proves the central claim
\[
 \int\chi^2 B\,d\nu_z^\sigma\le\nu_z^\sigma(1)\le l\le\delta.
\]
The extension to measurable 0<=A<=chi squared is valid even when A depends on the auxiliary datum: it is applied inside the positive local integral. It does not enlarge the class of predictable NS masks or make chi a single original-prefix scalar. In particular chi squared times J_k is not the statement, because different auxiliary data at the same prefix have different chi. HSA13 states this boundary explicitly and correctly.

The proof needs no inverse-source moment, no change of target kernel, no deterministic two-source restriction, and no assumed frequency of short witnesses.

## 7. Thresholds, zero cases and retained lower constant

For 0<kappa<=1, the weak-hit remainder integrates B only where chi<kappa. Empty W has chi=1, so this is a sub-remainder of the old source-hit occupation. On its complement B<=kappa to the minus two. The local comparison is with J_vac, and the complete original sum is at most kappa to the minus two times l. This proves both statements of HSA15.

The strict versus non-strict thresholds cover all data without a boundary ambiguity. Kappa=1 includes the no-hit data in the paid class, without asserting that they are its only members. If l=0, the finite measure nu is zero; chi and s remain positive datumwise, so all its nonnegative integrals vanish. The manuscript's delta=0 discussion avoids forming a ratio with delta. Along a hypothetical positive-deficit collapse branch the sufficient condition delta/kappa squared tending to zero is legitimate and is not a claim that the weak-hit complement is rare.

For the RA retained mask, the inherited actual affinity-to-variation inequality is
\[
 {\cal H}_z^\sigma\le\frac{2}{\sqrt{c\eta}}{\mathfrak J}_z^\sigma .
\]
BT/TC's certificate union is paid once with
\[
 K^\star=\max\{4t^{-3},3M\},
\]
using TC's corrected 0<b_*<=1 domain. Its complement therefore satisfies the same-H lower
\[
 {\cal H}_{\rm rest}^\sigma\ge
 [\alpha_H-(9M+2K^\star)\delta]_+ .
\]
Combining these facts with HSA15 first gives
\[
 {\mathfrak X}_{<\kappa,\rm rest}^\sigma
 \ge \frac{\sqrt{c\eta}}2{\cal H}_{\rm rest}^\sigma-\kappa^{-2}l.
\]
On 0<delta<=1/2, c=3-2delta>=2 and l<=delta. HSA17 follows with exactly its coefficient sqrt(2 eta)/2 and subtraction kappa to the minus two times delta. No additional minus delta is needed because the threshold payment already includes the no-hit class. No two independent l budgets are being added.

The RA macro marks, prospective clock, likelihood band, covariance retention, flag priority and last answered overshoot are inherited without change. This lower statement concerns an amplified nonnegative occupation on the same fixed H family. It is not an ordinary-mu probability lower bound and does not give an intersection with every bad sequence of real scales.

## 8. Finite joining witnesses and their limits

For finite even W in connected C, pairing its vertices and using finite paths proves that an edge subset with boundary W exists. Repeated edges can be reduced modulo two. The minimum cardinality ell_C(W) is finite, and equals zero for empty W.

For any such finite edge set Gamma,
\[
 \sigma_W=\prod_{ij\in\Gamma}\sigma_i\sigma_j.
\]
Iterated GKS applies also when the edge monomials overlap, and keeping one actual edge at a time gives G_C(i,j)>=t. Consequently
\[
 \chi\ge\prod_{ij\in\Gamma}G_C(i,j)\ge t^{|\Gamma|}.
\]
This independently checks the use of the credited SFN/RCF source-joining mechanism in HSA18–19.

The next queried edge is unread and remains in C, so it may be used in Gamma. Previously answered edges are absent and may not be used. The witness may leave U; it is not required to lie in either auxiliary positive support cluster or in the exterior. These distinctions are necessary for the W={u,v} constant to be correct.

The finite visibility argument is sound. Remove components of a witness with no boundary vertices and remove cycles without changing its boundary. Every remaining component meets W. A witness of at most m edges therefore lies within graph distance m of W; local finiteness makes that neighborhood finite. Searching for the existence of one such finite witness is a finite-data condition. This does not make the auxiliary W an original NS stopping event, nor bound its random size.

On ell_C(W)<=m one has chi>=t^m, so HSA13 gives the once-counted budget
\[
 \int1_{\{\ell_C(W)\le m\}}B\,d\nu\le t^{-2m}l.
\]
No union bound over witnesses is used. HSA20–21 are valid for every deterministic integer m>=0, with the no-hit contribution automatically included.

Since t lies in (0,1), chi<t^m implies ell_C(W)>m. Thus the small-correlation remainder is a subset of the long-joining remainder, in the direction stated by HSA21. The converse is not asserted.

For m_R=floor(a_* log(1/delta_R)) and 0<a_*<1/[2 log(1/t)], eventually 0<delta_R<1 and m_R>=0. The floor inequality gives
\[
 \delta_R t^{-2m_R}
 \le\delta_R^{1-2a_*\log(1/t)}\longrightarrow0.
\]
This verifies HSA22 and its use in the retained lower. A large joining length may be caused by many nearby pairs; it does not force one macroscopically separated residual pair. The manuscript explicitly preserves this limitation.

## 9. Critical passage and absence of a hidden uniform-integrability step

The only critical auxiliary-law premise is the already independently reviewed DRC v2 construction. Its scope is fixed feasible finite prefix and fixed finite target/source labels on a graph obtained by finitely many actual edge deletions. It establishes:

1. The genuine critical double-vacuum law on a finite-deletion graph by conditioning the original double vacuum to be zero on those finitely many edges, with a positive normalizer.
2. The finite-source law by a bounded finite-path parity tilt and the same independent even multiplicity decoration.
3. Almost-sure finiteness of the complete auxiliary root clusters.
4. Countable-space total-variation convergence of the finite complete rooted datum, including integer labels.
5. The exterior double-vacuum conditional law only on E and at positive limiting datum mass.

The fifth statement is the precise v2 clarification. HSA uses only this E-supported part. It does not apply the exterior vacuum assertion to the duplicated off-E datum introduced solely to define a complete probability object.

At each actual critical datum, S, W and S_out are finite. C can be infinite but is connected. Finite path witnesses ensure s>0 and, on E_ev, chi>0. GKS and edge-deletion monotonicity hold for the actual free correlations with these fixed sets. The proof of chi squared B<=1 therefore works directly on the critical graph, rather than through a uniform lower bound on s or chi over prefixes.

There is no need to pass the finite-volume threshold indicator through an equality chi=kappa. HSA defines the threshold after constructing the limiting actual law and proves its bound there. The short-joining criterion has an additional finite-witness interpretation, but this is not used to claim a uniform-in-prefix box convergence.

Finally fix one real Gaussian width R. The original summable weights, proper original mu and nodewise auxiliary kernels define nu directly. Every term used in HSA9–10,13–24 is nonnegative. Tonelli and the previously established actual ordinary loss give its finite total mass. The argument does not assert convergence of the full infinite-horizon unsigned amplitude from finite boxes, nor require its uniform integrability, nor assume E_mu tau is finite.

This distinction resolves the possible passage concern: DRC supplies the actual local identity; HSA proves actual-law positive inequalities and sums them. The unbounded residual amplitude may still be infinite. There is no exchange of growing R with source support, outer volume or time. Only after each fixed-width estimate is established are deterministic kappa_R and m_R chosen along a branch.

## 10. Source attribution, comparison and actual read scope

The following fresh reads supplement, rather than replace, the preceding complete DRC audit:

| Source | Actual reading in this HSA audit | Use |
| --- | --- | --- |
| HSA main and ten-row ledger | Entire 309 LF main and entire 180 LF ledger; final paragraphs redisplayed after a combined-output truncation | All new assertions and source binding |
| DRC v2 | Fresh LF115–280; earlier full v1, complete v2 diff and corrected critical section independently audited | Signed root identity, exact Xi, original sum, RA lower and actual critical construction |
| DRC revision record | Fresh entire 41 LF | Confirms the adopted E/positive-mass exterior restriction |
| RA | Fresh LF1–90; full author reading and complete predecessor-audit reread retained | Exact common law, source-target cancellation, stop and flag conventions |
| RCF resumption | Fresh complete 135 LF | Report-level attribution and stated frontier |
| RCF canonical main | Fresh LF120–220 and LF285–440 only; navigation search is not a whole-file read | Actual target-blind projected source S_B, once-counted weighted budgets and source-joining arithmetic |
| RCF remaining main and complete review | Not read here, not adopted as a mathematical premise | No extra RCF independent review claim |

The RCF report is peer 3.3.2 input/batch83-resumption.md, blob 4a23706ca71f4c27ef765eb3320c99670b35e4cc. Its canonical main is work/retained-core-source-feasibility-budget.md, blob 2f4ef0cd97c9e4cca6ab36150f11518bb51c8d54. Both exact caches were matched at c7096116896b587e2d19d4882a231cc704618627. The author read a larger LF1–463 main scope; I do not borrow that scope as my own.

From the unchanged immediately preceding audits, I reuse: the full SFN main and complete SFN review; full KS and critical-rooted-exhaustion; the established NS and SP scopes; full RA; full TC v2 main and both complete relevant TC reviews; full earlier HG main and complete HG review section; and the named N/AF/BT source interfaces. The separate ledger records these inherited ranges rather than calling them new full readings. KS/rooted primary-paper ancestry is not newly audited in HSA. Exact hashes and tree matches do not create reading or independent-review credit.

SFN's weight uses the whole actual queried-component source. RCF's weight uses a target-blind projected source after genuine one-vertex factorization. HSA's W is the subset of the actual residual source hit by target-dependent auxiliary complete support clusters, with its actual exterior feasibility square retained. A cut around U need not be a genuine one-vertex attachment. There is no asserted ordering of these correlation weights, inclusion of all RCF classes, or new source-joining inequality.

When W=S, chi equals the old full source correlation. For a proper W it may describe a different auxiliary contribution; the theorem does not need a claimed strict macroscopic class enlargement. The W={u,v} calculation is a valid paid local contribution, not evidence of positive growing-scale frequency.

NC/NCS's initial-prior scalar-cap obstruction remains in force. HSA neither averages chi inverse under that initial prior nor replaces the adapted weighted history measure by it. The exact joint measure is retained, and its hard inverse moment is left unproved.

## 11. Missing input and disposition

HSA23 is the explicit missing weak-hit amplitude estimate
\[
 \int1_{\{\chi<\kappa_R\}}B\,d\nu_{{\rm rest},R}^\sigma=o(1),
 \qquad \delta_R/\kappa_R^2\to0.
\]
Together with the already proved same-H retained lower it would rule out that specified collapse branch. HSA24's simpler inverse-hit-correlation domination would also suffice, but is not established.

The finite mass inequality nu(1)<=delta does not imply either missing estimate. A small mass can carry an arbitrarily large inverse weight. The manuscript does not conceal that fact behind a normalized auxiliary probability, use an initial prior moment in place of a cost-biased moment, or claim a current-history frequency from the new GKS split.

The complete new finite and actual critical theorem is therefore accepted in its stated scope: the joint hit-source-square budget, its bounded-correlation and bounded-joining subclasses, and the same-H necessary weak-hit remainder. The original non-Gaussian critical amplitude, arbitrary-bad-scale/H intersection, all-real pure-power normalization and full conformal-limit conjunction remain open.

**Final disposition: PASS. Zero required revisions.** The author-frozen main and ledger retain their exact original identities. This is one complete nonauthor review of HSA, not a new vote on DRC or the author's other previously reviewed inputs.
