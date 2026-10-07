# Conditional and relative geometry of four sources

Research date: 2026-10-08. The four profiles are fixed nonzero nonnegative functions \(f_i\in C_c^\infty(\mathbb R^3)\) with pairwise disjoint compact supports. The state is the prescribed homogeneous three-dimensional nearest-neighbor critical Ising free state. No source profile, normalization, or critical parameter is retuned.

## Result

Put \(w_{i,R}(x)=b_Rf_i(x/R)\), with arbitrary \(b_R>0\), and define
\[
Q(\mathbf x)=-U_4(x_1,x_2,x_3,x_4),\qquad
D_R=\sum_{\mathbf x}\prod_iw_{i,R}(x_i)Q(\mathbf x),
\]
\[
\Pi_R(\mathbf x)=\frac{\prod_iw_{i,R}(x_i)Q(\mathbf x)}{D_R}.
\tag{1}
\]
This is the original four-source endpoint law conditioned on the two source currents joining. Its normalization and fixed-scale critical passage are the finite spin-moment formulas already used in [endpoint-diffusion.md](endpoint-diffusion.md). In particular, \(D_R>0\) at each sufficiently large fixed \(R\); no positive normalized continuum deficit is assumed.

The new conditional estimate is uniform over every conditioning on other endpoints that has positive probability:
\[
\boxed{
P(X_i=x\mid X_J=x_J)
\le \frac{C_\varepsilon R^\varepsilon}{\chi_R},
\qquad J\subseteq\{1,2,3,4\}\setminus\{i\},
}
\tag{2}
\]
where \(\chi_R=\sum_{\|v\|_\infty\le R}G(0,v)\). For each \(\varepsilon>0\), the constant and lower threshold on \(R\) depend only on the fixed profiles, model, and \(\varepsilon\).

There is also a quantitative relative-coordinate consequence. Choose any anchor label \(i_0\) and \(m\) other distinct labels, \(1\le m\le3\), and set
\[
U^{(m)}=(X_{i_1}-X_{i_0},\ldots,X_{i_m}-X_{i_0})
\in\mathbb Z^{3m}.
\]
Let \(\rho_R^{(m)}\) denote its law. Then
\[
\boxed{
\|\rho_R^{(m)}\|_\infty
\le C_\varepsilon R^{-\alpha_m+\varepsilon},
\qquad
\alpha_m=\frac{6m(m+1)}{2m+7}.
}
\tag{3}
\]
Thus every relative box of radius \(R^{\theta_m-\delta}\) has uniformly vanishing mass, for fixed \(0<\delta<\theta_m\), where \(\theta_m=\alpha_m/(3m)\).

| Number of relative vectors \(m\) | Atom exponent \(\alpha_m\) | Radius exponent \(\theta_m\) |
| --- | --- | --- |
| \(1\) | \(4/3\) | \(4/9\) |
| \(2\) | \(36/11\) | \(6/11\) |
| \(3\) | \(72/13\) | \(8/13\) |

The joint marginal of the anchor and these \(m\) endpoints satisfies
\[
\|\Pi_R^{(m+1)}\|_\infty
\le C_\varepsilon R^{-3-\alpha_m+\varepsilon}.
\tag{4}
\]
In particular, the full joint atom is at most \(C_\varepsilon R^{-111/13+\varepsilon}\).

These estimates add information that individual endpoint diffusion cannot supply: diffuse marginals alone permit deterministic relative positions under a common random translation. They remain estimates at specified powers below the macroscopic scale. No full-dimensional continuum density, macroscopic nonconcentration, or non-Gaussian field limit is asserted.

## The covariance comparison for an arbitrary smooth profile

The key new comparison does not require radial monotonicity. For every fixed nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), let
\[
w_R(z)=b_Rf(z/R),\qquad
F_R(z)=\sum_yG(0,y)w_R(z-y).
\]
For every \(\varepsilon>0\),
\[
\boxed{
F_R(z)\ge c_{f,\varepsilon}R^{-\varepsilon}\chi_Rw_R(z)
\quad\hbox{for every lattice site }z
}
\tag{5}
\]
at all sufficiently large \(R\).

