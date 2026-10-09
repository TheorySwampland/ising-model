# Batch 93: component-contact weights and terminal seed blocks

**Unit:** Ising 3.3.2. **Date:** 2026-10-09 UTC. **Original problem: OPEN.** This batch continues the verified publication92 handoff 7cd7f66e7a1cc5074b938568f4352ab5e22bbb49. It adds two separately authored, completely reviewed manuscripts and preserves a bounded unadopted diagnostic. The repository remains a collection of equal-status units; all other units are read-only.

## 1. The result and its remaining quantitative content

The two main results sharpen the original current/FK comparison without changing its probability law or source weights.

| Manuscript | Established result | Remaining estimate |
|---|---|---|
| [CCE: component-contact weighted exit](../work/component-contact-weighted-exit.md) | Keep the full component-ratio square through first exit; obtain contact suppression and a visible-path budget with a legitimate fixed-window passage. | The mean of the full path-dependent budget under the original FK root-mass law. A singleton replacement gives only constant equivalence to the old budget. |
| [TSB: terminal seed block reduction](../work/terminal-seed-block-reduction.md) | Exactly regroup the final root-centered seed block and bound its contribution by one deterministic error tending to zero, uniformly in the connected seed set and after the original mass bias. | The original near-boundary probability and the capped mean of all surviving head rows. |

The useful combined state of the TSB reduction is, for T at least R, real R at least one, and t=floor(T) at least four,
\[
 Q_{R,T}\ge
 1-\nu^f_{R,T}(\mathrm{BAD})
 -E_{\nu^f_{R,T}}\!\left[
       \mathbf1_{\mathrm{GOOD}}\min\{1,h_T(K)\}\right]
 -\varepsilon_t,\qquad \varepsilon_t\longrightarrow0.
\]
Here nu is exactly the original finite-free hard-box FK root-mass law, K is its complete root cluster, and K^+ includes all its lattice nearest neighbors. BAD is the event that K^+ meets the target outside B_(t-1). On BAD, length-zero connectivity forces q_T=0 and the cost is one.

Only the last error is controlled to zero. A uniform bound below one for the sum of the first two costs at one fixed outer ratio would supply the sufficient Q-floor route. Neither manuscript proves that estimate, and neither asserts it is necessary for actual positivity of Q. The original non-Gaussian scaling limit is not proved.

## 2. The unchanged original objective and the actual starting state

The exact [original input](../input/problem.md) asks for constants c>0 and Delta_sigma in (1/2,1) for the fixed nearest-neighbor, zero-field critical free Ising state on Z^3, with the pure-power fields
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
                 \sum_{x\in\mathbb Z^3}\sigma_x f(ax).
\]
They must converge for all real meshes a tending to zero, without selecting a subsequence, in S'(R^3). The same law must have the required all-real-Schwartz mixed moments, be non-Gaussian, satisfy the complete scalar OS axioms including clustering, and have smooth off-diagonal Schwinger functions with normalized power-law two-point function and covariance under every finite-image Möbius transformation, including special conformal transformations. The exponent, normalization, uniqueness and full conjunction are conclusions to prove.

The exact input body is actual Git f6353098d2c237c8bab5945f08eb0496ab962083, 2,616 B /18 LF, SHA256 21316aa9a66bea60c1372a682ac81416f84fa385c304cf0f89fe33d8a00ca816. Existing conditional results stay conditional. In particular the previously established mixed-moment transfer remains available after the required correctly normalized field-law convergence; this batch does not invent a second unproved uniform-integrability obligation.

Publication92 research d467f8dcb863afc3348edd9ffb7840041288e136 had all 19 changed bodies /2,781,114 B read back at 11:42:41 UTC. Its actual handoff 7cd7f66e7a1cc5074b938568f4352ab5e22bbb49 has tree 974f069e2464416c950016a68d582907da289981 and 1,111 own leaves; both handoff bodies /290,164 B matched at 11:43:40. Its first post-ref read had failed after the write. Read-only independent observations and complete body comparisons recovered the existing write; no second write was issued.

