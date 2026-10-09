# A terminal posterior martingale and an integrated fourth-cumulant budget

Ising 3.3.5. Author exploration for batch 25, 2026-10-09 UTC. Authors: posterior_budget25 (/root/posterior_budget25), with root contributions specified below. Root proposed checking an integrated/Kalman route, reconstructed the martingale and mean-error calculations, supplied the adapted rates in the two-spin example, and proposed the parity proof with constant \(1/6\). These contributions were checked again by posterior_budget25 and remain author-side work, not independent review. The present body has not undergone a separate nonauthor review.

The original non-Gaussian conformal scaling-limit problem remains open. The target response remains that of the original single-spin Gaussian observation; the cumulative estimate below introduces an explicit auxiliary moving source. SQ is not selected. This manuscript does **not** prove PF18 or CV28.

There are four analytic increments.

1. The actual terminal nonlinear residual has an exact martingale representation. Its square is an integral of posterior covariance errors for a deterministic, terminal-dependent source.
2. This identity and two actual-output Poincare estimates control the entire nonlinear response by an integrated fourth-cumulant budget. The complete observation is handled through a lower limit of finite-window integrals.
3. The exact fourth-cumulant energy flow has a nonpositive, quantitatively relative initial slope. A two-spin calculation shows why this initial fact cannot be extended by a universal entrywise posterior comparison.
4. The parity of the actual output improves the conversion from a fourth-cumulant budget to the response by a factor six. Its even-function ingredient has a stated primary-source precedent; no claim of a new general Poincare theorem is made.

The positive-time budget itself remains unpaid.

## 1. Finite experiment and actual innovations

Let H be a finite free Ising graph with finite nonnegative pair couplings and zero external field. Let
\[
 X=\sum_{x\in H}w_x\sigma_x,\qquad EX=0,\qquad V=EX^2>0.
\]
The finite martingale and integrated estimates allow deterministic real w. Nonnegative w and source adaptation enter only in Section 4 and the initial-slope statement.

Choose a finite observation set \(I\), with one coordinate per physical vertex, and rates \(q_i\ge0\). Put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A=E ss^{\mathsf T},\qquad f=E[Xs],\qquad
 \rho=\|A\|_{\mathrm{op}}.
 \tag{PM1}
\]
The source may involve unobserved vertices. Observing \(I\) does not replace the spin law by a free law on \(I\). All tensor indices below are ordered physical occurrences, and repeated occurrences remain present. The initial finite-window normalization is
\[
 J_{3,I}=\frac1{6V}\sum_{i,j,k\in I}
       |\kappa_4(X,s_i,s_j,s_k)|^2.
\]

On the original spin space, independently add an \(|I|\)-dimensional standard Brownian motion \(B\) and define
\[
 H_u=u s+B_u,\qquad
 \mathcal F_u=\sigma(H_v:0\le v\le u),\qquad u\ge0.
 \tag{PM2}
\]
The symbol \(H_u\) denotes the observed vector, while \(H\) without a time index denotes the finite graph. For \(u>0\), \(H_u/\sqrt u\) has exactly the law of the original record \(Y(u)=\sqrt u\,s+Z\). This gives a joint realization of increasing observation strength in the original experiment.

The entire observed path up to \(u\) has \(H_u\) as a sufficient statistic for the spins. For example, conditional on \(H_u\) and \(s\),
\[
 H_v-\frac vu H_u=B_v-\frac vu B_u,\qquad 0\le v\le u,
\]
is a Brownian bridge independent of \((s,H_u)\). Thus conditioning on \(\mathcal F_u\) agrees with conditioning on \(H_u\). Write
\[
 m_u=E[s\mid\mathcal F_u],\quad
 M_u=E[X\mid\mathcal F_u],\quad
 C_u=\operatorname{Cov}(s,s\mid\mathcal F_u),\quad
 r_u=\operatorname{Cov}(X,s\mid\mathcal F_u).
\]

Finite Bayes' rule keeps the actual normalizer:
\[
 \mu_u(\sigma)=
 \frac{\mu_0(\sigma)
 \exp\{H_u\cdot s(\sigma)-u|s(\sigma)|^2/2\}}
 {\sum_\eta\mu_0(\eta)
 \exp\{H_u\cdot s(\eta)-u|s(\eta)|^2/2\}}.
 \tag{PM3}
\]
Here \(|s(\sigma)|^2=\sum_iq_i\) is constant. Consequently this is the original Ising model with generally mixed-sign external field
\[
 h_i(u)=\sqrt{q_i}(H_u)_i
 \quad(i\in I),\qquad h_x(u)=0\quad(x\notin I).
\]
The law of \(h(u)\) is the actual signal-plus-noise law in PM2. It is not an independently chosen Gaussian field.

Define the innovations
\[
 W_u=H_u-\int_0^u m_v\,dv .
\]
This is a Brownian motion in the observation filtration. Indeed it is a continuous \(\mathcal F_u\)-martingale: future increments of \(B\) have zero conditional mean, and the predictable projection of the fixed drift \(s\) is \(m_u\). Its quadratic covariation is \(uI\). The finite bounded-drift setting gives the usual Brownian characterization. This is the finite version of the Gaussian observation/innovation representation in Montanari, arXiv:2305.10690v2, Proposition 1.1; the identification above specifies its actual coupling here.

Differentiating the normalized finite likelihood, or applying Ito's formula to its numerator and denominator, gives, for each bounded spin observable F,
\[
 dE[F\mid\mathcal F_u]
 =\operatorname{Cov}(F,s\mid\mathcal F_u)\cdot dW_u.
 \tag{PM4}
\]
For completeness, the unnormalized likelihood \(L_u(\sigma)\) has
\[
 dL_u=L_u\,s\cdot dW_u+L_u\,s\cdot m_u\,du,
\]
and its total \(Z_u\) has
\[
 dZ_u=Z_u\,m_u\cdot dW_u+Z_u|m_u|^2\,du.
\]
The quotient rule cancels every drift term in \(d(L_u/Z_u)\), leaving
\[
 d\mu_u(\sigma)=\mu_u(\sigma)(s(\sigma)-m_u)\cdot dW_u.
\]
This verifies PM4 with the true denominator. In particular,
\[
 dm_u=C_u\,dW_u,\qquad dM_u=r_u\cdot dW_u.
 \tag{PM5}
\]

