# Independent audit of neutral root deletion

Research date: 2026-10-08. The frozen [source manuscript](neutral-root-deletion.md), Git blob `98e961a62189b949f49aac1e79156f15a0213ce6`, passes this nonparticipating actual-file audit. Equations (NR1)–(NR13) and their stated scope are correct. No source correction is required.

## Independence and input

Lacia performed this review after the source freeze and did not develop the neutral-component factorization, common-submeasure argument, deletion estimate, or split-sector calculation. The complete actual source file was read before reaching the verdict. This review is distinct from the development checks credited in its final paragraph.

The accepted interfaces inspected were the [four-charge coupling](../work/four-charge-flow.md#flow-and-component) and its [coefficientwise source proof](four-charge-flow.md#coefficientwise-current-coupling), the [complete stopping-record vacuum fiber](../work/charge-stopping-core.md#exact-vacuum-remainder), the [positive clock comparison](../work/signed-energy-product.md#positivity-on-the-four-state-group) and [fourth-deficit monotonicity](../work/signed-energy-product.md#fourth-cumulant-and-current-phase), the [clearing identity](../work/current-separator-clearing.md#exact-clearing-identity), the [critical component-set law](../work/collision-component-escape.md#a-critical-component-set-law), and the critical complete-record and finite-deletion passage in [stopping-core-cost.md](../work/stopping-core-cost.md). The independent-seed interface was checked in [query-full-window-cost.md](../work/query-full-window-cost.md). These are accepted inputs; their old verification workflows were not rerun.

## Finite factorization

Equations (NR1)–(NR5) pass with the original four independent endpoint sums and their unchanged coefficients.

* The current normalizer is the normalized spin partition function, so isolated vertices contribute one. The joined pair-current mass is exactly \(D_GZ_G^2/2\); this is also the positive four-charge normalizer. The factor one half cancels in (NR4).
* For a complete internal root-union record, all crossing multiplicities vanish. Its remaining two currents are independently sourceless on the induced complement, giving (NR3). Several root components introduce no permutation factor: the root set and internal record determine their union, and every listed component meets a root. Isolated roots are retained.
* Under the joined source law, avoidance of the roots by \(K\) forces all four physical marks outside that union. The internal two-current record is then sourceless in both colors. Its exterior is exactly the original joined experiment with each source coefficient restricted to the complement. Thus its unnormalized mass is \(b(r)\mathcal N_{G\setminus C}\), including the zero-deficit case, which proves (NR4).
* Restricting the nonnegative source coefficients decreases the independently summed deficit, because each four-point deficit coefficient is nonnegative. Deleting all couplings incident to \(C\) then decreases each remaining coefficient by the accepted positive clock comparison. Restricted sources give no contribution at the isolated vertices. Hence \(0\le D_{G\setminus C}\le D_G\), without renormalizing a source profile or its common prefactor.

The density in (NR4) depends only on the vertex union. It therefore survives projection to either the vertex-set observable or the undirected edge support with its roots. This proves the claimed neutral submeasure and its total mass \(1-p_G(B)\). The argument does not transport an identification of current colors into the stopping construction.

## Conditional remainder

Equations (NR6)–(NR7) pass for the actual complete-record mixture.

Conditional on a complete record, the residual support on \(H=G\setminus F\) is the two-vacuum-current support. Restoring the exposed nonzero edges and the independent decorations on queried zero edges reconstructs the full charged support. Every restored open edge touches \(A\subseteq K\). Consequently any full root component using such an edge intersects \(K\). On \(K\cap B=\varnothing\), no root component uses a restored edge, and its complete uncolored support is unchanged by their removal.

The common submeasure in (NR5) is therefore literally the joint mass of the residual root union restricted to that avoidance event. It is dominated by the unconditional residual mixture in (NR2). Its two positive complements both have mass \(p_G(B)\), as asserted in (NR6). For every event \(E\), each complementary mass assigned to \(E\) lies in \([0,p_G(B)]\), so their difference has absolute value at most \(p_G(B)\). This gives (NR7) with total variation defined as the supremum over events, rather than twice that convention. Subtracting \(\inf f\) gives the stated oscillation bound for bounded real observables.

This is a joint conditional construction. The stopping record is drawn with its original charged law, and the vacuum remainder is drawn with its record-dependent conditional law. No independent sampling of a collision component and a vacuum component is substituted. Queried zero residues remain in \(F\), and their possible decorations are included in the argument. An independent policy seed may be integrated out: seed compatibility with a complete record does not depend on the unqueried vacuum completion.

## Critical passage

Equations (NR8)–(NR10) pass with the stated order of limits.

Switching identifies vacuum connectivity with the square of the two-point function. At every deterministic edge deletion, ferromagnetic correlation monotonicity gives \(0\le G_H(x,y)\le G_G(x,y)\). Applying (NR7) separately with roots \(x\) and \(y\) therefore proves (NR8), including its minimum of the two original occupation probabilities.

For the critical passage, fix \(R\), the original source weights, and the sites before taking free-box exhaustion. The accepted joint internal-flow lift passes the component law and the complete query-record law in total variation. The marginal complete query record is countable even when the policy uses an auxiliary seed. For a fixed finite deletion set \(F\), the deleted two-point function is a ratio of bounded local spin-tilt expectations with a positive denominator, and thus converges to \(G_{c,F}(x,y)\).

The squares lie in \([0,1]\). Total-variation convergence controls the change of record measure; bounded pointwise convergence on the limiting record atoms controls the remaining change of integrand. This establishes the expectation in (NR9). Component-law convergence supplies both occupation limits. The same argument on the right side of (NR7) yields the stated limsup bound for fixed finite \(B\), without convergence or construction of either infinite-volume root-union law.

Finally, if \(g=G_c(x,y)>0\) and \(h=G_{c,F}(x,y)\in[0,g]\), then \((g-h)g\le g^2-h^2\) and \(g-h\le g\). Averaging proves (NR10). At coincident sites both correlations equal one and the loss is zero. Arbitrary separation is allowed; no source-scale uniformity or simultaneous source-scale/outer-volume limit is added.

## Rejection identity

Equations (NR11)–(NR12) pass with the stated correction and without a two-root occupation improvement.

For the singleton root, restricting the vacuum complement \(\lambda_{G,\{x\}}\) to the event \(y\in C_x\) gives exactly \(r_G(x,y)\). In the residual mixture, restricting its complementary mass to residual connectivity gives exactly \(c_G(x,y)\), since that complement is the coupled event \(x\in K\). Subtracting the common neutral mass on the connectivity event proves (NR12).

Residual connectivity together with \(x\in K\) implies \(y\in K\) in the reconstructed full support, so \(0\le c_G(x,y)\le\rho_G(x,y\in K)\). Also \(r_G(x,y)\le\rho_G(x\in K)\). On the vacuum connectivity event, \(C_x=C_y\); the density in (NR11) is consequently unchanged when exchanging \(x\) and \(y\). This proves the second singleton bound and hence the stated minimum bound on \(r_G\).

The deficit-weighted rejection is not an independent intersection probability. Neither its definition nor subtraction of the nonnegative correction bounds the loss by \(\rho_G(x,y\in K)\). The source correctly leaves that stronger claim unproved.

## Shifted-charge diagnostic

Equation (NR13) and the following clock comparison pass. The count is on the full undirected total-current multigraph, so it includes zero-residue edges with positive multiplicity. Replacing that multigraph by the nonzero-residue skeleton would not be justified.

For each fixed original tuple and total multiplicity array \(k\), feasibility for a charge \(a\) requires both vertex parity \(\deg_k(v)\equiv a(v)\pmod2\) and component charge \(\sum_{v\in C}a(v)\equiv0\pmod4\). Whenever feasible, the number of labeled orientations is \(2^{M-|V|+c(k)}\), independent of the feasible charge. Adding \(2\mathbf1_x+2\mathbf1_y\) preserves the parity condition.

Let \(m_C\) count original physical marks in a support component and let \(t_C=\mathbf1_{x\in C}+\mathbf1_{y\in C}\). The original parity condition forces \(m_C\) to be even. The shifted compatibility condition is
\[
m_C+2t_C\equiv0\pmod4.
\]
For an originally feasible multigraph, \(m_C\) is zero or four. The shifted condition then holds exactly when every \(t_C\) is even, equivalently when the two distinct test sites share a component. For a shifted-feasible multigraph that is not originally feasible, the four original marks must be divided into two components with \(m_C=2\), each containing exactly one test site. These exhaust the extra sector. The equal orientation count on the common sector, followed by the original nonnegative endpoint summation, proves (NR13) with precisely one nonnegative split contribution and no extra factor of two.

This component-charge calculation also checks repeated auxiliary labels and source-endpoint coincidences. If a test site equals an original endpoint, its local shifted charge is three modulo four, but the same parity and component-sum conditions apply. The two additional occurrences at each test site must be counted as charge two; they are not two newly distinct vertices. The source hypothesis keeps the four original endpoints distinct through disjoint profile supports, and this audit makes no extension to coincident original endpoints. The diagnostic assumes \(x\ne y\); the separate squared-loss statement already handles \(x=y\).

For the final inequality, put \(s=2\mathbf1_x+2\mathbf1_y\). The order-two character \(f_s\) takes values in \(\{-1,1\}\), so \(f_qf_s=f_{q+s}\) pointwise. Its vacuum expectation is \(G_G(x,y)^2\) under the exact two-Ising-replica clock representation. The accepted finite-group positivity lemma gives \(\operatorname{Cov}(f_q,f_s)\ge0\): its two-replica expansion has two leading difference factors and nonnegative interaction coefficients. Thus
\[
\mathscr Z_{q+s}\ge \mathscr Z_qG_G(x,y)^2.
\]
Summing with the unchanged nonnegative source weights and dividing by \(\mathscr A>0\) proves the asserted normalizer inequality, including tuples with \(\mathscr Z_q=0\). The positive split contribution prevents dropping that term to infer charged connectivity domination.

## Scope and verification record

The proved comparison is a finite-volume statement for arbitrary bounded uncolored root-component observables, together with the actual critical scalar bounds (NR9)–(NR10) and the explicitly stated finite-volume limsup bound. It uses the original collision-conditioned source law and its matching complete-record law throughout.

The argument constructs no infinite vacuum or exterior-current law, does not change the record law when the vacuum background is changed, and does not prove a two-root occupation bound. Applying the finite argument at another coupling vector requires that vector's own charged record law. It consequently gives no comparison at positive cooling time while retaining \(\zeta_0\), no useful fraction of the actual entropy term, no clipped aggregate estimate, and no certificate sign.

Only this new review file was written for the audit. No source, canonical manuscript, shared navigation file, or existing review was edited. No numerical experiment, old verification rerun, or commit was used. The frozen source hash was checked against the supplied blob before the review and again after writing it.

## Final-file addendum

The final [source manuscript](neutral-root-deletion.md), Git blob `f793cfeaa5c27d6e5fc22ef5d0e25c323fd141e1`, also passes. Lacia checked the actual final file against the audited version: replacing only its final provenance paragraph by the exact paragraph read during the original audit reproduces blob `98e961a62189b949f49aac1e79156f15a0213ce6`. The resulting unified diff contains exactly that one paragraph replacement. Every preceding byte, including all equations, proof text, hypotheses, and scope limitations, is unchanged.

The replacement links to this existing review, accurately reports the nonparticipating PASS for (NR1)–(NR13) and the checked source normalization, uncolored common submeasure, critical passage, and split sector, and correctly states that no mathematical correction was required. The development attribution remains distinct from the independent review. This addendum changes only the review file; no source edit, canonical or navigation edit, numerical experiment, old verification rerun, or commit was made by the reviewer.

## Critical-upgrade audit

Research date: 2026-10-08. **PASS** for the complete frozen critical-law upgrade in [neutral-root-deletion.md](neutral-root-deletion.md), SHA-256 `4eb0047c7141d2973bfbbd1f44955b9afff7edeaea0291c9c661fc4521017695`, Git blob `241974747f8d65bd03881838aed7bd9f326fac5b`. The audit covers all of (NR14)–(NR20), their proof, and every associated introduction, scope, and provenance edit. No mathematical correction is required.

Lacia first inspected this upgrade after its new freeze and did not propose, develop, or author its construction. The research lead's proposal, the thermodynamic-limit contributor's authorship, and the joint-source contributor's development check remain author-side work. The earlier audit and final-file addendum above are preserved as reviews of their explicitly identified versions.

### Exact delta and accepted interface

The entire actual upgraded source was read. Removing only the new 98-line section and reversing the identified introduction, two post-(NR9) scope sentences, first final scope paragraph, and final provenance edit reproduces the previously audited source blob `f793cfeaa5c27d6e5fc22ef5d0e25c323fd141e1`. This full-content hash check confirms that (NR1)–(NR13) and their existing proof are unchanged outside those two explicit scope sentences.

The actual [peer vacuum-current interface, (IHR6)–(IHR8)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md#2-no-infinite-component-in-the-actual-fixed-source-law) was read at the needed scope: the homogeneous critical vacuum law exists, finite-edge current distributions converge in total variation from free boxes, and every component of the union of two independent vacuum currents is almost surely finite. The inspected peer source has SHA-256 `ff5d1f92f64200457b0783b7a55af4c90febec2d8f80ce6265eec86fa08d6f04`. Its adopted [independent review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-plane-hilbert-reconstruction.md) was checked for the acceptance and fixed-source scope; the underlying ADS and critical-continuity theorems were not re-audited.

The actual [bridge construction, (15a)–(15c)](pair-current-bridge-response.md#actual-current-record-at-fixed-scale), and its [independent current-law review](pair-current-bridge-response-review.md#actual-current-law) were also inspected. The bridge source has SHA-256 `6d9c94384ede7f6ceb781190af68db11b437a2abeaa340234b42e805ccc8a924`. Its bounded finite-edge tilt and countable complete-root-record argument are applicable interfaces. Its strict positivity for positive cooled couplings does not itself justify hard deletion; (NR14) provides the separately required positive normalizer.

### Hard-zero construction

Equations (NR14)–(NR16) pass.

In a finite box, forcing a vacuum current to vanish on \(F\) removes precisely the factors belonging to those edges from its unnormalized sum. The probability is therefore \(Z_{\Lambda\setminus F}/Z_\Lambda\). Multiplication of the spin weight by the displayed exponential cancels precisely the same interactions. The graph retains its vertices, and the normalized partition convention contributes no factor for any resulting isolated spin.

Finite-edge total-variation convergence passes the zero-count event, while local spin convergence passes the bounded exponential. Their common limit is \(a_F\). Its pointwise lower bound is \(e^{-\beta_c|F|}\), and its upper bound one follows from the probability identity. Consequently the independent pair has zero-count probability \(z_F=a_F^2\ge e^{-2\beta_c|F|}>0\). The exponent two and both normalizations in (NR14)–(NR15) are correct.

The density in (NR15) is nonnegative and normalized even though it vanishes away from the hard-zero event. Both the indicator and its normalizer factor by color, so conditioning preserves independence of the two vacuum currents. Absolute continuity preserves the original empty local source parities and almost-sure finiteness of every union component. This uses the accepted actual vacuum law and does not posit an independent charged exterior law.

For fixed finite \(E,F\), take the product of the accepted one-current finite-edge limits on \(E\cup F\), multiply by the bounded indicator, and normalize. The normalizers converge to the strictly positive \(z_F\), so this operation preserves total-variation convergence. In finite volume it is exactly the ordinary deleted two-current law, proving (NR16) and identifying the constructed law with the free-exhaustion limit. Every division fixes \(F\) first; neither this step nor any later step requires a positive lower bound uniform over growing deletion sets.

### Complete root record and mixture

Equations (NR17)–(NR19) pass for every fixed finite nonempty \(B\).

A root-union record specifies a finite \(C\supseteq B\), both exact internal count arrays, and zero counts on all crossing edges. Requiring every internal component to meet a root rules out extra unrooted components; isolated roots remain valid. Finite lattice degree makes the certificate a finite cylinder event. Thus (NR16) passes each fixed record probability once its finite neighborhood lies in the box. The countably many records exhaust the limiting probability space because a finite union of the almost surely finite rooted components is finite. Their total mass is one, not merely a subprobability mass.

The stated minimum identity then gives convergence in \(\ell^1\), hence total variation under the supremum-over-events convention. The minimum is dominated by the summable limiting atom mass, so the passage does not require a uniform component tail estimate. Exact colored vacuum records legitimately establish (NR17); projecting them yields the uncolored vertex and support kernels. This convergence argument does not extend the neutral comparison to current colors.

For the mixture, the queried-edge set \(F\) is finite almost surely under the established original complete-record law and ranges over a countable space. Its marginals \(\Pi_\Lambda\to\Pi_0\) converge in total variation by projection of that accepted law. An arbitrary independent policy seed creates no atom requirement on the seed itself: the vacuum kernel depends only on \(F\), and the mixture uses this countable marginal.

The two terms in (NR18) correctly separate the change of mixing measure from the change of kernel. The former is bounded by \(\|\Pi_\Lambda-\Pi_0\|_{\rm TV}\), and the latter is a \(\Pi_0\)-average of quantities at most one that vanish at each fixed \(F\). Arbitrary kernel extensions before a fixed \(F,B\) enter the box do not affect their eventual limits. Bounded convergence consequently proves (NR18) without any moment of \(|F|\), averaged reciprocal normalizer, or uniform-in-\(F\) bound.

Taking \(F=\varnothing\) supplies total-variation convergence of the undeleted root law. The triangle inequality, (NR18), the finite estimate (NR7), and the original collision-component occupation limit prove (NR19) with exactly the stated constant. The right side continues to use the original four-profile collision law.

### Limiting common submeasure

Equation (NR20) passes for both stated uncolored versions.

For each fixed finite \(C\), its incident-edge deletion is a finite bounded positive spin tilt. At fixed \(R\), all original source sums are finite; restricting their coefficients outside \(C\) therefore leaves finite local spin expressions. Local spin convergence passes both the restricted deficit and its positive original denominator. The finite deficit ratios are in \([0,1]\), so the limiting ratio also lies in that interval.

To make the measure passage explicit, write \(f_\Lambda(C)=D_{\Lambda\setminus C}/D_\Lambda\) and \(f(C)=D_{c,\setminus C}/D_c\). On the common countable root-observable space,
\[
\sum_C\left|f_\Lambda(C)\mu_{\Lambda,B}(C)-f(C)\mu_{c,B}(C)\right|
\le\sum_C|\mu_{\Lambda,B}(C)-\mu_{c,B}(C)|
+\sum_C\mu_{c,B}(C)|f_\Lambda(C)-f(C)|
\longrightarrow0.
\]
For edge supports the same formula uses the vertex union in the density. The first term is the established root-law convergence, and the second is bounded convergence. Hence the finite common submeasures converge in total variation. Their domination by both finite root laws passes using (NR18), while their masses pass using convergence of the original collision-component law. This proves every part of (NR20). It also proves the oscillation bound for arbitrary bounded uncolored root observables without claiming a newly constructed colored charged exploration or an independent coupling with its exterior.

### Updated scope and verification

The actual critical vacuum construction and (NR17)–(NR20) now justify the actual critical root-law comparison. **This upgrade supersedes the finite-root-law-only limitation recorded in the earlier version-specific audit above.** The earlier scalar proof remains valid on its own, and the revised introduction, post-(NR9) explanation, and final scope accurately identify the new stronger conclusion.

The uncolored comparison restriction remains unchanged: complete colored vacuum convergence is used to construct the kernels, while their comparison and common neutral submeasure concern only the stated uncolored data. The matching-law thermal restriction also remains unchanged. These critical baseline kernels and their \(\zeta_0\)-mixture do not justify retaining \(\zeta_0\) while changing the vacuum background to positive cooling time. No two-root occupation bound, clipped compensation estimate, useful fraction of the actual entropy term, certificate sign, or growing-scale rate follows.

All four original profiles, their independent source sums and normalization, the stopping policy, queried zeros, response window, and staircase remain unchanged. The upgrade's development attribution and pending new-review statement correctly describe the frozen version. Only this critical-upgrade audit was appended to the existing review; the earlier review text was preserved. No source, accepted interface, canonical or navigation file was edited, and no numerical experiment, old verification rerun, or commit was used.

## Final upgrade-status addendum

The final [source manuscript](neutral-root-deletion.md), SHA-256 `9f20fbfa26226df63373fea519d28556b88a0147178dfbd61f959041724d1bff`, Git blob `d1b07827c52c24a96aaaa71834507d64deca578a`, passes the final provenance check. Replacing only its last paragraph with the paragraph read at the upgrade freeze recovers SHA-256 `4eb0047c7141d2973bfbbd1f44955b9afff7edeaea0291c9c661fc4521017695`. The actual unified diff contains exactly that paragraph replacement; all preceding bytes, including every equation, proof paragraph, and scope statement, are unchanged.

The new link resolves to the existing [critical-upgrade audit](#critical-upgrade-audit). Its report of a nonparticipating PASS for (NR14)–(NR20), the complete new proof, and all associated scope and provenance changes matches that audit, as does the statement that no mathematical correction was required. Development roles remain accurately distinguished. Only this status addendum was appended to the review; its earlier content was preserved. No source, canonical or navigation edit, numerical experiment, old verification rerun, or commit was made by the reviewer.

## Canonical integration audit

Research date: 2026-10-08. **PASS** for the complete frozen canonical promotion and its single pointer edit. The complete [canonical manuscript](../work/neutral-root-deletion.md), the revised [source provenance](neutral-root-deletion.md), and the actual diff and surrounding context in [stopping-loss-occupation.md](../work/stopping-loss-occupation.md#independent-current-warning-and-verification) were read. No mathematical, correspondence, link, or pointer correction is required.

Lacia did not author or develop the neutral-root proof, its critical upgrade, this canonical promotion, or the pointer. This is a nonparticipating correspondence and scope audit of the already independently reviewed proof, not a new independent vote obtained by recounting the earlier mathematical audit. The previously recorded review remains preserved at its identified versions.

### Frozen packet

The three supplied identities were checked against their actual file contents.

| File | SHA-256 | Git blob |
| --- | --- | --- |
| [Canonical manuscript](../work/neutral-root-deletion.md) | `8b9ffc19e98b14175eb359afb8a2867acd72b680f23216730152073405fc38e9` | `b7db23ee7f57f390f9267022e196af83ad617a8a` |
| [Source manuscript](neutral-root-deletion.md) | `11e105f9780bf01d81995fef80374c78e43a909c16631be4de9ab3ae0ede459c` | `ff01fd9aca2e38bcf3b5ee8110acdfb2e3daa76c` |
| [Stopping-loss pointer](../work/stopping-loss-occupation.md) | `974ecd9e5cdf01f1b41d401390cbf8f85fbe8c3055d78a04eed7c9ce86529381` | `87007ca487e4e08d9037d652b2853c8e82de9070` |

### Complete canonical correspondence

Every equation (NR1)–(NR20) occurs exactly once in order in both source and canonical files. The entire canonical body, including all proof paragraphs, definitions, hypotheses, introduction, scope limitation, and first provenance paragraph, is identical to the current source body after normalizing relative link destinations. The only remaining textual difference is the final provenance paragraph's reciprocal source/canonical pointer and description of the promotion. The raw full-file diff was also inspected; it contains only those relative-link adjustments and that final paragraph change.

Consequently the promotion retains the complete finite neutral-density proof and uncolored common-submeasure coupling, queried-zero decorations, total-variation normalization, squared long-pair bound, exact rejection/correction decomposition, and additional split sector. It also retains the entire actual critical construction: hard-zero normalizers, independent deleted vacuum currents, complete colored vacuum-record convergence, countable queried-set mixture, actual uncolored total-variation estimate, and limiting common neutral submeasure. The matching-law thermal restriction, the absence of a two-root improvement and actual entropy budget, the distinction between colored convergence and uncolored comparison, and the lack of growing-scale uniformity are unchanged.

All relative links and their named heading targets in both files were checked. The four local accepted proof links resolve to the same work files after promotion. The bridge link now correctly uses `../msg/pair-current-bridge-response.md#actual-current-record-at-fixed-scale`, so the credited (15a)–(15c) refer to the source's actual equation namespace. The peer path and its (IHR6)–(IHR8) heading remain unchanged and resolve to the same accepted file. Both mathematical-review links, the critical-upgrade anchor, and the reciprocal source/canonical links resolve correctly.

### Source provenance delta

Only the last source paragraph changed from the previously audited final source. Replacing that paragraph by the exact prior paragraph reproduces SHA-256 `9f20fbfa26226df63373fea519d28556b88a0147178dfbd61f959041724d1bff`. All preceding source bytes are therefore unchanged.

The historical statement about no canonical edit is now expressly limited to source development and review, and the paragraph adds the canonical backlink and pending correspondence-audit status. The canonical counterpart uses the complete-source backlink and identifies its promotion. These changes accurately separate the earlier source work from the newly authorized canonical promotion, preserve development attribution and completed mathematical-review status, and make no new mathematical claim. The pending status accurately describes the frozen packet before this appended audit.

### Exact pointer scope

The actual Git diff against `HEAD` adds exactly one paragraph, immediately after the independent-current tree warning and before its existing verification paragraph. Removing that paragraph reproduces the predecessor file byte for byte, Git blob `f3c9d093a814080e30ce5e23ac2e5b77be007153`. The earlier theorem, equation (9), warning, and review paragraph are unchanged.

The new paragraph links to the canonical neutral-root theorem and accurately states actual critical total-variation control for uncolored root laws and the original complete-record mixture of finite-edge deletions. Its squared-correlation loss is exactly the left side of (NR9), bounded by the minimum of the original two **one-point** occupation probabilities. It does not replace that minimum by the two-root occupation probability. The pointer's deficit-ratio distinction correctly preserves the warning that an independently sampled vacuum component hitting an independent \(K\) is a different event. Its express exclusion of an actual-\(S\) budget and a two-root strengthening matches the canonical theorem's scope.

### Verification boundary

Only this canonical integration audit was appended to the existing review, preserving all earlier review bytes. The source, canonical manuscript, pointer file, accepted interfaces, cavity work, and shared navigation were not edited by the reviewer. No prior mathematical verifier, numerical experiment, or commit was run. Other workspace changes are outside this three-file audit.

## Final canonical-status addendum

**PASS** for the final source and canonical review-status update. Lacia inspected both actual final paragraphs and their exact diffs. In each file, the sole change replaces the pending correspondence-audit clause with a link to the completed [canonical integration audit](#canonical-integration-audit) and its PASS statement. Reversing only that replacement recovers the audited canonical SHA-256 `8b9ffc19e98b14175eb359afb8a2867acd72b680f23216730152073405fc38e9` and source SHA-256 `11e105f9780bf01d81995fef80374c78e43a909c16631be4de9ab3ae0ede459c`. Thus all earlier bytes, including (NR1)–(NR20), their complete proof, scope, and development attribution, are unchanged. The stopping-loss pointer is unchanged from the audited packet.

Both new relative links resolve to the existing canonical integration heading in this review. Their report of a nonparticipating PASS for complete proof correspondence, source provenance, and the exact single-pointer edit without correction accurately matches that audit.

| Final file | SHA-256 | Git blob |
| --- | --- | --- |
| [Canonical manuscript](../work/neutral-root-deletion.md) | `de40d4248440999e9b2393411a37fde04101a94089a42e5f4b4ba5309adc8f32` | `cfd42ee4e7945b62cf7bd71c753032e7a52e95be` |
| [Source manuscript](neutral-root-deletion.md) | `740f6c9418aacc727394ea317717dd20b191ae64fbcf709bb600ee6aa9293655` | `8b02b64da01732e5e9d40fad5ea059ef981b0a4d` |
| [Stopping-loss pointer](../work/stopping-loss-occupation.md) | `974ecd9e5cdf01f1b41d401390cbf8f85fbe8c3055d78a04eed7c9ce86529381` | `87007ca487e4e08d9037d652b2853c8e82de9070` |

All review content preceding this addendum is preserved byte for byte, with preceding-content SHA-256 `164b6aeeceec235f10631144ebd8d5ca9608ec722efa0a774078614a93084e1f`. The complete final review digest is recorded in the completion report after this addendum is saved. Only this review was appended; no source, canonical, pointer, navigation, or cavity edit, prior verification rerun, numerical experiment, or commit was made by the reviewer.
