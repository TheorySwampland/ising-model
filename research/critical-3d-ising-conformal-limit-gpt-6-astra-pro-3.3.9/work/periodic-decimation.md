# Periodic elimination with the original critical scale retained

Unit: **Ising 3.3.9**. Batch 12. Author: **cycle_scale**.

## Status and scope

This note constructs an actual periodic elimination of six sevenths of the original sites. The eliminated conditional system has maximum degree five and is uniformly mixing, while its actual marginal on the retained sites keeps the critical fluctuations. The complete source is represented by a nonlinear conditional observable, and then by observables depending on finite neighborhoods. A source-square estimate, rather than a volume times uniform-error estimate, controls the localization error.

The new results are: an optimal density statement for this particular degree-five deletion criterion; an original-scale mean-square and entire-transform localization theorem; a comparison under actual nonlinear tilts; an explicit exponentially summable potential for the actual infinite trace specification; and a bounded coarse observable whose field has the same candidate pure-power limits as the original field. The last assertion is a reduction, not the existence of such a limit.

The complete AGENTS.md, ENTRY.md, input/problem.md and input/README.md were reread. The original non-Gaussian criterion is **at least one real Schwartz probe**. Positive probes below are a sufficient-certificate route. The full non-Gaussian conformal-limit problem remains open. The previous own publication is 60ba64860e3fa9414f83d673532a0076c490d4d3; the mathematical intake is bc175f5bff3d515466877fba44e8a886c1953bf3. No old mathematical program is rerun.

## 1. The periodic set, its boundary, and inherited inputs

Write \(B_R(x)=\{y:\|y-x\|_1\le R\}\), and set
\[
 S=\{x\in\mathbb Z^3:x_1+2x_2+3x_3=0\pmod 7\},
 \qquad Q=\mathbb Z^3\setminus S.
 \tag{PD1}
\]
The seven displacements \(0,\pm e_1,\pm e_2,\pm e_3\) have the seven different residues modulo seven. Consequently every \(x\) belongs to exactly one closed star
\[
 C_s=\{s,s\pm e_1,s\pm e_2,s\pm e_3\},\qquad s\in S.
 \tag{PD2}
\]
Denote its center by \(c(x)\). Distinct retained sites have distance at least three. Every \(x\in Q\) has exactly one nearest neighbor in \(S\), namely \(c(x)\); the full induced graph on \(Q\) has degree five.

These assertions are identities in the original lattice. If \(H\) is any finite nearest-neighbor subgraph, with arbitrary missing vertices or edges, put \(S_H=S\cap V(H)\) and \(Q_H=H\setminus S_H\). Then \(Q_H\) still has maximum degree at most five. A missing retained neighbor outside \(H\) does not add an edge to \(Q_H\). No regularity of the outer boundary is needed.

The set \(S\) has density \(1/7\). Indeed, on every \(x_2,x_3\) fiber, any interval of \(x_1\)'s contains one selected residue out of seven with a counting error at most one. Thus, for a cube of side \(q\),
\[
 \left||S\cap\Lambda|-|\Lambda|/7\right|\le q^2.
 \tag{PD3}
\]
There is a matching lower density bound for the stated deletion criterion. If deleting \(T\) from a full finite cubic graph \(F\) leaves maximum degree five, every vertex in
\(I(F)=\{x\in F:x\pm e_i\in F,\ i=1,2,3\}\) either belongs to \(T\) or has a neighbor in \(T\). Therefore
\[
 |I(F)|\le 7|T|.
 \tag{PD4}
\]
For cubes this is \(|T|\ge |\Lambda_{L-1}|/7\). On the infinite lattice the same covering of \(\Lambda_{L-1}\) by stars centered in \(T\cap\Lambda_L\) gives lower asymptotic density at least \(1/7\). This optimality concerns deletion to degree at most five in the full lattice. It is not a claim about all possible scale-preserving transformations or already sparse outer graphs.

We use the previously proved and independently reviewed interfaces in [multi-port-budget](multi-port-budget.md), MP1 and MP7--MP23. In particular,
\[
 \beta_c<\beta_*=\frac{51}{200},\quad
 t_*=\frac{2499}{10000},\quad
 \rho=4t_*=\frac{2499}{2500}<1,\quad C_*=3125.
 \tag{PD5}
\]
For every finite graph \(D\) of maximum degree five, with \(0\le J_e\le\beta_c\), its simple-path kernel satisfies
\[
 0\le\operatorname{Cov}_{D,\mathbf h}(\sigma_x,\sigma_y)
 \le B_D(x,y),\qquad
 \sup_x\sum_yB_D(x,y)<C_*,
 \qquad B_D(x,y)\le C_*\rho^{\|x-y\|_1},
 \tag{PD6}
\]
at every finite real field, including mixed fields. The corresponding centered linear source has subGaussian parameter
\(C_*\sum_x b_x^2\). These are the finite cavity results of MP8--MP13. The Watson and FSS arguments are inherited, not recomputed here.

For the original infinite critical free state, write \(G_c(x-y)\) for its two-point function. We use \(G_H\le G_c\), translation invariance, and the reviewed scale bounds
\[
 V_N=\operatorname{Var}_{\mu_c}\sum_xf(x/N)\sigma_x
 \asymp_f N^3\chi_{\lceil N\rceil},\quad
 \chi_n\to\infty,\quad \chi_n\le Cn^2
 \tag{PD7}
\]
for a fixed nonzero nonnegative compact smooth \(f\), and all sufficiently large real \(N\). The source can be restricted arbitrarily on the finite graph. The later Schwartz field statement will need only the upper bound on \(\chi_n\), and will prove its own source-tail estimate.

