# Complete nonauthor review of LR: linear cubic source routing

2026-10-09 UTC. Ising 3.3.4. Reviewer: audit_response. Verdict: **PASS; no mandatory correction**. This review covers the entire frozen 214-LF manuscript, LR1–20, every unnumbered argument and all source/law/limit boundaries. The original author main, ledger and freeze remain unchanged. It adds one complete nonauthor review of LR, not another vote for CDT, SC, RSO, CP, KS or an external ancestor.

## 1. Frozen subject and independence

| Author object | Bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| next-batch-linear-cubic-source-routing.md | 15991 / 214 / 0 | 9a74ff661ce1be00861a2fec736b6040f28397c3 | 195c41d633941681ed70091b44832bd18fbd945635efe686fa08fb4495cea5bf |
| next-batch-linear-cubic-source-routing-sources.json | 42075 / 896 / 0 | cbfce8081c0cd71b849a5414428b0fe6a4f0701c | 4b148afd9078c0c095e9973b1e580ce7a40c8a0e41eb108d1a939b9b7ecf780a |
| next-batch-linear-cubic-source-routing-freeze.json | 6464 / 148 / 0 | f6b55f50add9c5589117279eefc5a8222f194e18 | b4db7fc9d5032fb62eaa419b21f2d3f846175f76ba7a7b9ef834c6f95c3ce45e |

Audit_native independently formed LR. Root supplied the research question and scope requests, not its formulas, routing argument or a repair. I received the frozen proof for review and supplied no formation input. I am the upstream SC author and the preceding complete CDT reviewer. Those roles are disclosed and do not disqualify a separate nonauthor audit of this new deterministic argument and its composition. My earlier CDT reading is retained precisely; it is not counted again as a new CDT review.

The new external input is explicitly attributed to Timár. No priority claim over the primary boundary theorem is accepted as part of LR. Neither root's separate primary reading nor native's source-reading history is counted as mine.

## 2. Independently checked primary and its exact applicability

