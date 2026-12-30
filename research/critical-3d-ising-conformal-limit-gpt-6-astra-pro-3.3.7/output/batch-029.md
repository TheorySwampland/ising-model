# Batch 029 — an explicit quenched uniqueness window for iid dilution

2026-10-12 UTC. Unit **Ising 3.3.7**. Scientific report on the complete IDU v2 manuscript and its actual accepted new review. Mathematical contributors: **root** and **audit_response**. This report records no batch-029 commit, remote update, Forum publication or final publication path count.

## 1. Result and relation to the original task

For an externally sampled iid induced subgraph of the nearest-neighbor lattice, this batch proves a quantitative extension of the zero-field uniqueness interval beyond the pure critical inverse temperature. The proof compares the **actual retained plus-boundary law**, establishes the fixed-environment infinite Gibbs laws, and makes the temperature statement simultaneous on one probability-one environment event for each fixed retention parameter. It does not replace the random graph by an averaged Hamiltonian.

The original task remains the undiluted critical canonical free model, with one fixed normalization \(c>0\), an exponent \(\Delta_\sigma\in(1/2,1)\), and
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x.
\]
The requested conclusion is a common non-Gaussian tempered-field limit for all positive real meshes, all real Schwartz mixed moments, the full scalar Osterwalder–Schrader package including clustering, smooth separated Schwinger kernels, unit Riesz two-point normalization, and full finite-image Möbius covariance including special conformal transformations. The conjunction is still **OPEN**. IDU establishes a theorem about an external iid experiment; it does not prove or refute that conjunction.

The complete proof is [IDU][IDU], Sections 1–10, IDU1–34 and all unnumbered arguments. The final new [review][REV] covers that entire object. Its actual [author reception][HAND] is now recorded, with the scope and source correction described below. No H2, Gaussian-branch assumption, \(E_\Delta\), susceptibility estimate or critical-continuity theorem is a premise of the new strict-window proof.

## 2. Exact physical law and the quantitative statements

Every ambient edge is an unordered nearest-neighbor edge of \(\mathbb Z^3\), with exponent \(\beta\sigma_i\sigma_j\), unit coupling and zero bulk field. Only finite \(\beta\ge0\) is considered. Write \(m^+(\beta)\) for the pure infinite-volume plus magnetization, and use the standard convention
\[
 0<\beta_c<\infty,\qquad
 \beta_c=\inf\{\beta\ge0:m^+(\beta)>0\}.
\]
Thus \(m^+(\beta)=0\) for \(\beta<\beta_c\). This strict-subcritical fact is the only pure-state vanishing input used here.

For a deterministic retained set \(D\), the actual finite plus law on \(D\cap\Lambda\) pins retained spins in \(D\setminus\Lambda\) to plus. Deleted sites inside \(\Lambda\) are not pins. Adding independent fair spins there only for comparison gives the normalized law with exponent
\[
 \beta\sum_{\{i,j\}\subset\Lambda,\ i\sim j}D_iD_j\sigma_i\sigma_j
 +\beta\sum_{i\in\Lambda,\ j\notin\Lambda,\ i\sim j}D_iD_j\sigma_i.
\]
Each crossing edge is counted once. The fair-coordinate factors cancel from normalized expectations. Accordingly \(M^{D,+}_{\Lambda,\beta}(x)\), and its infinite-volume limit \(M^{D,+}_\beta(x)\), equal the actual retained-site plus magnetization and are zero at deleted sites; both lie between zero and \(D_x\). No conditioning on root retention or division by \(q\) is present.

Let \(D=D_q\) have iid site retention \(q\in[0,1]\), independent of the subsequent Ising draw, and set
\[
 \beta_{\rm eff}(q,\beta)=\operatorname{atanh}(q^{1/3}\tanh\beta).
\]
IDU5–6 prove, at every finite \(\beta\),
\[
 \mathbb E_q M^{D,+}_{\Lambda,\beta}(x)
 \le\mu^+_{\Lambda,\beta_{\rm eff}(q,\beta)}(\sigma_x),
 \qquad
 \mathbb E_q M^{D,+}_\beta(x)
 \le m^+(\beta_{\rm eff}(q,\beta)).
\]
The first comparison is between individually normalized finite Gibbs laws; the second takes the volume limit at fixed source site, temperature and retention law.

