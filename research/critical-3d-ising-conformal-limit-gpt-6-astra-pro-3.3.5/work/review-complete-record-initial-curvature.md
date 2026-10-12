# Independent review of the complete-record initial-curvature companion

Ising 3.3.5. Review date: 2026-10-12 UTC. Reviewer: /root/advance_relative_transport.

## 1. Verdict, exact object and independence

**PASS for CI v3, CI1–CI12 and the unnumbered exact derivative formulas, within the stated fixed-real-scale and inherited finite-Z hypotheses. No mandatory correction remains.** The proof identifies the first two classical time derivatives of the energy in the complete actual observation experiment. Its remainder is uniformly bounded over the finite approximations at each fixed \(R\), with the explicit factor \(60c_*^5W_R^2S_R^6\). It does not supply a remainder uniform relative to \(T_0(R)\) as \(R\) grows.

The accepted object is the frozen file complete-record-initial-curvature-v3.md in complete_record_curvature/:

- SHA256: 9bcd8a15a5aad03b09c89a0d86f6b96ed8d93350ef1462f4e62d6e669dd0efb6.
- Size: 14422 bytes; 207 LF characters.
- Author: root.
- Frozen at: 2026-10-12T07:14:05.901976+00:00, as recorded in its v3 freeze.

The reviewer read the complete v2 and complete v3 bodies, including every labelled display, the classical-derivative argument, all source and limit qualifications, and the exact Z formulas. The version identities were checked before reviewing the final object. The reviewer did not author CI, supply its derivative or product-rule construction, or participate in its derivation before receiving the frozen manuscript.

The reviewer's earlier separate AM source-defect manuscript used some of the same finite-filtering and summable-field background. That work is disclosed as relevant background, not presented as an independent discovery of CI. AM's defect estimates and its later review are not mathematical premises of this CI review.

This review issues a new decision for the complete-record CI extension. It does not issue a new independent Z, SD or MT review decision. It uses the exactly identified, separately reviewed finite Z theorem within its stated assumptions.

## 2. Mandatory finding and version resolution

The full v2 read found one mandatory display repair. In CI5, the diffusion term \(\tfrac12\partial_{h_\ell}^2\) and the drift term \(m_\ell(h)\partial_{h_\ell}\) had no intervening plus sign. The surrounding proof counted and used the sum of these terms, but the displayed generator needed to state that sum explicitly. The reviewer immediately reported this finding without editing the frozen file.

Root made v3 by inserting one plus-sign byte at that location. The reviewer compared the raw bytes and verified all of the following:

- v2 still has SHA256 1f3f2a90c308b1bccab3c96d08fd51f8f4615e832c83463e872193dabebff937 and length 14421 bytes.
- The indicated two-line pattern occurs exactly once in v2.
- Replacing that pattern by the identical text with the one inserted plus sign produces v3 exactly.
- The complete v3 hash, size and LF count match the freeze.

The mandatory finding is therefore closed. No proof argument, exponent, constant, derivative statement or limit passage changed in this repair. The opening historical reference to “Version 2” remains in the body, and the v3 freeze explicitly explains why: preserving every other byte makes the repair auditable. It does not create an ambiguity about which frozen object this review accepts.

The author reported that v1 preceded the added classical-derivative argument. The reviewer did not review or adopt v1. This verdict is bound to v3, whose full section 4 was checked.

## 3. Inputs personally read and the inherited scope

The complete Z author body, zero-field-sixth-and-energy-curvature.md, was read in this CI task. Its SHA256 was checked as 20c5131eaf411649f2493b7d18cba01866eadbe2361fac8391fa58f6844c7f08. The complete independent Z review, review_sixth_curvature/review.md, was also read; its SHA256 was checked as 4a4bf8c747ac060cf64053fc1c4fc069c6ec96d6123d048cd39d5fba974d9d51.

Those sources establish the finite theorem under the explicitly stated zero-field fourth/sixth Ursell signs, the CJN fourth-cumulant coupling-monotonicity premise, the existing fixed-matching fourth bound, and nonnegative source adaptation. Their actual finite filtering formulas are used here. The present reviewer checked the match between those definitions and the finite approximations in CI, as well as the exact formulas being passed. The primary external CJN article was not freshly opened in this CI task, and its complete published proof was not reaudited. No stronger, positive-field, infinite-volume or uniform-time version of that external theorem is silently used.

