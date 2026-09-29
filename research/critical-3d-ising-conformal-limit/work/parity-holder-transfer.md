# Parity comparison and the remaining connection likelihood

Written 2026-09-29. Integrating out current magnitudes gives a stronger thermal comparison than the full-current Hölder bound: the hyperbolic-cosine factors cancel, and monotone support noise removes the Poisson magnitude cost. On the full cubic graph, however, local cycles still give an extensive entropy cost in the source-weighted parity measure. The resulting parity Hölder certificate remains trivial at the variance-collapse schedules available in the unit.

The likelihood projected onto total parity and union support also retains an extensive cost. Further projection onto the single connection event is different: it can discard that cost entirely. Estimating that projected likelihood requires new control of the connection probability, which is not supplied here.

These are comparisons for the same sourced-current connection event and the exact zero-field ferromagnetic model. The [full-current budget note](current-tilt-budget.md) and the [original Hölder transfer](current-holder-transfer.md) remain unchanged.

## Exact parity and support reduction

Work first on a finite free graph. Let \(K_e>0\), and set

\[
\tau_e=\tanh K_e,\qquad
C_K=\prod_e\cosh K_e,\qquad
\widehat Z_\tau^A=
\sum_{\substack{\eta\subset E\\\partial\eta=A}}
\prod_e\tau_e^{\eta_e}.
\tag{1}
\]

Here \(\eta_e\in\{0,1\}\) is an edge indicator. Splitting each current according to its parity gives exactly

\[
Z_K^A=C_K\widehat Z_\tau^A.
\tag{2}
\]

Conditional on its full parity vector, the edge magnitudes are independent Poisson-weighted variables conditioned to that parity. Thus, for two currents with parities \(\eta,\zeta\), their union support has the following conditional law:

* An edge is forced open if \(\eta_e=1\) or \(\zeta_e=1\).
* If both parities are zero, it is open independently with probability

    \[
    1-\operatorname{sech}^2K_e=\tau_e^2.
    \tag{3}
    \]

Indeed, the probability that both even currents vanish on that edge is \(1/\cosh^2K_e\). Conditional independence holds across edges. One may generate independent Bernoulli variables of parameter \(\tau_e^2\) on every edge and then add the forced parity edges; the Bernoulli value on a forced edge is irrelevant.

Fix \(M=\sum_xf_x\sigma_x\), \(f_x\geq0\), \(f\not\equiv0\), and write

\[
\chi_K=\mathbb E_KM^2,\qquad U_K=-\kappa_{4,K}(M).
\]

Let \(\nu_\tau\) be the positive measure on source labels \((x,y,z,w)\), two parity configurations with boundaries \(\{x\}\triangle\{y\}\), \(\{z\}\triangle\{w\}\), and independent uniform variables on the edges. Its discrete weights are

\[
f_xf_yf_zf_w\prod_e\tau_e^{\eta_e+\zeta_e}.
\]

Let \(\mathcal E_\tau\) be the event that \(x\) connects to \(z\) in the support constructed by (3), using the uniform variables for the Bernoulli decisions. Define

\[
\widehat{\mathcal A}(\tau)=\nu_\tau(\Omega)
=(\widehat Z_\tau^\varnothing)^2\chi_K^2,\qquad
\widehat I(\tau)=\nu_\tau(\mathcal E_\tau).
\tag{4}
\]

The sourced-current identity gives

\[
\boxed{
U_K=\frac{2\widehat I(\tau)}
{(\widehat Z_\tau^\varnothing)^2},\qquad
p_K:=\frac{U_K}{2\chi_K^2}
=\frac{\widehat I(\tau)}{\widehat{\mathcal A}(\tau)}.
}
\tag{5}
\]

All factors \(C_K^2\) have canceled. Repeated labels are included by symmetric-difference sources, with \(x\leftrightarrow x\) automatic.

## A stronger Hölder comparison

Let \(0<L_e\leq K_e\) on the changed edges, and leave other edges fixed. Put

\[
\lambda_e=\log\frac{\tanh K_e}{\tanh L_e},\qquad
\tau_e(t)=\tau_e(0)e^{-t\lambda_e},\qquad
K_e(t)=\operatorname{arctanh}\tau_e(t).
\tag{6}
\]

