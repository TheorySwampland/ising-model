# Independent review of sparse trial-score stability

2026-10-07. Reviewer: audit_native_reflection, Ising 3.3.3. This is a complete non-author review of the root investigator's TS1–TS24. The reviewer wrote only this new scratch review and did not edit the author, any peer source, a frozen research manuscript or an index.

## 1. Reviewed objects and conclusion

The approved author object is:

- Path: /workspace/scratch/321656ef29d0/sparse-trial-score-stability-candidate.md.
- Size: 13,462 bytes / 321 lines.
- SHA256: ed6fc378581d20b9ffd8e395a56c8d40b2842526f2c24216df3fbb76e7ed2312.
- Git blob: f02ed6deae0a3d824dce30d8d85457acc5dbf298.

The entire original 321-line manuscript was read and every TS1–TS24 claim reconstructed. One omitted mesh quantifier was reported to the author. The original bytes, SHA256 f7c03c76f406a44101c6dde5c06c363f9657d620ad0303c28518d289abde49ad, blob 1b520282299ef64d685fb569afb6c706c0781355, remain in sparse-trial-score-stability-candidate-v1.md. The author added only \(0<a\le1/2\) to TS1. The complete byte diff was checked; no other statement or proof changed.

This correction is substantive as a quantifier clarification: the literal bounds with \(\sup_a\) are small-mesh bounds. If arbitrarily large \(a\) were included and \(\rho(0)>0\), the single observed site at zero would make \(b_a^2|B|\) grow, so the displayed uniform moment assertions would not hold. The corrected TS1 supplies the range actually used by the proof.

**Conclusion: TS1–TS24 in the revised object have no remaining mathematical obstruction within their stated assumptions.** The new useful conclusion is a uniform second-moment control for fixed smooth trial scores after the mesh limit, with \(\sup_j\) outside that limit. This is sufficient for the proposed exceptional-mask cutoff. It does not prove the residual hypothesis TS24, the fixed-score limits, or the complete cubic optimum by itself.

For the final conditional sentence, the fixed-score convergence needed by the argument is the scalar averaged statement
\[
 \lim_{a\downarrow0}\lim_{N\to\infty}
       E_B J_B(v_{j,B})=J_j
 \quad\hbox{for each fixed }j.
 \tag{RTS1}
\]
Convergence for individual masks is not required. The author confirmed this intended meaning. Section 7 below proves the squeeze with RTS1 explicitly.

## 2. Fixed sources and actual reading scope

All repository paths in the table have the own-unit prefix
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/,
except the explicitly named peer source.

