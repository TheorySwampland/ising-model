# Independent review of SV-v1: ordinary-spin potentials on the actual current support

Reviewer: `/root/peer_audit_a`. Author: `/root/peer_audit_c`. Unit: Ising 3.3.1. Review date: 2026-10-12 UTC. This is the complete mathematical review of the exact frozen SV object below, with a separate personal source ledger and final review freeze. It is not a publication receipt or a new review of the original conformal-limit problem.

## Verdict, independence and exact object

**PASS within the manuscript's stated scope. No mandatory or optional revision, blocking defect, unresolved objection, reviewer repair or author revision is required.** SV1–SV22 and the unnumbered proofs correctly give an exact occupied-edge activity representation, a valid original-source entropy majorant, an actual-law exponential bound for its secondary spin potentials, and a linear lower bound for that particular majorant on the already retained dense spatial sector. They do **not** lower-bound the true fine-count KL, prove that its target fails, or pay PS16 or an original O1–O5 obligation.

I did not supply SV's new formulas, parameter choices, proof steps, counterexamples or repairs before this review. Root assigned the original plane challenger and then this review; its task assignment is not proof authorship. I am the author of the older RL, IC and PS inputs. That dependency-author role remains explicit: this vote belongs only to c's new SV proof, and does not independently certify my own old theorems again. My previous reviews of other independent objects, including FCB, BCV, LQE and CPE, and c's older reviews or authorship, confer no additional vote on SV. The author froze and handed off this object before my first access. No unfinished c or b draft was consulted.

The four author objects were initially identified before semantic inspection and were then actually read completely. The author's recorded freeze time is **2026-10-12T15:32:56.209801+00:00**; my initial identity guard records first access at **2026-10-12T15:34:25.159188+00:00**. All paths in the following table are inside `/workspace/scratch/feb981e0eb0a/p69-plane-source-variation/`.

| Author object | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| `ordinary-spin-potentials-on-the-actual-current-support.md` | 20159 / 300 | `b843e8c9ff495bf463de0a4bab74d74d23048fd182a127eebdc70b4accf8a908` | `b7e484995a0861baf17127c6b95817c85f546b0d` |
| `author-source-ledger.json` | 38943 / 371 | `4cbf368d1ac157e347190c7efc47fce75a1bbac70baab49fe442f1804c94fac6` | `cac3baba8401692cbec38b97ee3d35f058ad7536` |
| `remote-source-verification.json` | 17542 / 298 | `99a896adef53d0e24adc78f5e131349f26788d2a5d28011cae51cdecbdc33802` | `9934ab1100a7f5ed52369e3785adc21480a31c30` |
| `author-freeze.json` | 14548 / 137 | `66c5e5676433e3d911cba5aad0a2efeb279a40a01918a73a2950f980e7e8ee9f` | `201ea2d8e9cdddd17adb5b3cd0110915afba2f0e` |

The main manuscript's complete 300 LF were also read back after the source checks. The opening pre-handoff status sentence is part of the original author snapshot, not a claim about the later administrative handoff. This review changes none of those bytes. The precise ranges and identities for all four objects and all direct sources are in my ledger; the author's reading declarations were not substituted for my own reads.

## 1. The original law, the full record and the unchanged target: SV1–SV3

The profiles are fixed, nonzero and nonnegative and are sampled from the prescribed opposite blocks at the original selected integer radii. Their distance from the plane is at least \(2R\). The source weights are the ordered physical probabilities \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by the two independent full currents of boundaries \(a\triangle b\) and \(\varnothing\). In particular the proof does not use a uniformly sampled endpoint pair, a source chosen from the realized component, a conditional successful pair prior, or a changed deleted-domain covariance normalizer. These conventions agree with LM1–2, PVC53–55 and PS1–4.

The original complete marked component has both source marks, includes every attached vacuum path and has its complete zero edge boundary. SV2's refinement records the actually positive simple edge set \(F\) within its induced vertex set \(S\). The graph \((S,F)\) is connected; unused induced edges remain zero in both currents. This distinction matters twice: the dense test is still LB's test on the **induced graph on \(S\)**, whereas the auxiliary finite spin system is on precisely \(F\). The proof does not replace one degree test by the other or equate the two source experiments' full integer or parity records.

