# Complete non-author review of all-finite-strength Gaussian output convergence

Adopted in Ising 3.3.3, batch 48. Root read the full 236-LF author and this full 158-LF review. The native reviewer authored older MG/FO inputs but did not participate in the new FA proof. [Original frozen bodies](../input/finite-strength-general-targets/frozen-manuscripts.json) and [coordinating reconstruction](review-finite-strength-general-target-chain.md).

2026-10-08, Ising 3.3.3. **Verdict: accepted as stated; no required mathematical correction.** I read the entire actual FA manuscript, reconstructed FA1--FA22, and checked the necessary source interfaces directly. The new square-root-density Fisher/moment argument is dimension independent and does extend the complete output total-variation conclusion to every fixed bounded strength interval under the same-SQ Binder-vanishing hypothesis. It does not establish that hypothesis.

## 1. Exact object, reading and participation

The author file is root-all-strength-density/fisher-moment-complete-density.md, 14699 bytes / 236 LF, SHA-256 cd1209873732a08ec21f17ba10359bb700c78b55486c3f30efdd0eab59b5ccb0, Git blob d9f04b8c72392b6bc082df7a6dbeb26843bff49b. Its frozen-v1.json and actual bytes were checked. No author file was edited.

I did not participate in the new FA proof. I authored the upstream MG matched-reference manuscript and the older FO fixed-odd-degree manuscript, and contributed to earlier matched-reference interfaces. Those parts of this review verify the application and the wider strength range of already independently reviewed arguments; they are not a fresh non-author review of my own upstream work. The new FA1--FA8 argument and the complete FA composition were independently reconstructed here.

The fresh direct source reads and actual identities are:

| Source | Bytes / LF | SHA-256 | Git blob | Direct read |
|---|---:|---|---|---|
| BD, root-matched-density/binder-sensitive-output-density.md | 14132 / 224 | 20249e59e3ec931c10828d5c1984a5f853d33cfeb95461f31706dd3501a27f84 | cb6dcf8ea559d35912acd9b4d1eb788937adafd6 | Entire manuscript |
| BD review, audit-mixing/matched-density-review/review-binder-sensitive-output-density.md | 16557 / 208 | 6c606c5ca264f22248afd80cc1556e19b82cbb76c34fef40a727aa851fe14082 | 4886fd1153e927b34f58fc3bfe17c481f0f3a029 | Entire review |
| MG, audit-native/matched-gaussian-likelihood/matched-reference-moment-budget.md | 17495 / 356 | 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde | 07c3e6f2085bc0dad4bbc566dd7fe5249176dff4 | Lines 1--175 and 236--330, including the finite Fisher and full triangle proof |
| Published own work/fixed-odd-degree-binder-budget.md | 27308 / 370 | 62e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7 | 86757448b5cd6219ddf1c062a62f7247c12813b3 | Lines 60--292, complete required fractional-graph, integration and absolute-mass arguments |
| Published own input/matched-reference/hypercontractivity-source.md | 2113 / 40 | a582cd3ac9fac5f52585fddb7413e996d1bd3618acf7e7f6f809ff1e0e48d4d4 | 43a66640335142f6c5402a60740084592d9228d1 | Entire exact CH section-4 extraction |

The FO publication pin is 0521c6ce300193d6b20476b7a6943584afec9411. The CH extraction and navigation-only MG adoption are at batch-46 commit 2476bd3bd8f67b3aae633737a2f670c71f161088. The original DSS, scalar repaired Lee--Yang, SQ and infrared source audits retain their recorded earlier scope; they were not all reopened as fresh primary-paper audits here. No argument uses CH's unproved labelled spectator hypothesis, CJN higher-order coupling monotonicity, or a Gaussian prior in place of the actual Ising prior.

## 2. Gaussian Sobolev projection, including the complete high-degree tail

Let g=sqrt(nu). Since integral nu dgamma=1, ||g||_2=1. The given Fisher information is exactly 4||grad g||_2^2. Its finiteness places g in the Gaussian Sobolev form domain. If g_n is its degree-n Hermite component, Gaussian integration by parts gives the number-operator identity
\[
\int|\nabla g|^2d\gamma=\sum_{n\ge1}n\|g_n\|_2^2 .
\tag{AF1}
\]
One may justify AF1 by Ornstein--Uhlenbeck regularization followed by finite chaos truncation and monotone convergence of the nonnegative spectral terms. Equivalently, weak integration by parts identifies the derivative Hermite coefficients and Parseval gives the identity. Neither argument assumes that g itself is a polynomial.

