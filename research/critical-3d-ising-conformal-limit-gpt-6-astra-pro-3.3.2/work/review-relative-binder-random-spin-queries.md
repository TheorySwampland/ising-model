# Complete nonauthor review of relative Binder deficit under actual random spin queries

Unit: **Ising 3.3.2**. Batch 85. Reviewer: **batch85_global_frontier**. Date: 2026-10-09 UTC.

**Verdict at mathematical freeze: PASS for the exact SRT v2 raw manuscript identified below.** This is one complete nonauthor review, with no mathematical revision requested. The original critical three-dimensional non-Gaussian conformal-limit target remains open. Actual canonical-body and reversible-map binding is a separate pending step; this prefix does not certify an unread canonical object.

## 1. Subject, participation and actual reading

The reviewed subject is the complete 353-LF manuscript *Relative Binder deficit under actual random spin queries*, actual Git blob 1a5779f3449b3c62a553c126f244b083e70fc0db, 19,959 UTF-8 bytes, SHA256 37e57e2df0d942c12d1ef6d180d639d20bb62d2e03e0d0dc4e429e9066b506c4, with zero CR and a terminal LF. I fetched the complete actual blob, recomputed its whole-body identities, and read all LF1–353 before reaching this verdict. The intended mathematical path is work/relative-binder-random-spin-queries.md; the intended review path is work/review-relative-binder-random-spin-queries.md.

Root and batch85_energy_bridge are the manuscript's joint authors. Root supplied the sharp threshold equivalence and window sharpening and checked the sampler algebra; neither author is counted as an independent reviewer. I did not develop SRT's polynomial, threshold proof, schedule or domain extension before its freeze. I had previously received a short synopsis of a random-query composition route and a separate q-only raw-spin-revelation route, and had read RQ during the general frontier intake. This is therefore not a blind review. I performed only bounded source-overlap searches before receiving the frozen SRT body and contributed no SRT construction. My joint authorship with root of the separate NRC auxiliary-radial manuscript is disclosed and is not authorship of SRT.

The author correction from an earlier domain parameter phrase to the fixed range \(0<\eta<1\) occurred before the first SRT immutable save. I reviewed the actual v2 body with that restriction throughout; I do not certify the uncreated v1 or assign it a review vote. All direct repository-source identities below belong to checkpoint 2b63a3ed6ada2947a7ee7d42574695effad34a52. Reading and proof reconstruction were complete by 2026-10-09 08:16:02 UTC.

## 2. Original law, summable source and repeated addresses

SRT1 keeps the actual source mass and variance:
\[
 M=\sum_x w_x\sigma_x,\quad W=\sum_xw_x,\quad
 C=EM^2>0,\quad X=M/\sqrt C,\quad B=W/\sqrt C,\quad b=B^2.
\]
Nonnegative summability makes \(M\) bounded by \(W\), including for a countably supported Gaussian source. Thus \(b\ge1\), \(EX^2=1\), and spin flip gives \(EX=0\). The relative results separately assume \(0<\delta\le1\). The upper bound \(\delta\le1\) follows from \(EX^4\ge1\); nonnegativity is used only in the stated ferromagnetic setting and is also explicit in the relative theorem's hypotheses. No assertion for negative deficits or signed sampling weights is implicit.

With \(\pi_x=w_x/W\), coordinates of zero weight have zero sampling probability. Given the entire fixed spin configuration, the independent locations \(J_i\) generate independent bounded signs \(S_i=\sigma_{J_i}\) of common mean \(X/B\). A collision returns the already fixed sign at that site. It does not defeat independence of the location draws conditional on the configuration. Since the conditional sign-vector law depends on that configuration only through \(X\), it remains the same product sign law conditional on \(X\). This is not independence of fixed-location Ising spins or resampling of a repeated spin.

Consequently
\[
 E(Z_N\mid X)=X,\quad
 E(Z_N^2\mid X)=b/N+(1-1/N)X^2,\quad
 V_N=1+(b-1)/N,\quad
 E(Z_N-X)^2=(b-1)/N.
\]
These equalities hold directly for the countable sampling probability. No finite-volume approximation or fourth-moment limiting exchange is needed for the scalar sampler calculation. The full record includes locations; the statistic \(Z_N\) may discard their additional information.

## 3. Exact fourth-moment polynomial and all integer boundaries