Every record under \(Q_p\), including an ordered repeated plane mark, contains its marked plane root. Thus \(1\le M\le|\Pi|\) under \(Q_p\), and \(q\) is a probability on the positive count alphabet. Under \(Q_{uv}\), \(M=0\) is possible and is absent from \(\mu_N\); the retained measure has its actual unnormalized mass \(m_N\le1\). Only the numerator is restricted by density and \(S\subset\Lambda_N\). The reference \(q\), its original normalizer \(V_p\), and all compact and overflow bins are unchanged. This is exactly the PS/RL/CB target, not a capped or conditioned plane experiment.

PS's \(N_R\asymp R^4\) is a record cutoff inside the already constructed infinite state, and its localization equivalence leaves the within-bin source variation unpaid. SV cites that equivalence as an input and does not assert that finiteness of the retained record family bounds its entropy rate. The roles of \(N_R\), the fixed observation multiplier \(L\), and the genuine outer Gibbs volume are kept separate throughout.

## 2. The occupied-edge activity and all normalizers: SV4–SV6

Fix a total current with \(m\) labelled copies and connected positive edge set \(F\) on \(s=|S|\) vertices. The binary incidence map has rank \(s-1\). Its number of allocations to a prescribed feasible first boundary is \(2^{m-s+1}\); the first boundary \(a\triangle b\) is feasible in this connected graph, and the second then has empty boundary. Multiplication by the total factorial weight therefore gives \(2^{1-s}\prod_e(2\beta)^{N_e}/N_e!\). This is the CS5–6 convention. Summing positive even counts on an edge gives \(E=\cosh(2\beta)-1\), while summing odd counts gives \(O=\sinh(2\beta)\). This proves SV4 with its factor \(2^{1-s}\), and keeps all magnitudes rather than using an odd-backbone law.

For the odd edge set \(\eta\), complementing within the fixed simple edge set \(F\) changes the boundary from \(a\triangle b\) to \(T\triangle a\triangle b\), where \(T=\partial F\). Writing \(\zeta=F\setminus\eta\), the sum is

\[
 2^{1-s}O^{|F|}\sum_{\partial\zeta=T\triangle a\triangle b}t^{|\zeta|},
 \qquad E/O=t=\tanh\beta.
\]

The normalized ordinary spin partition on \(F\) is \(Z_F=(\cosh\beta)^{|F|}\sum_{\partial\zeta=\varnothing}t^{|\zeta|}\). The ratio of the boundary polynomial to its vacuum polynomial is \(g_F\). Since \(O/\cosh\beta=2\sinh\beta\), the result is exactly \(c_F=2^{1-s}(2\sinh\beta)^{|F|}Z_F\) times \(g_F(T\triangle a\triangle b)\), as in SV5. No transformed coupling, overlap law or factor of two from an unnormalized spin partition is missing.

All even insertions have a positive term on a finite connected positive-coupling graph: pair the even labels and take the symmetric difference of connecting paths. This supplies the required positive T-join. Repeated labels cancel by symmetric difference. For the singleton marked component, \(F=T=\varnothing\), \(Z_F=1\), \(c_F=1\), and the activity is one. The same proof does not assign a positive odd correlation to a zero-field graph; no such correlation is used.

For SV6, averaging the conditional sourced current with the physical ordered pair probability cancels its \(G_H(a,b)\) factor exactly once, leaving \(1/C_{uv,H}\) and two vacuum partition denominators. Both exterior currents are arbitrary vacuum currents on \(H\setminus S\). All crossing counts and all induced internal counts outside \(F\) are zero. The resulting exterior factor is precisely \(Z_{H\setminus S}^2/Z_H^2\), common to the two original experiments; the plane law retains \(1/V_{p,H}\) and its ordered diagonal terms. Summing \(F\) recovers the vertex-support activities \(A_{uv}(S),A_p(S)\) of PVC/PS.

