# Complete nonauthor review: absolute-clock and spatial reductions

Ising 3.3.4; reviewer /root/audit_response. **Final verdict: PASS-v2, one required v1 scope correction resolved, zero unresolved mandatory issues.** This is a separate complete review of the early-clock checkpoint, not a second vote for LC or a new vote for FW, RM, FD, CR, OQ, GN or RUI. No author or repository file was modified by the reviewer.

## 1. Subject, role and version boundary

The initial checkpoint is lc-early-clock-checkpoint.md, 9886 B /119 LF /0 CR, blob80a7f049a2208eabfc4e26345089df495e0368ba, SHAcfae7fce60bb85bb46ace7aa100853e54500b722f3670ee3b0e1c781d83083a9. I read its whole body and complete identities companion before reconstructing the reductions. Native formed the checkpoint; I did not receive or contribute its proof before that fixed object. Root assigned this nonauthor review. My earlier complete LC/RUI reviews remain prior roles, not new author contributions or additional ancestor votes.

One mandatory version correction was required in §1: the all-index bound for the padded alive density must use \(L_k\le1_A\min\{\xi,\mathcal R_{k\wedge\nu}\}\), or explicitly restrict the unstopped expression to live \(k<\nu\). As written, the checkpoint repeated LC-v1's unstopped density after the alive density was frozen. I reported this exact issue, independently of the already finalized LC-v2 review. Every use below is at a live prefix, so this correction changes no estimate. The original object and identity remain intact.

The author separately froze lc-early-clock-checkpoint-v2.md, **9893 B /119 LF /0 CR**, blob **19ae662b534d12691710d31cb417f699c62dde91**, SHA256 **c12fd9cf4f949ff9659e144e7a65b417e1764d305d16a5c8280087012e312871**. I read its entire body, the complete 44-LF revision record and 108-LF identity record. The only change is the stopped index at byte offset1670, adding7 UTF8 bytes; independent forward and reverse checks restore both exact versions. The original identity JSON is retained as its exact UTF8 and parsed structure. The pending author-stage wording is historical; this separate review supplies PASS-v2. One correction gives one continuing checkpoint review, not two version votes.

## 2. Same actual loss, source law and permissible scores

The original law \(P\) has the original ordered pair priors and currents \((ab,\varnothing)\); the proper complete law \(Q=N_1/c\) retains four physical marks and currents \((abxy,\varnothing)\). Both use the original nominal NS rule, pre-target-separation stop \(T\), and the same allowed CR observation \(\nu\le T\). The alive density starts from \(1_A\xi\), has integrable initial mass at most \(c=3-2\delta\), decreases by the actual answer multiplier, and is padded after \(\nu\).

For \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\), the nonnegative sum telescopes to at most \(1_A\xi\). The conditional mean is \(1_{\{k<\nu\}}L_k\operatorname{TV}(p_k,q_k)\). This compensation identity can be used for a predictable score; the displayed upper reductions for arbitrary measurable full-record \(0\le b_k\le1\) instead discard that score pathwise. They never transfer a future completion function from \(P\) to \(Q\).

In the GN application \(b\) retains its actual tests, target-ball mask and auxiliary sourced-plus-vacuum disconnection probability. The actual shifted residual second source \(S_2\) is not reset to the auxiliary vacuum source. All source denominators, conditional interior partition factors and the exterior distribution remain. The initial event \(A\) is already in \(L_0\); no conditioning by its mass occurs.

The reviewed FW theorem concerns precisely the same finite common-disagreement measure \(\mathfrak D_A\). For a deterministic integer \(m\), compensation and monotonicity in the initial mask give
\[
E_P\sum_{k<m}d_k=\mathfrak D_A\{k<m\}
\le\mathfrak D_{\rm all}\{k<m\}=o(1)
\]
on its stated H/IP-H collapse family. This is not a pathwise equality of \(d_k\) with its conditional mean and not an assertion on an arbitrary scale family.

## 3. Fixed absolute Gaussian clock

Fix \(h>0\), \(M\ge1\), \(0<r<1/4\), and the exact FW sector \(E_{M,r,R}\) retaining all four compact, pairwise separated physical marks. Choose the integer \(N>h/a_M\), with \(a_M=\exp[-3(M+1)^2/2]\), before taking any collapse limit. This \(N\) is allowed to depend on the already fixed \(h,M\); it remains finite.

