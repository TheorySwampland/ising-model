# Complete independent review: finite rung compensation, FRC035

Unit **Ising 3.3.7**, batch **035**. Reviewer **`/root/audit033`**. Mathematical contributors to the reviewed object: **`/root` and `/root/peer032`**. Date **2026-10-12 UTC**.

## 1. Decision, complete object, and independence

**PASS for the complete frozen author v1: all nine sections, FRC1–FRC35, every unnumbered proof and qualification, and the entire pre-review handoff. No mathematical correction or revision is required.** This is one new complete nonblind noncontributor review. My earlier CWC/GR/FCS preparation concerned already existing sources; I did not read an unfrozen FRC candidate, form or edit its argument, or supply a candidate proof. Root and peer032 are contributors and supply no independent vote. The earlier SPI034 and LES033 reviews have different objects and add no FRC vote.

| Frozen object | Bytes / LF / CR / final LF | Git blob | SHA256 |
|---|---|---|---|
| `work/finite-rung-compensation.md` | 32,707 / 396 / 0 / yes | `70c63617a5fac6b1a2dfa1668bb048a7a940129c` | `7940e493e17215b7c05cbd0cf272adc0ab91c96ccf4e60b2a409e3de733468c7` |
| `msg/finite-rung-compensation.md`, complete pre-review object | 18,692 / 154 / 0 / yes | `2a4d6a77442d70fc9211ddc23758a33aa9979ba6` | `c2f84d619e662473b37351ff97f233c397257e2b9c8b0669ac8b8c3621b2ff95` |

After the actual freeze notification, I read the whole main in **1–198 / 199–396** and the whole pre-handoff in **1–80 / 81–154**. The displayed bodies were complete, not clipped. Their byte identities were checked; the independent post-read clock was **23:26:41 UTC**. The main/pre identities were checked again after the additional source work and remained unchanged. The source work was completed before the separate clock **23:29:32 UTC**. The review path was observed absent before this new review was written.

Root `AGENTS.md`, own `ENTRY.md`, and the original `input/problem.md` had already been actually read in this continuing reviewer session. `AGENTS2.md` was not read. Only this new review is written. All mathematics below was checked by hand. Python was used only through `uv run` for text and byte/line/hash metadata; no mathematical program, numerical calculation, enumeration, CAS, simulation, or old mathematical test was run. Source-reading depth is attributed to this reviewer explicitly in Section 9.

## 2. Physical law, marks, coefficients and event probability: FRC1–FRC7

The manuscript preserves the original single physical Ising configuration and its actual reflection. In the finite fold, the raw partition identity is \(Z_\Lambda=\sum_D Z_q(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda)\). Upper q edges and upper/upper-to-plane t edges have doubled exponent coefficients, while each plane edge is counted once. This identity and its later original-state kernel identification were actually checked in CC/FSC, not replaced by an independent-replica construction.

For nonnegative summable sources the displayed random sums are bounded. The nonnegative q correlation kernel and strictly positive finite-energy q activity give \(z_w>0\); the plane diagonal gives \(z_\ell\ge\sum_i\ell_i^2>0\). Ordered marks, including repeated marks, give the conditional second moment \(\sum_C W_C^2\). FSC's complete finite q components and the actual fair-color construction therefore make the FRC3 component masses sum to one. An absent repeated q mark is not declared active, and the geometry after q signs have been integrated out is distinguished from the full \(Q_w^2\)-tilted spin law. Neither the global denominator \(z_w\) nor the component-selection weight is changed.