DSS Corollary 1.3 and FKG give entrywise
\[
 0\le C_u\le A .
\]
Both matrices are separately positive semidefinite. For any real vector \(z\),
\[
 z^{\mathsf T}C_uz\le |z|^{\mathsf T}A|z|
 \le \rho |z|^2,
\]
so
\[
 0\preceq C_u\preceq\rho I,\qquad
 E[m_um_u^{\mathsf T}]
 =\int_0^u EC_v^2\,dv\preceq u\rho^2 I.
 \tag{PM6}
\]
The equality uses PM5 and \(m_0=0\). The final bound is an operator inequality and introduces no observation-count factor. We do not assert \(C_u\preceq A\) pointwise, and we do not differentiate the DSS inequality.

If \(\rho=0\), \(A_{ii}=q_i\) forces every observation rate to be zero. Then every response, tensor, and integral below has its direct zero interpretation.

## 2. Fixing the terminal strength creates an exact martingale

Fix a terminal \(T\ge0\) and keep this \(T\) fixed throughout the following evolution in \(u\in[0,T]\). Set
\[
 b_T=(I+TA)^{-1}f,\qquad
 D_T=M_T-b_T\cdot H_T.
\]
Since \(\operatorname{Cov}(H_T)=T(I+TA)\) and \(E[XH_T]=Tf\), the terminal predictor \(b_T\cdot H_T\) is exactly the optimal linear predictor. Write
\(P_G(T)=EM_T^2\) and
\(P_{\mathrm{lin}}(T)=T f^{\mathsf T}(I+TA)^{-1}f\).
The orthogonality of the residual to the linear predictor gives
\[
 E D_T^2=N(T):=P_G(T)-P_{\mathrm{lin}}(T).
\]

Define the deterministic source and the process
\[
 X_{T,u}=X-(T-u)b_T\cdot s,\qquad
 R_{T,u}=M_u-(T-u)b_T\cdot m_u-b_T\cdot H_u.
 \tag{PM7}
\]
Future Brownian increments are independent of \(\mathcal F_u\) and \(s\), so
\[
 E[H_T\mid\mathcal F_u]=H_u+(T-u)m_u.
\]
Together with the tower property for \(M_T\) this proves
\[
 R_{T,u}=E[D_T\mid\mathcal F_u],\qquad
 R_{T,0}=0,\qquad R_{T,T}=D_T.
 \tag{PM8}
\]
This is an actual observed martingale; it is not a Gaussian approximation to the posterior.

Its differential can also be checked directly. Differentiating PM7 and using PM5 and \(dH_u=m_u\,du+dW_u\), the two terms \(b_T\cdot m_u\,du\) cancel:
\[
 dR_{T,u}=
 \left\{\operatorname{Cov}(X_{T,u},s\mid\mathcal F_u)-b_T\right\}
 \cdot dW_u .
\]
Write
\[
 d_{T,u}:=\operatorname{Cov}(X_{T,u},s\mid\mathcal F_u)-b_T,
 \qquad F_T(u):=E R_{T,u}^2.
\]
Ito isometry gives the exact identities
\[
 \boxed{\quad
 F_T'(u)=E|d_{T,u}|^2,\qquad
 N(T)=\int_0^T E|d_{T,u}|^2\,du .
 \quad}
 \tag{PM9}
\]
At fixed finite data the derivative exists and is continuous, including its right-hand value at zero.

There is also an exact linear-projection interpretation at intermediate \(u\). The initial cross covariance of \(X_{T,u}\) with \(s\) is
\[
 f_{T,u}=f-(T-u)Ab_T=(I+uA)b_T.
\]
Thus \(b_T\) is the optimal linear coefficient for \(X_{T,u}\) at strength \(u\), and
\[
 E[R_{T,u}H_u]=0,\qquad
 F_T(u)=N_{X_{T,u}}(u).
 \tag{PM10}
\]
In the second identity both the source and its prior variance change with \(u\); \(F_T\) is not the original source's response as a function of \(u\). The martingale statement requires the terminal-dependent source in PM7.

## 3. Paying the mean error and the centered error separately

Put \(\overline d_{T,u}=Ed_{T,u}\). The expectation of the posterior covariance equals the initial covariance minus the product of posterior means. Since
\[
 E[sH_u^{\mathsf T}]=uA,\qquad
 E[m_uH_u^{\mathsf T}]=uA,
\]
and \(E[X_{T,u}\mid\mathcal F_u]=R_{T,u}+b_T\cdot H_u\), the identity
\(f-(T-u)Ab_T-b_T=uAb_T\) gives
\[
 \boxed{\quad
 \overline d_{T,u}=-E[R_{T,u}m_u].
 \quad}
 \tag{PM11}
\]
No term containing \(A\), the signal mean, or the terminal correction has been dropped.

For each unit vector \(z\), Cauchy--Schwarz and PM6 give
\[
 |z\cdot\overline d_{T,u}|^2
 \le F_T(u)\,E(z\cdot m_u)^2
 \le u\rho^2F_T(u).
\]
Taking the supremum over unit \(z\) pays the complete mean error:
\[
 |\overline d_{T,u}|^2\le u\rho^2F_T(u).
 \tag{PM12}
\]
Using a coordinatewise sum of scalar Cauchy--Schwarz estimates instead would unnecessarily introduce a trace. PM12 uses the operator norm directly.

For the centered error, assume \(0<u\rho<1\). The actual output law of \(Y(u)=H_u/\sqrt u\) has density
\[
 p_u(y)=(2\pi)^{-|I|/2}
 e^{-|y|^2/2-u\sum_iq_i/2}E e^{\sqrt u\,y\cdot s}.
\]
Its potential satisfies
\[
 -\nabla^2\log p_u(y)=I-uC_{h(y)}
 \succeq (1-u\rho)I.
\]
Write \(\gamma_u=1-u\rho\). The Poincare inequality from PF7 is
\[
 \operatorname{Var}_{p_u} g\le\gamma_u^{-1}E|\nabla g|^2.
 \tag{PM13}
\]
Its finite smooth hypotheses are satisfied: the signal is bounded, the covariance Hessian is bounded, and the density has Gaussian tails. The same diffusion contraction proof used in PF gives this exact constant. The present use is under \(p_u\), not under independent Gaussian noise. The even-function improvement PP2 applies to this same density.