The adopted own-unit SD body has SHA256 ac248363561ca8642ebd2c214d5eccf430ffdb4af543f2a54951b7c4bff2ded8. Its mathematical body was read earlier in the separate AM task; its complete section 6 and adjacent scope discussion were freshly read for this CI review. The local adopted copy's hash was verified. Root identifies its publication as commit db41c1dd0ad1105162147f3440974a4f07b5ae64. This task did not separately refetch that commit or reissue the SD review.

The inherited NH manuscript's capped-covariance and filtering sections and complete section 7 were read in the preceding AM task. Its reported remote blob is 5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f. No new full ancestry audit of RM or the Gaussian-source calibration was undertaken here. The calibration \(F_i\le\lambda_R\), free-box domain comparison, and prescribed critical free state remain the stated repository inputs.

CI's new derivative, product-rule and dominated-convergence arguments are independently reconstructed below. In particular their all-real-field majorants use only bounded random variables and the actual finite generator; they do not need a signed-Ursell inequality at a posterior field.

## 4. CI1–CI5: source, physical field and actual generator

At each fixed real \(R\), the original Gaussian coefficients \(w_i\) and the original rates \(q_i=w_i/\lambda_R\) are kept throughout. The finite source \(X_\Lambda\) is a genuine restriction of the full source, not a separately normalized source. The weights \(w,q,\sqrt q\) are summable at this fixed scale. In particular \(\|X_\Lambda\|_\infty\le W_R\), with the same deterministic bound for the limiting \(X\).

The tensor in CI2 is the energy of the original source under the actual posterior. An ordered triple contributes
\[
 q_iq_jq_k\,\kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)^2.
\]
Every diagonal and repeated physical label is retained. The normalization \(T_0=6V_RJ_3(R)\) is the inherited definition of the original \(J_3\); no variance or source change occurs in this extension.

For the finite experiment,
\[
 dO_\ell=\sqrt{q_\ell}\sigma_\ell\,dt+dB_\ell,\qquad
 dW_\ell=dO_\ell-\sqrt{q_\ell}m_\ell(h)\,dt.
\]
The innovation \(W\) is Brownian in the actual observation filtration. Therefore the physical field \(h_\ell=\sqrt{q_\ell}O_\ell\) satisfies
\[
 dh_\ell=q_\ell m_\ell(h)\,dt+\sqrt{q_\ell}\,dW_\ell.
\]
This gives exactly the repaired generator
\[
 \mathscr L_{\Lambda,I}
 =\sum_{\ell\in I}q_\ell
   \left(\tfrac12\partial_{h_\ell}^2
                 +m_\ell(h)\partial_{h_\ell}\right).
\]
Both the diffusion and drift have one factor \(q_\ell\). There is no extra square root in the physical-field drift and no additional rate factor from field differentiation.

Bayes' likelihood has the term \(-t\sum_{\ell\in I}q_\ell\sigma_\ell^2/2\). Since \(\sigma_\ell^2=1\), this factor cancels from the normalized posterior. Thus the cumulant functions depend on \(t\) only through \(h(t)\); their arguments \(X_\Lambda\) and the physical spins are fixed. This justifies using the autonomous finite generator without an additional explicit-time term. It is not the generator of independent centered Gaussian fields.

For a fixed finite model, posterior means have bounded covariance derivatives. Its finite drift is consequently globally Lipschitz, and the constant-diffusion field process has no finite-time explosion. These observations suffice for the finite Itô and Dynkin uses below.

## 5. CI6–CI9: cumulant order, source count, rate count and coefficient bound

The moment-partition identity is
\[
 \kappa(Y_1,\ldots,Y_n)
 =\sum_{\pi\in\mathcal P_n}(-1)^{|\pi|-1}(|\pi|-1)!
           \prod_{B\in\pi}E\prod_{j\in B}Y_j.
\]
Each product of moments is bounded in absolute value by \(\prod_j\|Y_j\|_\infty\). Taking absolute values therefore proves CI6 with the displayed \(c_n\). This proof is valid for repeated variables and for every real tilted probability law.