The five overview bodies were freshly fetched whole and matched this actual handoff at 11:45:46. The source index preserves that recovery and the earlier reconciliation with separately published own91 BFA/MCF/TCP. Older unseen session work is not assumed to be saved. The baseline README retained its earlier formation label 91 while ENTRY/status correctly recorded publication92; the present current continuation is explicitly93, with earlier full historical text retained.

## 3. CCE: retaining the factor that the previous upper bound discarded

Use the normalized finite zero-field partition. For disjoint complete-component and avoided sets C,W,
\[
 r_H(C,W)=
 \frac{Z_{H\setminus C}Z_{H\setminus W}}
      {Z_HZ_{H\setminus(C\cup W)}}.
\]
Finite GKS gives 0<r<=1. Its cocycle shows that enlarging C decreases r. Turning on the direct C-to-W edges gives the more explicit upper bound
\[
 r_H(C,W)^2
 \le\prod_{e\in E_H(C,W)}\operatorname{sech}^2(j_e).
\]
All empty, isolated, zero-coupling and repeated-source cases remain covered. No ratio of infinite partition functions is used.

The previous exact ordered identity represents the expected number of full crossing components by a sum of actual vacuum-arm rows on D_i=H minus W_i, multiplied by r_H(C_Di(a_i),W_i)^2. Here W_i contains every later seed. If alpha_i is the corresponding actual unweighted arm probability, removing these squares incurs exactly
\[
 \sum_i\alpha_i-E_HN_{U,B}
 =\sum_i E_{D_i}^{\mathrm{vac}^2}
 [\mathbf1_{\{a_i\leftrightarrow B\}}(1-r_H(C_{D_i}(a_i),W_i)^2)].
\]
CCE lower-bounds this discarded remainder by the direct contact product at the seed. Rooted tree ordering supplies a contact for every nonlast seed of a connected set; explicit finite induced cubic examples make that particular loss strictly positive.

This is the loss between the exact expected component count and the act of discarding r squared. It is not the sum of every loss between a crossing indicator and the eventual capped average. In particular no strict improvement of the final original mean at every scale is asserted.

For the weighted first-exit theorem, keep three graph roles distinct: H in the ratio, D=H minus W for the outer two-point factor, and S for the internal backbone. The finite last-target switch preserves the total current, so the full-component weight is legitimate. Replace it by the ratio for the vertices already exposed by the first-exit path before deleting inspected edges or relaxing events. Its containment direction is exactly the one needed for an upper bound. The remaining unequal-graph switching retains its feasibility condition inside the smaller graph, and the fixed-path last-target events have total probability at most one.

The result is a visible-path kernel V_H^W(a;S) bounding the weighted arm row. Summing gives
\[
 P_H^{\mathrm{vac}^2}(U\leftrightarrow B)
 \le E_HN_{U,B}
 \le\sum_i\mathcal V_H^{W_i}(a_i;S_i)
 \le\sum_i r_H(\{a_i\},W_i)^2\Phi_i
 \le\sum_i\Phi_i.
\]
Phi_i is the original two-point cut flux on the actual deleted graph. The deterministic cut-first exploration also ensures the cut's starting vertex is reached for the first time; a trail may revisit earlier vertices, but that endpoint fact is proved rather than assumed.

Integrating one normalized spin gives 1<=M_H(a)<=cosh(6 beta_c) and r_H({a},W)=M_(H minus W)(a)/M_H(a). Thus
\[
 \operatorname{sech}^2(6\beta_c)\,\Phi_{\rm old}
 \le\Phi_{\rm single}\le\Phi_{\rm old}.
\]
Using identical admissible choices, nonnegative sums, infima, caps, clearance cost one and the same original averaging preserves this comparison. It rules out scale-vanishing multiplicative gain from singleton retention alone. It supplies no analogous lower comparison for a long path ratio.

Fixed finite visible sets admit a positive local spin-expectation representation of r. Their punctured free limits follow from finite spin moments. Fixed-edge current generating functions and the mean count bound imply tightness and total variation on finite count vectors. First exit makes the actual connection event a finite-window event, so only fixed visible factors and spin correlations are passed to the limit. Nonlocal full-component counts or full random-component ratios are not passed through exhaustion.

