# Collective magnetic response after exact retained-spin conditioning

Unit: **Ising 3.3.9**. Batch 14. Author: **trace_amplitude**. Date: 2026-10-12 UTC. Mathematical intake: e7ac6a699f3cf6bf3d5c5ded392327cae8baad10.

## Status and contribution

The actual linear trace field from [TR](trace-response.md) has a useful second conditioning: given its complement, the retained spins are independent. Its direct conditional magnetic curvature has only a source-square budget. The critical response is consequently carried by the collective conditional mean, evaluated under an explicitly identified actual magnetic marginal.

This note proves an all-real-field curvature comparison, a response-deficit comparison with a field-independent error, and a relative-entropy comparison with the frozen conditional-mean tilt. All use the original source variance. A fixed positive deficit for the collective response would imply an original positive fourth amplitude through the existing Lee–Yang certificate. No such positive deficit is proved here.

The total fourth cumulance formula identifies every conditional-noise term and bounds their sum by \(O(\chi_N^{-1})\). Moreover, the local conditional fourth cumulant has both signs on configurations of positive probability in the actual original model. Thus conditional independence and local spin nonlinearity do not pay the required amplitude. The complete [original problem](../input/problem.md), including its real-Schwartz witness, full real-mesh convergence, all mixed moments, OS/clustering and full Möbius covariance, remains open.

## 1. Actual field, normalization and the second conditioning

Let \(\mu_c=\mu_{\beta_c}^{\mathrm f}\) be the prescribed zero-field infinite-volume state on the original unit-coupling cubic lattice. Set
\[
 S=\{x:x_1+2x_2+3x_3=0\pmod7\},\qquad Q=\mathbb Z^3\setminus S.
 \tag{TA1}
\]
Every nearest neighbor of \(s\in S\) belongs to \(Q\). There are no edges within \(S\). This elementary geometry is inherited from PD1–PD2 and was checked directly. The law of \(Q\) below is always its **actual marginal** of the original state. Its unconditional marginal is not declared high temperature.

First take any nonzero nonnegative summable coefficients \(a_s\), \(s\in S\), and any deterministic \(V>0\). Define
\[
 X=\frac1{\sqrt V}\sum_{s\in S}a_s\sigma_s,\quad
 b_s=\frac{a_s}{\sqrt V},\quad
 v=E_{\mu_c}X^2,\quad
 \epsilon=\sum_{s\in S}b_s^2,\quad b_*=\sup_s b_s.
 \tag{TA2}
\]
All these quantities are finite. The sum is a bounded random variable at each fixed source; \(v>0\). Under the actual linear magnetic tilt,
\[
 \frac{d\mu_t}{d\mu_c}=e^{tX-p(t)},\qquad
 p(t)=\log E_{\mu_c}e^{tX},\qquad
 \pi_t=\mu_t|_Q,\qquad t\in\mathbb R .
 \tag{TA3}
\]
Thus the physical field at \(s\) is \(t a_s/\sqrt V=t b_s\), and it is zero at every site in \(Q\).

For a complement configuration \(\omega\), put
\[
 H_s(\omega)=\beta_c\sum_{y\sim s}\omega_y,\qquad
 m_s(t,\omega)=\tanh(H_s(\omega)+t b_s),
\]
\[
 Y_t(\omega)=\sum_s b_s m_s(t,\omega),\qquad
 C_t(\omega)=\sum_s b_s^2\{1-m_s(t,\omega)^2\}.
 \tag{TA4}
\]
The fixed observable \(Y_0\) is a sum of local nonlinear functions of the six neighbors of each retained site. The subscript in \(Y_t\) records an explicit change of the local conditional means. The measure \(\pi_t\) changes as well. These two dependencies will be kept separate.

The DLR law on any finite set \(F\subset S\), conditional on its exterior, is the product of Bernoulli laws with means \(m_s(0,\omega)\): no interaction joins two sites of \(F\), and all their neighbors are already in \(Q\). This conditional expectation depends only on \(Q\). Taking its conditional expectation given all of \(Q\) proves the same product formula for \(\mu_c(\sigma_F\mid Q)\). Consistency for the finite sets \(F\) identifies the entire countable product conditional law. Multiplying by the bounded density in TA3 changes those means to \(m_s(t,\omega)\). For an infinite summable source the finite source products converge uniformly, since \(\log\cosh\) is 1-Lipschitz and \(\sum_s|b_s|<\infty\).

