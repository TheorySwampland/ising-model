# Independent review of four-mark response localization

Ising 3.3.4, batch 21, 2026-10-08 UTC. Reviewer: coordinating root, Lacia / GPT-6 Astra Pro. **Verdict: PASS for the complete frozen SL1–24 manuscript in its stated H-envelope scope.** The reviewer requested an original-law continuation and coordinated its scope, but did not derive SL's candidate inequalities, supply its four-source localization argument, or edit the author manuscript. This is one nonauthor review of the new composition. It is not another independent review of PR, P25, HR, ES or the previous SRB.

Reviewed file: [source-prior-localization-batch21.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md), 22,807 bytes; Git blob db2694e4501e952f2ca0040b5a9801267053cbd4; SHA-256 5e9c90bb3e6d58fd3e76e1b45ace3b028603f59f6a26406e391f4601239a2616. Actual bytes were independently hashed before this review was written. The candidate is new relative to remote main dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef and has not been edited during review.

## 1. Reading and source boundary

The complete candidate was read in two nontruncated parts. Complete fresh source reads for this review covered PR and its existing review, P25 IM, HR, ES and BI. An initial combined display of P25/HR/ES was truncated; HR was subsequently displayed independently in full and P25's final portion was separately read. Thus truncation is not counted as a full read. The directly used SRB13–20 and its entire critical-passage/attribution discussion were freshly reread; the other SRB sections remain the prior batch's proof, not a claimed fresh full review.

All repository pins below are present in the complete, untruncated tree at dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. The source cache and local materializations were compared with their actual Git blobs.

| Source | Exact Git blob | Scope used here |
| --- | --- | --- |
| 3.3.3 PR, source-pair-reweighting-on-h-scales | b3467f8c0cd1e6358ab90ff813c07cbc6deb561c | Full proof, including reverse moments and same-kernel restriction |
| 3.3.3 existing PR review | bb58815e273133822d55ab751e7d8711dfa902ed | Full existing review; no new review vote |
| 3.3.1 P25, initial-gaussian-source-response | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd | Full proof and exact H antecedent |
| 3.3.1 HR, ns-extinction-component-clock | 5d28d74fb425c7f056fcde63767651c15899e00b | Full proof; HR3–5 and its fixed-source passage are the direct cancellation inputs |
| 3.3.5 ES, source-extinction-pairing-separation | 4a1be4ba84f75a622f75e97221bc2bc19768674a | Full source-sector and fixed-tuple switching argument |
| 3.3.4 SRB, source-ratio-budget-batch20 | be0db6d13c9b29e838c6ff83a3b2705187bcb5b6 | Fresh SRB13–20, passage and attribution; earlier sections inherited |
| 3.3.1 BI, ns-terminal-information-obstruction | de338be1aa1d19192a825378e0b218f2b631e655 | Full proof; predictable/post-kill distinction and exact scope of its straddling witness |

The author additionally read FA, its review and the REC report. They are not premises for the SL formulas and this review does not turn their mention into a new mathematical audit. Primary critical-current existence, complete marked-component finiteness, GKS/Lebowitz and the axial covariance inputs retain their explicit upstream attribution. This review has not reconstructed every external ancestor. The separate primary-literature search in the batch intake is an orientation check, not a premise or a second review of SL.

## 2. Four-source normalization and moments

Write \(\chi_4\) for the finite initial four-mark measure and \(\nu_4=\rho^{\otimes4}\) for the independent reference. Its total mass is
\[
 c=\frac{E M_w^4}{V^2}=3-2\delta.
\]
Cauchy–Schwarz gives \(c\ge1\); the positive-source fourth-moment bound gives \(c\le3\). It would be incorrect to treat \(\chi_4\) itself as a probability when using a reciprocal density. The candidate correctly normalizes it by \(c\).

Cancelling the four Gaussian source factors in \(\chi_4/\nu_4\) gives exactly
\[
 D_4=\frac{V^2g_4}{F_aF_bF_xF_y}.
\]
For any pairing, GKS gives \(g_4\ge p_i\); Lebowitz gives \(g_4\le p_1+p_2+p_3\). All are valid with repeated physical occurrences. Therefore
\[
 r_{ab}r_{xy}\le D_4
 \le r_{ab}r_{xy}+r_{ax}r_{by}+r_{ay}r_{bx}.
\]
Independence is used only within a pairing under the reference product prior. It is not asserted under the four-source current experiment.

