# Complete nonauthor review: centered Hessians in near-complete deterministic windows

Ising 3.3.3. Reviewer: transport_review. Date: 2026-10-09 UTC. **Verdict: PASS. Mandatory mathematical corrections: 0. Mandatory normalization, scope, limit or attribution corrections: 0.**

I independently reconstructed NC1–20 and read the entire frozen manuscript, its complete request and its provenance/execution records. The accepted conclusion is an all-finite-strength centered conditional-variance theorem for deterministic partial observation sets with a vanishing omitted fraction of the original source variance, on the already stipulated original SQ defect-zero branch. The proof retains the full source, original variance, actual output law and actual centered posterior-mean square. It does not prove vanishing raw even information, extend the best-linear-square theorem to these windows, or solve the original non-Gaussian conformal-limit problem.

## 1. Exact object, independence and actual reading

The reviewed main `near-complete-windows-and-centered-hessian.md` has 16,908 bytes / 207 LF / 0 CR, SHA256 `c5d967b5492f65a9a04d77bb568b68784a1f9fc21d8a82b4cff8952907ad14ec`, Git blob `73d3a18d6b984cc281053e5d278edc95411a10a1`. Its author freeze has 6,969 bytes / 225 LF, SHA256 `8009e786feef8e070237d6f61bbb27b45642545171b72dcf8a3f97f8d1595d0b`, blob `75df8604ba4da04cb2f38010214aec8fe28c98e3`. I checked all 25 bound objects and the freeze, preserved all 26 original files under `author-packet/`, and matched each of the 14 source copies to its recorded local original. None was modified.

Root and foundation_audit are both NC authors. Root supplied substantive new proof steps, as the frozen ledger explicitly records; root is not a nonauthor reviewer. Foundation reconstructed and wrote the proof and its limit details. I received only the problem topic and later exact old-source navigation before the candidate freeze. I did not read the author seed, manuscript, new request or author contribution ledger during source preparation and supplied no construction, repair or proof step for NC.

I am the author of AH and RH, and authored or coauthored neighboring RG/BS work. Foundation's earlier independent AH/RH reviews remain separate from its NC authorship. Those histories are disclosed and confer no new independent vote on an ancestor. This packet supplies exactly one nonauthor NC review and zero new ancestor review votes. It does not independently re-certify my own AH/RH manuscripts.

My independent source preparation was frozen first, at SHA256 `2b43c3b33e7b749a9126f0ba80054a1fd948de9e32ce6cad86baecf8eda95fa9`; all 21 files are preserved unchanged under `source-preparation/`. The candidate-freeze announcement arrived while that preparation was being assembled. No candidate file was opened until the preparation freeze completed; the complete main and request were then read. Before the candidate, I freshly read IFP249/review125, WTC188/review68, AH257/review189 and PAT262/review289: 1,627 full-source LF. I additionally selected RH140–232, PFT1–138 and GLM1–185: 416 distinct LF, explicitly not full reads of those three bodies.

After the candidate froze I freshly read WS210/review104 and AE273/review112 in full, and selected UT1–65 and SQ108–155. These add 699 complete LF and 113 selected LF. Total fresh local source scope is therefore **2,326 complete LF plus 529 selected LF, or 2,855 distinct source LF**. Candidate207 and administrative JSON are counted separately. Focused rereads of WTC's transfer/completion and IFP's Poincare/source-slot sections add no distinct LF. All eight common preparation/author-packet sources match byte for byte. The deeper UT/SQ/current/PAT ancestry is not represented as fully re-reviewed here.

I independently reopened official DSS arXiv v3 during preparation, using only the finite setup, covariance corollary and its short derivations at the exact scope preserved in `primary-reading.json`. The full inductive theorem proof was not newly audited. Existing IFP/WTC review verdicts were read as provenance; the source claims actually needed below were checked from their complete main texts, not inferred from those verdicts. No received helper or mathematical program was executed.

## 2. Original normalization, fields and source parameters: NC1–6

The original full source, variance and rates remain fixed throughout the review below.

The actual source is \(X=\sum w\sigma\), with \(w_x=e^{-|x|^2/(2R^2)}\), at every real \(R\ge1\). It is bounded by \(W=\sum w<\infty\), and \(V=EX^2>0\). The rates \(\nu=w/\lambda\), \(\lambda=(G*w)_0\), are unchanged when the observer changes. WS4 is proved from nonnegative even covariance and the positive Gaussian Fourier multiplier, without radial correlation monotonicity. Its bounds give
\[
 \lambda W_{R/\sqrt2}\le V\le\lambda W,\qquad
 1\le\ell_R=\lambda W/V\le W_R/W_{R/\sqrt2}\le\ell_*.
\]
The last numerical constant is uniform for every real \(R\ge1\), including the bounded range of the smaller Gaussian radius; it is not merely an SQ estimate.

