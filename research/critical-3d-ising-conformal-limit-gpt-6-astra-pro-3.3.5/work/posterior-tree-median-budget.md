# Tree median tensors, a failed geometric bound, and its actual-output repair

Ising 3.3.5. Batch 28 author manuscript, 2026-10-09 UTC. Author: posterior_budget25. Root proposed retaining an actual posterior mean-square estimate to test the lost bias cost in the geometric bound. The author then closed the single-bias payment for the same binary-tree family below. Root's suggestion and scope checks are author contributions, not independent review.

The new results are: an exact median formula and mixed-field source-leg decomposition on every finite ferromagnetic tree; a source-adapted family with covariance operator norm at most 1/4 on which a specific coarse geometric payment fails by an unbounded depth factor; and a uniform actual-output fourth-cumulant budget for that same family after retaining one posterior bias square. The failed geometric payment is not a counterexample to the actual budget. The family uses common rates and a nonconstant source, so it is not the original prescription q = w / lambda. General trees, the original three-dimensional Gaussian-source PF18/PM22 and the scaling-limit target remain open.

## 1. Finite tree and exact binary regressions

Let \(T\) be a finite tree with physical spins \(\sigma_x\), finite nonnegative pair couplings \(J_e\) on its edges, and zero initial field. Set \(r_e=\tanh J_e\in[0,1)\). Its initial correlation is
\[
 G(x,y)=E_0[\sigma_x\sigma_y]
       =\prod_{e\in[x,y]}r_e,\qquad G(x,x)=1.
 \tag{TM1}
\]
This follows by rooting the zero-field tree: the root is a fair spin and the edge spin products are independent with means \(r_e\).

Fix a nonnegative source and finite nonnegative observation rates,
\[
 X=\sum_x w_x\sigma_x,\qquad w_x\ge0,\qquad q_x\ge0,
 \qquad F_x=E_0[X\sigma_x]=\sum_yw_yG(x,y).
 \tag{TM2}
\]
The source need not be supported on the positive-rate coordinates. Arbitrary real fields \(h\) are placed on the same physical tree, and \(m_x=E_h\sigma_x\).

Because the conditioning variable is binary, there are unique coefficients
\[
 E_h[\sigma_x\mid\sigma_b]
 =\alpha_{x\mid b}+\beta_{x\mid b}\sigma_b.
 \tag{TM3}
\]
Set \(\alpha_{b\mid b}=0\), \(\beta_{b\mid b}=1\). For finite fields every spin variance is positive. Conditional tree factorization gives
\[
 0\le\beta_{x\mid b}\le G(x,b),\qquad
 |\alpha_{x\mid b}|+\beta_{x\mid b}\le1,
 \qquad
 \operatorname{Cov}_h(\sigma_x,\sigma_b)
 =\beta_{x\mid b}\operatorname{Var}_h\sigma_b.
 \tag{TM4}
\]
Here is a direct proof of the correlation bound. Root the tree at \(b\). Across an edge to a child, after summing the child's further subtree, the conditional mean is \(\tanh(a+J_e\sigma_{\rm parent})\) for a real cavity field \(a\). Its coefficient of the parent spin is
\[
 \frac{\tanh(a+J_e)-\tanh(a-J_e)}2
 =\frac{\sinh(2J_e)}{\cosh(2a)+\cosh(2J_e)}
 \le\tanh J_e.
\]
It is nonnegative, including the zero-coupling case. Affine regression coefficients multiply along the unique path, proving TM4. The intercept inequality follows because both conditional means \(\alpha\pm\beta\) lie in \([-1,1]\).

If \(v\) lies on \([x,b]\), the same conditional Markov property gives
\[
 \beta_{x\mid b}=\beta_{x\mid v}\beta_{v\mid b},\qquad
 \beta_{b\mid v}\operatorname{Var}_h\sigma_v
   =\beta_{v\mid b}\operatorname{Var}_h\sigma_b.
 \tag{TM5}
\]
In particular \(0\le\operatorname{Cov}_h(\sigma_x,\sigma_b)\le G(x,b)\). This all-field value comparison is proved directly on the tree; no derivative of a covariance inequality will be taken.