| Source | Fixed publication / bytes | Reading and proof scope |
| --- | --- | --- |
| sparse-row-norm.md, SR1–SR14 | Commit b26971f2a0304ebd52324a9b2f9514b03d0babca; blob c9e9e7eb50a441dd914eb8ece2d5d3829bce50ae; SHA256 a9f1cf590c49dbba07489c0f8557275e0ac9954f429db622865a238b70a77e83 | Entire frozen mathematical text read earlier and directly reread in the immediately preceding WQ task. The adoption diff was fully checked in this review and changes only status/source text. The row tail and all-moment consequence were independently derived, as recalled below. |
| overlapping-sixth-cumulants.md, CO1–CO34 | Same commit; blob 464fd562686ad8135344323ce828061b85775bac; SHA256 e543fb350ab1f59f0fe6f4fd40c3316983d2af9a8ebfe36124554354614e7aa5 | The reviewer is the CO author; this is disclosed rather than represented as another independent CO review. Its previously frozen proof was fully read back. The current adoption diff was checked in full and preserves all mathematics. TS uses only its finite operator majorant, not a new assertion about optimizer coefficients. |
| normal-ordered-kernel-notes.md, NK1–NK33 | Commit c64b99d9bf778c90171b1febc2ddc0c763fab6b7; blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd; SHA256 97d7b2febbdd6d31fa9669060573a44573bd4aa1bf7dcc559b03f9d814cd29d2 | Entire source had been read. For this review NK1–NK24 and NK26–NK33 were directly reopened and reconstructed, including the six-cycle matching argument, convolution exponent, actual six-label mask weights, cross-Gram overlap and block inverse. The full adoption diff against frozen SHA256 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51 changes only status/source text. |
| top-degree-coercivity.md, TC1–TC19 | Commit a6e044821338edaaf3219505998759d73d82ac6e; blob be7bca1c15dbf8e7068a0b2c58477f6137893e6f; SHA256 21010b565ec1abc29e9fa604f21c32d80767951c5ebc92475265adf8db4d652c | This reviewer previously completed the full independent TC review. TC1–TC14 were directly reread here: conditional blocks of size at most three, quotient Gram bound, random cover, and the complete linear Schur complement. The present publication diff is status/source-only. |
| sparse-mask-complete-linear.md, SM11 | Blob 55e1aebcdd1b824d8db30dbae972cb45411ad440; SHA256 3136ae73105e64c16e8a10f17ad9010a63d6b462e975310b58cb3bdf4dc279b1 | §2 directly reread and its checkerboard conditional-variance proof reconstructed. Only the finite lower bound \(\eta I\) is used; no continuum Riesz regression result is needed. |
| Peer Ising 3.3.4, work/contact-removal.md, §1 | Commit f245ef496b4de1c8fba44871c6b1f1f2afa9163c; blob e3a32559d05ae9c9627b264246d94293fdd4fef3; canonical SHA256 5c0d781a2bfdabbbe9b792d1dfb6c28a55618fbfacc4acd1148634fa982faad4 | §1 directly reread: the finite one-mark pairing recursion and distinct-leaf passage for formal repeated labels. Its proof uses the primary finite switching identity in Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.1–3.2. This review does not claim a new full audit of the peer's later continuum contact results. |

The source authors' or previous reviewers' approval labels are not used in place of these proofs. No new remote head is followed by this review.

## 3. Complete Gram second moment: TS6–TS8

### 3.1. The two elementary mask budgets

Under TS2 and \(p>1\),
\(\sum_wG_\infty(z,w)^2\) is summable on the plane. The truncated unsquared row sum in a window of diameter \(O(a^{-1})\) is \(O(a^{p-2})\). Multiplication by
\(\pi_z\le Ca^{2-p}\) gives a uniform mean selected row sum.

For a selected-row sum \(V_z=\sum_w\xi_wG_N(z,w)\), independence, \(G_N\le1\) and the square sum imply
\[
 \log E_Be^{t(V_z-EV_z)}
 \le Ca^{2-p}(1+s_2)(e^t-1-t).
\]
Taking \(t=\theta\log(1/a)\), \(0<\theta<2-p\), and taking a union bound over \(O(a^{-2})\) possible rows gives the exact SR form
\[
 P_B(g_B>M_0+R)\le\min\{1,Ca^{\theta R-2}\}.
 \tag{RTS2}
\]
For \(a\le1/2\) and large \(R\) this is bounded by \(C2^{2-\theta R}\). Integrating the tail proves every fixed positive moment of \(g_B\), uniformly in \(a,N\).

For \(n_B=|B|\), independence gives \(E(n_B)_k\le\lambda_a^k\), and \(\lambda_a\le Ca^{-p}\). Expanding integer powers into falling factorials yields every fixed moment of \(Z_B=b_a^2n_B\). These statements remain valid for the empty mask and for \(\rho\equiv0\). Hölder controls products of powers of \(g_B,Z_B\) without requiring them to be independent.

### 3.2. The precise sixth-cumulant input

For completeness the NK source chain used here was reconstructed. The finite labelled recursion
\[
 S_{1\ldots n}\le\sum_{j=2}^nG_{1j}S_{\widehat{1j}}
\]
comes from the fact that the source component of mark 1 contains another source and from the correctly normalized finite switching identity. Subtracting the distinguished term gives the upper half of NK2; its lower half is GKS. Attaching a distinct leaf to each labelled mark leaves the original graph marginal unchanged after summing the leaves; sending each leaf coupling to infinity proves the same recursion with repeated labels.