Set f=sum_{n<=m}g_n. Orthogonal projection therefore gives
\[
e^2=\|g-f\|_2^2\le I/[4(m+1)],\qquad
a=\|f\|_2^2=\langle g,f\rangle=1-e^2,\quad 0\le a\le1 .
\tag{AF2}
\]
The denominator m+1 is correct because all omitted degrees are at least m+1. This is a genuine complete tail of sqrt(nu), not a compressed lower bound for an unrelated operator and not a claim about the Hermite tail of nu.

## 3. Finite moment pairing does not require nu in L2

For every polynomial P of degree at most 2m, its expectation difference is a finite Hermite pairing:
\[
\int(\nu-1)P\,d\gamma
=\sum_{n=1}^{2m}\frac{\langle D_n,P_n\rangle_{\rm HS}}{n!}.
\tag{AF3}
\]
Thus its absolute value is at most Delta_(2m)||P||_2. This uses only the stated finite moments of nu, not a Parseval expansion of nu or a bounded L2 norm for it. The ordered-tensor convention supplies exactly the factor 1/n!; all multiplicities and symmetrization are included in that convention.

Take P=f^2. It is a polynomial of degree at most 2m. The full CH hypercontractive proof gives ||f||_4<=3^(m/2)||f||_2, and therefore ||f^2||_2<=3^m a. For clarity, apply OU hypercontractivity at exp(2t)=3 to the polynomial whose n-th chaos is 3^(n/2)f_n, then use exact orthogonality and n<=m. The argument permits signed f.

It follows that
\[
\int\nu f^2d\gamma\le a+3^m a\Delta_{2m},\qquad
\|gf-1\|_2^2\le1-a+3^m a\Delta_{2m}
\le e^2+3^m\Delta_{2m}.
\tag{AF4}
\]
In the second identity the cross term is -2 integral gf=-2a, not -2 sqrt(a). Every integral is finite because f is a finite polynomial and the required nu-moments are assumed.

Finally nu-1=g(g-f)+(gf-1). Cauchy--Schwarz and ||g||_2=1 give
\[
2\,\mathrm{TV}(\nu\gamma,\gamma)
\le e+\sqrt{e^2+3^m\Delta_{2m}}
\le2e+3^{m/2}\sqrt{\Delta_{2m}}.
\tag{AF5}
\]
This proves precisely FA3. Its second term is a fourth root of the sum of squared moment norms because Delta^2, not Delta, is that sum. There is no division by f, positivity claim for f, inverse-density assumption, or dimension factor. The constants and the total-variation convention pass.

## 4. The finite Ising Fisher calculation at arbitrary finite precision

For diagonal S, the Gaussian likelihood's term -sum_i s_i sigma_i^2/2 is constant. At every time in the Brownian observation reveal, the posterior is the same finite ferromagnetic pair model with arbitrary real fields. The normalized DSS theorem implies its entrywise covariance bound 0<=Cov_t(sigma_i,sigma_j)<=G_ij. No same-sign field restriction is inserted.

Finite Bayes differentiation gives dm_i=sum_j sqrt(s_j)Cov_t(i,j)dW_j. Zero field makes m_i(0)=0. Isometry then gives P_i<=sum_j s_j G_ij^2. This proof remains valid for every finite nonnegative S; it has no condition ||A||<1.

Since Cov(Y)=C=I+A and Cov(u,Y)=A, the deterministic best linear projection of u onto Y is AC^-1Y. The matched score is E[u|Y]-AC^-1Y. Orthogonality gives
\[
J(p_Y\Vert Q_Y)=\sum_i s_i(P_i-q_i),\quad
\sum_i s_iq_i=\operatorname{Tr}(A^2C^{-1}),\quad
\sum_i s_iP_i\le\operatorname{Tr}A^2 .
\tag{AF6}
\]
Consequently J<=Tr[A^3(I+A)^-1]<=Tr A^3. The subtraction is an exact linear projection, not an invalid Loewner inference from entrywise DSS. Whitening multiplies the score by C^(1/2), so I_gamma<= (1+||A||)J. This checks FA9--FA13 including zero-precision coordinates.

