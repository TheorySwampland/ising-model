# Uniform directional Laplace bounds for the original allocation source

Unit: Ising 3.3.6. Developer: research coordinator. Date: 2026-10-09, Asia/Shanghai. Complete independent nonparticipant review: PASS for DL1–DL18 and the full stated scopes.

This result supplies all-order, dimension-independent bounds for a single normalized linear probe of the actual allocation and its original even and odd source densities. It does not remove the denominator or random-field difficulty in the full weak noisy observation. In particular it is not a proof of the proposed uniform even posterior variance bound.

## 1. Setup and theorem

Start with a finite free zero-field ferromagnetic Ising model, nonzero nonnegative source \(w\), original field \(X=\sum_xw_x\sigma_x\), and variance \(C=EX^2>0\). Let \(X'\) use an independent original replica \(\tau\), and let \(q=\sigma\tau\). Retain the original source functions
\[
m=E(X^2/C\mid q),\qquad
d=E(XX'/C\mid q).
\tag{DL1}
\]
Thus \(Em=1\), \(Ed=0\), \(m\) is even under global allocation flip and \(d\) is odd. These are the already identified hidden-mark allocation functions, with the same original source normalization.

Fix a finite observation set \(I\), and put
\[
G_{ij}=E(\sigma_i\sigma_j),\qquad
F_i=E(X\sigma_i),\qquad
s_i=F_i^2/C,\qquad
c_{ij}=G_{ij}^2.
\]
Let \(u_i\ge0\), assume
\[
M=D_ucD_u,\qquad \|M\|_{\rm op}\le1,
\qquad
A=\sum_{i\in I}u_i^2s_i^2,
\tag{DL2}
\]
and, for any real vector \(v\) indexed by \(I\), define
\[
T_v=\sum_{i\in I}u_iv_iq_i,\qquad \kappa=\|v\|_2.
\tag{DL3}
\]
The diagonal \(c_{ii}=1\) automatically implies \(u_i\le1\). The case \(v=0\) is immediate below.

**Directional theorem.** For \(|\theta|\kappa<1\),
\[
\boxed{
\begin{aligned}
1\le E e^{\theta T_v}
&\le (1-\theta^2\kappa^2)^{-1/2},\\
\left|E[(m-1)e^{\theta T_v}]\right|
&\le
\frac{\theta^2\sqrt A\,\kappa^2}
{(1-\theta^2\kappa^2)^{3/2}},\\
\left|E[d\,e^{\theta T_v}]\right|
&\le
\frac{|\theta|\sqrt A\,\kappa}
{(1-\theta^2\kappa^2)^{3/2}}.
\end{aligned}}
\tag{DL4}
\]
Every expectation is under the actual original zero-field allocation law. The constants are independent of graph size, observation-window size and source support.

The base moments also have the explicit bound
\[
E(T_v^{2k})\le [(2k-1)!!]^2\kappa^{2k},\qquad k\ge1.
\tag{DL5}
\]
This is a product-Gaussian moment envelope, not a Gaussian envelope with only one double factorial.

If \(A>0\), the source-aligned unit vector \(v_i=u_is_i/\sqrt A\) has nonnegative coordinates. For \(0\le\theta<1\), let \(\mu_{\theta,v}\) be the actual deterministic field tilt proportional to \(e^{\theta T_v}\mu\). Then
\[
\boxed{
\begin{aligned}
E_{\theta,v}d&\ge \theta\sqrt A\,\sqrt{1-\theta^2},\\
0\le E_{\theta,v}m-1
&\le
\frac{\theta^2\sqrt A}{(1-\theta^2)^{3/2}}.
\end{aligned}}
\tag{DL6}
\]
Thus a fixed sufficiently weak field in this direction has a uniformly controlled second-order even shift and a first-order odd shift. These are source expectations under a deterministic tilt. They are not the even posterior variance after a whole vector of noisy observations.

## 2. The coefficientwise physical comparison

The elementary first-root random-current pairing inequality states, for an even formal list of spin labels,
\[
G_{x_1x_2\cdots x_{2k}}
\le\sum_{j=2}^{2k}G_{x_1x_j}
G_{x_2\cdots\widehat{x_j}\cdots x_{2k}}.
\tag{DL7}
\]
For distinct labels this follows by taking a current with all the listed sources and an independent vacuum current. The component of the first source contains at least one other source. Summing the corresponding connection indicators is at least one, and switching a chosen pair out of the source current gives the displayed product. If labels repeat, a matching repeated label gives the trivial connection term, and the same inequality follows after parity cancellation. Repetition is not discarded from a Gaussian pairing sum.

Iterating (DL7) gives the usual Wick upper bound by a centered Gaussian vector \(\phi\) with covariance \(G\). In particular every even original spin correlation is nonnegative and at most the matching Gaussian moment.

Applying (DL7) with two extra source labels, isolating their mutual-pair term and then expanding the second source label gives
\[
0\le \operatorname{Cov}(X^2,\sigma_{i_1}\cdots\sigma_{i_{2k}})
\le
2\sum_{a<b}F_{i_a}F_{i_b}\,
G_{i_1\cdots\widehat{i_a}\cdots\widehat{i_b}\cdots i_{2k}}.
\tag{DL8}
\]
The lower inequality is GKS after summing the nonnegative source weights. The formula counts formal positions, so it remains an upper bound if some observation labels repeat. Iterating (DL7) on the remaining factor makes its upper side exactly the Gaussian connected moment
\[
\operatorname{Cov}\big((w\cdot\phi)^2,\phi_{i_1}\cdots\phi_{i_{2k}}\big).
\]
Here the Gaussian variance of \(w\cdot\phi\) is the same \(C\) as the original variance.

Similarly, for an odd formal list,
\[
0\le E(X\sigma_{i_1}\cdots\sigma_{i_{2k+1}})
\le \sum_a F_{i_a}\,
G_{i_1\cdots\widehat{i_a}\cdots i_{2k+1}},
\tag{DL9}
\]
whose fully paired upper expression is \(E[(w\cdot\phi)\phi_{i_1}\cdots\phi_{i_{2k+1}}]\).

The actual allocation coefficients are
\[
\begin{aligned}
E(q_{i_1}\cdots q_{i_\ell})&=G_{i_1\cdots i_\ell}^{\,2},\\
E[(m-1)q_{i_1}\cdots q_{i_\ell}]
&=C^{-1}G_{i_1\cdots i_\ell}
\operatorname{Cov}(X^2,\sigma_{i_1}\cdots\sigma_{i_\ell}),\\
E[dq_{i_1}\cdots q_{i_\ell}]
&=C^{-1}\big[E(X\sigma_{i_1}\cdots\sigma_{i_\ell})\big]^2.
\end{aligned}
\tag{DL10}
\]
For even \(\ell\), the first two are nonnegative and the third vanishes. For odd \(\ell\), only the third can be nonzero and it is nonnegative. The centered even coefficient is zero at \(\ell=0\).

Let \(\phi,\psi\) be independent centered Gaussian vectors with covariance \(G\), and put
\[
L=\sum_{i\in I}u_i|v_i|\phi_i\psi_i,\qquad
Z_\phi=(w\cdot\phi)/\sqrt C,\quad
Z_\psi=(w\cdot\psi)/\sqrt C.
\tag{DL11}
\]
For nonnegative probe coefficients, (DL7)–(DL10) compare each surviving power coefficient of the three actual expressions in (DL4) respectively with
\[
Ee^{\theta L},\qquad
E[(Z_\phi^2-1)e^{\theta L}],\qquad
E[Z_\phi Z_\psi e^{\theta L}].
\]
The middle comparison uses the connected Gaussian moment from (DL8), multiplied by the Gaussian bound on the second replica's correlation. It is not obtained by separately upper-bounding two terms of a covariance and subtracting them.

For a signed vector \(v\), take absolute values coefficient by coefficient and replace \(v_i\) by \(|v_i|\). All comparison coefficients just described are nonnegative. Parity lets one also replace \(\theta\) by \(|\theta|\). The actual finite-spin series converges everywhere; the Gaussian series used for comparison converges in the domain proved next. Thus the coefficientwise comparison can be summed there without an unproved analytic remainder.

## 3. Gaussian matrix calculation with the exact source factors

Work on a finite vertex set containing source support and \(I\). Let \(\Gamma\) denote its covariance matrix \(G\), let \(g,h\) be independent standard Gaussian vectors, and realize \(\phi=\Gamma^{1/2}g\), \(\psi=\Gamma^{1/2}h\). Zero eigenvalues cause no problem. Extend the diagonal vector \(u|v|\) by zero away from \(I\), and set
\[
B=\Gamma^{1/2}D_{u|v|}\Gamma^{1/2},\qquad
e=\Gamma^{1/2}w/\sqrt C.
\tag{DL12}
\]
Then \(B\) is positive semidefinite, \(\|e\|_2=1\), \(L=g^TBh\), \(Z_\phi=e^Tg\), and \(Z_\psi=e^Th\). The initial overlap matrix gives
\[
\operatorname{Tr}(B^2)=|v|^TM|v|\le\kappa^2,
\qquad \|B\|_{\rm op}\le\kappa.
\tag{DL13}
\]
The source factors satisfy two additional bounds:
\[
e^TBe=\sum_i u_i|v_i|s_i
\le\sqrt A\,\kappa,
\qquad
e^TB^2e\le\sqrt A\,\kappa^2.
\tag{DL14}
\]
For the second, expand its quadratic form as
\[
e^TB^2e
=\sum_{ij}u_i u_j|v_i v_j|\sqrt{s_i s_j}\,G_{ij}.
\]
The matrix
\[
T=D_uD_{\sqrt s}\,G_I\,D_{\sqrt s}D_u
\]
is positive semidefinite, and its squared Hilbert–Schmidt norm is
\[
\|T\|_{\rm HS}^2
=\sum_{ij}u_i^2u_j^2s_is_jG_{ij}^2
=(us)^TM(us)\le A.
\]
Hence \(|v|^TT|v|\le\|T\|_{\rm op}\kappa^2\le\sqrt A\,\kappa^2\). The two powers of the original source factor and the square root of \(A\) are therefore fixed; no bound proportional to \(A\) in (DL14) is claimed.

Gaussian integration gives
\[
Z_G(\theta):=Ee^{\theta L}
=\det(I-\theta^2B^2)^{-1/2}.
\tag{DL15}
\]
When \(|\theta|\kappa<1\), the squared eigenvalues have total at most \(\kappa^2\). The product inequality
\(\prod_j(1-x_j)\ge1-\sum_jx_j\), for \(x_j\ge0\) with sum less than one, yields
\[
Z_G(\theta)\le(1-\theta^2\kappa^2)^{-1/2}.
\tag{DL16}
\]
The tilted joint Gaussian covariance has diagonal block \((I-\theta^2B^2)^{-1}\) and off-diagonal block \(\theta B(I-\theta^2B^2)^{-1}\). Therefore
\[
\begin{aligned}
E[(Z_\phi^2-1)e^{\theta L}]
&=Z_G(\theta)\theta^2 e^TB^2(I-\theta^2B^2)^{-1}e,\\
E[Z_\phi Z_\psi e^{\theta L}]
&=Z_G(\theta)\theta e^TB(I-\theta^2B^2)^{-1}e.
\end{aligned}
\tag{DL17}
\]
For \(\theta\ge0\), all matrices in these scalar expressions commute and are positive semidefinite. Inserting (DL13)–(DL16) proves the two source estimates in (DL4). The base lower bound \(Ee^{\theta T_v}\ge1\) follows from global flip symmetry and \(\cosh\ge1\).

For (DL5), condition \(L\) on \(g\). Its conditional variance is \(g^TB^2g\), so
\[
EL^{2k}=(2k-1)!!\,E(g^TB^2g)^k.
\]
Diagonalize \(B^2\). Convexity of the \(k\)-th power, with the squared eigenvalues divided by their sum as weights, gives
\[
E(g^TB^2g)^k
\le(2k-1)!![\operatorname{Tr}(B^2)]^k.
\]
Combining with the coefficientwise original-spin comparison proves (DL5). This argument also independently reconstructs the scalar moment series underlying the first line of (DL4).

## 4. The source-aligned deterministic tilt

Assume \(A>0\) and take \(v_i=u_is_i/\sqrt A\). Then \(\|v\|_2=1\), \(v\ge0\), and
\[
E(dT_v)=\sum_i u_iv_is_i=\sqrt A.
\]
All higher odd coefficients of \(E[d e^{\theta T_v}]\) are nonnegative for \(\theta\ge0\), by (DL10). Hence its numerator is at least \(\theta\sqrt A\). Dividing by the first-line upper bound in (DL4) gives the first line of (DL6).

The even centered numerator also has nonnegative coefficients in this direction. Its estimate in (DL4), divided by a partition function at least one, proves the second line of (DL6). The tilted allocation remains the actual measure multiplied by a finite linear field. No approximation of its spin-source law has entered these inequalities.

For example at \(\theta=1/4\), the odd lower bound is \((\sqrt{15}/16)\sqrt A\), whereas the even shift is at most \(4\sqrt A/(15\sqrt{15})\). Consequently the forced-source means \(f=m+d\), \(g=m-d\) satisfy
\[
E_{\theta,v}f-1\ge\frac{\sqrt{15}}{16}\sqrt A,\qquad
1-E_{\theta,v}g\ge\frac{161}{240\sqrt{15}}\sqrt A.
\tag{DL18}
\]
These explicit inequalities describe a deterministic probe that distinguishes the original sources. They are not a lower bound of order \(A\) for \(1-E(fg)\).

## 5. Actual critical and fixed summable sources

For a finite-support source and finite \(I\), every coefficient identity in (DL10) is an ordinary finite original-spin moment identity. GKS and (DL7)–(DL9) pass through the prescribed critical free-box limit. The exponential probe is a bounded function of finitely many allocation bits, so each left side in (DL4) can also be written directly as a bounded local two-replica expectation at this fixed source. Thus (DL4)–(DL18) apply to the actual critical allocation, with its actual \(G,F,C,s,M,A\).

For a fixed nonnegative summable source, the original spin sums converge uniformly under finite support truncation. The variance has a positive eventual lower bound. Hence the normalized even and odd source functions converge uniformly by conditional expectation, while the finitely many \(F_i,s_i\) and \(A\) converge. The exponential probe on \(I\) is unchanged. This passes all the displayed estimates.

One minor normalization issue is kept explicit in that truncation argument: the full-source strengths \(u\) are held fixed, and \(M=D_ucD_u\) depends only on the source-free covariance and these strengths. Its operator hypothesis is therefore unchanged by truncating \(w\). If an adapted \(u\) is selected using the final source, it is still that deterministic final choice throughout this passage.

The constants in (DL4) are uniform over graph, source and observation dimension under the displayed matrix condition and \(|\theta|\|v\|<1\). This is a true all-orders bound, not a fixed-window Taylor remainder. Its domain is nevertheless a directional one, as explained next.

## 6. What this does not prove

The binary noisy posterior has numerator divided by its full output density. The Gaussian noisy posterior has a random field vector whose number of coordinates grows with \(I\). Neither is a deterministic scalar tilt in one fixed direction. The estimates above cannot simply be applied after normalizing that random direction while ignoring the size of its field parameter: the condition \(|\theta|\|v\|<1\) must still hold.

In Gaussian observation coordinates \(Z=D_uq_I\), the posterior field is \(O(t)\cdot Z\). A bound based on its Euclidean norm is not uniform when a fixed positive observation time is used on a growing window. The binary fields likewise form an entire vector. This manuscript supplies no cancellation of their output normalizer and no estimate of the averaged posterior Hilbert–Schmidt kernel in the Gaussian flow.

Conditioning on one scalar statistic \(T_v\) also does not inherit allocation FKG merely because that statistic is increasing. Its level sets need not preserve the lattice condition. Observing \(T_v\) through a scalar Gaussian channel introduces the term \(-tT_v^2/2\) in the posterior, which is not a constant because \(T_v\) is not a single Ising bit. The diagonal-coordinate channel's exact field-tilt argument therefore cannot be transferred to that scalar channel unchanged.

The proved all-order directional control is a new quantitative property of the actual source. The unresolved goal remains the full noisy-observation even variance or its exact source-weighted covariance/Hessian expression, followed by a suitable actual spatial lower estimate. No uniform \(\operatorname{Var}(m_t)\le Kt^2A\), positive macroscopic deficit, pure-power normalization, or conformal scaling limit is claimed.

## 7. Provenance and review

The original source identities are inherited from the reviewed [allocation theorem](../../../../../allocation-variance/mp/author/sources/query-bridge.md) and current-color realization. The first-root Wick recursion and two-source coefficient bound are reconstructed explicitly here, with the same scope as the all-order coefficients in [weak-allocation-observation.md](../../../../pta/author/sources/weak-allocation-observation.md). The root and query contributors independently obtained that coefficient hierarchy during their weak-channel development. That inherited overlap is counted once.

The new derivation in this manuscript is the uniform Gaussian bilinear comparison, its source-sensitive matrix factors, the all-order directional Laplace theorem and the deterministic source-aligned probe. It was developed by the coordinator without contribution from the nonparticipant reviewer. Gaussian integration is used as a proved comparison computation; the physical Ising source is not replaced by a Gaussian model in the statement. The energy contributor's [complete independent review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/allocation-directional-laplace-review.md) accepts DL1–DL18, all constants, repeated labels, signed directions and the actual critical and fixed summable-source passages. No mathematical revision was requested. The reviewed mathematical freeze is 95485aea9c07a76fdf077ee9ae97f2824f657d7d09aefde955b276472ead07a2; only review metadata changed afterward. No numerical experiment was needed.
