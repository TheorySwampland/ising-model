# Complete independent review of PLCE-v1: plane-leaf core conditional entropy

Reviewer: /root/peer_audit_c. Sole new author: /root/peer_audit_a. Unit: Ising 3.3.1. Date: 2026-10-12 UTC.

**Verdict: PASS within the exact frozen manuscript's stated scope. Mandatory revisions, optional revisions, blockers, unresolved objections, reviewer repairs, author revisions and added hypotheses are all zero.** This is a complete review of PLCE1–PLCE24 and every unnumbered assertion. The new payment is the actual selected conditional entropy of the defined positive-edge record given its deterministic plane-leaf core. It is uniformly bounded by \(m_N\log(C_\beta/m_N)\). The proof also gives the exact original count/bin decomposition and its stated equivalence. It leaves the signed core-information difference, the original PS16 estimate and O1–O5 open.

## 1. Frozen object, reading and noncontributor role

The formal author freeze is 2026-10-12T17:27:01.199345+00:00. My first candidate identity access and four-object opening guard were made at 17:35:52.372551 UTC. All four author objects below are in /workspace/scratch/feb981e0eb0a/peer_a_plane_leaf_core_entropy/ and match the handoff.

| Frozen author object | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| original-plane-leaf-core-conditional-entropy.md | 26900 / 355 | fa8fe27e33675095f76ce18195a51bfb63ba6903689762134079a0e722b78c47 | 0ffe1bb770eeece657c22cdab79d1b5255c392cf |
| author-source-ledger.json | 21294 / 31 | ad71ab3358260d86e07c335fb4d5090095ea043906ea1392b86a8749ebe197ef | 4b9f4c063f0b622b17fc87f20aea2ce06194dbae |
| remote-source-verification.json | 5633 / 105 | 8816600232c0d76ae4e45d8cbe7b909dc36c1589f697aa7bbe8f534f34ac4981 | 02ce6d0222b41642d81b26bc0d9f8184c9bfd8d4 |
| author-freeze.json | 9729 / 44 | 06ba09e981e15e005a3dd8a90603c334b34363953610eec0c18efcaaa8952285 | 648c306f79985b4496e1aab89e9a2e90861ab010 |

I actually read all 535 LF of these four objects. The compact JSON lines were displayed completely, including every source entry and the full freeze; their small LF counts do not mean their contents were sampled. The main was read once at LF1–190 and191–355, and completely again after the source checks at LF1–180 and181–355. The separate ledger records these actual ranges and every direct source identity.

I supplied no PLCE formula, parameter, pruning rule, tree estimate, entropy argument or repair before this handoff or during this review. Root assigned the original challenger and later the review scope only. Earlier source-navigation exchanges and completed reviews concerned other frozen objects. In particular I am the old SV author and an old IC independent reviewer; PLF adopts SV and PS adopts IC. Those dependency roles are disclosed and do not make me a PLCE contributor. The author's prior PLF/PS/RL/IC authorship and prior review of my SV are likewise separate roles, not evidence for this manuscript. I do not claim blind review or transfer any ancestor vote. This is one new complete noncontributor PLCE review only.

## 2. Original measures and the exact record: PLCE1–PLCE2

The [PS main](original-plane-fine-entropy-polynomial-localization.md) and its [complete review](review-p68-original-plane-fine-entropy-polynomial-localization.md) fix the critical free cubic model, unit unordered-edge coupling, original selected integer radii, fixed integer \(L\ge8\), opposite nonnegative bulk profiles and the original finite plane source. The bulk profiles vanish on every plane site. This is essential: it removes new bulk endpoint terms under plane-leaf insertion. It is not an assumption that arbitrary sources have that property.

Under P the endpoint probability is exactly \(u_R(a)v_R(b)G(a,b)/C_{uv}\); the ensuing currents have boundaries \(a\triangle b,\varnothing\). Under Q the original ordered plane pairs, all repeated marked roots and the independent vacuum second current remain, with their separate normalizer \(V_p\). No source-hit conditioning, fresh exterior rule, parity-only current replacement or new source prior appears.

