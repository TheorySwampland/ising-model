# Independent review: finite-tree median tensors and the actual-output budget

Ising 3.3.5. Independent nonauthor, nonblind mathematical review of the frozen batch 28 author manuscript. Reviewer: /root/scale_review24. Review date: 2026-10-09 UTC.

## 1. Exact object, independence, and verdict

**Verdict: PASS for TM1–TM34 and the accompanying unnumbered arguments, under their stated finite-tree and constructed-family hypotheses. No mandatory mathematical or textual amendment was found.**

**Reviewed object:** [batch28-posterior-tree-median-budget.md](posterior-tree-median-budget.md).

The reviewed main has 22,854 bytes and 428 LF, SHA-256 143c988286a642c8d454f24c75d673be57c6402640a6401040b3e29487aa7ef1, git blob 292dd4012954e84d5bb04785d2f54eb96654ec62. Its freeze receipt has 4,459 bytes and 38 LF, SHA-256 70014d72b1e05f17f80234c5de7bf109de41e8e99cd39da90c35db20c25c320a, git blob 686ef3b97d1d75a5bf2dc40b152faf492a7e2223.

I read the entire main in complete, untruncated ranges LF 1–220 and 221–428, and the entire freeze receipt LF 1–38, before issuing this verdict. I independently recalculated the median identities, all occurrence and source terms, all four initial/geometric bounds, the actual innovations estimate, and the final normalization. The author draft number identifies this frozen body; adoption or publication numbering supplies no mathematical assumption.

I did not participate in TM author development. The author is posterior_budget25. Root's proposal to retain an actual posterior mean-square estimate, and root's subsequent scope checks, are author contributions and do not supply an independent-review vote. A newly assigned nonauthor auxiliary reviewer, /root/scale_review24/tree28_median_audit, separately checked only main LF 1–198, TM1–TM16, and reported no required correction. Its limited scope is recorded explicitly; the remainder of this report rests on my own complete reading and calculations.

The accepted results are an exact finite-tree formula with all repeated physical occurrences, an obstruction to one specified coarse geometric payment, and an actual-output budget for the same explicit binary-tree family. The obstruction is not an actual posterior counterexample. No general-tree relative posterior budget or original three-dimensional scaling-limit result is accepted or claimed here.

## 2. Finite physical tree and all-field regressions: TM1–TM5

The graph, couplings, source, and rates remain fixed when the fields or observation strength change. Finite couplings and finite real fields give a strictly positive Gibbs probability to every spin configuration. Thus both events conditioning a physical spin to +1 or -1 have positive probability, and every physical spin variance is positive.

At zero field, rooting the tree gives a fair root spin and independent edge spin products with means \(r_e=\tanh J_e\). The product along the unique path yields TM1, including a path with a zero-coupling edge and the diagonal \(G(x,x)=1\). In particular \(F=Gw\) in TM2 is the correlation with the one physical source \(X=\sum_xw_x\sigma_x\). The source need not be observed.

For an oriented edge with descendant cavity field \(a\), the coefficient of the parent spin in the conditional mean is
\[
 b_e(a)=\frac{\tanh(a+J_e)-\tanh(a-J_e)}2
       =\frac{\sinh(2J_e)}{\cosh(2a)+\cosh(2J_e)}.
\]
It belongs to \([0,r_e]\): the denominator is at least \(1+\cosh(2J_e)\), and the ratio at that denominator is \(\tanh J_e\). At \(J_e=0\), the coefficient is exactly zero. The conditional Markov property composes affine regressions along a path, so
\[
 0\le\beta_{x\mid b}\le G(x,b).
\]
The two conditional means \(\alpha_{x\mid b}\pm\beta_{x\mid b}\) lie in \([-1,1]\). Because the slope is nonnegative, this is precisely the asserted bound \(|\alpha_{x\mid b}|+\beta_{x\mid b}\le1\).

