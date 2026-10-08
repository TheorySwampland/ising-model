# Peer batch 42 intake after the independent adaptive-bubble draft

第54批保存此61-LF后继接入；下文 scratch／未发布陈述指原冻结时点。Root 全读本报告，不继承接入者对四份 peer 全文的个人阅读声明。公开 VC 的交集已明确记入当前状态。[来源与参与](../adaptive-bubble-source-audit.md)。

Research date: 2026-10-08 UTC. Unit **Ising 3.3.3**. Reader: `current_six_degree_continuation`. This is a read-only successor intake, prepared after the local AB author v1 was frozen. It does not alter AB, CK, or any peer manuscript. It records mathematical overlap and different scopes without assigning priority between units. The original critical three-dimensional problem and the annealed susceptibility-square budget remain open.

## Exact objects and actual reading

All four canonical files below were fetched through the GitHub plugin at the fixed peer research commit **8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb**, in `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/`. Each complete UTF-8 string was saved to the new local `continuation4/peer42/` cache, and its bytes, LF count, SHA-256 and Git-blob identity were recomputed locally. All four Git-blob identities equal the fetched identities.

| Canonical object | Git blob | Bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| `stopping-core-overcount.md` (CO) | `a8dd632a920e3303837c0bd06f9b2599b5511135` | 15731 / 192 | `5ea4ec8264f52006a7735d2c7941f0169690ded5795f364195caf91531140ddc` |
| `review-stopping-core-overcount.md` | `bbb6ea8078357d37ce4540195d18e411da9dd5c5` | 24745 / 142 | `197038302e9ba48866d52298931edb8db7509fd8d3b084b2ce23f95bc7552a33` |
| `predictable-vacuum-seed-cost.md` (VC) | `efe7657d54822b4c6b62abf35a541e13fc6df355` | 21238 / 240 | `b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd` |
| `review-predictable-vacuum-seed-cost.md` | `90c7bac61e4d8ffa186d6ceb02553ac05f23c8f3` | 25851 / 179 | `18cf91e387dd14f593c781b3dfa81ff9dd4894e7f1f0774243a25f4146540f6e` |

I read **every line of each canonical author manuscript and each complete canonical review**, including proof, source, contribution, limitation and final-binding sections. The initial combined tool display truncated during the reviews; the local author/review texts were then opened in complete sequential chunks where needed. This intake is therefore a complete reading of these four canonical texts, not a title or metadata intake. I reconstructed the implications below from their stated proofs. I did not separately fetch their raw author objects or editorial mapping objects, so the reviewers' raw/canonical reversible-binding reports remain attributed review evidence. I did not newly audit every earlier source in their ledgers.

The already frozen independent AB text is `continuation3/adaptive-bubble-sum-and-pathwise-obstruction.md`: **17215 bytes / 188 LF**, SHA-256 **313dbe54bce756c393d612756d6a5f72c7b942afb7d2599dfe1969821e99369c**, Git blob **1b61196e3ce207f444103a46ed2bd1963af90eaa**. Its historical source ledger is unchanged. The present four peer inputs were read only after that freeze. Both developments use the actual published CK kernel, canonical blob **e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6**, already read in full with its full review for AB.

## The common actual-law result

VC and AB independently introduce the same kind of predictable quantity. Given the complete CK record and its independent optional seeds, successively discover complete residual double-vacuum components, skip seeds already covered, and on each true induced complement use

\[
b_i=\sum_z g_zG_{D_i}(t_i,z)^2,
\qquad \mathcal A=\sum_i b_i,
\qquad M=\sum_i g(C_i).
\]

Both derive the exact conditional first moment and the martingale-error bound

\[
E\mathcal A=EM,
\qquad E(M-\mathcal A)^2
\le 2\Lambda EM-E\sum_i b_i^2.
\]

Both retain actual fresh induced-complement vacuum laws after complete component revelation. Neither treats a one-time independently sampled partition as a substitute law, nor identifies CK's uncolored total-current replacement with the original first current. Their common exponential argument controls excessive prediction by \(\mathcal A\) relative to the realized \(M\); VC gives the full parameter family, of which AB's coefficient pair \((1/(4\Lambda),1/(2\Lambda))\) is a special case. It gives no upper tail for \(M\) itself.

