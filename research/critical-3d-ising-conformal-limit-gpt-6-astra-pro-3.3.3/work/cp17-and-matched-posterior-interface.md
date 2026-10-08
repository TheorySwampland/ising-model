# CP17, the matched score, and finite smooth bulk records

Adopted in Ising 3.3.3, batch 47, after the [complete nonauthor review](review-cp17-and-matched-posterior-interface.md). The independent historical manuscript below correctly isolates CI7 as an assumption. The separately proved and reviewed [LC theorem](smooth-common-linear-record-compactness.md) now supplies exactly CI7 for the original bulk positive linear target; their composition is detailed in the [coordinating audit](review-density-and-smooth-record-chain.md). Original retained-boundary/all-bounded-Lipschitz CP17 remains distinct. Mathematical body unchanged.

2026-10-08 UTC. Ising 3.3.3 scratch follow-up by the old-unit investigator. This is a source reconstruction and a precise conditional interface, not an assertion that the original boundary condition CP17 has been proved. The root MP manuscript and its independent review remain unchanged. The current/mixing investigator is independently studying the uniform smooth-score approximation isolated below; no result of that ongoing investigation is presumed here.

## CI1. Exact original statement and current source version

The original statement is peer Ising 3.3.2, work/conditional-boundary-projection-continuity.md, CP17, at commit 0114906b853b3c24112d5ec7b465352d0a11ee36. Its exact main has 17,943 bytes / 264 LF, SHA256 6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b, Git blob 6502f046c222f34dda3718408c8605705b318bc5.

This investigation read all 264 lines, its coordinating review (115 lines, blob 8194bd713f80324abc4cc8d76b283f2868547da2), its independent peer review (176 lines, blob 38f6cfb57f98f9cbb134b83b75293793b50c2253), and our published input/conditional-boundary-intake-0114906b.md. The peer review's bounded-continuous decoder repair before CP7 is already present in the main. No further mathematical change was found.

The GitHub main ref was freshly read as b5100e502dd7992167b082c2df8dceed98168c08. A fresh fixed-pin fetch of the peer main at that commit is saved in sources/conditional-boundary-projection-continuity-b5100e5.md; it is byte-for-byte identical to the original above. Thus this is the original condition and its current revision at the checked main, rather than reliance on an old status label.

For each bounded Lipschitz target test \(f(A_n)\), CP17 asks
\[
\lim_{k\to\infty}\lim_{\varepsilon\downarrow0}\limsup_{n\to\infty}
\left\{
 E|E[f(A_n)\mid\mathcal T_n]|^2
 -E|E[f(A_n)\mid Z_n^{(k)}+\varepsilon\eta]|^2
\right\}=0.                                             \tag{CI1}
\]
Here \(\mathcal T_n\) is the retained sparse record, and the fixed finite coordinate \(Z_n^{(k)}\) must be a function of that same record. Independent auxiliary noise is adjoined to the full record. The compatible finite coordinates have a declared joint weak limit with the target and generate the proposed limiting record as \(k\) increases.

The motivating hierarchy is a complete separating microscopic boundary \(\mathcal F_n\), its original sparse reveal \(\mathcal B_n\), its pruning \(\mathcal T_n\), and then the finite coarsening. CP10 decomposes their projection losses exactly. Own BL controls only \(\mathcal B_n\) to \(\mathcal T_n\). Its actual geometric application, BL7, uses a compact smooth plane profile and an all-real-scale plane covariance calibration. This is not MP's full bulk Gaussian profile.

CP12 proves fixed finite Gaussian-noise posterior continuity by a local denominator bound and tight tails. CP14 is equivalent to the reverse posterior-energy bound CP6 under the stated joint-convergence and measurability hypotheses. CP15 is only a positive spin-linear exact-score bound. The peer itself explicitly says that a spin-linear result is insufficient for the determining nonlinear target class.

## CI2. What accepted MP actually supplies

The reviewed root author is root-matched-posterior/matched-reference-complete-posterior.md, 21,841 bytes / 344 LF, SHA256 e4646ca5bde77efde081e7cc8262527d0374c7f0bda9f1e6edce71242f10b438, blob 127cceec0237fb45a268d9e091e5bb049ea618d5. Its complete nonparticipating review is audit-old/matched-posterior-review/review-matched-reference-complete-posterior.md, SHA256 eaf44888207b57457d015840a8215c9ca2a6a04b221848068deab23e2ceb7e8b.

