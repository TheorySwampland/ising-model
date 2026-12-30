# Component contact — designated nonauthor review

Unit Ising 3.3.9, batch 14. Date: 2026-10-12 UTC. Reviewer: `root`; author: `component_contact`. Mathematical intake: `e7ac6a699f3cf6bf3d5c5ded392327cae8baad10`; published own baseline: `58345c9f1b9f4d0b1bf0fc713d33808713947726`.

**Disposition: PASS within the stated hypotheses and source scopes.** The exact odd-support and complete-support conditional laws, positive-even microscopic scale, source-aware conditional path estimate, separated odd-group attachment criterion, singleton-adjusted-source obstruction, and complete single-current finiteness are supported. No amendment to either frozen author object is required. No positive frequency for the required support geometry, original fourth-defect amplitude, or complete conformal-limit theorem is approved.

## 1. Exact reviewed objects and independence

| Completely read object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| Main proof | 36,005 / 489 | `fb3ab65f9f1097b81bcaa119c3855dd97d26b8256edffd2f1c1fe983e7fc2338` | `346c3ea2404ebf954a6e28aac260766700c41dd2` |
| [Author handoff](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/component-contact.md) | 19,490 / 192 | `a122d62e41ebf69e40bea461f1d1af43b2f1dd6cbcf685e2583d2cb01844519f` | `0cb63cb844ba6850ca7c1807616b45642ddeff2b` |

The reviewer read the complete main in nontruncated ranges LF1–245 and LF246–489, and subsequently reread its conditional laws and infinite-volume proof. The entire 192-LF handoff was read. A later combined output truncated part of the repeated main/source display; the affected main LF260–489 was separately recovered, and the relevant old-source ranges were read separately. That truncated display is not being counted as a complete extra reading.

The reviewer coordinated the batch and discussed the research direction, finite-source route and source requirements with the author. This is consequently not a blind review. The reviewer did not write or edit the author objects; the proof checks below were independently reconstructed from the frozen text, factorial weights and indicated primary sources. Common classical inputs and coordinator discussion do not count as independent physical evidence for a positive amplitude. The reviewer is the author of the separate thermal-endpoint branch and the separate OIA adoption record; neither is silently treated as an independently reviewed premise of CC1–CC39.

The current remote AGENTS, ENTRY, input/problem and input/README were completely read at batch intake. AGENTS2 was not read. The complete original target and the actual infinite zero-field critical free state govern this review.

## 2. Two different conditionings and their exact source factors

For a finite physical graph, summing ghost counts with prescribed parity produces
\[
 \mathbb R_b^B(n)\propto w_J(n)u^{\partial n\triangle B},\qquad u_z=\tanh b_z.
\]
There is one ghost edge per physical vertex, and the augmented source contains the ghost exactly when the physical set \(B\) is odd. Every formula is used only at a positive normalizer. Zero physical couplings and zero magnetic coefficients are handled by omitting impossible counts; the even source factor in CC6 is allowed to vanish.

At fixed \(O=\{n\text{ odd}\}\), the magnetic factor depends only on \(O\). The remaining sums factor independently, with edge weights \(\sinh J\) for odd counts and \(\cosh J\) for even counts including zero. Therefore an edge outside \(O\) is positive-even with probability \((\cosh J-1)/\cosh J\), and an edge in \(O\) is never positive-even. Sampling independent \(\xi\) first and taking \(E_{\rm ev}=\xi\setminus O\) gives precisely CC4–CC5. Biasing by any function of \(O\) and the actual root preserves that conditional representation. The response mixture is a mixture of genuine \(B=\{x\}\) laws with a prior constant in the physical current, whereas the odd-incidence law has a parity-measurable density. Both uses are legitimate; the roots have not been interchanged.

At fixed **complete** positive support \(F\), the odd and strictly positive-even weights are instead \(\sinh J\) and \(\cosh J-1\). Their ratio is \(\tanh(J/2)\), so writing \(\delta=E_{\rm ev}\) gives exactly
\[
 \prod_{e\in\delta}\tanh(J_e/2)\,
 u^{D(F)\triangle B\triangle\partial\delta}.
\]
Expanding the ordinary spin model on \(F\) with couplings \(J_e/2\) and field \(b\) gives CC8. The source \(\Theta=D(F)\triangle B\) and the positive denominator \(W_\Theta\) must remain. This parity law is not an assertion that the auxiliary full current support equals \(F\); it describes the odd parities of that auxiliary current, which coincide with the original positive-even set. The original component continues to use every edge in \(F\).