For fixed \(T,u\), let
\[
 c_i(y)=\operatorname{Cov}(X_{T,u},s_i\mid Y(u)=y).
\]
The deterministic source \(X_{T,u}\) is odd under global spin flip. Each \(c_i\) is even, and finite partition-function differentiation gives
\[
 \partial_jc_i(y)
 =\sqrt u\,\kappa_3(X_{T,u},s_i,s_j\mid Y=y).
\]
The third cumulant on this line is odd as a function of \(y\), so its mean under the even output law is zero. A second derivative gives
\[
 \partial_k\kappa_3(X_{T,u},s_i,s_j\mid Y=y)
 =\sqrt u\,\kappa_4(X_{T,u},s_i,s_j,s_k\mid Y=y).
\]
Apply the even-function inequality PP2 first to \(c_i\), then PM13 to the zero-mean third cumulant, and sum all ordered indices:
\[
 \sum_i\operatorname{Var}(c_i)
 \le\frac{u^2}{2(1-u\rho)^2}
 E\sum_{i,j,k}
 |\kappa_4(X_{T,u},s_i,s_j,s_k\mid\mathcal F_u)|^2 .
 \tag{PM14}
\]
Every fixed-order conditional cumulant is bounded in this finite model, so cutoff/integrability conditions for these variance estimates hold.

Define the actual budget with the unchanged normalization \(V\):
\[
 \mathcal Q^{\mathrm{eff}}_4(T,u;I)=
 \frac1{6V}
 E\sum_{i,j,k\in I}
 |\kappa_4(X_{T,u},s_i,s_j,s_k\mid\mathcal F_u)|^2 .
 \tag{PM15}
\]
The source is terminal-dependent, but the observations and their law are the original ones.

Combining PM9, PM12 and PM14 yields
\[
 F_T'(u)\le
 u\rho^2F_T(u)
 +\frac{3Vu^2}{(1-u\rho)^2}
       \mathcal Q^{\mathrm{eff}}_4(T,u;I).
\]
Multiply by \(e^{-\rho^2u^2/2}\), integrate from zero, and use \(F_T(0)=0\). For \(0<T\rho<1\),
\[
 \boxed{\quad
 N(T)\le
 3V\int_0^T
 e^{\rho^2(T^2-u^2)/2}\,
 \frac{u^2}{(1-u\rho)^2}\,
 \mathcal Q^{\mathrm{eff}}_4(T,u;I)\,du .
 \quad}
 \tag{PM16}
\]
This is a proved finite integrated estimate, without a trace or dimension factor. PM9 itself holds at every finite \(T\ge0\). The restriction in PM16 comes only from output curvature.

There is no Gaussian-output chaos assertion, no mixed-field fourth-cumulant sign, and no conditional-source monotonicity in PM9--16. In particular the quantity in PM15 has not been bounded by its initial value.


## 4. Original source adaptation and a cumulative criterion

Return first to a finite graph with nonnegative source coefficients. Assume the same source-adaptation hypotheses as CV:
\[
 \rho\le1,\qquad q_iF_i\le w_i,\qquad F_i=E[X\sigma_i].
\]
They imply \(Af\le f\) entrywise. For \(0\le T<1\), the grouped Neumann series
\[
 b_T=\sum_{k\ge0}T^{2k}A^{2k}(f-TAf)\ge0
\]
converges in operator norm. The resolvent identity then gives
\(f-b_T=TAb_T\ge0\), so \(0\le b_T\le f\). Thus at every \(0\le u\le T\le1\), with the endpoint \(T=1\) understood by finite continuity,
\[
 (1-T+u)w_x\le w_{T,u,x}\le w_x,
 \qquad
 w_{T,u,x}=w_x-(T-u)\sqrt{q_x}(b_T)_x
 \quad(x\in I),
 \tag{PM17}
\]
and \(w_{T,u,x}=w_x\) off \(I\). The lower bound is at least \((1-T)w_x\).
This is a statement about deterministic source coefficients. It does not imply an order between the corresponding mixed-field posterior fourth cumulants.

For the original critical free state retain, at every real \(R\ge1\),
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad V_R=EX_R^2,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R.
 \tag{PM18}
\]
For a finite observation window \(I\), let \(A_{R,I}\) and \(f_{R,I}\) be its covariance and source cross covariance in that same infinite spin state. Define
\[
 b_{R,T,I}=(I+TA_{R,I})^{-1}f_{R,I},\qquad
 X_{R,T,u,I}=X_R-(T-u)\sum_{i\in I}(b_{R,T,I})_i
                  \sqrt{q_{R,i}}\sigma_i.
\]
The finite-window budget is
\[
 \mathcal Q^{\mathrm{eff}}_{4,R}(T,u;I)
 =\frac1{6V_R}E
 \sum_{i,j,k\in I}
 \left|\kappa_4(X_{R,T,u,I},s_i,s_j,s_k\mid Y_I(u))\right|^2.
\]
At the terminal point this equals the PF budget:
\[
 \mathcal Q^{\mathrm{eff}}_{4,R}(T,T;I)
 =\mathcal Q_{4,R}(T;I).
\]
Away from the terminal point its source is different.

For \(T>0\), define the normalized cumulative budget
\[
 \overline{\mathcal Q}_{4,R}(T;I)
 =\frac3{T^3}\int_0^T u^2
          \mathcal Q^{\mathrm{eff}}_{4,R}(T,u;I)\,du.
 \tag{PM19}
\]
PM16 and \(\rho\le1\) imply
\[
 \boxed{\quad
 \frac{N_{R,I}(T)}{T^3V_R}
 \le
 \frac{e^{T^2/2}}{(1-T)^2}
       \overline{\mathcal Q}_{4,R}(T;I),
 \qquad 0<T<1.
 \quad}
 \tag{PM20}
\]
The normalization contributes \(3/3=1\), using the even-function improvement in PM14. This estimate discards only the upper bounds
\(e^{(T^2-u^2)/2}\le e^{T^2/2}\) and
\((1-u)^{-2}\le(1-T)^{-2}\); the sharper integral PM16 is also available.

Here are the limit passages needed to justify PM20 in the exact original experiment.

**First fix \(R,T,I\), then exhaust the spin graph by genuine free boxes.**
Keep the original infinite-state \(\lambda_R\) in every box. FD's free-domain comparison, Gaussian convolution maximum and Schur estimate give \(\rho\le1\) and \(q_iF_i\le w_i\) uniformly in the box. The source is bounded by the fixed deterministic
\(W_R=\sum_xw_R(x)<\infty\), and its tail is summable. Finite spin-marginal convergence therefore passes \(V\), \(f\), \(A\), and the finite inverse defining \(b_T\). Since \(I\) is fixed, it also passes the deterministic correction in \(X_{T,u}\), uniformly for \(u\in[0,T]\).

For a fixed \(u\) and record \(y\), each conditional moment with this bounded source is a ratio of finite signal-mixture numerators and a positive density. These numerators and densities converge. The conditional fourth cumulant is a finite polynomial in bounded conditional moments. Its square is bounded by a constant depending only on \(R,T,I\). The possible signal means \(\sqrt u\,s_I\) lie in one bounded set for \(0\le u\le T\), so the output densities have a common Gaussian times exponential-linear integrable envelope. Dominated convergence in \(y\) and \(u\) passes the entire integral in PM19. The nonlinear and linear response energies pass by the same fixed-window mixture and covariance arguments used in PF. Thus PM16 and PM20 hold in the original infinite spin state at fixed \(R,T,I\).

