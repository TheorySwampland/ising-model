# Complete nonauthor review of the physical cycle retained-margin counterexample

Unit **Ising 3.3.6**, batch 16. Reviewer: **Lacia / root**. Author: **/root/b16_cycle**. Date: 2026-10-09 UTC.

**Verdict: PASS for the complete frozen CF1–CF30 manuscript and every unnumbered claim within its stated finite, conditional, and source-cone scope. No mathematical amendment is required.** The universal retained inequality \(\mathcal E_I+D_0\le2K\) is false. The finite witness, physical cone membership, dense positive-source family, persistence statements, and necessary compensation coefficient are established. No contradiction to the original critical cubic-lattice scaling-limit proposition is established.

The accepted [main manuscript](../work/batch16-cycle-retained-margin-counterexample.md) has **23,164 UTF-8 bytes / 438 LF**, SHA256 **98111d27e882778e97aaf72c5a9929b7f36f3e2c89e658ec6f803130f5efb337**, Git blob **477564ffdcf2c7bec3574ac93a51dd503ac5ac8f**. The [author freeze](../input/batch16-cycle-author-freeze.json) embeds that exact complete body. The [review intake](../input/batch16-cycle-review-intake.json) records source and artifact identities and actual reading scopes.

## 1. Independence, timing, and complete reading

Root assigned the physical CB35 source-cone question and supplied no construction, parameter choice, transfer calculation, or sign estimate. The author reported \(n=256,t=31/32\). Root then independently derived a closed finite-cycle magnetization formula and summed the actual correlation row, and executed one rational check before reading author code and before the final author freeze. No part of that derivation or computation was supplied to the author. This is a nonauthor review of a disclosed candidate, not a blind or separately discovered counterexample.

Root read one 22,985-byte unfrozen preview, SHA256 e4e7f34f3cc9fbf81b71197460967e9a0229099d0524565180b3a16e7b73e293. After the announced freeze, root read the complete accepted 438-LF body afresh. The preview is not the accepted object. The author's clarification of the window definition and previous-vertex domain in the leaf formula occurred before freeze; root requested no amendment.

The complete source index, development record, execution history, both saved author programs, and freeze metadata were read. The saved rational output was inspected as a complete structured record with all 21 labels and relations. Its large exact integer strings were preserved and identified, not described as manually transcribed. The three current-peer archive entries were checked against their content hashes and the initial immutable tree, and their scope metadata was read. Their complete mathematical bodies were not freshly read by root for this review, and none is a premise.

The complete B15 CB proof and review were already read in B15. Root authored that prior review, so its reuse is not an additional independent vote. This review freshly read CB LF 307–475, the complete physical cone and finite refinement/envelope sections needed here. It also freshly read B14 CC LF 1–217, complete Sections 1–4, and its nonauthor review LF 1–142, complete Sections 1–4, for the exact block assembly and bridge coefficient. The old GHS primary ancestry and later CC transfer sections were not newly audited. No primary-paper theorem is a new premise of this finite counterexample.

The governing task remains in force. Only new root review/check files were written. No author manuscript, earlier proof, other unit, or governing input was changed.

## 2. CF1–CF11: actual source, covariance, and projection

The graph is a finite simple cycle, and
\[
 \tanh\!\left(\tfrac12\log63\right)
 =\frac{63-1}{63+1}=\frac{31}{32}.
\]
Every original source weight is 1 and every original vertex is observed. There are no pins or fields. The graph's free spin sum is not a free cubic box at \(\beta_c\).