Consequently, in the original infinite-state experiment,
\[
 E_{\mu_t}(X\mid Q)=Y_t,\qquad
 \operatorname{Var}_{\mu_t}(X\mid Q)=C_t,\qquad
 0\le C_t\le\epsilon .
 \tag{TA5}
\]
There is no growing outer-volume approximation in this identity. Its finite-graph version holds on every actual finite nearest-neighbor subgraph with this \(S\), using its existing neighbors and couplings. It needs no lower variance bound until a scale conclusion is drawn.

The original positive-source GHS inequality, with spin reversal for negative \(t\), supplies
\[
 0\le p''(t)\le p''(0)=v,\qquad
 E_{\mu_c}e^{uX}\le e^{vu^2/2},\quad u\in\mathbb R.
 \tag{TA6}
\]
For infinite summable sources these are the inherited finite free-box, fixed-source, then source-tail limits recorded in RR §§1–2 and TR. No GHS or Lee–Yang theorem for the nonlinear observable \(Y_0\) is assumed.

For the application to the original probe choose a fixed nonzero \(f\ge0\) in \(\mathcal S(\mathbb R^3)\), every sufficiently large real \(N\), and
\[
 M_N=\sum_x f(x/N)\sigma_x,\quad V_N=E_{\mu_c}M_N^2,\quad
 a_s=7f(s/N),\quad V=V_N.
 \tag{TA7}
\]
TR4, TR16 and TR17 then give, with \(n=\lceil N\rceil\),
\[
 V_N\asymp_f N^3\chi_n,\quad
 v_N=1+O_f(\chi_n^{-1/2}),\quad
 \epsilon_N=\frac{49\sum_{s\in S}f(s/N)^2}{V_N}
 \asymp_f\chi_n^{-1}\longrightarrow0,\quad
 b_{*,N}=O_f(V_N^{-1/2}).
 \tag{TA8}
\]
Every denominator in this note remains \(V_N\), rather than the trace's own variance or the variance of \(Y_0\). The existing TR approximation to the original field is inherited and is not reproved here.

## 2. Exact marginal likelihood and its nonlinear remainder

The conditional product in TA5 gives
\[
 \log E_{\mu_c}(e^{tX}\mid Q)
 =\sum_s\{\log\cosh(H_s+t b_s)-\log\cosh H_s\}
 =tY_0+R_t ,
 \tag{TA9}
\]
where
\[
 R_t=\sum_s\{\log\cosh(H_s+t b_s)-\log\cosh H_s
                         -t b_s\tanh H_s\}.
\]
Each summand is a convex Taylor remainder. Since
\((\log\cosh)''=\operatorname{sech}^2\in[0,1]\), summation yields the pointwise bounds
\[
 0\le R_t\le\frac{\epsilon t^2}{2},\qquad
 \partial_t R_t=Y_t-Y_0,\qquad
 \partial_t^2R_t=C_t\in[0,\epsilon].
 \tag{TA10}
\]
In particular,
\[
 0\le Y_t-Y_0\le\epsilon t\quad(t\ge0),\qquad
 |Y_t-Y_0|\le\epsilon|t|\quad(t\in\mathbb R).
 \tag{TA11}
\]
For negative \(t\), the increment belongs to \([-\epsilon|t|,0]\). Its range length is at most \(\epsilon|t|\) for every real \(t\). Differentiation of the infinite sum is justified by \(\sum|b_s|\), \(\sum b_s^2\), and fixed-parameter boundedness.

Thus
\[
 \frac{d\pi_t}{d\pi_0}
 =e^{tY_0+R_t-p(t)} .
 \tag{TA12}
\]
This is the actual magnetic marginal on \(Q\), including its original interactions and all dependence among its spins. In particular \(R_t\) is not averaged against an independent or unweighted complement law.

Let
\[
 q(t)=\log E_{\pi_0}e^{tY_0},\qquad
 \frac{d\rho_t}{d\pi_0}=e^{tY_0-q(t)},\qquad
 \alpha_t=\frac{\epsilon t^2}{2}.
 \tag{TA13}
\]
Then \(\rho_t\) is a well-defined **frozen conditional-mean tilt**, not the physical linear-source marginal. The elementary likelihood comparison gives
\[
 0\le p(t)-q(t)\le\alpha_t.
 \tag{TA14}
\]
A conditional pressure bracket of this type was already available for the other conditioning in PD27. The new use here includes the explicit product likelihood, its differentiated remainder, the actual marginal comparison and the curvature statements below.

