# Independent weighted whole-plane transport review

Review date: 2026-10-08. **Pass after one scope correction:** the complete [weighted whole-plane transport source](weighted-whole-plane-transport.md), equations (1)–(24) and all intervening prose, proves the stated physical coupling, finite weighted budget of infinite total observation mass, simultaneous strip discrepancy limit, and uniform finite-source transport rate. No equation, constant, or main proof step required correction. The final test-function corollary now explicitly requires measurability.

## Independence and audited version

Lacia first encountered this proof as a fresh nonparticipating reviewer after the manuscript was saved and frozen. Lacia did not develop its real-weight construction, logarithmic weight, budget, or truncation estimate. The coordinating lattice-response author and research lead supplied development contributions; neither is treated here as an independent reviewer. The earlier cavity-compensation audit is a separate task and supplies no validation of this proof.

The complete original file was read at SHA-256:

    f7189d12fdb430f628cdafc2e117cce4f901502473aff2ce2f774261987dbbd5

Before issuing this pass, Lacia reported that the sentence after (24) must require a bounded measurable function. Global Lipschitz continuity for an extended cost with infinite distances does not by itself imply measurability for the physical product sigma-algebra, so the unqualified expectation statement needed that restriction. The author added exactly the word “measurable.” Readback and reconstruction of the original hash confirmed that no other source text changed. This review passes the corrected saved file at SHA-256:

    3b2ff7074e76ca059157e6ef4abfadf3bed5f348be5f6a972592afd2677fd07c

