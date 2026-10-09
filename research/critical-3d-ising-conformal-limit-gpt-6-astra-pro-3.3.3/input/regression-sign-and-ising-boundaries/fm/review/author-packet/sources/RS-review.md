# Complete nonauthor review of RS: regression signs and relative signed moments

Ising 3.3.3; reviewer /root/foundation_audit; 2026-10-09 UTC. **Verdict: PASS. Mandatory mathematical corrections: 0. Mandatory law, normalization, limit, attribution or scope corrections: 0.** This review covers every RS1–8 and all unnumbered statements in the 113-LF frozen checkpoint. It accepts the conditional implication and finite signed calibration at their stated scopes; it does not establish the unpaid RS3 or an unrestricted original-model posterior theorem.

## 1. Object, order of exposure and independence

The author is /root/new_unit_intake. The reviewed `regression-sign-and-relative-mgf-checkpoint.md` has 12645 B / 113 LF / 0 CR, SHA256 `47b544367eec2027d9d4d747f214834852b6f8429385c3379e08ca01a6e363ff`, Git blob `a8c0f2ec4ebd82efe02dba04a694507cf746b510`. Its author freeze SHA256 is `4d86f4f94cdccb71c06429b7aafa39d8267a18c7ac1622af379525474c8d2bf0`. All 23 objects are independently identity-checked and preserved exactly under `author-packet/`; no author text or executable was changed or executed.

Root supplied the question, scope coordination and final handoff, not an RS proof or repair. Before receiving RS I independently investigated the inverse-M question, first freezing an eight-object source preparation, then sealing the 24-object `zero-field-inverse-covariance-followup/` boundary note. The latter freeze is `668ddfbb8e8d9494035170cd096f8452352578e8507ff6726f29faa0c45a8b1c`; it includes the unchanged preparation freeze `c17edc814d8ae8f9b5d421bd062e6650b089a26342c2fe253321613b58165606`. Both seals precede my first RS proof access. I had not received NI's candidate, formulas, examples or proofs before sealing them. Root's advance RS message was scheduling and scope information only.

My sealed small-dimensional analysis proves inverse-M for at most four actual zero-field MTP2 spins and a correspondingly restricted noisy-OLS corollary. It neither proves RS3 nor supplies the new RS two-spin signed construction; it is not used as a premise below and receives no independent review here. Some covariance algebra is naturally related. This disclosed parallel exploration does not mean I contributed to NI's RS argument. I supplied no repair before or during this review. My older AE/NQ/BW authorship, NC coauthorship, and FUI/SX reviewer roles remain separate and add zero ancestor votes. This packet supplies exactly one review of RS.

## 2. The original experiment and existing frontiers: RS1

I checked the unchanged original calibration against NQ1–5 and FUI1–3: \(X=\sum w_R\sigma\), \(V=EX^2\), \(q=w_R/\lambda\), \(S=\sqrt q\,\sigma\), and \(Z_I=\sqrt tS_I+N_I\). In particular \(I\) is a deterministic observation set in the full free critical state, not an induced Ising graph. The positive omitted target is the complement of that same fixed \(I\). Linearity of one Hilbert projection gives \(D=L^{\rm full}-L^{\rm in}=P_{\rm lin}X_o\), and projection contraction gives \(ED^2\le EX_o^2=r_IV\). No fourth-moment contraction follows from this step alone.

The FUI and BW bounds quoted in §1 have the correct factor 16 and cost functions. FWQ's independent finite-window theorem has the same row-budget form, which I checked from its full main and complete existing review. Its historical candidate line is not an absence of later review: the canonical file retains its original text and separately links that review. The RS statement that these spatial estimates do not pay the merely near-complete arbitrary-observer class is correct. Fixed-radius moment inequalities need no deficit assumption; composition with NQ does retain its stipulated original SQ branch. Existence of that branch is not asserted.

## 3. Actual monotonicity versus linear regression: RS2

