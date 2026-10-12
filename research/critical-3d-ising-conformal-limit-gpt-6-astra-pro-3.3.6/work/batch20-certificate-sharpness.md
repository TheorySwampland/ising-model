# A finite Ising boundary for variance-only certificate recovery

Unit **Ising 3.3.6**, batch **20**, 2026-10-12 UTC. Development: own-unit research branch; integration: Lacia. This calibrates the [finite magnetic certificate](batch20-finite-magnetic-certificate.md). It concerns a finite ordered Ising family; the original critical cubic-lattice problem remains open.

## 1. Question and exact object

For a finite zero-field ferromagnet with a nonnegative source X, write

\[
C=EX^2,\qquad K=(3C^2-EX^4)/2,\qquad \delta=K/C^2.
\]

For an ordered-coupling upper ferromagnet with the same source, let its response be Mhat(h) and its variance Chat=(1+epsilon)C. Consider the existing reciprocal-response certificate

\[
F_C(Mhat;h)=3\left[\frac1{hMhat(h)}-\frac1{Ch^2}\right]_+.
\]

The companion FC theorem proves relative recovery tending to one if epsilon=o(sqrt(delta)). The result below shows that epsilon of order sqrt(delta) is already too large to guarantee any positive relative recovery uniformly over all finite ordered pair-Ising examples. Every comparison uses an actual ferromagnetic Ising law and every vertex carries a positive source weight.

This concerns the general ordered-comparison scope. The comparator below is not the particular one-exterior-sign native compression of B19 NB.

## 2. Exact model

Let n>=4 be an integer and set

\[
N=2n^4,\quad d=1/n,\quad a=\sqrt{(1-d)/N},\quad
m=\left\lceil\frac{N}{n-1}\right\rceil.
\]

The vertex set has one distinguished vertex 0 and N bath vertices. All original couplings are zero, so every spin is independent and fair. The unchanged source is

\[
X=\sqrt d\,\sigma_0+a\sum_{i=1}^N\sigma_i.
\tag{CB1}
\]

The upper graph adds m pairwise disjoint edges among the bath vertices, each with the same finite positive coupling J=atanh(1/2). The distinguished vertex is still isolated. All other couplings remain zero. The construction is legal because

\[
m\le N/(n-1)+1\le N/2\qquad(n\ge4).
\]

On the original graph, additivity of the variance and the fourth cumulant of independent variables gives exactly

\[
C=1,\qquad K=\delta=d^2+\frac{(1-d)^2}{N}.
\tag{CB2}
\]

For two spins with correlation t, their unweighted sum has

\[
C_{\rm pair}=2+2t,\quad E(\sigma_1+\sigma_2)^4=8+8t,
\quad K_{\rm pair}=2+8t+6t^2.
\tag{CB3}
\]

Thus for t=1/2 the upper bath variance and raw fourth deficit are

\[
V_B=(1-d)(1+m/N)=1-d+\epsilon,\quad
\epsilon=(1-d)m/N,
\]

\[
K_B=a^4\left[N+\frac{11}{2}m\right]\le\frac{15}{4N}.
\tag{CB4}
\]

The upper total variance is Chat=d+V_B=1+epsilon. By the definition of the ceiling,

\[
d\le\epsilon<d+1/N,\qquad V_B\ge1.
\tag{CB5}
\]

Since N=2n^4, the exact formulas imply

\[
\delta\sim n^{-2},\qquad \epsilon\sim n^{-1},\qquad
\frac\epsilon{\sqrt\delta}\longrightarrow1.
\tag{CB6}
\]

The added pair edges have no interaction with the distinguished spin. In particular, this result does not arise from a changed source or a changed variance normalization.

## 3. Uniform control of the entire positive-field family

Let M_B(h) be the upper bath response. The credited finite positive-source Lee-Yang inequality MR/NB23 is

\[
0\le V_Bh-M_B(h)\le K_B h^3/3\qquad(h\ge0).
\tag{CB7}
\]

For this product-of-singletons-and-pairs example, the same inequality could alternatively be checked directly from