For \(K=D_{\sqrt\nu}GD_{\sqrt\nu}\), the positive Schur vector is \(\sqrt\nu\), and \(K\sqrt\nu=\sqrt\nu(G*w)/\lambda\le\sqrt\nu\). Thus \(0\preceq K\preceq\mathrm{Id}\), also on finite restrictions. This is the original spin kernel \(G\), not the allocation kernel \(G^2\). At each finite observation field, FKG/DSS bounds nonnegative posterior covariance entries by the original zero-field entries. Absolute values of signed test coefficients then yield the operator ceiling. The proof does not require a false Loewner comparison with \(K\).

All conditional quantities use the same true spin/noise law. Positivity gives \(V_I\le V\), \(EX_{\rm out}^2\le V\), and \(0\le\beta_I,r_I\le1\). Original covariance Cauchy–Schwarz gives
\[
 \beta_I=r_I+2E(X_I X_{\rm out})/V
 \le r_I+2\sqrt{(V_I/V)r_I}\le r_I+2\sqrt{r_I}.
\]
The centering is exact: \(Ev_{t,I}=V-P_{t,I}\), hence \(H_{t,I}+P_{t,I}=v_{t,I}-Ev_{t,I}\). NC5 keeps the original \(6V\) denominator for every auxiliary signed target. Tensor sums are ordered and include repeated indices.

## 3. WTC transfer and a supported second source: NC10–12

WTC's full main and review establish its general-target bound for every absolutely summable real coefficient array under the same actual experiment. Its reverse increment \(h=1/2\) gives transfer constant \(6/[h^3(1-h)^3]=384\). Covariance Cauchy–Schwarz and \(\|K_I\|\le1\) give \(\|d_b\|^2\le\operatorname{Var}X_b\); the added source calibration has norm at most \(h\sqrt{\operatorname{Var}X_b}\). The nonlinear-minus-linear residual is an orthogonal projection difference and is contractive. Thus the numerical factor is exactly \(384(1+1/2)^2=864\), with no division by the auxiliary target's variance.

Taking \(b=w1_{I^c}\) gives \({\cal Q}_b\le864r_I\). All three targets in NC10 are conditioned on the same \(O_I(t)\), and first-slot multilinearity plus the triangle inequality in \(L^2(\Omega;\ell^2(I^3))\) proves its second assertion. There is no change of conditional law and no tensor monotonicity under observation.

The supported target is \(X_I=\sum_{k\in I}u_kS_k\), with \(u_k=\sqrt{\lambda w_k}\) and \(\sum_Iu_k^2=VL_I\). Conditional Cauchy–Schwarz for each ordered \((i,j)\) gives
\[
 |\kappa_4(X_I,X_I,S_i,S_j)|^2
 \le VL_I\sum_{k\in I}|\kappa_4(X_I,S_k,S_i,S_j)|^2.
\]
Summation and expectation give precisely \(6V^2L_I{\cal Q}_{w1_I}\). No extra factorial occurs: the adopted norm is already the full ordered norm. Both source slots here are the supported target, while the full source is restored separately below.

IFP15/AH6 supplies the true normalized output Poincare constant \(C_1(t)\) for every finite \(t>0\). After the finite-field comparison passes to the original infinite state, its finite spin marginal can be used directly in the innovation proof; it need not be the free induced Ising model on \(I\). The conditional variance of \(X_I\) is even, so its first derivatives have zero mean under the even true output law. Exact differentiation gives
\(\partial_{ij}\operatorname{Var}(X_I\mid Z)=t\kappa_4(X_I,X_I,S_i,S_j\mid Z)\).
Two Poincare applications and NC11 yield NC12, with square-root coefficient \(tC_1(t)\). The needed fixed-source finite-observer functions and derivatives are bounded, so the already proved cutoff passage applies. There is no \(t<1\) restriction. At zero strength the conditional variance is deterministic.

## 4. Same-record variance interval and its half-width: NC13–16

Put \(v=\operatorname{Var}(X\mid O_I)\), \(v^I=\operatorname{Var}(X_I\mid O_I)\), with exactly the same record. Expanding the conditional variance of \(X_I+X_{\rm out}\), all coefficients of the complement variance and the cross covariance are nonnegative. Entrywise FKG/DSS therefore proves the pointwise deterministic interval
\[
 0\le D:=v-v^I
 \le EX_{\rm out}^2+2E(X_I X_{\rm out})=V-V_I=V\beta_I.
\]
This is a scalar range bound. No sign for a conditional fourth cumulant, comparison between different observer laws, or signed-source extension is used.

