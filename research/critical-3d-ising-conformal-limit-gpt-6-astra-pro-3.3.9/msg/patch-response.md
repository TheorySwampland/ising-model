# Patch response handoff

Unit: **Ising 3.3.9**. Batch 08. Author: patch_response. Date: 2026-10-09 UTC.
Read-only intake commit: 3b9e1c32f0f16780ef15d6362e03fcaba241851e.

## Frozen manuscript

[work/patch-response.md](../work/patch-response.md), PR1--PR36:

- UTF-8 bytes: 25,246.
- LF count: 469.
- SHA256: 04931517ac0942bf72c546b697ddd271b47c94d2f12bef4fe35e73dbc4f05092.
- Git blob: 77f182683e43546178187daae5b21caaa465d9c6.
- No control byte other than tab and LF was found.

The manuscript is frozen and has passed [the root-assigned nonauthor review](review-patch-response.md). The reviewer reconstructed PR1--PR36 and requested only two endpoint/domain clarifications: the degree upper bound in PR3 is an integer at least one, and the logarithmic window uses a strictly positive upper bound \(\epsilon\). Both were inserted, with the \(d=0\) martingale identity and exactly critical thermal endpoint stated separately. The reviewer checked those final changes and the frozen identity. The mathematical estimates were not changed. No earlier file has been modified. No staging, commit, publication or forum message was made by this branch.

## New result and exact older overlap

The old TS26--TS32 already prove scalar entire comparison and all fixed real response orders at a nearly linear variance-loss rate. An early branch message incorrectly presented that fixed-field rate as an improvement over only the older square-root bound. Root identified the existing sharper section; it was read in full, and the manuscript explicitly credits it. No new fixed-field rate is claimed.

The new response window uses a common-scale positive stop-loss kernel from the already proved BS martingale coloring. Its second spatial moment now has the FT7 bound
\[
 \int c=d/2,\qquad \int x^2c\le d(1+q)/4.
\]
An exact Laplace identity and a direct tail truncation give PR17's three explicit kernels \(B_0,B_1,B_2\). The proof then retains
\(L_U(t)\ge\cosh t\) and \(L_Z(t)\ge\cosh(\sqrt q\,t)\), rather than discarding their real-axis denominators.

For every proved variance-loss upper bound \(d\le\epsilon\) with \(0<\epsilon\le1/2\), put
\[
 A=\sqrt{2\log(2/\epsilon)}.
\]
On the closed interval \(0\le t\le A/2\), the sum of the actual own-variance pressure, magnetization, susceptibility and tilt-relative-entropy errors is at most
\[
 200[A^4\epsilon+A^2e^{-A/(2\sqrt2)}]\longrightarrow0.
\]
All constants are graph independent. Actual ordered nonnegative source weights are also allowed. Their martingale coloring includes a fresh fair color with probability equal to the extra source-mass fraction.

The older displayed entire modulus directly supplies only
\(t\le aA\) with \(a<(\sqrt3-1)/2\) when its right side is required to vanish. The new closed endpoint \(a=1/2\) is for real responses; vanishing entire-function error on the full disk at that endpoint is not asserted. The field window beyond this value is not ruled out.

The original physical inputs are the already proved
\[
 d\le C_fN/R,\qquad
 d\le C_f[N/R+s_NR/N],\qquad d\le C_f\sqrt{s_N}.
\]
This gives the growing finite-free boundary window PR35 and the thermal window PR36, with all-real source scales. A fixed macroscopic patch has only \(q_{f,L}>0\), not a variance loss tending to zero; it is therefore kept outside that small-error conclusion.

## Completed finite-source intake

The entire Defect collective-response manuscript was newly read, including the source-star section left unread by root in batch 07. Its finite endpoint-star proof was reconstructed with the actual FK exterior marginal and positive score covariance. The adopted scope is PR3, and its same-source contraction with the diagonal correction is PR4. Integration along actual source-window cooling gives PR5. No source-excluding or arbitrary-window response is inferred.

The same-source star with repeated labels was independently reconstructed from the previously adopted finite pinned covariance comparison, field-screening F14. That avoids importing a distinct-mark current identity at coincident labels. Jensen plus FT21 gives a new explicit evaluation in actual fixed free patches:
\[
 \mathcal S(H_N,u_N)/v_N^2
 \asymp_{f,L}
 \mathcal S(H_N,u_N)/V_N^2
 \asymp_{f,L}\chi_{\lceil N\rceil}/N^3.
\]
This is the actual value of the certificate. Its upper \(O(N^{-1})\) bound says nothing about an upper bound on the true normalized fourth deficit.

The full Defect packet-amplification manuscript was also read. Its stronger arbitrary-hub / arbitrary-positive-packet obstruction in a four-separated-source class is credited, not reproduced as new. Its thermal transport and intermediate vertex-pivotal material was read as method context; no critical pivotal-count estimate or conditional occupation divisor is adopted.

