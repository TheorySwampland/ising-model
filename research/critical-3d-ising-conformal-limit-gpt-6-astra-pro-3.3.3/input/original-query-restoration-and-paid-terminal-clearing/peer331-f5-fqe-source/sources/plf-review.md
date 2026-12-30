# Complete independent review of PLF-v1: original plane-leaf flux and bounded source costs

Reviewer: `/root/peer_audit_b`. Sole new author: `/root/peer_audit_a`. Unit: Ising 3.3.1. Date: 2026-10-12 UTC.

**Verdict: PASS within the exact frozen manuscript's stated scope. Mandatory revisions, optional revisions, blockers, unresolved objections, reviewer repairs and author revisions are all zero.** This is a complete review of PLF1–PLF21 and every unnumbered assertion, including the source and limit restrictions. The result pays the specified original occupied-leaf record cost and its separately defined elementary count-source correction. It does not pay the retained conditional geometry, establish a useful leaf-incidence coverage estimate, bound PS16, prove positive physical response or close any original O1–O5 obligation.

## 1. Exact object, handoff and noncontributor role

The author's freeze is `2026-10-12T16:25:21.053523+00:00`. My first authorized PLF identity access occurred after my separate QEC author freeze and handoff, at the recorded 16:33:43 UTC entry. The initial and final checks bind all four author objects below; they are in `/workspace/scratch/feb981e0eb0a/peer_a_plane_leaf_flux/`.

| Author object | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| `original-plane-leaf-flux-and-bounded-source-cost.md` | 21928 / 297 | `b4e09d87e28d1e5aa520dccdc83cac73dc0c06c286c1d8f47f67b8791421d28d` | `74e4954bdf099197e0de85c902b481380e162a2e` |
| `author-source-ledger.json` | 44181 / 934 | `909dbdd7ecb68fe9677a1096963cc5490f78e367e5b8e3c5cf79a6d46ca9079b` | `42df5db2dec7af8d16d9a88e4f5fec06ba355273` |
| `author-freeze.json` | 6361 / 131 | `bc159f3e05838bc6058bc679de754c62ed0e7b3ef9a0a2221d1d996cba4ae4cb` | `43be887f45850569bda2833b839acd17487921d9` |
| `remote-source-verification.json` | 17829 / 360 | `43a6f53d2d4814a518ca5c6f5db42b1039a248a89a7a9afe0528bb35403d6142` | `5f02dfb71ccd20aaddd4eafbdc6230dd52614541` |

All four were personally read in full, totaling 1722 LF. The main was first read through its complete 297 LF, and then read completely again after the direct-source checks. The raw 934-LF author ledger was read separately, beyond an earlier parsed-row inspection. The 360-LF remote verification and 131-LF freeze were also fully read. The two additional author guard files were byte-checked and copied as metadata; I do not claim a full semantic reading of those auxiliary guard bodies.

I supplied no PLF formula, parameter, proof step, proposed repair or extension before this review, and gave the author no mathematical repair during it. Root specified the review scope and the original challenger only. The author's old RL/IC/PS authorship and SV review remain disclosed old-input roles. I previously independently reviewed RL and have separate author/reviewer roles in the original-pool work, including authorship of QEC. Those roles create no new PLF vote. The contemplated reciprocal assignment of QEC to a is not evidence for either manuscript's correctness. This review is one new noncontributor PLF review only, with no new certification of its ancestors.

## 2. Original experiment, support refinement and numerator: PLF1–PLF2

The adopted [PS](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/original-plane-fine-entropy-polynomial-localization.md) and [SV](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ordinary-spin-potentials-on-the-actual-current-support.md) contracts use the prescribed critical free cubic state at a fixed original selected integer radius, fixed integer plane multiplier L at least 8, and fixed opposite nonnegative smooth bulk profiles. Those profiles have no support on the plane. Thus the important vanishing `u_R(z)=v_R(z)=0` for every inserted plane site is a real source hypothesis, not an assumed property of a general finite-graph source. The proof does not extend its bulk identity to sources with plane mass.

Under the original bulk law the ordered endpoint weight is `u_R(a)v_R(b)G(a,b)/C_uv`; the following independent full currents have boundaries `a triangle b` and empty. The plane experiment keeps all ordered pairs from its original p, its own V_p and every diagonal marked root. The source marks are summed when defining the refined atom, not resampled from that atom. No source-hit conditioning is added to either experiment.