The record throughout this theorem is precisely \(\omega=(S,F)\): S is the complete marked positive-total-current component and F its exact positive-edge set. Both counts vanish on every induced internal edge outside F and on the full crossing boundary. The positive integer magnitudes are summed in the atom activity, without a cap. Thus “full conditional record entropy” means the entropy of this specified complete \((S,F)\) refinement. It is not an additional assertion about the entropy of unobserved integer magnitudes, separate color allocations or marked endpoints after conditioning on that refinement. The original count M is a function of this record, as needed in PLCE22.

The gate is exactly \(1_{\{M>0\}}1_{\mathsf D(S)}1_{\{S\subset\Lambda_N\}}\). The dense condition uses induced degrees on S; the pruning uses degrees in F. The numerator is an unnormalized submeasure of mass \(m_N\le1\). The reference q retains all its positive counts and the complete overflow bin.

The [PLF main](../input/received/p71/PLCE-author-PLF-main-74e4954b.txt), PLF2, and its [complete review](../input/received/p71/PLCE-author-PLF-review-6f8922ce.txt) justify the adopted atom formula. Multiplying the physical source weight by the conditional current law cancels its G once, leaving the original \(C_{uv,H}\) or \(V_{p,H}\) and the double vacuum denominator. The complete zero boundary leaves two arbitrary vacuum currents on \(H\setminus S\), so the exact exterior factor is \(Z_{H\setminus S}^2/Z_H^2\). Z is the normalized-spin partition, with no extra power of two. The finite normalizers are retained until their fixed-source outer-volume passage.

## 3. Canonical core, removed trees and finite fibers

The protected set consists of all outside-plane vertices, all plane vertices incident to a positive edge going outside the plane, and the lexicographically first plane vertex. None can be removed by the stated rule. Conversely an unprotected leaf has its unique positive neighbor in the plane, so deletion of such a leaf is exactly the proposed pruning operation.

Any subgraph of the original positive graph F that contains the protected set and gives every unprotected vertex degree at least two survives each deletion: otherwise its first removed vertex would still have at least two surviving edges. The terminal graph itself has that property. Connectivity and the protected plane vertex exclude an unprotected isolated terminal vertex. Applying the survival argument to any two terminal graphs proves they coincide, including their surviving positive edges. This establishes the claimed order independence without an unstated choice of deletion sequence.

A removed cycle has no first deletable vertex. A removed path connecting two surviving attachments likewise has no first deletable internal vertex. Consequently each connected removed part is a tree with exactly one core attachment; connectivity supplies at least one, and the path argument excludes two. The core endpoint belongs to the plane, because any removed vertex having a positive outside-plane edge would have been protected.

The converse characterization is also correct. Injectively embedded, mutually disjoint plane trees attached once to the fixed plane core prune entirely, whereas the old protected core survives. Forbidding new vertices earlier than the core minimum preserves the canonical marked minimum. Extra induced chords may remain unoccupied and impose no extra condition on F. A tree edge is positive; an induced chord outside F has both integer counts zero. These are distinct requirements.

Direction labels and parent addresses give a unique abstract rooted forest for each admissible embedded decoration. No ordering multiplicity is introduced. A finite core fiber contains at most the finitely many choices of vertices from the fixed finite patch and positive edges on their union with the fixed core. Bare core is a valid fiber element. An infinite original component cannot give a finite core by removing only finitely many plane vertices. Assigning it, and the unselected zero-contact bulk sector, to \(\dagger\) therefore retains all original reference mass without using a new critical-component finiteness theorem. Selected records have finite cores and never contribute at \(\dagger\).

## 4. The actual strict parameter and auxiliary probability: PLCE3–PLCE5

The sole numerical-temperature input is the already proved [IP15](induced-path-likelihood-budget.md), supported by its [complete review](review-induced-path-likelihood-budget.md), for this unit unordered-edge convention: \(0<\beta_c<13/50\). I read both bodies in full, including the FSS normalization, positive return expansion, analytic tail and old exact-arithmetic provenance. I adopt that stated theorem; I do not claim a new primary FSS audit or rerun of its old certificate.

