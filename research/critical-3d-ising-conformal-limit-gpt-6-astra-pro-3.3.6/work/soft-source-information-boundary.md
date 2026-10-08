# A boundary for bounded soft-source information

Unit: Ising 3.3.6. Research date: 2026-10-09. This is a calibration for the new [physical allocation source](query-bridge.md). It is an explicit product probability model, not the critical Ising state and not an Ising counterexample. Its purpose is to identify exactly which additional property of the physical quadratic source is needed in the next bridge.

## Statement

There is a sequence of finite, globally spin-flip-symmetric product measures with nonnegative increasing source density \(f\), its decreasing spin-flipped density \(g\), and

\[
\mathbb E f=\mathbb E g=1,\qquad
\delta:=1-\mathbb E(fg)\downarrow0,
\]

such that all of the following hold:

* Association remains valid after every legal coordinate-query history.
* \(\operatorname{Var}f\to1\), whereas \(\operatorname{Cov}(f,g)=-\delta\to0\).
* \(\mathbb E f^m=\mathbb E g^m\le(2m-1)!!\) for every positive integer \(m\). In particular \(\mathbb E f^2\le3-\delta\).
* Each actual source relative entropy and squared query-bias budget stays between fixed positive constants.

Thus symmetry, conditional association, constant source-information budgets, and even the full sequence of Gaussian quadratic-source moment upper bounds do not imply a positive mutual-response budget. They also do not imply \(\operatorname{Var}f\le C\delta\) with a fixed \(C\). Such a bound for the actual Ising allocation source, if true, must use its additional pair-interaction and conditional-susceptibility structure.

## Construction

Let \(k\ge1\), \(n=2^k\), and let \(q_{j,r}\), \(1\le j\le n\), \(1\le r\le k\), be independent fair signs under \(\mu\). Write

\[
A_j=\{q_{j,1}=\cdots=q_{j,k}=+1\},\qquad
B_j=\{q_{j,1}=\cdots=q_{j,k}=-1\},
\]

\[
f=\sum_{j=1}^n\mathbf1_{A_j},\qquad
g=\sum_{j=1}^n\mathbf1_{B_j}.
\tag{S1}
\]

Every \(A_j\) has probability \(p=2^{-k}=1/n\); the same is true for \(B_j\). Events in distinct blocks are independent, and \(A_j\cap B_j=\varnothing\). The global spin flip exchanges \(f\) and \(g\). The source measures are exactly \(\mu_f=f\mu\) and \(\mu_g=g\mu\), with no further normalization.

Direct summation gives

\[
\mathbb E f=1,\qquad
\mathbb E(fg)=n(n-1)p^2=1-\frac1n,
\]

\[
\boxed{\delta=\frac1n,\qquad
\operatorname{Var}f=\operatorname{Var}g=1-\frac1n.}
\tag{S2}
\]

The same calculation yields \(\mathbb E f^2=2-1/n\le3-\delta\). Conditioned on any recorded answers to adaptively chosen coordinates, all unqueried coordinates remain independent fair signs. Therefore the exact conditional-association hypotheses for increasing \(f\) and decreasing \(g\) remain available throughout a legal reveal algorithm.

## Every moment

The random variable \(f\) has the binomial law \(\operatorname{Bin}(n,1/n)\). If \(S(m,j)\) denotes a Stirling number of the second kind, the expansion in falling factorials gives

\[
\mathbb E f^m
=\sum_{j=1}^{\min(m,n)}S(m,j)\frac{n(n-1)\cdots(n-j+1)}{n^j}
\le\sum_{j=1}^mS(m,j)=B_m.
\tag{S3}
\]

Here \(B_m\) is the number of set partitions of \(\{1,\ldots,m\}\). An injection into the perfect matchings of \(2m\) labeled objects proves

\[
B_m\le(2m-1)!!.
\tag{S4}
\]

To define the injection, replace each label \(i\) by \(i^+,i^-\). For a block \(i_1<\cdots<i_r\), match \(i_j^+\) to \(i_{j+1}^-\), with cyclic indices. A singleton is matched to itself across its two copies. Overlaying the resulting matching with the fixed matching \(i^+\leftrightarrow i^-\) recovers each original block as a connected component. Distinct partitions therefore give distinct matchings. Equations (S3)–(S4) prove the claimed upper bound for every \(m\), uniformly in \(k\).

The bound is exactly of the numerical form obtained for an Ising quadratic source by conditional Jensen and ordinary even-moment domination. Satisfying it does not make (S1) an Ising quadratic source.