## 2. Median decomposition, including repeated physical labels

For three physical labels \(i,j,k\), let \(b=\operatorname{med}(i,j,k)\) be the unique vertex lying on all three pairwise paths. Repeated labels are allowed: for example \(\operatorname{med}(i,i,k)=i\). The labels different from \(b\) belong to different components after removing \(b\). Repeated occurrences can therefore occur only at \(b\).

Conditional on \(\sigma_b\), these distinct components are independent, while an occurrence at \(b\) is deterministic. Expanding the third cumulant by conditional moments gives
\[
 \kappa_{3,h}(\sigma_i,\sigma_j,\sigma_k)
 =\beta_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}
      \kappa_{3,h}(\sigma_b,\sigma_b,\sigma_b).
 \tag{TM6}
\]
To see why no conditional term is lost, all mixed conditional covariances between different components vanish, and any conditional covariance involving a deterministic occurrence at \(b\) vanishes. The only remaining third-cumulant term is that of the three affine conditional means. This also proves TM6 when two or three physical occurrences coincide.

Perturb all fields by \(h_x+z w_x\). Differentiation in \(z\) inserts the physical source \(X\). Define
\[
 c_b(h)=\sum_xw_x\beta_{x\mid b},\qquad
 v_{i\mid b}(h)=\partial_z\beta_{i\mid b}(h+zw)\big|_{z=0}.
 \tag{TM7}
\]
Then \(0\le c_b\le F_b\), and \(v_{b\mid b}=0\). Equivalently,
\[
 v_{i\mid b}
 =\frac12\left\{
 \operatorname{Cov}_h(X,\sigma_i\mid\sigma_b=1)
 -\operatorname{Cov}_h(X,\sigma_i\mid\sigma_b=-1)
 \right\}.
 \tag{TM8}
\]
Given \(\sigma_b\), only the source in the component containing \(i\) can contribute to this conditional covariance.

Write
\[
 B_3(b)=-2m_b(1-m_b^2),\qquad
 B_4(b)=-2(1-m_b^2)(1-3m_b^2).
\]
The derivative of \(\kappa_3(\sigma_b,\sigma_b,\sigma_b)\) in the source direction is \(c_bB_4(b)\): the conditional mean of \(X\) given the binary \(\sigma_b\) is affine with coefficient \(c_b\). Differentiating TM6 therefore proves the exact full formula
\[
 \begin{split}
 U_{ijk}(h)&:=\kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)\\
 &=c_b\beta_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}B_4(b)\\
 &\quad+B_3(b)\left\{
 v_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}
 +v_{j\mid b}\beta_{i\mid b}\beta_{k\mid b}
 +v_{k\mid b}\beta_{i\mid b}\beta_{j\mid b}
 \right\}.
 \end{split}
 \tag{TM9}
\]
The three source legs are indexed by occurrences. If two labels equal the median, their two derivatives of \(\beta_{b\mid b}=1\) are zero and the third source leg remains. If all three equal the median, all three source legs vanish. Thus TM9 does not silently replace repeated spins by independent copies.

At zero field, \(\beta_{x\mid b}=G(x,b)\), \(c_b=F_b\), \(B_3(b)=0\) and \(B_4(b)=-2\). Hence
\[
 \boxed{\quad
 -U_{ijk}(0)
 =2F_bG(i,b)G(j,b)G(k,b),
 \qquad b=\operatorname{med}(i,j,k).
 \quad}
 \tag{TM10}
\]
This exact identity includes all repeated occurrences and every nonnegative source coefficient. It is not an estimate obtained by dropping a connecting path.

## 3. The exact mixed-field source leg

