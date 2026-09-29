# Thermal stability and a fourth-defect constraint

**Later comparison, 2026-09-29.** The [current Hölder theorem](current-holder-transfer.md) now proves qualitative Gaussian law and moment transfer on bounded thermal windows without assuming the path comparison (P). It does not prove (P) or establish transfer at the larger variance-collapse schedule used for this note's conditional critical rates.

Written 2026-09-29. Adaptive dilution of a current cluster gives a weighted thermal-response bound without requiring a lower bound on the spin potential. Its instantaneous form and the resulting integral bound along a weakened-coupling path do not require cumulant monotonicity. A comparison between the path's fourth defects and the critical fourth defect remains an explicit additional hypothesis. With that comparison, near-critical variance collapse gives sharper necessary rates for any hypothetical Gaussian limit, including an endpoint logarithmic improvement. None of the rates excludes a defect tending to zero or proves convergence of critical laws.

The distinction matters because the [cumulant source audit](cumulant-monotonicity-audit.md) identifies a false auxiliary lemma in the cited CJN proof. No disputed monotonicity assertion is imported below. The finite-graph Hessian estimate instead has a [direct current proof](current-hessian-bound.md), with an independent Aizenman–Fernández source route at a larger constant.

## Adaptive dilution theorem

Consider a finite free zero-field ferromagnetic Ising graph, and put

\[
M=\sum_x f_x\sigma_x,\quad f_x\geq0,\qquad
\chi_f=\mathbb E M^2,\quad U=-\kappa_4(M),\quad
F_u=\mathbb E[M\sigma_u].
\]

Choose a nonempty finite set of energy edges \(E_0\) with \(q_e>0\) and \(K_e>0\), and define

\[
R_e=\partial_{K_e}\chi_f,\quad
R=\sum_{e\in E_0}q_eR_e,\quad
\lambda=\max_{e\in E_0}\frac{q_e}{K_e},\quad
F_e=\max_{u\in e}F_u,
\]

\[
S_{ed}=\sum_{u\in e,v\in d}G(u,v),\qquad
Q=\sum_{e,d\in E_0}q_eq_dS_{ed}^2.
\]

Then

\[
\boxed{R^2\leq U\left[\lambda\sum_{e\in E_0}q_e+4Q\right].}
\tag{1}
\]

The proof below shows that any bound \(\partial_d\partial_e\chi_f\leq A F_eF_dS_{ed}\) gives the constant \(2A\) in front of \(Q\). The direct current bound has \(A=2\); the independent Aizenman–Fernández route supplies the safe alternative \(A=4\). No minimum of the \(F_u\), profile comparability, translation invariance, or volume-dependent constant occurs in (1).

### Hessian input

GKS and the four-point inequality give

\[
0\leq R_e\leq2F_uF_v\leq2F_e^2,
\qquad e=\{u,v\}.
\tag{2}
\]

The other input is

