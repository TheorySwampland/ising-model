# Independent old-source preparation for bounded-window full-target prediction

Ising 3.3.3. Prepared by /root/transport_review, 2026-10-09 UTC. This packet contains only frozen old-source reading and identity checks. The prospective candidate, its proof, formula notices, request and contribution ledger have not been read or received. It assigns **zero new mathematical review votes** and does not supply a new bounded-window theorem.

## 1. Role and actual reading

Root requested independent preparation before the author's new spatial/omitted-variance followup. Foundation supplied only exact frozen old-source locations and LP's existing finite-energy location. I authored AH/RH, OQ/FF and other earlier manuscripts and independently reviewed NC/NQ. I did not author AE or FUI. These roles are disclosed and do not create extra ancestor votes or determine the next review's verdict.

Fresh complete reading in this preparation is **1077 LF**: FUI186/review127, NQ241/review138 and AE273/review112. All six bodies, including their limits, exclusions and attribution, were actually read. This includes my own frozen NQ review, which receives no new independent vote.

Additional selected reading is **478 LF**: UT1–105, NC1–65, WS1–95, LP1–65 and 145–185, LP-review1–43, GW75–112 and GW-review43–68. UT296/review356, NC207/review127 and WS210/review104 have retained prior complete readings; the new UT/NC/WS selections lie inside them. GW76–214 and GW-review43–90 were selected in the preceding completed LG review and are retained only at that range. The disjoint retained remainder is 1159 LF. Total distinct repository-source coverage in this preparation is 2714 LF, with the unread portions of LP and GW expressly excluded. Candidate and metadata lines are not included.

The official DSS v3 was freshly opened for its finite setup, Theorem 1.1, Corollary 1.3, nearby caveats and both short corollary derivations: adopted returned ranges 48–84 and 263–286, 61 parse lines. An aggregate tool display was truncated beyond the adopted setup range; the required proof range was subsequently displayed explicitly and completely. No full induction, mixing proof, appendix or full-paper reading is claimed.

## 2. Original full and supported targets

At each fixed real \(R\ge1\), the original source remains \(X=\sum w_R\sigma\), \(V=EX^2\), \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(\lambda=(G*w_R)_0\), \(\nu=w_R/\lambda\), \(S=\sqrt\nu\,\sigma\), and \(u=\sqrt{\lambda w_R}\). Its covariance is \(K=D_{\sqrt\nu}GD_{\sqrt\nu}\). The full original target and variance do not change when observers are removed.

For a deterministic finite or countable observer I, the actual record is \(Z_I=\sqrt t S_I+N_I\), with original independent Gaussian noise. The spin distribution on I is a marginal of the original critical state, not a free Ising model on the induced graph. Define \(X_I=\sum_Iw_R\sigma\), \(X_o=X-X_I\), \(r_I=EX_o^2/V\), and \(K_I=\Pi_IK\Pi_I\). These are precisely NQ/FUI's quantities.

The supported and full-target best linear predictors solve different normal equations on the same output span:
\[
 b^{\rm in}=(\mathrm{Id}+tK_I)^{-1}K_Iu_I,\qquad
 b^{\rm full}=(\mathrm{Id}+tK_I)^{-1}\Pi_IKu,\qquad
 {\cal L}=\sqrt t\,b\cdot Z_I.
\]
The distinction \(\Pi_IKu\ne K_Iu_I\) is a real source contribution from outside I. Their difference D is exactly the linear Hilbert projection of \(X_o\); hence \(ED^2\le r_IV\). This is an \(L^2\) projection fact. A general linear projection is not thereby an \(L^4\) contraction.

The full raw-even target is \(Q_{t,I}=E[X^2\mid Z_I]-V\). With \(\mu=E[X\mid Z_I]\), \(P=E\mu^2\), and \(H=\operatorname{Var}(X\mid Z_I)-V\), its exact centered decomposition is \(Q=(\mu^2-P)+(H+P)\). The centered Hessian does not remove the mean-square term.

## 3. What AE and NQ already prove