For finitely many outputs, the conditional spin likelihood is proportional to
\[
 \exp\left\{\sum_{i\in I}\sqrt{tq_i}z_i\sigma_i
             -\tfrac12t\sum_{i\in I}q_i\sigma_i^2\right\}.
\]
The second term is spin-independent. Differentiating the finite model conditional expectation of \(Y=\sum c_x\sigma_x\) therefore yields exactly the covariance sum in RS2. FKG applies to ferromagnetic couplings with arbitrary real fields, including mixed-sign fields; every term is nonnegative when \(c_x\ge0\). Fixed finite likelihood reweighting passes through the free-state finite-marginal limit, so the claimed actual-law monotonicity survives at that scope. Complete summable positive targets may subsequently be restored, but no infinite random-field specification is needed.

This nonlinear coordinate monotonicity does not itself give the sign of a least-squares coefficient. Residualizing one output against the remaining outputs introduces subtraction. The resulting variable is not known to be increasing, so association does not supply the needed covariance sign. RS correctly records this as a failure of that argument, not a negative-coefficient example in the cubic state.

## 4. Matrix implication and its precise converse: RS3–4

RS3 explicitly assumes that every finite marginal covariance of the actual state has an inverse with nonpositive off-diagonal entries. The marginal qualifier is essential. A binary ferromagnetic interaction matrix does not supply this covariance-precision assertion. The checkerboard lower bound assures nonsingularity but no off-diagonal sign.

For a chosen finite observation/target union, a fictitious Gaussian vector with covariance \(G\) is a legitimate device for calculating joint covariances. Its augmented quadratic density with \(Z=A\sigma+N\) has exactly the RS4 precision. Each row of \(A\) has at most one nonzero, nonnegative entry, so \(A^{\mathsf T}A\) is diagonal and both off-diagonal cross blocks are nonpositive. The precision is positive definite because it is the joint precision of a nonsingular Gaussian latent vector and independent nonsingular Gaussian noises.

I reconstructed the required M-matrix facts rather than assuming a probabilistic analogue. For a symmetric positive definite matrix \(J\) with nonpositive off-diagonal entries choose \(s\ge\max_iJ_{ii}\). Then \(B=sI-J\ge0\), and its Perron eigenvalue is \(s-\lambda_{\min}(J)<s\). Hence \(J^{-1}=s^{-1}\sum_{n\ge0}(B/s)^n\ge0\) entrywise. The same holds for principal blocks. In a Schur complement, the product of the two nonpositive rectangular blocks and the nonnegative inverse middle block is entrywise nonnegative. Subtracting it preserves nonpositive off-diagonals, and positive definiteness follows from minimizing the original quadratic form. Thus marginal precisions retain the sign.

For the joint marginal of one target spin and the outputs, the block normal equations give the coefficient row \(-J_{00}^{-1}J_{0,-0}\ge0\). Least-squares coefficients use only the covariance, so the result holds for the actual Ising/noise variables despite the auxiliary Gaussian calculation. Summing with nonnegative target weights preserves the sign. Targets at observed sites are included by retaining that latent coordinate and its noisy observation; independent noise keeps the joint covariance nonsingular. Zero-rate independent-noise rows have zero coefficients and can be discarded. At \(t=0\) every projection is zero.

For the converse, with target \(j\) and all other sites observed, rescale each output by its strictly positive factor \(\sqrt{tq_i}\). The covariance is \(G_{-j,-j}+\operatorname{diag}((tq_i)^{-1})\), and the cross vector is \(G_{-j,j}\). Its coefficient vector converges to \(G_{-j,-j}^{-1}G_{-j,j}\) as \(t\to\infty\). Nonnegativity at every finite strength passes to this finite-dimensional limit; block inversion gives the required precision signs. This is a coefficient-limit argument, not a theorem about an observation at infinite strength. It concerns all finite targets/sites and strengths; it does not assert that RS3 is necessary for the single particular Gaussian omitted source.

## 5. The conditional positive-source fourth moment and completion: RS5

Under the explicitly retained RS3, the finite-observer projection of any finite nonnegative target has nonnegative output coefficients. Its signal coefficients \(a_i\) in \(D=a\cdot\sigma+c\cdot N\) are therefore nonnegative. The original zero-field Lebowitz four-label inequality, including repeated labels, gives
\[
 \kappa_4(a\cdot\sigma)=\sum_{i,j,k,l}a_i a_j a_k a_l
              \kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\le0.
\]
The Gaussian term is independent of the signal, so its fourth cumulant and all mixed cumulants vanish. The true variance is the sum of the two variances. Consequently \(ED^4\le3(ED^2)^2\le3(EX_o^2)^2\), with the exact constant in RS5. This does not use a signed own-variance MGF and does not claim a general projection is an \(L^4\) contraction. Repeated spin labels remain inside the actual moment expansion; no distinct-source restriction is introduced.

