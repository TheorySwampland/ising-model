# Weak allocation observations: exact response and the remaining even-mode estimate

Unit: Ising 3.3.6. Date: 2026-10-09. Development: the research coordinator supplied the weak-channel seed, the proposed second-order coefficients and the source-adapted normalization; the query-bridge contributor independently reconstructed them and developed the exact coordinate formula and nonperturbative odd-mode lower bound. This is a stage manuscript, not a theorem closing the uniform bridge.

## What is proved and what remains

A finite set of actual allocation bits can be observed through independent binary symmetric channels. The resulting source-deficit quantity is nonnegative and at most the original physical deficit. Its first two coefficients have the proposed signs and normalizations. More strongly, the odd source information retained by the channel has the all-strength lower bound

\[
\mathbb E d_t^2\ge\frac{tA}{1+t}
\]

under the specified correlation-matrix normalization. The remaining task is a uniform upper bound on the even source information:

\[
\operatorname{Var}m_t\le K_{\rm ev}t^2A
\quad\text{for }0\le t\le t_0,
\tag{WA0}
\]

with constants independent of the graph, source and finite observation window, or an actual physical counterexample at that scope. This manuscript does not prove (WA0). The finite Taylor expansion below does not imply it. The exact source-dependent denominator and the possible window dependence of elementary remainder estimates are retained explicitly.

## 1. Actual source and noisy observation

Use the original nonnegative source and zero-field free ferromagnetic Ising law. Let \(X=\sum_xw_x\sigma_x\), let \(Y=\sum_xw_x\tau_x\) for an independent replica, and put

\[
C=\mathbb EX^2,\qquad
\delta=\frac{3C^2-\mathbb EX^4}{2C^2},
\qquad q_x=\sigma_x\tau_x.
\]

Let \(\mu\) be the actual allocation law. The already reviewed source densities and their even/odd parts are

\[
f=\frac{2\mathbb E(P^2\mid q)}C,\quad
g=\frac{2\mathbb E(Q^2\mid q)}C,\quad
m=\frac{f+g}{2},\quad d=\frac{f-g}{2},
\quad P=\frac{X+Y}{2},\ Q=\frac{X-Y}{2}.
\tag{WA1}
\]

They have \(\mathbb Ef=\mathbb Eg=\mathbb Em=1\), \(\mathbb Ed=0\), \(f\) increasing and \(g\) decreasing in allocation. Color reversal exchanges \(f,g\). Their exact physical identity is \(1-\mathbb E(fg)=\delta\).

Fix a finite observation window \(I\), with \(0\le u_i\le1\), and take \(0\le t<1\). Observe independent channel outputs \(\xi_i\in\{-1,+1\}\), conditionally on \(q\), with

\[
\mathbb P(\xi_i=y\mid q)
=\frac{1+\sqrt t\,u_i yq_i}{2}.
\tag{WA2}
\]

Let \(\nu\) be the uniform product law on \(\{-1,+1\}^I\), and write

\[
L_t(q,\xi)=\prod_{i\in I}(1+\sqrt t\,u_i\xi_iq_i),
\qquad Z_t(\xi)=\mathbb E_\mu L_t(q,\xi).
\tag{WA3}
\]

The actual joint base law is \(L_t\mu\otimes\nu\), and the output law is \(Z_t\nu\). Define source posterior densities

\[
f_t=\mathbb E(f\mid\xi),\quad g_t=\mathbb E(g\mid\xi),
\quad m_t=(f_t+g_t)/2,\quad d_t=(f_t-g_t)/2,
\]

\[
\mathcal D_I(t)=1-\mathbb E(f_tg_t)
=\mathbb E d_t^2-\operatorname{Var}m_t.
\tag{WA4}
\]

Unless a measure is displayed otherwise, output expectations in this manuscript use the actual \(Z_t\nu\) law, not uniform independent signs.

## 2. FKG signs and the exact coordinate increment

For every fixed channel output, the allocation posterior differs from \(\mu\) by the positive factor