I independently expanded the fourth power by equal sample indices. The five multiplicity types contribute
\[
 (N)_4(X/B)^4,\qquad
 6(N)_3(X/B)^2,\qquad
 4(N)_2(X/B)^2,\qquad 3(N)_2,\qquad N
\]
before multiplication by \(B^4/N^4\). The last two combine to \(3N^2-2N\). Averaging \(EX^2=1\) gives exactly SRT10 and the credited RQ30 formula, with no omitted collision terms.

For a transparent independent coefficient check,
\[
 \alpha_N=1-6/N+11/N^2-6/N^3,\qquad
 \frac{6(N)_3+4(N)_2}{N^4}
 =6/N-14/N^2+8/N^3.
\]
Subtracting this fourth moment from \(3[1+(b-1)/N]^2\), after inserting \(EX^4=3-2\delta\), leaves
\[
 2\alpha_N\delta+
 \frac{12}{N}+\frac{8b-30}{N^2}
                 +\frac{2b^2-8b+18}{N^3}.
\]
This proves the exact positive-bias identity SRT5 under its actual variance convention. In particular the calibrated quantity is \(V_N^2\delta(Z_N)=-\kappa_4(Z_N)/2\), since \(Z_N\) is centered. It is not the normalized diagnostic alone.

For every integer \(N\ge1\) and \(b\ge1\),
\[
 \partial_bP_N(b)=(8N+4b-8)/N^3>0,\qquad
 P_N(1)=2(6N^2-11N+6)/N^3>0.
\]
The quadratic has discriminant \(-23\). Thus positivity includes the small-\(N\) boundaries, where individual coefficients of the polynomial need not all be positive. The falling factorial makes \(\alpha_N=0\) at \(N=1,2,3\), and \(0\le\alpha_N\le1\) for all allowed integers. At \(N=1\), \(P_1(b)=2b^2\), \(V_1=b\), and \(\delta(Z_1)=1\). For \(N\ge4\), division by \(\alpha_N>0\) gives the exact inversion SRT13. The manuscript correctly presents that inversion as existing algebraic population information, not a new estimation theorem.

## 4. Necessity, sufficiency and the whole threshold window

Retain all SRT6 assumptions, including \(b\to\infty\), \(0<\delta\le1\), and \(\delta b\to\infty\). Put \(T=(b^2/\delta)^{1/3}\) and \(h=T/N\). Then \(T\ge b^{2/3}\to\infty\), while \(T/b=(\delta b)^{-1/3}\to0\).

For sufficiently large \(b\), the three coefficients of \(P_N\) are positive. Its cubic coefficient satisfies \(2b^2-8b+18\ge b^2\). Dropping the negative upper-bound terms gives the two uniform inequalities
\[
 h^3\le P_N(b)/\delta
 \le \frac{12h}{(\delta b)^{2/3}}
       +\frac{8h^2}{(\delta b)^{1/3}}
       +(2+18/b^2)h^3.
\]
Their powers follow directly from \(\delta T=(\delta b)^{2/3}\), \(\delta T^2/b=(\delta b)^{1/3}\), and \(\delta T^3=b^2\). Hence \(P_N=o(\delta)\) if and only if \(N/T\to\infty\).

The potentially delicate converse in SRT7 is valid. If
\[
 V_N^2\delta(Z_N)/\delta=\alpha_N+P_N(b)/(2\delta)\to1,
\]
nonnegativity first bounds \(P_N/\delta\), then the lower bound bounds \(T/N\). Since \(T\to\infty\), this forces \(N\to\infty\); it is not an extra hypothesis. Therefore \(\alpha_N\to1\), the positive-bias term tends to zero, and \(N/T\to\infty\). Sufficiency uses the same identity and \(N\to\infty\). There is no cancellation loophole between a nonconvergent small-\(N\) factor and the bias.

If \(N/T\to\lambda\in(0,\infty)\), the first two bias terms vanish relatively by \(\delta b\to\infty\), the exact cubic term gives \(P_N/(2\delta)\to\lambda^{-3}\), and \(\alpha_N\to1\). If \(N/T\to0\), the lower bound forces divergence of the calibrated ratio. This verifies both SRT8 assertions without assuming a rate for the approach to the window.

Under \(N/b\to\rho\in(0,\infty)\), the hypotheses imply \(N/T\to\infty\) and \(V_N\to1+1/\rho\). Consequently the normalized ratio is exactly asymptotic to \((\rho/(1+\rho))^2\), as in SRT17. This factor would be lost by confusing the fourth cumulant numerator with the normalized Binder diagnostic.

## 5. Original critical magnetic input and the order of limits

