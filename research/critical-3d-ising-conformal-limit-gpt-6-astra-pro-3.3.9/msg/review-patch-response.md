# Independent review of the patch response

**Unit:** Ising 3.3.9. **Batch:** 08. **Reviewer:** multi_terminal. **Date:** 2026-10-09 UTC.

**Verdict: PASS after two explicit domain clarifications.** The reviewer did not participate in developing this manuscript's theorem or proof. The entire frozen PR1–PR36 text and its handoff were read after root assigned the nonauthor review. The reviewer reconstructed the finite FK response, scalar coloring, stop-loss kernel, magnetic comparison and the closed growing window. No mathematical correction was required.

## Reviewed identity and final revision

The reviewed manuscript is [patch-response.md](../work/patch-response.md).

Initial author freeze, fully read:

- 24,905 bytes, 468 LF.
- SHA-256 `4846f5f23dcf5d34ec5da68ad7d14108c18b1493a13223a8617e96331a7d6e98`.
- Git blob `0e16e25e81f3d8ce3ecea33e849abac67d44553a`.

The reviewer requested two small domain completions: the bound \(d\) in PR3 must be an integer at least one, though the actual vertex degree can be zero; the logarithmic window uses \(0<\epsilon\le1/2\), while \(d=0\) is handled directly by equality of the coupled scalar laws. The author made those changes.

Final reviewed freeze:

- **25,246 bytes, 469 LF.**
- **SHA-256** `04931517ac0942bf72c546b697ddd271b47c94d2f12bef4fe35e73dbc4f05092`.
- **Git blob** `77f182683e43546178187daae5b21caaa465d9c6`.

The revised paragraphs were read. Reversing exactly the two wording replacements and the added zero-loss paragraph reproduced the initial SHA-256 exactly. This establishes that the complete reviewed mathematical body is unchanged. The reviewer did not edit the author manuscript.

## 1. Actual finite source-star input

The complete Defect [collective-response-transfer.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-defect/work/collective-response-transfer.md), blob `f6de60cf919603ecba5d9536c538a88cbf82f4fc`, was read directly for the adopted endpoint-star theorem. Its source-domain and attribution match PR3.

The finite normalization can be verified without its unrelated critical estimates. Remove the star edges of \(x\), keeping an exterior FK configuration. Give its clusters independent fair colors and sum the added center spin. The exterior-dependent partition multiplier is \(\prod_C\cosh(\beta m_C)\); the remaining edge-normalization factor depends on the star degree but not on that exterior configuration and cancels. The conditional correlation of the center with the cluster containing \(y\) is \(\tanh(\beta m_{C_y})\).

The exterior law is a marginal of the actual positively associated FK law. Both this conditional connection probability and the score \(\sum_Cm_C\tanh(\beta m_C)\) increase when an exterior edge merges clusters. Their covariance in the differentiated expectation is therefore nonnegative. The logarithmic direct derivative is \(2m/\sinh(2\beta m)\), minimized at the degree bound. This proves PR3 with \(d\ge1\), including an actual degree-zero vertex by the undivided zero identity.

For PR4, the inequality is applied separately to every ordered source pair before summing. Every endpoint star lies in the source-window edge set. Nonnegative derivatives permit this comparison without an edge multiplicity factor. Repeated pairs \(x=y\) have constant correlation one and exactly account for the subtraction \(B=\sum w_x^2\).

For PR5, writing \(g(\beta)=v(\beta)-B\), PR4 gives \(g'\ge c_6g\), while \((\log\tanh(6\beta))'=c_6\). Thus \(g/\tanh(6\beta)\) is increasing, proving the stated upper bound on the cooled variance. At zero all source spins are isolated. The inequality supplies a lower certificate for the loss under cooling, not an upper estimate on that loss.

The reviewer checked the F14 interface in [field-screening.md](../work/field-screening.md), including its binary conditioning identity and the previously qualified DSS source. Its Taylor use in PR6 is legitimate: equality holds at zero field, the functions are even analytic there, and the coefficient comparison retains all repeated labels. There is also an independent direct check of the same-source result using only the already adopted GHS input. Positive pinning at \(y\) gives
\[
 E^+M=F_y,\quad E^+M^2=v,\quad
 \kappa_3^+(M)=-D_y+2F_y^3\le0.
\]
Since \(D=\sum_yw_yD_y\), this proves
\[
 D\ge2\sum_yw_yF_y^3.
\]
Jensen with the weights \(w_y/W\) proves the final inequality in PR6. No extension of a distinct-four-mark identity is needed for this contraction.

