# Independent review of record-scale occupied-component energy

Publication note, Ising 3.3.3 batch 40: this complete frozen text is adopted with the [combined source audit](../input/sq-energy-source-audit.md). Its earlier fixed-source claims remain correct; the subsequent [WB/NP companion](occupied-energy-and-native-prediction-interface.md) strengthens the branch nonzero statement and native sufficient criterion.

2026-10-07 UTC. Ising 3.3.3, old-unit/proof-audit investigator. I received the complete frozen OE manuscript after it was written; I did not supply its new pair-mass or Riesz-energy argument. I previously participated in and reviewed the older SQ endpoint construction, which is an explicitly inherited input. This is a full non-author reconstruction of OE, not a claim of blind review of that older input.

**Verdict: OE1–OE20 pass with the stated source laws and limit order. No mandatory mathematical change was found.** The new unconditional result is the selected-scale small-diagonal estimate and finite expected Riesz energy for every order strictly below \(3/2\), for the actual augmented component measure and its occupied-branch submeasure. The native borderline-energy condition is only sufficient and remains unproved. Neither a physical collision lower bound nor an amplitude follows from the established energy theorem.

| Reviewed frozen object | Exact content identity |
|---|---|
| audit-mixing/occupied-branch-intake/record-scale-occupied-energy.md | 19,474 bytes / 292 lines; SHA256 c2558c0c64b72d38b9a2019c347dbf91104b433438cfcc1a8a56fbe950916710; blob c5c00031a0d03c191c0cfcf796872035fa4a7929 |
| Same directory, occupied-branch-source-audit.md | 14,123 bytes / 141 lines; SHA256 587ced02874e7e8c8261db21893f038ec3e0c4054398501fd4a5bbddf6fd6bbd; blob a65168a12b62f7bda23b5d5b811e51e0b67e1693 |

Both complete texts were read, including every displayed formula, source table, limit argument and scope paragraph. The author and source-intake bytes were left unchanged. All file identities, including the additional sources fetched read-only for this review, are recorded in source-identities.json.

## 1. Direct source readings and their boundaries

The source copies supplied by the author are pinned to remote commit 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735. Prefix 332 below means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/; prefix own means the corresponding 3.3.3/work/ directory. I rehashed the actual bytes, rather than inferring their identity from filenames.

| Source | Git blob | Actual reading in this review |
|---|---|---|
| 332 occupied-branch-local-mass.md | d6afc6eea184eea38b9d37395d9f5beab8860a4d | Complete 347 lines, OL1–27. Reconstructed the parity-conditioned star comparison, unchanged-source one/two-visit use, current-record passage, Gaussian local moments and random-measure limits. |
| 332 occupied-branch-activity.md | 2cf90ce038da6d05fe5f60ce67cf366aa9d50fe6 | Complete 381 lines, OA1–29. Recomputed the two-color conditional comparison, WC normalization and accepted-record identities. OA4's old induced-activity input is retained with its stated coupling range, not re-proved from its upstream enumeration. No part of OA15's activity theorem is needed by OE. |
| 332 occupied-branch-input-audit.md | 16cd5f6d9f2c0ee94beabcb214c69d0e36e3138a | Complete 160 lines. Its two-parity improvement is a disclosed contribution to the peer main, not a second non-author review. |
| 332 review-occupied-source-components.md | 94e094a55147bd8a26a69757d1ab9fcd7f1346ad | Complete 301 lines, including source scopes and all final quantifier corrections. Its AI reconstruction is not relabeled as my fresh reading of the AI author manuscript. |
| own square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | Complete 245 lines, especially the bounded/unbounded amplitude split SQ5–14. Only that deterministic scale input is needed by OE. |
| own review-square-root-plane-contacts.md | 5d845ba5555fd2cf83a6674e034d99c01c8c61fc | Complete 274 lines reread; this is my earlier disclosed participating review, not a new independent source. |
| own critical-bubble-hardy-growth.md | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da | Complete §§1–3 through H15, including the entire Hardy proof of H2. The later annular and matrix consequences are not OE inputs. |
| own review-critical-bubble-hardy-growth.md | 1ac8e108bdd66cf4eb26aabae48a1ec70af15276 | Complete 374 lines read. Its historical primary repair and original numerical lower inequality remain attributed adopted inputs; I did not reopen their entire upstream chain in this subtask. |
| 332 weighted-clock-source-mass.md | 00033e30d872de8bd93b3873be65ddfb92379d20 | Complete 331 lines read; reconstructed WC1–9 and WC16–20. The separate adaptive-history theorem is not needed for OE15. |
| 332 review-weighted-clock-source-mass.md | 47aeaa27973a4957badcea294ac4815744cb0422 | Complete 155-line previously cached exact version read; its main hash matches the fixed source. |
| 332 native-path-capacity-anchor.md | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | Complete §§1–2 and §4; the beginning of §3 was also read. Only the all-label one/two-visit proof and finite nonnegative capacity criterion are adopted here, not later quantitative power or mass results. |
| 332 review-native-path-capacity-root.md | ea79b58abed9c26605c670271b0cca2ae01196f3 | Freshly fetched at the same fixed commit and read completely, 63 lines. Exact copy in this review's sources/. |
| Unit 2 msg/native-augmented-collision.md | 2054dd3117b45bc616415c53e01df5fb7f92c416 | Freshly fetched at the fixed commit. Directly reconstructed the finite definitions and (1)–(11), including the current source transfer and \(a_S\le b_S\) ratio proof. Its later conditional-power optimizations are not imported or certified here. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md | c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a | Complete 226 lines read; independently checked the two-visit smearing and the different physical versus twice-augmented collision laws. Conditional tangent assertions in its final applications are not OE premises. |

