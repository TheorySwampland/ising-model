# Independent discrete Stein proof and review of the DLR score limit

Research continuation, 2026-10-06. This note gives a second, independent proof of the auxiliary white-noise theorem in the companion DLR score note. It also audits that note's labeled-component argument and its weaker-order contact identity. The source comparison for the discarded thermal avenue is preserved separately in the pinned thermal audit; no CJN cumulant monotonicity enters any argument below.

The underlying state is always the specified infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\), with coupling \(\beta=\beta_c\). All scales \(N\ge1\) are real. The proof needs neither a critical power law nor uniqueness of a spin scaling limit.

## 1. Exact single-site calculus and contact covariance

Define
\[
m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right),\qquad
D_x=\sigma_x-m_x,\qquad v_x=1-m_x^2.
\tag{1}
\]
For a function \(F\) of the spins, put
\[
\partial_xF=\frac{F(\sigma_x=+1)-F(\sigma_x=-1)}2.
\tag{2}
\]
This derivative is independent of \(\sigma_x\). The single-site conditional distribution gives the exact identity
\[
\boxed{\quad \mathbb E[D_xF]=\mathbb E[v_x\partial_xF].\quad}
\tag{3}
\]
For bounded local functions this is a direct two-point conditional expectation. Uniform approximation gives the instances with absolutely summable spin or score smears used below. It is also obtained from finite free boxes first, followed by outer exhaustion with the function's support fixed.

Let \(y\sim x\), and write
\[
c_{yx}=\frac12\left[
\tanh\!\left(\beta\left(\sum_{\substack{z\sim y\\z\ne x}}\sigma_z+1\right)\right)
-\tanh\!\left(\beta\left(\sum_{\substack{z\sim y\\z\ne x}}\sigma_z-1\right)\right)
\right].
\tag{4}
\]
Then \(0<c_{yx}\le1\), \(c_{yx}\) is a bounded even local function, and
\[
\partial_xD_y=
\begin{cases}
1,&y=x,\\
-c_{yx},&y\sim x,\\
0,&\text{otherwise}.
\end{cases}
\tag{5}
\]
In particular \(\mathbb ED_x=0\). The covariance \(K_D(z)=\mathbb E[D_0D_z]\) obeys
\[
K_D(0)=\kappa:=\mathbb Ev_0>0,\qquad
K_D(e)=-\mathbb E[v_0c_{e0}]<0\quad(e\sim0),\qquad
K_D(z)=0\quad(|z|_1>1).
\tag{6}
\]
This is finite covariance range, not finite dependence of the score field.

For later reference, \(v_x\ge v_*:=\operatorname{sech}^2(6\beta)>0\). Define
\[
s_D=\kappa+\sum_{e\sim0}K_D(e).
\tag{7}
\]
Nonnegativity alone follows from the variance of a large score sum. The next direct argument proves strict positivity without assuming it from a spectral representation.

### A sparse conditional-variance lower bound for \(s_D\)

Let \(\Lambda_L\) be a large lattice cube and select the sites of \(4\mathbb Z^3\) whose nearest neighbors remain in the cube. Condition on every other spin. The selected spins are conditionally independent. No score \(D_y\) depends on two selected sites, since two such sites have graph distance at least four. Therefore the cube score sum, conditionally, is affine in these independent spins, with coefficient
\[
k_x^{\rm flat}=1-\sum_{y\sim x}c_{yx}
\tag{8}
\]
at each selected site \(x\). Its conditional variance is the sum of \(v_x(k_x^{\rm flat})^2\).

On the finite pattern where all sites of graph distance one or two from \(x\) are plus, the six \(c_{yx}\)'s equal
\(\frac12[\tanh(6\beta)-\tanh(4\beta)]\). For \(u\ge0\), \(\cosh^2u\ge1+u^2\ge2u\), hence \(u\operatorname{sech}^2u\le1/2\). Thus
\[
3[\tanh(6\beta)-\tanh(4\beta)]
\le 6\beta\operatorname{sech}^2(4\beta)\le\frac34,
\qquad k_x^{\rm flat}\ge\frac14.
\tag{9}
\]
There are 24 sites in this specified pattern. The finite-energy lower bound gives it probability at least \(q_*^{24}\), where
\(q_*=(1+e^{12\beta})^{-1}>0\). This lower bound follows by assigning these finitely many spins one at a time; every single-site conditional probability of a prescribed sign is at least \(q_*\). It does not require independence of the pattern spins.