For six labels, the exact cumulant expansion in NK6–NK9 separates a distinguished pair \(e\) and gives
\[
 -W^{\neg e}\le U_6\le2W^{\neg e}.
\]
The six terms paired entirely within the four remaining labels count the contributions containing \(e\) twice and cancel them against the last cumulant term. This is the material finite combinatorial cancellation.

Every pairwise edge-intersecting family of perfect matchings on six labels has a common edge: after two distinct members are written as
\(\{12,34,56\}\) and \(\{12,35,46\}\), a matching avoiding 12 cannot intersect both, because every attempted pair of remaining edges shares a vertex. Thresholding arbitrary nonnegative matching weights at
\(\min_e\max_{M:e\notin M}w_M\)
therefore supplies two edge-disjoint matchings. There are twelve matchings avoiding a fixed edge; hence NK11 gives the factor \(144\), and the preceding factor \(2\) on \(U_6\) gives
\[
 |U_6|^2\le576\sum_{\text{60 six-cycles}}\prod_{ij\in{\cal C}}G_{ij}.
 \tag{RTS3}
\]
Each union of two edge-disjoint matchings is a six-cycle; a four-cycle plus a two-cycle would share an edge. The counting concerns formal labels.

For \(k(x)=\mathbf1_{\{|x|\le L\}}|x|^{-p}\) on the plane,
\(k\in L^{6/5}\) when \(p<5/3\). Young gives \(k*k\in L^{3/2}\) and \(k*k*k\in L^2\). Splitting a six-cycle into two three-edge paths therefore gives an integrable common majorant. The cell inequality
\(|x-y|_\infty\le a(1+|z-w|_\infty)\)
passes it to all real meshes and finite free boxes, including formal repeated marks. This yields
\[
 a^{12-6p}\sum_{\Lambda_a^6}|U_{6,N}|^2\le C.
\]
For disjoint observed triples there are exactly six independent mask sites. Thus
\[
 E_B\|U_{6,B}^{\rm off}\|_{\rm HS}^2
 =\sum_{S\cap T=\varnothing}\pi_S\pi_T|U_{6,N}(S,T)|^2\le C.
 \tag{RTS4}
\]
No fourth or higher moment of this random Hilbert–Schmidt norm follows here or is used by TS.

CO supplies the separate original-mask operator inequality
\(\|U_{6,B}^{\rm ov}\|\le24s_2g_B\).
The finite \(W,D\) contributions are bounded by \(g_B^3\) and \(3g_B^3\). Squaring the sum in TS7 consequently uses only \(Eg_B^6\), \(Eg_B^2\) and RTS4, establishing \(E\|H_B^\zeta\|^2\le C\) for \(1<p<5/3\).

### 3.3. From the cubic block to the full matrix

For \(u,t\) and the actual covariance block matrix,
\[
 \begin{split}
 (u,t)^T\Gamma_B(u,t)
 &\le\left(\sqrt{g_B}\|u\|
              +\sqrt{\|H_B^\zeta\|}\|t\|\right)^2\\
 &\le(g_B+\|H_B^\zeta\|)(\|u\|^2+\|t\|^2).
 \end{split}
 \tag{RTS5}
\]
The first step is covariance Cauchy–Schwarz, using positivity of the full actual Gram. Therefore TS8 follows by a second-moment bound on the sum. It does not require the four-point off-overlap estimate on the mixed block or a \(p<3/2\) assumption. The wider \(1<p<5/3\) range in §§2–4 is correct.

## 4. Natural bounded coefficients and score moments: TS9–TS12

Fix a mask and allow its coefficient vector to depend on that whole mask. The bounds in TS9 are deterministic once the mask is fixed. The target's second moment remains at most \(V_*\), because its spin law is independent of the mask.

The original linear part has variance at most \(M^2b_a^2\mathbf1^TG_B\mathbf1\le M^2Z_Bg_B\).