For two independent copies, \(q_i=\sigma_i\tau_i\) has mean zero, covariance \(G_{ij}^2\), and \(E[XX'q_i]=F_i^2\). Full spin support gives full overlap support: each prescribed overlap pattern is realized by positively weighted replica pairs. Hence \(c\) and every nonempty principal covariance are SPD. The inverse quadratic form is the genuine squared \(L^2\) projection norm of \(XX'/C\), multiplied by \(C^2\).

The high-temperature expansion has two even edge subsets. Distinct pair endpoints have the two complementary arcs; coincident endpoints give the vacuum expression. Thus
\[
 G_j=\frac{t^j+t^{n-j}}{1+t^n},\qquad 0\le j<n,
\]
including \(G_0=1\). Geometric summation gives \(F=k/d\), \(C=nF\). Squaring before summation gives
\[
 S_c=\frac{(1+t^2)(1-t^{2n})/(1-t^2)+2nt^n}{(1+t^n)^2}
 =k\frac{1+d^2}{2d}+\frac n2(1-k^2).
\]
This is CF9. Since \(c\mathbf1=S_c\mathbf1\) and \(p=F^2\mathbf1\), the exact full-window energy is \(\mathcal E=nF^4/S_c\), and \(D_0=nF^3\). No asymptotic, diagonal-free, or modified covariance was inverted. Common division by \(F^4>0\) gives CF11 and preserves every ratio and sign.

The obstacle statement follows directly from \(c^{-1}p=(F^2/S_c)\mathbf1>0\). For \(h\ge0\), the increment \(2h^Tc^{-1}p+h^Tc^{-1}h\) is nonnegative, so \(p\) minimizes the obstacle. This transfers the same retained-margin failure to that obstacle. It does not identify the complete nonlinear posterior with its linear projection.

## 3. CF12–CF16: exact finite fourth derivative

The transfer matrix distributes half the magnetic field to each endpoint of an edge; around the cycle this is exactly \(hX\). The omitted \(\cosh J\) factors cancel from the normalized trace. Both eigenvalues are retained. Their product is \(4t\), and near zero
\[
 \lambda_\pm(h)=(1+t)\bigl(\cosh h\pm\sqrt{d^2+\sinh^2h}\bigr)
\]
are positive and analytic. Therefore the logarithm is exactly \(\ell(ny(h))\), with the \(y,\ell\) in CF13, \(\ell'(0)=k\), and \(\ell''(0)=q=1-k^2\).

The square-root expansion uses \(\sinh^2h=h^2+h^4/3+O(h^6)\). Taking the logarithm gives \(y(h)=h^2/(2d)+(d^2-3)h^4/(24d^3)+O(h^6)\). The displayed numerator identity after subtraction of the quadratic-square term is correct. Since \(y\) is even, the fourth chain rule gives
\[
 C=\frac{nk}{d},\qquad
 \kappa_4(X)=nk(d^{-1}-3d^{-3})+3qn^2d^{-2}.
\]
This proves CF15 and agrees with the independently summed second moment. Multiplication by \(-1/2\), then division by \(F^4\), proves CF16. Removing the smaller transfer eigenvalue would lose the positive loop contribution in \(\kappa_4\); that approximation has not been made.

Root's independently derived expression uses \(\chi=d^{-1}\), \(r(h)=\lambda_-(h)/\lambda_+(h)\), and
\[
 m_n(h)=\frac1n\frac{d}{dh}\log E e^{hX}
 =\frac{\sinh h}{\sqrt{\sinh^2h+\chi^{-2}}}
      \frac{1-r(h)^n}{1+r(h)^n}.
\]
At zero, \((\log r)''=-2\chi\). The first factor has first derivative \(\chi\) and third derivative \(\chi-3\chi^3\); the second has value \(k\) and second derivative \(n\chi(1-k^2)\). This independently gives
\[
 C=n\chi k,\qquad
 \kappa_4=n(\chi-3\chi^3)k+3n^2\chi^2(1-k^2).
\]
The [reviewer checker](../check/batch16-independent-cycle.py) uses these exact rational formulas and separately sums all 256 \(G_j\) and \(G_j^2\), without importing author code. Its [one saved run](../check/batch16-independent-cycle.json) certifies
\[
 \frac{20007}{10000}
 <\frac{\mathcal E+D_0}{K}
 <\frac{20008}{10000},
 \qquad 2K-\mathcal E-D_0<0,
\]
and \(K>0\), \(\mathcal E<2K\), \(\mathcal E+D_0<3K\). The displayed decimal \(2.0007160186487891756\ldots\) is not used to decide a sign.

## 4. CF17–CF22: hand-checkable sign and denominators

Putting the three quartic quantities over their common positive denominator gives
\[
 \frac{2K-\mathcal E-D_0}{F^4}
 =\frac{a}{k^4B_*}
   \left(\{k(3-z-k^2)-3qa\}\{k(1+z)+qa\}-2k^4\right),
\]
where \(B_*=k(1+z)+qa>0\). Expansion using \(q=1-k^2\) gives exactly
\[
 N=q(3k^2-ak^3-3qa^2)
   +z\{k^2(1+q)-4kqa\}-k^2z^2.
\]
The mixed coefficient \(4\) and both powers in the quadratic loop term are correct. Its sign is the sign of the actual remainder.

The binomial proof of \(1/3<t^{32}<1/2\) is valid. The first two terms give the reciprocal lower bound. For its upper bound, the terms after \(1/3!\) are at most \((1/4!)\sum_{r\ge0}5^{-r}\), giving \(87/32\), and multiplication by \(32/31\) is still below 3. Taking eighth powers yields \(1/6561<P<1/256\).

These estimates imply
\[
 k>99/100,\qquad 1/2000<q<1/64,\qquad 4<a<5,\qquad z=1/3969.
\]
The lower bound on \(q\) correctly keeps the upper bound on its denominator. The displayed integer comparison \(524288000>433347489\) is exact.

Replace \(3k^2\) by 3 and \(k^2(1+q)\) by \(1+q\), and remove only negative terms. Since \(ak^3>4(99/100)^3>19/5\), this gives
\[
 N<q(3-ak^3)+z(1+q)
   <-\frac1{2500}+\frac1{3000}
   =-\frac1{15000}.
\]
This is a strict rational hand proof; no numerical supplement is needed for the basic counterexample.

Subtracting gives the two CF22 brackets. Their signs are paid by
\[
 (99/100)(1-1/3969)-15/64>0
\]
for \(K-D_0\), and the same lower bound with \(5/64\) for \(\mathcal E-D_0\). Thus \(K>D_0>0\), \(\mathcal E>D_0\), and the later denominator is positive. These signs are proved directly for the example and do not rely on GHS.

## 5. CF23–CF25: finite positive atomic membership

The homogeneous periodic matrix has row sum \(d\), so
\[
 H_0(F\mathbf1)=H_0((k/d)\mathbf1)=k\mathbf1=kw>0.
\]
This is the exact source-cone test. The arc interpolation
\[
 f(s)=\frac{\cosh(s-\ell/2)}{\cosh(\ell/2)}
\]
gives the same conclusion independently: the incoming derivative is \(+d\), the outgoing derivative is \(-d\), and the downward jump is \(2d\). Its distributional source is \(2d\sum_j\delta_{j\ell}\); multiplying by \(F=k/d\) restores the literal unit source. No signed atom, derivative-only relaxation, or nonnegative-edge-amplitude surrogate is used.

The accepted finite CB subdivision preserves the old spin law and source, hence \(K,D_0\), and enlarges the observed projection space. Its Schur residual is nonnegative, giving \(\mathcal E_\infty\ge\mathcal E\). Therefore the already negative finite remainder bounds the envelope remainder from above. CB35 is refuted on a finite positive atomic measure; treating a continuous uniform source as atomic is unnecessary.

## 6. CF26–CF28: physical family and exact limit scope

For fixed \(A>0\), the family has \(t_n=e^{-2A/n}\), \(d_n=\tanh(A/n)\), \(k=\tanh A\), and physical weight \(w_i=d_n/k>0\). The vertex response is exactly 1. Common quartic homogeneity converts the earlier unit-source formulas to this family. Since \(nd_n\to A\) and \(d_n^2\to0\), the exact finite formulas give CF27, with positive limiting denominators, and
\[
 R_{\rm dens}
 =\frac{Aq}{k^4(k+qA)}
    \{3k^2-Ak^3-3qA^2\}.
\]
For \(A\ge4\), \(k>3/4\) and \(Ak>3\). The bracket is \(k^2(3-Ak)-3qA^2<0\). Hence every sufficiently large finite \(n\) at that fixed \(A\) has a negative remainder. This proves the family for every fixed circumference \(L=2A\ge8\).

The profiles also converge uniformly to 1, with essential supremum of their derivative bounded by \(d_n\to0\). This pays the CB30 integral interpretation; the vertex jumps are already the source atoms. The exact finite expressions alone suffice.

This limit changes graph size and coupling. It is not a mesh limit of the original fixed-coupling cubic model. The two literal finite trials have their stated different parameters and are not asserted to have the same circumference.

## 7. Persistence, actual block assembly, and the necessary coefficient

Finite moments are analytic in finite couplings and polynomial in source weights, while full support keeps \(c\) SPD. The strict negative remainder therefore persists under small heterogeneous perturbations within positive couplings and weights.

Any finite source-free subdivision with preserved transmission product leaves the old source law unchanged and can only enlarge its observed energy. For a source-free leaf \(u\) at \(v\), the stated relation
\[
 c_{uj}=r^2c_{vj},\qquad p_u=r^2p_v
\]
is correctly restricted to previous vertices \(j\ne u\). The covariance Schur response residual is zero, and its conditional overlap variance is \(1-r^4>0\). Thus the full energy remains unchanged. The source law and all old source responses remain unchanged, and the new contribution to \(D_0\) is zero. Repeated leaf removal proves the finite-tree statement. Small positive source weights on a fixed finite attached tree preserve the strict failure by continuity.

CC9 uses actual effective nonnegative block sources and gives
\[
 \mathcal E-D_0=\sum_B(\mathcal E_B-D_{0,B}),\qquad
 K-D_0=\sum_B(K_B-D_{0,B}).
\]
A uniform cycle bound with a common \(\alpha>2\) would also cover bridge blocks through their already proved coefficient 2, and summation would give \(\mathcal E+(\alpha-1)D_0\le\alpha K\). This is the conditional statement in CF29, with no cycle-count loss and no substituted block variance.

Dividing the positive CF22 brackets gives CF30's ratio. Its lower bound can be paid independently using the reviewer check without rerunning the author's certificate. The exact checked inequality is \((\mathcal E+D_0)/K>2+7/10000\). Also, from CF16 and \(k>99/100\),
\[
 \frac K{D_0}<\frac3{2k^2}<\frac{20}{13},
 \qquad \frac K{K-D_0}>\frac{20}{7}.
\]
Consequently
\[
 \frac{\mathcal E-D_0}{K-D_0}-2
 =\frac{\mathcal E+D_0-2K}{K-D_0}
 >\frac7{10000}\frac{20}{7}=\frac1{500}.
\]
Thus a sufficient universal block coefficient must exceed \(1001/500\). The approximately \(2.0021641612558203\) value in the manuscript is consistent with its exact formula; no decimal is required for the lower bound.

The attempted amplification is correctly excluded. Requiring response 1 on both blocks makes both effective shared-vertex weights \(d/k\). CC6 then requires actual global weight \(2d/k-1<0\). Blockwise positive source choices cannot be glued while ignoring this global constraint. Therefore the retained-margin failure supplies neither a bare-cactus coefficient-two counterexample nor an unbounded cactus coefficient.

The earlier unicycle theorem \(\mathcal E+D_0\le3K\) remains valid. It is not the stronger condition \(\mathcal E+2D_0\le3K\) required by a hypothetical residual coefficient \(\alpha=3\). The manuscript correctly leaves every universal sufficient coefficient, including 3, unproved.

## 8. Execution and final acceptance

The author's first fixed trial was positive, its second was the negative witness, and its third was a separate rational certificate. The saved second program matches the exact source in its execution history. The final freeze binds all eight companion artifacts. Root checked those identities and did not rerun an author program.

Root's one independent mathematical execution used the disclosed candidate and separately derived closed magnetization formula before author-code inspection. It is counted once. The later metadata, source-identity, and structured-output inspections are not new model computations. No previous-batch mathematical checker was executed. The first attempt to write this report failed at Python parsing because a triple-prime mathematical expression collided with the temporary string delimiter; it made no file change. The corrected writer used a safe delimiter. This was a recording failure, not a mathematical check or manuscript amendment.

| Accepted assertion | Complete review result |
| --- | --- |
| CF1–CF5 | Actual finite graph, full original source and overlap window, precise universal negation: PASS |
| CF6–CF11 | Exact pair law, constant-mode inverse, common quartic scaling, and obstacle interpretation: PASS |
| CF12–CF16 | Both transfer eigenvalues, finite derivatives, loop contribution, and fourth deficit: PASS |
| CF17–CF22 | Common numerator, hand rational certificate, and positive compensation denominators: PASS |
| CF23–CF25 | Strict source-cone membership and finite positive-atomic CB35 failure: PASS |
| CF26–CF28 | Fixed-circumference physical family and eventual finite negative sign for every \(L\ge8\): PASS |
| CF29–CF30 and Section 8 | Perturbation, subdivision, tree persistence, block-source constraint, necessary coefficient, and failed amplification: PASS |
| Source and failure scope | Current-peer prefixes remain routing only; no negation of the original cubic critical problem: PASS |

The accepted result resolves the universal coefficient-two retained cycle criterion negatively. The bare-cycle bound, balanced source class, and unicycle coefficient 3 retain their established scope. A larger sufficient compensated coefficient on the actual source cone, or a different source-preserving mechanism on the many-loop original graph, is still needed. Fixed-power scaling, full-mesh and Schwartz-moment convergence, a non-Gaussian limit, the complete OS package, and full Möbius covariance remain unresolved.