Keep exactly that same SQ list, \(w_x=e^{-|x|^2/(2R^2)}\), \(W=\sum w_x\), \(\lambda=\sum w_xG(0,x)\), \(X=\sum w_x\sigma_x\), \(V=EX^2\), and \(\delta=-\kappa_4(X)/(2V^2)\). Let \(s_x=\alpha w_x/\lambda\), \(\pi_x=s_x/(1+s_x)\), and fix \(0<\alpha\le\alpha_0\). Define
\[
 A=\sqrt S G\sqrt S,\quad f=E[X\sqrt S\sigma],\quad
 q=f^\top(I+A)^{-1}f,\quad U=X/\sqrt V.
\]
For the complete Gaussian or complete original erasure record \(\mathcal O_R\), write \(M_R=E[U\mid\mathcal O_R]\). On any subsequence of the same SQ list on which \(\delta_R\to0\), MP gives
\[
 E M_R^2-q_R/V_R\longrightarrow0.                       \tag{CI2}
\]
No such Gaussianizing SQ subsequence is asserted to exist. The strength is fixed before the scale limit. The fixed-degree limit followed by degree to infinity is the MP argument; no new degree/scale interchange is introduced here.

The common \(q\) is the Gaussian complete linear optimum and the erasure optimum over deterministic-coefficient linear scores. It need not be the erasure optimum over all mask-adaptive linear coefficients. This does not obstruct CI2 or the coarsening argument: the deterministic score is an actual function of each full record and satisfies \(EXL=EL^2=q\).

## CI3. Matching finite smooth coordinates exactly

Let \(\mu_R(x)=w_x/W\). Choose a fixed countable linearly independent family \(h_1,h_2,\ldots\in C_c^\infty(\mathbb R^3)\); it may be chosen dense in \(L^2(\mu)\), where
\[
 d\mu(t)=(2\pi)^{-3/2}e^{-|t|^2/2}\,dt.
\]
The family is fixed before \(R\), and may be fixed before \(\alpha\). Use the original sitewise Gaussian observation \(Y_x=\sqrt{s_x}\sigma_x+Z_x\), and the actual erasure bit \(B_x\). Define
\[
 \xi_x^G=Y_x,\qquad
 \xi_x^E=\frac{1+s_x}{\sqrt{s_x}}B_x\sigma_x,\qquad
 Z_R^\bullet(h)=\sum_x\sqrt{\mu_R(x)}h(x/R)\xi_x^\bullet .
                                                               \tag{CI3}
\]
For compact \(h\) these are finite sums at each \(R\); they are measurable in the declared full records. The erasure flags are retained as part of that record. The exact \((1+s_x)\) factor must not be dropped when claiming equality of scores.

Both vectors \(\xi^\bullet\) have covariance \(I+A\) and target covariance \(f\). Indeed \(E[\xi_x^E\mid\sigma]=\sqrt{s_x}\sigma_x\), \(\operatorname{Var}(\xi_x^E\mid\sigma)=1\); distinct conditional noises are independent. Thus every finite smooth-coordinate covariance matrix and target cross vector coincide between the two experiments.

For \(Z_R^{(k)}=(Z_R(h_1),\ldots,Z_R(h_k))\), put
\[
 C_{R,k}=E[Z_R^{(k)}Z_R^{(k)\top}],\quad
 a_{R,k}=E[U_R Z_R^{(k)}],\quad
 q_{R,k}=a_{R,k}^{\top}C_{R,k}^{-1}a_{R,k}.              \tag{CI4}
\]
Here \(q_{R,k}\) is normalized by \(V_R\); \(q_R/V_R\) is the complete normalized score.
The noise term gives
\[
 C_{R,k}\succeq
 \big(\langle h_i(\cdot/R),h_j(\cdot/R)\rangle_{\mu_R}\big)_{ij}
 \longrightarrow \big(\langle h_i,h_j\rangle_\mu\big)_{ij}.
                                                               \tag{CI5}
\]
The last matrix is positive definite. Hence for every fixed \(k\), \(C_{R,k}\succeq c_k I\) eventually, for a deterministic \(c_k>0\). This is not a uniform lower bound as \(k\) increases.