A positive cube-average estimate handles small values and zeros of \(f\). Fix \(k\ge1\). Uniformly in \(n\ge1\), \(t\in\mathbb R^3\), and \(R\ge1\),
\[
\frac1{|Q_n|}\sum_{y\in Q_n}f(t-y/R)
\ge c_k f(t)-C_{f,k}(n/R)^k.
\tag{6}
\]
To prove it, form the vector \(v(s)\) of monomials of total degree below \(k\), with constant coordinate first, and the discrete Gram matrix
\[
A_n=\frac1{|Q_n|}\sum_{y\in Q_n}v(y/n)v(y/n)^{\mathsf T}.
\]
These matrices converge to the positive definite Gram matrix for uniform measure on \([-1,1]^3\). Their inverses are therefore uniformly bounded for \(n\ge n_k\). The signed weights
\[
a_{n,y}=|Q_n|^{-1}e_0^{\mathsf T}A_n^{-1}v(y/n)
\]
reproduce evaluation at zero for every polynomial of degree below \(k\), and obey \(|a_{n,y}|\le C_k/|Q_n|\). Taylor's formula gives
\[
f(t)\le C_k|Q_n|^{-1}\sum_{y\in Q_n}f(t-y/R)
+C_{f,k}(n/R)^k,
\]
where nonnegativity of \(f\) justifies the absolute-weight bound. This proves (6). For \(n<n_k\), retain the central term \(f(t)\) in the positive average. The radius-zero case is exact. No pointwise derivative estimate in terms of a power of \(f(t)\) is assumed; such estimates would fail at some smooth zeros.

Let \(0<\eta<1\), \(r=\lfloor R^{1-\eta}\rfloor\), and choose a fixed \(k\) with \(k\eta>2\). If \(f(t)\ge R^{-2}\), equation (6) gives
\[
\sum_{y\in Q_n}f(t-y/R)\ge c_k|Q_n|f(t)
\quad(0\le n\le r)
\tag{7}
\]
for all sufficiently large \(R\). The error is uniformly \(o(R^{-2})\).

Write \(q(n)=G(0,ne_1)\). The MMS comparisons give
\[
G(0,y)\ge q(\|y\|_1)\ge q(3\|y\|_\infty),
\qquad q(n+1)\le q(n).
\]
The cube-radial kernel on the right has the positive decomposition
\[
\begin{aligned}
\sum_{y\in Q_r}q(3\|y\|_\infty)f(t-y/R)
={}&q(3r)\sum_{y\in Q_r}f(t-y/R)\\
&+\sum_{n=0}^{r-1}\bigl[q(3n)-q(3n+3)\bigr]
\sum_{y\in Q_n}f(t-y/R).
\end{aligned}
\tag{8}
\]
Applying (7) to every positive coefficient yields
\[
F_R(z)\ge c_k\chi_r w_R(z)
\quad\hbox{if }f(z/R)\ge R^{-2}.
\tag{9}
\]

Here the total mass of the kernel in (8) is comparable from below to \(\chi_r\). Indeed MMS gives
\(\chi_r\asymp\sum_{j\le r}(j+1)^2q(j)\).
Grouping \(j=3n,3n+1,3n+2\), monotonicity bounds this last sum by a constant times \(\sum_{n\le r}(n+1)^2q(3n)\), which is comparable to the kernel's cube-shell sum. The same axial monotonicity gives the quantitative comparison
\[
\chi_r\ge c(r/R)^3\chi_R.
\tag{10}
\]
For example, the tail beyond \(r\) in \(\sum_{j\le R}(j+1)^2q(j)\) is at most \(CR^3q(r)\), while its initial segment is at least \(cr^3q(r)\).

If \(0<f(z/R)<R^{-2}\), the point \(z/R\) remains in the fixed compact support. Summing the critical bound \(G(z,y)\ge cR^{-2}\) over a fixed positive portion of the profile gives \(F_R(z)\ge cb_RR\). On the other hand, \(\chi_R\le CR^2\) makes \(R^{-\varepsilon}\chi_Rw_R(z)\le Cb_RR^{-\varepsilon}\). Thus the desired comparison also holds at these small values. At \(f(z/R)=0\) it is immediate.

Choose \(\eta=\varepsilon/3\) when \(0<\varepsilon<3\), using a fixed \(k>2/\eta\). Equations (9)–(10) prove (5); larger \(\varepsilon\) follow from a smaller positive value. All constants are uniform in the lattice center and in \(b_R\).

## The conditional source law

The finite [full-correlator source transport](../msg/shifted-source-transport.md) gives
\[
Q(x_1,\ldots,y,\ldots,x_4)
\ge G(y,x_i)Q(\mathbf x).
\tag{11}
\]
After the fixed-scale free-box passage, multiply by the original \(w_{i,R}(y)\) and sum:
\[
\sum_yw_{i,R}(y)Q(x_1,\ldots,y,\ldots,x_4)
\ge F_{i,R}(x_i)Q(\mathbf x).
\]
For a fully conditioned endpoint law with positive denominator,
\[
P(X_i=x\mid (X_j)_{j\ne i})
\le \frac{w_{i,R}(x)}{F_{i,R}(x)}
\le \frac{C_\varepsilon R^\varepsilon}{\chi_R}.
\tag{12}
\]
At zero source weight the probability is zero, without a quotient. Conditioning on fewer other endpoints averages these fully conditioned laws, so the same bound proves (2).

