# Complete nonauthor review of RH: raw even source and source-tilt Hessian

Ising 3.3.3. Reviewer: foundation_audit. Research date: 2026-10-09 UTC. **Verdict: PASS. Mandatory mathematical corrections: 0. Mandatory scope, normalization, limit or provenance corrections: 0.**

This reviews all RH1–RH21 and every unnumbered statement in the frozen candidate. The first layer gives absolute raw posterior bounds at every time and real scale. The second uses the published PFT theorem for a centered-Hessian bound on its original SQ and small fixed-strength interval. Neither is accepted as general WA0, a positive non-Gaussian amplitude or a solution of the original conformal-limit problem.

## 1. Candidate identity, independent role and chronology

The exact candidate is `raw-even-posterior-and-source-hessian.md`, 22076 bytes / 232 LF / 0 CR, SHA256 `cd3480a9d26bcb4026e481e3059ac2d5970ea770862f945265e86d3d4365fa8b`, Git blob `b1727c462076352366998f8f3faee89e91c62a55`. Its author freeze is 6572 bytes / 150 LF, SHA256 `2e414901433d6249088e968ea857f8cb0858a923c02a111edda300988b61b57d`, blob `4c9c03d573877148166bd8b85fb59b1040c276db`. All 14 bound objects and the complete 15-file package were verified and copied unchanged into this review's `author-packet/`.

Transport_review is the RH author. Root supplied the question and scope checkpoints, with no RH proof step recorded. I supplied no part of the RH estimates, their constants, the variance-loss argument, filtering calculation or PFT contraction. I started primary and old-source preparation before the RH freeze and deliberately did not read its unpublished main. The fixed candidate was first read after its freeze notice. Receiving an assignment describing proposed conclusions is not counted as authorship. My previous complete RG and BS reviews, and SFN/DH/IF authorship, are disclosed; none creates a new vote on those ancestors or makes me a coauthor of RH.

Root's announcement of own batch100 arrived during my pre-freeze preparation. At that checkpoint I had read no PFT proof and adopted none. After RH froze I read the exact PFT288 and review219 in full, at their recorded fixed commit `1234c931550c853691e306f335d25ef4360f3d4b`. Its canonical main matches the original identity in the complete review after removal of only its two navigation lines. This later reading does not rewrite earlier RG, BS or preparation records. Root and retained_profile_continuation remain PFT authors; review_native_initial_cost's PFT review is a separate existing review and does not become another review of its own older DO input.

All review files are in root's originally specified `raw-even-source-hessian-review/`. The author's suggested alternative output-directory name was not used. No author, repository, prior frozen or peer file was edited. There is one new complete RH review and zero new ancestor or concurrent-source review votes.

## 2. Adopted primary and old-source inputs

I independently opened the fixed primary DSS version, [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3). Its banner is dated 28 March 2022; the later generated HTML date is not a new theorem version. I read the finite setup, Theorem 1.1, Corollary 1.3 and Remarks 1.2/1.4 (rendered lines 48–81), and both short corollary proofs (263–286). The finite corollary covers nonnegative pair couplings and arbitrary real fields. It bounds each field covariance by the corresponding zero-field correlation; FKG supplies nonnegativity. Coincident vertices are included. The remarks explicitly preclude an assumed general mixed-sign field-ray monotonicity. The full induction, mixing corollaries and continuous-spin extension were not newly audited.

PF251 and its full review221, GLM248 and its canonical review220 were freshly read in full during preparation. PFT288 and its full review219 were freshly read in full after freeze. The exact PAI, RG and WS inputs retain my earlier complete readings and were reidentified; selected PAI and RG passages were additionally read here. LG's old rank-one argument has only the selected range recorded below and is not a new premise requiring an unreported whole-body review. The first-layer filtering calculation is self-contained, with its already published PFT7–8 occurrence correctly credited. Deeper DO, SHF and HC inputs behind the adopted PFT theorem were not newly read or independently re-reviewed in this task.

RH makes the legal distinction between an entrywise covariance comparison and a Loewner comparison. Neither RH6 nor DSS alone says \(C_h\preceq A\). For signed vectors, RH uses the absolute-vector quadratic form to get the scalar operator ceiling \(\rho I\). The higher derivative estimates below have a separate derivation; they are not obtained by differentiating a covariance inequality.