The law of total variance now implies
\[
\operatorname{Var}\!\left(\sum_{y\in\Lambda_L}D_y\right)
\ge \#\{4\mathbb Z^3\text{ selected sites}\}\,
\frac{v_*q_*^{24}}{16}.
\tag{10}
\]
By (6), the variance divided by \(|\Lambda_L|\) tends to \(s_D\). The selected sites have density \(1/64\). Consequently
\[
\boxed{\quad s_D\ge \frac{v_*q_*^{24}}{1024}>0.\quad}
\tag{11}
\]
The small constant is only a positivity certificate. This proof uses neither the critical covariance decay nor a spin scaling premise.

## 2. Normalizations and the only long-distance input

Fix the unit's positive reference bump \(\psi\), and set
\[
b_N=\left[\mathbb E\left(\sum_x\psi(x/N)\sigma_x\right)^2\right]^{-1/2},
\quad X_N(g)=b_N\sum_xg(x/N)\sigma_x,
\quad \epsilon_N=b_NN^{3/2}.
\tag{12}
\]
The previously proved plateau bound gives
\[
\epsilon_N\le C_\psi\chi_{\lfloor N/4\rfloor}^{-1/2}\longrightarrow0.
\tag{13}
\]
For a real Schwartz function \(f\), put
\[
a_x=N^{-3/2}f(x/N),\qquad W_N(f)=\sum_xa_xD_x.
\tag{14}
\]

We reuse exactly the following established result from the unit's even-and-all-local projection theorem: for any two fixed bounded even local observables \(A,B\),
\[
|\operatorname{Cov}(A,\tau_zB)|\le C_{A,B}G(z)^2
\le C_{A,B}(1+|z|)^{-2}.
\tag{15}
\]
The first inequality has an independent finite-current switching and ordinary pairing proof; the second uses the native three-dimensional infrared upper bound. It is used here only for finitely many functions with support in a fixed radius-two neighborhood. No rate of mixing for arbitrary Gibbs events or for growing observables is substituted for (15).

Two elementary lattice estimates will be used uniformly for all real \(N\ge1\). If \(s>3\), the lattice \(\ell^1\) norm of \((1+|x|/N)^{-s}\) is \(O_s(N^3)\). Also, if \(|r_x|\le A(1+|x|/N)^{-s}\), then
\[
\sum_{x,y}|r_xr_y|(1+|x-y|)^{-2}\le C_s A^2N^4.
\tag{16}
\]
For a fixed \(x\), the inner sum over \(|x-y|\le N\) is at most \(CA N\), using the bound \(A\) and summing the Riesz kernel. Over \(|x-y|>N\), bound the kernel by \(N^{-2}\) and use the \(\ell^1\) norm. Sum the result against \(|r_x|\). Mixed weights follow from the same argument. The usual Schwartz Riemann sum differs from its integral by \(O(N^{-1})\), as does replacing \(f((x+e)/N)\) by \(f(x/N)\) for a fixed lattice shift \(e\). A mean-value estimate on each mesh cube proves these claims without restricting \(N\) to integers.

## 3. Uniform exponential control of score smears

Condition on the odd sublattice. Any finite family of even spins is then independent, with conditional means \(m_x\). A centered variable supported on an interval of length two satisfies
\(\mathbb E e^{tZ}\le e^{t^2/2}\): the second derivative of its tilted log moment generating function is at most one, and its value and first derivative vanish at zero. Therefore
\[
\mathbb E\exp\!\left(t\sum_{x\ {\rm even}}a_xD_x\right)
\le \exp\!\left(\frac{t^2}2\sum_{x\ {\rm even}}a_x^2\right).
\]
The same applies to odd sites. Cauchy--Schwarz between the two parity sums at parameter \(2t\) yields
\[
\boxed{\quad
\mathbb E e^{tW_N(f)}
\le \exp\!\left(t^2\sum_xa_x^2\right)
\le e^{C_f t^2}.
\quad}
\tag{17}
\]
No independence between the two parity sums is asserted. The conditional product claim follows from finite-set DLR followed by conditioning on the opposite parity; no uniqueness theorem for a conditional infinite system is required. At each fixed \(N\), all coefficient sequences here are absolutely summable, so truncation passes this calculation to Schwartz smears.