The stated finite/free passage is valid: restrict sources in genuine finite free spin boxes, keep a fixed finite observer field, and use domination of the finite zero-field covariances by the prescribed infinite free covariance. Local tilted marginal convergence transfers the inequalities. Then restore nonnegative summable source coefficients with deterministic tails; all covariance sums are bounded by products of source masses. This proves the finite-observer interval in the original infinite state without applying DSS to a formal infinite field.

For \(D\in[0,a]\), \(\operatorname{Var}D\le E(D-a/2)^2\le a^2/4\). The triangle inequality for centered \(L^2\) variables gives
\[
 \sqrt{\operatorname{Var}v}/V
 \le\sqrt{\operatorname{Var}v^I}/V+\beta_I/2.
\]
The factor one half is justified by the deterministic width. Combining this with NC10 and NC12 proves NC7 with its displayed constants. The weaker \(\sqrt{r_I}+r_I/2\) is correctly used only to bound the common-window expression.

## 5. Partial-record full-target error: NC8 and NC17–18

The nonnegative full source and the same covariance comparison give \(0\le v_{t,I}\le V\). For \(t>0\) the trial estimator is measurable in the actual partial record and equals
\[
 \widehat X=t^{-1/2}\sum_{i\in I}u_iZ_i
 =X_I+t^{-1/2}\sum_{i\in I}u_iN_i.
\]
Its full-target error is \(X_{\rm out}-t^{-1/2}\sum u_iN_i\). These two centered terms are independent before observing, under the original spin/noise law, so the cross expectation is zero. No conditional independence after observing is claimed. The exact squared error is \(Vr_I+VL_I/t\). Conditional-expectation optimality gives this upper bound for \(Ev_{t,I}\).

The pointwise posterior ceiling then gives \(\operatorname{Var}v\le Ev^2\le VEv\). Division by \(V^2\) proves NC8. The residual \(r_I\) is essential: this is not exact recovery of an unobserved target. It is an \(L^2\) posterior error estimate, not a high-moment assertion for an optimal linear predictor.

## 6. Countable observers and the explicit common bound: NC19

At fixed \(R,I,t\), let deterministic finite \(J_n\uparrow I\) on one true spin/noise space. The source is bounded by \(W\), so conditional expectations of \(X,X^2\) converge in \(L^2\), and the squared posterior means do as well. Consequently \(v_{t,J_n}\to v_{t,I}\) in \(L^2\), giving convergence of their variances. The sums \(X_{J_n}\to X_I\) uniformly in spins, so \(V_{J_n},r_{J_n},L_{J_n},\beta_{J_n}\) converge to the stated limits.

WTC16, checked directly against its full proof and the PFT1–10 completion interface, reveals only fresh coordinates in \(I\setminus J_n\). Its true-prior 26/75 estimate yields strong convergence of the zero-extended fixed-full-target tensors in \(L^2(\Omega;\ell^2)\). Thus \({\cal Q}_w(t;J_n)\to{\cal Q}_w(t;I)\). The coefficients are finite at this fixed radius, and no scale-uniform smallness of their source factors is asserted. Passing the finite-\(J_n\) NC7 proves its countable version. Although the supported auxiliary target changes with \(J_n\), NC7 retains only the fixed full-target tensor and converging scalar parameters; no finite window is presumed to contain an infinite auxiliary source.

For countable \(I\), \(\sum_Iu_i^2=VL_I<\infty\). The trial estimator's Gaussian series is therefore a genuine \(L^2\) series, and its signal part is the absolutely convergent \(X_I\). The error calculation passes directly. The posterior ceiling passes by the conditional-moment limit. This proves NC8 without an infinite-dimensional likelihood, white noise in \(\ell^2\), or an infinite-field invocation of DSS.

Fix \(T>0\). Strong tensor completion passes the finite-window bound \(\Psi_R(T)\) to every countable \(I\), for each \(t\le T\). A common deterministic upper bound for each set and time is sufficient; no random uncountable supremum is exchanged with expectation. Since \(tC_1(t)=(e^{2t}-1)/2\) increases, \(L_I\le\ell_R\), and \(\beta_I/2\le\sqrt\epsilon+\epsilon/2\) when \(r_I\le\epsilon\), NC7 gives the first term of NC19. For \(t>T\), NC8 gives its second term \(\epsilon+\ell_R/T\). Their maximum is correct because the bounds control the two strength regimes separately.

At \(t=0\), the centered variance is zero. Empty \(I\) has \(r_I=1,L_I=0,\Phi=0\), and the upper estimates need not be sharp there. Complete \(I\) belongs to the class at \(\epsilon=0\), so that class is nonempty. Large \(\epsilon\) also causes no invalid substitution. These edge cases do not require dividing by an omitted variance, \(L_I\), or a zero strength. Countable completion is performed at fixed \(R\) before any scale argument.

## 7. Original SQ branch and all finite strengths: NC9