For a fixed complete component, the physical exterior graph has coefficient **\(\beta_c\)** on its retained nearest-neighbor edges. The actual added edge at \((y,\theta y)\) has coefficient **\(h_y=\beta_c\#\{x\in C:x\sim y\}\)**. These are the FCS reflection edges, possibly long, rather than a homogeneous critical model at \(2\beta_c\). They omit zero coefficients and introduce no plane edge or plane field. All plane vertices remain in one deterministic component even if other retained vertices lie in finite cavities.

I reconstructed FCS's crossing factors and the finite normalizer. Equal-sign q neighbors contribute \(e^{2\beta_c}e^{-4\beta_c}=e^{-2\beta_c}\), opposite-sign q neighbors contribute the same factor, and agreement neighbors contribute 1. Their product is \(e^{-\sum_yh_y}e^{\sum_yh_y\sigma_y\sigma_{\theta y}}\). The reflected edges to a plane neighbor cancel. Internal connected edge sets, their closures and both common signs are included in \(a_C\). Thus

\[
\mathbb B_\Lambda(E_C)=\frac{a_Ce^{-\sum_yh_y}Z_{\Lambda_C}^{0}
       (\prod_e\cosh h_e)\mathcal Z_{\Lambda,C}^{\rm r}}{Z_\Lambda}
\]

has precisely the required factors. The spin insertion denominator is \((\prod_e\cosh h_e)\mathcal Z\), not \(\mathcal Z\) alone; the finite event probability still has the original physical \(Z_\Lambda\), and the marked law separately has \(z_w\). No cancellation between these distinct denominators is asserted. **PASS.**

## 3. Edge-specific insertion and saturation: FRC8–FRC15

The finite Edwards–Sokal derivation correctly keeps each \(t_e=\tanh h_e\) and each baseline \(J_e\). Expanding the new spin interaction, then averaging fair baseline cluster colors, gives \(\mathcal D_K=\sum_{B\subseteq K}t_B I_{\partial B}\). Appending the correct new-edge coins identifies its normalized tilt as the actual baseline-edge marginal of the full FK law. This identification supplies full-FK association; an arbitrary increasing density tilt would not supply it. Parallel edge labels and repeated spin labels are handled by the same boundary parity expansion.

The feasible labels are exactly those whose boundary is even in each **deterministic baseline component**. The handshaking necessity and finite-path symmetric-difference sufficiency are complete. Infeasible indicators vanish for every configuration. Since all included coefficients are positive, the event that the density reaches \(d_K^\star\) is exactly the intersection of the parity events for every feasible label. It is not merely an intersection of individually feasible singleton-rung events.

There are finitely many labels. Selecting one finite repair for each feasible label and taking their union proves a common finite all-open event with positive probability. The lower single-edge probability is \(\tanh J_e\), so sequential conditioning proves the product bound without edge independence. Empty repairs, empty added-edge lists, and zero-probability infeasible labels cause no division issue. Finite cavities do not invalidate the event: they are precisely why feasibility must be decided component by component. Requiring every rung endpoint to lie in one open cluster would be a different, possibly impossible condition.

Every all-even event is increasing and has finite pairing-path witnesses; the finite feasible-label intersection is therefore increasing and measurable. On it the actual marginal density is the constant \(d_K^\star/\mathcal Z_K\). Both the conditional-law equality and the full-law event probability in FRC15 follow with positive denominators. This is a fixed finite-list assertion; no bound on repair length, radius or event probability uniform in \(C\) has been claimed. **PASS.**

## 4. Full connection preservation and compensation: FRC16–FRC19

The same-component connection lemma is correct. For a full open path \(\Gamma\) between two vertices in one deterministic baseline component, choose a deterministic baseline path \(F_0\) between them. The new-edge label \(B=\Gamma\cap K\) is feasible because \((\Gamma\cap E_0)\triangle F_0\) repairs its boundary. Saturation makes \(\partial B\) even in each baseline open cluster. The boundary of the already open baseline part of \(\Gamma\) is also even in each such cluster. Their symmetric difference is the endpoint pair, forcing the two endpoints into the same baseline open cluster. This uses finite paths and applies even if an ambient component or open cluster is infinite.

For nonnegative source weights in one deterministic component, the connection square is increasing and bounded, and it agrees on saturation with its full-graph version. Applying association to the **full** FK law before hiding the inserted edges proves

\[
0\le\nu_h(T_a^2)-\nu_0(T_a^2)
\le\phi_0(S_0\mid\mathsf J_K)-\phi_0S_0\le\|a\|_1^2.
\]

This controls the complete spin-square increment, including connections using added edges, rather than just the baseline marginal's increment. The sign follows from positive-edge GKS or FK monotonicity. The two-isolated-vertices calibration correctly shows why a source charging different deterministic components is outside this theorem: its saturation event is the whole space while its full increment can be positive. The intact connected physical plane meets the actual application condition. Conditioning on a common-repair all-open event would also work, but event inclusion alone orders neither conditional expectation. **PASS.**

## 5. Fixed-component infinite passage and plane-source tails: FRC20–FRC23

For fixed finite \(C\) and its finite rung list, the chosen global repairs lie in all sufficiently large free boxes. Therefore the global and box-feasible label sets, and hence \(d_K^\star\), stabilize. The baseline free FK exhaustion can be coupled increasingly after closed exterior padding. Each parity event converges to its actual infinite event because each successful pairing has finitely many finite path witnesses; there are only finitely many required labels. The positive common-repair event supplies a fixed positive lower bound for the conditional denominators in this exhaustion.

The bounded density and bounded cylinder observables then pass the actual marginal identity. Full free FK cylinder limits are likewise the canonical ones. The spin insertion is a bounded finite cylinder, so its exact expectation passes with its \(\prod\cosh h_e\) factor. Original critical spin uniqueness, together with the reversible finite density map \(\lambda\mapsto e^F\lambda/\lambda(e^F)\), identifies both physical modified limits. Removing the incident bonds and integrating their now isolated spins is legitimate; adding the finitely many rungs is another bounded local change. The proof does not identify these physical states with hidden doubled-coupling sector kernels.

Increasing finite-path approximants pass full-FK association and connection identities to the needed nonlocal events. No finiteness assumption on these auxiliary FK clusters is used. For nonnegative summable plane weights, the deterministic bound \(0\le S(\ell)-S(\ell^A)\le L^2-L_A^2\) holds in every configuration, including under the saturation-conditioned law. The absolute spin-square difference obeys the same bound. This proves every fixed summable-source extension, without a tail denominator or an exchange with a physical mesh limit. The final \(\mathcal U_C\le L^2\) is independent of the conditioning probability, even though that probability need not have a positive lower bound as \(C\) varies. **PASS.**

## 6. Actual geometric deletion certificate: FRC24–FRC30

The deletion graph is correctly kept as a spanning graph with every removed vertex isolated. Those spins are independent fair signs and carry zero plane-source weight, so the source square agrees with that on the vertex-deleted physical graph. Their parity constraints nevertheless remain in \(I_{\partial B}\); dropping the isolated vertices from the label calculation would change the vacuum weights.

FRC25 uses the original full nearest-neighbor vacuum restriction law with coefficients \(t^{|B|}\phi_C^{\rm d}I_{\partial B}/\mathcal Z_C^{\rm d}\). Its finite high-temperature verification includes the exact source/zero-source partition ratio. The fixed-cut free limit is justified by finite witnesses. This vacuum label law is distinct from the outer FCS component law \(\pi_w\), and the later FK draw is genuinely a fresh independent deleted-graph draw at fixed \(C\).

The geometric cost is a countable measurable infimum over finite retained-edge repairs, bounded by \(L^2\). The zero assignment for infeasible labels affects only labels of zero actual weight; for the empty label, the empty repair gives zero. A nonempty feasible label can also have zero cost, for example when a repair is already open. In an ordered pair whose upper configuration has even source parity, finitely many upper open paths supply a repair inside that upper configuration. This proves the pointwise lower bound on the source-square increment, and the converse proves its stated infimum over admissible upper configurations. No infinite minimizer or conditioned-FK distribution for a selected repair is asserted.

The finite weighted Hall argument correctly gives an ordered coupling of the exact free and parity-conditioned laws from their stochastic order. For the infinite graph, the two marginals converge on cylinders using parity witnesses and a positive conditioning denominator. Compactness preserves each closed coordinate-order condition. The upper marginal is **identified** as the actual parity-conditioned law, which then gives its parity event probability one; this does not incorrectly pass that non-cylinder event through weak convergence. Applying the pointwise cost bound in this actual limiting coupling proves FRC28 directly and avoids passing finite-box repair infima.

Summing with the full positive coefficients and their true normalizer gives the outside-response lower bound, and restoring the original bonds bounds that response by the full deletion loss. Hence \(0\le\mathcal P_C^{\rm del}\le d_{T_\ell^2}(C)\le z_\ell\). The cases where the parity probability is 0 or 1 are explicitly paid. These are the GR42 method and proof at their actual scope, fully reproduced for the source under discussion. **PASS.**

## 7. Signed component averaging and source truncation: FRC31–FRC35

The original infinite-plane conditional product, actually checked through IF in my preceding review, gives \(E(Q_w^2\mid\mathcal B_P)=v_w/2\). The complete FCS law therefore has the response factor **\(2z_w\)** and the same original \(z_\ell\). CC's averaged sign for nonnegative plane pair coefficients was checked from its finite physical fold, domain partition/FKG argument, and fixed-source free-volume passage. Repeated plane labels are constants with zero covariance. Bounded source tails extend this sign and identity to the stated summable sources.

At each fixed \(C\), the two separately established inequalities imply \(d-c\ge\mathcal P_C^{\rm del}-\mathcal U_C\). Countably many finite \(C\), a true probability law \(\pi_w\), and deterministic bounds by \(L^2\) make the signed average well defined, irrespective of small saturation probabilities. The old averaged sign can then be combined with that inequality to place a maximum with zero **after** the whole expectation. There is no pointwise \(d(C)\ge c(C)\) conclusion and no permission to take positive parts inside the expectation, discard adverse components or replace \(\pi_w\) by a geometric conditional prior.

The upper-source truncation is exactly conditioning the ordered-mark law on both marks lying in the finite source set, so its total-variation distance is \(1-z_{w^A}/z_w\) in the supremum-over-events convention. A nonzero finite truncation secures a positive denominator; nonnegative q correlations give the stated source-square tail. Projection to the component cannot increase this distance. For finite sources, each fixed complete-component atom is a cylinder event and converges from free boxes; the actual limiting atom masses sum to one, which pays the countable total-variation passage. These facts justify the specified fixed-source, free-volume, whole-component and fixed-scale summable-source order without a cluster-diameter rate.

FRC33 is consequently valid as written. FRC35 remains a signed, unproved cost on a scale family. Neither positivity at one scale nor a uniform positive normalized limit is established, and the upper budget \(L^2/z_\ell\) may be large. No Gaussian premise, H2 or critical rate was used to obtain this fixed-source interface. **PASS.**

## 8. Attribution, scope and original unresolved goal

The manuscript accurately attributes maximum-density conditioning and same-component preservation to CWC37, and the geometric lower certificate to GR42. Its checked increment is the individually weighted finite-rung extension and its signed application to the **original physical FCS law**, with the exact event, source and insertion normalizers retained. It does not claim a new general FK comparison method, a new geometric lower-bound mechanism, or a global priority result.

The CWC plaquette cardinality estimate for a full cubic ambient graph, its ordinary-interlacement law, cavity-frequency fee and growing-obstacle limit are not used here. The connected plane supplies the same-component hypothesis directly while leaving the cavity feasibility constraints intact. No upper replacement by homogeneous critical correlations is made for the exterior with its added reflection edges. The theorem concerns nonnegative plane-source squares; arbitrary bounded tests or signed plane-source weights are not silently included.

The original question remains **OPEN**. No fixed pure-power normalization, full all-real-mesh random-distribution limit, full Schwartz mixed-moment passage, non-Gaussianity, OS/clustering, separated-point regularity or full Möbius/SCT covariance is proved or refuted. A positive physical averaged response remains unpaid. This limitation is part of the accepted complete theorem, not a mathematical reservation against the bound that was actually proved.

## 9. Actual source ledger and final review record

The following are **my own** reads. Earlier authors' and reviewers' statements about what they read remain separately attributed. A read of a source's provenance table does not turn its entire ancestry into my reading.

| Direct source | My actual text scope and identity |
|---|---|
| [CWC37][cwc] | Complete **455 lines**, 1–155 / 156–310 / 311–455, before the candidate read. GitHub plugin pin `9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26`, all pieces returned blob `771c76d6a98d8cf99730c0db1e72f7b01924a608`. The full finite density, feasibility, conditioning and same-component proof was reconstructed. The peer's separate review/acceptance packets were not independently read by me. No raw-byte SHA256 of this remote file is claimed. |
| [GR42][gr] | Actual contiguous **1–364**, with 191–235 explicitly read in addition to the initially requested ranges; also **535–593** for source and limitation context. Plugin pin `9a6b5c08e6a90e8144c29bc3f806f0af009c55d1`, blob `594467da3c0b98bba33d73ddf1b7764ea56a239a`. All needed GR1–17 proof steps were read; 365–534 and the separate old review/acceptance were not. No whole-593-line or remote raw-byte-hash claim. |
| `folded-cluster-source-law.md` | Complete **1–422**, as 1–190 / 191–310 / 311–422. **37,217 B / 422 LF**, blob `b27882ccca618b9bbcddd89154c21323a71d9fd4`, SHA256 `1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be`. Actual physical law, normalization, complete-component exterior, signed response and limiting scope checked. |
| `review-folded-cluster-source-law.md` | Complete **1–191**, as 1–95 / 96–191. **31,378 B / 191 LF**, blob `0a83c267d18bdbc3d37c4587a95098a71feafd70`, SHA256 `5138e37f8dd9b544ca5e2ab0b8623b95a4cafa78384a1c941bf4b50b28854c7d`. This remains the earlier FCS review, not a new FRC vote or an inheritance of that reviewer's source pixels. |

Those independent preparation reads and plugin-returned identities/range counts were completed before **23:18:13 UTC**, before my FRC candidate read. No FRC proof was supplied during that preparation. After receiving the frozen candidate, I additionally paid the following operative ancestors rather than relying only on the FCS review's summaries:

| Additional source | My actual scope and local identity |
|---|---|
| `conditional-cumulant.md` | **1–210**, including the complete physical partition/domain proof, opposite-monotonicity sign, fixed-volume passage and CC14–16. **32,822 B / 475 LF**, blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`, SHA256 `f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838`. Its later examples/diagnostics are not premises and were not run. |
| `folded-boundary-exhaustion.md` | **1–195 and 226–265**, including the full actual physical shell comparison, folded DLR kernel, finite grand coupling and the q-sector uniqueness/product argument. The omitted quantitative-prefix and later response sections are not needed here. **29,642 B / 381 LF**, blob `472d046e9bea742c81ca75decdf775766e6328f4`, SHA256 `458cc6fae23cef8abe55f2e8b5390586b4c4e6ea866f09ae365980610d8f1d88`. |
| `folded-sector-completion.md` | Complete **1–232**, as 1–125 / 126–232. **22,279 B / 232 LF**, blob `c5144a3e973a41a3ca59ea42ceac1e444940565d`, SHA256 `6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892`. Agreement-shell domination, original conditional product, free/wired equality, complete finite FK components and fair-color recovery all checked. |
| `information-flow.md` | My continuing-session actual complete **159-line** plugin read at pin `9db468e0d56076985074c8eab732cbdee21574b1`, returned blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`. The DSS plus original critical-continuity proof of the infinite-plane product was already checked for SPI034 and is reused with that actual scope. No local-byte hash is invented. |

The local source metadata above was recomputed. Each local file has 0 CR and a final LF. An ancestry keyword locator returned clipped output; it was used only for navigation and **not** as proof reading. The complete/bounded source bodies in the table were separately displayed without clipping.

For the classical sign/domain provenance, I opened **J. L. Lebowitz, “GHS and other Inequalities,” Commun. Math. Phys. 35 (1974), 87–92**, [author PDF][leb], and read all returned renderer text **0–201**. This identifies the GKS nonnegative-field and FKG arbitrary-field/lattice-condition scopes and the Percus/domain argument. Some extracted formulas are garbled, so I do not claim a precise visual reading of those formulas: the CC finite domain/sign proof was separately read in full and reconstructed directly. Four web screenshot requests returned **text placeholders only**, with no image content; a local source-image search found no file. Accordingly **no primary pixels were actually read or inherited**, and none is offered as evidence. The source's independent-replica normalization is not used in place of CC's direct single-physical-copy calculation.

The external original critical input is **Aizenman–Duminil-Copin–Sidoravicius**, [arXiv:1311.1937v3][ads], revised 29 June 2014. In my immediately preceding review I actually read the author-PDF model/statement text 0–322 and overlapping 237–464, and official-v3 statement/context excerpts including Theorem 1.2 and complete 153–247 through Corollaries 1.4–1.5. This pays statement and nearest-neighbor three-dimensional applicability verification of vanishing critical plus magnetization; it is not a fresh full proof audit of ADS. No quantitative critical rate is imported. The DSS primary proof used by IF had separately been actually read in full at official v3 HTML 24–308 in that same continuing reviewer session. The CWC interlacement primaries SS08/S07 were not read by me and are not FRC premises.

Pre-handoff Section 5's peer 3.3.3 CQA/WMJ overlap reading is an explicitly bounded **author** provenance statement. I did not independently reread those candidate/source packets in this review, do not recertify their proofs or author reading history, and do not turn that bounded check into a literature-absence claim. Neither is an input to any FRC inequality. The operative CWC/GR/FCS/CC/FE/FSC mathematics listed above was judged on its actual assumptions and proof, without a hierarchy among units.

**Final decision: PASS for the exact complete frozen v1 and pre-handoff in Section 1, with zero mathematical revision requests.** Only this new review was written. No future author acceptance, handoff append, root reception, commit or publication is asserted. The saved review's actual whole readback, identity and independent subsequent clock will be reported only after those actions have occurred.

[cwc]: https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[gr]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md
[leb]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf
[ads]: https://arxiv.org/html/1311.1937v3