The complete covariance bound \(\|A\|\le\alpha\) and covariance Cauchy--Schwarz give \(q_R/V_R\le\alpha\). Therefore if \(d_{R,k}=C_{R,k}^{-1}a_{R,k}\),
\[
 \|d_{R,k}\|^2\le q_{R,k}/c_k\le\alpha/c_k.              \tag{CI6}
\]

## CI4. The exact remaining score approximation

The missing deterministic statement is
\[
 \boxed{\quad
 \lim_{k\to\infty}\limsup_{R\to\infty,\ R\in\mathcal S}
       \big(q_R/V_R-q_{R,k}\big)=0 ,
 \quad}                                                \tag{CI7}
\]
where \(\mathcal S\) is the same chosen SQ subsequence, with the same target and normalization. This is a uniform finite-smooth Galerkin approximation, rather than pointwise density at each fixed lattice width. Bounded operator norm alone does not justify exchanging the finite-span and scale limits.

Assume CI7. Add independent standard \(k\)-dimensional noise \(\varepsilon\eta\). The optimal linear energy based on \(Z_R^{(k)}+\varepsilon\eta\) is
\[
 q_{R,k,\varepsilon}
 =a_{R,k}^{\top}(C_{R,k}+\varepsilon^2 I)^{-1}a_{R,k}.
\]
Using the unperturbed coefficient \(d_{R,k}\) as a trial gives
\[
 0\le q_{R,k}-q_{R,k,\varepsilon}
 \le\varepsilon^2\|d_{R,k}\|^2
 \le\varepsilon^2\alpha/c_k.                            \tag{CI8}
\]
The nonlinear predictor of the noisy coordinate is at least as good as this trial. Nested conditional projections on the original experiment with the auxiliary noise adjoined give
\[
\begin{split}
0\le E|M_R-E[U_R\mid Z_R^{(k)}+\varepsilon\eta]|^2
&\le (E M_R^2-q_R/V_R)\\
&\quad +(q_R/V_R-q_{R,k})+\varepsilon^2\alpha/c_k .
\end{split}                                            \tag{CI9}
\]
Take scale limsup first on \(\mathcal S\) with \(\delta_R\to0\), then \(\varepsilon\downarrow0\) at fixed \(k\), then \(k\to\infty\). CI2, CI7 and CI9 prove the precise same-bulk, same-SQ, linear-target version of the CP17 residual condition. No fixed-test covariance limit was needed for this numerical residual inequality. Both experiments have the same \(q_{R,k}\), so a proof of CI7 is shared.

Replacing \(\mathcal O_R\) by a retained record requires the noisy coordinates to be measurable in that retained record. The full-record coordinates CI3 generally are not. A small difference between full and retained posterior energies alone does not make them retained-measurable. This separate construction cannot be omitted.

## CI5. Actual finite-record limits can be extracted on the same SQ sequence

No additional power-law hypothesis is needed merely to obtain subsequential finite-coordinate limits in this normalization. Define
\[
 \Xi_R(f)=\frac{\sum_x f(x/R)\sigma_x}{\sqrt{W_R\lambda_R}},
 \qquad c_R=\sqrt{W_R\lambda_R/V_R}.
                                                               \tag{CI10}
\]
The proved Gaussian source bounds give \(0<c\le c_R\le C\). Every fixed compact \(f\) obeys \(|f(x/R)|\le C_f w_x\), so nonnegative \(G\) and ordinary fourth-moment Wick domination give uniform second and fourth moments for \(\Xi_R(f)\). The same holds for the fixed Gaussian profile itself, and \(U_R=c_R\Xi_R(e^{-|\cdot|^2/2})\).

For any chosen countable smooth test list these bounds give tightness in the countable product Polish space. Explicitly select one compact interval per coordinate with summable exceptional probabilities and use compactness of the product. A subsequence of the same SQ list thus gives the target, all declared spin coordinates, and \(c_R\) jointly. Fourth bounds give uniform integrability of every fixed covariance product. The covariance values need not be known in advance or independent of the subsequence.

