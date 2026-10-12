# Independent review of the physical-plane conditional-covariance response

Unit **Ising 3.3.7**, batch **014**, 2026-10-12 UTC. Reviewer: **/root/weak_channel014**.

**PASS for the exact corrected author v2 identified in Section 12. Zero required repairs remain.** The complete original critical free nearest-neighbour Ising limit problem remains **OPEN**. This review certifies the stated finite and original-state identities and inequalities, together with their explicitly conditional scaling consequences; it does not certify the unpaid positive lower-bound target CC26.

## 1. Independence, scope, and actual reading

I did not contribute to the formation of the conditional-cumulant manuscript. My separate weak-channel author work does not supply any proof input to this packet. Root supplied the plane-pair response identity and requested the sign investigation; the author independently formed the physical fold and subsequent arguments, then located the classical Percus–Lebowitz mechanism. Root and the author are therefore contributors, and root's synthesis reading is not substituted for this independent review.

I fully read the exact 475-LF author v1 [main manuscript](conditional-cumulant.md) and its exact 161-LF [handoff](../msg/conditional-cumulant.md), including every displayed equation CC1–CC43, the source/execution disclosures, and the complete reproduced floating-point program. I reconstructed each proof analytically. After the requested repairs I fully read the corrected 475-LF v2 main and all 204 LF of its v2 handoff. The combined v2 display truncated part of the handoff; I then read that entire handoff separately without truncation. Both final identities were independently recomputed and match the author's freeze.

For the adopted conditional-kernel interface I fully read all 605 LF of [positive-kernel.md](positive-kernel.md) and all 100 LF of [review-positive-kernel.md](review-positive-kernel.md). The combined display truncated part of the review; that entire review was subsequently read separately without truncation. I also fully read all 159 LF of [information-flow.md](information-flow.md), and read the complete relevant Section 9, LF227–244, of [review-linear-screening.md](review-linear-screening.md). I do not describe that last targeted section as a full reading of the 325-LF LS review.

The local AGENTS.md, this unit's ENTRY.md, input/problem.md and input/README.md were read in full before this batch's author research; AGENTS2 was not read. No other unit or shared synthesis was changed.