At fixed \(R,L,S,F\) a sufficiently large genuine free outer graph contains the full collar. The event is specified by finitely many current coordinates, each constrained to zero or to be positive, so its indicator is a bounded cylinder in the discrete coordinate topology. The inherited fixed-source passage and positive source normalizers give the original-state atom. The exterior ratio is interpreted by that finite-volume passage, not by division of infinite partition functions. Countable sums over the almost surely finite completed components are made only in the resulting original state. SV6 therefore has the correct scope and order.

## 3. Direct source comparison and repeated labels: SV7–SV9

The GKS inequality used here has a sufficient finite proof in the manuscript. For a total multigraph of boundary \(A\triangle B\), allocations to first boundary \(A\) are either impossible or have the common number \(2^{m-s+c}\), with \(c\) counting all connected components, including isolated vertices. Allocating to first boundary \(A\triangle B\) is always possible, by assigning all copies to the first current. Consequently its allocation count is at least that for \(A\); summing the same nonnegative factorial weights gives \(Z_AZ_B\le Z_{A\triangle B}Z_\varnothing\). Dividing by the square of the vacuum partition proves the stated ordinary-spin inequality. The argument covers overlapping source sets and zero correlations without requiring a new current FKG assertion.

In its first application, the two sets are \(T\triangle a\triangle b\) and \(a\triangle b\triangle z\triangle z'\); their symmetric difference is exactly \(T\triangle z\triangle z'\). The second application uses \(a\triangle z\) and \(b\triangle z'\). This gives both inequalities in SV7 with the displayed direction, and every coincidence of \(a,b,z,z'\) is already handled by symmetric difference. In particular diagonal plane pairs are not dropped or divided by two.