On a finite component, the partition polynomial factors. Under the one-source law its source is \((D(F)\cap C_x)\triangle\{x\}\), which is odd by degree summation. It may contain arbitrarily many sites. CC18's one-edge calculation is exact and refutes a source-free conditional domination: given an open edge at vanishing field, its original count can be even with probability tending to one. This does not contradict the different conditioning in CC4.

## 3. Paid microscopic scale and the conditional path budget

Only the already reviewed strict bound \(\beta_c<51/200\) is used from MP. The derivative inequality
\((1-\operatorname{sech}s)'=\operatorname{sech}s\tanh s\le s\)
implies \(p_e\le J_e^2/2<2601/80000<1/30\). With at most \(6\cdot5^{r-1}\) simple length-\(r\) paths, independent domination gives
\[
 \mathbb P(\text{an even length-}r\text{ path from }z)
 \le \frac65\,6^{-r}.
\]
Summing the path bounds for expected reachable vertices gives
\(1+(6/30)/(1-5/30)=31/25\). Counting multiple paths to one vertex is an upper bound, so it causes no missing disjointness requirement. A union bound over deterministic \(W_N\) of order \(N^3\), with \(r_N=\lceil5\log N/\log6\rceil\), gives order \(N^{-2}\). This is uniform in the source and magnetic denominators, including the permitted parity-root biases. It controls positive-even components, not the complete component diameter.

For a fixed simple path \(\gamma:z\to y\), removing its edges from \(\delta\supset\gamma\) changes the auxiliary source by \(\{z,y\}\). This bijection proves CC15. Adding the removed edges back to the numerator polynomial can only increase it because all coefficients are nonnegative. In the half-coupling model, GKS applied to the two monomials indexed by \(\Theta\triangle\{z,y\}\) and \(\{z,y\}\) gives
\[
 \langle\sigma_\Theta\rangle
 \ge\langle\sigma_{\Theta\triangle\{z,y\}}\rangle
      \langle\sigma_z\sigma_y\rangle
 \ge u_zu_y\langle\sigma_{\Theta\triangle\{z,y\}}\rangle.
\]
Symmetric difference treats all overlaps of the source with the endpoints. Positivity of the indicated endpoint fields pays the division. The path count then yields \((6/5)u_*^{-2}(51/80)^r\): here the factor five multiplies \(51/400\), with the prefactor six divided by five. No denominator is replaced by the vacuum value.

The requirement that the entire radius-\(r\) ball lie in the positive region ensures both endpoints of every counted path have the required field lower bound. At the original variance scale, \(V_N\le C_fN^5\) and \(t\ge N^{-\alpha}\) give \(u_\min\ge c_fN^{-5/2-\alpha}\) on the enlarged positive patch. Thus the conditional union bound has prefactor at most \(C_fN^{8+2\alpha}\); the exponent \(10+2\alpha\) in CC26 leaves \(C_fN^{-2}\). Increasing \(t\) improves this lower bound, so no upper endpoint in \(t\) is needed. Arbitrarily smaller fields retain the unconditional additive bound, not this polynomial-denominator version.

## 4. Separated odd groups and the actual singleton obstruction

The identity \(A_B=\Theta\triangle\partial E_{\rm ev}\) implies the parity equality on every finite complete even component. On the good path event, the union of the even components intersecting one seed group \(T_i\) stays within distance less than \(r\) of that group. The separation condition excludes all other points of \(\Theta\cap C_x\) from this union and keeps the unions for different groups disjoint. Their total \(\Theta\) parity is odd; each therefore contains an actual ghost-odd site. Every such site remains connected to the root in the original support. This proves CC22 by subtracting the bad path event, without any independence between that event and the support geometry.

The same deterministic implication holds after conditioning on \((F,x)\), where the actual response-root prior is constant, and CC17 pays CC23. An additional odd-incidence conditioning would change the fixed-support parity weights; the author properly withholds that conditional claim. Its unconditional CC22 version is still valid because the other conditioning, fixed \(O\), survives the incidence bias.

When \(\Theta_{C_x}=\{z\}\), the half-coupling graph has path row sum at most
\[
 1+\frac{6(51/400)}{1-5(51/400)}=\frac{451}{145}<4.
\]
The high-temperature path deletion proof applies at zero field on every realized finite graph. The symmetric positive path kernel bounds the quadratic form by \(4\sum_Cb_y^2\). GHS along the nonnegative ray then gives both \(L_C(b)\le e^{2\sum_Cb_y^2}\) and \(m_z(b)\le\sum_yb_yG_{C/2,0}(z,y)\).

The exactly-one-ghost-occurrence sector of the auxiliary current has **unnormalized** weight \(\sum_yb_yG_{C/2,0}(z,y)\), including \(y=z\); its complete normalizer is \(L_C(b)m_z(b)>0\). Consequently its probability is at least \(L_C(b)^{-1}\). The total ghost count is odd in this one-source model, and at least three distinct odd sites require at least three occurrences. This proves CC32, then CC33 after averaging. It does not assume that ghost occurrences at different sites are independent.

The original variance \(V_N\) is retained on every finite subgraph. The estimate uses only \(\sum b^2\le C_ft^2/\chi_{\lceil N\rceil}\), so it needs neither a retained variance fraction nor an intact critical core. The vanishing contribution holds over the whole interval \(0<t\le T_N\) with \(T_N^2=o(\chi_{\lceil N\rceil})\). Long paths, Eulerian components and loop-decorated two-odd-degree components with the root at one odd vertex really are examples. No frequency statement for those examples, or for their complement, follows.

## 5. The complete single-current finiteness proof

### 5.1 Vacuum and the classical finite coupling

The finite spin-average expansion in CC34 was checked directly. On an edge retained in the union, adding independent Bernoulli parameter \(1-e^{-J}\) changes the current generating factor into
\[
 e^{J\sigma_u\sigma_v}-e^{-J}
 =e^{-J}(e^{2J}-1)1_{\{\sigma_u=\sigma_v\}}.
\]
Edges outside the union have zero current and contribute \(e^{-J}\). The parity projection has its factor \(2^{-|V|}\), common to all union supports. Summing the consistent spin colorings gives \(2^{k(\omega)}\), and hence exactly free FK with \(q=2\), \(p=1-e^{-2J}\). All positive even current edges remain in the union. The coupling is classical and is correctly credited to Lupu–Werner.

The inherited ADCS input is only \(m^+(\beta_c)=0\). For any fixed vertex, the infinite free FK probability of reaching out of a box is bounded by its wired-box counterpart: the domain Markov boundary wiring is dominated by the fully wired boundary. Finite Edwards–Sokal coloring identifies that latter probability with plus-box magnetization. Increasing the box makes this bound vanish. Countability covers all vertices. This argument does not require a rate or a claim about finite susceptibility at criticality.

The zero-field physical current has the OSR finite-edge generating-function limit. Independent Bernoulli factors pass jointly with it on finite edge sets, and the union of their supports has the free FK limit just identified. Therefore the complete vacuum current support has no infinite component.

### 5.2 Finite sources and the unbounded density

For each finite even source \(S\), a finite edge set \(P\) with \(\partial P=S\) exists by pairing source vertices with lattice paths and taking their symmetric difference. The involution \(2k\leftrightarrow2k+1\) on \(P\) changes the source exactly by \(S\). Its factorial weight ratio is \(J/(n+1)\) at even counts and \(n/J\) at odd counts, so CC36 has the stated density and denominator.

Iterated GKS applied to \(\sigma_S=\prod_{e\in P}\sigma_{e_-}\sigma_{e_+}\) yields the volume-uniform positive denominator
\[
 G_{H,0}(S)\ge\prod_{e\in P}G_{H,0}(e_-,e_+)
 \ge\prod_{e\in P}\tanh J_e>0.
\]
Overlaps cancel in the spin product and do not invalidate GKS. For the empty source take \(P\) empty.

The finite-coordinate exponential moment in CC37 follows by replacing \(J_e\) by \(e^\lambda J_e\) and bounding the resulting spin exponential pointwise. It bounds every polynomial moment of the finitely many affected counts. The density is polynomially bounded, and therefore uniformly integrable. Passing it against bounded cylinder functions is justified; weak convergence alone would not suffice. The same generating-function construction with \(\sigma_S\) inserted identifies the finite-source limiting law. Thus the full limiting probability measure is a positive reweighting of the vacuum law followed by a finite edge change. A finite change can only join finitely many previously finite components, so all components remain finite. No bounded-density assumption or coupling with a positive-probability prescribed path event is hidden here.

### 5.3 Every ghost record and the actual localized infinite law

For each fixed \(b\in\ell^1_+\), all finite-total-count records form a countable set. The expansion of \(E_{\mu_c}[\sigma_Be^{\sum b\sigma}]\) has the nonnegative terms shown in CC38, with total absolute weight bounded by \(e^{\|b\|_1}\). Odd \(A(k)\triangle B\) contributes zero by spin flip. Every positive term selects a finite even physical source, to which the preceding proof applies.

The stated remote-ghost tail follows from
\(1-e^{-\sum_{z\notin L}b_z}\le\sum_{z\notin L}b_z\); the total-count tail is that of the exponential series. At fixed field and source the positive denominator has a fixed lower bound in sufficiently large boxes. These two tails permit termwise passage from the exact finite expansion. Joint physical/ghost finite-coordinate generating functions then identify the mixture with the actual OSR law. This is stronger than merely assigning an alternative infinite current distribution with the same ghost parity set.

Every mixture member has only finite complete physical components; countability gives CC39. Actual response-root mixtures and defined odd-incidence densities preserve this probability-one event. Under \(B=\{x\}\), finite component degree summation now gives an odd positive number of actual ghost-odd sites in \(C_x\), so thresholds two and three agree. This upgrade is newly justified here; it is not read back into the old OSR proof.

### 5.4 Conditional laws after the infinite limit

Finite-coordinate tightness and generating functions give convergence of the integer count vectors, including their parity and positivity events. For any finite set of even-count coordinates, their parity-conditioned product kernel can be tested against cylinders in the entire odd edge record; passage to the limit and a monotone class argument retain the exact conditional representation CC4–CC5.

For fixed finite \(C\), specified connected internal positive support and zero cut counts, the internal and external factorial weights factor. This identity may be tested against arbitrary bounded exterior cylinders before passing to the limit. It then extends to the complete exterior support by a monotone class argument. The conditional internal parity law is exactly CC7 on \(C\). Countably many such finite components cover the actual root component by CC39. The uniform path estimates can therefore be used conditionally and averaged. A full-edge total-variation limit is unnecessary.

Every infinite construction is completed at fixed \(N,t\) first. The resulting pointwise inequalities already have the stated common constants, which permits the all-real-scale and field-window conclusions. Finiteness at each fixed source gives no uniform component diameter bound and is compatible with growing-scale escape. Neither the argument nor its conclusion applies to a union of two currents or to a nonzero constant field on the whole infinite lattice.

## 6. Direct sources and actual reading boundary

The reviewer actually read the following primary material for this review:

- Lupu–Werner, [arXiv:1511.05524v1](https://arxiv.org/pdf/1511.05524v1), 17 November 2015: local extracted LF1–230, containing all of §1 and its complete Current+Bernoulli=FK lemma/proof; actual rendered PDF pages 2–3 were viewed. Only §1 is adopted. The §2 material beginning in that reading is not an adopted loop-soup or GFF result. PDF: 113,174 bytes; SHA-256 `5b10f796e392b064f1c8b7a0559f89e9bcf02ca78355108e9d83f68910961eee`; cache `batch-14-component-contact-source/lupu-werner2015v1.pdf` under the scratch root.
- Ott, [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2), 26 June 2019: local extracted LF1–42 for title/model/version and LF1358–1400 for the complete Appendix A.1 statement and proof, followed only by the beginning of A.2. PDF: 726,094 bytes; SHA-256 `a8d7f97a3d798c34f57b75fa44bec6df431022bf31a9b6379c4559fb697e78aa`; cache `sfr-ott2019v2.pdf`. The author's rereading of images on pages 6 and 26 is not counted as a new reviewer image read. The reviewer derives the strictly positive-even weight directly; the old page-6 display issue is not used as a premise. No later positive-constant-field mixing theorem is adopted.

The primary reads, their local cache identities and the factorial reconstruction suffice to check the classical mechanisms used in CC. They are not a full-paper audit. The reviewer's source acquisition was already recorded in the batch; neither a disabled web endpoint nor an image placeholder was credited as successful reading.

The additional own-source reading used here is deliberately limited:

| Inherited object | Actual selected reading in this review | Adopted scope |
|---|---|---|
| OSR, blob `b50a61ea386a27f245d00e658379fbb78fa63423` | LF11–50, LF114–218, LF358–407 | Physical and ghost source, the two root laws, one-occurrence sector, original Schwartz variance and row bounds, actual fixed-source current limit and stopped parity claim |
| [OSR review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-response-review.md), blob `9952498776dbdaba751649c6b6fa073c82e86bf7` | LF299–337, complete §8 | Finite-edge count limit, positive source denominator, summable ghost tails, actual Palm densities and limit order |
| MP, blob `c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7` | LF1–157 | Original normalization and the already reviewed strict \(\beta_c<51/200\) contract |
| [MP review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-multi-port-budget.md), blob `8d016e955c0ca1390d00fb7e82546e573bc35e39` | LF1–155, with opening range recovered after combined-output truncation | Original FSS normalization, analytic Watson tail and prior independent rational certificate; no program rerun |
| source-audit, blob `a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3` | LF1–61 and LF197–225 | Previously adopted qualitative \(m^+(\beta_c)=0\), actual model scope and absence of a rate |
| [source-audit review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-source-audit.md), blob `b891b1216b887d351e84f043d8758138fa7c8d10` | LF1–125 | Older pressure/source proof and its stated historical scope; not a new proof of ADCS |

The complete branch handoff records author reading separately, including the author's complete OSR reads and its new ADCS abstract/version check. Those author reads are not attributed to the reviewer. ADCS is inherited through the established source-audit contract; the reviewer has not freshly audited its whole primary proof, and no magnetic decay exponent or full-susceptibility amplitude is inferred from it. Old integer certificate files were neither rerun nor presented as new physical evidence.

## 7. Subsequent use and final boundary

The separate [OIA adoption record](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/aggregation-adoption-14.md), authored by root, fixes the original **full positive Gaussian Schwartz source**, the actual response-root denominator and the convention \(D_N=3-EY_N^4\). The CC handoff correctly states a conditional use: CC39 turns OIA's threshold two into CC's threshold three, and CC22 transfers any independently proved positive frequency of \(\mathcal G_{3,r_N,W_N}\) to actual contact. The resulting lower bound
\[
 \liminf_ND_N\ge\frac3{u_0^2}\bigl(\sqrt{1+2q_0}-1\bigr)
\]
still requires that positive-frequency premise at fixed \(u_0>0\). This CC review checks the substitution and scope, not a new independent vote for the reviewer's own adoption record. The separate aggregation scope review handles that record. No claim here extends OIA's newly adopted range to arbitrary coefficients that can vanish.

The unpaid input is the frequency of three separated odd-cardinality support groups in the actual source-dependent complete-support law. A long component, its finite parity, or numerous nearby even-decoration defects do not provide that frequency. The positive-even locality estimate pays the cost of local parity transport; it does not prove branching or multi-source attachment by itself.

All checks were analytic reconstructions, actual source reading and file identity handling. **Zero mathematical programs** were run: no simulation, enumeration, symbolic checker, proof assistant or replay of an old certificate. Python use was through uv for source/text/identity handling only. Neither author object, old artifact nor other unit was edited by this reviewer.

The full fixed pure-power normalization, convergence through all real mesh sizes in the prescribed distribution space, every real-Schwartz mixed moment, a non-Gaussian witness, full OS including clustering, smooth separated kernels with the exact two-point normalization, and complete finite-image Möbius covariance remain **OPEN**.