The accepted interfaces inspected were the complete [physical color-transport theorem](../work/homogeneous-physical-color-transport.md), including its finite allocation/FK construction, exact endpoint reduction, canonical passage, cross-pair telescope, and profile domination; the [critically dominated canonical-state theorem](../work/thermodynamic-limit.md#result-and-scope), including uniqueness and local stability; and the [signed energy product theorem](../work/signed-energy-product.md#theorem), including its [canonical passage](../work/signed-energy-product.md#infinite-volume-passage) for arbitrary pair probes. The spatial infrared convention was checked where used in the accepted physical theorem and its telescope. These are accepted inputs at their stated interfaces, not new claims that their underlying proofs or external literature were reaudited.

Only this new review file was written. No source, canonical, shared-navigation, peer, or other-unit file was edited by this reviewer. No commit, numerical scan, old proof execution, or verifier rerun was performed. The read-only hash reconstruction checked the author's exact scope correction.

## Physical profile and observation

**(1)–(4) pass.** The folding map covers the entire physical plane once: the \(\sigma\) layer covers \(y\le0\), and the \(\tau\) layer covers \(y\ge1\). The selected row is the original physical rung at \(r=0,x=1\); its field \(-\beta+2\beta t_z\) stays in \([-\beta,\beta]\). The profiles \(\mathbf0\) and \(\mathbf1\) are the prescribed original and unit-shifted straight defects, and every intermediate profile defines an actual canonical critically dominated signed state.

The cost counts both physical spins separately, with finite nonnegative coordinate weights and a possibly infinite total. It does not project to the allocation, identify physical colors, or apply a noise channel. The cross-layer quantity \(M_{\mathbf t}(a,b)\) is the actual spin-pair moment at longitudinal coordinate zero. It remains well-defined for any two folded labels, whether or not the corresponding physical sites form an interaction edge.

## Real-weight majority construction

**(5)–(6) pass with the exact physical marginals.** For fixed ordered allocations \(A\subset B\), the plus domains are ordered as \(A\subset B\), while the minus domains are ordered as \(B^c\subset A^c\). The finite color laws have coupling \(2J\). The accepted monotone FK coupling, using isolated omitted vertices and zero omitted-edge parameters, places each lower cluster inside a unique upper cluster.

Conditional on both FK configurations, independent fair lower roots remain the exact lower color law. In each upper cluster the weighted-majority sign is fair by simultaneous reversal of the lower signs; an independent fair tie sign covers both exact ties and zero total observed weight. Distinct upper clusters use disjoint lower-root sets and independent tie coins, so their signs are independent even though each can depend on several lower roots. Thus the upper color law is also exact conditional on the bonds. Integrating the bond coupling preserves each normalized free Ising color marginal.

The two color-channel couplings are independent conditional on \(A,B\). At each endpoint their marginal color kernels depend only on that endpoint's own allocation. Averaging over the ordered allocation coupling therefore preserves the required product of its two conditional color laws, and hence the actual endpoint physical spin measures. No conditional color normalizer is dropped.

A sign mismatch at a common-allocation site flips both physical spins. For weights \(w_i\), writing \(S_K=\sum_iw_i\varepsilon_i\), its weighted expected physical cost is consequently \(W_K-\mathbb E|S_K|\), with no missing factor two. Conditioning on a root of maximum weight gives

\[
\frac{|x+w_{\max}|+|x-w_{\max}|}{2}
=\max\{|x|,w_{\max}\}\ge w_{\max}.
\]

Therefore the first inequality in (6) holds for arbitrary nonnegative real weights. The pairs involving a maximum weight already contribute \(\sum_{j\ne i_{\max}}w_j=W_K-w_{\max}\) to \(\sum_{i<j}\min(w_i,w_j)\), proving the second inequality without an integer-weight assumption.

**(7) passes.** If \(A_0=\sum_av_a\le B_0=\sum_bv_b\), then for each \(a\), \(B_0\ge v_a\) implies \(\sum_b\min(v_a,v_b)\ge v_a\). Summing proves the claimed bound by the minimum of the two totals, including zero weights and empty observed groups. Applying it to observed lower-cluster vertices converts (6) to the weighted unordered vertex-pair cost.

**(8) passes, including its diagonal coefficient.** On a common domain, monotone FK connectivity makes the averaged upper-connected/lower-disconnected indicator exactly the difference of normalized free color propagators. The weight \(\min(v_a,v_b)\) is fixed and nonnegative, so the accepted pointwise endpoint reduction applies unchanged. The plus allocation integrand is increasing; the minus integrand is decreasing. Their endpoint increments add to \(M_1-M_0\).

At a changed-allocation site the two physical products are opposite, which forces exactly one physical-spin mismatch regardless of root signs. Its expected weighted cost is

\[
v_a\,\mathbb P(a\in B\setminus A)
=\frac{v_a}{2}[M_1(a,a)-M_0(a,a)].
\]

Together with the unordered off-diagonal sum, this gives exactly the half ordered double sum in (8). All entries \(M_1-M_0\) are nonnegative. The finite construction retains ordered allocations and can depend on the chosen weights and observed set. Passing a fixed finite observation through free folded boxes uses only finitely many spin probabilities and correlations and the accepted canonical local limit; no infinite conditional color specification is assumed.

## Complete-plane compactness

**(9)–(10) pass.** Each finite observed coupling can be extended by the actual endpoint conditional laws given its own finite observed configuration. The extension preserves both full physical marginals and the already established finite-observation bound. There is no later attempt to reuse a free-color estimate under pinned physical spins.

The physical configuration space is a compact metrizable countable product of finite spin spaces. Its couplings with two fixed marginals form a compact closed set. For a fixed finite \(D_m\), its weighted cost is a bounded continuous cylinder function; along the extracted subsequence it is eventually bounded in expectation by the budget for \(D_n\), and hence by \(\Omega(v)\). The limiting bound on each \(D_m\), followed by monotone convergence, supplies one full-plane coupling with expected cost at most \(\Omega(v)\). Finite expectation implies finite weighted cost almost surely.

Although the arbitrary conditional extension need not preserve allocation order outside \(D_n\), for each fixed site that order holds in every sufficiently late \(D_n\). It is a closed finite-coordinate condition and passes to the limiting coupling. Countability then gives simultaneous allocation order on the full plane.

For any two ordered selected-row profiles between \(\mathbf0\) and \(\mathbf1\), the same proof uses their own nonnegative correlation increment. That increment is bounded entrywise by \(M_{\mathbf1}-M_{\mathbf0}\). The homogeneous budget therefore bounds their transport costs as stated. This gives a coupling for each fixed profile pair; no universal joint coupling indexed by all profiles is needed or claimed.

## Infinite-mass spatial budget

**(11)–(14) pass.** The weight is positive at every physical coordinate. Its \(r=0\) transverse sum diverges, so it has infinite total mass. The accepted homogeneous cross-pair telescope is exactly (12), with factor two and transverse separation \((d,r+r'+1,0)\). Every summand is nonnegative, allowing the regrouping by \(r,r',d\) and the supremum bound in (13) by Tonelli. The factor \(1/2\) in (9) cancels the telescope's factor two.

For a transverse pair at separation \(d\), at least one of \(|x|,|x+d|\) is at least \(|d|/2\). Its depth factor is at most \(A\), while the minimum of both weights is independently at most \(B\). This proves (14), uniformly in the depth ratio and including \(d=0\).

**(15) passes with the displayed constant.** On \(2^k\le d<2^{k+1}\), the logarithmic lower bound in the source gives

\[
\frac{A}{[1+\log(1+d/2)]^p}
\le C(k+1)^{-p},
\qquad C=A(2/\log2)^p.
\]

The sum of \(1/d\) over the block is at most one. Since \(C\ge B\), with \(a=(C/B)^{1/p}\), the decreasing integral estimate gives

\[
\sum_{n\ge1}\min(B,Cn^{-p})
\le\int_0^\infty\min(B,Cx^{-p})\,dx
=\frac{p}{p-1}C^{1/p}B^{1-1/p}.
\]

Substitution yields exactly \(2p/[(p-1)\log2]\) in (15). All depth weights are strictly positive, so this use of \(A/B\) has no zero denominator.

**(16) passes.** The two signs of nonzero \(d\) supply the factor \(4p/[(p-1)\log2]\). At \(d=0\), the physical separation \(r+r'+1\) is at least one, so the stated infrared bound is at most \(K_{\rm IR}\); its weight \(B\) is at most \(A^{1/p}B^\gamma\). Writing the larger depth as the smaller plus \(k\) gives

\[
A^{1/p}B^\gamma=e^{-\zeta r}e^{-\zeta\gamma k},
\qquad
\sum_{r,r'\ge0}A^{1/p}B^\gamma
=\frac{1+e^{-\zeta\gamma}}
{(1-e^{-\zeta})(1-e^{-\zeta\gamma})}.
\]

The diagonal depth pair is counted once and each positive depth difference twice. Since \(p>1\), one has \(\gamma>0\), so the resulting constant is finite for every \(\zeta>0\). This proves finiteness of the homogeneous response budget despite the infinite total observation weight.

## Simultaneous discrepancy limit

**(17)–(18) pass.** For a fixed depth \(R\), a mismatch with \(0\le r\le R\) and \(|x|\le L\) satisfies

\[
\frac{\mathbf1_{\rm mismatch}}{\ell(L)^p}
\le e^{\zeta R}v_{\zeta,p}(r,x)\mathbf1_{\rm mismatch}.
\]

Splitting at a fixed \(L_0\), the finite inner count vanishes after division by \(\ell(L)^p\). The remaining normalized count is bounded by \(e^{\zeta R}\) times the weighted disagreement tail outside \(|x|\le L_0\). The full weighted cost is integrable and finite almost surely, so this tail vanishes both almost surely and in mean. This proves the claimed little-\(o\) limit, not merely a bounded normalized count. Intersecting the probability-one events over the countable integer depths gives the simultaneous assertion in the same coupling; the \(L^1\) assertion holds for each fixed depth. No growing-depth uniformity is inferred.

## Finite source and nonedge response

**(19) passes.** The finite profile perturbation changes only finitely many physical rung couplings by \(2\beta t_z\). Its exponential density is bounded, strictly positive, and normalized by its actual expectation under \(\mu_{\mathbf0}\). The tilted law has the modified local Gibbs specification; critically dominated uniqueness identifies it with \(\mu_{\mathbf t^{(N)}}\). These finite profiles eventually agree exactly with the target profile on every fixed finite neighborhood, so accepted local stability identifies the limiting canonical state. An infinite density is not used.

**(20) passes uniformly in both physical labels and the profile.** For \(N<M\), interpolation changes a finite set of actual couplings and stays within \([-\beta,\beta]\). Normalized differentiation is therefore a bounded finite-source calculation. The signed energy product theorem applies to the pair \(\sigma_{a,0}\tau_{b,0}\), including when this is not an interaction edge. Each of its four comparison propagators to a source rung at height \(z\) has longitudinal separation \(|z|\). The covariance is bounded by \(2K_{\rm IR}^2/z^2\). Multiplication by the coupling increment \(2\beta t_z\le2\beta\) and the two-sided tail bound give

\[
4\beta K_{\rm IR}^2\sum_{|z|>N}z^{-2}
\le\frac{8\beta K_{\rm IR}^2}{N}.
\]

Allocation-color monotonicity supplies the lower sign; no ferromagnetic monotonicity of the signed physical spin law is substituted. Passing \(M\to\infty\) uses local stability for each fixed probe and preserves the bound, whose constant is independent of that probe and profile. No infinite source is differentiated.

## Uniform weighted transport rate

**(21)–(22) pass.** The parameter relations give \(w^q=v_{\zeta,p}\) exactly and \(p'>1\). Both factors of \(w\) are at most one, so \(w\ge\varepsilon\) forces the separately stated depth and transverse restrictions. Counting their integer possibilities yields (22), with its conservative exponential upper bound, and proves finiteness of the level set.

**(23) passes.** Apply the complete-plane coupling argument to the ordered profiles \(\mathbf t^{(N)}\le\mathbf t\). On \(D_\varepsilon^2\), the half-sum coefficient combined with (20) is exactly \(4\beta K_{\rm IR}^2/N\), and \(\min(v_a,v_b)\le1\). Outside that pair set, at least one weight \(w\) is below \(\varepsilon\), giving

\[
\min(v_a,v_b)
=\min(w_a,w_b)^q
\le\varepsilon^{q-1}\min(w_a,w_b).
\]

The nonnegative profile increment is bounded by the homogeneous increment, so the remaining half-sum is at most \(\varepsilon^{q-1}\Omega(w)\), and then at most the displayed \(\varepsilon^{q-1}\mathcal C_{\zeta',p'}\). The finiteness already proved for the homogeneous budget justifies use of the full-plane construction here.

**(24) passes, including the uniform supremum.** With \(\varepsilon=[(\log N)/8]^{-p'}\), the exponential in (22) equals \(N^{1/8}\). Squaring its cardinality bound gives \(O(N^{1/4}(1+\log\log N)^2)\), while

\[
\varepsilon^{q-1}
=8^{p'(q-1)}(\log N)^{-p'(q-1)}
=8^\eta(\log N)^{-\eta}.
\]

The first term in (23) is \(O(N^{-3/4}(1+\log\log N)^2)\) and is absorbed into the claimed logarithmic rate. The homogeneous finite budget bounds all remaining finite values of \(N\), allowing the use of \(\log(2+N)\). Every constant is independent of the deterministic profile. Taking the supremum therefore requires no interchange of a nonuniform convergence limit with profile optimization. The full unit profile is included at strength one.

The corrected bounded measurable globally Lipschitz test-function corollary follows by applying its global inequality inside a finite-cost coupling and taking expectations. The source correctly declines to replace this condition by coordinatewise oscillation bounds on an infinite product space.

## Scope and conclusion

The statements concern complete physical plane marginals of the actual canonical signed-twist Gibbs laws. The positive logarithmic weights change the cost, not the observed spins or their law. Infinite total observation mass makes the result stronger than the automatic transport convergence associated with a summable product metric.

The proof does not assert a finite unweighted number of mismatches, absolute continuity of the homogeneous plane laws, a full-plane likelihood, or finite unweighted relative entropy. The finite Gibbs densities in (19) are confined to finite sources. The simultaneous strip result fixes each finite depth, and the transport rate does not resolve the unweighted susceptibility or complete-plane entropy target. No estimate is reused after conditioning on pinned physical spins.

The corrected saved manuscript passes all twenty-four equations and the complete proof within these limits. This review covers the corrected source hash above; any later provenance update or canonical promotion requires its own correspondence check.

## Canonical correspondence addendum

Addendum date: 2026-10-08. **Pass:** the complete canonical proof, source provenance and backlink, and exact predecessor pointer correspond to the corrected independently audited manuscript. Lacia remained a nonparticipant in the promotion; the author completed and froze the packet before this audit. No additional mathematical or scope correction was required. Only this addendum was appended, preserving the original 159 review lines.

The actual files read and hashes verified were:

| File | SHA-256 |
| --- | --- |
| [Canonical weighted transport proof](../work/weighted-whole-plane-transport.md) | 79f79106bca73906d528d2feb91518ddccd72cd8c0f892196438d1cbc038a739 |
| [Source with canonical backlink](weighted-whole-plane-transport.md) | 8b1eb7db23b9affe6689ed3deb13bfd889adc07124fec9a456a4adb5e8c7fcc0 |
| [Earlier physical color-transport theorem](../work/homogeneous-physical-color-transport.md) | 43a4619359f24e70cf583b60ee948aa63d42359612a9b698b4f9fe8f44f41de7 |

The full canonical file was read, including all twenty-four equations, their intervening proofs, the test-function corollary, and the final scope and provenance. Its complete body through the mathematical scope paragraphs is byte-identical to the corrected source after the two work-directory links are made relative to the canonical destination. Every equation tag (1)–(24) occurs exactly once and in the same order. The requirement that the final globally Lipschitz test function be measurable is retained.

Reverting only the source's final provenance paragraph in memory reconstructs the corrected audited SHA-256 3b2ff7074e76ca059157e6ef4abfadf3bed5f348be5f6a972592afd2677fd07c exactly. Thus the source correspondence is tied to the saved file passed above, rather than merely to a current unaudited copy. Its exact diff contains only that final paragraph's review status, canonical backlink, and promotion-aware description of the files changed.

The canonical proof preserves the real-weight majority construction with exact normalized physical marginals, the minimum-pair inequality, the annealed endpoint and diagonal coefficient, and the finite-observation-to-complete-plane compactness passage. The positive weights on every physical coordinate, infinite total observation mass, dyadic and depth-sum constants, and one-coupling discrepancy statement at every fixed finite depth are unchanged. The nonedge signed-covariance bound, finite-source local-stability passage, level-set split, and profile-uniform rate for \(0<\eta<p-1\) also correspond exactly. No physical observation is replaced by an allocation quotient or noise channel.

The actual Git diff of the earlier physical color-transport theorem contains exactly one added pointer paragraph. Removing that exact paragraph reproduces its previous tracked file byte for byte; all seventeen equation tags and the original proof and reviews are retained. The new pointer's link resolves to the submitted canonical weighted theorem.

The pointer correctly states that the new result gives a coupling of complete physical plane laws with finite cost for weights of infinite total mass, and a uniform logarithmic transport rate from finite unit-strength sources to the homogeneous endpoint. Equations (10), (16), and (24) support those claims, with the exponent and parameter restrictions specified in the linked theorem. The pointer does not claim an unweighted finite disagreement count, a rate uniform as depth grows, or an unweighted entropy consequence. Its express exclusion of absolute continuity and an unweighted plane entropy bound agrees with the proof's scope. No earlier entropy statement was enlarged by the pointer.

All four relative links in the source and all four in the canonical file resolve to the intended accepted theorem, signed energy input, actual source, or existing review. The source backlink and canonical source link are reciprocal. The provenance distinguishes the author's construction and research lead's author-side logarithmic-weight discussion from this fresh independent review. The report of one measurability scope correction, followed by a pass of all twenty-four equations and the complete corrected proof, matches the saved review. The pending correspondence wording is accurate for the submitted pre-addendum packet and makes no premature claim of a completed audit.

This correspondence audit leaves open precisely the original absolute-continuity, full-plane likelihood, unweighted relative-entropy, and susceptibility questions. It introduces no conditional infinite-color specification or estimate under pinned physical spins. No source, canonical proof, predecessor pointer, shared-navigation, peer, or other-unit file was edited by this reviewer. No commit, numerical scan, old proof execution, or verifier rerun was performed. The read-only hash, text, tag, link, and exact-diff checks establish correspondence for the three hashes above; later status edits require their own narrow check.

## Final status receipt

Receipt date: 2026-10-08. **Pass:** Lacia read the actual final provenance paragraph in both the source and canonical proof. Each changes only “Canonical correspondence review is pending.” to “Canonical correspondence and the scoped predecessor pointer also passed that independent review.” Reversing that single sentence reproduces the exact source and canonical hashes passed in the preceding addendum. The completed-review statement agrees with that addendum; all mathematical text, scope, links, and other provenance remain unchanged.

The final hashes are:

| File | SHA-256 |
| --- | --- |
| [Final source](weighted-whole-plane-transport.md) | 277ef07000fd6083b73f77eb4ccf280c33a32ffa8aac415b36e4ee71a8a0451e |
| [Final canonical proof](../work/weighted-whole-plane-transport.md) | b49b927e6fcba6e641ca49386cf1f4d336d06f3d09587063eaabe4176665e05e |
| [Unchanged predecessor](../work/homogeneous-physical-color-transport.md) | 43a4619359f24e70cf583b60ee948aa63d42359612a9b698b4f9fe8f44f41de7 |

Only this receipt was appended. The entire preceding review, SHA-256 c5dc4502f15de2e97520c95ba89dfd9606efcb5db737cb06db3285ee228f2d75, is preserved byte for byte. No source or other file was edited, and no old proof, verifier, or numerical check was rerun. This completes the narrow final-status correspondence check.