For one source spin \(\sigma_x\), denote its contribution to TM8 by \(v_{x;i\mid b}\), so \(v_{i\mid b}=\sum_x w_xv_{x;i\mid b}\). Let \(a=\operatorname{med}(x,i,b)\). Then
\[
 \boxed{\quad
 v_{x;i\mid b}
 =-2\alpha_{a\mid b}
       \beta_{x\mid a}\beta_{i\mid a}\beta_{a\mid b}.
 \quad}
 \tag{TM11}
\]
Here \(a\) may equal any of the physical labels. In particular, if \(a=b\), the intercept is zero and the contribution vanishes.

For a derivation, expand the third cumulant of \((\sigma_x,\sigma_i,\sigma_b)\) by conditioning on \(\sigma_b\). The conditional covariance of the first two spins is affine in \(\sigma_b\), with coefficient \(v_{x;i\mid b}\). This gives
\[
 \kappa_{3,h}(\sigma_x,\sigma_i,\sigma_b)
 =\beta_{x\mid b}\beta_{i\mid b}B_3(b)
       +v_{x;i\mid b}\operatorname{Var}_h\sigma_b.
\]
On the other hand, TM6 at their median \(a\) gives the same third cumulant as
\(\beta_{x\mid a}\beta_{i\mid a}\beta_{b\mid a}B_3(a)\).
Use TM5, \(B_3(a)=-2m_a\operatorname{Var}_h\sigma_a\), and
\(m_a=\alpha_{a\mid b}+\beta_{a\mid b}m_b\). Cancelling the strictly positive finite-field variance of \(\sigma_b\) yields TM11. This argument applies when labels repeat because the corresponding conditional variables are deterministic and their variance terms vanish as specified above.

The bound \(|\alpha_{a\mid b}|\le1\) and TM4 imply
\[
 |v_{i\mid b}|
 \le2\sum_xw_xG(x,a)G(i,a)G(a,b).
\]
The tree-path identities at \(a=\operatorname{med}(x,i,b)\) give, without dividing by a correlation,
\[
 G(x,a)G(i,a)G(a,b)
   =\sqrt{G(x,b)G(x,i)G(i,b)}.
\]
Cauchy--Schwarz with the nonnegative weights \(w_x\) therefore proves
\[
 \boxed{\quad |v_{i\mid b}|\le2\sqrt{F_bF_iG(i,b)}.\quad}
 \tag{TM12}
\]
TM11 retains the real intercept and all field-dependent transmission coefficients. TM12 discards that information. The distinction will matter below.

## 4. The coarse geometric payment to be tested

Define the full weighted tensor square and its exact initial median sum by
\[
 \mathcal T_q(h)=\sum_{i,j,k}q_iq_jq_k|U_{ijk}(h)|^2,
 \qquad
 Z=\sum_{i,j,k}q_iq_jq_k
        F_b^2G(i,b)^2G(j,b)^2G(k,b)^2,
 \quad b=\operatorname{med}(i,j,k).
 \tag{TM13}
\]
Then TM10 gives \(\mathcal T_q(0)=4Z\). Every ordered triple is included.

The geometric source-leg cost considered here is
\[
 E_{\rm geom}
 =\sum_{\substack{i,j,k\\i\ne b}}
 q_iq_jq_kF_bF_iG(i,b)G(j,b)^2G(k,b)^2,
 \qquad b=\operatorname{med}(i,j,k).
 \tag{TM14}
\]
The restriction \(i\ne b\) respects \(v_{b\mid b}=0\). No sign or source-Gram positivity is imposed on the actual mixed tensor.