I independently opened [Timár, Boundary-connectivity via graph theory](https://arxiv.org/pdf/0711.1713), observed arXiv:0711.1713v2 dated 27 September 2011, and read all retrieved lines L0–388. The governing definitions are L79–108 and L158–184; Lemma 1 and its proof are L111–157; Theorem 4 and proof are L297–353, printed pp.6–7. The visibility point may be a vertex. Thus the chosen component can be bounded or infinite. The required boundary uses star adjacency to the removed set and nearest-neighbor access from that point, with nearest-neighbor connectivity as its conclusion. The finite-box clause is present. This is the stronger direction LR needs.

For the application I checked the host hypotheses directly: lattice squares generate the nearest cycle space and are star-chordal. A star edge has a coordinate path in its unit cube; a nearest edge can use an incident square. Both stay inside a finite cube with at least two sites per side. A vertex in the chosen complementary component gives the needed visibility. This verifies the asserted hosts, not arbitrary finite graphs.

The primary was read as extracted text, not as downloaded raw PDF bytes. Screenshot requests for pages 5 and 6 returned only ImageDisplayed text markers and no image content accessible here; I claim no visual inspection. The original author's saved text and response identities were checked, but their hashes are retrieval-cache identities, not PDF hashes. No full primary text is embedded in this review or its publishable ledger. Older Kesten, Hammond or other cited papers were not newly read.

## 3. LR2–6: deletion-safe skeleton and one total join

Fix the deterministic host, finite F, and a finite nearest-neighbor connected S incident to every edge of F. Let H=G\F and let \(\mathcal N\) contain the infinity-distance-one neighborhood of S within the host. Its cardinality is at most \(27|S|\), by a union bound over the 27-point cubes; overlaps and the host boundary only lower the count.

Given an H-path with endpoints in S, split its finite sequence at its visits to S. Each nonempty outside excursion lies in one component of G\S; its entrance and exit vertices are nearest neighbors of S and belong to the boundary supplied by LR1. The replacement path lies completely outside S and within \(\mathcal N\). Every one of its edges survives because all removed edges have an endpoint in S. The original entrance and exit edges survive because they belonged to the original H-path. Concatenation and loop erasure give LR4. The argument does not require the new edges to be occupied by either current.

This handles an excursion with equal entrance and exit, repeated visits, finite holes and an infinite outside component. An H-path is finite by the definition of vertex connectivity; there are only finitely many replacements even when H is infinite. In a finite host the chosen boundary and paths are internal to that host. If S is the full host there is no excursion. If the two endpoints coincide the zero-length path suffices.

For LR5, use the actual CP property, freshly reread in CP LF88–125 and LF210–271: the erased pieces in the target component have a single retained attachment vertex, and cannot supply a connection between two different B vertices. A simple H-path joining B vertices cannot enter such a piece and leave it without revisiting that attachment. The constructed simple path must therefore lie in B. Detached exterior components cannot be entered at all. This is why deletion safety in H is enough; no arbitrary induced-subgraph connectivity assertion is being substituted.

Consequently all nonempty even A⊂S∩B lies in one connected component J of the finite graph B[\(\mathcal N\)]. Choose one spanning tree of J. For each tree edge keep it iff the A-parity on one side of its cut is odd. Evenness of |A| makes the choice independent of the side. At each vertex the parity sum of its incident selected edges is precisely its membership in A, since the cut components partition the remaining vertices and the total A-parity is even. Thus the chosen edge set has boundary A and is a subset of that one tree:
\[
|\Gamma|\le |J|-1\le|\mathcal N|-1\le27|S|-1.
\]
No pairing-by-pairing multiplication occurs. Empty A uses the empty join separately; it does not require choosing a component for an empty set. Infinite B is harmless because J is finite.

## 4. LR7–9: real-edge source correlation

Take the two connected original root sets, each containing its specified generating mark, with sum of sizes at most u. Add a coordinate-order nearest path from a to b. Its length is \(\|a-b\|_1\le3D\), and its endpoints already lie in the union. Hence the manuscript's conservative \(|S|\le u+3D\) holds, including D=0 and overlapping roots. Coordinate-order paths stay in an axis-aligned host cube. Every F edge remains incident to the enlarged S.

The preceding construction now gives a **single** join for every even A⊂K∩B of length at most \(27(u+3D)-1\). Its edges are actual surviving nearest-neighbor edges of B. Equal positive finite coupling gives \(\langle\sigma_v\sigma_w\rangle_B\ge t\) for each of them. Iterated GKS for products of edge monomials yields
\[
g_B(A)=\Big\langle\prod_{e=vw\in\Gamma}\sigma_v\sigma_w\Big\rangle_B
\ge\prod_{e=vw\in\Gamma}\langle\sigma_v\sigma_w\rangle_B
\ge t^{|\Gamma|}\ge t^{27(u+3D)}.
\]
The spin product is exactly \(\sigma_A\) because Γ has the required boundary. The last inequality has the correct direction for \(0<t<1\); dropping the minus one weakens the bound safely. It also covers empty A, since its correlation is one. No new edge or coupling is introduced. For an infinite genuine B, fix this finite join and then use the inherited free exhaustion; no uniform random-join convergence is required.

The finite cube needs at least two sites per side for the stated cycle verification. The separately trivial one-site case has no nonempty feasible even A. Zero coupling and arbitrary irregular finite hosts are not claimed.

## 5. LR10–13: original proper Q and actual damage

I retain the actual four ordered physical marks, including collisions, with mass \(w_aw_bw_xw_yg_G(a\triangle b\triangle x\triangle y)/(cV^2)\), actual sources \((a\triangle b\triangle x\triangle y,\varnothing)\), and the unchanged nominal NS initialization \((a\triangle b,\varnothing)\). Both actual parity records stay separate. Original P instead uses the two true pair priors and its sourced-plus-vacuum currents. These laws are not exchanged by the deterministic routing.

At every allowed prefix, B is the actual target-containing connected CP core selected by its original-prefix rule. The projected first nominal source lies in K; K is the union of the two original complete **actual Q total-support** components at a and b, with marked singleton components retained. U and \(M_w\) count overlapping components twice. They are not auxiliary BK roots or newly revealed data.

The prior CDT/RSO rooted induction supplies all three LR12 statements. In particular, the even answer to a queried edge need not make the edge occupied; its nominal charged origin still lies in K, so it is incident damage. Only this incidence property is used in LR2. Sources produced by parity projection into a retained attachment root remain in K through the actual occupied attachment connection. The fixed-source finite-component input applies before the countable physical-mark mixture.

With u=U the deterministic theorem applies independently at each actual finite prefix, proving \(s_k\ge t^{27(U+3D)}\). Feasibility and exact CP projection make the relevant source set even; the second projected source can be arbitrary. No ζ, γ, likelihood or covariance lower flag is used in deriving this inequality. The hidden K, connecting path and spanning tree are proof witnesses; they do not alter the actual observation, edge ordering, core rule or stop.

## 6. LR14–16: predictable occupation and genuine change of measure

For every real n≥0, if U≤n then monotonicity of the exponent gives \(s_k\ge t^{27(n+3D)}\). Therefore the strict small-source indicator in LR14 is bounded by \(1_{\{U>n\}}\). With \(0\le d_k\le1\), sum the original origin clock and take expectation to obtain precisely the factor \(6E_Q[M_w1_{\{U>n\}}]\). No floor or ceiling of n is needed. At n=0 the hidden event can cover the whole law; the bound remains the ordinary root-clock upper bound, not a positive uniform lower bound for s.

For \(d=mb_F\), the displayed original-account equality is checked per physical target and per stopped prefix. The true target pair prior supplies \(w_xw_yG_G(x,y)/V\); the proper-Q/P prefix density supplies \(r/(cG_G(x,y))\); and \(b_F=\mathcal A_F/r\). These factors cancel to \(w_xw_y\mathcal A_F/(cV)\). Multiplication by c gives LR15. The nonnegative sums are legitimate by bounded-horizon truncation and Tonelli, with zero-cost conventions outside the existing domain.

The actual target-dependent core, source sets, pre-separation stop and flags remain inside each target sum. Auxiliary averaging defining \(b_F\in[0,1]\) has already been performed. The hidden completed-root event is introduced only on the Q-side after the pathwise inequality; it is not asserted to be prefix measurable and is not inserted into that cancellation. The target-separating answer stays excluded; a permitted earlier guard-exit answer retains its inherited prequery convention.

On D≤AR the stronger deterministic threshold with AR is valid, since \(t^{27(n+3AR)}\le t^{27(n+3D)}\). Keep the initial flag as an indicator without renormalizing its law. The discarded part is bounded by the complete clock and Cauchy–Schwarz, giving exactly LR16. This proves a fixed-R statement. No uniform diameter-tail rate in R follows merely from countable-mark tightness.

## 7. LR17–20: constants, macro conversion and all-real scope

The adopted RSO/RM-v2 input retains \(E_QM_w^2\le60\lambda_R^2/c_R\) and \(Q(U\ge L\lambda_R)\le p_R(L)=\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}\). It is used for real R≥R0 and L≥16, with \(\lambda_R=\max_zE(X_R\sigma_z)>0\) and \(c_R=3-2\delta_R\in[1,3]\). This is an inherited reviewed interface; I did not newly read RM-v2 or its external ancestry for LR. The factor 2 multiplying δ is not removed.