## 3. RH1–RH4: unchanged finite source and actual filtering experiment

Let \(f_i=\sqrt{\nu_i}F_{x_i}\). The covariance block of \((X,S)\) is positive semidefinite, and its Schur complement gives \(ff^T\preceq VA\). Its rank-one norm is \(B=\sum_i\nu_iF_{x_i}^2\), so \(0\le b=B/V\le\rho\). This is valid with repeated physical labels and zero rates. No trace estimate is substituted for this bound.

For a fixed spin configuration, the Brownian channel likelihood is
\[
 \exp\{S\cdot Y(t)-t|S|^2/2\},\qquad
 |S|^2=\sum_i\nu_i.
\]
The last quantity is spin independent even with copied physical sites. The posterior therefore retains the original couplings and only adds the field \(\sum_{i:x_i=x}\sqrt{\nu_i}Y_i(t)\) at each physical site. The path likelihood depends on the path only through its endpoint. Consequently at a fixed \(t>0\), conditioning on the whole path is equivalent to conditioning on \(Y(t)/\sqrt t=\sqrt tS+Z\). Signed combinations \(S_v\) later used as analytic directions do not replace these sitewise physical observations by another channel whose quadratic compensator could alter the interactions.

The definitions \(D_t=V-\operatorname{Var}_tX\), \(H_t=-D_t\), and \(Q_t=E_tX^2-V\) use the original \(V\) throughout. From the exact output source-tilt likelihood
\(E[e^{hX}\mid Y]/E_0e^{hX}\), two logarithmic derivatives at zero give \(H_t=\operatorname{Var}_tX-V\), as in RG11. Thus \(D_t\) is a variance loss, not that likelihood density. The source is nonzero and nonnegative, as needed for the subsequent all-field variance ceiling. No claim for an arbitrary signed source is inserted.

## 4. RH6–RH9: sub-Gaussian control and the nonnegative-loss payment

For every real physical field \(h\), source positivity and DSS give
\[
 0\le\operatorname{Cov}_h(X,S_i)\le f_i,
 \qquad 0\le\operatorname{Var}_hX\le V.
\]
The observed covariance \(C_h\) is positive semidefinite, is entrywise nonnegative and is entrywise bounded by \(A\). Therefore for every signed \(v\),
\[
 v^TC_hv\le |v|^TA|v|\le\rho\|v\|^2.
\]
This remains true after every further finite real field, including the aggregated field associated with a signed direction through copied labels.

For a fixed starting field and a centered target \(U\), the centered log moment-generating function has value and first derivative zero at the origin. Its second derivative along the additional target field is the variance in that further tilted law. The preceding ceilings hold globally along the whole line. Integrating twice, in either direction of the scalar parameter, proves RH7 with proxies \(V\) for \(X-E_hX\) and \(\rho\|v\|^2\) for \(S_v-E_hS_v\). This integration is not differentiation of an inequality, and it covers mixed-sign observed directions because DSS permits every real field.

The numerical constant in the ensuing fourth-moment estimate is correct. Chernoff applied to a centered sub-Gaussian variable with proxy \(K\) gives \(P(|U|>r)\le2e^{-r^2/(2K)}\); hence
\[
 E|U|^4\le8\int_0^\infty r^3e^{-r^2/(2K)}\,dr=16K^2.
\]
For \(K=0\) the centered variable is zero. If \(Z=S_v-E_hS_v\), the central fourth-cumulant formula and Cauchy–Schwarz give
\[
 |\kappa_h(X,X,S_v,S_v)|
 \le E_hU^2Z^2+E_hU^2E_hZ^2+2(E_hUZ)^2
 \le(16+1+2)V\rho\|v\|^2.
\]
This is RH8 with 19. It is a directional operator bound with two source slots, not a sum of fourth-cumulant squares over many free slots and not a sign assertion about a mixed-field fourth cumulant.