This passage uses no derivative of an infinite external-field partition function. Fixing the parameters for dominated convergence is consistent with the final constants being independent of \(R\), the box and the window.

**Next exhaust the observation coordinates at fixed \(R,T\).**
Let \(I_n\uparrow\mathbb Z^3\) be any deterministic exhaustion in one product-noise realization. Conditional expectations onto its increasing observation sigma-fields and projections onto its increasing linear spans converge separately in \(L^2\). Hence
\(N_{R,I_n}(T)\to N_R(T)\), even though their difference need not be monotone. Taking the lower limit of the finite right sides gives
\[
 \boxed{\quad
 \frac{N_R(T)}{T^3V_R}
 \le
 \frac{e^{T^2/2}}{(1-T)^2}
 \liminf_{n\to\infty}
       \overline{\mathcal Q}_{4,R}(T;I_n),
 \qquad R\ge1,\quad0<T<1.
 \quad}
 \tag{PM21}
\]
A divergent lower limit makes this inequality vacuous. No convergence or exhaustion independence of the cumulative budgets is asserted. In particular we have not exchanged the lower limit with the time integral, constructed an infinite-dimensional innovations SDE, or substituted a smaller full-record tensor norm by reversing Fatou. The window-dependent resolvent and source remain inside each finite budget.

For every fixed \(0<\tau<1\), a sufficient **unproved cumulative criterion** is
\[
 \boxed{\quad
 \liminf_{n\to\infty}
 \overline{\mathcal Q}_{4,R}(T;I_n)
 \le C_\tau J_3(R),
 \qquad R\ge1,\quad0<T\le\tau,
 \quad}
 \tag{PM22}
\]
for one deterministic exhaustion, with finite \(C_\tau\) independent of \(R,T\).
It would imply
\[
 N_R(T)\le
 \frac{e^{\tau^2/2}C_\tau}{(1-\tau)^2}
 T^3V_RJ_3(R).
 \tag{PM23}
\]
This would pay CV28's upper direction. PM22 is not proved here.

Compared with a pointwise budget for the same family of effective sources, PM22 only requests a weighted time integral and so does not require pointwise control of possible time peaks. This is a comparison of sufficient analytic criteria; it asserts no realization of such peaks by Ising posteriors. More importantly, PM22 is **not identified with, or claimed to be strictly weaker than, PF18**: PF18 concerns the one unchanged source \(X_R\), whereas PM22 uses the explicitly terminal- and window-dependent family \(X_{R,T,u,I}\). A pointwise relative budget for every deterministic source \(0\le v\le w_R\), normalized by the original \(V_R\) and bounded by the original \(J_3(R)\), would imply PM22, but that would be an additional source-family hypothesis. PM17 alone does not supply it.

A paid lower comparison follows from CV's finite-window lower response bound and PM20:
\[
 \overline{\mathcal Q}_{4,R}(T;I)
 \ge
 (1-T)^2e^{-T^2/2}c(T)J_{3,I}(R),
 \qquad
 c(T)=\frac{(1-T)^2}{(1+T)^3+2T^3}.
 \tag{PM24}
\]
This only records a required cumulative cost and has the opposite direction to PM22.

At fixed finite graph and fixed observation window, continuity of bounded conditional moments gives
\(\overline{\mathcal Q}_4(T;I)\to J_{3,I}\) as \(T\downarrow0\).
Indeed \(X_{T,u}\to X\) uniformly for \(0\le u\le T\), and substituting \(u=Tz\) in PM19 makes its weight \(3z^2\,dz\) on \([0,1]\). The same statement holds at fixed original \(R,I\) by bounded-mixture convergence. Consequently PM20 has limiting coefficient one at small strength. This is a fixed-window check of its normalization, not a uniform limit in \(R\) or in the observation window.

## 5. Exact cumulant evolution and the initial relative slope

This section studies the unchanged source \(X\), rather than the moving source of PM7. Every conditional cumulant belongs to the actual posterior in PM3.

There is a convenient general derivation that retains every contraction. Take a finite list of bounded spin observables \(F_1,\ldots,F_k\), introduce real variables \(z_1,\ldots,z_k\), and put
\[
 K_u(z)=\log E\!\left[
 \exp\left\{\sum_{a=1}^kz_aF_a\right\}\,\middle|\,\mathcal F_u
 \right].
\]
If \(m_u(z)\) denotes the posterior mean of \(s\) after adding that auxiliary exponential source, PM4 and Ito's rule for the logarithm give
\[
 dK_u(z)=(m_u(z)-m_u)\cdot dW_u
          -\frac12|m_u(z)-m_u|^2\,du.
 \tag{PM25}
\]
The source variables \(z\) are only used to differentiate finite bounded expectations. They do not change the law under which PM25 is averaged.

Differentiate once in each \(z_a\) at zero. The constant term
\(m_u(z)-m_u\) vanishes there, so only nonempty proper splits appear in the quadratic drift:
\[
 \begin{split}
 d\kappa_u(F_1,\ldots,F_k)
 ={}&\sum_{\ell\in I}
 \kappa_u(F_1,\ldots,F_k,s_\ell)\,dW_{u,\ell}\\
 &-\frac12\sum_{\ell\in I}
 \sum_{\varnothing\ne S\subsetneq\{1,\ldots,k\}}
 \kappa_u(F_a:a\in S,s_\ell)\,
 \kappa_u(F_a:a\notin S,s_\ell)\,du.
 \end{split}
 \tag{PM26}
\]
The notation in each factor means the listed \(F_a\)'s together with one final \(s_\ell\). Splits are by occurrence labels, even when variables repeat. There is no naked trace of a higher tensor omitted from this identity. Its cancellation has already occurred through the normalized likelihood in PM25.