\[
L_t(q,\xi)
=\left[\prod_i\sqrt{1-tu_i^2}\right]
\exp\left\{\sum_i\operatorname{arctanh}(\sqrt t\,u_i\xi_i)q_i\right\}.
\tag{WA5}
\]

These are only linear allocation fields. The allocation FKG property is therefore retained. In particular \(\operatorname{Cov}(f,g\mid\xi)\le0\), so \(\mathcal D_I(t)\le\delta\). The joint allocation/output law is FKG: append the positive pair couplings in (WA5) between \(q_i\) and \(\xi_i\), and marginalize. The posterior of \(f\) increases with the observed bits and that of \(g\) decreases. Their output covariance is nonpositive, proving

\[
\boxed{0\le\mathcal D_I(t)\le\delta.}
\tag{WA6}
\]

One can also allow separate squared strengths \(r_i\in[0,1)\) in (WA2), replacing \(tu_i^2\) by \(r_i\). Given all outputs except \(\xi_i\), let

\[
a=\mathbb E(f\mid\xi_{-i}),\quad
b=\mathbb E(g\mid\xi_{-i}),\quad
x_i=\mathbb E(q_i\mid\xi_{-i}),
\]

\[
A_i=\operatorname{Cov}(f,q_i\mid\xi_{-i})\ge0,
\qquad B_i=-\operatorname{Cov}(g,q_i\mid\xi_{-i})\ge0.
\]

Bayes' rule gives, for \(y=\pm1\),

\[
\mathbb E(f\mid\xi_{-i},\xi_i=y)
=a+\frac{\sqrt{r_i}\,yA_i}{1+\sqrt{r_i}\,yx_i},
\qquad
\mathbb E(g\mid\xi_{-i},\xi_i=y)
=b-\frac{\sqrt{r_i}\,yB_i}{1+\sqrt{r_i}\,yx_i}.
\]

The output probabilities are \((1+\sqrt{r_i}\,yx_i)/2\). Multiplying the two posterior values and summing the two branches proves the exact identity

\[
\boxed{
\mathcal D_I(\boldsymbol r)-\mathcal D_{I\setminus\{i\}}(\boldsymbol r_{-i})
=r_i\,\mathbb E_{\xi_{-i}}
 \frac{A_iB_i}{1-r_i x_i^2}.
}
\tag{WA7}
\]

The law and all conditional quantities on the right are independent of \(r_i\). Consequently

\[
\frac{\partial\mathcal D_I}{\partial r_i}
=\mathbb E_{\xi_{-i}}\frac{A_iB_i}{(1-r_i x_i^2)^2}\ge0,
\]

\[
\boxed{
\mathcal D_I'(t)
=\sum_{i\in I}u_i^2\,
\mathbb E_{\xi_{-i},t}
 \frac{A_iB_i}{(1-tu_i^2 x_i^2)^2}\ge0.
}
\tag{WA8}
\]

These are genuine posterior covariance products under the original source. They have not been replaced by their empty-history values. A lower bound for the integrated products remains the quantitative issue.

## 3. Independent reconstruction of the small-strength coefficients

For distinct vertices in the finite window, set

\[
b_i=\langle X\sigma_i\rangle,\quad
s_i=\frac{b_i^2}{C},\quad
c_{ij}=G(i,j)^2,
\quad
\ell_{ij}=\frac{G(i,j)}C\operatorname{Cov}(X^2,\sigma_i\sigma_j),
\tag{WA9}
\]

and put \(c_{ii}=1\). In particular \(\mathbb E(fq_i)=s_i\) and \(\mathbb E(gq_i)=-s_i\). The actual nonnegative-source Lebowitz bound gives

\[
0\le\ell_{ij}\le2\sqrt{c_{ij}s_is_j}.
\tag{WA10}
\]

To check the whole expansion, for a subset \(S\subseteq I\) write \(G_S=\langle\sigma_S\rangle\). Independent original replicas give