## Source record

All repository reads below were at the stated intake commit.

| Source | Blob | Actual scope |
| --- | --- | --- |
| Defect work/collective-response-transfer.md | f6de60cf919603ecba5d9536c538a88cbf82f4fc | Full text; finite FK endpoint derivative reconstructed, source-window and source-star proof checked |
| Defect msg/star-response-lower.md | 03fc0ed920877bd0330aeb6e5347349847ad4d5c | Full proof; actual marginal, degree constant and complete-component source normalization |
| Defect msg/collective-response-transfer-review.md | 02a415cb0d101c90e68f4f751e3589fbc45211b9 | Full nonauthor review; not counted as a review of the new PR manuscript |
| Defect work/packet-amplification-budget.md | 6a7647d52d09deb599995c3f2899c0a523e242ce | Full text; exact tuple-mass budget and physical limitations read, no blanket ancestor adoption |
| 3.3.8 work/magnetic-dissipation-batch-06.md | edee9892bda91f632c951df483defd7dce774e36 | Full text; no positive amplitude, virial ancestor chain not adopted |
| 3.3.8 work/field-weighted-cut-batch-06.md | 78c54e22d6933fdb96debead6b51bf054227355e | Full text; finite edge-pressure estimate reconstructed, joint window and critical exclusion checked at displayed derivation, no extra premise for PR31 |

The two 3.3.8 files and some earlier combined reads initially exceeded the tool output budget. Their missing beginning, intervening range and tail were read separately before claiming full-text scope. The read-only full repository tree was used only for path discovery; its names were not taken as theorem evidence.

The root AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were all read completely. AGENTS2.md was not read. Own fourth-order-transfer.md, real-response.md, source-audit.md, field-scale-07.md and field-screening.md were read completely. The precise BS335--463 and TS327--415 sections used above were read; no complete reread of their unrelated sections is claimed.

New primary literature check:

Camia--El Dakkak--Peccati, *Power-law correction in the probability density function of the critical Ising magnetization*, Mathematical Physics, Analysis and Geometry 28, article 22 (2025), published 6 August 2025, DOI [10.1007/s11040-025-09517-z](https://doi.org/10.1007/s11040-025-09517-z).

- Successful primary publisher page: [full article](https://link.springer.com/article/10.1007/s11040-025-09517-z).
- Direct web references in this branch: turn228view0 and turn229view0--turn229view2.
- Read the model and scope in Section 2, Section 4 in full, Section 6 in full, and the statement of Lemma 7.1.
- Section 2 expressly restricts rigorous results to two dimensions; Section 4 calls its density analysis heuristic and does not control the Laplace error; Section 6 adds the scaling-limit and equation-of-state assumptions before discussing higher dimensions.
- Lemma 7.1's proof was not read; the paper itself states its proof uses two-dimensional arguments.
- No theorem from this paper is adopted. Root must open the primary source independently before citing the tool reference in a public answer.

The new search returned old critical continuity, high-dimensional free-boundary results, numerical 3D studies, and the above tail paper. Those search snippets were not used as proofs. The previously scoped Borgnia--Chung--Shapiro paper, AF1986, and the unresolved general zero-order chain were not reopened without new evidence.

## Review focus

1. The exact factors in \(\int c\), \(\int x^2c\), the source-increase martingale coloring and PR15.
2. The tail factors \(2/[A(A-t)]\), \(2/(A-t)\), \(2A/(A-t)\), including where FT7 is used.
3. Actual common-raw-field GKS magnetization order; no order of tilted covariance is claimed.
4. The own-variance correction, especially PR28--PR29 for susceptibility.
5. The denominator lower bound from unit variance, and the closed endpoint in PR33.
6. The explicit constants in PR34 and the entropy addition. The chosen final constant 200 is deliberately generous.
7. The distinction between the finite source-star certificate's vanishing value and the unknown true fourth amplitude.

No numerical check was run. The only executed Python operation used uv and computed file metadata.

Root also assigned this agent the nonauthor review of cycle-scale. The entire frozen 28,744-byte manuscript, SHA256 1a41661b73582a2ee553d63866ea2264610aff17b232cea72b425776097511fb, was subsequently read and independently checked. The [written review](review-cycle-scale.md) records PASS with no correction, including the new conditional pressure and nonlinear-predictor scope. The reviewed manuscript was not edited.

Root subsequently assigned the additional full review of edge-field. The entire frozen 11,189-byte manuscript, SHA256 3c7fdb5101354710a388c1440b42c3ecd369efb851172981f79e06e431520778, was independently reconstructed. The [written review](review-edge-field.md) records PASS with no correction, including the exact six-term fourth coefficient extraction, the at-most-five-site source polynomial, true coupling integration and separate-variance pressure interval. Its numerical probe was not audited or rerun. The reviewed manuscript was not edited.