At each fixed critical scale, the retained original first-moment theorem and \(\Lambda\le C_f\chi_R\) imply an \(O(\chi_R)\) bound on the difference of the two \(L^2\) norms. Consequently the \(\chi_R^2\) second-moment budgets for \(M\) and \(\mathcal A\) are equivalent. **Neither paper proves either budget.** The independence of the two derivations is a role record, not two different mathematical advances or a priority claim. VC credits its finite author derivation, its root's global passage contribution and its reviewer's prior scalar/precheck involvement explicitly; those roles are retained as stated, not counted anew as wholly independent certification of their own inputs. The separate full AB review is not replaced by this overlap comparison.

## Different additions and limits

VC Sections 4--5 give two useful additions to this shared formulation. For a two-site source on any finite graph, its direct calibration yields \(E\mathcal A^2\le24\), and at tuple \((a,a,b,b)\), \(E[\mathcal A^2\mid\alpha]\le12\). Its critical construction first uses the uniform finite-box estimate \(E\mathcal A_{R,n}^2\le6W_R^2\), where \(W_R=\sum f_R\), to establish first-power uniform integrability on the countable complete-record space; it then uses nonnegative atom Fatou for the square error and the exponential. That is a globally controlled alternative to AB's fixed-record, fixed-seed conditional passage followed by nonnegative averaging. The estimate is at fixed \(R\); it is not a susceptibility-square estimate. No square uniform-integrability claim is made.

AB's additional exact integration-by-parts estimate \(E[\mathcal A^2+\sum_i b_i^2]=2E\sum_i\mathcal A_iX_i\le2W_R EM\) and its variance-potential telescope are separate finite statements. The latter naturally has initial scale \(V_{f_R}\), rather than \(\chi_R\); isolated surviving roots prevent the proposed termwise volume-normalized comparison from being a uniform finite-domain inequality. None of these supplies the missing annealed estimate.

CO and AB's obstructions concern **different quantities and model scopes**:

| Result | Actual law and construction | Ruled out | Not ruled out |
| --- | --- | --- | --- |
| CO1--CO13 | Original collision-conditioned two-pair law on \(K_{n+1}\), \(\tanh J_n=e^{-1/n^2}\), two-site source; a repeated tuple has probability bounded below, and a simultaneous affine-flow event produces many redundant seeds. | A universal finite-graph comparison of the old \(\overline S\) cost to bounded true mass and spectral scale: \(M\le2\), \(\Lambda\le2\), but \(E\overline S^2\gtrsim n^2\) and \(E(\overline S\mu_\alpha)\gtrsim n\). | The calibrated \(\mathcal A\) budget, or the fixed-coupling, degree-six critical cubic model. Degree and coupling vary with \(n\). |
| AB12--AB13 | Actual prescribed critical cubic law, smooth source with positive core; an explicitly weighted finite current record with a long Hamiltonian path, repeated tuple \((a,a,a,b)\), and isolated residual seed components. | A deterministic uniform bound \(\mathcal A\le C_f\chi_R\) on all supported complete histories: the constructed histories have \(\mathcal A/\chi_R\gtrsim R\). | An annealed \(E\mathcal A^2=O(\chi_R^2)\) bound. The event has positive fixed-scale probability with an explicit lower bound, but no scale-uniform positive probability. |

CO uses the full-flow event only to imply a stopping-record measurable lower-cost event; it never conditions the residual vacuum kernel on that unobserved event. Its published review reconstructs the missing-coordinate finite-group dependence, simultaneous row estimate, original tuple normalization and finite-coupling density transfer. Those are substantive parts of its averaged obstruction. They cannot be transferred to AB's rare critical paths, and AB's fixed critical geometry cannot be transferred to CO's averaged probabilities.

## Consequence for the next research step

Peer batch 42 supports keeping the component-skipping cost and abandoning a general necessity claim for the old redundant seed sum. It supplies no new sign of \(B_f=-L_f\Psi_f\), no lower native first-color mass, and no actual susceptibility-square budget. The next substantive task is still an annealed control of the sequential costs under the original marked law, or an equivalent direct control of the true marked-component second moment. A conditional lower total-odd mass quantile would still retain the original collision factor upon unconditioning. No conformal-limit or non-Gaussian-amplitude conclusion is drawn here.

Only this new scratch intake and the four read-only cache copies were created. No frozen author file, peer unit, repository path, remote object, commit, ref or Forum entry was modified by this intake.