Use \(|B_4(b)|\le2\), \(|B_3(b)|\le2|m_b|\), TM12 and the square bound for the four terms in TM9. This gives the stronger pointwise estimate
\[
 \begin{split}
 \mathcal T_q(h)
 \le16Z+64\sum_{i,j,k}q_iq_jq_k m_b^2
 \bigl[&\mathbf1_{i\ne b}F_bF_iG(i,b)G(j,b)^2G(k,b)^2\\
       +&\mathbf1_{j\ne b}F_bF_jG(j,b)G(i,b)^2G(k,b)^2\\
       +&\mathbf1_{k\ne b}F_bF_kG(k,b)G(i,b)^2G(j,b)^2\bigr].
 \end{split}
 \tag{TM15}
\]
Replacing \(m_b^2\) by one and relabeling the three ordered sums yields
\[
 \mathcal T_q(h)\le16Z+192E_{\rm geom}.
 \tag{TM16}
\]
A uniform bound \(E_{\rm geom}\le C\mathcal T_q(0)\) would therefore be a sufficient coarse proof route. The next construction disproves that particular geometric bound even under source adaptation and a strict covariance operator bound. It does not reverse TM16 or give a lower bound on the actual posterior tensor.

## 5. An adapted binary-tree family with a strict spectral bound

Let \(L=4N\), \(N\ge1\), and take the full rooted binary tree with levels \(0,1,\ldots,L\). Put
\[
 r_e=r=2^{-1/2}\quad\text{on every edge},\qquad
 G(x,y)=r^{\operatorname{dist}(x,y)},\qquad
 f^0_x=r^{d(x)},
 \tag{TM17}
\]
where \(d(x)\) is the depth. Thus \(f^0=G e_o\), with \(o\) the root. The relation \(2r^2=1\) is a property of this chosen tree family, not a reference to the critical parameter of the original three-dimensional lattice.

For a vertex at depth \(d\), split the sum over vertices according to the last common ancestor with that vertex. Its weighted row sum is exactly
\[
 \begin{split}
 R_d&:=\sum_yG(x,y)\frac{f^0_y}{f^0_x}\\
 &=L-d+1+\sum_{a=1}^d\left[1+\frac{L-d+a}{2}\right]\\
 &=L+1+\frac{dL}{2}-\frac{d(d-1)}4
 \le M_L:=\frac{(L+1)(L+4)}4.
 \end{split}
 \tag{TM18}
\]
The descendants of \(x\), including \(x\), contribute one at each of their \(L-d+1\) levels. For an ancestor at distance \(a\), that ancestor contributes one, and each level in its other child subtree contributes one half. This accounts for every vertex once. The maximum occurs at \(d=L\); alternatively \(R_{d+1}-R_d=(L-d)/2\ge0\).

Since \(G\) is symmetric and nonnegative, the weighted Schur estimate with positive vector \(f^0\) gives \(\|G\|_{\rm op}\le M_L\). This also follows directly by applying
\(2|z_xz_y|\le z_x^2f^0_y/f^0_x+z_y^2f^0_x/f^0_y\)
and summing the matrix entries.

Choose a common rate on all physical vertices and a source by
\[
 q_x=q:=\frac1{4M_L}=\frac1{(L+1)(L+4)},\qquad
 w=(I-qG)^{-1}e_o,\qquad F=Gw.
 \tag{TM19}
\]
The inverse exists by a nonnegative convergent Neumann series. Commuting \(G\) with its resolvent gives
\[
 F=(I-qG)^{-1}f^0,
 \qquad f^0\le F\le\frac43f^0,
 \qquad w=e_o+qF.
 \tag{TM20}
\]
The upper comparison follows by iterating \(qGf^0\le f^0/4\). In particular the source is nonnegative and
\[
 qF_x\le w_x,\qquad
 A=qG,\qquad \rho=\|A\|_{\rm op}\le\frac14.
 \tag{TM21}
\]
The source-adaptation inequality is an equality away from the root. This family has common rates and nonconstant source weights. It is not of the original form \(q_x=w_x/\lambda\) for a common \(\lambda\), and is not identified with the three-dimensional Gaussian source.

## 6. Complete counting of the initial and coarse costs