## Actual entropy and query budget

Set

\[
D_f=D(\mu_f\Vert\mu)=\mathbb E[f\log f],\qquad 0\log0:=0.
\]

Concavity of the logarithm under \(\mu_f\) gives

\[
D_f\le\log\mathbb E f^2\le\log2.
\tag{S5}
\]

On the event \(\{f=0\}\), \(\mu_f\) has zero mass and \(\mu\) has mass \((1-1/n)^n\ge1/4\), for \(n\ge2\). Hence, using total variation in the convention \(\sup_E|\nu(E)-\mu(E)|\),

\[
\operatorname{TV}(\mu_f,\mu)\ge\frac14,
\qquad D_f\ge2\operatorname{TV}(\mu_f,\mu)^2\ge\frac18.
\tag{S6}
\]

The same assertions hold for \(g\). In fact the binomial law converges to \(Z\sim\operatorname{Poisson}(1)\), and the uniform third-moment bound gives uniform integrability of \(f\log f\). Therefore \(D_f\to\mathbb E[Z\log Z]>0\). No numerical value of that constant is needed.

Fix any legal algorithm that reveals every coordinate, with any independent random seed included in its initial record. At every nontrivial query the baseline prediction is \(p_t=1/2\). Write \(\alpha_t=p_t^f-1/2\ge0\) for the prediction increase under the actual source law. Histories of zero source probability make no contribution. The entropy chain rule gives

\[
D_f=\mathbb E_f\sum_t d_{\rm Ber}(1/2+\alpha_t\Vert1/2).
\tag{S7}
\]

For \(0\le a\le1/2\),

\[
2a^2\le d_{\rm Ber}(1/2+a\Vert1/2)\le4(\log2)a^2.
\tag{S8}
\]

The lower bound is the Bernoulli form of Pinsker's inequality. For the upper bound, the power series

\[
d_{\rm Ber}(1/2+a\Vert1/2)
=\sum_{j\ge1}\frac{(2a)^{2j}}{2j(2j-1)}
\]

shows that its ratio to \(a^2\) increases to \(4\log2\) at \(a=1/2\). Combining (S5)–(S8), the actual squared self-bias budget obeys

\[
\boxed{
\frac1{32\log2}\le
J_f:=\mathbb E_f\sum_t\alpha_t^2
\le\frac{\log2}{2}.}
\tag{S9}
\]

There is an identical estimate for \(J_g\), with the opposite source bias. Meanwhile the total deficit in (S2) tends to zero. Every comparison retains the original normalized source measure and a shared coordinate history; this is not a construction of two unrelated vectors of query coefficients.

## Even and odd mode

For any spin-flip-symmetric baseline with \(g(q)=f(-q)\), define

\[
o=\frac{f-g}{2},\qquad e=\frac{f+g}{2}-1.
\]

The two functions are orthogonal, \(\mathbb E o=\mathbb E e=0\), and

\[
\operatorname{Var}f=\mathbb E o^2+\mathbb E e^2,
\qquad
\delta=\mathbb E o^2-\mathbb E e^2.
\tag{S10}
\]

For (S1) these values are

\[
\mathbb E o^2=\frac12,\qquad
\mathbb E e^2=\frac12-\frac1n.
\tag{S11}
\]

Thus retaining a large odd-mode response while dropping the even-mode term would make a false lower bound even in this finite product model. The cancellation is present in the full source law; enlarging its observation record does not remove it.

## Relation to the Ising target

The physical source in [the allocation bridge](query-bridge.md) is the normalized conditional variance of a linear Ising field on an actual color domain. It is not an arbitrary increasing density. The block indicators in (S1) have not been represented as that conditional variance in the prescribed pair-Ising model. Consequently this construction does not refute an inequality using the actual Ising structure, does not determine the three-dimensional critical exponent, and does not negate the non-Gaussian conformal-limit problem.

What it does establish is that a new physical estimate must enter between the constant information bound and a positive four-point amplitude. A promising precise candidate is an actual-Ising estimate comparing the even mode to the odd mode, or an actual conditional-susceptibility estimate comparing \(\operatorname{Var}f\) to \(\delta\). The product example records why symmetry, all the displayed moment bounds, or two separate self-information budgets cannot supply that step alone.

## Evidence

All identities in this note were derived directly from the independent block law. No numerical search is a proof input. The construction is original to this research batch in the limited sense of being derived here; no claim of historical novelty is made. Independent written review is pending.