The new rational deduction is valid by hand. For \(t_0=32/125\), \(t_0-13/50=-1/250\), while \(t_0^3/3>1/250\). Hence \(\operatorname{arctanh}(t_0)>13/50\) and \(0<t<t_0\). On this interval \(1-t^2>93/100\) and \(1-t/3>91/100\), giving the displayed lower bound \(770133/10^6>96/125\ge3t\). Rearrangement yields
\[
 \frac{t^2}{1-t^2}<(t/3)(1-t/3)^2.
\]
The function \(s(1-s)^2\) increases strictly to \(4/27\) on \([0,1/3]\). Its smallest branch at x therefore satisfies \(0<s<t/3\). This proves both \(3sr<1\) and \(3s<1\), with \(r=t^{-1}\). No rounded critical temperature or experimental estimate enters this step.

In the auxiliary forest every core root has four child slots and each nonroot vertex has three forward slots. The expected nonroot count per root is \(4s\sum_{j\ge0}(3s)^j\), finite by the established gap, so the forest is finite almost surely. A finite forest with d core roots and n nonroot vertices has \(4d+3n\) available child positions and n occupied ones. Its probability is exactly
\[
 s^n(1-s)^{4d+2n}=(1-s)^{4d}[s(1-s)^2]^n.
\]
This checks PLCE5 and its normalizing factor. The forest is an auxiliary comparison probability; no assertion of independent branches in the original embedded current law is made.

## 5. Full source transport, repeated marks and the diagonal: PLCE6–PLCE7

The PLF3 integer sums are the correct starting point. On a positive leaf edge, even/even counts with nonzero total have sum \(\cosh^2\beta-1=\sinh^2\beta=x\). Exactly one first-current endpoint at the leaf gives odd/even sum \(\sinh\beta\cosh\beta=xr\). Both repeated endpoints give even/even again, while retaining a marked diagonal root after deletion. All positive even and odd magnitudes are included.

Because no bulk coefficient lies on a removed vertex, every removed edge contributes x to the bulk activity, giving \(x^n A_{uv}(F_0)\). The original endpoint profiles and their ordered summation do not change.

For a plane pair in two different attached root trees, the odd first-current paths run up the two arms to their respective core vertices. Their factors are the two root depths; the remaining core coefficient is exactly \(W_0(w,v)\). Summing all such ordered marks gives \(W_0(w,v)B_wB_v\).

For two marks in the same rooted tree, the odd path is their mutual tree path. It does not traverse their common ancestral arm twice. After its removal the core is in the diagonal marked vacuum sector \(W_0(w,w)\). Summing gives \(W_0(w,w)C_w\), with distance zero and weight one when the marks coincide. This verifies every term and multiplicity in PLCE7. Replacing \(C_w\) by \(B_w^2\) would generally introduce an unneeded squared-depth moment; the manuscript correctly avoids it.

The coefficients \(W_0\) are nonnegative and \(A_0>0\), including at a singleton core: an even positive support contribution gives a positive diagonal term. The old plane pairs are a positive sub-sum of the decorated activity. Thus \(T_{\mathfrak c}\ge1\). Formula PLCE7 also defines an increasing nonnegative function on the occupied addresses of possibly noninjective abstract forests. Adding descendants preserves every old tree distance and only adds nonnegative summands. This is the precise monotonicity used later.

## 6. True exterior suppression and independent-bit association: PLCE8–PLCE9

PLF6 proves, first in a genuine finite H,
\[
 \frac{e_H(S\cup\{z\})}{e_H(S)}
 =\left(\frac{Z_{D\setminus\{z\}}}{Z_D}\right)^2\le1,
 \qquad
 \frac{Z_D}{Z_{D\setminus\{z\}}}
 =E_{D\setminus\{z\}}\cosh\!\left(\beta\sum_{y\sim z,\ y\in D}\sigma_y\right).
\]
The normalized spin convention and full surviving neighbor set are correct. The integrand is between one and \(\cosh(6\beta)\), so the ratio is positive, with the stated uniform one-vertex lower bound. Cancelling all interactions touching a fixed finite S produces a bounded positive local observable in the original state. This gives the limiting \(e(S)>0\) and its same monotonicity without dividing infinite partition functions.

Admissibility of a decoration is decreasing in the occupied addresses. Collisions, contact with an already occupied core image, leaving the fixed patch or introducing an earlier plane vertex cannot be repaired by adding more descendants. Unoccupied induced chords are allowed; no hidden induced-tree constraint is inserted. For two valid nested decorations their deleted vertex sets are nested, so the actual ratio \(e(S_{\mathcal T})/e(S_0)\) decreases. Defining D to be zero at invalid embeddings therefore gives a globally decreasing function bounded by one. Empty forest has D equal to one.