For the observed-field function \(D(z)=V-\operatorname{Var}_{z\cdot S}X\), finite exponential-family differentiation gives
\[
 \partial_iD=-\kappa(X,X,S_i),\qquad
 \partial_{ij}D=-\kappa(X,X,S_i,S_j).
\]
Its Hessian is symmetric. RH8 bounds its quadratic form in absolute value by \(L\|v\|^2\), \(L=19V\rho\), and hence its operator norm by \(L\). DSS gives \(D(z)\ge0\) on the entire Euclidean observation-field space. Taylor's upper bound evaluated at \(z-L^{-1}\nabla D(z)\) yields
\[
 0\le D(z-L^{-1}\nabla D(z))
 \le D(z)-\frac{\|\nabla D(z)\|^2}{2L}.
\]
Thus \(\|\nabla D(z)\|^2\le38V\rho D(z)\), exactly RH9. The whole gradient norm is paid without multiplying a coordinatewise bound by the number of observations. This is the essential new step in the first layer. A fixed real background field causes no change because the same nonnegativity and Hessian ceiling hold on its entire observed affine subspace. If \(\rho=0\), the diagonal \(A_{ii}=\nu_i\) forces all rates to vanish, and the separate zero case avoids division by \(L\).

## 5. RH10–RH13: true-law evolution and the constants in RH5

In the finite bounded-signal experiment, the innovation
\(\widehat W_t=Y(t)-\int_0^tE_sS\,ds\)
is a continuous martingale in the observation filtration with quadratic covariation \(tI\), hence a Brownian motion there. This statement uses the actual observation law. The finite Bayes numerator and denominator, with the likelihood in Section 3, give for every bounded spin function \(g\)
\[
 dE_tg=\operatorname{Cov}_t(g,S)\cdot d\widehat W_t.
\]
All signals and source targets are bounded in this finite model, so the quotient rule and the stochastic isometries on finite time intervals have the required integrability. No independent-field averaging measure is introduced.

Write \(c_i=\operatorname{Cov}_t(X,S_i)\) and \(a_i=\kappa_t(X,X,S_i)\). The identity
\(\operatorname{Cov}_t(X^2,S_i)=a_i+2\mu_tc_i\)
and Ito's product rule give
\[
 d\mu_t=c_t\cdot d\widehat W_t,\quad
 dD_t=\|c_t\|^2dt-a_t\cdot d\widehat W_t,\quad
 dQ_t=(a_t+2\mu_tc_t)\cdot d\widehat W_t.
\]
All three start at zero under the original zero-field law. In particular \(Q_t=\mu_t^2-D_t\), \(EQ_t=0\), and \(ED_t=P_t\). Also \(0\le D_t\le V\), and the field covariance comparison yields \(\|c_t\|^2\le B\). Hence \(P_t=\int_0^tE\|c_s\|^2ds\le tB\). RH9 supplies the actual averaged production bound
\[
 E\|a_t\|^2\le38V\rho ED_t=38V\rho P_t.
\]
This is stronger than merely listing a formal variance evolution with an unpaid third-moment term.

Squaring \(D_t\) and taking expectations yields
\[
 \frac{d}{dt}ED_t^2
 =E(2D_t\|c_t\|^2+\|a_t\|^2)
 \le(2B+38V\rho)P_t.
\]
Here the sign \(D_t\ge0\) is necessary when replacing \(\|c_t\|^2\) by \(B\). Similarly
\[
 \frac{d}{dt}EQ_t^2
 =E\|a_t+2\mu_tc_t\|^2
 \le2E\|a_t\|^2+8B E\mu_t^2
 \le(76V\rho+8B)P_t.
\]
Integrating \(P_s\le sB\) gives respectively
\[
 ED_t^2\le(B+19V\rho)Bt^2,
 \qquad EQ_t^2\le(38V\rho+4B)Bt^2.
\]
Division by the unchanged \(V^2\) proves RH5 with \(19\rho b+b^2\) and \(38\rho b+4b^2\). Since \(b\le\rho\), the coarser constants are exactly 20 and 42. Empty observations, zero rates and \(B=0\) require no division by \(B\). The clipped upper bounds follow from \(|H|=D\le V\) and contraction of the centered target \(X^2-V\). This first layer makes no use of \(t\rho<1\); its polynomial upper bounds hold at every finite \(t\ge0\), even when large and uninformative.