For a live \(k\ge N\), the first \(N\) earlier queries have occurred. The original nominal-charge induction puts every one of their endpoints at graph distance at most \(N\) from a generating root. Both roots lie in \(\{|z|_\infty\le MR\}\). When \(R\ge N\), every earlier origin therefore has Euclidean square norm at most \(3(M+1)^2R^2\) and Gaussian weight at least \(a_M\). Hence
\[
\mathcal A_k\ge\mathcal A_N\ge Na_M>h.
\]
It follows that a contribution with \(\mathcal A_k\le h\) on \(E_{M,r,R}\) can only have \(k<N\). Stopped records require no invented queries: every term has \(k<\nu\), so the preceding indices are genuine allowed queries.

Off that sector, the entire actual loss is bounded once by its initial mass. Thus
\[
E_P\sum_kd_kb_k1_{\{\mathcal A_k\le h\}}
\le \mathfrak D_{\rm all}\{k<N\}
+E_P[\xi1_{E_{M,r,R}^{\,c}}]
=\mathfrak D_{\rm all}\{k<N\}+\Gamma_R(E_{M,r,R}^{\,c}).
\]
The bound is uniform over all permitted \(b\) and all initial \(A\). Repeated physical marks and near pairs are paid by the second term, not discarded as a null event.

FW5 supplies \(C_H[e^{-c_0M^2}+(r+R^{-1})^{3/2}]\). Take the same FW-qualified collapse limit \(R\to\infty\), \(\delta_R\to0\) with \(h,M,r,N\) fixed. FW24 then removes the first term. Only afterward take \(M\to\infty\) and \(r\downarrow0\). The possible enormous size of the fixed \(N\) is harmless for that order; it supplies no useful uniform growing-window rate.

FW27 permits a slow diagonal \(m_R\le\sqrt R\). On any additionally available single RUI family, \(\lambda_R\ge R^{3/2}/A_0\), so this chosen \(m_R/\lambda_R\le A_0/R\to0\). This shows a limitation of that supplied diagonal choice, not the impossibility of a faster choice or the existence of the intersection of the two families. It cannot replace fixed absolute \(h\) by \(L\lambda_R\).

## 4. First spatial exit and the exact finite measure

At a live prefix the next origin is already determined by the original marks, nominal sources, revealed history and fixed query order. Thus
\[
\sigma_M=\inf\{k<\nu:|z_k|_\infty>MR\}
\]
is a pre-answer stopping index, with infinity for no hit. It need not be translated into a complete-root event to be measurable.

Pathwise, all losses from the first exit onward have sum at most \(1_{\{\sigma_M<\nu\}}L_{\sigma_M}\). On each disjoint finite hit cylinder \(\{\sigma_M=k<\nu\}\), the corrected bound is the live inequality \(L_k\le1_A\mathcal R_k\). The exact stopped density gives
\[
E_P[1_{\{\sigma_M=k<\nu\}}L_k]
\le c_RQ_R(A\cap\{\sigma_M=k<\nu\}).
\]
Tonelli over finite indices, followed by dropping \(A\), proves the claimed \(c_RQ_R(\sigma_M<\nu)\). This uses neither a finite mean lifetime nor a source-moment estimate at exit. It does not identify the later \(P\)-record with a later \(Q\)-record.

OQ's actual origin containment places that exiting origin in \(K_a\cup K_b\) of the original complete integer-current union. Thus the event is included in the complete labeled-component escape event used by RM18. The relation is event containment, not equality or a redefinition of the queried kernel. RM18 is a bound on the finite measure \(\bar N=c_RQ_R\); its mass normalization cancels precisely the preceding \(c_R\).

For \(M\ge4\) and \(R\ge R_0\), RM18 yields
\[
E_P\sum_{k\ge\sigma_M}d_kb_k
\le 6C_{\rm CT}/M+2\delta_R.
\]
Here RM's deficit is \(3-c_R\), twice this unit's \((3-c_R)/2\). The author intentionally adopts RM18's reviewed weaker collision allowance; the factor \(2\) is correct, with no extra \(c_R\). The CT/PCC spatial theorem is a separate inherited input. Weighted mass moments alone do not bound a first very distant visit.

At \(\sigma_M=\infty\) the exit part is zero. At \(\sigma_M=0\) all losses enter it; no root compactness was silently assumed. The bound has a nonvanishing \(2\delta_R\) remainder at fixed deficit. On an actual collapse family, take its limit at fixed \(M\), then \(M\to\infty\); no unqualified spatial tightness statement is added.

## 5. Susceptibility-scale horizon and the strict floor