The set S is the complete positive-total-current component of the marked root. Its refinement F records precisely the edges with positive total integer occupation. Every edge in the induced graph on S but outside F has both counts zero, and all crossing edges have both counts zero. The second current remains a true vacuum current. In particular F is connected but may omit induced edges; the dense test still uses the induced graph on S. These distinctions agree with SV2–6 and the personally rechecked LB2–3 and LB20–21a definitions.

PLF1 restricts only the bulk numerator by positive plane contact, the original dense test and complete containment in the record box. Its mass m_N is at most one and is never divided out. The plane count q remains the probability from the entire original plane experiment; the original positive-count alphabet and all compact and overflow bins remain. RL's every-count reference floor and PS's zero conventions justify the positive reference masses used in the final entropy. Even apart from full-component finiteness, all rates in this finite-cutoff proof are zero off a finite family, so no unproved exhaustion of a reference law is needed for those expectations.

For PLF2, multiplying a conditional sourced-current law by the physical endpoint weight cancels its G_H(a,b) exactly once. This leaves `A_uv(F)/C_uv,H`, with two vacuum partition denominators. A complete component makes both exterior currents arbitrary vacuum currents on H minus S. Its probability therefore contains exactly `Z_(H minus S)^2/Z_H^2`. The plane version has the same exterior factor and its separate V_p,H. This is [LM1–2](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/component-likelihood-low-moment-budget.md) and SV6 at the refined positive-edge level. The normalized spin partition equals the vacuum-current partition, so no power of two is omitted. Neither normalizer is replaced by the other.

## 3. All leaf parities, ordered marks and row sums: PLF3–PLF5

An inserted z is outside S, lies in the same fixed plane patch and is adjacent to w in S's plane contact. The child positive graph contains only the additional occupied edge wz. Any other induced edges from z to S are fixed to zero. Thus z is a positive-edge leaf even when it has several induced neighbors. Deleting this edge preserves the old positive graph exactly, rather than conditioning an induced support to be a tree.

At a leaf, parity completely determines the parity of each incident current. If no endpoint mark or both repeated marks are at z, the two edge counts are even and cannot both be zero. Summing every such pair gives `cosh(beta)^2−1=sinh(beta)^2=h^2`. If precisely one mark is at z, the first edge count is odd and the vacuum edge count even; the sum is `sinh(beta)cosh(beta)=h^2 r`. Removing the edge transports that one parity bit to w. A repeated z,z mark has empty boundary and becomes the marked w,w root. This proves all three PLF3 identities, including the singleton-parent case. It is the old [CS9](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/connected-support-separator-obstruction.md) bridge factor on the new exact occupied-edge refinement, and the manuscript correctly credits that ancestry.

The bulk source has no coefficient at z, so only old marks contribute to the child A_uv. For A_p, old ordered pairs give h^2 A_p; pairs (z,y) and (y,z) give twice h^2 r times the complete old w-row, using the symmetric source boundary of W_F; the new (z,z) diagonal gives h^2 W_F(w,w). This gives PLF4 with the displayed factor two and no missing diagonal term. The source arrays and their ambient normalizers remain fixed while the record changes.

On a connected positive-coupling F every even marked boundary has a positive current contribution; SV's positive T-join argument is one direct verification. Hence A_p is positive on plane contact, even on a record of zero bulk weight. Summing A_wp over every w in P counts exactly every ordered pair in A_p. The diagonal sum is a sub-sum of that nonnegative total. Dividing proves PLF5 and the individual bound `0<=d_w<=2r+1`. This uses positivity and exact sums, not positive semidefiniteness of a support-conditioned endpoint matrix or a favorable mixed covariance.

## 4. Full exterior probability ratio and positive limit: PLF6–PLF8

With D=H minus S, cancellation of the common outer partition gives

\[
 e_H(S\cup\{z\})/e_H(S)=[Z_{D\setminus\{z\}}/Z_D]^2.
\]

Integrating the single spin z against its normalized uniform reference measure gives exactly `Z_D/Z_(D minus z)=E_(D minus z) cosh(beta sum sigma_y)`, with the sum over the actual surviving D-neighbors of z. Its integrand lies between one and cosh(6 beta). This proves both bounds in PLF6 with the correct squared direction. A sharper degree count is unnecessary. Extra zero edges touching the old S are already represented by the difference of these actual deleted-set partitions; they are not treated as independent exterior occupations or silently dropped. An isolated z gives ratio one and is included.

For each fixed finite S with its full ambient collar, `Z_(H minus S)/Z_H` equals the original finite spin expectation of `exp(−beta sum_(edges touching S) sigma_x sigma_y)`. Cancelling all those interactions leaves the normalized partition on H minus S, since the isolated S-spins integrate to one. The observable is local, bounded and bounded below by `exp(−beta |E_touch(S)|)`. Its original critical free-state limit therefore exists and is strictly positive. The squared ratio defines e(S) without any quotient of infinite partition functions. Consequently its finite-volume child/parent ratio converges as asserted.