AE concerns the complete bulk record. It uses the full vector \(Ku\), the all-strength UT odd approximation and AH centered-Hessian result. Its actual signed MGF and spectral calculation pay uniform sixth moments before approximating the raw-even posterior by the centered square of the full-target optimal linear predictor. Its all-strength statement is complete-bulk, and its asymptotic conclusion retains the specified original SQ branch with \(-\kappa_4(X)/(2V^2)\to0\). The raw even energy generally does not vanish.

NQ extends the random-square description to near-complete deterministic records using the **supported-source** optimal predictor. The supported covariance vector \(K_Iu_I\) permits the all-strength spectral moment bound. The positive omitted source has a fourth moment controlled by its own variance, and its posterior has the same bound by conditional Jensen. These facts pay the same-record square error without assuming a high moment for the full-target predictor.

NQ7 already allows the full-target explained variance in its scalar energy limit; NQ25 already pays its odd \(L^2\) approximation. Those statements do not replace the random quadratic by the full predictor's square. The exact remaining square difference is the centered version of \(2{\cal L}^{\rm in}D+D^2\). This is the prior boundary for the next candidate, not a newly discovered obstruction.

NQ's all-observer supported residual follows from UT4's fixed-ceiling deterministic target/mask class and the supported estimator at large t. UT5's complete-bulk all-strength statement cannot simply be renamed as an arbitrary partial-window theorem for targets outside the observed support. The original target envelope and denominator V remain unchanged.

## 4. What FUI now pays

FUI proves at every fixed real R, deterministic finite or countable I and finite t the actual moment bound
\[
 ED^4/V^2\le16r_I^2(1+t)\log(e(1+t)).
\]
It keeps both \(ED^2\le v=r_IV\) and a larger physical subGaussian proxy. Covariance Cauchy–Schwarz supplies \(d=E[S_IX_o]=K_I^{1/2}h\), \(\|h\|^2\le v\), without an inverse of \(K_I\). Spectral calculus bounds the proxy by \(v f(t)\), where \(f(t)=t/(1+t)\) for \(t\le1\) and \((t+1)/4\) for \(t\ge1\). The relaxed proxy \(v(1+t)\) is used in its tail integration.

Its variance-sensitive lemma combines the Chebyshev and subGaussian tails; it does not compare fourth Taylor coefficients of two MGFs. The result improves the proxy-only squared-strength cost to strength times a logarithm. It does not assert sharpness or divergence of the actual fourth moment.

FUI consequently upgrades the random square to the full-target predictor on classes satisfying \(r_I\le\epsilon_R\to0\) and \(r_I^2(1+t)\log(e(1+t))\le\eta_R\to0\), on the same NQ SQ branch. Its full-predictor fourth-cumulant consequence has that same budget. Complete observation is included because D is zero there. Arbitrarily large finite strengths over the unrestricted near-complete class remain outside this paid conclusion.

The prospective spatial replacement must therefore be checked as a new payment of a moment or equivalent square error. The failure of FUI's growing proxy to be uniform is not a physical counterexample and is not evidence that such a replacement is impossible.

## 5. Signed MGF and conditional-law scope

The adopted DSS Corollary 1.3 is a finite ferromagnetic arbitrary-field **entrywise** covariance ceiling by the same graph's zero-field two-point function. FKG provides the nonnegative entrywise sign. Its proof follows by differentiating the finite boundary-influence inequality, or by conditioning on one spin; both short derivations were independently read. The source warns against an unqualified monotonicity claim along signed field rays.

AE10–11 use absolute signed coefficients before applying the original operator ceiling:
\[
 \operatorname{Var}_h(a\cdot S)\le |a|^TK|a|\le\|a\|^2.
\]
Integrating the finite tilted log-MGF and then restoring deterministic summable coefficients gives \(Ee^{z a\cdot S}\le e^{z^2\|a\|^2/2}\) in the original zero-field law. For a nonnegative source Y the sharper proxy is its zero-field variance. This is not the Loewner statement \(\operatorname{Cov}_h(S)\preceq K\), nor a covariance-relative bound for arbitrary signed coefficients.