For \(k<\sigma_M\) and \(k<\nu\), every earlier origin has weight at least \(\exp(-3M^2/2)\). Therefore \(\mathcal A_k\ge k\exp(-3M^2/2)\). The implication with \(\mathcal A_k\le L\lambda_R\) gives
\[
k\le e^{3M^2/2}L\lambda_R
<\lfloor e^{3M^2/2}L\lambda_R\rfloor+1=N_R(M,L).
\]
The final strict inequality holds also when the real bound is exactly an integer. Splitting the nonnegative sum into \(k<\sigma_M\) and \(k\ge\sigma_M\) proves the stated spatial reduction, with the same bounded score and early mask in the first term. It covers real \(L>0\), \(M\ge4\), \(R\ge R_0\). Equality at the clock threshold remains early.

For fixed \(M,L\) this is a growing, order-\(\lambda_R\) horizon. Inserting \(N_R(M,L)\) into FW23 or FW24 would interchange the fixed-window limit with a growing window and use uncontrolled constants and an unquantified mixing modulus. The manuscript expressly does not do so. No positive source-normalizer lower bound follows from a clock cap.

For the auxiliary index-tail check, \(N\) is a positive deterministic integer. If a live index \(k\ge N\) exists, the first such index is \(N<\nu\). The same stopped-density argument gives the bound by \(c_RQ_R(T>N)\). Original OQ root incidence gives \(T\le6U\) in extended nonnegative counts, with \(U=|K_a|+|K_b|\) and coincident roots counted twice. The event implies \(U>N/6\), which is contained in the weak-threshold event used by RM23. Consequently, for \(R\ge R_0\) and \(N/(6\lambda_R)\ge16\),
\[
E_P\sum_{k\ge N}d_kb_k
\le2\delta_R+C_*\bigl(N/(6\lambda_R)\bigr)^{-1/2}.
\]
Infinite \(U\) is permitted, and no moment of \(U\) was assumed. This pays large normalized indices on a collapse family, not the small normalized-index region relevant to the remaining early mean.

## 6. Source qualification, actual limits and remaining claim

I freshly read all 366 LF of FW-v2 and all 183 LF of its complete P39 review. The review adopts only qualitative three-dimensional fixed-window pair-current mixing from the posted Panis v2, including its explicitly checked finite-box constant correction. That primary qualification is inherited exactly. I did not newly open or audit Panis, adopt a growing-window rate, or inherit the peer reviewer's primary-reading history. No journal-publication verification is claimed.

FW's finite allocation/window comparison first passes at fixed sources and windows to actual free critical laws. Full Gaussian sums are restored at each fixed real \(R\), before fixed-window collapse limits. RM's proper-\(Q\) escape/count bounds retain their own fixed-source positive-witness and source-mixture passage. The new threshold masks here are evaluated directly in those constructed laws; no discontinuous first-exit event is passed through bare local weak convergence. The nonnegative loss and its integrable initial majorant justify all sums.

I freshly reread RM155–267 and its review60–126 for the precise escape/count normalization, \(R_0\), full-root and fixed-\(R\) limit domains. The unchanged complete bodies were already personally read. The LC-v2 main and my final LC review, FD/CR/OQ, GN/CE and RUI with its final review are retained at their separate exact personal reading scopes. Their authorship and prior votes are not transferred. The source companion preserves the checkpoint's original records and roles separately from my actual reading.

The only accepted new content is the two original-loss reductions and the stated index-tail consequence, under their explicit contracts. The inverse source and exterior factors in the genuine growing-horizon first term remain. GN's restoration factor \(d_k^{\rm restore}\) is not the actual decrease \(d_k\); after removing its mismatch factor one cannot multiply an unpaid inverse-source occupation by the old total-loss budget. RUI square UI does not supply this missing comparison.

This is not a critical-model counterexample, a general impossibility theorem, an amplitude lower bound, or a resolution of the original conformal-limit problem. Same-family intersections remain unproved. Mathematical programs, received-helper execution, repository writes and remote reads are zero; only new scratch review text and own UV metadata are used. There was no failed tool operation or truncated mathematical source display in this checkpoint review. A combined review readback exceeded the outer output cap in part of the new metadata ledger; its source rows were then displayed separately. The same prefreeze readback caught and restored a missing plus sign in my review's displayed sector split; the author formula was already correct. The one required author scope correction and its complete reversible history are recorded; no earlier LC execution event is misattributed to this separate task.