\[
\mathbb E q_S=G_S^2,\qquad
\mathbb E(mq_S)=\frac{G_S\langle X^2\sigma_S\rangle}{C},\qquad
\mathbb E(dq_S)=\frac{\langle X\sigma_S\rangle^2}{C}.
\tag{WA11}
\]

Define the even and odd likelihood numerators

\[
E_t(\xi)=\mathbb E[(m-1)L_t],\qquad
O_t(\xi)=\mathbb E[dL_t].
\]

Then \(m_t=1+E_t/Z_t\), \(d_t=O_t/Z_t\), and

\[
\mathcal D_I(t)
=\mathbb E_\nu\frac{O_t^2-E_t^2}{Z_t}.
\tag{WA12}
\]

Color parity and (WA11) give

\[
\begin{aligned}
Z_t&=1+t\sum_{i<j}u_iu_jc_{ij}\xi_i\xi_j+O(t^2),\\
E_t&=t\sum_{i<j}u_iu_j\ell_{ij}\xi_i\xi_j+O(t^2),\\
O_t&=\sqrt t\sum_i u_is_i\xi_i
 +t^{3/2}\sum_{|S|=3}u_S\frac{\langle X\sigma_S\rangle^2}{C}\xi_S
 +O(t^{5/2}).
\end{aligned}
\]

The first and third degree terms of \(O_t\) are orthogonal under \(\nu\). At order \(t^2\), the denominator correction contracts its degree-two term only with the off-diagonal part of the square of the degree-one numerator. Therefore the coefficients supplied in the coordinator's seed are correct:

\[
\boxed{
\mathcal D_I(t)=tA-t^2B+O_I(t^3),
\quad A=\sum_i u_i^2s_i^2,
\quad B=\sum_{i<j}u_i^2u_j^2
       (2c_{ij}s_is_j+\ell_{ij}^2).
}
\tag{WA13}
\]

The remainder notation permits dependence on the graph, source, window and channel weights. There is no uniform claim attached to it.

Let \(K=D_ucD_u\), where \(D_u=\operatorname{diag}(u_i)\), and suppose \(\|K\|_{\rm op}\le1\). Put \(v_i=u_is_i\). The even variance has expansion

\[
\operatorname{Var}m_t
=t^2L+O_I(t^3),\qquad
L=\sum_{i<j}u_i^2u_j^2\ell_{ij}^2
\le2\left(v^TKv-\sum_i u_i^4s_i^2\right)\le2A.
\tag{WA14}
\]

Likewise

\[
0\le B\le3\left(v^TKv-\sum_i u_i^4s_i^2\right)\le3A.
\tag{WA15}
\]

These useful coefficient bounds do not control higher coefficients or the inverse output density uniformly.

## 4. A nonperturbative lower bound for the odd mode

The actual output bits are centered, and their covariance matrix is exactly

\[
\Sigma_t=\operatorname{Cov}(\xi)
=I+t(K-D_u^2).
\tag{WA16}
\]

The diagonal entries remain one; the off-diagonal entries are \(tu_iu_jc_{ij}\). Since \(c\) is a covariance matrix, \(K\) is positive semidefinite. Under \(\|K\|_{\rm op}\le1\) and \(u_i\le1\),

\[
(1-t)I\preceq\Sigma_t\preceq(1+t)I.
\]

The covariance of the odd posterior with one output coordinate is

\[
\mathbb E(d_t\xi_i)=\mathbb E(d\xi_i)=\sqrt t\,u_is_i.
\]

Projection onto the linear span of the output coordinates gives

\[
\boxed{
\mathbb E d_t^2
\ge t\,v^T\Sigma_t^{-1}v
\ge\frac{tA}{1+t},\qquad 0\le t<1.
}
\tag{WA17}
\]

This is an exact Hilbert-space estimate, not a finite Taylor lower bound. Its matrix form also reproduces the full order-\(t^2\) correction to the odd energy in (WA13). The missing information starts with the even variance and with higher odd components, not an unaccounted sign in the first odd response.

Combining (WA4), (WA6) and (WA17) shows precisely what a proof of (WA0) would deliver:

\[
\delta\ge\mathcal D_I(t)
\ge\left(\frac1{1+t}-K_{\rm ev}t\right)tA.
\tag{WA18}
\]

For example a uniform finite \(K_{\rm ev}\) would allow a fixed sufficiently small positive \(t\) and a universal positive multiple of \(A\). No such \(K_{\rm ev}\) has been established in this manuscript. This scalar constant is distinct from the matrix \(K=D_ucD_u\).

## 5. Source-adapted diagonal normalization

The uniform choice \(u_i^2=1/B_I\), with \(B_I=\max_i\sum_jc_{ij}\), satisfies the operator condition by the nonnegative symmetric row-sum bound, and gives \(A=\sum_i s_i^2/B_I\).

The coordinator supplied a more source-adapted valid choice. Restrict to the indices with \(s_i>0\), taking zero weight on the other indices, and define

\[
u_i^2=\frac{s_i}{(cs)_i}.
\tag{WA19}
\]

Here \(c\) is restricted to the finite window and \((cs)_i=\sum_jc_{ij}s_j\). Since \(c_{ii}=1\), \(0<u_i\le1\). The strictly positive vector \(z_i=\sqrt{s_i(cs)_i}\) satisfies

\[
(D_ucD_u z)_i=u_i(cs)_i=z_i.
\]

A nonnegative matrix with this positive eigenvector has spectral radius one: conjugate it by \(\operatorname{diag}(z_i)\) to a row-stochastic matrix. The matrix is also symmetric positive semidefinite. Consequently \(\|D_ucD_u\|_{\rm op}=1\).

Cauchy–Schwarz gives

\[
\boxed{
A_{\rm ad}=\sum_i\frac{s_i^3}{(cs)_i}
\ge\frac{(\sum_i s_i^2)^2}{s^Tcs}
\ge\frac{\sum_i s_i^2}{B_I}.
}
\tag{WA20}
\]

The all-zero \(s\) case has \(A=0\) and is excluded from the displayed ratios. This is a feasible normalization with a useful source-dependent denominator; no claim of optimality among diagonal normalizations is made.

The same quadratic denominator occurs in source-averaged second-moment estimates for augmented-current intersections. That similarity does not supply a reverse comparison from an augmented collision to the original physical deficit. The weak-channel proposal must prove its own quantitative posterior estimate.

## 6. Higher coefficients and the inverse-density obstruction

There is an actual-source hierarchy beyond the two-bit bound, but it has not yet closed (WA0). The zero-field first-root current pairing inequality gives, for an even list, a bound by the sum over the first label's possible partners times the remaining correlation. Applying it first to a source label and then to the second source label yields, for even \(S\),

\[
0\le\operatorname{Cov}(X^2,\sigma_S)
\le2\sum_{i<j\in S}b_ib_jG_{S\setminus\{i,j\}}.
\tag{WA21}
\]

For clarity, the first-root inequality follows from switching a pair out of a current with all the listed sources, together with a vacuum current: the first source's union component contains another source, so the sum of the possible connection indicators is at least one. Repeated source labels are handled as formal labels; a repeated partner supplies its trivial connection and cancels from the parity boundary. This is the usual zero-field Wick pairing recursion, not an assertion under arbitrary allocation fields.

The even numerator coefficient in (WA11) consequently satisfies

\[
0\le\frac{G_S}{C}\operatorname{Cov}(X^2,\sigma_S)
\le2\sum_{i<j\in S}\sqrt{s_is_j}\,G_SG_{S\setminus\{i,j\}}.
\tag{WA22}
\]

The same first-root pairing recursion, applied to one source label and an odd set \(S\), gives

\[
\boxed{
0\le\mathbb E(dq_S)
=\frac{\langle X\sigma_S\rangle^2}{C}
\le\left(\sum_{i\in S}\sqrt{s_i}\,G_{S\setminus\{i\}}\right)^2.
}
\tag{WA22a}
\]