For the fourth energy define
\[
 \begin{array}{lll}
 r_\ell=\kappa_u(X,s_\ell),&
 C_{i\ell}=\kappa_u(s_i,s_\ell),&
 \Theta_{i\ell}=\kappa_u(X,s_i,s_\ell),\\[2pt]
 T_{jk\ell}=\kappa_u(s_j,s_k,s_\ell),&
 U_{ijk}=\kappa_u(X,s_i,s_j,s_k),&
 K_{ijk\ell}=\kappa_u(s_i,s_j,s_k,s_\ell),\\[2pt]
 W_{ijk\ell}=\kappa_u(X,s_i,s_j,s_k,s_\ell).
 \end{array}
\]
The tensor named \(W\) on this display is a fifth cumulant, distinct from the innovations \(W_u\), whose time subscript is always present. Substituting \(k=4\) in PM26 gives
\[
 \begin{split}
 dU_{ijk}={}&\sum_\ell W_{ijk\ell}\,dW_{u,\ell}\\
 -\sum_\ell\{&
 r_\ell K_{ijk\ell}
 +C_{i\ell}U_{jk\ell}
 +C_{j\ell}U_{ik\ell}
 +C_{k\ell}U_{ij\ell}\\
 &+\Theta_{i\ell}T_{jk\ell}
  +\Theta_{j\ell}T_{ik\ell}
  +\Theta_{k\ell}T_{ij\ell}\}\,du .
 \end{split}
 \tag{PM27}
\]
There are four singleton-versus-triple terms and three pair-versus-pair terms. The factor \(1/2\) in PM26 removes the duplication of each split and its complement.

Set
\[
 \mathcal E_4(u)=E\sum_{ijk}U_{ijk}^2=6V\mathcal Q_4(u;I).
\]
Ito's rule, tensor symmetry and finite boundedness give the exact balance
\[
 \boxed{\begin{split}
 \mathcal E_4'(u)
 ={}&
 E\sum_{ijk\ell}W_{ijk\ell}^2
 -6E\sum_{ijk\ell}U_{ijk}C_{i\ell}U_{\ell jk}\\
 &-2E\sum_{ijk\ell}U_{ijk}r_\ell K_{\ell ijk}
 -6E\sum_{ijk\ell}U_{ijk}\Theta_{i\ell}T_{jk\ell}.
 \end{split}}
 \tag{PM28}
\]
The first term is nonnegative. The second is nonpositive because \(C_u\succeq0\). The source-leg contraction in the third and the triple-cumulant contraction in the fourth have no sign assigned here at positive time. Neither FKG nor the entrywise covariance bound in DSS signs these contractions.

For the remaining initial-slope conclusion assume \(w\ge0\) and \(q_iF_i\le w_i\). At \(u=0\), zero-field spin flip gives \(W=\Theta=T=0\). Write, as in CV,
\[
 a_{ijk}=-\kappa_4(X,s_i,s_j,s_k)\ge0,\qquad
 a^{(s)}_{\ell ijk}=-\kappa_4(s_\ell,s_i,s_j,s_k)\ge0,
\]
and define
\[
 \beta_{ijk}=\sum_\ell f_\ell a^{(s)}_{\ell ijk}.
\]
Then PM28 has the exact initial form
\[
 \boxed{\quad
 \mathcal Q_4'(0;I)=
 -\frac1{6V}
 \left\{6\sum_{ijk\ell}a_{ijk}A_{i\ell}a_{\ell jk}
              +2\sum_{ijk}a_{ijk}\beta_{ijk}\right\}.
 \quad}
 \tag{PM29}
\]

Under nonnegative-source adaptation, the auxiliary source
\(\sum_\ell f_\ell s_\ell\) has spin coefficients
\(\sqrt{q_\ell}f_\ell=q_\ell F_\ell\le w_\ell\).
The zero-field fourth-cumulant sign and linearity in the source therefore give
\(0\le\beta\le a\) entrywise. Also,
\[
 0\le\sum_{ijk\ell}a_{ijk}A_{i\ell}a_{\ell jk}
 \le\rho\|a\|_2^2.
\]
Consequently the initial slope is relative and nonpositive:
\[
 \boxed{\quad
 -2(3\rho+1)J_{3,I}
 \le\mathcal Q_4'(0;I)\le0,
 \qquad
 -8J_{3,I}\le\mathcal Q_4'(0;I)\le0
 \quad\hbox{if }\rho\le1 .
 \quad}
 \tag{PM30}
\]
The derivative is a right derivative in observation strength at zero. These are fixed-finite identities, followed, when desired, by the fixed-\(R,I\) spin-box passage already described. Equivalently, at fixed \(I\) they can be derived directly for the bounded original source and its finite observed marginal. No derivative is exchanged with the complete-observation limit.

PM30 does not yield a common positive-time interval on which the budget stays below a constant times its initial value. The positive fifth-cumulant energy and the remaining contractions in PM28 must be controlled away from zero. No such relative bound is proved by this initial calculation.


## 6. An actual two-spin obstruction to entrywise closure

The following example excludes an entrywise route to the upper budget. It does not refute a bound on the complete tensor. Root supplied the choice \(q=w/\lambda\) below as an improvement of the author's preliminary constant-rate example, and the author checked its exact asymptotic.

Take two spins with coupling \(J=\operatorname{arctanh}r\), where \(0<r\le1/2\), and zero initial field. Then
\[
 P_r(\sigma_1,\sigma_2)=\frac14(1+r\sigma_1\sigma_2).
\]
Choose
\[
 w=(1,r),\qquad X=\sigma_1+r\sigma_2,\qquad
 F=(1+r^2,2r),\qquad
 \lambda=\max_iF_i=1+r^2,\qquad
 q_i=w_i/\lambda.
 \tag{PM31}
\]
The source is positive. Moreover \(q_1F_1=w_1\) and
\(q_2F_2=2r^2/(1+r^2)\le r=w_2\).
The Schur test with \((\sqrt{w_1},\sqrt{w_2})\) gives \(\rho\le1\).
Thus both source-adaptation hypotheses hold, with the same algebraic rate form \(q=w/\lambda\).

The zero-field occurrence identities are
\[
 \kappa_4(\sigma_1,\sigma_1,\sigma_2,\sigma_2)=-2r^2,\qquad
 \kappa_4(\sigma_2,\sigma_1,\sigma_2,\sigma_2)=-2r.
\]
Consequently the initial source entry is
\[
 a_{122}:=-\kappa_4(X,s_1,s_2,s_2)
 =4\sqrt{q_1}q_2r^2
 =\frac{4r^3}{(1+r^2)^{3/2}},
 \qquad
 a_{122}^2=\frac{16r^6}{(1+r^2)^3}.
 \tag{PM32}
\]

