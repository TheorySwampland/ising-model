# Complete independent review: original-plane fine entropy at a polynomial record cutoff

Ising 3.3.1. Reviewer: `/root`. Author: `/root/peer_audit_a`. Date: 2026-10-12 UTC.

**Verdict: PASS for the frozen PS-v1 manuscript, PS1–PS17 and all unnumbered text, at its stated original-law and selected-radius scope. No mandatory revision or mathematical repair is required.** The new deduction pays an absolute \(O_L(R^{-1})\) spatial truncation error for the original unnormalized fine-count KL and, using the already reviewed IC estimate, the same error for the capped numerator. It does not pay the retained fine-count KL itself or any original O1–O5 obligation.

## 1. Exact object and noncontributor boundary

The entire manuscript was personally read at LF1–145 and146–256; the entire author source ledger at1–205 and206–381; and the entire author freeze at1–112. No conclusion is based only on an abstract, progress message or source-list search. The formal handoff identities and the subsequently recomputed identities agree:

| Frozen author object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `original-plane-fine-entropy-polynomial-localization.md` | 17606 / 256 | `304d34345ce2a1588d58b0a7cba81fd1d790eebe692dacc3bbc6e16da9ad949d` | `f78064534a6ce561d76f6c7c124a8ac4e7c76c71` |
| `author-source-ledger.json` | 23177 / 381 | `b61c7216fa1a0a325ac6e83f06025433f4ba000a549eb777a70ed8c47dae331e` | `83ba5d0cd98ae5b82272652bb2e419ef7770b110` |
| `author-freeze.json` | 5432 / 112 | `d6fd4a486d94cc6cf4d0f0d1e0741a77b112a1cc6d451ef7aeaf174a948433d7` | `da36eacfec0257ac223ad36ba0f870bedc7466b0` |

All three are in `/workspace/scratch/feb981e0eb0a/peer_a_plane_spatial_localization/`. The first author freeze is 2026-10-12T14:33:53.806795+00:00. Root assigned the original challenger and received author-origin progress descriptions; it did not supply a new PS formula, parameter, proof step or repair. Review began only after the complete frozen handoff. The author's prior authorship of RL and IC, b's old RL review, and c's IC review are disclosed inputs, not independent votes for this successor. Root's prior complete reception of IC is also not an independent IC vote.

## 2. Original experiment, submeasure and target: PS1–PS4

HE1–HE3 and CB1–CB2 fix the prescribed critical free zero-field cubic model, the opposite smooth nonnegative bulk profiles, the selected radii and the finite observing patch with fixed integer \(L\ge8\). The sufficiently large radius condition ensures nonzero sampled source arrays. Positivity of the two-point function and the original source normalization give \(C_{uv}>0\). The reference source is the original ordered plane pair, including its diagonal marked-root sector.

The two full integer currents have boundaries \((\{a,b\},\varnothing)\). The component is the positive support of their sum, so attached vacuum paths, positive even occupations and the full zero edge boundary remain. The plane root law is not a count law on a deleted or restarted graph. Under it the marked component meets the plane even for coincident marks, giving the probability alphabet \(1\le k\le K_\Pi\). Bulk zero contact is omitted only from the numerator. The dense test is the original induced-support condition inherited from RL/IC. Thus \(m=\sum_k\mu_k\le1\) has precisely the meaning needed later.

PS3 is the original weighted within-bin conditional KL. Its weights are the actual submeasure bin masses. The conditional probabilities used inside logarithms do not renormalize the whole numerator or change \(q\). Every count and the complete overflow bin remain. The fresh complete reading of CB confirms that the branch condition is the stipulated \(\delta_R\to0\), with \(J_R\to\infty\), and that \(\mathcal R(\mu)=o(J_R)\) is still the unpaid sufficient fine-count target. No such branch is constructed by PS.

The events in PS4 retain the full component. \(F_N\) is containment, not intersection with a box. The cap covers all induced internal edges of both currents. All exterior incident counts are zero because the component is complete. For fixed \(N\), ordered endpoint choices, support choices and capped internal count choices are finite; untouched exterior currents retain their original weights. This observation does not identify the resulting probabilities with a fresh free-box model.

## 3. Spatial input and exact source mixture: PS5 and PS9–PS11