On contact, \(P\ne\varnothing\), connectedness makes every \(H_x=\sum_{z\in P}G_F(x,z)\) strictly positive. Multiplying SV7 by \(c_F\) and summing all ordered \((z,z')\in P^2\) gives

\[
 A_p(F)\ge W_F(a,b)H_aH_b.
\]

Thus \(A_p(F)>0\), and multiplying the divided inequality by each nonnegative \(u_R(a)v_R(b)\) and summing gives SV9 exactly. The two finite sums factor as \(U_FV_F\); the original multiplier remains \(V_p/C_{uv}\). If either profile has no mass in \(S\), both the bulk density and the relevant majorant contribution are zero. On every positive bulk record both profile masses are positive, so the logarithms used later are well defined. The standard \(\log_+0=0\) convention is consistent with zero-density atoms.

This calculation works on connected cyclic \(F\) as well as trees. It neither invokes LM's tree-only factor-two port product nor contradicts CS's failure of that different connected-activity comparison. It also does not split off \(1/g_F(T)\); the caution about cancelling common source-free pendant factors correctly describes the discarded earlier attempt, not a hidden cost in SV9. The new upper bound follows directly from two actual finite GKS comparisons and needs no proof that the original current component itself is tree-like.

## 4. The precise same-reference entropy majorant: SV10

On the refined original plane-record law the numerator density is \(D_NL_F\), where \(D_N=1_{\mathsf D}1_{S\subset\Lambda_N}\). The plane reference is already supported on \(M>0\). Projecting onto \(M=k\) gives \(\mu_N(k)/q_k\), the PS16 density after summing the refinement. Conditional Jensen for the convex nondecreasing function \(\phi(x)=x\log_+x\), with \(\phi(0)=0\), therefore yields

\[
 H_+(\mu_N\mid q)
 \le E_{Q_p}[D_N L_F\log_+L_F]
 =E_{Q_{uv}}[1_{M>0}D_N\log_+L_F]
 \le\mathcal C_{R,L,N}.
\]

The middle equality is the original unnormalized density relation. It introduces neither a retained-mass denominator nor a new allocation kernel. At every finite \(N\), there are only finitely many possible \(S,F\) inside the box, and all the relevant \(H_x\) are positive finite numbers. Thus this displayed upper functional is finite there, despite using the true exterior law rather than a free \(N\)-box law.

For the same complete count partition, the signed entropy identity is \(\mathcal R(\mu_N)=S_{\rm count}-S_{\rm bin}\). The signed count entropy is at most its positive part. Writing each signed bin term as \(q_B\,s_B\log s_B\) with \(s_B=\mu_N(B)/q_B\), the lower bound \(s\log s\ge-1/e\) and \(\sum_Bq_B=1\) imply \(S_{\rm bin}\ge-1/e\). This proves the precise additive \(1/e\) in SV10. No assumption \(\mu_N\le q\) is used, and neither the compact bins nor the overflow bin is omitted. Zero-mass bins use zero contributions; RL5 or inherited absolute continuity removes any zero-reference ambiguity.

This is an upper bound obtained after two potentially lossy operations: refining the observation and replacing its source likelihood by \(B_R\). A lower bound on the resulting right side alone gives no lower bound on \(\mathcal R(\mu_N)\). The manuscript repeatedly preserves that implication boundary, including in its title/outcome, Section 6 and final source scope.

## 5. The actual original two-current edge bound: SV11–SV15

The finite spin system on \(F\) uses the same positive coupling \(\beta=\beta_c\), but its covariance \(G_F\) is an analytic function of the realized positive edge graph. It is not the original lattice covariance \(G\), a current connection probability, or an observed physical deleted-domain covariance. This distinction is necessary for interpreting the small-potential conclusion.

The numerical input is exactly IP15's already reviewed rational inequality \(0<\beta_c<13/50\), in the unit **unordered** nearest-neighbor edge convention. Since \(\tanh\beta<\beta\), \(10\beta\tanh\beta<10(13/50)^2=169/250=\rho<1\). The arithmetic and direction are correct. I read the complete IP proof and its complete independent review. Its FSS theorem and exact walk-sum/analytic-tail ancestry are inherited at their stated scope; I did not freshly read FSS, rerun the old certificate, or substitute a decimal estimate of \(\beta_c\). This is a declared theorem input, not an unseen hypothesis.

For \(d\) distinct edges, positivity of the integer counts gives \(1_{\{N_e>0\ \forall e\in D_0\}}\le\prod_{e\in D_0}N_e\). Expanding each \(N_e=n_1(e)+n_2(e)\) selects a subset \(J\subset D_0\) of edges charged to the first current. Shifting the chosen count down by one changes its parity boundary by that edge boundary and cancels its factorial factor, contributing one \(\beta\). Edge distinctness ensures that only first factorial moments are needed. For each allocation \(J\), the first current then has source \(a\triangle b\triangle\partial J\), and the second has source \(\partial(D_0\setminus J)\).

In the physical source mixture the initial \(G_H(a,b)\) cancels the first conditional current normalizer; the two remaining vacuum partition denominators produce precisely the two normalized multispin correlations in SV14. The common prefactor is \(\beta^d/C_{uv,H}\). Both correlations are in \([0,1]\), and summing the \(2^d\) edge allocations gives \((s_us_v/C_{uv,H})(2\beta)^d\). There is no additional factor from the two currents or ordered physical endpoints and no dropped source correlation denominator. The inequality does not assert stochastic domination of the whole current by independent edges.

Only the bounded event that these finitely many total counts are positive is passed from the genuine free boxes at fixed \(R,D_0\). The scalar \(C_{uv,H}\) has the prescribed positive limit. The unbounded product of counts is not passed through weak convergence. Therefore SV15 follows directly as a bounded-cylinder inequality in the already constructed original law, without requiring a new moment-continuity or uniform-integrability theorem. The path sum is deferred until after this step, as required.

## 6. The path expansion, countable sum and exponent: SV13 and SV16

On each fixed finite \(F\), a high-temperature edge set of boundary \(x\triangle z\) contains a self-avoiding \(x\)-to-\(z\) path when \(x\ne z\). Removing such a path leaves a disjoint even edge set. Its positive weight sum is no larger than the full vacuum polynomial. Assigning paths can overcount the original boundary configurations, which gives the upper inequality \(G_F(x,z)\le\sum_{\gamma\subset F}t^{|\gamma|}\). This is a finite positive-series argument valid at every positive coupling. It is not a claim that the deterministic full cubic graph is in its high-temperature uniqueness regime.

Here every contributing \(x\in A_R\) is at least \(2R\) from the plane, so \(x\ne z\) and the zero-length path case is absent. A length-\(d\) self-avoiding path has distinct edges, and from any start there are at most \(6\cdot5^{d-1}\) such paths. A path in the realized root component has all its total-current edges positive. Dropping membership in that specific root component only enlarges the event, so SV15 applies without conditioning on the component or changing its source law.

Each path has one endpoint already. Summing the paths to plane vertices and then enlarging to all endpoints therefore costs no extra \(|\Pi|\). Nonnegative Tonelli inside the original critical law gives exactly the prefactor and series

\[
 \frac65|A_R|\frac{s_us_v}{C_{uv}}
       \sum_{d\ge2R}(10\beta t)^d.
\]

The fixed profiles give \(|A_R|\le CR^3\), \(s_u,s_v\le CR^3\), and the original selected-source estimate gives \(C_{uv}\ge cR^{9/2}\). Their product is at most \(CR^{9/2}\), not a different source-averaged power. The series is at most \(\rho^{2R}/(1-\rho)\); its constant is scale independent. Markov at the deterministic level \(\rho^R\) gives the second SV13 bound with the stated power of \(R\). When the plane contact is empty, all these potentials are defined as zero and the same estimates remain valid.

The bound applies to all realized positive edge components. It does not assume that the actual component is a self-avoiding path, induced path, tree, or low-branch support. This is the precise distinction from the IP/LB support-family budgets used for context. It remains entirely consistent with an actual sourced current connecting its two bulk marks.

## 7. Small profile coefficients, the real retained mass and the linear fee: SV17–SV22

The inequality \(U_0(S)V_0(S)\ge u_R(a)v_R(b)\) uses the two **actual** source marks in their complete component. It gives the event inclusion used in SV18. The endpoint mixture then bounds its probability by \(C_{uv}^{-1}\sum_{u_R(a)v_R(b)<\epsilon}u_R(a)v_R(b)G(a,b)\). There are at most \(CR^6\) nonzero source pairs, each coefficient in that restricted sum is smaller than \(\epsilon\), and \(G\le1\). The selected lower bound for \(C_{uv}\) yields \(CR^{3/2}\epsilon\). No sampled positive coefficient is claimed to have a uniform lower bound; the argument works for smooth profiles vanishing to arbitrarily high order at their support boundary.

With \(\epsilon=\rho^{R/2}\), the union of the large-potential and small-profile-mass exceptions has probability at most \(e_R=C(R^{9/2}\rho^R+R^{3/2}\rho^{R/2})\to0\). No independence between these two events is needed. On their complement and on positive contact, every source-bearing \(H_x\) is positive and at most \(\mathcal H_R\), so \(U_F\ge U_0/\mathcal H_R\) and \(V_F\ge V_0/\mathcal H_R\). This proves the first bound in SV20.

For the remaining normalization, GKS and the diagonal terms give \(V_p\ge|\Pi|\ge c_LR^2\), while \(C_{uv}\le s_us_v\le CR^6\). Thus the ratio is bounded below by \(c_LR^{-4}\). Combined with the two good-event levels, this yields \(B_R\ge c_LR^{-4}\rho^{-3R/2}\). If \(\lambda=\log(1/\rho)\), the logarithm of this expression is \((3/2)\lambda R-4\log R+\log c_L\ge\lambda R\) at all sufficiently large radii for the fixed \(L\). No lower bound for the actual likelihood \(L_F\) is inferred from the bound for its majorant.

The numerator gate \(1_{M>0}1_{\mathsf D}1_{S\subset\Lambda_N}\) is between zero and one. Its mass inside the exceptional event is therefore at most \(e_R\), regardless of how the gate correlates with potentials, density or count. The good gated mass is at least \((m_N-e_R)_+\), proving SV21 for **every finite \(N\)** with the same exception and large-\(R\) threshold. This includes empty retained sectors and requires no new typicality assumption or normalization by the retained mass.

For the specified PS box, the union bound loses only the original \(Q_{uv}(M=0)\le C/L\), the low-branch probability \(Q_{uv}(\mathsf D^c)\to0\), and the PS11 escape probability at most \(CR^{-3}\). The second assertion of LB21a needs care: its dense test is independent of the queried patch multiplier. LB first bounds the low-branch event by \(C_LR^{1/2}\Theta^{4R}+C/L\), takes the selected-radius limsup at each fixed \(L\), and then sends \(L\to\infty\) for that same patch-independent event. Its resulting probability convergence is an input valid in SV at any subsequently fixed \(L\); no \(L(R)\) is selected. PS's deterministic box is likewise chosen after the original law is constructed. These facts give the first SV22 limit and then the second by SV21.

For sufficiently large fixed \(L\), \((1-C/L)_+>0\). On a stipulated vanishing-defect branch, \(J_R\to\infty\), while the inherited SM10/HE bound gives \(J_R\le(3/2)\log R+C\). A positive linear lower bound for this budget therefore makes \(\mathcal C_{R,L,N_R}/J_R\to\infty\), in the ordinary extended sense if necessary. In fact the finite-\(N_R\) budgets are finite at each radius. The original budget bound and mass conclusions do not require a collapse branch; only the comparison to the challenger's target logarithm does.

## 8. Limit order, scope and the exact unpaid quantity

All finite current identities are proved first in genuine free outer volumes with fixed finite physical sources, \(R,L\), and the required finite edge set or full record collar. The original free-state law and its source normalizers are obtained first. The bounded occupation cylinder inequality is then used directly in that law, followed by the nonnegative countable path sum. The spatial restriction \(N_R\), exceptional thresholds and the count entropy are functions of this already defined scale's original law. The selected-radius limit is at fixed \(L\); \(L\to\infty\) remains last in the original challenger. No rate uniform in the outer exhaustion is required, no entropy expectation is passed through weak convergence, and no new all-real-radius assertion is present.

The new result is a correct obstruction to paying PS16 by the **particular** positive logarithmic majorant in SV10. It strengthens the earlier worst-case source-move warning in a specific way: the author proves that this newly specified majorant actually has linear original-law cost on the retained sector, instead of pointing to a rare support or merely counting path length. It is neither a general impossibility theorem for source comparison nor a positive payment of the original fine-count KL. The comparison to old sources is bounded to the inspected bodies, not a repository-wide or literature-wide priority claim.

The remaining density can still be written with the original vertex-support activities as

\[
 \ell_N(k)=E_{Q_p}\!\left[
 1_{\mathsf D}1_{S\subset\Lambda_N}
 \frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)}
 \ \middle|\ M=k\right].
\]