In particular, for every \(R<\infty\),
\[
\sup_{N\ge1,\ |t|\le R}
\mathbb E\big|e^{itW_N(f)+iX_N(g)}\big|^2<\infty
\tag{18}
\]
when \(g\) is real and \(t\) may be complex. This uses only the imaginary part of \(t\), since the spin factor has modulus one. The existing Ising spin exponential bound, together with (17) and Hölder, also supplies uniform moments and local complex-source bounds for any fixed joint family of spin and score smears.

## 4. A self-averaging local Stein coefficient

From (5),
\[
k_x:=\partial_xW_N(f)
=a_x-\sum_{y\sim x}a_yc_{yx}.
\tag{19}
\]
It is independent of \(\sigma_x\), but may depend on other spins in a fixed local neighborhood. Define
\[
T_N=\sum_xa_xv_xk_x
=N^{-3}\sum_xf(x/N)^2v_x
-N^{-3}\sum_{x,e\sim0}f(x/N)f((x+e)/N)v_xc_{x+e,x}.
\tag{20}
\]
Every local observable in the last line is even and bounded. Using (15)--(16) gives
\[
\operatorname{Var}T_N\le C_fN^{-2}.
\tag{21}
\]
No pointwise positivity of \(T_N\) is used.

Equation (3) with \(F=W_N(f)\), summed against \(a_x\), gives exactly
\[
\mathbb ET_N=\mathbb EW_N(f)^2.
\tag{22}
\]
Alternatively, (6) gives the explicit finite-range covariance formula
\[
\mathbb EW_N(f)^2
=N^{-3}\sum_x\sum_{e\in\{0,\pm e_1,\pm e_2,\pm e_3\}}
K_D(e)f(x/N)f((x+e)/N).
\]
The Riemann and fixed-shift estimates imply
\[
\left|\mathbb ET_N-s_D\int f^2\right|\le C_fN^{-1}.
\]
Together with (21), this proves
\[
\boxed{\quad
\left\|T_N-\sigma_f^2\right\|_2\le C_fN^{-1},
\qquad \sigma_f^2:=s_D\int f^2.
\quad}
\tag{23}
\]
This coefficient is not the companion proof's random pair contraction, but it has the same expectation and the same quantitative self-averaging order.

## 5. The finite-difference remainder, including complex parameters

For real \(g\), define
\[
F_N(t)=\mathbb E e^{itW_N(f)+iX_N(g)}.
\tag{24}
\]
Fix a spin configuration and a site \(x\). Write
\[
H=tW_N(f)+X_N(g)=H_{\rm mid}+\sigma_x q_x,\qquad
q_x=tk_x+b_Ng(x/N).
\tag{25}
\]
This decomposition is exact for every binary coordinate, even though \(W_N\) is a nonlinear function of the full spin configuration. For \(t\in\mathbb C\), \(q_x\) can be complex. Direct integration along the segment between the two spin values gives
\[
\partial_x e^{iH}
=\frac12\int_{-1}^1 iq_xe^{iH_{\rm mid}+ir q_x}\,dr.
\]
For either actual value \(\sigma_x=\pm1\),
\[
\boxed{\quad
\left|\partial_xe^{iH}-iq_xe^{iH}\right|
\le |q_x|^2e^{2|\operatorname{Im}q_x|}|e^{iH}|.
\quad}
\tag{26}
\]
Indeed, subtract \(iq_xe^{iH}\), use
\(|e^{i(r-\sigma_x)q_x}-1|\le |r-\sigma_x||q_x|e^{2|\operatorname{Im}q_x|}\),
and note that \(\frac12\int_{-1}^1|r-\sigma_x|\,dr=1\).
For real \(t\), the exponential remainder factor is one. Thus the common pointwise estimate with remainder \(|q_x|^2\) is valid despite the comparison function depending on \(\sigma_x\).