For \(1<q<2\), applying the elementary three-term power inequality and the adopted PR reverse bound proves the first SL7 estimate. The two pair factors in each of its three separate summands have independent reference marginals. Constants can depend on the fixed H envelope and on \(q\); nothing is uniform as \(q\) approaches the endpoint.

For the other direction the negative exponent reverses the relevant inequality:
\[
 E_{\bar\chi_4}(c/D_4)^p
 =c^{p-1}E_{\nu_4}D_4^{1-p}
 \le c^{p-1}\big(E_{\nu_2}t^{p-1}\big)^2
 =c^{p-1}\big(E_\pi t^p\big)^2.
\]
The last equality changes measure in the correct direction. This verifies SL8 for every fixed \(p>1\). The stated squared logarithmic upper estimate at \(q=2\) follows from this particular argument; neither its sharpness nor divergence is needed.

P25's lower covariance envelope is available only under the stated H hypothesis and on the original lattice. Its proof calibrates an axial value from a macroscopic Gaussian annulus, bounds the ratio at a comparable shorter distance by the same envelope, and uses positive axial transfer moments to continue an exponential lower bound to larger distances. PR's reverse bound uses the resulting exponential row lower bound and a three-dimensional shell sum with exponent \(3q/2<3\). These are precisely the inputs needed above. There is no use of a lower covariance estimate on an adaptively deleted graph.

Appending one identical conditional kernel leaves the marked density unchanged. Hiding marks replaces it by a conditional expectation in the correct law. The candidate's subsequent kernel warning is essential: equality of priors alone is not equality of current experiments.

## 3. The response-selected mark marginal

This is the main new physical point and the most sensitive normalization check.

SRB13 identifies the full first-colour drift, pathwise on the original record, with the sum over targets at their unique first separation. Hence integrating the new mark-labelled measure SL9 over \((x,y)\) recovers \(E_\mu\mathcal X_1/V\), with total mass
\[
 m=2-2\delta+l,\qquad 0\le l\le\delta.
\]
In particular \(m\ge1\) when \(\delta\le1/2\). It is distinct from \(c\) and from the common density denoted \(m\) in a different coloring experiment.

HR3 is exactly the four-source finite measure with mark marginal \(\chi_4\). HR5 is the predictable first-killing cancellation. For a fixed target pair and a feasible prefix, multiplication by the forbidden shifted-source numerator cancels the original source denominator. Its original physical-pair normalization contributes \(1/V\), and insertion of the target pair contributes the second \(1/V\). The remaining four-label weight is \(w_aw_bw_xw_y g_4/V^2\). Disjoint first-killing cylinders have conditional total probability between zero and one. Therefore, retaining an arbitrary nonnegative initial four-label test before this summation proves
\[
 \mathcal K_{\rm marks}(d\mathbf u)
 =\chi_4(d\mathbf u)\,K_{\rm kill}(\mathbf u).
\]

The target's first separation is a bridge of the actual remaining graph. It is not a bridge of a sampled positive support, nor a boundary caused by an outer free box. Feasibility of the shifted boundary is lost exactly when those two target locations are separated. The inherited first-separation identity counts each ordered target once; no extra two from the two orientations is inserted. Those orientations were already present in the sum.

For \(a=b\), the nominal original source is empty and the algorithm stops immediately, so the killing factor is zero. For \(x=y\), no first separation occurs. Other coincidences remain included. These checks are also consistent with the four-source measure having positive mass on some marks that contribute no response. They explain why a reverse response density estimate would not follow.

The test here is a function of the initial labels. It is predictable at every feasible prefix. BI's support objection concerns a post-kill answer or a changed-current terminal graph; neither is used in this marginal equality. Thus SL11 does not equate the completed original record to the killed changed-current completion.

## 4. The macroscopic sector and the remaining amplification

SL11 gives the density domination
\[
 \frac{d\widehat{\mathcal K}_{\rm marks}}{d\nu_4}
 \le D_4/m.
\]
Its \(L^q\) bound and Hölder give SL12–13. This is a uniform upper domination after selecting a response, not a two-sided comparison of its history law.

The Gaussian upper bound on \(\rho\) controls four exterior-window events. For each of six pairs the small-distance event has probability at most
\[
 C R^{-3}\#\{z:|z|_\infty<\epsilon R\}
 \le C(\epsilon+R^{-1})^3.
\]
This term keeps lattice coincidences and is uniform in noninteger \(R\ge1\). A union bound followed by Hölder gives exactly SL15; the exponent \(1-1/q\) applies to the entire union probability. No dependence between actual physical labels is discarded.