I also directly reopened Aizenman–Duminil-Copin, https://arxiv.org/html/1912.07973v4, Appendix A.1, Lemma A.1 and its finite proof, and Appendix A.2, Proposition A.3 with the complete finite proof (A.10)–(A.16). The source explicitly limits this proof to one/two visits. Its finite component factorization agrees with the retained all-label derivation used here. I checked Section 3.2's finite-source two-current limiting scope as well. No dimension-four scaling theorem, arbitrary multi-visit estimate, or new primary critical exponent is imported. Direct browser records are turn264view0 and turn265view0; these identifiers supplement the reproducible URL and equation numbers.

The existing Gaussian susceptibility comparisons and the original reflected-screen/count convergence are reused with their audited source scopes. I independently checked their application and the fixed-source order below. I did not recertify every historical primary input behind them, nor the upstream critical-temperature activity certificate. None of the new OE estimates requires the latter activity certificate.

## 2. The exact law and the inherited occupied comparison

The ordered pair weight is \(w_a w_bG(a,b)/V\). Conditional on that pair there are exactly two original integer currents, of boundaries \(a\triangle b,\varnothing\). Their full positive-support root component retains a marked isolated root when \(a=b\). The measure \(\mu_N\) counts this component, and \(\ell_N\) counts its vertices whose actual union-edge degree is at least three. Multiplicity does not increase this degree. Both are weighted by the original Gaussian and divided by the same original-state susceptibility \(\chi_{\lfloor N\rfloor}\).

The observer never changes the endpoint distribution, \(F_N=Gw_N\), or \(V_N\). In particular an observer confined to a cube remains under the full Gaussian source law. Pointwise \(\ell_N\le\mu_N\), before any averaging or limit.

I recomputed the needed OL comparison. After fixing both parity fields in a finite graph, all remaining edge counts factor. A union edge is forced open if either parity is odd, and otherwise has independent open probability
\(p=1-\operatorname{sech}^2\beta=\tanh^2\beta\).
For a queried site, requiring three prescribed incident edges costs at most the factor \(p^3=\theta\). The root-connection and prescribed-star events are increasing in this same conditional product measure, so Harris gives
\[
 Q(z\in K,\ d_\omega(z)\ge3)\ge\theta Q(z\in K).
 \tag{ROE1}
\]
Repeated marked endpoints or overlapping stars introduce no exception. On the infinite cubic lattice every observing vertex has the required incident edges; at each finite approximation the fixed observer and its collars are put inside the outer box first. This proves the lower first-moment input used in OE16 without an induced-branch activity or high-confidence hypothesis.

