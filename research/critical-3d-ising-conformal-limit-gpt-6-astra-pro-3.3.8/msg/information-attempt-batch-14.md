# Ising 3.3.8 · batch 14 · information-response attempt

Status: complete author proof; final identity is recorded after the preserved checkpoint sections below. No independent review has yet been received. Assigned author: audit_scale. Parent accepted this direction but did not contribute to the concrete proof formation. The assigned nonauthor reviewer will receive the final complete main and source scope after freezing. This attempt owns only the present message, the companion read-only audit and work/information-response-batch-14.md. Sections 1–6 preserve the earlier saved proof checkpoint; section 7 records completion rather than silently rewriting that history.

## 1. Question and rejected replacements

The batch-13 relative-length and cooling-relative-information papers transferred an actual sufficient length condition but did not prove that the critical Ising relative score is integrable, or that its covariance has endpoints. The present question is whether an actual quantity after removal of Gaussian covariance deformation can be paid in the original Ising law. Another query-count approximation rate, a second formal sufficient condition, or a Gaussian defect-collapse assumption would not answer that question.

The freshly read peer results confirm the distinction. Unit 3.3.3 now pays its selected-moment interface on the stipulated natural corridor-collapse family, but the existence / native control of that family is separate. Full Gaussian observations have positive prediction energy even on a fresh reference near Gaussianity. Unit 3.3.10 instead provides an exact two-source deletion representation of the actual fourth cumulant, with a source-hit / collision remainder, and fixed finite-bond derivatives whose extensive absolute sum is too large. The latter is a useful concrete quantity for a new information comparison.

## 2. Candidate theorem and normalization

Let X = (X_1,...,X_m) be genuine jointly sampled zero-field Ising linear sources, dominated coefficientwise by one nonnegative summable source Y_h. Let H = E Y_h^2 <= H_0 and

    Delta_h = 3 H^2 − E Y_h^4 = −kappa_4(Y_h).

This is an absolute fourth-cumulant defect. No normalization by H is implicit. For a positive scalar source of variance one the normalized defect is delta = (3 − E X^4)/2, so Delta = 2 delta. Write C = E XX^T, let D be any fixed positive definite Gaussian noise covariance, and Sigma = C + D. C may be singular. Let p be the actual law density of X + G_D and gamma the centered Gaussian of covariance Sigma.

The proposed new result is that both D_KL(p || gamma) and D_KL(gamma || p) are bounded by a constant times Delta_h^2. As Delta_h tends to zero at fixed m, H_0 and noise bounds, both have leading term

    (1/48) || (Sigma^(−1/2))^(tensor 4) kappa_4(X) ||_F^2

with a uniform O(Delta_h^(5/2)) remainder. A positive scalar anchor supplies a lower bound c Delta_h^2 when its variance is bounded away from zero. These are finite-scale information statements for the true measure. They neither impose nor prove Delta_h -> 0 on the original critical family.

## 3. Formed proof: local expansion must be separated from the global integral

The proof uses the owned batch-12 joint transform theorem. Positive-source Lee–Yang gives the one-dimensional paired-zero cumulant estimate. Signed diagonal interpolation at equally spaced points has coefficient sum at most 12^d; real mixed polarization adds at most 3^d and splitting complex sources adds at most 2^d. Thus the mixed 2n-cumulant estimate has only the exponential factor 72^(2n), and the logarithmic series has radius controlled by 72^2 |z|_1^2 sqrt(Delta_h/12) < 1. It does not assert a Lee–Yang zero theorem for signed sources.

Subtracting the exact fourth-cumulant polynomial from that convergent log transform leaves an order Delta_h^(3/2) sixth-order remainder. Fourier inversion with contour shift eta = Sigma^(−1)y has exact matched Gaussian exponent. The low-frequency window |u| <= Delta_h^(−1/8) lies inside the paid log radius, while the fixed positive noise gives a superpolynomial high-frequency tail even on an arbitrarily large fixed logarithmic spatial window |y|^2 <= K log(e/Delta_h).

On that window the actual density ratio is 1 + P_4(y) plus a remainder bounded by Delta_h^(3/2) times a fixed polynomial, where P_4 is the fourth Hermite polynomial contracted with the true cumulant tensor. This is deliberately a local statement. It is not global chi-square integrability, and it is not sufficient on its own to integrate KL.

