# Independent review of the physical quotient negative-moment bridge

Adopted in Ising 3.3.3 batch97 with the [frozen main proof](physical-quotient-negative-moment-bridge.md). Original QNB proof/review bytes and its historical pending/unpaid statements remain unchanged; the completed reviews and later QP results are distinguished in the [adoption report](../../../../../../output/continuation-full-quotient-budget-2026-10-09.md) and [source audit](../../../../../full-quotient-source-audit.md). [Exact originals](../../../../../full-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Reviewer: review_native_initial_cost. 2026-10-09 UTC. **PASS: all QNB1–QNB16 and the unnumbered finite, signed, copied-coordinate and limit arguments are valid as stated; no mandatory mathematical revision.** This is one complete nonauthor review of the frozen QNB-v1, not a new review vote for its ancestors and not a claim that its remaining spatial budget has been proved.

The author main is Git blob e9cc60a80873fbba2a250d8478eb77cb731a07a3, 15,572 UTF-8 bytes / 190 LF, SHA256 9a43b837c2760508745d79a7cdb6e74a9bacf8f4665716ffd69b9fb81fed2118. Its source-and-freeze is blob 8c4abc3e338ed3d8790bed06316a6cf61e863c47, 15,868 bytes / 260 LF, SHA256 e00b20ec8b0f2311fd47b640908c4bfc453886ed585836d0525cac0bc425e8ce. Both entire strings and all four identities were independently checked. The author metadata was prepared at 00:03:42 UTC; parent reports full two-object readback at 00:04:16 UTC. The metadata's earlier 00:02:32 main-only readback remains a separate historical event. Neither object is altered.

The new proof author is retained_profile_continuation. Root supplied the preceding research question, the possible A exp(CB) motivation and scope checks, but is not an independent reviewer. I first received QNB after its freeze and supplied no prefreeze derivation or repair. My prior authorship of MPC and other unit work, and my numerous earlier reviews, do not provide a new ancestor vote or make me an author of QNB. In particular the old PAI/QPI reviews below belong to retained, now QNB's author; their historical role is not independent review of this new proof.

## 1. Decision and precise accepted statement

Let I be a finite set of independent observation copies, possibly at repeated physical sites. Keep a single original allocation prior q and a real L2 target F(q), centered as in the manuscript. Let 0<=r_i^+<=r0<1, c=1-r0, and 0<=r_i^-<=6^(-1/c)r_i^+. If D and N are respectively the true output density and the F-weighted signed output density relative to the product mixture reference at the indicated precision, the accepted inequalities are
\[
 E_{\mu^-}(D^-)^{-2}\le (E_{\mu^+}(D^+)^2)^2,\qquad
 E_{\rm actual}|E(F\mid Z_I^-)|^2
 \le E_{\mu^+}(N^+)^2\,E_{\mu^+}(D^+)^2.
\]
They concern the complete finite physical quotient, with its true denominator. The constants do not depend on the number of observations, their geometry or allocation dependence. At r0=1/2 this allows r_i^+=36r_i^- if max r_i^-<=1/72. Reference measures at the two rates are different and are retained.

The two right-side factors are exact sums over all subsets of copied labels. Their finiteness is an explicit condition for the complete countable density assertions. No estimate by C A_e exp(C B_e), no full nonlinear critical posterior decay and no native positive floor follow merely from this bridge. These limitations are part of the accepted result, not qualifications added to repair a stronger claim.

## 2. QNB1–4: original source and actual quotient density

For two original independent zero-field replicas sigma,tau, q_x=sigma_x tau_x. At fixed real radius the full Gaussian weights are summable, so X and X' are bounded by the same finite deterministic source sum. With V=EX^2>0, m=E(X^2/V|q) is L2, Ed=0 for d=E(XX'/V|q), and Em=1. Also Ed^2<=E(X^2(X')^2)/V^2=1. The proof itself needs only F in L2 under a fixed allocation prior; it does not need ferromagnetic inequalities or nonnegative source coefficients for its norm comparison.

For one copied coordinate with latent signs (a,b), the raw density is phi(y)phi(y') exp[-r+sqrt(r)(ay+by')]. Averaging the two orientations (a,b) and (-a,-b) with product q gives phi(y)phi(y')e^-r cosh(sqrt(r)(y+qy')). Dividing by the two independent one-sign mixtures gives exactly
\[
 {\cosh(A+qB)\over\cosh A\cosh B}
 =1+q\tanh A\tanh B,\qquad A=\sqrt r\,y,\ B=\sqrt r\,y'.
\]
The quotient (|y|,|y'|,sgn(y)sgn(y')) identifies precisely the orbits of simultaneous reversal, apart from null zero coordinates. Each orientation has the same quotient kernel, so the averaging just used does not require a fair orientation conditional on the original full allocation. It is an exact representation of that kernel.