MG's later relative-Hessian upper bound uses ||A||<1, but none of AF6 does. FA correctly isolates the earlier Fisher argument instead of extending the entire MG moment theorem to large strength. At every finite window the Gaussian mixture is positive and smooth, all polynomial moments are finite, and the displayed Fisher bound supplies the required square-root Sobolev regularity.

## 5. Same-SQ triangle budget, with no hidden small-strength condition

The original precisions are s_x=alpha w_x/lambda. The positive potential estimate gives ||A||<=alpha at every finite observation window. The actual SQ envelope is G_xy<=C(lambda/W)max(1,[R/(1+|x-y|)]^(3/2)).

The complete triangle integral is bounded because the closest-pair scale r and largest-distance scale D contribute volume (r/R)^3(D/R)^3 and kernel (R/r)^(3/2)(R/D)^3. Summing r<=D produces the convergent series sum_h(h+1)2^(-3h/2). For D beyond order R the two long factors are bounded and the remaining single-kernel integral is finite. The r=1 term retains all coincident lattice atoms, and the probability measure w/W handles the full Gaussian tail.

Thus Tr A^3<=C alpha^3 at the same original SQ radii. This is homogeneous in alpha and independent of any small-strength argument. For alpha<=M it gives I_gamma<=C(1+M)alpha^3. No endpoint Tr A^2 logarithm remains after the exact matched subtraction.

## 6. Unrooted cumulant interpolation and every formal collision

BD's unrooted quantity F=(W/lambda)^r |kappa_(2r)| has L1 norm at most C_r delta. To check the normalization, its integral under (w/W)^(tensor 2r) is the absolute source cumulant mass divided by (W lambda)^r. FO20 bounds the numerator by C_r V^(r-2)D, with D=2V^2delta and V comparable to W lambda. The resulting bound has exactly one delta factor.

The absolute-mass induction does not presume a sign of higher cumulants. Subtract pair partitions in the moment-cumulant identity, bound the remaining proper even blocks inductively, and use the scalar repaired Lee--Yang moment-deficit bound for the full positive common source. Each partition with k non-pair blocks contributes at most a constant times V^(r-2k)D^k, bounded by C_rV^(r-2)D using D<=2V^2. These are finite-order constants.

For higher integrability, FO's no-common-edge matching family makes a square majorant with weighted degree two at every formal vertex and edge exponent at most 2-2/(r+1). Raising to 1+1/(2r) leaves each pair exponent at most 2-1/(r+1)<2. Every cluster of a>=3 vertices has exponent at most a(1+1/(2r)), so
\[
3(a-1)-\tfrac32a(1+1/(2r))>0,\qquad r\ge2,\ a\ge3 .
\tag{AF7}
\]
The minimum is still strictly positive at r=2,a=3. The complete ordered minimum-spanning-tree integration uses these positive prefix sums, including lattice coincidences at the smallest dyadic bin. Long edges have unit kernel and do not require compact spatial support. This verifies a uniform L^(2+1/r) moment of F, rather than merely its squared norm.

Interpolation with exponent (p-2)/(p-1)=1/(r+1) gives integral F^2<=C_r delta^(1/(r+1)). Inserting the 2r diagonal precisions gives the exact tensor bound C_r alpha^(2r)delta^(1/(r+1)). Restriction to a finite observation window only decreases this nonnegative ordered sum. The covariance case r=1 is excluded.

## 7. Matched polynomial moments at any bounded strength

At finite window, H=(I+A)^-1/2. Conditional on the actual spins, z=HY has mean Hu and covariance H^2. Therefore its Hermite moment generating identity is
\[
E_p e^{t\cdot z-|t|^2/2}
=e^{-t^\mathsf T HAHt/2}Ee^{t\cdot Hu}.
\tag{AF8}
\]
The Taylor logarithm's quadratic term cancels exactly and all odd terms vanish. Each nonconstant fixed coefficient is a finite sum over partitions into even blocks of sizes at least four. Only a neighborhood of zero is needed for this finite coefficient identity; no uniform all-order cumulant series is asserted.

