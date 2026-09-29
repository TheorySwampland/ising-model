# Budget of an exact current Hölder comparison

Written 2026-09-29. Sequential, nonuniform, and adaptively chosen logarithmic weakening steps cannot improve the optimized direct Hölder comparison when they use the same positive current measure and the same source-mass information. A conditional-parity variance bound also gives an unavoidable cost for this comparison at the thermal variance-collapse scales already proved in the unit. At those scales its optimized bound is exactly the trivial upper bound on the standardized fourth defect.

This is an obstruction to a specified comparison argument. It is not a lower bound on the actual weakened defect, an impossibility of Gaussian law transfer, or an obstruction to comparisons that use additional structure of the current connection event. The model and objective remain those of [the entry](../ENTRY.md). The starting comparison is the [current Hölder transfer](current-holder-transfer.md); the collapse schedules are those of [thermal stability](thermal-stability.md#a-thermal-scale-at-which-the-variance-collapses). Earlier notes are unchanged.

## Positive exponential-measure lemma

Let \(\mu_0\) be a finite positive measure on a space \(\Omega\), let \(T:\Omega\to\mathbb R^d\), and set

\[
d\mu_\theta=e^{-\theta\cdot T}\,d\mu_0,\qquad
\mathcal A(\theta)=\mu_\theta(\Omega),\qquad
I(\theta)=\mu_\theta(\mathcal E)
\tag{1}
\]

for a fixed measurable event \(\mathcal E\). Work in a convex parameter domain on which all indicated masses are finite and positive. If \(I(0)=0\), absolute continuity gives \(I(\theta)=0\), so assume \(I(0)>0\). Define

\[
B(\theta)=\log\frac{\mathcal A(\theta)}{\mathcal A(0)},\qquad
h(\theta)=\log\frac{I(\theta)}{\mathcal A(0)}.
\]

The function \(B\) is jointly convex. For parameters \(a,b\), choose \(q>1\), put \(\alpha=1-1/q\), and suppose that \(c=a+q(b-a)\) belongs to the parameter domain. Since \(b=\alpha a+(1-\alpha)c\), Hölder gives

\[
I(b)\le I(a)^\alpha\mathcal A(c)^{1-\alpha},
\qquad
h(b)\le\alpha h(a)+(1-\alpha)B(c).
\tag{2}
\]

Now take any finite sequence \(a_0=0,a_1,\ldots,a_r=\theta_*\), with possibly different exponents \(q_j>1\). Write

\[
\alpha_j=1-\frac1{q_j},\qquad
c_j=a_{j-1}+q_j(a_j-a_{j-1}),\qquad
A=\prod_{j=1}^r\alpha_j,
\]

\[
w_j=(1-\alpha_j)\prod_{k=j+1}^r\alpha_k.
\]

Iteration of (2), and the same affine recursion for the parameters, give

\[
h(\theta_*)\le A h(0)+\sum_{j=1}^r w_jB(c_j),
\qquad
\sum_jw_j=1-A,\qquad
\sum_jw_jc_j=\theta_*.
\tag{3}
\]

Consequently joint convexity gives

\[
\sum_jw_jB(c_j)
\ge (1-A)B\!\left(\frac{\theta_*}{1-A}\right).
\tag{4}
\]

The parameter on the right belongs to the domain because it is a convex combination of the \(c_j\). A direct application of (2), with \(a=0\), \(b=\theta_*\), and \(q=(1-A)^{-1}\), independently proves

\[
h(\theta_*)\le
A h(0)+(1-A)B\!\left(\frac{\theta_*}{1-A}\right).
\tag{5}
\]

Thus the direct upper-bound value in (5) is no larger than the value produced by the sequence in (3). Equation (4) compares the two bounds; it is not used to infer (5) by reversing an inequality.

After optimizing \(q\), no such finite sequence beats the optimized direct bound. This includes nonlinear and nonuniform paths, changes in the order of the coordinates, and step lengths or exponents chosen from preceding deterministic estimates. It does not cover changing the event, changing the source-weight profile, or selecting random coupling configurations as a function of the sampled currents.

## Application to source currents

Fix a finite free zero-field ferromagnetic graph, positive couplings \(K_e\) on the changed edges, and a nonzero spin sum \(M=\sum_x f_x\sigma_x\), \(f_x\ge0\). Keep the weights fixed. For \(J\le K\), let

\[
\chi_J=\mathbb E_JM^2,\qquad U_J=-\kappa_{4,J}(M).
\]

Use the positive measure on four source labels and two currents from [the Hölder note, equations (5)–(7)](current-holder-transfer.md#positive-current-sum). With

\[
J_e(\theta)=K_e e^{-\theta_e},
\]

the sufficient statistic is the vector \((n_e+m_e)_e\), the event is the connection of the first and third source labels, and

\[
\mathcal A(\theta)=Z_{J(\theta)}^2\chi_{J(\theta)}^2,\qquad
I(\theta)=\frac12 Z_{J(\theta)}^2U_{J(\theta)},\qquad
p(\theta)=\frac{I(\theta)}{\mathcal A(\theta)}
=\frac{U_{J(\theta)}}{2\chi_{J(\theta)}^2}.
\tag{6}
\]

Repeated source labels are included by symmetric difference. The diagonal fourth cumulants make \(I(\theta)>0\) for nonzero \(f\). The positive measure, and hence \(B=\log(\mathcal A/\mathcal A(0))\), remain well defined on all finite logarithmic weakening parameters.

The lemma proves that direct Hölder with the exact source masses dominates every sequential application using those masses. There is also a version using only partition functions. Put

\[
F(\theta)=2\log\frac{Z_{J(\theta)}}{Z_K},\qquad
u(\theta)=\frac{U_{J(\theta)}}{\chi_K^2}.
\]

Then

\[
h(\theta)=\log\frac{u(\theta)}2+F(\theta),\qquad
B(\theta)=F(\theta)+2\log\frac{\chi_{J(\theta)}}{\chi_K}.
\tag{7}
\]

For ordered weakening, GKS gives \(B(\theta)\le F(\theta)\). The function \(F\) is jointly convex because it is the logarithmic Laplace transform of two independent sourceless currents. Repeating (3)–(5) with this reference function proves the same no-improvement statement for the partition-only comparison in equation (8) of the Hölder note.

Retaining a decrease in the source variance can improve that partition-only estimate. It cannot improve on the optimized direct comparison that already retains the exact source masses. These are distinct statements.

## Exact endpoint cost

For a fixed endpoint decrement \(\lambda_e=\log(K_e/L_e)\ge0\), abbreviate

\[
B(t)=\log\frac{\mathcal A(t\lambda)}{\mathcal A(0)},\qquad
\ell=-\log p(0)=\log\frac{2\chi_K^2}{U_K}.
\]

The direct bound for the normalized connection probability is

\[
p(1)\le C(q),\qquad
C(q)=\exp\left[-\left(1-\frac1q\right)\ell+\frac{B(q)}q-B(1)\right],
\qquad q>1.
\tag{8}
\]

Let \(\nu_t=\mu_{t\lambda}/\mathcal A(t\lambda)\), and write \(T_\lambda=\sum_e\lambda_e(n_e+m_e)\). Then

\[
B'(t)=-\mathbb E_{\nu_t}T_\lambda,\qquad
B''(t)=\operatorname{Var}_{\nu_t}(T_\lambda),
\]

\[
\mathcal H(t):=D_{\mathrm{KL}}(\nu_t\Vert\nu_0)
=tB'(t)-B(t),\qquad
\mathcal H'(t)=tB''(t)\ge0.
\tag{9}
\]

Direct differentiation gives

\[
\frac{d}{dq}\log C(q)=\frac{\mathcal H(q)-\ell}{q^2}.
\tag{10}
\]

In particular,

\[
\boxed{\ell\le\mathcal H(1)\quad\Longrightarrow\quad
\inf_{q>1}C(q)=1.}
\tag{11}
\]

The infimum is attained as \(q\downarrow1\). In this case every Hölder upper-bound value is at least one, and the optimized conclusion is only \(p(1)\le1\), equivalently

\[
U_L\le2\chi_L^2.
\]

This is the ordinary trivial upper bound on the fourth defect. It is not the assertion \(p(1)\ge1\).

When an interior optimizer \(q_*>1\) exists, it satisfies \(\mathcal H(q_*)=\ell\), and substitution in (8) yields

\[
C(q_*)=\exp[-D_{\mathrm{KL}}(\nu_{q_*}\Vert\nu_1)].
\tag{12}
\]

This identifies the exact entropy cost before any curvature upper estimate is made. The same calculation applies to the partition-only bound with \(\nu_t\) replaced by two independent sourceless currents.

## Conditional-parity lower bound

Assume that every changed coupling along \(K_e(t)=K_e e^{-t\lambda_e}\), \(0\le t\le1\), lies in a fixed interval \([k_0,k_1]\subset(0,\infty)\). Conditional on the full parity vectors of both currents and on their source labels, all edge magnitudes are independent. Each magnitude has the Poisson weight \(k^n/n!\) conditioned to its prescribed parity. Source constraints depend only on the parity vectors, and the nonnegative source weights do not alter these conditional magnitude laws.

The conditional variances are

\[
v_{\mathrm{even}}(k)=k\tanh k+k^2\operatorname{sech}^2k,
\qquad
v_{\mathrm{odd}}(k)=k\coth k-k^2\operatorname{csch}^2k.
\tag{13}
\]

Both are strictly positive for \(k>0\): each conditional distribution gives positive mass to at least two integers. Continuity on \([k_0,k_1]\) therefore gives

\[
v_*=\min_{\substack{k\in[k_0,k_1]\\
\eta\in\{\mathrm{even},\mathrm{odd}\}}}v_\eta(k)>0.
\]

The law of total variance now proves, for the exact source measure in (9),

\[
\boxed{B''(t)\ge2v_*\sum_e\lambda_e^2,\qquad0\le t\le1.}
\tag{14}
\]

The factor two is from the two currents. This estimate does not discard the source normalization and does not use a cumulant monotonicity assertion.

Since \(B(0)=0\),

\[
\mathcal H(1)=B'(1)-B(1)=\int_0^1 tB''(t)\,dt
\ge v_*\sum_e\lambda_e^2.
\tag{15}
\]

Equivalently, with \(\alpha=1-1/q\), the exact chord gap has the representation

\[
\frac{B(q)}q-B(1)
=\alpha\int_0^1 tB''(t)\,dt
+\frac1q\int_1^q(q-t)B''(t)\,dt
\ge\alpha v_*\sum_e\lambda_e^2.
\tag{16}
\]

Thus \(\ell\le v_*\sum_e\lambda_e^2\) already forces the trivial certificate in (11). Better upper estimates on the same current curvature cannot remove this positive lower contribution.

## A local spin-energy lower bound

There is also a lower bound for the actual Ising energy variance, separate from the auxiliary current magnitudes. On a finite nearest-neighbor subgraph of \(\mathbb Z^3\), suppose \(0\le K_e\le\beta\). For nonnegative edge weights \(a_e\) of finite support, put \(E_a=\sum_ea_e\sigma_e\). Then

\[
\boxed{\operatorname{Var}(E_a)\ge
\operatorname{sech}^2(6\beta)\sum_ea_e^2.}
\tag{17}
\]

Condition on the odd-sublattice spins. The even spins are conditionally independent, with local fields \(H_v=\sum_{w\sim v}K_{vw}\sigma_w\), so \(|H_v|\le6\beta\). Write \(A_v=\sum_{w\sim v}a_{vw}\sigma_w\), assigning every edge to its even endpoint. Conditional variance and then GKS give

\[
\begin{aligned}
\operatorname{Var}(E_a)
&\ge\mathbb E\operatorname{Var}(E_a\mid\sigma_{\mathrm{odd}})\\
&=\sum_{v\ \mathrm{even}}\mathbb E[A_v^2\operatorname{sech}^2H_v]\\
&\ge\operatorname{sech}^2(6\beta)\sum_{v\ \mathrm{even}}\mathbb EA_v^2\\
&\ge\operatorname{sech}^2(6\beta)\sum_ea_e^2.
\end{aligned}
\]

The last step uses \(a_e\ge0\) and the nonnegative two-point correlations between odd neighbors. The result passes to the infinite-volume free state for fixed edge support. It concerns the original ferromagnetic spin measure; no claim is made that conditioning by \(M^2\) preserves the same spin argument.

## Consequence at the available collapse scale

For a nonnegative spin sum supported on \(m\ge1\) sites, nonpositivity of every four-spin Ursell function gives

\[
U_K\ge2\sum_xf_x^4.
\]

Also,

\[
\chi_K^2\le\left(\sum_xf_x\right)^4
\le m^3\sum_xf_x^4.
\]

Consequently the initial event probability in (6) obeys the universal support bound

\[
\boxed{\frac{U_K}{\chi_K^2}\ge\frac2{m^3},
\qquad
\ell\le3\log m.}
\tag{18}
\]

For a fixed nonzero compact smooth test at scale \(N\), the number of lattice sites with nonzero weight is \(O(N^3)\). The common normalization cancels from (18), so \(\ell\le9\log N+O(1)\). The later [all-graph visitation identity](current-visitation-identity.md#conditional-mass-and-event-rarity) strengthens this to \(\ell\le\log(4m/3)\le3\log N+O(1)\). The entropy obstruction below remains valid, with a smaller available rarity budget.

Now weaken all nearest-neighbor edges inside \(\Lambda_{4N}\) from \(\beta_c\) to \(\beta_c-s\), with \(0<s\le\beta_c/2\). There are \(\asymp N^3\) changed edges, and

\[
\lambda=\log\frac{\beta_c}{\beta_c-s}\ge\frac{s}{\beta_c}.
\]

Equations (14)–(15), with \([k_0,k_1]=[\beta_c/2,\beta_c]\), give

\[
\boxed{\mathcal H(1)\ge cN^3s^2.}
\tag{19}
\]

Thus the exact optimized source-mass Hölder bound is trivial whenever \(N^3s^2/\log N\to\infty\). The thermal-stability note proves variance collapse under the critical covariance upper bound \(G_c(x)\le C(1+|x|)^{-p}\), \(1\le p\le3/2\); this input is unconditional here only at \(p=1\). Its two schedules, with \(T>0\) a fixed sufficiently large constant, are

\[
\begin{array}{ll}
1\le p<3/2:
&s_N=T N^{-1/\nu}(\log N)^{1/\nu},
\qquad \nu=\dfrac{5-2p}{2p},\\
p=3/2:
&s_N=T N^{-3/2}(\log N)(\log\log N)^{3/2}.
\end{array}
\tag{20}
\]

Below the endpoint,

\[
N^3s_N^2
=T^2N^{\,5(3-2p)/(5-2p)}(\log N)^{2/\nu}
\gg\log N.
\]

At the endpoint it equals \(T^2(\log N)^2(\log\log N)^3\), again much larger than \(\log N\). Therefore, for all sufficiently large \(N\), optimizing (8) gives only \(U_L\le2\chi_L^2\). By (3)–(5), finite sequential or nonuniform compositions with the same exact source-mass information cannot improve that conclusion.

These statements are uniform in finite free boxes containing the changed edges and the test support. Free-box exhaustion can be taken afterward, using local partition-function ratios and finitely many spin moments as in the Hölder note. An infinite-volume source-current measure is not required.

This does not say that the actual defect fails to vanish or that the actual laws fail to transfer. If \(\chi_L\) is already known to collapse, the trivial bound itself makes \(U_L/\chi_K^2\) small. It supplies no preservation of the variance and no comparison proving Gaussian stability before that collapse.

## Curvature metric and limitation

The all-forward curvature majorant \(D_J\) from the Hölder note gives the radius inequality

\[
\sqrt{\log(2/u_{\mathrm{next}})}
\ge
\left(\sqrt{\log(2/u_{\mathrm{previous}})}-\sqrt{D_{\mathrm{step}}}\right)_+,
\tag{21}
\]

when every \(u\) uses the same initial variance normalization. Its iteration costs \(\sum_j\sqrt{D_{\mathrm{step},j}}\). For a fixed initial majorant this is at least the direct endpoint cost by the triangle inequality: the Gaussian pairing matrix
\(G(a,c)G(b,d)+G(a,d)G(b,c)\) is a covariance matrix of Gaussian edge products, and the additional diagonal term in \(D_J\) is nonnegative. Thus \(D_J\) is a quadratic seminorm squared. Updating the majorant may sharpen a coarse evaluation, but the exact composition theorem still applies.

Replacing this all-forward majorant by the instantaneous actual curvature requires a new argument. In an infinitesimal step of length \(\delta\), the optimizing exponent is typically \(q\asymp\sqrt{\ell}/(\delta\sqrt D)\); the extrapolated distance \(q\delta\) does not tend to zero. Local curvature alone does not control that extrapolation.

There is a simple obstruction for general exponential measures. Take a Bernoulli statistic \(T\in\{0,1\}\) with \(\mathbb P_0(T=0)=\varepsilon\in(0,1/2)\), tilt by \(e^{-tT}\), and use the event \(T=0\). Its probability rises to \(1/2\) at \(t_*=\log((1-\varepsilon)/\varepsilon)\). Nevertheless its Fisher length is

\[
\int_0^{t_*}\sqrt{B''(t)}\,dt
=2\left(\arcsin\sqrt{1/2}-\arcsin\sqrt\varepsilon\right)
<\frac\pi2,
\tag{22}
\]

whereas the decrease of \(\sqrt{\log(1/p(t))}\) diverges as \(\varepsilon\downarrow0\). This is a method-level example, not an Ising counterexample.

The obstruction proved here concerns Hölder applied to the full current likelihood ratio and then composed without additional event information. The scale comparison concerns the stated uniform-weakening endpoints; it does not rule out a different anisotropic endpoint with an independently proved variance collapse and a smaller budget. Integrating out current magnitudes, exploiting the connection event under a parity coupling, or finding a different Ising comparison can lie outside this class. Neither fourth-cumulant coupling monotonicity nor its negation has been established.

The subsequent [parity comparison](parity-holder-transfer.md) performs that magnitude integration and proves a stronger exact Hölder bound. Intrinsic cycle variance and a further support-plus-total-parity entropy floor nevertheless make those specified certificates trivial at the same collapse schedules. Projection to support alone or to the connection event is not excluded; the new note isolates the required event-dependent likelihood.

The exponential-measure composition argument and its entropy interpretation were independently derived before drafting. The source-parity variance, support bound, and scale comparison were independently checked. A coordinating reviewer, a separate reviewer, and the research lead then read and passed the full written proof, including the direction of (4), the exact source normalization, both variance lower bounds, the covariance hypothesis at (20), and the scope of the method obstruction.