Taking covariance with the conditioning spin gives
\[
 \operatorname{Cov}_h(\sigma_x,\sigma_b)
 =\beta_{x\mid b}\operatorname{Var}_h\sigma_b.
\]
For a vertex \(v\) on the path from \(x\) to \(b\), the tower rule through \(v\) multiplies slopes. Covariance symmetry gives the second identity of TM5. These arguments also cover \(v=x\), \(v=b\), and coincident endpoints. They use no division by a slope or by \(G\).

Consequently
\[
 0\le\operatorname{Cov}_h(\sigma_x,\sigma_b)\le G(x,b)
\]
for all finite real fields on this same tree. This is a covariance-value comparison proved directly from the tree. No derivative inequality, ferromagnetic fourth-cumulant sign in mixed fields, or external DSS theorem is used in the later estimates.

## 3. Median and repeated-occurrence source differentiation: TM6–TM10

For \(b=\operatorname{med}(i,j,k)\), the labels unequal to \(b\) lie in different components of the tree with \(b\) removed. If a label repeats, that repeated label itself is \(b\). This elementary geometry is important: no repeated physical spin is replaced by independent conditional copies.

Write
\[
 \sigma_\ell-m_\ell
 =\beta_{\ell\mid b}(\sigma_b-m_b)+\varepsilon_\ell,\qquad
 E[\varepsilon_\ell\mid\sigma_b]=0.
\]
The residuals for nonmedian labels belong to different conditionally independent components, while \(\varepsilon_b=0\). The conditional expectation of every term containing a residual in the product of three centered spins is therefore zero. The remaining term gives TM6:
\[
 \kappa_3(\sigma_i,\sigma_j,\sigma_k)
 =\beta_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}
   [-2m_b(1-m_b^2)].
\]
For two repeated labels this reduces to
\(\kappa_3(\sigma_b,\sigma_b,\sigma_k)
=-2m_b\operatorname{Cov}(\sigma_b,\sigma_k)\);
for three repeated labels it is the ordinary binary-spin third cumulant.

Under \(h\mapsto h+zw\), differentiation inserts the full physical \(X\), even if part of its support has rate zero. Its conditional mean given \(\sigma_b\) has slope
\[
 c_b=\sum_xw_x\beta_{x\mid b},\qquad 0\le c_b\le F_b.
\]
The derivative of a conditional mean under the corresponding conditional Gibbs law is the conditional covariance. Taking the difference of the two conditioning values verifies TM8. Sources outside the component containing \(i\) have zero conditional covariance with \(\sigma_i\); the source at \(b\) is deterministic after conditioning. Thus \(v_{b\mid b}=0\).

The identity
\[
 \partial_zm_b=\operatorname{Cov}(X,\sigma_b)=c_b(1-m_b^2)
\]
implies
\[
 \partial_z[-2m_b(1-m_b^2)]
 =c_b[-2(1-m_b^2)(1-3m_b^2)]=c_bB_4(b).
\]
Differentiating the three regression factors and the binary cumulant produces exactly the four terms of TM9. No derivative of the newly appearing value \(c_b\) is called for in this first derivative.

All three source-leg positions are retained. With two observation labels equal to \(b\), their two derivatives of \(\beta_{b\mid b}=1\) are separately zero and the third source leg remains. With three labels equal to \(b\), all three source legs vanish. For example,
\[
 U_{bbk}=c_b\beta_{k\mid b}B_4(b)+B_3(b)v_{k\mid b},
 \qquad U_{bbb}=c_bB_4(b).
\]

At zero field the regressions have slopes \(G\), \(c_b=F_b\), \(B_3=0\), and \(B_4=-2\). This proves TM10 exactly:
\[
 U_{ijk}(0)=-2F_bG(i,b)G(j,b)G(k,b).
\]
It includes \(U_{bbk}(0)=-2F_bG(b,k)\) and \(U_{bbb}(0)=-2F_b\). Its initial sign follows from this formula and \(w\ge0\); it is not asserted for arbitrary posterior fields.