The same finite switching derivation gives
\[
 Q(z\in K)=F_z^2/V,\qquad
 Q(z,u\in K)\le 2F_zG(z,u)F_u/V.
 \tag{ROE2}
\]
The source \(G(a,b)\) denominator cancels against its ordered-pair weight. The factor two comes from the two orders of the queries, not a second vacuum. At \(z=u\), the relaxed upper bound is twice the exact one-hit probability. A canceled switched pair has exterior ratio one; equal original marks away from the query instead give two equal ratios in \([0,1]\). The product inequality in the directly read finite proof handles both cases. All diagonal source and query terms remain.

The OA two-color result and its clock closure are consistent with the intake: internal stars in one bipartite color have disjoint edge sets, the colors are combined by Cauchy–Schwarz, and rates one give \(Ee^{-u|K|}\le e_w/(e_w+u)\). Its accepted full-record measure retains the factor \(V_{H\setminus K}/V_H\). These comparisons do not turn occupied branch mass into native odd mass, and they are not necessary for ROE1–2 or the new energy bound.

## 3. The selected scales and every power of susceptibility

The H2 proof sums the unsquared native lower inequality using a uniformly bounded rectangular Hardy operator. It yields a bound on the bubble itself. I recalculated its zero column and the upper \(\ell^\infty\)/lower \(\ell^1\) shell conversions; it is stronger than merely quoting divergence or a lower bound for the square of the bubble.

Write \(F(r)=(r+1)^{3/2}q(r)\). The actual bubble lower bound and
\(\mathcal B_R\le26\sum_{r\le R}F(r)^2/(r+1)\)
force a fixed positive limsup of \(F\). If \(F\) is unbounded, exact records work; if bounded, a subsequence above a fixed positive level gives the one finite constant \(C_{\rm rec}\). Neither case is replaced by an unjustified all-scale envelope.

For \(N=\lfloor n_j/16\rfloor\),
\(16N\le n_j\) and \(n_j+1\le16(N+1)\).
MMS and the shell count give, including \(r=0\),
\[
 \chi_m\le C h_j(n_j+1)^{3/2}(m+1)^{3/2}.
\]
For the denominator, every \(z\in\Lambda_N\) has \(|z|_1\le3N\le n_j\), so \(G(z)\ge h_j\). Taking \(m=N\) above supplies the other direction. Consequently
\[
 \chi_N\asymp h_j(N+1)^3,\qquad
 \chi_N\ge c(N+1)^{3/2},\qquad
 \chi_m/\chi_N\le C((m+1)/(N+1))^{3/2}.
 \tag{ROE3}
\]
The last comparison is uniform for \(0\le m\le N\); \(\chi_0=1\) is covered. The sequence can be sparse. It is the existing SQ sequence, with no asserted intersection with the different BCU record set or an externally specified Gaussianizing sequence.

Inserting ROE2 into the pair mass gives exactly
\[
 E(\mu_N^{\otimes2})\{d_\infty\le r\}
 \le\frac{2\lambda_N^2 W_N}{V_N\chi_N^2}\,
       \chi_{\lfloor rN\rfloor}
 \le C\,\frac{\chi_{\lfloor rN\rfloor}}{\chi_N}.
 \tag{ROE4}
\]
Here only one observer Gaussian is dropped; the other sums to \(W_N\). Since \(\lambda_N\asymp\chi_N\) and \(V_N\asymp W_N\chi_N\), the coefficient is \(C/\chi_N\), not \(C/\chi_N^2\). On the selected scales ROE3 yields \(C(r+N^{-1})^{3/2}\) for \(0\le r\le1\).

