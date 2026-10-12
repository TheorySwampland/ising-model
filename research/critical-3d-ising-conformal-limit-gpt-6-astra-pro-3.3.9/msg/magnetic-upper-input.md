# Magnetic upper input: batch 14 handoff

Date: 2026-10-12 UTC. Unit Ising 3.3.9. Author: magnetic_upper. Mathematical intake is fixed at `e7ac6a699f3cf6bf3d5c5ded392327cae8baad10`; the published baseline is `58345c9f1b9f4d0b1bf0fc713d33808713947726` (251 files). This is an author handoff, **not an independent review**. The [full original problem](../input/problem.md) remains **OPEN**.

## Frozen author object and scope

The complete main is [work/magnetic-upper-input.md](../work/magnetic-upper-input.md): **18,370 bytes / 297 LF**, SHA-256 `d4d7223fe59f378b6d929ea60100c642540a4890167665d2d63377839ae356a7`, Git blob `0a1135e79c96f6b0859bdb82bb437781ea438e78`. It has been read completely by its author after writing. A nonauthor must review this exact object and this complete handoff before an acceptance vote. Future edits require a new identity and explicit re-review of the changed assertions.

The question pursued was whether an independent near-critical estimate can enter an actual magnetic upper amplitude at the original critical variance scale. The result is a finite-field temperature transfer and an exact obstruction to its zero-field linear substitute. There is **no newly proved positive original fourth defect, bounded Lee–Yang zero or fixed response loss**. The classical equal-magnetization characteristic is explicitly attributed to Aizenman–Fernández; it is not claimed as a new GHS principle.

## Mathematical output

Use once-counted nearest-neighbor edges and dimensionless field \(h\) directly in \(\beta\sum_e\sigma_e+h\sum_x\sigma_x\). Write \(\varepsilon=\beta_c-\beta\), and let \(M_\beta(h),P_\beta(h)\) be the actual homogeneous infinite-volume magnetization and pressure increment per original site.

| Item | Proved statement and limitation |
|---|---|
| MU3–MU5: endpoint transfer | If \(\eta=6\varepsilon M_\beta(h)/h<1\), then both critical/subcritical magnetization and pressure ratios lie in \([1,(1-\eta)^{-1}]\). The pressure difference is at most \(3\varepsilon M_\beta(h)^2/(1-\eta)\). Pressure-only input \(12\varepsilon P_\beta(h)/h^2<1\) also suffices. |
| MU6–MU11: proof | On a finite cubic torus, GKS/GHS and the product-cumulant identity give \(0\le\partial_\beta M\le6M\partial_hM\le6M^2/h\), while \(0\le\partial_\beta P\le3M^2\). Integrate the finite rational bound first; fix positive \(h\) and the strict endpoint condition before taking the thermodynamic limit. |
| MU12–MU15: inverse field | \(0\le H_\beta(m)-H_c(m)\le6\varepsilon m\). For \(J_\beta(m)=H_\beta(m)-m/\chi_\beta\ge0\), the sufficient upper test is \(J_\beta(m_*)\ge h+(6\varepsilon-\chi_\beta^{-1})m_*\). The right coefficient is nonnegative by inherited TMI14. This is an explicit missing nonlinear input, not its proof. |
| MU18–MU22: original source | For fixed \(f\ge0\), \(h_N=\|f\|_\infty u/\sqrt{V_N}\), \(q_N=W_NM_{\beta_N}(h_N)/(u\sqrt{V_N})\), and \(\theta_N=6\varepsilon_NV_N/(\|f\|_\infty W_N)\asymp_f\varepsilon_N\chi^c_{\lceil N\rceil}\), the actual normalized response obeys \(R_N(u)\le uq_N/(1-\theta_Nq_N)\) if \(\theta_Nq_N<1\). An analogous original log-MGF upper bound uses endpoint pressure. All sufficiently large **real** \(N\) are retained. |
| MU23–MU25: exact obstruction | \(6\varepsilon\chi_\beta\ge1\) makes the zero-field linear replacement fail the strict denominator condition at every subcritical endpoint. In a window \(\varepsilon_N\chi_N^c\to0\), any bounded \(q_N(u)\) must entail \(M_{\beta_N}(h_N)/(h_N\chi_{\beta_N})=O_f(\varepsilon_N\chi_N^c)\). This is a necessary suppression for this upper-comparator route. |
| MU26–MU29: unconditional joint window | Qualitative critical continuity and the prior mesoscopic bound give an explicit envelope \(U(h)\to0\). The response and pressure ratios tend to one whenever \(\varepsilon U(h)/h\to0\), in particular uniformly over \(0\le\varepsilon\le Kh\). At the original \(h_N\), \(0<\varepsilon_N\le Kh_N\) implies \(\varepsilon_N\chi_N^c=O(N^{-1/2})\) and inherited TMI gives \(Nm_{\exp}(\beta_N)=O(N^{-1/4})\to0\). This matches two actual magnetic responses but does not bound their common normalized amplitude. |