Combining the unchanged internal activities with that ratio proves both original probability relations in PLF7. Under the bulk law the child/parent atom ratio is b; under the original plane law it is b times (1+d_w). The physical source factors cancel only in the already justified component formula. On positive bulk atoms, the refined likelihood is the original `V_p A_uv/(C_uv A_p)`, so the ratio of parent likelihood to child likelihood is 1+d_w. This proves PLF8, including its nonnegative logarithm. The exterior factor cancels from this likelihood comparison only after being retained in both probability laws.

Because `A_uv(child)=h^2 A_uv(parent)` with h positive, zero bulk activity occurs on both ends of an incidence or neither. Thus the logarithmic cost never crosses from a positive-density parent to a zero-density child. On incidences discarded by the gate the manuscript forms no logarithm; this is the correct zero-density treatment.

## 5. Exact incidence pairing and the gate boundary: PLF9–PLF13

A child deletion is eligible precisely for a plane positive-edge leaf whose unique positive neighbor is also in the plane. Removing it leaves a nonempty connected parent containing that neighbor, and hence positive plane contact. The deleted vertex and unique neighbor reconstruct the original insertion. Different deleted vertices are different incidences, including the two possible deletions of a two-vertex plane edge. Conversely different parent-neighbor choices that yield different occupied child edges are distinct children. This establishes the required incidence bijection without an unnoticed multiplicity.

The factor a_N is the product of the original parent and child gates. It restricts which terms are tested; it does not condition either probability law on an allowed move. Both new induced neighbors and the changed vertex count are included when evaluating the child's original dense condition. No preservation of density by a positive-edge leaf is assumed. In particular every B_N,E_N,D_N vanishes on records outside the original retained family.

There are at most four possible plane neighbors for each old plane vertex. The bound b<=h^2 gives `B_N<=4h^2 K_Pi`; there are at most K_Pi deletable plane vertices. The row sum from PLF5 then gives `E_N<=4h^2 sum_w d_w<=4h^2(2r+1)` on every gated parent. This proves all three PLF10 bounds. It makes no claim that a typical parent has any eligible incidence.

For each count k, pairing an insertion with its reverse multiplies the child bulk atom by a_N and uses `P_child=P_parent b`. Since both gate values are one on every retained term, using nu_N on either end gives exactly `b_k^nu=d_(k+1)^nu`. Under the unconditioned plane law the corresponding ratio includes (1+d_w), giving `d_(k+1)^q=b_k^q+e_k^q`. Integrating the pointwise E_N bound proves the final PLF11 inequality with Q_p(chi_N=1), not its reciprocal. No count mass, dense mass or positive-contact probability has been divided out.

For an arbitrary function on the finite count alphabet, each matched death has count increment `phi(k)−phi(k+1)=−Delta+ phi(k)`. This proves both PLF12 identities and the minus sign in the plane correction. There is no deletion at M=1 and no insertion at M=K_Pi. Thus there are no endpoint terms, and indicators of any original compact or overflow bin are legitimate. For phi(k)=k, plane mean death minus birth equals the nonnegative E_N mean; the bulk mean difference is zero, as stated.

If the two-end factor is removed while only the parent integration is gated, the paired death contribution instead carries the child gate. Their difference is precisely `P_parent b (chi_parent−chi_child) Delta+ phi(k)`, proving PLF13. The incidences adjacent to the finite retained family are finite: a single insertion or deletion changes only one vertex and one positive edge, and the plane alphabet is finite. The resulting boundary term is not claimed small. This explicit identity is why the reversible restricted tests cannot be treated as a process that automatically explores all retained count states.

## 6. Record-level logarithmic payment and its scale: PLF14–PLF16

On every nonzero PLF14 summand the two gated refined densities are positive, both gates equal one and their ratio is the PLF8 likelihood ratio. Inserting it gives the exact first equality in PLF15. The elementary `log(1+x)<=x` for x>=0 bounds that sum by E_N on each parent. Integrating against the actual unnormalized nu_N gives

\[
 0\le\mathcal F_N\le\int E_N\,d\nu_N\le\kappa_\beta m_N\le\kappa_\beta.
\]

Both current occupations, the true exterior b and every permitted original record remain in this expectation. No profile coefficient is bounded below, no unweighted current substitute appears and no extra conditioning mass is paid by assumption. If m_N=0 or no incidences survive, the cost is correctly zero. The constant depends only on the fixed finite positive beta, uniformly in R,L,N.