FT21 gives the variance fraction in the actual restricted-source patch, and the fixed-window row upper bound is applicable there. Combining \(v\asymp N^3\chi_n\), \(W\le C N^3\), and \(\sup F\le C\chi_n\) gives both bounds in PR9. Its value is \(\asymp\chi_n/N^3\) under either stated variance denominator. The manuscript correctly confines its \(O(N^{-1})\) ceiling to that certificate.

## 2. Martingale and fourth stop-loss mass

The reviewer read the actual BS23a–BS23h section and the newly used FT7. The source-increase extension in PR12 is sound. In each larger cluster the sum of smaller source masses is at most its larger mass \(A\). Choosing small color \(i\) with probability \(a_i/A\) and an independent fair color for the leftover fraction preserves the independent fair larger-cluster marginal. Its conditional expected contribution is exactly the smaller source sum. Distinct larger clusters use disjoint small colors and independent choices. This proves \(E[U\mid Z]=Z\), with no assertion of a joint martingale for different test functions.

The stop-loss function \(c(x)\) is nonnegative by conditional Jensen and even by symmetry of both scalar laws. The exact integration constants are
\[
 \int c=d/2,\qquad
 \int x^2c=(EU^4-EZ^4)/12.
\]
FT7 gives \(EU^4-EZ^4\le3(1-q^2)\), hence the new second spatial moment bound \(d(1+q)/4\). This use of FT is at a common variance denominator. Separately normalizing \(Z\) before taking that raw fourth difference would be a different calculation.

For \(x>0\), the positive-source Gaussian proxy bounds
\[
 c(x)\le E(U-x)_+
 \le\int_x^\infty e^{-u^2/2}\,du
 \le x^{-1}e^{-x^2/2}.
\]
Evenness gives PR14 on the other half-line. Applying the elementary second-derivative stop-loss identity to the entire exponential, with the constant and linear terms canceled by equal total mass and zero means, gives PR15 with the exact factor \(z^2\).

For the inner integrals in PR17, the nonnegative power series prove monotonicity of
\((\cosh(tx)-1)/x^2\) and \(\sinh(tx)/x\). The tail integrals use \(1/x\le1/A\) for \(J_0\), cancellation of that \(1/x\) for \(J_1\), and one power \(x\) for \(J_2\). Integration by parts gives
\[
 \int_A^\infty x e^{-x^2/2+tx}\,dx
 =E_A(t)+t\int_A^\infty e^{-x^2/2+tx}\,dx
 \le\frac{A E_A(t)}{A-t}.
\]
The factors \(2/[A(A-t)]\), \(2/(A-t)\), and \(2A/(A-t)\) in PR17 are therefore correct. No bound has been differentiated to infer a derivative bound.

The complex own-variance correction in PR20 integrates over the scale parameter \(a\). The factor \(\int_{\sqrt q}^1 a\,da=d/2\) is correct. The bound \(|\cosh z|\le\cosh(\operatorname{Re}z)\) and the already established even Gaussian moment bound preserve \(|\operatorname{Re}z|\) in the exponent.

## 3. Actual real response and its normalization

PR25 follows from Jensen for the convex function \(r\mapsto\cosh(t\sqrt r)\), whose series has nonnegative powers. Thus \(L_U\ge\cosh t\) and \(L_Z\ge\cosh(\sqrt q\,t)\), without a hypothesis about a limiting distribution.

The common-denominator magnetization order follows from ordinary positive-field GKS. If the source also changes, first increase the couplings at fixed smaller field and observable, then increase the nonnegative field and the observable weights. This justifies \(m_U-m_Z\ge0\) in the actual tilted spin laws. The proof does not claim a sign for \(s_U-s_Z\).