Let
\[
\alpha_x=|a_x|+\sum_{y\sim x}|a_y|,
\qquad \gamma_x=b_N|g(x/N)|.
\]
Then \(|k_x|\le\alpha_x\), \(|q_x|\le R\alpha_x+\gamma_x\) on \(|t|\le R\), and
\[
\sup_x\alpha_x\le C_fN^{-3/2},\qquad
\sum_x|a_x|(R\alpha_x+\gamma_x)^2
\le C_{f,g,R}N^{-3/2}(1+\epsilon_N)^2.
\tag{27}
\]
The last bound is a direct Schwartz lattice sum: all three small coefficients have scale \(N^{-3/2}\), with an additional factor \(\epsilon_N\) for \(\gamma_x\), while one freely summed lattice site costs \(N^3\).

Apply (3) to \(e^{iH}\), sum against \(a_x\), and use (26)--(27). The result is
\[
\mathbb E[W_N(f)e^{iH}]
=it\,\mathbb E[T_Ne^{iH}]
+i\,\mathbb E[U_Ne^{iH}]+\mathcal R_N(t),
\tag{28}
\]
where
\[
U_N=b_N\sum_xa_xg(x/N)v_x,\qquad
|U_N|\le C_{f,g}\epsilon_N,
\tag{29}
\]
and, for each fixed disk \(|t|\le R\),
\[
|\mathcal R_N(t)|
\le C_{f,g,R}N^{-3/2}(1+\epsilon_N)^2.
\tag{30}
\]
To obtain (30), use (17) to bound \(\mathbb E|e^{iH}|\); the local exponential factor in (26) is uniformly bounded by (27). All sums may first be truncated at fixed \(N\). Absolute summability of the smears, and then the displayed deterministic bounds, justify every passage to the full lattice.

## 6. Characteristic-function ODE and quantitative mixed moments

Differentiate the entire function (24). Equations (28)--(30) give
\[
F_N'(t)=-t\,\mathbb E[T_Ne^{iH}]
-\mathbb E[U_Ne^{iH}]+i\mathcal R_N(t).
\]
By (18), (23), and Cauchy--Schwarz,
\[
\boxed{\quad
\sup_{|t|\le R}
\left|F_N'(t)+\sigma_f^2tF_N(t)\right|
\le C_{f,g,R}\big(N^{-1}+\epsilon_N\big)
\quad}
\tag{31}
\]
for all sufficiently large real \(N\). The \(\epsilon_N\)'s are bounded and tend to zero by (13), so the remainder (30) is absorbed.

Integrating after multiplying by \(e^{\sigma_f^2t^2/2}\), along the straight segment from zero to \(t\), proves
\[
\boxed{\quad
\sup_{|t|\le R}
\left|F_N(t)-e^{-\sigma_f^2t^2/2}F_N(0)\right|
\le C_{f,g,R}\big(N^{-1}+\epsilon_N\big).
\quad}
\tag{32}
\]
This is a quantitative locally uniform statement for a complex parameter, not only convergence of a real characteristic function.

Cauchy's derivative estimate on a fixed positive-radius disk consequently gives, for every fixed \(m\ge0\),
\[
\left|
\mathbb E[W_N(f)^m e^{iX_N(g)}]
-\mathbb E[Z_f^m]\mathbb E e^{iX_N(g)}
\right|
\le C_{f,g,m}\big(N^{-1}+\epsilon_N\big),
\tag{33}
\]
where \(Z_f\) is centered Gaussian of variance \(\sigma_f^2\). Polarization of (33), applied to the finite sums of a fixed collection of real Schwartz \(f\)'s, yields the companion note's full mixed-score moment estimate. This supplies an independent proof of both the quantitative rate and the exact Wick constants in that statement.

## 7. Full real-sequence score limit and independence of spin tangents