H contracts Hilbert--Schmidt tensors at every strength because ||H||<=1. For a partition with block sizes 2r_j and total degree n, AF7 and the absolute mass estimate bound the squared tensor-product norm by C_n alpha^n delta^(sum_j 1/(r_j+1)). Symmetrization and the finite number of partitions cost only a degree constant. At n<=2m every r_j<=m and n>=4. For 0<alpha<=M, alpha^(n-4)<=max(1,M^(2m-4)); with delta<=1 this proves FA19 exactly.

This step does not require alpha<=1. It does require that M and m are fixed when choosing the constants. In particular it cannot be used to take an arbitrary alpha_R tending to infinity.

## 8. Outer limit and the actual complete countable record

The finite Ising filter calculation is first established in containing free boxes at a fixed finite observation window. The finite spin marginals converge to the prescribed state. Their zero-field G entries are dominated by the original infinite-state G; nonnegativity preserves the finite operator-norm and triangle-trace upper bounds.

One can pass the Fisher bound by the smooth finite Gaussian-mixture formulas and lower semicontinuity, or directly observe that the arbitrary-field DSS bounds survive the finite-spin marginal limit and repeat the finite-prior filter calculation there. Thus no higher-cumulant outer monotonicity is required. The actual SQ and higher-cumulant estimates enter after that outer passage.

Combining the finite Gaussian lemma with the two verified budgets gives exactly
\[
\mathrm{TV}(p_{R,\alpha,I},Q_{R,\alpha,I})
\le C_M\alpha^{3/2}/\sqrt{m+1}
 +C_{m,M}\alpha\,\delta_R^{1/[4(m+1)]}.
\tag{AF9}
\]
The alpha and delta powers in the second term follow by taking the fourth root of FA19. Constants are independent of the observation window.

The full measures are constructed in the original countable observation coordinates. Q's principal covariance marginals are consistent, as are the actual p marginals. Their total variation is the increasing limit of finite-coordinate total variations: approximate bounded measurable tests by finite-coordinate conditional expectations under (p+Q)/2. This conditional expectation stays bounded, converges in L1(p+Q), and therefore preserves the limiting expectation difference. Restriction gives the opposite inequality. This proof neither assumes a full density beforehand nor commutes finite whitenings with a martingale.

The optional absolute-continuity statement is also justified: the uniform finite entropy bound from FA13 makes the mean-one finite likelihood martingale uniformly integrable, since x log x is superlinear and bounded below. Its L1 limit realizes the actual full p law relative to Q. Mutual absolute continuity, inverse moments or L2 convergence are not inferred at arbitrary M.

## 9. Uniform-strength quantifiers and accepted boundary

For fixed M,m, the full inequality yields
\[
\sup_{0<\alpha\le M}\mathrm{TV}(p_{R,\alpha},Q_{R,\alpha})
\le C_MM^{3/2}/\sqrt{m+1}
 +C_{m,M}M\,\delta_R^{1/[4(m+1)]}.
\tag{AF10}
\]
On a subsequence of precisely the same SQ list with delta_R tending to zero, take R to infinity with m fixed, and then m to infinity. This proves FA22 without a lower floor on alpha or a rate of Binder decay. There is no exchange of an order-dependent constant with a supremum over unbounded order.

This is complete bulk diagonal Gaussian-output TV convergence to the Gaussian measure with the actual covariance at each R and alpha. It does not identify a limiting covariance or prove existence of a Binder-vanishing SQ subsequence. It does not assert unsmoothed spin-law TV convergence, erasure-record TV equivalence, retained-plane sufficiency, or original CP17. A separately verified Markov degradation can inherit TV by data processing; an unrelated experiment cannot be identified by notation alone.

The new conclusion is broader in strength and weaker in metric than small-strength BD. The finite entropy bound does not tend to zero just because FA's TV does, and no vanishing large-strength entropy, chi-square convergence, or inverse likelihood moment is claimed. These exclusions are mathematically necessary and are stated accurately. The original positive-amplitude and conformal-limit conjunction remain open.

No numerical check was needed for this review. The complete FA file remains at its original frozen identity. The source reads and reconstructions above, rather than the upstream reviews' verdict labels, support acceptance.
