# Batch 05 assembly scope check

Unit Ising 3.3.9. Date: 2026-10-09, Asia/Shanghai. Checker: `fk_shape`. This contributor authored `fk-shape.md` and `current-overlap.md`; the present record is a cross-manuscript **assembly and scope check**, not an additional independent mathematical review of those proofs or the other already reviewed proofs.

## Result

The current statements and review verdicts of the five work manuscripts are mutually compatible. No frozen manuscript was changed. No previously passed proof, source audit, executable test or numerical scan was repeated. The check read their result/scope, normalization, dependency and continuation passages, plus the corresponding review status and qualification passages. A single byte-identity check confirmed that every current work SHA-256 is the exact final hash named in its corresponding review.

| Work manuscript | Current review | Mathematical status retained by assembly |
|---|---|---|
| [thermal-scale.md](../work/thermal-scale.md) | [review-thermal-scale.md](review-thermal-scale.md) | Unconditional actual-temperature variance and field stability; transfer of a future finite certificate, not existence of that certificate. |
| [fk-shape.md](../work/fk-shape.md) | [review-fk-shape.md](review-fk-shape.md) | Unconditional four-lobed physical-FK single-cluster non-dominance; separate two-probe positive-amplitude certificate with an unproved residual upper bound. |
| [complement-response.md](../work/complement-response.md) | [review-complement-response.md](review-complement-response.md) | Unconditional complete-current two-point bridge, native mass and response-localization bounds; no positive surviving response or constant overlap-to-fourth comparison. |
| [zero-order-transfer.md](../work/zero-order-transfer.md) | [review-zero-order-transfer.md](review-zero-order-transfer.md) | PASS applies to the implication **conditional on (RO)** and its specific source dependency. Raw first-zero order is neither proved nor adopted. |
| [current-overlap.md](../work/current-overlap.md) | [review-current-overlap.md](review-current-overlap.md) | Exact finite vacuum-enlargement identity and fixed-mark/distinct-source obstruction; identical-source reverse comparison remains both unproved and unrefuted. |

Some work manuscripts preserve the historical phrase “review pending at the draft freeze.” The later, hash-matched review files provide the completed review status. Those historical freeze sentences were not edited to change the frozen mathematical object.

## Compatibility boundary for the report

1. **The thermal parameter is actual edge coupling.** TS changes the coefficient of the nearest-neighbor edge energy from \(\beta_c\) to \(\beta\le\beta_c\). Its small quantity is \(s_N=(\beta_c-\beta)\chi_{\lceil N\rceil}\), with \(\chi\) evaluated in the original critical infinite free state. No source-square tilt or estimate of \(N/\xi(\beta(N))\) is supplied. The simultaneous signed-Schwartz field result uses the same critical reference normalization \(\Gamma_N\) at every temperature; the sharper positive scalar comparison separately handles each law's own variance. Neither is a proof that \(\Gamma_N\) has a fixed pure-power asymptotic.

2. **The physical FK cluster is not a current component.** FS uses one-replica Edwards–Sokal clusters at \(p_e=1-e^{-2J_e}\). CR and CO use the original ordered mark law \(w_aw_bG_{ab}/V\), followed by a sourced current and a vacuum current on the same graph. Their \(K\) is the complete component in the sum. The first-current component \(T\subseteq K\) from earlier batches cannot replace \(K\) in CR1, the positive \(\chi_N\)-scale mass conclusion, or the complete deletion identity. The letter \(T\) used elsewhere for a complex disk or zero-radius bound is only a scalar parameter.

3. **The two positive geometric conclusions have different scales and directions.** CR supplies \(W_K\asymp\chi_N\) in moment and positive-probability form, but \(W_K/\sqrt V\) still vanishes in the stated norm. FS proves that a fixed four-lobed source leaves more than \(1/1024\) of its variance outside any one physical FK cluster. This is not a fourth-amplitude lower bound, does not produce a second macroscopic cluster, and cannot be substituted for the small residual required by the two-lobed conditional certificate. The physical-FK normalization uses the same finite or infinite law in both numerator and denominator.

4. **The overlap bridge remains an unpaid direction.** CR's Paley–Zygmund estimate concerns two independent complete original \(Q\) components. CO gives their overlap as \(K_4/2\) plus a nonnegative extra vacuum-enlargement deletion cost. The established inequality is \(K_4/2\le I_w\); a lower bound on \(I_w\) does not imply a lower bound on \(K_4\). CO's long-path counterexample excludes fixed-mark and distinct-source converse comparisons. It does not exclude the identical-source average proposed in CO1.