## 2. Actual trace law and a finite-neighborhood observable

All finite laws in Sections 2--4 are the actual zero-field free Ising law on \(H\), with \(0\le J_e\le\beta_c\). Write \(\nu_H\) for its marginal on \(S_H\). There are no \(S_H\)-to-\(S_H\) edges. Exactly,
\[
 \nu_H(\tau)=\frac{Z_{Q_H}(h^\tau)}{Z_H},
 \qquad h^\tau_j=\sum_{s\in S_H:sj\in E(H)}J_{sj}\tau_s .
 \tag{PD8}
\]
The sum has at most one nonzero term at each \(j\). The notation \(Z_{Q_H}\) includes its actual internal couplings. Empty systems have partition function one.

For any real source \(w\) on \(H\), let
\[
 M_w=\sum_{x\in H}w_x\sigma_x,\quad
 m_x(\tau)=E_H(\sigma_x\mid\sigma_{S_H}=\tau)\quad(x\in Q_H),
\]
\[
 g_0(\tau)=\sum_{s\in S_H}w_s\tau_s+
                    \sum_{x\in Q_H}w_xm_x(\tau).
 \tag{PD9}
\]
In particular \(g_0=E_H(M_w\mid\sigma_{S_H})\). At a real scalar field \(h\), the exact original pressure is obtained from
\[
 E_He^{hM_w}=
 \frac{\sum_\tau e^{h\sum_{s\in S_H}w_s\tau_s}
                      Z_{Q_H}(h^\tau+h w_{Q_H})}
      {\sum_\tau Z_{Q_H}(h^\tau)}.
 \tag{PD10}
\]
This formula also specifies which conditional mean changes under the true field. The frozen \(g_0\) in PD9 is the zero-field conditional mean.

For an integer \(R\ge1\), take \(D_{x,R}=Q_H\cap B_R(x)\), with its induced retained edges, and define
\[
 m_{x,R}(\tau)=
 \left\langle\sigma_x\right\rangle_{D_{x,R},\,h^\tau|_{D_{x,R}}},
 \qquad
 g_R(\tau)=\sum_{s\in S_H}w_s\tau_s+
                    \sum_{x\in Q_H}w_xm_{x,R}(\tau).
 \tag{PD11}
\]
The \(Q_H\) boundary of \(D_{x,R}\) is cut freely, and all actual adjacent \(S_H\) pins are retained. Thus \(m_{x,R}\) depends only on \(S_H\cap B_{R+1}(x)\). It is an exact magnetization in this specified finite conditional Ising graph. The resulting function is evaluated under the original trace law \(\nu_H\); its different local graphs are not replaced by independent experiments. It is generally different from conditioning the original law only on those nearby retained spins.

Condition the full \(Q_H\) law on spins outside \(D_{x,R}\). The extra fields on its internal boundary have absolute value at most \(6\beta_*\). That boundary is at distance \(R\) from \(x\). Integrating the actual covariances in PD6 gives, for every exterior assignment,
\[
 |m_x(\tau)-m_{x,R}(\tau)|
 \le \delta_R:=6\beta_* C_*\rho^R.
 \tag{PD12}
\]
To justify the last constant, the sum of \(B_{D_{x,R}}(x,j)\) over internal boundary sites is at most the sum of all simple paths of lengths at least \(R\). This is bounded by
\(\sum_{k\ge R}5\,4^{k-1}t_*^k=C_*\rho^R\).
Averaging over the exterior leaves the same bound. If the boundary is empty, the actual error is zero.

For a retained pin \(s\), set
\[
 k_H(x,s)=\sum_{j\in Q_H:sj\in E(H)}
                         J_{sj}B_{Q_H}(x,j),\qquad
 C_k=\frac{6\beta_*C_*}{\rho}.
\]
Changing \(\tau_s\) from minus to plus increases each of \(m_x,m_{x,R}\) by a number between zero and \(2k_H(x,s)\); for the latter use \(B_{D_{x,R}}\le B_{Q_H}\). Moreover
\(k_H(x,s)\le C_k\rho^{\|x-s\|_1}\).
Let \(e_x=m_x-m_{x,R}\). Combining the last increment bound with PD12 yields
\[
 \frac12|\Delta_s e_x|
 \le \min\{\delta_R,\,2C_k\rho^{\|x-s\|_1}\}
 \le b_R(x-s),
\]
\[
 b_R(z)=C_b\rho^{\max\{R,\|z\|_1\}},\qquad
 C_b=\max\{6\beta_*C_*,\,2C_k\}.
 \tag{PD13}
\]
The use of both bounds is essential: the small uniform value of \(e_x\) also makes its dependence on a nearby pin small.