I read all of MR and LC, including the exact finite positive-real-source product, its normalization, physical field comparison, and fixed-scale volume passage. SRT does not use a product formula for an unproved limiting field.

The finite product in MR is for the original bounded weighted Ising variable:
\[
 Ee^{hM_S}=\prod_j(1+h^2a_j),\quad
 \sum_j a_j=C_S/2,\quad
 \sum_j a_j^2=\delta_SC_S^2/6.
\]
MR supplies the disk-contraction argument for arbitrary strictly positive real weights. Its paired Hadamard product has no quadratic exponential factor because the entire Laplace transform has order at most one. Thus Gaussian weights need not be integral. The positive probability weights \(2a_j/C_S\) and convexity of \((1+h^2a)^{-1}\) give LC's all-amplitude lower bound
\[
 \mathcal M_S(h):=\frac{d}{dh}\log E_Se^{hM_S}
 \ge \frac{C_Sh}{1+\delta_SC_Sh^2/3}.
\]
Here \(\mathcal M_S\) denotes the response, while \(M_S\) remains the weighted source variable; its variance is unchanged. Countable Jensen is legitimate because its first weighted zero moment is finite. The comparison \(\mathcal M_S(h)\le W_Rm_c(h)\) follows by increasing every positive source field to the homogeneous field, adding nonnegative couplings and taking a plus-boundary upper limit, exactly as MR explains.

Writing \(m_R=m_c(W_R/C_R)>0\), choose \(h_S=2m_RW_R/C_S\). On \(r_S=C_S/C_R\ge\eta\) with \(2m_R\le\eta\), this field is at most \(W_R/C_R\). Monotonicity gives \(\mathcal M_S(h_S)\le m_RW_R\), while Jensen gives \(2m_RW_R/(1+\delta_SC_Sh_S^2/3)\) below it. Dividing by the strictly positive \(m_RW_R\) forces the denominator to be at least two. Therefore
\[
 \delta_S\ge \frac{3C_S}{4m_R^2W_R^2}.
\]
The original full-source version is obtained by fixing real \(R\), choosing \(2m_R<\eta<1\), and then exhausting finite free boxes. The \(\ell^1\) Gaussian tail bounds the variable and its first four moments uniformly at that fixed \(R\), so \(C_S\to C_R\) and the fourth moments converge before \(R\) tends to infinity. This is the actual free state and the actual full Gaussian source. No positive-field derivative or limiting Lee–Yang product is interchanged with that zero-field moment passage.

MR's retained all-real-scale estimates \(W_R\asymp R^3\), \(C_R\asymp R^3\chi(R)\), \(\chi(R)\to\infty\), and \(C_R=O(R^5)\) imply \(b_R\to\infty\) and \(W_R/C_R\to0\). Critical magnetic continuity then gives \(m_R\to0\). The immediate LC consequence is
\[
 \delta_Rb_R\ge 3/(4m_R^2)\to\infty.
\]
This checks SRT19 and its use even when \(\delta_R\to0\). It yields \(T_R\le(4/3)^{1/3}b_Rm_R^{2/3}=o(b_R)\); it gives no magnetic exponent or positive Binder floor.

The primary Aizenman–Duminil-Copin–Sidoravicius author PDF was directly opened. I read its introduction, field convention and decreasing-field limit, Theorem 1.2, and Corollaries 1.4–1.5 with the nearest-neighbor reflection-positive application in the extracted range LF0–450. Its physical field is multiplied by \(\beta\), so the manuscript's dimensionless field is converted by division by \(\beta_c\). This is an adopted published continuity theorem; I do not claim to have reaudited its complete 33-page proof or to extract a quantitative modulus. MR's earlier SD/SF proofs of the source comparisons and exact domain-retention input were not recursively re-reviewed; their precise retained statements and scope are kept.

## 6. The explicit fewer-query schedule and what it does preserve

For fixed \(0<\gamma<2/3\), the deterministic choice \(N_R=\lceil b_Rm_R^\gamma\rceil\) is allowed: it depends on fixed zero-source model quantities, not on observed spins or an unknown magnetic parameter. Positivity \(m_R>0\) follows already from \(m_c(h)\ge\tanh h\).

Since \(\delta_R\le1\), LC gives \(m_R^2\ge3/(4b_R)\). Hence
\[
 b_Rm_R^\gamma\ge(3/4)^{\gamma/2}b_R^{1-\gamma/2}\to\infty.
\]
This pays the ceiling error and proves \(N_R/(b_Rm_R^\gamma)\to1\), \(N_R=o(b_R)\), and \(N_R/T_R\to\infty\), with no unstated decay rate for \(m_R\).

