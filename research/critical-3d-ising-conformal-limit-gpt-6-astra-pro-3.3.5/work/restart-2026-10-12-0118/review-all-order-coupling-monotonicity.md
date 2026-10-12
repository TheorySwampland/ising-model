# Independent review of the marked-block all-order monotonicity proof

**Unit:** Ising 3.3.5. **Development reviewed:** 59. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/remote_delta_oct12.
**Verdict:** **PASS**, one complete nonauthor review of the exact Development 59 main and author source record identified below. No mandatory mathematical revision was found. The theorem is the finite, zero-field, pair-Ising statement with arbitrary labelled pin repetitions and zero couplings. The original three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.

This reviewer supplied no derivation or drafting of AM-1–22 before author freeze and did not author the older conditional Development 55 proof. The earlier remote-main audit is a separate intake report, not an earlier vote on this proof. Root and /root/higher_energy_oct12 are substantive authors; their checks remain author checks.

## 1. Exact objects and actual reading

| Object | UTF8 bytes / LF / CR | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| Main, all-order-coupling-monotonicity.md | 23307 / 341 / 0 | 67ee0dfe71695629221c9cadc630db5b735a9b0b2cc8bb8dcbbdd1548c09a25e | 46c8717eda97e0b68b39a30870c454fee9cbeb36 |
| Author source, all-order-coupling-monotonicity-source.json | 14209 / 266 / 0 | a48c3b3c3262600277971d576d1e45f46815f964c860a1b566723d7966a04183 | 1e0763bcc81f4e29c03809c81d4e392d62941efd |

Both have a final LF. The reviewer actually displayed and read main LF 1–180 and 181–341, and the entire author source through LF 266. Local byte/hash checks matched the supplied frozen main and the source's own main binding; JSON parsing succeeded. No author file was changed.

The older eighth-energy main, blob d0e502a747927894998b090389293c6e9e37f492, was read only in LF 1–140 and 315–480, a total of 306 distinct lines of 480. The older review, blob 8ea99a40dbf3a9e32f4f02e7869f1e4f349b23ff, was read only in LF 1–90 of 247. Their exact local byte identities were measured. Those bounded reads establish the explicit H4Mon/H6Mon contract, source/rate definitions, stated sharp-energy/source-cube/initial-Gram/free-box consequences, and the old review's conditional status. They do not constitute a new full review of Development 55's intervening contraction algebra or its source ancestry. Its source JSON and earlier SE/RP/DE/FD manuscripts were not newly read by this reviewer for this review.

## 2. AM-3–8: ghost normalization and complete component law

The factor \(2^{-|H|}\) in AM-3 is used consistently. Summing the added ghost spin with the normalized factor \(2^{-(|\Lambda|+1)}\), and reversing all physical spins for the negative ghost choice, gives exactly \(Z_\Lambda(h)\). It gives neither twice this quantity nor an additional power of two for the complement. The physical mean and two-point identities follow from the same change of variables.

At fixed total augmented current \(N\), the common labelled-copy weight is
\[
 \prod_e\widehat J_e^{N_e}/N_e!.
\]
For a given pair of multiplicities, the red/blue colorings contribute the product of binomial coefficients. Multiplication recovers exactly \(w(n^1)w(n^2)\). Choosing the path from the labelled total graph independently of the colors makes color reversal an actual involution with a preserved prefactor.

The source pairs before and after the reversal are correctly
\[
 (\{u\}\triangle\{r\},\varnothing)
 \longleftrightarrow
 (\{u\}\triangle\{g\},\{r\}\triangle\{g\}).
\]
Every right-hand coloring has an \(r\)-to-\(g\) path already in its second current. Thus the image is exactly the entire product-of-means sum; its inverse belongs to the connected part of the first sum. Subtracting leaves the event \(r\not\leftrightarrow g\) in the complete two-current union. This is the necessary switching equality, including \(u=r\); no inequality between differently normalized current laws is substituted.

The complete root component \(C\) fixes every crossing count in both currents, including every ghost edge out of \(C\), to zero. Its internal weight is precisely \(W_{ur}(C)\). Both currents on the augmented complement are sourceless and otherwise unrestricted, so their full sum is \(Z_{\Lambda\setminus C}(h)^2\). This proves the numerator in AM-8 without residual boundary factors, unrecorded connectivity conditions, or a denominator \(G(u,r)\).

The proof first uses nonnegative fields, where every current weight is nonnegative. After multiplication by \(Z_\Lambda(h)^2\), the covariance side is
\[
 Z_\Lambda\,\partial_u\partial_r Z_\Lambda
       -(\partial_u Z_\Lambda)(\partial_r Z_\Lambda),
\]
an entire function of the finitely many fields. Successive one-variable identity theorems give the stated entire numerator identity. Division near zero is justified by \(Z_\Lambda(0)>0\); division at every real field is justified by positivity of its finite spin sum. No signed-current positivity is used in this continuation.

Finally \(\omega_{ur}\ge0\), \(R_C(0)=1\), and evaluating at zero proves \(\sum_C\omega_{ur}(C)=G(u,r)\). The marked singleton for \(u=r\) is present literally. Zero-correlation channels require no division and cause no singular case.

## 3. AM-9–14: labelled field derivatives and the highest signed block

An independent field variable is assigned to each occurrence and added to its physical site's field. Therefore mixed derivatives count all occurrences even when several pins coincide. Removing a site makes every complement observable there identically zero. This is the correct zero extension for a cumulant with a deleted pin; it does not assert that an undeleted isolated spin is zero.

For an even block \(B\),
\[
 \partial_B\log R_C^2(0)
       =2(-1)^{|B|/2}D_C(B).
\]
Odd blocks vanish by the zero-field spin flip. In each even partition of \(L\), the product of these signs is \((-1)^{|L|/2}\). This exactly cancels the sign converting \(\partial_L\operatorname{Cov}(\sigma_u,\sigma_r)\) to \(U(u,r,L)\). AM-12 has the correct sign and no missing factorial.

The labelled partition counts in AM-13 also check by hand. On six labels there are 15 choices for the block of size two in a \(2+4\) partition, and 15 pair partitions; exchanging unequal block sizes introduces no second copy. AM-14 follows by selecting the unique block containing the distinguished occurrence. Each partition occurs once, including a single block containing every label.

These are polynomial identities before positivity is established. In particular AM-12 and AM-14 are legitimate when the highest deletion difference has either sign.

## 4. AM-15–19: the one-sided replacement and two averages

The induction's deletion comparison is correctly split into two cases. If a pin is removed, nonnegativity of the full cumulant gives the needed lower bound. If every pin is retained, cutting only the couplings crossing \(C\) makes the retained system independent of the deleted system. Prior coupling monotonicity, integrated along a finite nonnegative restoration path, then compares its cumulant with the induced complement. Internal edges in \(C\) need not be removed. The upper bound \(D_C(B)\le U_\Lambda(B)\) needs only the sign in the complement.

At stage \(m\), the available statements are \(S_j\) for \(j\le m\), and \(M_j\) for \(j<m\). Hence every factor in a polynomial on at most \(2m-2\) labels is already nonnegative. No order-\(2m\) deletion sign is yet available or used.

In the marked recurrence, the block containing \(v\) is \(\{v\}\sqcup S\). Its remaining polynomial has at most \(2m-2\) labels, so multiplying
\[
 D_C(v,S)\le U_\Lambda(v,S)
\]
by that polynomial preserves the inequality even when the left difference is negative. After the replacement, \(U_\Lambda(v,S)\) is independent of \(C\). The remaining sum against the **same** \(\omega_{ur}\) is exactly
\[
 U_\Lambda(u,r,(A\setminus\{r\})\setminus S)
       =U_\Lambda(u,A\setminus S).
\]
Both even cumulants on the right have order at most \(2m\). Thus AM-17 follows without using \(S_{m+1}\) or \(M_m\).

The averaging coefficients are exact occurrence counts. A fixed odd subset \(S\subset A\) excludes \(2m-|S|\) roots, so averaging the factor 2 in AM-17 over all \(2m\) roots gives \((2m-|S|)/m\). Exchanging the extra marks \(u,v\) and reindexing the odd subset by its complement gives the coefficient \(|S|/m\) on the identical scalar product. The arithmetic mean is one. Repetitions of physical sites do not change either count because root choices are occurrence choices.

AM-19 is therefore a proved scalar upper bound on the next signed cumulant. It does not assume that next cumulant is nonnegative and does not differentiate a pointwise inequality.

## 5. AM-20–21: differentiation, induction and zero edges

Differentiating the finite normalized partition in a distinct-pair coupling gives the physical two-spin moment. Its decomposition into a connected two-point function and the product of means is exact at fields. After differentiation in the labelled list \(A\), spin flip leaves exactly the odd subsets in the product rule. The two cumulant signs in each product multiply to \((-1)^{m+3}\); after multiplication by \((-1)^{m+1}\), the product terms have coefficient \(+1\), and the next cumulant has coefficient \(-1\). Thus
\[
 \partial_{J_{uv}}U(A)=\mathcal C_{uv}(A)-U(u,v,A)
\]
has the stated sign convention.

AM-19 now proves \(M_m\). Only after this step does AM-15 give the order-\(2m\) deletion sign; AM-12 then gives \(S_{m+1}\). At \(m=1\), the proper remaining polynomial is the constant 1, and the only initial input is the current-expansion sign \(G\ge0\). The sequence
\[
 S_1\ \Rightarrow\ M_1\ \Rightarrow\ S_2
       \ \Rightarrow\ M_2\ \Rightarrow\cdots
\]
is a simultaneous induction on finite orders with no circular dependency.

All finite spin moments and cumulants are analytic in the coupling in a neighborhood of every real parameter point. The derivative at a zero edge is consequently the same finite partition derivative appearing in AM-20. No division by a coupling or differentiation of an infinite current sum is needed. Missing edges can be included from the outset among all distinct pairs with coupling zero.

For coincident extra physical marks, the formal factor \(e^{t\sigma_u^2}=e^t\) makes every positive-order field derivative of \(\partial_t\log Z\) vanish. The identical product calculation yields AM-21. This does not insert a physical self-edge into the model.

## 6. Hand checks aimed at the delicate cases

These checks are corroboration of the proof above, not substitutes for it and not programmed finite-instance enumeration.

For one spin, \(W_{rr}(\{r\})=1\), \(R_{\{r\}}(h)=1/\cosh h\), and AM-7 gives its exact covariance \(1/\cosh^2h\). Differentiating at zero gives the nonzero repeated-spin fourth and sixth cumulants with the claimed signs. Omitting the marked singleton would have made this case fail.

For two spins \(x,y\) joined by a coupling \(J\), the complete-root decomposition for \(u=r=x\) has
\[
 \omega_{xx}(\{x\})=\operatorname{sech}^2J,\qquad
 \omega_{xx}(\{x,y\})=\tanh^2J.
\]
Indeed \(W_{xx}(\{x,y\})=\cosh^2J-1=\sinh^2J\). Substituting the two ratios \(R_C\) makes the covariance numerator
\[
 \cosh^2h_y+\sinh^2J.
\]
This equals \(Z^2-(\partial_{h_x}Z)^2\) for the normalized two-spin partition
\[
 Z=\cosh J\cosh h_x\cosh h_y
       +\sinh J\sinh h_x\sinh h_y.
\]
For distinct marked roots, the weight is \(W_{xy}(\{x,y\})=\sinh J\cosh J\), again giving the correct cross covariance. These calculations check the squared partition factors as well as the repeated-root channel.

With \(t=\tanh J\), a repeated mixed tuple gives \(U_4(x,x,y,y)=2t^2\), whose derivative is nonnegative. If all pins are at \(x\), its marginal remains a fair single spin for every \(J\), so the corresponding coupling derivatives vanish. The cut and next-cumulant terms cancel in AM-20, as required. At \(J=0\), off-component channels vanish but same-site cumulants remain nonzero. No step in the induction relies on the opposite assertion.

## 7. What AM-22 supplies to the frozen Development 55

The exact old premises are H4Mon, \(-\partial_J\kappa_4\ge0\), and H6Mon, \(\partial_J\kappa_6\ge0\), with finite zero-field ferromagnetic pair models, labelled repeated pins, induced models and zero-coupling additions. AM-2 supplies exactly these statements at \(m=2,3\); AM-15 supplies the corresponding zero-extended deletion signs. The theorem does not differentiate or recalibrate the external source coefficients or observation rates, consistently with E8-2.

Thus the monotonicity adoption hold in the **mathematical dependency chain** of the existing conditional proof can be discharged by this new self-contained argument. The old files and the older CONDITIONAL ALGEBRA PASS remain historically conditional records. A later adoption record can cite both the old conditional algebra and this replacement proof without rewriting either.

This review certifies that interface. It does **not** supply a second complete independent algebra review of E8-14–38, the sharp coefficient \(136^2\), or the earlier SE/RP/DE/FD inputs. Those belong to the identified frozen proof and its stated antecedents. Within that existing conditional proof's scope, its consequences remain:

- The complete ordered zero-field eighth tensor uses the original full nonnegative physical source and \(q_iF_i\le\alpha w_i\).
- The deterministic source cube \(0\le\eta\le w\) retains the same upper source, rates and right-hand normalization; it does not use source-specific adaptation.
- The initial Gram estimate is finite and retains the shared-root \(\Pi_0\), its original \(T_0\), mean before square, and all original current records. It does not construct an infinite \(\Pi_0\).
- The fixed-real-\(R\) free-box tensor passage uses the old calibration and finite-model theorem; it gives neither uniform-in-\(R\) convergence rates nor an interchange with positive-time differentiation.

AM-22 and the author's adjoining paragraphs make these limits explicit. No modification is required to their dependency wording.

## 8. Attribution and external reading boundary

The reviewer newly opened the official [CJN v2 HTML](https://arxiv.org/html/2207.12247v2), actually displayed L0–188 of 769, and checked the model/cumulant definitions, sign attribution and Theorem 1 at L41–65. Theorem 1 explicitly permits repeated sites and nonnegative couplings. The theorem statement matches AM-2; its separate proof is not an input to this review. The new argument's component identity and induction were checked directly above.

The official [Shlosman publisher page](https://link.springer.com/article/10.1007/BF01221652) was displayed in full, L0–198, including the abstract and citation metadata. It supports the historical sign attribution and the 1986 volume/page/DOI data. The page is a preview; its full mathematical paper was not obtained or read by this reviewer. No author's or earlier reviewer's full-source reading is transferred to this review.

This is a correctness review of the supplied alternative proof. It does not claim a new theorem statement, comprehensive literature novelty, a repair of every printed CJN lemma, or a fresh independent adjudication of the older restricted-partition/contraction audits.

## 9. Remaining mathematical and process limits

The argument applies at zero physical field in finite pair-Ising systems. It does not prove all-order signed inequalities at the mixed posterior fields generated by Gaussian observations. Separate fixed orders also give no uniform growth control or summation of a time Taylor series. The positive-time source-cube eighth-energy fee and original fixed-positive-observation-strength relative cumulative fourth budget remain unpaid. No non-Gaussian scaling field, anomalous fixed power, all-real-mesh uniqueness or special-conformal covariance is constructed here.

There are **zero required revisions**, **zero unresolved mathematical blockers within AM-2's stated scope**, and **one complete nonauthor PASS** for the exact new package above. Review of Development 58 was not a premise of this verdict and had not been started when this review was written.

All current expansions, parity and occurrence arguments, signs, coefficients, finite examples and inductions were checked by hand. Programs were used solely for reading text, paths, JSON and cryptographic/byte identity. No mathematical program, numerical experiment, enumeration program, symbolic or formal checker, or legacy mathematical helper was run. Only the newly assigned review and its source JSON are written for this proof; other units, older files, the author files and Git refs are unchanged.