## 4. Exact source leg, real intercept, and zero correlations: TM11–TM12

Fix a source spin \(x\), let \(a=\operatorname{med}(x,i,b)\), and abbreviate
\[
 p=\beta_{x\mid a}\beta_{i\mid a},\qquad t=\beta_{a\mid b}.
\]
Conditioning the cumulant \(\kappa_3(\sigma_x,\sigma_i,\sigma_b)\) on \(\sigma_b\), the coefficient of \(\sigma_b\) in
\(\operatorname{Cov}(\sigma_x,\sigma_i\mid\sigma_b)\) is precisely \(v_{x;i\mid b}\). Hence
\[
 \kappa_3(\sigma_x,\sigma_i,\sigma_b)
 =-2pt^2m_b\operatorname{Var}\sigma_b
   +v_{x;i\mid b}\operatorname{Var}\sigma_b.
\]
Its median formula at \(a\), together with
\(\beta_{b\mid a}\operatorname{Var}\sigma_a
=t\operatorname{Var}\sigma_b\), instead gives
\[
 \kappa_3(\sigma_x,\sigma_i,\sigma_b)
 =-2ptm_a\operatorname{Var}\sigma_b.
\]
Canceling only the strictly positive finite-field variance, and using
\(m_a=\alpha_{a\mid b}+tm_b\), proves
\[
 v_{x;i\mid b}
 =-2\alpha_{a\mid b}
       \beta_{x\mid a}\beta_{i\mid a}\beta_{a\mid b}.
\]
The intercept is the true \(\alpha_{a\mid b}\), not \(m_a\). Its sign is not prescribed.

The repeated and endpoint cases have the correct literal meanings. If \(a=b\), or \(x=b\), or \(i=b\), the term is zero. If \(x=i\ne b\), then \(a=i\) and the formula becomes
\[
 v_{i;i\mid b}=-2\alpha_{i\mid b}\beta_{i\mid b},
\]
which is the coefficient of \(\sigma_b\) in
\(1-(\alpha_{i\mid b}+\beta_{i\mid b}\sigma_b)^2\).
If \(a=x\) or \(a=i\) without those other coincidences, the corresponding self-regression slope is simply 1. No endpoint is excluded.

For the geometric upper bound, put
\(A=G(x,a)\), \(B=G(i,a)\), \(C=G(a,b)\).
The three median arms give
\[
 G(x,b)=AC,\quad G(x,i)=AB,\quad G(i,b)=BC,
 \qquad ABC=\sqrt{(AC)(AB)(BC)}.
\]
All factors are nonnegative; the identity remains valid when an edge transmission is zero. Taking absolute values in TM11 and then weighted Cauchy–Schwarz gives
\[
 \begin{split}
 |v_{i\mid b}|
 &\le2\sqrt{G(i,b)}
       \sum_xw_x\sqrt{G(x,b)G(x,i)}\\
 &\le2\sqrt{F_bF_iG(i,b)}.
 \end{split}
\]
This proves TM12 without a ratio of correlations and without support restrictions on the source. A zero \(F_b\), \(F_i\), or \(G(i,b)\) creates no exceptional division case.

## 5. Complete tensor and the retained bias square: TM13–TM16

The definition of \(\mathcal T_q\) includes every ordered physical triple, with weight \(q_iq_jq_k\), also when some indices repeat. Squaring TM10 term by term gives \(\mathcal T_q(0)=4Z\). The restriction \(i\ne b\) in \(E_{\rm geom}\) is appropriate because the corresponding actual source derivative vanishes when \(i=b\).