With \(g=0\), (32) gives Gaussian limits for every real linear combination of score tests; polarization gives covariance
\[
\mathbb E[W(f)W(h)]=s_D\int fh.
\]
The variance estimate from (17), bounded by one common Schwartz seminorm, gives equicontinuity of the characteristic functionals at zero. The already audited strong-dual Schwartz-space Lévy theorem therefore proves full real-sequence convergence of \(W_N\) in strong \(\mathcal S'(\mathbb R^3)\) to nondegenerate white noise of intensity \(s_D\).

The spin field family is already tight at its prescribed variance normalization. Score and spin tightness give joint tightness. Formula (32), applied to arbitrary finite real linear combinations of score and spin tests, identifies every joint subsequential limit as a product of this fixed white-noise law and its spin marginal. Thus along any subsequence with spin tangent \(U\),
\[
(W_N,X_N)\Longrightarrow(W,U),\qquad W\ \text{independent of }U.
\tag{34}
\]
The statement does not require a single spin tangent for the full sequence. Uniform joint exponential control, obtained from (17), the spin pairing envelope and Hölder, passes every fixed mixed Schwartz moment through (34).

The stronger local uniform factorization in finite complex source parameters also follows by tightness, subsequence extraction and these exponential bounds. Equivalently, one can repeat the complex calculation above with a complex spin source, using Hölder to bound its absolute exponential. Neither formulation identifies different possible spin marginals.

## 8. Independent audit of the companion labeled-component proof

The complete companion proof was read before finalizing this supplement. Its separate argument checks out for the following precise reasons.

1. The graph is on labels, with edges for coincidence as well as nearest-neighbor positions. Thus repeated scores at a site cannot be mistakenly integrated away as singleton labels.
2. Singleton sites are pairwise nonadjacent, and no score at any other label depends on any singleton spin. Their conditional distribution, given the complement, is a product. Simultaneous conditioning yields exactly \(i v_x\sin(b_Ng(x/N))\) for each singleton insertion. No sequential-conditioning independence is assumed.
3. At fixed moment order, a connected component has one free anchor and only finitely many relative placements. Schwartz decay supplies an \(O(N^3)\) anchor sum. With \(i\) singletons, \(q\) nonsingleton components and \(r=m-i-2q\), its bound is exactly \(\epsilon_N^iN^{-3r/2}\). Terms other than pure pairs therefore cost \(O(\epsilon_N+N^{-3/2})\).
4. Pure two-label components have a unique perfect matching. Expanding products of the pair contraction adds configurations with an extra adjacency between pairs; these have at most one fewer free component and cost \(O(N^{-3})\). The matching sum introduces no false independent-pair assertion.
5. Each pair contraction is a spatial average of one of finitely many bounded even local functions. Equation (15) gives its \(O(N^{-1})\) \(L^2\) self-averaging, including overlaps. Its deterministic boundedness permits replacing fixed products against the bounded spin phase.
6. Parity exponential control justifies the entire-function and all-moment passages. Strong distribution-space convergence uses the previously audited nuclear-space theorem and the common seminorm estimate, rather than finite-dimensional convergence alone.

These checks yield the same result and order as the independent ODE calculation. No finite simulation is needed to establish the theorem, and none is offered as evidence for its infinite-volume conclusion.

## 9. The weaker-order contact insertion also checks out

For real Schwartz \(f,g_1,\ldots,g_r\), let
\[
J_N(f)=\frac{W_N(f)}{\kappa\epsilon_N}
=\frac1{\kappa b_NN^3}\sum_xf(x/N)D_x.
\]
For \(h\in C_b^2(\mathbb R^r)\), the exact finite difference (3) gives
\[
\partial_xh(\boldsymbol X_N)
=b_N\sum_jg_j(x/N)\partial_jh(\boldsymbol X_N)
+O\!\left(
b_N^2\sum_{j,k}|g_j(x/N)g_k(x/N)|\,\|\nabla^2h\|_\infty
\right).
\]
This is valid at either actual spin value; it is the multivariate mean-value version of (26). Summing and applying (15)--(16) to \(v_x-\kappa\), with weights \(fg_j\), yields
\[
\begin{aligned}
\mathbb E[J_N(f)h(\boldsymbol X_N)]
={}&\sum_j\left(\int fg_j\right)
\mathbb E[\partial_jh(\boldsymbol X_N)]\\
&+O_{f,\boldsymbol g}\!\left(
N^{-1}\|\nabla h\|_\infty+
b_N\|\nabla^2h\|_\infty
\right).
\end{aligned}
\tag{35}
\]
In particular,
\[
\epsilon_N^{-1}\mathbb E[W_N(f)e^{iX_N(g)}]
=i\kappa\left(\int fg\right)\mathbb E e^{iX_N(g)}
+O_{f,g}(N^{-1}+b_N).
\tag{36}
\]
The companion draft initially omitted a plus sign before the two displayed error terms in this calculation; this was reported for correction. The mathematics and the normalization in (36) otherwise pass.

For nonzero \(f\), (6) and the Riemann sum imply
\[
\operatorname{Var}J_N(f)
\sim \frac{s_D\int f^2}{\kappa^2\epsilon_N^2}\longrightarrow\infty.
\tag{37}
\]
Thus (35) is a weak insertion identity with an unbounded-variance insertion. Leading independence in (34) does not imply that its order-\(\epsilon_N\) information vanishes; nor does the fixed-local replacement theorem license multiplying its vanishing residuals by this divergent normalization.

## 10. Scope relative to normalization and full sequence

The result is an actual, nondegenerate, full-sequence limit for the specified local score observable. It supplies a quantitative exact-model distinction between local spin projection, volume-normalized fluctuations, and contact-normalized response. It does not construct the requested spin field at a fixed pure power, prove a persistent spin Binder deficit, select a unique spin tangent, or establish special conformal covariance. A generic central limit theorem for locally conditionally centered random fields is established prior literature; this note makes no first-discovery claim for that theorem class. The companion provenance appendix records the relevant primary statements and their scope.

In particular, \(\epsilon_N\) in (36) still contains the unknown reference normalizer \(b_N\). The new theorem is compatible with every spin tangent allowed by the existing compactness result. A normalization or uniqueness proof using this route must control the next-order conditional response, or otherwise identify a spin observable represented by the weak score insertion; that conclusion is not obtained by leading independence alone.

## 11. Independent audit of score coercivity and scalar drift

The complete companion structural draft, including its last Gaussian-smoothing section, was read. Its stronger support-uniform covariance lower bound passes independently of the alternative flat-weight positivity proof in §1 above.

**Biased degree-five coefficient.** The raw Walsh expansion of
\(\tanh(\beta\sum_{i=1}^6s_i)\) has only degrees one, three, and five. Direct grouping by the number of negative spins gives
\[
c_5=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}
=\frac{z^5}{2(1+z^2)(1+3z^2)}>0,\qquad z=\tanh(2\beta).
\]
After conditioning on one parity, the opposite spins are independent with means \(\mu_i\), variances \(u_i\ge\operatorname{sech}^2(6\beta)\), and standardized coordinates \(\xi_i=(\sigma_i-\mu_i)/\sqrt{u_i}\). For a chosen five-neighbor set \(A_o\) of a weighted center \(o\), its coefficient is exactly
\(-w_oc_5\prod_{i\in A_o}\sqrt{u_i}\).
Changing to this biased basis cannot raise degree. The only possible higher-degree contributor would have degree six, which is absent. Distinct same-parity cubic stars intersect in at most two sites, so no other center contributes this five-site coefficient. Conditional Parseval, followed by the law of total variance, yields the lower bound on one parity. Taking the larger parity mass gives the stated factor \(1/2\). This proves a lower bound for every finite signed weight family, with no support-size loss.

