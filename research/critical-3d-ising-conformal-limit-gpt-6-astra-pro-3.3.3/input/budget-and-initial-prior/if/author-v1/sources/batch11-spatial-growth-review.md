# Complete nonparticipant review of the uniform growth criterion

Unit: Ising 3.3.6. Batch 11. Reviewer: thermal contributor. **Verdict: PASS for HG1–HG16 and the four-way equivalence as stated. No mathematical revision is requested.**

Reviewed manuscript: [batch11-spatial-growth-criterion.md](../../../../quotient-and-source-payment/peer336-batch11-intake/sources/work/batch11-spatial-growth-criterion.md).

Reviewed mathematical freeze SHA256: `edbae054deece1a4550a0482307f4ae37c8a88bb7da5b22d1c0e9515a0ff08e0`.

The spatial contributor developed the manuscript without participation by this reviewer. The complete proof was read and reconstructed after its development freeze. The reviewer separately completed the full review of the companion global-observer theorem at freeze `ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081`; that result is the identified input for the observation-optimization part of the equivalence. It is not counted as a second independent review of the present proof.

## 1. Objects and dependencies

The same critical free covariance G, Euclidean balls and all real radii R at least one are retained. The functions \(\chi(R)\) and \(B(R)\) are positive, nondecreasing and finite at finite R, with \(G(0)=1\). The dyadic quantities satisfy

\[
h_n=2^{-3n}\chi(2^n)^2,\qquad H_n=\sum_{j=0}^n h_j.
\]

No assumed critical exponent or regular variation enters their definitions. The four assertions concern existence of finite constants uniform over their displayed scales. In particular HG4 is a lower bound for every ordered pair of scales, not just an absolute lower envelope.

For the required MMS direction, the reviewer independently read Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Proposition 5.1 and its surrounding reflection argument. The adopted inequalities put the off-axis correlation between its infinity-norm and one-norm axial values, and the axis sequence decreases. Their scope includes this three-dimensional model. The second inherited input is the positive-definite mass bound SP4 for \(G^2\), at canonical [batch 10 spatial manuscript](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md) SHA256 `2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3`. Its full argument was read. No sharp two-point lower theorem or selected-regular-scale result is needed here.

## 2. The Hardy comparison in both directions

The shell sets \(E_0,E_1,\ldots,E_n\) partition the radius \(2^n\) ball. By the elementary lattice count and Cauchy–Schwarz,

\[
a_j\le |E_j|^{1/2}b_j^{1/2}
\le C2^{3j/2}\sqrt{b_j}.
\]

Thus \(2^{-3k/2}\chi_k\) is bounded by the convolution of \(\sqrt{b_j}\) with the summable kernel \(q_{k-j}=2^{-3(k-j)/2}\), exactly as in HG7. Weighted Cauchy–Schwarz contributes one factor \(Q=\sum q_\ell\), and summing over k contributes the second. All sums at this step are finite. This proves \(H_n\le CQ^2B_n\) for every nonnegative lattice function, including the origin shell, without a hidden monotonicity assumption.

For the reverse comparison, the inward MMS argument is valid: for \(m=\|x\|_\infty\) and \(|y|\le|x|/3\),

\[
\|y\|_1\le |x|/\sqrt3\le m,
\qquad G(y)\ge G(me_1)\ge G(x).
\]

The count of that inner ball is bounded below by \(c|x|^3\), after a fixed small-radius adjustment. Hence HG9 follows. On shell j at least one, its denominator is at least \(2^{3(j-1)}\), and its numerator is at most \(\chi_j\), so

\[
b_j\le \sup_{E_j}G\,a_j
\le C2^{-3j}\chi_j^2=Ch_j.
\]

For the first shell, \(b_0\le a_0^2=h_0\). Summing proves \(B_n\le CH_n\). Thus the two directions of HG6 are both established. The use of the cumulative sum H, rather than just its last summand, is essential and is retained in the next steps.

## 3. Anti-concentration implies uniform strict relative growth

Under HG3, the preceding Hardy upper gives \(H_n\le K_*h_n\), with \(K_*>1\) after enlarging the constant. From \(h_n=H_n-H_{n-1}\),

\[
H_{n-1}\le(1-K_*^{-1})H_n.
\]

Setting \(q=(1-K_*^{-1})^{-1}>1\), iteration from m to n is legitimate for every \(n\ge m\), and yields

\[
h_n\ge K_*^{-1}H_n
\ge K_*^{-1}q^{n-m}H_m
\ge K_*^{-1}q^{n-m}h_m.
\]

Converting back to chi gives exactly HG12 with \(\varepsilon=\tfrac12\log_2q>0\). Neither the square root nor the factor \(2^{3(n-m)/2}\) is lost. The argument does not merely prove growth between some selected adjacent scales; it covers every dyadic pair because it propagates H over the full interval.