The bulk fiber activity and PLCE5 identify \(\pi_{\mathfrak c}\) exactly as the auxiliary forest probability tilted by D. The unknown denominator is strictly positive because the empty forest has positive auxiliary probability. No uniform lower bound on that denominator is needed.

For independent Bernoulli bits the covariance of an increasing and a decreasing function is nonpositive by the displayed two-point identity and induction on the number of bits. The prefix forest is an increasing function of those bits. At finite depth, its H is increasing and its D decreasing, so the association estimate applies. The forests are almost surely finite; prefixes eventually equal the full forest. Boundedness of D and domination by the finite-mean H used below justify the limit. This proves PLCE9 on the exact original conditional law. It neither invokes FKG for support-conditioned currents nor treats embedded branches as independent.

## 7. Source-distance moments and the uniform original tilt: PLCE10–PLCE12

For a three-forward-slot tree, the finite-depth root-distance expectation obeys \(a_h=1+3sr\,a_{h-1}\). Its monotone limit is \(a=(1-3sr)^{-1}\). The ordered-pair recurrence separates four disjoint cases: root/root gives one; the two orders of root/descendant give \(6sr\,a_{h-1}\); pairs in a single child subtree give \(3s c_{h-1}\); ordered distinct-child pairs give \(6s^2r^2a_{h-1}^2\). The last factorization uses two independent child subtrees, not two correlated distances in one subtree.

Because \(3sr<1\) and \(3s<1\), the finite-depth recurrences are bounded by the stated a and \(c_3\), and monotone convergence proves their exact finite limits. This reasoning establishes integrability before using it in the association passage. It does not assume \(E B_w^2<\infty\).

At a four-slot core root the same decomposition gives exactly \(b_4=1+4sr\,a\) and \(c_4=1+8sr\,a+4s c_3+12s^2r^2a^2\). Distinct core-root forests are independent under the auxiliary law, so their cross product has mean \(b_4^2\). Applying PLCE9 to the nonnegative PLCE7 expression and summing its unchanged core coefficients yields
\[
 E_{\pi_{\mathfrak c}}\mathcal A_{\mathfrak c}
 \le b_4^2\sum_{w\ne v}W_0(w,v)+c_4\sum_w W_0(w,w)
 \le C_\beta A_0.
\]
Together with \(T_{\mathfrak c}\ge1\), this proves PLCE12. Cores may be cyclic, large or multiply anchored; no estimate of an individual W entry, lower source coefficient or favorable conditional covariance is needed. The constant depends only on the fixed coupling.

## 8. Original core probabilities and the unpaid source ratio: PLCE13–PLCE14

Each finite core fiber has finitely many actual \((S,F)\) atoms. Summing their bulk factor \(x^n A_{uv}(F_0)e(S_{\mathcal T})/C_{uv}\) gives the first line of PLCE13. Summing the plane expression with its factor \(T_{\mathfrak c}\) gives its second line and the exact conditional plane density \(\pi_{\mathfrak c}T_{\mathfrak c}/\theta_{\mathfrak c}\).

If \(A_{uv}(F_0)=0\), every bulk fiber atom is zero by PLCE6. It may be omitted only from bulk conditional probabilities, while its reference mass remains. If bulk mass is positive, all displayed denominators are positive; \(A_0>0\) for every finite core regardless of bulk mass. Dividing the two already summed probabilities gives precisely
\[
 P_{\mathfrak c}/Q_{\mathfrak c}
 =(V_p/C_{uv})[A_{uv}(F_0)/A_0]/\theta_{\mathfrak c}.
\]
The original normalizers do not disappear. The proved bounds on \(\theta_{\mathfrak c}\) do not bound \(A_{uv}(F_0)/A_0\) or the distribution of cores. The manuscript correctly leaves that source bias unpaid.

## 9. Arbitrary original gates and the selected conditional entropy: PLCE15–PLCE18

The exact selected bulk conditional law is \(\pi_{\mathfrak c}\chi_N/a_{\mathfrak c}\); the unconditioned original plane conditional law is \(\pi_{\mathfrak c}T_{\mathfrak c}/\theta_{\mathfrak c}\). On selected support their Radon–Nikodym derivative is therefore \(\theta_{\mathfrak c}/(a_{\mathfrak c}T_{\mathfrak c})\). The formula and sign in PLCE16 follow directly. Since \(T_{\mathfrak c}\ge1\), its last expectation has the required nonpositive contribution, and \(\theta_{\mathfrak c}\le C_\beta\).