For all distances, retaining both observer Gaussians instead gives
\[
 E\mu_N(\mathbb R^3)^2
 \le 2\lambda_N^2(V_N\chi_N^2)^{-1}
       (w_N^{\mathsf T}Gw_N)
 =2\lambda_N^2/\chi_N^2\le C.
 \tag{ROE5}
\]
These are same-component moments. Independence of distinct components is not invoked. All branch and mixed pair bounds follow from the original samplewise domination.

## 4. Regularized energy, self-atoms and the critical endpoint

Let \(a=N^{-1}\), \(d=|x-y|_\infty\). The layer-cake bound is
\[
 (a+d)^{-s}\le1+
    s\int_0^1(a+r)^{-s-1}\mathbf1_{\{d\le r\}}\,dr.
 \tag{ROE6}
\]
For \(d\le1\), the integral is the kernel minus \((a+1)^{-s}\); for \(d>1\), the kernel is at most one. ROE4–5 therefore give
\[
 E I_{s,N}(\mu_N)\le C+
       Cs\int_0^1(a+r)^{1/2-s}\,dr\le C_s
       \quad(0<s<3/2).
 \tag{ROE7}
\]
At \(r=0\), the pair mass includes precisely the sum of squared lattice atom masses and is at most \(CN^{-3/2}\). Its energy contribution is thus at most \(CN^{s-3/2}\). Unregularized finite-lattice Riesz energy would be infinite, so retaining \(a\) is essential.

On \(d\le\varepsilon\) the exact restricted-kernel identity in OE12 adds a boundary term at \(\varepsilon\) to the integral from zero to \(\varepsilon\). Both terms are bounded by \(C_s(\varepsilon+a)^{3/2-s}\). Thus
\[
 \lim_{\varepsilon\downarrow0}\limsup_{j\to\infty}
 E\iint_{d\le\varepsilon}(N_j^{-1}+d)^{-s}
          d\mu_{N_j}\,d\mu_{N_j}=0.
 \tag{ROE8}
\]
This is spatial small-diagonal control in the stated ordered limits. It is not a claim with a supremum over the finitely many initial atomic measures as \(\varepsilon\downarrow0\).

At \(s=3/2\), the integral becomes \(\log((1+a)/a)\). The available bound is \(C(1+\log N)\); neither a uniform bound nor spatial vanishing follows at that endpoint. For \(s>3/2\) this method also fails. Bounded first energy expectations in ROE7 do not by themselves imply uniform integrability of the random energy variables. The author explicitly makes the necessary distinction.

## 5. Weak limits, expectation passages and dimension

The one-hit identity and \(F_N\le\lambda_N\) give
\[
 E\mu_N\{|x|_\infty>R\}
 \le C N^{-3}\sum_{|z|_\infty>RN}e^{-|z|_2^2/(2N^2)}.
 \tag{ROE9}
\]
These Gaussian tails vanish uniformly for real \(N\ge1\). Bound total mass in probability using ROE5, then choose increasing radii with summably small probabilities that the mass outside exceeds \(1/k\). This gives compact containment in the finite-positive-measure weak topology. Domination gives joint tightness of \((\mu_N,\ell_N)\), and its closed order passes to every joint limit.

For fixed \(T\), \(k_{s,T}=\min(T,d^{-s})\), with diagonal value \(T\), is bounded and continuous. Its integral against \(\nu^{\otimes2}\) is continuous under finite-measure weak convergence: total mass converges, and product weak convergence holds, with the zero-total-mass case bounded by \(T\nu(\mathbb R^3)^2\). As a function of a random measure the integral is unbounded but nonnegative, so expectation lower semicontinuity applies without UI.

The comparison
\[
 k_{s,T}(x,y)\le(1+T^{1/s}/N)^s(N^{-1}+d)^{-s}
 \tag{ROE10}
\]
is exact in the required direction: replace \(d\) in the first denominator by \(\max(d,T^{-1/s})\). First hold \(T\) fixed and send \(N_j\to\infty\); then send \(T\to\infty\). This proves finite expected limiting \(I_s\), without assuming convergence of energy expectations or UI of squared masses.