Let the four terms in TM9 be the median term and the three source-leg terms. For the median term,
\[
 |c_b\beta_i\beta_j\beta_kB_4(b)|^2
 \le4F_b^2G(i,b)^2G(j,b)^2G(k,b)^2.
\]
For the \(i\)-leg,
\[
 |B_3(b)v_{i\mid b}\beta_j\beta_k|^2
 \le16m_b^2\mathbf1_{i\ne b}
 F_bF_iG(i,b)G(j,b)^2G(k,b)^2.
\]
Here \(|B_4|\le2\), \(|B_3|\le2|m_b|\), and TM12 are valid at all real fields. The four-term square inequality contributes the additional factor 4. Therefore the median coefficient is 16 and each retained-bias coefficient is 64, exactly as in TM15.

After replacing \(m_b^2\) by 1, the three ordered source sums become equal by permutation of \(i,j,k\). The median itself is symmetric under those permutations. This gives \(3\cdot64=192\), proving TM16.

These are upper bounds. Neither the removal of the intercept information in TM12 nor the removal of \(m_b^2\) in TM16 can be reversed. In particular a lower bound on the coarse positive sum does not lower-bound the actual posterior tensor, and no positivity assumption on a posterior source Gram matrix enters this argument.

## 6. Binary-tree row count, common rate, and resolvent source: TM17–TM21

The constructed family has \(L=4N\ge4\), all edges with \(r=2^{-1/2}\), and \(f^0_x=r^{d(x)}=G(x,o)\). Its identity \(2r^2=1\) is a property of this finite binary-tree construction. It makes no identification with a critical coupling on the original three-dimensional lattice.

For a vertex \(x\) at depth \(d\), put \(h=L-d\). A descendant level at distance \(\ell\) has \(2^\ell\) vertices, each contributing
\(r^\ell r^\ell=2^{-\ell}\) to the weighted row sum. It therefore contributes 1. An ancestor at distance \(a\) contributes
\(r^a r^{-a}=1\).
At distance \(k\ge1\) below that ancestor in its other child subtree, there are \(2^{k-1}\) vertices. Each contributes \(r^{a+k}r^{k-a}=2^{-k}\), so each such level contributes \(1/2\). There are \(h+a\) such levels. Thus the complete row count is
\[
 \begin{split}
 R_d&=h+1+\sum_{a=1}^d\left[1+\frac{h+a}{2}\right]\\
 &=L+1+\frac{dL}{2}-\frac{d(d-1)}4.
 \end{split}
\]
Every vertex is accounted for exactly once by its last common ancestor with \(x\). Since \(R_{d+1}-R_d=(L-d)/2\), the maximum is
\[
 R_L=M_L=\frac{(L+1)(L+4)}4.
\]
The positive weighted Schur argument written in the manuscript gives the Euclidean operator bound \(\|G\|_{\rm op}\le M_L\).

With \(q=1/(4M_L)\), the nonnegative kernel \(qG\) has norm at most \(1/4\). Its Neumann series converges, so the source in TM19 exists, is nonnegative, and satisfies
\[
 w=(I-qG)^{-1}e_o=e_o+qF,\qquad
 F=(I-qG)^{-1}f^0.
\]
The pointwise inequality \(qGf^0\le f^0/4\) may be iterated because the matrix is nonnegative. Summation gives
\[
 f^0\le F\le\frac43f^0.
\]
Consequently \(qF_x\le w_x\), with equality off the root, and the covariance matrix of the observed signal is exactly \(A=qG\), with \(\rho\le1/4\).

The source is nonconstant. For example \(w_o=1+qF_o>1\), whereas at any nonroot vertex
\(w_x=qF_x\le(4/3)qr^{d(x)}<1\) for \(L\ge4\).
As all rates are equal and positive, they cannot equal \(w_x/\lambda\) for one common \(\lambda\). The manuscript correctly distinguishes source adaptation from that original rate prescription.

## 7. Every-vertex bubble and all four bounds: TM22–TM28