Apply the existing endpoint estimate
\(\|\pi_{i_0,R}\|_\infty\le C_\varepsilon R^{-3+\varepsilon}\)
once, followed by (2) in the conditional chain rule for \(m\) additional endpoints. Distribute the chosen small power loss among these \(m+1\) factors. This gives
\[
\|\Pi_R^{(m+1)}\|_\infty
\le C_\varepsilon R^{-3+\varepsilon}\chi_R^{-m}.
\tag{13}
\]
For a specified relative tuple, the anchor has only \(O(R^3)\) possible locations. Summing (13) over those locations gives
\[
\boxed{
\|\rho_R^{(m)}\|_\infty
\le C_\varepsilon R^\varepsilon\chi_R^{-m}.
}
\tag{14}
\]
The four original weights stay in every denominator. This step uses a conditional Ising inequality, not independence of the endpoints.

For the full relative tuple, translation invariance also gives the exact disintegration
\[
P(X_1=x\mid U=u)
=\frac{\prod_{i=1}^4 f_i((x+u_i)/R)}
       {\sum_y\prod_{i=1}^4 f_i((y+u_i)/R)},
\qquad u_1=0,
\tag{15}
\]
whenever the conditioning event has positive mass. The correlation \(Q(0,u_2,u_3,u_4)\) cancels along this common-translation fiber, but remains in the law of \(U\). Thus (15) alone is not a bound on relative geometry.

## A complementary bound and optimization

For pairs of points in the disjoint source supports, MMS and the previously audited Duminil-Copin–Panis inequality give
\[
\frac{c}{R\sqrt{\chi_R}}
\le G(x_i,x_j)\le \frac{C\chi_R}{R^3}.
\tag{16}
\]
The lower bound follows by choosing an axial distance \(n\asymp R\) beyond all relevant distances and using
\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}},
\qquad H_N\le C\sqrt{\chi_N}.
\]
Fixed-ratio susceptibility comparison and \(\chi_R\le CR^2\) then give (16). The primary input and its all-scale critical scope are recorded in [susceptibility-growth-audit.md](../msg/susceptibility-growth-audit.md). No susceptibility exponent or selected-scale hypothesis is used.

Switching gives \(Q(\mathbf x)\le2G(x_1,x_2)G(x_3,x_4)\), while the source-star lower bound supplies three correlation factors. Since each profile mass is comparable to \(b_RR^3\), (16) implies
\[
Q(\mathbf x)\le C\chi_R^2R^{-6},
\qquad
D_R\ge cb_R^4R^9\chi_R^{-3/2}.
\]
Therefore
\[
\|\Pi_R\|_\infty\le C\chi_R^{7/2}R^{-15}.
\tag{17}
\]
Summing over the \(3-m\) unused endpoints yields
\[
\|\Pi_R^{(m+1)}\|_\infty
\le C\chi_R^{7/2}R^{-3(m+2)}.
\]
Summing also over the common translation gives
\[
\boxed{
\|\rho_R^{(m)}\|_\infty
\le C\chi_R^{7/2}R^{-3(m+1)}.
}
\tag{18}
\]

Combine (14) and (18), taking the geometric mean with exponent \(2m/(2m+7)\) on (18). The susceptibility power cancels:
\[
\frac72\frac{2m}{2m+7}
-m\frac7{2m+7}=0.
\]
Renaming the arbitrarily small input loss proves (3). Combining (13) with the corresponding joint bound proves (4). Counting at most \(C(r+1)^{3m}\) relative tuples in a box gives
\[
\sup_uP(\|U^{(m)}-u\|_\infty\le r)
\le C_\varepsilon(r+1)^{3m}R^{-\alpha_m+\varepsilon}.
\tag{19}
\]
For \(r=R^{\theta_m-\delta}\), choose \(\varepsilon=\delta\); the right side is \(O(R^{-(3m-1)\delta})\).

## Source-containing occupation