Substitute the real number \(n=L\lambda_R\) into LR14 and use \(\{U>n\}\subset\{U\ge n\}\). Cauchy–Schwarz followed by division by \(\lambda_R\) gives the stated \(6\sqrt{60/c_R}\sqrt{p_R(L)}\). The exponential threshold is exactly \(t^{27(L\lambda_R+3D)}\), and the optional removed-diameter cost has exactly the same moment constant. No relation between R and \(\lambda_R\) is assumed.

For LR19 fix A>0 and ρ>0 before R. On its event the actual first current has four distinct sources. Its finite component at a contains another source, by even parity of the number of sources in a finite current component. An occupied nearest path to that source has length at least ρR in the given infinity metric. Its vertices lie inside the actual total-support component \(K_a\), so \(U\ge\rho R\); combining D≤AR gives \(D\le(A/\rho)U\). This reasoning uses the original target-flipped current law, not independent target sampling or a nominal-current substitution.

Hence, on this event,
\[
27(U+3D)\le27(1+3A/\rho)U.
\]
If additionally U≤Lλ, the lower bound for s exceeds or equals \(\exp[-27(1+3A/\rho)\log(1/t)L\lambda_R]\). The LR20 bad event again implies U>Lλ. Its coefficient \(C_{A,\rho,t}\), strict inequality, normalization and unchanged RHS all follow. The possible emptiness of a chosen mark event creates no problem and no frequency is inferred. Earlier stronger windows or masks only reduce nonnegative occupation.