The complete lattice sum is explicit. With
\(v_R=|B_R(0)|=(4R^3+6R^2+8R+3)/3\), put
\[
 \epsilon_R=\|b_R\|_1=
 C_b\left[v_R\rho^R+
              \sum_{j>R}(4j^2+2)\rho^j\right]
 \le C(R+1)^3\rho^R\longrightarrow0.
 \tag{PD14}
\]
The tail is over the whole lattice. The displayed series is a convergent geometric-polynomial sum; for example its \(4j^2\) part equals
\[
 4\rho^{R+1}
 \left[\frac{(R+1)^2}{1-\rho}
 +\frac{2(R+1)\rho}{(1-\rho)^2}
 +\frac{\rho(1+\rho)}{(1-\rho)^3}\right],
\]
and its remaining part is \(2\rho^{R+1}/(1-\rho)\).

## 3. The error under the actual dependent marginal

Here is the compression step for a function which need not be increasing. If \(F\) is any function on the retained spins with
\(|\Delta_sF|\le2a_s\), \(a_s\ge0\), let \(\ell_a=\sum_sa_s\tau_s\).
Both \(\ell_a+F\) and \(\ell_a-F\) are increasing. The actual marginal \(\nu_H\) is associated, hence
\[
 0\le\operatorname{Cov}_{\nu_H}(\ell_a-F,\ell_a+F)
   =\operatorname{Var}_{\nu_H}\ell_a-\operatorname{Var}_{\nu_H}F.
 \tag{PD15}
\]
No product marginal is introduced.

We also use a full-space convolution estimate. For a nonnegative lattice source \(W\in\ell^1\), define \(V_c(W)=\operatorname{Var}_{\mu_c}M_W\).
For nonnegative summable kernels \(u,v\),
\[
 \operatorname{Cov}_{\mu_c}(M_{u*W},M_{v*W})
 \le \|u\|_1\|v\|_1 V_c(W).
 \tag{PD16}
\]
Indeed each convolution is an absolutely convergent positive sum of translated copies of \(M_W\). Every translated copy has variance \(V_c(W)\), and Cauchy--Schwarz bounds each cross covariance by that same number. Tonelli and the finite \(\ell^1\) norms finish the proof. Restricting a nonnegative weight to \(S_H\), or replacing \(G_H\) by \(G_c\), can only decrease its nonnegative quadratic or bilinear form.

Take a nonzero nonnegative \(W\in\ell^1\) with \(|w|\le W\), where \(w\) is extended by zero outside \(H\), and write \(V=V_c(W)>0\).
The odd function
\[
 e_R=g_0-g_R=\sum_{x\in Q_H}w_xe_x
\]
has half-increment at most
\(b_s=\sum_{x\in Q_H}|w_x|b_R(x-s)\).
Equations PD13--PD16 give the exact finite bound
\[
 E_{\nu_H}e_R^2\le\operatorname{Var}_{\nu_H}\ell_b
                    \le\epsilon_R^2 V.
 \tag{PD17}
\]
The mean is zero by global spin reversal, even for a real signed \(w\).

The conditional residual is orthogonal to every retained-spin function. By the inherited arbitrary-field source-square estimate,
\[
 E_H(M_w-g_0)^2\le C_*\sum_{x\in Q_H}w_x^2.
\]
There is no cross term with \(e_R\). Consequently
\[
 \boxed{\quad
 E_H(M_w-g_R)^2
 \le C_*\sum_{x\in Q_H}w_x^2+\epsilon_R^2 V_c(W).
 \quad}
 \tag{PD18}
\]
This pays the dependence of the entire trace marginal and all distant pins.

For the fixed compact smooth \(f\ge0\) of PD7, put \(W_N(x)=f(x/N)\).
Uniformly over every finite allowed \(H\), every real source restriction
\(|w_N|\le W_N\), and every sufficiently large real \(N\),
\[
 \boxed{\quad
 \frac{E_H(M_{w_N}-g_R)^2}{V_N}
       \le \frac{C_f}{\chi_{\lceil N\rceil}}+\epsilon_R^2.
 \quad}
 \tag{PD19}
\]
At a fixed \(R\) this is a uniform approximation with a controllably small remaining error; it is not a claim that this error vanishes as \(N\to\infty\).

In particular, if an actual endpoint satisfies
\(v_H(w_N)\ge\eta V_N\), then
\[
 \sqrt{\operatorname{Var}_{\nu_H}g_R/V_N}
 \ge \sqrt{\eta}-
          \sqrt{C_f/\chi_{\lceil N\rceil}+\epsilon_R^2}.
 \tag{PD20}
\]
A sufficiently large fixed \(R=R(\eta)\) therefore retains a positive fixed fraction of the original variance, uniformly in the outer graph. For the full original law it retains an arbitrarily close fraction by first choosing \(R\), then taking \(N\) large. Any integer sequence \(R_N\to\infty\), however slowly, makes the variance-normalized error in PD19 tend to zero. No integer-scale subsequence is selected.

## 4. Actual nonlinear tilts, entire transforms, and real pressure

We give the comparison for nonlinear trace observables explicitly, because tilting by such a function need not preserve FKG.

For the finite positive trace law, let
\[
 A_s(\tau_{\ne s})=\frac12\log
 \frac{\nu_H(\tau_s=+1\mid\tau_{\ne s})}
      {\nu_H(\tau_s=-1\mid\tau_{\ne s})}.
\]
It is increasing in the other spins: condition the original ferromagnet on those spins and use monotonicity under each pin. At arbitrary real mixed fields the remaining interactions are still ferromagnetic. This also proves the required monotonicity by taking finite field limits to pins.