Both authors independently reached these all-order coefficient bounds before exchanging their final versions. They are a common development contribution, counted once, and that agreement is not a nonparticipant review.

These are zero-field coefficient bounds. They do not justify replacing the conditional covariances in (WA7)–(WA8) by zero-field values after the random allocation fields have been observed.

There is also a simple pointwise denominator estimate. Global color reversal and arithmetic–geometric mean give

\[
Z_t(\xi)
=\frac12\mathbb E[L_t(q,\xi)+L_t(-q,\xi)]
\ge\prod_{i\in I}\sqrt{1-tu_i^2}.
\tag{WA23}
\]

At a fixed finite window this verifies the analytic expansion and permits explicit finite remainder bounds. Its logarithm involves the sum of the squared channel weights. The operator hypothesis \(\|D_ucD_u\|\le1\) does not bound that sum uniformly over windows. Therefore inserting (WA23) into a Parseval estimate of \(\mathbb E_\nu E_t^2/Z_t\) does not prove the required scale-independent upper bound. A volume-dependent inverse-density estimate must not be presented as (WA0).

No general sign of the higher common-strength derivatives is asserted. In particular, monotonicity (WA8) does not turn the second-order coefficient bound into a global quadratic lower bound. The counterpart [Gaussian-observation development](gaussian-allocation-observation.md) isolates a random-field conditional third-cumulant term; it is a related control problem, not a premise for the present formulas. Its submitted mathematical freeze is `e201ad1fc74893c7918eb75619d2f9f9a3354df56ad115fd4e7cff3c80b61838`, awaiting its own nonparticipant review when this manuscript was frozen. No unreviewed Gaussian counterexample is used here to establish a BSC claim.

## 7. Critical fixed-source scope and current status

For fixed finite-support source and fixed finite window, all likelihood factors depend on finitely many allocation bits. Their probabilities and source-weighted numerators can be written as bounded local expectations of the two original replicas using (WA11). They therefore pass through the prescribed outer free-box limit. The denominator is positive at the stated strengths. This identifies the actual critical noisy-output law and its original source densities without conditioning on an unspecified current event.

The FKG arguments at that limit use the actual allocation measure and finite linear tilts. They can be justified by finite-volume log-supermodularity and the increasing bounded local approximations to the source densities from the reviewed allocation theorem. Conditioning a finite set of noisy bits does not change that order of limits. The physical identity for the full allocation and the monotonicity of the source densities are the already reviewed critical inputs.

A fixed nonnegative summable source is restored afterward by uniform convergence of the original spin sums and their second and fourth moments. For a fixed observation window, all finitely many coefficients, posterior numerators and normalizers converge. Thus the finite-window formulas retain their meanings for the actual critical source. None of this gives a uniform remainder when the observation window and physical source scale grow.

The proved progress is (WA6)–(WA8), the independently reconstructed coefficients (WA13)–(WA15), the all-strength odd projection bound (WA17), and the feasible normalization (WA19)–(WA20). The quantitative even-mode estimate (WA0) is still open. No actual finite Ising counterexample to it has been established. No abstract FKG source example is counted as a physical counterexample, and no broad numerical scan was performed.

The source identities, FKG framework, and physical two-bit Lebowitz estimate are inherited from the reviewed [query-bridge.md](../../../../allocation-variance/mp/author/sources/query-bridge.md). The full-FK observation-order obstructions motivating a different observation are in the separately frozen fk-fourth-geometry.md. The coordinator's seed and normalization are development contributions; the independent review below was performed by a contributor who did not develop this weak-channel argument.

## Review status

The endpoint-bridge contributor completed the full [nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/weak-allocation-observation-review.md) of (WA0)–(WA23), including (WA22a), with verdict **PASS** and no mathematical revision. The review accepts the exact formulas and stated scope; it does not certify the explicitly unproved estimate (WA0). The coordinator's earlier integration check remains a development check. Only review metadata was changed after the reviewed mathematical freeze. Further attempts at the uniform even-mode estimate will be recorded separately.