For the squared-correlation row sum, descendant levels again contribute 1. An ancestor at distance \(a\) contributes \(2^{-a}\), and each level of its other child subtree contributes \(2^{-a-1}\). Therefore
\[
 S_x=h+1+\sum_{a=1}^d2^{-a}
                  \left[1+\frac{h+a}{2}\right].
\]
The bounds on the two elementary geometric sums give
\[
 S_x\le h+1+1+\frac h2+1
     =\frac32h+3\le3(h+1)\le3(L+1).
\]
This is a bound at every physical vertex, including leaves and the root. It is not merely a root bubble estimate.

**Initial upper bound.** Dropping only the median restriction in a positive sum gives
\[
 Z\le q^3\sum_xF_x^2S_x^3
   \le48q^3\sum_{h=0}^L(h+1)^3
   =12q^3(L+1)^2(L+2)^2.
\]
The coefficient is \((16/9)\cdot27=48\). At each depth, \(2^d(f^0_x)^2=1\). The cubic sum is \(((L+1)(L+2)/2)^2\). Repeated triples remain included in the full initial sum.

**Geometric lower bound.** At a median \(x\) with \(1\le d\le L-1\), select \(i\) in the parent component, \(j\) in one child subtree, and \(k\) in the other. These triples have median exactly \(x\), and \(i\ne x\). Each child subtree has squared-correlation mass \(h/2\). The parent component has weighted source mass at least
\[
 \sum_{i\text{ in parent component}}F_iG(x,i)
 \ge f^0_xP_d,\qquad
 P_d=\sum_{a=1}^d\left[1+\frac{h+a}{2}\right]\ge\frac{dh}{2}.
\]
Its selected contribution is at least
\(q^3(f^0_x)^2P_dh^2/4\).
For \(d=N,\ldots,2N-1\), there are \(L/4\) depths, \(d\ge L/4\), \(h\ge L/2\), and \(P_d\ge L^2/16\). Summing vertices at each depth cancels \(2^{-d}\), yielding
\[
 E_{\rm geom}\ge \frac{q^3L^5}{1024}.
\]
Only one fixed ordering was used, so no factorial is missing from this lower bound.

**Initial lower bound.** The nearest ancestor's side branch alone has squared-correlation mass \((h+1)/4\), hence at least \(h/4\), in the parent component. The three components are disjoint and their labels are distinct. Their six permutations are six distinct ordered triples, all with the same median. Thus the initial contribution at \(x\) is at least
\[
 6q^3(f^0_x)^2\frac h4\left(\frac h2\right)^2
 =\frac38q^3(f^0_x)^2h^3.
\]
The same depth range gives
\[
 Z\ge\frac{3q^3L^4}{256}.
\]
There is no double counting between different median vertices. The depth range is valid even at \(N=1\), when it consists of the single depth \(d=1\).

**Geometric upper bound.** Dropping both restrictions in the nonnegative coarse sum gives
\[
 E_{\rm geom}
 \le q^3\sum_xF_x\left(\sum_iF_iG(x,i)\right)S_x^2.
\]
The three factors are bounded by
\((4/3)f^0_x\),
\((4/3)f^0_xM_L\), and
\(9(h+1)^2\), respectively. Their coefficient is 16. Summing by depth and bounding the quadratic sum gives
\[
 E_{\rm geom}\le16q^3M_L\sum_{h=0}^L(h+1)^2
              \le16q^3M_L(L+1)^3.
\]

These four bounds concern the same graph, rates, source, and complete ordered initial tensor. Combining the geometric lower bound with the initial upper bound and \(\mathcal T_q(0)=4Z>0\) gives exactly
\[
 \frac{E_{\rm geom}}{\mathcal T_q(0)}
 \ge\frac{L^5}{49152(L+1)^2(L+2)^2}\longrightarrow\infty.
\]
The denominator \(49152=1024\cdot4\cdot12\) is correct. This disproves a universal payment of this particular \(E_{\rm geom}\) by the initial tensor under source adaptation and \(\rho\le1/4\). It does not provide a field, a posterior tensor lower bound, or an actual-output budget counterexample.