For fixed bounded arguments, differentiation in \(h_\ell\) inserts \(\sigma_\ell\) into a joint cumulant. This follows by differentiating the joint log moment generating function of the fixed arguments and the field direction. There is no derivative of a source coefficient or an observation rate.

Initially CI7 is a sum of products of two fourth cumulants. There are exactly two occurrences of \(X_\Lambda\), one in each factor, and six physical observer occurrences paired into the three rate weights \(q_iq_jq_k\).

Inductively, one diffusion application allocates two derivatives among the existing factors. It adds two labelled occurrences of the same summed spin \(\sigma_\ell\) and the single new rate \(q_\ell\). It does not change the number of factors. One drift application allocates one derivative among the existing factors and multiplies by the new factor \(m_\ell=\kappa_1(\sigma_\ell)\). It likewise adds two occurrences of the summed spin in total, one new rate \(q_\ell\), and at most one factor.

Thus, after \(r\) applications, the two source occurrences are still in separate cumulant factors; there are at most \(2+r\) factors, no factor has order greater than \(4+2r\), and there are exactly \(3+r\) formal rate-weighted sums. This includes derivatives landing on a mean factor created by an earlier drift. It does not require two independently sampled sources: the factors are functions of the same posterior field.

For a product of \(m\) factors, two labelled derivatives have \(m^2\) allocations. Equivalently the same-factor terms have coefficient one and the unordered different-factor terms have coefficient two. The prefactor \(1/2\) in the diffusion gives total absolute coefficient \(m^2/2\). The drift adds \(m\) allocations. The resulting upper factor is \(m^2/2+m\). Using the maximum possible factor count at each stage gives
\[
 B_1=1(2^2/2+2)=4,\quad
 B_2=4(3^2/2+3)=30,\quad
 B_3=30(4^2/2+4)=360.
\]
Some terms have fewer factors, so this is an upper count; that does not invalidate its use. No cancellation is needed.

At \(r=3\), at most five cumulant factors of orders at most ten appear. Bounding each by CI6 costs at most \(c_*^5\), because \(c_*\ge1\). The two source factors cost \(W_R^2\), and the six rate-weighted sums cost \(S_R^6\). More generally this proves CI9 exactly:
\[
 |\mathscr L^r\mathcal F(h)|
 \le B_rc_*^{2+r}W_R^2S_R^{3+r},\qquad 0\le r\le3.
\]
When summation labels coincide physically, the product simply contains the corresponding repeated rate. The full product of nonnegative sums still bounds it. No diagonal is removed and no observer-count factor is introduced.

## 6. CI10 and the constant in the third-order remainder

For a finite approximation, all cumulants and all finite-order derivatives needed to apply Itô's formula to \(\mathcal F,\mathscr L\mathcal F,\mathscr L^2\mathcal F\) are bounded. Thus Dynkin's identity is valid for each of these functions on every finite time interval.

Substitute the integral identity for \(E\mathscr L\mathcal F(h(s))\) into that for \(E\mathcal F(h(t))\), and then substitute the identity for \(E\mathscr L^2\mathcal F\). Bounded integrands justify the integrations. The third term has kernel \((t-s)^2/2\), giving exactly CI10, not a formal power-series manipulation.

The remainder estimate is
\[
 \frac12(360c_*^5W_R^2S_R^6)
              \int_0^t(t-s)^2\,ds
 =60c_*^5W_R^2S_R^6t^3.
\]
This verifies the explicit constant in CI4. The bound is uniform over \(\Lambda\) and \(I\) because it uses their original fixed-\(R\) totals \(W_R,S_R\). It is not asserted uniform relative to \(T_{0,\Lambda,I}\).

## 7. Section 4: the actual complete record and classical derivatives

### Free boxes at a fixed observed set

For finite \(I\), finite-spin marginal convergence of the free states and the deterministic bound on the omitted source tail give convergence of every fixed mixed source/spin moment. Moments containing two source occurrences also converge by the same tail bound and \(|X_\Lambda|,|X|\le W_R\).