No monotonicity of the dense or spatial selection is assumed. The original induced-graph gate is evaluated on each full decorated record, even when intermediate prunings fail it. The cost of this selection is the actual \(-\log a_{\mathfrak c}\), weighted by the original selected core mass \(P_{\mathfrak c}a_{\mathfrak c}\).

To verify the global bound, extend the subprobability \((P_{\mathfrak c})\) by its missing mass with selection parameter zero. Concavity of \(a\log(1/a)\) then gives
\[
 \sum_{\mathfrak c}P_{\mathfrak c}a_{\mathfrak c}\log(1/a_{\mathfrak c})
 \le m_N\log(1/m_N).
\]
This uses the actual mass \(m_N=\sum P_{\mathfrak c}a_{\mathfrak c}\); it makes no positive-mass assumption and never replaces it by one. Multiplying PLCE16 by these masses proves PLCE17, including nonnegativity of each conditional KL and the bound \(\log C_\beta+1/e\). At \(m_N=0\) every term has the continuous zero value.

For the signed finite-mass entropy \(\sum\nu\log(\nu/Q)\), the conditional chain rule gives PLCE18 exactly. At fixed N, the numerator has finite support in the defined refined-record space and its reference atom is positive on each selected atom, so no difference of two infinities occurs. Q still includes every other record and core. The result pays the full conditional \((S,F)\) information within a core and does not infer connectivity of the restricted PLF generator or drop PLF13's boundary term.

## 10. Complete count/bin chain rule and the signed remainder: PLCE19–PLCE24

The arrays \(\mu_{\mathfrak c,k}\) and \(q_{\mathfrak c,k}\) are pushforwards of the same original measures. In particular the reference \(\dagger\) sector contributes to q at every count it realizes, despite having zero numerator mass. Every compact bin and the complete overflow bin are included. Used reference conditionals are positive on every positive numerator atom by the already checked record absolute continuity.

At fixed bin B, expand the joint conditional logarithm for \((\mathfrak c,M)\). Splitting first by M gives \(\mathcal R(\mu_N)+\mathscr H_N\); splitting first by the core gives \(\mathscr C_N+\mathscr T_N\). Both use the same unnormalized outer masses and the same q denominators, so PLCE21 is exact. The three terms defined in PLCE20 are ordinary conditional-probability KL quantities with their stated nonnegative numerator weights.

At fixed core, applying data processing from \(\omega\) to M bounds its count conditional KL by its record conditional KL. Splitting M further into B and the within-bin count leaves a nonnegative bin KL. Summing proves both inequalities in PLCE22. Thus \(0\le\mathscr T_N\le\mathcal L_N\), and substitution into the exact chain identity gives PLCE23 with its stated signs.

The difference \(\mathscr C_N-\mathscr H_N\) is not assumed nonnegative or small. Its possible cancellation is retained. Since its discrepancy from \(\mathcal R(\mu_N)\) lies in a beta-only bounded interval, division by the stipulated \(J_R\to\infty\) proves the first equivalence in PLCE24. The stronger sufficient bound on \(\mathscr C_N\) implies the target because \(0\le\mathcal R\le\mathscr C_N+\log C_\beta+1/e\). Neither the signed estimate nor that sufficient bound has been established by the candidate.

The cutoff is the already proved PS spatial cutoff \(N_R\asymp R^4\). PS17 links its entropy to the original untruncated dense target with a paid error. This adopted equivalence is not itself a fine-count entropy estimate. It does not remove the overflow bin, assume positive selected mass, or prove a collapse branch exists.

## 11. Outer-volume passage and scope of uniformity

At fixed R,L and a fixed finite core, every decoration lies in the finite union \(S_0\cup\Pi\). One may first take the genuine free outer graph to contain the full collar of this entire finite family, as well as the original finite source supports. PLF's fixed-record passage and bounded local partition observable then pass every atom, its positive normalizers and the actual exterior ratios. The sums defining the fiber laws and their ratios are finite. No infinite partition quotient or uniform collar claim for arbitrary boundary-touching records is needed.

