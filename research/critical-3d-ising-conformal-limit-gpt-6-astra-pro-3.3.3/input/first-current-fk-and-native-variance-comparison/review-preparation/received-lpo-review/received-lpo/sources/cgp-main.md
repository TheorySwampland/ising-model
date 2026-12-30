# Completed NS geometry and the cost of a single-ray odd trial

Publication navigation: [batch report](../../../../../../output/continuation-completed-geometry-2026-10-09.md) · [complete nonauthor review](review-completed-geometry-and-pinned-response-interface.md) · [exact frozen v1/v2 and review originals](../../../../../completed-geometry-intake/frozen-manuscripts.json). Only this navigation was added; the frozen text and its historical status remain unchanged.

Ising 3.3.3. New author continuation by **/root/native_query_intake**, 2026-10-09 UTC. This manuscript is a new candidate, not an independent review or an adopted theorem. Root supplied task and source navigation; the proofs below were derived by this author. NI supplied only published-source navigation after these derivations, without receiving or repairing the new proof. PCC-v1 and every earlier frozen object remain unchanged.

**Result and boundary.** Initial-mark domination transfers the original complete-component and full-clock bounds to the actual original completion of any retained first-disagreement measure. Consequently a fixed positive amount of that completed measure has its entire query trace in a fixed macroscopic box and total number of queries at most a fixed multiple of the Gaussian susceptibility scale. On that same actual measure, the particular guaranteed-single-ray upper envelope introduced in P40 ST necessarily has a diverging mean. This rules out a uniform payment by that envelope, not payment of the true odd-trial covariance. A separate finite identity gives the exact source-sector mixture needed to turn a parity response into a physical plus-pinned one-spin response; a single PCC weak-source sector cannot be inserted without its small mixture weight. No positive terminal capture or critical non-Gaussianity floor is proved.

## 1. Original law and inputs, with their ownership

Use the critical nearest-neighbor zero-field free Ising state on the full cubic lattice, at the original fixed coupling and with the full source
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 F_R(z)=\sum_xw_R(x)G_0(x,z),\quad
 \lambda_R=F_R(0),\quad V_R=\sum_zw_R(z)F_R(z).
 \tag{CGP1}
\]
Write \(Q_s=\{z:|z|_\infty\le s\}\), \(d_*=6\). The original generating pair has law \(w_aw_bG_0(a,b)/V_R\); its currents have sources \((a\triangle b,\varnothing)\). Run the original nominal synchronous NS query policy until ordinary completion \(\tau\). The terminal record is \(\beta\), with law \(\mu_R\), queried set \(F_\beta\), actual graph \(H_\beta=G\setminus F_\beta\), and actual active pool
\[
 D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap[A_\beta\cup V(F_\beta)].
\]
The independent target pair has the same original prior \(\pi_R(x,y)=w_xw_yG_0(x,y)/V_R\). Set \(P_R=\mu_R\otimes\pi_R\), retaining all repeated physical labels. This notation for terminal records does not discard the underlying full integer currents.

Let \(\mathcal G_k\) be any predictable retained mismatch test for the original common observation \(\nu\). It can be PCC's joint good-query test; the following transfer does not require that particular test. OC's actual completed measure is
\[
 \begin{split}
 h_\beta(x,y,k)&=\mathbf1_{\{k<\nu\}}\mathbf1_{\mathcal G_k}
                         (L_k-L_{k+1}),\\
 j_\beta&=\sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k),\\
 \mathfrak F_R^{\rm term}(d\beta)&=j_\beta\mu_R(d\beta),\qquad
 M_R=\int j_\beta\,d\mu_R=\mathfrak D_R(\mathcal G)\le3 .
 \end{split}\tag{CGP2}
\]
Initial restrictions are included in \(L_0\). The loss uses the answer actually drawn from the original law and its unchanged original continuation. The pathwise sum of losses is bounded by the initial density
\[
 \xi=\frac{g_0(a\triangle b\triangle x\triangle y)}
 {G_0(a,b)G_0(x,y)},\qquad
 0\le\sum_kh_\beta(x,y,k)\le\xi .
\]
Assume the same initial moment hypothesis used by OC/PCC: for one fixed \(1<p<2\), \(\|\xi\|_{L^p(P_R)}\le B_p\) uniformly on the family under consideration; put \(r=1-1/p\). This is an initial-mark moment, not a current-prefix inverse-source estimate.