For a median candidate \(x\) at depth \(d\), put \(h=L-d\). The sum of squared correlations from that vertex obeys
\[
 \begin{split}
 S_x&:=\sum_yG(x,y)^2\\
 &=h+1+\sum_{a=1}^d2^{-a}\left[1+\frac{h+a}{2}\right]\\
 &\le\frac32h+3\le3(h+1)\le3(L+1).
 \end{split}
 \tag{TM22}
\]
This bound holds at every vertex, not only the root. Descendant levels each contribute one; an ancestor at distance \(a\) and its side branch contribute the term displayed. The last estimate uses \(\sum_{a\ge1}2^{-a}=1\) and \(\sum_{a\ge1}a2^{-a}=2\).

There are \(2^d\) vertices at depth \(d\), and \((f^0_x)^2=2^{-d}\). Dropping only the median restriction in the positive initial sum and using TM20--22 yields
\[
 \begin{split}
 Z&\le q^3\sum_x F_x^2 S_x^3
 \le48q^3\sum_{h=0}^L(h+1)^3\\
 &=12q^3(L+1)^2(L+2)^2.
 \end{split}
 \tag{TM23}
\]

To lower-bound the coarse cost, fix a vertex \(x\) at depth \(1\le d\le L-1\). Put \(i\) in the component toward its parent, \(j\) in its first child subtree and \(k\) in its second child subtree. These triples have median exactly \(x\), have distinct physical labels, and occur in TM14. Each child subtree has
\[
 \sum_{j\text{ in that child subtree}}G(x,j)^2=h/2.
\]
The parent component satisfies
\[
 \begin{split}
 \sum_{i\text{ in parent component}}F_iG(x,i)
 &\ge f^0_xP_d,\\
 P_d&=\sum_{a=1}^d\left[1+\frac{h+a}{2}\right]
 \ge dh/2.
 \end{split}
 \tag{TM24}
\]
This is the ancestor part of the exact weighted row count TM18. Together with \(F_x\ge f^0_x\), its contribution to \(E_{\rm geom}\) is at least
\(q^3(f^0_x)^2P_dh^2/4\).
Now restrict to depths \(d=N,\ldots,2N-1\). There are \(L/4\) such depths; throughout them \(d\ge L/4\), \(h\ge L/2\) and \(P_d\ge L^2/16\). Summing the \(2^d\) vertices at each depth cancels \((f^0_x)^2\), and gives
\[
 E_{\rm geom}\ge\frac{q^3L^5}{1024}.
 \tag{TM25}
\]
Only one fixed ordering of the three components was used for this lower bound.

For the later actual-output estimate, both opposite bounds will also be needed. First, at the same depths, the squared-correlation sum into the parent component is at least \(h/4\), already from the nearest ancestor's side branch in TM22. Allowing all six permutations of parent, first child and second child gives initial median contribution at least
\[
 6q^3(f^0_x)^2\frac h4\left(\frac h2\right)^2
 =\frac38q^3(f^0_x)^2h^3.
\]
Summing these vertices and depths gives
\[
 Z\ge\frac{3q^3L^4}{256}.
 \tag{TM26}
\]
All counted triples are distinct physical vertices in three different components, so the six permutations are genuinely six different ordered triples.

Finally, drop the median and \(i\ne x\) restrictions in the nonnegative coarse sum. By TM18--22,
\[
 \begin{split}
 E_{\rm geom}
 &\le q^3\sum_x F_x
       \left(\sum_iF_iG(x,i)\right) S_x^2\\
 &\le16q^3M_L\sum_{h=0}^L(h+1)^2
 \le16q^3M_L(L+1)^3.
 \end{split}
 \tag{TM27}
\]
Indeed \(F_x\le4f^0_x/3\),
\(\sum_iF_iG(x,i)\le(4/3)f^0_xR_{d(x)}\le(4/3)f^0_xM_L\),
and \(S_x^2\le9(h+1)^2\). The factors \(2^d\) and \((f^0_x)^2\) again cancel. This proves all four required bounds, for both initial and coarse costs, over the entire tree.

## 7. What the depth divergence disproves