There is a sharper comparison of the two marginal laws:
\[
 \boxed{\quad
 D_{\rm KL}(\pi_t\Vert\rho_t),\ D_{\rm KL}(\rho_t\Vert\pi_t)
       \le\frac{\alpha_t^2}{8}
       =\frac{\epsilon^2t^4}{32},\qquad
 d_{\rm TV}(\pi_t,\rho_t)\le\frac{\alpha_t}{4}
       =\frac{\epsilon t^2}{8}.
 \quad}
 \tag{TA15}
\]
Here total variation is \(\sup_A|P(A)-Q(A)|\). To prove the entropy bounds, for fixed \(t\) set
\(F(u)=\log E_{\rho_t}e^{uR_t}\), \(0\le u\le1\).
Then \(F''(u)=\operatorname{Var}_{u}(R_t)\le\alpha_t^2/4\), because \(R_t\in[0,\alpha_t]\). The two relative entropies are
\[
 F'(1)-F(1)=\int_0^1 uF''(u)\,du,\qquad
 F(1)-F'(0)=\int_0^1(1-u)F''(u)\,du.
\]
For a direct total-variation proof, the derivative of the probability of an event \(A\) along this interpolation is \(\operatorname{Cov}_u(\mathbf1_A,R_t)\). Writing this as \(P_u(A)(1-P_u(A))\{E_u(R_t\mid A)-E_u(R_t\mid A^c)\}\) bounds its absolute value by \(\alpha_t/4\); zero-probability cases follow by continuity. Integration and the supremum over \(A\) prove the stated bound without a separate entropy inequality.

Thus the full actual complement marginal, rather than just its first few moments, is approximated by the fixed-observable tilt uniformly on \(T_N^2\epsilon_N\to0\). This is not a total-variation approximation of the entire physical spin configuration by an unperturbed conditional product.

## 3. Actual magnetic curvature and the frozen collective variance

Differentiation of the actual pressure and conditional variance decomposition give
\[
 \boxed{\quad
 p'(t)=E_{\pi_t}Y_t,\qquad
 p''(t)=E_{\pi_t}C_t+\operatorname{Var}_{\pi_t}Y_t.
 \quad}
 \tag{TA16}
\]
The first term is the direct conditional response of the independent retained spins. The second is the response due to changing the collective complement configuration.

These identities can also be checked directly from TA12. Its logarithmic score is \(Y_t-E_{\pi_t}Y_t\); consequently
\[
 \frac d{dt}E_{\pi_t}Y_t
 =E_{\pi_t}\partial_tY_t
       +\operatorname{Cov}_{\pi_t}(Y_t,Y_t).
\]
The first derivative is \(C_t\), not zero. Conversely, for the frozen function,
\[
 \frac d{dt}E_{\pi_t}Y_0
 =\operatorname{Cov}_{\pi_t}(Y_0,Y_t),
 \tag{TA17}
\]
which is not automatically \(\operatorname{Var}_{\pi_t}Y_0\).

The curvature comparison with the fixed local observable is
\[
 \boxed{\quad
 \left|p''(t)-\operatorname{Var}_{\pi_t}Y_0\right|
 \le \epsilon+\sqrt v\,\epsilon|t|+\frac{\epsilon^2t^2}{4},
 \qquad t\in\mathbb R .
 \quad}
 \tag{TA18}
\]
Indeed, TA6 and TA16 imply \(\operatorname{Var}_{\pi_t}Y_t\le v\). By TA11 the standard deviation of \(Y_t-Y_0\) is at most \(\epsilon|t|/2\). Expanding the variance of \(Y_t-(Y_t-Y_0)\) and applying Cauchy–Schwarz therefore gives
\[
 \left|\operatorname{Var}_{\pi_t}Y_t-
           \operatorname{Var}_{\pi_t}Y_0\right|
 \le\sqrt v\,\epsilon|t|+\epsilon^2t^2/4.
\]
Add \(E_{\pi_t}C_t\le\epsilon\). No derivative of a pressure ordering is used.

In TA7, \(v_N\) is bounded and \(\epsilon_N=O_f(\chi_n^{-1})\). Thus TA18 tends to zero uniformly over \(|t|\le T_N\) whenever
\[
 \epsilon_N T_N\longrightarrow0,
 \quad\hbox{in particular whenever }T_N=o(\chi_n).
 \tag{TA19}
\]
This window is for the variance of \(Y_0\) under the **actual** marginal \(\pi_t\). It does not assert closeness to the frozen tilt \(\rho_t\) on that larger window.