The full fixed-\(R\) Gaussian source has a deterministic summable tail. For a fixed finite observer, finite nonnegative truncations of \(X_o\) converge uniformly over spins. Their covariance vectors and the finite regression coefficients therefore converge. The spin part has finite support and the Gaussian part has finitely many deterministic coefficients, so this convergence passes the fourth moments as well as second moments. Equivalently an almost-sure subsequence and Fatou would suffice for the upper bound. The actual target variance converges to \(EX_o^2\).

For countable deterministic \(I\), fix its final completed target \(X_o=\sum_{I^c}w_R\sigma\) once and for all. Let \(I_n\uparrow I\) and project that fixed target onto the finite output spans. Nested orthogonal projections converge in \(L^2\) to the projection on their closed union. Each finite projection satisfies the same fourth-moment bound \(3(EX_o^2)^2\); an almost-sure subsequence and Fatou prove it for \(D\). There is no redefinition of \(X_o\) as the complement of \(I_n\), no inverse of an infinite covariance, and no hidden target change. The covariance-sign hypothesis is needed only for finite marginals throughout this passage.

Zero omitted variance gives \(D=0\). Empty observation set and zero strength likewise give zero projection. The limits construct each fixed-\((R,I,t)\) variable first. Uniform finite-strength estimates then allow suprema of deterministic expectations, not an expectation of a pathwise supremum or an adaptive observer.

## 6. Centered-square constants and the conditional SQ consequence: RS6

Put \(L=L^{\rm in}\) and write the square difference as the centered version of \(2LD+D^2\). Centering is an \(L^2\) contraction and \((2LD+D^2)^2\le8L^2D^2+2D^4\). The inherited supported predictor proxy is at most \(\ell_*V\); Chernoff integration gives \(EL^4\le16\ell_*^2V^2\). Applying Hölder and RS5 yields
\[
 \frac{\operatorname{Var}(2LD+D^2)}{V^2}
 \le 8\sqrt{16\ell_*^2\,3r_I^2}+6r_I^2
 =32\sqrt3\,\ell_*r_I+6r_I^2.
\]
This independently checks every factor in RS6. Combining with NQ18 by the two-term squared-norm inequality gives exactly \(2a_R(\epsilon_R)+64\sqrt3\,\ell_*\epsilon_R+12\epsilon_R^2\). The target and \(V\) remain full, both predictors use the same actual record, and the scalar explained variances are their true second moments. No claim that these random squares have vanishing energy is inferred.

NQ18 converges only on the same previously stipulated SQ list and deficit-collapse branch. Adding RS3 would produce the displayed broader all-finite-strength approximation there. The manuscript does not treat RS3 as proved, select a new SQ branch, assert branch existence, or turn this conditional theorem into a paid cubic conclusion. These are material limits of the accepted statement.

## 7. The exact two-spin signed calculation: RS7–8

For \(g=\tanh J=1/2\), each disagreeing two-spin configuration has probability \((1-g)/4=1/8\). Thus \(Y=\sigma_1-\sigma_2\) is \(2,-2,0\) with probabilities \(1/8,1/8,3/4\). Direct substitution gives \(EY^2=1\), \(EY^4=4\), and \(\kappa_4(Y)=4-3=1\). Inverting the \(2\times2\) covariance gives exactly the RS7 matrix, whose off-diagonals are negative. This is a genuine finite zero-field ferromagnet with a single finite positive coupling.

The own-variance Gaussian MGF bound fails near zero: the coefficients through order two coincide, whereas the fourth coefficients are \(4/24=1/6\) and \(3/24=1/8\). The remainder is analytic for this bounded symmetric variable, so the strict fourth-order difference implies actual failure for sufficiently small nonzero real arguments. This is stronger evidence than merely observing that a proof cannot apply, but its target is signed.

