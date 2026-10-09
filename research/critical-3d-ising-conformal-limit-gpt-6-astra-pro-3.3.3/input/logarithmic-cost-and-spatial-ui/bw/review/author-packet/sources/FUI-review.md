# Complete nonauthor review of the full-target predictor fourth-moment budget

Ising 3.3.3. Reviewer: /root/foundation_audit. Author: /root/new_unit_intake. 2026-10-09 UTC.

**Verdict: PASS for FUI-v1, all FUI1–16 statements and all intervening arguments. Mandatory mathematical, scope, limit, normalization or attribution revisions: 0.** The accepted conclusion is an explicit sufficient missing-source/strength budget for the actual full-target optimal linear predictor's random-square replacement. The unrestricted all-strength near-complete fourth-moment/UI statement remains open.

## 1. Object, independent preparation and historical roles

The accepted full-target-predictor-fourth-moment-budget.md has 13,312 bytes /186 LF /0 CR, SHA256 2b7e6c0d4c0e049372e48d25cb3bcc82bc3a266a0c63d1d3d6f1bbc642cf323e, Git blob e6733be214fec7c3dc01b64d0b4135b04dd01c21. Its 19-file author packet, including the author's earlier 13-file source preparation, is bound by freeze SHA256 6d19ec2f35b66283280703a6fa829da0f3c4447de02457806c76234b609182b4, blob 590c593c485ecede18d94f408b34dc530e540bbe. Every object is preserved unchanged under author-packet/.

My distinct independent source preparation froze before any new candidate or proof access: full-target-linear-ui-review/source-preparation/, 24 files, freeze SHA256 28b5f1c79143e492e6728d1caade2e99127c48c18662d2b88a1d91083a421ff4. I received only old-source paths and chapters before that freeze. The new candidate arrived only after its own formal freeze, and I then read the entire 186-LF body, all nine request points, its administrative/reading records, and independently reconstructed the new argument. No candidate step, constant, proof or repair was supplied by me before or during author drafting.

I authored the earlier NQ and AE manuscripts and coauthored NC with root. Those ancestor roles are explicit and are not independent reviews of those papers. My AH/RH and other previous review roles likewise create no new ancestor votes. New_unit_intake previously independently reviewed AE; that is its old role, not a review of its own new FUI result. Root assigned the question and received provisional formulas but the supplied contribution record reports no root derivation or repair. This review concerns only FUI's new deduction.

## 2. FUI1–3: same source, record and two actual projections

The source is the full prescribed positive Gaussian w_R at the actual real radius. V is EX² for that source, not the supported variance. The observation retains the original infinite-volume spin marginal, independent Gaussian noises, bulk calibration ν=w_R/λ and deterministic observer I. It is not a free Ising model on the induced observed graph or a Gaussian replacement of the spin law.

The output covariance is Id+tK_I. Its target covariance for X_I is √t K_Iu_I, while for X it is √t Π_IKu. Subtracting the two coercive normal equations gives the coefficient b=(Id+tK_I)^(−1)d, where d=E[S_I X_o]. Thus
\[
D={\cal L}^{\rm full}-{\cal L}^{\rm in}
=\sqrt t\,b\cdot Z_I=t\,b\cdot S_I+\sqrt t\,b\cdot N_I
\]
is exactly the projection of X_o onto the same closed linear output span. This supplies ED²≤v=EX_o² without changing the source, target law or observer. All means vanish in the original zero-field experiment.

The physical coefficient vectors are deterministic functions of the model, R, I and t. In particular their signal and noise terms are independent; no random regression coefficient is factored from an expectation. At t=0 the linear output-target covariance and D vanish. If v=0, X_o is zero in L², its projection is zero, and covariance Cauchy–Schwarz gives d=0. These cases require no division by r_I.

## 3. FUI7–8: a genuine dimension-free covariance factorization

For every finite real vector a,
\[
|\langle a,d\rangle|^2
=|E[(a\cdot S_I)X_o]|^2
\le v\,\langle a,K_Ia\rangle.
\]
Since K_I is bounded by Id, this also proves that the coordinate functional a↦〈a,d〉 extends continuously to ℓ²(I), so d itself belongs to that Hilbert space.

Define a functional on the images of finite vectors under K_I^(1/2) by K_I^(1/2)a↦〈a,d〉. The preceding inequality makes it well-defined: if two vectors have the same image, their difference has zero K_I quadratic form and hence zero pairing with d. Its norm is at most √v. Extend it continuously to the closure of that range and apply the Riesz representation theorem there. This gives h with ||h||≤√v. The identity 〈K_I^(1/2)a,h〉=〈a,d〉 on finite vectors, then density, proves d=K_I^(1/2)h.

This construction remains valid when the range is not closed and K_I has a kernel. It does not apply an unbounded inverse to d, choose an eigenbasis of a nonexistent finite matrix, or replace a rank-one covariance bound by a dimension-dependent trace statement. Its norm bound is precisely the one used subsequently.

## 4. FUI9–10: physical subGaussian proxy at finite strength