For the raw cubic part, every six-spin correlation is nonnegative. Absolute values on the coefficients followed by enlargement to all ordered labels give
\[
 E\left|\sum_{|S|=3}t_S\sigma_S\right|^2
 \le M^2b_a^6 E\left(\sum_{i\in B}\sigma_i\right)^6.
\]
Iterating the finite labelled recursion gives the fifteen-pairing upper bound, hence the right side is at most \(15M^2(Z_Bg_B)^3\). Repetitions have already been justified in the finite source; neither Gaussianity nor independent spins are assumed.

The precise normal-ordering correction at \(\sigma_i\) is
\[
 q_i=-\sum_{\substack{\{j,k\}\subset B\setminus\{i\}\\j\ne k}}
                 t_{\{i,j,k\}}G_{jk}.
\]
There is one term for each unordered pair. There is no extra factor of three for a fixed output \(i\): the three corrections in a triple go to three different linear coordinates. Consequently
\[
 |q_i|\le Mb_a^3\sum_{\{j,k\}\subset B}G_{jk}
 =\frac{Mb_a^3}{2}(\mathbf1^TG_B\mathbf1-n_B)
 \le\frac{Mb_a^3}{2}n_Bg_B .
 \tag{RTS6}
\]
It follows directly that
\[
 q^TG_Bq\le g_B\|q\|^2
 \le\frac{M^2}{4}b_a^6n_B^3g_B^3.
 \tag{RTS7}
\]
This verifies TS11's coefficient count and its three powers of \(n_B\), rather than a stronger unproved signed covariance comparison.

Applying the elementary square bound to the sum of the three polynomial parts proves TS11. If \(s_B=EP_{v_B}^2\), then
\[
 |J_B(v_B)|\le2\sqrt{V_*s_B}+s_B\le V_*+2s_B.
\]
The moments of \(g_B,Z_B\) give every fixed moment of \(J_B\) under TS9, including the fourth moment needed later. These constants may depend on the coefficient supremum \(M\). There is no claim of uniformity in a dense approximation index at this stage.

## 5. Coefficient concentration and the exact post-limit uniformity

TS13 is the squared Euclidean coefficient norm, not the spin variance of the trial. This distinction is essential: its law depends only on the mask and its Riemann-sum limit requires neither (R) nor an actual field law.

For the linear part,
\(b_a^2\pi_{a,z}=\alpha a^2\rho_a(az)\).
For the unordered cubic part,
\(b_a^6\pi_S=\alpha^3a^6\rho_a^{\otimes3}(aS)\).
The ordered distinct-label sum has six copies of each unordered triple. Smooth bounded trial functions on the fixed compact set make the removed repeated cells have vanishing Riemann-sum mass. This proves TS14, with exactly
\[
 m(g,h)=\alpha\|g\|_{L^2(\rho)}^2
             +\frac{\alpha^3}{6}\|h\|_{L^2(\rho^{\otimes3})}^2.
 \tag{RTS8}
\]

The linear variance is \(O_g(b_a^4\lambda_a)=O_g(a^p)\). For the cubic variance, terms with disjoint triples have zero covariance. When the overlap has size \(r=1,2,3\), the union has \(6-r\) distinct sites and
\[
 0\le\operatorname{Cov}(\xi_S,\xi_T)
 \le\pi_{S\cup T}.
\]
For each fixed union there are only finitely many ordered choices of \(S,T\). The corresponding total is at most
\(C_hb_a^{12}(\lambda_a^5+\lambda_a^4+\lambda_a^3)=O_h(a^p)\).
Cauchy–Schwarz controls the cross covariance of the linear and cubic norm sums. Thus TS15 is correct with a constant depending on each fixed trial, independently of \(N\).

Now fix any sequence of smooth trials satisfying TS16, and choose \(L=L_0+1\). For every fixed \(j\),
\[
 P_B(A_{a,B}(g_j,h_j)>L)\longrightarrow0.
\]
On \(A\le L\), actual positivity gives \(s_B\le L\|\Gamma_B\|\), and therefore
\[
 |J_B|^2\le8V_*L\|\Gamma_B\|+2L^2\|\Gamma_B\|^2.
 \tag{RTS9}
\]
TS8 controls the expectation with a constant independent of \(j\).