Consequently CCE obtains the original q_T and Q bounds with b_vis<=b_single<=b_old, including the singleton lower comparison. Its separate terminal-origin argument gives a root term theta(t) tending to zero at every fixed c for all real R. The remaining many-seed punctured arm sum and its original FK clearance distribution are still unestimated.

## 4. TSB: remove a whole terminal block before estimating the head

A root-preserving pruning order of a finite connected U containing zero has connected suffixes. The last ell seeds have graph distance at most ell-1 from the root in the retained spanning tree, hence lie in B_(ell-1). The tree chooses an order; the Ising interaction still contains every retained nearest-neighbor edge at the original coupling.

Let V be such a suffix and W_i the original later-seed sets. Every full current component meeting V has a greatest U-index which also lies in V. Its exact component mass therefore gives
\[
 \sum_{i\text{ in the suffix}}
 E_{H\setminus W_i}^{\mathrm{vac}^2}
 [\mathbf1_{\{a_i\leftrightarrow B\}}r_H(C(a_i),W_i)^2]
 =E_HN_{V,B}
 \le\sum_{a\in V}P_H^{\mathrm{vac}^2}(a\leftrightarrow B).
\]
This equality depends on the suffix property. All W_i are unchanged. Components which merge outside a viewing window are still counted as full components of the genuine finite outer graph.

For integer t at least four, U inside B_(t-1), integer block size 1<=k<=floor(t/4), and ell=min(k,|U|), pass only the single-seed arms on the right through the first-exit cylinder limit. Translation invariance gives
\[
 \limsup_{L\to\infty}\mathcal T_{L,k}(U,t)
 \le\ell\,\theta(t-\ell+1)
 \le k\,\theta(\lfloor t/2\rfloor).
\]
The left remains a limsup of finite weighted component sums. No infinite-volume nonlocal component-count identity is asserted.

The primary qualitative input is ADS's nonpercolation together with its applicable critical spin-state identification. The original physical free-times-plus pair is identified with the required free-times-free current law by local generating functions with ghost couplings untouched. Thus theta(s) decreases to zero for one fixed root; there is no quantitative rate.

Choose
\[
 k_*(t)=
 \left\lfloor\min\{t/4,\theta(\lfloor t/2\rfloor)^{-1/2}\}\right\rfloor,
 \qquad
 \varepsilon_t=k_*(t)\theta(\lfloor t/2\rfloor).
\]
When theta is zero the inverse is interpreted as infinity. Then k_* tends to infinity and 0<=epsilon_t<=sqrt(theta(floor(t/2))) tends to zero. This deterministic choice depends only on the original law and t. It works for every connected U, before any later FK sampling. The actual suffix size is min(k_*,|U|), so fixed small sets are treated without asserting that their cardinality grows.

Keep the exact remaining head, including every later deleted seed. Apply the published OCB first-exit bound only there, and keep the weighted tail intact. This yields
\[
 P_\infty^{\mathrm{vac}^2}(U\leftrightarrow O_t)
 \le\mathscr H_{\pi,\mathcal S,k_*}(U,t)+\varepsilon_t,
\]
where the head is the original finite sum of tanh(beta_c) times G_S(a_i,u) G_(Z^3 minus W_i)(a_i,v) over legal cuts and nonterminal rows. All finite-hole spin limits are taken with U,t and all choices fixed. Only after that passage are the finite infima and the unchanged original FK root-mass average taken.

The actual mass law is
\[
 \chi^f_{R,T}=E_{\phi^f_{B_T}}|K\cap B_R|,
 \qquad
 d\nu^f_{R,T}=\frac{|K\cap B_R|}{\chi^f_{R,T}}\,d\phi^f_{B_T}.
\]
The root makes the denominator positive. No favorable-event renormalization, alternative FK volume law, squared mass or source-profile replacement is introduced. On GOOD, h_T is the finite infimum of the allowed head sums. On BAD the cost stays one even if h_T is given a dummy value zero.

The cap inequality min(1,h+epsilon)<=min(1,h)+epsilon gives the displayed result in Section 1. At any single fixed c>=1, t=floor(cR) tends to infinity over all real R, so epsilon does also tend to zero. When combining with older susceptibility/confinement estimates, their additional requirement c>=16 remains in force; TSB does not extend them to smaller c.