The operative source is the first assertion of [PVC (35)](https://github.com/TheorySwampland/ising-model/blob/fd30ff03533c09904cedccfe17214e983ef4e95e/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md), not merely its second count-TV assertion. The complete spatial supplement (31)–(36), its adjoining context and the original current/source definitions were personally read. Its [complete matching review section](https://github.com/TheorySwampland/ising-model/blob/fd30ff03533c09904cedccfe17214e983ef4e95e/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md) was also read. It explicitly retains the full sourced-plus-vacuum component and a constant uniform in the selected radius, both opposite-block endpoints and the integer dilation. The displayed historical reviewer name does not make that reviewer's primary readings this reviewer's own.

PVC (32) has exactly the finite free screen used in PS10: the left side is \(G_H(a,b)\) times the original escape probability, and the right side is twice the sum over six reflected faces, with infinite-state covariances. The fixed-scale finite-coordinate passage in PVC (33) keeps each actual source denominator; finite edge-count tightness and convergence give the original escape event. This event is a finite cylinder because the source lies inside the screened box and a path can be stopped at its first visit to the external boundary.

At the selected radii, PVC (34) combines its sliding/MMS and selected susceptibility inputs, while the cross-source denominator is bounded below by the selected \(h_j\). Its result is \(P^{ab,0}(F_{\lceil RT\rceil}^{c})\le\eta_T\), uniformly in the endpoints, with \(\eta_T=\min(1,C_{\rm scr}/T)\). PS uses this already proved estimate without extending it to all radii or assuming a critical power law.

The cancellation in PS10 is correct. Solving the screen for the probability and then multiplying by \(u_R(a)v_R(b)G_H(a,b)/C_{uv,H}\) cancels exactly the one displayed \(G_H(a,b)\), leaving the actual \(C_{uv,H}\). It cancels neither a second source factor nor a plane variance. At fixed \(R,T\), the endpoint set is finite and \(C_{uv,H}\to C_{uv}>0\); the mixture therefore passes to the original state. Averaging the already passed endpoint bound gives the same PS11 directly. Containment monotonicity for \(N\ge\lceil RT\rceil\) has the stated direction. Further restriction by positive contact and the dense event only decreases the failure mass.

## 4. Reference floor and spatial information cost: PS6, PS12–PS14

The complete frozen RL main and its complete old review were read. RL3–RL6 give a strictly positive atom for every count by a diagonal marked plane tree. The tree uses count two in one current, zero in the other and zero on the complete boundary. The exterior factor is \(Z_{H\setminus S}^2/Z_H^2\), in the normalized spin-partition convention, with no extra \(2^{|S|}\). The at most \(6|S|\) touching edges give the squared exponential factor \(e^{-12\beta|S|}\). Hence the adopted \(q_k\ge V_p^{-1}e^{-c_{\rm ref}k}\) is valid also for \(k=1\), and \(K_\Pi\le V_p\le K_\Pi^2\). For \(k\in B\), \(q_k\le q_B\le1\), so PS12 gives

\[
0\le\log(q_B/q_k)\le c_{\rm ref}K_\Pi+\log V_p=A_{R,L}=O_L(R^2).
\]

The use of thin plane records for this floor is permitted because the denominator reference remains unconditioned. The dense bulk condition does not restrict those denominator records.

For the decomposition \(\mu=\mu_N^{\rm sp}+\nu_N\), direct expansion of the three within-bin logarithms gives PS13 with the minus sign in front of \(\mathcal I_N\). Within a positive bin, the mixed count law is the convex combination of its successful and failed conditional laws. Summing their relative entropies to this mixed law gives a nonnegative weighted information. Under the probability obtained solely for this algebra by dividing by \(m\), it is \(mI(1_{F_N};M\mid B)\). Concavity of binary entropy gives \(\mathcal I_N\le m h(\varepsilon_N/m)\). Meanwhile the conditional log term of \(\nu_N\) is nonpositive, giving \(0\le\mathcal R(\nu_N)\le A_{R,L}\varepsilon_N\). The manuscript does not claim monotonicity of fine entropy under arbitrary restrictions.

The absolute versus relative failure mass is decisive and correctly distinguished. PS11 gives only \(\varepsilon_N\le\min(m,\eta_T)\). For a fixed \(0<\varepsilon<m\le1\), differentiating the displayed elementary expression for \(m h(\varepsilon/m)\) gives \(\log(m/(m-\varepsilon))\ge0\). Its maximum over admissible \(m\le1\) is therefore \(h(\varepsilon)\). Continuity covers \(\varepsilon=m>0\); the stated zero conventions cover \(m=0\) and \(\varepsilon=0\). When \(\eta_T\le1/2\), monotonicity of \(h\) gives \(\mathcal I_N\le h(\eta_T)\). Substitution into the exact identity proves both sides of PS6. No unjustified \(\varepsilon_N\le m\eta_T\) was used.

## 5. Polynomial scale and retained cap law: PS7–PS8

For \(T_R=\lceil\max(8,R^3)\rceil\) and \(N_R=\lceil RT_R\rceil\), the spatial failure bound is at most \(C_{\rm scr}R^{-3}\) for all sufficiently large selected radii. Multiplication by \(A_{R,L}\le C_LR^2\) pays \(C_L/R\). The binary entropy term is \(O(R^{-3}\log R)\), by \(h(t)\le t\log(1/t)+t\) and monotonicity at the given upper bound. If the screen constant is zero, the error is zero under the same endpoint convention. These estimates prove the first PS8 bound and \(N_R\asymp R^4\); the plane multiplier \(L\) has stayed fixed.

The second PS8 bound uses exactly IC6. Root had already personally read all seven IC author/review/acceptance objects and separately recorded adoption before this review. The reused IC estimate is uniform over every \(N\ge\max(2,\lceil R\rceil)\) and bounds the absolute difference between the original spatially restricted and actually capped bulk numerator entropies by \(C_LR^2e^{-R\log R/4}\). \(N_R\) meets that threshold. The triangle inequality therefore proves the asserted combined bound. The rapidly increasing number of available records is not inserted into a union bound here; that cost is already covered by IC's uniform estimate. This does not substitute the plane-source cap kernel for the actual bulk cap.

## 6. Exact remaining likelihood and limits: PS15–PS17

For a fixed finite connected support, the original bulk and plane component probabilities have the respective internal activities divided by their own \(C_{uv,H}\) and \(V_{p,H}\), times the common exterior double-vacuum ratio. This is the adopted RL9/IC11 factorization. With all source weights retained, the first law divided by the second gives \(V_pA_{uv}(S)/(C_{uv}A_p(S))\) after the fixed-support passage. The denominator activity is positive on connected plane-contact supports by the diagonal even-tree contribution. Zero bulk activities contribute zero. No infinite partition functions are divided.

Restricting that density by \(1_{\mathsf D}1_{\{S\subset\Lambda_N\}}\) and conditioning under the original \(Q_p\) on \(M=k\) proves the first line of PS16. Since the resulting conditional density is \(\mu_N^{\rm sp}(k)/q_k\), the ratio of its count and bin versions equals the within-bin RN derivative. The last line of PS16 is exactly \(\mathcal R(\mu_N^{\rm sp})\), with all zero conventions and overflow intact. These are representations under the old reference; they do not define a newly conditioned reference law.

At each fixed \(L\), PS8 gives an absolute \(o(1)\) discrepancy between all three quantities in PS17. Dividing those discrepancies by \(J_R\to\infty\) proves both equivalences. No bound on any retained entropy follows from that equivalence alone. In particular no estimate for the within-bin variation of \(A_{uv}/A_p\) has been supplied.

All outer-box passages occur at fixed finite \(R,L,T,N\) and cap. Only inside the constructed original state are the deterministic polynomial cutoff and the selected-radius limit used; \(L\to\infty\) is last. PS does not assert all-real-radius uniformity, an outer-box threshold uniform in \(R\), an \(L(R)\) observing plane, finite-volume entropy convergence, or a way to evaluate the remaining exterior weights by restarting the model in the record box.

## 7. Reading, overlap and final disposition

The separate source ledger gives all identities and actual ranges. Freshly read in full were C, CB, SM, RG, RL and the old RL review, totaling six source bodies. Five further source bodies were read only in explicit operative ranges: PVC, its matching review section, HE, CC and PL. The total is 2690 distinct fresh source LF, excluding the30-LF repository guide. The nine repository source bodies were independently fetched at fixed `fd30ff03533c09904cedccfe17214e983ef4e95e`; each full UTF-8 body matches its saved source bytes. Full retrieval is not full reading. The IC main and complete review are retained actual earlier personal readings, as explicitly bound in root's adoption; no c ancestor reading is inherited.

SM confirms the common-hit restriction on local source movement. RG distinguishes the half-record sign obstruction from the unsolved endpoint-aggregated and entropy questions. The inspected CC ranges concern the physical spin-plane conditional covariance and its monomials. The inspected PL ranges concern fixed microscopic-range spin polynomials, actual variance and the same-mesh M0 premise. No such source identifies the global current count logarithm with its observable class. These bounded scope comparisons justify PS's exclusions without a claim to have checked every repository result or every primary ancestor.

PVC's screen and spatial tail, RL's atom floor and mixture identity, and IC's cap estimate remain explicitly credited old inputs. The PS increment is the same-reference quantitative spatial error and explicit polynomial record scale. There are zero unresolved findings, zero required revisions and zero reviewer-supplied repairs. This review supplies one complete independent PS vote only. It supplies no independent ancestor votes and no original-goal closure. The author must receive the complete frozen report and ledger before any later acceptance record is written.

Only read-only GitHub retrieval and self-authored text/JSON/hash bookkeeping through `uv run --offline python` were used. No mathematical program, enumeration, simulation, CAS, numerical checker or received mathematical helper was executed. The author objects, peer and shared files, canonical own files, earlier freezes and Forum remain unchanged by this review.
