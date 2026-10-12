# FPO020 author handoff

Unit **Ising 3.3.7**; batch **020**; 2026-10-12 UTC.
Author: **audit_response**. Mathematical contributors: **audit_response** and **root / Lacia**.
**Author v1 frozen for complete noncontributor review; no review result is recorded in advance.**

## 1. Exact artifact and actual author reading

The author manuscript is [work/folded-product-domination-obstruction.md](../work/folded-product-domination-obstruction.md).

| Identity | Value |
| --- | --- |
| Bytes | **17,466** |
| LF count | **241** |
| Git blob | **8ec41c4143ed843ff67edec48c243e3d3f9c810a** |
| SHA-256 | **2f175b762e4b5f1dca744be744180b64f51037dbf2267cf86afbc8c8c48571c7** |

The author actually read back the complete six-section body, including FPO1–20 and all unnumbered arguments, from the written file. One subsequent formation-credit wording correction was read back in full; it changed no mathematical statement or proof. The resulting identity above was inspected at **2026-10-12 15:13:45 UTC**. This is an author reading, not an independent review. The frozen manuscript makes no prior-review claim and does not inherit a vote from PO, FE, FSC, FCS, or DPL.

## 2. What is proved

In the original critical free state on \(\mathbb Z^3\), take two tangential nearest neighbors \(a_R=(R,0,0)\), \(b_R=(R,1,0)\), and their physical reflections. Let \(g=E_\mu(\sigma_0\sigma_{e_2})\) and
\[
 H_*=\begin{pmatrix}-g&1\\1&-g\end{pmatrix}.
\]
For all sufficiently large finite integer \(R\), the actual variance of the bilinear form \(\sum H_{ij}q_i r_j\) is strictly larger than the product-covariance reference \(\operatorname{tr}(H_*^{\mathsf T}K_R^q H_*K_R^r)\). Their difference tends to \(g^2(1-g^2)/2>0\).

The body retains the exact variance for every real \(2\)-by-\(2\) coefficient matrix and the full limiting reference form. It proves \(0<g<1\) by GKS and original finite energy, and derives the needed distant-cylinder clustering from the original plus-magnetization continuity input through an explicit finite-cube DLR/plus-minus coupling estimate. The fixed-\(R\) infinite-state observables precede the \(R\to\infty\) limit. Positive limiting gap gives a real finite-integer counterexample.

The positive-coefficient four-point comparison is separately proved using the established finite physical folded partition/FKG mechanism and a fixed-cylinder volume passage. That entrywise statement remains valid. The failed statement is its proposed extension to a signed covariance order with **constant one**.

## 3. Formation, source bounds, and novelty boundary

This candidate arose during the author's bounded exploration of the unpaid collision passage after FCS019. The author found the signed two-site matrix example. Root checked the analytic identity \(H_*A=(1-g^2)\begin{pmatrix}0&1\\1&0\end{pmatrix}\), checked both limiting variances, adopted this as a separate small batch, and required the original-state clustering, finite-\(R\), \(g\in(0,1)\), and source-scope justifications. Root is therefore a mathematical contributor, not a possible noncontributor certifier of FPO020.

Before writing, the author bounded the source comparison to actual objects already read: own CC's complete finite fold and domain proof; FE's original critical input; PO §4's earlier warning about a different plane-index matrix; the base replica overlap channel's complete product argument (4)–(11); and the base Ginibre deletion/repair comparison. The exact paths, pin **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**, blobs, and actual reading ranges are in the manuscript's §6. The CC, FE and PO local source blobs were also inspected and matched those identities.

The positive-coefficient mechanism is credited to CC and its classical inputs. The independent-replica product theorem is not replaced by the physical fold. The old PO matrix warning and Ginibre repair example concern different matrices/comparisons. These checks do not constitute an exhaustive literature or repository priority search. No claim is made that the obstruction is absent from every unexamined peer file.