Writing \(F=L_U-L_Z\), the exact response difference is
\[
 m_U-m_Z=\frac{F'-m_ZF}{L_U}.
\]
The nonnegative \(F,F'\), \(m_Z\ge0\), and the proved magnetization order give the stated bound by \(F'/L_U\). Similarly,
\[
 |s_U-s_Z|
 \le \frac{F''+(1+t^2)F+2tF'}{L_U}.
\]
Expanding \(F=t^2J\) produces the coefficients
\[
 (2+5t^2+t^4)B_0+(4t+2t^3)B_1+t^2B_2
\]
in PR22, including the \(5t^2\) term.

For the own-variance correction, \(p_Z(t)=p_Y(\sqrt q\,t)\). Integrating \(0\le m_Y\le t\) proves the pressure correction, and integrating \(0\le s_Y\le1\) gives
\[
 0\le m_Y(t)-\sqrt q\,m_Y(\sqrt q\,t)\le(1-q)t.
\]
The derivative of the Lee–Yang second-response kernel is exactly PR28. Its absolute estimate uses
\(|3-u|/(1+u)^3\le3\) and \(K_Y\le2\), not a sign of each summand. Hence
\[
 |s_Y(t)-q s_Y(\sqrt q\,t)|
 \le (1-q)+q\int_{\sqrt q\,t}^t2r\,dr
 \le d(1+t^2).
\]
All parts of PR23 thus retain the advertised own-variance normalization.

The magnetic entropy identity \(t m_T-p_T\) is the relative entropy of the actual exponential tilt relative to its own zero-field law. PR24 follows by algebra; it is not a comparison of two FK base measures.

## 4. The closed field window and the numerical constant

The reviewer checked the explicit endpoint bookkeeping without running a numerical test.

For \(A=\sqrt{2\log(2/\epsilon)}\), one has \(A>1\), \(t\le A/2\), \(q\ge1/2\), and \(e^{-A^2/2}=\epsilon/2\). In PR17 the tails are respectively at most \(2\epsilon e^{tA}/A^2\), \(2\epsilon e^{tA}/A\), and \(2\epsilon e^{tA}\). Adding their inner terms yields PR32.

The crucial real-axis denominator estimate is
\[
 \frac{\epsilon e^{tA}}{H_q(t)}
 \le2\epsilon e^{(A-\sqrt q)t}
 \le4e^{-\sqrt q A/2}
 \le4e^{-A/(2\sqrt2)}.
\]
It remains valid at the closed endpoint \(t=A/2\). This is precisely where a bound on the unnormalized entire function alone would fail to give the asserted endpoint convergence.

The coarse pressure and magnetization bounds in PR34 follow with the displayed \(5/2\) and \(25/2\) constants. For the susceptibility, substitution of PR32 into \(F_2\), followed by \(t\le A/2\) and \(A>1\), gives
\[
 F_2\le2\epsilon A^4+15\epsilon e^{tA}A^2.
\]
Adding the normalization term and using the preceding denominator estimate gives \(4\epsilon A^4+60A^2e^{-A/(2\sqrt2)}\), as claimed.

The entropy is at most
\[
 \tfrac34\epsilon A^2+
 \tfrac{35}4 A^2e^{-A/(2\sqrt2)}.
\]
Summing all four displayed estimates is bounded by
\(6\epsilon A^4+84A^2e^{-A/(2\sqrt2)}\) after harmless rounding. The manuscript's universal constant \(200\) is therefore safely sufficient. Both terms tend to zero as \(\epsilon\downarrow0\).

The full earlier TS26–TS32 section was read. Substituting \(T=a\sqrt{2\log(2/d)}\) into its displayed entire modulus gives the condition \(a^2+a<1/2\), hence \(a<(\sqrt3-1)/2\). The new conclusion reaches the closed coefficient \(a=1/2\) for actual real log derivatives and entropy. The manuscript correctly credits the pre-existing nearly linear fixed-field estimate and does not claim an impossible or optimal barrier beyond the new window.

## 5. Limit and adoption boundary

For each fixed source, its two scalar laws have finite support independent of the expanding outer box. A joint subsequence preserves the martingale identity by testing its finitely many smaller-source values. Bounded source moments and entire functions converge in the prescribed free exhaustion, so the finite inequalities pass with the claimed volume-first order.

For the actual boundary schedule, \(R_N/N\to\infty\) eventually meets the existing source-enclosing requirement and makes \(\epsilon_N=C_fN/R_N\) positive and small. The variance normalizations in PR35 are those of the original infinite free law and of the actual finite free law, respectively. The all-real source parameter is retained.

The thermal budget is the previously proved actual edge-temperature budget, not a source-square tilt. The fixed positive patch ratio of Section 2 need not tend to one, and the manuscript correctly keeps that case outside the new small-error window. The new zero-loss paragraph also handles an exactly critical schedule without evaluating \(\log(2/0)\).

The other external intake described in the author handoff supplies no theorem premise for PR31. This review does not repeat its full primary literature audit. The source-window endpoint theorem adopted from Defect was instead read and reconstructed directly, as stated above. No new numerical critical parameter, Monte Carlo evidence, same-source-to-separated-source inference, or unproved signed covariance order enters the reviewed proof.

The manuscript establishes a genuine comparison window and evaluates a particular finite-patch certificate. It does not prove the original positive non-Gaussian amplitude, a bounded growing-box normalized zero, a pure-power field normalizer, the full-mesh field and all moments, OS/clustering, or Möbius covariance.

## Review method

All checks were analytic. Metadata hashing and the exact reversal of the two final clarifications were the only executed Python operations in this review and used `uv run`. No old checker, numerical scale experiment or redundant primary-source scan was run. The reviewer changed no file except this review note and its separately assigned own branch record.