At each fixed radius, \(\sum\nu<\infty\), so every \(\ell^2\) coefficient has absolutely summable physical spin coefficients by Cauchy–Schwarz. Gaussian terms are series with deterministic square-summable coefficients; white noise itself is not an \(\ell^2\) sample. Conditional expectation supplies its usual \(L^p\) contraction, whereas an arbitrary optimal linear predictor requires a separately proved moment bound.

The finite-field DSS passage uses genuine finite free boxes and finitely supported real fields before summable restoration. It does not replace an observed marginal by a free model on I or assume an infinite formal posterior field. These restrictions are part of the old proof contract.

## 6. Existing geometric and finite-energy inputs

WS4–5 give the all-real original-state comparisons \(w_R(i)\lambda\le F_R(i)\le\lambda\), \(\lambda W_{R/\sqrt2}\le V\le\lambda W_R\). Positive spectral measure and weighted Schur yield \(0\preceq K\preceq\mathrm{Id}\) and \(Ku\le u\). Compression preserves the original upper operator bound. These claims need no assumed critical power law, H selection or SQ branch; they do not by themselves give a uniform lower spectral bound for an arbitrarily large weighted observer.

The selected existing GW4 comparison gives \(\lambda_{bR}\le b^3\lambda_R\) and \(V_{bR}\le b^6V_R\) for all real \(R>0\), \(b\ge1\), for the homogeneous infinite free state and the same Gaussian profile. This follows from its positive spectral representation and Gaussian theta comparison, rather than a critical exponent or an arbitrary finite-box translation-invariance assumption. Only this old comparison is being prepared; the unread later GW results and any new spatial-tail application are not adopted here.

The selected old LP10 argument concerns finite plane coefficient vectors in a genuine finite free cubic box or the infinite free Gibbs state. It conditions outside one checkerboard class in the finite support. The remaining sites form an independent set; their conditional fields have magnitude at most \(6\beta_c\). Conditional variance and the complementary checkerboard class then give \(c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)\) in the displayed plane covariance lower bound.

That local finite-energy argument does not use LP's extra continuum hypotheses. LP's *overall* Riesz regression and nonlinear-residual conclusions do require its explicit global power bound (P) and same-subsequence Riesz asymptotics (R), and have their stated plane geometry and outer-volume-first order. Those broader results have not been adopted as unconditional critical facts here. A future use beyond LP's stated plane domain must be proved in the candidate at its actual scope; this source memo supplies no new extension.

The checkerboard lower bound is a statement about original covariance obtained by conditioning original zero-field nearest-neighbor spins. Arbitrary Gaussian observations can generate unbounded real fields, so the bounded-field finite-energy lower constant cannot be assigned to every such posterior without a new argument. DSS's arbitrary-field upper ceiling and LP's original-state lower bound have different roles. The finite-set DLR conditioning is also different from asserting that the unconditional marginal on a finite observer is a finite pair-Ising model.

## 7. Limits and preparation disposition

The old fixed-radius calculations first use actual free spin laws and finite fields, restore the full Gaussian source and original V, and complete countable deterministic observations through Hilbert projections and bounded resolvents. Their strength suprema concern deterministic expectations at finite t. They do not mean an expectation of a samplewise supremum, an adaptive output-dependent window, or a constructed experiment at infinite strength.

Compact-strength asymptotic inputs keep their ceiling and any polynomial degree fixed during the original SQ limit; auxiliary ceilings are removed afterward where the old proofs actually pay that step. All-real calibration and moment inequalities do not enlarge those conditional SQ convergence conclusions or prove existence of the deficit-zero branch.

This source preparation is frozen before candidate access. It does not anticipate a PASS, author a new window bound, or infer a general allocation/BSC even budget, positive critical amplitude or field limit. Any candidate will require a fresh complete nonauthor review with its own actual hypotheses, moment estimate, zero cases and limits.

Zero mathematical programs, numerical checks, simulations, received helpers, new review votes, repository/remote writes or external messages are used. A new self-written metadata script records exact source copies and selected freeze/snapshot bindings. The LP and GW full bodies are copied for identity while their reading remains selected. All older objects stay unchanged.