At fixed N only finitely many numerator records and cores are selected. The entropy calculations are performed directly in the already constructed critical law, with its whole reference Q. They are not obtained by taking an entropy limit after deleting Q's outside records. The reference may still have mass at \(\dagger\); no unproved finiteness or uniform integrability of that full reference is required for these finite-numerator calculations.

Only after this fixed-parameter construction is \(N_R\) chosen, then R taken along the original selected branch at fixed L, and L retained as the final limit. The beta-only leaf cost is uniform in these finite cutoffs and patch sizes. The candidate does not assert an all-real-radius theorem, a growing observing multiplier \(L(R)\), or an outer-volume threshold uniform in R.

## 12. Bounded overlap and actual source reading

The complete [LB main](low-branching-support-budget.md) and [complete review](review-low-branching-support-budget.md) were freshly read. LB23–27 relax arbitrary three-dimensional induced trees to five-forward-slot objects, discard endpoint/contact restrictions and expose a divergent marked-backbone majorant. PLCE retains an arbitrary actual core and sums only removable positive-edge plane trees with three forward slots, keeps the decreasing actual exterior factor and uses the complete ordered plane-source coefficient. It neither sums the unknown core distribution nor bounds the old unrestricted three-dimensional likelihood. The two statements therefore have different quantities and hypotheses; no conclusion about low branching or positive count coverage follows here.

The preceding PLF bound concerns a local incidence cost and a separately defined elementary count correction. Its complete review retains the gate-boundary and disconnected-flow issues. PLCE12–18 instead pay the full conditional refined-record KL on a fixed core fiber, including arbitrary gate-induced holes, by a direct comparison of its two actual conditional laws. The elementary chain rules then isolate the surviving original information difference. This is a real bounded increment, while no repository-wide priority claim is made.

All nine supplied source/context bodies were freshly read in full by me in this review, totaling 2461 LF: PLF main/review, PS main/review, IP main/review, LB main/review and the CB main context. The operative six total 1262 LF; LB comparison is 852 LF and CB context 347 LF. The original bins and target are adopted through PS; the extra complete CB reading does not claim a new audit of its clearing ancestors. I additionally read the complete PLF and PS author-acceptance records, 42 and161 LF, and checked their referenced main/review identities. These 203 LF establish the actual local adoption history, not extra mathematical votes.

Five complete IP/LB/CB source bodies were independently retrieved through the GitHub plugin at fixed fd30ff03533c09904cedccfe17214e983ef4e95e. Their entire returned UTF-8 strings equal the separately saved review source bytes, and both Git blobs and SHA256 identities match. The comparison completed at 17:40:02 UTC. PLF and PS use exact formally frozen local objects; no publication ref is invented for them. All credited semantic displays were complete.

I do not inherit another reader's source coverage. There is no fresh recursive primary FSS, PVC, HE, IC, SV, CS, LM, critical nonpercolation or old exact-certificate audit in this review. PLF/PS/IP supply their explicit already proved operative contracts, whose entire main and complete review were read here; the new core, forest, source-distance and entropy arguments were checked directly above. The separate metadata guard reads do not constitute semantic reading of unrelated history. Root AGENTS was personally read earlier at its bound 817-byte identity; AGENTS2 was not opened.

## Final disposition

The complete PLCE-v1 proof is valid at its stated actual-model, refined-record, finite-cutoff and selected-radius scope. It proves a uniform original leaf-conditional entropy payment and an exact reduction to the signed core-bin minus core-count information. The original core source ratio, that signed asymptotic estimate, the stronger sufficient core-bin bound, PS16, positive physical NS/pool response and all O1–O5 remain unpaid. No stronger conclusion is licensed by this PASS.

Only this new plce-review/ directory is written. The candidate's four objects, its source copies, all old proof/review/acceptance objects, canonical own and peer files, shared files and Forum remain unchanged. No mathematical program, enumeration, simulation, CAS, numerical smoke test, received helper or unassigned draft was used. Tools performed read-only fixed-ref retrieval and self-authored text/JSON/copy/hash/clock administration through uv run --offline python. This report and its ledger are actually read in full before the separate freeze is created; the freeze is then actually read before handoff. Author reception must be a later real action on those frozen objects.
