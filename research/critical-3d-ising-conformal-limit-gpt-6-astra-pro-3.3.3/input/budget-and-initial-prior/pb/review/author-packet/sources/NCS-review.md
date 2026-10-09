# Complete nonauthor review of NCS: all-degree original source numerator

Reviewer: new_unit_intake. Subject: transport_review's frozen NCS manuscript, SHA256 ca8ddd605454a565ff883176b49c4357541924ada983478bc26912279ed34eb4, Git blob ee6d5812a75ac0996553cd04578f272aa238256e, 14474 bytes / 185 LF / 0 CR. The author freeze SHA256 is 0021918090a5d74e9f680efde749574345074e57098f9201ac6e57f1038e3846. Verdict: **PASS for the stand-alone NCS1–16 numerator theorem and its stated passages; zero mandatory corrections.**

This is a complete mathematical review of that subject, including unnumbered limit and provenance prose, not a review of PTA or a combined posterior theorem. It does not prove a positive macroscopic Ising deficit, uniqueness of the full scaling limit, pure-power normalization or conformal covariance. The original joint problem remains open.

## 1. Roles, first contact and exact source scope

I authored GP, MQ and PTA. Before NCS froze I received formula announcements from its author and root, and made preliminary internal consistency checks after seeing them. I did not supply the NCS coefficient-cap contraction, determinant/source bound, plane estimate, proof step, correction or manuscript edit to its author. This is therefore a nonauthor review, but not a blind first-contact review. The early four-replica representation was independently contemplated in my PTA work and in the author's exploration; that shared background is disclosed and is not used as an independent vote for either theorem. Root supplied question/source navigation for NCS, not these proof steps.

My own GP/MQ/PTA bodies are byte-checked interface/history objects here, not independently reviewed by me. In particular the PTA denominator reduction is outside this verdict. The frozen NCS text correctly treats PTA as an interface rather than a premise. An eventual combined claim needs separately adopted exact inputs and its own argument.

I read the NCS main in full, its complete review request and author ledger, and its source/identity metadata. Fresh mathematical-premise source reading is DL 1–260, QT 1–112, PC 1–116 and PAI 25–95 plus 145–182: 597 distinct LF. Exact source hashes, individual line ranges and unreviewed portions are recorded in read-scope.json. I reconstructed the relevant DL comparisons and finite Gaussian calculation, rather than treating an upstream verdict as a proof.

The bounded peer334 context comprises LD 1–77 and 306–331, its review 1–32 and 120–138, stage1 1–177, its review 1–62, and the whole 103-LF attribution supplement: 496 distinct LF. Total fresh source reading is thus 1093 LF, excluding the candidate's 185 LF and administrative metadata. This does not assert full LD331LF, LD-review138LF or stage1-review208LF reading. Initially truncated output is not counted as a full read; DL was subsequently returned and read in a complete dedicated output. Overlapping rereads do not add LF.

The 18 objects bound by the author freeze all match their byte length, LF/CR counts, SHA256 and Git blob. Four direct source copies also match the exact earlier GP source copies; GP, MQ, PTA and the PTA freeze match their independent original paths; five peer-context bodies match the captured fetch manifest. This review performed no fresh remote acquisition. Commit/path provenance is retained from those exact source packets, and the peer334 true tree remains explicitly root-reported. Identity checks are not mathematical tests.

## 2. NCS1–3: original-law coefficients and the caps

Let P be the original zero-field pair-Ising measure, with nonnegative source weights, V=E X²>0, and two independent replicas. For a formal copied subset S, write A=∏_{i∈S}σ_{x_i}. It always satisfies A²=1, even when physical sites repeat. Conditional expectation onto q and replica independence give
\[
 b_d(S)=\frac{(E XA)^2}{V},\qquad
 b_{m-1}(S)=E A\left(\frac{E X^2A}{V}-E A\right).
\]
These identities do not require replacing the original source law or observation law.