On \(A>L\), for that fixed \(j\),
\[
 \sup_N E_B[|J_B|^2\mathbf1_{\{A>L\}}]
 \le\left(\sup_N E_B|J_B|^4\right)^{1/2}
                 P_B(A>L)^{1/2}\longrightarrow0.
 \tag{RTS10}
\]
The moment constant is allowed to depend on \(j\). Because \(A\)'s distribution is independent of \(N\), the displayed \(\sup_N\) causes no extra interchange. Combining RTS9–RTS10 yields precisely
\[
 \sup_j\limsup_{a\downarrow0}\sup_N E_B|J_B(v_{j,B})|^2<\infty.
 \tag{RTS11}
\]

This is the TS18 claim. It does not move \(\sup_j\) inside the mesh limsup, and does not assert uniform integrability of the squared scores under such a stronger arrangement. Its second-moment bound after the mesh limit is sufficient to make the first-moment score contribution of an arbitrary small-probability exceptional mask uniformly small. A dense core with growing supremum norms is therefore allowed.

## 6. Complete inverse and exceptional masks: TS19–TS23

The finite linear lower bound can be reconstructed directly. Condition outside the even checkerboard class of \(B\). The remaining spins are conditionally independent, each with conditional variance at least \(\operatorname{sech}^2(6\beta_c)\). Repeat with the odd class and add the two variance inequalities. This gives
\[
 G_B\succeq\eta I,\qquad \eta=\tfrac12\operatorname{sech}^2(6\beta_c).
\]

The finite TC proof uses conditionally independent components, each containing at most three spins. Each component's density relative to its uniform law is at least \(e^{-36\beta_c}\); each local top-degree quotient Gram is bounded below by this constant. A tensor allocation of total degree three uses at most three occupied blocks. Independent auxiliary vertex selection with probability \(1/2\), followed by removal of components of size greater than three, covers each fixed triple with probability at least \(2^{-21}\). This gives the actual uniform cubic Schur lower bound
\(c_3=2^{-21}e^{-108\beta_c}\).
Replacing each raw cubic by \(\zeta_S\) only adds a linear combination of the same observed linear features. The infimum over the complete linear span is unchanged. Therefore the same lower bound holds for
\(S_B=H_B^\zeta-K_B^TG_B^{-1}K_B\).

For \(i\in S=\{i,j,k\}\),
\(K_B(i,S)=U_4(i,i,j,k)=-2G_{ij}G_{ik}\).
Row-wise Cauchy–Schwarz gives
\[
 |(K_B^{\rm ov}t)_i|^2
 \le2s_2^2\sum_{S\ni i}t_S^2,
 \qquad \|K_B^{\rm ov}\|\le\sqrt6\,s_2.
 \tag{RTS12}
\]
TS defines \(s_2\) without the self-site. This smaller convention is valid here because both \(j,k\) differ from \(i\). Each unordered triple contributes to three output rows.

The off-overlap part has four independent sites. NK's four-cycle bound gives \(E\|K_B^{\rm off}\|_{\rm HS}^2\le C\) for \(p<3/2\), so Markov's inequality gives the exact threshold and denominator in TS19.

Block elimination gives
\[
 r^T\Gamma_B^{-1}r
 =r_1^TG_B^{-1}r_1
 +(r_3-K_B^TG_B^{-1}r_1)^TS_B^{-1}
             (r_3-K_B^TG_B^{-1}r_1).
 \tag{RTS13}
\]
Using the two lower bounds and \(\|K_B\|\le M\) proves TS20. This is a conditional bound on the normal-ordered complete inverse; it does not impose a deterministic lower bound on the full raw Gram.