The exact inherited AE/NQ signed-signal estimate is Ee^(z a·S_I)≤exp(z²||a||²/2) in the original law. Its finite-field proof uses entrywise DSS/FKG with absolute coefficients and then ||K||≤1, not a Loewner upper bound by K. The author's source use has that correct scope. Together with independent Gaussian noise, this bounds the MGF of D by the proxy t(t+1)||b||².

By FUI8 and spectral calculus,
\[
t(t+1)\|b\|^2
\le v\,t(t+1)\sup_{k\in[0,1]}\frac{k}{(1+tk)^2}.
\]
For t>0 the derivative of k/(1+tk)² has sign 1−tk. The maximum is therefore at k=1 for t≤1, and at k=1/t for t≥1. The displayed f(t) is consequently t/(1+t) in the first range and (t+1)/4 in the second. Both values are 1/2 at t=1. At t=0 the product is directly zero, consistently with the first branch.

The relaxed proxy A=v(1+t) is valid throughout and is at least v. Crucially the separate actual variance estimate ED²≤v is still available. The argument has not identified actual variance with the larger subGaussian proxy, or inferred a bound relative to the original covariance K rather than Id. The proxy can grow with t even if the actual variance does not; this alone is neither a lower bound nor a divergence statement for the true fourth moment.

## 5. FUI11–12 and FUI4: the tail integral and its constants

For v>0, Markov gives P(Y²>s)≤v/s. Chernoff applied to both signs of Y gives P(Y²>s)≤2exp(−s/(2A)). No assumption on an independent copy or on the symmetry of Y is needed. The two bounds prove FUI11.

Write q=A/v≥1 and H=4A log(eq). For the nonnegative variable Y², Tonelli gives
\[
EY^4=2\int_0^\infty s\,P(Y^2>s)\,ds.
\]
Below H use v/s; above H use the exponential bound. Direct integration then gives
\[
EY^4\le2vH+4\int_H^\infty s e^{-s/(2A)}ds
=8v^2q\log(eq)+8A(H+2A)e^{-H/(2A)}.
\]
I checked the exponential integral's factor: its antiderivative tail is 2A(H+2A)e^(−H/(2A)), and the outside factor is four.

The remaining term equals e^(−2)v²[32 log(eq)+16]. Since log(eq)≥1 and q≥1, it is at most (48/e²)v²q log(eq). Thus the coefficient is at most 8+48/e²<16, exactly as asserted. The use of v/s near s=0 creates no divergent integral because it is multiplied by s. If v=0 the separately handled zero variable makes the result exact.

Applying the lemma to the actual D with v=r_IV and q=1+t proves FUI4, including the numerical constant 16. This is an actual fourth moment at every fixed real R≥1, every deterministic finite or countable I and every finite strength. No Binder-collapse premise is required. It is not obtained by comparing fourth Taylor coefficients of two MGFs, which would not have justified the asserted variance-sensitive gain.

## 6. FUI5–6 and FUI13–15: the added joint budget

The budget parameters ε,η are nonnegative. Within the stated deterministic class r_I≤ε and r_I²ψ(t)≤η, FUI4 gives E|D/√V|⁴≤16η. NQ13 already gives a uniform fourth moment for the supported predictor divided by √V. The exact algebraic centered-square difference is
\[
2{\cal L}^{\rm in}D+D^2-E[2{\cal L}^{\rm in}D+D^2].
\]
It includes the covariance contribution to p_full−p_in; no unproved ordering or orthogonality of the two predictors is used.

Centering contracts L². Hölder bounds the first term by 2||L_in/√V||₄||D/√V||₄; the second by ||D/√V||₄². The latter is at most 4√η, and the former at most Cη^(1/4). Squaring their sum gives C(√η+η). Adding the old NQ18 supported-square error with the two-term squared norm bound proves precisely FUI6, after absorbing fixed factors into C_(ell*).

The new fourth-moment payment precedes the square replacement. Neither FUI3's L² contraction nor NQ's scalar explained-variance comparison is used as a substitute for it. Both predictors, their difference and the full raw even posterior are functions of the same actual observation. The source and V do not change between these steps.

The extra condition r_I²ψ(t)≤η is essential to the accepted statement. Since ψ(t)=(1+t)[1+log(1+t)] is increasing, a finite deterministic ceiling T_R allows the sufficient bound ε_R²ψ(T_R)→0. For ε_R=R^(−α) and T_R=R^(2α)/(log R)^(1+γ), the growing part is O((log R)^(−γ)) for α,γ>0; the remaining bounded-strength part also tends to zero. This checks FUI15's example without assigning any such rate to an arbitrary observer or to δ_R.

The complete observer has r_I=0 and D=0, so it belongs to every nonnegative-budget class at all finite strengths. Empty I has D=0 as well, though r_I=1 means it need not belong to a near-complete class. Zero strength is harmless regardless of the selected budget. No t=∞ observation is constructed.

## 7. FUI16: full-predictor cumulant on the budgeted class

NQ already bounds ||Q/ V||₂ by √2 and already pays the scalar full-target energy calibration over the larger near-complete all-strength class. These are correctly credited old results.