The exact preexisting geometric inputs are:
\[
 \begin{gathered}
 P_R\{C\not\subset Q_{MR}\}\le C_{\rm CT}/M
 \quad(M\ge4,\ R\ge R_0),\\
 E_{P_R}\mathcal A_\tau\le d_*\lambda_R,\qquad
 \mathcal A_\tau:=\sum_{k<\tau}w_R(u_k),\\
 F_R(z)\le\lambda_R,\qquad
 c_0R^3\lambda_R\le V_R\le C_0R^3\lambda_R .
 \end{gathered}\tag{CGP3}
\]
Here \(C\) is the complete positive-union component of the original generating marks, and \(u_k\) is the actual selected query origin. The first and last lines are CT9/CT4; the full original-\(P\) clock is PCC14, whose source-current proof and complete independent review are separately frozen. Every origin lies in \(C\), each edge is queried at most once, and every queried endpoint lies in the one-neighborhood of \(C\). The full clock is not the changed \(cQ\) clock, and no factor \(1/c\) is introduced.

PCC's earlier proof is this author's work. Its independent reviewer supplied no proof for this continuation. The mean clock in CGP3 does not assert that the unrestricted unweighted mean \(E\tau\) is finite. CT concerns the same sourced-plus-vacuum component, not a native single-current odd component. P40 OT/ST own the terminal odd trial and single-ray envelope used below. Their proof is not claimed anew.

## 2. Actual completion retains bounded whole-trace geometry

For every terminal event \(B\), CGP2 and Hölder give
\[
 \boxed{\quad
 \mathfrak F_R^{\rm term}(B)
 \le E_{P_R}[\xi\mathbf1_B]
 \le B_p\,\mu_R(B)^r .
 \quad}\tag{CGP4}
\]
No independence of \(\xi\) and \(\beta\) is used. The initial-mark moment extends to \(P_R\) because, conditional on the marks, the unchanged original history has total probability one.

Let \(\mathcal E_{M,B}\) be the terminal event that every original query origin lies in \(Q_{MR}\) and \(\mathcal A_\tau\le B\lambda_R\), where the scalar \(B>0\) is a clock threshold. Escape of an origin implies escape of \(C\), on the underlying original full-current space. Markov, the union bound, and CGP4 therefore prove
\[
 \boxed{\quad
 \mathfrak F_R^{\rm term}(\mathcal E_{M,B}^{\,c})
 \le B_p\left(\frac{C_{\rm CT}}M+\frac{d_*}B\right)^r .
 \quad}\tag{CGP5}
\]
The event \(\mathcal E_{M,B}\) itself is terminal-record measurable; no component event is falsely called a function of the parity record. On this event,
\[
 V(F_\beta)\subset Q_{MR+1},\qquad
 \tau\le e^{3M^2/2}B\lambda_R .
 \tag{CGP6}
\]
Indeed each queried endpoint is a nearest neighbor of its origin, and each origin in the cube has \(w_R(u_k)\ge e^{-3M^2/2}\). Summing that lower bound over the distinct queries proves the count bound.

In particular, if \(M_R\ge m_0>0\) eventually, first fix \(M,B\) so the right side of CGP5 is at most \(m_0/2\). Then
\[
 \mathfrak F_R^{\rm term}(\mathcal E_{M,B})\ge m_0/2
 \tag{CGP7}
\]
eventually. PCC supplies \(m_0=1\) for its specified good test on its stated collapse family; without that input, CGP5 remains a transfer inequality with no positive-mass conclusion. The terminal restriction in CGP7 is not renamed as a new predictable \(\mathfrak D\) test. It does not change \(\nu\), discard the answer producing a crossing, or resample either current. If the original labels already satisfy a late-index or projected-source restriction, that restriction remains true for these same retained labels.

## 3. A true mean obstruction for P40's particular ray envelope