The convolution estimate also extends the [radial shifted-seed occupation result](shifted-current-seed.md) to every fixed smooth profile considered here, with an arbitrarily small power loss. Let \(\Omega_R\) be any finite vertex set containing \(\{x:w_{i,R}(x)>0\}\) for at least one source label \(i\). Put
\[
M_j=\sum_xw_{j,R}(x)\sigma_x,\qquad
q_i(z)=-\kappa\bigl(\sigma_z,(M_j)_{j\ne i}\bigr)\ge0,
\]
and let \(\nu_{R,\mathrm{crit}}\) be the actual critical collision-component set law from [collision-component-escape.md](collision-component-escape.md). Write \(N_{\Omega_R}(K)=|K\cap\Omega_R|\) and \(c_R=\mathbb E_{\nu_{R,\mathrm{crit}}}N_{\Omega_R}\).

At fixed \(R\), that component law is the total-variation limit of the finite free-box laws. The occupation is bounded by \(|\Omega_R|\), so its expectation converges. The [strong localized seed](current-separator-clearing.md#local-covariance-loss-and-occupation), \(2\mathcal T_z\ge F_{i,R}(z)q_i(z)\), therefore gives
\[
D_Rc_R\ge\sum_{z\in\Omega_R}F_{i,R}(z)q_i(z)
\ge c_\varepsilon R^{-\varepsilon}\chi_R
\sum_z w_{i,R}(z)q_i(z)
=c_\varepsilon R^{-\varepsilon}\chi_RD_R.
\tag{20}
\]
Here the second step uses (5), nonnegativity, and the complete positive-support inclusion; the last equality is multilinearity of the original fourth cumulant. Since \(D_R>0\), the [audited susceptibility lower bound](../msg/susceptibility-growth-audit.md) yields
\[
\boxed{
c_R\ge c_\varepsilon R^{-\varepsilon}\chi_R
\ge c_\varepsilon'R^{4/3-\varepsilon}.
}
\tag{21}
\]
Thus, for every fixed \(C>0\) and \(0<\varepsilon<1/3\), the ordinary bubble \(B_{CR}=\sum_{\|z\|_\infty\le CR}G(0,z)^2\le C'R\) satisfies \(c_R/B_{CR}\ge c_\varepsilon R^{1/3-\varepsilon}\to\infty\). A bubble-sized upper divisor for this occupation is therefore excluded for all four-source profile choices covered here. No radial assumption or positive continuum deficit enters (21).

If additionally \(|\Omega_R|\le CR^3\), put \(L_R=\sum_{z\in\Omega_R}\prod_jF_{j,R}(z)\) and \(V_*=\sqrt{\prod_j\operatorname{Var}(M_j)}\). The already proved [positive-probe covariance estimate](../msg/packet-star-budget.md), \(\sup_zF_{j,R}(z)^2\le C_j\chi_R\operatorname{Var}(M_j)/R^3\), gives \(L_R\le C\chi_R^2R^{-3}V_*\). The product part of the localized seed yields the exact-divisor certificate \(\mathcal C_R=2L_R/c_R\le D_R\). Consequently
\[
\boxed{
\frac{\mathcal C_R}{V_*}
\le C_\varepsilon\frac{R^\varepsilon\chi_R}{R^3}
\le C_\varepsilon R^{-1+\varepsilon}.
}
\tag{22}
\]
The finite-box certificate converges to \(\mathcal C_R\) at each fixed \(R\), by the same bounded-occupation convergence and finite spin-moment passage. Equation (22) bounds this product certificate; it does not upper-bound the actual fourth deficit. Both conclusions require a window containing an entire positive source support and supply no corresponding estimate for a source-excluding window. For a radial nonincreasing source, the earlier shifted-seed result retains the sharper bounds \(c_R\ge c\chi_R\) and \(\mathcal C_R/V_*\le C/R\), without a power loss.

## Scope and verification

The endpoint conditional laws are first represented by finite spin moments at fixed \(R\), then passed through free outer boxes. Translation invariance, MMS, and the convolution comparison are applied in the resulting critical state. The occupation corollary additionally uses the proved total-variation convergence of component sets at each fixed \(R\). No nonlocal current-event limit is assumed.

The uniform conditional bound (2) and relative estimates (3) control genuinely joint information. They do not imply independence, macroscopic nonconcentration, a nonzero normalized fourth deficit, or convergence of a continuum source law. Their constants may depend on the fixed profiles and the chosen power loss.

The complete calculation and the full-relative version are recorded in [joint-source-geometry.md](../msg/joint-source-geometry.md). The [independent manuscript review](../msg/joint-source-geometry-review.md) passed the discrete cube-average argument, both MMS comparisons, conditional laws, all three relative-coordinate exponents, and the finite-volume passage. A separate research-lead reconstruction also passed these steps. The subsequent [occupation review addendum](../msg/joint-source-geometry-review.md#occupation-addendum) passed (20)–(22), including the actual component-law passage, normalization, and source-containing scope. No numerical test or new source choice enters the argument.