\[
\partial_d\partial_e\chi_f(K')\leq2F_e(K)F_d(K)S_{ed}(K)
\quad(0\leq K'\leq K),
\qquad
\partial_e^2\chi_f=-2G(e)R_e\leq0.
\tag{3}
\]

The first inequality is equation (13) of the [current Hessian note](current-hessian-bound.md#hessian-bound), which differentiates an exact current-component expansion and uses switching. An independent route gives the larger constant 4 from [Aizenman–Fernández, Proposition 5.2, equation (5.4), printed page 425](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf). The source's local proof extends to arbitrary nonnegative site fields without translation invariance, as checked in that note. Give only a site \(y\) the field \(h>0\). Spin-flip symmetry gives exactly

\[
\langle\sigma_z\rangle_h=\tanh(h)G(y,z),\qquad
\langle\sigma_z;\sigma_w\rangle_h
=G(z,w)-\tanh^2(h)G(y,z)G(y,w)\leq G(z,w).
\]

Divide the proposition's bound on \(\langle\sigma_x;\sigma_u\sigma_v;\sigma_k\sigma_l\rangle_h\) by \(\tanh h\). Averaging its endpoint and edge symmetries bounds \(\partial_d\partial_eG(x,y)\) by twice the sum of the eight Gaussian chain terms

\[
\Gamma_{xy;e,d}=\sum_{a\in e,c\in d}
\left[G(x,a)G(e\setminus a,d\setminus c)G(c,y)
+G(y,a)G(e\setminus a,d\setminus c)G(c,x)\right].
\]

Here \(e\setminus a\) denotes the other endpoint of the edge, not a graph deletion. Summing against \(f_xf_y\) gives

\[
\sum_{x,y}f_xf_y\Gamma_{xy;e,d}
=2\sum_{a\in e,c\in d}F_aF_cG(e\setminus a,d\setminus c)
\leq2F_eF_dS_{ed}.
\]

This gives the conservative constant 4 at its own coupling configuration; the direct current proof gives the stated constant 2. In both cases GKS dominates every intermediate \(F,G\) by its value at \(K\). Repeated spin labels are allowed. The diagonal identity in (3) is also immediate by differentiating the covariance with the binary variable \(\sigma_u\sigma_v\); it is not obtained by taking an absolute value of the Hessian.

### Cluster loss and clipped probability

Use the finite positive current-cluster measure from [the thermal response note](thermal-response-route.md#current-cluster-loss):

\[
\int A(C)\,d\mu(C)
=\sum_{x,y}f_xf_yG(x,y)\,
\mathbb E^{xy,\varnothing}[A(C_x)].
\]

Its switching identities are

\[
U=2\int[\chi_f-\chi_{f,V\setminus C}]\,d\mu(C),\qquad
\mu[u\in C]=F_u^2,\qquad
\mu[u,v\in C]\leq2G(u,v)F_uF_v.
\tag{4}
\]

The last bound is [Aizenman–Fernández, Lemma 5.4, equation (5.13)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf); these geometric identities are independent of the disputed CJN assertion. If \(I_e(C)\) indicates that \(e\) has an endpoint in \(C\), then

\[
\int I_e\,d\mu\geq F_e^2,\qquad
\int I_eI_d\,d\mu\leq2F_eF_dS_{ed}.
\tag{5}
\]

Fix an arbitrary \(s>0\). Independently for each edge, draw a Bernoulli variable \(\xi_e\) with probability

\[
p_e=\min\{1,s/F_e^2\},\qquad
v_e=(q_e/\lambda)I_e(C)\xi_e.
\tag{6}
\]

When \(F_e=0\), set \(p_e=1\); (2) gives \(R_e=0\), and all corresponding bounds still hold. Since \(v_e\leq K_e\), the coupling configuration \(K-v\) remains ferromagnetic. Deleting all edges incident to \(C\) leaves its spins isolated and the original induced complement. Its isolated-spin variance is nonnegative. GKS therefore gives

\[
\chi_f(K)-\chi_f(K-v)\leq\chi_f(K)-\chi_{f,V\setminus C}.
\]

Apply the exact second-order integral formula to the left side. Its diagonal Hessian contribution to the loss is nonnegative by (3), so discard it before averaging the \(\xi_e\). For distinct edges the average of \(\xi_e\xi_d\) is \(p_ep_d\). Using a general constant \(A\) in (3), equations (4)–(5) yield

\[
\frac U2\geq
\frac1\lambda\sum_e q_eR_e\min(F_e^2,s)
-\frac{A s^2Q}{\lambda^2}.
\tag{7}
\]

Indeed, the factor \(1/2\) from integrating \(1-t\) cancels the factor 2 in (5), and \(p_eF_e^2\leq s\). The clipped linear term loses only a quadratic amount: whenever \(F_e^2<s\), (2) gives

\[
R_e(s-F_e^2)\leq2F_e^2(s-F_e^2)\leq s^2/2.
\]

Consequently

\[
U\geq\frac{2sR}{\lambda}
-\frac{s^2}{\lambda^2}\left[\lambda\sum_e q_e+2A Q\right].
\tag{8}
\]

Unlike a common Bernoulli probability, \(s\) has no upper restriction: the probabilities in (6) are clipped. If \(R>0\), maximize (8) at

\[
s=\frac{\lambda R}{\lambda\sum_e q_e+2A Q}.
\]

The result is (1) with \(A=2\). The case \(R=0\) is immediate.

On a graph of bounded degree \(D\), with \(K_e\geq k_0>0\), \(q_e\leq q_{\max}\), and endpoint set \(W\), put

\[
B_W=\max_{u\in W}\sum_{v\in W}G(u,v)^2.
\]

Cauchy–Schwarz gives \(Q\leq4D^2q_{\max}^2|W|B_W\), while \(\lambda\sum q_e\leq C_{D,k_0}q_{\max}^2|W|\) and \(B_W\geq1\). Thus

\[
R^2\leq C_{D,k_0}q_{\max}^2|W|B_W U.
\tag{9}
\]

For finitely supported \(f,q\), free-box exhaustion passes (1) and (9) to the infinite-volume free state because they contain only finitely many spin moments. The constants do not depend on the exhaustion box.

## Local thermal path

Assume only the critical upper bound

\[
G_c(x)\leq C(1+|x|)^{-p},\qquad1\leq p\leq3/2.
\tag{H}
\]

At \(p=1\), this is the unconditional infrared bound. For larger \(p\), it is an additional hypothesis; no exponent or exact asymptotic is asserted. Fix \(0\leq f\in C_c^\infty(\mathbb R^3)\), \(f\not\equiv0\), with support in \(\Lambda_1\), and set

\[
S_N=\sum_xf(x/N)\sigma_x,\quad
V_N=\mathbb E_c S_N^2,\quad
M_N=S_N/\sqrt{V_N}.
\]

Let \(E_N\) be all nearest-neighbor edges inside \(\Lambda_{4N}\). Define \(K_s(e)=\beta_c-s\) on \(E_N\) and \(K_s(e)=\beta_c\) elsewhere, for \(0\leq s\leq t\leq\beta_c/2\). All states below are infinite-volume free limits of these inhomogeneous zero-field couplings. Write

\[
v_N(s)=\mathbb E_{K_s}M_N^2,\qquad
u_N(s)=-\kappa_{4,K_s}(M_N),\qquad v_N(0)=1.
\]

The critical normalization is held fixed along the path. GKS gives \(G_{K_s}\leq G_c\), so (H) gives, uniformly in \(s\),

\[
|W_N|B_{W_N}\leq
\begin{cases}
C N^{6-2p},&p<3/2,\\
C N^3\log N,&p=3/2.
\end{cases}
\]

Define

\[
A_p(N)=
\begin{cases}
N^{3-p},&p<3/2,\\
N^{3/2}\sqrt{\log N},&p=3/2.
\end{cases}
\]

Differentiation with respect to the finitely many varied edges, followed by (9), proves

\[
0\leq-v_N'(s)\leq C A_p(N)\sqrt{u_N(s)},
\qquad
\boxed{1-v_N(t)\leq C A_p(N)\int_0^t\sqrt{u_N(s)}\,ds.}
\tag{10}
\]

Finite-volume differentiation passes to the free limit, for example by the exact bounded local Gibbs tilt and convergence of its finitely many joint moments. This statement is unconditional given (H). It does not replace \(u_N(s)\) by \(u_N(0)\).

The exact additional hypothesis for such a replacement is the path comparison

\[
\sup_{0\leq s\leq t_N}u_N(s)\leq A\,u_N(0),
\qquad A<\infty\text{ independent of }N.
\tag{P}
\]

Full fourth-cumulant coupling monotonicity would imply (P) with \(A=1\), but (P) is weaker and is not proved here. Under (P), (10) gives

\[
1-v_N(t_N)\leq C\sqrt A\,t_N A_p(N)\sqrt{u_N(0)}.
\tag{11}
\]

The [FK coloring coupling](near-critical-normalization.md) makes the scalar squared \(L^2\) distance of the two copies of \(M_N\) exactly \(1-v_N(t_N)\). For finitely many signed test sums dominated by this nonnegative envelope, the same coupling bounds their squared distance by a fixed multiple of that variance loss. Hence the right side tending to zero transfers their laws and all moments between the critical and locally weakened model; higher moments are uniformly bounded by the critical Ising moment inequality. Under (P), hypothetical Gaussian bulk moment convergence, which gives \(u_N(0)\to0\), therefore enlarges the certified thermal window to

\[
t_NA_p(N)\sqrt{u_N(0)}\longrightarrow0.
\tag{12}
\]

This is a condition on actual lattice observables, not an assumed thermal exponent. At the endpoint the factor \(\sqrt{\log N}\) in \(A_p\) is retained.

## A thermal scale at which the variance collapses

The susceptibility and sharp-length deductions in [the boundary note](boundary-magnetization-bound.md#sharp-length-from-local-susceptibility), together with the [infrared endpoint extension](susceptibility-bound.md#near-critical-extension), give

\[
V_N\geq cN^{3+\theta},\qquad
\theta=\frac{2(3-p)}{5-2p}.
\tag{13}
\]

For the general test used here, choose a fixed translated ball on which \(f\) is bounded below by a positive constant. Its cube spin variance is bounded below by \(cN^3\chi_{cN}\), by the positive-correlation comparison in the susceptibility note. The local susceptibility lower bound proves (13).

For \(1\leq p<3/2\), put

\[
\gamma=\frac{3-p}{p},\qquad
\nu=\frac{5-2p}{2p};
\qquad
\chi(\beta_c-t)\leq Ct^{-\gamma},\quad
L(\beta_c-t)\leq Ct^{-\nu},\quad
\gamma/\nu=\theta.
\tag{14}
\]

Here \(\nu\) labels a proved upper-bound exponent under (H), not the existence or value of a critical exponent. At \(p=1\), the susceptibility integration is still valid: the bubble interpolation gives \(B\leq C\chi^{1/2}\), and the Aizenman–Fernández susceptibility inequality gives \(\chi\leq Ct^{-2}\); combining the unconditional local bound \(\chi_n\geq cn^{4/3}\) up to \(L\) gives \(L\leq Ct^{-3/2}\). No integrability of the older scalar thermal modulus is used.

We need a boundary comparison for the inhomogeneous state \(K_t\). Let \(\beta=\beta_c-t\). Its FK restriction to the weakened box is dominated by the FK measure with the box boundary fully wired. In the Ising representation this bounds its pair correlation by the plus-boundary pair correlation. GHS decreases the connected covariance when nonnegative boundary fields increase from zero to infinity. Consequently, for \(x,y\in\Lambda_N\),

\[
G_{K_t}(x,y)\leq G_\beta(x-y)+m_{\beta,N}^{+}(x)m_{\beta,N}^{+}(y),
\tag{15}
\]

where the magnetization on the right is for the weakened box with its boundary pinned plus. Moving the outer radius by one lattice step identifies this with the usual plus-boundary convention and changes no estimate.

The sharp-length witness has \(\varphi_\beta(S)<1/2\) and diameter \(O(L(\beta))\). Apply the zero-field contraction of [van Engelenburg–Garban–Panis–Severo, Lemma 2.10](https://arxiv.org/html/2510.23423v2#S2.SS1) to translated witnesses while they remain inside the weakened region. After \(cN/L\) iterations, the trivial terminal bound 1 gives

\[
\sup_{x\in\Lambda_N}m_{\beta,N}^{+}(x)\leq C\exp[-cN/L(\beta)].
\tag{16}
\]

One can instead stop halfway through the buffer. Each terminal vertex then has a surrounding box of radius \(cN\) entirely inside the weakened region. Increasing its couplings to criticality and pinning that smaller box plus gives

\[
\sup_{x\in\Lambda_N}m_{\beta,N}^{+}(x)
\leq C b_c(cN)\exp[-cN/L(\beta)],
\tag{17}
\]

where \(b_c(R)\) is the critical plus-boundary magnetization at the center of a box of radius \(R\). The contraction uses only the homogeneous interior coupling \(\beta\); the critical couplings outside the weakened box do not enter it. The FK boundary comparison and GHS justify (15) before any contraction.

The smooth weights have bounded maximum and total weight \(O(N^3)\). Combining (13), (15), and (16) yields

\[
v_N(t)\leq C N^{-\theta}\chi(\beta_c-t)
+C N^{3-\theta}\exp[-cN/L(\beta_c-t)].
\tag{18}
\]

For \(p<3/2\), take

\[
t_N=T N^{-1/\nu}(\log N)^{1/\nu}.
\tag{19}
\]

For a fixed sufficiently large \(T\), (14) bounds the first term of (18) by \(C_T(\log N)^{-\theta}\), and the second by \(C N^{3-\theta-cT^\nu}\). Thus

\[
v_N(t_N)\longrightarrow0.
\tag{20}
\]

All these thermal scales tend to zero and eventually lie below \(\beta_c/2\).

## Defect rate and the endpoint

Under (H), equations (10) and (20) force an averaged near-critical defect without (P):

\[
\frac1{t_N}\int_0^{t_N}\sqrt{u_N(s)}\,ds
\geq\frac{c}{t_NA_p(N)}.
\tag{21}
\]

In particular the supremum of \(u_N(s)\) on this path is bounded below by the square of the right side. Under the additional path comparison (P), this becomes a bound on the critical standardized fourth defect itself:

\[
\boxed{
u_N(0)\geq c_A N^{-2a_p}(\log N)^{-2/\nu},\qquad
a_p=3-p-\frac1\nu
=\frac{(3-2p)(5-p)}{5-2p}>0,\qquad1\leq p<3/2.
}
\tag{22}
\]

At the unconditional covariance exponent \(p=1\), (22), still conditional on (P), reads \(u_N(0)\geq c_A N^{-8/3}(\log N)^{-4/3}\). For \(9/7<p<3/2\), its power is stronger than the earlier conditional Lee–Yang power obtained from the boundary magnetization estimate: the former exponent \(16p-60+54/p\) is strictly larger than \(2a_p\). Unlike that comparison, (22) itself requires only the upper bound (H), not a matching critical covariance lower bound.

At \(p=3/2\), the independently established input is

\[
\chi(\beta_c-t)\leq Ct^{-1}\log(e/t),\quad
L(\beta_c-t)\leq C[t^{-1}\log(e/t)]^{2/3},\quad
b_c(R)\leq CR^{-3/4}(\log R)^2.
\tag{23}
\]

Use (17) instead of (16), and \(\theta=3/2\). The normalized boundary term in (18) improves to

\[
C(\log N)^4\exp[-cN/L(\beta_c-t)].
\]

Choose, for \(N\) sufficiently large that \(\log\log N>0\),

\[
t_N=T N^{-3/2}(\log N)(\log\log N)^{3/2}.
\tag{24}
\]

The susceptibility term is \(O_T((\log\log N)^{-3/2})\), while the boundary term is at most \(C(\log N)^{4-cT^{2/3}}\). Taking the fixed \(T\) sufficiently large proves (20) at this endpoint as well. Equation (21) still follows from (H) without (P). Under (P), it gives

\[
\boxed{u_N(0)\geq
c_A(\log N)^{-3}(\log\log N)^{-3}.}
\tag{25}
\]

The power of \(\log N\) improves the earlier \((\log N)^{-6}\) Lee–Yang lower bound. The improvement uses both the adaptive dilution bound and the critical boundary estimate at the terminal stage of the contraction; using terminal bound 1 would require a larger thermal shift.

Under (H), there is also a conclusion without (P) about what a faster critical decay would require. If \(r_N\) denotes the right-side rate in (22) or (25), then (21) gives

\[
\frac{\sup_{0\leq s\leq t_N}u_N(s)}{u_N(0)}
\geq c\frac{r_N}{u_N(0)}.
\tag{26}
\]

The denominator is positive: nonpositivity of each spin fourth cumulant includes the strictly negative repeated-site term \(\kappa_4(\sigma_x)=-2\) at any site with positive weight. Thus \(u_N(0)=o(r_N)\) would force an unbounded amplification of the defect somewhere along this locally weakened path. The state at that scale retains critical couplings outside the buffer; it has not been replaced by a homogeneous subcritical state.

## Limitation and review

The finite-graph response inequality (1) is unconditional. The local-path integral form (10) and the defect somewhere along the near-critical path in (21) hold under (H), without (P); at \(p=1\), (H) is unconditional. The critical stability window (12) and critical defect rates (22), (25) require the additional path comparison (P). Their conclusions remain compatible with a Gaussian limit because their lower bounds tend to zero. No regular variation, uniqueness of a critical subsequential law, critical thermal exponent, or positive limiting fourth defect follows.

The adaptive clipping argument, the nonpositive diagonal contribution, the local boundary comparison, both thermal scales, and the exponent algebra were independently derived and checked by the thermal bootstrap reviewer. The same reviewer then read and checked the complete written note, including the upper-bound-only covariance hypothesis, the infrared endpoint, and law and moment transfer. A separate source reviewer checked the Aizenman–Fernández single-site-field reduction and its edge-specific Hessian form.