Unchanged zero edges can be omitted. Under the common uniform support variables,

\[
\mathcal E_{\tau(1)}\subseteq\mathcal E_{\tau(0)}.
\]

Consequently, for \(q>1\), \(\alpha=1-1/q\),

\[
\begin{aligned}
\widehat I(\tau(1))
&\leq
\int\mathbf1_{\mathcal E_{\tau(0)}}
\exp\!\left[-\sum_e\lambda_e(\eta_e+\zeta_e)\right]\,d\nu_{\tau(0)}\\
&\leq
\widehat I(\tau(0))^\alpha
\widehat{\mathcal A}(\tau(q))^{1/q}.
\end{aligned}
\tag{7}
\]

The first inequality uses the connection event's monotonicity in the conditional support noise. The second is Hölder, applied only to the parity likelihood.

At the same exponent \(q\), this bound is no larger than the original full-current Hölder bound with the same source information. Indeed, for the full unnormalized current likelihood \(R=\prod_e(L_e/K_e)^{n_e+m_e}\),

\[
\mathbb E_K[R\mid\eta,\zeta,\text{source labels}]
=\left(\frac{C_L}{C_K}\right)^2
\prod_e\left(\frac{\tanh L_e}{\tanh K_e}\right)^{\eta_e+\zeta_e}.
\]

Conditional Jensen decreases its \(q\)-th moment. Combining that decrease with the monotonicity of the conditional connection probability used in (7) gives the asserted comparison. The different logarithmic paths in \(K\) and in \(\tanh K\) do not affect this argument.

If all defects are normalized by the fixed upper-coupling variance, \(u_J=U_J/\chi_K^2\), then GKS gives

\[
\boxed{u_L\leq2^{1/q}u_K^{1-1/q}
\exp\!\left(
2\left[(1-1/q)\Psi(0)+\Psi(q)/q-\Psi(1)\right]
\right),\quad
\Psi(t)=\log\widehat Z_{\tau(t)}^\varnothing.
}
\tag{8}
\]

Here \(\chi_{K(q)}\leq\chi_K\) removes the remaining source-variance factor exactly as in the original Hölder argument. In contrast with that argument, the partition function in (8) is the parity partition function \(\widehat Z\), not the full current \(Z\).

Retaining the source variance gives the more precise certificate

\[
p_L\leq
\exp\!\left[
-(1-1/q)\ell+\frac{B(q)}q-B(1)
\right],
\qquad
\ell=-\log p_K,\quad
B(t)=\log\frac{\widehat{\mathcal A}(\tau(t))}
{\widehat{\mathcal A}(\tau(0))}.
\tag{9}
\]

The parity source mass is a positive finite exponential sum, so it is jointly log-convex in the logarithmic decrements.

This reduction removes real noise. On a tree with fixed source pairs, each parity vector is uniquely determined by its sources. All remaining randomness of the union support is the Bernoulli noise in (3), whose monotone coupling gives increasing connection probability with the couplings. Together with increasing two-point source factors, this proves monotonicity of the negative four-point Ursell function on a tree. Summing with nonnegative weights gives \(U_L\leq U_K\) there. No such tree conclusion is asserted for the cubic graph.

### Parity curvature

Under the sourceless parity law, let

\[
m_e=\mathbb E_\tau\eta_e,\qquad
b_e=\frac{\tau_e}{1-\tau_e^2}.
\]

Differentiating (2) gives

\[
m_e=b_e\bigl[G_K(e)-\tau_e\bigr],\qquad
\operatorname{Cov}_\tau(\eta_e,\eta_d)
=b_eb_d\operatorname{Cov}_K(\sigma_e,\sigma_d)
\quad(e\ne d).
\tag{10}
\]

Therefore, along (6),

\[
\begin{split}
\Psi''(t)={}&
\sum_e\lambda_e^2m_e(t)(1-m_e(t))\\
&+\sum_{e\ne d}\lambda_e\lambda_d
b_e(t)b_d(t)\operatorname{Cov}_{K(t)}(\sigma_e,\sigma_d).
\end{split}
\tag{11}
\]