Conditional on both original spin fields, the different copy noises are independent. Each quotient factor has already lost its dependence on the common local orientation. Conditioning down to q leaves the product of the q-only factors, even when several copies have the same physical site. Thus F(q) is legitimately inserted into the original q expectation in N. There is no replacement prior and no independence assumption on q.

Under the product mixture reference, each T_i=tanh(sqrt(r_i)y_i)tanh(sqrt(r_i)y_i') has mean zero, and the coordinates are independent. Integrating the likelihood product gives ED=1. The signed output measure is N dmu and the true output measure is D dmu, so Bayes' formula gives E(F|Z)=N/D and its full squared norm is integral N^2/D. All these densities are functions of T and hence measurable on the quotient. The raw-coordinate integral therefore equals the quotient integral, without a multiplicity factor. This proves QNB1–4 at the actual law.

## 3. QNB5–7: actual common flow and finite integrability

Introduce independent fair auxiliary orientations eta_i conditional on q and use latent pairs (eta_i,eta_i q_{x_i}). Different copies at one site may have different auxiliary orientations. This does not reproduce the original raw two-spin field, nor is it claimed to do so. It reproduces exactly the copied quotient kernel just established, including source insertion. The independent-sign reference similarly has the displayed mixture density.

Apply the standard OU transition separately to every raw coordinate. Conditional means become e^-s sqrt(r_i^+) times their unchanged latent signs, while noise variance is e^-2s+(1-e^-2s)=1. Hence the reference mu_s, actual output p_s and F-weighted signed output h_s all obey the same Fokker–Planck equation with generator L*=Delta+div(y .), and r_i(s)=e^-2s r_i^+. For h this follows by linearity from the finite signed measure weighted by integrable F.

The transition is equivariant under each pair's simultaneous reversal. Its output orbit distribution is therefore independent of the representative of the input orbit, which defines a genuine quotient Markov kernel. This verifies the degradation needed below. The preserved latent q and F are the original ones, not source-conditioned alternatives.

Every factor lies between 1-|T_i| and 1+|T_i|, so 0<D_s<=2^|I| and D_s>=product_i(1-|T_i|). Since 1-tanh(a)=2/(e^(2a)+1)>=e^(-2a) for a>=0, and |T_i|<=tanh(sqrt(r_i(s))|y_i|), one has
\[
 D_s\ge \exp\{-2\sum_i\sqrt{r_i^+}|y_i|\}.
\]
The product mixture tails are uniformly Gaussian times an exponential linear factor on every compact time interval. Thus every finite positive or negative power of D is integrable. Its logarithm has all needed moments, uniformly on those time intervals. Finite N is bounded by 2^|I| E|F|; its dependence on raw coordinates is a finite smooth sum of products of tanh. This pays the differentiations, truncations and boundary limits for the actual functions used. Constants for this justification can depend on I; they are absent from the final comparison.

## 4. QNB8: logarithmic Sobolev constant reconstructed

The reference potential is a sum of terms y^2/2-log cosh(sqrt(r)y). Its Hessian is diagonal with entries 1-r sech^2(sqrt(r)y), between c=1-r0 and 1. Thus the potential is smooth, uniformly convex and has globally Lipschitz gradient. Its normalized density has Gaussian confinement.

For completeness, fixing s, use the invariant diffusion with generator Delta-grad V_s dot grad. Its derivative flow J_t solves the linearized drift equation and satisfies ||J_t||<=e^-ct. For positive smooth a, differentiating its semigroup and applying weighted Cauchy–Schwarz gives
\[
 |\nabla P_ta|^2
 \le P_ta\,E\{|J_t^T\nabla a(X_t)|^2/a(X_t)\}
 \le e^{-2ct}P_ta\,P_t(|\nabla a|^2/a).
\]
For smooth bounded a bounded away from zero, invariance and entropy differentiation give minus the entropy derivative equal to integral |grad P_ta|^2/P_ta. Integrating the displayed bound over t>=0 yields
\[
 \operatorname{Ent}_{\mu_s}(a)
 \le (2c)^{-1}E_{\mu_s}|\nabla a|^2/a.
\]
The entropy limit is zero: contraction of this confining diffusion implies convergence to its unique invariant probability; boundedness above and away from zero then pays convergence of a log a. Equivalently first approximate in a bounded Lipschitz class and use invariance. Positive truncations and lower semicontinuity extend the estimate to the present functions. Substituting a=g^2 gives exactly Ent(g^2)<=2c^-1 E|grad g|^2, not a different factor of two. For g=D^{p/2}, the exponential bound above makes the required integrals finite also for negative p.

This is an independently reconstructed classical curvature/entropy argument. The stationary reverse-hypercontractivity sources were checked for attribution and conventions only; their stationary product assertions are not substituted for the moving-reference argument.

## 5. QNB9–10: moving reference, variable p and crossing zero

Let a_s=mu_s f_s, with a and mu following the common Fokker–Planck flow. Expanding L*(mu f)-f L*mu shows
\[
 \partial_sf=\Delta f+(y+2\nabla\log\mu_s)\cdot\nabla f.
\]
More generally, differentiating integral mu_s Psi(f_s) and integrating by parts cancels all first-order drift and reference terms, leaving
\[
 {d\over ds}E_{\mu_s}\Psi(f_s)
 =-E_{\mu_s}\Psi''(f_s)|\nabla f_s|^2 .
\]
For Psi(u)=u^p this is QNB9. Omitting the time derivative of mu would not yield this formula.

Differentiating p^-1 log I_p when p varies gives QNB10: the exponent term is p'/p^2 times Ent(f^p)/I_p, and the flow term is -(p-1) E f^(p-2)|grad f|^2/I_p. Applying the LSI to f^(p/2) bounds the entropy quotient by p^2/(2c) times the gradient quotient. With p'=2c(p-1), the derivative is at most zero for p>1. For p<1, p'<0, so multiplying the entropy upper bound reverses its inequality and the derivative is at least zero. This is true also for p<0. No reversal based on an informal negative-norm rule is used.

For the reverse application f=D, log D has a uniform integrable exponential majorant on compact s intervals. The moment-generating function of log D is differentiable near p=0 to the orders needed there, uniformly locally in s. Therefore
\[
 p^{-1}\log E D_s^p
 =E\log D_s+\tfrac p2\operatorname{Var}(\log D_s)+O(p^2).
\]
The two reverse monotonicity intervals join at the geometric norm exp(E log D_s). The unique zero of the reverse p curve is not evaluated through division by zero. This justifies the entire route from p=1/2 to p=-2.

For signed N, start the positive density with relative value g0=(N0^2+epsilon^2)^(1/2). Under the joint baseline OU law, its later relative value is E(g0(Y0)|Ys). The signed relative value is E(N0(Y0)|Ys), so the first dominates |Ns|. The forward p>1 comparison applies to g, which stays bounded and at least epsilon. Letting epsilon go to zero gives the desired signed norm bound. This uses positivity only for the auxiliary majorant; it never raises a negative N to a noninteger power. Centering of F is useful for the source expansion, not necessary for this comparison.

## 6. QNB11–13: time, precision and posterior constants

The solution is p(s)=1+(p(0)-1)e^(2cs). At s*=log(6)/(2c), the reverse curve 1/2 becomes -2 and the forward curve 2 becomes 7. On a probability space L4 norm is at most L7 norm, so these imply QNB12 at precision theta r^+, theta=e^-2s*=6^(-1/c).

Write B=E(D^+)^2 and Ahalf=E sqrt(D^+). Holder with D=(sqrt D)^(2/3)(D^2)^(1/3) gives 1<=Ahalf^(2/3) B^(1/3). Hence Ahalf^2>=B^-1. The reverse comparison says
\[
 (E(D^-)^{-2})^{-1/2}
 \ge (E\sqrt{D^+})^2\ge B^{-1},
\]
which gives the first part of QNB13, with B^2. The forward comparison gives (E|N^-|^4)^(1/2)<=E|N^+|^2. Actual-denominator Holder now yields
\[
 E(N^-)^2/D^-\le
 (E|N^-|^4)^{1/2}(E(D^-)^{-2})^{1/2}
 \le S^+ B,\quad S^+=E(N^+)^2.
\]
No density denominator has been erased, and no extra square on S is missing.

For weaker coordinatewise rates, apply additional OU degradation to each pair, using the same additional time for its two raw coordinates. Both references and actual laws are transported by this kernel. D_new is the baseline conditional expectation of D_old, so convex Jensen for x^-2 decreases its inverse second moment. Separately, conditional expectation under the actual Markov experiment decreases the squared posterior norm. Both directions are correct and use their respective probability measures. Zero-rate coordinates can be replaced by fresh reference noise independent of q, or reached by the same limit. Zero initial rates are already independent coordinates. With c=1/2, theta=1/36 and r^+=36r^-, the requirement r^+<=1/2 is exactly r^-<=1/72. The original target, source variance and plane normalization are not recalibrated.

## 7. QNB14–15: complete positive sums and source insertions

Under mu^+, T_i are independent symmetric variables. Their second moments are e_i^+=b(r_i^+)^2, with b(r) the unbiased scalar Gaussian posterior energy. PAI7 gives b(r)<=min(r,1). I independently checked that proof: in O_t=t sigma+B_t, a_t=tanh O_t satisfies da_t=(1-a_t^2)dW_t in the innovation Brownian motion, so (Ea_t^2)'=E(1-a_t^2)^2<=1, with a0=0. Thus e_i^+<= (r_i^+)^2.

Products T_S are orthogonal for distinct copied subsets because an index in their symmetric difference has mean zero and is independent of the others. Their squared norms are product_{i in S} e_i^+. Expanding the finite likelihood and signed likelihood gives exactly QNB14; this is a finite identity, not an infinite Parseval assumption. It includes degree zero and every possible degree through |I|.

For the original two replicas, sigma_S denotes the product over the formal copied list, so physical repetitions are reduced only inside that product. Independence of replicas gives Eq_S=G_S^2. Taking conditional expectations defining m and d, then factoring replicas, gives
\[
 E[(m-1)q_S]
 ={G_S\over V}\{E(X^2\sigma_S)-V G_S\},\qquad
 E[dq_S]={[E(X\sigma_S)]^2\over V}.
\]
This proves QNB15 with actual V and full original X. For S empty these centered coefficients vanish. Global reversal of one original replica gives the appropriate even/odd sectors, including all repeated physical labels. Distinct observation copies must not be canceled in the monomial basis even when q_x^2 cancels in its coefficient.

The factor B_I^+=sum e_S^+ G_S^4 is not the QPI trace B_e=sum_{i,j}e_i e_j G_ij^4. The latter is a degree-two contraction budget. QPI's constants depend on degree and estimate its prescribed finite-degree spaces; they cannot be summed or exhausted to estimate S_I^+ B_I^+. The manuscript explicitly leaves that additional all-degree spatial inequality unpaid. In particular no fixed-degree source estimate, thermal initial coefficient or hard-q information theorem closes QNB16.

## 8. QNB16: genuine countable record and original critical order

Fix one original law, one target/source and two precision sequences, and increase finite copied sets I_n. Product references are consistent. Since each new T has reference mean zero, D_n and N_n form, respectively, positive and signed martingales under the stronger product reference. QNB14 identifies their L2 norms with increasing positive sums. If B_infinity and S_infinity are finite, L2 convergence implies L1 convergence and preserves mean D=1. Their limits represent the complete actual and F-weighted output measures: their cylinder restrictions equal those of the already defined original-q product-kernel experiment. This conclusion uses consistency and uniform integrability; finite marginal absolute continuity alone would not suffice.

On the actual weak joint law, the conditional expectations E(F|Z_{I_n}^-) converge in L2 to E(F|Z_all^-), since F is L2. Applying the finite bound and increasing the two nonnegative sums proves QNB16. This step does not require a fictitious square-summable vector of all Gaussian noises.

For the separate inverse statement, weak D_n are again consistent reference martingales. Their L2 norms are bounded by the corresponding stronger B_n by baseline conditional Jensen through the genuine OU kernel. Thus weak D_n converge almost surely and in L2 to the full mean-one density. The finite inverse bound and Fatou give E D_infinity^-2<=B_infinity^2, which forces strict positivity almost everywhere under the weak reference. A singular part is not lost, because mean-one L1 convergence was already proved. Signed weak densities also have the usual Jensen L2 bound from S_infinity, if used. Both positive-sum finiteness assumptions in the manuscript are sufficient; if they fail, no finite full-record budget is obtained.

At fixed R one may directly use the actual infinite-volume critical free prior and the countable kernel: no new infinite conditioning limit is required. For a construction from free boxes for the physical m,d examples, first fix the finite source and finite copied observer. All N,D coefficients are bounded local original-replica moments and converge in the actual free-state limit. Keeping the physical rates fixed during this passage is permissible. Restore the fixed-R summable source afterwards; the spin sums, squares and products converge uniformly and V has a positive limit. The finite posterior expression passes by the common finite-observer exponential lower bound on D and a uniform bound on N. This is a coefficient/density passage, not an assertion that complete finite-volume allocation conditional expectations automatically converge under local weak convergence.

Only after the fixed-R law and source have been fixed are copied observers exhausted, and only then is R varied. The general L2-target theorem applies directly to its chosen original infinite prior; the alternate finite-box construction just verified concerns the displayed spin-source examples and does not silently posit an approximation theorem for every unspecified nonlocal F.

For physical natural planes, r_{j,u}=alpha_j zeta_R(u)/Lambda_R. Replacing every alpha_j by 36 alpha_j keeps the original w_R,V_R,Lambda_R and height list. PAI's previously adopted same-SQ calibration Lambda_R>=c sqrt R makes bounded per-copy strengths eventually obey max r^-<=1/72. Increasing the number of copies alone does not increase that maximum. This is a per-copy assertion; unbounded individual strengths require checking the condition afresh. If location metadata are independent of spins, condition on and retain them, apply the same theorem in each fiber, and average only a paid uniform or integrable product budget. No spin-dependent selection or unproved interchange of a hard-record and scaling limit is introduced.

## 9. Actual reading, source attribution and remaining scope

I freshly fetched, independently checked all four byte identities, and read the complete PAI204, historical PAIR112, QPI233 and historical QPIR125: 674 source LF. Both author objects add 450 LF. The old reviews provide actual reading/credit context; the new proof was reconstructed here rather than accepted from their PASS labels. The new review does not re-audit all DL/QT/PC or other ancestors cited inside those already adopted works. The same-SQ scalar normalization is used at precisely PAI's stated scope; no all-scale version is asserted.

I also opened the official arXiv abstract/version page for Mossel–Oleszkiewicz–Sen, On reverse hypercontractivity, v5 revised 4 December 2012, and the author-hosted May 21, 2012 slides. Actual useful slide reading was lines0–250 and349–383 of the returned parse; only a partial slide parse was obtained, not the complete paper. This checked classical attribution and exponent conventions, not a theorem for moving mixture references. The curvature proof and the whole nonstationary norm calculation were independently derived above. The companion records URLs, references and precise ranges without copying long primary text. Author-time access failures remain author history, not newly experienced reviewer failures.

I did not freshly read QNB's optional REP/CW/PT/TC reports and reviews or their supplements in this task. They are explicitly contextual exclusions, not premises of QNB1–16. Their stated history remains attributed to the author; I do not add a fresh confirmation or review vote for their mathematics. NDT is likewise not a QNB norm-comparison premise: only the stated bounded per-copy precision issue is relevant here. My earlier selected NDT reading for QTS remains its own separate, limited history.

**Final decision: PASS, zero mandatory revisions.** The new result pays a genuine inverse-denominator moment by stronger positive moments and yields a dimension-free complete finite quotient posterior bound. The required all-degree spatial bounds remain open; consequently the original native information deficit and non-Gaussian conformal scaling-limit objective remain open. Only this review and its exact source-and-freeze are newly created orphan blobs. No received helper, numerical calculation, shell or filesystem retry was used, and no author object, peer path, tree, commit, ref or Forum was modified.