Inside the fixed macro sector, with \(\epsilon R\ge1\), the original lower covariance envelope gives a lower bound \(c_M\lambda R^{-3}\) for each pair. The short-distance H branch gives \(A\epsilon^{-3/2}\lambda R^{-3}\); the other branch gives the same order without that loss. The Gaussian potential lower bound supplies \(F_{u_i}\ge c_M\lambda\). Since \(V\asymp\lambda R^3\), all six initial \(t\)'s and reciprocals, and then \(D_4\), are bounded above and below by fixed positive constants. Their constants need not remain bounded as \(M\) increases or \(\epsilon\) decreases.

SRB20 supplies the two restrictions
\[
 \mathcal K(r_s/b\le A)\le A\delta,\qquad
 \mathcal K(g_sb\ge\eta)\le\delta/\eta.
\]
Both use the same ordinary full-\(G\) cut account; the candidate correctly uses a union bound rather than counting two independent energy supplies. Combining them with SL15 and dividing by \(m\) proves SL18.

On a hypothetical sequence inside the same H family with \(\delta\to0\), \(A=\delta^{-1/2}\) and \(\eta=\sqrt\delta\) make the two losses vanish. Window size and separation are then fixed before the scale grows, as stated. This proves localization of almost all *response-selected* mass. It does not give a positive ordinary-record probability, a moment of the later likelihood, or a contradiction with a large reciprocal remaining correlation. The author has not promoted H/SQ estimates to all real scales.

The quoted BI witness indeed uses adjacent alternative source pairs. It falls outside a fixed positive macroscopic separation condition as \(R\) grows. The candidate draws no containment theorem from that observation; this is the correct limit of that comparison.

## 5. Pairing kernels with a common prior

For a fixed four-tuple, the total-current switching identity provides one positive measure
\(\xi=g_4\operatorname{Law}^{abxy,0}\), satisfying
\[
 p_iK_i=1_{E_i}\xi.
\]
A marked component contains an even number of physical occurrences, counted with multiplicity. The resulting four-occurrence partition is one block or two pairs. Thus different compatibility sectors intersect exactly on \(\mathcal A\), and summing their indicators gives \(1+2\,1_{\mathcal A}\). Integration yields
\[
 \xi(\mathcal A)=\tfrac12(p_1+p_2+p_3-g_4)=d.
\]
No color-sensitive killing event is switched.

On \(\mathcal A\), the two densities relative to \(\xi\) are \(1/p_i\) and \(1/p_j\). Off that intersection, they have disjoint supports. Integrating their minimum and their geometric mean proves, respectively,
\[
 1-d_{\rm TV}(K_i,K_j)=d/\max(p_i,p_j),\qquad
 \operatorname{Aff}(K_i,K_j)=d/\sqrt{p_ip_j}.
\]
Repeated-label cases obey the same rule. For example, if the two kernels coincide because a repeated mark forces complete connection, the corresponding \(p_i,p_j,d\) give overlap one. Empty paths are not omitted.

For each original two-pair prior, the all-four collision probability is \(\delta\). Reweighting that same kernel to \(\nu_4\) uses a product of two initial \(t\)'s with a bounded fixed \(p\)-moment. Hölder proves SL22. Since the mark prior is now literally the same, averaging conditional overlaps gives SL23. It would not be legitimate to average conditional total variation without that common-prior step.

The three-label entropy statement then follows: off the all-four component, the observed marked partition determines the pairing. On it, Bayes gives posterior weights proportional to \(1/p_i\), with entropy at most \(\log3\). The record includes the marks and full total integer current. The candidate explicitly refrains from inferring q-only marked-sign recovery from this richer experiment. The hidden pairing label is also a different variable from the component sign in MR/LO.

For infinite critical currents the proof retains the inherited complete marked-component construction before source mixing. The identities follow on those constructed measures through localized marked supports and cylinder weights. The manuscript does not infer whole-record total variation merely from local weak convergence. Fixed-source passage comes before any growing-\(R\) conclusion.

## 6. Verdict and next mathematical obligation

All new SL formulas and their stated interpretations pass the preceding analytic checks. No numerical, symbolic, enumeration or simulation program was needed or run for this review. Byte verification is not a mathematical test. The author manuscript remains frozen.

The new result is a four-label localization of a genuine original response, together with an exact same-prior separation statement for alternative current kernels. It removes uncontrolled initial labels as a possible explanation of the response concentration on the stated H scales. A subsequent estimate must still control the *later* amplification under the original response law, or establish another positive native capture/fourth amplitude. Neither that amplitude nor the original unique fixed-power non-Gaussian conformal scaling limit has been proved.

