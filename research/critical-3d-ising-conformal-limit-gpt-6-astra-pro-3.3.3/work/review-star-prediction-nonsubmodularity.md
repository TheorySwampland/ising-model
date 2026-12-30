# Complete independent review: star prediction nonsubmodularity

Adopted in Ising 3.3.3, batch 58. Root read all 134 author LF, all 148 review LF, the full 98-LF checker and 362-LF output, all ledgers/freezes and the one-run report. Root is an author contributor; the independent reviewer performed the one exact replay. [Frozen objects](../input/conditional-likelihood-intake/frozen-manuscripts.json) and [calibration](../checks/conditional-likelihood-star/README.md).

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: current_six_degree_continuation. The complete reviewed author v1 is prediction-star-counterexample/star-prediction-nonsubmodularity.md, 6,429 UTF-8 bytes / 134 LF, SHA-256 bd6c274fef5aaf778ecbfc0ad59a780031c8f2d7900c178bf6d2ddb6d64a9f0d, Git blob b5fb23cd377ae58f2cce59d2c6665ae90e814a76.

**Verdict: PASS for ST1–ST13 within the declared finite-graph scope. No mandatory mathematical correction is requested.** The question-marked submodularity inequality ST2? is rigorously disproved on its specified zero-field ferromagnetic star. The author does not claim that this disproves the weaker original-current-hit comparison CL8?, the designated-hit curvature condition CL18, or recovery in the full critical infinite state.

The reviewer had no pre-freeze mathematical contribution to ST. Root supplied the star, concrete parameters and conditional-gain construction; retained_profile_continuation derived the general rational family and the independent spin-enumeration calibration. Both are author-side contributions. Independence of the two computational derivations does not make either author an independent reviewer. The present reviewer read all 134 LF, all 98 LF of the fixed checker, its entire 362-LF output, and the complete source ledger and freeze. The original artifacts were left unchanged.

## RST1. The conditional experiment is the original tree law

The original graph is a four-vertex free star with three strictly positive finite pair couplings and zero fields. Define \(X=\sigma_0\) and the edge products \(\epsilon_j=\sigma_0\sigma_j\). The map from \(X,\epsilon_1,\epsilon_2,\epsilon_3\) to all four spins is bijective. Its Gibbs weight is proportional to \(\exp(\sum_jJ_{0j}\epsilon_j)\), so \(X\) is fair and independent of the three independent edge products. Their means are \(r,t,t\), respectively. This is an exact coordinate representation of the original Ising measure.

Given \(\sigma_1=s\), \(E[X\mid\sigma_1=s]=rs\), while the two unused edge products remain independent of \(X\) and of this record. Thus each subsequent observation has the declared binary channel \(Y=X\epsilon\), with its own independent mean-\(t\) edge product.

For a generic binary prior \(E X=m\), direct summation gives
\[
 P(Y=\eta)=\frac{1+mt\eta}{2},\qquad
 E[X\mid Y=\eta]=\frac{m+t\eta}{1+mt\eta}.
 \tag{RST1}
\]
Both conditional atom probabilities are strictly positive for the stated finite parameters. Since \(Y\) takes only two values, its centered conditional regression is exactly affine:
\[
 \operatorname{Var}(E[X\mid Y])
 =\frac{\operatorname{Cov}(X,Y)^2}{\operatorname{Var}Y}
 =\frac{t^2(1-m^2)^2}{1-t^2m^2}=k_t(m).
 \tag{RST2}
\]
The covariance is \(t(1-m^2)\), and the denominator is \(1-t^2m^2>0\). No Gaussian approximation or inequality has replaced this binary identity.

## RST2. The averaged set defect has exactly the stated conditional formula

Write the defect as the incremental gain from leaf 3 after observing leaves 1 and 2, minus its gain after observing leaf 1 alone. The first gain is the actual average of \(k_t(m_{\sigma_2})\), and the second is \(k_t(r\sigma_1)\).

Global spin flip interchanges the two equally likely values of \(\sigma_1\). It changes every posterior mean's sign and leaves \(k_t\), which is even, unchanged. Consequently computing the two gains on the \(\sigma_1=+1\) branch gives the same result as their full original-law average. This is not conditioning on an atypical event to replace the required expectation. Substitution of RST1 yields exactly ST5, with probabilities \((1\pm rt)/2\).