The Poisson occupation term has disappeared. The diagonal is now an actual parity variance. GKS and the four-point inequality give an all-forward upper majorant by replacing the diagonal by \(\sum_e\lambda_e^2/4\), the \(b_e(t)\) by \(b_e(0)\), and each off-diagonal bond covariance by its crossed critical two-point products.

Under \(G_c(x)\leq C(1+|x|)^{-p}\), \(1\leq p\leq3/2\), uniform weakening by \(s\leq\beta_c/2\) on a box of side \(O(N)\) thus still has the upper budget

\[
D_{\mathrm{parity}}\leq C s^2A_p(N)^2,\qquad
A_p(N)=
\begin{cases}
N^{3-p},&p<3/2,\\
N^{3/2}\sqrt{\log(2+N)},&p=3/2.
\end{cases}
\tag{12}
\]

Equation (10) concerns the sourceless parity law. It is not used to assume GKS after weighting the spin measure by \(M^2\). The lower bound for the full source mass is established separately below.

## An intrinsic cycle cost with arbitrary sources

Consider a domino consisting of two adjacent elementary square plaquettes sharing one edge. It has seven edges, six vertices, and cycle-space dimension two. Fix the current source labels and every parity outside the domino. Each feasible internal parity fiber is an affine coset of that cycle space, with exactly four configurations.

The occupation count cannot be constant on such a fiber. Let \(P,Q\) be the two four-edge plaquettes. If toggling either plaquette preserves the occupation count of a configuration \(\eta\), then each plaquette contains exactly two occupied edges. Their six-edge symmetric difference consequently contains

\[
|\eta\cap(P\triangle Q)|=4-2\eta_{P\cap Q}\in\{2,4\},
\]

which is not three. Toggling that six-cycle changes the count by two in absolute value. Thus every four-state fiber contains two states whose counts differ by at least two.

If all seven edge parameters satisfy \(\tau_e\geq\tau_{\min}>0\), each state's conditional probability is at least \(\tau_{\min}^7/4\): its weight is at least \(\tau_{\min}^7\), and the sum of the four weights is at most four. The pair just identified gives

\[
\operatorname{Var}\bigl(|\eta\cap D|
\mid\text{exterior parities, source labels}\bigr)
\geq\frac{\tau_{\min}^{14}}4.
\tag{13}
\]

Choose a positive-density family of vertex-disjoint dominoes inside the weakening box. Conditional on all exterior parities and all source labels, these fibers are independent for each current; the two currents also remain independent. Source constraints fix only their boundaries, and the source weights are constant under this conditioning. No assumption about a source-weighted spin covariance is needed.

For homogeneous logarithmic decrement \(\lambda\) on the changed box and \(K(t)\in[\beta_c/2,\beta_c]\), \(0\leq t\leq1\), there are \(cN^3\) such dominoes. The exact source-mass curvature in (9) therefore satisfies

\[
\boxed{
B''(t)=
\operatorname{Var}_{\nu_{\tau(t)}/\widehat{\mathcal A}(\tau(t))}
\left(\sum_e\lambda_e(\eta_e+\zeta_e)\right)
\geq c_\beta N^3\lambda^2,\qquad0\leq t\leq1.
}
\tag{14}
\]

The source labels are kept fixed inside the conditional-variance proof and averaged only afterward. Thus (14) applies to the full weighted observable, including repeated labels.

### Consequence for the certificate

Convexity gives the exact chord identity

\[
\frac{B(q)}q-B(1)
=\left(1-\frac1q\right)\int_0^1tB''(t)\,dt
+\frac1q\int_1^q(q-t)B''(t)\,dt.
\tag{15}
\]

Equations (14)–(15) imply a lower cost \(c_\beta(1-1/q)N^3\lambda^2\), with a changed constant. On the other hand, if \(M\) has \(m\) positive weights, nonpositivity of the spin fourth cumulants and Hölder's inequality give

\[
U_K\geq2\sum_xf_x^4,\qquad
\chi_K^2\leq\left(\sum_xf_x\right)^4
\leq m^3\sum_xf_x^4,\qquad
\ell\leq3\log m.
\tag{16}
\]