Let \(F\) have half-increments bounded by \(a_s\ge0\). For \(t\ge0\), the actual nonlinear tilt \(e^{tF}\nu_H\) has single-site log-odds
\[
 A_s(\tau_{\ne s})+\frac t2\Delta_sF(\tau_{\ne s})
       \in[A_s-ta_s,A_s+ta_s].
 \tag{PD21}
\]
The endpoint laws \(\nu_{\pm ta}\) are exactly the trace of the original graph with the indicated linear fields on \(S_H\).

Run four finite heat-bath chains, for \(\nu_{-ta},\nu_H,\nu_{tF},\nu_{+ta}\), using the same updated site and the same uniform random number. The first and last specifications are increasing. PD21 keeps both middle configurations between the endpoints, even though the nonlinear middle specification may not be increasing. Start in that bracket and take a stationary law of the joint finite chain. Each marginal has its prescribed positive Gibbs distribution.

The coordinate increment bound now gives
\[
 |E_{\nu_{tF}}F-E_{\nu_H}F|
 \le E_{\nu_{+ta}}\ell_a-E_{\nu_{-ta}}\ell_a
 =2E_{\nu_{+ta}}\ell_a
 \le2t\,\operatorname{Var}_{\nu_H}\ell_a.
\]
The last inequality is the original GHS estimate along the nonnegative linear field \(ta\); the equality uses zero-field spin symmetry. Applying the same reasoning to \(-F\) and integrating the logarithmic moment-generating derivative proves
\[
 \boxed{\quad
 \log E_{\nu_H}e^{t(F-E_{\nu_H}F)}
      \le t^2\operatorname{Var}_{\nu_H}\ell_a,\qquad t\in\mathbb R .
 \quad}
 \tag{PD22}
\]
The tilted trace itself was not assumed associated or ferromagnetic.

At every fixed retained configuration, \(M_w-g_0\) has the uniform conditional subGaussian bound from PD6. Combine it with PD22 for \(e_R\), using its actual marginal and PD17:
\[
 \log E_H e^{u(M_w-g_R)}
 \le\frac{u^2}{2}
       \left[C_*\sum_{x\in Q_H}w_x^2+2\epsilon_R^2 V\right],
 \qquad u\in\mathbb R.
 \tag{PD23}
\]
The conditional integration is exact and does not require the two errors to be independent.

Put
\[
 X=M_w/\sqrt V,\quad Y_R=g_R/\sqrt V,\quad
 d^2=C_*\sum_{Q_H}w_x^2/V+\epsilon_R^2,\quad
 s^2=C_*\sum_{Q_H}w_x^2/V+2\epsilon_R^2 .
\]
The centered error has subGaussian parameter \(s^2\) and mean-square at most \(d^2\).
Also \(X\) has parameter at most one. For a signed \(w\), expand the finite zero-field field polynomial and use nonnegativity of all even spin moments to bound its moment-generating function by that of \(|w|\); the latter is bounded by GHS and \(v_H(|w|)\le V\).

Hölder with the optimized exponents shows that the sum of two centered subGaussian variables of parameters \(\sigma_1^2,\sigma_2^2\) has parameter at most \((\sigma_1+\sigma_2)^2\), without independence. Apply this to \(X-u(X-Y_R)\). The elementary exponential interpolation and Cauchy--Schwarz therefore give
\[
 \boxed{\quad
 |E_He^{zX}-E_{\nu_H}e^{zY_R}|
 \le |z|d\,\exp\{(\operatorname{Re}z)^2(1+s)^2\},
 \qquad z\in\mathbb C.
 \quad}
 \tag{PD24}
\]
In detail the interpolation integrand is
\(z(X-Y_R)e^{z[X-u(X-Y_R)]}\), \(0\le u\le1\). Its exponential second moment is bounded using the parameter \((1+us)^2\). This proves the displayed bound on the entire plane.

For each fixed \(k\), subGaussian moments and the polynomial telescoping identity also give
\[
 |E X^k-EY_R^k|\le C_k s(1+s)^{k-1}.
 \tag{PD25}
\]
The identical argument treats every fixed finite list of real sources with a common nonnegative envelope, under the same original law and the same trace configuration. Thus PD19 pays entire transforms on fixed compact sets, fixed moments, and the fourth cumulant. For growing complex sets the explicit condition in PD24 must be paid; no Lee--Yang property of \(g_R\) is asserted.

There is a stronger real-pressure estimate for \(w\ge0\). Both \(g_0\) and \(g_R\) are increasing, odd, and have half-increments bounded by
\[
 a_s=w_s+\sum_{x\in Q_H}w_x k_H(x,s)
 \le(\kappa*w)(s),\quad
 \kappa(z)=(1+C_k)\rho^{\|z\|_1},\quad K=\|\kappa\|_1<\infty .
\]
For \(g_\theta=(1-\theta)g_0+\theta g_R\), \(0\le\theta\le1\), the actual tilt \(\nu_{h g_\theta}\), \(h\ge0\), lies in a joint monotone heat-bath bracket between \(\nu_H\) and \(\nu_{ha}\). Applying the increment bound \(b_s\) to \(e_R\) in this coupling gives
\[
 |E_{\nu_{hg_\theta}}e_R|
 \le E_{\nu_{ha}}\ell_b
 \le h\,\operatorname{Cov}_{\nu_H}(\ell_b,\ell_a)
 \le hK\epsilon_R V.
 \tag{PD26}
\]
The middle inequality integrates the actual cross covariance along \(ha\); GHS bounds each of its entries by its zero-field value. There is no coupling comparison of positive-field covariances.