For the actual noisy observation \(Z=\sqrt s\,\sigma+N\), its covariance is \(I+sG\). The antisymmetric eigenvector has \(G\)-eigenvalue \(1-g\), while \(\operatorname{Cov}(Z,Y)=\sqrt s(1-g)(1,-1)^{\mathsf T}\). Solving these exact normal equations yields the displayed \(c_s\) and \(k_s=\sqrt s\,c_s\). Therefore \(L_s=k_sY+c_s(N_1-N_2)\), and signal/noise independence gives \(\kappa_4(L_s)=k_s^4\kappa_4(Y)>0\) for every finite \(s>0\). No altered spin law, dependent artificial noise or Gaussian replacement appears in this calculation.

For equal positive weights \(w\) on this finite graph, \(\lambda=w(1+g)\), \(q=1/(1+g)\) and \(s=tq\), so the calibration assertion is correct. Scaling the signed target to \(wY\) multiplies the fourth cumulant by \(w^4\); its coefficient envelope satisfies \(|b_i|\le w\). It is still not the positive omitted target in RS5.

For general \(g\in(0,1)\), the same probabilities give \(EY^2=2(1-g)\), \(EY^4=8(1-g)\) and \(EY^4/(EY^2)^2=2/(1-g)\). Letting \(J\to\infty\) disproves a coupling-independent signed fourth-moment constant over all such finite models. It does not disprove a constant at the fixed homogeneous cubic coupling, an assertion about actual cubic marginals, a Gaussian-source average, or RS5. The manuscript retains each of these boundaries. It makes no false claim that the signed example refutes inverse-M; its covariance itself has inverse-M.

## 8. Sources, provenance and actual review scope

Fresh full readings in this review are RS113, FUI186, BW211, NQ241, NQ's complete review138, FWQ258, its complete review137, and the bounded FWQ intake76; the candidate is counted separately from old-source reading. The source prose total is 1247 LF. FUI and BW complete reviews remain retained exact readings from their prior tasks (127 and 100 LF), not new ancestor audits. FUI's final section was reread separately to avoid relying on a truncated combined tool display. All author ledgers, source-map entries, primary-query arguments and freeze entries were read as administrative evidence, separate from mathematical prose counts.

My already frozen independent primary intake retains its selected AOS1478, Wermuth–Marchetti, and Lauritzen–Uhler–Zwiernik v1/v3 reading with exact parsed-response receipts. I did not reopen those papers in this RS review or inherit NI's claimed reading as my own. The v1 cycle proof is a limited old conditional-mean mechanism; neither its general MTP2 warning nor a failed search supplies a zero-field cubic counterexample. The inspected v3 and hollow-tree ranges also cannot be promoted to an arbitrary-dimensional theorem. My frozen note's scope table records the precise retained ranges and distinguishes receipts from exact publisher PDF bytes.

The author query ledger contains 16 queries, 9 opens and 5 finds, with the first entry explicitly marked as recovered from a visible summary. It is an argument/scope ledger, not archived primary full text or proof that all results were obtained. I counted its documented operations and verified this limitation; I cannot independently replay the author's historical session. Its failed opens and limited page ranges are honestly identified. No new primary theorem paying RS3 is used.

The FWQ/BW same-mechanism comparison is confirmed from the actual bodies, without a priority or copying judgment. The author package's three `FWQ*-freeze` aliases bind the same intake freeze; their exact members are correctly `sources/FWQ.md`, `sources/FWQ-review.md` and `intake.md`. They are not represented as three independent native author freezes. Their equality is harmless and is recorded in the identity evidence. The canonical FWQ files carry only the disclosed navigation addition; their current raw/canonical distinction is retained from the bound intake, not attributed to a fresh remote acquisition by this reviewer.

## 9. Execution and disposition

No mathematical program, enumeration, symbolic calculation, scan or received helper was executed. All matrix, limit, moment and finite-model checks above are analytic. A self-written `uv run --no-project python` metadata command copies immutable bytes, validates source/freeze members, serializes exact reading/evidence identities and seals this new review packet. It does not run the author's `prepare_and_freeze.py`. The first attempted read of a nonexistent `review-request.md` produced only a file-not-found result; root's complete handoff supplies the requested review scope, and no replacement author file is needed.

The author packet, independent preparation and sealed small-marginal packet remain byte-identical; no repository, remote or peer unit was touched. There were no mandatory or optional author text changes. **Final PASS at the explicitly conditional scope: RS1–8 and all prose are accepted, RS3 remains unpaid, and neither arbitrary-window positive-source UI nor the original non-Gaussian conformal limit has been established.**