The later [visitation variance identity](current-visitation-identity.md#conditional-mass-and-event-rarity) gives the combined budget \(\ell\le\min\{3\log m,\log(4m/3)\}\), improving the earlier bound when \(m\ge2\). Thus the sufficient condition below can be weakened accordingly; the entropy obstruction is unchanged.

In particular, once \(c_\beta N^3\lambda^2\geq3\log m\), every bound in (9) is at least one. Its optimized conclusion is only

\[
p_L\leq1,\qquad\text{equivalently }U_L\leq2\chi_L^2.
\tag{17}
\]

This describes the bound returned by the comparison, not the actual value of \(p_L\).

For a compact macroscopic test, \(m=O(N^3)\). Also \(\lambda=\log(\tanh\beta_c/\tanh(\beta_c-s))\asymp_\beta s\) for \(0<s\leq\beta_c/2\). Define \(\nu=(5-2p)/(2p)\) below the endpoint. Both [available collapse schedules](thermal-stability.md#defect-rate-and-the-endpoint) have

\[
N^3s_N^2\gg\log N:
\quad
\begin{cases}
s_N=T N^{-1/\nu}(\log N)^{1/\nu},&1\leq p<3/2,\\
s_N=T N^{-3/2}(\log N)(\log\log N)^{3/2},&p=3/2.
\end{cases}
\tag{18}
\]

Here the covariance hypothesis above is assumed, and \(T\) is a fixed sufficiently large constant as in the collapse proof. Consequently the parity reduction still returns only (17) at these schedules.

The exact [composition argument](current-tilt-budget.md#positive-exponential-measure-lemma) also applies. Each step has (7), the source mass is jointly log-convex, and the parameter-dependent connection events are nested under ordered weakening. Its affine recursion and Jensen comparison therefore show that finite sequential or nonuniform compositions with the same mass information do not beat the direct endpoint parity certificate. This does not cover a different endpoint for which a smaller-budget variance collapse has independently been proved.

For the infinite critical free state, take the free-box limit at fixed \(N\), fixed spin support, and fixed changed edge set. The source-mass ratio has the finite-volume expression

\[
B_V(t)=
2\log\frac{Z_{K(t),V}}{Z_{K,V}}
+2\log\frac{\chi_{K(t),V}}{\chi_{K,V}}
-2\sum_{e\ \mathrm{changed}}
\log\frac{\cosh K_e(t)}{\cosh K_e}.
\]

The partition ratio is a bounded local spin Gibbs tilt at fixed \(N,t\), and the susceptibilities here are variances of a finitely supported observable. Thus these ratios and the fourth defects converge. The domino constants and the support-size bounds are uniform in the outer box. All correlation comparisons and the trivial-certificate consequence therefore pass before taking \(N\to\infty\). No infinite-volume parity or current measure is required. The entropy calculations below can likewise be kept in finite boxes with uniform lower bounds.

## Projecting onto parity and support

There is a separate comparison which keeps the actual union support after integrating magnitudes, instead of coupling its noise monotonically. For one edge, summing the current magnitudes gives the following unnormalized weights:

| Union support | Parity pair | Weight |
| --- | --- | --- |
| Closed | \(00\) | \(1\) |
| Open | \(00\) or \(11\) | \(\sinh^2K_e\) |
| Open | \(01\) or \(10\) | \(\sinh K_e\cosh K_e\) |

Let \(\rho=\eta\triangle\zeta\) be total parity and \(S\) the union support. These local weights depend only on \((\rho,S)\). Conditional on these variables, the allowed parity decompositions and source-label weights have a coupling-independent distribution. Thus \((\rho,S)\) is sufficient for the likelihood of the magnitude-integrated source measure: retaining the separate parities or the source labels adds no relative entropy. Labels may still be retained to make the connection event measurable.

Write \(P_J\) for this normalized weighted source law. The chain rule for relative entropy, first conditioning on both separate parities and source labels, gives

\[
D_{\mathrm{KL}}(P_L^{\rho,S}\Vert P_K^{\rho,S})
\geq
\sum_e P_L(\eta_e=\zeta_e=0)\,
\operatorname{kl}\bigl(\operatorname{Ber}(\tanh^2L_e)
\Vert\operatorname{Ber}(\tanh^2K_e)\bigr).
\tag{19}
\]

For one source-weighted current, the probability of even parity on an edge is at least \(1/(1+\tanh J_e)\). To see this, delete that edge and put

\[
S_H=Z_H\mathbb E_HM^2,\qquad
T_H=Z_H\mathbb E_H[M^2\sigma_e].
\]

GKS gives \(T_H\geq0\), and \(|\sigma_e|=1\) gives \(T_H\leq S_H\). The even and odd masses are respectively \(\cosh J_e\,S_H\) and \(\sinh J_e\,T_H\). The claimed bound follows. The two weighted source currents are independent, so \(P_L(\eta_e=\zeta_e=0)\geq1/4\).

Assume \(\beta_c/2\leq L_e\leq K_e\leq\beta_c\) on the changed edges. Pinsker's inequality and the positive minimum of the derivative of \(\tanh^2J\) on this interval imply

\[
\boxed{
D_{\mathrm{KL}}(P_L^{\rho,S}\Vert P_K^{\rho,S})
\geq c_\beta\sum_{e\ \mathrm{changed}}(K_e-L_e)^2.
}
\tag{20}
\]

For a fixed event with upper-state probability \(p_K\), Hölder using an exact likelihood gives a bound

\[
p_L\leq
\exp\!\left[(1-1/q)
\bigl(D_q(P_L\Vert P_K)-\log(1/p_K)\bigr)\right].
\tag{21}
\]

Since Rényi divergence \(D_q\) is at least relative entropy for \(q>1\), (20) and (16) again make every such certificate at least one at (18). This applies also when the source labels are retained with \((\rho,S)\), as required for the connection event.

## Further projection onto the connection event

No lower entropy bound in (14) or (20) automatically survives projection onto union support alone. That projection is not analyzed by these lower bounds. In particular, data processing gives an upper bound on the coarser relative entropy, not a lower bound.

Projection onto the single labeled connection event is even more explicit. For \(0<p_K<1\), the conditional likelihood has just two values:

\[
\mathbb E_K\!\left[\frac{dP_L}{dP_K}
\middle|\mathbf1_{\mathcal E}\right]
=
\begin{cases}
p_L/p_K,&\mathcal E,\\
(1-p_L)/(1-p_K),&\mathcal E^c.
\end{cases}
\tag{22}
\]

Its relative entropy is \(\operatorname{kl}(p_L\Vert p_K)\). Controlling the first value is precisely a comparison of the current connection probabilities, or equivalently the self-normalized fourth defects. The microscopic parity entropy does not estimate it.

A connected finite-graph check shows why no general volume lower bound passes to this event projection. Take a two-site Ising core with coupling \(k>0\), observable \(M=\sigma_u+\sigma_v\), and attach an arbitrarily large zero-field spectator graph through one articulation vertex of the core. Summing the spectator spins gives the same factor for either sign of that articulation spin. Hence changing only spectator couplings leaves every core spin moment unchanged. With \(t=\tanh k\),

\[
\chi=2(1+t),\qquad
U=4(1+t)(1+3t),\qquad
p=\frac{1+3t}{2(1+t)}\in(1/2,1).
\tag{23}
\]

Thus the connection-event projection has zero relative entropy. The spectator can be a cubic-lattice subgraph containing a positive density of dominoes, so its parity and parity-support entropies can simultaneously have an extensive lower bound. This is a check within connected finite nearest-neighbor graphs, not a counterexample for the full critical lattice or its macroscopic source profile.

Conditioning the likelihood on the event can therefore remove the cycle cost in principle. Turning that observation into a useful comparison requires an independent estimate for the conditional likelihood in (22). Neither the parity calculation nor optimal projection itself supplies such an estimate.

## Scope and review

The new comparison (7)–(8) genuinely integrates out magnitude noise and uses the correct monotone conditional support law. The domino argument proves that the exact source-weighted parity certificate still fails at the available collapse scale. The parity-support entropy bound gives a separate obstruction for that retained information. Neither result proves a lower bound for a still coarser support or connection-event likelihood, establishes cumulant coupling monotonicity, or resolves the critical scaling-limit problem.

Two independent reviewers, one with a further independent child review, and the research lead read and passed the full written argument. Their checks covered the parity reduction, source normalization, curvature identity, domino argument, parity-support likelihood, event projection, and connected spectator calculation. The fixed-support free-box passage and the conditional-Jensen comparison were also checked. No earlier note was edited.