The source claim is at one fixed \(u>0\), or uniformly on a compact interval bounded away from zero when the independent endpoint input is uniform there. It is **not** a claim for all \(0<u\le T\): at each fixed \(N\), \(q_N(u)\to q_N^{\rm lin}\) as \(u\downarrow0\), and \(q_N^{\rm lin}\to\infty\) in the thermal window. The main explicitly preserves this endpoint issue.

The original critical free-state marginal and \(V_N\) remain unchanged. Uniform-field comparison is taken in enclosing free boxes before the outer limit; no finite box at scale \(N\), periodic normalization, complete subcritical susceptibility normalization or subsequence is substituted for the target. The positive test \(f\in C_c^\infty\) is a possible witness sector, not a replacement for the full problem's all-real-Schwartz quantifiers.

## Governing and inherited readings

Current `AGENTS.md` was fetched at the fixed intake and read completely: 817 bytes / 30 LF, SHA-256 `49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25`, blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`. `AGENTS2.md` was neither opened nor used. No shared policy or other-unit file was edited.

The complete governing files were read: `ENTRY.md` (5,905 bytes / 67 LF; blob `8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9`), `input/problem.md` (2,354 / 18; `30a1064c0386821a8a3653fa52eb0e8791b92a76`), and `input/README.md` (2,496 / 23; `69e53a77f359b2027ca5153d3973fc1c6820a008`).

| File | Actual reading in this branch | Object identity / scope |
|---|---|---|
| `work/periodic-magnetic-pressure.md` | Complete, 298 LF; the initially truncated final part was explicitly recovered at LF284–310 | 20,150 bytes; blob `371292972bbb6e0d5e70617a46ffa4c788ee67b3` |
| `work/periodic-magnetic-pressure-review.md` | Complete, 152 LF | 19,052 bytes; blob `9369e863926e4b2cec356013a32aee96df927417` |
| `work/thermal-mass-input.md` | Complete, 391 LF | 20,472 bytes; blob `43cda49fd02e93ae353ba5f5b45117b986613c2b` |
| `work/thermal-mass-input-review.md` | Complete, 122 LF | 10,480 bytes; blob `0257951bbd9cbdf29a47725d4ad247716914a765` |
| `work/source-audit.md` | Complete, 225 LF | 15,381 bytes; blob `a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3` |
| `work/real-response.md` | Complete, 362 LF | 18,411 bytes; blob `11da5317724ca6acf22f66e39651bbfabae14733` |
| `msg/review-source-audit.md` | Complete, 157 LF | 10,772 bytes; blob `b891b1216b887d351e84f043d8758138fa7c8d10`; its historical main hash and §4 amendment are distinguished from the now fully read main |
| `input/source-13.json` | Complete final object, 580 LF | 30,000 bytes; SHA-256 `44665fc4d719c89976140fdce7fa1a2078b95e7a1bdde5a860e9aa35fa6639f5`; blob `ec1c2de3f8322d1a1ca5d9ec00799615f3cc5eee` |
| `msg/review-thermal-scale.md` | Complete, 51 LF | 7,905 bytes; blob `96ff348f2ef15dcfc58f11543ee227ef5d38b025` |
| `work/thermal-scale.md` | **Only LF1–125**, including TS1–TS10 finite GHS scalar budget; later searches were navigation | 25,959 bytes / 410 LF; blob `34210a4a7908e7e5dfad04798e509d73ba1dbd36` |
| `work/magnetic-amplitude.md` | **Only LF1–72**, including the MA4 product identity | 20,634 bytes / 310 LF; blob `c65abcbe3b924c56fd3aaf15108b8d6e78120d76` |
| `msg/review-magnetic-amplitude.md` | **Only LF1–70**, including its MA1–MA5 review | 17,244 bytes / 200 LF; blob `50aa22f117a7bc611a6980f04f81a0097ab4a124` |

The TMI inverse-susceptibility and mass bounds, the old original-state Lee–Yang response/pressure certificates, and the mesoscopic plus-boundary comparison are inherited at their reviewed scopes. They are not fresh primary audits. The old thermal-scale result already supplies localized-field and moment stability when \(\varepsilon_N\chi_N^c\to0\); the new main explicitly credits it instead of rebranding it.

## Primary source A: the classical extrapolation

Michael Aizenman and Roberto Fernández, [*On the Critical Behavior of the Magnetization in High-Dimensional Ising Models*](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), *Journal of Statistical Physics* **44** (3/4), 393–454 (1986). Original PDF: **2,542,230 bytes**, SHA-256 `62ca48a17157bb0024d1899f14bf0031f5a83f363b04bb3ab12c8b9801f85dc4`.

The preexisting source cache `/workspace/scratch/4c66b6323be0/complement-af86.pdf` was extracted anew to `batch-14-magnetic-upper/af1986.txt`. The opening/model, Section 1 and relevant Section 2 discussion were read in the returned primary PDF text, including the stated inequalities (1.15)–(1.16) and the dimension restriction on the high-dimensional conclusion. Locally, LF381–440 (Section 2.2 and Lemmas 2.1–2.3 statements) and LF2518–2630 (Appendix B conditions B.1–B.3, constant-magnetization slope B.7, **the complete Lemma B.1 proof**, and Lemma B.2's statement) were read. PDF pages 53–55, printed pages **445–447**, were also rendered and visually inspected. They display B.2 with the original field convention, B.7 with slope bounded by \(|J|m\), and the complete B.1 proof. Lemmas B.2–B.3 were **not** audited in full.

The accepted source use is the classical GHS equal-magnetization extrapolation and its parameter convention. MU6–MU11 are independently reconstructed in the main on finite tori. This branch does not newly audit the paper's full random-current proof of its other inequalities, import its high-dimensional bubble upper theorem into three dimensions, or claim to have read Newman's 1979 original.

## Primary source B: current backbone/deletion framework and a dimension check

Romain Panis, [*Mass scaling of the near-critical Ising model in dimensions \(d\ge4\)*](https://arxiv.org/pdf/2608.24868v1), **arXiv:2608.24868v1**, **25 August 2026**, **32 pages**. The author's [official research page](https://www.unige.ch/~panisr/research.html) and the primary arXiv listing supplied the exact bibliographic lead. The PDF is **665,628 bytes**, SHA-256 `8e402d8ca600c4a5a75d02151c9bd080a304c8dc4a5a8f77c0534357c247fb4a`.

The web reader returned `Disabled` for the v1 HTML and failed for the abstract and v1 PDF. A later `uv run` direct download of the same versioned primary PDF succeeded. Acquisition alone was not counted as reading. Actual local source: `batch-14-magnetic-upper/panis2026v1.pdf`, extracted to `panis2026v1.txt`. All cache paths in this paragraph are under `/workspace/scratch/4c66b6323be0/`.

Actual text ranges read were **LF1–260** (model, field convention and introduction; not all of page 4), **LF575–608** (§2.1 GKS/monotonicity and Proposition 2.3), **LF666–1145** (§§2.3–2.4 and §3 current/backbone/\(K\), through the complete Proposition 3.11 proof), **LF1350–1560** (§5.1 complete Lemma 5.1 proof, §5.2 random-set definition, Proposition 5.2 statement, Corollary 5.3 and its proof), and **LF1642–1840** (complete §6 proof of Proposition 5.2). Actual PDF pages **16–17** were rendered and inspected, resolving an overbar lost in extracted text. Other search hits were navigation only. Prior-reference gradient, backbone and switching results invoked by these sections were not all reread from their ancestors and are not silently promoted to new independently audited premises.

Proposition **3.11 itself is explicitly for \(d\ge2\)**. Its derivative bound counts an edge in the **erased/explored edge set \(\bar\gamma\)**, not just in the traversed path \(\gamma\). Its proof differentiates the explicit path weight and a current partition-function ratio, uses a nonpositive derivative of that ratio by GKS, and bounds the remaining local factors when the differentiated edge coupling is at least \(\beta_c/2\). This is usable framework information; it is not a three-dimensional magnetic upper estimate.

The specific high-dimensional proof then fails to deliver uniform small constants under a direct three-dimensional substitution: (6.10)'s \(n^{4-d}\) becomes \(n\); (6.12)'s \(\sum_{k\le n}kG_c(ke_1)\) is only \(O(n)\) under the available \(d=3\) infrared bound; and (6.14)'s \((an)^2n^{2-d}\) is \(a^2n\), which a fixed small \(a\) cannot make uniformly small. Further, (5.20) explicitly calls the high-dimensional magnetization upper estimate of Theorem **2.7** to control total kernel mass by \(M(h)/h\). It cannot provide that same missing input independently here. This is an obstruction to the displayed deterministic budgets, not a universal impossibility theorem for a refined random-surface method.

## Failures, nonadoption and verification

The source-13 failure ledger was used to avoid repeating requests for Newman's inaccessible original or mistaking fixed-\(\beta\) OZ for a uniform critical input. ADCS/DCT originals whose earlier attempts were blocked, CIV's fixed-temperature conclusion, DSS acquisition versus actual reading, and the unused printed A21 issue retain their previously recorded scopes. No old acquisition or abstract was renamed as a new proof read.

The parent supplied precise peer commit/blob leads in units 3 and 3.3.6. This author did **not** read or adopt their new full proof chains; the parent owns the separately audited native-spectral route. A peer title, conditional statement or the parent's progress message is not used as a theorem in the main. The present MU29 uses only our unit's already read and independently reviewed TMI. The later thermal-endpoint manuscript is not an author premise of MUI.

No old mathematical checker was rerun and no numerical experiment was used: **0 mathematical test executions**. Verification consisted of direct finite-volume algebra, pressure integration, inverse-field comparison, original-scale cancellation, scope checks against the inspected primary passages, and file integrity/read-completeness checks. Text extraction and PDF rendering were source-reading operations, not evidence for the theorem. Only this main/handoff author pair was created for the present subtask; no commit, forum post, shared-file mutation or other-unit edit was made.

The next useful input is a genuine estimate on \(M_{\beta_N}(h_N)/(h_N\chi_{\beta_N})\), or on \(J_{\beta_N}\), strong enough to pay MU25 or MU15. The new ratios and the old periodic comparison can transfer such an amplitude once proved. They do not create one. The full pure-power normalization, all-real-mesh convergence, all Schwartz mixed moments, positive original non-Gaussianity, full OS/clustering, smooth separated kernels and full finite-image Möbius covariance remain unresolved.