Its target is the unchanged \(\sum_{B,k\in B}\mu_N(k)\log[\ell_N(k)/(\mu_N(B)/q_B)]=o(J_R)\), with all compact bins and the entire overflow bin. Neither SV9 nor SV21 estimates that within-bin relative variation. A cancellation after averaging source insertions, or between count and bin logarithms, remains logically possible. A lower bound on \(\mathcal C\), where those cancellations have been discarded, cannot decide it. The proof explicitly leaves it open and makes no claim of positive original fourth defect, non-Gaussianity, uniqueness of the scaling law or conformal covariance. All O1–O5 remain OPEN.

## 9. Personal source reading, identity and certification boundaries

The following are my actual fresh semantic readings for this SV review. Every full body includes its proof, limitations, attribution and provenance text. The two PVC entries are deliberately partial at the whole-file level: their adopted component-likelihood supplement and its entire corresponding appended review were read, not the rest of those older multi-topic files. There are **19 freshly read complete mathematical bodies and 2 partial bodies, totaling 5482 distinct mathematical LF**. Repeated directed readbacks are not counted twice.

| Source ID | Actual fresh reading | Operative use or boundary |
| --- | ---: | --- |
| LM / LM-review | all 292 / all 228 LF | Original activities, physical source normalizers, complete exterior factor and tree-only comparison; de-duplication. |
| LB / LB-review | all 531 / all 321 LF | Original selected-source and dense-support conventions; LB21a's full-mass conclusion and its patch-independent event; LB22 passage. |
| CS / CS-review | all 393 / all 213 LF | Labelled-copy incidence count CS5–6; the distinct cyclic port-product failure and its precise nonmacroscopic scope. No checker or polynomial certificate rerun. |
| SM / SM-review | all 262 / all 265 LF | SM1–2 original fine-count target, local source-move limits and SM10's logarithmic comparison. The full multi-manuscript review was read; only its SM review is an adopted input here. |
| PVC / PVC-review | LF 805–939 / LF 221–260 | Component-likelihood supplement 53–61 and its entire corresponding appended review; original weights, repeated root, fixed-source passage. No whole-file or primary-ancestry re-audit claimed. |
| CB / CB-review | all 347 / all 210 LF | Unconditioned plane reference, unnormalized dense measure, full bins and signed entropy chain. The full multi-manuscript review was read; its other NS reviews are not SV premises. |
| C / C-review | all 292 / all 207 LF | Probability reference on positive counts, conditional Jensen and the \(1/e\) signed-negative-part allowance. |
| IP / IP-review | all 289 / all 210 LF | Original source normalization and exactly the reviewed rational \(\beta_c<13/50\) input. FSS and its separate computational certificate remain inherited. |
| RL / RL-review | all 403 / all 324 LF | Original same-reference complete-record target, bulk cap-kernel boundary and de-duplication. I remain RL's author; its old review is not a new vote. |
| PS / PS-review | all 256 / all 77 LF | Actual spatial cutoff, original \(\mu_N\), PS11 escape and PS16 unpaid term. I remain PS's author; root's old review stays separate. |
| loop-scope | all 187 LF | Scope comparison only: overlap spins, transformed couplings and global loop factor are different objects. Not a theorem premise and no nonexistent independent review inferred. |