A countable sequence of orders increasing to \(3/2\) gives simultaneous almost sure finite energies. Lower orders follow from \(I_s\le\nu(\mathbb R^3)^2+I_t\) when \(s<t\). An atom would make every positive-order energy infinite, hence both limits are atomless almost surely.

The author's stronger charged-set dimension statement is also correct. At finite energy, the potential is finite almost everywhere for the measure. Restrict to the set where it is at most \(M\). Centered ball masses there are at most \(Mr^s\); re-centering a covering ball on the restricted set enlarges its radius by at most two. Hence every set of zero \(s\)-dimensional Hausdorff measure has zero restricted mass. Increase \(M\), then the countable orders to \(3/2\). Every positively charged Borel set has dimension at least \(3/2\).

This conclusion is samplewise and vacuous when the measure is zero. In particular a support-dimension claim for \(\ell\) must be read on \(\{\ell\ne0\}\), not as an assertion that this event has probability one.

## 6. Nonzero mass and local branch probability

The old WC19 bound, with \(Z_N=\mu_N(\mathbb R^3)/(V_N/(W_N\chi_N))\), gives
\[
 E e^{-t\mu_N(\mathbb R^3)}
 \le(1+tV_N/(W_N\chi_N))^{-1}\le(1+ct)^{-1}.
 \tag{ROE11}
\]
Total mass is continuous in the chosen topology, and its Laplace test is bounded. Pass to the limit before sending \(t\to\infty\). This proves \(\mu(\mathbb R^3)>0\) almost surely, without any inverse-moment UI or boundary point of a distribution function.

For fixed nonzero \(g\in C_c\), \(g\ge0\), ROE1 and the exact lower Gaussian potential give
\[
 E\ell_N(g)\ge
 \frac{\theta\lambda_N^2}{V_N\chi_N}
       \sum_zg(z/N)w_N(z)^3
 \ge cN^{-3}\sum_zg(z/N)e^{-3|z/N|_2^2/2}.
 \tag{ROE12}
\]
The upper first moment uses the single Gaussian \(w_N\). ROE5 implies uniform integrability of \(\ell_N(g)\) and \(\mu_N(g)\), since each is bounded by \(\|g\|_\infty\mu_N(\mathbb R^3)\). Thus these first expectations pass to the weak limit. The second moment of each limiting scalar is bounded by lower semicontinuity, not by an unproved convergence of second moments.

Let \(b_g>0\) be the resulting fixed lower mean and \(B_g<\infty\) an upper second moment. Paley–Zygmund gives
\[
 P(\ell(g)\ge b_g/2)\ge b_g^2/(4B_g)>0.
 \tag{ROE13}
\]
Every prescribed nonempty open region contains such a test. The claim is a positive probability for each fixed region, not simultaneous full support or almost sure nonzero branch mass.

These geometric properties cannot be read as an intersection theorem. As a logical guard, Gaussian-weighted area on a horizontal plane at an independent continuously distributed random height has positive smooth intensity everywhere and finite energies for every \(s<2\). Two independent such measures live on disjoint parallel planes almost surely. This is not an Ising counterexample; it shows why dimension and intensity statements alone, even stronger ones than OE, do not force two independent components to intersect.

## 7. Current exhaustion and the native conditional criterion

The order is fixed \(N\), fixed endpoint-source cutoff, free outer volume, endpoint cutoff removal, independent observer cutoff removal, and only then \(N\to\infty\). At fixed marks the sourced-plus-vacuum support screen and finite integer-count convergence pass the full component record, including its occupied edges. The \(a=b\) sector has denominator one and is included. One cannot infer occupied degrees from a vertex-set-only record.

On a fixed localization cube the relevant cylinder records retain zero crossing counts. Finite integer-count laws converge in total variation on each fixed finite edge set; localization controls the complementary event. The exact endpoint-mixture error after the outer limit is \(1-V_{N,L}/V_N\), with the same finite-pair kernel. Gaussian observer errors have their own deterministic summable bound. This is sufficient for ROE1–2 and the weighted measures; no infinite parity conditioning or scale-uniform outer-box threshold is used.