The new classical input was checked against the original source: J. L. Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), 87–92, [author PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), [DOI](https://doi.org/10.1007/BF01646608). I read the complete returned renderer LF0–201 and actually viewed the existing original-page images for printed pp.88–91. This covers the GKS/FKG setup, transformation, (2.5a), domain product (2.8), domain monotonicity, and the complete proof (2.13)–(2.17). The signs and denominators were checked against those page images, not inferred from damaged OCR.

The required DSS finite comparison theorem and its full Section 2 proof had already been read from immutable [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3) during my separate WC author work. This review reconstructs its IF use. I also opened the [ADS original author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf) and read returned LF0–454, including its model conventions, Theorem 1.2, Corollaries 1.4–1.5 and the explicit nearest-neighbour application. ADS critical continuity is an inherited theorem, not a freshly audited proof of the entire 33-page paper. PK's more distant Hardy/Cramér/ZZ sources and BS/LS ancestors are not being reissued as new primary-proof audits.

## 2. The finite fold has the correct physical law

Write the finite domain as \(H_\Lambda\sqcup P_\Lambda\sqcup\theta H_\Lambda\). For each upper vertex,
\[
 \sigma_x=t_x+q_x,\qquad \sigma_{\theta x}=t_x-q_x,
\]
where exactly one of \(q_x,t_x\) is a sign and the other is zero. The disagreement set \(D=\{x:q_x\ne0\}\) determines which sector contains each upper vertex. The plane sign \(\tau_i\) occurs only in the agreement sector.

A reflected pair of upper/lower edges contributes
\[
 K_{xy}\big[(t_x+q_x)(t_y+q_y)+(t_x-q_x)(t_y-q_y)\big]
 =2K_{xy}(t_xt_y+q_xq_y).
\]
A reflected pair of attachments contributes \(2K_{xi}t_x\tau_i\). An edge entirely inside the fixed plane has only one physical copy and contributes \(K_{ij}\tau_i\tau_j\). Thus CC6 has exactly the claimed doubled upper and attachment coefficients and once-counted plane coefficients.

There is no interaction between the two sectors after \(D\) is fixed. The transformation is a bijection of the original physical configurations, so summing their weights gives exactly
\[
 Z_\Lambda=\sum_{D\subset H_\Lambda}
       Z_q(D)\,Z_t((H_\Lambda\setminus D)\cup P_\Lambda).
\]
The normalization is the partition function of this single physical domain. It is not the square of a full-lattice partition function or a new boundary law. The agreement partition includes the original plane exactly once. At zero couplings, each summand is \(2^{|H_\Lambda|+|P_\Lambda|}\), and the sum is \(2^{2|H_\Lambda|+|P_\Lambda|}\), confirming the free-spin factors without a numerical execution.

The usual two-independent-copy Percus identity in Lebowitz is an ancestry of the method, not a formula that can be transplanted with its denominator unchanged. CC6–CC7 derive the required physical-plane version directly. The original source's displayed normalization inconsistencies in (2.1) and (2.10) do not infect these equations.

## 3. The domain lattice condition and source sign

I checked CC8 on its stated class of finite zero-field ferromagnetic pair-interaction graphs. Put \(I=A\cap B\), \(X=A\setminus B\), \(Y=B\setminus A\), and initially remove edges from \(X\) to \(Y\). After summing the spins in \(X\) and \(Y\), respectively, retain the full positive functions \(F_X,F_Y\) of the \(I\)-spins. Every coefficient in their spin-monomial expansions is nonnegative: the expansion of each edge factor is \(\cosh K(1+\sigma_u\sigma_v\tanh K)\); parity kills some terms when spins are summed and never changes a coefficient's sign.

For this graph,
\[
 \begin{split}
 Z(A)&=Z(I)\langle F_X\rangle_I,\qquad
 Z(B)=Z(I)\langle F_Y\rangle_I,\\
 Z(A\cup B)&=Z(I)\langle F_XF_Y\rangle_I .
 \end{split}
\]
GKS for spin monomials, extended by the nonnegative coefficients, gives
\(\langle F_XF_Y\rangle_I\ge\langle F_X\rangle_I\langle F_Y\rangle_I\).
Restoring an \(X\)-to-\(Y\) edge increases only the union partition function, since its logarithmic derivative is a nonnegative spin-pair expectation. This proves CC8, including empty intersections and all free-spin factors.

Apply the result separately to the disagreement ambient graph and to the agreement ambient graph. For the latter, the sets are \((H_\Lambda\setminus D)\cup P_\Lambda\); complement reverses union and intersection but preserves the product inequality. Multiplication gives CC9. The two ambient coupling systems need not agree on the plane. Each is independently ferromagnetic, which is the only condition used here.

For fixed even labels, introducing missing independent spins and then positive edges shows domain monotonicity of correlations by GKS. In CC10 the repeated label \(x=y\) produces
\(w_x\widetilde w_x\mathbf1_{\{x\in D\}}\), not zero and not an additional correlation factor. Every other term is a nonnegative coefficient times a domain-increasing two-point function. Therefore \(F_{UV}\) is increasing. In the agreement sector, \(H_A\) is decreasing for even plane \(A\).

Conditional sector independence gives
\(\operatorname{Cov}_{\mu_\Lambda}(Q_UQ_V,\sigma_A)
 =\operatorname{Cov}_{\rho_\Lambda}(F_{UV},H_A)\).
Finite-lattice FKG applied to \(F_{UV}\) and \(-H_A\) yields the required nonpositive sign. For odd \(A\), global spin flip gives zero. This argument never applies GKS or GHS at an arbitrary fixed signed plane pattern; it averages the plane within the correct agreement-sector partition first.

The same check covers CC13. A term in \(Q_U^{2k}\) contains the indicator that every used vertex is present and the spin monomial of labels having odd multiplicity. Its parity is even and its coefficient is nonnegative. Repeated labels still impose membership even when they disappear from that parity monomial. The result is a raw even-moment inequality, not a sign theorem for conditional cumulants. The nonnegative source restriction is necessary to the proof; no signed-source matrix order is certified.

## 4. The passage to the actual original infinite state

For fixed finite \(U,V,A\), the finite-fold inequality is an inequality between bounded cylinder moments. Symmetric original free boxes converge to the specified original free state, so those moments pass directly. Neither convergence of an infinite doubled-coupling sign model nor conditional uniqueness on that model is needed.

Identifying the limiting cylinder inequality with the stated conditional covariance does require the original full-plane conditional-product theorem. I reconstructed that imported IF proof rather than treating finite DLR as an automatic infinite-plane Markov property.

For a complete fixed plane pattern \(\tau\), a finite upper half-box has common signed field \(g(\tau)\) and a remote-boundary field \(b\) between \(-h_N\) and \(h_N\). Monotone coupling and a union bound on a fixed finite target \(K\) give half the sum of the magnetization differences between those extremes. DSS Theorem 1.1 removes the common signed field. Adding the remaining nonnegative couplings and plus boundary fields of the full cube then gives
\[
 \sup_{\tau,b}
 \|\nu_N^{\tau,b}|_K-\nu_N^{\tau,0}|_K\|_{\rm TV}
 \le \sum_{x\in K}\langle\sigma_x\rangle_{Q_N}^{+}
 \longrightarrow0.
\]
The last step is ADS critical spontaneous-magnetization continuity for the actual unit-NN three-dimensional Ising model. The primary source explicitly includes that model. No H2 decay rate is needed.

The uniform bound makes the local zero-outer-field kernels Cauchy and measurable in \(\tau\). In the original state, first condition on the plane and the remote exterior of the cube. Finite DLR then separates the finite upper and lower parts. Replace both kernels using the uniform bound before averaging the potentially correlated exterior. Taking the limit on a countable cylinder algebra gives reflected conditional iid physical halves given the full original plane.

Consequently, for the actual conditional covariance,
\[
 E_\mu[(U-\theta U)(V-\theta V)\mid\mathcal B]
 =2\operatorname{Cov}_\mu(U,V\mid\mathcal B)=2v_{UV}.
\]
Since \(Q_UQ_V=(U-\theta U)(V-\theta V)/4\), CC14 and its factor \(1/2\) are correct. The finite-fold sign thus becomes CC3 in the original state.

For each fixed mesh \(a\), the compact upper sources involve finitely many spins. The volume limit is taken at that fixed mesh before any scaling limit. No rate in the target size or choice of an unproved diagonal sequence \(N(a)\) is used.

## 5. Pair-cumulant identities and actual plane-bond responses

Reflection and the conditional-product identity give
\[
 \operatorname{Cov}_\pi(v_{UV},W)
 =\operatorname{Cov}_\mu(UV,W)
  -\operatorname{Cov}_\mu(U\theta V,W)
\]
for plane-measurable \(W\). With \(W=\sigma_i\sigma_j\), all individual spin/source means vanish. The fourth-cumulant expansion subtracts
\[
 E(U\sigma_i)E(V\sigma_j)+E(U\sigma_j)E(V\sigma_i)
\]
from the first covariance. Reflection fixes the plane, so exactly the same two products occur in the second. Their cancellation proves CC16 without discarding contacts. If \(i=j\), each fourth cumulant may contain a nonzero repeated-spin term; their difference is zero, as is the covariance with \(\sigma_i^2=1\).

A finite plane tilt \(e^{sW}/Ee^{sW}\) is bounded at fixed \(s,W\), so it is the cylinder-limit of the correspondingly tilted free boxes. Because it is plane-measurable, it leaves the conditional half kernels unchanged. When the modified pair strengths remain nonnegative, the same finite-fold sign applies to those tilted boxes. Differentiating the bounded finite-source expectations proves CC18. This is a comparison within an actual family of plane-bond perturbations of the original state.

For one plane pair \(W^2=1\),
\[
 Ee^{sW}=\cosh s+g_e\sinh s,\qquad
 E[ve^{sW}]=Ev\cosh s+E[vW]\sinh s .
\]
Division gives CC19. Its derivative is
\(-B_e/(\cosh s+g_e\sinh s)^2\).
The denominator is strictly positive for finite real \(s\). Thus deletion of an original plane edge has a nonnegative effect on \(K_{UV}\); strict positivity was not established and must not be claimed.

The algebraic single-pair identity remains valid outside the ferromagnetic range; the general multiple-bond sign proof CC18 is used only in its stated ferromagnetic range. For nonadjacent pairs, the distinction between an observable tilt and adding a positive physical pair interaction is correctly retained.

## 6. The finite reveal formula and the infinite lower bound

Fix a past assignment of disagreement indicators and reveal the next indicator \(X_k\). Conditioning coordinates of the strictly positive lattice-condition law preserves that condition. For remaining configurations \(\omega\le\omega'\), the lattice condition gives
\[
 \rho(1,\omega)\rho(0,\omega')
 \le \rho(1,\omega')\rho(0,\omega),
\]
so the likelihood ratio of the \(X_k=1\) and \(X_k=0\) conditional laws is increasing. Under the \(X_k=0\) law, FKG makes tilting by that ratio increase expectations of increasing functions. Combine this with the pointwise increase of \(F_{UV}\) when the newly revealed vertex is included. This proves \(\delta a_k\ge0\); applying the same argument to \(-H_W\) proves \(\delta b_k\ge0\).

The two conditional-expectation martingales have increments
\((X_k-p_k)\delta a_k\) and \(-(X_k-p_k)\delta b_k\).
Cross-time products vanish by the martingale property. The same-time conditional product has expectation
\(-p_k(1-p_k)\delta a_k\delta b_k\).
After all finitely many upper coordinates are revealed, this gives CC22 exactly. Independence of the indicators is neither true nor needed.

For the original-state claim, fix only finitely many reveal vertices, finite \(U,V,W\), and a mesh if applicable. Every finite assignment of actual agreement/disagreement labels has positive probability by finite energy: it can be realized by a compatible assignment of finitely many physical spins. The conditional probabilities and conditional expectations in CC23 are ratios of bounded cylinder moments with positive limiting denominators. Therefore each finite reveal term and each weak sign passes from free boxes.

Retaining only the first \(m\) nonnegative terms before taking the volume limit gives CC24. Its factor 2 comes from \(v_{UV}=2E[Q_UQ_V\mid\mathcal B]\), not from a second plane copy. The support and finite reveal list may grow with \(a\), because the passage is done separately at each fixed \(a\). No claim that these partial sums exhaust the infinite covariance is justified or needed.

That last limitation matters for the conclusion: a lower bound on the finite-reveal sum is sufficient for a normalized response-gap lower bound. Without an exhaustion equality it is not equivalent to one. The requested Section 10 wording correction preserves the valid sufficient-target statements.

## 7. Normalized witnesses and the exact H2/G boundary

CC25 is the Hilbert-space projection inequality
\(\operatorname{Cov}(v,W)^2\le\operatorname{Var}(v)\operatorname{Var}(W)\).
For nonnegative combinations of plane pairs, GKS gives the lower sign of the pair covariance; the zero-field Lebowitz inequality gives
\[
 \operatorname{Cov}(\sigma_i\sigma_j,\sigma_k\sigma_l)
 \le G_{ik}G_{jl}+G_{il}G_{jk}.
\]
This is valid with coincident labels. Expanding the variance with nonnegative coefficients proves CC28–CC29. A zero-variance \(W\) has zero covariance with \(v\) and cannot be a witness. For \(T=\sum_i t_i\sigma_i\), \(t_i\ge0\), expansion of the same four-point bound gives \(ET^4\le3(ET^2)^2\), hence CC30. These are denominator bounds only.

For the scaling statements, H2 is the original all-real-mesh two-point limit at one fixed \(c>0\), \(\Delta\in(1/2,1)\); G separately assumes the joint centered Gaussian bulk-law limit for every fixed finite real Schwartz source vector. Neither is proved by this packet. The actual CC sources are fixed nonnegative compact smooth tests strictly above the plane. No complete microscopic Gaussian plane is assumed.

PK33 is a legitimate imported consequence of H2+G and the actual conditional-product law. Its proof retains the random conditional probability measure, identifies its Gaussian limit using the positive difference-kernel rigidity, then controls the conditional raw moments with fixed-source exponential envelopes. Conditional covariances converge to the deterministic \(Q(f,g)-Q(f,\theta g)\) in every finite \(L^p\). That proof does not exchange conditioning with a bulk weak limit.

Taking \(p=2\) gives \(\operatorname{Var}_\pi(v_{U_aV_a})\to0\). Cauchy–Schwarz then gives CC32 for any finite \(W_a\) of positive variance, even if its support or coefficients change with \(a\). This growing-support conclusion needs no dimension-uniform cumulant expansion: it follows from a single normalized covariance inequality at each mesh.

Thus CC26, if proved, would exclude G on H2. No such positive liminf is proved here. The sign of the response and the conditional necessity are compatible. BS4's additional joint trace-law hypothesis is not an extra input to CC31; the required PK33 statement uses the fixed bulk-source Gaussian branch already stated.

## 8. Exact six-spin cancellation: complete algebraic check

For any bounded upper \(U\), conditional iid gives \(D_U=U-\theta U\) conditional mean zero, conditional variance \(2v\), and conditional fourth cumulant \(2k_4\). Consequently
\[
 ED_U^4=2Ek_4+12Ev^2,\qquad
 \kappa_4(D_U)=2Ek_4+12\operatorname{Var}(v).
\]
The coefficient 12 in CC33 is correct.

In the six-site induced unit-NN domain, condition on its two plane spins. The two upper spins have internal coupling \(\beta\) and fields \(\beta p,\beta q\). For aligned plane spins the four weights are \(e^{3\beta},e^{-\beta},e^{-\beta},e^{-\beta}\). For opposite plane spins they are three copies of \(e^\beta\) and one \(e^{-3\beta}\). With \(r=e^{2\beta}\), direct summation therefore gives exactly
\[
 Z_+=\frac{r^2+3}{\sqrt r},\quad
 Z_-=\frac{3r^2+1}{r^{3/2}},\quad
 m_+=\frac{r^2-1}{r^2+3},\quad
 m_-=\frac{r^2-1}{3r^2+1}.
\]
The original plane factor is \(e^{\beta pq}\), counted once. Multiplying it by the squares of the half partition functions and removing a common factor gives
\[
 w_+=r^3(r^2+3)^2,\qquad w_-=(3r^2+1)^2.
\]
The two patterns in each class have equal multiplicity, which cancels in the class probability ratio. Since \(r>1\), both classes have positive weight and \(m_+>m_->0\); hence the conditional variance \(1-m_\pm^2\) is nonconstant.

Conditional independence identifies
\[
 g=E[U\theta U]=Em^2
 =\frac{(r^3+1)(r^2-1)^2}
        {r^3(r^2+3)^2+(3r^2+1)^2}.
\]
Three times the numerator minus the denominator is exactly twice
\[
 P(r)=r^7-6r^5-3r^4-3r^3-6r^2+1.
\]
Direct integer substitution gives \(P(2)=-159\) and \(P(3)=352\). The intermediate value theorem supplies a finite \(r\in(2,3)\) with \(g=1/3\). No uniqueness of this root is asserted or needed.

Because \(U,\theta U\) are signs, \(D_U^2=2(1-U\theta U)\) and \(D_U^4=4D_U^2\). Thus
\[
 \kappa_4(D_U)=8(1-g)-12(1-g)^2
             =4(1-g)(3g-1).
\]
At the stated root it vanishes while \(\operatorname{Var}(v)>0\), and CC33 forces \(Ek_4=-6\operatorname{Var}(v)<0\). This is an exact analytic counterexample to a fourth-cumulant-only inference. It is a finite graph at a specified algebraic temperature, not the infinite critical model, an H2/G counterexample, or a non-Gaussian scaling-limit proof.

## 9. Induced-matching likelihood cost

For a finite induced matching of plane edges, condition in the original tilted Gibbs law on every spin outside the selected endpoints. The induced condition removes all interactions between distinct selected pairs. Each endpoint has five remaining original neighbours, so the two endpoint fields satisfy \(|h_i|\le5\beta_c\), and the internal pair strength under the \(tW_\mathcal M\) tilt is \(J=\beta_c+t\).

For the edge product \(X=\sigma_{e_-}\sigma_{e_+}\), the conditional odds are
\[
 R=\frac{P(X=1\mid\mathrm{outside})}{P(X=-1\mid\mathrm{outside})}
   =e^{2J}\frac{\cosh(h_1+h_2)}{\cosh(h_1-h_2)} .
\]
The even, 1-Lipschitz function \(\log\cosh\) gives a difference bounded by
\(2\min(|h_1|,|h_2|)\). Hence, if \(|t|\le2s_0\),
\[
 \tfrac12|\log R|\le6\beta_c+2s_0,\qquad
 \operatorname{Var}(X\mid\mathrm{outside})
 =\operatorname{sech}^2(\tfrac12\log R)\ge c_0.
\]
This computation permits negative \(J\); no ferromagnetic comparison is used for that step. The fields remain bounded because only the selected pair strengths were changed.

Conditional pair independence and total variance give
\(F''(t)=\operatorname{Var}_{\mu_t}W_\mathcal M\ge c_0N\) for \(F(t)=\log Ee^{tW_\mathcal M}\). For \(s\ge0\), integrate over the square \([0,s]^2\):
\[
 F(2s)-2F(s)+F(0)
 =\int_0^s\int_0^s F''(u+v)\,du\,dv
 \ge c_0Ns^2 .
\]
For \(s<0\), apply the same formula to \(F(-t)\). Exponentiating proves CC41 with the stated \(|s|\le s_0\). All derivatives involve a bounded finite observable in an actual finite tilt of the original state.

The displayed spacing of matching edges leaves at least one unselected lattice gap between distinct endpoint pairs, so it is induced in the full NN graph. In a fixed physical patch \(N_a\asymp a^{-2}\). For fixed nonzero \(\lambda\) and \(s_a=\lambda a^{2-2\Delta}\), one has \(s_a\to0\) and \(N_as_a^2\asymp a^{2-4\Delta}\to\infty\). Thus the likelihood cost diverges in precisely the range where CC41 applies.

At bounded strengths a bounded chi-squared budget requires \(N_as_a^2=O(1)\). The same necessity for this growing-\(N_a\) family does not conceal a large-strength loophole: convexity makes \(F(2s)-2F(s)+F(0)\) nondecreasing as \(s>0\) grows and as \(s<0\) decreases. A bounded budget therefore forces \(|s_a|<s_0\) eventually for any fixed \(s_0>0\), by the CC41 lower bound at \(\pm s_0\); the bounded-strength bound then applies. No converse budget bound is claimed at \(s_a=O(a)\).

CC40 is separately Cauchy–Schwarz applied to \((v-Ev)(L_s-1)\). Centering \(W\) cannot remove its likelihood cost because the normalization cancels a deterministic shift of \(W\). Neither CC40 nor CC41 identifies the physical plane thermal exponent, provides a positive macroscopic response, or rules out every other renormalized observation scheme.

## 10. Numerical record and execution boundaries

The author's handoff records exactly **one new mathematical Python invocation**, reproducing its complete executed source and the twenty reported numerical maxima. It evaluates four plane rectangles, each at five inverse temperatures: **20 geometry/temperature cases**. It sums floating-point conditional spin weights and forms the correct physical plane law proportional to its original plane factor times \(Z_H(\tau)^2\). For each edge it tests only the quadratic expression \(w^\mathsf TKw/(w^\mathsf Tw)\) on the finite nonnegative grid \(w_i\in\{0,1,3\}\), excluding zero.

This was a search diagnostic. Its negative outputs do not prove even the grid-independent quadratic sign, let alone the more general bilinear or even-monomial theorem. The analytic fold proves those statements. The exploratory value 0.221 has no certified critical-temperature meaning. The exact cancellation polynomial was derived algebraically and did not come from an exact-rational enumeration.

I ran **zero new mathematical programs, zero simulations, zero finite numerical calibrations, and zero old checker reruns** for this review. There was no concrete numerical concern requiring reproduction of the author's exploratory run. Source reads, page-image views, text searches, byte/line/hash calculations, and ordinary blob-header calculations are source or administrative operations, not mathematical experiments. The prescribed uv Python runtime was used for metadata. No Git object or reference was written.

During this review, the independent WC reviewer identified a local quantifier repair in my separate WC author packet. Root explicitly authorized a brief return to those two author files, which were corrected and refrozen as WC v3, before this CC review continued. That author correction and its one pre-tool JavaScript parse failure are recorded in the WC handoff. They are not CC mathematical executions, CC proof contributions, or edits to the CC author files.

## 11. Requested author corrections and final disposition

The v1 displayed formulas and proofs checked out. The following requested revisions were implemented and fully checked in v2; they are not all typography:

1. Root's contributor synthesis read identified three missing backslashes before qquad, in CC17, CC21 and CC36. I checked those locations and asked that all three be fixed together.
2. My independent final wording audit found that the post-CC19 edge-deletion effect was called positive despite only \(B_e\ge0\) being proved and zero sources being allowed. It is now nonnegative. The two main-text descriptions and one handoff description of negative cumulants/functions likewise now use the exact term nonpositive.
3. Section 10 called CC26 equivalent to a suitably scaled response-gap lower bound. CC24 is only a one-sided finite-list lower bound and explicitly makes no exhaustion claim, while CC26 also permits more general even plane polynomials. The revised text states related sufficient targets rather than an equivalence.

Items 2–3 repair real strictness and logical-qualifier overstatements in prose; they do not require changing an equation, rerunning a program, or adding an unproved lower bound. This review does not erase that repair history by calling the whole revision typesetting-only.

The final corrected bytes have been checked. The certified increment is the exact original-state weak response sign, its finite nonnegative reveal lower bound, the conditional-variance witness reduction, the exact finite cancellation example, and the original induced-matching likelihood-cost obstruction. H2, G's exclusion, a positive continuum-source conditional fluctuation, a full non-Gaussian field limit, all required mixed moments, OS/clustering, separated smooth kernels and full finite-image Möbius/SCT covariance remain unpaid.

## 12. Verified input identities and version record

Ordinary blob SHA1 values below were calculated from the bytes with the standard blob header; these calculations did not write Git objects.

| Object actually read | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| CC author v1 work/conditional-cumulant.md | 32786 / 475 / 0 | 2b4eb89fc672471a03e13a089a28b25e571ae920eca5cab73f48cfdb823c1851 | cbded2de6fd33549d43a3e787d80323afc8c577c |
| CC author v1 msg/conditional-cumulant.md | 15444 / 161 / 0 | bfd56fd10ea25d0380fbdd7e1d6f708b22143bbd8b1e011804082a3ea2c824a5 | fd3b772ec4f028ac787577647d636e19d9cd0d61 |
| work/positive-kernel.md, fully read | 35888 / 605 / 0 | 19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548 | bd7ecb55c8e1e88e30d93ef7287000d8c5630828 |
| work/review-positive-kernel.md, fully read | 12288 / 100 / 0 | 7c4f71e26eb8f168ba4ef52dad9b94a09379b5a0b415b80953d54b1e4fe3c5db | 4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45 |
| work/information-flow.md, fully read | 12473 / 159 / 0 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |
| work/review-linear-screening.md, Section 9 only | 19940 / 325 / 0 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| Existing /tmp/hg013-lebowitz-ghs.pdf | 545349 / 2759 / 4315 | 6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20 | 71843beba8ed45474f6dd0e95bd4e986db7acb78 |

The PDF LF/CR figures are raw-byte counts, not readable-text line counts. The actual viewed image paths were /tmp/hg013-lebowitz-page-2.png through /tmp/hg013-lebowitz-page-5.png. No new PDF download, render, or false screenshot-image reading is claimed.

### Final corrected author v2, fully read and independently identified

| Final object | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/conditional-cumulant.md | 32822 / 475 / 0 | f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838 | 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac |
| msg/conditional-cumulant.md | 19889 / 204 / 0 | 61407341e35f9eb21b8a53e1462481604972971fd7cd72e2c2c0c625c94b1018 | 1bf59cc43a2b3fed348fb2c542614f162c0757af |

The final manuscript has all 43 tags in order, with no bare qquad remaining. The v2 handoff preserves both exact v1 identities, the original formation and numerical-run records, and distinguishes the three typesetting repairs from the five prose strictness/qualifier corrections. The author made those corrections; I never edited either CC author file.

**Final disposition: PASS, exact author v2 above.** This independent vote covers the valid results and their explicit scope, including the proof that the displayed lower-bound interface would suffice if paid. It does not assert CC26, a positive original macroscopic conditional fluctuation, or the full original target. Outstanding required repairs: **0**. New reviewer mathematical executions: **0**. Complete original problem: **OPEN**.