For a submodular set function, the choices \(A=\{1\}\), \(i=2\), \(j=3\) require
\[
 P(A\cup\{i,j\})-P(A\cup\{i\})-P(A\cup\{j\})+P(A)\le0.
\]
Thus a strictly positive value of the author's defect really does violate set submodularity, with the correct sign and common background.

## RST3. Independent reconstruction of the full analytic parameter family

Set \(u=r^2\), \(v=t^2\), \(a=rt\), so \(a^2=uv\). With \(m_\eta=(r+t\eta)/(1+a\eta)\), direct subtraction of squares gives
\[
 1-m_\eta^2=\frac{(1-u)(1-v)}{(1+a\eta)^2},\qquad
 1-vm_\eta^2
 =\frac{(1-v)(1+v+2a\eta)}{(1+a\eta)^2}.
 \tag{RST3}
\]
Multiplying \(k_t(m_\eta)\) by its actual atom probability \((1+a\eta)/2\) therefore gives the average
\[
 \frac{v(1-u)^2(1-v)}{2}
 \sum_{\eta=\pm1}\frac1{(1+a\eta)(1+v+2a\eta)}.
\]
The common denominator of the sum is
\((1-uv)((1+v)^2-4uv)\). Its numerator is
\[
 (1-a)(1+v-2a)+(1+a)(1+v+2a)
 =2(1+v+2uv).
\]
This proves ST6. Subtracting \(v(1-u)^2/(1-uv)\), the remaining numerator reduces to
\[
 (1-v)(1+v+2uv)-((1+v)^2-4uv)
 =2v\big((3-v)u-(1+v)\big).
\]
Hence ST7 follows exactly:
\[
 D(r,t)=
 \frac{2v^2(1-u)^2((3-v)u-(1+v))}
 {(1-uv)((1+v)^2-4uv)}.
 \tag{RST4}
\]
The domain \(0<r,t<1\) gives \(1-uv>0\) and
\[
 (1+v)^2-4uv=(1-v)^2+4v(1-u)>0.
\]
All other factors outside the displayed affine sign factor are positive. Therefore
\(D>0\) is equivalent to \(u>(1+v)/(3-v)\), exactly ST8. Since this threshold lies strictly between zero and one for every \(0<v<1\), the positive-defect region contains finite positive couplings for every such weak-edge parameter. No asymptotic infinite-field limit is required.

The result refutes universal submodularity under zero field, ferromagnetism and maximum degree three. It does not state that all choices of \(r,t\) have this sign; RST4 explicitly gives the opposite sign below the threshold and zero on it.

## RST4. Exact finite fixture and the integer normalization

For \(r=9/10,t=1/2\), the Gibbs edge-weight ratios are \(e^{2J_{01}}=19\) and \(e^{2J_{02}}=e^{2J_{03}}=3\). Factoring one common \(e^{-J_{0j}}\) per edge from the unnormalized Gibbs weight gives precisely the integer weights of ST10. With the center spin fixed, their total is \((19+1)(3+1)^2=320\); summing both center values gives 640.

This integer normalizer belongs to that rescaled spin weight. It is not the normalized current partition of HP. The atom formula ST11 follows directly by squaring the conditional mean in each observed atom and multiplying by that atom's probability.

I independently checked the conditional updates and rational gains in ST9:
\[
 (m_+,m_-,p_+,p_-)
 =\left(\frac{28}{29},\frac8{11},\frac{29}{40},\frac{11}{40}\right),
\]
\[
 k_t(r)=\frac{361}{31900},\quad
 k_t(m_+)=\frac{1083}{723260},\quad
 k_t(m_-)=\frac{1083}{16940}.
 \tag{RST5}
\]
Their weighted mean is \(358473/19203800\). Adding the first gain to \(P(\{1\})=r^2\) gives \(262/319\); adding the averaged second gain gives \(50567/60200\). Thus all four energies are

| Observed set | Exact original prediction energy |
| --- | ---: |
| \(\{1\}\) | \(81/100\) |
| \(\{1,2\}\) | \(262/319\) |
| \(\{1,3\}\) | \(262/319\) |
| \(\{1,2,3\}\) | \(50567/60200\) |

Subtraction yields
\[
 D(9/10,1/2)=\frac{141151}{19203800}>0,\qquad
 P(\{1,2,3\})-P(\{1\})=\frac{361}{12040}.
 \tag{RST6}
\]
These signs are exact rational statements.

## RST5. Complete checker review and exactly one calibration execution