For arbitrary real fields \(h_1,h_2\), write
\(\alpha=\tanh h_1\), \(\beta=\tanh h_2\). These are functions of the fields, not the true coupled posterior means. The partition function has
\[
 \log Z_J(h_1,h_2)
 =\log(4\cosh J)+\log\cosh h_1+\log\cosh h_2
                 +\log(1+r\alpha\beta).
\]
The source cumulant with the displayed physical occurrences is
\[
 \kappa_{4,h}(X,\sigma_1,\sigma_2,\sigma_2)
 =(\partial_{h_1}^2\partial_{h_2}^2
       +r\partial_{h_1}\partial_{h_2}^3)
       \log(1+r\alpha\beta).
\]
Taylor expansion in \(r\), with the field derivatives taken exactly, yields
\[
 \kappa_{4,h}(X,\sigma_1,\sigma_2,\sigma_2)
 =4r\alpha\beta(1-\alpha^2)(1-\beta^2)+O(r^2).
 \tag{PM33}
\]
The remainder is uniform over **all real** \(h_1,h_2\) and \(0<r\le1/2\).
Indeed every derivative through order four of \(\tanh h\) is uniformly bounded, and the denominator \(1+r\alpha\beta\) is at least \(1/2\). Equivalently one can use Taylor's integral remainder for the logarithm, then differentiate under its finite integral. The term with the additional prefactor \(r\) is itself \(O(r^2)\).

Now fix any \(u>0\), for example one fixed \(u<\tau<1\), and use the **actual** output fields:
\[
 h_i=u q_i\sigma_i+\sqrt{u q_i}\,Z_i,\qquad
 (\sigma_1,\sigma_2)\sim P_r,\qquad
 Z_1,Z_2\text{ independent standard Gaussian}.
\]
As \(r\downarrow0\), in every finite \(L^p\),
\[
 h_1\longrightarrow uS+\sqrt u\,Z_1,\qquad
 \frac{h_2}{\sqrt r}\longrightarrow\sqrt u\,Z_2,\qquad
 \frac{\tanh h_2}{\sqrt r}\longrightarrow\sqrt u\,Z_2,
\]
where \(S\) is a fair spin independent of the noises. One explicit coupling takes \(\sigma_1=S\), an independent uniform variable \(U\), and
\(\sigma_2=S\) when \(U\le(1+r)/2\), \(-S\) otherwise. This has exactly \(P_r\).
The convergence of the second coordinate is unaffected by this changing spin dependence. Bounds such as
\(|\tanh h_2|/\sqrt r\le |h_2|/\sqrt r\le C_u(1+|Z_2|)\)
give the stated moment convergence.

Multiplying PM33 by \(\sqrt{q_1}q_2=r/(1+r^2)^{3/2}\), dividing by \(r^{5/2}\), and using the uniform remainder gives convergence in \(L^2\):
\[
 \frac{\kappa_4(X,s_1,s_2,s_2\mid Y(u))}{r^{5/2}}
 \longrightarrow
 4\sqrt u\,\tanh(uS+\sqrt u Z_1)
       \operatorname{sech}^2(uS+\sqrt u Z_1)\,Z_2 .
\]
The omitted remainder after this normalization is \(O(\sqrt r)\).
Thus, with
\[
 d(u)=E\!\left[
 \tanh^2(uS+\sqrt u Z)\operatorname{sech}^4(uS+\sqrt u Z)
 \right]>0,
\]
the actual averaged square obeys
\[
 \boxed{\quad
 r^{-5}E|\kappa_4(X,s_1,s_2,s_2\mid Y(u))|^2
 \longrightarrow16u\,d(u),\qquad
 \frac{E|\kappa_4(X,s_1,s_2,s_2\mid Y(u))|^2}{a_{122}^2}
 \sim\frac{u\,d(u)}r\longrightarrow\infty .
 \quad}
 \tag{PM34}
\]
The strict positivity follows because \(uS+\sqrt u Z\) has a density and the integrand vanishes only at zero or at infinity, not on a set of positive probability.

Therefore a universal entrywise posterior-square comparison to the same initial source entry is false even for a finite ferromagnet with positive adapted source, \(\rho\le1\), and rates of the algebraic form \(w/\max F\). This failure is in the actual signal-plus-noise average, so replacing a pointwise field comparison by that actual average does not rescue the entrywise route.

This is **not** a counterexample to PF18, PM22, or CV28. In fact
\[
 a_{111}=2/\sqrt{1+r^2},
\]
so the complete initial tensor square is bounded away from zero in this family. It can pay for the small cross entry that increases. The graph has two vertices, and its source is not the original three-dimensional lattice Gaussian source. The conclusion concerns only the proposed universal entrywise proof step.

## 7. The parity improvement used in the budget and in PF

This section records root's additional author derivation, checked again by posterior_budget25. The even-function improvement is an established tool, not a new general Poincare theorem: Cordero-Erausquin, Fradelizi and Maurey (2004), Lemma 2 and Remark 1, already give its curvature-one form. The argument below specifies the odd-residual use and its hypotheses.

Let \(\nu(dy)=e^{-U(y)}dy\) be an even smooth probability measure on a finite-dimensional Euclidean space, with
\[
 \gamma I\preceq\nabla^2U(y)\preceq K I,\qquad \gamma>0,\quad K<\infty .
\]
For the posterior application \(U=-\log p_t\); all derivatives of order at least two are bounded in the fixed finite experiment. We only need smooth functions and their Sobolev limits for which the displayed derivative norms are finite.

Let
\[
 \mathcal L=\Delta-\nabla U\cdot\nabla,\qquad
 \mathcal E(g,h)=E_\nu\nabla g\cdot\nabla h .
\]
The usual \(\gamma\)-Poincare inequality holds. The symmetric closure of
\(-\mathcal L\) has a bounded inverse on centered \(L^2(\nu)\), and smooth compactly supported functions form an operator core. These familiar finite-dimensional facts are also stated in Bonnefont--Joulin, Section 2.1, with the associated Poisson construction used in their Sections 3--4.

Here is the precise regularity passage used in the calculations. For a centered \(g\in L^2(\nu)\), spectral calculus defines
\[
 v=(-\mathcal L)^{-1}g=\int_0^\infty e^{s\mathcal L}g\,ds
 \quad\hbox{in }L^2(\nu),\qquad -\mathcal Lv=g.
\]
The integral converges because of the spectral gap. Let \(v_n\) be an operator-core approximation, so \(v_n\to v\) and \(\mathcal Lv_n\to\mathcal Lv\) in \(L^2\). Its gradients converge in \(L^2\), since
\(\mathcal E(v_n-v_m,v_n-v_m)
=\langle v_n-v_m,-\mathcal L(v_n-v_m)\rangle\).
For core functions, two integrations by parts give
\[
 E(\mathcal Lv_n)^2
 =E\|D^2v_n\|_{\mathrm{HS}}^2
       +E\langle\nabla^2U\,\nabla v_n,\nabla v_n\rangle .
\]
Apply the same identity to differences. The positive curvature lower bound and graph-norm convergence make the Hessians Cauchy in \(L^2\); the bounded upper Hessian passes the second term. Thus \(v\) has a weak \(L^2\) Hessian and
\[
 E g^2
 =E\|D^2v\|_{\mathrm{HS}}^2
       +E\langle\nabla^2U\,\nabla v,\nabla v\rangle .
 \tag{PP1}
\]
Weak integration by parts extends to \(H^1(\nu)\) test functions by form density. Coordinates belong to that space because of Gaussian tails; smooth cutoffs pass tests against them. The ordinary Poincare inequality likewise extends to each weak first derivative. Since the potential is even, reflection commutes with the closure and its inverse, so the parity of \(v\) is the parity of \(g\). Core approximations may also be symmetrized. This supplies the derivative and parity statements below without assuming unproved higher regularity of Poisson solutions.