P40 OT/ST first disintegrate the actual losses in CGP2, retaining \(1/j_\beta\). ST chooses a coordinate \(i\) maximizing the generating-pair separation, and a different coordinate \(j\). For every occupied \(i\)-slice \(n\) of \(V(F_\beta)\), its selected vertex \(z_\beta(n)\) is the vertex of largest \(j\)-coordinate in that slice. It lies in \(D_\beta\) and has an undeleted outward \(j\)-ray. The exact conditional slice law is
\[
 p_\beta(n)=\frac1{j_\beta}
 \sum_{x,y}\pi_R(x,y)\sum_kh_\beta(x,y,k)
                 \mathbf1_{\{(u_k)_i=n\}},
 \qquad(j_\beta>0).
 \tag{CGP8}
\]
It is not made uniform over the available slices. ST proves
\[
 \begin{split}
 s_\beta(n)&=\sum_{h\ge0}t^hw_R(z_\beta(n)+he_j)
                    \le(1-t)^{-1},\\
 C_\beta&=V_R\sum_{n,l}p_\beta(n)p_\beta(l)
 \frac{G_{H_\beta}(z_\beta(n),z_\beta(l))}
 {m_{H_\beta}(z_\beta(n))m_{H_\beta}(z_\beta(l))}
 \le U_\beta,\\
 U_\beta&=V_R\sum_{n,l}p_\beta(n)p_\beta(l)
            \frac{g(|n-l|)}{s_\beta(n)s_\beta(l)},\qquad g(0)=1 .
 \end{split}\tag{CGP9}
\]
Here \(t=\tanh\beta_c\), \(m_H(z)=\sum_xw_R(x)G_H(x,z)\), and \(g\) is the original axial covariance. \(C_\beta^{-1}\) is the genuine odd-trial score; \(U_\beta\) is only a dominating cost. Both are zero-weighted when \(j_\beta=0\).

Let \(\mathcal E_M\) assert that every query origin lies in \(Q_{MR}\), without a clock restriction. On this event \(V(F_\beta)\subset Q_{MR+1}\), so the number \(N_\beta\) of available slices is at most \(2MR+3\). Nonnegative terms, the unit diagonal, and Cauchy–Schwarz for the probability \(p_\beta\) imply
\[
 U_\beta\ge(1-t)^2V_R\sum_np_\beta(n)^2
       \ge\frac{(1-t)^2V_R}{2MR+3}
 \quad\hbox{on }\mathcal E_M\cap\{j_\beta>0\}.
 \tag{CGP10}
\]
This pointwise estimate is already the mechanism of ST16/ST19. The new original-mean consequence uses CGP4 and CT, rather than assuming a probability for a narrow-trace event:
\[
 \boxed{\quad
 \mathcal U_R:=\int j_\beta U_\beta\,d\mu_R
 \ge\frac{(1-t)^2V_R}{2MR+3}
       \left[M_R-B_p(C_{\rm CT}/M)^r\right]_+ .
 \quad}\tag{CGP11}
\]
There is no normalized replacement of \(\mathfrak F_R^{\rm term}\), no second independent physical record, and no loss of the conditional \(1/j_\beta\). The nonnegative integral may be infinite.

If \(M_R\ge m_0>0\), fix \(M\) large enough that \(B_p(C_{\rm CT}/M)^r\le m_0/2\). CT's variance comparison gives
\[
 \mathcal U_R\ge c(m_0,M,t)\,R^2\lambda_R\longrightarrow\infty .
 \tag{CGP12}
\]
The final divergence uses only \(\lambda_R\ge w_R(0)G_0(0)=1\). It requires neither a critical exponent nor a rate for \(\delta_R\). Thus this specific single-ray dominating envelope cannot have the uniform finite mean proposed as one sufficient payment in ST14, on a family with the stated original moment and positive completed mass.

This is a limitation of the envelope, not of the true cost: \(C_\beta\le U_\beta\), so a lower bound on \(U_\beta\) is not a lower bound on \(C_\beta\). The actual response \(m_{H_\beta}\) can be much larger than its ray certificate. OT11's exact two-label covariance remains unpaid, and the present calculation does not rule out paying it or using another legitimate odd observable. CGP11 does not need PCC's clock; it applies already to any OC completed measure of positive mass meeting the hypotheses. CGP5–7 separately add full-clock control.