5. **Raw zero order is conditional throughout.** ZO3–ZO6 have the explicit premise (RO). The reviewed HJN locator leads back to CJN's unresolved dependency; the BCS example refutes a particular auxiliary constraint/induction assertion, not (RO) itself. Therefore the proposed depth independent of the zero radius must not be listed as an unconditional improvement. The prior variance/fourth transfer and TS33 remain unconditional implications whose finite zero bound must hold at the same source, box and actual temperature. The thermal variance window does not repair (RO).

6. **The complex modulus has one source of proof.** CR23–CR28 own the complete common-normalization call-function proof. TS uses it, gives its own normalization and thermal consequences, and records the earlier shared derivation as cooperative verification. Root's review is the non-author mathematical review. The fixed-disk rate \(d^{1-o(1)}\), or \(s_N^{1/2-o(1)}\) after TS, is a deterministic small-error modulus, not a new critical exponent or a bound uniform on growing complex disks. CR explicitly retains the nonmonotonicity qualification when substituting a coarse upper budget for \(d\).

7. **Finite and source-scale limits remain separate.** FS can pass its bounded finite-support partition observables to the original infinite free state at each fixed real \(N\). CR's nonlocal random deleted-domain response terms only receive the stated liminf/limsup bounds; their fixed-\(N\) convergence is not asserted. CO stays finite for its new nonlocal enlargement identity. TS proves stability/transfer, not existence or uniqueness of a full field limit. All original pure-power, non-Gaussian, full Schwartz-moment, OS, clustering, smooth-kernel and full Möbius requirements remain on the unfinished target.

## Source and role check

The adopted AF bridge lemma is used in CR with its translation-invariant printed context disclosed and the needed arbitrary finite-graph form independently reconstructed. No AF periodic uniform-field amplitude theorem is adopted. CO's finite component factorization has its separate ADC Appendix A.1 source check; it does not claim a second AF audit. The newly read peer 337 and 338 work remains context with the specified distinct law/source; no unproved peer conclusion is a hidden premise. TS's peer source-square and dominant-site conditions are explicitly distinguished from its diffuse source and bulk temperature.

The five current Git blobs matched to the reviews in this check are:

| Manuscript | Git blob |
|---|---|
| thermal-scale | `34210a4a7908e7e5dfad04798e509d73ba1dbd36` |
| fk-shape | `204788830f529a51860a84275b621bda7d6bbf82` |
| complement-response | `e2b41cef0960af10d93c5560c8de8d2f83509f8d` |
| zero-order-transfer | `1582a52827b76ebb77e7dd820f0bb16058c9334e` |
| current-overlap | `2a39967fcbdedaebbd4f9980b56d8ae45b0037d0` |

The batch report was not yet available at this scope check. A later check of its new wording should compare it to the boundaries above; it need not rerun these five proof reviews.

## Addendum: complete batch-report wording check

After the preceding check, the complete [batch-05 report](../output/batch-05.md) and the complete [late intake](late-intake-05.md) were read. The report inspected here has SHA-256 `9a40e1e6ff5f3d9e47b8d7f52e0dd2fe77d5b35f264bef3f15149724f3ea351d`. This addendum checks the newly assembled statements against the frozen results and the late reader's explicit adoption boundary. It is not a fresh proof review, a new primary-source audit of the peer manuscripts, or an independent review of this contributor's FS/CO proofs. No frozen manuscript or report was edited.

**Verdict:** the report's mathematical conclusions, model scopes, normalization choices and conditional status are consistent with the inspected work. One local citation range should be corrected; two clarifications below are optional. No mathematical formula correction or new verification run is requested.

1. **B5.8, including the strict infinite-state inequality, is supported.** The numerator and denominator use the same physical FK law and the same fixed four-lobed source, in either the genuine finite free box or the prescribed infinite free state. The frozen proof has a uniform numerical margin: \(c_4(10^{-3})-2>1/8\), whereas \(\Psi(1/1024)<27/256<1/8\). Thus passage to the fixed-source outer exhaustion does not rely on preserving an arbitrary strict inequality with no uniform margin. The fixed \(D,L\), all sufficiently large real \(N\), lattice-preserving symmetry and finite-support partition limit match FS. The report expressly retains that this is a single-cluster residual **lower** bound, not non-Gaussian amplitude or a second macroscopic cluster. B5.10 retains the separate, unproved two-lobe residual **upper** hypothesis and the same final-box budget.