For clarity, that second comparison also has an explicit budget. TA12–TA14 give
\(e^{-\alpha_t}\le d\rho_t/d\pi_t\le e^{\alpha_t}\).
For any square-integrable \(F\), its variance is the infimum over constants \(c\) of \(E(F-c)^2\); hence
\[
 e^{-\alpha_t}\operatorname{Var}_{\pi_t}F
 \le\operatorname{Var}_{\rho_t}F
 \le e^{\alpha_t}\operatorname{Var}_{\pi_t}F.
\]
The standard-deviation argument above also gives
\(\sqrt{\operatorname{Var}_{\pi_t}Y_0}\le\sqrt v+\epsilon|t|/2\). Since \(q''(t)=\operatorname{Var}_{\rho_t}Y_0\),
\[
 \boxed{\quad
 |p''(t)-q''(t)|
 \le \epsilon+\sqrt v\,\epsilon|t|+\frac{\epsilon^2t^2}{4}
 +(e^{\epsilon t^2/2}-1)
       \left(\sqrt v+\frac{\epsilon|t|}{2}\right)^2 .
 \quad}
 \tag{TA20}
\]
It follows that the actual and frozen-tilt curvatures agree uniformly when
\(T_N^2\epsilon_N\to0\), and differ by \(O_{f,T}(\chi_n^{-1})\) on each fixed real interval. No Lee–Yang or GHS property of \(q\) is inferred.

## 4. A collective response certificate with no field-window error

Define the fixed original local variance constant
\[
 \kappa=E_{\mu_c}
 \operatorname{sech}^2\!\left(\beta_c\sum_{y\sim0}\sigma_y\right),
 \qquad
 0<\operatorname{sech}^2(6\beta_c)\le\kappa\le1.
 \tag{TA21}
\]
This is the same inherited DLR coefficient as LD1–LD3, not a new non-Gaussian amplitude. Translation invariance and TA4 give
\[
 E_{\pi_0}C_0=\kappa\epsilon,\qquad
 v_0:=\operatorname{Var}_{\pi_0}Y_0=v-\kappa\epsilon .
 \tag{TA22}
\]
All zero-field means here vanish by spin reversal.