The observed spin patterns form a finite set. Their probabilities and mixed source moments determine the tilted posterior numerators at each finite field. The positive partition denominator converges as well. The actual field law is a finite Gaussian mixture whose means lie in a fixed bounded set and whose covariance is fixed by \(t,q_I\). Thus for fixed \(t>0\) it has a common integrable envelope across boxes; \(t=0\) is the direct zero-field moment limit. Globally bounded cumulants give the remaining domination. This justifies the finite-\(I\) limit of the actual energy and of every expanded generator expression.

### Increasing observed sets in the original state

Once the prior is the prescribed full free state, use one original spin sample and one full independent Gaussian or Brownian family. The marginal field on \(I\) has exactly the original finite-observation output law. Its complete physical field obeys CI11, including the signal drift \(tq_i\sigma_i\).

Summability of \(q\) and \(\sqrt q\) gives an \(\ell^1\) field almost surely at a fixed time. Truncated fields converge in that norm. If \(h_n\to h\) in \(\ell^1\), then \(e^{h_n\cdot\sigma}\to e^{h\cdot\sigma}\) uniformly over spin configurations on a bounded \(\ell^1\) neighborhood; the positive normalizers converge. This proves continuity of the tilted moments of each bounded spin function and the bounded full source.

This limit is also the actual full-record conditional law. For any one of the bounded observables in the proof, the finite-record conditional expectations converge along increasing observed sigma-fields. Their explicit posterior expressions converge to the displayed \(\ell^1\)-tilted expectation. Hence the two limits agree. No new infinite filtering SDE is needed to identify this conditional law.

The energy summand is bounded by
\[
 c_4^2W_R^2q_iq_jq_k.
\]
Its complete sum is finite. This justifies the joint dominated convergence in the actual spin/noise probability space and in all ordered observer indices.

### The functions \(g_r\) and the derivative identification

For each \(r\le3\), the finite product expansion already checked in section 5 gives a single absolutely summable form with \(3+r\) rate weights. At fixed indices its cumulants converge by the preceding arguments. Hence the limits defining \(g_r(t)\) exist and coincide with the expectations of the corresponding full expressions. Their bounds are CI9. In particular \(g_0(t)=E_R(t)\).

For continuity in time, realize the complete field on Brownian paths. On a compact interval,
\[
 E\sum_i\sqrt{q_i}\sup_{s\le T}|B_i(s)|
 =\left(E\sup_{s\le T}|B_1(s)|\right)\sum_i\sqrt{q_i}<\infty.
\]
Thus the series is finite almost surely. Together with the summable signal drift, this makes the full field path continuous in \(\ell^1\). Each fixed-index tilted cumulant is consequently continuous along the path. The deterministic summable product majorants then give continuity of the complete product sums, and bounded dominated convergence gives continuity of their expectations \(g_r\).

For \(r=0,1,2\), pass the finite Dynkin identity through the box limit and then the observation limit. CI9 bounds the time integrand uniformly, so ordinary dominated convergence permits these passages in the time integral. The result is the actual identity
\[
 g_r(t)=g_r(0)+\int_0^tg_{r+1}(s)\,ds.
\]
Continuity of the \(g_r\) now implies \(E_R'=g_1\) and \(E_R''=g_2\), including right derivatives at zero. In particular the second classical derivative is identified from the derivative of \(g_1\); it is not inferred merely from a second-order Peano expansion. The displayed identities even give \(g_2'=g_3\), although CI only needs the stated first two derivatives and its integral remainder.

Passing CI10 with the same dominated bounds therefore proves CI4 with these classical derivatives as coefficients. This fully addresses the derivative-identification concern that motivated the author's v2 addition.

## 8. CI3 and CI12: matching and passing the reviewed finite Z algebra

Every finite approximation satisfies the finite hypotheses of Z with \(\alpha=1\). Indeed free-box domain comparison gives \(F_i^\Lambda\le F_i\), and the unchanged rates obey
\[
 q_iF_i^\Lambda\le q_iF_i\le w_i.
\]
The original weighted Schur argument gives \(\rho\le1\) on the observed block; restricting the observed set preserves that conclusion. Unobserved source sites remain in \(X_\Lambda\). Thus the finite Z conclusions apply to exactly the functions and experiments used in CI, without a newly adapted source.