2. **B5.12–B5.13 retain the finite free-box scope.** They are introduced for the original compact nonnegative source in sufficiently deep genuine finite free boxes; no infinite random current-component law or convergence of a nonlocal deleted graph is asserted. The mass in B5.12 is measured on the \(\chi_n\) scale, and the following normalized second moment correctly distinguishes it from \(\sqrt V\). B5.13 is a lower bound for the overlap of two independent original \(Q\)-components; its text states independence. For notation alone, writing \((Q\otimes Q)(K\cap K'\ne\varnothing)\) instead of \(Q(K\cap K'\ne\varnothing)\) would make the product law explicit.

3. **B5.18 has the correct object and attribution boundary.** The available finite comparison is the positive-support first-current result from unit 3.3.3, directly reconstructed in the new unit 3.3.9 late-intake record. Unit 3.3.1 supplies a later all-real native-capacity context with its Gaussian source and additional ancestry; the report does not turn that into a compact-source amplitude theorem. For a common finite \(w,H\), the original ordered-mark law agrees, and \(S\subseteq T\subseteq K\) is used in the correct direction. The bound \(P(T\cap K'\ne\varnothing)\le K_4-K_4^2/4\) is not stated for \(K\) in place of \(T\). The present checker read the late-intake derivation and scope record, rather than claiming a separate fresh full audit of the peer source chain.

4. **The two remainder objects are not identified.** In B5.14, \(\mathcal R_w\) is a normalized variance loss after an independent vacuum enlargement of the already sampled complete \(K\). After B5.18, the additional term is the event probability \(P(K\cap K'\ne\varnothing,\ T\cap K'=\varnothing)\) in the two original independent samples. The report keeps their definitions separate and does not claim equality, a comparison, or an upper control for either. An optional explicit sentence saying that these are different remainders would prevent a reader from merging them because both involve the added vacuum part.

5. **B5.19 and the adjoining real-field sentence have a citation-range mismatch.** The displayed far-source fourth-deficit formula is CR15, and the real-field response error is CR16. The current report instead links that paragraph with the label “CR8–CR14.” Change the label to “CR14–CR16,” with the earlier tube-mass estimate cited separately if desired. The formulas and prose themselves match the accepted conclusions: only the source is erased from the tube, the graph deleted remains \(K\), and the real-field variance is normalized by the original zero-field \(V\). This correction was sent directly to the root coordinator; the report was not modified here.

6. **Conditional and unconditional transfers remain separate.** B5.21 and the depth independent of \(T\) explicitly require (RO), while the prior \(T^4\log T\) depth remains the unconditional budget. The cited auxiliary counterexample is not called a refutation of (RO) or all main theorems. B5.1–B5.7 retain actual temperature, common whole-field normalization, separately normalized positive scalar laws and the nonmonotone-disk-modulus qualification. The report does not infer a subcritical zero certificate, a pure-power normalizer or convergence merely from a transfer theorem.

The parent was informed of the citation correction and the two optional clarifications. This addendum adds no mathematical test, simulation, graph scan or repeated check of a passed proof. The full original target remains open as stated at both ends of the report.

## Final patch check and freeze

The root coordinator applied the report-only corrections. This final check inspected only those changed passages and the complete report's hash; it did not repeat the full mathematical comparison. The inspected final report SHA-256 is **`bc11c3fc0c2c6dd5884a0103053a7be3f9a36352e729c85983824bbce98433d4`**.

- B5.13 now writes the independent law as \(Q\otimes Q\).
- The paragraph after B5.18 expressly distinguishes its event difference from B5.14's extra vacuum-enlargement variance cost, without asserting equality or an unproved comparison.
- B5.19 and its real-field paragraph now cite CR14–CR16; the tube-mass bound separately cites DG24.
- The two-contact paragraph now cites the precise CR17–CR22 range.

All four edits match the requested scope corrections. **Final assembly verdict: PASS, with no remaining correction requested for this report hash.** This record is frozen after the present addendum. It remains a role-transparent assembly check, with all mathematical authorship and independent-review boundaries stated above.