For each finite N the integer sums have already been taken exactly; no integer cap is used in this candidate. Choosing PS's deterministic N_R only after constructing each scale's original law therefore retains the same constant. On the stated branch J_R tends to infinity, so dividing proves PLF16 at fixed L. This is a bound on the defined local record cost. Neither a log-Sobolev estimate nor a bound on count KL follows from it, and the manuscript asserts neither.

## 7. True count conditional means and a separate correction: PLF17–PLF20

The numerator means in PLF17 divide their actual fluxes by mu_N(k), only when that count mass is positive. The plane means divide the unconditioned plane fluxes by q_k, including all the original records on which the tested rate is zero. They are not means under a plane measure first conditioned on the dense box. These different conditional populations are essential to the remaining geometry problem.

If `b_k^nu>0`, some retained parent incidence has positive bulk weight. PLF7 gives positive child bulk weight. The positivity of A_p on each plane-contact parent and child gives their positive reference weights as well. Consequently both adjacent numerator and plane count masses and all rate denominators in PLF18 are positive. The bulk balance gives `mu_(k+1)/mu_k=Bbar_k^nu/Dbar_(k+1)^nu`; the plane balance gives `q_(k+1)/q_k=(Bbar_k^q+Ebar_k^q)/Dbar_(k+1)^q`. Dividing proves PLF18 in exactly its direction. Neighboring count masses alone need not supply an incidence; the manuscript limits this identity to positive actual flux.

The pointwise individual d_w bound proves `E_N<=(2r+1)B_N`, regardless of how small B_N is or how the permitted leaf choices correlate with the component. Integrating this inequality under the same original plane law gives both parts of PLF19. Where b_k^q is positive, the count-conditioning denominator q_k cancels from `Ebar/Bbar=e_k^q/b_k^q`. This is a genuine relative correction bound, stronger for this purpose than the absolute mean bound on sum e_k^q alone.

For k in I_N, positivity just checked gives b_k^q>0. Therefore `log(1+e_k^q/b_k^q)<=log(2r+2)`. Summing with the original mu_N(k), whose total over this subset is at most m_N, proves PLF20. No mass of I_N is normalized. If I_N is empty the sum is zero. The correction divided by J_R also vanishes on the same branch.

This proof does not equate F_N and G_N. F_N uses original bulk parent-incidence weights and record d_w, while G_N uses numerator count mass times a logarithm of an original-plane incidence average. They are different expressions. PLF19 is the independent pointwise domination that legitimately pays the second one. No unsupported Jensen step moves between those conditionings or reverses the logarithm.

## 8. Geometry, disconnected flux sectors and the unaltered entropy: PLF21 and unnumbered identity

Taking the logarithm of PLF18 splits the denominator `Bbar^q+Ebar^q` as `Bbar^q (1+e^q/b^q)`. Multiplying by mu_N(k) and summing over I_N gives the manuscript's unnumbered exact identity with **minus G_N**. All terms are finite at fixed R,L,N: the count alphabet and retained positive-edge family are finite, the relevant normalizers are positive, and zero-flux sectors are excluded from divisions.

The remaining terms are the original source-dependent conditional birth and death logarithms. They are not controlled by the absolute pointwise bounds on B_N,D_N, because no lower bound for these differently conditioned means has been proved. PLF19 only controls the elementary additive plane-mark correction. It does not identify the two source laws' geometry averages. The already read FC conditional covariance obstruction and the original SM common-support qualification support this distinction; neither is invoked as a counterexample to the present original critical KL.

Moreover, the permitted two-end leaf tests need not link every positive-mass count sector. Even on a linked sector, a sum of one-step logarithms with starting-count weights is not yet the within-bin conditional entropy. Controlling the accumulation between all counts in each bin, including the whole overflow bin, remains an additional estimate. The manuscript explicitly retains both the zero-flow and accumulation issues, without inferring their smallness from a constant local source correction.

Finally `ell_N(k)=mu_N(k)/q_k` gives exactly the within-bin derivative `ell_N(k)/(mu_N(B)/q_B)`. This proves that PLF21 is the same original unnormalized PS16/CB17 target; no new reference, denominator cap or endpoint law has been introduced. No inequality `R(mu_N)<=F_N` or `R(mu_N)<=G_N` is established, and the manuscript correctly refrains from one. Its proposed continuation is an unproved interface, not an extra theorem licensed by this review.

## 9. Outer-volume and selected-radius order