More explicitly, \(1/(\delta_Rb_R)\le4m_R^2/3\) converts the three positive upper bias contributions to
\[
 O(m_R^{2-\gamma})+
 O(m_R^{2-2\gamma})+
 O(m_R^{2-3\gamma}).
\]
The harmless \(18/N^3\) term is absorbed using \(b_R\ge1\). Also \(1-\alpha_{N_R}\le6/N_R=O(m_R^{2-\gamma})\), because \(1/b_R\le4m_R^2/3\). This proves the stated calibrated relative error \(1+O(m_R^{2-3\gamma})\) for the complete exact identity.

At \(N_R/b_R\) in a compact positive interval, instead \(P_{N_R}/\delta_R=O(1/(\delta_Rb_R))=O(m_R^2)\). Since \(\alpha_{N_R}\to1\) and is bounded away from zero eventually, factoring it out yields SRT21 with its exact variance and distinct-index terms retained. No convergence rate for \(N_R/b_R\) is silently absorbed into that error.

For the fewer-query schedule the same calculations give
\[
 V_{N_R}\sim m_R^{-\gamma},\qquad
 \delta(Z_{N_R})/\delta_R\sim m_R^{2\gamma}\to0,\qquad
 E(Z_{N_R}-X_R)^2\sim m_R^{-\gamma}\to\infty.
\]
Thus SRT23 preserves a calibrated population fourth-cumulant numerator, while SRT24 explicitly shows loss of the normalized diagnostic and failure of this estimator to reconstruct the original variance-one mode. I also read the full CR comparison manuscript. For this Gaussian normalization, its CR15 per-query ceiling is \(C_{\beta_c}\lambda_R^2/C_R=O(1/b_R)\), since \(a_R\ge\vartheta_0\); hence an \(o(b_R)\) query count has vanishing regression information. This is a comparison only. RQ supplies the diverging-factor sufficient scale for its actual sampler, whose scalar risk identity applies directly to the present summable source. SRT does not assert a universal reconstruction iff, optimal estimation complexity, or a parameter-free means of knowing \(C_R,\delta_R,m_R\).

## 7. Uniform finite-domain normalization and the exact current law

The v2 range \(0<\eta<1\) is necessary for a nonvacuous uniform retaining-domain statement and for the denominator in the current probability estimate. It is fixed before \(R\to\infty\). Finite free boxes exhaust the full Gaussian source at each fixed \(R\), so the class \(r_S\ge\eta\) is nonempty. Empty domains are never divided by their zero variance on this class.

I additionally read the complete WS source-envelope manuscript and checked its Sections 1–2 directly. Covariance positive definiteness and the nonnegative Fourier multiplier of the sampled Gaussian imply \(F_R(x)\le F_R(0)=\lambda_R\); evenness and the positive cosh expression imply \(F_R(x)\ge w_R(x)\lambda_R\). Summing against \(w_R\) gives \(\lambda_RW_{R/\sqrt2}\le C_R\le\lambda_RW_R\), and lattice Gaussian sums supply a numerical \(\vartheta_0>0\), uniformly over real \(R\ge1\). No radial monotonicity or power law for \(G\) is used.

For each actual finite free domain,
\[
 C_S=\sum_{x\in S}w_R(x)F_S(x)\le\lambda_RW_S.
\]
Consequently \(W_S/W_R\ge r_Sa_R\), where \(a_R=C_R/(\lambda_RW_R)\in[\vartheta_0,1]\). The exact relation
\[
 b_S=\frac{(W_S/W_R)^2}{r_S}\,b_R
\]
then gives both sides of SRT25. Multiplying LC10 by the domain's own \(b_S=W_S^2/C_S\) gives
\[
 \delta_Sb_S\ge\frac3{4m_R^2}(W_S/W_R)^2
       \ge\frac{3\eta^2\vartheta_0^2}{4m_R^2}
       \quad(r_S\ge\eta).
\]
This proves uniform divergence of \(b_S\) and \(\delta_Sb_S\), with \(2m_R\le\eta\) eventually independently of \(S\). The exact sampler for this domain uses its own \(\pi_{S,x}=w_R(x)/W_S\), \(C_S\), \(b_S\), variance and diagnostic.