Since \(\mathcal T_q(0)=4Z\), TM23 and TM25 give
\[
 \boxed{\quad
 \frac{E_{\rm geom}}{\mathcal T_q(0)}
 \ge\frac{L^5}{49152(L+1)^2(L+2)^2}
 \longrightarrow\infty\quad(L=4N\to\infty).
 \quad}
 \tag{TM28}
\]
Thus source adaptation and \(\rho\le1/4\) do not imply a uniform payment of TM14 by the complete initial fourth tensor. This is a genuine obstruction to the particular proof step that replaces the real source-leg intercepts and the median bias by their maximal values before comparing the geometric tensors.

TM28 is not a lower bound on \(\mathcal T_q(h)\) at any field. It is not a counterexample to PF18, PM22, a pointwise posterior tensor inequality, or the actual Gaussian-output average. Nor does the constructed source have the original rate prescription. The two following distinctions are essential: TM12 is an upper bound that may be loose, and TM16 has discarded \(m_b^2\). The next section retains that bias in the actual output law and closes the budget for this same family.

## 8. Actual mean-square payment and a uniform budget for this family

Use the original finite Gaussian channel on all physical vertices, with the source and rates from TM19. One joint realization is
\[
 H_x(u)=u\sqrt q\,\sigma_x+B_x(u),\qquad
 Y_x(u)=H_x(u)/\sqrt u\quad(u>0),
 \tag{TM29}
\]
where the \(B_x\) are independent Brownian motions independent of the spins. Write \(s_x=\sqrt q\,\sigma_x\). At each positive \(u\), this has the original signal-plus-noise law. Its actual posterior fields are \(h_x(u)=\sqrt q H_x(u)\).

For clarity, the finite innovations formula used here is the one derived explicitly in PM2--5 of the frozen batch 25 author work. The posterior likelihood is proportional to
\(\mu_0(\sigma)\exp(H(u)\cdot s-u|s|^2/2)\), with its true finite denominator. With
\(W(u)=H(u)-\int_0^uE[s\mid H(v)]\,dv\), the normalized quotient rule cancels the drifts and gives
\[
 d m_x(u)=\sum_j\sqrt q\,
       \operatorname{Cov}(\sigma_x,\sigma_j\mid H(u))\,dW_j(u),
 \qquad m_x(u)=E[\sigma_x\mid H(u)].
 \tag{TM30}
\]
The observed path has its endpoint as a sufficient statistic, and \(W\) is Brownian in that observation filtration. All observables are bounded and the system is finite, so the stochastic integrals and isometry are valid at every finite strength. The prior is zero field, hence \(m_x(0)=0\).

The direct tree covariance bound in TM4--5 gives
\[
 \begin{split}
 E m_x(u)^2
 &=\int_0^u E\sum_jq\,
        \operatorname{Cov}(\sigma_x,\sigma_j\mid H(v))^2\,dv\\
 &\le u q\sum_jG(x,j)^2
 \le3uq(L+1)=\frac{3u}{L+4}
 \quad\text{for every vertex }x.
 \end{split}
 \tag{TM31}
\]
This is an expectation under the actual coupled output. No independence between a posterior bias and any other posterior quantity is asserted.

Return to TM15. Its source legs have already been bounded pointwise by the deterministic TM12, while the factor \(m_b^2\) remains. Averaging TM15 and applying TM31 therefore gives
\[
 E\mathcal T_q(h(Y(u)))
 \le16Z+192\left(\max_xEm_x(u)^2\right)E_{\rm geom}.
 \tag{TM32}
\]
This uses only one retained bias square. In particular it does not replace an expectation of a product of two squared biases by a product of their expectations; no such factorization is needed here.