Their finite first and second derivative formulas use the same generator as the repaired CI5 after the change from observation coordinates to physical fields. Hence the finite coefficients \(\mathscr L\mathcal F(0)\) and \(\mathscr L^2\mathcal F(0)\) coincide with Z17–Z18. The complete first-derivative formula in CI matches \(-2\langle a,Sa+b\rangle\); every coefficient in its second-derivative formula matches Z18, including the final \(6\sum a_{ijk}a_{ilm}P_{jklm}\) term.

The sixth-tensor square has the summable majorant
\[
 c_6^2W_R^2\prod_{\ell=1}^5q_{i_\ell}.
\]
The fourth initial energy and the generator coefficients have the preceding complete-sum majorants. Thus CI12 passes to CI3 with constants \(64,8,148\). The derivatives in that limit are the classical derivatives already identified in section 7 of this review.

The exact Z contractions also have absolute complete sums. For example, \(\|B\|^2\), the two-covariance leg terms and the final \(a\,a\,P\) term each have two source occurrences and five rate-weighted sums, bounded by a constant times \(W_R^2S_R^5\). The analogous first-derivative terms have four rate-weighted sums. Therefore termwise passage of the unnumbered exact formulas is justified independently of a conditional rearrangement.

This uses the finite Z bounds and their stated external premises. It does not assert a positive-field CJN inequality, retain a zero-field parity cancellation at \(t>0\), or strengthen the already reviewed Z theorem.

## 9. Display disposition and remaining limitation

| Display or section | Disposition |
|---|---|
| CI1–CI2 | Correct original fixed-scale source, rates, actual energy and complete ordered tensor normalization. |
| CI3 | Correct after the reviewed finite Z bounds are passed through the derivative identification in section 4. |
| CI4 | Correct with \(C=60c_*^5\), including \(t=0\); it has the explicitly stated fixed-scale factor. |
| CI5 | Correct in v3. The missing plus sign in v2 was a mandatory display repair and is closed. |
| CI6 | Correct finite moment-partition bound and fixed-argument derivative identity. |
| CI7 | Correct physical-spin expansion of the original weighted fourth energy. |
| CI8 | Correct upper product-rule counts \(1,4,30,360\), including old drift factors and repeated physical indices. |
| CI9 | Correct all-real-field majorant with two source occurrences, at most five factors and at most order ten. |
| CI10 | Correct triple Dynkin identity and its third-order remainder constant. |
| CI11 | Correct actual signal-plus-noise field and fixed-scale \(\ell^1\) summability. |
| Section 4 \(g_r\) identities | Correct limit, continuity and integrated-Dynkin argument establishing classical derivatives. |
| CI12 and exact Z formulas | Correct finite hypotheses and absolute complete-record passage, with unchanged rates and source. |

The important scope distinction is explicit in the accepted manuscript. Constants \(64\) and \(148\) bound the specified initial quantities uniformly in \(R\), but the remainder coefficient contains \(W_R^2S_R^6\). No uniform comparison of that quantity to \(T_0(R)\) has been proved. Therefore this review does not authorize a common positive-time relative posterior upper, a positive-time sign for the curvature, a common analytic radius at the \(T_0\) scale, or the original conformal scaling-limit conclusion.

No remaining mandatory correction was found in v3. This is a full review of the new CI extension, including its limit passage; the acceptance is conditional only on the explicitly retained existing repository and finite-Z premises, not on an unrecorded transport estimate.

## 10. Execution and integrity record

The reviewer used written mathematical reconstruction for the generator, cumulant bound, coefficient count, Dynkin formula and limiting identities. No simulation, enumeration, numerical differentiation, symbolic algebra package or theorem prover was used as mathematical evidence. A short byte-reading script checked only file identity and the exact one-byte repair; it was not a mathematical validation program.

The frozen v2 and v3 bodies were not edited by the reviewer. Only this designated scratch review file was written for the CI task. A final readback of the complete review and post-review hashes of the candidate and its frozen predecessor are performed before handoff; their results accompany the handoff so that this review does not recursively embed its own final hash.