All atom and single-vertex identities begin in genuine finite free outer boxes containing the finite physical sources and the full collars of the retained records and their necessary adjacent records. At fixed R,L,N there are finitely many choices of S and F. All integer amplitudes have already been summed, so finiteness of that family does not require a count cutoff or an exchange of an unbounded count observable with weak convergence. The original fixed-source current passage and the explicitly proved bounded local partition expectation pass each such atom first.

Finite sums then pass PLF7–16 and the flux identities. The original whole-law q in PLF17–21 is used directly in the already constructed critical experiment; it is not inferred by discarding all records outside the box, nor is convergence of finite-volume entropy used. Positive reference counts and the finite-alphabet identities suffice for these later divisions. PLF13's adjacent records are also finite, so its separate boundary identity has the stated passage.

Only afterward does the proof choose the original PS deterministic N_R, then take the prescribed selected-radius branch with L fixed, and finally leave L to the original last limit. The pointwise beta-only costs remain valid for every finite N. No growing observation patch, all-real-radius assertion, outer-box threshold uniform in R or fresh outside rule is inserted. PS's quantitative spatial localization is an adopted older result, not reproved or enlarged here.

## 10. Personal source reading, identity checks and bounded overlap

The source ledger binds all actual ranges. Thirteen mathematical bodies were freshly read in full for this review, totaling **3163 LF**: PS and its review; SV and its review; LM and its review; CS and its review; FC and its review; the complete combined SM/RG review; the complete LB review; and the complete combined CB review. The unrelated NS sections within the two combined reviews were read but are not PLF premises. A previous reviewer's source readings or PASS labels were never treated as my own.

Six further bodies, totaling **2120 LF**, reuse my exact prior complete personal readings: RL main and my complete RL review, and the complete CB, LB, SM and RG main texts. My unchanged `peer_audit_b/rl-review-freeze.json` and its 151-LF personal source ledger bind those earlier readings and their identical current blobs. I freshly read those two provenance documents completely and independently checked their current bytes. I also freshly refreshed CB241–347, LB1–75 and289–350, SM1–95 and RG183–253 for the operative gate, count and comparison boundaries. Those refreshed ranges are not relabelled as new whole-body reads. All nineteen mathematical sources therefore have complete personal reading coverage, with no unread mathematical body in the adopted set.

Thirteen source bodies were independently freshly fetched in complete UTF-8 through the GitHub plugin at fixed `fd30ff03533c09904cedccfe17214e983ef4e95e`. For each I recomputed its Git blob and SHA256 and compared its entire bytes with the separate review source copy. All thirteen returned blob identities and bodies match. The six local frozen PS/SV/RL main/review bodies retain their exact scratch-freeze identities; I invent no repository ref for them. The fresh repository retrieval count is not a claim of thirteen fresh semantic readings: the ledger separately identifies which remote bodies reused earlier personal reading.

The old CS leaf factor, SV positive-edge refinement, LM normalizers, LB dense event and CB/PS entropy target are explicitly credited. The inspected sources do not already contain the new actual two-end leaf incidence sum and the two specific bounded source costs PLF15 andPLF20. This is a bounded overlap assessment of these bodies, not a repository-wide or literature-wide priority assertion. The new theorem is also not a contradiction of SV's large inverse-potential majorant, FC's finite-tree product obstruction or RG's half-record gluing failure; all concern different tested quantities.

There was no fresh primary-paper audit, no rerun of CS's cyclic polynomial or critical-temperature certificate, and no inference of a new whole PVC audit. Those ancestry boundaries remain as declared in the adopted reviewed contracts. The local exterior passage and every new PLF calculation were checked directly above. Root AGENTS was fully read at its exact 817-byte identity; AGENTS2 was not opened.

## Final disposition

The entire frozen PLF-v1 is valid at its stated original-law, finite-record-cutoff and selected-radius scope. It proves exact original occupied-leaf flux identities, a beta-only original numerator record-cost payment and a separate bounded elementary count-source correction. It leaves the original conditional geometry, flux coverage and within-bin entropy unpaid. A PASS here supplies one independent review of this bounded new object, no ancestor votes and no solution of the original conformal-limit problem.

Only this new `plf-review/` scratch directory was written. The author's four objects, its two auxiliary guards, all source originals, the frozen QEC author objects, canonical own and peer files, shared files and Forum were not modified. Administrative tools were limited to read-only fixed-ref retrieval and self-authored UTF-8/JSON/copy/hash/time bookkeeping using `uv run --offline python`, plus text reads. No mathematical program, enumeration, simulation, CAS, numerical checker, received helper or unassigned colleague draft was run or inspected. This report and the personal ledger are fully read back before the final review freeze; author acceptance must follow a separate complete reception of the frozen review.