For \(N_S=\lceil b_Sm_R^\gamma\rceil\), the same three-term estimates use
\(1/(\delta_Sb_S)\le4m_R^2/(3\eta^2\vartheta_0^2)\).
Also \(\delta_S\le1\) implies \(b_Sm_R^\gamma\ge c_\eta m_R^{\gamma-2}\to\infty\), uniformly. Hence the ceilings, \(N_S=o(b_S)\), growth of \(N_S\), and SRT27's \(O_\eta(m_R^{2-3\gamma})\) are all uniform on the specified class. The constants may depend on the fixed \(\eta,\gamma\); no estimate uniform as \(\eta\downarrow0\) or \(\eta\uparrow1\) is claimed.

Finally SRT28 is exactly MR4's retained one-vacuum-current six-face estimate
\[
 {\bf P}^{\varnothing}(r_{S_n}<\eta)\le KR/[(1-\eta)n],
 \qquad n\ge8R.
\]
No independence between faces is inserted. Conditional on the domain, the spin law is the newly specified ordinary free law on that domain and the location sampling is independent of those spins. The statement concerns each conditional population diagnostic; it is not a cumulant of the mixed domain law, a source-current transcript, or a claim that conditioning original infinite-volume spins on a current domain produces this free law. For integer \(n(R)/R\to\infty\), the probability of failing the retaining condition tends to zero, which suffices because the moment assertion is already uniform on every retaining domain.

## 8. Source registry and the boundary of this review

Each repository row below was fetched as a complete actual blob and its whole identity checked. The stated full reading scopes concern these immediate bodies, not every recursively cited proof.

| Source and actual reading | Git blob | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| SRT v2 subject, complete LF1–353 | 1a5779f3449b3c62a553c126f244b083e70fc0db | 19,959 / 353 | 37e57e2df0d942c12d1ef6d180d639d20bb62d2e03e0d0dc4e429e9066b506c4 |
| P338 [RQ](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/random-query-reconstruction-batch-08.md), complete LF1–559 during intake, whole digest rechecked for this review | 121f51176169b4e4bd2b71b1672325723e89450c | 24,846 / 559 | 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652 |
| P336 [MR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md), complete LF1–398 | 656b67288e43c8fc86d6941276f735e669c8e25b | 24,531 / 398 | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 |
| P336 [LC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-relative-deficit-capture.md), complete LF1–398 | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24,714 / 398 | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 |
| P338 [CR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/capacity-record-batch-08.md), complete LF1–688, comparison only | eac5731fcb202449c40567d92f5c63c61cf6dfb1 | 29,349 / 688 | 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b |
| P336 [WS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-gaussian-source.md), complete LF1–210; Sections 1–2 checked for LC12 | fe3991afd1fad7ddba8c4eff7e912d1d83a79382 | 11,962 / 210 | 0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939 |

The additional direct primary source is Aizenman, Duminil-Copin and Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author PDF dated 20 February 2014, with the precise limited read scope given in Section 5. The full LC review named by the authors was not reread by me in this review and is not an additional vote. The complete immediate MR/LC bodies expose the exact adopted formulas; their navigation or status labels are not a substitute for those formulas and proofs. CR's published DSS input is used only for the comparison check, not to derive SRT5–SRT27.

RQ already contains the actual independent-location sampler, conditional law and risk, the exact fourth-moment partitions, Gaussian-noise window at \(N\asymp b\), and the corresponding additive fourth-cumulant conclusion. The elementary inversion is also already available from that formula. MR and LC already establish the original critical magnetic response and \(\delta_Rb_R\to\infty\), including the explicit \(m_R^{-2}\) lower modulus and retaining-domain scope. WS supplies the exact Gaussian envelope. The reviewed addition is the explicit positive polynomial and its sharp uncorrected relative scale, together with the stated original-model schedule and finite-domain composition. I do not assert exhaustive literature novelty.

The source-dependent \(b_R,C_R,m_R,\delta_R\) are retained throughout. Neither \(\delta_Rb_R\to\infty\) nor a positive sampled diagnostic supplies a scale-independent positive \(\delta_R\); the \(N=1\) boundary is an immediate warning against that inference. No exponent, exact pure-power amplitude, all-real-mesh field selection, mixed-moment limit, OS reconstruction, Ward identity or Möbius covariance is proved by this note. The original target remains open.

## 9. Complete verdict and pending canonical binding

**PASS for all mathematical claims SRT1–SRT28 of the exact raw v2 subject, with the hypotheses and adopted-source boundaries stated above.** I found no coefficient error, missing collision term, unsupported necessity direction, hidden source replacement, unbounded-domain uniformity claim, or mixing-of-domain cumulant claim. No mathematical correction is requested. The finite-domain condition is specifically fixed \(0<\eta<1\), and all limiting statements preserve that scope.