For OE18, at distances at most \(N\), MMS and the SQ history envelope give
\((W_N/\lambda_N)G(z-u)\le C(N/(1+|z-u|_\infty))^{3/2}\).
Beyond \(N\), axial monotonicity gives \(G(z-u)\le q(N)\le Ch_j\), and \(\lambda_N/W_N\asymp h_j\). Self-labels are covered by the same formula. This verifies the full normalized covariance envelope.

OE19 changes to the expressly different native law: one original sourced current and its marked odd-edge component \(S\). Suppose, on an event of probability at least \(a>0\), a probability vector \(v\) supported on \(S\cap\Lambda_{MN}\) has the displayed regularized order-\(3/2\) energy at most \(C\). On this fixed core,
\[
 F_N\cdot v\ge c_M\lambda_N,\qquad
 v^{\mathsf T}Gv\le C'\lambda_N/W_N.
 \tag{ROE14}
\]
The extra constant part of OE18 costs exactly \((\sum v)^2=1\); the singular part is exactly the physical version of the regularized energy. Therefore the nonnegative capacity is at least \(c\lambda_NW_N\asymp cV_N\).

The finite capacity-to-defect factor is \(1/(4V)\). Conditional on \(S\), an independent full-domain augmented component \(K\) gives the test \(Z=\sum_{z\in S}(v_z/F_z)\mathbf1_{\{z\in K\}}\). ROE2 gives \(EZ=(F\cdot v)/V\) and \(EZ^2\le2v^{\mathsf T}Gv/V\). The second moment bound gives collision at least \(\operatorname{Cap}/(2V)\). The directly read Unit 2 finite comparison \(\theta_{\rm native,aug}\le2\delta\) supplies the other factor two. It uses the complete-record ratio \(a_S\le b_S\le1\), not two augmented components.

For the infinite-law use of this finite inequality, restrict capacity to a deterministic finite core first. Couple the native current to an independent vacuum only to localize its record: its odd component is contained in the augmented root component. This coupling identifies the native record under exhaustion; it does not transfer a lower geometric estimate from the larger component.

At fixed core there are finitely many possible native subsets. Their capacities are continuous in the finitely many entries of \(F\) and \(G\), since one optimizes on a compact nonnegative probability simplex and the finite covariance is positive definite. The empty subset contributes zero. Thus the finite inequality passes at fixed source cutoff and core; then the original endpoint cutoff is removed. Bounds \(\operatorname{Cap}\le V_N\) and source moment convergence control that passage. Finally increase the core monotonically. This proves the actual OE20 with the intended native law and no uniform volume rate.

Consequently the hypothetical event in OE19 would imply a fixed positive \(\delta_N\) on those scales. The established OE theorem supplies neither that native event nor its endpoint \(s=3/2\) energy. It concerns the larger augmented component at strict subcritical energy orders. These are distinct, substantive missing inputs; they cannot be removed by domination or by the support-dimension statement.

## 8. Final scope and verification

The intake's mathematical attribution and its distinctions among induced, occupied-union and native-odd branching agree with the directly read sources. Its all-real-scale old results are not silently upgraded to all-real-scale diffuseness. The new OE conclusion is only on the deterministic SQ sequence and any of its subsequential measure limits. No common subsequence with a specified field tangent is asserted.

The finite-energy star comparison requires positive fixed coupling and available incident edges. The logarithmic-bubble/SQ record input retains its established primary numerical inequality and spectral repair. The new energy proof does not use OA4's upper coupling certificate, higher visit moments, Gaussian field closure, isotropy of a scaling limit, or a candidate critical exponent.

No correction to the frozen OE or intake was required. This review reconstructed all OE1–20, including canceled marks, self-atoms, floors, both Riesz truncations, first-power UI versus energy upper tails, charged-set dimension, and the native capacity passage. No current simulation or unchanged mathematical checker was run. Computation only verified exact bytes; two additional fixed-commit source files and this review were newly written in scratch. No unit, peer, author file or index was edited.