## 8. Actual Gaussian channel and the finite innovations calculation: TM29–TM31

For each fixed tree, \(q\) and the resolvent source are deterministic and do not move with \(u\). The construction
\[
 H(u)=us+B(u),\qquad s_x=\sqrt q\,\sigma_x
\]
is on the original spin space with independent Brownian noises. At \(u>0\),
\(H(u)/\sqrt u\) has law \(\sqrt u\,s+Z\), the original single-spin Gaussian experiment. Its posterior field is
\[
 h_x(u)=\sqrt q\,H_x(u)=\sqrt{uq}\,Y_x(u).
\]
The likelihood includes its true finite denominator and the term
\(-u|s|^2/2\); here \(|s|^2=q|T|\) is constant in the spin configuration. Thus it produces real fields on the same physical tree, not a substituted external-field law.

I freshly read the prior PM1–PM5 setup and normalized quotient calculation in the exact frozen PM body, main LF 1–104, and independently checked the specialization here. The Brownian bridge
\[
 H(v)-\frac vuH(u)=B(v)-\frac vuB(u),\qquad 0\le v\le u,
\]
is independent of \((s,H(u))\). Therefore the full observation path has its endpoint as a sufficient statistic. The process
\[
 W(u)=H(u)-\int_0^uE[s\mid H(v)]\,dv
\]
is a continuous observation-filtration martingale with quadratic covariation \(uI\), hence is Brownian.

For clarity, if \(L_u(\sigma)\) denotes the unnormalized likelihood and \(\bar s_u=E[s\mid H(u)]\), then
\[
 dL_u=L_u\,s\cdot dW_u+L_u\,s\cdot\bar s_u\,du,\qquad
 dZ_u=Z_u\,\bar s_u\cdot dW_u+Z_u|\bar s_u|^2\,du.
\]
In the quotient \(L_u/Z_u\), the finite-variation terms cancel, including the quadratic-covariation correction. It follows that
\[
 d\mu_u(\sigma)=\mu_u(\sigma)(s(\sigma)-\bar s_u)\cdot dW_u.
\]
Applying this to the physical spin \(\sigma_x\) gives TM30, with exactly one \(\sqrt q\) per observation derivative:
\[
 dm_x(u)=\sum_j\sqrt q\,
       \operatorname{Cov}(\sigma_x,\sigma_j\mid H(u))\,dW_j(u).
\]

The state space is finite and the observables are bounded, so the stochastic integral is square integrable on every finite time interval. Zero prior field gives \(m_x(0)=0\). Itô isometry, the all-real-field tree covariance bound, and the every-vertex bubble therefore imply
\[
 \begin{split}
 E m_x(u)^2
 &=\int_0^u E\sum_jq\,
      \operatorname{Cov}(\sigma_x,\sigma_j\mid H(v))^2\,dv\\
 &\le uqS_x\le3uq(L+1)=\frac{3u}{L+4}.
 \end{split}
\]
This includes the diagonal \(j=x\), and does not replace a sum by an operator bound with a missing trace. For large \(u\), the displayed bound can exceed 1; it remains a valid upper bound. No small-time approximation, strength truncation, or unproved mean-zero posterior bias assertion is used.

## 9. Single-bias payment, constant 120000, and nonvacuous normalization: TM32–TM34

At this point all factors in the geometric expressions of TM15, other than \(m_b^2\), are deterministic functions of the prior tree and source. Averaging TM15 under the actual coupled output law therefore gives
\[
 E\mathcal T_q(h(Y(u)))
 \le16Z+192\left(\max_xE m_x(u)^2\right)E_{\rm geom}.
\]
The factor 192 again accounts for the three permuted ordered source sums. This step uses neither independence nor an expectation-of-product factorization involving posterior quantities. In particular it does not assert \(E[m_a^2m_b^2]=E[m_a^2]E[m_b^2]\).