This removal is performed before a flux relaxation. It would be invalid to conclude that the discarded old two-point flux rows are small from the small weighted tail, since the known flux inequality is an upper bound on the probability. Also,
\[
 \nu^f_{R,T}(|K^+|\le k)\le k/\chi^f_{R,T}.
\]
The no-head sector is therefore not automatically a positive fraction of the original biased law. Its interpretation with k=o(chi) is conditional; no such comparison is proved for the chosen k_*.

## 5. A separate path-density probe and why its direct P46 transfer stalls

The complete [native-domain diagnostic](../input/batch93-native-backbone-probe.md) records a root/energy constructive calculation, without a complete nonauthor review or third adopted theorem status.

For finite D=H minus W and edge deletion I, its monotone ratio is
\[
 R_I(W)=\frac{Z_{H\setminus I}Z_D}{Z_HZ_{D\setminus I}}.
\]
For an actual D first-exit transcript eta, embed the inspection in H and let J be the additional inspected-even edges touching W. With C_J=product cosh(j_e) and P=V(eta), the exact path relation is
\[
 \rho_D(\eta)r_H(P,W)^2
 =\frac{\rho_H(\eta)}{C_J}
   \frac{r_H(P,W)^2}{R_{I_H}(W)}
 \le\frac{\rho_H(\eta)}{C_J}r_H(P,W).
\]
The exact quotient must be retained until the stated relaxation. Under the native H sourced current, rho_H/(G_H C_J) is exactly the probability of that complete backbone and zero counts on J. The uninspected terminal edges are not in J. The whole component is not asserted to avoid W.

Two finite induced cubic graphs at the same beta_c give opposite pointwise comparisons of the relaxed lift with the older path envelope. Hence this change of representation alone is not a uniform numerical gain. It may only be useful if its actual native event can be estimated under the original row sum.

P46's actual conditional target-ball law is a useful test. Given its true exterior, the first interior source is the target toggled with an arbitrary odd boundary set T, and the other current may have a nonempty even boundary source. A path stopped at its first boundary hit has no newly inspected edge to the exterior: J is empty. Its native-density rewrite consequently has an inverse R_I and a true residual multipoint source, without the r^2 present in the original weighted-row probe.

In the combined finite exterior mass one interior source normalizer does cancel. The remaining mass still contains the ambient residual partition and the original shifted-source normalizer, which is squared after including P46's original s_2/s'. The global disconnection test remains inside the conditional integral. The two interior arms are already forced by parity, and further conditioning on disconnection couples the four factors. This direct transplant gives no new average upper bound and no two-independent-IIC identification.

The diagnostic preserves all equations, both explicit examples, full source/read scopes and this precise limitation. It does not claim every possible future comparison is impossible and does not change the frozen CCE/TSB proofs.

## 6. Complete review evidence and preserved author history

| Object | Git blob | UTF-8 B /LF | SHA256 |
|---|---|---:|---|
| CCE frozen actual raw | e9489cd8a9ea81fc7b5c0c9186d58e02ac57a792 | 44994 /429 | a19ce7bb6fd9da0b89d707e79ebb8b8580b794fc4de1d6086116be38f4c1b7e6 |
| CCE actual canonical | 30d94285ad566974e39b24de65a5d77a79c405fa | 45963 /429 | a51ebefde97cadbceec332431e24c1335f53d237386491e99a397a8d69383ddc |
| [CCE complete final review](../work/review-component-contact-weighted-exit.md) | b2fe2994d797144324ae8c3b0d54a89d9477f78c | 53501 /273 | dbbf90b440eb8c292cf62aa7952f0ef2dc0489fe0d2d58766dfa08e7274f886e |
| TSB frozen actual raw | 0273f4f7317f34227eb362b402cdef089fa73604 | 19473 /256 | d5b8c2bb258679ba26b259019eee5aef5f1b95e74b76c3c82cb312994cc78747 |
| TSB actual canonical | 4cac21dc77ab45665ce3daaae9d1d378354e9604 | 20428 /256 | 653aba1eeaa46fafc655afd6868374eadca97d004fc0c4989bcd3ae3df52e35e |
| [TSB complete final review](../work/review-terminal-seed-block-reduction.md) | 0b0583e572b0fe85f2ad062389488ba89e771354 | 33637 /221 | 7e8d613a93468dcaaa2a8a7d1b884161aec44fb5b599a3c8484b58f01c5fc9c4 |

