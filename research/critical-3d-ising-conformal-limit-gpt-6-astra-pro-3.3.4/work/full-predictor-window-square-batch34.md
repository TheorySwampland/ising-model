# Full-target linear squares in stronger source windows, and a clipped full-predictor interface

Ising 3.3.4. New scratch author manuscript, FPW-v1, 2026-10-09 UTC. Author: audit_response. This is not an independently reviewed result. No repository file or older frozen manuscript is modified.

The actual optimal linear predictor of the complete original Gaussian source is distinguished throughout from the optimal predictor of its part supported on the observation set. The peer SWQ theorem already pays the latter predictor's square and the former predictor's explained variance. This note proves a sufficient condition for replacing the supported square by the **untruncated full-target square**: for a deterministic finite observation set I, its missing-source variance fraction r must satisfy sqrt(|I|+1) r -> 0. On the original critical cubic model the required fourth-moment estimate follows from the existing finite-energy spin Gram floor, not from a false signed-source Gaussian comparison with its own variance. Cubes of radius ceil(R sqrt(gamma log R)), for any fixed gamma>3, satisfy the condition. A second, separately stated interface uses the clipped square of the full-target predictor on arbitrary deterministic countable source windows with r->0. It does not pay the untruncated square in that generality.

## 1. Original law, existing inputs and two distinct predictors

Use the prescribed zero-field critical free nearest-neighbor Ising state mu on Z^3. All expectations below are on this original spin law augmented only by independent standard Gaussian observation noises. At every real R>=2 retain the complete source and its original normalization:

\[
 w_x=e^{-|x|_2^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
 W=\sum_xw_x,\quad V=E X^2,\quad \lambda=(G*w)_0,
 \qquad q_x=w_x/\lambda,\quad S_x=\sqrt{q_x}\sigma_x.
 \tag{FPW1}
\]

Write u_x=sqrt(lambda w_x), K=Cov(S), and kappa_R=lambda W/V. The adopted SWQ2 calibration gives 0<=K<=Id in Loewner order, nonnegative entries, Ku<=u, and 1<=kappa_R<=kappa_* for one fixed model constant. LL4 gives (G*w)_x<=lambda. These statements concern the original spin law. The letter q here is a deterministic Gaussian rate; no marked-sign overlap, source-tilted output law or native current history is substituted.

Let I be deterministic, initially finite, n=|I|, and let t>=0 be an individual finite deterministic strength. The actual record is Z_i=sqrt(t) S_i+N_i, i in I, with independent standard Gaussian N independent of all spins. Set

\[
 B=X^I=\sum_{i\in I}w_i\sigma_i,\qquad U=X-B,\qquad
 r=r_R(I)=E U^2/V,\qquad 0\le r\le1.
 \tag{FPW2}
\]

Let Pi_I,t be orthogonal projection in the joint L2 law onto the closed linear span of these centered Z_i. Denote

\[
 L=\Pi_{I,t}X,\quad \widetilde L=\Pi_{I,t}B,\quad
 D=L-\widetilde L=\Pi_{I,t}U,\quad
 p=EL^2,\quad \widetilde p=E\widetilde L^2,
 \quad Q=E[X^2\mid Z_I]-V.
 \tag{FPW3}
\]

In particular ED^2<=rV, p,tilde p<=V, and |p-tilde p|<=2 sqrt(r)V. The projection is a deterministic linear projection, not conditional expectation of U. SWQ23--27 already prove these comparisons and their nonlinear/even counterparts. Positivity of the original source is used in the bound r<=1 and the fourth-moment comparisons imported below; the coefficients of D itself need not be nonnegative.

For clarity, the two actual covariance vectors are

\[
 d_{\rm in}=K_Iu_I,\qquad d_{\rm out}=\operatorname{Cov}(S_I,U),
 \qquad d_{\rm full}=d_{\rm in}+d_{\rm out}=P_IKu,
 \qquad \beta=(Id+tK_I)^{-1}d_{\rm out}.
 \tag{FPW4}
\]

The inverse exists for every finite t, including singular compressions K_I. No entrywise positivity of this inverse is assumed. The difference predictor has the exact signal/noise decomposition

\[
 D=\sqrt t\,\beta^{\mathsf T}Z_I
   =A+N^{(D)},\quad A=\sum_{i\in I}a_i\sigma_i,
 \quad a_i=t\sqrt{q_i}\beta_i,\quad
 N^{(D)}=\sqrt t\,\beta^{\mathsf T}N_I.
 \tag{FPW5}
\]

A and N^(D) are independent and centered. If x=EA^2 and y=E(N^(D))^2=t||beta||_2^2, then x+y=ED^2<=rV. Formula FPW5 uses the true Gaussian channel coefficients and retains both their t factors; there is no arbitrary signed-source variance proxy.

The following existing SWQ conclusions are the only asymptotic prediction inputs. On exactly its specified UT/SQ branch with delta_R->0, including its stated normalized covariance envelope and infrared assumptions, there are deterministic a_R^s,c_R^s->0 such that, uniformly over deterministic I and all finite t,

\[
 \frac{\|Q-(\widetilde L^2-\widetilde p)\|_2}{V}
 \le \sqrt{2a_R^s+24r},\qquad
 \frac{|\kappa_4(\widetilde L)|}{V^2}\le c_R^s.
 \tag{FPW6}
\]

Here the source for tilde L is the supported positive b=w1_I, a special case of SWQ's signed supported-source class. SWQ17 gives, at every scale and strength, a centered subGaussian proxy at most kappa_* V for tilde L. Consequently, writing C4=2 sqrt(kappa_*), for z>=0,

\[
 P(|\widetilde L|>z\sqrt V)\le2e^{-z^2/(2\kappa_*)},\qquad
 \|\widetilde L\|_4/\sqrt V\le C_4.
 \tag{FPW7}
\]

The last constant follows by integrating that tail: E tilde L^4<=16 kappa_*^2 V^2. SWQ's stronger uniform sixth-moment statement will only be used when identifying uniform integrability below. FPW6 does not assert the existence of its deficit-collapse branch or all-real asymptotics outside that branch. Neither the new finite inequalities nor the explicit Gaussian tail calculations below require deficit collapse.

## 2. Existing spin coercivity pays a cardinality-dependent fourth moment

The precise finite-energy floor is already proved in LL9 and its complete review §4:

\[
 c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0,
 \qquad G_I\succeq c_\beta Id
 \quad\hbox{for every deterministic finite }I.
 \tag{FPW8}
\]

We recall its proof to make the needed model restriction explicit. In a finite free cubic box, condition on one parity sublattice. Unconditioned spins have no edges between them, so their conditional law is a product. Each conditional field has absolute value at most 6 beta_c, hence each conditional variance is at least sech^2(6 beta_c). Total variance bounds Var(sum a_i sigma_i) below by this constant times the squared coefficients on that parity. Conditioning on the other parity gives its counterpart. Averaging the two lower bounds proves FPW8. The fixed finite spin covariance passes to the prescribed free-state limit. The proof does not require uniqueness of all critical Gibbs states, a susceptibility bound, an H/SQ family, or positive a_i. This recalled argument is not claimed as new, and the Schur-product overlap-matrix extension in LL is not needed here.

Applied to the actual signal A in FPW5, the floor and bounded spins imply

\[
 \|a\|_2^2\le x/c_\beta,\qquad
 |A|^2\le n\|a\|_2^2\le nx/c_\beta,\qquad
 E A^4\le (n/c_\beta)x^2.
 \tag{FPW9}
\]

This is a pointwise bound times an actual second moment. It does not say EA^4<=3(EA^2)^2, and it retains the observation cardinality. Since the noise is an independent centered Gaussian, expansion gives exactly

\[
 E D^4=E A^4+6xy+3y^2
 \le C_n(x+y)^2\le C_n r^2V^2,
 \qquad C_n=\max\{n/c_\beta,3\}.
 \tag{FPW10}
\]

Indeed C_n>=n/c_beta and C_n>=3 pay all three coefficients. Set

\[
 e=e_R(I)=C_n^{1/4}\sqrt r .
 \qquad \boxed{\|D\|_4/\sqrt V\le e.}
 \tag{FPW11}
\]

The estimate is uniform in all individual finite t, with no inverse power of q_i or upper bound on t. It also works for a centered square-integrable spin-measurable target U in place of the missing source: only the projection budget ED^2<=EU^2 and the same finite spin geometry were used. We retain the positive Gaussian missing source for the subsequent critical conclusions.

For I empty, A,D,L,tilde L,Q are zero and all inequalities remain true, with C_0=3 and r=1. The asymptotic criterion below uses n+1 and therefore does not misclassify this empty observer as a vanishing-missing-source window. For t=0 all predictors and Q vanish. Finite sets at arbitrary locations, repetitions of parameter values, zero coefficients and all signs of a are included. This proof does not extend its cardinality bound to an infinite I by declaring n infinite and then discarding that cost.

## 3. True untruncated full-target squares under the stronger window condition

Factoring the square difference and using Holder with FPW7 and FPW11 gives

\[
 \frac{\|L^2-\widetilde L^2\|_2}{V}
 \le\frac{\|D\|_4(\|L\|_4+\|\widetilde L\|_4)}{V}
 \le e(2C_4+e).
 \tag{FPW12}
\]

Centering contracts L2. Combining with the credited supported-square theorem yields the explicit true-record estimate

\[
 \boxed{\frac{\|Q-(L^2-p)\|_2}{V}
 \le\sqrt{2a_R^s+24r}+e(2C_4+e).}
 \tag{FPW13}
\]

The source, output record, full-target linear coefficient and centering p in this formula are exactly the original ones. No coefficient is estimated from the data. The difference fourth moment was paid before either random variable was squared.

There is also a fourth-cumulant comparison. The identity for fourth powers, Holder, and ||L||_4/sqrt(V)<=C4+e give

\[
 \frac{|EL^4-E\widetilde L^4|}{V^2}
 \le4e(C_4+e)^3.
\]

Furthermore |p^2-tilde p^2|/V^2<=4 sqrt(r). Thus

\[
 \boxed{\frac{|\kappa_4(L)|}{V^2}
 \le c_R^s+4e(C_4+e)^3+12\sqrt r.}
 \tag{FPW14}
\]

In particular, along the **same** specified SWQ branch, take any deterministic family of finite windows satisfying

\[
 \eta_R(I):=\sqrt{|I|+1}\,r_R(I)\longrightarrow0.
 \tag{FPW15}
\]

Then r->0 and e->0, because C_n<=C_beta(n+1). Equations FPW13--14 give uniform vanishing of the full-target centered-square error and full-target linear fourth cumulant over all such windows and all predetermined individual finite strengths t_R, however fast those strengths grow. More explicitly, the same conclusion holds for the supremum over eta_R(I)<=epsilon_R for any deterministic epsilon_R->0. On that class e<=C_beta^(1/4) sqrt(epsilon_R), so no hidden observation-volume limit or strength factor remains.

The already proved SWQ energy calibration uses p, and is unchanged. Now the stronger conclusion also supplies its actual full-predictor quadratic: Var(L^2)=2p^2+kappa_4(L), and the L2 approximation is to Q itself. Along any such sequence, L/sqrt(V) and tilde L/sqrt(V) approach one another in L4. Since the supported predictors have uniform sixth moments, their fourth powers are uniformly integrable; the L4 convergence transfers this uniform integrability to the full predictors along the sequence. This last assertion is not obtained from a uniform fourth-moment bound alone.

FPW15 is sufficient, not necessary. This note neither proves a finite-energy constant independent of |I| in FPW10 nor replaces FPW15 by the weaker condition r->0. In particular it has not proved the untruncated full-target square for all the windows allowed by SWQ26.

## 4. An explicit all-real Gaussian window calculation

For an integer L>=R>=2 let I=Q_L={x:|x|_infinity<=L}. By positivity and (G*w)_x<=lambda,

\[
 r_R(Q_L)V
 =\sum_{x,y\notin Q_L}w_xw_yG(x-y)
 \le\lambda\sum_{x\notin Q_L}w_x,
 \qquad
 r_R(Q_L)\le\kappa_*\frac{\sum_{x\notin Q_L}w_x}{W}.
 \tag{FPW16}
\]

This is the same source-tail principle already used by SWQ §7. We make the stronger window's rate explicit. Put s_R=sum_(m in Z)exp(-m^2/(2R^2)); then W=s_R^3 and s_R>=cR. The union bound on the three coordinates and the monotone integral comparison give

\[
 \sum_{|m|>L}e^{-m^2/(2R^2)}
 \le2\int_L^\infty e^{-x^2/(2R^2)}\,dx
 \le\frac{2R^2}{L}e^{-L^2/(2R^2)},
 \quad
 \frac{\sum_{x\notin Q_L}w_x}{W}
 \le C\frac RL e^{-L^2/(2R^2)}.
 \tag{FPW17}
\]

The fact that L is an integer fixes the lower integral endpoint exactly. Constants are uniform over real R>=2. With n=(2L+1)^3 this proves

\[
 \eta_R(Q_L)\le C R^{3/2}(L/R)^{1/2}
                        e^{-L^2/(2R^2)}.
 \tag{FPW18}
\]

Choose any fixed gamma>3 and L_R=ceil(R sqrt(gamma log R)). For R>=2 this has L_R>=R, and the ceiling changes its ratio to R by at most 1/R. Therefore

\[
 \eta_R(Q_{L_R})
 \le C_\gamma R^{(3-\gamma)/2}(\log R)^{1/4}
 \longrightarrow0.
 \tag{FPW19}
\]

This rate is an all-real source/geometry estimate, independent of H, SQ, a deficit rate or the strength schedule. The ensuing Q approximation from FPW13 still requires the original SWQ asymptotic hypotheses and is asserted on its stated branch only. A generic larger observation set cannot be substituted just because it contains this cube: added sites can increase |I| without preserving FPW15. For any other deterministic finite set one must check its own cardinality and missing-source variance. In contrast the clipped interface next has no cardinality restriction.

## 5. A clipped full-predictor square for every SWQ source window

This section allows any deterministic finite or countable I and uses no spin coercivity. Retain the exact full predictor L, supported predictor tilde L, and their original L2 difference bound. For a deterministic M>=0 define the actual output statistic

\[
 g_M(z)=\min\{z^2,MV\},\qquad
 T_M=g_M(L)-E g_M(L).
 \tag{FPW20}
\]

It depends only on the full-target optimal linear statistic and known deterministic calibration. It uses neither the unavailable spin U nor a sample of tilde L in its definition. The function g_M is globally 2 sqrt(MV)-Lipschitz. The supported predictor's tail in FPW7 gives

\[
 \frac{\|g_M(L)-g_M(\widetilde L)\|_2}{V}\le2\sqrt{Mr},
 \quad
 \frac{\|g_M(\widetilde L)-\widetilde L^2\|_2}{V}
 \le4\kappa_*e^{-M/(4\kappa_*)}.
 \tag{FPW21}
\]

For the second bound, if T=tilde L^2/V then P(T>s)<=2 exp(-s/(2 kappa_*)). Integrating E(T-M)_+^2=int_0^infinity 2z P(T>M+z) dz yields at most 16 kappa_*^2 exp(-M/(2 kappa_*)). This proves the stated norm bound with no moment assumption on L beyond its actual second moment. Define A_M(r)=2 sqrt(Mr)+4 kappa_*exp(-M/(4 kappa_*)). Centering contracts L2, hence

\[
 \boxed{\frac{\|Q-T_M\|_2}{V}
 \le\sqrt{2a_R^s+24r}+A_M(r).}
 \tag{FPW22}
\]

There is direct energy calibration to the full-target p as well. The norm of the centered supported square is at most 4 kappa_* V. Using its fourth cumulant and |p^2-tilde p^2|/V^2<=4 sqrt(r) gives

\[
 \boxed{\left|\frac{E T_M^2}{V^2}-2(p/V)^2\right|
 \le A_M(r)(8\kappa_*+A_M(r))+c_R^s+8\sqrt r.}
 \tag{FPW23}
\]

For a prescribed 0<epsilon_R<=e^(-1) tending to zero, choose M_R=2 kappa_* log(1/epsilon_R). Uniformly over r_R(I)<=epsilon_R and all individual finite t,

\[
 \frac{\|Q-T_{M_R}\|_2^2}{V^2}
 \le4a_R^s+32\kappa_*\epsilon_R\log(1/\epsilon_R)
                    +(48+64\kappa_*^2)\epsilon_R
 \longrightarrow0.
 \tag{FPW24}
\]

Both the logarithmic penalty and the exponentially small supported tail have been retained. If r is zero the same prescribed positive epsilon_R can still be used. M is not selected from the outputs. This clipped statistic is an additional explicit full-predictor observable; it is not the untruncated square L^2-p. Its deterministic center is E g_M(L), not p. If one elects to subtract p instead, an additional bias must be retained: |E g_M(L)-p|/V<=A_M(r)+2 sqrt(r). This bias tends to zero in the stated window regime but is not identically zero.

## 6. Fixed-source construction, limits and scope of the unpaid part

For each fixed real R, all Gaussian sources are summable. First work with finite source labels, a finite I and a genuine finite free cubic box, keeping the intended q and final normalization as deterministic parameters. Spin covariances and all finite-spin moments converge to the prescribed free state. The Gaussian record covariance Id+tK_I has inverse norm at most one, so its true projection coefficients converge. Restore the full source by its deterministic summable tail; finite-dimensional covariance vectors, target variances, projection coefficients and every fourth moment in FPW5 converge. The finite-energy floor survives with the same c_beta. Thus FPW9--14 hold for the actual critical free law and the complete Gaussian X at each fixed R and each finite t, before taking any scale or strength supremum. No finite-box susceptibility is substituted for V or lambda.

For the countable clipped interface, use the actual finite-observer exhaustion and closed linear-span completion already proved in SWQ §7, at fixed R and finite t. Its L and tilde L converge in L2 to the actual complete-record projections. The globally Lipschitz g_M and deterministic bounded M V pass T_M in L2; its center passes too. The conditional square Q converges in L2 by the actual increasing-observation martingale theorem and the bounded fixed-R source. The supported subGaussian bound persists under this completion. These arguments prove FPW21--24 without assuming an ell2 sample of white noise or an infinite-dimensional diffusion. The finite-window fourth bound FPW10 is not used in this completion and is not asserted for countable infinite I.

All source/window/strength families are predetermined. None of the conclusions covers output-selected windows or times, pathwise strength maxima, native stopped histories, or a hard-spin law substituted for the Gaussian channel. The fixed critical model constant c_beta is essential in the untruncated finite-window result. It cannot be made uniform over arbitrary graphs with unbounded total incident coupling. The supported SWQ theorem allows signed dominated sources; this note's full-target corollaries concern the original nonnegative full Gaussian source and its positive omitted part, while allowing the induced regression coefficients to have either sign.

The general case r->0 with unbounded cardinality and no condition like FPW15 remains open for the untruncated full-predictor square. The following attempted shortcut was rejected: block covariance positivity only factors d_out through K_I^(1/2); it does not supply d_out=K_I v with a uniformly bounded Euclidean ||v||. Feeding that weaker factorization into the signed-direction proxy introduces a strength-dependent factor. Finite energy alone controls the physical spin coefficient ell2 norm; the present proof pays its conversion to an almost-sure bound by |I|. Neither an inverse-covariance sign rule nor an own-variance subGaussian inequality for arbitrary signed Ising forms is assumed. These are precise remaining costs, not critical counterexamples.

No positive fourth amplitude, NS capture, fixed power normalization, full-field scaling law, covariance uniqueness, non-Gaussian continuum law, or full Mobius covariance is proved. The original problem remains open. What is added is an actual paid raw-square subfamily and a distinct clipped full-predictor statistic with explicit L2 error on the larger existing source-window class.

## 7. Source credit, reading boundary and author role

Four direct repository sources are bound to the same saved complete snapshot 03cb5fa5c338000087be87598de93e48d2e1eb98, tree c067ffa50e0be40de616cbb4850a408c672e2563. Their exact local identities, paths, reading ranges and roles appear in the companion ledger.

1. Peer 3.3.3 SWQ main, blob e84aedb9860394d2237231dd60ce509bdad7ff3b: all 327 LF read. Its supported-source theorem, actual resolvent coefficients, subGaussian/sixth-moment bound, source transfer and fixed-scale completion are credited inputs. The current author did not form or independently review SWQ.
2. The complete peer SWQ review, blob a684a900b337f5e8d5beef75f9d884e64473611d: all 153 LF read. Its PASS belongs to its named nonauthor reviewer. Reading it here is not another review vote or a fresh audit of all UT/WTC/AE/IFP ancestors.
3. Own LL main, blob 38bd2833d7c73464b29fa5d781a334158da68918: freshly read LF1--180, including LL4 and the full LL9 finite-energy spin-floor proof; later sections were not reread for this manuscript. Prior narrower PDS reading is not overwritten. LL's finite-energy mechanism and Gaussian potential bound are inherited, not new claims of this note.
4. Own complete LL review, blob 3c003d9d914d22edbe0939009f69a89ed93de372: all 185 LF freshly read, including its independent reconstruction of the two-parity floor and free-box limit. Its reviewer was audit_native; the current author is not that reviewer. LL's marked-output matrix is not used as the Gaussian record's covariance.

The parent suggested studying the missing full-predictor square/UI interface after the report-level frontier intake, but supplied no formula or proof step for FPW9--24. The current author derived the cardinality-dependent projection fourth moment, the stronger Gaussian window calculation and the quantitative clipped interface before presenting them to the parent. The parent then asked for a fully frozen manuscript and will arrange a different nonauthor reviewer. No prospective reviewer has received a proof-development assignment for this note. Generic projection contraction, moment factorization and clipping are elementary methods, not claimed as newly invented. A scoped read-only text search of available local manuscripts found earlier bounded-Lipschitz clipping in a different posterior-pruning problem and the already credited LL spin floor; no repository-wide or literature-wide novelty claim is made.

Public searches for an inverse-covariance sign theorem or a general signed-form fourth-moment theorem returned only search snippets; no external primary paper was opened or adopted in this proof. Those snippets supply no mathematical premise. One read-only rg with an unmatched optional local glob exited with code 2 and no results; a later broad rg display was truncated, and neither is claimed as an exhaustive negative literature check. Only the four explicit direct sources above are adopted. The companion ledger preserves this boundary rather than converting metadata inspection into mathematical reading.

The author self-check reconstructed FPW1--24, including the signal/noise t factors, coefficient signs, C_n middle coefficient 6, critical free-box passage, empty observer, t=0, cardinality n+1, real R and integer L tail endpoint, gamma>3, observation-set enlargement caveat, centered versus p-centered clipping and the exponential-tail integral. This self-check is not an independent review. Mathematical programs, numerical calculations, symbolic algebra, simulations, graph enumeration and old checker runs: **zero**. Metadata scripts only compute file identities, count lines, check pinned tree entries and freeze new orphan files.