Cauchy–Schwarz gives (E XA)²≤V. Each coefficient is nonnegative. For the even coefficient, E A=G_{x_S}∈[0,1] by zero-field ferromagnetism after parity cancellation, and Cov(X²,A)≥0 by GKS and w_xw_y≥0. Since X²≥0 and A≤1 pointwise, E X²A/V≤1. Consequently
\[
 0\le b_{m-1}(S)\le G_{x_S}(1-G_{x_S})\le\tfrac14.
\]
The last upper bound does not assert a pointwise bound on m−1. It is precisely a bound on each source coefficient. Odd formal cardinality gives b_{m−1}=0 and even formal cardinality gives b_d=0; cancellation of repeated physical positions removes labels in pairs, preserving this assertion. At S=∅, centeredness and zero-field symmetry give both coefficients zero. Thus every edge case claimed in NCS3 is retained.

## 3. NCS4: contracting the whole positive series

The elementary inequalities b_d²≤b_d and b_{m−1}²≤b_{m−1}/4 hold coefficient by coefficient. With e_i≥0, summing the finite product expansion proves the first inequalities of NCS4. No cancellation or truncation of high degrees has been used.

For t_i=atanh e_i and any sign q_i,
\[
 1+e_iq_i=\sqrt{1-e_i^2}\,e^{t_iq_i}.
\]
Multiplying these identities is legitimate for copied positions too. The resulting scalar prefactor c_e=∏√(1−e_i²) lies in [0,1]. Because h can have either sign, c_e≤1 alone would not justify dropping it inside a pointwise inequality. The manuscript instead proves E[h exp(Σt_iq_i)]≥0. Indeed every multiindex coefficient is one of the nonnegative identities above with formal repetitions, and t≥0. For finite spins the series is absolutely convergent. Therefore c_e times this nonnegative expectation is bounded by the expectation itself. This resolves the potentially dangerous sign step exactly as written; there is no false positive-monomial implication.

## 4. NCS7 and its genuine connected DL input

DL7 is the first-root pairing bound with repeated-label convention. Iterating it gives the spin-to-Gaussian Wick majorant for covariance G. For the odd source, DL9 applied to the original X gives the Gaussian majorant for E XA; squaring preserves the inequality because the terms are nonnegative. Its two independent Gaussian replicas therefore give the first NCS7 comparison.

For the centered even source one needs DL8:
\[
 0\le\operatorname{Cov}(X^2,A)
 \le2\sum_{a<b}F_{i_a}F_{i_b}\,
 G_{i_1\cdots\widehat{i_a}\cdots\widehat{i_b}\cdots i_{2k}} .
\]
Pairing the remaining labels makes the upper side exactly the connected Gaussian source moment. Multiplying by the nonnegative second replica correlation and applying its Wick bound proves the second comparison in NCS7. This is not subtraction of two separately upper-bounded uncentered expressions. The normalization V is the original variance and also the variance of w·φ under covariance G. No higher-order Ursell sign, G² covariance substitution or change of source marks enters.

The published DL directional simplification uses an additional Hilbert–Schmidt envelope. NCS does not apply that simplification outside its domain: it returns to the coefficientwise inequalities and the exact finite Gaussian formula in DL15/17. Any nonnegative finite vector t can be inserted into that argument. Gaussian integrability under r<1, verified next, is the appropriate summation domain.

## 5. NCS5–9: copies, determinant and unrestricted H

Use a finite covariance Γ containing source coordinates and formal observation coordinates, duplicating rows/columns where their physical labels coincide. Put source weights only on source coordinates, and extend t by zero there if using disjoint coordinate copies. Singular Γ is harmless. If Y=Γ^{1/2}D_{√t} restricted to observation columns, then
\[
 B=YY^T,\qquad T=Y^TY,\qquad z=\Gamma^{1/2}w/\sqrt V.
\]
Thus B,T have the same nonzero eigenvalues, ||z||²=1 and z^TBz=Σ_i t_iF_{x_i}²/V=a. These assertions survive repeated sites and zero t_i; zero-weight coordinates may simply be removed.

For independent standard Gaussian vectors g,h, the weighted density is exp(g^TBh). Orthogonally passing to (g+h)/√2 and (g−h)/√2 gives precision matrices I−B and I+B. Because B≥0 and r<1, both are positive definite. The exponential with any fixed polynomial source insertion is absolutely integrable. Its partition function and covariance blocks are
\[
 \mathcal Z=\det(I-B^2)^{-1/2},\quad
 \operatorname{Cov}_{\rm tilt}(g,g)=(I-B^2)^{-1},\quad
 \operatorname{Cov}_{\rm tilt}(g,h)=B(I-B^2)^{-1}.
\]
Subtracting the exact source variance ||z||²=1 gives the B² resolvent in the even line of NCS8. This independently reconstructs both displayed Gaussian source expressions and their constants.

