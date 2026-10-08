# Batch 08

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch develops weak observations of the actual allocation, an all-order directional estimate, and their connection to the original full Gaussian spatial source. The exact three-dimensional non-Gaussian conformal scaling-limit proposition remains unresolved.

## 1. A normalized observation with an exact odd gain

Keep the original two independent Ising replicas, source \(X,X'\), \(C=EX^2\), allocation \(q=\sigma\tau\), and the original mean-one forced densities \(f,g\). Write
\[
m=(f+g)/2=E(X^2/C\mid q),\qquad
d=(f-g)/2=E(XX'/C\mid q),\qquad
\delta=Ed^2-\operatorname{Var}m.
\]
For a finite observation set \(I\), define
\[
G_{ij}=E\sigma_i\sigma_j,\qquad
c_{ij}=G_{ij}^2,\qquad
s_i=\frac{(EX\sigma_i)^2}{C}.
\]
Choose deterministic nonnegative strengths \(u_i\) satisfying
\[
M=D_ucD_u,\qquad \|M\|_{\mathrm{op}}\le1,\qquad
A=\sum_i u_i^2s_i^2.
\]
This \(A\) is the weak-observation coefficient; it is not the augmented-current collision probability called \(A\) in an earlier manuscript.

The [binary-channel proof](../work/weak-allocation-observation.md) observes independent output bits with conditional means \(\sqrt t\,u_iq_i\), \(0\le t<1\). The [Gaussian-channel proof](../work/gaussian-allocation-observation.md) observes
\[
O_i(t)=t u_iq_i+B_i(t),\qquad t\ge0.
\]
Both retain the exact original source densities and actual output law. Their posteriors are finite linear-field tilts of the allocation, so the inherited allocation FKG property survives. For either channel, with source posteriors \(m_t,d_t,f_t,g_t\),
\[
0\le\mathcal D_I(t):=1-E(f_tg_t)
=E d_t^2-\operatorname{Var}(m_t)\le\delta.
\]
The output covariance matrices differ: the binary one is \(I+t(M-D_u^2)\), whereas the normalized Gaussian one is \(I+tM\). Linear projection against the actual outputs gives, for both,
\[
\boxed{E d_t^2\ge \frac{tA}{1+t}.}
\]
This holds throughout the stated strength domain. It is not only a leading Taylor coefficient.

The remaining estimate would be
\[
\operatorname{Var}(m_t)\le K_{\rm ev}t^2A
\tag{B8-open}
\]
for a fixed positive strength range, uniformly over the intended windows, sources and graphs or over a sufficient actual critical subclass. Such a bound would give
\[
\delta\ge tA\left(\frac1{1+t}-K_{\rm ev}t\right).
\]
The displayed implication is proved; (B8-open) is not.

## 2. Exact binary response and the second-order coefficient

The binary output density against uniform signs is
\[
Z_t(\xi)=E_\mu\prod_{i\in I}(1+\sqrt t\,u_i\xi_iq_i).
\]
Source posteriors divide by this same \(Z_t\), and their expectation is under \(Z_t\nu\). With separate coordinate strengths \(r_i\), condition on the outputs other than \(i\), and put
\[
x_i=E(q_i\mid\xi_{-i}),\quad
a_i=\operatorname{Cov}(f,q_i\mid\xi_{-i}),\quad
b_i=-\operatorname{Cov}(g,q_i\mid\xi_{-i}).
\]
The exact increment and derivative are
\[
\mathcal D_I-\mathcal D_{I\setminus i}
=r_iE\frac{a_ib_i}{1-r_ix_i^2},\qquad
\partial_{r_i}\mathcal D_I
=E\frac{a_ib_i}{(1-r_ix_i^2)^2}\ge0.
\]
The other-output law is independent of \(r_i\), which is essential for the derivative. This does not replace the conditioned \(a_i,b_i\) by empty-history responses.

At zero field,
\[
\ell_{ij}:=E[(m-1)q_iq_j]
=\frac{G_{ij}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j),
\qquad
0\le\ell_{ij}\le2\sqrt{c_{ij}s_is_j}.
\]
Retaining the denominator in the expansion gives
\[
\mathcal D_I(t)=tA-t^2B+O_I(t^3),
\]
\[
B=\sum_{i<j}u_i^2u_j^2
\big(2c_{ij}s_is_j+\ell_{ij}^2\big)\le3A,
\qquad
\operatorname{Var}(m_t)
=t^2\sum_{i<j}u_i^2u_j^2\ell_{ij}^2+O_I(t^3).
\]
The leading even coefficient is at most \(2A\). The remainders belong to a fixed finite experiment and are not asserted uniform in a growing window.

The same manuscript proves the source-adapted normalization
\[
u_i^2=\frac{s_i}{(cs)_i}\quad(s_i>0),\qquad u_i=0\quad(s_i=0).
\]
A positive diagonal conjugation makes its nonzero weighted covariance block stochastic; its operator norm is exactly one. The resulting coefficient satisfies
\[
A_{\rm ad}
=\sum_{s_i>0}\frac{s_i^3}{(cs)_i}
\ge\frac{(\sum_i s_i^2)^2}{s^Tcs}
\ge\frac{\sum_i s_i^2}{B_I},\qquad
B_I=\max_i\sum_{j\in I}c_{ij}.
\]
No optimality of this choice is claimed.

## 3. The Gaussian flow isolates the precise averaged kernel

The Gaussian proof constructs the actual filtering martingales and innovations. For any integrable source observable \(F\), define
\[
b_i^F=u_i\operatorname{Cov}_t(F,q_i),\quad
R_{ij}=u_iu_j\operatorname{Cov}_t(q_i,q_j),
\]
\[
H_{ij}^F=u_iu_j
E_t[(F-F_t)(q_i-E_tq_i)(q_j-E_tq_j)].
\]
The exact mixed-covariance stochastic differential equation is
\[
db^F=H^F\,dW-Rb^F\,dt.
\]
For the even source, \(b^m(0)=0\), and therefore
\[
\operatorname{Var}(m_t)
=\int_0^t(t-s)
\left(E\|H^m(s)\|_{\rm HS}^2
-2E[(b^m)^TRb^m](s)\right)\,ds.
\]
The last term is nonnegative before its subtraction. Consequently
\[
\boxed{\delta\ge\frac{tA}{1+t}
-\int_0^t(t-s)E\|H^m(s)\|_{\rm HS}^2\,ds.}
\]
The initial bound \(\|H^m(0)\|_{\rm HS}^2\le4A\) is proved. A uniform averaged bound \(E\|H^m(s)\|_{\rm HS}^2\le LA\), or a suitable integrated version, remains open.

Two exact covariance budgets further delimit that task. With \(Z=D_uq\), \(z_t=E(Z\mid O)\), the base posterior covariance satisfies
\[
E R_t=M-\operatorname{Cov}(z_t)\preceq M\preceq I.
\]
Under the actual source measure \(m\mu\), let \(R_t^m,z_t^m\) be the source posterior covariance and mean. Then
\[
H_t^m=m_t(R_t^m-R_t)+\frac{b_tb_t^T}{m_t},
\]
\[
E[m_tR_t^m]
=M+H_0^m-E[m_tz_t^m(z_t^m)^T]
\preceq M+H_0^m.
\]
The fixed-source positive floor for \(m_t\) follows from the already reviewed FK projection. These first-moment matrix identities do not imply the required square-integrability bound for \(H_t^m\).

## 4. A true all-order directional theorem

The [directional Laplace proof](../work/allocation-directional-laplace.md) goes beyond fixed Taylor coefficients while keeping the original physical source. For any real vector \(v\), set
\[
T_v=\sum_i u_iv_iq_i,\qquad \kappa=\|v\|_2.
\]
For \(|\theta|\kappa<1\), it proves
\[
1\le Ee^{\theta T_v}
\le(1-\theta^2\kappa^2)^{-1/2},
\]
\[
\left|E[(m-1)e^{\theta T_v}]\right|
\le\frac{\theta^2\sqrt A\,\kappa^2}
{(1-\theta^2\kappa^2)^{3/2}},
\qquad
\left|E[d e^{\theta T_v}]\right|
\le\frac{|\theta|\sqrt A\,\kappa}
{(1-\theta^2\kappa^2)^{3/2}}.
\]
The even moments satisfy
\[
E T_v^{2k}\le[(2k-1)!!]^2\kappa^{2k}.
\]
The constants are independent of the observation dimension under the stated matrix hypothesis.

The proof first establishes the original current-pairing recursion with repeated formal labels. Isolating the mutual pairing of the two source labels before subtracting gives the centered physical coefficient bound
\[
0\le\operatorname{Cov}(X^2,\sigma_S)
\le2\sum_{i<j\in S}(EX\sigma_i)(EX\sigma_j)G_{S\setminus\{i,j\}}.
\]
Thus the connected source coefficient can be compared to its exact Wick counterpart, without subtracting two unrelated upper estimates. Two independent Gaussian comparison fields yield a bilinear matrix \(B\), with
\[
\operatorname{Tr}B^2\le\kappa^2,\qquad
e^TBe\le\sqrt A\,\kappa,\qquad
e^TB^2e\le\sqrt A\,\kappa^2.
\]
The Gaussian determinant and two source covariance blocks then give the displayed convergent estimates. The factor is \(\sqrt A\), not \(A\).

When \(A>0\), choose \(v_i=u_is_i/\sqrt A\). The actual deterministic tilt proportional to \(e^{T_v/4}\mu\) obeys
\[
E_\theta f-1\ge\frac{\sqrt{15}}{16}\sqrt A,\qquad
1-E_\theta g\ge\frac{161}{240\sqrt{15}}\sqrt A.
\]
This distinguishes the two original sources under a controlled deterministic tilt. It is not itself a bound for their original covariance. A full noisy observation has a random vector field; its norm cannot be discarded from the convergence condition. A scalar Gaussian measurement of \(T_v\) introduces \(-tT_v^2/2\) into the posterior and does not inherit the diagonal bit-channel FKG argument.

## 5. Connection to the original full Gaussian spatial source

The [spatial-source proof](../work/weak-observation-gaussian-source.md) uses the actual translation-invariant critical \(G\), without assuming a critical exponent. For
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=(G*w_R)(0),\quad
W_R=\sum_xw_R(x),\quad
F_R(i)=(G*w_R)(i),
\]
it proves
\[
w_R(i)\lambda_R\le F_R(i)\le\lambda_R,\qquad
\lambda_RW_{R/\sqrt2}\le C_R\le\lambda_RW_R.
\]
The lower convolution bound uses reflection \(x\leftrightarrow -x\) and the Gaussian cosh factor. The upper one uses positive definiteness of the Gaussian sequence and of \(G\); radial monotonicity is not assumed.

On the observation ball \(I_R=\{i:|i|\le R\}\), define the actual overlap sum
\[
\mathcal B(2R)=\sum_{|z|\le2R}G(z)^2.
\]
Uniform row normalization and the source-adapted choice then satisfy
\[
\boxed{
A_{\rm ad}(R)\ge A_{\rm unif}(R)
\ge c\,\frac{\lambda_R^2}{R^3\mathcal B(2R)}.}
\]
Every admissible \(A\) is also at most one, by an actual covariance projection of \(d\). These are exact inequalities for the full summable Gaussian at each fixed \(R\).

The two remaining requirements are now distinct. One needs the uniform even estimate, and also a nonvanishing actual spatial ratio along the sequence required by the eventual scaling-limit argument. Neither is supplied by this batch.

An explicitly conditional power-law diagnostic is retained only to assess this normalization: if two-sided \(G(x)\asymp(1+|x|)^{-\alpha}\), \(0<\alpha<3\), were given, both coefficients would have orders \(1\), \(1/\log R\), or \(R^{3-2\alpha}\) according as \(\alpha<3/2\), \(\alpha=3/2\), or \(\alpha>3/2\). The proof includes uniform row estimates at the observation-ball boundary. This is not an assumed answer for the actual critical exponent.

## 6. Exact failures that constrain the next proof

The Gaussian manuscript rejects a pathwise posterior shortcut using an actual finite free ferromagnet: the complete graph on 64 vertices with \(\tanh J=1/64\). An exact 65-term integer certificate gives a strictly positive fourth cumulant for \(S=\sum_iq_i\). A small uniform allocation field therefore increases its directional covariance. After normalization of the original covariance to operator norm one, an open set of actual Gaussian posterior fields has operator norm greater than one with positive probability at any positive time.

This disproves an implication of the form \(M\preceq I\Rightarrow R_t\preceq I\) almost surely at the all-finite-graph scope. It does not disprove the averaged identity in Section 3, the averaged Hessian bound, or a critical cubic statement. The exact [certificate](../check/gaussian_allocation_certificate.py) and [output](../check/gaussian_allocation_certificate.json) were independently replayed once and retained; no further sweep was needed.

The [linked-block calibration](../work/weak-observation-linked-blocks.md) uses \(n\) disjoint physical ferromagnetic edges, with a fixed source on the first edge. Put \(\kappa=\tanh J\), \(r=t/(1+\kappa^2)\), \(z=r\kappa^2\), and \(\ell=\kappa(1-\kappa)\). The admissible matrix norm, source and \(A\) are fixed. Against the uniform output reference,
\[
E_\nu Z_n^{-1}=(1-z^2)^{-n},\qquad
E_\nu E_n^2=(r\ell)^2(1+z^2)^{n-1}.
\]
Both grow exponentially. The actual posterior variance is instead
\[
\operatorname{Var}(m_t)=E_\nu(E_n^2/Z_n)
=\frac{(r\ell)^2}{1-z^2},
\]
independent of \(n\), because the unrelated block likelihoods cancel pointwise. The example rejects these isolated-factor bounds, not the correctly normalized posterior estimate. It explicitly notes that the source-adapted convention removes its zero-source-response output coordinates.

The separately reviewed [positive-source extension](../work/weak-observation-active-blocks.md) removes that limitation by putting source weight one at every vertex. Its exact conditional quadratic density is \(m_n=n^{-1}\sum_bm_b\): the cross-block terms vanish by conditional block independence and simultaneous replica reversal. Every source response is \(s_0/n>0\), and the source-adapted strengths still equal \(u^2=(1+\kappa^2)^{-1}\). With \(A_0=(1+\kappa)^2/[2(1+\kappa^2)]\) and \(\delta_0=(1+3\kappa)/[2(1+\kappa)]\),
\[
A_{{\rm ad},n}=A_0/n,\qquad
\delta_n=\delta_0/n,\qquad
\operatorname{Var}(m_{n,t})=\frac{(r\ell)^2}{n(1-z^2)}.
\]
Nevertheless,
\[
E_\nu E_n^2=(r\ell)^2(1+z^2)^{n-2}(n^{-1}+z^2),
\]
so \(E_\nu E_n^2/(t^2A_{{\rm ad},n})\) grows exponentially. Its uniform-reference cross terms are nonzero; division by \(Z_n\) makes those particular cross terms vanish in the correct variance integral. The normalized posterior has precisely the intended scale. These remain disconnected finite graphs, and their \(1/n\) physical deficit is independent-block cumulant dilution.

## 7. Sources, independent reviews and retained scope

The binary and Gaussian developments share the original source framework and the same odd linear-projection idea. The first-root coefficient hierarchy was also obtained independently by root and query contributors. Such overlapping development is counted once, not as an extra nonparticipant review. The Gaussian evolution, binary finite-strength derivative, new directional matrix comparison and spatial Gaussian estimates remain separately stated results.

| Manuscript | Development | Complete nonparticipant review |
| --- | --- | --- |
| Binary weak observation, WA0–23 including WA22a | Query contributor and coordinator | [Endpoint review](../msg/weak-allocation-observation-review.md); WA0 expressly remains an unproved target |
| Gaussian observation, GA1–29 | Energy contributor, with disclosed overlap in the initial flow | [Endpoint review](../msg/gaussian-allocation-observation-review.md), including the exact certificate and the separately frozen covariance-budget increment |
| Original Gaussian spatial source | Coordinator | [Query review](../msg/weak-observation-gaussian-source-review.md), including the critical and conditional-power scopes |
| Directional Laplace theorem, DL1–18 | Coordinator | [Energy review](../msg/allocation-directional-laplace-review.md), all constants, repeated labels and signed directions |
| Exact block denominator cancellation, LB1–11 | Query contributor | [Coordinator review](../msg/weak-observation-linked-blocks-review.md), all actual and reference normalizers |
| Positive-response source-adapted blocks, AB1–12 | Query contributor | [Endpoint review](../msg/weak-observation-active-blocks-review.md), conditional source cross terms, actual variance and unweighted cross terms |

The complete actual critical passage is performed at fixed source and finite observation window. Source truncation then recovers each fixed nonnegative summable source. No newly asserted quenched infinite-volume limit, scale-uniform truncation rate, or uniform Taylor remainder is used. Every review retains the mathematical freeze and final canonical version.

The [bounded primary-source intake](../msg/weak-observation-literature-intake.md) fixes what the Duminil-Copin–Panis paper actually proves about reflected two-point lower bounds and critical bubble divergence. It does not import a same-source inverse-bubble fourth-deficit estimate. The Aizenman–Graham paper's bibliographic record was checked, but an unavailable full theorem was not adopted. The Gaussian review separately checks the ordinary single-spin arbitrary-field covariance theorem and records why it cannot simply be applied to the product allocation.

## 8. Next question and publication boundary

The new evidence favors retaining the full posterior normalization, or an equivalent source-connected cancellation, when studying the averaged even mode. An isolated inverse-density bound and an unweighted numerator norm both fail even for exact physical block models. Replacing an averaged posterior covariance by a pathwise zero-field ceiling also fails at the all-graph scope.

The next quantitative work should therefore address the actual integrated \(H^m\) square, a directly normalized binary posterior estimate, or a genuinely FKG-preserving observation with an independently proved covariance gain. A scalar deterministic tilt by itself does not close that task. The separate spatial ratio is retained as a second open obligation.

This batch changes only this unit's explicitly frozen reviewed files and its continuation records. Later developments remain outside that immutable snapshot. Publication uses a fresh main parent, preserves all intervening peer commits, and advances by a nonforced expected-parent update. The original instruction files and every other unit remain unchanged.