The finite-covariance identity
\[
\operatorname{Var}\sum_xw_xD_x
=(\kappa-6a)\sum_xw_x^2
+a\sum_{\{x,y\}:x\sim y}(w_x-w_y)^2
\]
has the correct ordered/unordered edge factors. Taking cube indicators removes the boundary term per volume and proves \(s_D=\kappa-6a>0\). The parity exponential estimate is also correct; it does not by itself imply coefficientwise moment domination.

**Amplified insertion and scalar response.** In the structural note, the scalar contact normalizer uses \(A_N=\sum_x\psi(x/N)^2\), so its insertion is \(\sum_x\psi(x/N)D_x/(\kappa b_NA_N)\). This differs from the general-probe convention in §9 by its explicit Riemann factor, and both formulas are internally consistent. Its exact covariance with the variance-one spin smear is one, while its variance is asymptotic to \(s_DV_N/(\kappa^2A_N)\) and diverges. The local representative \(m_x\) has spin projection one, but its amplified residual pairing is exactly
\(-\operatorname{Var}(\sum_x\psi(x/N)D_x)/(\kappa A_N)\to-s_D/\kappa\).
This directly proves the claimed failure of replacing an unamplified residual inside that unbounded insertion.

Writing \(t=\log N\), \(k=\frac12\partial_t\log V_N\), and \(j=\frac12\partial_t\log A_N\), the contact covariance gives
\(\mathbb E[T_t\dot Y_t]=j-k\). Integration therefore has the correct sign:
\[
\int_{t_0}^{T}\mathbb E[T_t\dot Y_t]\,dt
=-\frac12\log
\frac{V_{e^T}/A_{e^T}}{V_{e^{t_0}}/A_{e^{t_0}}}.
\]
The reviewed native susceptibility lower bound gives
\((V_N/A_N)/(N\log N)\to\infty\). Subtracting \(\frac12(T+\log T)\) from the negative of this integral consequently leaves a quantity tending to \(+\infty\), as claimed. This is an accumulated statement; it is not a pointwise sign or a limiting exponent. Differentiation in real \(N\) is valid because the compact smooth probe has one finite containing lattice support on each compact scale interval.