Integrate
\(\partial_\theta\log E_\nu e^{hg_\theta}=-hE_{\nu_{hg_\theta}}e_R\).
The inherited conditional pressure bracket for \(M_w\) and \(g_0\) then yields
\[
 \boxed{\quad
 |\log E_He^{hM_w}-\log E_{\nu_H}e^{hg_R}|
 \le h^2\left[\frac{C_*}{2}\sum_{Q_H}w_x^2
                              +K\epsilon_R V\right],
 \qquad h\in\mathbb R.
 \quad}
 \tag{PD27}
\]
Negative \(h\) follows by spin symmetry. Both pressures refer to explicitly specified actual probability laws and observables.

In the original variance normalization write the right coefficient as
\(\delta_{N,R}=C_f/\chi_{\lceil N\rceil}+K\epsilon_R\), increasing \(C_f\) if needed. Then the pressure difference is at most \(\delta_{N,R}t^2\) for every real normalized \(t\). A window \(T_N^2\delta_{N,R_N}\to0\) gives uniform vanishing real-pressure error.

For completeness this also pays the first actual response without differentiating a pressure inequality. If \(p\) is the original normalized pressure and \(q\) that of \(g_R\), GHS gives \(0\le p''\le1\). Convex difference quotients and \(|p(t)-q(t)|\le\delta t^2\), with step \(a=2|t|\sqrt\delta\), give
\[
 |q'(t)-p'(t)|\le6|t|\sqrt\delta,\qquad 0<\delta\le1.
 \tag{PD28}
\]
Indeed the upper error is at most
\(a/2+\delta(2t^2/a+2|t|+a)\), and the lower quotient is no larger. At \(t=0\) both derivatives vanish, and \(\delta=0\) gives equality. These are responses of the named original source and the named nonlinear retained observable under their actual tilts.

## 5. The infinite trace and its local specification

Now specialize to the original homogeneous infinite critical free state \(\mu_c\), and let \(\nu=\mu_c|_S\). For every configuration \(\tau\) on all of \(S\), the conditional \(Q\) fields are the bounded mixed fields \(\beta_c\tau_{c(x)}\).

There is a unique infinite \(Q\) Gibbs state at every such field assignment, and also when finitely many pins are relaxed to values in \([-1,1]\). Here is the boundary argument required for this statement. In a large finite \(Q\) region, all exterior \(Q\) assignments give local means within the exponentially small boundary estimate PD12. Couple its plus and minus exterior laws monotonically. The expected number of disagreements in any fixed finite set is bounded by the sum of their spin-mean differences divided by two, which tends to zero as the boundary recedes. Every other boundary law is bracketed by these two laws. This proves local joint convergence, independence of exterior assignment, and uniqueness. It does not assert mixing of the retained trace.

Thus \(m_x(\tau)=\lim_{R\to\infty}m_{x,R}(\tau)\) exists uniformly in \(\tau\), is odd and increasing, and satisfies PD12--PD14 with the same constants. Conditional DLR for the original \(\mu_c\), followed by this uniqueness, identifies it almost surely with \(E_{\mu_c}(\sigma_x\mid\sigma_S)\). In particular
\[
 E_{\mu_c}(M_w\mid\sigma_S)
 =\sum_{s\in S}w_s\tau_s+\sum_{x\in Q}w_xm_x(\tau)
 \tag{PD29}
\]
for every \(\ell^1\) source. Finite original free boxes converge to these observables: for a fixed finite source and fixed \(R\), the local function stabilizes once its finite neighborhoods fit; then let \(R\) grow. For an infinite \(\ell^1\) source first cut its source tail at the fixed lattice scale. Bounded spins and bounded means pay that tail uniformly. These are the prescribed original free-state limits.

Let \(s\in S\). For \(u\in[-1,1]\), replace its pin by \(u\), leaving the other pins fixed, and denote the unique conditional \(Q\) mean by \(m_j^{s,u,\tau}\). The actual retained single-site log-odds is
\[
 \lambda_s(\tau_{\ne s})
   =\frac12\int_{-1}^{1}
           \sum_{j\sim s}\beta_c m_j^{s,u,\tau}\,du,
 \qquad |\lambda_s|\le6\beta_c.
 \tag{PD30}
\]
In finite volume this is precisely half the logarithm of the two conditional partition functions. In infinite volume a change of the pin at \(s\) changes fields at only six sites. Tilting the unique minus-pin \(Q\) state by
\(\exp(2\beta_c\sum_{j\sim s}\sigma_j)\) gives the unique plus-pin state. The original single-site Gibbs balance then gives the ratio in PD30, and differentiation of that finite perturbation gives its integral form. This verifies the actual conditional probability, not just a proposed limiting specification.