## 6. Original-source completion and the all-real bulk application

At fixed finite source and observation labels, finite-free spin convergence passes the finite Gaussian-mixture posterior. Conditional source moments are bounded, and the finite signal vectors give a common integrable Gaussian/exponential-linear output envelope. This passes the first and second posterior moments and their squared energies. Finite-free correlations are entrywise bounded by those of the prescribed limit, so absolute-vector comparison controls \(\rho\), and source positivity controls \(F\) and \(B\). Copied labels simply give a larger finite list of fixed bounded signals.

For a nonnegative summable source at fixed scale, truncate only the source while keeping the intended physical rates fixed. The source sums and their squares converge uniformly on spin configurations. Write the finite inequality with its intermediate \(V_J\), divide it by the final \(V^2\), and then take the limit; \(V_J\uparrow V\), \(F_J\uparrow F\), \(B_J\uparrow B\). The difference between the two possible centerings of the truncated conditional variance is the deterministic \(V-V_J\to0\). Thus neither the target nor its final normalization is changed by a window-dependent variance.

For countably many observation copies with a common original covariance-operator bound \(\rho\), the rank-one block inequality gives \(B_I\le\rho V\), so \(B_I\) increases to a finite \(B\). On one actual product-noise realization, conditional expectations of the bounded \(X\) and \(X^2\) converge in \(L^2\) along increasing finite observers. Boundedness also gives \(\mu_I^2\to\mu_{\rm all}^2\) in \(L^2\), using \(|\mu_I^2-\mu_{\rm all}^2|\le2\|X\|_\infty|\mu_I-\mu_{\rm all}|\). Therefore both \(D_I\) and \(Q_I\) converge in \(L^2\), and all RH5 energy bounds and positivity pass. No countably dimensional filtering SDE or convergence of an infinite posterior Gibbs specification is needed.

For \(w_R\) and \(\nu=w_R/\lambda_R\), WS gives \(F\le\lambda_R\) at every real \(R\). Weighted Schur yields \(\rho\le1\); the source block yields \(b\le1\). Thus RH14 holds for the actual full bulk observation at each real radius and every time. The first layer has no vanishing spatial factor. Independent exogenous location metadata can be conditioned on when these bounds hold conditionally, but data-dependent or spin-dependent choices are outside the proof.

## 7. The newly adopted PFT contract and its distinct limits

The exact PFT main and full review were read, including all PFT1–PFT21 proof and scope prose. Its strong-completion argument uses the same full summable source, rates \(q=w/\lambda\), one observation per physical site, and all ordered tensor triples with repetitions. The fourth-cumulant partition coefficient sum is 26. Telescoping its conditional-moment products gives the coefficient sum 75. Conditional filtering bounds each normalized moment increment by \(\sqrt{tQ_{\rm tail}}\). The inside and outside ordered triple sets are disjoint, yielding the PFT3 square bound with no cross-term or factor-two loss. Equivalently, bounded conditional-moment convergence and the 26 envelope give strong fixed-scale tensor convergence directly. Thus PFT3–4 genuinely identify PF17's lower limit with the actual full tensor budget; this is not a reversal of Fatou.

The more substantial PFT6 theorem retains one fixed \(0<\beta\le\alpha_0\le1/64\), \(t_0=\beta/[60(1+\beta)]\), the original SQ and DO's original bounded \(e_R\). I checked its displayed all-degree argument and its exact input contracts: the strong matched density has full \(L^2\) error at most \(\beta^3e_R\) and an allowed inverse fourteenth moment; common actual/reference degradation has \(\|M\|^2\le1/60\); directional and ordinary derivative sums have factors \(r^6\) and \(r^8\); the actual-density partition bound requires inverse order at most 14 and derivative norm order at most 16. Auxiliary rates remove missing observed source sites before free-volume and source completion. This inspection supports the theorem's use in RH, conditional on its explicitly adopted DO/SHF/HC inputs; it is not a new independent audit of those deeper inputs.