The 17 mathematical repository bodies above were independently fetched in full through the GitHub plugin at the single fixed ref `fd30ff03533c09904cedccfe17214e983ef4e95e`. For each, I checked the returned blob, recomputed the full UTF-8 SHA256 and Git blob, and compared the bytes both with the exact original source path and my separate review snapshot. The old RL/RL-review/PS/PS-review scratch freezes are separately byte-bound without inventing a remote ref for them. Two additional repository source-location JSON files were independently fetched and matched for navigation identity, not promoted to mathematical proof reading. The 19 fresh full-body comparisons all passed and are individually retained under `remote-checks/` and aggregated in my remote verification file.

I also freshly read all 349 LF of my unchanged older PS16 intake source ledger to identify my personal prior reading history. The direct mathematical bodies needed here were subsequently freshly read at the scopes above, so no full-source reading in this tally is borrowed from c, root or an old reviewer. Older PS acceptance/ledger/freeze files and the remaining auxiliary paths were reidentified; their full historical reading is not relabelled as fresh SV reading. The parity-core navigation file is not an SV premise and has no new semantic reading from this reviewer. Root AGENTS retains its previously fully read exact identity; AGENTS2 was not accessed.

The initial and final guards cover all four author objects and 33 pre-existing source/auxiliary objects, plus my 21 separate source snapshots at the final check. All identities remain unchanged. This covers provenance only; hashes and a previous PASS are not a substitute for the mathematical checks above. No other unit, canonical file, existing freeze or Forum item was modified. No primary paper, unread new candidate or arbitrary auxiliary source was silently imported.

## Final disposition

The complete frozen SV-v1 is accepted as a correct bounded result about the actual cost of its specified source-potential entropy upper bound. SV4–10's finite representation and comparison, SV14–16's actual two-current marginal bound, and SV17–22's coefficient-tail and retained-mass use all preserve the model and normalizers. Its failed majorant remains distinguishable from the true fine-count KL and from physical current connectivity. The necessary revisions, optional revisions, unresolved objections, mathematical repairs and added assumptions are all zero.

Only my new review directory was written. Python was used through `uv run --offline python` solely for text, JSON, byte counts, identity comparisons and actual-time bookkeeping. No received script, mathematical program, simulation, enumeration, numerical certificate or old checker was run. The separate freeze binds this report and its personal source ledger after actual complete readback; the author's subsequent acceptance, if any, must be an independent administrative act by c. This review itself supplies one new independent SV verdict and no new vote on RL, IC, PS or any original O1–O5 obligation.