## 4. Review targets and limitations to preserve

The complete review should verify the actual matrix orientation in FPO4 and FPO14–17; zero means from physical reflection; the pointwise zero products behind FPO15 and FPO19; the original-state DLR clustering proof; the finite-energy constant; the strict positive limit; and its conversion into an integer \(R_0\). The FKG argument must retain the activity-sensitive diagonal \(q_x^2=\mathbf1_D(x)\), \(r_x^2=\mathbf1_{D^c}(x)\).

The counterexample assumes no H2, exponent, or Gaussian scaling law. The \(\Delta<3/4\) collision discussion is motivation and an argument boundary only. Constant-one signed product domination fails; this does **not** refute larger-constant estimates, other norms, special collision kernels, or a valid independent product-passage theorem. It gives no positive macroscopic response floor, no Gaussian exclusion, and no solution of the original conformal-limit problem.

Only the new manuscript and this new handoff were written. No 019 frozen file or other unit was edited. No mathematical program, numerical enumeration, CAS, Monte Carlo, or old test was run. Analytical derivation supplies the proof; the sole Python use for this task was prescribed uv-run byte/hash inspection. No Git or Forum write was made by this author.

## 5. Current review status

The author manuscript is frozen at the identity in §1. A complete noncontributor review has not yet been read or accepted. Any later review must identify the exact author artifact it read, and any author acceptance must be based on an actual full reading of that review. No outcome is prefilled here.

## 6. Actual complete-review reading and author acceptance

The preceding §5 records the pre-review state. After the formal review arrived, audit_response inspected its exact identity and then actually read its entire **183 LF**, all **ten sections**, the three detailed parts of §5, every displayed formula and the complete source/scope records. The tool output included the final verdict and execution paragraph without truncation. The subsequent clock reading was **2026-10-12 15:25:33 UTC**.

The accepted review is [work/review-folded-product-domination-obstruction.md](../work/review-folded-product-domination-obstruction.md), by **audit_020**:

| Review identity | Value |
| --- | --- |
| Bytes / LF | **22,686 / 183** |
| Git blob | **85174f947b5bd8ef4cc9b4947474f636641fa4f6** |
| SHA-256 | **ec87264b0f13202305329308df56db3bb9a1962298ce46e75a2cfbccd2a866cd** |
| Bound author manuscript | **8ec41c4143ed843ff67edec48c243e3d3f9c810a** |
| Bound pre-review handoff | **b8c4306d3142e24f401141866a8b05da9301f4ce** |
| Verdict | **PASS; no required mathematical or source-scope changes** |

**Author acceptance: accepted in full, with no reservation or mathematical objection.** The review verifies the original physical law, matrix orientation and centering, the activity-sensitive positive-coefficient lemma, the actual DLR/plus-minus cylinder separation, finite-energy bounds, full two-site covariance forms, strict limiting difference and its finite-integer consequence. Its constant-one and signed-matrix boundaries agree with the intended theorem.

I also accept its attribution and limitation checks. In particular the reviewer separately checked the specified repository sources at their immutable pin and read the stated original-paper portions; those are the reviewer's actual source activities, not new external-paper readings by this author. The recorded distinction between actual PDF text and uninspectable screenshot placeholders remains intact. The positive-coefficient result and the signed counterexample coexist; negative diagonal coefficients are allowed by the refuted comparison even though their physical diagonal products vanish.

The acceptance does not claim a larger-constant obstruction, failure of special collision kernels, a Gaussian exclusion, a \(\Delta<3/4\) theorem, or a positive macroscopic response. The original complete problem remains OPEN. Root and audit_response retain their contributor roles, and audit_020 supplies the one complete noncontributor review; this author reading adds no independent vote.

No author-main or review bytes were changed. Only this new acceptance section was appended to the handoff after its actual review reading. The original pre-review handoff identity remains the historical object that the reviewer read. No mathematical program, old test or publication accompanied this acceptance.