The inherited modulus is exactly
\[
 e_R=\inf_{m\ge2}\{C_m\alpha_0\delta_R^{1/(m+1)}+C3^{-(2m+1)}\}.
\]
Its constants are not chosen anew. Along a specified same-SQ branch where \(\delta_R\to0\), first fix \(m\), then take the branch limit, then increase \(m\), to see \(e_R\to0\). This does not construct such a branch. PFT's absolute tensor budget at small strength is not the still-open linear relative estimate called PF18, and is not an arbitrary-strength or all-real tensor bound. RH preserves all these distinctions.

## 8. RH17–RH19: two Poincare steps and the missing-source tail

Now restrict to the original one-coordinate-per-site bulk experiment of PFT; the general copied-profile scope of the first layer is not silently carried into this layer. At a fixed finite window, global spin/noise flip makes the actual output law even and \(H_I(y)=\operatorname{Var}(X\mid Y_I=y)-V\) even. The inherited covariance argument bounds the output curvature below by \(1-t\) when \(0<t<1\). The same finite Gaussian-mixture and source limits justify that bound in the original infinite spin state; its finite-dimensional output remains a smooth bounded-signal mixture.

With \(\gamma=1-t\), the first Poincare estimate gives \(\operatorname{Var}H_I\le\gamma^{-1}E\|\nabla H_I\|^2\). Each first derivative is odd and centered, so a second estimate gives
\[
 \operatorname{Var}H_I\le\gamma^{-2}E\|\nabla^2H_I\|_{\rm HS}^2.
\]
The bounded source and finite signal list make the relevant derivatives bounded at this fixed experiment; the cutoff justification of PF therefore applies. Exponential-family differentiation gives
\(\partial_{ij}H_I=t\kappa_4(X,X,s_i,s_j\mid Y_I)\).
Squaring proves RH17 with exactly \(t^2/(1-t)^2\), two source slots and all repeated ordered indices.

The source outside the window cannot be omitted. Let \(X_I=\sum_{k\in I}w_k\sigma_k\) and \(u_k=w_k/\sqrt{q_k}\). For each actual posterior, multilinearity and Cauchy–Schwarz in the second source slot give
\[
 \sum_{i,j\in I}|\kappa_4(X,X_I,s_i,s_j)|^2
 \le\Big(\sum_{k\in I}u_k^2\Big)
       \sum_{i,j,k\in I}|\kappa_4(X,s_k,s_i,s_j)|^2.
\]
The coefficient norm is \(\lambda\sum_{k\in I}w_k\le\lambda W\). Taking expectation and square roots gives exactly \(\sqrt{6V\lambda W\mathcal Q_4(t;I)}\) in RH18. There is no extra factorial or unjustified assumption that the source support is contained in \(I\).

For the remaining argument \(X-X_I\), the universal fourth-cumulant partition bound gives
\[
 |\kappa_4(X,X-X_I,s_i,s_j\mid Y_I)|
 \le26WW_{\rm tail}\sqrt{q_iq_j}.
\]
This follows because the four absolute bounds are \(W,W_{\rm tail},\sqrt{q_i},\sqrt{q_j}\), and the absolute partition coefficient sum is 26. Its ordered double-square sum has square root \(26WW_{\rm tail}Q_I\). The triangle inequality in \(L^2(\Omega;\ell^2(I^2))\), with both tensors in the same actual law, gives precisely the combined bound in RH's prose.

At fixed \(R,t\), \(W,Q\) are finite, so this error tends to zero along any deterministic exhaustion. Section 6 gives \(H_I\to H_{\rm all}\) in \(L^2\), and PFT3–4 gives convergence of \(\mathcal Q_4(t;I)\) to the full-record budget. Taking the limit proves
\[
 \frac{\operatorname{Var}H_{\rm all}}{V^2}
 \le\frac{6t^2}{(1-t)^2}\frac{\lambda W}{V}
       \mathcal Q_4(t;\mathrm{all}),\qquad 0<t<1,
\]
at every real fixed radius. The full-source tail is removed before the scale varies; a uniform-in-radius bound on \(WW_{\rm tail}Q_I\) is neither needed nor claimed.

## 9. RH20–RH21: centered Hessian, raw square and legitimate quotient