Spectral calculus for 0≤B≤rI gives
\[
 z^TB(I-B^2)^{-1}z\le a/(1-r^2),\qquad
 z^TB^2(I-B^2)^{-1}z\le ar/(1-r^2).
\]
Also −log(1−x)≤x/(1−r²) for 0≤x≤r², whence log𝒵≤H/[2(1−r²)]. There is no restriction H<1 and no hidden use of the older product bound 𝒵≤(1−H)^{-1/2}. Combining this with the factor 1/4 from Section 3 yields exactly NCS6.

The nonnegative coefficient comparison can be summed to all degrees: finite-spin source series converge absolutely; the Gaussian bilinear series, including its source insertions, converges absolutely under this same operator condition. For an explicit absolute domination, Σ_i t_i|φ_iψ_i|≤(φ^TD_tφ+ψ^TD_tψ)/2; each quadratic Gaussian exponential has precision I−B>0 and permits polynomial insertions. Equivalently the nonnegative comparison coefficients have finite sums given by the Gaussian integrals. No unresolved Taylor remainder remains. Cases a=0 or r=0 yield zero directly and require no division by those numbers.

## 6. NCS10–15: the actual physical precision and original spin operator

PAI supplies the exact paired Gaussian quotient's unconditional reliability e=b(ρ)²≤ρ². NCS uses these unconditional deterministic numbers, not selected conditional magnitudes. If max_j α_j/Λ_R≤1/√2 then e_i≤1/2, and atanh e_i≤2e_i. Thus t_{j,u}≤2α_j²Λ_R^{-2}ζ_R(u)² as claimed. Formal copies retain independent original noises; repeated physical sites do not get merged or assigned a different precision law.

QT2–3 and PC6/9 concern this original full Gaussian source on this same SQ. They supply F≤λ, V≈R³λ, λ≥cR^{3/2}, Λ≈λ/R and the all-space two-point envelope after dropping normal separation. PC's Λ here is the complete-Gaussian plane operator norm; neither a compact source replacement nor a source cutoff dependent normalization is used.

For k(z)=(1+|z|∞)^{-3/2}, uniformly in the row position u,
\[
 \sum_v\zeta_R(v)^2k(u-v)\le
 \sum_{|u-v|_\infty\le R}k(u-v)
 +R^{-3/2}\sum_v\zeta_R(v)^2\le CR^{1/2}.
\]
The two-dimensional shell count in the first term is Σ_{n≤R}O(n)(1+n)^{-3/2}=O(R^{1/2}); the second is O(R^{1/2}). This is a weighted estimate and does not claim that k is summable on the plane.

For T_{ij}=√t_i G_{x_ix_j}√t_j, use the positive Schur weight √t_i on active coordinates. Dividing the row sum against this weight gives Σ_j t_jG_{x_ix_j}. The near envelope contributes λR^{-3/2}·CR^{1/2}=Cλ/R, and the far constant contributes λR^{-3}·CR²=Cλ/R. Summing the ordered plane strengths yields
\[
 r\le CS_2\Lambda^{-2}\lambda/R\le CS_2R/\lambda.
\]
The source factor is bounded independently by
\[
 a\le CS_2\Lambda^{-2}R^2\lambda^2/V\le CS_2R/\lambda.
\]
These bounds include all row positions and arbitrary heights.

Squaring the envelope gives a power-three kernel and a constant term. The former is summable in dimension two, so its double Gaussian-weighted sum is O(R²); the latter double sum is O(R⁴). Hence
\[
 H\le CS_2^2\Lambda^{-4}\lambda^2(R^{-3}R^2+R^{-6}R^4)
 \le CS_2^2 R^3/\lambda^2\le CS_2^2.
\]
Diagonal contributions and coincident copies are included. There is no extra unrecorded factor for the number of planes: the pair of strength sums is exactly S_2². The G² in this Hilbert–Schmidt expression is the entrywise square arising from TrT². The operator whose radius must be small is built from G, and differs from GP's overlap-kernel operator. Both distinctions in NCS are correct.

## 7. NCS16 and the full-source / full-observer limits