This verdict follows my complete independent reconstruction of the frozen subject after full reading. It is one review of SRT, not an extra review of RQ, MR, LC, WS, CR, NRC or the separate RS theorem. No proof program, symbolic enumeration, simulation or old mathematical checker was run; code was used only for actual source retrieval, in-memory text and whole-body identity checks.

This complete prefix is to be frozen with a complete independent backup before any save. The unique prefix-save attempt and actual whole-body readback will be recorded separately after the exact root grant. Canonical acceptance is still pending my own complete actual raw/prefix/canonical reads and verification of the exact reversible map. Any later final-binding paragraph must preserve this prefix byte for byte and must not extend the raw verdict to altered mathematics.

## 10. Final binding by the same complete nonauthor reviewer

On 2026-10-09 I, batch85_global_frontier, completed the final binding of the actual SRT objects below. I freshly fetched all four complete blobs and verified their whole-body identities at 08:24:21 UTC. The actual raw and prefix were identical to the complete bodies I had already read, independently reconstructed or authored, frozen, and fully read back. I additionally read all 353 LF of the actual canonical, completing that read at 08:24:41 UTC, and all 95 LF of the actual reversible map. The complete two-direction verification finished at 08:25:14 UTC.

| Actual object | Git blob | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| Author raw v2 | 1a5779f3449b3c62a553c126f244b083e70fc0db | 19,959 / 353 | 37e57e2df0d942c12d1ef6d180d639d20bb62d2e03e0d0dc4e429e9066b506c4 |
| Complete nonauthor-review prefix | 247e9e050a581f670991b5640481ad1a94a196bc | 21,731 / 206 | 96bc3df389b716c93ec2736970a1f06b495e5314615c23962fcee600a43d9c40 |
| Canonical SRT main | c075a6c95e3f36cea42518b1eff70d98efdc7fd5 | 20,932 / 353 | 4c50485cbc558980d824958bfa2b1a8a9856c9bd204473532213fef6cb2dac7a |
| Exact reversible map | 76a69561ef66343a7b2087cfa4bd6739f7461b3d | 7,029 / 95 | ef1aab66bed88b59d2fe4722da9dac52d61c7712d80b28e12da38956499d2950 |

All four bodies have zero CR and a terminal LF. The map's entire raw, canonical and prefix identity records agree with the fetched objects. Its only replacements are literal raw LF3 and LF353. At each position the complete original line remains the exact prefix of the canonical line; only the declared review navigation and author-freeze/preservation history is appended. Applying both exact replacements to the complete raw reproduces the complete canonical byte for byte. Reversing those same two replacements reproduces the complete actual raw byte for byte. A full line comparison finds no other changed line.

All 40 display-math blocks and all 28 SRT tags are byte-identical and in the same order. The appended portions at LF3 and LF353 contain no new inline or display mathematics. The scope restriction \(0<\eta<1\), every source normalization, every probability law, all proof steps, every cited-source boundary and every original-target limitation remain exactly those reviewed in raw v2. The earlier eta-range author correction was completed before raw v2 was saved and is not a change in this canonical map.

The complete prefix was uniquely created at 2026-10-09 08:22:54 UTC after the exact root grant and precreate backup/identity guard. Its complete actual body matched the frozen prefix and independent backup at 08:23:02 UTC; my full actual LF1–206 readback completed at 08:23:16 UTC. This final document retains that entire 21,731-byte, 206-LF prefix byte for byte and appends only the present binding section. The prefix's earlier statements that canonical binding was pending describe that earlier stage; this section records its completion.

**Final verdict: PASS for the complete actual canonical SRT main c075a6c95e3f36cea42518b1eff70d98efdc7fd5 at work/relative-binder-random-spin-queries.md.** This is the binding of the same single complete nonauthor review, not another review vote. No mathematical, normalization, source-provenance or scope correction was made during canonicalization. Root and batch85_energy_bridge remain coauthors; my disclosed synopsis exposure and separate NRC authorship remain unchanged.

The intended review path is work/review-relative-binder-random-spin-queries.md. Whole-body identity and reversible-map code was used only to bind already read texts; no mathematical program, simulation or enumeration was run. This binding certifies these exact immutable bodies and does not certify a later altered body or an unread repository publication. Final review-object preservation and the eventual path/tree/commit/ref publication remain separate recorded operations. The original non-Gaussian full conformal scaling-limit target remains open.