The checker has two calculation paths. The spin path enumerates all \(2^4=16\) configurations, forms their integer edge weights, groups them by each of the four observed sets, and computes the squared conditional-mean energy with Fraction arithmetic. It uses no posterior formula, ST7 sign criterion or current occupation cutoff. The binary path independently evaluates RST1–RST4 at the prescribed rational parameters. The main function compares their energies and defect, then checks the weaker current comparison.

I read all 98 LF of the program and all 362 LF of its original output, including all sixteen spin weights and all eighteen observed-atom rows. The spin rows occur in spin-flip pairs with weights \(171,57,57,19,9,3,3,1\) as a multiset on each center-spin half. The two-observation atoms have masses \(232,88,88,232\) and signed target numerators of absolute values \(224,64,64,224\), in their displayed sign order. The three-observation atom masses are \(172,60,60,28,28,60,60,172\), with corresponding target magnitudes \(170,54,54,10,10,54,54,170\). These are the original weighted spin sums, not a proxy distribution.

The program writes beside its own file and has an explicit frozen-directory guard. Therefore I copied its exact bytes to the new reviewer calibration directory and ran that copy once with:

    uv run --no-project python -B review-star-prediction-nonsubmodularity/calibration/check-star-exact.py

All assertions passed. The generated 5,677-byte / 362-LF output is exactly byte-equal to the frozen author output, SHA-256 76d18a243de191d16afb2e69f7749d435e8c51a3804f532973fc7271de8c0c7e, Git blob 076e8ecc7108d2d873eb4729acad31e40672dac4. This equality covers every atom and rational value, beyond the displayed success message. The original checker, output and freeze were not executed in place or overwritten. No additional parameter or graph search, six-vertex diagnostic, or second mathematical calibration run was performed.

## RST6. The actual double-vacuum comparison remains strictly compatible

For the repeated physical label \(0,0\), HP's first source parity is empty but the root is retained. Both currents are vacuum currents. On a tree, removing an edge partitions the source-free graph into two pieces, forcing that edge's current occupation to be even. The parity constraints therefore leave independent even occupations on all edges, with normalized mass \(J^{2k}/((2k)!\cosh J)\).

For one edge, the probability that both independent currents have occupation zero is \(\operatorname{sech}^2J\). Thus the union edge is present with probability \(\tanh^2J\), and these union events are independent across edges. On this star the root component hits \(\{2,3\}\) exactly when one of those two weak edges is present. Since \(G_{00}=1\), the original weighted hit is
\[
 H_{00}(\{2,3\})=1-(1-t^2)^2=\frac7{16}.
 \tag{RST7}
\]
The strong leaf does not alter that event. Together with RST6, the actual common-background gain is \(361/12040<7/16\). ST13 therefore explicitly satisfies CL8? on this fixture.

The submodular shortcut compares a conditional gain with other prediction gains. CL8? compares it with an original current hitting mass, which may be much larger. The two comparisons are different; failure of the former does not imply failure of the latter. The specified-hit curvature reduction in CL18 is likewise not identified with submodularity of \(P\).

## RST7. Sources, role and final scope

The analytic star proof and its original spin enumeration are self-contained. The [immutable HP source](https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) fixes the normalized current and repeated-root conventions used in RST6. Its exact 474-LF snapshot was fully read immediately before this review during the separate complete CL review; its unchanged identity was reverified here. The complete 262-LF CL author was also independently reviewed immediately beforehand. Those full readings are retained as historical same-object readings, not recounted as a second fresh complete read for ST.

The accompanying ledger binds the exact ST author, checker, output, source ledger, freeze and administrative builder, as well as the unchanged HP/CL context. The administrative builder was hashed only and was not executed or treated as proof. The prior CL independent review is bound separately to preserve that historical reading and role. All seven entries within the ST author freeze were independently verified before review and rechecked unchanged at this review's freeze.

This finite star has fixed unequal couplings \(\tfrac12\log19,\tfrac12\log3,\tfrac12\log3\). The result makes no claim at uniform \(\beta_c\), in the full infinite critical state, or on a specified Gaussian strip. It does not settle the aggregate current-inflation payment, the common CS high-strength tail, microscopic-plane recovery, a positive Binder amplitude or the original non-Gaussian conformal scaling limit. Its rigorous contribution is the analytic family and exact original-law certificate showing that general prediction submodularity is unavailable as a shortcut.