Insert the adopted PFT6 bound only in its original SQ and strength interval. WS bounds \(\lambda W/V\le W_1/W_2\) uniformly at all real radii, so no additional choice of scales is required. Also \((1-t)^{-2}\) is uniformly bounded on the fixed PFT interval. Since \(EH_t=-P_t\), RH19 becomes exactly
\[
 E|(H_t+P_t)/V|^2\le C_\beta t^2e_R.
\]
This is variance, not the absolute second moment of \(H_t\). In fact \(EH_t^2=\operatorname{Var}H_t+P_t^2\). The mean term is not controlled by the vanishing modulus and is correctly retained in the manuscript's scope.

The algebraic relation \(Q_t=\mu_t^2+H_t\) then gives
\[
 Q_t-(\mu_t^2-P_t)=H_t+P_t,
\]
so RH21 is an exact reformulation of the centered bound. It describes the true raw even posterior, not a product of two independent odd predictors or a guessed polynomial approximation.

For the asserted two-replica quotient application, let the two complete raw records be independent original experiments and let \(O\) be PAI's allocation-only quotient or a permitted garbling. Independence first gives \(E[X^2-V\mid Y,Y']=Q_t(Y)\). Because \(O\) is a function or independent garbling of those records, tower conditioning gives \(E[Q_t/V\mid O]=E[X^2/V-1\mid O]\). PAI's source-insertion Markov property then identifies this with \(E[m-1\mid O]\). Contracting RH21 is therefore legal under the actual joint law and retains the comparator \(E[(\mu_t^2-P_t)/V\mid O]\). Conditional common signs are not replaced by independent bits and off-coordinate terms are not discarded.

The first-layer contraction gives only \(O(t^2\rho b)\); under the product-sign convention \(\tau=t^2\), this is \(O(\tau)\), not the desired \(O(\tau^2\mathcal A)\). The second-layer centered error is likewise not a bound relating \(e_R\) to the required spatial coefficient or providing the extra time power. BS's stronger restricted same-window BSC result uses QAB and remains a separate proof. RH makes no inference of a raw upper bound from a quotient upper bound.

## 10. Source scope, execution and final disposition

The fresh distinct local-source reading for this review totals 1837 LF: complete PF251, PFR221, GLM248, GLMR220, PFT288 and PFTR219 (1447 LF), plus selected RG75–170, PAI1–112, LG112–138 and FD1–155 (390 LF). FD's selected redisplay occurred while locating the filtering context; it is not a new full FD read. Earlier complete RG232, PAI206 and WS210 reading is retained and reidentified, not counted as a new complete read. Other older reviews are not silently inherited as fresh source reading. The candidate232 and package metadata are separate from those totals. The primary DSS selected ranges are separate from local literal-LF counts.

The initial primary/source preparation checkpoint remains unchanged and explicitly records its pre-freeze and pre-PFT scope. The later ledger records the subsequent full PFT reading. The author's PFT acquisition strings and returned Git blobs were matched to the copied bodies, but no new remote commit inventory was run by this reviewer. Other batch100 paths remain announcement/path context. A metadata-inspection command accidentally printed a long acquisition value and was truncated; that display is not counted as additional source reading. PFT itself had already been completely read in bounded successful output.

All mathematical checks were analytic. Mathematical programs, symbolic checks, numerical integrations, simulations, graph scans and mathematical replays: **0**. Python was invoked only through `uv run` for byte identities, JSON metadata, exact copying and final freezing. No received mathematical helper was executed. This review verifies the adopted theorem's contract and the new RH proof; it does not issue new reviews of DSS, PF, PFT or PFT's deeper ancestry.

**Final decision: PASS, no mandatory revision.** The accepted first layer is RH5/RH14's dimension-free, all-time absolute raw estimate, whose key production payment is RH9. The accepted second layer is RH19's all-real complete-tensor implication and RH20–21's centered-Hessian/raw-square approximation on PFT's unchanged SQ and small-strength interval. General WA0, a relative linear PF18 estimate at arbitrary strength, positive Binder/native information and the original non-Gaussian conformal-limit conclusion remain open.