Combining the actual mean square with the geometric upper and initial lower bounds yields
\[
 \begin{split}
 \frac{(\max_xE m_x(u)^2)E_{\rm geom}}Z
 &\le\frac{3u}{L+4}
 \frac{16q^3M_L(L+1)^3}{3q^3L^4/256}\\
 &=1024u\frac{(L+1)^4}{L^4}
 \le2500u.
 \end{split}
\]
The last inequality uses \(L\ge4\) and
\(1024(5/4)^4=2500\). It holds at every finite strength; no condition \(u<1\) is needed for this tree argument.

Since the initial tensor is \(4Z\), this gives
\[
 \frac{E\mathcal T_q(h(Y(u)))}{\mathcal T_q(0)}
 \le\frac{16+192\cdot2500u}{4}
 =4+120000u.
\]
Dividing numerator and denominator by the same \(6V\) proves TM34 with the stated \(J_3\) and actual \(\mathcal Q_4\). The constants 4 and 120000 are not presented as sharp. At \(u=0\), the posterior is the prior and the actual equality is \(\mathcal Q_4(0)=J_3\). For each finite \(\tau\), \(4+120000\tau\) is uniform over \(0\le u\le\tau\) and all \(L=4N\).

The unnumbered variance calculation is also correct:
\[
 V=w^{\mathsf T}F=F_o+q\sum_xF_x^2,\qquad
 1\le V\le\frac43+\frac{16}{9(L+4)}<2.
\]
The equality uses \(w=e_o+qF\). The upper bound follows from
\(F_o\le4/3\) and
\(\sum_xF_x^2\le(16/9)(L+1)\);
the lower bound follows from \(F_o\ge1\). Thus the normalization is strictly positive and uniform. TM23 and TM26 give \(Z\asymp q^3L^4\), and \(q\asymp L^{-2}\), so \(J_3=4Z/(6V)\asymp L^{-2}\). This is a nonvacuous comparison against a vanishing initial budget.

No infinite-tree posterior limit or exchange of a depth limit with a stochastic integral is needed. The bound holds on each finite model with constants independent of its depth; the stated scalar asymptotic then follows from the explicit deterministic bounds.

## 10. Degeneracies and scope of the accepted result

For TM1–TM16, zero couplings, zero source coordinates, unobserved source coordinates, repeated observation coordinates, and zero rates are all covered directly. Products and finite sums remain meaningful. If the entire source or all rates vanish, the corresponding tensor quantities vanish. The derivation of TM11 cancels only a strictly positive spin variance at finite fields; it never cancels a correlation that might vanish.

The later family fixes \(r=2^{-1/2}>0\), \(q>0\), \(L=4N\ge4\), and a source containing the root mass. Thus \(Z>0\) and \(V>0\) in every quotient used in TM28 and TM33–TM34. The endpoint \(u=0\) is interpreted through the original independent-noise experiment or the continuous observation process; the division defining \(Y(u)\) is used only for \(u>0\).

The following distinction is maintained throughout:

| Claim | Accepted scope |
|---|---|
| TM1–TM12 | Exact identities and bounds on any finite ferromagnetic tree, for finite real fields and the stated nonnegative source. |
| TM13–TM16 | Complete ordered-tensor decomposition and deterministic upper bounds, including the retained median bias square. |
| TM17–TM27 | Explicit common-rate binary-tree construction, source adaptation, spectral bound, every-vertex bubble, and all four cost bounds. |
| TM28 | Failure of the specified coarse geometric payment; no lower bound on an actual posterior tensor. |
| TM29–TM34 and variance/scale discussion | Actual-output budget and normalization for the same constructed finite-tree family at all finite strengths. |
| General trees and the original lattice targets | Remain open; no general pointwise tree budget, original-rate Gaussian-source PF18/PM22, or non-Gaussian conformal full scaling limit is obtained. |