\[
M_B(h)=(N-2m)a\tanh(ah)
+2ma\frac{(1+t)\tanh(ah)}{1+t\tanh^2(ah)},\qquad t=1/2.
\tag{CB8}
\]

No positive-field covariance ordering in the bond couplings is assumed. The full upper response is

\[
Mhat(h)=\sqrt d\tanh(\sqrt d\,h)+M_B(h)\ge M_B(h).
\tag{CB9}
\]

Put h0=sqrt(2N/5). For 0<h<=h0, CB4, CB5 and CB7 give

\[
Mhat(h)\ge M_B(h)\ge h-K_Bh^3/3\ge h/2.
\]

Therefore, retaining the positive part,

\[
F_1(Mhat;h)
=3\left[\frac{h-Mhat(h)}{h^2Mhat(h)}\right]_+
\le 2K_B\le\frac{15}{2N}.
\tag{CB10}
\]

For h>=h0, the bath response is nondecreasing because its derivative is its tilted variance. Hence

\[
Mhat(h)\ge M_B(h)\ge M_B(h0)\ge h0/2,
\]

and consequently

\[
F_1(Mhat;h)\le\frac3{hMhat(h)}\le\frac6{h0^2}=\frac{15}{N}.
\tag{CB11}
\]

Combining the two ranges proves the all-amplitude bound

\[
\boxed{\sup_{h>0}F_1(Mhat;h)\le\frac{15}{N},\qquad
\frac{\sup_{h>0}F_1(Mhat;h)}{\delta}
\le\frac{15}{2n^2}\longrightarrow0.}
\tag{CB12}
\]

This controls every positive field, including a field chosen as a function of the graph, source, deficit or comparator. A bounded-amplitude computation alone would not establish CB12.

For example, n=10 gives N=20000, m=2223, epsilon=20007/200000, delta=20081/2000000, and the exact uniform upper bound sup F<=3/4000. The analytic family, not that one calibration value, proves the asymptotic statement.

## 4. What is learned

The distinguished spin carries nearly all of the original fourth deficit. Its variance is d, while its fourth deficit is d^2. The upper bath adds a variance of order d and has its own fourth deficit only O(1/N). Its almost Gaussian response can therefore cover the distinguished spin's nonlinear signal until the much larger bath field scale. At that scale the reciprocal certificate is itself only O(1/N).

Thus the condition epsilon=o(sqrt(delta)) has the correct universal scale for recovery tending to one: a claim guaranteeing even a fixed positive relative recovery merely from epsilon<=sqrt(delta)(1+o(1)) would be false on this actual finite Ising family. This does not prove an optimal finite constant or rule out better conditions for B19's native one-sign comparator, an original Gaussian source, a fixed-dimensional geometry, or the prescribed critical cubic law.

The separate conjecture Mhat(h)-M(h)<=h(Chat-C) is not refuted by this example. In fact pair products are consistent with that conjecture; the obstruction here shows that even an improved response-error comparison would still have to confront a variance excess comparable with the square root of the target deficit.

## 5. Formation and evidence boundary

The root's square-root-deficit recovery formula and its proof sketch were supplied before this example was formed. The construction, scaling choice, actual-law cumulant computation, split into two field ranges and uniform bound CB12 were derived by this author afterward. This is a mathematical development contribution and cannot be counted as an independent review of any future manuscript incorporating it.

The underlying finite Lee-Yang response estimate was read in full in B19 NB Sections 2 and 7 and B15 MR is its credited source. All new arithmetic above is explicit. No all-order Ursell monotonicity theorem is used. A bibliographic lookup found the statement of Camia-Jiang-Newman 2207.12247v2, but the coordinator identified an existing proof-gap audit; that theorem is not adopted here.

The unrelated conjecture concerning the response difference was explored numerically before this proof and remains unproved. That search is not part of the present evidence. The [exact finite calibration](../check/batch20-certificate-check.py) and [its result](../check/batch20-certificate-check.json) verify the dimer formulas and selected exact constants. The all-parameter and all-field conclusions are proved in Sections 2–3. A [separate nonauthor review](../msg/batch20-review-finite-certificate.md) covers this mathematical text together with FC.