Put \(q_0=(\tanh\beta_c)^3\). The explicit endpoint is
\[
 \beta_*(q)=
 \begin{cases}
 \infty,&0\le q\le q_0,\\
 \operatorname{atanh}(q^{-1/3}\tanh\beta_c),&q_0<q\le1.
 \end{cases}
\]
For **each fixed \(q\)**, one measurable event of \(\mathbb P_q\)-probability one gives uniqueness of the actual zero-field Gibbs specification on \(D_q\), and equality of its canonical free, plus and minus laws, **simultaneously for every real finite \(0\le\beta<\beta_*(q)\)**. With
\[
 \beta_c(D)=\inf\{\beta\in[0,\infty):\mu^+_{D,\beta}\ne\mu^-_{D,\beta}\},
 \qquad\inf\varnothing=\infty,
\]
IDU9 gives \(\beta_c(D_q)\ge\beta_*(q)>\beta_c\) almost surely whenever \(q<1\). Infinity is permitted. This is a lower bound on a possible nonuniqueness threshold, not an identification of that threshold.

## 3. Why the finite boundary comparison is valid

The finite GKS input is proved in the manuscript for nonnegative interactions and nonnegative, possibly nonuniform fields. For \(\nu_K\propto\exp(\sum_C K_C\sigma_C)\), \(K_C\ge0\), expansion gives nonnegative monomial expectations. With an independent copy and \(\tau_i=\sigma_i\sigma'_i\), the exact covariance identity is
\[
 Z_K^2\operatorname{Cov}_{\nu_K}(\sigma_A,\sigma_B)
 =\sum_\tau(1-\tau_B)\sum_\sigma\sigma_A\sigma_B
   \exp\!\left(\sum_C K_C(1+\tau_C)\sigma_C\right)\ge0.
\]
All inner coefficients and the outside factor are nonnegative. Repeated physical labels reduce by \(\sigma_i^2=1\). Differentiation therefore makes every monomial expectation nondecreasing in each nonnegative coefficient, including separately labeled factors with identical singleton support.

For one removed pair or singleton factor \(O\), let \(a=\nu_0\sigma_x\), \(b=\nu_0(\sigma_xO)\), \(r=\nu_0O\). In the tangent coordinate \(t=\tanh J\), the normalized expectation is
\[
 F(t)=\frac{a+tb}{1+tr},\qquad
 F''(t)=-\frac{2r(b-ar)}{(1+tr)^3}\le0.
\]
GKS supplies \(r\ge0\) and \(b-ar\ge0\), even in the presence of all other boundary fields. Finite independent coordinates can therefore be replaced one at a time by their means. Only separate scalar concavity is needed; no joint concavity or annealed partition-function substitution is used.

The inherited six-slot coupling is applied on the **whole lattice before choosing \(\Lambda\)**. Independent directed half edges \(H_{xy}\sim\operatorname{Ber}(q^{1/6})\) give
\[
 D_x=\prod_{y\sim x}H_{xy},\qquad B_{\{x,y\}}=H_{xy}H_{yx}.
\]
The site field is iid \(\operatorname{Ber}(q)\); the bond field is iid \(\operatorname{Ber}(q^{1/3})\); and \(D_xD_y\le B_{\{x,y\}}\) pathwise. The two derived fields need not be independent of each other. All six slots are retained even at boundary sites, so every crossing edge uses the same outside environment as the actual induced graph.

At a fixed outcome, GKS raises all induced internal and crossing coefficients to the bond coefficients. Each original crossing edge remains a separate singleton factor, even when several meet one inside vertex. Its tangent is an independent \(B_e\tanh\beta\) with mean \(q^{1/3}\tanh\beta\). Iterated Jensen thus gives coefficient \(\beta_{\rm eff}\) on each original factor. Only after averaging are coincident deterministic boundary fields combined. The result is exactly the homogeneous finite plus law in Section 2. Combining random boundary fields earlier would not justify this calculation.

## 4. Actual quenched Gibbs laws and the all-temperature event

The proof treats each deterministic \(D\), including disconnected and finite graphs. At finite \(\beta\), the retained-site heat-bath probability
\[
 \tfrac12\left[1+\tanh\!\left(\beta\sum_{y\in D:\,y\sim i}\sigma_y\right)\right]
\]
is increasing in neighboring spins and strictly between zero and one. Common updates give ordered finite stationary couplings under ordered boundaries. This is convergence in distribution of finite Markov chains, not almost-sure convergence of their sample paths. Coupling order at fixed interactions is kept separate from GKS comparison under changing interactions.

Larger plus volumes give smaller increasing-cylinder expectations. Increasing occupancy monomials span each finite cylinder algebra, so their bounded limits define consistent plus and minus laws; cofinality removes the choice of exhaustion. Their fixed finite-range conditional kernels depend only on finitely many retained neighbors. Passing the finite DLR identity against cylinder tests, then applying a monotone-class argument, proves the actual same-\(D\) DLR equations. The site magnetizations are measurable pointwise limits of bounded finite-environment functions.

In an ordered plus/minus coupling, the disagreement probability at a retained site equals its plus magnetization, by zero-field spin flip. Consequently, for each fixed finite ambient target \(A\),
\[
 \left\|\mu^+_{D,\beta}|_{A\cap D}-\mu^-_{D,\beta}|_{A\cap D}\right\|_{\rm TV}
 \le\sum_{x\in A}M^{D,+}_\beta(x).
\]
The coefficient is one for \(\|P-Q\|_{\rm TV}=\sup_E|P(E)-Q(E)|\). The finite-target law converges on a finite state space before this bound is passed to infinite volume. If all retained-site magnetizations vanish, every cylinder agrees; the boundary sandwich then identifies every DLR law, without a translation-invariance assumption. A one-root homogeneous criterion is not substituted for this all-site argument.

The canonical free state is constructed separately: add new independent fair spins, then new nonnegative edges, use GKS for even monomials and spin flip for odd ones, and pass consistent cylinder probabilities and the finite-range DLR equations. In the unique regime it equals the common extremal law. Empty \(D\) has its single empty-configuration law; at \(\beta=0\) the law is the fair product on retained sites.

If \(\beta_{\rm eff}<\beta_c\), the nonnegative variable \(M^{D,+}_\beta(x)\) has expectation zero and therefore vanishes almost surely. Intersecting over all countably many sites gives uniqueness at this fixed temperature. For one fixed \(q\), intersect further over rational \(0<r<\beta_*(q)\). This still has probability one. Fixed-environment GKS makes \(M^{D,+}_\beta(x)\) nondecreasing in \(\beta\), so every real \(0<\beta<\beta_*\) is dominated by a higher such rational \(r\) with zero magnetization. The separate \(\beta=0\) case completes the stated simultaneous interval.

For any fixed finite \(A\) and finite \(\beta\), the same proof also gives IDU32:
\[
 \mathbb E_q\left\|\mu^+_{D,\beta}|_{A\cap D}-\mu^-_{D,\beta}|_{A\cap D}\right\|_{\rm TV}
 \le |A|\,m^+(\beta_{\rm eff}(q,\beta)).
\]
Adding the same fair coordinates at deleted target sites makes measurability explicit without changing TV. This order-parameter bound supplies no unproved critical decay rate or growing-target estimate.

## 5. Endpoint and parameter limits

| Retention parameter | Certified interval and boundary |
|---|---|
| \(q=0\) | Empty graph; \(\beta_{\rm eff}=0\) directly, without evaluating \(q^{-1/3}\). All finite temperatures are covered. |
| \(0<q\le q_0\) | \(q^{1/3}\tanh\beta<q^{1/3}\le\tanh\beta_c\) for every finite \(\beta\), including \(q=q_0\). The endpoint is infinite. |
| \(q_0<q<1\) | Strict inversion gives \(\beta_{\rm eff}<\beta_c\iff\beta<\beta_*(q)\), with \(\beta_*(q)>\beta_c\). No assertion at the finite endpoint. |
| \(q=1\) | The full lattice is recovered and \(\beta_*(1)=\beta_c\); this theorem uses only the ordinary strict-subcritical interval. |

The nonunique set is upward closed because nonuniqueness is equivalent to positivity of some plus magnetization, and those magnetizations increase with \(\beta\). Its infimum is measurable using rational temperatures and countably many sites. The empty-set convention covers graphs with no nonunique finite-temperature regime. The theorem gives neither existence of a transition above the lower bound nor an upper bound, optimality, a percolation threshold or a zero-temperature claim. The probability-one event is for each fixed \(q\); a common event for uncountably many \(q\) has not been proved here.

## 6. Inherited sources and the corrected source description

The method is expressly credited to Ising 3.3.10 [IID][IIDP], at fixed commit `ebf4cedc367189b9a986ad778e154d7a9c007c38`. Its canonical main, blob `615582b90d2eca18aeb209d320f37ee351b6e65c`, was actually read in full, **219 LF**, including its native author-acceptance paragraph. Its full **320-LF** [review][IIDR], blob `e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8`, was also actually read; that review binds the pre-adoption mathematical freeze `4e21b937639e5907fb565b0855b86d223612b739`. IID6–12 already give the whole six-slot coupling and normalized tangent/Jensen calculation. Its original theorem controls nonnegative summable-source variances in canonical free states in its stated \(0\le\beta\le\beta_c\) range. IDU proves the plus-magnetization, all-finite-\(\beta\), quenched-DLR extension explicitly. The old vote is not a new IDU vote, and no global priority claim follows from this bounded comparison.

Our [IF][IF] was actually read in full, **159 LF**, at commit `fb22c4ebe822a3ba4c148fbdf56de3b2516a333e`, blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`. Its Section 2 already pays uniqueness at the original \(\beta_c\) on every deterministic induced graph with arbitrary fixed complementary spins and credits IHR. That qualitative critical-point result is not claimed anew. IDU's contribution is the explicit larger interval for iid deletion with the stated zero-field specification. IF's DSS and pure-critical-continuity route is not a premise here, and reading IF is not a new complete review of those ancestors.

The directly read research-paper GKS source is Grimmett's [*Correlation inequalities for the Potts model*][GR], arXiv:0901.1625v2: the model and required statements at extracted 44–202 and the complete relevant proofs at 227–380. Two Potts states with twice the Ising pair and field coefficients reproduce the present exponent up to constants. The elementary duplicated-spin proof is additionally checked against the [Friedli–Velenik author book][FV], general-interaction model and Theorem 3.49 proof at 4922–5176. A failed original Kelly–Sherman retrieval is not counted as reading that original article.

FV's actually read necessary domains also include finite heat-bath order/stationarity 6196–6344, Lemma 3.23 at 2203–2329, plus-limit construction 2384–2533, the homogeneous uniqueness proof 2658–2765, and the relevant critical conventions at 2788–3059. **The sole required v1 correction was attribution of the 2203–2329 passage:** it proves finite-volume boundary-order comparison, including free boundary conditions, not an infinite free-limit construction. The author reopened and actually reread that complete passage. IDU already contains its own complete infinite free-state proof, so no mathematical step or IDU1–34 changed. The v2 handoff preserves the original historical text and explicitly withdraws the incorrect source description. No full-book, unread-ancestor or PDF-pixel inspection claim is made.

## 7. Complete new review and actual author acceptance

| Frozen object | Exact identity used by this report |
|---|---|
| [Main v2][IDU] | **31,326 B / 354 LF**; Git blob `fc48a0fc38cad2adf7a8a1763d4fbe5979e8a6c8`; SHA256 `c28cf2915a0158da26e94ccf8a8905eed59821249fddc3d10343bf053a02b3cd`. |
| [Complete final review][REV] | **35,184 B / 194 LF**, 16 sections; Git blob `684732cd98ad4454242899c24346898210007ea8`; SHA256 `86572416cbc28e9e3432c55dab17b835d8b6127a793659375a8afb2205e8e6ce`. |
| [Final author handoff][HAND] | **21,875 B / 146 LF**; Git blob `7c696017564d744fdbf9068da32be30ee1c66460`; SHA256 `7025a57f9072d3a410ac4240cbca73ad54c71f9c9061a4dd9b186354fdeb4d12`. |

Audit_020 supplied the one new complete noncontributor, nonblind review. It actually assessed the entire final v2 main, all IDU1–34 and unnumbered proofs, and the complete 134-LF pre-acceptance handoff. Its final saved review was completely read back, rehashed, and then independently clocked at **2026-10-12 21:18:06 UTC**. The verdict is **PASS, no remaining required changes**. The v1 source correction and complete v2 reassessment are one review, not two independent votes. Prior source roles are disclosed in that review.

Audit_response then actually read the entire final review in ranges **1–65, 66–130 and 131–194**, checked all three frozen identities, and took a separate clock at **21:22:03 UTC** before recording **ACCEPT, without reservation**. Only handoff Section 9, LF135–146, was appended. That entire added section was actually read back, then identities were checked and independently clocked at **21:22:46 UTC**. The full pre-acceptance **18,603 B / 134 LF** prefix remains exactly blob `f56617678ab55fa90be21852a7294b012c8592ba`; its historical **14,849 B / 96 LF** prefix remains exactly `167407e80480a08d0db0f953df1d957cc0aa5203`. Main and review are unchanged. Frozen manuscript statements of pending review are their historical freeze status, superseded by this actually occurred reception, not silently edited.

Root and audit_response are contributors, so their reception or synthesis is not an independent mathematical vote. The source-description correction was verified by exact v1 reconstruction and whole-object v2 rereading, not merely metadata. No IDF028 theorem is used as an input, regardless of its separate status. This report records no unperformed root report reception or publication.

## 8. Remaining original-model interface

The useful advance is an explicit window where the actual externally iid induced graph has a uniquely identified zero-field Gibbs law, together with the finite/annealed magnetization and local-TV comparisons. It removes a boundary-law ambiguity for that experiment. It does not identify an original folded disagreement domain, a source-biased complete cluster, a current obstacle or any other correlated environment with the iid law. Doubled couplings and physical boundary modifications require their own comparisons.

In particular, no positive original conditional-variance fluctuation, plane response, compensated source-cluster deletion, lost-connection probability or capacity amplitude is established. The external critical shift does not supply such a bound. None of the original non-Gaussian, all-real-mesh, Schwartz-moment, full-OS or conformal requirements is discharged by that shift alone. These are retained as unproved interfaces, not declared impossible. No later candidate is included in this batch's mathematical adoption.

Only analytical proofs, actual source/document reading and byte/text bookkeeping were used. No mathematical program, simulation, enumeration, CAS or numerical test underlies this report. Other units, shared files and previously frozen main/review files were not changed by its author.

[IDU]: ../work/iid-dilution-uniqueness-window.md
[REV]: ../work/review-iid-dilution-uniqueness-window.md
[HAND]: ../msg/iid-dilution-uniqueness-window.md
[IIDP]: https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/iid-dilution-calibration.md
[IIDR]: https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch28-iid-dilution-review.md
[IF]: https://github.com/TheorySwampland/ising-model/blob/fb22c4ebe822a3ba4c148fbdf56de3b2516a333e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md
[GR]: https://arxiv.org/pdf/0901.1625
[FV]: https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf
