# Repair of the fourth-defect Gaussianity implication

Date: 2026-10-07, sixth batch, before publication of the batch. This is a correction to a specific fifth-batch dependency, with an independent replacement proof. It concerns the prescribed actual critical Ising field and its block-variance-normalized tangent class.

**Correction.** The literal all-order upper expression adopted from ADC v4 (6.44), with an actual lower Ising moment on its right, is withdrawn as an arbitrary-finite-graph inequality. Consequently the old schwinger-measure.md (1.2), its measure version (6.1), and the corresponding approval in review-schwinger-measure.md are withdrawn. Ordinary Wick domination, the fourth-current inequality, contact estimates and moment-measure construction remain valid independently.

The needed conclusion survives with a different, fully specified proof:
\[
 \boxed{P\text{ Gaussian}\quad\Longleftrightarrow\quad
             \mathsf Q_{4,P}=0.}
\]
The replacement uses positive-source Lee–Yang factorization, a scalar all-order bound with a Gaussian spectator moment, ordinary Wick domination, and positive Schwartz envelopes. It gives no strict critical fourth amplitude.

## 1. What failed, and how it was detected

Before this batch was committed, a fresh read of unit 2's status at cbe0bb2ceec0f08211b822f3b43bbfef2e80d784 exposed its warning about the literal ADC expression. The root then checked it directly and reopened [ADC v4 §6.3](https://arxiv.org/html/1912.07973v4#S6.SS3). The displayed upper bound there is indeed the expression previously transcribed in this unit:
\[
 W_{2m}-S_{2m}\ \le\
 \frac32\sum_{|I|=4}Q_4^I S_{2m-4}^{I^c}.
 \tag{F1}
\]
It cannot hold in the finite marked generality previously asserted.

Take ten occurrences of one fair Ising spin. Every even actual moment and every covariance is one, and \(Q_4=2\). Therefore
\[
 W_{10}-S_{10}=9!!-1=944,\qquad
 \frac32\binom{10}{4}\,2=630.
 \tag{F2}
\]
This is also the marginal of one site in the actual zero-field model. It is not an asymptotic or numerical approximation.

The fixed peer [Lee–Yang repair](https://github.com/TheorySwampland/ising-model/blob/cbe0bb2ceec0f08211b822f3b43bbfef2e80d784/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md), read in full after the discrepancy was found, already records this failure and a distinct-source version. For completeness the latter has a short direct verification. Use all ten distinct vertices of a free path with \(\tanh K=255/256=t\). Each Wick pairing contributes at least \(t^{45}\), since it contains five distances of at most nine. The right side of (F1) is at most 630, whereas
\[
 W_{10}-S_{10}\ge945t^{45}-1
 \ge945(1-45/256)-1=\frac{199139}{256}>630.
 \tag{F3}
\]
All couplings are finite and positive. Thus requiring distinct labels does not repair the asserted arbitrary-graph bound.

The mistake was reliance on a transcribed primary display without an adequate high-order check. Its absence from the earlier low-order checks and its second review did not validate it. This correction does not assert that ADC's four-dimensional Gaussian limit theorem is false, nor speculate about an uninspected erratum. No source is silently reinterpreted as having a Wick factor where its actual displayed factor is \(S\).

## 2. Bounded positive sources and their zero product

Let \(Y=\sum_{x\in V}w_x\sigma_x\) in any finite zero-field pair ferromagnet, with finite real \(w_x\ge0\). Its moment-generating function \(M(z)=\mathbb E e^{zY}\) is even, \(M(0)=1\), and
\[
 |M(z)|\le \exp\!\left(|z|\sum_xw_x\right).
\]
The weighted Lee–Yang theorem gives no zeros outside the imaginary axis. This precise nonnegative weighted Ising formulation is stated in [Newman–Wu, arXiv:1708.08820v3, §1](https://arxiv.org/html/1708.08820v3#S1). No rationality of the weights is required: for positive weights use the multivariate Lee–Yang theorem on the line \(h_x=zw_x\); zero weights follow from \(w_x+\epsilon\) and Hurwitz, since the limiting function is positive on the positive real axis and cannot be identically zero.

Here is the factorization needed in this bounded setting. Evenness defines an entire function \(F\) by \(M(z)=F(z^2)\). The growth bound implies
\[
 |F(\zeta)|\le\exp(C|\zeta|^{1/2}).
\]
Thus \(F\) has order at most \(1/2<1\), its zeros are negative real numbers, and its Hadamard product has genus zero and no nonconstant exponential polynomial. Since \(F(0)=1\),
\[
 M(z)=\prod_j(1+b_jz^2),\qquad
 b_j>0,\quad \sum_j b_j<\infty.
 \tag{2.1}
\]
Local uniform product convergence justifies coefficient extraction. The zero variable is represented by an empty product. A bounded nonzero source has no surviving Gaussian exponential factor; this is also consistent with the more general Lee–Yang product in Newman–Wu Proposition 13.

Writing
\[
 v=\mathbb E Y^2,\qquad q=-\kappa_4(Y)=3v^2-\mathbb E Y^4,
\]
comparison of the second and fourth logarithmic coefficients yields
\[
 S_1:=\sum_jb_j=\frac v2,\qquad
 S_2:=\sum_jb_j^2=\frac q{12}.
 \tag{2.2}
\]
In particular \(q\ge0\). This part concerns positive sources; a signed source is not claimed to have Lee–Yang zeros.

## 3. A scalar all-order bound with the correct spectator

For \(v>0\), sample \(m\) independent indices with probabilities \(b_j/S_1\). The probability that all indices are distinct is
\[
 \frac{m!\,e_m(b)}{S_1^m},
\]
where \(e_m\) is the elementary symmetric coefficient of the product (2.1). A union bound over the \(\binom m2\) coincident pairs gives
\[
 0\le\frac{S_1^m}{m!}-e_m(b)
 \le\frac{\binom m2}{m!}S_1^{m-2}S_2.
 \tag{3.1}
\]
The statement is valid for countably many \(b_j\); equivalently pass from finite truncations using nonnegative coefficients. Since
\(\mathbb E Y^{2m}=(2m)!\,e_m(b)\), (2.2) gives
\[
 \boxed{
 0\le (2m-1)!!\,v^m-\mathbb E Y^{2m}
 \le \binom{2m}{4}(2m-5)!!\,v^{m-2}q,\qquad m\ge2.}
 \tag{3.2}
\]
The convention is \((-1)!!=1\). The coefficient is one; the fourth-order case is equality. The spectator is the Gaussian quantity \((2m-5)!!v^{m-2}\), not the actual lower moment. For \(v=0\), \(Y=0\) almost surely and all assertions hold with the fourth-order factor \(v^0=1\).

Summing the nonnegative coefficient differences gives, for every complex \(z\),
\[
 \boxed{|M(z)-e^{vz^2/2}|
    \le\frac q{24}|z|^4e^{v|z|^2/2}.}
 \tag{3.3}
\]
For real \(z\), the product also gives the complementary logarithmic form
\[
 0\le \frac{vz^2}{2}-\log M(z)
 \le \frac{qz^4}{24},
 \tag{3.4}
\]
by \(0\le u-\log(1+u)\le u^2/2\) for \(u\ge0\).

The peer repair proves (3.2)–(3.3) by a coefficientwise telescoping product. Formula (3.1) is an independent occupancy proof of the same bound, not a claim of new priority.

## 4. Ordinary Wick domination needs no withdrawn upper bound

For distinct even marks \(A=\{x_1,\ldots,x_{2m}\}\), finite switching gives
\[
 G(x_1,x_j)S_{A\setminus\{x_1,x_j\}}
 = S_A\,\mathbb P^{A,\varnothing}
           (x_1\leftrightarrow x_j).
 \tag{4.1}
\]
The component of \(x_1\) in the first current contains another source; adding a sourceless current cannot destroy it. Sum (4.1) over \(j\ge2\):
\[
 S_{2m}\le\sum_{j=2}^{2m}G_{1j}S_{2m-2}^{\widehat{1j}}.
 \tag{4.2}
\]
GKS gives nonnegative factors, and induction proves \(0\le S_{2m}\le W_{2m}\). The repeated-mark leaf construction preserves a common factor in every term of (4.2), so the same bound holds for all labelled occurrences. This also follows from the explicitly reconstructed stronger pair recursion in [contact-removal.md](../../../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-removal.md), §1.

Thus the positive tempered measure
\(\mathsf D_{2m,P}=\mathsf W_{2m,P}-\mathsf S_{2m,P}\)
constructed in [schwinger-measure.md](../../../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md), §3, is unaffected by withdrawal of (F1).

## 5. Pass to the actual infinite state and actual field subsequences

First fix a finite source. Enlarge finite free graphs to the prescribed infinite free state. All source moments and MGFs converge because the source is bounded by its fixed \(\ell^1\) coefficient mass. Hence (3.2)–(3.4) pass without a uniform-in-volume root factorization theorem.

Next fix \(L\) and a nonnegative Schwartz \(h\). The weights \(\Gamma_L^{-1}h(x/L)\) are absolutely summable. Removing a finite source cutoff changes the observable by at most the deterministic coefficient tail, so all moments and the displayed inequalities converge. There is no requirement that this fixed-\(L\) deterministic bound be uniform in \(L\).

Finally take any field subsequence \(\Psi_{L_j}\Rightarrow P\). The existing common moment bounds and all-moment passage give (3.2) for \(Y=X(h)\) under \(P\), for every fixed nonnegative Schwartz \(h\). In particular
\[
 q_P(h)=0\quad\Longrightarrow\quad
 \mathbb E_P X(h)^{2m}=(2m-1)!!\,V_P(h)^m
 \quad\text{for all }m.
 \tag{5.1}
\]
These passages use the inequalities themselves, so no Gaussian factor in the final Lee–Yang product needs to be separately identified.

For arbitrary real Schwartz \(f_1,\ldots,f_{2m}\), choose a common nonnegative Schwartz \(h\) with \(|f_i|\le a_i h\), as constructed in moment-transfer.md. The positivity of the Wick defect measure gives
\[
 \begin{split}
 |\mathsf D_{2m,P}(f_1,\ldots,f_{2m})|
 &\le\left(\prod_i a_i\right)\mathsf D_{2m,P}(h,\ldots,h)\\
 &\le\left(\prod_i a_i\right)
  \binom{2m}{4}(2m-5)!!\,V_P(h)^{m-2}q_P(h).
 \end{split}
 \tag{5.2}
\]
This is the required signed mixed-moment budget. It asserts no pointwise or measure inequality with \(\mathsf Q_4^I\otimes\mathsf S_{2m-4}^{I^c}\).

If \(\mathsf Q_{4,P}=0\), then \(q_P(h)=0\) for every positive envelope. Equation (5.2) makes all mixed even moments Wick; odd moments vanish. The common exponential moment bounds give moment determinacy for each real linear combination, hence the evaluation family and the field law are Gaussian. The converse follows directly from the Gaussian fourth cumulant. This proves the displayed Gaussianity equivalence.

The argument includes a Gaussian field with covariance contact, and the purely white-noise case. It does not require Euclidean rotations, separated analyticity, a scaling exponent or a unique field limit.

## 6. Dependency repair and verification boundary

- In schwinger-measure.md, the old (1.2) and (6.1) are removed as active assertions. Wick domination is now supplied directly by (4.1)–(4.2), and the Gaussianity criterion uses (3.2) and (5.2).
- The old scalar budget (6.3) has the correct type of Gaussian spectator, but its previous derivation was invalid. It is now replaced by (3.2), which improves its numerical coefficient from \(3/2\) to 1.
- The old review-schwinger-measure.md is retained as a historical error record, with a prominent withdrawal of the affected sections. Its positive-measure, contact and tensor-limit calculations are not discarded.
- reflection-deficit.md and compact-detector.md retain their detection conclusions after this explicit replacement. Their use of Gaussianity equivalence is updated. The finite smooth-packet certificate needs only that a positive signed fourth cumulant contraction rules out a Gaussian law.
- The rotation proof requires ordinary Wick domination, exact pair recursion and contact normal ordering, rather than (F1). Its analytic/rotation conclusions remain intact; the final Gaussianity-detection consequence now uses this repair.
- The common OS moment bounds, strong field tightness, covariance regularity, actual overlap comparison and almost-sure random-domain uniqueness do not use (F1).

Sources read directly: ADC v4 §6.3 and its literal displayed (6.44); Newman–Wu v3 §1, Definition 6, Theorem 7 and Proposition 13; the fixed peer repair linked in §1. Newman’s original 1975 PDF and publisher endpoints did not become accessible in this reading; their contents are not claimed read. The weighted finite Lee–Yang theorem and the needed product scope were verified in the accessible primary Newman–Wu manuscript.

The exact failing values and finite positive-path certificate are saved in check/gaussian_detection_repair.json. The replacement argument is independently checked in [review-gaussian-detection-repair.md](review-gaussian-detection-repair.md). The original fixed-power, non-Gaussian full conformal limit remains open.