Let B=((L_full)²−p_full)/V. On FUI5 with ε_R,η_R→0, FUI6 gives ||B−Q/V||₂→0 uniformly. Hence ||B||₂ is uniformly bounded there, and
\[
\bigl|\|B\|_2^2-\|Q/V\|_2^2\bigr|
\le\|B-Q/V\|_2(\|B\|_2+\|Q/V\|_2)\to0.
\]
Subtract the old scalar approximation 2(p_full/V)². Since L_full is centered and has the fourth moment just paid, the difference equals κ₄(L_full)/V². This proves FUI16, including the absolute value and supremum.

The reasoning does not reverse that implication: a scalar posterior-energy comparison by itself would not have controlled the random square or the predictor fourth moment. This is not a proof that the output vector is jointly Gaussian, nor that raw even energy vanishes. The new cumulant conclusion retains the joint budget.

## 8. Countable observers, finite-field passage and exact scale family

At each fixed R, Σν<∞. Any ℓ² signal coefficient array has absolutely summable physical spin coefficients, with total at most ||a||₂√Σν. The signal sums therefore have their actual fixed-radius interpretation. Gaussian noise sums are L² series with deterministic ℓ² coefficients, not pairings with an assumed ℓ² white-noise sample.

The covariance argument is directly countable. One can define d through its bounded functional as above and apply the bounded resolvent Id+tK_I. Alternatively finite compressed operators converge strongly, their inverses are bounded by one, and the resolvent identity gives coefficient convergence at each fixed t. For an exhaustion J↑I, the supported targets X_J converge uniformly at fixed radius, so the omitted sources and their covariance vectors converge as well. There is no assumption that a finite approximating observer already supports the full target.

The signed-signal MGF was obtained in real finite fields through genuine finite free boxes, then by summable-source restoration. The present proof applies that existing bound to its deterministic coefficient vector; it does not introduce an unproved infinite posterior field. At fixed t the MGF and Gaussian estimates also control the moments of coefficient differences, so the required finite-moment limits are justified. The direct countable proof provides an alternative without any growing-dimensional trace bound.

The asymptotic step uses precisely NQ's prescribed SQ radii R=floor(n/16), original covariance and infrared hypotheses, and its same stipulated branch δ_R=−κ₄(X)/(2V²)→0. The normalization differs from the doubled RM convention and is explicitly kept separate. The all-real fixed-radius moment inequality does not enlarge the inherited conditional SQ convergence. No branch existence, new selection, uniform free-box rate or field scaling limit is inferred.

All suprema concern deterministic choices and deterministic expectations at finite t. They are not expectations of pathwise suprema, random/adaptive windows, observation-dependent coefficients or native query records. The proof keeps the full Gaussian source and original variance throughout.

## 9. Source reading, evidence and no enlarged claim

Before candidate access, the independent preparation freshly read NQ241, its complete review138, NC207 and UT296: 882 full LF. It additionally read AE1–155 and 218–273: 211 selected LF. The preparer's own prior complete/selected readings contribute 1309 disjoint retained LF, for 2402 distinct covered repository source LF. The thirteen exact objects include NC/AE/UT/WS complete reviews at their recorded retained identities; GW and SQ remain explicitly selected rather than fully read. No fresh source LF is claimed merely from copying those objects into this review.

The independently reopened official DSS v3 scope is its finite setup, Theorem1.1, Corollary1.3 and nearby caveats at returned L48–84, plus both short Corollary1.3 derivations at L263–286: 61 parse lines. It is not a new audit of the full induction, mixing applications, appendix or primary chain. The new candidate is read separately in full. I did not borrow the author's source reading counts.

The author records an exploratory inverse-covariance search and explicitly adopts no theorem from it. I read that scope record, but did not rerun the search or newly read those external papers. No inverse-M property, regression sign theorem, absence theorem or physical counterexample is a premise of this accepted proof. The needed covariance factorization is proved directly in FUI7–8.

My NQ/AE authorship and NC coauthorship do not establish the FUI proof. The genuinely new checks here are the covariance-Riesz construction, strength-dependent physical proxy, separate variance-sensitive tail integral and its budgeted random-square/cumulant consequence. All old signed-MGF, supported-predictor and scalar-energy mechanisms retain their original attribution.

Zero mathematical programs, simulations, enumerations, symbolic checks or received helpers were executed. One self-authored metadata-only script checks and copies the complete 19-file author packet and 24-file independent preparation, validates the four shared exact source strings, and freezes this review's evidence. One read-only attempt guessed an incorrect author-ledger filename; the actual author-ledger.md was then found and completely read. No old or author object was modified and no repository/remote mutation occurred.

**Final disposition: PASS, zero mandatory revisions, exactly one new FUI independent review and zero new ancestor votes.** Accept the explicit variance-sensitive fourth-moment estimate and its full-target random-square and cumulant consequences only with the stated joint missing-source/strength budget. The unrestricted all-strength UI statement, general BSC/allocation even payment, positive non-Gaussian amplitude and original conformal scaling-limit problem remain open.