## 4. The precise local plus-pin mixture required by a parity response

This section is finite and local; it does not identify a prefix graph with an actual terminal graph. Let \(H\) be a finite connected zero-field ferromagnetic graph whose present edges all have strictly positive finite coupling; zero-coupling edges are absent, and connectivity and bridge status refer to this positive-coupling support. Let \(e=uv\) be a nonbridge. Let \(D=H-e\), \(t=\tanh J_e\), \(X=\{x\}\triangle\{y\}\), and choose a finite pin set \(B_{\rm pin}\) containing \(y\). For each even \(A\subset B_{\rm pin}\), write
\[
 a_A=g_D(A),\quad b_A=g_D(A\triangle uv),\quad
 a'_A=g_D(A\triangle X),\quad b'_A=g_D(A\triangle uv\triangle X).
\]
All these correlations are positive because \(D\) is connected. Define
\[
 p_A=\frac{tb_A}{a_A+tb_A},\quad
 q_A=\frac{tb'_A}{a'_A+tb'_A},\quad
 r_A=\frac{g_H(A\triangle X)}{g_H(A)},\quad
 Z_B=\sum_{\substack{A\subset B_{\rm pin}\\|A|\ {\rm even}}}g_H(A),\quad
 \gamma_A=\frac{g_H(A)}{Z_B},\quad \bar p=\sum_A\gamma_Ap_A .
 \tag{CGP13}
\]
These are source-current parity kernels for this local graph, and a finite mixture of source-sector weights. They are not themselves physical spin likelihoods.

The actual plus-pinned magnetization \(m_H^+=E_H[\sigma_x\mid\sigma_{B_{\rm pin}}=+]\) satisfies \(m_H^+=\sum_A\gamma_A r_A\). Indeed
\[
 2^{|B_{\rm pin}|}\mathbf1_{\{\sigma_{B_{\rm pin}}=+\}}
       =\prod_{z\in B_{\rm pin}}(1+\sigma_z).
\]
Zero-field spin flip leaves only even subsets in the denominator and only odd subsets in the numerator. Toggling \(y\) is a bijection from those odd subsets to the even subsets indexing CGP13, which gives the formula. This also shows that \(Z_B\ge1\) and that \(m_H^+\) is the mean of a real bounded physical spin.

Here is an exact finite-edge response, avoiding an infinitesimal response interpretation:
\[
 \boxed{\quad
 m_H^+-m_D^+
 =\frac{\sum_A\gamma_A r_A(q_A-\bar p)}{1-\bar p}
 =\frac{\sum_A\gamma_A r_A(q_A-p_A)
                   +\operatorname{Cov}_\gamma(r_A,p_A)}
             {1-\bar p}.
 \quad}\tag{CGP14}
\]
To verify it, set \(\mathsf a=\sum_Aa_A\), \(\mathsf b=\sum_Ab_A\), and similarly \(\mathsf a',\mathsf b'\). Edge restoration gives
\(m_H^+=(\mathsf a'+t\mathsf b')/(\mathsf a+t\mathsf b)\),
\(m_D^+=\mathsf a'/\mathsf a\),
\(\bar p=t\mathsf b/(\mathsf a+t\mathsf b)\), and
\(\sum_A\gamma_A r_Aq_A=t\mathsf b'/(\mathsf a+t\mathsf b)\).
Subtract the first two expressions to obtain CGP14, and expand the covariance for its second equality. Since
\(\mathsf b/\mathsf a=E_D[\sigma_u\sigma_v\mid\sigma_{B_{\rm pin}}=+]\in[0,1]\),
\[
 1-\bar p\ge(1+t)^{-1}.
\]
The lower sign here is the standard nonnegative-field GKS property, inherited by hard plus pins as a positive-field limit. The entire response in CGP14 is nonnegative by the same property, but its individual signed sector terms and covariance term need not have that sign.

For one specified sector \(A\subset B_{\rm pin}\), suppose its two prospective original-source correlations obey \(a_A,b_A\le\varepsilon\), and its response obeys \(r_A\le\Lambda G_*\) for a specified \(0<G_*\le1\). These are the local forms of PCC's weak-source and retained-density conditions when applied on the same graph. Edge restoration and \(Z_B\ge1\) give
\[
 \boxed{\quad
 \left|\frac{\gamma_A r_A(q_A-\bar p)}{1-\bar p}\right|
 \le (1+t)^2\varepsilon\Lambda G_* .
 \quad}\tag{CGP15}
\]
Indeed \(g_H(A)=(a_A+tb_A)/(1+t g_D(uv))\le(1+t)\varepsilon\), and \(|q_A-\bar p|\le1\). Taking \(\varepsilon=K\sqrt{\delta_R}\) and fixed \(\Lambda,K\) makes this one sector's contribution small even if its unweighted absolute parity difference is strong.

CGP15 neither bounds the sum over all sectors nor makes the full pin response vanish: the other sectors and the mixing covariance are essential. It proves exactly why one cannot remove \(\gamma_A\), retain \(|q_A-p_A|\), and call the result a positive spin response. The pin set may even contain \(x\), in which case both physical magnetizations equal one and the entire signed sum cancels. This degenerate allowed case is not used as a critical counterexample.

To use CGP14 for a positive original terminal witness, a further proof must control the full weighted signed sum, match its graph and allowed pin set to the actual terminal observation, and retain the target/bulk overlap required by OC. PCC's one-source absolute kernel response alone supplies none of those identifications. No intersection estimate, relative-gradient bound, source inverse moment or new pin observation is assumed here.

## 5. Passage, provenance and disposition

CGP4–12 are proved directly in the established original critical law at each fixed real \(R\). CT/PCC already supply their fixed-source free-box passage and full Gaussian restoration. The present proof uses only original probability bounds and nonnegative integrals; it exchanges neither an unbounded cost nor a growing trace with an outer-volume limit. The complete record is almost surely finite. Thresholds and terminal masks are defined directly there. Uniform \(B_p\), positive \(m_0\), and the fixed choices \(M,B\) precede the scale limit.

CGP13–15 are finite connected-graph identities only. No source-size-uniform or adaptive critical pin passage is claimed. In particular a CP current factorization and a finite low-port spin elimination are not silently used to change their spin law or their original normalizer. P40 SG's auxiliary \((\partial e\triangle xy,\varnothing)\) current law remains distinct from SP's actual terminal target-source law.

Fresh post-PCC reading included all P40 OT154/ST251/SG326/review200/report241 at the actual fixed commit and tree in the companion ledger, and the complete 135-LF PCC independent review after receipt of its freeze. Earlier full CT/OC/PCC readings are distinguished from the selected fresh reconstructions used here. The additional TP/AP, original-active-boundary, old terminal-trial and normalizer-audit reads are source deduplication, not new premises or independent-review votes. NI's additional old-source navigation is not this author's semantic reading and is not adopted as an extra premise.

This candidate's new content is CGP5–7's actual-completion geometry and CGP11–12's actual-mean obstruction for the specific P40 ray envelope, together with the self-contained local accounting CGP14–15. The latter is elementary pin/edge algebra, with no broad novelty claim. The author did not find a positive odd-spin or plus-pin terminal floor. P40's genuine odd trial remains available at its exact unpaid cost. Only this new candidate and its own identity/source metadata are frozen as orphan blobs; no existing file, peer, ref or Forum is changed. A separate complete nonauthor review is required before adoption.

[CT]: https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[OC]: https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-original-completion-energy-audit.md
[PCC]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/be0d54a86ae5b9b54fa1bfdb08b4fb0ab469250d
[PCC review]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/de3343edc7ae3b6e72f1ca0a05be9ed859282d26
[OT]: https://github.com/TheorySwampland/ising-model/blob/c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-completed-label-odd-trial.md
[ST]: https://github.com/TheorySwampland/ising-model/blob/c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-sliced-active-ray-cost.md
[SG]: https://github.com/TheorySwampland/ising-model/blob/c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-source-hit-genealogy-and-prefix-cost.md