For global KL tails, the separate ingredients are an upper bound on p by the maximum noise density and the Jensen lower bound

    p(y) >= gamma_D(y) exp(−tr(D^(−1) C)/2).

Together with uniformly bounded Sigma these give |log(p/gamma)| <= C(1 + |y|^2) everywhere. True source sub-Gaussian tails then bound the tails of the nonnegative forward and reverse KL integrands by an exponentially small function of the window radius. K is chosen sufficiently large before taking Delta_h small. No global relative density expansion or global chi-square estimate is assumed. Hermite orthogonality then gives the precise factor 1/48, and the cross term between the quartic contribution and the sixth-order remainder has order Delta_h^(5/2).

The scalar converse uses a bounded cosine statistic at a fixed frequency below the genuine positive-source Lee–Yang zeros and Pinsker's inequality. For variance-one X with added variance v, the proposed explicit lower constant is exp(−1)/(1152(1+v)^4) times delta^2. This check will be recomputed in the complete main.

## 4. Actual source-history consequence to be retained separately

For the owned Gaussian normalization at N = 1/a, let A_N^2 be the variance of sum exp(−|x/N|^2) sigma_x, and X_N this sum divided by A_N. Then Var X_N = 1 exactly. A fixed positive multiple of the same Gaussian pays SP's positive bump moment hypothesis in this normalization. Here b_a = A_N^(−1) and q_a = A_N/N^3. The owned susceptibility comparison and infrared upper bound imply q_a^2 <= C/N on all sufficiently large real N; no fixed scaling exponent is selected.

SP21 gives, in the same original Ising law and genuine two-source terminal-history measure,

    3 − E X_N^4 = 3 L_N + epsilon_N,
    L_N = E_nu[1 − Var_(deleted graph) X_N] in [0,1],
    0 <= epsilon_N <= C(q_a^2 + a^3).

The planned consequence is c_v L_N^2 <= D_KL(p_(N,v) || gamma_(1+v)) <= C_v(L_N + q_a^2 + a^3)^2. The q_a^2 and a^3 terms will be displayed before the own-normalization specialization O(N^(−1)). No history is replaced by a prescribed graph, no deleted law is called an original-spin conditional law, and no lower bound or convergence of L_N is assumed.

## 5. Additional physical-scale response under consideration

For a locally differentiable source vector X_t with V_t = dot X_t dominated by the same kind of positive envelope, the exact relative entropy derivative cancels the matched Gaussian covariance score only after using the equality of second moments. A promising stronger formulation subtracts the linear Gaussian regression from the actual posterior E[V | X+G_D]. Its inner product with the spatial relative score gives the entropy derivative. Both factors vanish for a jointly Gaussian source / velocity pair, unlike ordinary prediction energy.

The complete proof must pay the same central / tail split for these posterior numerators, preserve dot C in any tensor leading derivative, and avoid differentiating the logarithmic cutoff or Delta_h. At this checkpoint this response theorem is not yet a frozen claim. Even an O(Delta_h^2) entropy drift bound would not prove integrable physical-scale length when the original defect stays nonzero; the original scale convergence input remains unpaid.

## 6. Checks still required before freezing

1. Complete GT main reading and finalize the exact source scope, including which SP ancestors and designated review files were newly read versus explicitly adopted.
2. Write a complete central density proof with fixed arbitrary positive noise, explicit signed polarization growth and a uniform logarithmic-window constant.
3. Recompute the global forward / reverse KL tail domination, quartic Hermite norm and cosine lower constant. Handle Delta_h = 0 and the nonsmall-defect region separately; no invertibility premise on C.
4. Decide the strongest correct physical-response statement and include a proof only if its global weighted control is paid.
5. Freeze the complete main with bytes / LF / SHA256 and send it to the parent's assigned nonauthor reviewer. Author acceptance will follow actual complete review reading.

The original non-Gaussian all-real-mesh conformal-limit conjunction remains OPEN. This attempt is intended to isolate and quantitatively identify genuine non-Gaussian information in the original measure, not to promote a finite-scale estimate to a solved field limit.

## 7. Completed proof and author checks before freeze