For Gaussian observations,
\[
 Z_R^G(h)=\sqrt\alpha\,\Xi_R(e^{-|\cdot|^2/2}h)+W_R(h),
 \qquad E W_R(h)W_R(g)=\langle h,g\rangle_{\mu_R},
                                                               \tag{CI11}
\]
where \(W_R\) is independent Gaussian noise. It converges jointly to independent isonormal noise over \(L^2(\mu)\), on every fixed test family. Thus the fixed-coordinate limit is identified once the same spin subsequence is selected.

The erasure identification is also direct. Conditional on all spins, subtract the mean from CI3. Its independent centered summands have conditional covariance exactly CI5's Gram matrix, with no spin dependence. For any fixed linear combination \(h\), the maximum absolute summand is at most
\[
 C_h\sqrt{\lambda_R/(\alpha W_R)}\longrightarrow0,        \tag{CI12}
\]
using the proved infrared bound \(\lambda_R\le CR^2\) and \(W_R\asymp R^3\). At fixed \(\alpha>0\), \(s_x\) is uniformly small in the tail; the harmless factor \(1+s_x\) is absorbed into \(C_h\).

For completeness, conditional characteristic functions give a uniform proof. Expand each centered summand characteristic function to second order. The sum of absolute third-order errors is bounded by its maximum absolute size times the sum of variances, hence tends to zero uniformly over all spin configurations. Taking the logarithm introduces an additional error bounded by the maximum single variance times the total variance, also tending to zero. The product therefore converges to the deterministic Gaussian characteristic function with covariance CI5. Multiplying by any bounded function of the spin coordinates and averaging proves stable convergence to independent Gaussian noise.

Conditional fourth moments of a centered independent sum are bounded by three times its total variance squared plus its maximum absolute summand squared times the total variance. These noise coordinates have uniform fourth moments, so the joint spin/record covariances are uniformly integrable. The Gaussian and erasure records consequently have the same limiting finite joint laws with the spin coordinates on this subsequence. This finite-coordinate assertion is not an equivalence of the complete experiments.

These extractions never replace SQ by a distinct historical-record selector. They only pass to a subsequence of a given SQ sequence. They do not identify the normalization with a fixed pure power, prove a unique limiting field, or produce a prescribed continuum boundary trace.

All these statements use the prescribed infinite free state. Their construction retains MP's order: at fixed width and finite source/observation supports exhaust the free outer box; remove the summable source cutoff; then increase observation windows for the complete posterior and complete score. A fixed compact smooth record has finite lattice support at each fixed width, so its atom/noise construction already passes at the first step. Only afterward is \(R\) sent along the SQ list. The auxiliary finite-coordinate noise is fixed until after that scale limit.

## CI6. Posterior of the declared limiting record

On a jointly convergent subsequence, peer CP12 extends from bounded continuous targets to \(U_R\) by uniform square-integrability. Truncate \(U_R\) continuously at fixed level \(L\); for any observation sigma-field,
\[
 \|E[U_R-\operatorname{clip}_L(U_R)\mid\mathcal A]\|_2
 \le\|U_R-\operatorname{clip}_L(U_R)\|_2.
\]
Uniform fourth moments make the right side tend to zero uniformly as \(L\to\infty\). Apply CP12 to the bounded truncation, then remove it. Therefore each fixed \(k,\varepsilon>0\) noisy-coordinate energy converges to its limiting counterpart.

If CI7 holds, CI9 identifies the limiting complete linear-target posterior energy with the posterior energy given the countable limiting smooth noisy-bulk record. This is the \(L^2\) target version of CP6 and its fixed continuous decoder approximation for that record.

This does not prove CP17 for each fixed clipped or nonlinear target merely by proving it for \(U_R\). The truncation above transfers continuity of fixed noisy-coordinate energies; it does not transfer full-record sufficiency from a linear target to every nonlinear function of it.

## CI7. Signed spin-linear extension: exact additional modifications

The root suggested extending MP to \(X_v=\sum_xv_x\sigma_x\), with \(|v_x|\le Cw_x\), still normalized by \(V_w\) and with \(\delta_w\). This is not a statement in the frozen MP author text. The following checked changes suffice for that extension; no positivity of a general inverse is invoked.