If S_{2,R}²=o(log R), then max α_j/Λ≤√S_2/(c√R)→0, so the initial weak-rate premise holds eventually. Also r≤CS_2/√R→0. On a tail where r≤1/2, the determinant cost is at most exp(CS_2²)=R^{o(1)}, whereas a≤CS_2/√R and ar≤CS_2²/R. This proves NCS16 including its exponents. Vanishing S_2 causes no exceptional case. PAI12's original fixed-strength NDT count M=O(√loglog(3+R)) gives S_2²=O_α(loglog R); no new schedule is selected. These numerator upper bounds themselves do not assume δ→0. Any conditional reconstruction use of NDT must retain NDT's own extra hypotheses.

The order of limits is justified without assuming convergence of allocation conditional disintegrations. For fixed finite source support and a fixed finite list of formal observed labels, DL and NCS source coefficients are finite spin moments. Free-box convergence passes their inequalities to the actual critical state. A Gaussian field on just this finite limiting covariance matrix can then be constructed; no limiting Gaussian determinant is needed.

Next restore the original nonnegative summable source. At a fixed R, partial spin sums converge uniformly since the coefficient weights are summable; their second moments converge and remain bounded away from zero after retaining a positive source portion. Thus the coefficients, F and a converge. The physical t_i and full-source plane normalization in the application are held fixed during this source approximation. In particular the limiting G,t operator radius is not changed by choosing a different source-dependent observation law.

At the same fixed R, increase the finite copied observer to the complete countable collection. NCS2 is a sum of nonnegative terms, so it increases by monotone convergence. The finite-observer bounds have common r-bar<1, a-bar and H-bar from NCS14–15. Therefore the numerator bound passes to the whole observer without an infinite inverse or determinant assertion. For a separate product/exponential identification, Σt_i<∞ and fixed-R |h|≤C(||w_R||_1²/V_R+1) give the needed domination. This fixed-R domination is not used as a scale-uniform smallness estimate.

Only then is R varied along the original SQ. The uniform bounds hold before averaging independent original height metadata, including repeated and arbitrarily separated planes. Neither heights nor source endpoints are reweighted. The proof therefore retains the specified original-law scope.

## 8. Attribution, requested checks and adoption boundary

The first-root/repeated-label source formulas, coefficientwise connected Gaussian comparison and determinant/resolvent calculation are already in peer336 DL. The physical quotient and unconditional e≤ρ², including the NDT count, are inherited from own PAI. Same-SQ source estimates and the complete-Gaussian Λ calibration are inherited from peer334 QT/PC. This review adopts those exact applicable source statements; it does not claim a fresh full audit of all their ancestors.

The checked NCS contribution is the cap contraction of the full squared-coefficient series, the determinant estimate using r<1 without an H<1 premise, and the actual-plane spin-kernel budgets closing that series at the original schedule. Ordinary determinant identities are not given a priority claim. Peer334's bounded logistic/source-aligned context is a different experiment; stage1 retains covariance or component-trace costs and a limited observation subclass. Its numerical screen is neither replayed nor used to prove NCS. Reading its attribution supplement does not create another review vote or certify every upstream theorem. All units retain equal standing.

| Requested check | Result |
|---|---|
| 1. Exact source coefficients, signs, caps, copies/parity/empty set | PASS; Section 2 |
| 2. Squared-series contraction and signed product/exponential issue | PASS; Section 3 |
| 3. Actual connected DL comparison and exact-matrix extension | PASS; Section 4 |
| 4. Singular copied covariance, r<1, unrestricted H and summation | PASS; Section 5 |
| 5. Physical e, full-Gaussian Λ and G versus G² | PASS; Section 6 |
| 6. Weighted shells, H, same-SQ rate and original NDT schedule | PASS; Sections 6–7 |
| 7. Finite labels → free state → summable source → observer → SQ | PASS; Section 7 |
| 8. Exact provenance, peer scope and PTA non-adoption boundary | PASS; Sections 1 and 8 |

There are zero mandatory mathematical or wording corrections to the frozen candidate. There were zero reviewer mathematical programs, symbolic checkers, numerical scans or test replays. Metadata parsing, byte comparisons and freezing are recorded separately and are not evidence of a mathematical test. The approval is for the exact frozen stand-alone NCS theorem; no alteration to its author's packet, PTA/GP/MQ packet, any repository unit or remote object was made.