The explicit bounds TM26--27 and \(M_L=(L+1)(L+4)/4\) give
\[
 \begin{split}
 \frac{(\max_xEm_x(u)^2)E_{\rm geom}}{Z}
 &\le\frac{3u}{L+4}
       \frac{16q^3M_L(L+1)^3}{3q^3L^4/256}\\
 &=1024u\frac{(L+1)^4}{L^4}
 \le2500u,
 \qquad L\ge4.
 \end{split}
 \tag{TM33}
\]
Finally set \(V=E_0X^2>0\),
\(J_3=\mathcal T_q(0)/(6V)=4Z/(6V)\), and use the actual posterior budget
\(\mathcal Q_4(u)=E\mathcal T_q(h(Y(u)))/(6V)\). Equations TM32--33 prove
\[
 \boxed{\quad
 \mathcal Q_4(u)\le(4+120000u)J_3
 \quad\text{for every finite }u\ge0,
 \quad L=4N,\ N\ge1,
 \quad}
 \tag{TM34}
\]
for this specific source-adapted binary-tree family. For \(0\le u\le\tau\), the uniform constant is \(4+120000\tau\). Neither this coarse constant nor its value at zero is claimed sharp. At zero the actual budget is exactly \(J_3\).

The relative comparison is nonvacuous as depth grows. Indeed
\[
 V=w^{\mathsf T}F=F_o+q\sum_xF_x^2,
 \qquad
 1\le V\le\frac43+\frac{16}{9(L+4)}<2.
\]
The upper and lower bounds TM23 and TM26, together with \(q\asymp L^{-2}\), imply \(J_3\asymp L^{-2}\) with positive constants independent of \(L\). Thus TM34 controls a budget whose initial scale tends to zero. This remains a statement about the constructed finite-tree family, not a limit theorem for the original lattice.

## 9. Scope and author execution record

| Result | Exact status |
|---|---|
| TM9--12 | Proved finite-tree mixed-field identities and a deterministic source-leg bound, including repeated physical labels. |
| TM10, TM13 | Proved exact initial median decomposition on every finite ferromagnetic tree with nonnegative source. |
| TM28 | Proved failure of the specified coarse geometric payment, even with source adaptation and \(\rho\le1/4\). It is not a posterior-budget counterexample. |
| TM34 | Proved actual-output relative budget for the same explicitly constructed binary-tree family, at all finite strengths. |
| General tree and original target | Open. No pointwise general-tree budget, original-rate lattice budget, conformal invariance or scaling-limit existence/uniqueness is proved here. |

The source constructed in TM19 is deliberately stated in full. Common rates with the nonconstant resolvent source satisfy source adaptation, but do not equal the original Gaussian-source prescription q = w / lambda. The actual observation is always the single-spin Gaussian channel; the proof never substitutes an independent random external-field law. The operator norm controls in TM21 are proved from the displayed kernel and are not used to erase an unpaid trace or depth factor.

The finite innovations calculation was read and derived completely in the earlier author task: `batch25-posterior-martingale-budget.md`, SHA-256 `bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e`, PM2--5. Its primary background was Andrea Montanari, [arXiv:2305.10690v2](https://arxiv.org/html/2305.10690v2), Section 1.3 and Proposition 1.1, previously read in that task; no fresh reading of that paper is claimed here. Ding--Song--Sun [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, had also been read there and gives the general Ising covariance value comparison, but the tree comparison needed in TM31 is proved directly in TM4--5 above. No formal differentiation of DSS is used. No independent-review status of the prior author manuscripts is assumed.

The batch 26 and 27 frozen author bodies are left unchanged. No repository body, peer-333 cached body, peer-336 report or proof ancestor, batch 24 scale manuscript, or AGENTS2 body was read during this derivation. Root's report about a peer unit's different double-replica allocation budget was not adopted as a premise. Root's suggestion to retain the actual mean-square window is explicitly an author contribution; a later nonauthor review must identify this exact frozen body.

All mathematical work was analytic. No mathematical program, old checker, symbolic computation script, enumeration, quadrature or numerical experiment was run. Tools were used only for scratch text creation, complete readback and content metadata. Only scratch paths beginning `batch28-posterior-` were written; no repository, remote, peer unit or frozen batch 25/26/27 body was changed.