The complete [main](../work/information-response-batch-14.md) is now written, with NI1–NI66. It pays the checkpoint's proposed KL theorem and the physical-response branch; no unsupported candidate from section 5 has been left as a proved assertion without a proof. The author read the complete final body and rechecked the following points analytically.

1. NI14–NI23 preserve all signed polarization factors, the radius xi < 1, the sixth-order log remainder and the actual velocity insertions. The derivative acts on true source cumulants, not on a chosen envelope or its defect.
2. NI25–NI29 separately prove global weighted KL tails from the Jensen lower density and the uniform quadratic logarithmic bound. NI30–NI36 give central density and derivative expansions on an arbitrarily large fixed logarithmic window. Fixed positive noise pays the Fourier tail uniformly there. No global chi-square premise is used.
3. NI37–NI38 produce the factor 1/48 with the fully ordered symmetric tensor contraction. The first possible error is the quartic / remainder cross term of order Delta_h^(5/2). Both KL directions share this leading value, but only the forward derivative is subsequently asserted and independently proved.
4. NI39–NI44 use the actual joint transform with one target insertion. The common posterior denominator is p. The outer posterior regression energy is paid by conditional Jensen in the original law, while the central denominator is paid only where p >= gamma/2. The matrix identity retains D^(−1) C Sigma^(−1), with no assumption that C commutes with D or that C is invertible.
5. NI45–NI50 explicitly retain the moving Gaussian covariance score. It cancels in the forward entropy derivative only by exact matching of second moments. The leading derivative NI13 still contains the inverse-covariance derivative term. All spatial splits and contour shifts are fixed at the time being estimated, and neither a cutoff nor Delta_h is differentiated.
6. The scalar cosine / Pinsker lower bound is actually stronger than the initial checkpoint anticipated: after undoing variance normalization its constant has denominator (H_Y+v)^4, so it needs no lower bound on the positive source variance. If the envelope is unobserved, the lower bound only uses the defect of the actual positive observed coordinate. This distinction is retained.
7. The source-history consequence adopts the complete SP theorem and designated review, both newly fully read. M0 is paid by the same original Gaussian source times exp(12). Its error remains C(q_a^2+a^3) before the original A_N normalization gives q_a^2 <= C/N. HC11 is the actual variance / susceptibility comparison; the author corrected an ambiguous batch/label reference before freezing.
8. The finite Schwartz statement is restricted to all real t >= log 2, exactly the N >= 2 range of JI31. The initial draft's shorter wording “every real t” was qualified before review so it does not silently assert a global small-N constant.
9. NI64–NI66 are a new two-dimensional version of the prior product-Ising calibration: both directions of relative entropy are exactly constant under the rotation while the fourth moment oscillates. It is an exact J=0 method-range certificate, not an original critical-cubic counterexample. It shows why the new signed scalar entropy control cannot itself settle joint Cauchy convergence.

The completed audit now records full QAC / ACM / FFB / TPG / SP / PV / GT main reading and full SP review reading. Separate SP ancestor papers and their primary sources were not freshly fully read in this batch; they are explicitly adopted through SP and its designated review. The author did not borrow unproved native response, stress or corridor hypotheses from the other newly read manuscripts.

No numerical check, simulation or old checker was run. Local metadata checks below concern bytes, equation labels and hashes only. The author will now freeze and send the full main to audit_base, as assigned by root. Root's receipt or integration reading is not an independent review vote.

## 8. Author freeze and assigned review

- Frozen main: work/information-response-batch-14.md, **39,008 bytes / 981 LF / 0 CR**, SHA256 **1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72**.
- Its displayed equation tags are exactly NI1–NI66, in order, with no duplicates or omissions.
- Completed read-only audit: **15,702 bytes / 93 LF / 0 CR**, SHA256 **828f12e85001bde8f3dbd1fcc9c703c87f4295e86114ba6af5fc2299aa776332**.
- The full main was read by the author before freezing. The final two local qualifications were the HC8–HC11 locator and the t >= log 2 range; they changed no estimate or coefficient.
- Root assigned **audit_base** as the complete nonauthor reviewer. This reader did not participate in the manuscript's formation. Its review, any requested amendment and the subsequent complete author readback remain pending at this freeze.