The selected UT1 and SQ passages retain the original covariance envelope, infrared input, full Gaussian calibration and prescribed \(R_j=\lfloor n_j/16\rfloor\). NC conditions on a specified branch with the original \(\delta_R\to0\); it does not assert that the branch exists. PAT5, read in full together with its proof and review, supplies \(\Psi_R(T)\to0\) for each fixed finite \(T\), uniformly over deterministic finite windows.

For \(\epsilon_R\to0\) and fixed \(T\), every term in the compact-strength part of NC19 tends to zero. The other term has limit superior at most \(\ell_*/T\). Only after the original scale-branch limit is \(T\) sent to infinity. This proves the common supremum over permitted deterministic windows and all finite strengths. There is no required rate relation among the omitted variance, deficit and chosen \(t_R\).

The conclusion is a supremum of individual expected errors. It is not an expectation of a pathwise supremum, an adaptive choice of window/strength, or a definition of the channel at infinite strength. Exponential growth of \(C_1(T)\) is harmless precisely because \(T\) is fixed in the scale limit. The all-real fixed-radius bounds do not enlarge the convergence assertion beyond its original conditional SQ branch.

## 8. Raw-even identity, geometric examples and AE boundary: NC20

The exact identity \(E[X^2\mid O_I]-V=\mu_{t,I}^2+H_{t,I}\) proves NC20 with \(P_{t,I}=E\mu_{t,I}^2\). Thus NC9 approximates the actual raw even posterior by the actual centered posterior-mean square. It neither makes the raw even posterior nor the absolute Hessian vanish. The error is normalized by \(V\) in \(L^2\), equivalently by \(V^2\) after squaring.

The geometric examples use old WTC15 and WTC17: \(r_I\le\lambda\sum_{I^c}w/V=\ell_R\sum_{I^c}w/W\). An observer containing a cube with radius divided by \(R\) tending to infinity qualifies. No vanishing remainder at a fixed macroscopic radius is inferred. On a single microscopic lattice plane, \(\sum_Iw\le CR^2\), whereas \(V\ge c\lambda R^3\). Thus \(\operatorname{Cov}(X_I,X)/V\le C/R\), and \(r_I=1-2\operatorname{Cov}(X_I,X)/V+V_I/V\ge1-C'/R\). Such a plane is not near-complete in these bulk rates.

I read AE and its complete review in full specifically to check the boundary. AE's uniform subGaussian proxy for the complete-record best linear predictor uses \(d=Ku\) and \(t(t+1)k^2/(1+tk)^2\le1\). Under a partial observer, the full target instead has covariance vector \(\Pi_IKu\), which need not equal \(K_Iu_I\). That complete-record spectral calculation cannot simply be relabeled. NC's trial estimate is only an \(L^2\) bound and does not itself provide the corresponding uniform sixth moment for the partial best linear predictor. The manuscript correctly leaves \(\mu^2-P\) in place, neither expands AE nor declares such an expansion impossible.

The exclusions match the proof: no adaptive or native window, earlier hard-pinned prior, arbitrary omitted positive variance, general source profile, normalized allocation BSC budget or positive Binder amplitude. The raw conditional expectation is never relabeled as a quotient or current law. The original scaling-limit and conformal claims remain open.

## 9. Attribution, execution and final decision

WTC owns the near-complete tensor result and general-target reverse bound; PAT supplies compact-strength uniform tensor transfer; IFP/AH supply the finite-strength Poincare and complete-bulk centered-Hessian mechanisms; WS supplies the all-real source calibration. The verified addition is the supported second-source contraction combined with the same-record covariance interval and the partial full-target estimator. No repository-wide priority or new review of all deeper ancestry is asserted.

The recorded root proof seed and foundation reconstruction are consistent with coauthorship. My review supplies no repair and imposes no author amendment. Author and reviewer mathematical program counts are both zero. My own metadata script only parses JSON, checks identities and copies frozen files; it executes no received helper. Its 14 source equality checks and the preservation of all 26 author objects are provenance checks, not mathematical simulations or finite evidence replacing proof.

One attempted file read used the nonexistent name contribution-ledger.md; the actual author-reading-and-execution.md and its companion JSON were then located and read. A control character briefly introduced in the new review draft was removed before freeze; an initial exact-line patch failed without changing any file, and the next corrected match succeeded. These local drafting/lookup events affected no author object and are not mathematical executions. The independently frozen OQ PASS arrived during this review, required no amendment, and is not an NC premise.

**Final PASS with zero mandatory corrections.** Accept NC1–20 and every unnumbered claim at the stated original-law, deterministic-window, full-source and conditional-SQ scope. This is one new nonauthor NC review and zero ancestor votes. It does not close the original non-Gaussian conformal-limit problem.