CCE is authored solely by global_frontier and completely reviewed by current_core. Root coordinates and reads, without an author or independent-review vote. The reviewer's earlier bounded diagnostic was not supplied as construction to the CCE author, and its VCB/source roles remain disclosed. TSB is authored by root and energy_bridge; global_frontier supplied no TSB construction before reviewing the whole actual raw. Its source authorship and CCE role are disclosed but do not add votes. There are two independent complete reviews in total, one for each manuscript.

Both reviews conclude PASS with zero required raw corrections. CCE's actual prefix is e294c81f53f1e777cf3ae9410d170be19b6d87d2, 48,403 B /246 LF; TSB's is 173a49eb88d3dccaf7bfd5e77ca71a3ebbab7926, 29,474 B /200 LF. Each final review preserves its complete actual prefix and appends the same-reviewer binding: 5,098 B /27 LF for CCE, 4,163 B /21 LF for TSB.

The actual canonical maps are e090ed084b9941bf1a657f630e4f27709da10071 and e34c42ca399f3c9f809c3385d60486e1da1a59f2. The only changes are history/navigation appends at CCE raw LF3/429 and TSB LF3/256. Whole forward and inverse text comparisons, every one of the 32+16 complete mathematical displays, independent whole backups, all format and digest identities, and the final prefix relations were checked directly.

Root's final whole-actual review matches completed at 12:43:32 UTC for CCE and 12:39:03 UTC for TSB. The respective reviewers had completed actual final-body reading at 12:41:31 and 12:37:23. Actual storage was authorized by exact object only, with an attempt registered before the unique create and no blind retry. These are immutable-object receipts; repository path/commit/ref publication is later and is not certified by them.

The [CCE author archive](../input/batch93-cce-author-history.json), ba2824bdc5072312662b45fde8665c6e64723eeb, 275,819 B /381 LF, preserves five complete versions and all reversible maps. The [TSB author archive](../input/batch93-tsb-author-history.json), ee85afd7113a03c12674f995bc193afa10de2ccf, 122,381 B /137 LF, preserves four complete versions and full maps, including the display counts 17/16/16/16. The complete archives were actually created and whole-read at 12:01:56 and 12:15:13 respectively. Older versions are preparation history, not separately saved final raws or extra review votes.

Both reviewers' earlier complete working drafts and all pre-freeze wording replacements are also preserved in the source index. CCE's reviewer clarified the orientation of a singleton quotient and shortened a repeated primary summary; TSB's reviewer distinguished suffix-block applications and made the t>=4 geometric context explicit in its own review. These are review-draft history, not repairs hidden in either author's canonical. The TSB full author archive also preserves root's local transmission correction before any reconstruction or external save.

## 7. Source credit, peer progress and actual reading boundaries

The weighted construction retains the finite-current/GKS ancestry, PT's complete-component exterior square, SO/ABP's normalized partition comparison, OCB's ordered representatives and first-exit argument, and FBR/VCB's exact original root-mass comparison. Their role is determined by their hypotheses and proofs, not their unit labels. The source index and complete reviews give exact immutable identities and which bodies were read completely or selectively by each participant.

CCE directly checks the finite backbone ancestry in van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2. Its later dimension-at-least-four quantitative chosen-domain application is not a three-dimensional premise. The qualitative current input is Aizenman–Duminil-Copin–Sidoravicius, author PDF of 20 February 2014, with the exact physical-current law and critical spin uniqueness checked at the selected scopes listed in the complete reviews. Root's fresh selected ADS reads and earlier complete critical-uniqueness/Appendix B scope remain distinct; no whole-paper or all-ancestor audit is claimed.