Let \(B_Q\) be the convergent infinite simple-path sum, and define, for \(s\ne t\),
\[
 K_{st}=\sum_{j\sim s,\ k\sim t}\beta_c^2 B_Q(j,k)
 \le C_\lambda\rho^{\|s-t\|_1},
 \qquad C_\lambda=\frac{36\beta_*^2C_*}{\rho^2}.
\]
Soft-pin interpolation in the finite systems, then the uniform limit, gives
\[
 0\le\Delta_t\lambda_s\le2K_{st}.
 \tag{PD31}
\]
In particular, if two retained configurations agree in \(B_R(s)\setminus\{s\}\),
\[
 |\lambda_s(\tau)-\lambda_s(\tau')|
 \le\omega_R:=2C_\lambda
          \sum_{\|z\|_1>R}\rho^{\|z\|_1}
 \le C(R+1)^2\rho^R.
 \tag{PD32}
\]
To pass from finitely many changed pins to infinitely many, approximate by finite changes and use the summable bound together with the uniform finite-boundary construction. There is no uncounted distant-set term.

For clarity about the finite boundary in this limiting ratio, take original free boxes containing the retained set being tested, and pin only their retained exterior spins to the specified configuration. At every fixed port, their conditional means converge uniformly to the just-constructed infinite means. Cutting a still smaller inner ball handles the missing outer Q spins; the omitted retained fields occur only near the receding boundary and obey the same path estimate. This remains uniform in each relaxed pin value. Thus the finite log-odds factors converge uniformly, even when the full retained exterior configuration is arbitrary.

The logistic probabilities associated with PD30 are uniformly between
\((1+e^{12\beta_c})^{-1}\) and \(1-(1+e^{12\beta_c})^{-1}\).
They are compatible. One way to see compatibility without assuming a representation theorem is to form ratios for a finite retained set by successively flipping its pins. Finite conditional partition functions give the same ratio for every order. The uniform limit of their finitely many log-odds factors preserves this identity. Normalizing the ratios defines a continuous finite-volume specification \(\gamma_A\); its conditional ratios and those of each subset agree. The actual \(\nu\) has this specification by PD30. Its dependence on retained boundary configurations is controlled by PD32.

## 6. An explicit exponentially summable actual potential

Quasilocality alone is not used as a substitute for a summable-potential proof. We construct such a potential, including its boundary identification.

Fix lexicographic order on \(S\). This order is invariant under translations by elements of \(S\). For a configuration \(\tau\), let \(\tau^{<s}\) equal \(\tau_t\) for \(t<s\) and plus for \(t>s\), with the \(s\) entry irrelevant to \(\lambda_s\). Define
\[
 \psi_s(\tau)=(\tau_s-1)\lambda_s(\tau^{<s}).
\]
Let \(\psi_{s,R}\) use \(\tau_t\) only when \(t<s\) and
\(\|t-s\|_1\le R\), setting every other entry to plus. Then
\[
 \|\psi_s-\psi_{s,R}\|_\infty\le2\omega_R,
 \qquad \|\psi_{s,0}\|_\infty\le12\beta_c.
 \tag{PD33}
\]
Define the labeled local interaction functions
\[
 \Phi_{s,0}=-\psi_{s,0},\qquad
 \Phi_{s,R}=-(\psi_{s,R}-\psi_{s,R-1}),\quad R\ge1.
 \tag{PD34}
\]
Their supports are contained in \(S\cap B_R(s)\), and
\(\|\Phi_{s,R}\|_\infty\le4\omega_{R-1}\) for \(R\ge1\).
Repeated supports can be combined, or kept as labeled summands; the same norm bound applies. For every retained site \(x\) and
\(0<\alpha<-\tfrac12\log\rho\),
\[
 \sum_{s,R:x\in\operatorname{supp}\Phi_{s,R}}
 e^{\alpha\operatorname{diam}(\operatorname{supp}\Phi_{s,R})}
       \|\Phi_{s,R}\|_\infty
 \le12\beta_c+
       4\sum_{R\ge1}|B_R(0)|e^{2\alpha R}\omega_{R-1}<\infty .
 \tag{PD35}
\]
Indeed at most \(|B_R(0)|\) centers can have a radius-\(R\) support containing \(x\), and \(\operatorname{diam}\le2R\). This is an explicit exponential absolute norm, uniform in \(x\).

We next identify its Gibbs specification. If \(\tau\) differs from all plus at finitely many sites, flip those sites in increasing lexicographic order. PD30 and compatibility show that the logarithm of its conditional weight relative to all plus is exactly
\(\sum_s\psi_s(\tau)\). Only finitely many \(s\)'s contribute, since \(\tau_s-1=0\) elsewhere. The \(R\)-telescoping in PD34 therefore makes this the negative interaction-energy difference for \(\Phi\). Taking ratios of two finite-minus configurations proves the same identity for every finite change with a finite-minus exterior.

For a general exterior configuration, approximate it by configurations which are plus outside a growing finite set. The conditional energy differences converge uniformly by PD35, and the finite conditional probabilities converge by PD32 and their finite flip formulas. Hence the identity extends to every exterior configuration. The potential in PD34 generates exactly \(\gamma_A\), including its boundary dependence. No assertion that a truncated potential with a free boundary equals the finite original trace law is needed or made.

The potential is periodic under \(S\)-translations. Global spin reversal leaves the actual specification invariant. Replacing every interaction by
\((\Phi_{s,R}(\tau)+\Phi_{s,R}(-\tau))/2\) consequently preserves its conditional energy differences and yields an even potential with the same absolute bound. This follows first for finite conditional ratios from spin symmetry, then for general exterior configurations by PD35. It does not assert that the coefficients of its spin-monomial expansion are all nonnegative.

Thus the actual critical trace has a uniformly nonnull, attractive, exponentially local specification and an explicit exponentially summable even periodic interaction. The norm need not be a contraction norm. None of these statements asserts uniqueness or rapid mixing of the trace itself.

## 7. A coarse observable and the candidate pure-power field

In the original infinite model, the partition into closed stars permits a source-independent coarse observable:
\[
 \Psi_{s,R}(\tau)=\tau_s+
              \sum_{\|\delta\|_1=1}m_{s+\delta,R}(\tau),
 \qquad s\in S,\quad 1\le R\le\infty.
 \tag{PD36}
\]
It is odd, increasing, bounded by seven in absolute value, and \(S\)-translation covariant. For finite \(R\), it depends only on retained spins in \(B_{R+2}(s)\); for \(R=\infty\), PD12 gives a uniform exponential local approximation.

For a real Schwartz function \(f\) and \(N\ge1\), let \(w_x=f(x/N)\).
The exact weight-relocation identity is
\[
 g_R(w)-\sum_{s\in S}f(s/N)\Psi_{s,R}
 =\sum_{x\in Q}\left[f(x/N)-f(c(x)/N)\right]m_{x,R}.
 \tag{PD37}
\]
Every source term belongs to exactly one star. This is a relocation of the weights of the same observable, not a replacement of conditional magnetization by a linear retained spin.

We give a full Schwartz-tail estimate for PD37. Set
\[
 q(f)=\sup_{y\in\mathbb R^3}
       (1+\|y\|_\infty)^6\bigl(|f(y)|+|\nabla f(y)|\bigr).
\]
Uniformly for real \(N\ge1\),
\[
 \sum_x|f(x/N)|^2\le Cq(f)^2N^3,\qquad
 V_c(|f(\cdot/N)|)\le Cq(f)^2N^5.
 \tag{PD38}
\]
For the second bound, a box source of radius \(r\ge1\) has variance at most
\(|\Lambda_r|\chi_{\lceil2r\rceil}\le Cr^5\).
Majorize the Schwartz source by a sum of boxes of radii \(2^{j+1}N\) with coefficients \(Cq(f)2^{-6j}\), and apply the triangle inequality in \(L^2(\mu_c)\). The series \(\sum_j2^{-6j}2^{5j/2}\) converges. The first estimate follows from the analogous absolutely summable square tail. These arguments cover the complete source, including a Gaussian with no changing cutoff.

The mean-value theorem and \(\|x-c(x)\|_1=1\) give
\[
 q_N(x):=1_Q(x)|f(x/N)-f(c(x)/N)|
 \le\frac{Cq(f)}{N}(1+\|x\|_\infty/N)^{-6},
 \qquad V_c(q_N)\le Cq(f)^2N^3.
 \tag{PD39}
\]
The last estimate is the same box argument. Its power \(N^3\) is a variance bound, not the square of the source's \(\ell^1\) norm.

The relocation error in PD37 is odd and has half-increments at most
\((\kappa*q_N)(s)\), uniformly in \(R\), including \(R=\infty\).
Equations PD15, PD16 and PD22 show that its centered subGaussian parameter is at most \(2K^2V_c(q_N)\).
Combining this with PD23 and the subGaussian triangle bound proves
\[
 \log E_{\mu_c}\exp\left[
 t\left(M_{f(\cdot/N)}
       -\sum_{s\in S}f(s/N)\Psi_{s,R}\right)\right]
 \le Cq(f)^2t^2\left[N^3+\epsilon_R^2N^5\right],
 \tag{PD40}
\]
where \(\epsilon_\infty=0\). Constants are independent of \(R,N,f,t\).
For \(R=\infty\), use the conditional source-square bound and PD39 directly.
For an infinite Schwartz source, all intermediate identities first hold after source truncation at fixed \(N\); its \(\ell^1\) tail gives the limit. Fatou, or bounded convergence for each fixed source, preserves the displayed estimates.

Fix any candidate \(c>0\) and \(\Delta\in(1/2,1)\) from the original problem, and let \(a=1/N\) range over all positive real values tending to zero. On the same probability space define
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_x\sigma_xf(ax),\qquad
 \Theta_{a,R}(f)=c\,a^{3-\Delta}
                  \sum_{s\in S}f(as)\Psi_{s,R}(\sigma_S).
 \tag{PD41}
\]
They use the same candidate constant and power. With
\[
 \zeta_{a,R}^2=a^{3-2\Delta}
                       +\epsilon_R^2a^{1-2\Delta},
\]
PD40 gives, for every fixed \(1\le p<\infty\),
\[
 \|\Phi_a(f)-\Theta_{a,R}(f)\|_{L^p}
          \le C_{p,c}\,q(f)\,\zeta_{a,R}.
 \tag{PD42}
\]
In particular \(R=\infty\) gives an error tending to zero for every prescribed candidate exponent. A fully finite-neighborhood choice is
\[
 R(a)=\max\left\{1,\left\lceil
            \frac{\log(1/a)}{|\log\rho|}\right\rceil\right\}.
 \tag{PD43}
\]
Then \(\epsilon_{R(a)}\le Ca(1+|\log a|)^3\), so
\(\zeta_{a,R(a)}^2\le C a^{3-2\Delta}(1+|\log a|)^6\to0\), and its physical neighborhood radius \(a(R(a)+2)\) tends to zero. The arbitrarily slow radius growth of PD19 concerns variance normalization; PD43 pays the fixed pure-power field without assuming its variance already stays bounded.