First \(\operatorname{Var}(X_v)\le C^2V_w\). Under every Gaussian field background, DSS bounds the absolute target gradient by \(C\) times the gradient envelope \(f_w\). MP16--MP22 retain their proofs with \(C^2V_w\) on the right; signed linear targets remain odd under zero-field spin flip.

Second, let \(\widehat v\) be the coefficients of \(X_v-b_v^\top u\). With \(z_x=\widehat v_x/w_x\) and \(r_x=v_x/w_x\), the residual coefficient equation is
\[
 (I+K)z=r,\quad
 K_{xy}=\frac{\alpha}{\lambda}{\bf1}_{x\in I}G(x,y)w_y,
 \quad \|K\|_{\infty\to\infty}\le\alpha<1.
                                                               \tag{CI13}
\]
Neumann inversion gives \(\|z\|_\infty\le C/(1-\alpha)\). This works in MP's finite observation/source construction and passes to its ordered limits. FO22's absolute source fold applies to arbitrary signed coefficients satisfying this bound. MP23--MP24 are exact linear target identities, so the low-degree estimate is \(C^2/(1-\alpha)^2\) times MP26, with the original \(\delta_w\).

Third, published EG was stated for positive targets. Signed use requires an explicit extension. Its binary regression slope satisfies \(|a_i|\le C F_{w,i}\) by normalized DSS. Its one-coordinate replacement bounds involve \(a_i^2\); the same hybrid telescope therefore uses the positive envelope \(C^2F_{w,i}^2\). The covariance rank-one budget uses \(V_w\). The signed comparison follows with that envelope, not with a potentially smaller signed target variance.

The common score and finite-noisy-coordinate lemma then work for signed targets after replacing \(\alpha\) in CI6 by \(C^2\alpha\). Every fixed compact smooth bulk target has such an envelope. A separate complete adopted statement would be appropriate before using this extension as a published premise. It still covers only spin-linear targets.

## CI8. Precise remaining distinctions

There are four different interfaces:

1. Same SQ bulk linear target, fixed \(\alpha\), \(\delta_w\to0\): MP closes full-posterior minus exact-linear-score loss. CI7 plus the above proof closes full-record minus finite smooth noisy-record loss and identifies each selected joint limit.
2. Original retained record: CI3 belongs to the full record. Retained-measurable coarsenings and their approximation must be constructed, or another explicit nested-record argument proved.
3. Original plane/separating boundary: MP's bulk record and SQ calibration cannot be renamed as the plane record in BL/CP. Complete-boundary-to-sparse recovery remains an independent term in CP10.
4. Every bounded Lipschitz target: linear posterior control, even for signed linear tests, is not that theorem. For a logical diagnostic let \(U\) be standard Gaussian, the full record be \(\sigma(U^2)\), and the declared coordinate be constant. The linear posterior is exactly zero, but the posterior of the bounded Lipschitz function \(\cos U\) is \(\cos U\), with positive variance. This is not an actual Ising or additive-channel counterexample.

Thus the original CP17, full boundary Markov passage, positive fourth amplitude, fixed-power full limit and conformal claim remain open. The next concrete target is CI7. Finite joint limits are available after extraction in the same actual variance normalization; no new power hypothesis is needed for that limited purpose.

## CI9. Read scope

The complete CP main, both complete CP reviews and own complete 011 intake were freshly read. Own BL1--BL14 were reread for its actual plane and measurability scope; its later Bayes-risk discussion is not used. MP had previously received the complete independent review named in CI2, and MP1--MP2/MP5--MP10 were reread for this follow-up. Published EG's positive-target and signed-envelope interfaces were checked against its full earlier audit; no new whole primary DSS audit is claimed. Published SB's exact infrared/Gaussian normalization statements were reread. FO's repeated-label Wick and absolute-fold mechanisms retain the complete fixed-order interface audit already delivered before MP.

The new proofs here are the finite-coarsening error decomposition, same-normalization finite smooth-record extraction and stable mask-noise calculation, and explicit signed-extension modifications. CI7 is not proved or imported here. No author source, frozen review, peer unit or index was edited.