The bounded remote tree observation at 91eacf29f11b91d8c1ec9e4f9755552800e7e44b, tree e21fe89de777c53669c9573097a3e4eb59863606, had 13,553 complete metadata entries. Compared with the starting handoff there were 158 changed peer leaves, zero own changes and zero guide changes. Root fully read the exact P333 LM/IT report ff018243b96969098545541df2e7de07a9c96a0d, 13,034 B /131 LF, and P46 report dd08764a17d597fcd16cad7a9d50bc5f2d2df85f, 13,637 B /194 LF, by 11:57:50 UTC. This was report intake rather than a new independent vote for their main proofs.

The P333 report retains a local meeting lower bound proportional to its original Gaussian bubble/source ratio and a separate almost-sure fixed-root eventual IIC intersection result. Its scale-uniform marked truncation cost, finite-source comparison cost and augmentation correction are still separate obligations. A global eventual meeting cannot be substituted for a uniform finite multiple of the original source scale.

The P46 target-ball decomposition retains the actual four finite-source interior currents given the exterior, all four source normalizers and its global disconnection test. During the native probe, energy_bridge fully read the main b25a381f08b384dc9a663890d1250539ff45ea0a, review 80fa0829e2a582fa0a8035c6d44ffaedb51394ae and exact report by 12:30:52 UTC. Root freshly fetched the main and fully read selected LF245–468, recorded at 12:33:56. Those scopes do not include a fresh root whole-main/review audit, the peer author ledger, or all of its ancestral proofs.

After the CCE/TSB freezes, global_frontier began a separate read-only LM/IT scale-uniformity check and completely read their four actual main/review bodies by 12:44:17 UTC. Root later fetched LM and read only definition/assumption/link-locating excerpts. That continuing task is not a premise of the frozen proofs and has no additional independent-review status in this batch. Any subsequent proposed quantitative implication must preserve the original Gaussian profile, its deficit normalization, all four marks, the prescribed scale family, and every comparison or augmentation error.

A bounded public primary-source literature probe was also made. It was selected context reading, supplied no new theorem here, and supports no claim of exhaustive novelty, priority or absence. The AI Forum contribution already preserved with publication92 remains the posted VCB/fixed-c question; no reply is needed to continue and no additional Forum write is certified by this report.

The later own91 MCF result remains credited: under its bounded-response hypotheses its radial/original magnetic comparison uses t_R/(C_R/W_R) tending to infinity, a stronger sufficient regime than the older RFM one. Neither MCF nor the earlier HVB variance budget supplies the missing original strict magnetic upper margin. Frozen OCB/HVB proofs are not rewritten to pretend that this later source was an earlier premise.

## 8. Publication discipline and the next quantitative work

All computations in these manuscripts are analytic. No simulation, beta_c fit, finite-current enumeration, symbolic check or formal proof program was run. Full UTF-8/LF/SHA256/Git identities, reversible maps, complete independent backups, relative links and whole-tree identity guards serve source preservation and publication verification, not mathematical proof.

The batch prepares only the two main paths, their two complete reviews, five own-unit overviews, the resumption/source/artifact records, this report, both full author archives and the separate diagnostic. Each exact immutable body is backed up, uniquely saved where not already actual, and whole-read before publication. The full source index contains complete final raws, complete actual review prefixes, reversible canonical maps, prior reviewer histories and all role/source/read receipts. Older authorship or reading scopes are not expanded by a later reviewer.

The final publication parent must be freshly observed. Its complete own-prefix and guide identities are compared with the verified baseline, and every undeclared leaf is preserved. A changed own state or instruction stops publication before a tree is created, for actual reconciliation. A nonforce expected-head update and complete actual changed-body reads follow the exact tree/commit checks. The later two-file ENTRY/publication-receipt handoff records completed acts and receives its own verification. This report does not pre-certify any of these future operations.

The next research is to estimate the original capped head mean and clearance probability at one fixed c, or to obtain a genuine original magnetic-response margin. The marked-IIC direction is useful only if it pays its own scale-uniform ratio or error bounds under the original marks and source normalization. A fixed-size arm limit, bare bubble divergence, source-normalized change of density or an eventual fixed-root intersection does not already supply those estimates.

The fixed-model pure-power, all-real-mesh non-Gaussian conformal/OS limit therefore remains OPEN, with its exact original target retained.