**Even functions.** If \(g\) is centered and even, \(v\) is even and every \(\partial_i v\) is odd. The ordinary Poincare inequality applied to these derivatives gives
\[
 E\|D^2v\|^2\ge\gamma E|\nabla v|^2 .
\]
Together with PP1,
\[
 E g^2\ge2\gamma E|\nabla v|^2.
\]
Weak integration by parts and Cauchy--Schwarz then show
\[
 E g^2=E\nabla v\cdot\nabla g
 \le \left(\frac{E g^2}{2\gamma}\right)^{1/2}
       (E|\nabla g|^2)^{1/2}.
\]
The zero-norm case is immediate; otherwise divide to obtain
\[
 \boxed{\quad
 \operatorname{Var}_\nu g\le\frac1{2\gamma}E|\nabla g|^2
 \quad\hbox{for even }g.
 \quad}
 \tag{PP2}
\]
Centering an even function preserves parity. PP2 is the stated known even-function improvement, reconstructed here with the exact normalization.

**An odd function with its whole linear projection removed.**
Let \(M\) be odd, let \(\ell\) be its optimal \(L^2(\nu)\) linear projection, and put
\(r=M-\ell\). Then \(r\) is odd, \(Er=0\), and \(E[r y_i]=0\) for every coordinate.
Set \(u=(-\mathcal L)^{-1}r\). This \(u\) is odd, and weak integration by parts against coordinates gives
\[
 E\partial_i u=E[r y_i]=0.
\]
Each \(\partial_i u\) is therefore even and centered. PP2 applied to those derivatives, followed by PP1 for \(u\), yields
\[
 E r^2
 \ge 3\gamma E|\nabla u|^2.
 \tag{PP3}
\]
Now solve \(v_i=(-\mathcal L)^{-1}\partial_i u\). These are centered even Poisson solutions. The preceding even inverse estimate gives
\[
 \sum_i E|\nabla v_i|^2
 \le\frac1{2\gamma}E|\nabla u|^2
 \le\frac1{6\gamma^2}E r^2.
\]
Because \(r\) is orthogonal to \(\ell\), two valid weak integrations by parts give
\[
 E r^2=E[rM]
 =\sum_iE[\partial_i u\,\partial_i M]
 =\sum_{i,j}E[\partial_jv_i\,\partial_{ji}M].
\]
Cauchy--Schwarz therefore proves, by cancellation when \(Er^2>0\) and directly when \(Er^2=0\),
\[
 E r^2\le\frac1{6\gamma^2}E\|D^2M\|_{\mathrm{HS}}^2.
\]
Every second derivative of the odd \(M\) is odd and hence centered. Applying the ordinary \(\gamma\)-Poincare inequality once more gives
\[
 \boxed{\quad
 E_\nu|M-\ell|^2
 \le\frac1{6\gamma^3}
       E_\nu\sum_{i,j,k}|\partial_{ijk}M|^2.
 \quad}
 \tag{PP4}
\]
All squared norms are over ordered indices. For a one-dimensional Gaussian of curvature \(\gamma\), \(M(y)=y^3-3y/\gamma\) has zero linear projection and gives equality:
\(EM^2=6/\gamma^3\), while \(E(M''')^2=36\).
Thus the coefficient in this general derivative inequality cannot be reduced. This equality case is only a check on PP4's analytic constant, not a claim that an Ising posterior saturates it.

For the finite posterior \(M_t(y)=E[X\mid Y(t)=y]\), PF11 gives
\(\partial_{ijk}M_t=t^{3/2}\kappa_4(X,s_i,s_j,s_k\mid Y)\).
Use \(\gamma=1-t\rho\) in PP4:
\[
 \boxed{\quad
 N(t)\le
 \frac{t^3}{6(1-t\rho)^3}
 E\sum_{ijk}|\kappa_4(X,s_i,s_j,s_k\mid Y(t))|^2,
 \qquad0<t\rho<1.
 \quad}
 \tag{PP5}
\]
The normalized form for the original Gaussian source is
\[
 \frac{N_{R,I}(t)}{t^3V_R}
 \le\frac{\mathcal Q_{4,R}(t;I)}{(1-t)^3}.
\]
The fixed-window free-box passage and complete-observation lower-limit argument are exactly the ones already paid in PF, with the same unchanged budget and with the improved constant:
\[
 \boxed{\quad
 \frac{N_R(t)}{t^3V_R}
 \le\frac1{(1-t)^3}
       \liminf_n\mathcal Q_{4,R}(t;I_n),
 \qquad R\ge1,\quad0<t<1.
 \quad}
 \tag{PP6}
\]
No new norm-convergence assertion or exchange of limits is introduced.
In particular PF18 would imply CV28 with constant \(C_\tau/(1-\tau)^3\), instead of \(6C_\tau/(1-\tau)^3\). Combining PP5 with CV also improves the finite-window lower budget to
\[
 \mathcal Q_{4,R}(t;I)\ge(1-t)^3c(t)J_{3,I}(R).
\]
These are improved conversion constants. PF18 remains an unproved positive-time upper budget.

Finally, PP2 applies to the centered even covariance functions \(c_i\) in Section 3. Using PP2 first and the ordinary Poincare inequality on the odd third cumulants gives the factor \(1/2\) in PM14. Thus PP2 is part of the stated integrated bound PM16, rather than a separate optional refinement.

## 8. Exact scope, sources and author execution record

### Claim status

| Result | Status and precise scope |
|---|---|
| PM9, PM11 | Proved exact identities for the actual finite observation process, with a fixed terminal \(T\) and the explicitly moving source. |
| PM16, PM20--21 | Proved cumulative upper conversion. Constants are independent of graph and observation dimension. The original source uses the fixed-window spin-box passage and then a lower limit of finite-window integrals. |
| PM22 | **Open.** This is the additional uniform cumulative budget that would supply the missing response upper bound. It is not equated with PF18. |
| PM28--30 | Proved finite cumulant balance and relative nonpositive slope at zero. The positive-time fifth-cumulant energy and the other contractions remain unpaid. |
| PM34 | Proved actual averaged two-spin counterexample to a universal comparison of each posterior tensor entry with that same initial entry. It is not a counterexample to the original lattice problem or a complete-tensor budget. |
| PP4--6 | Proved sharper parity conversion, with the constant in PP4 calibrated by a Gaussian cubic. This does not establish PF18. |
| Original target | **Open:** this batch proves neither a unique three-dimensional critical scaling limit, nor its conformal invariance, nor its non-Gaussianity. |

No estimate for the initial higher-order tensors has been promoted into a positive-time posterior estimate. Every posterior in the results above uses the actual normalized signal-plus-noise likelihood. All finite observation indices, including repeats, are retained. The operator estimate PM12 is the step that avoids a dimension-dependent trace; a bound on an individual covariance value is never formally differentiated.

### Repository inputs actually read

All paths in this table are relative to
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`.
The complete bodies listed here were read. The initial composite display truncated some material; separate bounded-range reads of CV and separate full reads of both reviews repaired that truncation before the derivations were completed.

| Local source | Bytes / LF | SHA-256 | Use |
|---|---:|---|---|
| `work/posterior-fourth-budget.md` | 16,351 / 251 | `faeb3f00d8b2aead4a1ed4ec728edf70f35e81b3c51af4d7d565d121230f954c` | Actual output curvature, posterior derivative identity, budget and limit interface. |
| `work/review-posterior-fourth-budget.md` | 19,365 / 221 | `24724d14f2d1d31cd05e12be503eb6dd40b28babe305c56056b63a41ce890eeb` | Scope and normalization checks on that frozen work. |
| `work/cubic-variance-cancellation.md` | 34,170 / 494 | `eeab68ca48dc7fc9df328d7a7fd1eeb31ff5f7384ebae96510a2219083831feb` | Initial tensor normalization, adapted sources, exact cubic variance and remaining whole-response upper direction. |
| `work/review-cubic-variance-cancellation.md` | 23,590 / 262 | `56834d7b68632055c919fc22915f0c09f70af86b139f3cc3039aa3672c2d463a` | Independent review of the already frozen CV result; it is not a review of the present new manuscript. |
| `work/finite-strength-deletion-energy.md` | 16,779 / 273 | `edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a` | Original all-real \(R\), fixed original \(\lambda_R\), free-domain comparison and Schur/source-adaptation bounds. |

The root `AGENTS.md` was also read completely. No body of `AGENTS2.md` was read. The FD review, UC, PT and PE were not reread for this exploration. No peer-unit file or batch 24 scale manuscript was read or changed by this author task. No unit carries priority over another; this manuscript uses only the stated hypotheses and checked interfaces.

### Primary external sources and exact reading boundary

1. **Ding--Song--Sun**, *A new correlation inequality for Ising models with external fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), version dated 28 March 2022. Freshly read the setup, Theorem 1.1, Corollary 1.3 and Remarks 1.2/1.4, rendered lines 48--84. Corollary 1.3 supplies the all-real-field upper covariance comparison used in PM6; FKG supplies nonnegativity. The induction proof was not reread in full. This manuscript does not use a monotonicity of covariance along mixed field rays; the displayed remarks warn against that inference.

2. **Andrea Montanari**, *Sampling, Diffusions, and Stochastic Localization*, [arXiv:2305.10690v2](https://arxiv.org/html/2305.10690v2), version dated 2 September 2025. Freshly read the Gaussian observation and innovation discussion in Section 1.3, especially equations (1.16)--(1.19) and Proposition 1.1, rendered lines 127--171; also the observation formulation in Section 4.1, rendered lines 263--273. This gives the standard context for PM2--5. The finite Bayes quotient, the fixed-terminal source identity, the mean cancellation and the energy formulas are derived explicitly here. No assertion about a sampling algorithm is used.

3. **Dario Cordero-Erausquin, Matthieu Fradelizi and Bernard Maurey**, *The (B) conjecture for the Gaussian measure of dilates of symmetric convex sets and related problems*, J. Funct. Anal. 214 (2004), 410--427, [author-hosted paper](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/CFM.pdf), DOI [10.1016/j.jfa.2003.12.001](https://doi.org/10.1016/j.jfa.2003.12.001). Read the finite uniformly convex setup at rendered lines 231--245, Lemma 2 and its proof at lines 275--386, and Remark 1, including its even-function inequality (14), at lines 387--432. This is a direct prior source for the factor-two even Poincare improvement used in PP2. No proof of the paper's complete (B) theorem is adopted or claimed to have been reviewed.

4. **Michel Bonnefont and Aldéric Joulin**, *Intertwinings, second-order Brascamp--Lieb inequalities and spectral estimates*, [author-hosted paper](https://perso.math.univ-toulouse.fr/joulin/files/2021/03/Studia_online.pdf), DOI [10.4064/sm200407-7-11](https://doi.org/10.4064/sm200407-7-11). Read the relevant introduction at rendered lines 17--93, the diffusion and operator-core setup of Section 2.1 at lines 135--208, the selected Poisson discussion at lines 688--697, and selected second-order centering/inequality passages of Section 4.2, especially lines 1581--1610 and 1641--1764. These supply standard functional-analytic context for the weak Poisson construction and prior second-order improvements. The different centering conditions are not interchanged: PP3 uses the exact identity \(E\partial_i u=E[r y_i]\). The whole paper and all its main proof arguments were not read. The finite bounded-Hessian passage needed for PP1 is given directly above.

An initial all-order route also inspected the statement/introductory part of Camia--Jiang--Newman, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), version dated 7 March 2023, rendered lines 41--70, and a partial combinatorial proof extract at lines 280--414. It did not produce a paid positive-time tensor estimate and is not a premise of PM or PP. Other search results, uninspected downloads and failed fetches are not treated as read proofs or supporting inputs. No literature-priority claim is made for the general analytic inequalities.

Rendered line ranges document the actual display boundaries used in this author task; they are not part of a theorem statement and may move under future website rendering. The named version, theorem/section and stable source URL identify the mathematical input.

### Execution boundary

All mathematical work in this author task was analytic. No mathematical program, symbolic manipulation script, enumeration, quadrature or numerical experiment was run. Shell/file tools were used only to read source material, write this scratch manuscript, and inspect bytes, line counts and cryptographic content hashes. No repository file, peer unit, external branch or remote was changed by this task. The scratch manuscript and its separate freeze record are the sole handoff artifacts. Root's reconstructions and additions are author contributions; a subsequent independent nonauthor review must name this exact frozen body.