For real r,R, the chosen indices \(n=\lfloor\log_2R\rfloor\), \(m=\lceil\log_2r\rceil\) satisfy \(2^{n-m}\ge R/(4r)\) when \(n\ge m\). Monotonicity gives \(\chi(R)\ge\chi_n\) and \(\chi_m\ge\chi(r)\), in the correct directions. If \(n<m\), the bounded ratio \(R/r<4\) is absorbed by the same smaller constant. This proves HG4 with the stated full pair-of-scales quantifier.

If HG3 starts only at a fixed scale, the recursion starts at the corresponding dyadic index. The finitely many earlier h values are positive and finite, so they are absorbed by a fixed constant when extending the resulting relative lower bound to smaller r. There is no omitted control over a growing set of early scales.

## 4. Relative growth implies anti-concentration

Starting from HG4, squaring its dyadic form and dividing by the dyadic volumes gives

\[
h_j\le c_g^{-2}2^{-2\varepsilon(n-j)}h_n.
\]

The factor \(2^{-2\varepsilon(n-j)}\) is summable, so HG13 follows. Applying the already proved reverse Hardy comparison then gives \(B_n\le Ch_n\). To handle every real R, choose \(2^n\le R<2^{n+1}\). SP4 for the positive-definite function \(G^2\) gives

\[
B(R)\le B(2^{n+1})\le CB_n
\le C\chi_n^2/2^{3n}
\le8C\chi(R)^2/R^3.
\]

This is precisely HG3. The use of the bubble doubling input is valid at the bounded-ratio interpolation step and does not supply an unproved lower growth estimate. When the relative lower bound starts only beyond a fixed scale, the finitely many early terms of H are bounded by a constant times its first permitted term; their contribution is absorbed by the same subsequent growth. Bounded radii then change only the final constant.

## 5. Fixed dilation is equivalent, with all scale factors checked

If HG4 holds, choose an integer J with \(c_g2^{J\varepsilon}>1\) and put \(L=2^J\). Applying HG4 with radii R and LR gives HG5 with the strictly positive factor \(\eta=c_g2^{J\varepsilon}-1\).

Conversely, under HG5 set \(p=3/2+\log_L(1+\eta)\). For \(k=\lfloor\log_L(R/r)\rfloor\), iteration starts at the actual real radius r and gives \(\chi(L^kr)\ge L^{pk}\chi(r)\). Since \(L^kr\le R<L^{k+1}r\), monotonicity then supplies

\[
\chi(R)\ge L^{-p}(R/r)^p\chi(r).
\]

The k=0 case is included. Thus HG4 and HG5 are equivalent. Eventual validity also implies the global version after the finite initial interval is absorbed and, if needed, J is increased. No existence of a limiting logarithmic exponent is used or inferred.

## 6. Returning to the original source and checking the final consequence

The separately reviewed GO5, together with \(\lambda_R\asymp\chi(R)\), \(B(2R)\asymp B(R)\) and \(|I_R|\asymp R^3\), proves HG15. Hence uniform positivity of the best admissible coefficient is equivalent to HG3. The actual original-ball uniform construction already realizes that order, so an unattained supremum causes no existence gap in property 1. Uniform positivity restricted to large R is equivalent, because the relevant source sums remain positive and bounded on every fixed finite interval of radii.

For HG16, ordinary Cauchy–Schwarz gives \(h_n\le CB_n\), while HG3 gives \(B_n\le Kh_n\). Combining these two comparisons with HG12 yields a lower ratio \(B_n/B_m\ge c2^{2\varepsilon(n-m)}\). The same floor/ceiling interpolation and the bounded-ratio monotonicity case give the displayed all-real-scale statement. Thus this is a consequence conditional on the equivalent anti-concentration assertion, not an unconditional improvement of the known bubble divergence theorem.

The reviewer also checked the compatibility statement imported from GO23: even if the equivalent spatial conditions are later proved, a fixed positive A forces trace at least a constant times R. This does not supply the separate thermal or even-response estimate.

## 7. Verdict and scientific boundary

The complete Hardy comparison, both relative-growth directions, the fixed-dilation equivalence, real-radius interpolation, eventual-scale variants, observation interpretation and conditional bubble-growth consequence all pass. The result is an equivalence between four currently unproved uniform properties of the actual critical covariance. It does not assert that any one has been established, that a log-slope limit exists, or that a condition on some selected scales already meets the required all-scale quantifier.

No mathematical change is requested. The identified review object is the complete frozen manuscript above. Any later metadata binding should preserve that identity and should not be counted as an additional mathematical review.