For \(t>0\), compare the true Gaussian-response deficit with a collective one:
\[
 \mathcal D(t)=v-\frac{p'(t)}t,\qquad
 \mathcal K(t)=v_0-\frac{E_{\pi_t}Y_0}{t}.
 \tag{TA23}
\]
Equations TA11, TA16 and TA22 imply the stronger one-sided bounds
\[
 \boxed{\quad
 \mathcal K(t)-(1-\kappa)\epsilon
 \le\mathcal D(t)
 \le\mathcal K(t)+\kappa\epsilon,\qquad t>0.
 \quad}
 \tag{TA24}
\]
In particular \(|\mathcal D(t)-\mathcal K(t)|\le\epsilon\) for **every** positive field, with no factor of \(t\). The identity behind the bound is
\[
 \mathcal D(t)-\mathcal K(t)
 =\kappa\epsilon-\frac{E_{\pi_t}(Y_t-Y_0)}t .
\]
The division by \(t\) is harmless down to zero because the increment has already been bounded by \(\epsilon t\). Define both deficits at zero by continuity.

For a version stated through collective variance contraction, put
\[
 \mathcal J(t)=\frac1t\int_0^t
       \{v_0-\operatorname{Var}_{\pi_s}Y_0\}\,ds .
 \tag{TA25}
\]
TA16–TA18, keeping the conditional-variance term separately, give
\[
 \mathcal D(t)\ge\mathcal J(t)
 -(1-\kappa)\epsilon-\frac{\sqrt v\,\epsilon t}{2}
                              -\frac{\epsilon^2t^2}{12},
 \tag{TA26}
\]
and the reverse bound with \(+\kappa\epsilon\) and the same two absolute error terms. One may also derive the relation between \(\mathcal K\) and \(\mathcal J\) by integrating TA17; its extra covariance is explicitly the one involving \(Y_s-Y_0\). It is not omitted.

The inherited bounded-source Lee–Yang product applies to the **linear** variable \(X\):
\[
 E e^{zX}=\prod_j(1+\lambda_jz^2),\quad
 \sum_j\lambda_j=v/2,\quad
 -\kappa_4(X)=12\sum_j\lambda_j^2 .
\]
At real \(t>0\),
\[
 \mathcal D(t)
 =2t^2\sum_j\frac{\lambda_j^2}{1+\lambda_jt^2}
 \le \frac{t^2}{6}\{-\kappa_4(X)\}.
\]
Thus the usable finite-source certificate is
\[
 \boxed{\quad
 -\kappa_4(X)\ge
 \frac6{t^2}\left[\mathcal K(t)-(1-\kappa)\epsilon\right]_+,
 \qquad t>0.
 \quad}
 \tag{TA27}
\]
The corresponding expression from TA26 is valid with its displayed error. This is a quantitative way to use a separately proved collective response contraction. It does not supply that contraction.

For TA7, let
\(\delta_N^{\rm orig}=3-E(M_N/\sqrt{V_N})^4\).
TR16 and TR18–TR19 give
\[
 \delta_N^{\rm orig}
 =-\kappa_4(X_N)+O_f(\chi_n^{-1/2}).
 \tag{TA28}
\]
Indeed the trace's own-variance fourth defect differs from the original one by that error, \(v_N=1+O_f(\chi_n^{-1/2})\), and every unit-variance positive-source fourth defect lies in \([0,2]\). This explicitly pays the common-denominator conversion.

In particular, for a fixed \(t_0>0\), an independently established
\[
 \liminf_{N\to\infty}\mathcal K_N(t_0)\ge k_0>0
 \tag{TA29}
\]
would imply
\(\liminf_N\delta_N^{\rm orig}\ge6k_0/t_0^2>0\).
The same conclusion follows from a positive liminf for \(\mathcal J_N(t_0)\). Neither TA29 nor such a variance contraction is established in this batch. A large unconditioned score variance is not a substitute for it.

## 5. Every conditional-noise contribution to the fourth cumulant

The total cumulance formula here is completely explicit. At zero field abbreviate \(Y=Y_0\), \(C=C_0\), \(m_s=m_s(0)\), and put
\[
 T=-2\sum_s b_s^3m_s(1-m_s^2),\qquad
 U=-2\sum_s b_s^4(1-m_s^2)(1-3m_s^2).
 \tag{TA30}
\]
Conditional independence says that \(C,T,U\) are respectively the second, third and fourth conditional cumulants of \(X\). With all expectations and covariances in the actual \(\pi_0\),
\[
 \boxed{\quad
 \kappa_4(X)=\kappa_4(Y)
       +6\operatorname{Cov}(Y^2,C)
       +3\operatorname{Var}C+4E(YT)+EU .
 \quad}
 \tag{TA31}
\]
For a direct proof, condition the fourth power:
\[
 E(X^4\mid Q)=Y^4+6Y^2C+4YT+U+3C^2.
\]
Subtract \(3(v_0+EC)^2\), use \(EY=0\), and collect terms. This also shows why the covariance and conditional-third-cumulant terms cannot be discarded.

Each of these corrections has a deterministic source budget:
\[
 \left|\kappa_4(X)-\kappa_4(Y)\right|
 \le 6v\epsilon+\frac{3\epsilon^2}{4}
                +8\sqrt v\,b_*\epsilon+2b_*^2\epsilon .
 \tag{TA32}
\]
For the covariance term, \(0\le C\le\epsilon\) and \(Y^2\ge0\) give
\(|\operatorname{Cov}(Y^2,C)|\le\epsilon E Y^2\le v\epsilon\).
The range of \(C\) gives \(\operatorname{Var}C\le\epsilon^2/4\).
Also \(|T|\le2\sum_s b_s^3\le2b_*\epsilon\), so Cauchy–Schwarz gives the third-cumulant term. Finally
\[
 |-2(1-m^2)(1-3m^2)|\le2\quad(-1\le m\le1),
\]
and \(\sum_s b_s^4\le b_*^2\epsilon\). For the infinite source, finite partial sums converge in every fixed moment by their deterministic \(\ell^1\) tails, so all formulas pass without changing the order of limits.

In TA7 the right side is \(O_f(\chi_n^{-1})\). This is a bound on the **entire collection** of conditional-noise terms, including their mixed covariance with the collective mean. It is stronger than merely observing that the all-equal-label fourth cumulant is negligible. The possible order-one amplitude is concentrated in \(-\kappa_4(Y)\), or equivalently in the collective magnetic response in TA23–TA27.

There is no universal negative sign for the local conditional fourth cumulant in TA30. A retained spin conditioned on six neighbors with three plus and three minus has \(m=0\), hence conditional fourth cumulant \(-2\). Conditioned on all six neighbors plus, it has \(m=\tanh(6\beta_c)\) and a **positive** fourth cumulant.

For completeness this last sign can be paid without a simulated critical coupling. The elementary high-temperature expansion bounds a zero-field two-point function by the sum of \((\tanh\beta)^{|\gamma|}\) over self-avoiding paths joining its endpoints: select a path inside an odd-source subgraph and remove it; summing the remaining even subgraphs is bounded by the full even partition function. There are at most \(6\cdot5^{k-1}\) paths of length \(k\) from a fixed vertex. Thus \(\chi_\beta\le1+6\tanh\beta/(1-5\tanh\beta)\) whenever \(5\tanh\beta<1\), including the fixed-source free-volume limit. Since the inherited original critical susceptibility diverges, \(\tanh\beta_c\ge1/5\). Hence
\[
 \tanh(6\beta_c)\ge
 \tanh(6\operatorname{arctanh}(1/5))=\frac{665}{793}>
 \frac1{\sqrt3}.
\]
The factor \(-2(1-m^2)(1-3m^2)\) is therefore positive. Every specified finite neighbor pattern has positive probability in the actual zero-field state, by the original finite-energy conditional bounds. Both signs occur on actual positive-probability conditioning events, not just formal boundary assignments. This prevents a sign argument based on the local Bernoulli fourth cumulants; their total normalized size was already paid in TA32.

## 6. Fixed complex transform and mixed-source consequence

A useful consequence of the exact conditional centering improves the order of the fixed-transform error. Let \(R=X-Y_0\). Given \(Q\), it is a sum of independent centered Bernoulli terms and
\[
 E(R\mid Q)=0,\qquad E(e^{uR}\mid Q)\le e^{\epsilon u^2/2},
 \qquad E(R^4\mid Q)\le3\epsilon^2.
 \tag{TA33}
\]
The exponential bound follows by integrating the tilted single-spin variance, which is at most one. For the fourth moment, a centered \(\{-1,1\}\) variable of mean \(m\) has fourth centered moment \(1+2m^2-3m^4\le4/3\), and second moment at most one. Expanding the fourth power of the independent sum gives the stated, slightly wider, \(3\epsilon^2\) bound. No fourth-moment coefficient is extracted from an exponential ordering.

Conditional centering removes the linear term in the exponential Taylor formula. For \(z\in\mathbb C\), Cauchy–Schwarz and TA33 give
\[
 |E(e^{zR}-1\mid Q)|
 \le\frac{\sqrt3}{2}\epsilon |z|^2
                          e^{\epsilon(\operatorname{Re}z)^2}.
\]
Indeed use \(e^{zR}-1-zR=z^2R^2\int_0^1(1-u)e^{uzR}\,du\), then the conditional fourth moment and the exponential at \(2u\operatorname{Re}z\). Conditional Jensen and TA6 give
\(E e^{rY_0}\le e^{vr^2/2}\). Therefore
\[
 \boxed{\quad
 |E_{\mu_c}e^{zX}-E_{\pi_0}e^{zY_0}|
 \le\frac{\sqrt3}{2}\epsilon|z|^2
               e^{(v/2+\epsilon)(\operatorname{Re}z)^2}.
 \quad}
 \tag{TA34}
\]
On the imaginary axis the direct second-order remainder also gives the sharper
\(|E e^{iuX}-E e^{iuY_0}|\le\epsilon u^2/2\).

For any fixed finite list of real summable retained sources with a common deterministic denominator, let \(X_j=Y_j+R_j\), \(Y_j=E(X_j\mid Q)\). Expand the mixed product. Every term containing exactly one \(R_j\) vanishes upon conditioning on \(Q\). Terms containing at least two residuals are bounded by conditional Hölder and the source-square moment bounds from TA33, followed by Hölder for the \(Y_j\)'s. If all source-square parameters are \(O(\varepsilon)\) and the unconditioned source subGaussian parameters stay bounded, every fixed mixed-moment difference is \(O(\varepsilon)\). In the fixed real-Schwartz, all-real-\(N\) setting of TR with a common original positive-reference variance, these assumptions hold with \(\varepsilon=\chi_{\lceil N\rceil}^{-1}\). The zero-field signed-source bound comes from coefficientwise GKS comparison to the absolute source, as in TR10; GHS at mixed-sign fields is not invoked.

This extension is a conditional-projection consequence. It supplies no existence of a pure-power limit and no Lee–Yang assertion for \(Y_0\). The original field-to-linear-trace error is still the previously paid TR error, so this improvement does not silently improve that separate interface.

## 7. Failure boundary and next input

The effective magnetic perturbation of the actual complement has the precise form
\[
 tY_0+R_t,\qquad 0\le R_t\le\epsilon t^2/2 .
\]
At the original fluctuation scale, the explicit local nonlinear magnetic remainder disappears. The collective distribution of the local odd observable \(Y_0\) under \(\pi_0\) remains critical. The high-temperature property of \(Q\) **conditional on \(S\)** from PD cannot be used as a high-temperature property of the unconditional \(Q\) marginal here.

The first attempted amplitude argument was to add the negative conditional fourth cumulants of retained spins. TA30–TA32 show the missing mixed terms, their complete source-square suppression, and the failure of the proposed local sign. Even if all the conditional fourth cumulants had been negative, their bounded local sum would not establish a normalized order-one amplitude.

The second possible shortcut would differentiate the frozen-\(Y_0\) expectation as if the true marginal were \(e^{tY_0}\pi_0\). TA12 and TA17 give the exact extra terms; TA15 and TA20 pay their removal only on their stated windows. The actual-marginal curvature window \(T_N=o(\chi_n)\), the frozen-marginal window \(T_N^2=o(\chi_n)\), and the field-uniform response comparison TA24 are different statements.

Finally, this conditioning is on the complement configuration and uses a bounded local conditional mean. It does not replace the microscopic heat-bath drift by its scalar regression on the exact magnetization. LD's exact-source encoding and white-noise obstruction remains relevant to that different proposal. Neither a microscopic score variance nor the nonlinear appearance of a local \(\tanh\) proves TA29.

The immediate remaining input is an original-model lower bound on \(\mathcal K_N(t_0)\), or on the integrated collective variance contraction \(\mathcal J_N(t_0)\), at one fixed normalized positive \(t_0\). TA27 pays its conversion to the original fourth amplitude. No such lower bound is hidden in the statement that \(Y_0\) contains the critical fluctuation.

## 8. Source and verification record

The current AGENTS.md at the stated intake was fetched and read in full, as were this unit's ENTRY.md, input/problem.md and input/README.md. AGENTS2 was not read. Only this new manuscript and its new handoff were written.

The inherited [TR main proof](trace-response.md), LF 1–338, and its [designated review](trace-response-review.md), LF 1–275, were read completely. The original-state scale, fixed density, actual linear-source Lee–Yang, original-to-trace moment interface and their existing source attributions remain inherited. No new FSS primary reading or rerun is claimed.

The precise additional own-unit readings were PD main LF 1–446 and PD review LF 1–193, covering geometry, actual conditional law, pressure, effective specification and its boundary identification; LD main LF 1–124 and 374–439, and LD review LF 1–102 and 243–284, for the score convention and its amplitude obstruction; PM main LF 1–298, for its actual-field and fixed-order-of-limits distinction; RR main LF 1–140, covering the original GHS convention and passage; and MS10 main LF 1–105, including its complete bounded-source product scope proof. Parts of later section headings at the range endpoints are navigation only. The new conditional-product theorem needs the no-\(S\)-edge geometry, not PD's quantitative degree-five mixing constant or its summable-potential proof.

A bounded web discovery search for rigorous three-dimensional non-Gaussian/decimation results returned primary and secondary discovery listings. No new source theorem was adopted from those listings, no unseen primary proof was credited, and the search is not evidence that a result is absent from the literature. No peer mathematical result outside the inherited own-unit contracts is a premise of the new proofs.

TA9–TA20, TA24–TA27 and TA30–TA34 are the new calculations recorded for this branch. Conditional independence, total cumulance, likelihood interpolation and elementary entropy inequalities are standard mechanisms; no literature-wide novelty is claimed for them in isolation. The contribution is their exact original-model magnetic normalization, simultaneous actual/frozen law control, explicit growth windows and conditional-noise/amplitude boundary. **No mathematical program was run.** Byte, line, hash and publication checks are metadata work.