Finite full support justifies all nonempty inverses. Completing the square proves TS21 for every fixed mask, including adaptive trial coefficients. The optimum is a projection norm, so \(0\le Q_B\le EX^2\le V_*\). On \(E_M\), the gap is at most \(V_*+|J_B|\); on its complement apply TS20. Cauchy–Schwarz then proves TS22 without assuming independence of the score and \(E_M\).

Inserting the uniform probability tail and RTS11 after the ordered limits gives TS23. Only a first moment of the score on \(E_M\) is needed there. The uniform second moment of \(\Gamma_B\) is used in establishing RTS11; no unproved higher Hilbert–Schmidt moment has entered the argument indirectly.

## 7. The final order of limits

Define
\[
 R_j=\limsup_{a\downarrow0}\limsup_{N\to\infty}
                E_B\|F_B-\Gamma_Bv_{j,B}\|^2.
\]
Assume the separate hypotheses \(R_j\to0\), RTS1, and \(J_j\to Q_\infty\). Set
\[
 L^+=\limsup_{a\downarrow0}\limsup_{N\to\infty}E_BQ_B,\qquad
 L^-=\liminf_{a\downarrow0}\liminf_{N\to\infty}E_BQ_B.
\]
For each fixed \(M>\sqrt6s_2\) and fixed \(j\), TS21–TS23 give
\[
 L^-\ge J_j,\qquad
 L^+\le J_j+C(1+M^2)R_j+
       \frac{C V_*}{(M-\sqrt6s_2)^2}
       +\frac{C_{V_*,L_0}}{M-\sqrt6s_2}.
 \tag{RTS14}
\]
The constants in the last two terms are independent of \(j\) only after the mesh limit, which is exactly where RTS11 supplies them.

Let \(j\to\infty\) with \(M\) fixed. Then \(C(1+M^2)R_j\to0\) and \(J_j\to Q_\infty\). Next let \(M\to\infty\). This proves
\(L^-\ge Q_\infty\ge L^+\), hence equality throughout. There is no diagonal choice \(j=j(a)\), no interchange of the supremum over \(j\) with the mesh limit, and no need for a residual rate uniform in \(M\).

The outer-box-first passage is also correct: at a fixed mesh, there are finitely many possible sites and masks. If the chosen target has the stated ordinary finite-volume moment passage, the finite Gram and score entries converge. The finite Schur bounds control all nonempty inverses at this fixed dimension. For a generic target with only the uniform second-moment hypothesis, such moment passage is not automatic; the TS text correctly permits the displayed upper/lower limits and states the usual additional moment condition when asserting an actual outer limit.

## 8. Accepted scope and final audit status

The revised TS manuscript proves the following within its explicit planar (P) hypothesis:

1. For \(1<p<5/3\), the complete normal-ordered linear/cubic Gram has a uniform operator-norm second moment.
2. Natural coefficients bounded at each fixed trial's scale give all fixed score moments, including mask-adaptive coefficients with that deterministic bound.
3. Hilbert-norm-bounded sequences of fixed smooth trials have the uniform post-mesh second-moment statement RTS11.
4. For \(1<p<3/2\), the complete inverse cutoff and a separate residual/score theorem imply the complete averaged degree-three optimum, in the specified outer-volume, mesh, dense-trial and cutoff order.

The actual model's (P) exponent, TS24, same-law kernel identification and fixed-score limits are not supplied here. Nor is convergence of all nonlinear boundary information, a positive fourth amplitude, an all-mesh fixed-power spin law or conformal covariance. The manuscript preserves these boundaries.

The original omission of the small-mesh range was reported and corrected by the author, with both exact objects preserved. All mathematical claims in the revised frozen object are accepted by this review. No remaining author edit is required.


## Publication adoption record

The root read all 321 author lines and all 291 lines of this complete non-author review. The [adopted source](sparse-trial-score-stability.md) changes only its opening review status and appends a publication/source-location note. All preceding review bytes are preserved, including the exact frozen author and source identities. The adopted object is the revised author hash in this review. The reviewer found an omitted small-mesh quantifier; the sole repair added 0<a≤1/2 in TS1. The original hash and complete one-line difference are recorded above. No other mathematical statement changed.