**Gaussian smoothing: the strengthened denominator and global estimates.** The complete new Gaussian-smoothing addendum, SHA-256
\(1c7c47af0ad86ea2eb8da32bb4c8e3b0d18f6813daf631d54d0c2616f4cd18d3\),
was independently read and checked. Its statements (S.1)--(S.18) pass. They supersede the former restriction to fixed smoothing and compact intervals.

Write \(p(u)=\mathbb E\gamma_\varepsilon(u-Y_N)\),
\(q(u)=\mathbb E[T_N\gamma_\varepsilon(u-Y_N)]\), and
\(S(u)=-p'(u)/p(u)\), with \(T_N\) using the structural note's \(A_N\) normalization. Chebyshev's inequality gives the explicit bound
\[
p(u)\ge
\frac{3}{4\sqrt{2\pi}\,\varepsilon}
\exp\!\left(-\frac{(R+2)^2}{2\varepsilon^2}\right)
\qquad(|u|\le R).
\]
Combining it with the uniform numerator error from the original weak insertion formula proves compact-uniform comparison \(q/p-S\to0\) even for
\(\varepsilon_N\downarrow0\) satisfying
\(\varepsilon_N\sqrt{\log N}\to\infty\). For each fixed \(R\), the reciprocal exponential is then \(N^{o(1)}\); the remaining inverse powers of \(\varepsilon_N\) are bounded by powers of \(\log N\). The same sequence works for every fixed compact interval. This is an actual shrinking-smoothing denominator bound, not a claim for arbitrary rates of smoothing removal.

The stronger global argument avoids taking a minimum of \(p\). For any random measurable \(R(u)\), pointwise weighted Cauchy--Schwarz and Tonelli give
\[
\int\frac{|\mathbb ER(u)|^2}{p(u)}\,du
\le
\mathbb E\int
\frac{|R(u)|^2}{\gamma_\varepsilon(u-Y_N)}\,du.
\tag{38}
\]
No independence between \(R\) and \(Y_N\) is needed. Completing the square gives
\[
\frac{\gamma_\varepsilon(v+s)^2}{\gamma_\varepsilon(v)}
=e^{s^2/\varepsilon^2}\gamma_\varepsilon(v+2s),
\]
and therefore the exact norm
\[
\int\frac{\gamma_\varepsilon''(v+s)^2}{\gamma_\varepsilon(v)}\,dv
=\varepsilon^{-4}e^{s^2/\varepsilon^2}
\left[2+4(s/\varepsilon)^2+(s/\varepsilon)^4\right].
\tag{39}
\]
The polynomial is correct: after shifting, it is
\(\mathbb E[((Z-s/\varepsilon)^2-1)^2]\) for a standard Gaussian \(Z\).

Put \(\delta_x=b_Nw_x\) and \(z=u-Y_N\). At either actual value of \(\sigma_x\), the exact discrete derivative is
\[
\partial_x\gamma_\varepsilon(u-Y_N)
=-\delta_x\int_0^1\gamma_\varepsilon'(z+2\delta_x\sigma_xt)\,dt
=-\delta_x\gamma_\varepsilon'(z)+r_x(u),
\]
\[
r_x(u)=-2\delta_x^2\sigma_x
\int_0^1 t\int_0^1
\gamma_\varepsilon''(z+2\delta_x\sigma_xtv)\,dv\,dt.
\]
The identity remains valid for negative \(\delta_x\); the finite derivative itself is independent of the actual spin value, although the two rewritten terms need not be. Every shift in the remainder has magnitude at most \(2|\delta_x|\). Minkowski and (39) yield its configuration-wise weighted norm bound
\[
\left(\int\frac{r_x(u)^2}{\gamma_\varepsilon(u-Y_N)}\,du\right)^{1/2}
\le C\delta_x^2\varepsilon^{-2}
e^{2\delta_x^2/\varepsilon^2}
(1+\delta_x^2/\varepsilon^2).
\tag{40}
\]
The coefficient \(2\delta_x^2\int_0^1t\,dt\) is \(\delta_x^2\), so there is no missing interval-length factor.

The signed decomposition in the addendum is exactly
\[
q+p'
=-\mathbb E[(\overline v_N-1)\gamma_\varepsilon'(u-Y_N)]
+\sum_x\frac{w_x}{\kappa b_NA_N}\mathbb E[v_xr_x(u)].
\]
The first term costs \(\varepsilon^{-1}\|\overline v_N-1\|_2\le C/(N\varepsilon)\), since
\(\int\gamma_\varepsilon'^2/\gamma_\varepsilon=\varepsilon^{-2}\).
For the second, apply (38), \(v_x\le1\), and (40), then Minkowski. The exact coefficient sum satisfies
\[
\frac{\sum_x|w_x|\delta_x^2}{\kappa b_NA_N}
=\frac{b_N\sum_x|w_x|^3}{\kappa A_N}
\le \frac{b_N\|\psi\|_\infty}{\kappa}.
\]
This proves the claimed global comparison
\[
\left\|\mathbb E[T_N\mid U_{N,\varepsilon}]
-S_{N,\varepsilon}(U_{N,\varepsilon})\right\|_2
\le C_\psi\left[
\frac1{N\varepsilon}
+b_N\varepsilon^{-2}e^{C_\psi b_N^2/\varepsilon^2}
(1+b_N^2/\varepsilon^2)\right].
\tag{41}
\]
Equivalently, this is the norm of \((q+p')/p\) in \(L^2(p\,du)\) over the entire real line. It establishes global convergence for each fixed \(\varepsilon>0\), and also for every \(\varepsilon_N\downarrow0\) with \(N\varepsilon_N\to\infty\): writing \(h_N=N\varepsilon_N\), the two leading quantities are \(h_N^{-1}\) and \((b_NN^2)/h_N^2\), while \(b_N/\varepsilon_N=(b_NN)/h_N\to0\). The native bound supplies \(b_NN^2\to0\).

The density score always equals
\(\varepsilon^{-1}\mathbb E[Z\mid Y_N+\varepsilon Z]\), so its \(L^2\) norm is at most \(\varepsilon^{-1}\). Thus fixed smoothing now gives a globally bounded conditional projection of the otherwise divergent microscopic insertion. At shrinking smoothing, (41) compares two functions of the same \(N\)-dependent smoothed law. It does not prove that their common density score converges, that the unsmoothed spin law has a density or finite Fisher information, or that different spin tangents agree. The global weighted norm also does not imply the stronger compact-uniform norm under the weaker condition \(N\varepsilon_N\to\infty\). These are the precise remaining limitations after the improvement.

**Review conclusion.** The structural proof, labeled-component proof, and independent complex Stein proof agree. The retained gaps concern the original spin normalization and centered contact-dilation response, not any unproved positivity of the auxiliary score noise.