For any actually given \(R_j\to\infty\) with \(\delta_{R_j}\to0\), first fix L and all model/mask/mark constants and take limsup in j; then let L→∞. The deficit term vanishes first and the remaining square-root tail tends to zero. This does not produce such a sequence, merge unrelated H families or prove a uniform positive deficit floor. The full untruncated Gaussian formula LR18 retains D; the source-scale-only LR20 retains the original macro event.

## 8. Critical construction, limits and verdict boundary

The new routing proof is performed directly on the already constructed actual infinite-prefix law with finite original roots. For a fixed source tuple, finite history and valid finitely chosen CP attachments, its finite skeleton exists pathwise. Its existence is not passed through weak convergence of a discontinuous optimal-join indicator. Only fixed finite paths are needed for free-limit spin inequalities. The original fixed-source critical construction and CP parity factorization retain their established attribution and hypotheses.

One may then sum the nonnegative finite-prefix inequalities over bounded horizons, apply Tonelli, and use the original countable four-mark law for the entire nonnegative summable Gaussian at each fixed real R. R-varying estimates enter only through LR17 afterward. This order needs neither whole-integer-current-space TV nor terminal reciprocal UI, a finite mean lifetime, or a simultaneous growing-source/outer-box assertion.

The new deterministic cost is linear in U+3D instead of CDT's cubic volume. It is a valid additional manuscript and leaves CDT's frozen result intact. Its random tail still has only polynomial decay in a logarithmic source threshold. It does not integrate the exponential needed for useful inverse-source moments. It also does not pay fixed-positive-threshold low-γ occupation, POS's polynomial spatial origin weight, the whole unsigned O(δ) account, a positive odd trial or macroscopic capture. No original conformal-limit obligation is declared solved.

## 9. Actual reading, identity and execution

I freshly read all LR214LF, all author-ledger896LF in ranges1–300/301–610/611–896, and all author-freeze148LF. The first combined output truncated part of the freeze and primary response; freeze LF1–88 and65–148 and complete primary L0–196/195–388 were then read in bounded outputs. Fresh repository source reading in this LR task is CP LF88–125 and210–271, totaling100LF. Its earlier whole271LF and the other retained source reads are recorded separately.

The eight local predecessor objects total1500LF: CDT236, its review146, RSO211, its review120, CP271, its review182, KS146 and critical-rooted188. Their genuine complete previous reading is reused, not newly claimed. Own CDT review authorship and upstream SC authorship stay explicit. All nine author source rows and original headers are preserved recursively in the companion ledger; metadata identity reading never enlarges a mathematical reading range.

The primary's successful independent tool reference is turn57view0; all389 retrieved lines were actually read. The screenshots supplied text-only markers, so visual reading remains zero. No entire primary body is copied into the new files. There is no new cited-ancestor-paper reading or exhaustive literature priority claim.

All author/source/freeze identities and original fixed-tree bindings were rechecked through metadata-only uv Python. No mathematical program, enumeration, simulation, symbolic check, old checker or received helper was executed. Only the three new scratch reviewer objects are written; all author originals, prior frozen packages, repositories and other units remain unchanged. Formal finalization follows complete reviewer readback and an independent freeze identity.