Here is a direct distribution-space bound. Let \(h_k\), \(k\in\mathbb N^3\), be the Hermite basis for
\(\mathcal H=-\Delta_x+|x|^2+1\), with eigenvalues
\(\lambda_k=2|k|+4\), and define
\[
 \|T\|_{-8,\mathcal H}^2
       =\sum_k\lambda_k^{-16}|T(h_k)|^2.
\]
The elementary ladder identities, followed by the \(H^2(\mathbb R^3)\) Fourier Cauchy--Schwarz bound for the supremum, give
\(q(h_k)\le C\lambda_k^5\).
Explicitly the needed terms are
\(\|x^\alpha\partial^\beta h_k\|_2\), with
\(|\alpha|\le6\) and \(|\beta|\le3\); each is bounded by
\(C\lambda_k^{(|\alpha|+|\beta|)/2}\).
Consequently PD42 at \(p=2\) and Tonelli give
\[
 E\|\Phi_a-\Theta_{a,R}\|_{-8,\mathcal H}^2
 \le C_c\zeta_{a,R}^2\sum_k\lambda_k^{-6}
 \le C_c'\zeta_{a,R}^2.
 \tag{PD44}
\]
The normed space embeds continuously into \(\mathcal S'\), since
\(|T(f)|\le\|T\|_{-8,\mathcal H}\|\mathcal H^8f\|_2\).
Hermite expansions converge in the Schwartz topology, as follows by applying powers of \(\mathcal H\) and the same ladder bounds. The bounded lattice coefficients in PD41 already define tempered distributions, so these are their actual coefficients.

Thus the coupled difference tends to zero in probability in this fixed negative Hilbert norm, hence in \(\mathcal S'\), for \(R=\infty\) or PD43. If either field family has the requested limit law, the other has the same limit law. If either also has all the requested finite mixed-moment limits, the other has the same limits: apply PD42 with sufficiently large \(p\), expand each product difference, and use the bounded higher moments supplied by the assumed convergence on that side. This is an equivalence of the remaining limiting task, not a proof that either family converges or has bounded critical moments under a candidate power.

## 8. What was gained, and what remains unpaid

The retained law in this construction is the actual marginal of the original critical free state. A degree-five conditional background can be removed while its bounded, exponentially local coarse observable retains the original scale. The minimum density \(1/7\) applies to this particular background criterion, and its finite boundary cost is explicit. The nonlinear effective specification has an actual exponentially summable potential, including the required boundary identification.

A naive estimate \(|g_0-g_R|\le\delta_R\sum|w_x|\) would give a variance-normalized cost proportional to
\(\delta_R\sqrt{N^3/\chi_{\lceil N\rceil}}\). Its coefficient grows at least as a constant times \(\sqrt N\) under the known upper bound on \(\chi\). That estimate cannot pay fixed-range localization. The combined small-value and small-pin-increment kernel in PD13, followed by the actual FKG compression, is what removes this volume loss.

The local magnetizations, \(g_0\), \(g_R\), and \(\Psi_{s,R}\) are not identified with a linear retained spin field. Their positive-source Lee--Yang property is not assumed. The nonlinear tilted laws in Section 4 are handled by their exact odds brackets; their FKG property is not used. The trace potential has nonnegative conditional pin response PD31, which does not fix all multibody spin coefficients.

Fixed \(R\) gives any desired fixed approximation accuracy after choosing \(R\) sufficiently large; it need not give a vanishing error as the source grows. The infinite observable and the explicitly growing finite neighborhood in PD43 give the stronger candidate field equivalence. Neither an original positive fourth amplitude nor a bounded normalized first zero follows. The actual trace still carries the critical long-distance correlations and the unresolved nonlinear input.

All finite comparisons allow arbitrary finite free outer graphs and actual source restrictions. Infinite statements use the named original free-box limit and the unique conditional \(Q\) construction, not a freely substituted trace boundary condition. The original task still requires a fixed exponent and constant, all real meshes without subsequences, all real Schwartz moments, non-Gaussianity for at least one real Schwartz probe, the full OS and clustering axioms, the exact separated two-point normalization, and full Möbius covariance.

## 9. Sources, ownership, and continuation

The period-seven set was proposed by root at this batch's assignment. Its tiling, finite boundary count and optimality proof above were independently reconstructed here. The nonlinear localization kernel, dependent-marginal estimate, actual-tilt comparison, explicit interaction construction and candidate field interface are the new proofs in this manuscript.

The adopted existing mathematical inputs are MP1 and MP7--MP23 of the frozen [multi-port-budget](multi-port-budget.md), together with the inherited finite ferromagnetic GKS/GHS and positive association interfaces used there. The relevant MP statements and proofs were read at their actual mixed-field and original-source scope. The original FSS PDF and the Watson certificate were not newly reread or reexecuted for this batch. No new peer manuscript, general Gibbs-representation theorem, numerical critical parameter or sampled finite graph is a premise. The proof supplies its own conditional-boundary, interaction-summability and Schwartz-tail passages.

The immediate remaining research object is the actual critical trace law with its bounded coarse observable and explicit induced interactions. A new non-Gaussian mechanism there must still be proved independently. Its transfer to the original field can use PD19--PD28 for the variance-normalized positive-source route, or PD41--PD44 for the fixed-power field route. Merely writing the effective potential or localizing the observable does not supply that mechanism.