In particular the resolvent source cannot be silently replaced by the original Gaussian source, and the common rate cannot be relabeled \(w/\lambda\). The prior operator bound is proved, not used as a substitute for the mean-square calculation that pays the depth loss.

## 11. Actual reading, direct sources, and independence of prior units

The complete source identity ledger accompanying this review records bytes, LF, SHA-256, git blob, actual ranges, historical context, and what was adopted. The following is the substantive reading record.

| Source | Fresh reading in this TM task | Role |
|---|---|---|
| Frozen TM main | LF 1–220 and 221–428, complete and untruncated | Entire reviewed result, TM1–TM34 and all unnumbered text. |
| TM author freeze | LF 1–38, complete and untruncated | Exact object and author-contribution boundary. |
| Repository AGENTS.md | LF 1–31, complete | Research and execution instructions; AGENTS2.md was not read. |
| Frozen batch 25 PM main | LF 1–104 and 390–410, complete within those ranges | Actual finite observation/normalized innovations and the original PM22 scope boundary. |
| Own PF main | LF 125–152 and 199–224, complete within those ranges | Actual-output normalization and the original PF18 target, not a proof of that target. |
| Frozen batch 26 ST and batch 27 SW mains | Content metadata only in this task | Historical context and preservation of the original frozen bodies; not TM proof inputs. |
| Auxiliary tree28_median_audit | Main LF 1–198 and the complete freeze/guide | Additional local check of TM1–TM16 only; no claim to have checked TM17–TM34. |

The exact PM main has 44,596 bytes, 857 LF, SHA-256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, git blob ac18ce1658750fbb4e1071f61c1de743b9381451. Its normalized finite calculation is used directly; its prior review status is not a premise. The fresh range ends before the displayed DSS comparison is read in full, and no DSS assertion is adopted from that incomplete display.

The exact PF main has 16,351 bytes, 251 LF, SHA-256 faeb3f00d8b2aead4a1ed4ec728edf70f35e81b3c51af4d7d565d121230f954c, git blob 04bbe331f2c69f5800ebf0832f70e7a6af47d298. Fresh PF reading is limited to the ranges above. Its historical complete reading during the batch 25 background task is not represented as a new full rereading.

My preceding complete PM, ST, and SW reviews remain historical context. Their independent-review conclusions do not establish any TM formula. In particular neither the ST constant 1030 nor the SW constant 4024 is inserted into this proof. The original cached ST/SW bodies were only identity-checked here; no later publication encoding variant was read or authenticated as a mathematical source in this task.

The TM authors cite Montanari arXiv:2305.10690v2, Section 1.3 and Proposition 1.1, and DSS arXiv:2107.09243v3, Corollary 1.3, as historical primary background. This review does not freshly open either paper or authenticate the authors' historical reading record. It relies on the explicitly read PM finite Bayes calculation and the direct tree derivation above, not an unexamined extension of either external statement. No peer report, double-replica allocation result, proof ancestor, or unseen novelty claim supplies a premise. All research units have equal standing as mathematical sources; no unit label is evidence of correctness or priority. No claim of literature-wide priority is made.

## 12. Execution and final disposition

All mathematical checking in this review was analytic. No mathematical program, enumeration, simulation, numerical experiment, symbolic algebra script, quadrature, or old checker was run. Python invocations used uv run and were confined to source/content metadata and review-ledger handling.

Only the authorized scratch review and source-identity files were written in this task. The author main and freeze, prior frozen authors and reviews, repository, remote, and peer units were not modified. The auxiliary reviewer wrote no file. No author was asked to repair a proof, because no mandatory amendment was found.

The canonical relative main link is already posterior-tree-median-budget.md. The review can be adopted by exact copy together with its bound source record. Its verdict applies to the exact frozen author identity stated in Section 1, and no different main identity is silently covered.

**Final disposition: PASS for the complete stated TM result; no required correction. The general and original scaling-limit problems retain their stated open status.**
